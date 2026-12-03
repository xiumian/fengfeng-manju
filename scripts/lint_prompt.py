"""Fast (<0.2s) deterministic linter for single-track video prompts.

Validates structure, timing continuity, per-line semantic asset bindings,
per-shot audible 【声音】 soundscapes, pink-elephant negative sound phrases,
BGM defaults, backstage leakage, placeholders, and required dialogue lines.
No external dependencies; structural check only (not media/video verification).
"""
import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = (
    "【项目名称】",
    "【总时长】",
    "【画幅比例】",
    "【镜头组织】",
    "━━━━━━━━━━ 全局设定 ━━━━━━━━━━",
    "【画面底线约束】",
    "━━━━━━━━━━ 场景与资产 ━━━━━━━━━━",
    "━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
    "━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━",
)

BACKSTAGE_LEAKS = (
    "【动态元素复核】",
    "完成检查",
    "仅供抽帧",
    "成片剪除",
    "content_checked",
    "检查通过",
)

UNFILLED_PLACEHOLDERS = (
    "[填写",
    "〔无则删除〕",
    "〔纯文生删除〕",
    "〔有则填写",
)

NUMERIC_ASSET_RE = re.compile(r"@(?:图|视频|音频|图片|素材)\s*\d+")
SHOT_HEADING_RE = re.compile(
    r"^[—–\-]{2,}\s*(\d+(?:\.\d+)?)\s*[—–\-~～至到]\s*(\d+(?:\.\d+)?)\s*秒\s*[：:]\s*【([^】]+)】\s*$"
)
RELATIVE_HEADING_RE = re.compile(r"^[—–\-]{2,}\s*【([^】]+)】\s*$")
PINK_ELEPHANT_AUDIO_RE = re.compile(r"(?:无新增[^，。；\n]{0,12}声|没有[^，。；\n]{0,10}声|无任何[^，。；\n]{0,10}声)")
BGM_AUDIO_RE = re.compile(r"(?:背景音乐|配乐|BGM|bgm|管弦乐|交响乐|弦乐铺底|燃向电音|电子配乐)")
DURATION_HEADER_RE = re.compile(r"【总时长】[：:]\s*(\d+(?:\.\d+)?)\s*秒")


def _extract_block(text: str, start_marker: str, end_markers: tuple[str, ...]) -> str:
    idx = text.find(start_marker)
    if idx == -1:
        return ""
    body = text[idx + len(start_marker):]
    cut = len(body)
    for marker in end_markers:
        pos = body.find(marker)
        if pos != -1 and pos < cut:
            cut = pos
    return body[:cut].strip()


