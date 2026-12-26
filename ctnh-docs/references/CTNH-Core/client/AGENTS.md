# CTNH-CORE CLIENT DOMAIN

## OVERVIEW
客户端引导、模型、渲染器，以及 Core 自有的 Create Ponder 场景、tags 与插件（36 个 Java 文件）。

## STRUCTURE
```text
client/
|-- ClientProxy.java           # 客户端引导（extends CommonProxy）
|-- ClientUtil.java
|-- ArkOfHomoInput.java        # 战技输入拦截（Action 发往服务端）
|-- model/                     # ModelBase, ModelDefinition, TemplateModel, TurbineRotorModel
|-- ponder/                    # CTNHCorePonderPlugin, CTNHCorePonderSceneBuilder, CTNHCorePonderScenes, CTNHCorePonderTags, PonderSpeedKeys
|   |-- Electric/              # AssemblyLine, ChemicalPlant, Cleanroom, CokeOven, ComputationNetwork, DistillationTower, NeutronActivator, VoidMiner
|   |-- Kinetic/               # Meadow, MechanicalExporter
|   |-- Misc/                  # Drum, WrenchUsage（扳手用法）
|   |-- example/               # ChemicalReactorUi（机器界面 Ponder 示例）
|   `-- machine/               # NeutronSensorChange（MachineEdit：反射改中子传感器输出反转与动能门限）
|-- renderer/                  # ArcBlockRender, ArkFxDraw, ArkOfHomoFxClient, AstralPlanetSpecialEffects, DynamicCasingRender, HyperPlasmaTurbineRender, MartialMoralityEyeRender, TurbineRotorRender
|-- renderer/utils/            # RenderUtils
`-- util/                      # SnowOverlayQuadOffset
```
- 流体渲染由服务端 trait `MultiblockFluidRendererTrait` 承担（在 `LargeBottleMachine` 中 attach）；本域不放 `LargeBottleRender` 这类自定义 `DynamicRender` 子类。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端引导 | `client/ClientProxy.java`, `client/ClientUtil.java` |
| Ponder 插件/场景/tags | `client/ponder/CTNHCorePonderPlugin.java`, `CTNHCorePonderScenes.java`, `CTNHCorePonderTags.java` |
| Ponder 快捷键/返回键 | `client/ponder/PonderSpeedKeys.java`（`FASTER`=C、`SLOWER`=X、`RESET`=Z，`KeyConflictContext.GUI`；`ScreenEvent` 拦截 `PonderUI` 输入，B 键返回上一界面；键位在 `ClientProxy.registerKeys(RegisterKeyMappingsEvent)` 注册） |
| Core Ponder 场景 | `client/ponder/Kinetic/`（Meadow, MechanicalExporter）, `client/ponder/Electric/`（AssemblyLine, ChemicalPlant, Cleanroom, CokeOven, ComputationNetwork, DistillationTower, NeutronActivator, VoidMiner）, `client/ponder/Misc/`（Drum, WrenchUsage） |
| 蒸馏塔场景 | `client/ponder/Electric/DistillationTower.java`（`distillation_tower/building`、`distillation_tower/operation` 绑 `GTMultiMachines.DISTILLATION_TOWER`；`large_distillery/building` 同时绑 `GTMultiMachines.DISTILLATION_TOWER` 与 `GCYMMachines.LARGE_DISTILLERY`；搭建讲 3×3 底座、单一流体输入仓/维护仓、3~13 格高度与逐层单槽输出仓，运行讲按配方顺序逐层接管与缺仓丢产） |
| 虚空采矿场场景 | `client/ponder/Electric/VoidMiner.java`（storyboard `void_miner`，绑 `MultiblocksA.VOID_MINER`；终端潜行右键一键搭建、ME 库存输入仓供 100,000 B 钻井液、输入总线编程电路 1、奇数轮 Pyrotheum 升温/偶数轮 Cryotheum 降温、0 K 起 1,000 mB 起步每轮 ×1.02 递增量与 24,000~24,999 K 保 16 倍产出、25,000 K 强制降温） |
| 扳手用法场景 | `client/ponder/Misc/WrenchUsage.java`（storyboard `wrench/common`，经 `CustomTags.CRAFTING_WRENCHES` 挂到全部合成扳手，铁扳手 `GTMaterialItems.TOOL_ITEMS.get(GTMaterials.Iron, GTToolType.WRENCH)` 作 lang datagen 锚点；3x3 地板 + `(1,1,1)` 的 `gtceu:lv_chemical_reactor`，演示九宫格挪动自动输出口、蹲下转正面、蹲下右键空气切换物品/流体/两者三档） |
| 中子活化器场景 | `client/ponder/Electric/NeutronActivator.java`（以 Naquadria 活化配方为示例：传感器动能区间、机器控制覆盖板闭环、流体输入仓与输出总成） |
| 超净间场景 | `client/ponder/Electric/Cleanroom.java`（`cleanroom/building` 与 `cleanroom/operation` 两个 storyboard，绑定 `GTMultiMachines.CLEANROOM`；搭建讲 5×5×5 下限、控制器置于屋顶中央、屋顶边框内满铺同种过滤器、外部每向 15 格上限、能源/维护仓与门/通行仓/二极管/机器外壳；运行讲室内机器单独供电、CTNH 高度不得超过水平边、洁净度分轮升到 95/100、结构失效归零、无菌配方改用除菌过滤器） |
| 算力网络场景 | `client/ponder/Electric/ComputationNetwork.java`（`computation/hpca_building`、`computation/computation_optical_fiber` 绑 HPCA；`computation/computation_network_switch` 绑 `GTResearchMachines.NETWORK_SWITCH`；`computation/computation_network_bridge` 同时绑两者；界面演示经 `MachineUI.of(...).forceMultiblockActivated()`） |
| 场景机器状态写入 | `client/ponder/machine/NeutronSensorChange.java`（实现 CTNH-Lib `MachineEdit`，反射写入中子传感器输出反转与动能门限；`ramp` 按 tick 铺设门限） |
| 机器界面 Ponder 示例 | `client/ponder/example/ChemicalReactorUi.java`（LV 化学反应釜，用 Lib 的 `MachineUI`/`MachineUiPlacement` 演示槽位、储罐、配方与配置器开关，并用 `scene.showToolGrid(pos, face)` 演示扳手九宫格与软锤启停幅面） |
| Ponder 适配构建器 | `client/ponder/CTNHCorePonderSceneBuilder.java` |
| 模型 | `client/model/`（ModelBase, ModelDefinition, TemplateModel, TurbineRotorModel） |
| 渲染器 | `client/renderer/`（ArcBlockRender, DynamicCasingRender, HyperPlasmaTurbineRender, TurbineRotorRender, AstralPlanetSpecialEffects） |
| 鸿蒙方舟客户端 | `client/ArkOfHomoInput.java`（拦截攻击/使用键并经 `ArkOfHomoNetwork.Action` 发往服务端，潜行时放行原版交互）、`client/renderer/ArkOfHomoFxClient.java`（处理 `ArkOfHomoNetwork.Fx`，在 `RenderLevelStageEvent` 的 `AFTER_PARTICLES` 用 `RenderType.lightning()` 绘制；含相机震颤、玩家持刃手臂姿态、第一人称刃姿与充能光环）、`client/renderer/ArkFxDraw.java`（无状态相机感知的四边形特效几何与配色常量） |
| 客户端工具 | `client/util/SnowOverlayQuadOffset.java` |

