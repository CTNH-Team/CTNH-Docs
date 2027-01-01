# CTNH-ASTRAL COMMON DOMAIN

## OVERVIEW
Astral 的共享启动与实现核心（63 个 Java 文件）：`CommonProxy` 与 `CAFluidInteractions`、世界生成方块实现类、真空密封附魔、火箭实体与火箭组装 / 发射 / 跨维度转移、火箭燃料储罐 / 燃料加注界面 / 燃料类型与飞行物理、供氧机、月球矿脉与基岩矿储量（`ore/`）、类型化环境模型（`environment/`）、天体定义与传送器（`universe/`）、网络通道（`network/`）、医疗条件桥与背景辐射接入（`medical/`）、氧气消费规则（`oxygen/`）、航天常量与物理（`space/`）。

## STRUCTURE
```text
common/                                    # 共 63 个 Java 文件
├── CommonProxy.java, CAFluidInteractions.java
├── block/           (9) AstralFlowerBlock, AstralGrass, AstralGrassBlock, AstralTallGrassBlock,
│                        AstralSaplingBlock, MarsSaplingBlock, MoonlightCrystalBlock,
│                        RocketFuelTankBlock, SiliconBuddingBlock
├── blockentity/     (1) RocketFuelTankBlockEntity
├── enchantment/     (1) VacuumSealEnchantment
├── entity/          (1) RocketContraptionEntity
├── environment/     (10) Atmosphere, BlockTemperature, Corrosion, Environment, EnvironmentEmission,
│                         EnvironmentType, NaturalTemperature, PlanetEnvironmentService, Radiation,
│                         Temperature
├── event/           (2) CelestialTravelHandler, RocketDimensionTravelHandler
├── item/            (1) RocketFuelTankItem
├── machine/         (2) multiblock/RocketAssemblyPlatformMachine, simple/OxygenEnricherMachine
├── medical/         (3) AstralRadiationBackground, MedicalConditionEventHandler, PlayerThermalProtectionEvent
├── menu/            (1) RocketFuelMenu
├── network/         (5) CANetwork, C2SRequestTemperaturePacket, C2STeleportToBodyPacket,
│                        S2COpenCelestialScreenPacket, S2CTemperaturePacket
├── ore/             (5) MoonVein, OreGrade, OreKind, PlanetMiningTools, PlanetReserves
├── oxygen/          (1) OxygenMachineRules
├── recipe/          (1) OxygenCondition
├── rocket/          (1) RocketFuelHandler
├── space/           (4) CASpaceConstants, CASpaceTiers, RocketFuelTypes, RocketPhysics
└── universe/        (13) CACelestialBodies, CelestialBody, CelestialBodyType, CelestialDisplay,
                         CelestialPosition, CelestialRingDisplay, CelestialTeleportTargets,
                         CelestialTeleporter, CelestialEntityTeleporter, DirectCelestialTeleporter,
                         OrbitCelestialTeleporter, OrbitalCelestialPosition, StaticCelestialPosition
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 公共代理与注册顺序 | `common/CommonProxy.java` |
| 酸性流体交互 | `common/CAFluidInteractions.java`（`CAMaterials.Acid` + 水 → `Blocks.MUD`，+ 岩浆 → `Blocks.TUFF`） |
| 环境类型代数契约 | `common/environment/EnvironmentType.java`（`register` / `registerScalar` / `freeze` / `requireRegistrationOpen`） |
| 环境快照与增量 | `common/environment/{Environment, EnvironmentEmission, Atmosphere, Temperature, Corrosion, Radiation}.java` |
| 环境查询与排放生命周期 | `common/environment/PlanetEnvironmentService.java`（`getEnvironment`, `emit`, `cease`） |
| 自然温度与方块温度 | `common/environment/{NaturalTemperature, BlockTemperature}.java`, `registry/CAEnvironments.java` |
| 氧气配方条件 | `common/recipe/OxygenCondition.java` |
| 机器耗氧 / 进气规则 | `common/oxygen/OxygenMachineRules.java`（`hasRequiredAtmosphere`） |
| 真空密封附魔 | `common/enchantment/VacuumSealEnchantment.java` |
| 火箭实体与同步字段 | `common/entity/RocketContraptionEntity.java` |
| 火箭燃料储罐方块与方块实体 | `common/block/RocketFuelTankBlock.java`, `common/blockentity/RocketFuelTankBlockEntity.java`, `common/item/RocketFuelTankItem.java` |
| 火箭燃料加注界面 | `common/menu/RocketFuelMenu.java`, `common/rocket/RocketFuelHandler.java` |
| 燃料类型 / 飞行物理 / 等级基线 | `common/space/{RocketFuelTypes, RocketPhysics, CASpaceTiers}.java` |
| 火箭跨维度转移 | `common/event/RocketDimensionTravelHandler.java` |
| 服务端星图会话与传送 | `common/event/CelestialTravelHandler.java` |
| 组装 / 发射多方块 | `common/machine/multiblock/RocketAssemblyPlatformMachine.java` |
| 供氧机 | `common/machine/simple/OxygenEnricherMachine.java` |
| 医疗条件桥 | `common/medical/MedicalConditionEventHandler.java` |
| 玩家热防护贡献事件 | `common/medical/PlayerThermalProtectionEvent.java` |
| 背景辐射接入 | `common/medical/AstralRadiationBackground.java` |
| 网络通道 | `common/network/CANetwork.java` |
| 天体定义 | `common/universe/{CACelestialBodies, CelestialBody, CelestialBodyType, CelestialDisplay, CelestialRingDisplay}.java`（含 `gravity()` / `radius()` 天体参数） |
| 天体位置与轨道 | `common/universe/{CelestialPosition, StaticCelestialPosition, OrbitalCelestialPosition}.java` |
| 跨维度落点 | `common/universe/{CelestialEntityTeleporter, CelestialTeleportTargets, CelestialTeleporter, DirectCelestialTeleporter, OrbitCelestialTeleporter}.java` |
| 航天常量 | `common/space/CASpaceConstants.java`（`ORBIT_ALTITUDE = 1000.0D`, `LAUNCH_COUNTDOWN = 200`） |
| 世界生成方块类 | `common/block/`（星辉草木、火星树苗、月辉晶石、硅晶母岩、火箭燃料储罐） |
| 月球矿脉类型与品位 | `common/ore/{MoonVein, OreGrade, OreKind}.java`（`MoonVein.choose` / `MoonVein.shallow` 选脉、`mineralWeight` / `minerals` 权重、`select` / `inclusion`；`OreGrade.crushedCount()`；`OreKind.material()` / `OreKind.hasLegacyBedrock`） |
| 基岩矿储量账本 | `common/ore/PlanetReserves.java`（`record` / `mine` / `remaining` / `composition` / `ready` / `hasBedrock`） |
| 勘探仪与基岩矿机 | `common/ore/PlanetMiningTools.java`（`PROSPECTOR`, `DRILL_I`～`DRILL_IV`, `addRecipes`） |

## CONVENTIONS
- **启动顺序**：`CommonProxy.init()` 依次调 `CAEnvironments.init()`、`AstralRadiationBackground.register()`、`CANetwork.init()`，挂 `GTRecipeType` / `MachineDefinition` / `RecipeConditionType` 泛型监听（分别转发 `CARecipeTypes.init()`、`CAMachines.init()` + `CAMultiblocks.init()`、`CARecipeConditions.init()`），注册 `CASoundEvents.SOUND_EVENTS` 与 `CAEnchantments.Enchantments`，调 `CAMedicalConditions.init()`、`CADamageTypes.init()`、`CACreativeModeTabs.init()`、`CAWorldgen.init(eventBus)`、`CARocketEntityTypes.init()`、`CAMenus.init()`，最后 `REGISTRATE.registerRegistrate()` 并挂 `CNLANG` / `ProviderType.LANG` 语言处理器。新增钩子要放在依赖它的注册之前。
- **材料与调整**：`registerMaterials(MaterialEvent)` 调 `CAMaterials.init()` → `GTMateralAdjust.init()`（为 `GTMaterials.Ferrosilite` / `GTMaterials.PotassiumFeldspar` 设置 `PropertyKey.ORE`，并把 `GTMaterials.Sulfur` 补成带方块的液体）→ `RocketFuelTypes.init()`（内置燃料表依赖材料已注册的流体对象）；`commonSetup` 的 `event.enqueueWork(...)` 里再调 `CAMaterials.tagPrefixIgnore()`。
- **commonSetup**：`event.enqueueWork(...)` 内依次执行 `CAMaterials.tagPrefixIgnore()`、`CAFluidInteractions.register()`、`CAWorldgen.commonSetup()`；TerraBlender 的 OVERWORLD / NETHER 区域与地表规则挂在 `CAWorldgen.commonSetup()`（`VanillaWorldgen.overworldRegion()` / `netherRegion()` / `overworldSurface()` / `netherSurface()`）。
- **loadComplete**：`FMLLoadCompleteEvent` 的 `event.enqueueWork(...)` 只做 `EnvironmentType.freeze()`，冻结后环境类型与静态群系修饰不再接受新增。
- **gatherData**：`DatapackBuiltinEntriesProvider` 的注册表集合来自 `CAWorldgen.addRegistries(new RegistrySetBuilder())`，再追加 `Registries.DAMAGE_TYPE` → `CADamageTypes::bootstrap`；命名空间集合为 `{ctnhastral, gtceu}`（damage type 键位于 gtceu 命名空间）。服务端侧该实例经 `generator.addProvider(true, builtinEntries)` 注册一次；`CADamageTypeTagsProvider`、`CABiomeTagsProvider` 与 `CAFluidTagsProvider` 只消费它的 `getRegistryProvider()` lookup，本身不注册注册表集合。客户端侧加 `CASoundDefinitionsProvider`。
- **环境模型**：`EnvironmentType<V, D>` 自持默认值、零增量、加法、缩放与约束；值对象不可变，增量可交换相加，负增量不在中途截断。`Environment.get(type)` 对缺失类型回落该类型默认值；`Environment.applyDelta(delta)` 是唯一合成入口，维度基准本身不被修改。
- **环境合成顺序**：`PlanetEnvironmentService.getEnvironment(level, pos)` = 维度基准（`CAEnvironments.dimension(...)`）+ 群系修饰（`CAEnvironments.biomeModifier(...)`）+ 自然温度偏移（`definition.temperature().offsetK(...)`，气候源经 `CAEnvironments.climate(...)`）+ 可选方块温度（`definition.blockTemperatureEnabled()` 时叠加 `BlockTemperature.offsetK(...)`）+ 同维度有效排放增量。查询只接受 `ServerLevel`，区域合成为 O(区数)，不加载区块。
- **排放生命周期**：`emit(level, emission, lifetimeTicks)` 以 `emission.source()` 为同源键写入并计算到期 tick，租期必须为正数；`cease(level, source)` 按同源键撤销，重复撤销无副作用；过期记录在下次查询时清除。排放不跨世界会话持久化。
- **氧气 / 燃烧规则**：`OxygenMachineRules.hasRequiredAtmosphere(machine)` 在正面外侧取 `PlanetEnvironmentService` 快照：总压 ≥ `MIN_COMBUSTION_PRESSURE = 0.2F` 且氧分压 ≥ `MIN_COMBUSTION_OXYGEN = 0.16F`；非 `ServerLevel` 直接返回 `true`。
- **氧气条件**：`OxygenCondition extends RecipeCondition<OxygenCondition>`，`perTick()` 为 `true`，`testCondition` 在 `ConfigHolder.INSTANCE.gameplay.hazardsEnabled` 关闭时直接放行，否则交给 `OxygenMachineRules.hasRequiredAtmosphere(recipeLogic.getMachine())`；类型注册在 `CARecipeConditions.OXYGEN`。工具提示文案来自 `@CN` / `@EN` 注解的 `Lang` 字段。
- **供氧机**：`OxygenEnricherMachine extends SimpleTieredMachine`，进口仓 `setFilter` 只接受 `GTMaterials.Oxygen`；`isActive() && isWorkingEnabled()` 时每 20 tick 经 `getOffsetTimer() % 20` 续期 40 tick 的排放：范围 `12 + tier × 4`，密封体积上限 `min(8192, max(256, range² × 4))`，向六个方向播种对可通行空间做 FloodFill，取最大密封集；增量固定为 +8 K 温度与 0.21 atm 总压 / 0.21 氧分压。密封集为空时退化为 `EnvironmentEmission.Sphere(range)`。`onUnload` / `onMachineRemoved` 调 `cease` 撤销。
- **月球矿脉类型与品位**：`MoonVein` 由 9 个群系区域（`WASTELAND` / `HIGHLANDS` / `DESERT` / `PLATEAU` / `PLAINS` / `CRATER` / `CANYON` / `TUBES` / `ICEFIELD`）与 10 种组合（`ANORTHOSITE` / `PYROXENE` / `MARE_ILMENITE` / `TROILITE` / `SILICON` / `CHROMITE` / `METEORITE` / `TRANQUILLITYITE` / `MONAZITE` / `CHANGESITE`）构成 24 条脉，每条脉带区内选择权重 `weight()` 与有序 `minerals` 权重表 `mineralWeight(i)`（各组合权重和为 100）；`choose(biome, id, size)` 按群系所属区域与权重选深层脉（`CRATER_CHANGESITE` 的权重并入 `CRATER_METEORITE` 的边界，`size == 1` 时另作修正），`shallow(biome, id, below)` 为浅层 1 区块站点选脉（`TUBES` 区域归入 `PLATEAU`，跳过 `allowsShallow()` 为假的脉与和深层 `below` 同组合的脉）；`select(Sample)` 用 `sample.roll()` 在 `minerals` 上累计 `mineralWeight` 取矿物；`inclusion(siteId, x, z)` 在 `dz == 0` 且 `dx ∈ [-1, 1]` 时输出 `minerals[dx + 1]`，在 `dz == 1` 且 `0 <= dx < minerals.size() - 3` 时输出 `minerals[dx + 3]`，其余按 `TerrainNoise.unit(...)` 权重抽取；`poorOnly()` 仅对 `CRATER_CHANGESITE` 为真，EMI 矿脉图据此缩减展示。`OreKind.material()` 经 supplier 在需要时解析 GT 材料（材料注册晚于方块注册），非 `OreKind.hasLegacyBedrock()` 的矿物 `getSerializedName()` 带 `moon_` 前缀。`OreGrade.crushedCount()`：`POOR` 1、`NORMAL` 2、`RICH` 3、`BEDROCK` / `DEPLETED` 0。
- **基岩矿储量账本**：`PlanetReserves extends SavedData`，每维度一份，SavedData 键 `ctnhastral_planet_reserves`；`record(level, id, chunkX, chunkZ, counts, rooted)` 把矿物 × 品位的快照合并到矿藏，`ready(level, id, site.size()²)` 要求全部矿藏区块集齐，`composition` 返回权重副本，`remaining` 按储量换算基础开采次数，`mine` 按 `STAGES` 阈值抽取阶段产物并以 `COST = {20, 16, 12, 5}` 扣减储量，储量耗尽时经 `deplete` 把基岩矿块替换为 `AstralOreBlocks.depleted(...)`；账本只在服务端线程读写（`get` 在非服务端线程抛 `IllegalStateException`）。
- **勘探仪与基岩矿机**：`PlanetMiningTools.Prospector`（`planetary_prospector`，耐久 512）只在月球生效，右键同时勘探当前区块的浅层站点（`PlanetOres.shallowSite`）与深层站点（`PlanetOres.site`），逐站点校验 `PlanetReserves.composition` / `ready` 后把 `mining.ctnhastral.*` 文案与带 `↑` / `↓` 前缀的 `vein.ctnhastral.<vein.id>` 发到聊天栏（无站点显示 `mining.ctnhastral.none`，未探明显示 `partial`），冷却 20 tick 并消耗 1 点耐久；`Drill` 的 `bedrock_drill_1`～`bedrock_drill_4` 只开采月球最低层基岩矿石或其正上方 4 格内的 `Blocks.BEDROCK`，校验站点、基岩补丁位置、`AstralOreBlocks.isBedrock` 与 `ready` 后调用 `PlanetReserves.mine(level, site.id(), pos, tier)`，未探明提示 `partial`、矿藏枯竭提示 `empty`，冷却 `24 - tier × 4` tick、耐久 `512 × tier`；`addRecipes(consumer)` 生成 `PROSPECTOR` 与四档钻机的 `ASSEMBLER_RECIPES` 配方（HV / EV / IV / LuV 材料分级）。
- **附魔**：`VacuumSealEnchantment` 是 `Rarity.VERY_RARE` 的四槽护甲附魔，注册 id `ctnhastral:vacuum_seal`（`CAEnchantments.VACUUM_SEAL`），`isTradeable()` 为 `false`、`isTreasureOnly()` 为 `true`，成本区间 165～200；`hasFullEnchant(entity)` 要求玩家全部护甲槽都带该附魔（创造 / 旁观直接通过）。
- **火箭实体**：`RocketContraptionEntity.create(Level, Contraption, Vec3)` 无控制器，内部走 `createDetached(level, contraption, persistenceAnchor, pivot)`；`getController()` 返回 `null`，`setPersistenceAnchor()` 只把 `controllerPos` 当作惰性锚点以满足 `SimpleRotatingContraptionEntity` 的序列化要求。`ensureSeatsRegistered()` 按 `SeatBlock` 自动补登记座位。
- **燃料类型与物理模型**：`RocketFuelTypes` 的内置表给出 `GTMaterials.Diesel`（12 MJ/kg、850 kg/桶、tier 0）、`GTMaterials.RocketFuel`（20 MJ/kg、950 kg/桶、tier 1）、`CAMaterials.Starlight`（45 MJ/kg、1100 kg/桶、tier 5）、`CAMaterials.Starmetal`（110 MJ/kg、1800 kg/桶、tier 5）；带 `ctnhastral:rocket_fuel/tierN` 标签的流体按等级默认热值 / 密度参与计算。`CASpaceTiers` 的 tier 只作推荐档位展示，不做放行限制。`RocketPhysics` 把任务拆成升空（`ascentDeltaV`：`sqrt(g·R)` + 爬升 + 大气阻力）、转移（`transferDeltaV`：绕日霍曼转移，`TRANSFER_FACTOR = 1.40`）、降落（`landingDeltaV`：`sqrt(g·R)` × `LANDING_FACTOR = 0.60`，目标大气最多减免 `LANDING_ATMOSPHERE_ASSIST = 0.35`）三段，整体按 `DELTA_V_SCALE = 0.55` 缩放；推进剂质量用齐奥尔科夫斯基公式反解，有效排气速度 `sqrt(2·η·H)`。
- **火箭燃料储罐**：`RocketFuelTankBlock` + `RocketFuelTankBlockEntity` + `RocketFuelTankItem` 组成可拆装的单流体储罐，容量取 `CARocketBlocks.getStats(block).fuelCapacity()`（`HV_ROCKET_FUEL_TANK` 8000 mB、`EV_ROCKET_FUEL_TANK` 16000 mB，统计缺失回落 8000 mB），只接受 `RocketFuelTypes.isRocketFuel(...)` 的流体；方块实体实现 `IFluidHandler` 并对外暴露 `ForgeCapabilities.FLUID_HANDLER`，手持任意流体容器右键经 `FluidUtil.interactWithFluidHandler` 灌注 / 抽取，非火箭燃料容器给出 `invalidFluid` 提示。物品形态把罐内流体写入 NBT `Fluid` 并在 `setPlacedBy` / `getDrops` / `getCloneItemStack` 之间保留与还原，提示文案为 `item.ctnhastral.hv_rocket_fuel_tank.tooltip`。
- **火箭燃料加注界面**：`RocketContraptionEntity.openCustomInventoryScreen`（坐在已组装火箭上按 E）调用 `RocketFuelMenu.open(serverPlayer, this)`；界面有输入槽（`INPUT_SLOT = 0`）与输出槽（`OUTPUT_SLOT = 1`），服务端在 `broadcastChanges()` 中调用 `processFuelSlot()` → `transferOnce(input)`，通过 `RocketFuelHandler` 在容器与火箭实体之间单次交换一个容器的燃料，`ContainerData` 把燃料量与容量同步给客户端；容器不合法 / 燃料已满分别提示 `invalidContainer` / `tankFull`，`quickMoveStack` 把玩家背包物品移入输入槽、把界面槽位物品移回背包，`stillValid` 要求玩家仍乘坐同一枚火箭。
- **火箭实体持久化**：`writeAdditional` / `readAdditional` 读写 `RocketAssembled`、`RocketLaunching`、`RocketLaunchTicks`、`RocketCountdownTicks`、`RocketLanding`、`RocketLandingPad`、`RocketThrust`、`RocketFuelCapacity`、`RocketRemainingFuel`、`RocketDryMass`、`RocketEngineEfficiency`、`RocketFuelType`；缺 `RocketRemainingFuel` 时回落到 `RocketFuelCapacity`，缺 `RocketCountdownTicks` 时回落到 `200`，读取服务端侧会移除持久化数据键 `CTNHAstralRocket` 并恢复 `setRunning(true)`。
- **火箭同步字段**：`DATA_MOTION` / `DATA_ASSEMBLED` / `DATA_LAUNCHING` / `DATA_LAUNCH_TICKS` / `DATA_COUNTDOWN_TICKS` / `DATA_LANDING` 是客户端唯一数据来源；`setRocketStats` / `setRocketLaunchState` / `setContraptionMotion` 的服务端分支才赋值。`onSyncedDataUpdated` 在客户端把 `DATA_MOTION` 回灌到 `setContraptionMotion`。
- **客户端插值**：`lerpTo(x, y, z, yRot, xRot, lerpSteps, teleport)` 在 `teleport` 或 `lerpSteps <= 0` 时直接落位，否则缓存目标并在 `tickLerpMovement()` 中按 `1 / lerpSteps` 逐步逼近位置与朝向。
- **燃料归属与加注**：火箭实体的 `rocketRemainingFuel` / `rocketFuelTypeId` / `rocketDryMassKg` / `rocketEngineEfficiency` 是唯一权威值；`setRocketStats` 只写实体，`acceptRocketFuel` / `fillRocketFuel` / `drainRocketFuel` / `requiredFuelMb` 由实体校验燃料类型与预算。空罐加注会锁定燃料类型，之后只接受同一种流体。组装平台、输入仓与燃料界面都通过实体方法读写燃料。
- **组装平台持久化**：`RocketAssemblyPlatformMachine` 用 LDLib `@Persisted` 托管字段 `rocketThrust`(`RocketThrust`)、`rocketFuelCapacity`(`RocketFuelCapacity`)、`rocketRemainingFuel`(`RocketRemainingFuel`)、`rocketFuelName`(`RocketFuelName`)、`rocketFuelMassKg`(`RocketFuelMass`)、`rocketDeltaVBudget`(`RocketDeltaV`)、`rocketFuelTier`(`RocketFuelTier`)、`launching`(`RocketLaunching`)、`launchTicks`(`RocketLaunchTicks`)，值变化自动驱动 dirty 与保存，无需手动 `markDirty()`；`loadCustomPersistedData` 在缺 `RocketRemainingFuel` 时把燃料补满。平台字段只镜像火箭实体的结构 / 燃料统计。
- **组装与发射**：组装从 `collectRocketBlocksForAssembly()` 出发，种子是 Create 座位 tag（`CREATE_SEATS` 或 `create:*_seat` 方块）；`inspectRocket(...)` 按 `CARocketBlocks.getStats(block)` 累加推力与容量、按 `dryMassKg` 累加干重（未登记部件按 `RocketPhysics.STRUCTURE_MASS_PER_BLOCK_KG = 150` kg/方块）、按推力加权算发动机效率，储罐内混装不同燃料或非火箭燃料时拒绝组装；`RocketFuelTankBlockEntity.drainAll(...)` 先把储罐燃料并入火箭实体，再移除方块。发射由乘员跳跃触发（`ServerGamePacketListenerImplMixin` → `RocketContraptionEntity.handlePassengerJump` → `requestLaunch`），要求 `rocketThrust > 0` 且 `rocketFuelCapacity > 0`，按出发天体升空段 Δv（`RocketPhysics.ascentDeltaV`）经 `requiredFuelMb` 预算并在点火时一次性扣除燃料，不足则提示 `insufficientFuel` 并拒绝；随后进入 `CASpaceConstants.LAUNCH_COUNTDOWN = 200` tick 倒计时，倒计时后加速度 `min(0.18, (0.025 + thrust / 140000) × min(1, poweredTicks / 120))`，纵向速度上限 `1.8`，横向速度乘 `0.88`。高度达到 `CASpaceConstants.ORBIT_ALTITUDE = 1000` 时对每位乘客调用 `CelestialTravelHandler.openScreen(player, fromBodyId, getUUID())` 并复位发射态。平台在火箭停靠时通过 `transferHatchFuelToRocket` 把 `IO.IN` 流体输入仓里的火箭燃料自动灌进火箭实体（不碰输出仓），拆解时 `disassembleWithFuelRestore` 把剩余燃料按位置灌回重建出的储罐。
- **跨维度转移**：`RocketDimensionTravelHandler` 在 `EntityTravelToDimensionEvent` 中按玩家 UUID 记录 `PendingTransfer`（火箭实例 + contraption NBT 快照 + `RocketState` + 座位），先 `player.stopRiding()`；`RocketState` 捕获推力 / 燃料容量 / 剩余燃料 / 干重 / 发动机效率 / 燃料类型 id / 发射态；到达后在 `PlayerChangedDimensionEvent` 中用 `AllBlocks.ANDESITE_CASING` 铺半径 4 的着陆平台，把火箭放到 `min(padY + 1 + 128, maxBuildHeight - 4)` 并 `beginLanding(pad)`，`mountAtSeat` 失败时 `ejectPassengers()`。`changeDimension` 未返回火箭时用快照 `Contraption.fromNBT` 重建，再 `RocketState.apply(rocket)` 回填结构、推力 / 燃料与发射态。
- **星图选点**：`CelestialTravelHandler.openScreen(player, fromBodyId, rocketId)` 记录会话（`originDimension`、`fromBodyId`、`rocketId`），`sendDestinations(...)` 为每个可旅行目标计算 `requiredFuelMb(transferDeltaV(origin, target), landingDeltaV(target))`（本星球为 0）并发送 `S2COpenCelestialScreenPacket(fromBodyId, remainingFuel, costs, false)`；`travel(player, bodyId)` 校验会话仍在出发维度、玩家仍乘坐同一枚火箭、目标可旅行，本星球调用 `RocketDimensionTravelHandler.landOnCurrentPlanet(player, rocket)`，其余目标按转移 + 降落段燃料需求扣除燃料（不足提示 `insufficientTransferFuel` 并重发目标列表），用 `IN_FLIGHT` 防重入，再 `player.changeDimension(destination, CelestialEntityTeleporter.of(target))`；失败时恢复燃料并释放 `IN_FLIGHT`，成功时发送 `completed=true`。`PlayerChangedDimensionEvent` / `PlayerLoggedOutEvent` 清理会话。
- **传送落点**：`CelestialEntityTeleporter` 委托天体的 `CelestialTeleporter`，异常时回落到 `CelestialTeleportTargets.clampY(level, seaLevel + 32)`；`CelestialTeleportTargets.surface(...)` 先同步加载区块再按 `MOTION_BLOCKING_NO_LEAVES` 取地表。
- **降落**：`beginLanding` 后服务端每 tick 以 `LANDING_MAX_SPEED = 1.2` 为上限、`LANDING_ACCELERATION = 0.04` 加速下降，到达 `padY + 1` 归零并结束降落。
- **网络通道**：`CANetwork.CHANNEL` 的协议版本为 `"3"`，按注册顺序分配 `S2COpenCelestialScreenPacket`、`C2STeleportToBodyPacket`、`C2SRequestTemperaturePacket`（`PLAY_TO_SERVER`）、`S2CTemperaturePacket`（`PLAY_TO_CLIENT`）；`S2COpenCelestialScreenPacket` 携带 `fromBodyId`、`availableFuel`、`fuelCosts` 与 `completed`。温度请求只允许查询玩家 64 格内已加载区块，每游戏刻段（`gameTime / 20`）最多 16 次。
- **医疗条件桥**：`MedicalConditionEventHandler` 单向依赖环境层与 GT `IMedicalConditionTracker`；阈值为 `LOW_PRESSURE_THRESHOLD = 0.0618F`、`BREATHABLE_OXYGEN = 0.16F`、`SEVERE_HYPOXIA_OXYGEN = 0.12F`，缺氧毛速率 +2/s，节拍 `DAMAGE_INTERVAL = 40`；`GT hazardsEnabled=false` 时整体关停。装备侧的热 / 冷防护通过 `PlayerThermalProtectionEvent` 追加，不在环境快照里改写。
- **背景辐射接入**：`MedicalConditionEventHandler` 不直接推进辐射医疗条件；`AstralRadiationBackground.register()` 在 `CommonProxy.init()` 中、`CAEnvironments.init()` 之后以 `PRIORITY = 100` 调 `CTNHRadiation.registerBackground(...)`，把 `PlanetEnvironmentService.getEnvironment(level, pos).get(CAEnvironments.RADIATION).rate()` 按 `SV_PER_HOUR_PER_RAD = 2.88` 换算成 Sv/h。环境辐射为 0 时返回 `null`（让引擎默认本底生效）；辐射大于 0 且头顶有非空气方块（`Heightmap.Types.WORLD_SURFACE` 高于 `pos.getY() + 1`）时返回 `0.0`，遮挡星球本底。

## TRAIT OWNERSHIP
`OxygenEnricherMachine` 内联 `OxygenEnricherRecipeLogic extends RecipeLogic`。约束以 `ctnh-docs/references/_architecture/AGENTS.md` 为准，本域重点：

- 环境状态（`common/environment/`）的所有权归 `PlanetEnvironmentService` 的维度区表；机器只提交 `EnvironmentEmission`，不在机器侧二次缓存快照。
- 需要客户端读取的环境状态走 `S2CTemperaturePacket` + `client/ClientEnvironmentTemperature`，不要为 HUD 另开一条 NBT 通道。
- `OxygenEnricherRecipeLogic` 只做结果判定：`matchRecipe` 检查进口仓是否为氧气，失败返回 `ActionResult.fail(NO_OXYGEN_INPUT, null, IO.IN)`，`findAndHandleRecipe` 在无配方且无失败原因时 `setWaiting(NO_OXYGEN_INPUT)`；`RecipeLogic` 不做 capability 类型判断。
- 供氧分发状态归 `PlanetEnvironmentService` 的区表，随 `onLoad` / `onUnload` / `onMachineRemoved` 生命周期续期与撤销，不要放进取能逻辑。
- 火箭燃料的权威值归 `RocketContraptionEntity`（剩余燃料 / 燃料类型 / 干重 / 发动机效率）；`RocketAssemblyPlatformMachine` 的 `@Persisted` 燃料与结构字段只是界面与存档镜像，实际加注与消耗必须经实体方法。
- 太空辐射本底归 `AstralRadiationBackground` 注册的放射引擎 provider；`PlanetEnvironmentService` 只负责给出该位置的 `Radiation.rate()`，医疗条件桥不重复折算剂量。

## ANTI-PATTERNS
- 绕过 `CommonProxy` 的注册顺序自建初始化路径。
- 在 `RocketDimensionTravelHandler` 里用组装平台控制器定位火箭；转移只用火箭实体实例与 `RocketState` 捕获 / 回填。
- 把火箭转移状态写回 `CTNHAstralRocket` 持久化数据键；实体 NBT 字段才是权威来源。
- 对 `RocketAssemblyPlatformMachine` 的 `@Persisted` 火箭字段调用 `markDirty()`。
- 在平台或燃料界面另存一份燃料权威值，绕过 `RocketContraptionEntity` 的 `requiredFuelMb` / `fillRocketFuel` / `drainRocketFuel`。
- 把 `CASpaceTiers` 的 tier 当作目的地放行条件；可达性只由 Δv 需求与燃料预算决定。
- 在 `RocketFuelTankBlockEntity` 之外直接操作内部 `FluidTank` 或忽略 `setChanged()`。
- 在 `MedicalConditionEventHandler` 中直接推进辐射医疗条件；辐射统一走 `AstralRadiationBackground` 注册的本底 provider。
- 在 `common/` 内用物品 / 方块 ID 字符串反查注册对象，而非 `CABlocks.*` / `CAItems.*` / `CAMaterials.*` 等静态对象。
- 在机器侧直接改环境基准或缓存环境快照；来源只提交增量，合成只经 `PlanetEnvironmentService`。
- 在服务端线程之外读写 `PlanetReserves` 的 SavedData；储量登记与开采一律走 `record` / `mine`。
- 绕过 `PlanetReserves.ready` 开采未探明完整的矿藏，或在 `PlanetReserves` 外直接改写矿藏权重 / `spent`。
- 在 `MoonVein` 中缓存 `OreKind.material()` 结果，或用字符串 ID 反查 GT 材料而不用 `OreKind.material()` / `AstralOreItems`。
- 在 `FMLLoadCompleteEvent` 之后注册 `EnvironmentType` 或静态群系修饰。
- 在服务端分支之外调用 `setRocketStats` / `setRocketLaunchState`。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/common` 及其子包。