def lint_prompt_text(
    text: str,
    expected_duration: float | None = None,
    required_dialogues: list[str] | None = None,
    allow_bgm: bool = False,
    relative_timing: bool = False,
) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    if not text or not text.strip():
        return {"ok": False, "errors": ["提示词正文为空"], "warnings": [], "stats": {}}

    # 1. Required template sections
    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"缺少必需模板栏目：{section}")

    # 2. Backstage leakage & unfilled placeholders
    for leak in BACKSTAGE_LEAKS:
        if leak in text:
            errors.append(f"检测到后台/后期操作词泄漏进投喂正文：{leak}")
    for ph in UNFILLED_PLACEHOLDERS:
        if ph in text:
            errors.append(f"检测到未清理的模板占位符：{ph}")

    # 3. Reference asset binding rules
    asset_block = _extract_block(
        text,
        "【参考素材绑定】",
        ("【全局基调设定】", "【全局特效设定】", "【画面底线约束】", "━━━━━━━━━━"),
    )
    asset_lines = 0
    if asset_block:
        for line_no, raw_line in enumerate(asset_block.splitlines(), 1):
            line = raw_line.strip()
            if not line:
                continue
            asset_lines += 1
            if NUMERIC_ASSET_RE.search(line):
                errors.append(f"【参考素材绑定】第{line_no}行使用了纯数字编号（如@图1），请改为语义化名称：{line}")
            at_count = len(re.findall(r"@[^\s）)》】、，,；;：:]+", line))
            if at_count > 1:
                errors.append(f"【参考素材绑定】第{line_no}行包含 {at_count} 项资产，须每项资产独占一行：{line}")

    # 4. Baseline constraints & BGM default
    baseline_block = _extract_block(text, "【画面底线约束】", ("━━━━━━━━━━",))
    if not allow_bgm:
        if "无背景音乐" not in baseline_block or "无配乐" not in baseline_block:
            errors.append("默认无配乐模式下，【画面底线约束】必须包含“无背景音乐”与“无配乐”")
    if baseline_block and ("无字幕" not in baseline_block or "无水印" not in baseline_block):
        warnings.append("【画面底线约束】建议包含“无字幕，无水印”")

    # 5. Duration & timeline shots
    m_dur = DURATION_HEADER_RE.search(text)
    header_duration = float(m_dur.group(1)) if m_dur else None
    if expected_duration is not None and header_duration is not None:
        if abs(header_duration - expected_duration) > 0.05:
            errors.append(f"【总时长】为 {header_duration:g}秒，与预期 {expected_duration:g}秒不符")
    target_duration = expected_duration if expected_duration is not None else header_duration

    timeline_idx = text.find("━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━")
    timeline_text = text[timeline_idx:] if timeline_idx != -1 else text

    shots = []
    current = None
    for raw_line in timeline_text.splitlines():
        line = raw_line.strip()
        m_exp = SHOT_HEADING_RE.match(line)
        m_rel = RELATIVE_HEADING_RE.match(line) if relative_timing and not m_exp else None
        if m_exp:
            if current:
                shots.append(current)
            current = {
                "heading": line,
                "start": float(m_exp.group(1)),
                "end": float(m_exp.group(2)),
                "title": m_exp.group(3),
                "lines": [],
            }
        elif m_rel:
            if current:
                shots.append(current)
            current = {
                "heading": line,
                "start": None,
                "end": None,
                "title": m_rel.group(1),
                "lines": [],
            }
        elif current is not None:
            current["lines"].append(raw_line)
    if current:
        shots.append(current)

    if not shots:
        errors.append("逐镜时间轴未解析到任何规范镜头标题（如 ——0—2.5秒：【镜头名】）")

    # Timing continuity check
    if shots and not relative_timing:
        if shots[0]["start"] is not None and abs(shots[0]["start"] - 0.0) > 0.05:
            errors.append(f"首镜未从 0 秒起幅：{shots[0]['heading']}")
        for i, shot in enumerate(shots):
            s, e = shot["start"], shot["end"]
            if s is None or e is None:
                errors.append(f"显式时码模式下第 {i + 1} 镜缺少起止秒数：{shot['heading']}")
                continue
            if e <= s:
                errors.append(f"第 {i + 1} 镜结束秒数须大于起始秒数：{shot['heading']}")
            if i > 0 and shots[i - 1]["end"] is not None:
                prev_end = shots[i - 1]["end"]
                if abs(s - prev_end) > 0.05:
                    errors.append(
                        f"第 {i} 镜({prev_end:g}秒)与第 {i + 1} 镜({s:g}秒)时间不连续，存在断层或重叠"
                    )
            shot_len = e - s
            if shot_len > 6.0 and "一镜到底" not in text:
                warnings.append(
                    f"第 {i + 1} 镜《{shot['title']}》时长 {shot_len:g}秒（>6秒），请复核是否存在多拍动作打包塞一镜"
                )
        last_end = shots[-1]["end"]
        if target_duration is not None and last_end is not None and abs(last_end - target_duration) > 0.05:
            errors.append(f"末镜结束于 {last_end:g}秒，与总时长 {target_duration:g}秒不闭合")

    # Shot count warning for long multi-shot clips
    if (
        target_duration is not None
        and target_duration >= 20
        and "多镜头" in text
        and 0 < len(shots) <= 5
    ):
        warnings.append(
            f"{target_duration:g}秒多镜头片段仅排了 {len(shots)} 镜，建议核对是否可按动作节点与视觉爆点进一步细切"
        )

    # 6. Per-shot audio & pink-elephant / BGM checks
    for i, shot in enumerate(shots, 1):
        body = "\n".join(shot["lines"])
        has_sound = "【声音】" in body or "【音效】" in body
        if not has_sound:
            errors.append(f"第 {i} 镜《{shot['title']}》缺少独立的【声音】（或显式六栏【音效】）")
            continue
        marker = "【声音】" if "【声音】" in body else "【音效】"
        audio_part = body.split(marker, 1)[1].strip()
        if not audio_part:
            errors.append(f"第 {i} 镜《{shot['title']}》的{marker}内容为空")
            continue
        m_pe = PINK_ELEPHANT_AUDIO_RE.search(audio_part)
        if m_pe:
            errors.append(
                f"第 {i} 镜《{shot['title']}》{marker}含防误画禁词“{m_pe.group(0)}”，请改为正向实景声或“环境极静”"
            )
        if not allow_bgm:
            m_bgm = BGM_AUDIO_RE.search(audio_part)
            if m_bgm:
                errors.append(
                    f"第 {i} 镜《{shot['title']}》{marker}出现配乐词“{m_bgm.group(0)}”，默认无配乐模式禁写配乐"
                )

    # 7. Required dialogue verbatim check
    for line in required_dialogues or []:
        if line and line not in text:
            errors.append(f"正文遗漏必需原台词：{line}")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "duration_seconds": target_duration,
            "shot_count": len(shots),
            "asset_binding_lines": asset_lines,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="0.2s deterministic linter for single-track video prompts.")
    parser.add_argument("prompt_file", help="Path to prompt text file (or '-' for stdin).")
    parser.add_argument("--duration", type=float, default=None, help="Expected total duration in seconds.")
    parser.add_argument("--dialogue", action="append", default=[], help="Required verbatim dialogue line (repeatable).")
    parser.add_argument("--allow-bgm", action="store_true", help="Allow music/BGM cues when explicitly requested.")
    parser.add_argument("--relative", action="store_true", help="Allow relative headings without explicit timestamps.")
    args = parser.parse_args(argv)

    if args.prompt_file == "-":
        content = sys.stdin.read()
    else:
        content = Path(args.prompt_file).read_text(encoding="utf-8-sig")

    result = lint_prompt_text(
        content,
        expected_duration=args.duration,
        required_dialogues=args.dialogue,
        allow_bgm=args.allow_bgm,
        relative_timing=args.relative,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
