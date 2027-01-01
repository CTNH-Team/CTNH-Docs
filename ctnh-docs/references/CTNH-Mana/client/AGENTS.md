# CTNH-MANA CLIENT DOMAIN

## OVERVIEW
`client/` 是 CTNH-Mana 的客户端面（94 个 Java 文件）：`ClientProxy` 编排（动态渲染类型、维度特效与 shader、物品属性、Ponder 插件、烘焙模型包装）、Caduceus 轮盘菜单、模型（13）、Mana 自有 Ponder 插件与场景（21）、渲染器与粒子（48，含 `particle/{IconParticle, EpiphyllumBurstParticle}`）、奥术法杖输入与预览、预知第三只眼视野、器具扩散预览、许愿池流星演出，以及亚尔夫海姆/虚境入侵的客户端表现。

## STRUCTURE
```text
client/
├── ClientProxy.java, ArcaneWandInput.java, EyeVision.java, InstrumentDiffusionPreview.java, SeerHandOutline.java, ZenithInvadeClient.java, ZenithMatrixEffect.java
├── gui/radial/                # 4: CaduceusRadialMenu, RadialMenu, RadialMenuScreen, RadialMenuSlot
├── model/                     # 13: CMModels, CollapseModel, CollapserModel, CressonModel, GiantBeeModel, MagicCubeModel, ManaBeeModel, ModelBase, ModelDefinition, NullBodyModel, RoyalServantBeeModel, StarCakeBlockModel, StarCakeItemModel
├── ponder/                    # 21: 4 顶层 + machine/3 + mana/14
│   ├── machine/               # 3: BroadcastChannelChange, SoulInfusionChange, SpireModeChange
│   └── mana/                  # 14: ArcaneReactorScenes, DemonWillScenes, DoubtFluid, DysonBeamScenes, ElementRitualScenes, HellforgeScenes, IndustrialAltar, MagicRituals, MysticSpire, PonderParticleUtil, QuasarEyeScenes, RitualArrayScenes, RunicLoomScene, TerraPlate
├── render/                    # 48: 46 顶层 + particle/2
│   └── particle/              # IconParticle, EpiphyllumBurstParticle
└── utils/                     # RenderUtils
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端编排 | `client/ClientProxy.java`（`ClientProxy extends CommonProxy`；`onClientSetup` 挂 `PrescientEyeItem::worn` 的工程师护目镜谓词、Saber/Caduceus 物品属性谓词与 Ponder 插件） |
| 动态渲染注册 | `ClientProxy.init()`：`VoidArmRenderer.initModels()`、`SeerHandRenderer.initModels()`；`DynamicRenderManager.register` 注册 `zenith_laser`→`ZenithMatrixRender`、`element_ritual`→`ElementRitualRender`、`eternal_garden`→`EternalGardenRender`、`mana_condenser`→`ManaCondenserRender`、`mana_reactor`→`ManaReactorRender`、`demon_will_generator`→`DemonWillRender` |
| 维度特效 | `ClientProxy.registerDimensionEffects()`：`Alfheim.LEVEL.location()` → `AlfheimSky` |
| shader | `ClientProxy.registerShaders()`：`forgotten_land`→`ForgottenLandEffect`、`field_blackstone`→`FieldBlackstoneEffect`、`alfheim_sky`→`AlfheimSky`、`destruction_transition`→`DestructionTransition`、`zenith` 与 `zenith_beam`（静态 getter 暴露） |
| 物品属性谓词 | `ClientProxy.onClientSetup()`：`CMItems.SABER_WAND` 的 `wand_status`（由 `SaberWandItem.getBindMode` 决定）、`CMItems.CADUCEUS` 的 `tool_type`（读 NBT `caduceus_type_index`，除以 12）；`PrescientEyeItem::worn` 作为 Create 工程师护目镜佩戴谓词 |
| 粒子 / 模型层 | `ClientProxy.onRegisterParticleProviders()`（`CMParticleTypes.INDEX_TARGET` → `IconParticle.Provider`；`CMParticleTypes.CRYSTAL_EPIPHYLLUM_BURST` → `EpiphyllumBurstParticle`）；`onRegisterLayerDefinitions()`（`CMModelLayers.init()`，注册 `NULL_BODY` / `COLLAPSE` / `COLLAPSER`） |
| 额外模型注册 | `ClientProxy.registerAdditionalModels()` → `DreamTreeModel.register(event)` 与 `event.register(UltraManaMistModel.HALO)` |
| 烘焙模型包装 | `ClientProxy.onModifyBakingResult()`：`DreamTreeModel.wrap(event)` 替换亚尔夫海姆季节性方块与 Botania 花类世界模型；`UltraManaMistModel.wrap(event)` 把 `UltraManaMistModel.HALO`（`ctnhmana:item/ultra_mana_halo`）与 `GTMaterialItems.MATERIAL_ITEMS.get(TagPrefix.ingot, CMMaterials.Ultra_Mana)` 的 `inventory` 模型合并为未着色、最大自发光的烘焙模型 |
| 渲染层兼容 | `ClientProxy.registerLegacyRenderLayers()`：按方块分组注册 cutout / cutoutMipped / translucent 渲染层 |
| Caduceus 轮盘 | `client/gui/radial/`（4 类）；按键触发在 `event/ForgeEventHandler.keyEvent` |
| 奥术精灵法杖输入 | `client/ArcaneWandInput.java`（客户端 tick / 滚轮 / 渲染预览，松开 `SELECT_ARCANE_SKILL` 时发 `ArcaneWandPacket`，按 `CONFIGURE_ARCANE_WAND` 时发空参包请求打开配置）；`event/CMKeyBindings` 声明按键 |
| 远视者之手预览 | `client/SeerHandOutline.java`：主手/副手 `SaberWandItem` 指向 `SeerHandBlockEntity` 时，经 Outliner 绘出 `defaultTarget()` 与 `target()` 区域 |
| Ponder 插件 | `client/ponder/CTNHManaPonderPlugin.java`（`getModId` → `CTNHMana.MODID`；注册 `CTNHManaPonderScenes` 与 `CTNHManaPonderTags`） |
| Ponder 场景/标签 | `client/ponder/CTNHManaPonderScenes.java`, `CTNHManaPonderTags.java`（标签 `Mana`，经 `CTNHPonderTagHelper` 注册；汇总花格箱、元素中继/仪式祭坛、符文立架、尖塔、工业血之祭坛、`HELLFORGE`、`ETERNAL_WELL_OF_SUFFER`、恶魔意志发电机、仪式机械阵列、戴森光束、类星体之眼、AHCC、烈焰人、仪式推测杖、怀疑液与泰拉凝聚板） |
| Ponder 场景组 | `client/ponder/mana/`：`RunicLoomScene` 提供 `runic_loom/common`（组件 `RUNIC_LOOM` / `ELEMENT_ENERGY_HATCH` / `SPIRIT_CATALYST_HATCH` / `EMPTY_RUNE`）；`ElementRitualScenes` 提供花格箱 / 元素中继 / 元素仪式祭坛的思索脚本（`flowerBox` / `relay` / `altar`），`CTNHManaPonderScenes` 以 `CMBlocks.FLOWER_BOX` / `ELEMENT_RELAY` / `Botania.ELEMENT_RITUAL_ALTAR` / `CMBlocks.RUNE_STAND` 为组件注册这些 storyboard；`MysticSpire`（奥法尖塔三幕）、`IndustrialAltar`（工业血之祭坛 2→3→4→3 级结构演算）、`HellforgeScenes`（`HELLFORGE` / `ETERNAL_WELL_OF_SUFFER` 的意志与链接）、`DemonWillScenes`（`demon_will/{placement,generation,upgrades}`：定位两块恶魔合金区块、浓度差发电与两侧迁移、低浓度与高侧 9999 清空、宝珠/意志核心专精与符文效果）、`RitualArrayScenes`、`DysonBeamScenes`、`QuasarEyeScenes`、`ArcaneReactorScenes`、`MagicRituals`（烈焰人 / 仪式推测杖）、`DoubtFluid`（怀疑液获取与自动化）、`TerraPlate`（泰拉凝聚板）、`PonderParticleUtil` |
| 许愿池流星演出 | `client/render/WishMeteors.java`（`WishingWill.clientTick()` 在 `stars != 0`、结构成型且 `recipeLogic.isWorking()` 时调用 `WishMeteors.emit(this, stars, startTick)`；单抽 1 条轨道、十连 10 条，颜色取 `WishPool.starGroup` 星档，`PRISMATIC` 逐刻改变星核色，`IMPACT = WishPool.DURATION - 12` 触水时绽开星屑） |
| Ponder 机器界面 | `client/ponder/mana/IndustrialAltar.java`（`MachineUI.of(GTMachines.FLUID_IMPORT_HATCH[GTValues.EV]).scale(0.6f)`，摆 EV 流体输入仓面板、`tank(0)` 演示生命源质）、`client/ponder/mana/MysticSpire.java`（`MachineUI.of(CMMultiblockMachines.MysticSpire).scale(0.6f).forceMultiblockActivated()`，摆尖塔主方块面板、`slot(0)` 演示升级符文） |
| 尖塔模式讲解 | `client/ponder/mana/MysticSpire.Scene3`：`showModeUi(scene, util, pos, mode, buttonIndex)` 先经 `SpireModeChange.apply` 把 `MysticSpire.MODE` 切到该模式，再用 `outlineButton` 框住对应按钮（聚焦 0→0、火花扩散 1→3、凝聚扩散 2→1、中转 3→2） |
| Ponder 机器编辑 | `client/ponder/machine/`（`SpireModeChange` 写 `MysticSpire.MODE`、`BroadcastChannelChange` 写 `RedstoneSignalBroadcastHatch.channel`、`SoulInfusionChange` 写 `EternalWosMachine.soul_infusion_mode`；均实现 `MachineEdit`，`revert` 写回改动前的值） |
| Ponder 构建器适配 | `client/ponder/CTNHManaPonderSceneBuilder.java` |
| 模型 | `client/model/`（13） |
| 渲染器 | `client/render/`（46 顶层 + `particle/{IconParticle, EpiphyllumBurstParticle}`）：`AlfheimSky`, `DestructionTransition`, `DreamTreeModel`, `RuinWater`, `DisplacementEcho`, `NullField`, `UltraManaMistModel`, `InstrumentCrystalRenderer`, `WishMeteors`, 实体/机器/BE/动态渲染器 |
| 预知第三只眼视野 | `client/EyeVision.java`（`PrescientEyeItem` 提示、`EYE_SIGHT` / `EYE_ORE` / `EYE_AURA` / `EYE_FLUID` 按键、向服务端发 `EyeSurveyPacket`、客户端矿石透视框渲染）；服务端 `EyeSurveyPacket` 打开 `EyeSurveyFactory` 或回传 `EyeSurveyPacket.Permission` |
| 器具圣械扩散预览 | `client/InstrumentDiffusionPreview.java`（由 `ShroudTerminalItem` 潜行右击 `SacredInstrumentMachine` 切换，按 `SacredInstrumentMachine.PULSES` 绘制覆盖轮廓，10 秒后过期，只读客户端状态） |
| 虚境客户端镜像 / 季节演出 | `client/ZenithInvadeClient.java`, `client/ZenithMatrixEffect.java`；季节演出 `client/render/DestructionTransition.java` |

## CONVENTIONS
- `CTNHManaPonderSceneBuilder extends CTNHPonderSceneBuilder`（CTNH-Lib），只做薄适配：构造时传入 `CTNHMana.MODID` 与 `registerLang`，后者在 `GTCEu.isDataGen()` 时调 `REGISTRATE.genLang(key, en, cn)` 抽取文案。
- Ponder 场景文案内嵌在场景文件里，用 `scene.title(id, en, cn)` / `scene.showText(ticks, en, cn)` 三参形式，不走 lang key。
- Ponder 插件由 `ClientProxy.onClientSetup()` 经 `PonderIndex.addPlugin(new CTNHManaPonderPlugin())` 挂载；插件本身不含注册逻辑。
- 动态渲染类型必须在 `ClientProxy.init()` 注册，渲染类本身只提供 `TYPE`。
- Caduceus / Saber 的客户端行为由「网络包 + 物品属性谓词」两处共同决定，改动需成对检查。
- `scene.showUI(MachineUI)` 链用三段式摆放 API 在编译期强制机器位置：`at(Vec3)` 只定箭头、返回的 `MachineUiAnchor` 必须再写 `machinePos(pos)` 才能继续 `slot` / `tank` / `show`；`at(BlockPos)` 一步到位。缺少机器位置的面板只记一行错误、不绘制；`IndustrialAltar` 与 `MysticSpire` 的面板都按 `at(...).machinePos(...)` 摆放。
- 奥术精灵法杖的预览与滚轮选择只存在于客户端；`ArcaneWandInput` 只在松开选择键或点击配置时发送 `ArcaneWandPacket`，服务端 `ArcaneWandPacket` 负责打开配置或提交技能切换。
- `SeerHandOutline` 只读取 `SaberWandItem.seerSource` 指向的 `SeerHandBlockEntity` 区域，不改方块、实体或机器状态。
- `CMModelLayers` 定义在注册域，`ClientProxy.onRegisterLayerDefinitions()` 负责向 `EntityRenderersEvent.RegisterLayerDefinitions` 注册 `NULL_BODY` / `COLLAPSE` / `COLLAPSER` 图层。
- `DreamTreeModel` 与 `UltraManaMistModel` 只在 `ClientProxy.onModifyBakingResult()` 中包装烘焙结果：`UltraManaMistModel.wrap(event)` 把 `UltraManaMistModel.HALO` 与 `ultra_mana_ingot` 背包模型合并，输出未着色、最大自发光的烘焙模型；`ClientProxy.registerAdditionalModels()` 注册 `UltraManaMistModel.HALO`。
- `EyeVision` 与 `InstrumentDiffusionPreview` 只做客户端提示、视野与扩散预览，不写服务端状态；视野权限由 `EyeSurveyPacket` / `EyeSurveyPacket.Permission` 与 `PrescientEyeItem.canSurvey` 判定。
- `WishMeteors` 只在 `WishingWill.clientTick()` 中经 `WishMeteors.emit` 发射，读取同步的 `stars` / `startTick` 与实际进度，不写抽数、奖励或配方状态；`PRISMATIC` 星档每刻按 HSV 变色，十连以池心为中点排列轨道。
- `EpiphyllumBurstParticle` 由 `ClientProxy.onRegisterParticleProviders()` 挂到 `CMParticleTypes.CRYSTAL_EPIPHYLLUM_BURST`，对应 `CrystalEpiphyllumBlockEntity` 碎裂时的粒子事件。

## ANTI-PATTERNS
- 把 Mana 的 Ponder 场景/标签/插件搬到 CTNH-Core 或 CTNH-Lib（共享 builder 才归 Lib）。
- 在渲染器里复制 CTNH-Lib 已有的渲染或 lang 抽取逻辑，而非继承/复用。
- 改动 Caduceus / Saber 客户端行为时只改物品属性谓词或只改网络包其中一处。
- 在 `ClientProxy` 之外的客户端类里注册 shader、粒子 provider、模型层或动态渲染类型。
- 在客户端直接写光环、世界季节或法杖配置状态，绕过 `ArcaneWandPacket` / 服务端 `ArcaneWandData` / `PsionicAuraManager`。
- 绕过 `DreamTreeModel` / `UltraManaMistModel` 直接改模型 JSON 来实现季节贴图或光晕合并。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/client` 及其子包。

