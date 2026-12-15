# v9.8.14 — 新增独立「人物首次出场描写与镜头亮相库（ENT-01～ENT-06）」与出场防翻车铁律（2026-12-14）

- 授权记录：`authorization={explicit:true,user_request:"A"}`（确认执行方案 A：新建唯一归属人物出场库并接入剧本与摄影模块单向引用）。
- **1. 新增唯一归属文档（[`references/character-entrance-guide.md`](references/character-entrance-guide.md)）**：
  - 建立全题材通用 **6 大角色首次出场类型矩阵（`ENT-01` 颜值氛围型、`ENT-02` 强势冲击/傲娇反差型、`ENT-03` 权谋威压/上位反派型、`ENT-04` 破碎感/绝境弱势方、`ENT-05` 喜剧/捧哏功能配角、`ENT-06` 奇观巨物/高燃二阶段）**；
  - 沉淀 **4 条 AI 友好型出场防翻车铁律**：① 过遮挡（窗纱/门框/雨幕）必切侧前方拍 45° 侧颜，防穿窗硬怼大背影；② 跟踪引路镜绑定高对比实体导游物替代透明风；③ 引路空镜严禁大段描写画外人物姿态防粉色大象鬼影；④ 明确 15 秒（6–9 镜）/ 30 秒（15–18 镜、单镜≥1.1 秒）防炸卡预算及 6–7 秒电影级开场独立拆抽建议；
  - 配套 3 句主角亮相落地骨架（引路镜 → 侧前亮脸镜 → 触发眼神镜）。
- **2. 单向接线与纯文本导出登记（[`references/narrative-event-design.md`](references/narrative-event-design.md)、[`references/modules/camera.md`](references/modules/camera.md)、[`scripts/check_layered_package.py`](scripts/check_layered_package.py)、[`scripts/export_text_rules.py`](scripts/export_text_rules.py)）**：
  - 在剧本层与摄影层补齐单向引用（严守唯一归属、不建第二套默认）；同步纳入 `check_layered_package.py` 链接巡检与 `export_text_rules.py` 导出清单。
- **版本同步与验证**：升级版本元数据至 `v9.8.14`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.13` 受改动文件至 `_archive/backup-v9.8.13`；运行 `check_layered_package.py`（0 报错）与全量 Python 自动化单测（208/208 全部通过；结构与契约校验不等同实际视频成片验收）。

# v9.8.13 — 类型级扩容「甜宠／暧昧推拉」大类型、通用戏路原型、微动态去站桩与氛围／切镜防坑升级（2026-12-10）

- 授权记录：`authorization={explicit:true,user_request:"弄一下电话调整看看"}`（承接类型级扩容架构确认：“n你新增应该是添加类型不是单纯加一个情况呀”）。
- **1. 题材类型矩阵正式扩容（[`SKILL.md`](SKILL.md)、[`references/creation-preparation.md`](references/creation-preparation.md)）**：
  - 正式新增第 7 大题材类型**「甜宠 / 暧昧推拉 / 情感拉扯（古偶・现偶・仙侠通用）」**，明晰其氛围前奏、距离渐进、克制反差与严守人设底色规范；同步强化「喜剧 / 轻喜剧」类型锚点（慢静氛围 ⇄ 突发破局反差、配角现场捧哏、独立破防特写＋干净收尾全景）。
- **2. 文戏调度库按戏路类型扩容＋双边纪律（[`references/drama-staging-library.md`](references/drama-staging-library.md)）**：
  - 新增 4 类全题材通用情感推拉与轻喜反差原型：`DRM-11` 安全线试探与克制越界、`DRM-12` 口是心非与纯情破防、`DRM-13` 主角交锋＋配角现场捧哏、`DRM-14` 静谧氛围 ⇄ 突发闯入骤破（不绑死单一剧集物件）；
  - 黄金纪律由 3 条扩至 5 条，确立**「微动态去站桩，克制不过度（每镜限 1 条自然连贯小动态，既不站桩也不堆成多动症小品）」**与**「严守角色人设底线（禁为硬造撩感塞油腻轻浮拉扯）」**。
- **3. 开场多层氛围铺陈与全场环境联动（[`references/scene-space-design.md`](references/scene-space-design.md)）**：
  - 规定含氛围需求的新场景优先用 3.5–5 秒由外及内多层感官铺陈立住空气与温度，且冲突瞬间须让既有风、光斑、烟纱或遮挡物产生物理联动，杜绝中后段真空摄影棚感。
- **4. AI 分镜切镜 4 条通用防翻车底线与剧本口径对齐（[`references/modules/camera.md`](references/modules/camera.md)、[`references/narrative-event-design.md`](references/narrative-event-design.md)）**：
  - 沉淀实片拉片验证的 4 条通用防翻车红线（多人物室内戏先建场再怼脸、禁同轴同人连切跳剪、禁连贯小动作半截硬切与打量裁头拍无头躯干、禁单镜任务过载逼出废切镜）；同步在 `narrative-event-design.md` 收紧“以手演戏”克制上限与人设保护口径，消除模块间冲突。
- **版本同步与验证**：升级版本元数据至 `v9.8.13`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.12` 受改动文件至 `_archive/backup-v9.8.12`；运行 `check_layered_package.py`（0 报错）与全量 Python 自动化单测（208/208 全部通过；结构与契约校验不等同实际视频成片验收）。

# v9.8.12 — 剧本模块新增「漫剧剧本精修与视听锚点」6 条实战法则（2026-12-10）

- 授权记录：`authorization={explicit:true,user_request:"现在这样子，给skill的剧本 模块优化一下，然后我们手动调整一遍我们的剧本"}`。
- **1. 剧本模块核心升级（[`references/narrative-event-design.md`](references/narrative-event-design.md)）**：
  - 在「漫剧钩子与爽感张力」下新增唯一归属小节**「漫剧剧本精修与视听锚点（解决原稿干薄、文戏干聊与AI大走位穿帮）」**，沉淀 6 条授权内可拍精修法则（意象引路开场钩子、以手演戏潜台词微动作、漫剧可视化情绪符号与转场桥、配角捧哏化现场弹幕、防 AI 绕家具穿帮的小幅近身博弈、闪回与冲突的情绪落差加码），严守“不私改既定核心剧情、锁定原台词或结局”的权限边界。
- **2. 创作准备契约单向接线（[`references/creation-preparation.md`](references/creation-preparation.md)）**：
  - 在「扩写执行方法」补入第 7 条，明确接到短薄漫剧原稿时先在剧本层补足视听锚点再入分镜/编译，不建第二套默认。
- **版本同步与验证**：升级版本元数据至 `v9.8.12`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.11` 受改动文件至 `_archive/backup-v9.8.11`；运行 `check_layered_package.py`（0 报错）与全量 Python 自动化单测（208/208 全部通过；结构与契约校验不等同实际视频成片验收）。

# v9.8.11 — 全包 7 处历史规则冲突清零、入口去重瘦身与 `--compact` 质检对齐（2026-12-08）

- 授权记录：`authorization={explicit:true,user_request:"现在审核一下最近的skill 冲突的地方吧 / 不行的地方就给他删掉啊留着干什么"}`。
- **1. 清理 3 处高危硬冲突**：
  - **删改旧版“默认每镜六项齐全”残留**（[`references/production-specialties/director-handoff/review.md`](references/production-specialties/director-handoff/review.md)）：统一对齐默认单轨每镜独立 `【声音】` 单段声景，仅显式要求分轨才核对六项 `【音效】`；
  - **统一“尾帧/站位参考图是否进 `【其他参考素材】`”条件口径**（[`SKILL.md`](SKILL.md)、[`references/modules/assets.md`](references/modules/assets.md)）：需传模型时单列归入 `【其他参考素材】`，若确认仅给助手看站位或为防首帧吸附而不传模型则不列入，消除 v9.8.9 与 v9.8.10 措辞打架；
  - **修复内置文戏范例自违 2 条摄影红线**（[`examples/sd-single-track-drama-v9.8.txt`](examples/sd-single-track-drama-v9.8.txt)）：镜 2 改为极缓微推将固定机位占比从 60% 降至 **40%**（符合文戏 `≤50%` 上限），镜 5 将复合运镜 `极慢后拉微升` 改为纯净单主运镜 `极慢后拉`。
- **2. 清理 3 处中危口径打架与脚本盲区**：
  - **消除“默认极速直写”与旧段“强走部门接力”冲突**（[`SKILL.md`](SKILL.md)、[`references/routing.md`](references/routing.md)）：删掉旧版无条件强制部门接力句，统一明确仅在显式要求可续跑存档工程或 8 站门禁时才启用 `handoff:"departments"`；
  - **补齐 `lint_prompt.py --compact` 短补镜 3 项预警**（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）：短补镜模式同步支持 `360° 环绕`、同镜“固定机位+主动运镜”冲突以及挂入非锁首帧外片/尾帧参考图时首镜仍偏同框中全景的首帧吸附预警，并补齐自动化单测；
  - **统一短补镜时长上限口径**（[`references/modules/camera.md`](references/modules/camera.md)）：将残留的 `3–6 秒极短补镜` 统一更新为 `3–8 秒短补镜`。
- **3. 入口去重瘦身与模板注释同步**（[`SKILL.md`](SKILL.md)、[`references/video-prompt-template.txt`](references/video-prompt-template.txt)）：
  - 删去 `SKILL.md`「创作决策优先级」中与硬红线第 4 条大段重复的资产绑定复述，回归唯一归属引用；
  - 同步画幅兜底措辞（仅用户跳过确认且无参考图依据时兜底 16:9）及模板 `【角色设定】`/`【其他参考素材】` 注释。
- **版本同步与验证**：升级版本元数据至 `v9.8.11`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.10` 受改动文件至 `_archive/backup-v9.8.10`；同步更新 `tests/test_layering.py` 模板指纹与断言，运行 `check_layered_package.py`（0 报错）与全量 Python 自动化单测（208/208 全部通过）及双标杆示范 `lint_prompt.py` 回归通过（本机未装 `node` 且未改 JS 工作台；结构与契约校验不等同实际视频成片验收）。

