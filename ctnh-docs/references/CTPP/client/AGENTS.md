# CTPP CLIENT DOMAIN

## OVERVIEW
CTPP 的客户端侧（37 个 Java 文件）：`ClientProxy`、Ponder 插件/场景/标签、方块与实体渲染器、发射器光束渲染、市场叠加层与槽位/储罐控件、工具箱 UI、接线柱选线，以及顶层 Visual 类。

## STRUCTURE
```text
client/
|-- ClientProxy.java, CTPPPartialModels.java
|-- CarbonBrushesRenderer.java, CarbonBrushesVisual.java, GeneratorCoilRenderer.java, GeneratorCoilVisual.java
|-- KineticMachineBlockEntityRenderer.java, MagnetTooltipHandler.java, SplitShaftVisual.java
|-- MarketOverlaySprites.java, MarketSlotWidget.java, MarketTankWidget.java
|-- TerminalWireTooltipHandler.java
|-- ponder/                    # CTPPPonderPlugin, CTPPPonderSceneBuilder, CTPPPonderScenes, CTPPPonderTags
|   |-- electric/              # CarbonBrushes
|   `-- kinetic/               # BigDam（bigdam/common：Common + Work）, KineticGenerator, KineticHatch, SmashingFactory, WindmillControlCenter
|-- renderer/                  # CTPPBeamRenderTypes, CTPPToolboxCurioRenderer, CTPPToolboxRenderer, CTPPWireRenderTypes,
|                              EmitterBeamRenderer, GTWireCutterRenderer, VoltageTerminalRenderer
|-- terminal/                  # TerminalClientSelection, TerminalClientSelectionEvents
`-- toolbox/                   # CTPPToolboxClientState, CTPPToolboxKeyHandler, CTPPToolboxOverlay,
                               CTPPToolboxRadialScreen, CTPPToolboxScreen
```
- storyboard 按绑定组件注册，一个 storyboard 可提供多段场景方法（`bigdam/common` 含 `Common` 与 `Work`）；映射见 PONDER SCENES。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端代理 | `client/ClientProxy.java` |
| Ponder 插件 / 场景 / 标签 | `client/ponder/`（10 个类；`electric/` 与 `kinetic/` 两组场景） |
| Ponder 场景注册（storyboard → 场景方法 + tag） | `client/ponder/CTPPPonderScenes.java`, `client/ponder/CTPPPonderTags.java` |
| 思索对象的物品成员 | `data/tags/ItemTags.java` 的 `KINETIC_INPUT_HATCHES` / `KINETIC_OUTPUT_HATCHES`，由 `CTPPPonderScenes` 经 `CTNHPonderItemTags`、`CTPPPonderTags` 经 `PonderTagItemGroups` 消费 |
| 机器界面演示（`MachineUI`） | `client/ponder/kinetic/`：流体输入仓（`BigDam` / `KineticGenerator` / `WindmillControlCenter`）与物品输入/输出总线（`SmashingFactory`） |
| 风车控制中心结构与规则 | `client/ponder/kinetic/WindmillControlCenter.java`, `common/machine/multiblock/windmillController/WindMillControlMachine.java` |
| 渲染器 | `client/renderer/`（7 个：工具箱、线剪、接线柱、发射器光束，以及两套 RenderType 常量） |
| 发射器光束渲染 | `client/renderer/EmitterBeamRenderer.java`（`BEAMS` / `BEAM_DIMS` 缓存、`setBeam` / `removeBeam` 由 `SetEmitterBeamPacket` / `DelEmitterBeamPacket` 经 `DistExecutor` 调用）、`client/renderer/CTPPBeamRenderTypes.java`（`beamBody()` 半透明 `NO_CULL` 类型） |
| 顶层 Visual / 渲染 | `client/{CarbonBrushesRenderer, CarbonBrushesVisual, GeneratorCoilRenderer, GeneratorCoilVisual, SplitShaftVisual}`；`SplitShaftVisual` 按 `IKineticMachine.hasShaftTowards(dir)` 决定每端半轴显隐 |
| 方块实体渲染 | `client/KineticMachineBlockEntityRenderer.java`（经 `KineticMachineBlockEntity.onBlockEntityRegister(...)` 与 `SplitShaftVisual` 一起注册） |
| 市场控件 | `client/MarketSlotWidget.java`（`canMergeSlot` 先过 shift-click 谓词）、`client/MarketTankWidget.java`（`showAmountOverlay = false`，`drawInBackground` 右下角画流体量）、`client/MarketOverlaySprites.java`（GT 图集 sprite 查找） |
| 市场客户端接线 | `client/ClientProxy.java` 的 `onClientSetup()`：`CTPPMachines.KINETIC_MARKET` 方块注册 `BlockStressValues.IMPACTS`（`IBlockStressValues.getImpact`）与 `TooltipModifier.REGISTRY` 的 `KineticStats`；`CTPPMarketItems.MARKET_TICKET` 注册 `ItemProperties` `ctpp:blank` |
| 市场面叠加层 | `mixin/gtm/MachineModelMarketOverlayMixin.java` + `client/MarketOverlaySprites.java`：对 `TradingMachine` 的 `itemFace` / `fluidFace` 按 `GoodsIoMode` 追加 `overlay_pipe` 与输出图标 |
| 工具箱 UI | `client/toolbox/`（5 个类：客户端状态、按键、叠加层、轮盘界面、主界面） |
| 接线柱客户端选线 | `client/terminal/{TerminalClientSelection, TerminalClientSelectionEvents}.java` |
| 提示 tooltip | `client/MagnetTooltipHandler.java`, `client/TerminalWireTooltipHandler.java` |
| 部件模型 | `client/CTPPPartialModels.java` |