## CONVENTIONS
- Ponder 场景用 `scene.title(sceneId, headerEn, headerCn, titleEn, titleCn)`（仅要标题时用 `title(sceneId, en, cn)`）/ `scene.showText(tick, en, cn)`，文案直接内嵌在场景文件里。
- `CTNHCorePonderSceneBuilder` 只是 Lib 共享构建器之上的 Core 适配层；可复用的构建器/文本行为留在 CTNH-Lib。
- 机器界面 Ponder 用 CTNH-Lib 的 `MachineUI`（`MachineUI.of(机器)`）与 `MachineUiPlacement` 链：`scene.showUI(MY_MACHINE_UI).at(anchor).pointing(Pointing.DOWN).slot(0).withItem(stack).show(200)`；`CTNHPonderSceneBuilder.showUI(MachineUI)` 转 `ui.in(this)`，`MachineUI.in(SceneBuilder)` 返回起点态 `MachineUiStart`。多方块界面加 `forceMultiblockActivated()` 让控制器在场景里直接成型（只调 `onStructureFormed()`、不跑结构校验，否则照实显示「结构无效」），`ComputationNetwork` 的 HPCA 与网络交换机演示都用 `MachineUI.of(定义).forceMultiblockActivated().scale(0.60f)`。`ChemicalReactorUi` 是覆盖槽位、储罐、配方、输出口与配置器开关红框的完整示例。电路交互用 `.machinePos(pos).outlineCircuitButton().expandCircuitTab(ticks).setCircuit(value, ticks)` 展开 GT 原生电路页签并设定档位（`VoidMiner` 演示输入总线设为 1 档）；`MachineUI.of(...).showFullUI().scale(...)` 保留 GT 完整界面。
- 工具九宫格覆盖层用 `scene.showToolGrid(pos, face)`（CTNH-Lib `CTNHPonderSceneBuilder`）：格子按行优先编号，`.highlight(4)` 点亮中心格（正在看的这一面）、其余格子压到 `0x44`；`.tool(GTToolType.SOFT_MALLET)` 把工具换成软锤后整面只出一个启停图标，默认工具为扳手。网格与图标由被指方块自己给出（机器上的盖子、自动输出口照实反映），不要另画工具覆盖层。
- 取景用 `CTNHCorePonderSceneBuilder`（继承 CTNH-Lib `CTNHPonderSceneBuilder`）的底板助手：`init5x5(util)` = 5×5 底板 + 0.9 倍缩放、`init7x7(util)` = 7×7 底板 + 0.75 倍缩放（蒸馏塔与大型分馏蒸馏厂用）、`init9x9(util)` = 9×9 底板 + 0.6 倍缩放（超净间与虚空采矿场用），或 `configureBasePlate(x, z, size)` + `scaleSceneView(scale)` + `showBasePlate()` 自定基点与缩放（`ComputationNetwork` 用后者按场景大小取景）。场景结构 nbt 放 `src/main/resources/assets/ctnhcore/ponder/` 下，路径与 storyboard id 对齐（`cleanroom/building` 对应 `ponder/cleanroom/building.nbt`；单段 id `void_miner` 对应 `ponder/void_miner.nbt`）。
- **组件绑定走 item tag**：直接组件用 `helper.forComponents(...)`；按物品 tag 绑定的用 `CTNHPonderItemTags.forItemTags(helper, datagenAnchor, List.of(tag))`——锚点只在 lang datagen 时登记，运行时场景挂到客户端同步到的 tag 成员（`CTNHPonderItemTags` 监听 `TagsUpdatedEvent` 后 `PonderIndex.reload()`）。`drum/common` 经 `ItemTags.DRUMS`（`ctnhcore:drums`，8 种 GT 桶：木/青铜/钢/铝/不锈钢/金/钛/钨钢）共用 `Drum::Common`，锚点 `GTMachines.STEEL_DRUM`；`wrench/common` 经 `CustomTags.CRAFTING_WRENCHES`，锚点铁扳手。`chemical_plant/common` 直接绑 `GTNNMultiblocks.CHEMICAL_PLANT` 的 7x7x7 塔体，该绑定组件与 storyboard 一一对应。
- **Ponder 标签收组**：`PonderTagItemGroups.addItemTagGroup(helper, Misc, ItemTags.DRUMS)` 与 `(..., CustomTags.CRAFTING_WRENCHES)` 把 tag 成员加进 `Misc` 并折叠成一个索引条目（首个成员主显示，其余作物品变体）；`Misc` 的桶/扳手成员走这条路径，不要逐个 `helper.addToTag(Misc).add(id)`。其他标签的单个组件照常经 `addToTag` 逐个 `.add(id)`。
- 三个 Ponder 标签都在 `CTNHCorePonderTags.register()` 经 `CTNHPonderTagHelper.registerTag(...)` 建，且都 `addToIndex()`：`MechanicalMultiblock`（`mechanical_multiblock`，图标 `Mechanical.MECHANICAL_PRESSOR`，收 5 台机械多方块）、`CTNHPonder`（`ctnhponder`，图标 `GTItems.COVER_WIRELESS_TRANSMITTER`，收焦化塔、蒸馏塔、大型分馏蒸馏厂、超净间、装配线、HPCA、网络交换机、中子活化器、化工厂、虚空采矿场、草甸、`example/ChemicalReactorUi` 与 `mechanical_exporter`）、`Misc`（`misc`，图标铁扳手，经 item tag 组收桶与合成扳手）。
- Ponder 注册发生在 `ClientProxy.onClientSetupEvent()`（`PonderIndex.addPlugin(new CTNHCorePonderPlugin())`）；客户端 datagen 的语言提取在 `CommonProxy.gatherData()` 中经 `CTNHPonderLang.init(new CTNHCorePonderPlugin())` 完成。
- Ponder 播放速度按键由 `client/ponder/PonderSpeedKeys` 声明：`FASTER`（C 加速）、`SLOWER`（X 减速）、`RESET`（Z 复位），`KeyConflictContext.GUI`，语言分类 `key.categories.ctnhcore.ponder`；`ClientProxy.registerKeys(RegisterKeyMappingsEvent)` 注册三者，`CTNHCorePonderPlugin.registerScenes()` 在 `GTCEu.isDataGen()` 时调用 `PonderSpeedKeys.registerLang()` 生成 `key.ctnhcore.ponder.*` 语言条目。
- `PonderSpeedKeys` 以 `EventPriority.HIGHEST` 监听 `PonderUI` 的按键按下、鼠标按下与按键释放，命中倍速键后取消事件并经 `PonderSpeedKeys.Controller` 调 `PonderUISpeederMixin` 的 `ctnhcore$changeSpeed(delta)`；B 键由默认优先级处理器经 `ScreenOpener.openPreviousScreen(screen, null)` 返回上一界面，界面关闭时清空按住状态。
- 引用物品/方块/流体**必须**使用静态注册对象，**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找，除非该对象不存在。

