"""Tests for fast deterministic prompt linter (scripts/lint_prompt.py)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lint_prompt as lp


VALID_PROMPT = """【项目名称】：雨巷断箭
【总时长】：10秒
【画幅比例】：16:9
【镜头组织】：多镜头剪辑

━━━━━━━━━━ 全局设定 ━━━━━━━━━━

【全局基调设定】
国风风格化3D，冷暗雨夜高对比写实质感。

【画面底线约束】
人物容貌、长剑归属与冷暗光向跨镜一致；单镜仅执行一种主运镜。无背景音乐，无配乐，无字幕，无水印。

━━━━━━━━━━ 场景与资产 ━━━━━━━━━━

【场景设定】
暴雨夜青石板古巷（@暗夜古巷图）：湿润窄巷与左侧暖黄灯笼。

【角色设定】
林恩（@林恩设定图）（@林恩音色）：黑衣剑客，手持冷钢直剑，音色低沉冷峻。

━━━━━━━━━━ 片段设定 ━━━━━━━━━━

【片段时长】：10秒
【起始状态】：雨夜古巷林恩立于积水处，三支血箭迎面袭来。
【结束状态】：林恩横斩劈碎血箭并收剑定格。

━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━

——0—3.5秒：【雨巷三红】

低位过肩中全景，固定机位。林恩右脚沉踏积水，右手扣紧剑柄。

【台词】
0.5—2.5秒 林恩（低沉冷峻，画内对白）：“来得正好。”

【声音】
倾盆暴雨拍打青石积水，三支血箭尖啸逼近，林恩靴底踏水脆响。

——3.5—7.0秒：【拔剑横斩】

斜前侧中景，固定机位。林恩拧腰掣剑横斩，冷白剑风切开密雨劈碎血箭。

【声音】
长剑出鞘清亮长吟，钢锋咬碎硬骨的清脆爆裂声。

——7.0—10.0秒：【横剑余威】

中全景缓拉微退。林恩横剑急刹定住，暗红碎骨砸落青石积水。