## READ WHEN
- 修改 Astral 启动、附魔、火箭、供氧系统或方块实现。
- 修改火箭跨维度转移的状态持久化、座位映射、落点或降落行为。
- 修改火箭燃料储罐、燃料加注界面、燃料类型表或 Δv / 燃料消耗模型。
- 修改环境类型、环境合成顺序、排放生命周期、医疗条件阈值或背景辐射接入。
- 新增网络包或天体传送路径。
- 修改月球矿脉、基岩矿储量账本、勘探仪或基岩矿机。

## SOURCE OF TRUTH
- `common/CommonProxy.java` 与 `CTNHAstral.java`。
- 月球矿脉与储量：`common/ore/{MoonVein, OreGrade, OreKind, PlanetReserves, PlanetMiningTools}.java`；矿脉布局与矿化在 `data/worldgen/ore/*`。
- 火箭转移与降落：`common/event/{RocketDimensionTravelHandler, CelestialTravelHandler}.java`, `common/entity/RocketContraptionEntity.java`, `common/machine/multiblock/RocketAssemblyPlatformMachine.java`。
- 火箭燃料：`common/space/{RocketPhysics, RocketFuelTypes, CASpaceTiers}.java`, `common/rocket/RocketFuelHandler.java`, `common/block/RocketFuelTankBlock.java`, `common/blockentity/RocketFuelTankBlockEntity.java`, `common/menu/RocketFuelMenu.java`。
- 环境系统：`common/environment/**` 与 `registry/CAEnvironments.java`。
- 辐射接入：`common/medical/AstralRadiationBackground.java`。
- 氧气消费：`common/recipe/OxygenCondition.java`, `common/oxygen/OxygenMachineRules.java`。

## WORKFLOW
1. 新增钩子前先核对 `CommonProxy.init()` / `commonSetup` / `loadComplete` 的顺序与依赖。
2. 火箭相关改动把 `RocketDimensionTravelHandler` 的捕获 / 回填、`RocketContraptionEntity` 的 NBT 读写与燃料预算放在一起追。
3. 环境相关改动同时检查 `EnvironmentType` 冻结时机与 `PlanetEnvironmentService` 的增量合成。
4. 跑 `:modules:CTNH-Astral:build`；火箭、燃料、供氧与环境行为必须进 `runClient` 验证。