## ANTI-PATTERNS
- 把 Core 的 Ponder 场景/tags/插件搬进 CTNH-Lib；只有共享构建器属于 Lib。
- 让仅客户端类从 common 构造路径可达。
- 给每个桶/扳手变体各写一条 `forComponents(...)`，或逐个 `helper.addToTag(Misc).add(id)` 列 tag 成员；变体加进 `ItemTags.DRUMS` 或依赖 `CustomTags.CRAFTING_WRENCHES`，标签侧用 `PonderTagItemGroups.addItemTagGroup` 收组。
- 重新引入 `LargeBottleRender`；应使用 `MultiblockFluidRendererTrait`。
- 在客户端输入类里做战技判定或直接施加伤害；`ArkOfHomoInput` 只发 `ArkOfHomoNetwork.Action`，判定与状态机在服务端 `common/item/ArkOfHomoCombat`，客户端只按服务端下发的 `FxEvent` 播特效。

## SCOPE
适用于 `src/main/java/io/github/cpearl0/ctnhcore/client` 及其子包。

## READ WHEN
- 新增或修改 Core Ponder 场景、tags 或客户端渲染管线。
- 改动 Core 模型/图层注册。

## SOURCE OF TRUTH
- `client/ClientProxy.java`（引导）、`client/ponder/CTNHCorePonderPlugin.java`（场景/tag 注册）。
- Ponder 语言提取：CTNH-Lib `CTNHPonderLang`，由 `common/CommonProxy.gatherData()` 接线；Ponder 快捷键语言条目由 `PonderSpeedKeys.registerLang()` 在 datagen 阶段生成。

## WORKFLOW
1. 写场景前先读 `references/CTNH-Lib/client/AGENTS.md` 的共享 Ponder 构建器指南。
2. 在插件里加场景/tag 注册；可复用文本辅助留在 Lib。
3. Ponder 文案改动后跑 `:modules:CTNH-Core:runData`，再跑 `spotlessCheck`。
