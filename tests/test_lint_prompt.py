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
            "机位随周沉艰难吐字极缓微推，略带微俯视角度（延续画左上方视线压迫）。",
            "固定机位，略带微俯视角度（延续画左上方视线压迫）。",
        ).replace(
            "略带微仰视角度（承接下方仰望视线），机位随林晚俯身压近极慢前推。",
            "固定机位，略带微仰视角度（承接下方仰望视线）。",
        ).replace(
            "踩周沉双手合拢贴面的动作切点自然切回双人关系，机位极慢后拉，逐步带出老屋泛黄旧墙与暗红花布沙发的压抑留白。",
            "固定机位，踩周沉双手合拢贴面的动作切点自然切回双人关系。",
        )
        res = lp.lint_prompt_text(all_static, expected_duration=15)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["stats"]["static_shot_count"], 5)
        self.assertIn("固定机位占比偏高", "\n".join(res["warnings"]))

    def test_blocks_untagged_prop_and_allows_pure_text_to_video(self):
        untagged_prop = VALID_PROMPT.replace(
            "━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
            "【道具／武器设定】\n冷钢直剑：暗黑直刃，剑鞘带细铜纹。\n\n━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
        )
        res_bad = lp.lint_prompt_text(untagged_prop, expected_duration=10)
        self.assertFalse(res_bad["ok"])
        self.assertIn("缺少语义化 @ 资产绑定", "\n".join(res_bad["errors"]))

        tagged_prop = VALID_PROMPT.replace(
            "━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
            "【道具／武器设定】\n冷钢直剑（@冷钢直剑图）：暗黑直刃，剑鞘带细铜纹。\n\n━━━━━━━━━━ 片段设定 ━━━━━━━━━━",
        )
        res_ok = lp.lint_prompt_text(tagged_prop, expected_duration=10)
        self.assertTrue(res_ok["ok"], res_ok)

        pure_t2v = (
            VALID_PROMPT.replace("（@暗夜古巷图）", "")
            .replace("（@林恩设定图）（@林恩音色）", "")
        )
        res_t2v = lp.lint_prompt_text(pure_t2v, expected_duration=10)
        self.assertTrue(res_t2v["ok"], res_t2v)
        self.assertEqual(res_t2v["stats"]["asset_binding_tags"], 0)

    def test_external_short_patch_template_and_prop_tag_enforcement(self):
        ext_patch = """【画幅与时长】：9:16｜4秒（连续单镜｜替换坏镜）

【画面锁底】
严格继承外片截图的午后窗边暖自然光、胶片微颗粒与浅景深质感，不另起炉灶。

【资产绑定】
客厅茶几区（@外片前镜截图）：虚化玻璃茶几与浅米色沙发，仅锚定同刻影调与服化，不复现原构图。
王铁岚（@王铁岚造型图）（@王铁岚音色）：墨绿衬衫配米色针织开衫，严守外片居画左面向画右视线。
录音笔（@录音笔图）：黑色长条外壳带绿色液晶屏，平放于玻璃茶几前侧。

【镜头正文】
——0—4秒：【拇指按停录音笔微距】
9:16 85 mm 局部微距特写，固定机位。画左上方王铁岚戴金表的右手稳稳探入画中，拇指干脆按在录音笔黑色侧键上，绿屏微光随之暗下，玻璃桌面映出指节与茶杯边缘倒影。

【台词】
1.2—3.2秒 王铁岚（低冷沉稳，同场画外对白）：“录够了，收起来吧。”

【声音与底线】
【声音】室内午后极静，袖口轻擦空气后按键发出清脆咔哒一声，低冷女声紧接响起。
【底线】外片光影质感、服化金表、录音笔外观与 180° 方位一致，固定机位不复现原截图整幅构图。无背景音乐，无配乐，无字幕，无水印。
"""
        ok_res = lp.lint_compact_prompt_text(ext_patch, expected_duration=4, required_dialogues=["录够了，收起来吧。"])
        self.assertTrue(ok_res["ok"], ok_res)
        self.assertEqual(ok_res["stats"]["asset_binding_lines"], 3)
        self.assertEqual(ok_res["stats"]["asset_binding_tags"], 4)

        missing_prop_tag = ext_patch.replace("录音笔（@录音笔图）", "录音笔")
        res_no_prop = lp.lint_compact_prompt_text(missing_prop_tag, expected_duration=4)
        self.assertFalse(res_no_prop["ok"])
        self.assertIn("缺少语义化 @ 资产绑定", "\n".join(res_no_prop["errors"]))

        leaked_lock = ext_patch.replace("外片截图的午后窗边", "外片截图（@外片前镜截图）的午后窗边")
        res_lock = lp.lint_compact_prompt_text(leaked_lock, expected_duration=4)
        self.assertFalse(res_lock["ok"])
        self.assertIn("【画面锁底】禁止出现资产索引", "\n".join(res_lock["errors"]))

    def test_blocks_shared_visual_asset_across_roles_scene_and_other_refs(self):
        shared_roles = VALID_PROMPT.replace(
            "暴雨夜青石板古巷（@暗夜古巷图）：湿润窄巷与左侧暖黄灯笼。",
            "暴雨夜青石板古巷（@同框尾帧图）：湿润窄巷与左侧暖黄灯笼。",
        ).replace(
            "林恩（@林恩设定图）（@林恩音色）：黑衣剑客，手持冷钢直剑，音色低沉冷峻。",
            "林恩（@同框尾帧图）（@林恩音色）：黑衣剑客，手持冷钢直剑，音色低沉冷峻。\n"
            "黑衣刺客（@同框尾帧图）：潜伏巷口的敌手。\n\n"
            "【其他参考素材】\n（@同框尾帧图）：衔接上段尾帧。",
        )
        res_bad = lp.lint_prompt_text(shared_roles, expected_duration=10)
        self.assertFalse(res_bad["ok"])
        joined = "\n".join(res_bad["errors"])
        self.assertIn("不同角色共用了同一张参考图", joined)
        self.assertIn("场景与角色共用了同一张参考图", joined)
        self.assertIn("重复套用到了角色/场景条目", joined)

        res_override = lp.lint_prompt_text(shared_roles, expected_duration=10, allow_shared_asset=True)
        self.assertTrue(res_override["ok"], res_override)

        compact_shared = """【画幅与时长】：9:16｜4秒（连续单镜）
【资产绑定】
客厅（@同框截图）：暖光客厅。
王铁岚（@同框截图）（@王铁岚音色）：草帽。
【镜头正文】
——0—4秒：【特写】
85 mm 固定机位特写，王铁岚轻抬下巴开口。
【台词】
1.0—2.2秒 王铁岚（冷淡，画内对白）：“不换。”
【声音与底线】
【声音】室内极静，清亮女声响起。
【底线】光影一致，固定机位。无背景音乐，无配乐，无字幕，无水印。
"""
        res_c_bad = lp.lint_compact_prompt_text(compact_shared, expected_duration=4)
        self.assertFalse(res_c_bad["ok"])
        self.assertIn("共用了同一张参考图", "\n".join(res_c_bad["errors"]))
        res_c_ok = lp.lint_compact_prompt_text(compact_shared, expected_duration=4, allow_shared_asset=True)
        self.assertTrue(res_c_ok["ok"], res_c_ok)

    def test_warns_tail_ref_first_frame_snapback_when_shot1_stays_medium_wide(self):
        with_tail_medium = VALID_PROMPT.replace(
            "林恩（@林恩设定图）（@林恩音色）：黑衣剑客，手持冷钢直剑，音色低沉冷峻。",
            "林恩（@林恩设定图）（@林恩音色）：黑衣剑客，手持冷钢直剑，音色低沉冷峻。\n\n"
            "【其他参考素材】\n（@上段尾帧站位图）：仅锚定相对站位与光影，不作0秒首帧。",
        ).replace(
            "低位过肩中全景，固定机位。林恩右脚沉踏积水，右手扣紧剑柄。",
            "35mm斜前方双人中景，固定机位。林恩右脚沉踏积水，右手扣紧剑柄。",
        )
        res_warn = lp.lint_prompt_text(with_tail_medium, expected_duration=10)
        self.assertTrue(res_warn["ok"], res_warn)
        self.assertTrue(any("吸附成 0 秒首帧" in w for w in res_warn["warnings"]), res_warn["warnings"])

        with_tail_closeup = with_tail_medium.replace(
            "35mm斜前方双人中景，固定机位。",
            "85mm局部手部特写，固定机位。",
        )
        res_clean = lp.lint_prompt_text(with_tail_closeup, expected_duration=10)
        self.assertTrue(res_clean["ok"], res_clean)
        self.assertFalse(any("吸附成 0 秒首帧" in w for w in res_clean["warnings"]), res_clean["warnings"])

    def test_compact_mode_warns_camera_conflict_360_and_tail_ref_snapback(self):
        bad_compact = """【画幅与时长】：9:16｜4秒（连续单镜）
【资产绑定】
客厅（@客厅场景图）：暖光客厅。
王铁岚（@王铁岚角色图）：草帽。
外片参考帧（@外片前镜截图）：仅锚定服化影调，不作0秒首帧。
【镜头正文】
——0—4秒：【错误示范】
35 mm 双人中景，固定机位并360度环绕急速前推，两人同框站立。
【声音与底线】
【声音】室内极静。
【底线】光影一致。无背景音乐，无配乐，无字幕，无水印。
"""
        res = lp.lint_compact_prompt_text(bad_compact, expected_duration=4)
        self.assertTrue(res["ok"], res)
        joined_w = "\n".join(res["warnings"])
        self.assertIn("360度", joined_w)
        self.assertIn("同时出现固定机位与主动运镜词", joined_w)
        self.assertIn("吸附成 0 秒首帧", joined_w)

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
        self.assertEqual(res_d["stats"]["static_shot_count"], 2)
        self.assertEqual(res_d["stats"]["speaking_characters"], ["林晚", "周沉"])


if __name__ == "__main__":
    unittest.main()
