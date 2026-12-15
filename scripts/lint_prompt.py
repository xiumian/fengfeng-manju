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

COMPACT_REQUIRED_SECTIONS = (
    "【画幅与时长】",
    "【镜头正文】",
    "【声音与底线】",
)

COMPACT_DURATION_RE = re.compile(r"【画幅与时长】[：:][^\n]*?(\d+(?:\.\d+)?)\s*秒")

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
ASSET_TAG_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@[^\s）)》】、，,；;：:]+")
ASSET_SUBHEADING_RE = re.compile(r"^【[^】]+】(?:\s*〔[^〕]*〕)?$")
VOICE_ASSET_RE = re.compile(r"(?:音色|音频|语音|声音|配音|声线)")
DIALOGUE_SPEAKER_RE = re.compile(
    r"^(?:\d+(?:\.\d+)?\s*(?:秒|s)?\s*[—–\-~～至到]\s*\d+(?:\.\d+)?\s*(?:秒|s)\s+)?([^\s（(：:「『“\"【\[]+?)\s*(?:[（(][^）)]*[）)])?\s*[：:]\s*[“\"「『]",
    re.I,
)
SHOT_HEADING_RE = re.compile(
    r"^[—–\-]{2,}\s*(\d+(?:\.\d+)?)\s*(?:秒|s)?\s*[—–\-~～至到]\s*(\d+(?:\.\d+)?)\s*(?:秒|s)\s*[：:]\s*【([^】]+)】\s*$",
    re.I,
)
RELATIVE_HEADING_RE = re.compile(r"^[—–\-]{2,}\s*【([^】]+)】\s*$")
PINK_ELEPHANT_AUDIO_RE = re.compile(r"(?:无新增[^，。；\n]{0,12}声|没有[^，。；\n]{0,10}声|无任何[^，。；\n]{0,10}声)")
BGM_AUDIO_RE = re.compile(r"(?:背景音乐|配乐|BGM|bgm|管弦乐|交响乐|弦乐铺底|燃向电音|电子配乐)")
DURATION_HEADER_RE = re.compile(r"【总时长】[：:]\s*(\d+(?:\.\d+)?)\s*(?:秒|s)", re.I)
SEGMENT_DURATION_RE = re.compile(r"【片段时长】[：:]\s*(\d+(?:\.\d+)?)\s*(?:秒|s)", re.I)
STATIC_CAMERA_RE = re.compile(r"(?:固定机位|固定镜头|机位固定|镜头固定)")
ACTIVE_CAMERA_MOVE_RE = re.compile(
    r"(?:急速前推|急推|骤推|缓推|极慢前推|后拉|急退拉|拉远|侧跟|斜侧跟|滞后急追|贴物伴飞|弧绕|环绕|横甩|甩镜|上摇|下摇|摇移)"
)
FORBIDDEN_CAMERA_RE = re.compile(r"(?:360\s*[°度]|整圈环绕|原地转圈环绕)")
DIALOGUE_TIMING_RE = re.compile(
    r"^(\d+(?:\.\d+)?)\s*(?:秒|s)?\s*[—–\-~～至到]\s*(\d+(?:\.\d+)?)\s*(?:秒|s)\s+([^\s（(：:「『“\"【\[]+?)\s*(?:[（(]([^）)]*)[）)])?\s*[：:]\s*[“\"「『]([^”\"」』]+)[”\"」』]",
    re.I,
)
SPOKEN_CHAR_RE = re.compile(r"[\u4e00-\u9fffA-Za-z0-9]")
CROSS_SHOT_CUE_RE = re.compile(r"(?:延续|跨镜)")
TAIL_BLOCKING_REF_RE = re.compile(r"(?:尾帧|站位|同框|不作\s*0?\s*秒?首帧|不做\s*0?\s*秒?首帧|切景别)")
LOCKED_FIRST_FRAME_RE = re.compile(r"(?:锁作首帧|锁首帧|作为\s*0\s*秒首帧|锁为首帧|首帧同镜续演)")
STRONG_CUT_SHOT1_RE = re.compile(
    r"(?:特写|微距|过肩|反打|单人近景|单人中近景|单人特写|局部|手部|75\s*mm|85\s*mm|100\s*mm|135\s*mm)",
    re.I,
)
WIDE_MULTI_SHOT1_RE = re.compile(r"(?:中景|中全景|全景|双人|三人|多人|同框|拉宽)")


