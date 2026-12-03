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

【参考素材绑定】
（@林恩设定图）：锁定黑衣剑客林恩的面容与黑衣剑客服饰；
（@暗夜古巷图）：锁定青石板湿润窄巷与左侧暖黄灯笼。

【全局基调设定】
国风风格化3D，冷暗雨夜高对比写实质感。

【画面底线约束】
人物容貌、长剑归属与冷暗光向跨镜一致；单镜仅执行一种主运镜。无背景音乐，无配乐，无字幕，无水印。

━━━━━━━━━━ 场景与资产 ━━━━━━━━━━

【场景设定】
暴雨夜青石板古巷。

【角色设定】
林恩：黑衣剑客，手持冷钢直剑。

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

    def test_blocks_numeric_asset_and_multi_asset_same_line(self):
        bad = VALID_PROMPT.replace(
            "（@林恩设定图）：锁定黑衣剑客林恩的面容与黑衣剑客服饰；\n（@暗夜古巷图）：锁定青石板湿润窄巷与左侧暖黄灯笼。",
            "（@图1）（@暗夜古巷图）：锁定人物与场景。",
        )
        res = lp.lint_prompt_text(bad)
        self.assertFalse(res["ok"])
        joined = "\n".join(res["errors"])
        self.assertIn("纯数字编号", joined)
        self.assertIn("每项资产独占一行", joined)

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

    def test_allow_bgm_flag_permits_music(self):
        bgm_prompt = VALID_PROMPT.replace(
            "无背景音乐，无配乐，无字幕，无水印。", "无字幕，无水印。"
        ).replace(
            "长剑出鞘清亮长吟，钢锋咬碎硬骨的清脆爆裂声。",
            "长剑出鞘清亮长吟，低沉配乐随斩击瞬间拉起。",
        )
        res = lp.lint_prompt_text(bgm_prompt, allow_bgm=True)
        self.assertTrue(res["ok"], res)


if __name__ == "__main__":
    unittest.main()
