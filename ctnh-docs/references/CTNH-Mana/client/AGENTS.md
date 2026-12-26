# CTNH-MANA CLIENT DOMAIN

## OVERVIEW
`client/` 是 CTNH-Mana 的客户端面（75 个 Java 文件）：ClientProxy 编排（动态渲染注册 / shader / 维度效果 / 物品属性 / Ponder 插件 / 烘焙模型包装）、Caduceus 轮盘菜单、模型、Mana 自有 Ponder 插件与场景、渲染器与粒子、奥术精灵法杖客户端输入与远视者之手预览，以及虚境入侵与亚尔夫海姆的客户端表现。

## STRUCTURE
```text
client/
├── ArcaneWandInput.java, ClientProxy.java, SeerHandOutline.java, ZenithInvadeClient.java, ZenithMatrixEffect.java
├── gui/radial/                # CaduceusRadialMenu, RadialMenu, RadialMenuScreen, RadialMenuSlot
├── model/                     # 12: CMModels, CollapseModel, CollapserModel, CressonModel, GiantBeeModel, MagicCubeModel, ModelBase, ModelDefinition, NullBodyModel, RoyalServantBeeModel, StarCakeBlockModel, StarCakeItemModel
├── ponder/                    # CTNHManaPonderPlugin, CTNHManaPonderSceneBuilder, CTNHManaPonderScenes, CTNHManaPonderTags
│   ├── machine/               # SpireModeChange
│   └── mana/                  # 6: ElementRitualScenes, IndustrialAltar, MagicRituals, MysticSpire, PonderParticleUtil, TerraPlate
├── render/                    # 41: AlfheimSky, AntagonismRender, ArcaneCogwheelRenderer, BeeNukeProjectileRenderer, CollapseRenderer, CollapserRenderer, CressonRenderer, DeltaSparkRenderer, DemonWillRender, DestructionTransition, DisplacementEcho, DreamTreeModel, ElementRelayRenderer, ElementRitualRender, EternalGardenRender, FlowerBoxRenderer, GiantBeeRenderer, MaliciousThermalilyProjectileRenderer, ManaCondenserRender, ManaReactorRender, NullBodyRenderer, NullField, NullStaticLayer, OmegaSparkRenderer, PixieRenderer, RainbowFishRenderer, RoyalServantBeeRenderer, RuinWater, RuneStandRenderer, SeerHandRenderer, ShroudGazingRender, StarCakeItemRender, StarCakeMachineBERProvider, StarCakeRender, TerraWaveRenderer, UltraManaMistModel, UltraManaMistRenderType, VoidArmRenderer, VoidBulletRenderer, WitherAconiteProjectileRenderer, ZenithMatrixRender
│   └── particle/              # IconParticle
└── utils/                     # RenderUtils
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端编排 | `client/ClientProxy.java`（`ClientProxy extends CommonProxy`） |
| 动态渲染注册 | `ClientProxy.init()`：`VoidArmRenderer.initModels()`、`SeerHandRenderer.initModels()`，并用 `DynamicRenderManager.register` 注册 `zenith_laser`（`ZenithMatrixRender`）、`element_ritual`（`ElementRitualRender`）、`eternal_garden`（`EternalGardenRender`）、`mana_condenser`（`ManaCondenserRender`）、`mana_reactor`（`ManaReactorRender`）、`demon_will_generator`（`DemonWillRender`）六个渲染类型 |
| shader / 维度效果 | `ClientProxy.registerShaders()`：`alfheim_sky`（`AlfheimSky`）、`destruction_transition`（`DestructionTransition`）、`zenith`、`zenith_beam`，经静态 getter 暴露；`ClientProxy.registerDimensionEffects()` 把 `AlfheimSky` 绑到 `Alfheim.LEVEL.location()` |
| 物品属性谓词 | `ClientProxy.onClientSetup()`：`CMItems.SABER_WAND` 的 `wand_status`（由 `SaberWandItem.getBindMode` 决定）、`CMItems.CADUCEUS` 的 `tool_type`（读 NBT `caduceus_type_index`，除以 12） |
| 粒子 / 模型层 | `ClientProxy.onRegisterParticleProviders()`（`CMParticleTypes.INDEX_TARGET` → `IconParticle.Provider`）、`onRegisterLayerDefinitions()`（`CMModelLayers.init()` 并注册 `NULL_BODY` / `COLLAPSE` / `COLLAPSER` 层定义） |
| Caduceus 轮盘 | `client/gui/radial/`（4 类）；按键触发在 `event/ForgeEventHandler.keyEvent` |
| 奥术精灵法杖输入 | `client/ArcaneWandInput.java`：主手持 `ArcaneWandItem` 时，`CONFIGURE_ARCANE_WAND`（默认 N）发无参 `ArcaneWandPacket` 开配置面板；按住 `SELECT_ARCANE_SKILL`（默认 V）滚轮循环主动技能，松键或右击时发带法杖 UUID/技能 ID 的 `ArcaneWandPacket`；HUD 预览只绘制未提交的候选技能 |
| 远视者之手预览 | `client/SeerHandOutline.java`：主手/副手 `SaberWandItem` 已绑定 `SeerHandBlockEntity` 时，用 Create Outliner 绘制默认目标与当前目标范围框 |
| Ponder 插件 | `client/ponder/CTNHManaPonderPlugin.java`（`getModId` → `CTNHMana.MODID`；注册 `CTNHManaPonderScenes` 与 `CTNHManaPonderTags`） |
| Ponder 场景/标签 | `client/ponder/CTNHManaPonderScenes.java`, `CTNHManaPonderTags.java` |
| 花格箱 / 元素仪式场景 | `client/ponder/mana/ElementRitualScenes.java`：`flowerBox`、`relay`、`altar` 三段教程；`FLOWER_BOX`、`ELEMENT_RELAY`、`Botania.ELEMENT_RITUAL_ALTAR` 与 `RUNE_STAND` 每个组件都挂这三段故事板并归入 `Mana` 标签 |
| 尖塔 / 仪式场景 | `client/ponder/mana/`（`MysticSpire` 奥法尖塔、`MagicRituals` 烈焰人 / 仪式推测杖、`IndustrialAltar` 工业血之祭坛、`TerraPlate` 泰拉凝聚板、`PonderParticleUtil`） |
| Ponder 机器界面 | `client/ponder/mana/IndustrialAltar.java`（`MachineUI.of(GTMachines.FLUID_IMPORT_HATCH[GTValues.EV])`，摆 EV 流体输入仓面板、`tank(0)` 演示生命源质）、`client/ponder/mana/MysticSpire.java`（`MachineUI.of(CMMultiblockMachines.MysticSpire).forceMultiblockActivated()`，摆尖塔主方块面板、`slot(0)` 演示升级符文） |
| 尖塔模式讲解 | `client/ponder/mana/MysticSpire.Scene3`：`showModeUi(...)` 先经 `SpireModeChange.apply` 把 `MysticSpire.MODE` 切到该模式，再用 `outlineButton` 框住对应按钮（聚焦 0→0、火花扩散 1→3、凝聚扩散 2→1、中转 3→2） |
| Ponder 机器编辑 | `client/ponder/machine/SpireModeChange.java`（`MachineEdit`；`apply` 写 `MysticSpire.MODE`，`revert` 写回改动前的值） |
| Ponder 构建器适配 | `client/ponder/CTNHManaPonderSceneBuilder.java` |
| 模型 | `client/model/`（12） |
| 渲染器 | `client/render/`（41）+ `render/particle/IconParticle`；含实体/弹射物渲染器（`CollapseRenderer`、`CollapserRenderer`、`CressonRenderer`、`NullBodyRenderer`、`PixieRenderer`、`RainbowFishRenderer`、`TerraWaveRenderer`、`VoidBulletRenderer` 等）、机器/动力渲染器（`VoidArmRenderer`、`SeerHandRenderer`、`ArcaneCogwheelRenderer`、`ElementRitualRender` 等）与天气/水体/季节表现（`AlfheimSky`、`RuinWater`、`DestructionTransition`、`DreamTreeModel`） |
| 物品迷雾模型包装 | `ClientProxy.onModifyBakingResult(ModelEvent.ModifyBakingResult)`：先调 `DreamTreeModel.wrap(event)` 处理季节模型，再把 `ultra_mana_ingot` 的 `ModelResourceLocation(CTNHMana.id("ultra_mana_ingot"), "inventory")` 烘焙模型替换为 `UltraManaMistModel` 包装；迷雾 pass 用 `UltraManaMistRenderType.mist()`，贴图取 `avaritia:misc/halo` 与 `avaritia:misc/halo_noise`；`DreamTreeModel.register(event)` 在 `ModelEvent.RegisterAdditional` 注册季节模型 |
| 虚境客户端镜像 | `client/ZenithInvadeClient.java`, `client/ZenithMatrixEffect.java`；设备坍缩眼与伪装显示还经 `NullSignalPacket` → `NullField.update` / 实体标签 |

## CONVENTIONS
- `CTNHManaPonderSceneBuilder extends CTNHPonderSceneBuilder`（CTNH-Lib），只做薄适配：构造时传入 `CTNHMana.MODID` 与 `registerLang`，后者在 `GTCEu.isDataGen()` 时调 `REGISTRATE.genLang(key, en, cn)` 抽取文案。
- Ponder 场景文案内嵌在场景文件里，用 `scene.title(id, en, cn)` / `scene.showText(ticks, en, cn)` 三参形式，不走 lang key。
- Ponder 插件由 `ClientProxy.onClientSetup()` 经 `PonderIndex.addPlugin(new CTNHManaPonderPlugin())` 挂载；插件本身不含注册逻辑。
- 动态渲染类型必须在 `ClientProxy.init()` 注册，渲染类本身只提供 `TYPE`。
- Caduceus / Saber 的客户端行为由「网络包 + 物品属性谓词」两处共同决定，改动需成对检查；奥术精灵法杖的客户端预览与提交经 `ArcaneWandInput`，服务端裁定与冷却在 `ArcaneWandItem` / `ArcaneWandData`。
- 客户端不持有权威技能状态：`ArcaneWandInput` 只保存当前预览的技能列表与选择序号，提交后由 `ArcaneWandPacket.execute` 在服务端校验持有者与法杖归属。
- `scene.showUI(MachineUI)` 链用三段式摆放 API 在编译期强制机器位置：`at(Vec3)` 只定箭头、返回的 `MachineUiAnchor` 必须再写 `machinePos(pos)` 才能继续 `slot` / `tank` / `show`；`at(BlockPos)` 一步到位。缺少机器位置的面板只记一行错误、不绘制；`IndustrialAltar` 与 `MysticSpire` 的面板都按 `at(...).machinePos(...)` 摆放。
- 物品模型/渲染注册走 `ClientProxy` 的事件订阅（`ModelEvent.RegisterAdditional`、`ModelEvent.ModifyBakingResult`、`RegisterParticleProvidersEvent`、`EntityRenderersEvent.RegisterLayerDefinitions`、`RegisterShadersEvent`、`RegisterDimensionSpecialEffectsEvent`）；渲染类只实现绘制。

## ANTI-PATTERNS
- 把 Mana 的 Ponder 场景/标签/插件搬到 CTNH-Core 或 CTNH-Lib（共享 builder 才归 Lib）。
- 在渲染器里复制 CTNH-Lib 已有的渲染或 lang 抽取逻辑，而非继承/复用。
- 改动 Caduceus / Saber 客户端行为时只改物品属性谓词或只改网络包其中一处；法杖技能选择只改客户端预览而不走 `ArcaneWandPacket`。
- 在 `ClientProxy` 之外的客户端类里注册 shader、粒子 provider 或模型层。
- 在客户端直接结算法杖冷却、技能费用或光环强度。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/client` 及其子包。

## READ WHEN
- 新增或修改 Mana Ponder 场景、标签或插件。
- 改动 Caduceus 轮盘菜单、模型或渲染器。
- 改动奥术精灵法杖客户端输入/预览、远视者之手预览框。
- 改动虚境入侵或亚尔夫海姆的客户端表现（天空裂缝、季节切换、坍缩眼、开场动画、`shroud_whisper` 循环）。
- 新增 shader、粒子类型或物品属性谓词。

## SOURCE OF TRUTH
- `client/ClientProxy.java`（注册与编排）、`client/ponder/CTNHManaPonderPlugin.java`、`client/ArcaneWandInput.java`、`client/SeerHandOutline.java`。
- 共享 Ponder builder：`references/CTNH-Lib/client/AGENTS.md`。

## WORKFLOW
1. 写 Ponder 场景前先读 CTNH-Lib 的共享 builder 指南。
2. 场景/标签在插件里注册，文案用场景内嵌三参 API。
3. Ponder 文案或 lang 改动后跑 `:modules:CTNH-Mana:runData`。
4. 渲染/shader/客户端输入改动在游戏内验证，跑 `:modules:CTNH-Mana:build`。
