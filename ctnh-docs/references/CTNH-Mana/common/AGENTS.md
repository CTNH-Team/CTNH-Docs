# CTNH-MANA COMMON DOMAIN

## OVERVIEW
`common/` 是 CTNH-Mana 的实现核心（248 个 Java 文件，本模块最大域）：代理、灵能光环、多方块机器（42）、符文锻刻与元素能量、器具共鸣与丰饶献祭、超链接网络、许愿池、恶魔意志发电、工业产魔花、单方块与动力机器、物品/装备、实体与 AI、方块与方块实体、能力、GUI、仓室、仪式适配与仪式类型、亚尔夫海姆世界生成（含流体矿脉）、觉恋野餐结构、虚境入侵服务端流程与季节状态。

## STRUCTURE
```text
common/
├── CommonProxy.java, DigitalWosMachine.java
├── aura/                     # 4: AuraTier, AuraType, ChunkAuraData, PsionicAuraManager
├── blockentity/              # 20: 根9 + flower/10 + machine/1
│   ├── 根9: ElementReceiver, ElementRelayBlockEntity, ElvenPlateBlockEntity, FlowerBoxBlockEntity,
│   │        InstrumentCrystalBlockEntity, PixieHomeBlockEntity, RuneStandBlockEntity, SubspaceTunnelBlockEntity,
│   │        WitherAconiteTrapBlockEntity
│   ├── flower/               # 10: AnattaLotusBlockEntity, BlackVeinMarigoldBlockEntity, BloodAntiarisBlockEntity,
│   │                           ClockworkDandelionBlockEntity, ConcertoRoseBlockEntity, CrystalEpiphyllumBlockEntity,
│   │                           DemonFlytrapBlockEntity, GenethistleBlockEntity, ParaRosiaBlockEntity,
│   │                           TulpenmanieBlockEntity
│   └── machine/              # 1: FlowerCakeBlockEntity
├── blocks/                   # 22: CoilType, DoubleWaterPlantBlock, DreamSaplingBlock, ElementRelayBlock, ElvenBerriesBlock,
│                             #     ElvenPlateBlock, FlowerBoxBlock, ForgottenLanternBlock, FrameBlock, GlimmerGrassBlock,
│                             #     GlowingWorldLeavesBlock, InstrumentCrystalBlock, IridescentClusterBlock, ManaHiveBlock,
│                             #     ManaIndicatorLight, PixieHomeBlock, PsionicPowerTriggerBlock, RitualCrownBlock, RuneBlock,
│                             #     RuneStandBlock, SubspaceTunnelBlock, WitherAconiteTrapBlock
├── capability/               # 1: DamageClampCapability
├── entity/                   # 31: 根15 + ai/8 + navigation/2 + projectile/6
│   ├── 根15: AbstractRampageBee, Collapse, Collapser, Cresson, DeltaSpark, GiantBee, Kingdom, ManaBee,
│   │         NullBody, NullInterference, OmegaSpark, Pixie, RainbowFish, RoyalServantBee, WorldTreeHeart
│   ├── ai/                   # 8: GiantBeeChaseGoal, GiantBeeFlowerAttractionGoal, GiantBeePhase3Goal,
│   │                           GiantBeePollenGoal, GiantBeeSkyPatrolGoal, GiantBeeWanderGoal,
│   │                           RoyalServantChargeGoal, RoyalServantDashGoal
│   ├── navigation/           # 2: RampageFlyingPathNavigation, RampageNodeEvaluator
│   └── projectile/           # 6: BeeNukeProjectile, CressonMissile, MaliciousThermalilyProjectile, TerraWave, VoidBullet, WitherAconiteProjectile
├── event/                    # 8: BeeAdvancements, DestructionSeason + zenith/6
│   ├── zenith/               # 6: ZenithGlitchText, ZenithInvadeEffects, ZenithInvadeEvent, ZenithInvadeManager,
│   │                           ZenithInvadeMessages, ZenithInvaders
├── flowerbox/                # 1: FlowerElements
├── gui/                      # 11: AnimationTextureY, ArcButtonWidget, ArcaneWandUi, BaseManaMachineGui,
│                             #     ExtendedCentralControlBusCircuitUi, EyeSurveyFactory, ManaStatusGui,
│                             #     SelectableCircuitSlotWidget, ShroudSurveyWidget, ShroudUi, WishPanel
├── item/                     # 42
│   ├── 根4: FlowerCakeItem, SpiritRealmFragmentItem, TooltipsBlockItem, ZenithDebugToolItem
│   ├── bloodmagicjade/       # 1: JadeItem
│   ├── bosssummoner/         # 4: BossSummonerBehavior, IThrowableItem, ThrowItem, ThrowableSummoner
│   ├── caduceus/             # 2: CaduceusItem, MultiToolDefinition
│   ├── dungeon/              # 1: PerfectMineKeyItem
│   ├── equipment/            # 17: ArcaneEffects, ArcaneSkill, ArcaneWandItem, CompressionOrbItem, DeconstructionBeam,
│   │                          #     DeepCompression, HyperlinkCardItem, KoishiEyeItem, MagicCoordinateRelocatorItem,
│   │                          #     PrescientEyeItem, PsionicPull, SaberWandItem, ShroudTerminalItem, SkyDestroyerItem,
│   │                          #     TaintedBloodWeepingEye, TerraBroadswordItem, YurikoRingItem
│   ├── manafuelstick/        # 1: IManaFuelStick
│   ├── manamachineupgrade/   # 9: BeeVisionUpgradeItem, BMUpgradeItemT1/T2, BTUpgradeItemT1/T2/T3,
│   │                          #    GTUpgradeItemT1/T2, ManaMachineUpgradeItem
│   └── rune/                 # 3: IRuneItem, RuneElementType, SpireUpgradeRuneItem
├── kinetics/                 # 6: ArcaneCogwheelBlock/ArcaneCogwheelBlockEntity, SeerHandBlock/SeerHandBlockEntity,
│                             #    VoidArmBlock/VoidArmBlockEntity
├── machine/                  # 8: 根5 + miner/3
│   ├── 根5: FlowerCakeBlock, FlowerCakeMachine, GemSublimatorMachine, HyperlinkConnection, SubspaceTunnelMachine
│   └── miner/                # 3: DisplacementMiner, MinerDisplacement, MinerLink
├── multiblock/               # 42: 根35 + loom/7
│   ├── 根35: ArcaneHighEnergyCompressionReactorCore, BaseManaMultiBlockMachine,
│   │          CrossParallelManaMultiBlockMachine, DemonWillMachine, ElementRitualAltar,
│   │          EternalGarden, EternalWosMachine, HellForgeMachine, ICentralStorageMachine, IChannelMachine,
│   │          IndustrialAltarMachine, IndustrialGemInlayMachine, IndustrialSalvagingMachine, MachineUtils,
│   │          ManaCondenserMachine, ManaForceTransformer, ManaFuelInfuserMachine, ManaMultiBlockMachine,
│   │          ManaReactor, MeteorCaptureMachine, MultiPatternMultiblockMachine, MysticSpire,
│   │          NicollDysonBeams, QuasarEye, RitualMatch, RitualMechanicalMachine, SacredInstrumentMachine,
│   │          SpireBigMath, SpireMath, TwistedFusionMachine, WishingWill, WishPool, ZenithMachine,
│   │          ZenithMatrixMachine, ZenithSpire
│   └── loom/                 # 7: ElementEnergyHatch, LoomItems, LoomPanel, Rune, RuneDraw, RunicLoomMachine, SpiritCatalystHatch
├── parts/                    # 10: 根7 + ManaHatches/3
│   ├── 根7: AbundanceHatch, AbundancePanel, CMPartsAbility, CentralControlBus, ExtendedCentralControlBus, ManaHatch,
│   │        RedstoneSignalBroadcastHatch
│   └── ManaHatches/          # 3: BloodManaHatch, CreativeManaHatch, SparkManaHatch
├── ritual/                   # 2: MachineRitualSoulNetwork, MachineRitualStoneHost
├── ritualtypes/              # 6: RitualBeeSummon, RitualBossSummon, RitualCharger, RitualDragonCloud, RitualLifeExtractor, RitualShroudSight
└── world/                    # 32: Alfheim, AlfheimCaveCarver, AlfheimFluidVeins, BattlefieldRuinsFeature, BurialDebrisFeature, BurialSite,
                              #     BurialWilds, BurningBurialPitFeature, DamagedDeviceFeature, DamagedWatchtowerFeature,
                              #     DesertBasin, DesertFeature, FoodFactory, ForgottenCity, ForgottenLand, ForgottenPalace,
                              #     ForgottenShelter, ForgottenTracesFeature, GlimmeringForestFeature, GreatRiftFeature,
                              #     LakeBasin, LakeFeature, LivingrockLayer, MountainFeature, Picnic, PicnicScene, PicnicStructure,
                              #     RainbowMeadowFeature, RiftBorder, WorldTreeCollapse, WorldTreeFeature, WorldTreeShape
```
## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Common 代理 | `common/CommonProxy.java`（机器/配方类型/条件/维度标记泛型监听、Alfheim 与 `ManaHiveBlock` 注册、`PicnicStructure` 注册、材质、物品/方块/BE/实体、创造栏、`CMKinetics`、粒子、音效、网络、datagen、配置；`onCommonSetup` 注册 `HyperlinkCardItem` 的 AE2 绑定、偏移挖掘者区块校验、花盆植物与 `CMNetworking.init()`；`onFMLoadComplete` 注册 Blood Magic 祭坛组件） |
| 灵能光环 | `common/aura/{AuraTier, AuraType, ChunkAuraData, PsionicAuraManager}`；`event/PsionicAuraEvents`；`CMConfig.PsionicAura`；只读查询 `influenceAt` / `strengthAt` / `countAtLeastTierOne`、解锁 `isUnlocked` / `strengthCap` 与写入 `inject` / `injectSquare` |
| 亚尔夫海姆与世界生成 | `common/world/*`（`Alfheim`, `AlfheimCaveCarver`, `AlfheimFluidVeins`, `LivingrockLayer`, `WorldTreeCollapse`, `ForgottenLand`, `ForgottenCity`, `DesertBasin`, `BurialSite`, `BurialWilds`, `Picnic`, `PicnicScene`, `PicnicStructure` 等 32 个）；`common/blockentity/*` 与 `common/blocks/*` 的世界方块；`registry/CMBlocks` |
| 亚尔夫海姆流体矿脉 | `common/world/AlfheimFluidVeins`（注册 `glimmering_spring_deposit` / `cursed_spring_deposit` / `void_substrate_deposit`，前两者按 `DestructionSeason` 经 `seasonalEntry` 切换，前者落在 `GLIMMERING_LAKE` / `DESERT_OASIS` / `DEEP_OASIS`，空无基质落在 `FORGOTTEN_LAND`）；`registry/CMMaterials`（`GlimmeringSpring`, `CursedSpring`, `VoidSubstrate`）；`mixin/gtceu/{BedrockFluidVeinMixin, FluidDrillLogicMixin}` |
| 多方块基类 | `common/multiblock/ManaMultiBlockMachine.java`（`hatch`/`hatchPos`、`ManaLevel`、`isZenithOpen`、`Zenith_Enhanced`、`hasZenithEnvironment`）、`BaseManaMultiBlockMachine.java`（魔力消耗、升级件、`ManaStatusGui`/`ShroudUi` 标签页、`refreshAuraSpeed()`）、`CrossParallelManaMultiBlockMachine.java`、`MultiPatternMultiblockMachine.java` |
| 多方块实现 | `common/multiblock/`（42，含 `loom/7`） |
| 许愿池 | `common/multiblock/WishPool`（`RUNE_FEAST` / `ORE_MYSTERY` / `DEMON_FEAST` 三池、权重与循环保底、奖励组）、`common/multiblock/WishingWill`（选池 / 单抽与十连 / 抽数存档 / 奖励预生成 / `WishRefund` 退还）、`common/gui/WishPanel`、`data/recipe/WishingWillRecipes`、`registry/CMMultiblockMachines.WISHINGWILLER` |
| 恶魔意志发电 | `common/multiblock/DemonWillMachine`（两侧区块 `pos1`/`pos2`、72 个符文位、五种意志差值/迁移/多样性、发电机 `DEMON_WILL_GENERATOR_RECIPE`）、`data/recipe/DemonWillGeneratorRecipes`、`registry/multiblock/BloodMagic.DEMON_WILL_GENERATOR`、`client/ponder/mana/DemonWillScenes` |
| 工业产魔花与魔导晶体 | `common/blockentity/flower/CrystalEpiphyllumBlockEntity`（水/风，1,200,000 魔力缓存，消耗闪光/活性闪光魔导晶体 20 秒产出 480,000/640,000，碎裂注入附近 `ManaPool`）、`common/blockentity/flower/ClockworkDandelionBlockEntity`（地/风，7×7×7 齿轮倍速链，每秒 `20×(链长-1)` 并按同类花数量折半）、`common/flowerbox/FlowerElements`、`data/recipe/{MagicCrystalRecipes, BotaniaRecipes}`、`registry/CMItems`（`GLIMMERING_MANA_CRYSTAL`, `ACTIVE_GLIMMERING_MANA_CRYSTAL`） |
| 符文锻刻与元素能量 | `common/multiblock/loom/*`（`RunicLoomMachine` 继承 `RecipeElectricMultiblockMachine` 并以 `LoomLogic` 抽取符文；`ElementEnergyHatch` 与 `ElementReceiver` 收能；`SpiritCatalystHatch` 保存精魄/灵魄；`Rune` / `RuneDraw` / `LoomItems` / `LoomPanel`）；`common/blockentity/ElementRelayBlockEntity`（实现 `ElementReceiver`）；`registry/CMRecipeTypes.RUNE_WEAVING` |
| 器具共鸣与丰饶献祭 | `common/blocks/InstrumentCrystalBlock` + `common/blockentity/InstrumentCrystalBlockEntity`（按 `PsionicAuraManager.strengthAt` 驱动 `LIGHT` 状态）；`common/multiblock/SacredInstrumentMachine`（`PULSES` 扩散、`ICleanroomProvider`、`hasInstrumentDiffuser`）；`common/parts/{AbundanceHatch, AbundancePanel}`（献祭槽与法杖充能）；`data/{AbundanceProject, ManaData}` |
| 超链接网络与航点 | `common/item/equipment/HyperlinkCardItem`；`common/machine/HyperlinkConnection`；`common/machine/miner/MinerLink`；`common/machine/SubspaceTunnelMachine` 与 `DisplacementMiner`（实现 `HyperlinkDestinations.Destination`）；`data/HyperlinkDestinations` |
| 尖塔 | `common/multiblock/MysticSpire.java`（持有 `MysticSpireManaTrait`）、`ZenithSpire.java`、`SpireMath.java`、`SpireBigMath.java`；`client/ponder/mana/MysticSpire.java` |
| 圣械与元素仪式 | `common/multiblock/{SacredInstrumentMachine, ElementRitualAltar, RitualMatch, RitualMechanicalMachine}`；`common/blockentity/flower/ConcertoRoseBlockEntity`（自动启动范围内 `ElementRitualAltar`）；`data/recipe/ElementRitualRecipes` |
| 单方块机器与花 | `common/machine/{FlowerCakeMachine, FlowerCakeBlock, GemSublimatorMachine}`；`common/blockentity/machine/FlowerCakeBlockEntity`；`common/blockentity/flower/*`（含 `ConcertoRoseBlockEntity`, `CrystalEpiphyllumBlockEntity`, `ClockworkDandelionBlockEntity`） |
| 偏移挖掘者 / 亚空间隧道 | `common/machine/miner/{DisplacementMiner, MinerDisplacement, MinerLink}`；`common/machine/{HyperlinkConnection, SubspaceTunnelMachine}`；`common/blockentity/SubspaceTunnelBlockEntity`；`common/blocks/SubspaceTunnelBlock`；`common/item/equipment/HyperlinkCardItem`；`data/HyperlinkDestinations` |
| Create 动力设备 | `common/kinetics/*`（`ArcaneCogwheelBlock/BlockEntity`, `SeerHandBlock/BlockEntity`, `VoidArmBlock/BlockEntity`）；`registry/CMKinetics`；`mixin/create/*` |
| 仓室与总线 | `common/parts/`：`ManaHatch`（`attachTrait(new BTManaContainerTrait(this, maxBTMana))`，BTMana 归属方）、`CMPartsAbility`（`ELEMENT_ENERGY`, `ABUNDANCE`, `SPIRIT_CATALYST`, `MANAHATCH`, `SIGNALHATCH`, `CentralControlBus`, `ExtendedCentralControlBus`）、`CentralControlBus`、`ExtendedCentralControlBus`（`attachPersistentTrait("extended_circuit_slot", ...)`）、`RedstoneSignalBroadcastHatch`、`AbundanceHatch`（`attachPersistentTrait("abundance", ...)`）与 `AbundancePanel`、`ManaHatches/` 三种变体；`ElementEnergyHatch` / `SpiritCatalystHatch` 位于 `common/multiblock/loom/` |
| 物品 | `common/item/`（根4 + 8 个子包；`equipment/` 含 `ArcaneWandItem`, `ArcaneSkill`, `ShroudTerminalItem`, `CompressionOrbItem`, `SaberWandItem`, `SkyDestroyerItem`, `TerraBroadswordItem`, `HyperlinkCardItem`, `MagicCoordinateRelocatorItem`, `PrescientEyeItem` 等） |
| 实体与 AI | `common/entity/`（根15 + `ai/8` + `navigation/2` + `projectile/6`）；`NullBody`, `NullInterference`, `Collapse`, `Collapser`, `ManaBee`, `Cresson`, `Kingdom`, `WorldTreeHeart` 等 |
| 方块与方块实体 | `common/blocks/`（22）、`common/blockentity/`（20：根9 + `flower/10` + `machine/1`）；`InstrumentCrystalBlock` / `InstrumentCrystalBlockEntity` 按光环强度发光，`ElementReceiver` 由中继节点与元素能量中介仓共用，`ConcertoRoseBlockEntity` 触发元素仪式 |
| 能力 | `common/capability/DamageClampCapability.java`（玩家护甲前原始伤害，供 `event/DamageClampHandler` 与 `event/ForgeEventHandler` 使用） |
| GUI | `common/gui/`（11：`ArcaneWandUi`, `ManaStatusGui`, `ShroudUi`, `ShroudSurveyWidget`, `BaseManaMachineGui`, `ExtendedCentralControlBusCircuitUi`, `SelectableCircuitSlotWidget`, `ArcButtonWidget`, `AnimationTextureY`, `EyeSurveyFactory`, `WishPanel`） |
| 仪式 | `common/ritual/MachineRitualStoneHost` 把 `RitualMechanicalMachine` 伪装为 Blood Magic `IMasterRitualStone`；`MachineRitualSoulNetwork`；`common/ritualtypes/`（6） |
| 虚境入侵与季节 | `common/event/zenith/`（6）；`common/event/DestructionSeason`；`data/ManaData`；`registry/CMDamageTypes` |
| 蜜蜂进度 | `common/event/BeeAdvancements`（根进度 `ctnhmana:bee/root`，获得任意蜜蜂分支时点亮根节点；`Lang` 含 `rootTitle` / `picnicTitle` / `pastTitle` / `returnTitle` / `farewellTitle`） |
| 配方 builder | `data/recipe/builder/{botania, bloodmagic, apotheosis}/`（见 data 域文档） |

