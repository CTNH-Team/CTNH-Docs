# CTNH-MANA COMMON DOMAIN

## OVERVIEW
`common/` 是 CTNH-Mana 的实现核心（222 个 Java 文件，本模块最大域）：代理、灵能光环、多方块机器（34）、单方块与动力机器、物品/装备、实体与 AI、方块与方块实体、能力、GUI、仓室、仪式适配与仪式类型、亚尔夫海姆世界生成、虚境入侵服务端流程与季节状态。

## STRUCTURE
```text
common/
├── CommonProxy.java, DigitalWosMachine.java
├── aura/                     # 4: AuraTier, AuraType, ChunkAuraData, PsionicAuraManager
├── blockentity/              # 15: 根7 + flower/7 + machine/1
│   ├── 根7: ElementRelayBlockEntity, ElvenPlateBlockEntity, FlowerBoxBlockEntity, PixieHomeBlockEntity,
│   │        RuneStandBlockEntity, SubspaceTunnelBlockEntity, WitherAconiteTrapBlockEntity
│   ├── flower/               # 7: AnattaLotusBlockEntity, BlackVeinMarigoldBlockEntity, BloodAntiarisBlockEntity,
│   │                           DemonFlytrapBlockEntity, GenethistleBlockEntity, ParaRosiaBlockEntity, TulpenmanieBlockEntity
│   └── machine/              # 1: FlowerCakeBlockEntity
├── blocks/                   # 21: CoilType, DoubleWaterPlantBlock, DreamSaplingBlock, ElementRelayBlock, ElvenBerriesBlock,
│                             #     ElvenPlateBlock, FlowerBoxBlock, ForgottenLanternBlock, FrameBlock, GlimmerGrassBlock,
│                             #     GlowingWorldLeavesBlock, IridescentClusterBlock, ManaHiveBlock, ManaIndicatorLight,
│                             #     PixieHomeBlock, PsionicPowerTriggerBlock, RitualCrownBlock, RuneBlock, RuneStandBlock,
│                             #     SubspaceTunnelBlock, WitherAconiteTrapBlock
├── capability/               # 1: DamageClampCapability
├── entity/                   # 31: 根15 + ai/8 + navigation/2 + projectile/6
│   ├── 根15: AbstractRampageBee, Collapse, Collapser, Cresson, DeltaSpark, GiantBee, Kingdom, ManaBee,
│   │         NullBody, NullInterference, OmegaSpark, Pixie, RainbowFish, RoyalServantBee, WorldTreeHeart
│   ├── ai/                   # 8: GiantBeeChaseGoal, GiantBeeFlowerAttractionGoal, GiantBeePhase3Goal,
│   │                           GiantBeePollenGoal, GiantBeeSkyPatrolGoal, GiantBeeWanderGoal,
│   │                           RoyalServantChargeGoal, RoyalServantDashGoal
│   ├── navigation/           # 2: RampageFlyingPathNavigation, RampageNodeEvaluator
│   └── projectile/           # 6: BeeNukeProjectile, CressonMissile, MaliciousThermalilyProjectile, TerraWave, VoidBullet, WitherAconiteProjectile
├── event/                    # 7: DestructionSeason + zenith/6
│   ├── zenith/               # 6: ZenithGlitchText, ZenithInvadeEffects, ZenithInvadeEvent, ZenithInvadeManager,
│   │                           ZenithInvadeMessages, ZenithInvaders
├── flowerbox/                # 1: FlowerElements
├── gui/                      # 9: AnimationTextureY, ArcButtonWidget, ArcaneWandUi, BaseManaMachineGui,
│                             #    ExtendedCentralControlBusCircuitUi, ManaStatusGui, SelectableCircuitSlotWidget,
│                             #    ShroudSurveyWidget, ShroudUi
├── item/                     # 39
│   ├── 根4: FlowerCakeItem, SpiritRealmFragmentItem, TooltipsBlockItem, ZenithDebugToolItem
│   ├── bloodmagicjade/       # 1: JadeItem
│   ├── bosssummoner/         # 4: BossSummonerBehavior, IThrowableItem, ThrowItem, ThrowableSummoner
│   ├── caduceus/             # 2: CaduceusItem, MultiToolDefinition
│   ├── dungeon/              # 1: PerfectMineKeyItem
│   ├── equipment/            # 14: ArcaneEffects, ArcaneSkill, ArcaneWandItem, CompressionOrbItem, DeconstructionBeam,
│   │                          #     DeepCompression, KoishiEyeItem, PsionicPull, SaberWandItem, ShroudTerminalItem,
│   │                          #     SkyDestroyerItem, TaintedBloodWeepingEye, TerraBroadswordItem, YurikoRingItem
│   ├── manafuelstick/        # 1: IManaFuelStick
│   ├── manamachineupgrade/   # 9: BeeVisionUpgradeItem, BMUpgradeItemT1/T2, BTUpgradeItemT1/T2/T3,
│   │                          #    GTUpgradeItemT1/T2, ManaMachineUpgradeItem
│   └── rune/                 # 3: IRuneItem, RuneElementType, SpireUpgradeRuneItem
├── kinetics/                 # 6: ArcaneCogwheelBlock/ArcaneCogwheelBlockEntity, SeerHandBlock/SeerHandBlockEntity,
│                             #    VoidArmBlock/VoidArmBlockEntity
├── machine/                  # 8: 根5 + miner/3
│   ├── 根5: FlowerCakeBlock, FlowerCakeMachine, GemSublimatorMachine, QuantumEndpoint, SubspaceTunnelMachine
│   └── miner/                # 3: DisplacementMiner, MinerDisplacement, MinerLink
├── multiblock/               # 34: ArcaneHighEnergyCompressionReactorCore, BaseManaMultiBlockMachine,
│                             #     CrossParallelManaMultiBlockMachine, DemonWillMachine, ElementRitualAltar,
│                             #     EternalGarden, EternalWosMachine, HellForgeMachine, ICentralStorageMachine, IChannelMachine,
│                             #     IndustrialAltarMachine, IndustrialGemInlayMachine, IndustrialSalvagingMachine, MachineUtils,
│                             #     ManaCondenserMachine, ManaForceTransformer, ManaFuelInfuserMachine, ManaMultiBlockMachine,
│                             #     ManaReactor, MeteorCaptureMachine, MultiPatternMultiblockMachine, MysticSpire,
│                             #     NicollDysonBeams, QuasarEye, RitualMatch, RitualMechanicalMachine, SacredInstrumentMachine,
│                             #     SpireBigMath, SpireMath, TwistedFusionMachine, WishingWill, ZenithMachine,
│                             #     ZenithMatrixMachine, ZenithSpire
├── parts/                    # 8: 根5 + ManaHatches/3
│   ├── 根5: CMPartsAbility, CentralControlBus, ExtendedCentralControlBus, ManaHatch, RedstoneSignalBroadcastHatch
│   └── ManaHatches/          # 3: BloodManaHatch, CreativeManaHatch, SparkManaHatch
├── ritual/                   # 2: MachineRitualSoulNetwork, MachineRitualStoneHost
├── ritualtypes/              # 6: RitualBeeSummon, RitualBossSummon, RitualCharger, RitualDragonCloud, RitualLifeExtractor, RitualShroudSight
└── world/                    # 28: Alfheim, AlfheimCaveCarver, BattlefieldRuinsFeature, BurialDebrisFeature, BurialSite,
                              #     BurialWilds, BurningBurialPitFeature, DamagedDeviceFeature, DamagedWatchtowerFeature,
                              #     DesertBasin, DesertFeature, FoodFactory, ForgottenCity, ForgottenLand, ForgottenPalace,
                              #     ForgottenShelter, ForgottenTracesFeature, GlimmeringForestFeature, GreatRiftFeature,
                              #     LakeBasin, LakeFeature, LivingrockLayer, MountainFeature, RainbowMeadowFeature,
                              #     RiftBorder, WorldTreeCollapse, WorldTreeFeature, WorldTreeShape
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Common 代理 | `common/CommonProxy.java`（机器/配方类型/条件/维度标记泛型监听、Alfheim 与 `ManaHiveBlock` 注册、材质、物品/方块/BE/实体、创造栏、`CMKinetics`、粒子、音效、网络、datagen、配置；`onCommonSetup` 注册偏移挖掘者区块校验、花盆植物与 `CMNetworking.init()`；`onFMLoadComplete` 注册 Blood Magic 祭坛组件） |
| 灵能光环 | `common/aura/{AuraTier, AuraType, ChunkAuraData, PsionicAuraManager}`；`event/PsionicAuraEvents`；`CMConfig.PsionicAura` |
| 亚尔夫海姆与世界生成 | `common/world/*`（`Alfheim`, `AlfheimCaveCarver`, `LivingrockLayer`, `WorldTreeCollapse`, `ForgottenLand`, `ForgottenCity`, `DesertBasin`, `BurialSite`, `BurialWilds` 等 28 个）；`common/blockentity/*` 与 `common/blocks/*` 的世界方块；`registry/CMBlocks` |
| 多方块基类 | `common/multiblock/ManaMultiBlockMachine.java`（`hatch`/`hatchPos`、`ManaLevel`、`isZenithOpen`、`Zenith_Enhanced`、`hasZenithEnvironment`）、`BaseManaMultiBlockMachine.java`（魔力消耗、升级件、`ManaStatusGui`/`ShroudUi` 标签页、`refreshAuraSpeed()`）、`CrossParallelManaMultiBlockMachine.java`、`MultiPatternMultiblockMachine.java` |
| 多方块实现 | `common/multiblock/`（34） |
| 尖塔 | `common/multiblock/MysticSpire.java`（持有 `MysticSpireManaTrait`）、`ZenithSpire.java`、`SpireMath.java`、`SpireBigMath.java`；`client/ponder/mana/MysticSpire.java` |
| 圣械与元素仪式 | `common/multiblock/{SacredInstrumentMachine, ElementRitualAltar, RitualMatch, RitualMechanicalMachine}`；`data/recipe/ElementRitualRecipes` |
| 单方块机器与花 | `common/machine/{FlowerCakeMachine, FlowerCakeBlock, GemSublimatorMachine}`；`common/blockentity/machine/FlowerCakeBlockEntity`；`common/blockentity/flower/*` |
| 偏移挖掘者 / 亚空间隧道 | `common/machine/miner/{DisplacementMiner, MinerDisplacement, MinerLink}`；`common/machine/{QuantumEndpoint, SubspaceTunnelMachine}`；`common/blockentity/SubspaceTunnelBlockEntity`；`common/blocks/SubspaceTunnelBlock` |
| Create 动力设备 | `common/kinetics/*`（`ArcaneCogwheelBlock/BlockEntity`, `SeerHandBlock/BlockEntity`, `VoidArmBlock/BlockEntity`）；`registry/CMKinetics`；`mixin/create/*` |
| 仓室与总线 | `common/parts/`：`ManaHatch`（`attachTrait(new BTManaContainerTrait(this, maxBTMana))`，BTMana 归属方）、`CMPartsAbility`（`MANAHATCH`, `SIGNALHATCH`, `CentralControlBus`, `ExtendedCentralControlBus`）、`CentralControlBus`、`ExtendedCentralControlBus`（`attachPersistentTrait("extended_circuit_slot", ...)`）、`RedstoneSignalBroadcastHatch`、`ManaHatches/` 三种变体 |
| 物品 | `common/item/`（根4 + 8 个子包；`equipment/` 含 `ArcaneWandItem`, `ArcaneSkill`, `ShroudTerminalItem`, `CompressionOrbItem`, `SaberWandItem`, `SkyDestroyerItem`, `TerraBroadswordItem` 等） |
| 实体与 AI | `common/entity/`（根15 + `ai/8` + `navigation/2` + `projectile/6`）；`NullBody`, `NullInterference`, `Collapse`, `Collapser`, `ManaBee`, `Cresson`, `Kingdom`, `WorldTreeHeart` 等 |
| 方块与方块实体 | `common/blocks/`（21）、`common/blockentity/`（15）、`common/blockentity/flower/`（7） |
| 能力 | `common/capability/DamageClampCapability.java`（玩家护甲前原始伤害，供 `event/DamageClampHandler` 与 `event/ForgeEventHandler` 使用） |
| GUI | `common/gui/`（9：`ArcaneWandUi`, `ManaStatusGui`, `ShroudUi`, `ShroudSurveyWidget`, `BaseManaMachineGui`, `ExtendedCentralControlBusCircuitUi`, `SelectableCircuitSlotWidget`, `ArcButtonWidget`, `AnimationTextureY`） |
| 仪式 | `common/ritual/MachineRitualStoneHost` 把 `RitualMechanicalMachine` 伪装为 Blood Magic `IMasterRitualStone`；`MachineRitualSoulNetwork`；`common/ritualtypes/`（6） |
| 虚境入侵与季节 | `common/event/zenith/`（6）；`common/event/DestructionSeason`；`data/ManaData`；`registry/CMDamageTypes` |
| 配方 builder | `data/recipe/builder/{botania, bloodmagic, apotheosis}/`（见 data 域文档） |

## CONVENTIONS
- 魔力存储归 trait：`ManaHatch` 与 `FlowerCakeMachine` 各自持有 `BTManaContainerTrait`（`implements ManaReceiver`），`MysticSpire` 持有 `MysticSpireManaTrait`（BigInteger 真实魔力）。`FlowerCakeMachine` 用 `attachPersistentTrait("mana", new BTManaContainerTrait(this, 1_000_000))`。`FlowerCakeBlockEntity` 只是 `MetaMachineBlockEntity + GeoBlockEntity` 渲染外壳。
- `ManaMultiBlockMachine` 自身不持有 `BTManaContainerTrait`；魔力经 `common/parts` 的仓室存取，`InfusionCellCastingCondition` 从机器取 `hatch` 判定。`BaseManaMultiBlockMachine` 用 `machineStorage` 单槽升级件（过滤 `ManaMachineUpgradeItem`）与 `hatch` 计算消耗/并行，`onStructureFormed()` 找不到 `ManaHatch` 则结构无效。
- Blood Magic / Botania 配方 JSON 生成统一包在 `data/recipe/builder/` 的 builder 类里，`common/` 下没有 `recipe` 子包。
- 加载完成钩子：`CommonProxy.onFMLoadComplete()` 用 `BloodMagicAPI.INSTANCE.registerAltarComponent(CMBlocks.CASING_BLOODLOGIC.getDefaultState(), "CRYSTAL")`。
- GT/GMT 配方是运行时动态包数据（`CTNHManaGTAddon.addRecipes()`），`runData` 对其不产出 JSON。物品/方块/流体引用必须用 `CMItems.X`/`CMBlocks.X` 等静态对象，不得字符串查找。
- 多方块定义（图案、中文名、tooltip、配方类型接线）写在 `registry/multiblock/*`，`common/multiblock/` 只放实现。
- **灵能光环数据**：`PsionicAuraManager` 是每个服务端维度的 `SavedData`（名 `ctnhmana_psionic_aura`）；`ChunkAuraData` 按 16×16 列保存强度与类型，`AuraTier` 给 ZERO/I/II/III/OMEGA 上限，`AuraType` 当前只有 `INSTRUMENT_OF_DESIRE`；光环读写只在服务端主线程，区块加载/卸载回调不读取方块、不请求相邻区块；`PsionicAuraEvents` 驱动 tick 衰减与刷新增益，`BaseManaMultiBlockMachine.refreshAuraSpeed()` 读其计算出的倍率并标脏配方。
- **世界生成与季节**：`Alfheim` 注册 `FEATURES` / `CARVERS` / `DENSITIES` 并定义维度与群系 key，`LivingrockLayer` 只处理亚尔夫海姆的活石矿层与矿脉；`WorldTreeCollapse` 与 `DestructionSeason` 都是 `SavedData`；`WorldTreeHeart` 经 `WorldTreeCollapse.shatter(...)` 触发碎裂，`DestructionSeason.set(...)` 同步 `DreamSeasonPacket` 并向管理员开放 `ctnhmana_destruction_season` 命令。
- **尖塔模式按钮序号**：`MysticSpire.createUIWidget()` 末尾 `group.addWidgets(focus_button, global_button, connect_button, spark_button, action_button)` 的实参顺序就是思索 `outlineButton` 的按钮序号（聚焦 0 / 凝聚扩散 1 / 中转 2 / 火花扩散 3 / 动画 4），与 `MODE` 号（聚焦 0 / 火花扩散 1 / 凝聚扩散 2 / 中转 3）不一一对应；调整 `addWidgets` 实参顺序前须同步 `client/ponder/mana/MysticSpire.Scene3` 的映射。
- **跨并行批次预算**：`CrossParallelManaMultiBlockMachine implements ICrossParallelRecipeLogicMachine`，`createRecipeLogic()` 返回 `CrossParallelRecipeLogic`。GT 视野（`upgrade.type == "GT"`）总并行预算为 `GTUpgradeItemT2` 时 1024、否则 512，已并入并行从 `CrossParallelRecipeLogic.mergedRecipe.parallels` 实时读取，预算耗尽返回 `RecipeModifier.DEFAULT_FAILURE`；非 GT 视野先扣除已并入并行与已占用 `RecipeHelper.getRealEUt`，再取剩余并行与输入容量额度。
- 升级件并行增益：`BTUpgradeItemT1.calculateNormalUpgrade` 为 `min(8, hatch.getBTMana() / 50000) + min(8, hatch.getmaxBTMana() / 200000)`（两项各上限 8）。

## ANTI-PATTERNS
- 在 BlockEntity 上重新引入魔力字段，或复制 trait 已持有的状态。
- 让 `ManaMultiBlockMachine` 自己持有魔力容器，绕过 `common/parts` 的仓室。
- 改动魔法集成面时只改 `common/`，不同步配方 builder、mixin、集成与客户端包。
- 把多方块图案/名称定义塞进 `common/multiblock/`（应在 `registry/multiblock/`）。
- 在 `common/` 内直接用字符串 ID 反查注册对象，而非 `CMItems.*` / `CMBlocks.*`。
- 在 `common/aura` 之外保存区块光环、在客户端计算/写入光环，或让区块加载事件读写未加载区块。
- 在 `ElementRitualAltar`、`RitualMatch` 或 EMI 配方里另存一份元素仪式定义，而非读 `ElementRitualRecipes.ALL`。
- 绕过 `WorldTreeCollapse` / `DestructionSeason` 直接改碎裂进度或季节标志。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/common` 及其子包。

## READ WHEN
- 实现或修改多方块、机器、仓室、总线、仪式或世界生成。
- 改动灵能光环、元素仪式、亚尔夫海姆世界生成或季节状态。
- 改动魔法物品、装备、实体、AI、方块或方块实体。
- 改动机器 GUI 或魔力/光环状态显示。
- 接入新的虚境入侵服务端流程或 Create 虚境动力设备。

## SOURCE OF TRUTH
- `common/` 各类与 `common/CommonProxy.java` 的注册编排。
- trait 定义：`api/machine/trait/BTManaContainerTrait.java`、`api/machine/trait/MysticSpireManaTrait.java`。
- 机器/trait/capability/Jade 的跨模块契约：`references/_architecture/AGENTS.md`。

## WORKFLOW
1. 先确认改动属于 `common/` 还是 `registry/`（定义在 registry，实现在 common）。
2. 涉及 trait 时同步检查 `attachTrait` / `attachPersistentTrait` 调用点与 Jade 显示路径。
3. 光环/世界改动同步检查 `event/PsionicAuraEvents`、`common/world/Alfheim`、`data/ManaData` 与 `client/` 客户端表现。
4. 跑 `:modules:CTNH-Mana:build`；涉及注册数据时跑 `:modules:CTNH-Mana:runData`。