# v9.8.10 — 发尾帧/站位参考图必问切景别＋防 9:16 实拍尾帧首帧吸附硬铁律与脚本预警＋人物在场/槽位红线（2026-12-08）

- 授权记录：`authorization={explicit:true,user_request:"补完了还是来继续修改skil我记得有让你做修改就我给图片参考的时候你要询问我要不要切景别的啊"}`。
- **1. 开机与发图前置确认新增「尾帧／站位参考图必问」（[`SKILL.md`](SKILL.md)、[`references/creation-preparation.md`](references/creation-preparation.md)）**：
  - 凡用户新上传上段尾帧截图或站位参考图（**不受同集已定调不重复追问豁免**），动笔前必须简短确认：① 锁作 0 秒首帧同镜续演 / 仅作模型站位参考并在 0 秒主动切景别（首选切 75–85mm 局部或单人特写）/ 只给助手看站位不进 `【其他参考素材】`；② 是否先对照实图已有持物与同框人数微调剧本，避免重复已做动作或人物消失；
  - 同步补齐纯文字动作流水账剧本（即便无 `△【特写】` 标签）按题材风格做导演视听重构的硬提醒，禁止一行一镜机械顺拍。
- **2. 升级跨段首镜防吸附硬铁律与实景防误画纪律（[`references/modules/camera.md`](references/modules/camera.md)、[`references/troubleshooting-and-bridge.md`](references/troubleshooting-and-bridge.md)）**：
  - 针对 Seedance 多图参考中 9:16/16:9 实拍尾帧权重远高于灰底三视图的实测现象，明确禁止非锁首帧时 0 秒仅做“同人数正面同框＋微拉宽/微偏角”的半档假切镜；要求 0 秒第 1 镜必须直接切入构图零重合的 **75–85mm 局部动作特写（手部/道具/入画动作）、单人近景特写或彻底反角过肩特写**（或角色/场景图已齐时直接移除尾帧参考）；
  - 在抽卡急救诊断表补入第 12 条（已写“不作0秒首帧”仍被吸附成首帧的根因与双处方），在摄影模块补入实景替代“压抑窄框”防误画门缝与顺人体惯用手排反打机位纪律。
- **3. 补齐资产人数双底线（[`SKILL.md`](SKILL.md)、[`references/modules/assets.md`](references/modules/assets.md)）**：
  - 尾帧／站位参考图中已在场的角色在后续镜头须有合理在场交代或退场路径，严禁凭空消失或瞬移换位；仅在视线/台词中被提及而本段无出镜戏份的闲置角色，严禁硬塞进 `【角色设定】` 白占槽位。
- **4. 升级 `scripts/lint_prompt.py` 首帧吸附风险预警与回归单测（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：
  - 新增 6d 检查：当 `【其他参考素材】` 挂入非锁首帧尾帧/站位参考图、但第 1 镜仍偏同框中全景（未切特写/微距/过肩/反打/单人局部）时，自动输出首帧吸附预警；同步补齐触发预警与 85mm 特写放行回归单测。
- **版本同步与验证**：升级版本元数据至 `v9.8.10`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.9` 受改动文件至 `_archive/backup-v9.8.9`；运行全量 Python 自动化单测（207/207 通过）与 `check_layered_package.py`（0 报错）回归通过（本机 PATH 未检测到 `node` 且本次未改 JS 工作台；结构与契约校验不等同实际视频成片验收）。

# v9.8.9 — 确立「专图专用、尾帧单列」硬约束＋脚本自动拦截多角色/场景共用同一张参考图（2026-12-07）

- 授权记录：`authorization={explicit:true,user_request:"咋都是用一个图来参考人物就用人物的呗 / 看一下是skill每约束还是什么 / 你看看能不能处理好实在不行就给他分开"}`。
- **1. 消除规则冲突，确立「专图专用、各归各图」硬约束（[`SKILL.md`](SKILL.md)、[`references/model-delivery.md`](references/model-delivery.md)、[`references/modules/assets.md`](references/modules/assets.md)）**：
  - 明确区分“单张尾帧/同框截图核对外观与衔接站位”和“平台分角色/分场景/分道具资产库绑定”：用户发来的上段尾帧截图、首帧图或多人同框实图一律单独归入 `【其他参考素材】`；`【场景设定】`、`【角色设定】`、`【道具／武器设定】` 各自绑定专属语义化 `@场景图/@角色图/@道具图`，**严禁拿同一张尾帧/同框图重复套绑给多个不同角色或同时套给场景与角色**（除非用户明确说明“全员共用这一张图”）；
  - 理顺与旧条文“禁偷绑未提供占位图”的口径冲突：改为禁止凭空编造剧本与实图里不存在的假物件或用旧剧本覆盖实图真实外观，而剧本与实图里已出场的角色/场景/核心道具按标准语义化 `@名称图` 对号入座属于正常分资产绑定。
- **2. 升级 `scripts/lint_prompt.py` 自动拦截多主体共用同图（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：
  - 完整单轨模式自动硬拦截：`【角色设定】` 多个不同角色共用同一张视觉 `@图`、`【场景设定】` 与 `【角色设定】` 共用同一张视觉 `@图`、以及把 `【其他参考素材】` 里的尾帧图重复套回角色/场景栏；
  - `--compact` 短补镜模式同步拦截多条资产共用同一张视觉 `@图`；
  - 新增显式逃生参数 `--allow-shared-asset`（仅用户明确要求全员共用单张图时放行），并补齐自动化回归单测。
- **版本同步与验证**：升级版本元数据至 `v9.8.9`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.8` 受改动文件至 `_archive/backup-v9.8.8`；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.8 — 新增「外片短补镜 / 局部插镜（3–8秒）」固定模板模式＋修复全资产（含道具）强制 `@` 绑定与硬拦截（2026-12-07）

- 授权记录：`authorization={explicit:true,user_request:"可以弄一个提示词格式我还是希望是模板那种的，然后就是提示词所有用到资产以后都要加入@你之前就没有给道具家，你修复一下这个"}`。
- **1. 新增「外片短补镜 / 局部插镜（3–8秒）」独立路线与固定模板（[`SKILL.md`](SKILL.md)、[`references/troubleshooting-and-bridge.md`](references/troubleshooting-and-bridge.md)、[`references/model-delivery.md`](references/model-delivery.md)）**：
  - 当原视频素材非自产、只需补 3–8 秒短镜头（替换坏镜 / 两段桥接 / 续尾补镜）时，跳过整集大问卷，改为 3 个极简问题（插在哪儿、补几秒、拍什么/哪句台词），照外片前后截图锁死色温、光向、颗粒与 180° 轴线，优先 85mm 单人特写或手部道具微距遮盖背景差异；
  - 在 `references/model-delivery.md` 扩充 `短补镜极简直投档（Compact Patch Mode）` 至 3–8 秒，提供可直接套用的结构化固定模板（`【画幅与时长】` + 可选 `【画面锁底】` + `【资产绑定】` + `【镜头正文】` + `【声音与底线】`）。
- **2. 修复多模态提示词全资产（含道具）强制 `@` 绑定与 0.2 秒硬质检拦截（[`SKILL.md`](SKILL.md)、[`references/model-delivery.md`](references/model-delivery.md)、[`references/video-prompt-template.txt`](references/video-prompt-template.txt)、[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`examples/sd-single-track-combat-v9.5.txt`](examples/sd-single-track-combat-v9.5.txt)）**：
  - 明确规定多模态模式下凡列入 `【场景与资产】`（场景、角色、群体、**道具／武器**、其他参考素材）或短补镜 `【资产绑定】` 的每一项条目均必须带语义化 `@` 资产索引，严禁遗漏道具（若普通物件无对应资产图则不单列进资产栏，直接写入逐镜画面正文，不编造假 `@` 占位图）；
  - 修复 `scripts/lint_prompt.py` 此前静默跳过无 `@` 条目的漏检：多模态模式下无论完整单轨还是 `--compact` 短补镜，只要资产栏存在任意非标题条目缺少 `@` 即硬报错阻断（纯文生 0 `@` 模式不受影响），同时禁止 `@` 泄漏进 `【画面锁底】`；
  - 同步补齐内置打斗范例 `examples/sd-single-track-combat-v9.5.txt` 中 `高频电刃长刀（@高频电刃长刀图）` 的缺失 `@` 绑定，并在 `tests/test_lint_prompt.py` 与 `tests/test_layering.py` 补全回归单测。
- **版本同步与验证**：升级版本元数据至 `v9.8.8`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.7` 受改动文件至 `_archive/backup-v9.8.7`；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.7 — 新增「开机前置确认（题材风格化定调＋自带分镜是否参考）」与 6 类题材风格拍法锚点（2026-12-07）

- 授权记录：`authorization={explicit:true,user_request:"继续更改skill，现在我在想一个问题就是skil不会有风格化的内容，比如是做喜剧，玄幻还是恐怖等这种内容，所以我希望的是每一集或者一个剧本你在执行前都主动问我一些问题确定好在做然后就是有时候我给你的剧本她是有自动分镜的你可以问我一下要不要参考机位景别不参考就 你自己重新生成"}`。
- **1. 新增开机前置确认与 6 类题材风格化拍法速查（[`references/creation-preparation.md`](references/creation-preparation.md)）**：
  - 规定接到新剧本或开启新一集动笔前，必须先用 2–4 个极简核心问题向用户定调：题材类型与风格化拍法、原剧本自带机位/景别标签参考还是独立重构、制作范围与单段时长及实图资产、画幅与媒介画风（同集已确认定调后的续做不重复啰嗦追问）；
  - 补齐 **6 大高频题材类型风格化拍法速查锚点**（喜剧/轻喜剧、玄幻/仙侠高燃、恐怖/惊悚压迫、悬疑推理/复仇设局、都市爽剧/打脸文戏、情感/生活年代剧），从景别节奏、光影构图微表演与本类型避坑三维度落地执行语法。
- **2. 摄影模块补齐「自带分镜标签处理原则」（[`references/modules/camera.md`](references/modules/camera.md)）**：明确当用户选择“不参考原剧本机位景别／全部自己重新设计”时，严禁照抄原剧本 `△【全景】/△【近景】/△【特写】` 标签，仅锁死剧情因果、原台词与实图空间，按所选题材类型风格从零独立重构电影级观看顺序与镜头语言。
- **3. 入口硬红线与多段锁底接线（[`SKILL.md`](SKILL.md)、[`references/routing.md`](references/routing.md)）**：将「开机先问定调」置入 `SKILL.md` 硬红线第 1 条（升级为五条硬红线），并接入 `routing.md` 整集多段统一锁底前置步骤。
- **版本同步与验证**：升级版本元数据至 `v9.8.7`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.6` 受改动文件至 `_archive/backup-v9.8.6`；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.6 — 补齐上段尾帧作多图参考时的「防中后段构图回弹」硬约束（2026-12-05）