def _check_shot_dialogues(
    dial_block: str,
    shot_index: int,
    shot: dict,
    speaking_characters: list[str],
    errors: list[str],
    warnings: list[str],
) -> None:
    s_start, s_end = shot.get("start"), shot.get("end")
    title = shot.get("title", "")
    for d_raw in dial_block.splitlines():
        d_line = d_raw.strip()
        if not d_line:
            continue
        m_sp = DIALOGUE_SPEAKER_RE.match(d_line)
        if m_sp:
            sp = m_sp.group(1).strip()
            if sp and sp not in speaking_characters:
                speaking_characters.append(sp)
        m_tm = DIALOGUE_TIMING_RE.match(d_line)
        if not m_tm:
            continue
        d_start = float(m_tm.group(1))
        d_end = float(m_tm.group(2))
        meta = m_tm.group(4) or ""
        spoken = m_tm.group(5) or ""
        if d_end <= d_start:
            errors.append(
                f"第 {shot_index} 镜《{title}》台词结束秒数须大于起始秒数：{d_start:g}—{d_end:g}秒"
            )
            continue
        if s_start is not None and d_start < s_start - 0.15:
            errors.append(
                f"第 {shot_index} 镜《{title}》台词起始时间 {d_start:g}秒早于本镜起点 {s_start:g}秒"
            )
        if s_end is not None and d_end > s_end + 0.15 and not CROSS_SHOT_CUE_RE.search(meta):
            errors.append(
                f"第 {shot_index} 镜《{title}》台词结束时间 {d_end:g}秒超出本镜终点 {s_end:g}秒，"
                "易导致口型截断或错位（请按句拆入对应镜，或在括号内明确标注跨镜延续）"
            )
        d_dur = d_end - d_start
        char_count = len(SPOKEN_CHAR_RE.findall(spoken))
        if char_count >= 8 and d_dur > 0:
            cps = char_count / d_dur
            if cps > 6.8:
                warnings.append(
                    f"第 {shot_index} 镜《{title}》台词约 {char_count} 字挤在 {d_dur:g}秒内"
                    f"（约 {cps:.1f} 字/秒，偏快），易导致抢词或口型抽搐，建议放宽镜长或精简台词"
                )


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
    allow_shared_asset: bool = False,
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

    # 3. Reference asset binding rules (merged into ━━━━━━━━━━ 场景与资产 ━━━━━━━━━━)
    timeline_idx = text.find("━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━")
    if "【参考素材绑定】" in text:
        errors.append(
            "已取消顶部独立的【参考素材绑定】栏目，请直接将 @... 资产合并绑定在【场景与资产】对应条目中"
        )

    global_block = _extract_block(
        text,
        "━━━━━━━━━━ 全局设定 ━━━━━━━━━━",
        ("━━━━━━━━━━ 场景与资产 ━━━━━━━━━━", "━━━━━━━━━━ 片段设定 ━━━━━━━━━━", "━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━"),
    )
    if global_block and "【参考素材绑定】" not in global_block:
        global_tags = ASSET_TAG_RE.findall(global_block)
        if global_tags:
            unique_g = "、".join(dict.fromkeys(global_tags))
            errors.append(
                f"【全局设定】区域禁止出现资产索引（{unique_g}），请统一绑定在【场景与资产】对应条目中"
            )

    asset_block = _extract_block(
        text,
        "━━━━━━━━━━ 场景与资产 ━━━━━━━━━━",
        ("━━━━━━━━━━ 片段设定 ━━━━━━━━━━", "━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━"),
    )
    asset_lines = 0
    asset_tag_count = 0
    asset_raw_lines: list[str] = []
    untagged_asset_lines: list[tuple[int, str]] = []
    current_sub = ""
    role_visual_counts: dict[str, int] = {}
    scene_visual_tags: set[str] = set()
    other_visual_tags: set[str] = set()
    other_ref_lines: list[str] = []
    if asset_block:
        for line_no, raw_line in enumerate(asset_block.splitlines(), 1):
            line = raw_line.strip()
            if not line:
                continue
            asset_raw_lines.append(line)
            if ASSET_SUBHEADING_RE.match(line):
                current_sub = line
                continue
            tags = ASSET_TAG_RE.findall(line)
            if not tags:
                untagged_asset_lines.append((line_no, line))
                continue
            asset_lines += 1
            asset_tag_count += len(tags)
            visual_tags = [t for t in tags if not VOICE_ASSET_RE.search(t)]
            if "角色设定" in current_sub and "群体" not in current_sub:
                for vt in visual_tags:
                    role_visual_counts[vt] = role_visual_counts.get(vt, 0) + 1
            elif "场景设定" in current_sub:
                scene_visual_tags.update(visual_tags)
            elif "其他参考素材" in current_sub:
                other_visual_tags.update(visual_tags)
                other_ref_lines.append(line)
            if NUMERIC_ASSET_RE.search(line):
                errors.append(f"【场景与资产】第{line_no}行使用了纯数字编号（如@图1），请改为语义化名称：{line}")
            if len(tags) > 2:
                errors.append(
                    f"【场景与资产】第{line_no}行包含 {len(tags)} 项资产，每个主体须独占一行（仅允许同一角色同行附带1项音色资产）：{line}"
                )
            elif len(tags) == 2:
                voice_tags = [t for t in tags if VOICE_ASSET_RE.search(t)]
                if len(voice_tags) != 1:
                    errors.append(
                        f"【场景与资产】第{line_no}行包含多项同类型资产，须每项主体独占一行（仅允许同一角色同行带人物资产+音色资产）：{line}"
                    )
        if asset_tag_count > 0 and untagged_asset_lines:
            for line_no, line in untagged_asset_lines:
                errors.append(
                    f"【场景与资产】第{line_no}行条目缺少语义化 @ 资产绑定（如（@名称图））；"
                    f"多模态模式下所有列入资产栏的场景、角色、群体与道具均须带 @（若无对应资产图请勿单列，改写入逐镜正文）：{line}"
                )
        if not allow_shared_asset:
            for tag, count in role_visual_counts.items():
                if count >= 2:
                    errors.append(
                        f"【角色设定】有 {count} 个不同角色共用了同一张参考图（{tag}）；"
                        "默认须“专图专用”让每个角色各绑专属 @角色名角色图，上段尾帧/同框截图单列至【其他参考素材】（仅用户明确全员共用单图时加 --allow-shared-asset）"
                    )
            for tag in sorted(scene_visual_tags & set(role_visual_counts)):
                errors.append(
                    f"【场景与资产】场景与角色共用了同一张参考图（{tag}）；"
                    "请“专图专用”分开绑定（场景绑 @场景图、角色各自绑 @角色图，首帧/尾帧截图单列进【其他参考素材】）"
                )
            for tag in sorted(other_visual_tags & (scene_visual_tags | set(role_visual_counts))):
                errors.append(
                    f"【场景与资产】将【其他参考素材】中的“{tag}”重复套用到了角色/场景条目；"
                    "尾帧/同框图请单独保留在【其他参考素材】，角色与场景各自绑定专属 @名称图"
                )

    segment_block = _extract_block(
        text,
        "━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
        ("━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━",),
    )
    if segment_block:
        seg_tags = ASSET_TAG_RE.findall(segment_block)
        if seg_tags:
            unique_s = "、".join(dict.fromkeys(seg_tags))
            errors.append(
                f"【片段设定】禁止出现资产索引（{unique_s}），请仅在【场景与资产】绑定一次并直呼名称"
            )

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
    m_seg_dur = SEGMENT_DURATION_RE.search(text)
    if m_seg_dur and target_duration is not None:
        seg_dur = float(m_seg_dur.group(1))
        if abs(seg_dur - target_duration) > 0.05:
            errors.append(f"【片段时长】为 {seg_dur:g}秒，与【总时长】/目标时长 {target_duration:g}秒不一致")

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

    # 6. Per-shot timeline @-tag ban, speaker extraction, static-camera ratio, audio & pink-elephant / BGM checks
    speaking_characters: list[str] = []
    static_shot_count = 0
    for i, shot in enumerate(shots, 1):
        shot_full = shot["heading"] + "\n" + "\n".join(shot["lines"])
        shot_tags = ASSET_TAG_RE.findall(shot_full)
        if shot_tags:
            unique_tags = "、".join(dict.fromkeys(shot_tags))
            errors.append(
                f"第 {i} 镜《{shot['title']}》逐镜时间戳内禁止出现资产索引（{unique_tags}），请仅在【场景与资产】绑定一次并直呼名称"
            )
        body = "\n".join(shot["lines"])
        visual_part = body
        for cut_marker in ("【台词】", "【声音】", "【音效】"):
            pos = visual_part.find(cut_marker)
            if pos != -1:
                visual_part = visual_part[:pos]
        m_forbid_cam = FORBIDDEN_CAMERA_RE.search(visual_part)
        if m_forbid_cam:
            warnings.append(
                f"第 {i} 镜《{shot['title']}》含高崩坏风险运镜“{m_forbid_cam.group(0)}”，建议改为 45°–120° 弧绕防背面崩脸"
            )
        has_static = bool(STATIC_CAMERA_RE.search(visual_part))
        has_active_move = bool(ACTIVE_CAMERA_MOVE_RE.search(visual_part))
        if has_static and has_active_move:
            warnings.append(
                f"第 {i} 镜《{shot['title']}》同时出现固定机位与主动运镜词，请明确唯一主运镜避免机位指令冲突"
            )
        elif has_static:
            static_shot_count += 1
        if "【台词】" in body:
            dial_block = _extract_block(body, "【台词】", ("【声音】", "【音效】"))
            _check_shot_dialogues(dial_block, i, shot, speaking_characters, errors, warnings)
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

    # 6b. Speaking character voice-asset binding check (when multimodal @ assets are used)
    if asset_tag_count > 0 and speaking_characters:
        all_voice_tags = [t for t in ASSET_TAG_RE.findall(asset_block) if VOICE_ASSET_RE.search(t)]
        for speaker in speaking_characters:
            has_voice = any(speaker in vt for vt in all_voice_tags)
            if not has_voice:
                for a_line in asset_raw_lines:
                    if speaker in a_line and any(VOICE_ASSET_RE.search(t) for t in ASSET_TAG_RE.findall(a_line)):
                        has_voice = True
                        break
            if not has_voice:
                errors.append(
                    f"角色“{speaker}”在本段有台词，请在【角色设定】其人物资产后追加音色资产绑定（如（@{speaker}音色）），防止遗漏绑定"
                )

    # 6c. Over-static multi-shot pacing warning (>=5 shots with >=65% static camera)
    static_ratio = round(static_shot_count / len(shots), 3) if shots else 0.0
    if len(shots) >= 5 and "一镜到底" not in text and static_ratio >= 0.65:
        warnings.append(
            f"多镜头片段固定机位占比偏高（{static_shot_count}/{len(shots)} 镜，{static_ratio:.0%}），易导致画面发平；"
            "请复核揭秘、震惊、蓄势、触发、爆发或尾镜钩子是否可改为单一主运镜（如缓推、骤推、侧跟、后拉或小幅弧绕）"
        )

    # 6d. Tail/blocking reference first-frame snapback risk warning
    has_nonlocked_tail_ref = any(
        TAIL_BLOCKING_REF_RE.search(rl) and not LOCKED_FIRST_FRAME_RE.search(rl)
        for rl in other_ref_lines
    )
    if has_nonlocked_tail_ref and shots:
        first_body = "\n".join(shots[0]["lines"])
        first_visual = first_body
        for cut_marker in ("【台词】", "【声音】", "【音效】"):
            pos = first_visual.find(cut_marker)
            if pos != -1:
                first_visual = first_visual[:pos]
        if WIDE_MULTI_SHOT1_RE.search(first_visual) and not STRONG_CUT_SHOT1_RE.search(first_visual):
            warnings.append(
                "【其他参考素材】挂入尾帧/站位参考图且不作0秒首帧，但第 1 镜仍偏同框中全景（易被模型直接吸附成 0 秒首帧）；"
                "建议 0 秒直接切 75–85mm 局部/单人特写或反打过肩彻底拉开构图，或移除该尾帧参考"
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
            "static_shot_count": static_shot_count,
            "static_shot_ratio": static_ratio,
            "asset_binding_lines": asset_lines,
            "asset_binding_tags": asset_tag_count,
            "speaking_characters": speaking_characters,
        },
    }


