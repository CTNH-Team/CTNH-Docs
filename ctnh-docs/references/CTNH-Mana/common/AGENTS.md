# CTNH-MANA COMMON DOMAIN

## OVERVIEW
`common/` 是 CTNH-Mana 的实现核心（197 个 Java 文件，本模块最大域）：代理、多方块机器（34）、单方块机器与矿工、物品（8 个子包 + 4 个顶层类）、实体与 AI、方块与方块实体、能力、GUI、仓室、仪式适配器与仪式类型、灵能光环、Create 动力设备、亚尔夫海姆世界生成、花格箱与元素映射，以及虚境入侵服务端流程。

## STRUCTURE
```text
common/
├── CommonProxy.java, DigitalWosMachine.java
├── aura/                      # 4: AuraTier, AuraType, ChunkAuraData, PsionicAuraManager
├── blockentity/               # 7: ElementRelayBlockEntity, ElvenPlateBlockEntity, FlowerBoxBlockEntity, PixieHomeBlockEntity, RuneStandBlockEntity, SubspaceTunnelBlockEntity, WitherAconiteTrapBlockEntity
│   ├── flower/                # 7: AnattaLotusBlockEntity, BlackVeinMarigoldBlockEntity, BloodAntiarisBlockEntity, DemonFlytrapBlockEntity, GenethistleBlockEntity, ParaRosiaBlockEntity, TulpenmanieBlockEntity
│   └── machine/               # FlowerCakeBlockEntity (MetaMachineBlockEntity + GeoBlockEntity 外壳)
├── blocks/                    # 16: CoilType, DoubleWaterPlantBlock, DreamSaplingBlock, ElementRelayBlock, ElvenBerriesBlock, ElvenPlateBlock, FlowerBoxBlock, FrameBlock, GlimmerGrassBlock, ManaIndicatorLight, PixieHomeBlock, RitualCrownBlock, RuneBlock, RuneStandBlock, SubspaceTunnelBlock, WitherAconiteTrapBlock
├── capability/                # DamageClampCapability
├── entity/                    # 13: AbstractRampageBee, Collapse, Collapser, Cresson, DeltaSpark, GiantBee, Kingdom, NullBody, NullInterference, OmegaSpark, Pixie, RainbowFish, RoyalServantBee
│   ├── ai/                    # 8: GiantBee*Goal(6), RoyalServant*Goal(2)
│   ├── navigation/            # RampageFlyingPathNavigation, RampageNodeEvaluator
│   └── projectile/            # 6: BeeNukeProjectile, CressonMissile, MaliciousThermalilyProjectile, TerraWave, VoidBullet, WitherAconiteProjectile
├── event/                     # DestructionSeason
│   └── zenith/                # 6: ZenithGlitchText, ZenithInvadeEffects, ZenithInvadeEvent, ZenithInvadeManager, ZenithInvadeMessages, ZenithInvaders
├── flowerbox/                 # FlowerElements
├── gui/                       # 9: AnimationTextureY, ArcButtonWidget, ArcaneWandUi, BaseManaMachineGui, ExtendedCentralControlBusCircuitUi, ManaStatusGui, SelectableCircuitSlotWidget, ShroudSurveyWidget, ShroudUi
├── item/
│   ├── FlowerCakeItem.java, SpiritRealmFragmentItem.java, TooltipsBlockItem.java, ZenithDebugToolItem.java
│   ├── bloodmagicjade/        # JadeItem
│   ├── bosssummoner/          # BossSummonerBehavior, IThrowableItem, ThrowItem, ThrowableSummoner
│   ├── caduceus/              # CaduceusItem, MultiToolDefinition
│   ├── dungeon/               # PerfectMineKeyItem
│   ├── equipment/             # 14: ArcaneEffects, ArcaneSkill, ArcaneWandItem, CompressionOrbItem, DeconstructionBeam, DeepCompression, KoishiEyeItem, PsionicPull, SaberWandItem, ShroudTerminalItem, SkyDestroyerItem, TaintedBloodWeepingEye, TerraBroadswordItem, YurikoRingItem
│   ├── manafuelstick/         # IManaFuelStick
│   ├── manamachineupgrade/    # 9: BeeVisionUpgradeItem, BMUpgradeItemT1/T2, BTUpgradeItemT1/T2/T3, GTUpgradeItemT1/T2, ManaMachineUpgradeItem
│   └── rune/                  # IRuneItem, RuneElementType, SpireUpgradeRuneItem
├── kinetics/                  # 6: ArcaneCogwheelBlock, ArcaneCogwheelBlockEntity, SeerHandBlock, SeerHandBlockEntity, VoidArmBlock, VoidArmBlockEntity
├── machine/                   # 5: FlowerCakeBlock, FlowerCakeMachine, GemSublimatorMachine, QuantumEndpoint, SubspaceTunnelMachine
│   └── miner/                 # 3: DisplacementMiner, MinerDisplacement, MinerLink
├── multiblock/                # 34 类，含 ManaMultiBlockMachine, BaseManaMultiBlockMachine, CrossParallelManaMultiBlockMachine, MultiPatternMultiblockMachine, ManaReactor, HellForgeMachine, MysticSpire, ZenithMachine, ZenithMatrixMachine, ZenithSpire, EternalGarden, EternalWosMachine, WishingWill, ManaCondenserMachine, ManaFuelInfuserMachine, TwistedFusionMachine, IndustrialAltarMachine, MeteorCaptureMachine, DemonWillMachine, QuasarEye, NicollDysonBeams, ArcaneHighEnergyCompressionReactorCore, IndustrialSalvagingMachine, IndustrialGemInlayMachine, ManaForceTransformer, RitualMechanicalMachine, ElementRitualAltar, RitualMatch, SacredInstrumentMachine, SpireMath, SpireBigMath, MachineUtils, ICentralStorageMachine, IChannelMachine
├── parts/                     # 5: CentralControlBus, CMPartsAbility, ExtendedCentralControlBus, ManaHatch, RedstoneSignalBroadcastHatch
│   └── ManaHatches/           # 3: BloodManaHatch, CreativeManaHatch, SparkManaHatch
├── ritual/                    # 2: MachineRitualSoulNetwork, MachineRitualStoneHost
├── ritualtypes/               # 6: RitualBeeSummon, RitualBossSummon, RitualCharger, RitualDragonCloud, RitualLifeExtractor, RitualShroudSight
└── world/                     # 10: Alfheim, AlfheimCaveCarver, GlimmeringForestFeature, GreatRiftFeature, LakeBasin, LakeFeature, LivingrockLayer, MountainFeature, RainbowMeadowFeature, RiftBorder
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Common 代理 | `common/CommonProxy.java`（机器/配方类型/条件泛型监听、材质注册、实体/创造栏/粒子/音效、`CMKinetics.init()`、维度标记、`Alfheim` 地物注册、`onCommonSetup` 注册 `DisplacementMiner::registerChunkValidation` 与 `CMNetworking.init()`；`onFMLoadComplete` 注册 Blood Magic 祭坛组件；物品/方块/BE 初始化在 `CTNHManaGTAddon.initializeAddon()`） |
| 多方块基类 | `common/multiblock/ManaMultiBlockMachine.java`（`hatch`/`hatchPos`、`ManaLevel`、`isZenithOpen`、`Zenith_Enhanced`、`instrumentEnvironment` 与 `hasZenithEnvironment()`）、`BaseManaMultiBlockMachine.java`（魔力消耗、升级件、`auraSpeedMultiplier`、`refreshAuraSpeed()`、`ManaStatusGui`/`ShroudUi` 标签页）、`CrossParallelManaMultiBlockMachine.java`、`MultiPatternMultiblockMachine.java` |
| 多方块实现 | `common/multiblock/`（34）；虚境侧含 `ZenithMatrixMachine`（接触等级、升华统计、器具光环扩散）、`SacredInstrumentMachine`（器具圣械，每次扩散与环境供给） |
| 尖塔 | `common/multiblock/MysticSpire.java`（持有 `MysticSpireManaTrait`）+ `SpireMath.java`/`SpireBigMath.java` |
| 单方块机器 | `common/machine/`：`FlowerCakeMachine` 持有 `BTManaContainerTrait`，`FlowerCakeBlock` 委托；`GemSublimatorMachine` 配合 `api/machine/gem/GemSublimatorRules` 与碎片调谐；`SubspaceTunnelMachine`（亚空间应用隧道，`SubspaceTunnelBlock.spell` 召唤，`SubspaceTunnelBlockEntity` 频道与量子桥）；`QuantumEndpoint` 供隧道与矿工共用量子桥端点校验；`miner/DisplacementMiner`（4A LuV、7×7×7 采矿、双倍掉落、凝聚态魔力与自动偏移）+ `MinerDisplacement`/`MinerLink` |
| 仓室与总线 | `common/parts/`：`ManaHatch`（`attachTrait(new BTManaContainerTrait(this, maxBTMana))`，BTMana 归属方）、`CMPartsAbility`（`MANAHATCH`, `SIGNALHATCH`, `CentralControlBus`, `ExtendedCentralControlBus`）、`ExtendedCentralControlBus`（`attachPersistentTrait("extended_circuit_slot", ...)`）、`ManaHatches/` 三种变体 |
| 灵能光环 | `common/aura/PsionicAuraManager`（`SavedData` 名 `ctnhmana_psionic_aura`，按维度维护解锁与已加载区块；`inject`/`injectSquare`/`influenceAt`/`countAtLeastTierOne`/`tickDecay`/`flushChanges`）、`ChunkAuraData`（每区块 256 列类型与强度直方图）、`AuraTier`（`0`/`I`/`II`/`III`/`Ω`，强度上限 `999`/`4,999`/`49,999`/`7,777,776`/`8,888,888`）、`AuraType.INSTRUMENT_OF_DESIRE`（器具光环的急迫、受伤减免与机器速度倍率）；配置 `CMConfig.PsionicAura.decayInterval` / `levelZeroDecay` / `levelOneDecay` |
| 光环事件与物品联动 | `event/PsionicAuraEvents.java`（区块加载/卸载、世界刻衰减与刷新、生物进入/离开/死亡/受击、掉落物调谐追踪）；`SpiritRealmFragmentItem`（`TARGET = 10_000` 调谐进度，`advance`/`convert`）；`GemSublimatorMachine` 在光环内调谐 |
| 奥术精灵法杖 | `common/item/equipment/ArcaneWandItem`（绑定、主动/被动槽位、服务端冷却、升华解锁配置、`select`/`openConfiguration`）、`ArcaneSkill`（`PASSIVE_SLOTS = 1`、`ACTIVE_SLOTS = 2`，技能枚举与分级）、`ArcaneEffects`（领域展开、共鸣机魂、挖掘风暴、电池充能）、`PsionicPull`、`DeconstructionBeam`（5×5×5 三倍掉落压缩）、`DeepCompression` / `CompressionOrbItem`；界面 `common/gui/ArcaneWandUi`，数据 `data/ArcaneWandData` |
| 器具圣械与光环环境 | `SacredInstrumentMachine`（每次配方周期 6 秒、半径 6；水平列强度按 `round(66 - 7·√(x²+z²))` 衰减；运行时主方块列达到 II 级器具光环，为半径 6 格内带 `CleanroomReceiverTrait` 的机器提供超净间，并对其中 `ManaMultiBlockMachine` 调 `setInstrumentEnvironment` 提供虚境环境） |
| 物品 | `common/item/`（8 个子包 + 4 个顶层类）；`equipment/` 另含 `ShroudTerminalItem`（灵能光环指示终端）、`SkyDestroyerItem`、`TerraBroadswordItem` |
| 实体与 AI | `common/entity/`（13 + ai 8 + navigation 2 + projectile 6）：虚境侧 `Collapse`、`Collapser`、`Cresson`、`Kingdom`、`NullBody`、`NullInterference`、`Pixie`、`RainbowFish`，驯蜂与弹射物见树 |
| 方块与方块实体 | `common/blocks/`（16）、`common/blockentity/`（7）、`common/blockentity/flower/`（7）、`common/blockentity/machine/FlowerCakeBlockEntity.java` |
| 花格箱 | `common/flowerbox/FlowerElements`（花→元素映射、`tag(RuneElementType)`、`choices`）、`blockentity/FlowerBoxBlockEntity`（`CAPACITY = 1_000_000`、8 格绑定）、`blockentity/ElementRelayBlockEntity`（`CAPACITY = 100_000_000`、15 格绑定与回路检查） |
| 动力设备 | `common/kinetics/`：`VoidArmBlock`（`RANGE = 32`，应力 `0.5`）、`ArcaneCogwheelBlock`（固定 `RPM = 256`）、`SeerHandBlock`/`SeerHandBlockEntity`（5×5×5 绑定、1 格拾取、64 槽臂壳仓储与 AE 存储总线） |
| 世界生成 | `common/world/`：`Alfheim`（维度/群系 `ResourceKey`、`FEATURES`/`CARVERS`/`DENSITIES`）、`LivingrockLayer`（`registerLayer()` / `registerVeins()`，龙石与闪光之湖金矿脉）、地物与密度函数 |
| 能力 | `common/capability/DamageClampCapability.java`（玩家护甲前原始伤害，供 `event/DamageClampHandler` 使用） |
| GUI | `common/gui/`（9）；`ShroudUi` 为虚境界面，`ArcaneWandUi` 为法杖配置，`ShroudSurveyWidget`（7×7 区块地图与 16×16 列图）为终端界面 |
| 仪式 | `common/ritual/`（`MachineRitualStoneHost` 把 `RitualMechanicalMachine` 伪装成 Blood Magic `IMasterRitualStone`；`MachineRitualSoulNetwork`）、`common/ritualtypes/`（6） |
| 虚境入侵 | `common/event/zenith/`（6，含 `ZenithInvaders` 阵型生成）；`common/event/DestructionSeason`（季节 SavedData 与 `/ctnhmana_destruction_season` 命令）；数据落 `data/ManaData` |
| 配方 builder | `data/recipe/builder/{botania, bloodmagic, apotheosis}/`（见 data 域文档） |

## CONVENTIONS
- 魔力存储归 trait：`ManaHatch` 与 `FlowerCakeMachine` 各自持有 `BTManaContainerTrait`（`implements ManaReceiver`），`MysticSpire` 持有 `MysticSpireManaTrait`（BigInteger 真实魔力）。`FlowerCakeMachine` 用 `attachPersistentTrait("mana", new BTManaContainerTrait(this, 1_000_000))`。`FlowerCakeBlockEntity` 只是 `MetaMachineBlockEntity + GeoBlockEntity` 渲染外壳。
- `ManaMultiBlockMachine` 自身不持有 `BTManaContainerTrait`；魔力经 `common/parts` 的仓室存取，`InfusionCellCastingCondition` 从机器取 `hatch` 判定；虚境环境由 `hasZenithEnvironment()` 统一判断（链接天顶矩阵或 `SacredInstrumentMachine` 供给）。
- Blood Magic / Botania 配方 JSON 生成统一包在 `data/recipe/builder/` 的 builder 类里，`common/` 下没有 `recipe` 子包。
- 加载完成钩子：`CommonProxy.onFMLoadComplete()` 用 `BloodMagicAPI.INSTANCE.registerAltarComponent(CMBlocks.CASING_BLOODLOGIC.getDefaultState(), "CRYSTAL")`。
- GT/GMT 配方是运行时动态包数据（`CTNHManaGTAddon.addRecipes()`），`runData` 对其不产出 JSON。物品/方块/流体引用必须用 `CMItems.X`/`CMBlocks.X` 等静态对象，不得字符串查找。
- 多方块定义（图案、中文名、tooltip、配方类型接线）写在 `registry/multiblock/*`，`common/multiblock/` 只放实现。
- **尖塔模式按钮序号**：`MysticSpire.createUIWidget()` 末尾 `group.addWidgets(focus_button, global_button, connect_button, spark_button, action_button)` 的实参顺序就是思索 `outlineButton` 的按钮序号（聚焦 0 / 凝聚扩散 1 / 中转 2 / 火花扩散 3 / 动画 4），与 `MODE` 号（聚焦 0 / 火花扩散 1 / 凝聚扩散 2 / 中转 3）不一一对应；调整 `addWidgets` 实参顺序前须同步 `client/ponder/mana/MysticSpire.Scene3` 的映射。
- **跨并行批次预算**：`CrossParallelManaMultiBlockMachine implements ICrossParallelRecipeLogicMachine`，`createRecipeLogic()` 返回 `CrossParallelRecipeLogic`（CTNH-Lib）。GT 视野（`upgrade.type == "GT"`）总并行预算为 `GTUpgradeItemT2` 时 1024、否则 512，已并入并行从 `CrossParallelRecipeLogic.mergedRecipe.parallels` 实时读取，预算耗尽返回 `RecipeModifier.DEFAULT_FAILURE`；非 GT 视野先扣除已并入并行与已占用 `RecipeHelper.getRealEUt`，再取剩余并行与输入容量额度。
- 升级件并行增益：`BTUpgradeItemT1.calculateNormalUpgrade` 为 `min(8, BTMana/50000) + min(8, maxBTMana/200000)`（两项各上限 8），另有速度加成。
- **光环状态归属**：光环强度只存在 `PsionicAuraManager` 的 `ChunkAuraData`；每维度一份，读写发生在服务端主线程，区块加载/卸载通过 `onLoad`/`onUnload` 搬运休眠数据，不扫描或加载未加载区块。`BaseManaMultiBlockMachine.refreshAuraSpeed()` 从控制器位置的 `influenceAt` 计算 `auraSpeedMultiplier`，并在 `recipeModifier` 中乘到 `metric.speed`；`PsionicAuraEvents.onAuraChanged` 刷新区块内成型魔力多方块的速度倍率。
- **技能结算归属**：法杖扣费、冷却、绑定与选中由 `ArcaneWandItem` 与 `ArcaneWandData`（主世界单份，按玩家 UUID 存冷却与解锁版本）在服务端处理；`ArcaneEffects` 只返回是否实际生效，客户端只做预览。

## ANTI-PATTERNS
- 在 BlockEntity 上重新引入魔力字段，或复制 trait 已持有的状态。
- 让 `ManaMultiBlockMachine` 自己持有魔力容器，绕过 `common/parts` 的仓室。
- 改动魔法集成面时只改 `common/`，不同步配方 builder、mixin、集成与客户端包。
- 把多方块图案/名称定义塞进 `common/multiblock/`（应在 `registry/multiblock/`）。
- 在 `common/` 内直接用字符串 ID 反查注册对象，而非 `CMItems.*` / `CMBlocks.*`。
- 在区块或方块实体上另存光环强度/类型，绕过 `PsionicAuraManager` 与 `ChunkAuraData`。
- 在 `common/` 直接读写 `ArcaneWandData` 的冷却字段而不经 `ArcaneWandItem` 的绑定/选技入口，或在客户端单独扣冷却与虚境能量。
- 在 `SeerHandBlockEntity` 之外复制 Create 机械手/远视者的筛选或仓储逻辑，绕过 `CMKinetics` 注册与 `mixin/create/*` 适配。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/common` 及其子包。

## READ WHEN
- 实现或修改多方块、单方块机器、仓室、总线、仪式。
- 改动魔法物品、法杖技能、实体、AI、方块、方块实体或花格箱/元素映射。
- 改动机器 GUI 或魔力/虚境状态显示。
- 改动灵能光环、器具圣械、远视者之手、虚空动力臂、奥术自旋齿轮或亚尔夫海姆世界生成。
- 接入虚境入侵服务端流程或季节状态。

## SOURCE OF TRUTH
- `common/` 各类与 `common/CommonProxy.java` 的注册编排。
- trait 定义：`api/machine/trait/BTManaContainerTrait.java`、`api/machine/trait/MysticSpireManaTrait.java`。
- 光环语义：`common/aura/PsionicAuraManager.java`、`common/aura/ChunkAuraData.java`、`common/aura/AuraTier.java`、`common/aura/AuraType.java`。
- 机器/trait/capability/Jade 的跨模块契约：`references/_architecture/AGENTS.md`。

## WORKFLOW
1. 先确认改动属于 `common/` 还是 `registry/`（定义在 registry，实现在 common）。
2. 涉及 trait 时同步检查 `attachTrait` / `attachPersistentTrait` 调用点与 Jade 显示路径。
3. 光环改动同步检查 `PsionicAuraEvents`、`ChunkAuraData` 与 `CMConfig.PsionicAura`；法杖改动同步检查 `ArcaneWandItem`、`ArcaneWandData`、`client/ArcaneWandInput` 与 `ArcaneWandPacket`。
4. 跑 `:modules:CTNH-Mana:build`；涉及注册数据时跑 `:modules:CTNH-Mana:runData`。