- 授权记录：`authorization={explicit:true,user_request:"不是啊会用尾帧肯定是首帧的内容要一样只是换了给机位景别而已 / skill里面的规则也优化一下"}`（承接 Seedance 2.5 实战复盘：上段带动作尾帧挂入多图参考锚定同一时刻时，因写了“延续原构图”导致模型在中后段多人镜回弹复现上段旧画面）。
- **1. 摄影方法补强（[`references/modules/camera.md`](references/modules/camera.md)）**：在「跨段开场首镜切镜铁律」补齐上段尾帧作参考图约束——禁止写“延续原同框构图”等诱导复现措辞，明确写法为“仅锚定同一时刻的站位方位、服化与光影色调，0秒以切换后的新机位景别承接起拍并随剧情持续推进，中后段不回切、不复现原参考图构图与旧手势”，并在 `【画面底线约束】` 同步附“全段逐镜保持全新构图与动作推进，不复现参考图原画面”。
- **2. 抽卡急救手册补入第 11 条诊断（[`references/troubleshooting-and-bridge.md`](references/troubleshooting-and-bridge.md)）**：在 AI 视频抽卡高频翻车诊断表新增「中后段突然回弹插回上段尾帧原画面/旧手势」的根因定位与改词处方。
- **版本同步与验证**：升级版本元数据至 `v9.8.6`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.5` 受改动文件至 `_archive/backup-v9.8.5`；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.5 — 补齐跨段续生“0秒首镜主动切镜”铁律，根治非锁首帧连续多段拼剪跳帧（2026-12-05）

- 授权记录：`authorization={explicit:true,user_request:"首帧得要切镜头哦 / 给我输出新的然后把skill的规则修补一下"}`（承接连续多段实战中非锁首帧下段 0 秒沿用上段同景别重画引发跳帧的问题）。
- **1. 摄影方法新增唯一归属铁律（[`references/modules/camera.md`](references/modules/camera.md)）**：在「画幅方位、切点转场与轴线重建」新增**跨段开场首镜切镜铁律**——连续多段或接续已有片段时，凡未把上段尾帧锁作本段强首帧（仅作全能参考或独立续生），本段 `0秒` 首镜必须主动切镜，与上段尾镜拉开至少 1–2 档景别（如多人中近景 ⇄ 75–85mm 单人特写，或单人特写 ⇄ 35–40mm 关系中景）或直接切正反打/局部动作切点，严禁 0 秒同景别同机位重画造成拼剪跳帧，同时严格继承原 180° 轴线朝向；仅用户明确锁首帧同镜续演时才沿用同景别起幅。
- **2. 入口、调度与跨段手册单一引用对齐（[`SKILL.md`](SKILL.md)、[`references/routing.md`](references/routing.md)、[`references/troubleshooting-and-bridge.md`](references/troubleshooting-and-bridge.md)）**：在硬红线第 4 条、整集多段并行跨段核对第 4 步与跨段救穿帮底线补齐引用，统一执行口径、不另建第二套默认。
- **版本同步与验证**：升级版本元数据至 `v9.8.5`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.4` 受改动文件至 `_archive/backup-v9.8.4`；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.4 — 移除“默认国风风格化3D”强兜底，改为优先继承当前项目/对话画风或按题材匹配（2026-12-04）

- 授权记录：`authorization={explicit:true,user_request:"把这玩意给我删掉"}`（承接用户要求删除无指定画风时自动回落“国风风格化3D”的默认兜底）。
- **移除国风硬兜底（[`SKILL.md`](SKILL.md)、[`references/art-style-material-design.md`](references/art-style-material-design.md)）**：删除“无依据时用国风风格化3D”强制默认；改为优先继承当前对话/项目既有画风与实图风格，全新题材无指定时按世界观自然匹配或简短确认，并在常用预设中补入**电影级写实3D**。
- **版本同步与验证**：升级版本元数据至 `v9.8.4`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.3` 文件；运行全量自动化单测与 `check_layered_package.py` 回归通过。

# v9.8.3 — 全部门 Bug 扫尾修复：消除导演衔接自相矛盾、补齐 8 站新库注册与 `lint_prompt.py` 3 处漏检（2026-12-04）

- 授权记录：`authorization={explicit:true,user_request:"修复"}`（承接全部门规则与脚本深度排查报告的修复指令）。
- **1. 修复编译部导演衔接自相矛盾（[`references/production-specialties/director-handoff/compile-bridge.md`](references/production-specialties/director-handoff/compile-bridge.md)）**：移除会直接触发 `lint_prompt.py` 报错并导致粉色大象误画的旧指令（“六项音效保留；无对应声源可以无新增”），统一对齐单轨 `【声音】` 实景声与正向静默写法。
- **2. 修复质检部 `lint_prompt.py` 3 处真实漏检（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：
  - 支持 `秒|s` 时间单位与 `『...』` 引号，防止写 `0.5-2.5s` 时静默绕过说话人音色绑定、越镜与语速检查；
  - 新增 `【片段时长】` 与 `【总时长】`/目标时长一致性硬报错；
  - 新增 `360° 整圈环绕` 高崩坏运镜预警与同镜“固定机位 + 主动运镜词”冲突预警。
- **3. 修复规则分发器 8 站工程新库断联与特效漏发（[`scripts/workflow_rules.py`](scripts/workflow_rules.py)、[`references/specialty-selection.md`](references/specialty-selection.md)）**：将 `v9.8` 新增的 4 份一线实战库（`drama-staging`、`bridge-rescue`、`keyframe-prep`、`cast-sheet`）正式注册入 `SPECIALTIES` 白名单；拓宽特效部 `vfx-techniques.md` 兜底关键词（新增阵纹/光波/光束/法阵/剑气/巨剑/气浪/电弧/火焰/雷电/护盾/法相）。
- **4. 对齐声音部标题与交付门禁模型表（[`references/layered-sound-design.md`](references/layered-sound-design.md)、[`scripts/workflow_delivery.py`](scripts/workflow_delivery.py)、[`tests/test_layered_sound.py`](tests/test_layered_sound.py)）**：同步更新声音部第 4 节标题及 `RULE_VIEWS` 映射键消除旧六栏误导；`workflow_delivery.py` 的 `MODELS` 补充登记 `keling`、`jimeng`、`vidu`。
- **5. 补齐剧本部合规预检与资产部实图覆盖硬规（[`references/modules/source.md`](references/modules/source.md)、[`references/modules/assets.md`](references/modules/assets.md)）**：剧本部前置排查未成年/血腥尸体/枪炮涉爆/粗口等过审雷区；资产部明文锁定实图外观与左右肢体伤位强制覆盖旧剧本冲突词。
- **版本同步与验证**：升级版本元数据至 `v9.8.3`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.2` 文件；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.2 — 打斗与特效破除防御过重：写实/高燃分档、Seedance 防糊铁律、合规打击感与台词时码/语速校验（2026-12-04）

- 授权记录：`authorization={explicit:true,user_request:"可以呀"}`（承接用户对打斗与特效模块“防御过重及能力缺口”专项审计方案的确认）。
- **1. 入口补全打斗与特效直出必读链（[`SKILL.md`](SKILL.md)）**：在路由表与硬红线第 2 条显式补齐 [`references/modules/action.md`](references/modules/action.md)、[`references/vfx-techniques.md`](references/vfx-techniques.md) 与 66/168 双库索引链接，消除直出路线漏读核心打斗与高燃 5 硬构造的隐患。
- **2. 写实克制档 vs 高燃爽番档分流＋AI 打斗/特效防糊与合规打击感（[`references/modules/action.md`](references/modules/action.md)、[`references/modules/vfx.md`](references/modules/vfx.md)、[`references/production-specialties/impact-frame/guide.md`](references/production-specialties/impact-frame/guide.md)）**：
  - 明确高燃爽番/奇幻/机甲戏放开使用速度坡道、吃劲顿挫、大几何巨构、极近→极远骤跳与峰值冲击帧，不被写实低烈度格斗克制条款捆死；
  - 沉淀 Seedance 直投 5 条防糊铁律（贴身衣色+方位双锚定防串人、1v多拆焦防人数漂移、双招对轰锁左右阵营主色+居中炽白交界线防脏屏、单镜单阶段突变防吞层、用碎甲/火花/电弧/碎晶/犁地/裂墙替代血腥涉爆实现过审高燃打击感）。
- **3. 清理打斗专项旧版“六项音效”口径残留（[`references/production-specialties/realistic-fight/guide.md`](references/production-specialties/realistic-fight/guide.md)、[`references/production-specialties/vfx-fight/guide.md`](references/production-specialties/vfx-fight/guide.md)）**：全部对齐单轨默认 `【声音】` 单段声景，显式要求分轨时兼容六项 `【音效】`。
- **4. 硬质检脚本补齐单镜台词越镜拦截与语速预警（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：自动拦截台词起止秒数越出所属镜头边界（显式标注跨镜延续除外），并在单镜台词密度超过 `6.8 字/秒` 时发出抢词/糊嘴预警，同时覆盖完整单轨与极简直投档。
- **版本同步与验证**：升级版本元数据至 `v9.8.2`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.1` 文件；运行全量自动化单测与 `check_layered_package.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.1 — 根治多镜头“全固定机位”保守惯性：补齐动静配比纪律、文戏范例动静升级与 `lint_prompt.py` 静态占比预警（2026-12-04）

