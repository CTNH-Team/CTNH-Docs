# CTNH-MANA COMMON DOMAIN

## OVERVIEW
`common/` 是 CTNH-Mana 的实现核心（222 个 Java 文件，本模块最大域）：代理与注册编排、多方块机器（34）、单方块机器与采矿设备、物品（8 个子包与 4 个顶层类）、实体与 AI、方块与方块实体、能力、GUI、仓室、仪式适配器与仪式类型、灵能光环、亚尔夫海姆世界生成，以及虚境入侵服务端流程。

## STRUCTURE
```text
common/
├── CommonProxy.java, DigitalWosMachine.java
├── aura/                       # 4: AuraTier, AuraType, ChunkAuraData, PsionicAuraManager
├── blockentity/
│   ├── 7 顶层: ElementRelayBlockEntity, ElvenPlateBlockEntity, FlowerBoxBlockEntity, PixieHomeBlockEntity, RuneStandBlockEntity, SubspaceTunnelBlockEntity, WitherAconiteTrapBlockEntity
│   ├── flower/                 # 7: AnattaLotusBlockEntity, BlackVeinMarigoldBlockEntity, BloodAntiarisBlockEntity, DemonFlytrapBlockEntity, GenethistleBlockEntity, ParaRosiaBlockEntity, TulpenmanieBlockEntity
│   └── machine/                # FlowerCakeBlockEntity (MetaMachineBlockEntity + GeoBlockEntity 外壳)
├── blocks/                     # 21: CoilType, DoubleWaterPlantBlock, DreamSaplingBlock, ElementRelayBlock, ElvenBerriesBlock, ElvenPlateBlock, FlowerBoxBlock, ForgottenLanternBlock, FrameBlock, GlimmerGrassBlock, GlowingWorldLeavesBlock, IridescentClusterBlock, ManaHiveBlock, ManaIndicatorLight, PixieHomeBlock, PsionicPowerTriggerBlock, RitualCrownBlock, RuneBlock, RuneStandBlock, SubspaceTunnelBlock, WitherAconiteTrapBlock
├── capability/                 # DamageClampCapability
├── entity/
│   ├── 15 顶层: AbstractRampageBee, Collapse, Collapser, Cresson, DeltaSpark, GiantBee, Kingdom, ManaBee, NullBody, NullInterference, OmegaSpark, Pixie, RainbowFish, RoyalServantBee, WorldTreeHeart
│   ├── ai/                     # 8: GiantBeeChaseGoal, GiantBeeFlowerAttractionGoal, GiantBeePhase3Goal, GiantBeePollenGoal, GiantBeeSkyPatrolGoal, GiantBeeWanderGoal, RoyalServantChargeGoal, RoyalServantDashGoal
│   ├── navigation/             # 2: RampageFlyingPathNavigation, RampageNodeEvaluator
│   └── projectile/             # 6: BeeNukeProjectile, CressonMissile, MaliciousThermalilyProjectile, TerraWave, VoidBullet, WitherAconiteProjectile
├── event/
│   ├── DestructionSeason.java
│   └── zenith/                 # 6: ZenithGlitchText, ZenithInvadeEffects, ZenithInvadeEvent, ZenithInvadeManager, ZenithInvadeMessages, ZenithInvaders
├── flowerbox/                  # FlowerElements
├── gui/                        # 9: AnimationTextureY, ArcButtonWidget, ArcaneWandUi, BaseManaMachineGui, ExtendedCentralControlBusCircuitUi, ManaStatusGui, SelectableCircuitSlotWidget, ShroudSurveyWidget, ShroudUi
├── item/
│   ├── 4 顶层: FlowerCakeItem, SpiritRealmFragmentItem, TooltipsBlockItem, ZenithDebugToolItem
│   ├── bloodmagicjade/         # JadeItem
│   ├── bosssummoner/           # 4: BossSummonerBehavior, IThrowableItem, ThrowItem, ThrowableSummoner
│   ├── caduceus/               # 2: CaduceusItem, MultiToolDefinition
│   ├── dungeon/                # PerfectMineKeyItem
│   ├── equipment/              # 14: ArcaneEffects, ArcaneSkill, ArcaneWandItem, CompressionOrbItem, DeconstructionBeam, DeepCompression, KoishiEyeItem, PsionicPull, SaberWandItem, ShroudTerminalItem, SkyDestroyerItem, TaintedBloodWeepingEye, TerraBroadswordItem, YurikoRingItem
│   ├── manafuelstick/          # IManaFuelStick
│   ├── manamachineupgrade/     # 9: BeeVisionUpgradeItem, BMUpgradeItemT1/T2, BTUpgradeItemT1/T2/T3, GTUpgradeItemT1/T2, ManaMachineUpgradeItem
│   └── rune/                   # 3: IRuneItem, RuneElementType, SpireUpgradeRuneItem
├── kinetics/                   # 6: ArcaneCogwheelBlock, ArcaneCogwheelBlockEntity, SeerHandBlock, SeerHandBlockEntity, VoidArmBlock, VoidArmBlockEntity
├── machine/
│   ├── 5 顶层: FlowerCakeBlock, FlowerCakeMachine, GemSublimatorMachine, QuantumEndpoint, SubspaceTunnelMachine
│   └── miner/                  # 3: DisplacementMiner, MinerDisplacement, MinerLink
├── multiblock/                 # 34: ArcaneHighEnergyCompressionReactorCore, BaseManaMultiBlockMachine, CrossParallelManaMultiBlockMachine, DemonWillMachine, ElementRitualAltar, EternalGarden, EternalWosMachine, HellForgeMachine, ICentralStorageMachine, IChannelMachine, IndustrialAltarMachine, IndustrialGemInlayMachine, IndustrialSalvagingMachine, MachineUtils, ManaCondenserMachine, ManaForceTransformer, ManaFuelInfuserMachine, ManaMultiBlockMachine, ManaReactor, MeteorCaptureMachine, MultiPatternMultiblockMachine, MysticSpire, NicollDysonBeams, QuasarEye, RitualMatch, RitualMechanicalMachine, SacredInstrumentMachine, SpireBigMath, SpireMath, TwistedFusionMachine, WishingWill, ZenithMachine, ZenithMatrixMachine, ZenithSpire
├── parts/                      # 5 顶层: CentralControlBus, CMPartsAbility, ExtendedCentralControlBus, ManaHatch, RedstoneSignalBroadcastHatch
│   └── ManaHatches/            # 3: BloodManaHatch, CreativeManaHatch, SparkManaHatch
├── ritual/                     # 2: MachineRitualSoulNetwork, MachineRitualStoneHost
├── ritualtypes/                # 6: RitualBeeSummon, RitualBossSummon, RitualCharger, RitualDragonCloud, RitualLifeExtractor, RitualShroudSight
└── world/                      # 28: Alfheim, AlfheimCaveCarver, BattlefieldRuinsFeature, BurialDebrisFeature, BurialSite, BurialWilds, BurningBurialPitFeature, DamagedDeviceFeature, DamagedWatchtowerFeature, DesertBasin, DesertFeature, FoodFactory, ForgottenCity, ForgottenLand, ForgottenPalace, ForgottenShelter, ForgottenTracesFeature, GlimmeringForestFeature, GreatRiftFeature, LakeBasin, LakeFeature, LivingrockLayer, MountainFeature, RainbowMeadowFeature, RiftBorder, WorldTreeCollapse, WorldTreeFeature, WorldTreeShape
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Common 代理 | `common/CommonProxy.java`（机器/配方类型/条件泛型监听、维度标记、`Alfheim` 特征/雕刻器/密度函数与 `ManaHiveBlock.POIS` 注册、材质注册表与材质/材质旗标、物品/方块/BE/实体、创造栏、动力设备、粒子、音效、`RainbowFish` 生成放置、`onCommonSetup` 的 `DisplacementMiner` 区块校验 / 花盆植物 / `CMNetworking.init()`、`onFMLoadComplete` 的 Blood Magic 祭坛组件、datagen 音效与 Ponder lang） |
| 多方块基类 | `common/multiblock/ManaMultiBlockMachine.java`（`hatch`/`hatchPos`、`ManaLevel`、`isZenithOpen`、`Zenith_Enhanced`、`hasZenithEnvironment`、`instrumentEnvironment`）、`BaseManaMultiBlockMachine.java`（魔力消耗、升级件、`MachineMetric`、`ManaStatusGui` 标签页）、`CrossParallelManaMultiBlockMachine.java`、`MultiPatternMultiblockMachine.java` |
| 多方块实现 | `common/multiblock/`（34：`ManaReactor`, `HellForgeMachine`, `WishingWill`, `ElementRitualAltar`, `SacredInstrumentMachine`, `ZenithMatrixMachine`, `IndustrialAltarMachine`, `IndustrialSalvagingMachine`, `IndustrialGemInlayMachine`, `EternalGarden`, `EternalWosMachine`, `MysticSpire`, `ZenithSpire`, `ZenithMachine`, `QuasarEye`, `NicollDysonBeams`, `ArcaneHighEnergyCompressionReactorCore`, `TwistedFusionMachine`, `MeteorCaptureMachine`, `DemonWillMachine`, `ManaCondenserMachine`, `ManaFuelInfuserMachine`, `ManaForceTransformer`, `RitualMechanicalMachine` ...） |
| 尖塔 | `common/multiblock/MysticSpire.java`（`attachTrait(new MysticSpireManaTrait(this))`）+ `SpireMath.java`/`SpireBigMath.java`；`common/multiblock/ZenithSpire.java` 继承 `MysticSpire` |
| 单方块机器 | `common/machine/FlowerCakeMachine.java`（持有 `BTManaContainerTrait`，`FlowerCakeBlock` 委托；`common/blockentity/machine/FlowerCakeBlockEntity.java` 仅渲染外壳）、`common/machine/GemSublimatorMachine.java`（宝石升级/精致转化，配合 `api/machine/gem/GemSublimatorRules` 与 `PsionicAuraManager`）、`common/machine/SubspaceTunnelMachine.java` 与 `common/machine/QuantumEndpoint.java` |
| 采矿 / 量子桥 | `common/machine/miner/DisplacementMiner.java`（`AMPS=4`、`EUT=4*LuV`、`ORES_PER_SECOND=7`、区块校验注册、`IMachineLife` 的 `onMachineRemoved()` 停强加载并清空输出/奇点/过滤/电池仓）、`MinerDisplacement.java`、`MinerLink.java`（`IActionHost` + `QuantumEndpoint`） |
| 仓室与总线 | `common/parts/`：`ManaHatch`（`attachTrait(new BTManaContainerTrait(this, maxBTMana))`，BTMana 归属方；持久化物品/流体仓、`maxLP`/`maxMana`/`Mana`/`LP` 与转换速率）、`BloodManaHatch`/`CreativeManaHatch`/`SparkManaHatch`（`ManaHatches/`）、`CMPartsAbility`（`MANAHATCH`, `SIGNALHATCH`, `CentralControlBus`, `ExtendedCentralControlBus`）、`CentralControlBus`、`ExtendedCentralControlBus`（`attachPersistentTrait("extended_circuit_slot", new ExtendedControlBusCircuitTrait(this, 32))`）、`RedstoneSignalBroadcastHatch` |
| 物品 | `common/item/`（4 顶层类 + 8 子包 35 类）：`equipment/`（`ArcaneWandItem`, `SaberWandItem`, `ArcaneSkill`, `ArcaneEffects`, `CompressionOrbItem`, `DeepCompression`, `DeconstructionBeam`, `PsionicPull`, `ShroudTerminalItem`, `SkyDestroyerItem`, `TerraBroadswordItem`, `TaintedBloodWeepingEye`, `KoishiEyeItem`, `YurikoRingItem`）、`manamachineupgrade/`（9）、`rune/`（`IRuneItem`, `RuneElementType`, `SpireUpgradeRuneItem`）、`caduceus/`、`bosssummoner/`、`dungeon/`、`bloodmagicjade/`、`manafuelstick/` |
| 实体与 AI | `common/entity/`（15 + ai 8 + navigation 2 + projectile 6）：`ManaBee`, `Pixie`, `RainbowFish`, `GiantBee`, `RoyalServantBee`, `AbstractRampageBee`, `DeltaSpark`, `OmegaSpark`, `Collapse`, `Collapser`, `Cresson`, `NullBody`, `NullInterference`, `Kingdom`, `WorldTreeHeart`；弹射物 `BeeNukeProjectile`, `CressonMissile`, `MaliciousThermalilyProjectile`, `TerraWave`, `VoidBullet`, `WitherAconiteProjectile` |
| 方块与方块实体 | `common/blocks/`（21：含 `ManaHiveBlock`, `PixieHomeBlock`, `ElementRelayBlock`, `ElvenPlateBlock`, `FlowerBoxBlock`, `RuneStandBlock`, `SubspaceTunnelBlock`, `PsionicPowerTriggerBlock`, `RitualCrownBlock`, `ForgottenLanternBlock`, `GlimmerGrassBlock`, `GlowingWorldLeavesBlock`, `IridescentClusterBlock`, `ElvenBerriesBlock`, `DoubleWaterPlantBlock`, `DreamSaplingBlock`, `WitherAconiteTrapBlock` 等）、`common/blockentity/`（7 顶层 + `flower/` 7 + `machine/` 1） |
| 能力 | `common/capability/DamageClampCapability.java`（玩家护甲前伤害，供 `event/DamageClampHandler` 使用） |
| GUI | `common/gui/`（9）：`ManaStatusGui`, `ShroudUi`, `ShroudSurveyWidget`, `ArcaneWandUi`, `BaseManaMachineGui`, `ExtendedCentralControlBusCircuitUi`, `SelectableCircuitSlotWidget`, `ArcButtonWidget`, `AnimationTextureY` |
| 灵能光环 | `common/aura/`（`PsionicAuraManager extends SavedData` 每服务端维度一份、`ChunkAuraData` 16×16 列强度/类型、`AuraType`（枚举项 `INSTRUMENT_OF_DESIRE`）、`AuraTier`（`ZERO`/`I`/`II`/`III`/`OMEGA`））；事件入口在 `event/PsionicAuraEvents`，`GemSublimatorMachine` 经 `trackSublimator` 接入 |
| 亚尔夫海姆与世界生成 | `common/world/Alfheim.java`（`FEATURES`/`CARVERS`/`DENSITIES` 与维度/群系 `ResourceKey`）、`LivingrockLayer`（世界生成层与 `dragonstone_vein`/`glimmering_lake_gold_vein` 矿脉）、`WorldTreeFeature`/`WorldTreeCollapse`/`WorldTreeShape`、各 `*Feature` 与 `*Basin`/`BurialWilds`/`ForgottenLand`/`RiftBorder` 密度函数；维度/群系 JSON 在 `src/main/resources/data/ctnhmana/` |
| 花格箱元素 | `common/flowerbox/FlowerElements.java`（花→元素默认映射、`CMTags.ELEMENT_*` 标签、名称与颜色；供花格箱、物品 tooltip 与 EMI 共用） |
| Create 动力设备 | `common/kinetics/`（`VoidArmBlock`/`VoidArmBlockEntity`、`ArcaneCogwheelBlock`/`ArcaneCogwheelBlockEntity`、`SeerHandBlock`/`SeerHandBlockEntity`）配合 `registry/CMKinetics` 与 `mixin/create/*` |
| 仪式 | `common/ritual/`（`MachineRitualStoneHost` 把 `RitualMechanicalMachine` 伪装成 Blood Magic `IMasterRitualStone` 并绑定 `MachineRitualSoulNetwork`）、`common/ritualtypes/`（6） |
| 虚境入侵 | `common/event/zenith/`（`ZenithInvadeManager extends SavedData` 服务端持久化与推进、`ZenithInvadeEvent`, `ZenithInvadeEffects`, `ZenithInvaders`, `ZenithInvadeMessages`, `ZenithGlitchText`）；`common/event/DestructionSeason.java`（每维 `SavedData` 毁灭季状态，经 `DreamSeasonPacket` 同步、`registerCommands` 提供开关） |
| 数字苦难之井 | `common/DigitalWosMachine.java`（`SimpleTieredMachine`，读取 Hostile Networks 数据模型数量求倍率并推进模型数据，`recipeModifier` 放大输出） |
| 配方 builder | `data/recipe/builder/{botania, bloodmagic, apotheosis}/`（见 data 域文档） |

## CONVENTIONS
- 魔力存储归 trait：`ManaHatch` 与 `FlowerCakeMachine` 各自持有 `BTManaContainerTrait`（`implements ManaReceiver`），`MysticSpire` 持有 `MysticSpireManaTrait`（BigInteger 真实魔力）。`FlowerCakeMachine` 用 `attachPersistentTrait("mana", new BTManaContainerTrait(this, 1_000_000))`，运行时在 900000 与 0 上限间切换；`FlowerCakeBlockEntity` 只是 `MetaMachineBlockEntity + GeoBlockEntity` 渲染外壳。
- `ManaMultiBlockMachine` 自身不持有 `BTManaContainerTrait`；魔力经 `common/parts` 的仓室存取，`InfusionCellCastingCondition` 从机器取 `hatch` 判定。`ManaMultiBlockMachine` 的 `hasZenithEnvironment()` 由 `Zenith_Enhanced` 或 `SacredInstrumentMachine` 设置的 `instrumentEnvironment` 决定。
- Blood Magic / Botania 配方 JSON 生成统一包在 `data/recipe/builder/` 的 builder 类里，`common/` 下没有 `recipe` 子包。
- 加载完成钩子：`CommonProxy.onFMLoadComplete()` 用 `BloodMagicAPI.INSTANCE.registerAltarComponent(CMBlocks.CASING_BLOODLOGIC.getDefaultState(), "CRYSTAL")`。
- GT/GMT 配方是运行时动态包数据（`CTNHManaGTAddon.addRecipes()`），`runData` 对其不产出 JSON。物品/方块/流体引用必须用 `CMItems.X`/`CMBlocks.X` 等静态对象，不得字符串查找。
- 多方块定义（图案、中文名、tooltip、配方类型接线）写在 `registry/multiblock/*`，`common/multiblock/` 只放实现。
- `BaseManaMultiBlockMachine.attachSideTabs` 在配方类型数 >0 时挂 `ManaStatusGui`，>1 时再挂 `MachineModeFancyConfigurator`；`ZenithMatrixMachine.attachSideTabs` 在 `isZenithOpen` 为真时另挂两个 `ShroudUi`（`levels=false` 探索页、`levels=true` 等级页），`createUI` 使用 `ShroudUi.MatrixWindow`。
- **尖塔模式按钮序号**：`MysticSpire.createUIWidget()` 末尾 `group.addWidgets(focus_button, global_button, connect_button, spark_button, action_button)` 的实参顺序就是思索 `outlineButton` 的按钮序号（聚焦 0 / 凝聚扩散 1 / 中转 2 / 火花扩散 3 / 动画 4），与 `MODE` 号（聚焦 0 / 火花扩散 1 / 凝聚扩散 2 / 中转 3）不一一对应；调整 `addWidgets` 实参顺序前须同步 `client/ponder/mana/MysticSpire.Scene3` 的映射。
- **跨并行批次预算**：`CrossParallelManaMultiBlockMachine implements ICrossParallelRecipeLogicMachine`，`createRecipeLogic()` 返回 `CrossParallelRecipeLogic`。GT 视野（`upgrade.type == "GT"`）总并行预算为 `GTUpgradeItemT2` 时 1024、否则 512，已并入并行从 `CrossParallelRecipeLogic.mergedRecipe.parallels` 实时读取，预算耗尽返回 `RecipeModifier.DEFAULT_FAILURE`；非 GT 视野先扣除已并入并行与已占用 `RecipeHelper.getRealEUt`，再取剩余并行与输入容量额度。批次定型时由 `modifyRecipeAfterMerge` 统一应用增益并最后超频。
- 升级件并行增益：`BTUpgradeItemT1.calculateNormalUpgrade` 提供 `min(8, BTMana/50000) + min(8, maxBTMana/200000)` 并行与 `min(0.1, BTMana/100000*0.02)` 速度；`calculateBatchUpgrade` 按 `min(0.16, batchParallel*0.01)` 加速。
- 魔改兼容面横跨 mixin、配方 builder、集成与客户端包四处，改动一处需四处同查；新增多方块/机器注册与图案放 `registry/`，行为实现放 `common/`。
- 灵能光环只经 `PsionicAuraManager` 在服务端读写；`PsionicAuraEvents` 只转发区块/实体/伤害事件与刷新缓存，不主动加载区块。`DestructionSeason` 每维一份，写入后经 `DreamSeasonPacket` 同步客户端并更新 `DreamTreeModel` 的季节状态；`DreamTreeModel` 据此切换梦境树季节模型，`AlfheimSky.getBrightnessDependentFogColor` 在 `DreamTreeModel.inSeason()` 时改变雾色。
- 亚尔夫海姆的维度与群系由 `src/main/resources/data/ctnhmana` 数据包定义；Java 侧在 `common/world` 注册 `Feature`/`Carver`/`DensityFunction` 与 `LivingrockLayer` 矿脉，`Alfheim.FEATURES`/`CARVERS`/`DENSITIES` 于 `CommonProxy.init()` 挂到 mod 总线。
- Create 动力设备统一在 `registry/CMKinetics` 注册方块与 BE：`VoidArmBlock`/`ArcaneCogwheelBlock`/`SeerHandBlock`，行为与 BE 在 `common/kinetics/`，渲染器在 `client/render/`，补丁在 `mixin/create/`。

## ANTI-PATTERNS
- 在 BlockEntity 上重新引入魔力字段，或复制 trait 已持有的状态。
- 让 `ManaMultiBlockMachine` 自己持有魔力容器，绕过 `common/parts` 的仓室。
- 改动魔法集成面时只改 `common/`，不同步配方 builder、mixin、集成与客户端包。
- 把多方块图案/名称定义塞进 `common/multiblock/`（应在 `registry/multiblock/`）。
- 在 `common/` 内直接用字符串 ID 反查注册对象，而非 `CMItems.*` / `CMBlocks.*`。
- 在 `PsionicAuraManager` / 方块实体之外复制光环强度或绕开 `event/PsionicAuraEvents` 的缓存转发。
- 把亚尔夫海姆维度/群系写成硬编码 Java 生成逻辑，而不使用 `src/main/resources/data/ctnhmana` 数据包。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/common` 及其子包。

## READ WHEN
- 实现或修改多方块、机器、仓室、总线、仪式。
- 改动魔法物品、实体、AI、方块或方块实体。
- 改动机器 GUI 或魔力状态显示。
- 接入虚境入侵、毁灭季、灵能光环服务端流程。
- 改动亚尔夫海姆世界生成、矿脉或 Create 动力设备。

## SOURCE OF TRUTH
- `common/` 各类与 `common/CommonProxy.java` 的注册编排。
- trait 定义：`api/machine/trait/BTManaContainerTrait.java`、`api/machine/trait/MysticSpireManaTrait.java`。
- 机器/trait/capability/Jade 的跨模块契约：`references/_architecture/AGENTS.md`。

## WORKFLOW
1. 先确认改动属于 `common/` 还是 `registry/`（定义在 registry，实现在 common）。
2. 涉及 trait 时同步检查 `attachTrait` / `attachPersistentTrait` 调用点与 Jade 显示路径。
3. 世界生成/数据包改动核对 `src/main/resources/data/ctnhmana` 与 `common/world`；光环改动核对 `event/PsionicAuraEvents` 与 `PsionicAuraManager`。
4. 跑 `:modules:CTNH-Mana:build`；涉及注册数据时跑 `:modules:CTNH-Mana:runData`。