## PONDER SCENES
storyboard 位于 `src/main/resources/assets/ctpp/ponder/<scene>/common.nbt`；`CTPPPonderScenes.register()` 把 storyboard 绑到机器/方块组件与物品 tag 成员，`PonderIndex.addPlugin(new CTPPPonderPlugin())` 在 `ClientProxy.onClientSetup()` 注册，客户端 lang 提取经 `CommonProxy.gatherData()` 的 `CTNHPonderLang.init(new CTPPPonderPlugin())`。

| Storyboard | 绑定组件 | 场景方法 | 演示要点 |
|------------|----------|----------|----------|
| `bigdam/common` | `CTPPMultiblockMachines.BIG_DAM` | `BigDam::Common`、`BigDam::Work` | 主方块、终端一键放置、12 组水车、应力输出仓数量、流体输入仓灌润滑油 |
| `smashing_factory/common` | `CTPPMultiblockMachines.SMASHING_FACTORY` | `SmashingFactory::Common` | 主方块、终端放置、粉碎轮朝向修正、应力接入、机械升级仓、物品输入/输出总线 |
| `kinetic_generator/common` | `CTPPMultiblockMachines.KINETIC_GENERATOR` | `KineticGenerator::Common` | 主方块、磁铁与线圈、应力输入仓、机械升级仓、流体输入仓灌润滑油、能量输出仓 |
| `windmill_control_center/common` | `CTPPMultiblockMachines.WINDMILL_CONTROL_CENTER` | `WindmillControlCenter::Common` | 自带风车轴承与转子、流体输入仓灌润滑油、应力输出仓、机械升级仓、周围风车轴承、冲突检测 |
| `kinetic_hatch/common` | `ItemTags.KINETIC_INPUT_HATCHES` / `KINETIC_OUTPUT_HATCHES` 成员（`CTPPMachines.KINETIC_INPUT_BOX` / `KINETIC_OUTPUT_BOX` 全部等级；lang datagen 锚点 `CTPPMachines.KINETIC_INPUT_BOX[GTValues.HV]`） | `KineticHatch::Common` | 等级与每级 4 倍应力 |
| `carbonbrushes/common` | `CTPPMachines.CARBON_BRUSHES` + `CTPPBlocks.GENERATOR_COIL` | `CarbonBrushes::ponder` | 碳刷与发电线圈 |

