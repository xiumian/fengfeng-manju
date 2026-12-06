# 全流程 v9.8.6｜全题材单轨直投 & 一线实战闭环

在 Codex / Antigravity 中调用 `$fengfeng-manju`，按任务调度工序。入口见 [SKILL.md](SKILL.md)，维护规则见 [维护制度](maintenance/change-control.md)，命令见 [工具接口](references/tool-interface.md)。

九宫格按需使用。Windows 双击 `启动九宫格.cmd`，macOS 运行 `9宫.command`。

## 当前版本亮点（v9.8.6）

- **默认 SD 单轨高信噪比交付 + 短补镜极简档**：完整单轨稿将 `@...` 语义资产直接合并绑定在 `【场景与资产】`（有台词角色紧跟追加 `@角色名音色` 防漏绑，逐镜时间戳严禁出现 `@...`）；3–6 秒补镜/过渡镜支持 **Compact Patch 极简直投档** + 多平台入口速查，配套 0.2 秒硬质检 `scripts/lint_prompt.py`（支持 `--compact`）。
- **补全五大一线实战闭环**：新增[抽卡急救与跨段救穿帮手册](references/troubleshooting-and-bridge.md)（防跳帧 5 招 + 10 大翻车诊断）、[文戏调度与真人微表演词库](references/drama-staging-library.md)（10 类高频冲突调度 + 可拍微表情替换词，配套真人年代文戏范例 [sd-single-track-drama-v9.8.txt](examples/sd-single-track-drama-v9.8.txt)）、[垫图生图联动规范](references/keyframe-prep-prompts.md)与[剧组资产记忆卡](references/project-cast-sheet.md)。
- **武戏专业库与电影级语法**：内置 **23 类 168 条招式特效库**与 **12 类 66 条打斗编排库**，配套高燃视觉构造、阵营双色纪律、冲击帧、9:16 竖屏构图与 AI 运镜防崩坏规范。打斗示范见 [sd-single-track-combat-v9.5.txt](examples/sd-single-track-combat-v9.5.txt)。

规则和文本检查不等于成片验收；拉取仓库也不等于更新本机安装。
