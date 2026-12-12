# CTNH-CORE CLIENT DOMAIN

## OVERVIEW
客户端引导、输入拦截、模型、渲染器，以及 Core 自有的 Create Ponder 场景、tags 与插件（33 个 Java 文件）。

## STRUCTURE
```text
client/
|-- ArkOfHomoInput.java        # 鸿蒙之刃按键拦截与发包（@EventBusSubscriber, Dist.CLIENT）
|-- ClientProxy.java           # 客户端引导（extends CommonProxy）
|-- ClientUtil.java            # 物品/模型渲染助手（renderStatic, renderModel, getModel）
|-- model/                     # ModelBase, ModelDefinition, TemplateModel, TurbineRotorModel
|-- ponder/                    # CTNHCorePonderPlugin, CTNHCorePonderSceneBuilder, CTNHCorePonderScenes, CTNHCorePonderTags
|   |-- Electric/              # AssemblyLine, ChemicalPlant, Cleanroom, CokeOven, ComputationNetwork,
|   |                          # DistillationTower, NeutronActivator, VoidMiner
|   |-- Kinetic/               # Meadow, MechanicalExporter
|   |-- Misc/                  # Drum, WrenchUsage（扳手用法）
|   |-- example/               # ChemicalReactorUi（机器界面 Ponder 示例）
|   `-- machine/               # NeutronSensorChange（MachineEdit：反射写入中子传感器输出反转与动能门限）
|-- renderer/                  # ArcBlockRender, AstralPlanetSpecialEffects, DynamicCasingRender,
|                              # HyperPlasmaTurbineRender, MartialMoralityEyeRender, TurbineRotorRender
|-- renderer/utils/            # RenderUtils
`-- util/                      # SnowOverlayQuadOffset
```
- 流体渲染由服务端 trait `MultiblockFluidRendererTrait` 承担（在 `LargeBottleMachine` 中 attach）；本域不放 `LargeBottleRender` 这类自定义 `DynamicRender` 子类。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端引导 | `client/ClientProxy.java`（`DynamicRenderManager.register` 四个 `DynamicRender` 类型、`PonderIndex.addPlugin`、模型层与 BE 渲染器注册）, `client/ClientUtil.java` |
| 鸿蒙之刃输入 | `client/ArkOfHomoInput.java`（`@Mod.EventBusSubscriber(modid = CTNHCore.MODID, value = Dist.CLIENT)`；`InputEvent.InteractionKeyMappingTriggered` 拦截主手攻击/使用并 `cancelVanilla`（`setCanceled(true)` + `setSwingHand(false)`），经 `ArkOfHomoNetwork.send(Action)` 发 `ATTACK` / `RELEASE` / `CANCEL` / `USE` / `USE_FORWARD`；`TickEvent.ClientTickEvent` 处理松开与切槽；服务端落在 `common/network/ArkOfHomoNetwork` → `common/item/ArkOfHomoCombat.handleInput`，物品侧为 `common/item/ArkOfHomoItem`） |
| Ponder 插件/场景/tags | `client/ponder/CTNHCorePonderPlugin.java`, `CTNHCorePonderScenes.java`, `CTNHCorePonderTags.java` |
| Core Ponder 场景 | `client/ponder/Kinetic/`（Meadow, MechanicalExporter）, `client/ponder/Electric/`（AssemblyLine, ChemicalPlant, Cleanroom, CokeOven, ComputationNetwork, DistillationTower, NeutronActivator, VoidMiner）, `client/ponder/Misc/`（Drum, WrenchUsage） |
| 扳手用法场景 | `client/ponder/Misc/WrenchUsage.java`（storyboard `wrench/common`，经 `CustomTags.CRAFTING_WRENCHES` 挂到全部合成扳手，铁扳手 `GTMaterialItems.TOOL_ITEMS.get(GTMaterials.Iron, GTToolType.WRENCH)` 作 lang datagen 锚点；3x3 地板 + `(1,1,1)` 的 `gtceu:lv_chemical_reactor`，演示九宫格挪动自动输出口、蹲下转正面、蹲下右键空气切换物品/流体/两者三档） |
| 中子活化器场景 | `client/ponder/Electric/NeutronActivator.java`（以 Naquadria 活化配方为示例：传感器动能区间、机器控制覆盖板闭环、流体输入仓与输出总成） |
| 超净间场景 | `client/ponder/Electric/Cleanroom.java`（`cleanroom/building` 与 `cleanroom/operation` 两个 storyboard，绑定 `GTMultiMachines.CLEANROOM`；搭建讲 5×5×5 下限、控制器置于屋顶中央、屋顶边框内满铺同种过滤器、外部每向 15 格上限、能源/维护仓与门/通行仓/二极管/机器外壳；运行讲室内机器单独供电、CTNH 高度不得超过水平边、洁净度分轮升到 95/100、结构失效归零、无菌配方须用除菌过滤器） |
| 算力网络场景 | `client/ponder/Electric/ComputationNetwork.java`（`computation/hpca_building`、`computation/computation_optical_fiber` 绑 HPCA；`computation/computation_network_switch` 绑 `GTResearchMachines.NETWORK_SWITCH`；`computation/computation_network_bridge` 同时绑两者；界面演示经 `MachineUI.of(...).forceMultiblockActivated()`） |
| 蒸馏塔 / 分馏厂场景 | `client/ponder/Electric/DistillationTower.java`（三个 storyboard：`distillation_tower/building`、`distillation_tower/operation` 绑 `GTMultiMachines.DISTILLATION_TOWER`；`large_distillery/building` 同时绑 `GTMultiMachines.DISTILLATION_TOWER` 与 `GCYMMachines.LARGE_DISTILLERY`；模板 `ponder/distillation_tower/{building,operation}.nbt`、`ponder/large_distillery/building.nbt`。搭建讲 3×3 洁净不锈钢底座、控制器在正面边缘中央、底层恰好一个流体输入仓（有物品产出再加输出总线）、一到两个能源仓与恰好一个维护仓、每层中央留空、总高 3 到 13 格、底层以上每层至多一个单槽流体输出仓、塔顶封顶且可装输出仓；运行讲按配方顺序逐层接管（第一种在主方块上一层，其后每种再高一层）、用机壳顶替第 2 层输出仓即丢弃该馏分、堵料时加高塔身或排空仓室；分馏厂用削去四角的 5×5 防水机械方块底座、中央每层一个钢管道方块、1 到 12 层塔身、3×3 顶盖不装流体输出仓） |
| 虚空采矿场场景 | `client/ponder/Electric/VoidMiner.java`（单个 storyboard `void_miner` 绑 `MultiblocksA.VOID_MINER`，模板 `ponder/void_miner.nbt`；`init9x9` + 0.48 缩放 + `setSceneOffsetY(-3)` 取景；手持 `GTItems.TERMINAL` 潜行右键主方块一键搭建；每轮 100,000 B 钻井液；输入总线编程电路设为 1，界面经 `MachineUI.of(GTMachines.ITEM_IMPORT_BUS[GTValues.LV]).showFullUI().scale(0.55f)` 的 `.outlineCircuitButton().expandCircuitTab(35).setCircuit(1, 60)` 展开电路页签；温控讲烈焰之炽焱/极寒之凛冰的用量递推与 25,000 K 强制降温，运行状态经 `MachineEdits.setWorkingModel` 切换） |
| 场景机器状态写入 | `client/ponder/machine/NeutronSensorChange.java`（实现 CTNH-Lib `MachineEdit`，反射写入中子传感器输出反转与动能门限；`ramp` 按 tick 铺设门限） |
| 机器界面 Ponder 示例 | `client/ponder/example/ChemicalReactorUi.java`（LV 化学反应釜，用 Lib 的 `MachineUI`/`MachineUiPlacement` 演示槽位、储罐、配方与配置器开关，并用 `scene.showToolGrid(pos, face)` 演示扳手九宫格与软锤启停幅面） |
| Ponder 适配构建器 | `client/ponder/CTNHCorePonderSceneBuilder.java`（构造传入 `CTNHCore.MODID` 与 `CTNHCorePonderSceneBuilder::registerLang`，仅 `GTCEu.isDataGen()` 时 `REGISTRATE.genLang(key, en, cn)`） |
| 模型 | `client/model/`（ModelBase, ModelDefinition, TemplateModel, TurbineRotorModel） |
| 渲染器 | `client/renderer/`（ArcBlockRender, DynamicCasingRender, HyperPlasmaTurbineRender, TurbineRotorRender, AstralPlanetSpecialEffects, MartialMoralityEyeRender） |
| 客户端工具 | `client/util/SnowOverlayQuadOffset.java`, `client/renderer/utils/RenderUtils.java` |