【声音】
湿靴急刹擦过青石短促水声，碎骨弹落积水叮当声，绵密雨声重回古巷。
"""


class LintPromptTests(unittest.TestCase):
    def test_valid_single_track_prompt_passes(self):
        res = lp.lint_prompt_text(VALID_PROMPT, expected_duration=10, required_dialogues=["来得正好。"])
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["stats"]["shot_count"], 3)
        self.assertEqual(res["stats"]["asset_binding_lines"], 2)
        self.assertEqual(res["stats"]["asset_binding_tags"], 3)
        self.assertEqual(res["stats"]["speaking_characters"], ["林恩"])

    def test_blocks_numeric_asset_and_multi_same_type_same_line(self):
        bad = VALID_PROMPT.replace(
            "暴雨夜青石板古巷（@暗夜古巷图）：湿润窄巷与左侧暖黄灯笼。",
            "暴雨夜青石板古巷（@图1）（@暗夜古巷图）：湿润窄巷与左侧暖黄灯笼。",
        )
        res = lp.lint_prompt_text(bad)
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("纯数字编号", joined)
        self.assertIn("每项主体独占一行", joined)

    def test_blocks_legacy_top_asset_binding_section(self):
        legacy = VALID_PROMPT.replace(
            "【全局基调设定】",
            "【参考素材绑定】\n（@林恩设定图）：锁定面容。\n\n【全局基调设定】",
        )
        res = lp.lint_prompt_text(legacy, expected_duration=10)
        self.assertFalse(res["ok"])
        self.assertIn("已取消顶部独立的【参考素材绑定】", "\n".join(res["errors"]))

    def test_blocks_missing_voice_asset_for_speaking_character(self):
        missing_voice = VALID_PROMPT.replace(
            "林恩（@林恩设定图）（@林恩音色）",
            "林恩（@林恩设定图）",
        )
        res = lp.lint_prompt_text(missing_voice, expected_duration=10)
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("林恩", joined)
        self.assertIn("追加音色资产绑定", joined)

    def test_blocks_timing_gap_and_duration_mismatch(self):
        bad = VALID_PROMPT.replace("——3.5—7.0秒：", "——4.0—7.0秒：").replace("——7.0—10.0秒：", "——7.0—9.0秒：")
        res = lp.lint_prompt_text(bad, expected_duration=10)
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("时间不连续", joined)
        self.assertIn("不闭合", joined)

    def test_blocks_pink_elephant_and_bgm_and_missing_audio(self):
        bad = VALID_PROMPT.replace(
            "长剑出鞘清亮长吟，钢锋咬碎硬骨的清脆爆裂声。",
            "无新增脚步声，宏大交响乐背景音乐响起。",
        )
        res = lp.lint_prompt_text(bad)
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("防误画禁词", joined)
        self.assertIn("配乐词", joined)

        no_audio = VALID_PROMPT.replace("【声音】\n湿靴急刹擦过青石短促水声，碎骨弹落积水叮当声，绵密雨声重回古巷。", "")
        res2 = lp.lint_prompt_text(no_audio)
        self.assertFalse(res2["ok"])
        self.assertIn("缺少独立的【声音】", "\n".join(res2["errors"]))

    def test_blocks_backstage_leak_placeholder_and_missing_dialogue(self):
        bad = VALID_PROMPT + "\n【动态元素复核】\n[填写名称]\n"
        res = lp.lint_prompt_text(bad, required_dialogues=["根本不在正文里的台词"])
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("后台/后期操作词泄漏", joined)
        self.assertIn("模板占位符", joined)
        self.assertIn("遗漏必需原台词", joined)

    def test_warns_on_long_bundled_shots_and_low_shot_count(self):
        long_prompt = (
            VALID_PROMPT.replace("【总时长】：10秒", "【总时长】：24秒")
            .replace("【片段时长】：10秒", "【片段时长】：24秒")
            .replace("——0—3.5秒：", "——0—8秒：")
            .replace("——3.5—7.0秒：", "——8—16秒：")
            .replace("——7.0—10.0秒：", "——16—24秒：")
        )
        res = lp.lint_prompt_text(long_prompt, expected_duration=24)
        self.assertTrue(res["ok"], res)
        joined_w = "\n".join(res["warnings"])
        self.assertIn("打包塞一镜", joined_w)
        self.assertIn("仅排了 3 镜", joined_w)

    def test_blocks_repeated_asset_tags_in_segment_and_timeline(self):
        bad_timeline = VALID_PROMPT.replace(
            "林恩右脚沉踏积水",
            "林恩（@林恩设定图）右脚沉踏积水，青石板古巷（@暗夜古巷图）雨幕倾泻",
        )
        res_t = lp.lint_prompt_text(bad_timeline, expected_duration=10)
        self.assertFalse(res_t["ok"])
        joined_t = "\n".join(res_t["errors"])
        self.assertIn("逐镜时间戳内禁止出现资产索引", joined_t)
        self.assertIn("@林恩设定图", joined_t)
        self.assertIn("@暗夜古巷图", joined_t)

        bad_seg = VALID_PROMPT.replace(
            "【起始状态】：雨夜古巷林恩立于积水处，三支血箭迎面袭来。",
            "【起始状态】：雨夜古巷（@暗夜古巷图）林恩（@林恩设定图）立于积水处，三支血箭迎面袭来。",
        )
        res_s = lp.lint_prompt_text(bad_seg, expected_duration=10)
        self.assertFalse(res_s["ok"])
        joined_s = "\n".join(res_s["errors"])
        self.assertIn("【片段设定】禁止出现资产索引", joined_s)
        self.assertIn("@暗夜古巷图", joined_s)

    def test_allow_bgm_flag_permits_music(self):
        bgm_prompt = VALID_PROMPT.replace(
            "无背景音乐，无配乐，无字幕，无水印。", "无字幕，无水印。"
        ).replace(
            "长剑出鞘清亮长吟，钢锋咬碎硬骨的清脆爆裂声。",
            "长剑出鞘清亮长吟，低沉配乐随斩击瞬间拉起。",
        )
        res = lp.lint_prompt_text(bgm_prompt, allow_bgm=True)
        self.assertTrue(res["ok"], res)

    def test_compact_patch_mode_passes_and_catches_violations(self):
        valid_compact = """【画幅与时长】：9:16｜4秒（连续单镜）