- 机器界面演示经 CTNH-Lib `MachineUI.of(...)` 建门面；`scene.showUI(ui).at(anchor).machinePos(pos)` 指定界面展示位置与对应机器，再链式写入流体 `tank(0).withFluid(stack, delay)` 或物品 `slot(0).withItem(stack, delay)`，以 `show(ticks)` 落地。
- `BigDam` / `KineticGenerator` / `WindmillControlCenter` 共用 `MachineUI.of(GTMachines.FLUID_IMPORT_HATCH[GTValues.LV]).scale(0.6f)` 演示流体输入仓：`tank(0).withFluid(new FluidStack(GTMaterials.Lubricant.getFluid(), 1000), 20)`。
- `SmashingFactory` 用 `MachineUI.of(GTMachines.ITEM_IMPORT_BUS[GTValues.LV])` 与 `MachineUI.of(GTMachines.ITEM_EXPORT_BUS[GTValues.LV])`，`slot(0).withItem(...)` 演示入料与取成品。
- `WindmillControlCenter` storyboard size `[21, 27, 19]`：主方块 `(10,1,7)`、外壳 `x5..15 y1..5 z7..17`、屋顶风车轴承 `(10,5,12)`、转子（线性底盘 + 羊毛）`x5..15 y6..26 z7..17` 绕 `(10,5,12)` 竖直轴旋转；示范风车轴承 `(3,1,3)` 与 `(17,1,3)`，5x5 十字叶片在 `y2..3`。
- `WindMillControlMachine` 规则：`getMaxControlledSize() = tier * 4 + 4`（机械升级仓决定 `tier`）；主方块 32 格半径内的风车轴承按 `|generatedSpeed| × 512 su` 累加进 `TotalOutput`，`efficiency = min(windmillAround.size(), getMaxControlledSize())`；`LEGAL_DISTANCE = 64` 内存在另一个控制中心时 `hasConflictingController`，配方输出与转速归零；转速取 `min(sqrt((512 + TotalOutput) × efficiency / 512), AllConfigs.server().kinetics.maxRotationSpeed)`。
- `WindmillControlRecipes`：润滑油输入 25 mB、`duration(200)`（10 秒）、`outputStress(512)`。

## CONVENTIONS
- 客户端类不得进入 common 的构造路径；`CTPP.java` 经 `DistExecutor` 只在客户端创建 `ClientProxy`。
- Ponder 场景经 `CTNHPonderLang.init(new CTPPPonderPlugin())` 在 `CommonProxy.gatherData()` 的 `includeClient()` 分支做 lang 提取。
- 思索对象的物品成员经 tag 取：`CTNHPonderItemTags.forItemTags(helper, anchor, tags)` 在 `GTCEu.isDataGen()` 时用 lang datagen 锚点（`CTPPMachines.KINETIC_INPUT_BOX[GTValues.HV]`）注册，运行时组件取 `ItemTags.KINETIC_INPUT_HATCHES` / `KINETIC_OUTPUT_HATCHES` 的客户端同步成员；客户端收到 tag 包（`TagsUpdatedEvent` 的 `CLIENT_PACKET_RECEIVED`）或登出后 `CTNHPonderItemTags` 重算成员并 `PonderIndex.reload()`。
- `PonderTagItemGroups.addItemTagGroup(helper, KineticHatch, tag)` 把 tag 成员并入思索标签 `KineticHatch`，在标签页把同组成员折叠为一个条目、以变体切换；场景绑定由 `CTPPPonderScenes` 独立完成。
- 方块实体渲染注册：`ClientProxy.onClientSetup()` 调 `BlockEntityRenderers.register(...)` 注册 `GENERATOR_COIL` / `TOOLBOX` / `VOLTAGE_TERMINAL` 并注册工具箱 Curios 渲染器；动力学机器在 `KineticMachineBlockEntity.onBlockEntityRegister(...)` 注册 `SplitShaftVisual` 与 `KineticMachineBlockEntityRenderer`，碳刷在 `KineticMachineBlockEntity.onCarbonBrushesBlockEntityRegister(...)` 注册 `CarbonBrushesVisual` 与 `CarbonBrushesRenderer`。
- `SplitShaftVisual` 为旋转轴两端各建半轴实例；转速乘 `getRotationSpeedModifier(dir)`，可见性取 `IKineticMachine.hasShaftTowards(dir)`，非 `IKineticMachine` 机器两端默认可见。
- 市场客户端接线：`ClientProxy.onClientSetup()` 为 `CTPPMachines.KINETIC_MARKET` 注册 `BlockStressValues.IMPACTS` 与 `KineticStats` tooltip 修饰器，为 `CTPPMarketItems.MARKET_TICKET` 注册 `ItemProperties` `ctpp:blank`（`MarketTicket.getEntries(stack).isEmpty()` 时为 `1.0f`，否则 `0.0f`）。
- `MarketTankWidget` 关闭继承的 `showAmountOverlay`，只在 `drawInBackground`（`@OnlyIn(Dist.CLIENT)`）以半缩放绘制右下角流体量；类本体不标 `@OnlyIn`，专用服务器仍可构造。`MarketSlotWidget.canMergeSlot` 仅对 shift-click 应用谓词过滤，普通点击不受影响。
- `MarketOverlaySprites` 仅客户端，经 `Minecraft.getInstance().getTextureAtlas(InventoryMenu.BLOCK_ATLAS)` 取 GTCEu sprite：`pipe()` 用 `overlay_pipe`，`itemOutput(proxy)` / `fluidOutput(proxy)` 按 `PROXY` 选动画输出 sheet、否则选静态 hatch 箭头。`MachineModelMarketOverlayMixin` 仅在 `MachineModel.getMachineQuads` 返回时对 `TradingMachine` 且已选面的模式非 `NONE` 时追加 quad。
- 接线柱线缆几何必须调用 `api/terminal/TerminalWireGeometry`，渲染器内不重复实现。
- `EmitterBeamRenderer` 只渲染服务端下发的光束：`BEAMS`（`id → EmitterBeam`）与 `BEAM_DIMS`（`id → 维度`）两份缓存由 `setBeam` / `removeBeam` 维护，逐帧按维度过滤；`ClientPlayerNetworkEvent.LoggingOut`（`onLogout`）清空两份缓存，防止上一条会话的光束漏进新世界（进入世界后服务端会在 chunk watch 时补发）。
- 光束绘制挂在 `RenderLevelStageEvent` 的 `Stage.AFTER_TRANSLUCENT_BLOCKS`：第一遍用 `CTPPBeamRenderTypes.beamBody()` 画半透明彩色本体（普通 alpha 混合保住暗色等级色），第二遍用 `RenderType.lightning()` 画更细的附加发光核心。半径按 `BASE_RADIUS + RADIUS_PER_AMP × min(amps, PlaceableEmitterMachine.MAX_CONSUMPTION)` 计算，颜色按沿途电压衰减分带，每个内部顶点按一次镜面反射计入 `PlaceableEmitterMachine.bouncePenaltyBlocks(tier)`。