## CONVENTIONS
- Ponder 场景用 `scene.title(sceneId, headerEn, headerCn, titleEn, titleCn)`（仅要标题时用 `title(sceneId, en, cn)`）/ `scene.showText(tick, en, cn)`，文案直接内嵌在场景文件里。
- `CTNHCorePonderSceneBuilder` 只是 Lib 共享构建器之上的 Core 适配层，唯一附加行为是 datagen 期登记 lang；可复用的构建器/文本行为留在 CTNH-Lib。
- 机器界面 Ponder 用 CTNH-Lib 的 `MachineUI`（`MachineUI.of(机器)`）与 `MachineUiPlacement` 链：`scene.showUI(MY_MACHINE_UI).at(anchor).pointing(Pointing.DOWN).slot(0).withItem(stack).show(200)`；`CTNHPonderSceneBuilder.showUI(MachineUI)` 转 `ui.in(this)`，`MachineUI.in(SceneBuilder)` 返回起点态 `MachineUiStart`。多方块界面加 `forceMultiblockActivated()` 让控制器在场景里直接成型（只调 `onStructureFormed()`、不跑结构校验，否则照实显示「结构无效」），`ComputationNetwork` 的 HPCA 与网络交换机演示都用 `MachineUI.of(定义).forceMultiblockActivated().scale(0.60f)`。`ChemicalReactorUi` 是覆盖槽位、储罐、配方、输出口与配置器开关红框的完整示例。
- 工具九宫格覆盖层用 `scene.showToolGrid(pos, face)`（CTNH-Lib `CTNHPonderSceneBuilder`）：格子按行优先编号，`.highlight(4)` 点亮中心格（正在看的这一面）、其余格子压到 `0x44`；`.tool(GTToolType.SOFT_MALLET)` 把工具换成软锤后整面只出一个启停图标，默认工具为扳手。网格与图标由被指方块自己给出（机器上的盖子、自动输出口照实反映），不要另画工具覆盖层。
- 取景用 `CTNHCorePonderSceneBuilder` 的底板助手：`init5x5(util)`（5×5 底板 + 0.9 倍缩放）、`init7x7(util)`（7×7 + 0.75 倍，分馏厂场景用）、`init9x9(util)`（9×9 + 0.6 倍，超净间与虚空采矿场场景用），或 `configureBasePlate(x, z, size)` + `scaleSceneView(scale)` + `showBasePlate()` 自定基点与缩放（`ComputationNetwork` 用后者按场景大小取景，`VoidMiner` 另加 `setSceneOffsetY(-3)` 抬升画面）。场景结构 nbt 放 `src/main/resources/assets/ctnhcore/ponder/` 下，路径与 storyboard id 对齐（`cleanroom/building` 对应 `ponder/cleanroom/building.nbt`）；无子目录的 storyboard 直接对应同名文件（`void_miner` 对应 `ponder/void_miner.nbt`）。
- 取景三条硬约束（`AssemblyLine` 类注释里成文）：相机默认可见面只有 NORTH / WEST / UP，`pointAt` 与 `showControls` 只能用这三个朝向，要看别的面先 `rotateCameraY`（相对角度、带动画）再正负配对转回；`scaleSceneView` 不是指令，只写 `scene.scaleFactor` 这个全局字段，一次场景里只有最后一次调用生效，整体缩放在开场一次定好；每段 `showText(D)` 到下一条 `showText` 之间的 `idle` 总和须 ≥ `D + 10`（文本存活 `D + 2 * fadeTime`，fadeTime = 5，且 `DelayInstruction` 阻塞后续指令），否则两段文字同时叠在屏幕上。
- 装配线场景把主方块朝上放置（`facing=up`）：`FactoryBlockPattern.start(BACK, UP, RIGHT)` 在该朝向下把 pattern 的输入行整排转到正面（-z），输入总线与输入仓的进料面因此正对默认镜头，不必架高机器或先移开上层。两个装配线 storyboard 都按这个朝向搭建，AE2 自动化那段经 CTNH-Energy 的 `AE2CablePonderHelper` 按当前可见线缆格重算连接面，不手写 `connections`。
- **组件绑定走 item tag**：直接组件用 `helper.forComponents(...)`；按物品 tag 绑定的用 `CTNHPonderItemTags.forItemTags(helper, datagenAnchor, List.of(tag))`——锚点只在 lang datagen 时登记，运行时场景挂到客户端同步到的 tag 成员（`CTNHPonderItemTags` 监听 `TagsUpdatedEvent` 后 `PonderIndex.reload()`）。`drum/common` 经 `ItemTags.DRUMS`（`ctnhcore:drums`，8 种 GT 桶：木/青铜/钢/铝/不锈钢/金/钛/钨钢）共用 `Drum::Common`，锚点 `GTMachines.STEEL_DRUM`；`wrench/common` 经 `CustomTags.CRAFTING_WRENCHES`，锚点铁扳手。`chemical_plant/common` 直接绑 `GTNNMultiblocks.CHEMICAL_PLANT` 的 7x7x7 塔体，该绑定组件与 storyboard 一一对应。
- **Ponder 标签收组**：`PonderTagItemGroups.addItemTagGroup(helper, Misc, ItemTags.DRUMS)` 与 `(..., CustomTags.CRAFTING_WRENCHES)` 把 tag 成员加进 `Misc` 并折叠成一个索引条目（首个成员主显示，其余作物品变体）；`Misc` 的桶/扳手成员走这条路径，不要逐个 `helper.addToTag(Misc).add(id)`。其他标签的单个组件照常经 `addToTag` 逐个 `.add(id)`。
- 三个 Ponder 标签都在 `CTNHCorePonderTags.register()` 经 `CTNHPonderTagHelper.registerTag(REGISTRATE, helper, ...)` 建，且都 `addToIndex()`：`MechanicalMultiblock`（`mechanical_multiblock`，图标 `Mechanical.MECHANICAL_PRESSOR`，收 5 台机械多方块：压机、搅拌机、离心机、筛选机、车床）、`CTNHPonder`（`ctnhponder`，图标 `GTItems.COVER_WIRELESS_TRANSMITTER`，收焦化塔、蒸馏塔、大型分馏蒸馏厂、超净间、装配线、HPCA、网络交换机、中子活化器、化工厂、虚空采矿场、草甸，`example/ChemicalReactorUi` 与 `mechanical_exporter` 经各自 storyboard 的 tag 参数入组）、`Misc`（`misc`，图标铁扳手，经 item tag 组收桶与合成扳手）。
- 场景与 tag 的注册入口分离：`CTNHCorePonderPlugin.registerScenes` 调 `CTNHCorePonderScenes.register(helper)`（逐条 `helper.forComponents(...).addStoryBoard(id, Scene::method, tag)`），`registerTags` 调 `CTNHCorePonderTags.register(helper)`；新增场景只需在 `CTNHCorePonderScenes` 加一条 `addStoryBoard`，tag 归属由该调用的 tag 参数决定。
- Ponder 注册发生在 `ClientProxy.onClientSetupEvent()`（`event.enqueueWork(() -> PonderIndex.addPlugin(new CTNHCorePonderPlugin()))`）；客户端 datagen 的语言提取在 `CommonProxy.gatherData()` 中经 `CTNHPonderLang.init(new CTNHCorePonderPlugin())` 完成。
- Ponder UI 行为补丁在 `mixin/ponder/`（`PonderUIPreviousScreenMixin`、`PonderUISpeederMixin`），登记于 `src/main/resources/ctnhcore.mixins.json` 的 `client` 段；客户端改动需要落到 mixin 时按目标 mod 分组放在 `mixin/ponder/`。
- 客户端输入接管以 `ArkOfHomoInput.canFight(client)` 为准：主手为 `ArkOfHomoItem`、无打开界面、鼠标已抓取、玩家存活且非旁观、未潜行，五个条件同时成立才取消原版事件并发包；否则直接放行。发包只走 `ArkOfHomoNetwork.send(Action)` 的枚举通道（`PLAY_TO_SERVER`、`consumerMainThread`），服务端逻辑不进客户端类。
- 引用物品/方块/流体**必须**使用静态注册对象，**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找，除非该对象不存在。

