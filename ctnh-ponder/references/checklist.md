# CTNH Ponder 落地检查清单

逐条打勾；任一条不满足就不要声称完成。

## 新建场景

- [ ] storyboard 由蓝图 + `scripts/build_storyboard_nbt.py` 生成，没有手工拼二进制
- [ ] y=0 铺满地板；机械用安山机壳，电力用列车机壳，魔力按[系列样式](storyboard-nbt.md#mana-floor)核对四角、边框和中点
- [ ] 地板尺寸 = 结构水平外接矩形每边外扩 1 格（每轴 +2）
- [ ] 多方块结构逐条对照机器定义的 `pattern(...)` 还原，`Predicates.air()` 的符号未放方块
- [ ] 主方块标了 `"controller": true`；朝向类方块为 `facing=north` + `upwards_facing=north`
- [ ] 不对称结构的 K/E 等能力符号已按 `BlockPattern` 映射核对，未发生左右镜像或能力仓错位
- [ ] 场景中新放置的朝向类仓室显式设置了 `FACING`；`facing`、`pointAt` 面与当前镜头可见面一致
- [ ] 不同能力仓使用不同 outline 颜色，并逐个确认文案目标不是相邻的另一仓室
      （`RotationState.NONE` 的机器如桶/储罐例外：写 `"controller_props": false`，不带朝向属性）
- [ ] 若结构里有 GT 管道，该方块的 `nbt` 写了 `connections` 位掩码（竖直贯通 = 3）；
      否则场景里会是一根没连上的光柱
- [ ] `--print` 的 footprint 与 `aisle` 一致，`--check` 无 warning
- [ ] 锚点是注册对象，用 `<RegistryObject>.getId()`，没有字符串拼 id
- [ ] sceneId 稳定、蛇形、模块内唯一（跨模块避免重名）；不要求与 storyboard 文件名一致
- [ ] 已从 `addStoryBoard("<path>", <Scene>::<Method>)` 指向的方法里读取 `title(...)` 第一参数确认 sceneId；
      NBT 路径只由 `addStoryBoard` 的 `<path>` 决定
- [ ] storyboard 位于 `src/main/resources/assets/<modid>/ponder/<path>.nbt`，与 `addStoryBoard("<path>")` 完全对应
- [ ] 场景类使用模块 `*PonderSceneBuilder`（继承 `CTNHPonderSceneBuilder`），文案全走双语重载
- [ ] 场景以 `title(...)` 开头、`markAsFinished()` 结尾，步骤间有 `idle` 与 `attachKeyFrame`
- [ ] 同一机器的多个相关思索可共用一个 Java 类，但各自有独立静态方法、sceneId、注册路径和 NBT
- [ ] 文案描述的配方触发方式来自 recipe logic / capability 证据，没有把不存在的 UI 操作写进场景
- [ ] 推荐的演示分支有真实配方、capability 与逻辑支撑；没有把 Tooltip、注释或死代码当行为
- [ ] 若画面删块、内收、压缩间距或拆开摆放，台词已说明“剖视/仅为展示，实际需接回/保持间距”
- [ ] 连续动作的节奏按 tick 设计（20 tick = 1 秒；半秒间隔 = `idle(10)`），没有连续 `showText` 重叠
- [ ] 注册写入 `*PonderScenes.register`，带 tag（若非刻意不加）
- [ ] 无硬编码方块/物品 id；结构展示来自 NBT 与 `util.select()`，场景坐标与生成的 NBT 一致
- [ ] 未新增仅客户端类到 `common/` 引用链
- [ ] 讲"两种布局/两种接法"时用 `showIndependentSection` + `moveSection` 表达，没有为同一方块准备两份 NBT
- [ ] 粒子/流动效果用 `effects().emitParticles(...)`，锚点取方块中心，且不阻塞后续步骤

## 修改/扩展场景

- [ ] 插入或删除步骤后重跑 `runData`
- [ ] 未经用户要求，不改既有 Tooltip，包括小作文、吐槽和彩蛋
- [ ] `zh_cn.json` 与 `en_us.json` 的 ponder key 集合完全一致
- [ ] 没有孤立的 `text_N`（不存在对应 `showText`）
- [ ] 关键帧位置仍能覆盖新步骤

## PonderTag

- [ ] tag `ResourceLocation` 常量在模块 `*PonderTags` 中声明，命名空间为模块 modId
- [ ] 名称与描述走 `CTNHPonderTagHelper.registerTag`（双语），没有手写 lang key
- [ ] 调用链以 `.register()` 收尾；是否 `addToIndex()` 有明确理由
- [ ] 通过 `helper.addToTag(...)` 或 `addStoryBoard(..., tags)` 与组件关联，不是空 tag

## datagen 与验证

- [ ] `:modules:<Module>:runData` 通过
- [ ] `src/generated/resources/assets/<modid>/lang/en_us.json` 与 `zh_cn.json` 中 `.ponder.` 条目成对
- [ ] 用 `scripts/check_ponder_lang.py` 按 scene 前缀检查 `header`、`title` 和连续的 `text_N`
- [ ] 未手工修改 `src/generated/resources`
- [ ] 每轮新建或修改后用 `-PponderExport` 录制所有受影响的场景，逐场确认本次 MP4 可播放
- [ ] 已[查看实机视频](../SKILL.md#查看实机视频)或打开抽帧图片，核对开场、改动步骤和结尾的文案、遮挡、指向、UI 高亮与结构变化
- [ ] 已通过回放或连续帧核对动画和节奏，发现问题后修正、重录并复查，交付最新视频链接并说明实际查看范围
- [ ] 有条件时在游戏内验证组件入口、索引、标签、关键帧跳转和回退
- [ ] `spotlessCheck` 通过

## 边界与纪律

- [ ] 共享能力没有下沉到 CTNH-Lib，模块专属助手没有上移到 Lib
- [ ] 未改 vendored `GregTech-Modern`
- [ ] 上游注入（如有）放在 `mixin/<targetmod>/` 且登记进 `<modid>.mixins.json`
- [ ] 未触碰 `build/`、`run/`、`src/generated/resources`

## 机器 UI 场景

- [ ] 面板是**逐段**登记的：这一段要展示界面就必须有 `scene.showUI(ui)`，`show(ticks)` 留够演示时间
- [ ] 写入用的槽位/储罐序号按实机 UI 核对过（不确定就用 `outlineSlot` / `outlineTank` 在游戏里看）
- [ ] 配方同时要物品和流体时优先用输入/输出总成；等级按需求挑过（物品格 `INVENTORY_SIZE[tier]`、
      罐位 `TANKS[tier]`、单罐 `8000×(1<<2tier)`），没有让演示仓室装不下自己引用的配方
- [ ] 配方 id 抄自 JEI，且属于这台机器的配方类型
- [ ] 机器状态改动（覆盖板、工作/待机模型、输出口）与界面分开写，不依赖上一段的残留
- [ ] 要框配置器里的按钮时，这一段用 `showFullUI()`；裁剪版里那些红框会各报一行 error
- [ ] 没有自己搭控件树、没有自己摆「查看 UI 详情」按钮
- [ ] 改机器字段走 `MachineEdit`（`MachineEdits.add(...)`），没有直接 `modifyBlockEntityNBT` 就指望面板跟着变
- [ ] 同屏多块面板时确认过它们不互相压住（`showUI` 非阻塞，连续两条本来就会同屏；挤不开就 `.pointing(...)` 或分段）
- [ ] 面板已经演过的动作没有另配一条重复的 `showControls(...)` 提示
- [ ] 没有把面板写入、配方填充或并行显示当成机器真能接受该配方的证据；已对照 recipe type / recipe logic / capability
- [ ] 改过 Lib 的 UI 类之后跑 `:modules:CTNH-Lib:compileJava` 并**完整重启客户端**再验

## 九宫格工具覆盖层场景

- [ ] 这一段自己写了 `scene.showToolGrid(pos, face)`（覆盖层逐段登记，不会从上一段继承）
- [ ] `face` 是镜头里观众**实际看到**的那一面；侧面/背面先 `rotateCameraY(180)` 再演
- [ ] 要框格子用了扳手（`WRENCH`，默认）；用软锤/硬锤时没有写 `.outline(...)` 期待红框
- [ ] `.outline(cell)` 的编号按行优先、从面外侧数（`4` 是中心格），不是按世界坐标推的
- [ ] 工具图标没有挡住格子（挡住就 `.toolIconLift(...)`，或 `.hideTool()` 只要格子）
- [ ] 覆盖层演的是「这台机器现在的样子」，需要的覆盖板/输出口状态写在它**之前**的 `MachineEdits` 里
- [ ] 同一处的「手持工具右键」没有被再叠一条 `showControls(...).withItem(...)` 提示

## 本 skill 的自测请求

用下列请求检验触发与产出；前四类必须命中，第五类必须不命中。

1. **直接**：「给 CTNH-Core 的 XX 多方块加一个思索场景，讲怎么搭建。」
   → 应命中：读 Core client 指南、走 `CTNHPonderSceneBuilder`、产出场景类 + 注册行 + NBT 落位 + `runData` 核验。
2. **间接**：「这机器玩家老不会搭，做个 Create 那种演示。」
   → 应命中同一流程（"演示/教学/Ponder/思索" 都算触发）。
3. **信息不全**：「随便加个场景吧。」
   → 应提问：锚点组件、sceneId、要讲的步骤、结构 NBT 来源；不得编造 id 与坐标。
4. **排障**：「场景能打开但是空世界 / 文案显示成 ctnhcore.ponder.xxx.title。」
   → 应给出 storyboard 路径与 lang datagen 两条定位路径，而不是泛泛而谈。
5. **生成 NBT**：「给土高炉做个 3x3x4 的思索结构。」
   → 应读 `PRIMITIVE_BLAST_FURNACE` 的 `pattern(...)`、还原结构、机械时代铺安山机壳地板、
   结构 3x3 → 地板 5x5、主方块 `facing=north`，并用脚本产出并 `--check`。
6. **不该触发**：「给这台机器加个 Jade 显示 / 加个 EMI 分类 / 改 GT 配方。」
   → 不应触发本 skill（走 ctnh-docs 对应模块指南与 `_architecture/AGENTS.md`）。
