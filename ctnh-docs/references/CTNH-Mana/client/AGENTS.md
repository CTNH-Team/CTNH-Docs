# CTNH-MANA CLIENT DOMAIN

## OVERVIEW
`client/` 是 CTNH-Mana 的客户端面（80 个 Java 文件）：ClientProxy 编排（动态渲染与维度特效注册 / shader / 物品属性谓词 / 模型层 / Ponder 插件 / 烘焙模型包装）、Caduceus 轮盘菜单、奥术法杖输入与瞄准轮廓、模型、Mana 自有 Ponder 插件与场景、渲染器与粒子，以及虚境入侵与天顶矩阵的客户端镜像。

## STRUCTURE
```text
client/
├── ClientProxy.java, ArcaneWandInput.java, SeerHandOutline.java, ZenithInvadeClient.java, ZenithMatrixEffect.java
├── gui/radial/                # 4: CaduceusRadialMenu, RadialMenu, RadialMenuScreen, RadialMenuSlot
├── model/                     # 13: CMModels, CollapseModel, CollapserModel, CressonModel, GiantBeeModel, MagicCubeModel, ManaBeeModel, ModelBase, ModelDefinition, NullBodyModel, RoyalServantBeeModel, StarCakeBlockModel, StarCakeItemModel
├── ponder/                    # 4: CTNHManaPonderPlugin, CTNHManaPonderSceneBuilder, CTNHManaPonderScenes, CTNHManaPonderTags
│   ├── machine/               # SpireModeChange
│   └── mana/                  # 6: ElementRitualScenes, IndustrialAltar, MagicRituals, MysticSpire, PonderParticleUtil, TerraPlate
├── render/                    # 45: AlfheimSky, AntagonismRender, ArcaneCogwheelRenderer, BeeNukeProjectileRenderer, CollapseRenderer, CollapserRenderer, CressonRenderer, DeltaSparkRenderer, DemonWillRender, DestructionTransition, DisplacementEcho, DreamTreeModel, ElementRelayRenderer, ElementRitualRender, EternalGardenRender, FieldBlackstoneEffect, FlowerBoxRenderer, ForgottenLandEffect, GiantBeeRenderer, MaliciousThermalilyProjectileRenderer, ManaBeeRenderer, ManaCondenserRender, ManaReactorRender, NullBodyRenderer, NullField, NullStaticLayer, OmegaSparkRenderer, PixieRenderer, RainbowFishRenderer, RoyalServantBeeRenderer, RuinWater, RuneStandRenderer, SeerHandRenderer, ShroudGazingRender, StarCakeItemRender, StarCakeMachineBERProvider, StarCakeRender, TerraWaveRenderer, UltraManaMistModel, UltraManaMistRenderType, VoidArmRenderer, VoidBulletRenderer, WitherAconiteProjectileRenderer, WorldTreeHeartRenderer, ZenithMatrixRender
│   └── particle/              # IconParticle
└── utils/                     # RenderUtils
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端编排 | `client/ClientProxy.java`（`ClientProxy extends CommonProxy`） |
| 动态渲染注册 | `ClientProxy.init()`：`VoidArmRenderer.initModels()`、`SeerHandRenderer.initModels()`，并用 `DynamicRenderManager.register` 注册 `zenith_laser`, `element_ritual`, `eternal_garden`, `mana_condenser`, `mana_reactor`, `demon_will_generator` 六个渲染类型 |
| 维度特效 | `ClientProxy.registerDimensionEffects()`：为 `Alfheim.LEVEL.location()` 注册 `AlfheimSky` |
| shader | `ClientProxy.registerShaders()`：`forgotten_land` → `ForgottenLandEffect`、`field_blackstone` → `FieldBlackstoneEffect`、`alfheim_sky` → `AlfheimSky`、`destruction_transition` → `DestructionTransition`。另注册 `zenith` 与 `zenith_beam`，经静态 getter 暴露 |
| 物品属性谓词 | `ClientProxy.onClientSetup()`：`CMItems.SABER_WAND` 的 `wand_status`（由 `SaberWandItem.getBindMode` 决定）、`CMItems.CADUCEUS` 的 `tool_type`（读 NBT `caduceus_type_index`，除以 12） |
| 渲染层 | `ClientProxy.registerLegacyRenderLayers()`：对 `cutout`、`cutoutMipped`、`translucent` 三组方块设置回退渲染层 |
| 粒子 / 模型层 | `ClientProxy.onRegisterParticleProviders()`（`CMParticleTypes.INDEX_TARGET` → `IconParticle.Provider`）、`onRegisterLayerDefinitions()`（`CMModelLayers.init()` 并注册 `NULL_BODY` / `COLLAPSE` / `COLLAPSER` 三层） |
| Caduceus 轮盘 | `client/gui/radial/`（4 类）；按键触发在 `event/ForgeEventHandler.keyEvent` |
| 奥术法杖输入 / 面板 | `client/ArcaneWandInput.java`（按住 `SELECT_ARCANE_SKILL` 滚动预览，松键发 `ArcaneWandPacket` 提交；`CONFIGURE_ARCANE_WAND` 请求打开面板）、`common/gui/ArcaneWandUi`、`common/item/equipment/ArcaneSkill` |
| 远视者之手轮廓 | `client/SeerHandOutline.java`（主手持有 `SaberWandItem` 且绑定 `SeerHandBlockEntity` 时用 `Outliner` 画出搜索范围与目标） |
| Ponder 插件 | `client/ponder/CTNHManaPonderPlugin.java`（`getModId` → `CTNHMana.MODID`；注册 `CTNHManaPonderScenes` 与 `CTNHManaPonderTags`） |
| Ponder 场景/标签 | `client/ponder/CTNHManaPonderScenes.java`, `CTNHManaPonderTags.java`（标签 `CTNHManaPonderTags.Mana`，id `ctnhmana:mana`） |
| 元素仪式场景 | `client/ponder/mana/ElementRitualScenes.java`（`element_flower_box`、`element_relay`、`element_ritual_altar` 三段故事板，`CTNHManaPonderScenes` 将其挂到花格箱、元素中继、元素共鸣仪式台与符文支架） |
| 尖塔 / 仪式场景 | `client/ponder/mana/`（`MysticSpire` 奥法尖塔、`MagicRituals` 的 `Blaze` 烈焰人与 `RitualDiviner` 仪式推测杖、`IndustrialAltar` 工业血之祭坛、`TerraPlate` 泰拉凝聚板、`PonderParticleUtil`） |
| Ponder 机器界面 | `client/ponder/mana/IndustrialAltar.java`（`MachineUI.of(GTMachines.FLUID_IMPORT_HATCH[GTValues.EV])`，摆 EV 流体输入仓面板、`tank(0)` 演示生命源质）、`client/ponder/mana/MysticSpire.java`（`MachineUI.of(CMMultiblockMachines.MysticSpire).scale(0.6f).forceMultiblockActivated()`，摆尖塔主方块面板、`slot(0)` 演示升级符文） |
| 尖塔模式讲解 | `client/ponder/mana/MysticSpire.Scene3`：`showModeUi(...)` 先经 `SpireModeChange.apply` 把 `MysticSpire.MODE` 切到该模式，再用 `outlineButton` 框住对应按钮（聚焦 0→0、火花扩散 1→3、凝聚扩散 2→1、中转 3→2） |
| Ponder 机器编辑 | `client/ponder/machine/SpireModeChange.java`（`MachineEdit`；`apply` 写 `MysticSpire.MODE`，`revert` 写回改动前的值） |
| Ponder 构建器适配 | `client/ponder/CTNHManaPonderSceneBuilder.java` |
| 模型 | `client/model/`（13） |
| 渲染器 | `client/render/`（45）+ `render/particle/IconParticle` |
| 雾树模型包装 | `ClientProxy.registerDreamTreeModels()` 调 `DreamTreeModel.register(event)` 注册 `PURPLE` / `GRASS` / `SNOWY_GRASS` 附加模型；`ClientProxy.onModifyBakingResult()` 调 `DreamTreeModel.wrap(event)` 并包装 `ultra_mana_ingot` |
| 究极魔力锭迷雾模型 | `ClientProxy.onModifyBakingResult(ModelEvent.ModifyBakingResult)`：把 `ultra_mana_ingot` 的 `ModelResourceLocation(CTNHMana.id("ultra_mana_ingot"), "inventory")` 烘焙模型替换为 `UltraManaMistModel` 包装；迷雾 pass 用 `UltraManaMistRenderType.mist()`，贴图取 `avaritia:misc/halo` 与 `avaritia:misc/halo_noise` |
| 虚境客户端镜像 | `client/ZenithInvadeClient.java`（天空裂缝 / 开场动画 / `shroud_whisper` 循环声音）、`client/ZenithMatrixEffect.java`（天顶矩阵闪屏震动、天空裂缝、FOV 脉冲、入侵雾色染紫） |

## CONVENTIONS
- `CTNHManaPonderSceneBuilder extends CTNHPonderSceneBuilder`（CTNH-Lib），只做薄适配：构造时传入 `CTNHMana.MODID` 与 `registerLang`，后者在 `GTCEu.isDataGen()` 时调 `REGISTRATE.genLang(key, en, cn)` 抽取文案。
- Ponder 场景文案内嵌在场景文件里，用 `scene.title(id, en, cn)` / `scene.showText(ticks, en, cn)` 三参形式，不走 lang key。
- Ponder 插件由 `ClientProxy.onClientSetup()` 经 `PonderIndex.addPlugin(new CTNHManaPonderPlugin())` 挂载；插件本身不含注册逻辑。
- 动态渲染类型必须在 `ClientProxy.init()` 注册，渲染类本身只提供 `TYPE`；维度特效同样只在 `ClientProxy.registerDimensionEffects()` 注册。
- Caduceus / Saber / ArcaneWand 的客户端行为由「网络包 + 物品属性谓词或客户端输入类」共同决定，改动需成对检查：`ArcaneWandInput` 只做预览，松键提交 `ArcaneWandPacket`；`SeerHandOutline` 只读取 `SaberWandItem.seerSource` 与 `SeerHandBlockEntity` 的搜索结果。
- `scene.showUI(MachineUI)` 链用三段式摆放 API 在编译期强制机器位置：`at(Vec3)` 只定箭头、返回的 `MachineUiAnchor` 必须再写 `machinePos(pos)` 才能继续 `slot` / `tank` / `show`；`at(BlockPos)` 一步到位。缺少机器位置的面板只记一行错误、不绘制；`IndustrialAltar` 与 `MysticSpire` 的面板都按 `at(...).machinePos(...)` 摆放。
- 渲染层回退只放在 `ClientProxy.registerLegacyRenderLayers()`；模型层定义集中在 `registry/CMModelLayers`。

## ANTI-PATTERNS
- 把 Mana 的 Ponder 场景/标签/插件搬到 CTNH-Core 或 CTNH-Lib（共享 builder 才归 Lib）。
- 在渲染器里复制 CTNH-Lib 已有的渲染或 lang 抽取逻辑，而非继承/复用。
- 改动 Caduceus / Saber / ArcaneWand 客户端行为时只改物品属性谓词或只改网络包其中一处。
- 在 `ClientProxy` 之外的客户端类里注册 shader、粒子 provider、动态渲染类型或模型层。
- 把 `SeerHandOutline` / `ArcaneWandInput` 的预览状态写进服务端逻辑或存档。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/client` 及其子包。

## READ WHEN
- 新增或修改 Mana Ponder 场景、标签或插件。
- 改动 Caduceus 轮盘菜单、奥术法杖输入面板、模型或渲染器。
- 改动亚尔夫海姆天空、毁灭季过渡或虚境入侵的客户端表现（天空裂缝、开场动画、`shroud_whisper` 循环）。
- 新增 shader、粒子类型、模型层或物品属性谓词。

## SOURCE OF TRUTH
- `client/ClientProxy.java`（注册与编排）、`client/ponder/CTNHManaPonderPlugin.java`。
- 共享 Ponder builder：`references/CTNH-Lib/client/AGENTS.md`。

## WORKFLOW
1. 写 Ponder 场景前先读 CTNH-Lib 的共享 builder 指南。
2. 场景/标签在插件里注册，文案用场景内嵌三参 API。
3. Ponder 文案或 lang 改动后跑 `:modules:CTNH-Mana:runData`。
4. 渲染/shader 改动在游戏内验证，跑 `:modules:CTNH-Mana:build`。