## ANTI-PATTERNS
- 把 Core 的 Ponder 场景/tags/插件搬进 CTNH-Lib；只有共享构建器属于 Lib。
- 让仅客户端类从 common 构造路径可达。
- 给每个桶/扳手变体各写一条 `forComponents(...)`，或逐个 `helper.addToTag(Misc).add(id)` 列 tag 成员；变体加进 `ItemTags.DRUMS` 或依赖 `CustomTags.CRAFTING_WRENCHES`，标签侧用 `PonderTagItemGroups.addItemTagGroup` 收组。
- 为多方块流体写自定义 `DynamicRender` 子类（如 `LargeBottleRender`）；流体渲染一律走 `MultiblockFluidRendererTrait`。
- 在 `ArkOfHomoInput` 里无条件取消攻击/使用事件，或在客户端类内实现战斗结算；结算属于 `ArkOfHomoCombat`，客户端只负责判定与发包。
- 给 `void_miner` 编造子目录模板路径或改用其他 storyboard id；该场景的 id、模板文件与注册项三者同名同层级。
- 在场景中途调 `scaleSceneView` 做“推近看细节”；缩放是全局字段，只有最后一次调用生效，聚焦局部用旋转与选择框。
- 在场景里手写流体输出顺序或另画输出仓图标；`DistillationTower` 的分层出液由配方顺序驱动，界面演示用 `MachineUI.of(流体仓).tank(0).withFluid(...)`。