def lint_compact_prompt_text(
    text: str,
    expected_duration: float | None = None,
    required_dialogues: list[str] | None = None,
    allow_bgm: bool = False,
    relative_timing: bool = False,
    allow_shared_asset: bool = False,
) -> dict:
    """Fast deterministic linter for Compact Patch Mode (3-8s external-footage short cutaway/bridge prompts)."""
    errors: list[str] = []
    warnings: list[str] = []

    if not text or not text.strip():
        return {"ok": False, "errors": ["提示词正文为空"], "warnings": [], "stats": {}}

    for section in COMPACT_REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"短补镜极简档缺少必需栏目：{section}")

    for leak in BACKSTAGE_LEAKS:
        if leak in text:
            errors.append(f"检测到后台/后期操作词泄漏进投喂正文：{leak}")
    for ph in UNFILLED_PLACEHOLDERS:
        if ph in text:
            errors.append(f"检测到未清理的模板占位符：{ph}")

    lock_block = _extract_block(text, "【画面锁底】", ("【资产绑定】", "【镜头正文】", "【声音与底线】"))
    if lock_block:
        lock_tags = ASSET_TAG_RE.findall(lock_block)
        if lock_tags:
            errors.append(
                f"【画面锁底】禁止出现资产索引（{'、'.join(dict.fromkeys(lock_tags))}），请统一绑定在【资产绑定】中"
            )

    asset_block = _extract_block(text, "【资产绑定】", ("【镜头正文】", "【声音与底线】"))
    asset_lines = 0
    asset_tag_count = 0
    asset_raw_lines: list[str] = []
    untagged_asset_lines: list[tuple[int, str]] = []
    compact_visual_counts: dict[str, int] = {}
    if asset_block:
        for line_no, raw_line in enumerate(asset_block.splitlines(), 1):
            line = raw_line.strip()
            if not line:
                continue
            asset_raw_lines.append(line)
            if ASSET_SUBHEADING_RE.match(line):
                continue
            tags = ASSET_TAG_RE.findall(line)
            if not tags:
                untagged_asset_lines.append((line_no, line))
                continue
            asset_lines += 1
            asset_tag_count += len(tags)
            for vt in (t for t in tags if not VOICE_ASSET_RE.search(t)):
                compact_visual_counts[vt] = compact_visual_counts.get(vt, 0) + 1
            if NUMERIC_ASSET_RE.search(line):
                errors.append(f"【资产绑定】第{line_no}行使用了纯数字编号（如@图1），请改为语义化名称：{line}")
            if len(tags) > 2:
                errors.append(
                    f"【资产绑定】第{line_no}行包含 {len(tags)} 项资产，每主体须独占一行（仅允许同一角色同行附带1项音色资产）：{line}"
                )
            elif len(tags) == 2:
                voice_tags = [t for t in tags if VOICE_ASSET_RE.search(t)]
                if len(voice_tags) != 1:
                    errors.append(
                        f"【资产绑定】第{line_no}行包含多项同类型资产，须每主体独占一行（仅允许同一角色同行带人物资产+音色资产）：{line}"
                    )
        if asset_tag_count > 0 and untagged_asset_lines:
            for line_no, line in untagged_asset_lines:
                errors.append(
                    f"【资产绑定】第{line_no}行条目缺少语义化 @ 资产绑定（如（@名称图））；"
                    f"多模态模式下所有列入【资产绑定】的场景、角色、道具与参考帧均须带 @：{line}"
                )
        if not allow_shared_asset:
            for tag, count in compact_visual_counts.items():
                if count >= 2:
                    errors.append(
                        f"【资产绑定】有 {count} 条资产共用了同一张参考图（{tag}）；"
                        "默认须“专图专用”各绑各图，外片参考帧单独占一行（仅用户明确全员共用单图时加 --allow-shared-asset）"
                    )

    m_dur = COMPACT_DURATION_RE.search(text)
    header_duration = float(m_dur.group(1)) if m_dur else None
    if expected_duration is not None and header_duration is not None:
        if abs(header_duration - expected_duration) > 0.05:
            errors.append(f"【画幅与时长】标注为 {header_duration:g}秒，与预期 {expected_duration:g}秒不符")
    target_duration = expected_duration if expected_duration is not None else header_duration

    shot_block = _extract_block(text, "【镜头正文】", ("【声音与底线】",))
    shots = []
    current = None
    for raw_line in shot_block.splitlines():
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
        errors.append("【镜头正文】未解析到规范镜头标题（如 ——0—4秒：【镜头名】）")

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
        last_end = shots[-1]["end"]
        if target_duration is not None and last_end is not None and abs(last_end - target_duration) > 0.05:
            errors.append(f"末镜结束于 {last_end:g}秒，与总时长 {target_duration:g}秒不闭合")

    speaking_characters: list[str] = []
    if shot_block:
        body_tags = ASSET_TAG_RE.findall(shot_block)
        if body_tags:
            unique_tags = "、".join(dict.fromkeys(body_tags))
            errors.append(
                f"【镜头正文】逐镜时间戳内禁止出现资产索引（{unique_tags}），请仅在【资产绑定】声明一次并直呼名称"
            )
    for i, shot in enumerate(shots, 1):
        body = "\n".join(shot["lines"])
        visual_part = body
        for cut_marker in ("【台词】", "【声音】", "【底线】"):
            pos = visual_part.find(cut_marker)
            if pos != -1:
                visual_part = visual_part[:pos]
        m_forbid_cam = FORBIDDEN_CAMERA_RE.search(visual_part)
        if m_forbid_cam:
            warnings.append(
                f"第 {i} 镜《{shot['title']}》含高崩坏风险运镜“{m_forbid_cam.group(0)}”，建议改为 45°–120° 弧绕防背面崩脸"
            )
        has_static = bool(STATIC_CAMERA_RE.search(visual_part))
        has_active_move = bool(ACTIVE_CAMERA_MOVE_RE.search(visual_part))
        if has_static and has_active_move:
            warnings.append(
                f"第 {i} 镜《{shot['title']}》同时出现固定机位与主动运镜词，请明确唯一主运镜避免机位指令冲突"
            )
        if "【台词】" in body:
            dial_block = _extract_block(body, "【台词】", ("【声音】", "【底线】"))
            _check_shot_dialogues(dial_block, i, shot, speaking_characters, errors, warnings)

    has_compact_tail_ref = any(
        (TAIL_BLOCKING_REF_RE.search(rl) or "参考帧" in rl or "外片" in rl)
        and not LOCKED_FIRST_FRAME_RE.search(rl)
        for rl in asset_raw_lines
    )
    if has_compact_tail_ref and shots:
        first_body = "\n".join(shots[0]["lines"])
        first_visual = first_body
        for cut_marker in ("【台词】", "【声音】", "【底线】"):
            pos = first_visual.find(cut_marker)
            if pos != -1:
                first_visual = first_visual[:pos]
        if WIDE_MULTI_SHOT1_RE.search(first_visual) and not STRONG_CUT_SHOT1_RE.search(first_visual):
            warnings.append(
                "【资产绑定】挂入外片/尾帧参考图且不作0秒首帧，但第 1 镜仍偏同框中全景（易被模型直接吸附成 0 秒首帧或跳帧）；"
                "建议 0 秒直接切 75–85mm 局部/单人特写或反打过肩彻底拉开构图，或移除该参考帧"
            )

    if asset_tag_count > 0 and speaking_characters:
        all_voice_tags = [t for t in ASSET_TAG_RE.findall(asset_block) if VOICE_ASSET_RE.search(t)]
        for speaker in speaking_characters:
            has_voice = any(speaker in vt for vt in all_voice_tags)
            if not has_voice:
                for a_line in asset_raw_lines:
                    if speaker in a_line and any(VOICE_ASSET_RE.search(t) for t in ASSET_TAG_RE.findall(a_line)):
                        has_voice = True
                        break
            if not has_voice:
                errors.append(
                    f"角色“{speaker}”在本段有台词，请在【资产绑定】其人物资产后追加音色资产绑定（如（@{speaker}音色）），防止遗漏绑定"
                )

    footer_block = _extract_block(text, "【声音与底线】", ())
    if footer_block:
        footer_tags = ASSET_TAG_RE.findall(footer_block)
        if footer_tags:
            errors.append(f"【声音与底线】禁止出现资产索引（{'、'.join(dict.fromkeys(footer_tags))}）")
        audio_part = _extract_block(footer_block, "【声音】", ("【底线】",)) or footer_block
        m_pe = PINK_ELEPHANT_AUDIO_RE.search(audio_part)
        if m_pe:
            errors.append(
                f"【声音与底线】含防误画禁词“{m_pe.group(0)}”，请改为正向实景声或“环境极静”"
            )
        if not allow_bgm:
            baseline_part = _extract_block(footer_block, "【底线】", ()) or footer_block
            if "无背景音乐" not in baseline_part or "无配乐" not in baseline_part:
                errors.append("默认无配乐模式下，【声音与底线】必须包含“无背景音乐”与“无配乐”")
            audio_only = _extract_block(footer_block, "【声音】", ("【底线】",))
            if audio_only:
                m_bgm = BGM_AUDIO_RE.search(audio_only)
                if m_bgm:
                    errors.append(f"【声音】出现配乐词“{m_bgm.group(0)}”，默认无配乐模式禁写配乐")

    for line in required_dialogues or []:
        if line and line not in text:
            errors.append(f"正文遗漏必需原台词：{line}")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "mode": "compact",
            "duration_seconds": target_duration,
            "shot_count": len(shots),
            "asset_binding_lines": asset_lines,
            "asset_binding_tags": asset_tag_count,
            "speaking_characters": speaking_characters,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="0.2s deterministic linter for single-track video prompts.")
    parser.add_argument("prompt_file", help="Path to prompt text file (or '-' for stdin).")
    parser.add_argument("--duration", type=float, default=None, help="Expected total duration in seconds.")
    parser.add_argument("--dialogue", action="append", default=[], help="Required verbatim dialogue line (repeatable).")
    parser.add_argument("--allow-bgm", action="store_true", help="Allow music/BGM cues when explicitly requested.")
    parser.add_argument("--relative", action="store_true", help="Allow relative headings without explicit timestamps.")
    parser.add_argument("--compact", action="store_true", help="Validate Compact Patch Mode (3-8s external-footage short cutaway/bridge).")
    parser.add_argument("--allow-shared-asset", action="store_true", help="Allow multiple characters/scenes to share one visual @asset image when explicitly requested.")
    args = parser.parse_args(argv)

    if args.prompt_file == "-":
        content = sys.stdin.read()
    else:
        content = Path(args.prompt_file).read_text(encoding="utf-8-sig")

    linter = lint_compact_prompt_text if args.compact else lint_prompt_text
    result = linter(
        content,
        expected_duration=args.duration,
        required_dialogues=args.dialogue,
        allow_bgm=args.allow_bgm,
        relative_timing=args.relative,
        allow_shared_asset=args.allow_shared_asset,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