## CONVENTIONS
- 魔力存储归 trait：`ManaHatch` 与 `FlowerCakeMachine` 各自持有 `BTManaContainerTrait`（`implements ManaReceiver`），`MysticSpire` 持有 `MysticSpireManaTrait`（BigInteger 真实魔力）。`FlowerCakeMachine` 用 `attachPersistentTrait("mana", new BTManaContainerTrait(this, 1_000_000))`。`FlowerCakeBlockEntity` 只是 `MetaMachineBlockEntity + GeoBlockEntity` 渲染外壳。`AbundanceHatch` 以 `attachPersistentTrait("abundance", ...)` 保存献祭输入并独占一个法杖槽，`SpiritCatalystHatch` 以 `attachPersistentTrait("catalysts", ...)` 保存 25 格精魄/灵魄，二者都不把特殊输入混入普通配方匹配。
- `ManaMultiBlockMachine` 自身不持有 `BTManaContainerTrait`；魔力经 `common/parts` 的仓室存取，`InfusionCellCastingCondition` 从机器取 `hatch` 判定。`BaseManaMultiBlockMachine` 用 `machineStorage` 单槽升级件（过滤 `ManaMachineUpgradeItem`）与 `hatch` 计算消耗/并行，`onStructureFormed()` 找不到 `ManaHatch` 则结构无效。
- Blood Magic / Botania 配方 JSON 生成统一包在 `data/recipe/builder/` 的 builder 类里，`common/` 下没有 `recipe` 子包。
- 加载完成钩子：`CommonProxy.onFMLoadComplete()` 用 `BloodMagicAPI.INSTANCE.registerAltarComponent(CMBlocks.CASING_BLOODLOGIC.getDefaultState(), "CRYSTAL")`。
- GT/GMT 配方是运行时动态包数据（`CTNHManaGTAddon.addRecipes()`），`runData` 对其不产出 JSON。物品/方块/流体引用必须用 `CMItems.X`/`CMBlocks.X` 等静态对象，不得字符串查找。
- 多方块定义（图案、中文名、tooltip、配方类型接线）写在 `registry/multiblock/*`，`common/multiblock/` 只放实现。
- **灵能光环数据**：`PsionicAuraManager` 是每个服务端维度的 `SavedData`（名 `ctnhmana_psionic_aura`）；`ChunkAuraData` 按 16×16 列保存强度与类型，`AuraTier` 给 ZERO/I/II/III/OMEGA 上限，`AuraType` 当前只有 `INSTRUMENT_OF_DESIRE`；光环读写只在服务端主线程，区块加载/卸载回调不读取方块、不请求相邻区块；`PsionicAuraEvents` 驱动 tick 衰减与刷新增益，`BaseManaMultiBlockMachine.refreshAuraSpeed()` 读其计算出的倍率并标脏配方。`PsionicAuraManager` 的只读入口为 `influenceAt` / `strengthAt` / `countAtLeastTierOne`，解锁门槛由 `isUnlocked` / `strengthCap` 组合 `hasInstrumentDiffuser()`（II 级）与 `getShroudContactLevel() >= 3`（III 级），升阶统计走 `AscensionSurvey` / `ascensionSurvey()`；`AbundanceHatch`、`InstrumentCrystalBlock`、`SacredInstrumentMachine` 等消费方只读这些接口，写入统一走 `inject` / `injectSquare`。
- **世界生成与季节**：`Alfheim` 注册 `FEATURES` / `CARVERS` / `DENSITIES` 并定义维度与群系 key，`LivingrockLayer` 只处理亚尔夫海姆的活石矿层与矿脉；`WorldTreeCollapse` 与 `DestructionSeason` 都是 `SavedData`；`WorldTreeHeart` 经 `WorldTreeCollapse.shatter(...)` 触发碎裂，`DestructionSeason.set(...)` 同步 `DreamSeasonPacket` 并向管理员开放 `ctnhmana_destruction_season` 命令。`PicnicStructure` 以独立结构类型、结构件与放置类型注册，在主世界固定坐标分区生成觉恋野餐；`PicnicScene` 读取 `data/ctnhmana/picnic/scene.dat` 的压缩片段，`Picnic` 在结构范围内拦截敌对自然生成。
- **亚尔夫海姆流体矿脉**：`AlfheimFluidVeins` 只在 `Alfheim.LEVEL` 注册三处 `BedrockFluidDefinition`（`glimmering_spring_deposit` / `cursed_spring_deposit` / `void_substrate_deposit`，`yield 100~200`、`depletionAmount 1`、`depletionChance 100`、`depletedYield 20`）；闪光之泉以权重 100 指向 `Alfheim.GLIMMERING_LAKE` / `DESERT_OASIS` / `DEEP_OASIS`，空无基质以权重 100 指向 `Alfheim.FORGOTTEN_LAND`，咒光之泉权重 0、不参与随机抽取；`seasonalEntry` 按 `DestructionSeason.isActive(level)` 在两种泉水之间切换并保留产量与剩余次数；`BedrockFluidVeinMixin` 在 `BedrockFluidVeinSavedData` 初始化时移除 `veinId == null` 的缓存并在 `getFluidVeinWorldEntry` 写回季节条目；`FluidDrillLogicMixin` 在 `getFluidDrillRecipe` 开头按当前季节重取 `veinFluid`，同时指向 `FluidDrillLogic` 与 CTNH-Core `INFFluidDrillLogic`。
- **许愿池**：`WishPool` 是唯一卡池定义（`RUNE_FEAST` / `ORE_MYSTERY` / `DEMON_FEAST`，循环 120 / 80 / 120 抽，`weights` 与 `tenth` 分别决定普通抽与每 10 抽保底）；`WishPool.COST` 为 `CMItems.WISH_BEE`，仅 `DEMON_FEAST` 额外消耗 `BloodMagicItems.HELLFORGED_BLOCK`（`extraCost()`）；`WishingWill` 继承 `RecipeMultiblockMachine`，`WISHING_RECIPES` 单条查找配方无 EU 消耗，`recipeModifier` 按 `selected()` / `tenfold()` 放大输入（十连 ×10）并调用 `prepareRewards` 用持久化 `drawSeed` 与抽数 `draws` 一次性生成整批 `ItemStack` 与 `WishStars` 星色；`onRecipeFinish` 以模拟输出检查空间，不足时每 10 tick 重试 `setWaiting`，成功后累加各池 `draws`（按 `cycle` 取模）并清空星色；`loadCustomPersistedData` 把 `WishRefund` 存档或既有 `machineStorage` / `dummyOutputStorage` 槽物品放入一次性退款处理器，`findAndHandleRecipe` 经 `ctnhmana:wish_refund` 配方输出，`onMachineRemoved` 清空剩余物品；`WishPanel` 与 `WishEmiRecipe` 共用 `WishPool` 与 `WishPanel.banner`；`WishMeteors` 读取 `WishPool` 的星档与 `WishPool.DURATION`。
- **恶魔意志发电**：`DemonWillMachine` 继承 `RecipeElectricMultiblockMachine`，使用 `DEMON_WILL_GENERATOR_RECIPE`（配方 `duration 66`、`EUt(-1)`、`circuitMeta(0)`），两侧取样点 `pos1`/`pos2` 由 `onStructureFormed` 设在控制器偏移 `(10, 40, -9)` 与 `(-10, 40, 11)`，控制器可放 `ItemBloodOrb`（链接灵魂网络）或四色 Will Core（`VENGEFUL` / `CORROSIVE` / `STEADFAST` / `DESTRUCTIVE` 专精，仅计算并迁移该种意志，运行时每秒 5% 概率消耗 1 枚核心）；差值按五种 `EnumDemonWillType` 独立取两侧绝对值（两侧都低于 5 不计，总差值 ≤5 不享受符文加成），有效差值 `X = (raw + Capacity_rune) × (1 + 0.05 × Augmented_rune)`（专精再 ×2），毛发电量 `128 × diversity × X × ln(X + 1) × boost`；`isBoosted` 由每 20 tick 消耗 `Doubt` 流体触发（消耗量 `1000 × (1 + 0.2 × Sacrifice_rune)` mB/s），`boost = 2 + 0.1 × Sacrifice_rune`；`calculateDiversity` 每侧 `1.45 - 1.25 × Σ占比²`（空侧 0.2，专精固定 0.8），两侧相乘；迁移先算差值再逐种进行：高侧扣差值 16%，低侧加差值 8% 且单种最多补至 `200`，两侧相等不迁移，有差值且高侧 <10 时清空两侧该种，高侧 ≥9999 时清空该侧全部意志；`Displacement_rune` 每级在每侧把 `8` 点空白意志转为四种属性意志各 `2` 点（每组 4 点，单种上限 200）；72 个符文位、Ⅱ 阶符文计 2 级，速度每级 `duration ×(1 + 0.1×等级)`，增容/超容分别改 `X`，宝珠符文把毛发电量的 `0.1%/级`（上限 1%）转为链接灵魂网络的 LP 并从输出扣除；充能符文不参与本机发电计算，`Speed_rune` 只按等级放大发电周期时长、不改输出功率；`registry/multiblock/BloodMagic.DEMON_WILL_GENERATOR` 的物品提示在 Ctrl 下显示 `DATA_TOOLTIPS`、Shift 下显示 `RUNE_TOOLTIPS`。
- **工业产魔花**：`CrystalEpiphyllumBlockEntity` 魔力缓存 1,200,000，每 5 tick 在 1 格范围内寻找掉落物 `CMItems.GLIMMERING_MANA_CRYSTAL` / `ACTIVE_GLIMMERING_MANA_CRYSTAL` 各消耗 1 个并开启 400 tick 周期，周期内每 tick 产出 480,000 / 640,000 ÷ 400 魔力；结束时碎裂：在花格箱内调用 `FlowerBoxBlockEntity.wither(ItemStack.EMPTY)`，否则向 5×5×5 范围内剩余容量最大的 `ManaPool` 注入 `min(当前魔力, 剩余容量)` 后移除方块，同时发送 `CMParticleTypes.CRYSTAL_EPIPHYLLUM_BURST` 与紫水晶音效；`ClockworkDandelionBlockEntity` 魔力缓存 10,000，魔力未满时每 20 tick 扫描 7×7×7 范围内的 Create 齿轮（`ICogWheel.isDedicatedCogWheel` 或 `EncasedCogwheelBlock` 的 `KineticBlockEntity` 有限正转速），按转速逐倍递增求最长链，链长 ≥2 时每秒产出 `floor(20 × (链长 - 1) / 2^同类花数)`（`Math.scalb` 逐朵折半，计数包含花格箱内的同类花，不含自身）。两花元素映射在 `common/flowerbox/FlowerElements`（蚀晶昙花水/风，发条蒲公英地/风）。
- **魔导晶体配方**：`data/recipe/MagicCrystalRecipes` 生成 `mana_crystal_matrix`（MV 化学，`NetherQuartz` 粉 ×4 + `Fused_Mana` 粉 + `VoidSubstrate` 1000 mB → `ManaCrystalMatrix` 1000 mB）、`saturated_crystal_matrix`（MV 高压釜，`ManaCrystalMatrix` 1000 mB + `CalciumCarbonate` 粉 ×2 → `SaturatedCrystalMatrix` 1000 mB）、`glimmering_mana_crystal`（MV 化学，`SaturatedCrystalMatrix` 1000 mB + `IRIDESCENT_CLUSTER` + `GlimmeringSpring` 1000 mB → `CMItems.GLIMMERING_MANA_CRYSTAL`）、`active_glimmering_mana_crystal`（HV 激光雕刻，`GLIMMERING_MANA_CRYSTAL` + `BotaniaItems.runeMana` → `CMItems.ACTIVE_GLIMMERING_MANA_CRYSTAL`）与 `crystal_epiphyllum` 花药台配方；`clockwork_dandelion` 花药台配方位于 `data/recipe/BotaniaRecipes`。
- **尖塔模式按钮序号**：`MysticSpire.createUIWidget()` 末尾 `group.addWidgets(focus_button, global_button, connect_button, spark_button, action_button)` 的实参顺序就是思索 `outlineButton` 的按钮序号（聚焦 0 / 凝聚扩散 1 / 中转 2 / 火花扩散 3 / 动画 4），与 `MODE` 号（聚焦 0 / 火花扩散 1 / 凝聚扩散 2 / 中转 3）不一一对应；调整 `addWidgets` 实参顺序前须同步 `client/ponder/mana/MysticSpire.Scene3` 的映射。
- **符文锻刻**：`RunicLoomMachine` 使用 `CMRecipeTypes.RUNE_WEAVING`，`LoomLogic.findAndHandleRecipe()` 依据 `ElementEnergyHatch` 中的元素能量、`SpiritCatalystHatch` 中的精魄/灵魄与空无符文动态生成配方；`RuneDraw` 负责随机抽取与抵扣，`Stock.commit` 按仓室逐个扣除实际成本，并行上限由 `parallelLimit` 与电压上限共同截断。`ElementReceiver` 是元素中继节点与元素能量中介仓共享的收能协议。
- **器具共鸣与丰饶献祭**：`ManaData` 的 `storedLevels` 由 `resonanceOwner()` 统一读写主世界数据表，`get()` 返回只读视图；`getShroudContactLevel()` 取 `GT` 路线 0..5（无记录时 -1），`hasInstrumentDiffuser()` 为 >= 2、`hasAwakenedMachineSoul()` 为 >= 2、`hasIndustrialBroadcaster()` 为 >= 4。`AbundanceProject` 与共鸣共用 `ManaData` 存档：`TYPES` = 20、`PER_TYPE` = 10 万、`GOAL` = 200 万，`AbundanceHatch` 仅在 `ZenithMatrixMachine` 启动项目且共鸣为 II 时接受锭类献祭，其余模式为 `ArcaneWandItem` 充能。
- **超链接网络与航点**：`HyperlinkCardItem` 只保存 AE2 无线访问点的 `GlobalPos`（NBT `accessPoint`），不持有网络节点；`HyperlinkConnection` / `MinerLink` 为机器自身建立终端节点，`SubspaceTunnelMachine` 与 `DisplacementMiner` 以卡片槽连接网络并实现 `HyperlinkDestinations.Destination`。`HyperlinkDestinations` 是主世界的 `SavedData`（名 `ctnhmana_hyperlink_destinations`），保存所有维度共用的航点；`ArcaneSkill.SHROUD_VOYAGE` 调用 `HyperlinkDestinations.navigate(player)` 做跨维度安全落点传送，`SubspaceTunnelMachine` / `DisplacementMiner` 在拆机、拔卡或迁移时更新航点。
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
- 在 `WishPool` 之外另存卡池权重/奖励表，或在输出堵塞重试时重抽奖励；绕过 `WishPool` / `WishPanel.banner` 维护许愿池数据。
- 在 `DemonWillMachine` 之外复制意志差值、多样性与符文加成公式，或在 `common/world/AlfheimFluidVeins` 之外硬编码亚尔夫海姆泉水矿脉的季节切换。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/common` 及其子包。

## READ WHEN
- 实现或修改多方块、机器、仓室、总线、仪式或世界生成。
- 改动灵能光环、元素仪式、亚尔夫海姆世界生成或季节状态。
- 改动符文锻刻与元素能量、器具共鸣、丰饶献祭、超链接航点或觉恋野餐结构。
- 改动魔法物品、装备、实体、AI、方块或方块实体。
- 改动机器 GUI 或魔力/光环状态显示。
- 改动许愿池（`WishPool` / `WishingWill` / `WishPanel`）、恶魔意志发电机（`DemonWillMachine`）或工业产魔花（`CrystalEpiphyllumBlockEntity` / `ClockworkDandelionBlockEntity`）。
- 改动亚尔夫海姆流体矿脉（`AlfheimFluidVeins`）或泉水的季节切换。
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
