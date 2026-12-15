# 全流程 v9.8.14｜人物首次出场类型库（ENT-01～06）、甜宠拉扯大类型 & 防炸卡切镜闭环

在 Codex / Antigravity 中调用 `$fengfeng-manju`，按任务调度工序。入口见 [SKILL.md](SKILL.md)，维护规则见 [维护制度](maintenance/change-control.md)，命令见 [工具接口](references/tool-interface.md)。

九宫格按需使用。Windows 双击 `启动九宫格.cmd`，macOS 运行 `9宫.command`。

## 当前版本亮点（v9.8.14）

- **新增独立「人物首次出场描写与镜头亮相库」（[`references/character-entrance-guide.md`](references/character-entrance-guide.md)）**：按全题材角色戏剧功能建立 6 大出场类型矩阵（`ENT-01` 颜值氛围、`ENT-02` 强势冲击/傲娇反差、`ENT-03` 权谋威压、`ENT-04` 破碎弱势、`ENT-05` 喜剧捧哏配角、`ENT-06` 奇观巨物），沉淀 4 条 AI 友好型出场防翻车铁律（过遮挡必切侧前方防大背影、实体导游物替代透明风、引路镜禁写画外人物防粉色大象、15s/30s 防炸卡镜数预算），并在剧本与摄影模块完成单向引用。

- **类型级扩容「甜宠 / 暧昧推拉 / 情感拉扯」＋ 通用戏路原型与微动态去站桩**：在 [`references/creation-preparation.md`](references/creation-preparation.md) 正式新增第 7 大题材类型并强化轻喜剧语法；在 [`references/drama-staging-library.md`](references/drama-staging-library.md) 新增 4 类全题材通用情感推拉与轻喜反差原型（`DRM-11`～`DRM-14`），确立**「微动态去站桩（单镜 1 条自然连贯动作，不站桩也不演多动症小品）」与「严守人设禁油腻颠覆」**双底线。
- **开场多层氛围铺陈＋全场环境联动＋AI 切镜 4 条通用防翻车红线**：在 [`references/scene-space-design.md`](references/scene-space-design.md) 补齐新场景 3.5–5 秒由外及内氛围铺陈与冲突瞬间环境物理联动（杜绝真空摄影棚感）；在 [`references/modules/camera.md`](references/modules/camera.md) 沉淀实片验证的 4 条 AI 切镜防翻车红线（先建场再怼脸、禁同轴连切跳剪、禁连贯动作半截硬切与无头扫视、禁单镜任务过载）；同步收紧 [`references/narrative-event-design.md`](references/narrative-event-design.md) 口径消除冲突。

- **剧本模块升级「漫剧剧本精修与视听锚点」**：在 [`references/narrative-event-design.md`](references/narrative-event-design.md) 唯一归属沉淀 6 条漫剧精修法则（意象引路开场、以手演戏潜台词微动作、可视化漫剧符号与转场桥、配角捧哏化、防 AI 绕家具穿帮的小幅近身博弈、闪回/冲突情绪落差视觉加码），并在 [`references/creation-preparation.md`](references/creation-preparation.md) 补齐扩写前置引用，从剧本源头解决原稿干薄、文戏干聊与走位瞬移。

- **全包旧规冲突清零＋`--compact` 质检对齐**：清理导演复查旧“六栏音效”残留、删改 `SKILL.md`/`routing.md` 旧“强走部门接力”与大段重复自述、统一“尾帧图是否进 `【其他参考素材】`”条件口径与短补镜 `3–8秒` 标准、修正内置文戏范例固定机位占比（40%）与单镜单运镜，并在 `lint_prompt.py --compact` 补齐 360° 环绕、动静冲突与首帧吸附预警。

- **发参考图必问切景别＋防 9:16 尾帧首帧吸附＋人物在场红线**：每次上传上段尾帧／站位参考图（不受同集豁免）动笔前必先确认“锁作首帧续拍 / 仅作模型站位参考并在 0 秒切景别 / 仅给助手看站位”及是否先按实图微调剧本；非锁首帧挂入实拍尾帧时，0 秒第 1 镜必须直接切 75–85mm 局部/单人特写或反打过肩（禁半档假切镜，配套 `lint_prompt.py` 自动预警）；严格守住“参考图在场人物不凭空消失、无出镜戏份闲置角色不硬塞占槽位”。

- **默认 SD 单轨高信噪比交付 + 外片短补镜固定模板（3–8秒）＋专图专用铁律**：完整单轨稿将 `@...` 语义资产直接合并绑定在 `【场景与资产】`，**多模态模式下严格“专图专用”（场景用 `@场景图`、每个角色各用专属 `@角色图`、道具用 `@道具图`、上段尾帧/同框截图单列进 `【其他参考素材】`，严禁一锅端共用同一张图）**，且所有列入资产栏的条目均强制带 `@`（有台词角色紧跟追加 `@角色名音色`，逐镜时间戳严禁出现 `@...`）；配套 0.2 秒硬质检 `scripts/lint_prompt.py`（支持 `--compact` 自动拦截漏 `@` 道具与多主体共用同图）。
- **补全五大一线实战闭环**：新增[抽卡急救与跨段救穿帮手册](references/troubleshooting-and-bridge.md)（防跳帧 5 招 + 10 大翻车诊断）、[文戏调度与真人微表演词库](references/drama-staging-library.md)（10 类高频冲突调度 + 可拍微表情替换词，配套真人年代文戏范例 [sd-single-track-drama-v9.8.txt](examples/sd-single-track-drama-v9.8.txt)）、[垫图生图联动规范](references/keyframe-prep-prompts.md)与[剧组资产记忆卡](references/project-cast-sheet.md)。
- **武戏专业库与电影级语法**：内置 **23 类 168 条招式特效库**与 **12 类 66 条打斗编排库**，配套高燃视觉构造、阵营双色纪律、冲击帧、9:16 竖屏构图与 AI 运镜防崩坏规范。打斗示范见 [sd-single-track-combat-v9.5.txt](examples/sd-single-track-combat-v9.5.txt)。

规则和文本检查不等于成片验收；拉取仓库也不等于更新本机安装。