## ANTI-PATTERNS
- 把渲染逻辑写进机器实现类。
- 在客户端渲染器中重算线缆下垂/半径，而非调用 `TerminalWireGeometry`。
- 在 `client/` 中直接引用 `common/` 的服务端专用入口（`CommonProxy`、`CTPPRegistration`）。
- 在市场控件或渲染器中重算货币格式/票据判定，而非调用 `CurrencyUtil` / `MarketTicket`。
- 给 `MarketTankWidget` 启用继承的 `showAmountOverlay` 或把整个控件标 `@OnlyIn(Dist.CLIENT)`（服务端仍需构造）。
- 在机器实现类里直接烘焙 goods 面叠加层（应经 `MachineModelMarketOverlayMixin` + `MarketOverlaySprites`）。

## SCOPE
适用于 `src/main/java/com/mo_guang/ctpp/client` 及其子包。

## READ WHEN
- 改动 CTPP 的 Ponder 场景、标签、渲染器、tooltip、市场控件或工具箱 UI。
- 改动市场 goods 面叠加层或 `ClientProxy.onClientSetup()` 的客户端接线。
- 改动接线柱客户端的选线与预览。

## SOURCE OF TRUTH
- `client/ponder/` 各类与其注册站点（`CTPPPonderPlugin`）。
- `client/renderer/` 各类与 `ClientProxy.onClientSetup()` / `KineticMachineBlockEntity.onBlockEntityRegister(...)` 中的渲染器注册。
- 市场控件与叠加层：`client/{MarketSlotWidget, MarketTankWidget, MarketOverlaySprites}.java` 与 `mixin/gtm/MachineModelMarketOverlayMixin.java`。

## WORKFLOW
1. 先确认 Ponder / 渲染器的注册连线（`CTPPPonderPlugin`、方块实体注册）。
2. 跑 `:modules:CTPP:build`；有条件时进游戏验证观感与交互。