## SCOPE
适用于 `src/main/java/io/github/cpearl0/ctnhcore/client` 及其子包。

## READ WHEN
- 新增或修改 Core Ponder 场景、tags 或客户端渲染管线。
- 改动 Core 模型/图层注册。
- 调整鸿蒙之刃的客户端输入判定或发包时机。

## SOURCE OF TRUTH
- `client/ClientProxy.java`（引导）、`client/ponder/CTNHCorePonderPlugin.java`（场景/tag 注册入口）、`client/ponder/CTNHCorePonderScenes.java`（storyboard 与 tag 归属）、`client/ponder/CTNHCorePonderTags.java`（tag 定义与成员）。
- Ponder 语言提取：CTNH-Lib `CTNHPonderLang`，由 `common/CommonProxy.gatherData()` 接线。
- 客户端输入：`client/ArkOfHomoInput.java`；协议与服务端处理在 `common/network/ArkOfHomoNetwork`、`common/item/ArkOfHomoCombat`。

## WORKFLOW
1. 写场景前先读 `references/CTNH-Lib/client/AGENTS.md` 的共享 Ponder 构建器指南。
2. 在 `CTNHCorePonderScenes` 加 storyboard 并在 `CTNHCorePonderTags` 补 tag 成员；可复用文本辅助留在 Lib。
3. 结构模板放 `src/main/resources/assets/ctnhcore/ponder/<storyboard 路径>.nbt`，与 storyboard id 逐段对齐。
4. Ponder 文案改动后跑 `:modules:CTNH-Core:runData`，再跑 `spotlessCheck`。