【资产绑定】
老屋客厅（@老屋客厅图）：偏暖黄室内柔光与虚化花布沙发。
林晚（@林晚造型图）（@林晚音色）：黑发低马尾、深藏青外套。
【镜头正文】
——0—4秒：【冷眸前压特写】
9:16 85 mm 长焦脸部特写，固定机位微仰角。林晚居画中偏左面向画右下方，目光沉下半分，唇角轻抿，肩颈前压半寸。
【台词】
1.0—2.8秒 林晚（低冷克制，画内对白）：“你躲了三年。”
【声音与底线】
【声音】老屋沉闷极静，棉外套微倾带出轻不可闻的布料摩擦声，低冷女声压下来。
【底线】面容、碎发与偏暖光向一致；固定机位不跳轴。无背景音乐，无配乐，无字幕，无水印。
"""
        ok_res = lp.lint_compact_prompt_text(valid_compact, expected_duration=4, required_dialogues=["你躲了三年。"])
        self.assertTrue(ok_res["ok"], ok_res)
        self.assertEqual(ok_res["stats"]["mode"], "compact")
        self.assertEqual(ok_res["stats"]["speaking_characters"], ["林晚"])

        bad_compact = valid_compact.replace("（@林晚音色）", "").replace(
            "林晚居画中偏左", "林晚（@林晚造型图）居画中偏左"
        ).replace("无背景音乐，无配乐，", "")
        bad_res = lp.lint_compact_prompt_text(bad_compact, expected_duration=4)
        self.assertFalse(bad_res["ok"])
        joined = "\n".join(bad_res["errors"])
        self.assertIn("追加音色资产绑定", joined)
        self.assertIn("逐镜时间戳内禁止出现资产索引", joined)
        self.assertIn("无背景音乐", joined)

    def test_dialogue_bounds_error_and_speech_rate_warning(self):
        out_of_bounds = VALID_PROMPT.replace(
            '0.5—2.5秒 林恩（低沉冷峻，画内对白）：“来得正好。”',
            '0.5—5.2秒 林恩（低沉冷峻，画内对白）：“来得正好。”',
        )
        res_oob = lp.lint_prompt_text(out_of_bounds, expected_duration=10)
        self.assertFalse(res_oob["ok"])
        self.assertIn("超出本镜终点", "\n".join(res_oob["errors"]))

        explicit_cross = VALID_PROMPT.replace(
            '0.5—2.5秒 林恩（低沉冷峻，画内对白）：“来得正好。”',
            '0.5—5.2秒 林恩（低沉冷峻，3.5秒切镜后延续为同场画外对白）：“来得正好。”',
        )
        res_cross = lp.lint_prompt_text(explicit_cross, expected_duration=10)
        self.assertTrue(res_cross["ok"], res_cross)

        rushed = VALID_PROMPT.replace(
            '0.5—2.5秒 林恩（低沉冷峻，画内对白）：“来得正好。”',
            '0.5—2.5秒 林恩（低沉冷峻，画内对白）：“你们三个不长眼的家伙居然敢在暴雨夜追到这里找死！”',
        )
        res_fast = lp.lint_prompt_text(rushed, expected_duration=10)
        self.assertTrue(res_fast["ok"], res_fast)
        self.assertIn("字/秒，偏快", "\n".join(res_fast["warnings"]))

    def test_catches_segment_duration_mismatch_seconds_s_unit_and_bad_camera_moves(self):
        seg_mismatch = VALID_PROMPT.replace("【片段时长】：10秒", "【片段时长】：15秒")
        res_seg = lp.lint_prompt_text(seg_mismatch, expected_duration=10)
        self.assertFalse(res_seg["ok"])
        self.assertIn("【片段时长】", "\n".join(res_seg["errors"]))

        s_unit_missing_voice = (
            VALID_PROMPT.replace("林恩（@林恩设定图）（@林恩音色）", "林恩（@林恩设定图）")
            .replace("0.5—2.5秒 林恩（低沉冷峻，画内对白）：“来得正好。”", "0.5-2.5s 林恩（低沉冷峻，画内对白）：『来得正好。』")
        )
        res_s = lp.lint_prompt_text(s_unit_missing_voice, expected_duration=10)
        self.assertFalse(res_s["ok"])
        self.assertIn("追加音色资产绑定", "\n".join(res_s["errors"]))

        bad_cam = VALID_PROMPT.replace(
            "中全景缓拉微退。",
            "固定机位并360度环绕急速前推。",
        )
        res_cam = lp.lint_prompt_text(bad_cam, expected_duration=10)
        self.assertTrue(res_cam["ok"], res_cam)
        joined_w = "\n".join(res_cam["warnings"])
        self.assertIn("360度", joined_w)
        self.assertIn("同时出现固定机位与主动运镜词", joined_w)

    def test_warns_on_over_static_multi_shot_pacing(self):
        drama_text = (ROOT / "examples/sd-single-track-drama-v9.8.txt").read_text(encoding="utf-8")
        all_static = drama_text.replace(
            "略带微仰视角度（承接下方仰望视线），机位随林晚俯身压近极慢前推。",
            "固定机位，略带微仰视角度（承接下方仰望视线）。",
        ).replace(
            "踩周沉双手合拢贴面的动作切点自然切回双人关系，机位极慢后拉微升，逐步带出老屋泛黄旧墙与暗红花布沙发的压抑留白。",
            "固定机位，踩周沉双手合拢贴面的动作切点自然切回双人关系。",
        )
        res = lp.lint_prompt_text(all_static, expected_duration=15)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["stats"]["static_shot_count"], 5)
        self.assertIn("固定机位占比偏高", "\n".join(res["warnings"]))

    def test_bundled_single_track_examples_pass_linter(self):
        combat_text = (ROOT / "examples/sd-single-track-combat-v9.5.txt").read_text(encoding="utf-8")
        res_c = lp.lint_prompt_text(combat_text, expected_duration=15, required_dialogues=["太慢了。"])
        self.assertTrue(res_c["ok"], res_c)
        self.assertEqual(res_c["warnings"], [], res_c)

        drama_text = (ROOT / "examples/sd-single-track-drama-v9.8.txt").read_text(encoding="utf-8")
        res_d = lp.lint_prompt_text(
            drama_text,
            expected_duration=15,
            required_dialogues=["你躲了三年，就为了今天让我看这个？", "我没得选，林晚。", "那你现在跪着干什么。"],
        )
        self.assertTrue(res_d["ok"], res_d)
        self.assertEqual(res_d["warnings"], [], res_d)
        self.assertEqual(res_d["stats"]["static_shot_count"], 3)
        self.assertEqual(res_d["stats"]["speaking_characters"], ["林晚", "周沉"])


if __name__ == "__main__":
    unittest.main()