- 授权记录：`authorization={explicit:true,user_request:"我要你做的就是找出是什么问题如果是skill问题直接改善skilL如果是我给的剧本原因的花你也要和我说一下"}`（承接实战复盘发现室内多镜头段固定机位占比高达 87.5% 的问题）。
- **1. 摄影动静配比与 6 类必动转折节点（[`references/modules/camera.md`](references/modules/camera.md)、[`SKILL.md`](SKILL.md)）**：明确“单镜限 1 种主运镜 ≠ 全段全写固定机位”，设定常规多镜头（≥5 镜）固定机位参考上限（情感对话文戏约 ≤50%、奇观/喜剧反差/动作特效段约 ≤35%–40%，用户明确要求全程固定或短补镜除外），并列出揭秘亮相、震惊/压迫转折、蓄势预告、动作位移抢夺、气浪尺度爆发、段尾/集尾强钩子 6 类优先配单一主运镜的节点。
- **2. 打破文戏示范“100% 全固定”锚定（[`examples/sd-single-track-drama-v9.8.txt`](examples/sd-single-track-drama-v9.8.txt)）**：将文戏标杆范例从 5/5 全固定升级为 3 镜稳固定 + 2 镜克制单一电影运镜（镜 3 极慢前推压迫、镜 5 极慢后拉微升留白），直观示范文戏动静节奏。
- **3. 质检脚本新增固定机位占比预警（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：自动统计 `static_shot_count` 与 `static_shot_ratio`，当多镜头片段（≥5 镜且非一镜到底）固定机位占比 ≥65% 时输出明确 Warning 提醒复核，并补齐单测。
- **版本同步与验证**：升级版本元数据至 `v9.8.1`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`、`README-先看.md`），备份原 `v9.8.0` 受改动文件；运行全量自动化单测、`check_layered_package.py` 与双标杆示范 `lint_prompt.py` 回归通过（结构与契约校验，不等同实际视频成片验收）。

# v9.8.0 — 补齐五大一线实战闭环：抽卡急救与防跳帧、文戏调度库、垫图联动、剧组资产卡与短补镜极简档（2026-12-04）

- 授权记录：`authorization={explicit:true,user_request:"你补全一下吧"}`（承接对当前技能在真人情感文戏、补镜救穿帮、垫图前置、短补镜极简格式与跨集防失忆五块短板的系统体检）。
- **1. 新增抽卡急救与跨段救穿帮实战手册（[`references/troubleshooting-and-bridge.md`](references/troubleshooting-and-bridge.md)）**：沉淀跨段接驳防跳帧 5 招（区分不支持首尾帧纯特写插镜、动作切点局部桥接、首尾帧直连/三镜桥接与空镜声桥）及 AI 视频抽卡 10 大高频翻车急救诊断表。
- **2. 新增文戏冲突调度库与真人微表演词库（[`references/drama-staging-library.md`](references/drama-staging-library.md)）＋真人年代情感标杆示范（[`examples/sd-single-track-drama-v9.8.txt`](examples/sd-single-track-drama-v9.8.txt)）**：补齐 10 类高频文戏调度原型（`DRM-01`–`DRM-10`）与 6 通道高执行度可拍微表演替换词，平衡原有“重武戏特效、轻真人情感文戏”结构。
- **3. 新增视频前垫图与关键帧生图联动规范（[`references/keyframe-prep-prompts.md`](references/keyframe-prep-prompts.md)）**：建立角色定妆、场景空镜、单镜首帧与反打特写延续 4 类纯中文静态出图结构，锁定画幅、光向、伤势左右侧及语义化 `@资产名` 交接。
- **4. 新增剧组资产记忆卡与跨集防失忆协议（[`references/project-cast-sheet.md`](references/project-cast-sheet.md)）**：提供连续多段/多集复用的极轻量 Markdown 资产台账（角色形象 `@图` + `@音色` + 动态伤势状态 + 场景左右地标 + 段尾交接流水），并接入 [`references/routing.md`](references/routing.md) 整集多段并行锁底流程。
- **5. 新增短补镜极简直投档与多平台适配（[`references/model-delivery.md`](references/model-delivery.md)、[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)）**：为 3–6 秒单/双镜补镜及轻量入口提供 4 块高密度 Compact Patch 极简直投格式与主流模型适配速查，`lint_prompt.py` 新增 `--compact` 校验开关及配套单测。
- **入口接线与验证**：同步更新 [`SKILL.md`](SKILL.md)、[`README-先看.md`](README-先看.md)、[`references/modules/compile.md`](references/modules/compile.md)、[`scripts/export_text_rules.py`](scripts/export_text_rules.py)、[`scripts/check_layered_package.py`](scripts/check_layered_package.py)、[`scripts/workflow.py`](scripts/workflow.py) 与 [`版本信息.json`](版本信息.json) 至 `v9.8.0`；运行全量自动化单测、`check_layered_package.py` 与双标杆示范 `lint_prompt.py` 回归通过（结构与契约校验，不等同实际成片验收）。

# v9.7.2 — 取消顶部重复【参考素材绑定】，资产直绑入【场景与资产】并防漏绑说话人音色（2026-12-03）

- 授权记录：`authorization={explicit:true,user_request:"对呀我觉得可以直接绑定呀，然后还有一个问题就算有需要人物讲话的时候也要做标注不然忘记绑定了 / 不是啊就比如我要绑定a的人物资产的时候这一段这个人有说话在后面加一个音色资产就好了"}`。
- **资产绑定精简归口（[`references/video-prompt-template.txt`](references/video-prompt-template.txt)、[`SKILL.md`](SKILL.md)、[`references/model-delivery.md`](references/model-delivery.md)、[`references/modules/compile.md`](references/modules/compile.md)、[`examples/sd-single-track-combat-v9.5.txt`](examples/sd-single-track-combat-v9.5.txt)）**：
  - 移除顶部独立的 `【参考素材绑定】` 栏目，直接将语义化 `@...` 参考素材合并绑定在 `━━━━━━━━━━ 场景与资产 ━━━━━━━━━━` 对应条目中（`【场景设定】`、`【角色设定】`、`【群体角色设定】`、`【道具／武器设定】`）；跨类参考（首帧图/参考运镜视频/画风图）放入可选 `【其他参考素材】`（无则删除）。
  - **说话人音色绑定规则**：凡本段有台词/说话的角色，必须在 `【角色设定】` 其人物资产后紧跟追加音色资产（如 `沈砚（@沈砚角色图）（@沈砚音色）：...`），没说话的角色只绑外观图，防遗漏绑定声音。
  - **时间轴与片段设定禁 `@...`**：`━━━━━━━━━━ 片段设定 ━━━━━━━━━━` 与 `━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━`（所有时间戳镜头的画面、台词与声音）一律直呼名称，严禁再夹带 `@...` 资产索引。
- **硬质检脚本升级（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：
  - 阻断顶部冗余 `【参考素材绑定】`、全局设定/片段设定/逐镜时间戳内的 `@...` 泄漏、纯数字编号（`@图1`）及多同类型资产挤同行（允许同一角色同行带 1 项人物图 + 1 项音色资产）；
  - 自动解析逐镜 `【台词】` 中的所有说话人，在多模态稿件中若任一说话人漏绑音色资产即直接报错提醒补齐。
- **版本同步与验证**：升级版本元数据至 `v9.7.2`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`），同步更新 `tests/test_layering.py` 模板哈希锁与断言；运行全量自动化单测、`check_layered_package.py` 与范例 `lint_prompt.py` 实测通过（结构与契约校验，不等同模型实测成片验收）。

# v9.7.1 — 资产 `@...` 索引仅限开头绑定，严禁带入后续设定栏与逐镜时间戳（2026-12-03）