## READ WHEN
- 新增或修改 Mana Ponder 场景、标签或插件。
- 改动 Caduceus 轮盘菜单、模型或渲染器。
- 改动奥术精灵法杖输入、远视者之手预览或物品属性谓词。
- 改动亚尔夫海姆维度特效、季节演出、虚境入侵的客户端表现或烘焙模型包装。
- 改动预知第三只眼视野、器具圣械扩散预览或 `EyeSurveyPacket` 的客户端交互。
- 改动许愿池流星演出（`client/render/WishMeteors.java`）或产魔花碎裂粒子（`EpiphyllumBurstParticle`）。
- 新增 shader、粒子类型、动态渲染类型或模型层。

## SOURCE OF TRUTH
- `client/ClientProxy.java`（注册与编排）、`client/ponder/CTNHManaPonderPlugin.java`、`client/EyeVision.java`、`client/InstrumentDiffusionPreview.java`、`client/render/WishMeteors.java`。
- 共享 Ponder builder：`references/CTNH-Lib/client/AGENTS.md`。

## WORKFLOW
1. 写 Ponder 场景前先读 CTNH-Lib 的共享 builder 指南。
2. 场景/标签在插件里注册，文案用场景内嵌三参 API。
3. Ponder 文案或 lang 改动后跑 `:modules:CTNH-Mana:runData`。
4. 渲染/shader/输入改动在游戏内验证，跑 `:modules:CTNH-Mana:build`。
