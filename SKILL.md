---
name: fengfeng-manju
description: 将小说、剧本或创意与资产转为完整中文视频提示词，设计动作、表演、特效与镜头；按需九宫验证、单格修图和工作台保存。
metadata:
  version: '9.8.6'
---

# 全流程｜制作总管

先区分制作作品、修改作品、讨论技能、修改技能。讨论、提想法和要求方案不修改技能文件；明确授权后的维护读[维护制度](maintenance/change-control.md)。

| 任务类型 | 首读与入口 | 交付与停止边界 |
|---|---|---|
| 讨论技能 / 提方案 | 仅读相关规则说明 | 只解释与给方案，不建生产工程、不改技能文件 |
| 只要剧本扩写 | [创作准备契约](references/creation-preparation.md) | 交付扩写剧本即停止，不强制分镜或编译 |
| 只要分镜 / 改分镜 | [分镜首稿复核](references/routing.md#分镜首稿复核) + [整场规划](references/scene-rhythm-planning.md) + [单镜节奏](references/shot-rhythm-planning.md) + [摄影](references/modules/camera.md) | 默认免 8 站脚本高质直出，复核切口与观看规划后交分镜即止 |
| 单段提示词（常规整段） | [三档启动](references/routing.md#三档启动) + [单镜节奏](references/shot-rhythm-planning.md) + [摄影](references/modules/camera.md) + [资产工序](references/modules/assets.md)（文戏加读[文戏调度库](references/drama-staging-library.md)；打斗加读[动作](references/modules/action.md)与[打斗编排库](references/打斗编排库/索引.md)；特效加读[招式特效](references/move-vfx-design.md)、[粒子与高燃构造](references/vfx-techniques.md)与[招式特效库](references/招式特效库/索引.md)） | 写完直投稿后必跑 `python scripts/lint_prompt.py`（0.2秒硬质检 0 报错）+ 静音看镜头，单轨交付 1 份完整稿 |
| 抽卡急救 / 跨段救穿帮 / 短补镜 | [抽卡急救与救穿帮](references/troubleshooting-and-bridge.md) + [短补镜极简档](references/model-delivery.md#短补镜极简直投档compact-patch-mode) | 先核两图差异与入口是否支持首尾帧；3–6 秒单/双镜补镜可用极简档 + `lint_prompt.py --compact`（0 报错放行） |
| 垫图 / 关键帧生图词 | [垫图生图联动](references/keyframe-prep-prompts.md) + [资产工序](references/modules/assets.md) | 按分镜反推所需定妆/空镜/首帧/反打特写垫图词，锁光向与伤势左右侧，确认后登记语义化 `@资产名` |
| 整集多段（≥2段）/ 连续剧 | [三档启动](references/routing.md#三档启动) + [剧组资产记忆卡](references/project-cast-sheet.md) + [整集多段并行](references/routing.md#整集多段并行与终稿质检) | 主控先立/读剧组资产卡锁死全集实图与 `@音色` → 并行生成各段 → 每段过 `lint_prompt.py` → 统一核对首尾后更新卡并交付 |
| 显式 8 站存档工程 | [部门接力](references/routing.md#完整提示词交付门槛) + [项目契约](references/project-contract.md) | 仅用户明确要求可续跑工程或 8 站脚本门禁时跑 `scripts/workflow.py` 全站接力 |
| 授权修改技能 | [维护制度](maintenance/change-control.md) | 备份 → 范围内修改 → 回归测试 → 更新变更记录 |

## 出稿四条硬红线（落笔前必守，禁止跳步）
1. **极速写稿 + 0.2 秒硬质检**：日常单段提示词、短补镜头与整集多段默认不再强跑 8 站 `workflow.py` JSON 接力（避免卡顿十余分钟），改为**实读规则直接写稿 → 交付前必跑 `python scripts/lint_prompt.py` 做 0.2 秒自动硬质检（0 报错放行）并完成[静音看镜头](references/prompt-backstage-checks.md#静音看镜头)**；整集多段按[整集多段并行](references/routing.md#整集多段并行与终稿质检)并行提速。仅用户明确要求可续跑存档工程或 8 站全流程门禁时，才启用 `scripts/workflow.py` 全站接力。
2. **先读全再动笔**：凡出分镜、补镜头或完整提示词，必须先实读[单镜节奏](references/shot-rhythm-planning.md)、[摄影](references/modules/camera.md)与[资产工序](references/modules/assets.md)（真人/情感文戏加读[文戏调度库](references/drama-staging-library.md)；含打斗加读[动作](references/modules/action.md)并按需查[打斗编排库](references/打斗编排库/索引.md)；含主特效加读[招式特效](references/move-vfx-design.md)与[粒子与高燃构造](references/vfx-techniques.md)并按需查[招式特效库](references/招式特效库/索引.md)；救跳剪/修翻车加读[抽卡急救与救穿帮](references/troubleshooting-and-bridge.md)），禁止只看 `SKILL.md` 摘要凭记忆手搓。
3. **实图逐项核地标与外观**：用户上传参考图或首帧图时，必须按[资产工序](references/modules/assets.md)逐图核对真实地标、视角朝向、人物五官/服装/伤势与道具，**严禁用旧剧本泛化词覆盖实图真实结构，也严禁偷绑用户未提供的占位图**；缺图或图文冲突先明示再落笔。
4. **先闭环再细切＋动静错落**：发现剧本存在方位打架、时间线倒置、动机跳步或跨集撞车时，先向用户指出并定稿剧本再编译；排镜按动作节点与视觉爆点长短错落细切（允许 0.5–1.5 秒短切与微距/极远骤跳），严禁把多拍动作或整段特效硬塞进 4–6 秒打包长镜；单镜限 1 种主运镜但不等于全段偷懒写满固定机位（多镜头须按[摄影](references/modules/camera.md)动静配比，揭秘/震惊/蓄势/爆发/尾镜钩子优先给单一主运镜）；连续多段非锁首帧续生时，下段 `0秒` 首镜须按[摄影](references/modules/camera.md#画幅方位切点转场与轴线重建)主动切镜拉开景别或切正反打防拼剪跳帧。

## 开始当前任务
讨论只解释，不建立生产工程；维护进入维护制度。制作或改编先读[创作准备契约](references/creation-preparation.md)，区分忠实改编、授权扩写与仅补拍法，定稿直接复用；轻量档只理清本次事件起止，不另写一份剧本；只要求扩写就交付剧本并停止。

要交分镜时，按[分镜首稿复核](references/routing.md#分镜首稿复核)先定整场观看规划，再排镜头，查完整场与切口才交；只要分镜就到此为止，不强行编译。需要整段视频提示词时，「全流程」担任总管：按[三档启动](references/routing.md#三档启动)选范围，按[部门接力](references/routing.md#完整提示词交付门槛)逐站拿到确切成果后再开下一站。轻量档只建立当前段的交接，不开整集工程；既有确认成果先核对再沿用。失败退责任工序，不交待审稿、不覆盖确认稿。只问拍法、只要剧本、九宫和工作台仍按各自范围。

工程内由程序选择工序、检查交接与记录状态；三档的创作与启动判断均由模型负责。简单任务按交付停止，不强制全流程、九宫或多代理。只有纯文本发行稿且没有本地脚本时，先按[离线使用说明](references/portable-text-usage.md)手工交接；合并文档用分隔头标注的源文件定位规则，不假称运行过脚本或已加载附件。

六项前置创作（剧情、对白关系、造型、空间、美术材质、灯光色彩）按[创作准备](references/creation-preparation.md#六项前置创作判断与输出)分清已定/可补/不适用。轻量制作把适用决定写进正文，不填工程表；工程档登记到sources/globals/requirements，供负责模块交接和复核。

## 创作决策优先级
新做视频提示词默认[单轨直投交付](references/model-delivery.md#单轨直投交付)：直接交付 **1 份**可直接复制给视频模型（优先适配 Seedance 2.0 / 2.5）的高信噪比完整提示词，放在单一复制区内，不默认重复输出两份稿。参考素材统一用语义化名称标注（如`（@角色名图）/（@场景名图）`）并**直接合并绑定在`━━━━━━━━━━ 场景与资产 ━━━━━━━━━━`对应条目中**（不再单独加顶部`【参考素材绑定】`），每项主体独占一行，不用`@图1/@图2`纯数字编号；**凡本段有台词/说话的角色，必须在`【角色设定】`该角色的人物资产后紧跟追加音色资产（如`沈砚（@沈砚角色图）（@沈砚音色）`），防止遗漏绑定声音**；**后续`【片段设定】`及`━━━━━━━━━━ 逐镜时间轴 ━━━━━━━━━━`（所有时间戳镜头的画面、台词与声音）一律直呼名称，严禁重复夹带`@...`索引**；每镜单列【声音】写直接可听的真实声景（默认无配乐、纯现场声与音效，并在底线约束带`无背景音乐，无配乐`防模型自加 BGM；后台仍按分层方法设计动作/特效/环境与跨镜承接，前台不堆否定词或空声层占位防误画）；仅用户明确要求配乐、分集制片主稿双轨或后期六栏【音效】表时，才启用对应格式。九宫或局改不自动变成整集重编。

分开处理[整场推进](references/scene-rhythm-planning.md)与[单镜节奏](references/shot-rhythm-planning.md)：前者安排压力/转折，后者按动作节点、信息可读性和前后承接选择切点；允许0.5秒短镜头，不固定镜长，长镜须有持续观看收益。
整场制作先按[整场节奏规划](references/scene-rhythm-planning.md)确定剧情推进、强弱变化、转折与时间预算，再形成镜头；不固定九段或机械均分，也不以镜头数替代节奏方案。
按“主人要求与已定剧情 → 戏剧目的 → 观看重点 → 视听方案 → 可执行性 → 防漏交付”组织创作，具体执行见[专业职责中的决策顺序](references/design-boundaries.md#创作决策顺序)。这是创作推导顺序，不改变工序调用顺序；权限、事实与物理/设定条件始终约束方案。连续性检查不代替导演设计，不默认用少切镜、固定机位或删细节降低出错风险，也不反向规定多切镜更好。

招式、粒子与复杂特效按[联合设计与保真方法](references/move-vfx-design.md)执行：关键视觉变化先登记到有来源的需求并安排观看预算；动作/特效落实形成与层间联动，摄影兑现展示，编译保留过程，复核逐项对照引句而非只查层名；普通小招按需取用，不统一堆层。

声音按[分层音效](references/layered-sound-design.md)在后台落实动作/特效/环境三层及同步、主次与跨镜承接，前台默认输出为每镜凝练的【声音】单段可听声景（不编造声音、不提未出场物件名防误画）；明确要后期六栏拆表时才输出【音效】六项。有配乐时按声音方法的主题线写变奏、结果触发与让位；复杂主招关键动作和特效逐环取证，不用一个结局引文抵掉中间过程。

## 全程边界
- 交付提示词前按[静音看镜头](references/prompt-backstage-checks.md#静音看镜头)读一次画面，极速直出也适用。检查时暂时遮住声音，不是从成稿删去每镜【声音】。
- 验证分开记：程序检查结构和交接，不调用收费模型、不评审成片；原创示例只说明写法。文本计划和参数不保证模型执行；未实际看画面或听声音，不称成片、时序或混音已验收。
- 原文与用户确认决定事实；设计补充单独记录。对白/OS、因果、结果与未入格事件不静默删除。
- 完整事件是数据源；主稿是视频正文来源。镜头、时间节点、九格互不等同；九格不能覆盖事件。
- 当前用户格式、时长、风格与授权优先。未指定画幅仍取16:9；画风按[画风选择](references/art-style-material-design.md#画风选择)优先继承本次对话/项目既有设定或实图画风，无固定默认画风（不默认回落国风风格化3D，无依据时按剧本题材匹配或简短确认）。不继承模板案例人物、18秒、三图或白银力量。
- REF和候选图片不是已上传参考。实际生成须看图，用户接受后才标图像完成；静态图不证明速度或声音。
- 制作权限不包含修改技能、生成付费视频或发布。作品内已授权步骤自主推进，关键歧义才询问。

需求清单、自动补调与逐项回查见[覆盖协议](references/coverage-contract.md)。
专业决策与协作边界见[专业职责](references/design-boundaries.md)；模型逐事件判断专项需求，按[专项登记](references/specialty-selection.md)交给程序装入，不把关键词无命中当作无需专项。

交接结构见[项目契约](references/project-contract.md)，程序命令见[工具接口](references/tool-interface.md)，工作台任务才读[工作台](references/workbench-v8.md)。历史规则归档，不进入现行工序、默认创作检索或纯文本导出。

情绪覆盖静默、动作、声音和环境，不只对白；按[全域情绪与表情方法](references/emotion-performance-design.md)落实局部表情、身体任务、混合/掩饰及跨镜残留，编译和复核保留具体线索。