- 授权记录：`authorization={explicit:true,user_request:"skilll中现在不止在开头了资产索引后面一直又，你能不能解决一下在时间戳里面可以不要有"}`。
- **统一规则口径与模板（[`SKILL.md`](SKILL.md)、[`references/model-delivery.md`](references/model-delivery.md)、[`references/video-prompt-template.txt`](references/video-prompt-template.txt)、[`references/modules/compile.md`](references/modules/compile.md)）**：明确 `@...` 参考素材索引仅在开头 `【参考素材绑定】` 集中声明一次（每项独占一行），后续 `【场景与资产】`、`【片段设定】` 与 `━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━`（所有时间戳镜头的画面、台词与声音）一律直呼角色/场景/道具名，严禁重复夹带 `@...` 索引；同步清理 [`examples/sd-single-track-combat-v9.5.txt`](examples/sd-single-track-combat-v9.5.txt) 在 `【场景与资产】` 中残留的重复 `@...` 标记。
- **硬质检脚本拦截（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)、[`references/tool-interface.md`](references/tool-interface.md)、[`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)）**：`lint_prompt.py` 新增两处硬拦截——逐镜时间戳正文出现任何 `@...` 索引直接报错阻断，`【参考素材绑定】` 之后的设定栏目重复出现 `@...` 索引同样报错阻断，并新增对应单元测试。
- **版本同步与验证**：升级版本元数据至 `v9.7.1`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`），同步更新 `tests/test_layering.py` 模板哈希锁；运行全量自动化单测、`check_layered_package.py` 与范例 `lint_prompt.py` 实测通过（结构与契约校验，不等同模型实测成片验收）。

# v9.7.0 — 新增 0.2 秒终稿硬质检 `lint_prompt.py` 与整集多段并行规范（2026-11-30）

- 授权记录：`authorization={explicit:true,user_request:"可以"}`（承接用户确认“0.2 秒自动安检脚本 + 整集多段并行”解决整集跑脚本耗时过长问题）。
- **新增 0.2 秒终稿硬质检工具（[`scripts/lint_prompt.py`](scripts/lint_prompt.py)）**：纯 Python 3 零依赖，对单轨直投完整提示词执行一次性快速硬检（模板大块完整性、每项资产独占一行且禁 `@图1`、逐镜起止秒数无缝闭合、每镜独立 `【声音】`、防粉色大象否定词、默认无配乐底线、禁后台词与占位符泄漏、原台词原句核验），并对 >6 秒打包长镜或 20 秒以上过少镜数输出预警；同步新增单元测试 [`tests/test_lint_prompt.py`](tests/test_lint_prompt.py)。
- **整集多段并行与路由升级（[`SKILL.md`](SKILL.md)、[`references/routing.md`](references/routing.md)、[`references/tool-interface.md`](references/tool-interface.md)）**：日常单段与整集多段默认采用「实读核心规则直写 + 0.2 秒 `lint_prompt.py` 硬质检 + 静音看镜头」；整集 ≥2 段采用「主控统一锁底 → 多段并行生成 → 每段过 `lint_prompt.py` → 主控跨段核对首尾」提速；保留原 8 站 `scripts/workflow.py` 全部门接力及 8.2 数据合同向后兼容。
- **版本同步与验证**：升级版本元数据至 `v9.7.0`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`）；运行全量自动化单测（含新增 `test_lint_prompt.py`）与 `check_layered_package.py` 通过（结构与契约校验，不等同模型实测成片验收）。

# v9.6.4 — 日常单段改默认免脚本高质直出，消除多站 CLI 长时间卡顿（2026-11-30）

- 授权记录：`authorization={explicit:true,user_request:"可以"}`（承接用户新开对话实测 `v9.6.3` 单段优化卡在多站 CLI 摄影交接耗时 11 分钟的反馈）。
- **快慢分流调优（[`SKILL.md`](SKILL.md)、[`references/routing.md`](references/routing.md)）**：将日常单段分镜、单段完整视频提示词与短补镜头默认调整为**免脚本高质直出**（不再强制单段跑 8 站 `scripts/workflow.py` JSON 接力），同时保留并锁死后三条硬红线（必实读 `shot-rhythm-planning.md` / `modules/camera.md` / `modules/assets.md` 与 `move-vfx-design.md`、实图逐项核地标、剧本先闭环与单镜细切、交付前静音看镜头）；仅长篇多集工程、可续跑存档或用户明确指令“跑脚本门禁”时才启动全站 `workflow.py` CLI 接力。
- **版本同步与验证**：升级版本元数据至 `v9.6.4`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`），保持 `video-prompt-template.txt` 哈希锁与 8.2 数据合同不变；运行全量自动化单测与 `check_layered_package.py` 校验通过（结构与契约校验，不等同实际成片验收）。

# v9.6.3 — 前置出稿四条硬红线与实图核对防跳步加固（2026-11-30）

- 授权记录：`authorization={explicit:true,user_request:"你优化一下skil"}`（承接用户指出模型偶发不走 Skill 流程与深层规则漏读问题）。
- **入口红线前置（[`SKILL.md`](SKILL.md)）**：新增置顶「出稿四条硬红线」，将最易因深层跳转而漏读的四条铁律直接钉在入口前部——① 门禁不自降级（明晰脚本门禁与免脚本手工线边界，禁止模型自我合理化偷懒跳过）；② 先读全再动笔（出分镜/提示词必实读 `shot-rhythm-planning.md` 与 `modules/camera.md`，并在路由速查表显式补齐链接）；③ 实图逐项核地标与外观；④ 剧本先闭环、排镜按动作节点与视觉爆点细切防“大锅饭长镜”。
- **调度路线红线收口（[`references/routing.md`](references/routing.md)）**：在「三档启动」补齐脚本门禁 vs 授权免脚本极速线的清晰边界，明确走免脚本线时仍须实读摄影/单镜/资产核心规则并明示未跑脚本门禁。
- **实图核对加固（[`references/modules/assets.md`](references/modules/assets.md)）**：将用户对话直接上传的参考图/首帧图纳入逐项核图范围，明文禁止用旧剧本泛化场景词覆盖实图真实地标、禁止忽略双视角设定图朝向及偷绑未提供占位图。
- **版本同步与验证**：升级版本元数据至 `v9.6.3`（`SKILL.md`、`scripts/workflow.py`、`版本信息.json`），保持 `video-prompt-template.txt` 哈希锁与 8.2 数据合同不变；运行全量自动化单测与 `check_layered_package.py`（结构、链接、规则视图与导出门禁校验，不等同跨模型实测成片验收）。

# v9.6.2 — 参考素材绑定改为每项资产独占一行（2026-11-27）

- 授权记录：`authorization={explicit:true,user_request:"把skill里面的改了"}`（承接用户前一句「给他写成一个资产换一行」）。
- 模板与规则同步：更新 [`references/video-prompt-template.txt`](references/video-prompt-template.txt)、[`references/model-delivery.md`](references/model-delivery.md)、[`SKILL.md`](SKILL.md) 与 [`examples/sd-single-track-combat-v9.5.txt`](examples/sd-single-track-combat-v9.5.txt)，规定 `【参考素材绑定】` 中每项参考资产独占一行书写，保持语义化名称标注不变。
- 测试与版本同步：更新 `tests/test_layering.py` 模板哈希锁与版本元数据（`v9.6.2`）。

# v9.6.0 — 爆款特效反推沉淀与大片景别骤跳升级（2026-11-26）

- 授权记录：用户要求从两个特效打斗参考成片中反推学习并由助手决策沉淀进技能；保持 SD 单轨默认交付、模板哈希锁与 8.2 运行合同不动。
- **招式特效库扩至 23 类 168 条（v3.2）**：新增 `references/招式特效库/23_爆款巨构与高燃视觉原型.md`（`VFX-2301`–`VFX-2308`：套刃漩涡蓄能、横向暴聚凝刃、正交双面星芒法阵、立体巨型弯月斩、过肩星芒多束聚爆、音爆球壳双龙光锥、晶簇巨剑下压碎岩龙卷、渗光预警与浮岩通天柱），同步重建双索引、更新 `export_text_rules.py` 导出白名单与检索单测；全部标为 `adaptation_unverified`。
- **沉淀炸裂特效与色彩纪律**：`references/vfx-techniques.md` 新增「高燃视觉炸裂 5 条硬构造」（硬几何主形、局部动态蓄能、双色高纯度对撞+暗部压深、空气音爆球壳/建筑剪影/水洼倒影尺度实证、多形态递进不重样）；`references/lighting-color-design.md` 补充阵营双色色彩纪律；`impact-frame/references/frame-construction.md` 新增「异色破格撕裂重音」冲击帧类型。
- **大片级景别骤跳与构图升级**：`references/modules/camera.md` 补齐「极近微距静拍打断疯打（刃映瞳孔/巨爪擦顶/铁板桥避剑/水洼落地）」「贴束伴飞 → 90° 垂直上帝俯拍劈殿」「前景漆黑建筑剪影压百米极远大景」「过肩越法阵透视锁敌与环境渗光回头预告二阶段」。
- 验证：全量自动化单测、`check_layered_package.py` 与新增 23 类检索冒烟测试全部通过（结构与检索契约校验，不等同模型实测成片验收）。

# v9.5.1 — 单轨口径扫尾与 SD 高燃实战范例补齐（2026-11-25）

- 授权记录：用户确认「先修复吧」；统一收齐残留旧口径并补充新版标杆示范。
- 口径扫尾：同步更新 `README-先看.md`、`references/prompt-backstage-checks.md`、`references/routing.md`、`references/tool-interface.md` 与 `references/modules/compile.md` 中残留的双轨/六项音效旧提法，全部对齐“默认 SD 单轨 + 每镜 `【声音】` 单段声景，显式要求时兼容双轨/六栏”。
- 新增标杆示范：新增 `examples/sd-single-track-combat-v9.5.txt`（15 秒 9:16 国风科幻 3D 单轨高燃完整样板），完整示范 `@图` 职责绑定、三段自发光亮度梯度、竖屏纵深错层、吃劲顿挫、高速三锚点与环境滞后、机位速度差、瞬时黑白负片冲击帧与复原、单段 `【声音】` 声景及段尾悬念钩子；同步在 `modules/compile.md` 加入按需查阅指引。
- 验证：全量自动化单测、`check_layered_package.py` 与新范例门禁解析校验全部通过（结构与契约校验，不等同 Seedance 成片实测验收）。

# v9.5.0 — SD 系列单轨高信噪比交付与模板升级（2026-11-25）

- 授权记录：用户明确确认主打 Seedance（SD）系列并要求「改成单轨」；保留 8.2 数据合同、160/66 双库结构及对显式双轨/六栏【音效】的向后兼容。
- **默认改为单轨交付**：[`SKILL.md`](SKILL.md)、[`references/model-delivery.md`](references/model-delivery.md)、[`references/routing.md`](references/routing.md) 与 `scripts/workflow_gate.py` 默认输出 **1 份**高信噪比、可直接粘贴进 Seedance 2.0/2.5 的完整直投提示词（`outputs` 默认 `['direct']`）；仅用户明确要求双轨或后期分轨六栏表时才启用双轨或六栏。
- **重构 [`references/video-prompt-template.txt`](references/video-prompt-template.txt)**：
  - 新增 `【参考素材绑定】〔纯文生删除〕` 适配 `@图1/@视频1/@音频1` 多模态参考职责；
  - 精简头部冗余制片元信息（删去 `【片段编号】【本片段场景】【本片段角色】【本片段音色】【本片段道具】【本片段目标】`），删去 6 行“避免畸形/穿模/乱码/游戏界面”负面清单，改为正向 `【画面底线约束】` + 极简适用禁项（如 `无字幕，无水印`）；
  - 逐镜声音默认改为单段可听声景 `【声音】`（严禁写“无新增××声”或提及本镜未出场物件名，防止粉色大象效应误画）；
  - 段尾续镜标题改为纯画面 `【高位定场延续】`，移除“仅供抽帧，成片剪除”等非画面剪辑操作词。
- **门禁脚本与单测同步**：`scripts/workflow_delivery.py` 与 `scripts/workflow.py` 原生校验单轨 `【声音】` 并向后兼容显式六栏 `【音效】`；更新 `test_layering.py` 模板哈希锁与 `test_layered_sound.py`、`test_delivery_gate.py`，新增单轨 SD 声景回归单测。
- 验证：全量自动化单测与 `check_layered_package.py` 通过（结构、门禁与 5 文件导出校验，不等同生成视频实测验收）。

# v9.4.0 — 电影级摄影语法重构与 AI 运镜防崩坏规范（2026-11-25）

- 授权记录：用户明确确认升级摄影模块；保持 `video-prompt-template.txt`、8.2 运行合同与 160/66 双库结构不动。
- 重构 [`references/modules/camera.md`](references/modules/camera.md)：合并清理内部三处重复段落与碎片节，在不丢弃任何既有锚点与审核约束的前提下，系统补齐五大电影级摄影武器库：
  1. **构图几何与借光张力**：中心对称压迫、荷兰微倾（8°–15°）、框中框困局、极简负空间、前景锋刃虚焦反差，以及顺世界光源的逆光轮廓剪影、体积光束切景与冷暖前后景分层。
  2. **焦段透视情绪语言**：20–24 mm 贴地广角近拍强透视冲击与巨体压顶、40–55 mm 双保接点、85–135 mm 长焦纵深压缩窒息感。
  3. **标志电影级运镜与临场感**：45°–120° 低位弧绕推近、贴物伴飞急推、骤推眼神/击点、低起急升全景揭示、手持呼吸微晃与极短主观 POV。
  4. **画幅方位锁点与轴线规范**：明确每镜画左/画右与推进方向继承，规范 180° 轴线与重建条件。
  5. **AI 视频模型运镜防崩坏 4 条红线**：单镜限 1 种主运镜、环绕限 45°–120° 弧绕防背面崩脸、甩镜必带起落幅清晰对象、群战与大特效慎用极致浅景深。
- 验证：全量自动化单测与 `check_layered_package.py` 通过（活动链接、规则视图、5 文件导出门禁与版本一致；不等同成片实测验收）。

# v9.3.0 — 打斗速度呈现、中文质感、漫剧钩子与全库提纯（2026-11-25）

- 授权记录：用户明确确认「全量优化」；继续保持 `video-prompt-template.txt`、8.2 运行合同与 160/66 双库结构不动。
- **P0 打斗速度逻辑与中文成句质感**：`modules/action.md` 与 `realistic-fight/references/choreography.md` 补强正常速下的动作内部变速（蓄—爆—吃劲顿挫—急刹）、疏—密—骤静—爆呼吸拍点、高速三锚点与环境滞后响应、轻快 vs 重装速度质感对照及 AI 高速防抽搐/防穿模纠错；`modules/compile.md` 补齐中文视频提示词前中后权重语序、短句分拍与去报告腔/翻译腔对照。
- **P1 漫剧叙事张力与对白秒数尺**：`narrative-event-design.md` 新增条件选用的开局前 3 秒强钩子、压—蓄—爆—余威爽感反差与段尾悬念断帧；`dialogue-relationship-design.md` 新增中文口语时长估算尺（常规 3.5–4.5 字/秒、急促 5–6 字/秒、停顿 0.4–0.8 秒、切口边距 0.2–0.3 秒）与古风/都市/二次元机甲题材语感。
- **P2 竖屏构图、转场与机位速度差**：`modules/camera.md` 补齐 9:16 竖屏前后纵深错层与上下高差构图法则、前景遮挡切/形状匹配切/同向动势跨镜接力转场语法，以及固定擦镜掠过/滞后急追/迎面急退急停的机位速度差与视差标尺。
- **P3 拼贴清理与提纯**：移除 `art-style-material-design.md` 与 `modules/performance.md` 中的历史空标题叠加并合并重复段落；将 `modules/validate.md` 上半篇重叠防御性条文收束为四大高信噪比核查条目。
- 验证：全量自动化单测与 `check_layered_package.py` 通过（文本规则、视图切片与导出门禁校验，不等同视频成片实测验收）。

# v9.2.0 — 招式特效库与打斗编排库全量扩充（2026-11-25）

- 授权记录：用户明确确认「全加上」；未改动 `video-prompt-template.txt` 与 8.2 运行合同，单次检索仍保持按需加载最多 2 类全文。
- 招式特效库由 18 类 128 条扩充至 **22 类 160 条**（+32 条，版本 `3.1`）：新增 `19_机甲武装与能量兵器.md`、`20_故障异能与赛博干扰.md`、`21_暗影血煞与毒蚀.md`、`22_符箓法器与音律重兵.md`，每条均含独立机制、应对分支、环境终态、原创正文片段与纠错，统一标为 `adaptation_unverified`。
- 打斗编排库由 9 类 36 条扩充至 **12 类 66 条**（+30 条，版本 `2.1`）：原有 9 类每类补强 2 条高频桥段（+18 条），并新增 `10_拔刀双刃与高速连斩.md`、`11_重装巨体与机甲对撞.md`、`12_贴地闪避与立体借力.md`（+12 条）。
- 同步重建双库 `检索索引.json` 与 `索引.md`，更新调用规则、来源记录、`vfx-fight/guide.md` 与 `scripts/export_text_rules.py` 导出白名单正则。
- 验证：全量自动化单测与 `check_layered_package.py` 通过（结构、检索与导出依赖校验，不等同生成视频实测验收）。

# v9.1.1 — 特效专项补强与规则库瘦身（2026-11-25）

- 授权记录：用户明确要求「全部优化一下」；未改动 `video-prompt-template.txt`、8.2 运行合同与 128/36 条库数量结构。
- 冲击帧专项（`impact-frame/guide.md`、`frame-construction.md`）新增「风格化色彩分离（按剧情条件选用）」对照表（瞬时黑白负片高反差、套色错位与颗粒虚边、亮光色阶剥离）及恢复边界，并补入面状爆发中既有悬粒被冲击前沿径向推开减速的表达；不承诺精确毫秒抽帧。
- 特效专项与粒子方法（`vfx-fight/references/effect-profiles.md`、`vfx-techniques.md`）补齐自发光三段亮度梯度（高光内核 → 主色过渡层 → 低亮度收边，不污染主体五官与背景）、余辉分层衰减、寒冰/冷雾空气析晶与下沉、热浪空气折射畸变、冷电高频明灭与冲击前沿径向推开既有微粒。
- 招式特效库 18 个分类页与打斗编排库 9 个分类页完成重复样板上移瘦身，共通参数、交接与证据说明集中至各分类页首，单条仅保留差异化设计与精简证据码（合计精简约 1.8 万字符，降低上下文占用）。
- `SKILL.md` 新增 6 行任务路由速查表；`modules/vfx.md`、`visual-impact-design.md` 按单一事实源精简跨文件重复红线；`招式特效库/调用规则.md` 补充多角色多元素并存时的全局/逐镜分工说明。
- 验证：全量自动化单测与 `check_layered_package.py` 通过（文本与交接结构校验，不等同生成视频实测验收）。

# v9.1.0 — 全流程部门接力（2026-11-24）

- 统一三档的来源锁定、视听分镜、正文编译、交稿复核；轻量档不建工程，但必须按任务实读摄影方法，复核不通过先退回责任工序。
- 新增轻量 `light-deliver` 与工程 `deliver` 交稿检查。时长、镜号、原句、每镜六项音效和实际引文缺失时阻断；双轨逐稿核对，返修或正文变更后不能复用旧放行结果。不改完整模板、专业库或本机安装。
- 现行摄影工序补焦段取舍与逐镜交接，编译保留实际取景与已锁定焦段，不增加投喂模板栏目。
- 分镜首稿也先在后台复查：复用 `light-deliver` 检查实际分镜、运镜描述和两侧切口引句。失败退回责任工序，不要求单独分镜先编译成提示词。
- 先定整场观看规划，再排逐镜。独立分镜在起稿前检查计划交接，交稿按计划追查关键变化的实际镜头和揭示顺序；不设景别、特写或镜数配额。
- 单段完整提示词也接入同一整场观看规划；逐份核对实际画面里的焦段/视角、机位取景、固定或运动及看点顺序。拒绝重复观看任务及无前后画面证据的长留镜；不设六秒上限，不动模板和分层音效。
- 「全流程」用同一个入口调度部门接力。剧本先交可拍底稿，每站凭当前上游成果开工；摄影先锁镜头，声音再按镜交六项，编译据实写入，复核后才交付。返修使该站与下游失效，不移专业文件或改投喂模板。
- 独立发布分支 release/v9.1.0-handoff；沿用 8.2 数据合同与原完整模板，不替换既有分支、标签或本机安装。交接、正文结构与成片验证分别记录。

# v9.0 — 六项专项、分轨交付与规则隔离（2026-11-23）

- 写实打斗、特效打斗、冲击帧、导演交接、跨风格分镜和表情六项专项按事件接入工序；保留完整模板、逐镜六项音效及现行交付优先级，不新增工程工序。
- 发行版带自有专业导法与附页、内置 128 项招式特效和 36 项打斗编排，不含第三方原包、词库、样图或工具。专项可随仓库运行，也可随五文件纯文本包手工使用。

- 直投动作句改用本镜可辨认的主体、空间参照、作用点及可见反馈；制片意图不顶替画面，已定细节、切点和独立六项音效保留。

- 交付前增加静音读画面：关键打斗从双方可见的对抗读出局势变化，短插镜只检查自身看点；复核在后台，不删改逐镜六项音效。

- 默认复制稿保留完整模板及每镜六项音效；仅明确要求精简才压缩派生稿。

- 补同场景下的粒子与爆发写法对照；主特效压缩为直投稿时保留可辨认的相对运动、材质反馈或显露时刻，后台去名对读，不新增前台栏目。

- 保留完整投喂模板与专业方法；五份共用方法按角色下发原文所需章节，主责仍读全文。五个工序的冗余提醒合并，公共验收边界集中到入口。
- 历史导演、分镜和表情规则迁入 _archive；五文件 UTF-8 导出采用现行规则白名单，不带旧模板、脚本、资产或历史内容。检查见 [第一阶段验证](maintenance/validation-rule-isolation.md)。
- 补齐五文件纯文本版的离线手工流程与必要规则；未附分类库、工具接口和溯源资料分类声明，新增未归类依赖检查。全稿显式时码要求提交排期、正文与排期数字逐镜一致。见[验证](maintenance/validation-offline-explicit-timing.md)。
- 绑定运行按事件和需求加载对白、表演、声音和招式特效方法；不预载无关规则，完整模板不变。规则包变动后，旧检查结果单独标注；刷新只回退首个受影响工序及其依赖工序，不重做有效前缀。
- 工作区新增双轨交付：全集共用页一次、逐段完整主稿和可独立使用的直投稿；旧任务保留原合同，不更新既有导出或安装副本。

- 工作区新增极速直出、高燃重构、完整工程三档；高燃重构锁核心因果与下集钩子，取消未指定画风时的真人预设。

# v8.2.3 — 剧情因果、切镜与长对白（2026-11-21）

- 根据主人两天使用反馈，排镜前核对触发、决策者、行动及跨场结果；切镜先查观看重点变化，再决定留镜、反打或改变机位。
- 先保护串行因果、首次线索和关键反应，再叠加可并行的对白与走位；后台对照正文和实际采用素材，不以时码齐全代替语义核对。无新镜长限制、前台栏目、工序或数据字段。
- 补对白中的景物插镜与空镜：区分证据、方位与气氛，给出随对白/视线入镜、回切或不回切的方法；同场对白连续发声，编译保留真实切点，验证反查关键反应和声源。原模板不变。
- 摄影补长对白排镜：先按说话意图找转折，再试原镜能否读清，保护关键反应和自然停顿，不规定切镜数量。
- 发布范围仅「新版」分支；投喂模板及 8.2 数据合同不变。不含私人参考图、生成稿或缓存。验证见 [文字对照与回归](maintenance/validation-story-cut-quality.md)；安装与成片验收单独进行。

# v8.2.2 — 新版分支更新（2026-11-18）

- 增配乐主题线（动机、变奏、高潮触发、现场声让位与恢复、收束）及复杂主招逐环因果取证；用《照岳·法天象地》做局部引句与删环/高潮错位反例。不改投喂模板和运行合同。
- 主特效补可见变化链：成形、推进或传播、受力、余波各写实际过程与层间传递；特效、摄影、编译与复核同步，补裂面、回弹护盾和液态变身对照。
- 新增可选段尾交接镜：多人续生成时在逐镜末尾预留约0.2秒固定高位斜俯视，供抽帧交接；计入生成、不进成片。不需要时整项删除。
- 发布范围仅「新版」分支；仍沿用8.2数据合同，不含本地样片、缓存或私人附件。旧运行上下文按既有流程重新获取。

# v8.2.1 — 新版分支预览（2026-11-18）
- 按主人要求将本轮累计改动上传至`新版`分支，原release/v8.2.0不变；同步README、分发名称及库版本/数量元数据。不含outputs测试作品、缓存或私人附件；不等同安装或正式视频效果验收。
- 2026-11-18补六项前置创作：剧情事件、对白关系、人物道具、场景空间、美术材质、灯光色彩；各含具体设计选择、专业接口/返修和条件案例。创作准备区分固定/授权/不适用，决定进入sources/globals/requirements；负责模块及compile/validate实际加载全文，保护具体过程而非标签。无新schema/工序/模板栏目，不改已确认原句；新增完整贯通示范。验证见maintenance/validation-preprompt-six.md。
- 2026-11-18全面补分层音效：真实声源/材料/机制的起声、持续与退场，动作/特效/环境三层及同步、主次、空间与跨镜承接。模板音效段改为六项，声音及五接口工序实际加载共用方法；逐镜复核内容而非只数标题。追逐战另存12镜分层音效示范，画面/对白/时码不改。未核听未生成媒体，验证见maintenance/validation-layered-sound.md。
- 2026-11-18修关键视觉兑现：不只列特效层名，先设计形成与层间联动，再给时间/镜头；授权补充来源通过现有requirements登记主看点，source和五工序实际获得方法，编译给独立引句、语义复核拒收只有名称的展开需求。新增对白必须重查观看预算；补法相/剑海/对白超载/普通小招四类具体对照。不新增schema，不改模板或作品。验证见maintenance/validation-visual-fulfillment.md。
- 2026-11-18全面补情绪/表情：事件感知与跨镜轨迹、眉眼口颌局部关系、身体任务、混合与掩饰、非对白声音、环境/摄影可读性、编译保真与引句复核；重写表情专项，移除固定2—4通道/克制默认/强制近景等配方。六工序实际加载共用方法，其余模块明确接口；不改模板/作品/安装，未成片验证。见maintenance/validation-emotion-overhaul.md。
- 2026-11-18补招式/特效联合设计：视觉身份、内部层次、人物驱动、展开攻击、碰撞与残留；接入action/vfx/camera/compile/validate实际context。明确专业需求与方案权限、编译具体看点保真、表现力引句复核和容量返修，替换默认少量辅助层的倾向。不增模板栏目/必填字段，不改作品或安装副本，原创文字对照未成片实测。验证见maintenance/validation-move-vfx-design.md。
- 2026-11-18分开整场与单镜节奏，新增动作节点/信息可读性/前后承接的切点方法，允许0.5秒短镜，不设1.5—3.5秒档位或6秒硬上限；长镜需有观看收益，不因动作尚未结束一直不切。action/camera/compile/validate实际加载，不改模板/作品与生成时长接口。验证见maintenance/validation-shot-rhythm.md。
- 2026-11-18补整场节奏规划：按剧情目标、强弱/信息变化和转折安排时间预算及观看节点，不固定九段或机械均分，也不以非等长自动判优；source/action/camera/compile/validate实际加载共用方法。不新增工序或必填字段，不改模板及现有作品。验证见maintenance/validation-scene-rhythm.md。
- 粒子/宏大特效再扩8类64条，总库18类128条，含万剑归宗、法天象地（兼容“法天相地”检索）、爆炸光炮、雷暴、粒子群、复合场域与消散余波；补粒径/主运动/密度/接触/寿命方法，不把强效果统一弱化。自动候选仍默认2类，显式ID跨更多类时不截断；旧64条页面与36条打斗方案保持。验证见maintenance/validation-particle-grand-effects.md，未视频实测。
- 补强具体方案库：原48条特效保留ID并逐条补情境、应对分支、原创正文例与纠错，另增16条，共10类64条；新增9类36条打斗编排。action/vfx实际按ID、完整名及关键词匹配最多2类全文，新增action_candidates并纳入现有规则回执。外部成片制作记录与官方示例工程单独登记，不将本库原创转译标成模型已实测；详见maintenance/validation-combat-vfx-library.md。模板、工作台及安装副本未改。
- 写明创作推导优先级：主人要求与已定剧情→戏剧目的→观看重点→视听方案→可执行性→防漏交付；入口指向各专业实际加载的共用规则。摄影补充关键节点的条件取舍，不以少切保连续、固定保稳定或多切求丰富替代设计；不规定镜数，不改变调用顺序、模板或既有测试稿。
- 全面补强已盘点的11份专业规则：扩写因果与许可、交锋构造、镜头观看关系与方案代价、表演意图、听觉视点、特效机制与材质尺度、九格观察状态及正文融合；增加条件对照与具体纠错。来源及阅读范围登记于references/method-evidence.md，方法本地执行，不以链接替代正文或默认联网。此次不改投喂模板、后台检查及48条特效库；验证见maintenance/validation-professional-methods.md，文字与交接检查不等于视频效果验收。
- 依主人确认，保留全局/资产/片段与时间段大结构，只将逐镜内部改为摄影、动作、表演、特效与环境融合的连续描述，台词/音效按需保留。原分项维度迁到后台防漏，编译与验证反查融合损失，不强制固定准备—接触—收势句式。
- 依主人后续要求，将“动态元素复核”和“完成检查”从投喂模板迁到prompt-backstage-checks.md，编译与验证实际加载后台规则；必要变化融入对应正文，不把复核栏目或结论交给视频模型。
- 依主人后续明确授权，将主人提供的新提示词模板全文写入references/video-prompt-template.txt并接入编译context；当前用户格式仍优先。同步交付规则的默认时码表达，保留模板原文，不强制逐段切镜或新增事件。
- 此前曾依主人要求删除旧空白模板及其加载；本条为历史操作记录，当前使用上述主人新模板，删除阶段及更早的模板不变核验不代表现状。
- 增加模型执行的创作准备契约，区分忠实改编、授权扩写与仅补拍法；只扩写可独立交付，不强制生产流程。保留原文与授权补充的来源、固定项和待确认记录。
- 收紧动作、表演、摄影与编译的决策边界；人物反应拍法和凤凰案例迁入摄影资料，保留方法，不以缩短文件代替职责划分。
- 需求可显式登记microexpression/vfx-techniques专项，无需依赖中文触发词；校验白名单、专业及数组，实际全文装入context，复用覆盖、补调和旧回执失效。
- 保留8.2运行合同与不带专项声明的旧底稿；未修改工作台或安装副本。验证见maintenance/validation-v8.2.1.md；不声称模型扩写稳定性、语义零遗漏或成片效果已通过。

# v8.2.0 — 创作规则及调用核验（2026-11-16）
- 核对全稿来源、资产与专业事件交接，实际发送内容和规则回执一致。
- 分离生成时长、排期和投喂正文的节奏，明确本机、工作台与独立模块的实际调用范围。
- 细化语义复核、台词、声音、特效与九宫规则。兼容历史主稿与样例，旧运行合同重新 init 并归档。
- 通用和内置模板正文保持原样。

# v8.1.0 — 需求覆盖、执行中补调与原文反查（2026-10-23）
- 登记事件/对白/约束需求，依据结构、声明与保守信号补专业；discover允许原文有据的中途补调并存档下游失效结果。
- source逐段登记；compile/validate逐需求给正文引文或位置，缺项阻断。context回执约束规则和上游版本，但不证明模型理解。
- 对白以原句发声单元和位置核对，修复“好。”与“车票收好。”嵌套误报；旧8.0运行记录需重新init并归档。
- 历史回归覆盖补调与逐项证据。零遗漏、独立模型生成稳定性、实际 token 费用和成片效果仍待验证。

# v8.0.1 — 摄影观看任务与氛围表达（2026-10-23）
- 摄影主动评估人物反应、道具细节、关系景与环境/静物空镜；不设比例或固定数量。
- 表演、编译、验收同步职责；检查过宽丢细节以及过切打断反应两种问题。
- 保留原剧情/对白和衔接，不修改模型接口、工作台或其他技能。对白子字符串误报继续记录为未修复。
- 验证：活动规则/链接/版本检查、既有流程与数据测试，以及摄影文字案例。成片观感待验证。

# v8.0.0 — 分层调度与事件独立存储（2026-10-23）

- 新增程序化任务计划、按工序上下文、顺序提交、字段权限、版本指纹和最多两轮返修；模型仍负责意图解析、创作与语义检查。
- 明确讨论/方案与技能修改授权的边界；规则按职责归属，模板与具体案例分离，原细节保存在专业模块或历史目录。
- 工作台九格仅生成观察草稿，不覆盖完整事件与对白；时长由事件计算，旧工程缺完整事件/覆盖核对时只能草稿编辑保存。离线HTML嵌入新事件核心。
- 验证：22项Python测试、7项JS测试、6项隔离浏览器场景、真实CLI六工序串跑和技能基础校验通过。串跑使用保存的同一助手编写样例，不称独立模型盲测。
- 未验证：真实token费用、复杂任务的独立生成稳定性、图片/视频及声音效果。程序字段门禁不证明原文语义100%覆盖。
- 回退：v7.13-baseline-20261023；私人项目与用户附件不进入发行包。本机更新保留原有私人目录。

# v7.13-baseline-20261023 — 本机现行版基线

- 保存本机 v7.13 规则、模板、启动器及工作台代码；清单记录逐文件SHA256。
- 排除私人项目、生成图、输入附件和项目交接对话。仓库旧版保留在父提交。
- 本基线未重构规则、修复工作台或验证成片；包内旧版本名称原样保留。
- 验证：源文件复制哈希一致；实际上传后核对远程SHA。

# v0.4.4 — 高速武打、战局规划与组合库（2026-10-05）
- 新增腿法运镜案例、高速拳脚与环境借力案例，以及按需检索的动作、武器和特效组合库。
- 补充群战规模、持续敌压、剧情目标与结果规划；打斗默认高速短促连续，保留当前用户节奏要求及重型武器等例外。
- 修订特效规则，按机制、材质和作用强度安排建立、运动、反馈及结束，避免强制全高速、全破坏或本段消散。
- 扩充对应调用入口与人工投喂复核；保留亡灵天灾式连续视频正文，不引入新的固定节点数或招数要求。
- 验证：包结构、活动链接、语法及现有回归检查通过，发布范围与敏感信息检查通过；本次上传未生成新图像或视频，不据此宣称实际成片效果通过。案例中的用户确认与助手观察继续分别记录。
- 本次仅上传Skill资源及版本记录，不上传外部用户附件、生成视频、缓存、备份或凭据；未融合本聊天检索的MOKE候选Skill。

# v0.4.3 — 战斗事件展开与当前仓库首次同步（2026-10-05）
- 将《亡灵天灾》的战斗事件展开思路纳入通用视听核心：敌方威胁、身体/兵器运动、攻击路径、接触、目标反应、环境末态和声画联动。
- 新增按需原文案例battle-event-expansion.md，区分原文方法与实际成片验证；不把《万相焚墟》的视频证据混用为本案例证据。
- 保留亡灵天灾式连续视频正文；不强制固定节点数、神通或原参考剧情。
- 本次同步上传skill资源与Bug/维护记录，不上传外部参考视频、源附件、生成投喂稿、备份、凭据或运行缓存。
- 验证：上传前重新执行包检查/已有回归与文件检查，结果见本次上传回执；不据此宣称生成效果通过。实际跨故事、兵器交接与成片效果仍待测试。

# v0.4.2 — 节点摄影与运动展开
- 明确区分人物速度与相机速度，补充运动起终态、相机路径、构图尺度、焦点及特写退出。
- 在投喂检查加入逐节点正文证据要求，不以“快速跟拍”等词语出现视为完整。

# v0.4.1 — 高速穿行参考案例
- 收录《万相焚墟》高速穿行、移动中连续攻击与沿途结果的原文及已观察成片表现。
- 无神通兵器改写单独标为未成片验证，仅在相关任务按需调用。

# v0.4.0 — 通用视听执行重整试行版
- 新建av-core.md和prompt-execution.md，统一规则归属、视频必读集合、正文转换和验证状态。
- 分离打斗战局设计与通用视听表达；16份相关旧专项退出默认视听路线但保留历史资料。
- 保留九宫、资产、工作台与执行脚本源文件；修订文字检查不等于实际画面通过。
- 当时回归：88项JavaScript、9项Python通过；三个短人工文字案例不能证明自主生成或泛化成功。

# v0.3.15—v0.3.21 — 本轮较早修改补记
- 扩充特效表达；增加通用力量、速度、主动对手与动作摄影规则。
- 去除已定位的正文长度告警、固定对白字数范围和旁白封顶；后续重整补清理已发现遗漏，不宣称全库历史限制全部消失。
- 强化描写完整度、禁止默认简化与正文/后台隔离；Bug独立维护，平时不加载。
- 本段为已有修改的回溯补记，不伪造每个历史版本的独立发布或成片验收。

# v0.3.9 — 通用逐格线标修复
- 新增具体线标计划、整板/单格/纠错稿输出、出图预检和逐项成图记录。
- 错色错线型、箭头无起终点、关键类型缺失、未经查看/接受偏差、旧图版本记录均阻断相应步骤。
- 工作台增加规划/核验操作；旧项目继续可编辑，正式确认须补新契约。
- 修改不保证模型漏画消失；本轮没有重新生图，也不修改视频正文/角色卡。

# v0.3.8 — 九宫/正文修订桥梁
- 新增显式同步至对应事件、仅作分镜调整保留原稿及审计记录，未同步修订不能绕过确认/最终导出。
- 事件改稿刷新自动镜头值，全局改稿更新继承锚点并要求复审；版本回退重新同步。
- 原台词与时间不自动改写，不机械增加节点，不修改亡灵框架或角色卡。

# v0.3.7 — fengfeng漫剧
- 用户指定融合Skill名称为fengfeng漫剧；原内部调用名改为fengfeng-manju，显示与工作台标题同步。
- 原项目package_type与缓存标识保留，避免已有工作JSON失效；视频正文、九宫、角色卡及逻辑未改变。
- 独立目录及新包，不覆盖原Skill、旧候选或历史ZIP，不自动安装。

# v0.3.6
- 补SG分组验证、场景独立子任务、父代真实参考解析和多模态附件/本地文件交接。
- 真实分支执行证据记录于独立验收目录，不把模拟确认或模型偏差记成主人通过。
- CAP03仍未自动加分；子代/场景画面偏差、音频试听及未覆盖的原专项仍待验收。

# v0.3.5
- 仅修复完成前剧情覆盖门禁及明确连续模式的段缝状态检查。
- 其他SG、多模态、资产子任务和全源矩阵问题不在本轮修改；未改正文及角色卡。

# v0.3.4
- 默认角色资产卡采用主人指定展示板完整模板，原标准保留legacy选项。
- 新旧模板不混用；未改变九宫与亡灵正文，未执行生图或安装。

# v0.3.3
- 恢复P4投喂检查独立入口，新增源文件验证映射。
- 显式剧情单元未覆盖/未知来源：草稿告警、完成稿阻断。
- 标准角色卡请求对齐面部特写+无头正/侧/背及细节/色表。
- 以上不表示源功能全量执行验收通过；资产卡重新出图及SG/多模态仍待验证。

# 变更记录 — fengfeng

## 0.3.2 最后一轮源行为复核
- 源事件修改失效详细格状态，未审核引用阻断最终输出。
- 资产细特征/拓扑、状态快照/剧情细单元/角色调度完整交接。
- 旧工程逐段保留场景人物，不再所有段使用首段设定。
- 状态引用解析到实际定义，未定义快照不能冒充完成。
- 原评分作历史记录，本轮不据旧95声称无损。


## 0.3.1 统一画风与图例
- 整板/单格/工作台共用一套六色图例；分镜铅笔和视频风格分离。
- 风格样板定点统一动作箭头与灰度眼睛，原包不覆盖。
- 固定/未指定运镜不画蓝箭头，视线用青色虚线。


## 0.3.0 源功能补迁移候选
- 恢复铅笔样板、图例和SEG/SHOT/真实REF，分镜/视频风格分离。
- 格稿恢复对白音效、起止状态与表演来源/链；生产计划传递假设/待决定。
- 最终导出恢复修订记录，显式旧工程迁移保留快照并取消确认。
- 通用检查器新增画幅、OS/VO、语气、对白预算、姿态/景别等启发式告警。
- Codex专用交接、P0/P1/P2审查及声音避让恢复；H3和其他平台排除。
- 不宣称C1~C20全部等价或全语义检查；旧95不能作为无损证明。


## 0.2.2 验收交付候选
- 补当前生成器战斗/多人跨SEG真实出图链路与六类事实对照证据。
- 整理验收规则旧状态和检查点计数文案。
- 按主人明确的功能/模型偏差边界分层记录，保留原25项权重。
- 核心实现未额外改模板，不恢复H3，不自动安装。


## 0.2.1 定点细查修复
- 未选模型保留unspecified及待选择，不擅自默认2.5。
- 无效实体清单拒绝，不静默转成空数组；配置/模型类型检查补齐。
- 不改视频骨架，不追加生图或API连接。


## 0.2.0 实现候选
- 补统一生产、资产四视与亲缘依赖、质量流程、平台工具交接入口。
- 新增生产计划CLI与真实文件素材登记，主稿仍亡灵架构，未登记素材不伪装引用。
- 完整能力索引与来源去向同步；H3依主人要求停用。
- 实现与细节验收分离；没有新100分评分，不自动安装、不联网提交视频。


## 0.1.2 候选
- 普通分镜生图补传表演与期望可见状态。
- 整板与单格纠错复用同一事实描述，纠错不再添加后台REF标签要求。
- 补充观察位、持物与末态核对及同链路测试要求。
- 核心23项、工具4项、浏览器8项通过；非完整合并验收通过。
- 模型API适配仅登记，未安装、不替换原Skill。

## 0.1.1
对白插入顺序、素材逐ID校验与异常输入检查修复。
