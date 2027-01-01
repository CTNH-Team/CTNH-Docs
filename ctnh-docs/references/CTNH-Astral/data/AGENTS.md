# CTNH-ASTRAL DATA DOMAIN

## OVERVIEW
Astral 的数据注册与数据生成（59 个 Java 文件）：材料、元素、tag prefix、GT 配方（含粗矿研磨与矿机 / 勘探仪配方）、附魔、医疗条件与伤害类型、火箭燃料等级标签、语言，以及集中式世界生成（键表、注册装配、各世界数值预设、地形、群系、地物、结构、月球矿脉布局与矿化）。

## STRUCTURE
```text
data/                                    # 共 59 个 Java 文件
├── AstralOreRecipes.java, CADamageTypeTagsProvider.java, CADamageTypes.java, CAElements.java,
│   CAEnchantments.java, CAMaterials.java, CAMedicalConditions.java, CARecipes.java,
│   CATagPrefixes.java, GTMateralAdjust.java
├── environment/  (3)   AstralEnvironments, SolarSystemEnvironments, VanillaEnvironments
├── lang/         (2)   ChineseLangHandler, EnglishLangHandler
├── tags/         (2)   CABiomeTagsProvider, CAFluidTagsProvider
└── worldgen/     (42)  根 2：CAWorldgen, WorldgenKeys
    ├── biome/    (3)   MoonBiomeSource, ParameterOverlayRegion, WorldgenBiomes
    ├── feature/  (8)   AcidPoolFeature, MarsDeadVolcanoFeature, MoonCraterFeature, MoonCraterLayout,
    │                   MoonCraterShape, MoonSiliconFeature, MoonWastelandRocksFeature,
    │                   MoonlightDesertFeature
    ├── ore/      (2)   PlanetOres, PlanetVeinLayout
    ├── preset/   (6)   AstralWorldgen, MarsWorldgen, MoonWorldgen, PlanetTerrain, VanillaWorldgen,
    │                   VenusWorldgen
    ├── structure/ (9)  AstralMeteor{Placer,Structure,StructurePiece},
    │                   Mars{ResearchGraveyard,StargateRuins}Structure(+Piece),
    │                   MoonAbandonedOutpostStructure, MoonSubsurfaceSeaStructure
    └── terrain/  (12)  LayeredFluidPicker, MoonBasaltPlateau, MoonCanyon{Layout,Terrain},
                        MoonGeologyTerrain, MoonHighlands, MoonIcefield, MoonLavaTubes,
                        MoonSiliconLandscape, MoonSubsurfaceSea, MoonSurfaceTransition, TerrainNoise
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 材料 | `data/CAMaterials.java`（天然岩石 `Moonstone` / `Marsstone` / `Venusstone` / `Mercurystone` / `Glaciostone` / `AstralStone`；月球矿物 `Zircon` / `MeteoricTroilite` / `Anorthite` / `Enstatite` / `Diopside` / `Spinel` / `Troilite` / `Kamacite` / `Taenite` / `LunarSiliconCrystal` / `Armalcolite` / `Tranquillityite` / `Changesite`；流体 / 材料 `Starlight` / `Starmetal` / `Seawater` / `MoonEnrichedBrine` / `Acid`） |
| 元素 | `data/CAElements.java`（`STARMETAL`，编号 120，符号 `St`） |
| 上游材料调整 | `data/GTMateralAdjust.java`（为 `GTMaterials.Ferrosilite` 与 `GTMaterials.PotassiumFeldspar` 设置 `PropertyKey.ORE`，给 `GTMaterials.Sulfur` 补带方块的液体属性） |
| 矿脉 tag prefix | `data/CATagPrefixes.java`（`oreAstralStone` + `init()` 内的 `oreMoonStone` / `oreVenusStone` / `oreMarsStone` / `oreMercuryStone` / `oreGlacioStone`） |
| 附魔注册 | `data/CAEnchantments.java`（`VACUUM_SEAL`），实现类在 `common/enchantment/VacuumSealEnchantment.java` |
| 医疗条件 | `data/CAMedicalConditions.java`（`HYPOXIA_MILD`, `HYPOXIA_SEVERE`, `HYPOTHERMIA`, `HYPERTHERMIA`） |
| 伤害类型 | `data/CADamageTypes.java`（`medical_condition/<name>` 键，`DamageScaling.NEVER` + `BYPASSES_ARMOR`） |
| 伤害类型标签生成 | `data/CADamageTypeTagsProvider.java`（把四个医疗伤害类型加入 `BYPASSES_ARMOR` 标签） |
| GT 配方 | `data/CARecipes.java`（`CARecipes.init(consumer)`） |
| 粗矿研磨配方 | `data/AstralOreRecipes.java`（`AstralOreItems.materials()` × `CUSTOM_GRADES` 的 `MACERATOR_RECIPES` 粗矿→粉碎矿，分类 `GTRecipeCategories.ORE_CRUSHING`） |
| 火箭燃料等级标签 | `data/tags/CAFluidTagsProvider.java`（经 `RocketFuelTypes.tierTag(...)` 输出 `ctnhastral:rocket_fuel/tier1` → `GTMaterials.RocketFuel`、`tier2` → `GTMaterials.CetaneBoostedDiesel`、`tier3` → `GTMaterials.Dimethylhydrazine`） |
| 维度环境数值 | `data/environment/{VanillaEnvironments, SolarSystemEnvironments, AstralEnvironments}.java` |
| 群系环境修饰表 | `data/environment/SolarSystemEnvironments.java` 的 `BIOME_MODIFIERS` |
| 语言 | `data/lang/`（星图与天体文案、月球群系名、`emi.ctnhastral.vein.*` 矿脉图文案）；`@Key` 注解的燃料界面 / 燃料储罐文案经语言处理器写入语言文件；矿脉名（`vein.ctnhastral.<vein.id>`）与矿机 / 勘探仪文案由 `AstralOreBlocks` / `PlanetMiningTools` 经 `REGISTRATE.addRawLang` 写入语言文件 |
| 生物群系 tag | `data/tags/CABiomeTagsProvider.java`（把 `WorldgenKeys.Biomes.ACID_VALLEY` 加入 `BiomeTags.IS_NETHER`） |
| 世界生成键表 | `data/worldgen/WorldgenKeys.java`（`Biomes`, `Dimensions`, `DimensionTypes`, `NoiseSettings`, `Noise`, `Density`, `ConfiguredFeatures`, `PlacedFeatures`, `Structures`, `BiomeTags`, `StructureSets`, `VanillaDensity`） |
| 世界生成注册与装配 | `data/worldgen/CAWorldgen.java`（`init(eventBus)`, `commonSetup()`, `addRegistries(...)`, `fluidPicker(...)`） |
| 生物群系 | `data/worldgen/preset/`（`MoonWorldgen.biomes`, `MarsWorldgen.biomes`, `AstralWorldgen.biomes`, `VanillaWorldgen.biomes`） |
| TerraBlender 区域 | `data/worldgen/preset/VanillaWorldgen.java`（`overworldRegion()` 权重 2 → `PLAGUE_WASTELAND`；`netherRegion()` 权重 5 → `ACID_VALLEY`），适配器 `data/worldgen/biome/ParameterOverlayRegion.java` |
| 地表规则 | `data/worldgen/preset/{VanillaWorldgen, AstralWorldgen, MarsWorldgen, MoonWorldgen}.surface()`（`MoonWorldgen` 含 `ctnhastral:moon_bedrock` 底层基岩梯度与玄武岩地表分层） |
| 噪声设置与密度函数 | `data/worldgen/preset/{MoonWorldgen, MarsWorldgen, AstralWorldgen, PlanetTerrain}.java` |
| 月球群系源 | `data/worldgen/biome/MoonBiomeSource.java`（`initialize` / `surfaceBiomes` / `canyons` / `craters` / `geology` / `silicon` / `surface` / `terrainFloor` / `seas` / `finishSurface` / `bindTerrainFluids`；`getNoiseBiome` 在玄武岩区管道体素返回 `MOON_LAVA_TUBES`） |
| 月球矿脉布局 | `data/worldgen/ore/PlanetVeinLayout.java`（`at` 深层站点、`shallowAt` 浅层 1 区块站点、`Site` 的 `centerY` / 品位壳层 / 基岩补丁与根系） |
| 月球矿脉矿化 | `data/worldgen/ore/PlanetOres.java`（`site` / `shallowSite` / `plan` / `mineralize` / `generate` / `upgradeBedrock` / `isMoon`） |
| 月球地形 | `data/worldgen/terrain/`（`MoonSubsurfaceSea`, `MoonCanyonTerrain`, `MoonGeologyTerrain`（`Configuration` / `Palette` / `MaterialSettings`）, `MoonBasaltPlateau`, `MoonLavaTubes`, `MoonHighlands`, `MoonIcefield`, `MoonSiliconLandscape`, `MoonSurfaceTransition`, `TerrainNoise`, `LayeredFluidPicker`） |
| 地物 | `data/worldgen/feature/`（`AcidPoolFeature`, `MarsDeadVolcanoFeature`, `MoonCraterFeature`, `MoonSiliconFeature`, `MoonWastelandRocksFeature`, `MoonlightDesertFeature`） |
| 结构 | `data/worldgen/structure/`（5 组结构 + 各自的 Piece / Placer） |

## CONVENTIONS
- **世界生成三层分工**：`WorldgenKeys` 只持有 `ResourceKey` / `TagKey` 身份，不含数值与注册副作用；`CAWorldgen` 负责 Forge `DeferredRegister` 与 `RegistrySetBuilder` 装配；`preset/` 的每个世界类按 `biomes` / `configuredFeatures` / `placedFeatures` / `noiseSettings` / `dimensionTypes` / `dimensions` / `structures` / `structureSets` 提供该世界数值。
- **注册表集合**：`CAWorldgen.addRegistries(...)` 依次挂 `BIOME`、`CONFIGURED_FEATURE`、`PLACED_FEATURE`、`DIMENSION_TYPE`、`LEVEL_STEM`、`NOISE_SETTINGS`、`STRUCTURE`、`STRUCTURE_SET`、`NOISE`、`DENSITY_FUNCTION`；`CommonProxy.gatherData()` 再追加 `DAMAGE_TYPE` → `CADamageTypes::bootstrap`。
- **Forge 注册项**：`CAWorldgen.init(eventBus)` 注册六个 `Feature`（`acid_pool`, `mars_dead_volcano`, `moon_crater`, `moonlight_desert`, `moon_wasteland_rocks`, `moon_silicon_landscape`）、`moon` 群系源编解码器、四个 `minecraft` 命名空间的结构类型与三个结构片段类型（`ctnh_meteor`, `ctnh_moon_abandoned_outpost`, `ctnh_mars_research_graveyard`, `ctnh_mars_stargate_ruins` / `ctnhastral_meteor`, `ctnhastral_mars_research_graveyard`, `ctnhastral_mars_stargate_ruins`），以及 `ctnhastral` 命名空间的 `moon_subsurface_sea` 结构类型与片段类型。
- **维度身份**：5 个维度为 `ctnhastral:astral_planet`、`astral_orbit`、`moon`、`mars`、`venus`，对应 `WorldgenKeys.Dimensions` / `WorldgenKeys.DimensionTypes` 同名键；`NoiseSettings` 另有 `orbit`。
- **材料集**：24 个材料在 `data/CAMaterials` 中声明；`StarsteelIcon`（`new MaterialIconSet("starsteel", METALLIC)`）对应静态模型 / 贴图资源 `assets/gtceu/models/item/material_sets/starsteel/**` 与 `assets/gtceu/textures/item/material_sets/starsteel/`；粗矿物品模型在 `assets/gtceu/models/item/material_sets/` 的 `poor_raw_ore` / `rich_raw_ore` 与 `assets/gtceu/models/item/` 的 `poor_raw_*` / `rich_raw_*`。`tagPrefixIgnore()` 把 `Moonstone` 的 `rock` 前缀与 `Marsstone` 的 `block` 前缀指到对应天然岩层方块。
- **矿脉 tag prefix**：`oreAstralStone` 在类初始化时经 `REGISTRATE.oreTagPrefix("astral_stone", ...)` 创建，基块由 supplier 延迟取 `AstralBlocks.ASTRAL_STONE`；其余 5 个在 `CATagPrefixes.init()` 中创建，随后统一 `addSecondaryMaterial(...)` 追加对应石粉。
- **GT 配方**：`CARecipes.init(consumer)` 经 `CTNHAstralGTAddon.addRecipes()` 调用，先调 `AstralOreRecipes.init(consumer)`（每材料 × `POOR` / `RICH` 的 `MACERATOR_RECIPES` 粗矿→粉碎矿，`ORE_CRUSHING` 分类）与 `PlanetMiningTools.addRecipes(consumer)`（`planetary_prospector` 与 `bedrock_drill_1`～`bedrock_drill_4` 的 `ASSEMBLER_RECIPES`），再产出 MV / HV / EV 三档供氧机的 `ASSEMBLER_RECIPES` 配方、`rocket_assemble` 火箭组装配方与 `oxygen_enrichment` 富集配方——这些均为运行时动态数据包，`runData` 不产 JSON。
- **月球矿脉世界生成**：`PlanetVeinLayout` 以世界坐标网格（`WINDOW = 4`, `STRIDE = 7`, `GAP = 2`, `SHIFT = 3`）生成 1～3 区块见方的深层 `Site`：`at` 先试基础网格，区块不在基础站点内时再试偏移 `SHIFT` 的第二网格，并要求其外扩 `GAP` 的角点不与基础网格站点相交；`shallowAt` 以 `GAP + 2` 步长与逐行随机偏移生成独立 1 区块浅层 `Site`（`shallow = true`、`hasBedrock = false`），仅当候选命中当前区块且 `unit(id + 1) < 0.8` 时返回。`Site.centerY(surface, bottom)` 令浅层位于地表下 5～15 格，深层取深度 `max(40, (surface - bottom) × (0.32 + 0.40 × unit))` 并下限 `bottom + 16`；`Site.sample` 在 `size × 8` 水平半径与 ±1.6 倍厚度的椭球内按噪声密度与壳层 `grade(d2)` 产出 `POOR` / `NORMAL` / `RICH`（`size = 3` 壳层内含 `RICH`，`size > 1` 内含 `NORMAL`），`Site.bedrock` 用两段噪声确定基岩补丁半径，`root` 把含基岩站点的矿体连到基岩补丁。`PlanetOres.plan` 以 `MoonBiomeSource.terrainFloor`（非 `MoonBiomeSource` 回落 `getBaseHeight`）取地表，浅层站点在 `MOON_SHADOW_ICEFIELD` 下扣 `geology().ice().settings().iceThickness()` 后经 `MoonVein.shallow(biome, site.id(), below)` 选脉（`below` 取浅层站点 `minChunk` 坐标处深层站点的脉），深层站点遇 `geology().tubeFloor(cx, cz)` 时把中心放到 `floor + 1`，再经 `MoonVein.choose(biome, site.id(), site.size())` 选脉。`PlanetOres.generate` 在 `applyBiomeDecoration` 后经 `ChunkGeneratorMixin.ctnhastral$mineralize` 调深层与浅层 `generateLayer`（浅层中心高于深层中心 24 格以上才叠加），`mineralize` 按 `AstralOreBlocks.ore(host, kind, grade)` 把可替换母岩替换为带 `HOST` 状态的矿块、以 `OreKind × 3` 品位计数调 `PlanetReserves.record`，并把基岩补丁处的 `Blocks.BEDROCK` 替换为 `AstralOreBlocks.bedrock(vein, site.id(), x, z)`；`PlanetOres.upgradeBedrock` 在 `ChunkEvent.Load` 把区块底层既有的单矿基岩标记经 `AstralOreBlocks.legacyBedrock` 替换为对应矿脉基岩矿块（枯竭标记经 `AstralOreBlocks.depleted` 转换）；`indicate` 以 60% 概率在装饰后的地表放置脉内第 1 或第 2 矿物的 `GTMaterialBlocks.SURFACE_ROCK_BLOCKS` 作矿化提示。
- **月球玄武岩与熔岩管道**：`MoonWorldgen.surface()` 在最低层经 `ctnhastral:moon_bedrock` 竖直梯度铺 `Blocks.BEDROCK`，`MOON_BASALT_PLATEAU` / `MOON_LAVA_TUBES` 群系按 `MoonBlocks.MOON_FRACTURED_BASALT` / `MOON_VESICULAR_BASALT` / `MOON_BASALT` / `DEEP_MOON_BASALT` 分层；`MoonGeologyTerrain` 在原生地表后、装饰前应用 `MoonLavaTubes`（`Site` 的腔室、分支与坍塌窗口）与 `MoonBasaltPlateau`（柱 / 流 / 裂隙起伏），两者采样只依赖种子与世界坐标；`MoonBiomeSource.getNoiseBiome` 在玄武岩区管道体素返回 `MOON_LAVA_TUBES` 群系，`findClosestBiome3d` 对 `MOON_LAVA_TUBES` 按站点中心线搜索。
- **矿块资源**：矿块模型以 `assets/ctnhastral/models/block/planetary_ore.json` 为父模板，由 `AstralOreBlocks` 生成 blockstates / 模型 / 掉落表与物品模型；贴图在 `assets/ctnhastral/textures/block/ore/`（`normal.png` / `poor.png` / `rich.png` / `bedrock.png` / `depleted.png` 与 `fine/`、`quartz/` 子目录）及母岩贴图目录 `textures/block/stones/`、`textures/block/moon/geology/`、`textures/block/mars/stone/`、`textures/block/mars/dirt/`、`textures/block/silicon_crystal/`；生成的矿块 blockstate 在 `assets/ctnhastral/blockstates/`，模型在 `assets/ctnhastral/models/block/ore/`（按 `overlay` 分 `normal/`、`poor/`、`rich/`、`bedrock/`、`depleted/`，材料图标集为 `FINE` / `QUARTZ` 时带 `fine/` / `quartz/` 前缀，文件名按母岩 / 基岩取值），hosted 矿块物品模型在 `assets/ctnhastral/models/item/`。
- **环境数据**：`data/environment/VanillaEnvironments` 提供 `OVERWORLD` / `NETHER` / `END` / `FALLBACK` 与 `BLOCK_TEMPERATURE_SOURCES`；`SolarSystemEnvironments` 提供 `SOL` / `MOON` / `MARS` / `VENUS` 与 `BIOME_MODIFIERS`；`AstralEnvironments` 提供 `PLANET` / `ORBIT`。数值只描述维度基准与增量，登记由 `registry/CAEnvironments` 完成。
- **燃料标签**：`CAFluidTagsProvider` 在 `gatherData` 的服务端分支注册，调用 `RocketFuelTypes.tierTag(...)` 为流体打 `ctnhastral:rocket_fuel/tierN` 标签，输出 `data/ctnhastral/tags/fluids/rocket_fuel/tier1.json` / `tier2.json` / `tier3.json`；`RocketFuelTypes.of(fluid)` 在内置表未命中时按标签等级取默认热值 / 密度。
- **伤害类型跨命名空间**：`CADamageTypes` 用 `simpleId("medical_condition/" + name)` 重建与 GT `MedicalCondition` 内建键一致的伤害类型，输出落在 `data/gtceu/damage_type/medical_condition/`；标签由 `CADamageTypeTagsProvider` 加入 `DamageTypeTags.BYPASSES_ARMOR`。
- **数据生成产物**：世界生成、伤害类型、标签经 `CommonProxy.gatherData()` 输出到 `src/generated/resources`；静态 `src/main/resources/data/ctnhastral/` 只含手写的 `biome/astral_meteor.json` 与 `tags/worldgen/biome/*.json`，另有 `data/minecraft/tags/worldgen/biome/stronghold_biased_to.json`。
- **动态注册不要靠 JSON 推断**：地物、结构、维度、噪声设置的实际注册由 `RegistrySetBuilder` 驱动，静态 JSON 缺失不代表世界生成缺失。
- **月球液体分层**：`LayeredFluidPicker` 以 `min(lavaLevel, seaLevel)` 为界，界下岩浆、界上海平面流体；`CAWorldgen.fluidPicker(...)` 只对 `LAVA_LEVELS`（`MOON`, `MARS`, `ASTRAL_PLANET`, `ORBIT`）返回 picker，其余返回 `null`。月球卤水由 `MoonSubsurfaceSea` 的调色板写入。

## ANTI-PATTERNS
- 只改一个世界生成注册表而不检查关联的 biome / feature / preset / noise / dimension 类。
- 在 `preset/` 或 `terrain/` 里直接构造注册键字符串，绕过 `WorldgenKeys`。
- 把维度类另起 `dimension/` 子包，破坏 `CAWorldgen.addRegistries(...)` 的装配路径。
- 在 `data/` 里直接用字符串 ID 拼方块 / 物品引用，而非 `CABlocks.*` / `CAMaterials.*` / `MoonBlocks.*` 静态对象。
- 期望 `runData` 产出 GT 配方 JSON 并据此验证配方。
- 新增矿脉前缀时遗漏 `addSecondaryMaterial(...)`，导致副产石粉缺失。
- 新增火箭燃料标签时只改运行时表而不补 `CAFluidTagsProvider`，导致 `runData` 不产出对应 `tags/fluids/rocket_fuel/tier1.json` / `tier2.json` / `tier3.json`。
- 在 `CAWorldgen.fluidPicker(...)` 里对未登记 `LAVA_LEVELS` 的噪声设置返回 picker，改写原版液体分层。
- 在 `PlanetOres` 之外向区块写入矿块或直接改 `PlanetReserves` 的 SavedData；矿化统一走 `PlanetOres.generate`。
- 在 `MoonWorldgen.surface()` / `MoonGeologyTerrain` 中混入 vanilla `Blocks.BASALT` / `Blocks.SMOOTH_BASALT` 而非 `MoonBlocks` 的玄武岩系列。
- 在 `MoonLavaTubes` / `MoonBasaltPlateau` 采样中引入区块加载顺序或共享随机流；采样只依赖世界坐标与种子。
- 调整矿脉时只改 `PlanetOres` 的矿化而不检查 `MoonVein` 的区域 / 组合映射与 `AstralOreBlocks` 的矿物与宿主方块映射。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/data` 及其子包。

## READ WHEN
- 新增星界材料、流体、元素、tag prefix、配方、燃料标签、环境定义、世界生成、维度或语言。
- 调整生物群系分布、地表规则、月球地形或维度噪声设置。
- 调整医疗条件、伤害类型或天体环境数值（含辐射）。
- 调整月球矿脉布局、矿化 / 基岩矿判定、玄武岩地貌、熔岩管道或粗矿研磨配方。

## SOURCE OF TRUTH
- `data/` 下的类与 `CommonProxy.gatherData()` 的引导。
- 世界生成键表：`data/worldgen/WorldgenKeys.java`；装配：`data/worldgen/CAWorldgen.java`。
- 月球矿脉：`data/worldgen/ore/{PlanetOres, PlanetVeinLayout}.java`、`data/AstralOreRecipes.java`。
- 月球玄武岩与管道地形：`data/worldgen/terrain/{MoonBasaltPlateau, MoonLavaTubes, MoonGeologyTerrain}.java`。
- 燃料等级标签：`data/tags/CAFluidTagsProvider.java`。

## WORKFLOW
1. 改动世界生成前先把键表、注册装配与对应 preset 当成一组通读。
2. 影响数据生成时跑 `:modules:CTNH-Astral:runData`；GT 配方用游戏内或 `ConfigHolder.dev.dumpRecipes` 验证。
3. 新增环境数值时同步检查 `registry/CAEnvironments.init()` 的登记集合与 `EnvironmentType` 冻结时机。
