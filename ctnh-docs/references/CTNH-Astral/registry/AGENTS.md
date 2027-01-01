# CTNH-ASTRAL REGISTRY DOMAIN

## OVERVIEW
Astral 的注册面（23 个 Java 文件）：方块（星界 / 月球 / 火星世界生成方块、月球矿脉矿块与火箭部件、火箭燃料储罐）、物品（含粗矿物品与矿机 / 勘探仪）、方块实体、菜单、单方块机器与多方块、环境类型与维度登记、火箭实体类型、音效与音乐、配方类型 / 条件 / 修饰符、创造模式标签页。

## STRUCTURE
```text
registry/                                 # 共 23 个 Java 文件
├── CABlocks.java, CAItems.java, CTNHBlockInfo.java, CACreativeModeTabs.java
├── CAEnvironments.java
├── CAMachines.java, CAMenus.java, CAMultiblocks.java
├── CARocketBlockEntities.java, CARocketBlocks.java, CARocketEntityTypes.java
├── CARecipeTypes.java, CARecipeConditions.java, CARecipeModifiers.java
├── CARegistrate.java
├── sound/     (3)  CAMusics, CASoundDefinitionsProvider, CASoundEvents
└── worldgen/  (5)  AstralBlocks, AstralOreBlocks, AstralOreItems, MarsBlocks, MoonBlocks
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Registrate 根 | `registry/CARegistrate.java`（继承 CTNH-Lib `CNRegistrate`，提供 `movingEntity(...)`） |
| 方块构建辅助 | `registry/CABlocks.java`（`createStoneLikeBlock` / `createLogLikeBlock` / `createSandLikeBlock` / `createFlowerBlock` / `createTallGrassBlock` / `createDoublePlantBlock`） |
| 星界方块 | `registry/worldgen/AstralBlocks.java`（`ASTRAL_LOG`, `ASTRAL_STONE`, `ASTRAL_COBBLESTONE`, `ASTRAL_SAND`, `ASTRAL_SAPLING`, `BLUE_FLOWER`, `PINK_FLOWER`, `ASTRAL_GRASS`, `ASTRAL_TALL_GRASS`；`ASTRAL_DIRT` / `ASTRAL_GRASS_BLOCK` 字段在此声明） |
| 月球方块 | `registry/worldgen/MoonBlocks.java`（地质冰块与斜长岩、玄武岩系列 `MOON_BASALT` / `MOON_VESICULAR_BASALT` / `MOON_FRACTURED_BASALT` / `MOON_COOLED_BASALT` / `MOON_THERMAL_BASALT` / `DEEP_MOON_BASALT` / `DEEP_MOON_VESICULAR_BASALT` / `DEEP_MOON_FRACTURED_BASALT`（`MOON_THERMAL_BASALT` 为 `MagmaBlock`，lightLevel 3；玄武岩方块 blockstate 四向旋转）、`MOON_SAND` / `MOONLIGHT_SAND` / `LUMINOUS_MOON_SAND`、`MOONLIGHT_CRYSTAL` / `LAYERED_MOONLIGHT_CRYSTAL`、硅晶系列 `IRIDESCENT_SILICON_CRYSTAL` / `SILICON_CRUST` / `SILICON_GRAVEL` / `SILICON_BRECCIA` / `BUDDING_SILICON_CRYSTAL` / 三档硅晶芽 / `SILICON_CRYSTAL`） |
| 火星方块 | `registry/worldgen/MarsBlocks.java`（火星岩 / 风化层 / 苔藓 / 干冰 / 玄武岩、星门框架 / 柱 / 核心 / 折光棱镜、遗迹机器、火星橡木系列） |
| 额外泥土与草方块 | `registry/CTNHBlockInfo.java`（静态块给 `AstralBlocks.ASTRAL_DIRT`、`AstralBlocks.ASTRAL_GRASS_BLOCK` 赋值，掉落走 `api/loot/LootBuilder`） |
| 矿脉矿块 | `registry/worldgen/AstralOreBlocks.java`（`OreKind × OreGrade` 的带 `HOST` 状态矿块；`Host` 枚举的 `HOST` 宿主含月球 / 火星 / 星界母岩与 `astral_cobblestone`、`astral_stone`、`black_basalt`、`deep_moon_basalt`、`deep_moon_fractured_basalt` 等 21 种；按 `MoonVein` 的基岩矿块与 `depleted` 变体；`oreStack` / `legacyBedrock` / `normalizeScan`） |
| 粗矿物品 | `registry/worldgen/AstralOreItems.java`（`poorRaw` / `richRaw` `TagPrefix`；`raw` / `crushed` / `product`；`MissingMappingsEvent` 重映射） |
| 勘探仪与基岩矿机物品 | `common/ore/PlanetMiningTools.java`（`PROSPECTOR`, `DRILL_I`～`DRILL_IV`，由 `registerTagPrefixes` 中的 `PlanetMiningTools.init()` 注册） |
| 物品 | `registry/CAItems.java`（辅助方法；`init()` 未注册任何物品，注册内容全为注释；实际物品注册在 `AstralOreItems`、`PlanetMiningTools` 与各机器 / 火箭类） |
| 环境类型与维度登记 | `registry/CAEnvironments.java`（`ATMOSPHERE` / `TEMPERATURE` / `CORROSION` / `RADIATION`，气体标识 `OXYGEN` / `NITROGEN` / `CARBON_DIOXIDE`，`registerDimension` / `registerBiomeModifier` / `registerClimateSource` / `registerBlockTemperature`） |
| 单方块机器 | `registry/CAMachines.java`（`OXYGEN_ENRICHER`，MV / HV / EV 三档） |
| 多方块 | `registry/CAMultiblocks.java`（`ROCKET_ASSEMBLY_PLATFORM`，9 宽 × 7 高 × 11 深图案，外壳 `AllBlocks.ANDESITE_CASING`，框架 `GTMaterials.StainlessSteel`） |
| 火箭部件与燃料储罐 | `registry/CARocketBlocks.java`（`BASIC_ROCKET_THRUSTER` 推力 1200、干重 2500 kg、效率 0.30；`HV_ROCKET_FUEL_TANK` 容量 8000 mB、干重 300 kg；`EV_ROCKET_FUEL_TANK` 容量 16000 mB、干重 450 kg；`RocketPartStats(thrust, fuelCapacity, dryMassKg, engineEfficiency)` 映射供组装平台累加） |
| 火箭燃料储罐方块实体 | `registry/CARocketBlockEntities.java`（`ROCKET_FUEL_TANK`，注册 id `hv_rocket_fuel_tank`，`validBlock` 同时绑定 `CARocketBlocks.HV_ROCKET_FUEL_TANK` 与 `CARocketBlocks.EV_ROCKET_FUEL_TANK`） |
| 火箭燃料菜单 | `registry/CAMenus.java`（`ROCKET_FUEL` → `RocketFuelMenu` / `RocketFuelScreen`） |
| 火箭实体类型 | `registry/CARocketEntityTypes.java`（`ROCKET_CONTRAPTION`，`SimpleContraptionEntityRenderer` + `ContraptionVisual`） |
| 配方类型 | `registry/CARecipeTypes.java`（`ROCKET_ASSEMBLY_PLATFORM_RECIPE`, `OXYGEN_ENRICHER_RECIPES`） |
| 配方条件 | `registry/CARecipeConditions.java`（`OXYGEN` → `OxygenCondition`） |
| 配方修饰符 | `registry/CARecipeModifiers.java`（`environmentRequirements(...)`，按条件类型去重后追加） |
| 创造模式标签页 | `registry/CACreativeModeTabs.java`（`MACHINE`，图标 `AstralBlocks.ASTRAL_STONE`） |
| 音效 | `registry/sound/CASoundEvents.java`（`AMBIENT_ASTRAL`）、`CAMusics.java`（`ASTRAL_BGM`）、`CASoundDefinitionsProvider.java` |

## CONVENTIONS
- 注册类沿用 `CA` 前缀；创造模式标签页在 `CABlocks` / `CAMachines` / `CAMultiblocks` 的静态块里通过 `REGISTRATE.creativeModeTab(() -> CACreativeModeTabs.MACHINE)` 绑定。
- **初始化入口分层**：`CTNHAstralGTAddon.registerTagPrefixes()` 依次调用 `CABlocks.init()`（内部 `AstralBlocks.init()` → `MarsBlocks.init()` → `MoonBlocks.init()` → `CARocketBlocks.init()`（内部调用 `CARocketBlockEntities.init()`））、`CAItems.init()`、`AstralOreItems.init()`、`AstralOreBlocks.init()`、`PlanetMiningTools.init()`、`CTNHBlockInfo.init()`、`CATagPrefixes.init()`；`registerElements()` 调 `CAElements.init()`；`addRecipes()` 调 `CARecipes.init(provider)`。其余注册走 `CommonProxy.init()`（环境、背景辐射、网络、音效、附魔、医疗条件、伤害类型、创造标签、世界生成、实体类型、菜单）与 `CommonProxy.registerMachines(...)`（`CAMachines.init()` → `CAMultiblocks.init()`）；`CommonProxy.registerMaterials(MaterialEvent)` 调 `CAMaterials.init()` → `GTMateralAdjust.init()` → `RocketFuelTypes.init()`。
- **`CTNHBlockInfo` 的赋值职责**：`ASTRAL_DIRT` / `ASTRAL_GRASS_BLOCK` 在 `AstralBlocks` 中只声明字段，实际创建在 `CTNHBlockInfo` 的静态块里完成，因此 `CTNHBlockInfo.init()` 必须排在 `CABlocks.init()` 与 `AstralOreBlocks.init()` 之后、`CATagPrefixes.init()` 之前（`AstralBlocks.ASTRAL_STONE` 是矿脉 prefix 的基块）。
- **矿块与粗矿注册**：`AstralOreBlocks.init()` 为每个 `OreKind` 注册 `POOR` / `NORMAL` / `RICH` 带 `HOST` 状态的 hosted 矿块（打 `BlockTags.MINEABLE_WITH_PICKAXE` 与 `Tags.Blocks.ORES`，掉落 `AstralOreItems.raw(kind, grade)`）；`OreKind.hasLegacyBedrock()` 的 8 种矿物按 `OreGrade` 另注册不带矿脉前缀的单矿 `BEDROCK` / `DEPLETED` 矿块；每条 `MoonVein` 按其 `minerals` 逐种注册带 `vein.id` 前缀的 `BEDROCK` 矿块，并以 `minerals.get(0)` 注册 `vein.id + "_depleted_bedrock"`（`Blocks.BEDROCK` 属性、`noLootTable`、`PushReaction.BLOCK`，模型用 `block/bedrock` 母岩贴图与 `block/ore/{bedrock,depleted}/` 叠加层）。矿块模型以 `assets/ctnhastral/models/block/planetary_ore.json` 为父模板，hosted 矿块用 `Host` 的母岩贴图与 `kind.material().getMaterialIconSet()` 选择 `block/ore/`、`block/ore/fine/`、`block/ore/quartz/` 叠加层，物品模型带 `material().getLayerARGB(0)` tint；`init()` 同时以 `vein.english` / `vein.chinese` 写入 `vein.ctnhastral.<vein.id>` 语言条目。`AstralOreItems` 以 GT `TagPrefix` 生成 `poor_raw_%s` / `rich_raw_%s` 物品（`hasOreProperty` 条件），`raw(material, grade)` / `crushed(material, grade)` / `product(kind, grade, stage)` 供矿块掉落、钻机与研磨配方共享。
- **战利品表**：需要精准采集派发的方块用 `api/loot/LootBuilder.createSingleItemTableWithSilkTouch(block, itemLike)`（`AstralBlocks` / `MoonBlocks` / `CTNHBlockInfo`）；普通方块用 `RegistrateBlockLootTables::dropSelf`；矿块例外，`AstralOreBlocks` 为 hosted 矿块写入直接掉落 `AstralOreItems.raw(kind, grade)` 的 `LootTable`，基岩矿块 `noLootTable`。
- **机器绑定配方类型的时机**：`CAMultiblocks` 的 `ROCKET_ASSEMBLY_PLATFORM` 与 `CAMachines` 的 `OXYGEN_ENRICHER` 都直接引用 `CARecipeTypes` 常量，改动配方类型 id 会同时影响注册与配方生成。
- **火箭部件元数据**：`CARocketBlocks` 在 `STATS` 里按 `CTNHAstral.id(name)` 存 `RocketPartStats(thrust, fuelCapacity, dryMassKg, engineEfficiency)`；组装平台通过 `getStats(block)`（内部 `BuiltInRegistries.BLOCK.getKey(block)` 反查键）读取，新增部件必须走 `registerThruster(...)` / `registerFuelTank(...)` → `registerRocketPart(...)` 才能进入统计。
- **燃料储罐注册**：`registerFuelTank(name, cnName, capacity, dryMassKg)` 创建 `RocketFuelTankBlock` 并把物品形态指定为 `RocketFuelTankItem`（保存罐内流体 NBT），掉落实走 `RegistrateBlockLootTables::dropSelf`、`BlockTags.MINEABLE_WITH_PICKAXE`；两种储罐共用 `assets/ctnhastral/models/block/rocket_fuel_tank/hv_rocket_fuel_tank.json` 与同一个方块实体类型 `CARocketBlockEntities.ROCKET_FUEL_TANK`，容量在方块实体构造时按 `CARocketBlocks.getStats(state.getBlock()).fuelCapacity()` 决定。
- **环境登记时机**：`CAEnvironments.init()` 由 `CommonProxy.init()` 调用，内部依次登记 fallback、`CACelestialBodies.all()` 的天体维度、`Level.NETHER` / `Level.END`、`SolarSystemEnvironments.BIOME_MODIFIERS` 与 `VanillaEnvironments.BLOCK_TEMPERATURE_SOURCES`；所有登记入口都先调 `EnvironmentType.requireRegistrationOpen()`，重复键直接抛异常。
- **配方条件组合**：`CARecipeModifiers.environmentRequirements(...)` 每次应用都新建条件实例，只追加配方中尚不存在的同类型条件，不按机器或配方类型推断需求。
- **音效注册两段式**：`CASoundEvents.SOUND_EVENTS` 是 `DeferredRegister<SoundEvent>`，在 `CommonProxy.init()` 里 `register(eventBus)`；`CASoundDefinitionsProvider` 在 `gatherData` 的客户端分支产出 `sounds.json`。

## ANTI-PATTERNS
- 同一个条目同时从 `registry/` 和 `CommonProxy` 两处注册。
- 在 `common/machine/**` 内直接注册方块 / 物品 / 机器，绕过 `registry/**`。
- 引用物品 / 方块用 `ResourceLocation` 字符串 + `ForgeRegistries` 查找，而非 `CABlocks.*` / `CAItems.*` / `CAMaterials.*` 静态对象。
- 新增火箭部件时绕过 `registerRocketPart`，导致 `CARocketBlocks.STATS` 缺失、推力与燃料统计为 0。
- 给燃料储罐使用普通 `BlockItem` 而不是 `RocketFuelTankItem`，导致拆下再放置时丢失罐内燃料 NBT。
- 在 `CATagPrefixes.init()` 之前引用矿脉 prefix，或让 `AstralBlocks.ASTRAL_STONE` 早于 `CABlocks.init()` 求值。
- 改动 `ASTRAL_DIRT` / `ASTRAL_GRASS_BLOCK` 的创建位置后不检查 `CTNHBlockInfo.init()` 在 GT addon 钩子里的次序。
- 在 `CAEnvironments` 里重复登记同一维度 / 群系 / 气候源 / 方块温度源（会抛 `IllegalArgumentException`）。
- 为 `AstralOreBlocks` 的矿块手写 blockstate / 模型 / 掉落表，绕过其 `register` 中的 `HOST` 状态与 `planetary_ore` 模板。
- 在 `AstralOreItems` 之外为粗矿物品另建 `TagPrefix` 或手写 lang；粗矿前缀与 `poor_raw_%s` / `rich_raw_%s` 本地化统一在 `AstralOreItems`。
- 绕过 `AstralOreBlocks.normalizeScan` 让分级矿块 ID 直接出现在 GTM 标准矿脉视图。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/registry` 及其子包。

## READ WHEN
- 新增或修改 Astral 方块、矿块、粗矿物品、物品、方块实体、菜单、机器、多方块、火箭部件、燃料储罐、实体类型、音效或环境登记。
- 新增配方类型、条件或修饰符。
- 调整 `AstralOreBlocks` / `AstralOreItems` 的矿块状态、掉落或粗矿前缀。

## SOURCE OF TRUTH
- `registry/CARegistrate.java` 与 `CTNHAstralGTAddon.java` / `CommonProxy.init()` 的钩子顺序。
- 环境登记集合：`registry/CAEnvironments.java`。
- 火箭部件统计：`registry/CARocketBlocks.java` 的 `STATS` 与 `RocketPartStats`。
- 矿块与粗矿：`registry/worldgen/{AstralOreBlocks, AstralOreItems}.java`；矿机与勘探仪物品：`common/ore/PlanetMiningTools.java`。

## WORKFLOW
1. 先确定条目属于哪个注册类分组（世界生成方块 / 火箭部件 / 燃料储罐 / 菜单 / 机器 / 音效 / 环境 ...）。
2. 核对 GT addon 钩子顺序与世界生成方块的初始化依赖。
3. 跑 `:modules:CTNH-Astral:build`；新增注册对象进 `runClient` 检查是否出现在创造栏与对应界面。
