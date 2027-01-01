# CTNH-ASTRAL MODULE

## OVERVIEW
CTNH-Astral 是 CTNH 的星界模块，包根 `com.ctnh.ctnhastral`，mod id `ctnhastral`，165 个 Java 文件。承载天体与星球内容：火箭组装 / 发射 / 星图选点 / 跨维度落地、火箭燃料储罐与燃料加注、按 Δv 计算的真实燃料消耗、月球与火星等自定义维度、类型化环境模型（气压 / 气体分压 / 温度 / 腐蚀 / 辐射）与背景辐射接入、月球矿脉与基岩矿储量（`MoonVein` / `OreKind` / `OreGrade`、`PlanetReserves` 账本、勘探仪与基岩矿机）、粗矿物品与分级研磨、GTCEu 材料与元素、真空密封附魔与医疗条件桥、TerraBlender 生物群系区域、天空行星渲染，以及集中式世界生成（生物群系 / 维度 / 密度函数 / 噪声设置 / 结构 / 地物 / 地形 / 矿脉）。入口类：`CTNHAstral`（mod 主类）、`CTNHAstralGTAddon`（GT addon，注册 tag prefix / 元素 / 配方）；代理为 `CommonProxy` / `ClientProxy`。

## STRUCTURE
源码根 `modules/CTNH-Astral/src/main/java/com/ctnh/ctnhastral/`（括号内为该域 Java 文件数）

```text
ctnhastral/                                     # 共 165 个 Java 文件
├── CTNHAstral / CTNHAstralGTAddon              # mod 入口、GT addon
├── api/        (1)   loot/LootBuilder
├── client/     (12)  ClientEnvironmentTemperature, ClientProxy, RocketLaunchHud,
│                     emi/GradedOreProcessing, emi/LunarVeinDiagram,
│                     gui/screen/{CelestialSelectionScreen, RocketFuelScreen},
│                     render/{AtmosphericPlanetEffects, MoonEffects, OverworldPlanetSky,
│                             PlanetSkyRenderer, SiliconCrystalColors}
├── common/     (63)  CommonProxy, CAFluidInteractions
│   ├── block/           (9) AstralFlowerBlock, AstralGrass, AstralGrassBlock, AstralSaplingBlock,
│   │                        AstralTallGrassBlock, MarsSaplingBlock, MoonlightCrystalBlock,
│   │                        RocketFuelTankBlock, SiliconBuddingBlock
│   ├── blockentity/     (1) RocketFuelTankBlockEntity
│   ├── enchantment/     (1) VacuumSealEnchantment
│   ├── entity/          (1) RocketContraptionEntity
│   ├── environment/     (10) Atmosphere, BlockTemperature, Corrosion, Environment, EnvironmentEmission,
│   │                         EnvironmentType, NaturalTemperature, PlanetEnvironmentService,
│   │                         Radiation, Temperature
│   ├── event/           (2) CelestialTravelHandler, RocketDimensionTravelHandler
│   ├── item/            (1) RocketFuelTankItem
│   ├── machine/         (2) multiblock/RocketAssemblyPlatformMachine, simple/OxygenEnricherMachine
│   ├── medical/         (3) AstralRadiationBackground, MedicalConditionEventHandler,
│   │                         PlayerThermalProtectionEvent
│   ├── menu/            (1) RocketFuelMenu
│   ├── network/         (5) CANetwork, C2SRequestTemperaturePacket, C2STeleportToBodyPacket,
│   │                         S2COpenCelestialScreenPacket, S2CTemperaturePacket
│   ├── ore/             (5) MoonVein, OreGrade, OreKind, PlanetMiningTools, PlanetReserves
│   ├── oxygen/          (1) OxygenMachineRules
│   ├── recipe/          (1) OxygenCondition
│   ├── rocket/          (1) RocketFuelHandler
│   ├── space/           (4) CASpaceConstants, CASpaceTiers, RocketFuelTypes, RocketPhysics
│   └── universe/        (13) CACelestialBodies, CelestialBody, CelestialBodyType, CelestialDisplay,
│                             CelestialPosition, CelestialRingDisplay, CelestialTeleportTargets,
│                             CelestialTeleporter, CelestialEntityTeleporter, DirectCelestialTeleporter,
│                             OrbitCelestialTeleporter, OrbitalCelestialPosition, StaticCelestialPosition
├── data/       (59)  AstralOreRecipes, CADamageTypeTagsProvider, CADamageTypes, CAElements, CAEnchantments,
│                     CAMaterials, CAMedicalConditions, CARecipes, CATagPrefixes, GTMateralAdjust
│   ├── environment/     (3) AstralEnvironments, SolarSystemEnvironments, VanillaEnvironments
│   ├── lang/            (2) ChineseLangHandler, EnglishLangHandler
│   ├── tags/            (2) CABiomeTagsProvider, CAFluidTagsProvider
│   └── worldgen/        (42) 根 2：CAWorldgen, WorldgenKeys
│       ├── biome/       (3) MoonBiomeSource, ParameterOverlayRegion, WorldgenBiomes
│       ├── feature/     (8) AcidPoolFeature, MarsDeadVolcanoFeature, MoonCraterFeature, MoonCraterLayout,
│       │                    MoonCraterShape, MoonSiliconFeature, MoonWastelandRocksFeature,
│       │                    MoonlightDesertFeature
│       ├── ore/         (2) PlanetOres, PlanetVeinLayout
│       ├── preset/      (6) AstralWorldgen, MarsWorldgen, MoonWorldgen, PlanetTerrain, VanillaWorldgen,
│       │                    VenusWorldgen
│       ├── structure/   (9) AstralMeteor{Placer,Structure,StructurePiece},
│       │                    Mars{ResearchGraveyard,StargateRuins}Structure(+Piece),
│       │                    MoonAbandonedOutpostStructure, MoonSubsurfaceSeaStructure
│       └── terrain/    (12) LayeredFluidPicker, MoonBasaltPlateau, MoonCanyon{Layout,Terrain},
│                             MoonGeologyTerrain, MoonHighlands, MoonIcefield, MoonLavaTubes,
│                             MoonSiliconLandscape, MoonSubsurfaceSea, MoonSurfaceTransition, TerrainNoise
├── mixin/      (4)   gtceu/ProspectingMapWidgetMixin,
│                     minecraft/{ChunkGeneratorMixin, NoiseBasedChunkGeneratorMixin,
│                     ServerGamePacketListenerImplMixin}
├── registry/   (23)  CABlocks, CACreativeModeTabs, CAEnvironments, CAItems, CAMachines, CAMenus,
│                     CAMultiblocks, CARecipeTypes/Conditions/Modifiers, CARegistrate,
│                     CARocketBlockEntities, CARocketBlocks, CARocketEntityTypes, CTNHBlockInfo,
│                     sound/{CAMusics, CASoundDefinitionsProvider, CASoundEvents},
│                     worldgen/{AstralBlocks, AstralOreBlocks, AstralOreItems, MarsBlocks, MoonBlocks}
└── utils/      (1)   ModUtils
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| mod 入口 / GT addon | `CTNHAstral.java`, `CTNHAstralGTAddon.java` |
| 代理与公共启动 | `common/CommonProxy.java`, `client/ClientProxy.java` |
| 环境值类型与代数契约 | `common/environment/{EnvironmentType, Environment, Atmosphere, Temperature}` |
| 环境查询与排放生命周期 | `common/environment/PlanetEnvironmentService.java`（`getEnvironment` / `emit` / `cease`） |
| 环境类型与维度登记 | `registry/CAEnvironments.java`（`ATMOSPHERE` / `TEMPERATURE` / `CORROSION` / `RADIATION`） |
| 维度与群系环境数值 | `data/environment/{VanillaEnvironments, SolarSystemEnvironments, AstralEnvironments}.java` |
| 氧气配方条件 | `common/recipe/OxygenCondition.java`, `registry/CARecipeConditions.java` |
| 机器耗氧 / 进气规则 | `common/oxygen/OxygenMachineRules.java` |
| 真空密封附魔 | `common/enchantment/VacuumSealEnchantment.java`, `data/CAEnchantments.java` |
| 医疗条件桥 | `common/medical/{MedicalConditionEventHandler, PlayerThermalProtectionEvent}.java`, `data/CAMedicalConditions.java`, `data/CADamageTypes.java` |
| 天体定义与星图数据 | `common/universe/{CACelestialBodies, CelestialBody, CelestialBodyType, CelestialDisplay}.java` |
| 跨维度落点与传送器 | `common/universe/{CelestialEntityTeleporter, CelestialTeleportTargets, CelestialTeleporter}.java` |
| 网络通道与包 | `common/network/CANetwork.java` + 同包四个 packet 记录 |
| 航天常量 | `common/space/CASpaceConstants.java`（`ORBIT_ALTITUDE` / `LAUNCH_COUNTDOWN`） |
| 火箭实体与同步字段 | `common/entity/RocketContraptionEntity.java`, `registry/CARocketEntityTypes.java` |
| 火箭跨维度转移 | `common/event/RocketDimensionTravelHandler.java` |
| 星图目的地选择后的服务端传送 | `common/event/CelestialTravelHandler.java` |
| 组装 / 发射多方块 | `common/machine/multiblock/RocketAssemblyPlatformMachine.java`, `registry/CAMultiblocks.java` |
| 火箭部件与推力 / 燃料 / 干重统计 | `registry/CARocketBlocks.java`（`RocketPartStats`） |
| 火箭燃料储罐 | `common/block/RocketFuelTankBlock.java`, `common/blockentity/RocketFuelTankBlockEntity.java`, `common/item/RocketFuelTankItem.java`, `registry/CARocketBlockEntities.java` |
| 燃料类型 / 火箭物理 / 等级基线 | `common/space/{RocketFuelTypes, RocketPhysics, CASpaceTiers}.java`, `data/tags/CAFluidTagsProvider.java` |
| 火箭燃料加注界面与容器转移 | `common/menu/RocketFuelMenu.java`, `common/rocket/RocketFuelHandler.java`, `client/gui/screen/RocketFuelScreen.java`, `registry/CAMenus.java` |
| 背景辐射 | `common/medical/AstralRadiationBackground.java` |
| 发射 HUD / 星图界面 / 燃料界面 | `client/RocketLaunchHud.java`, `client/gui/screen/{CelestialSelectionScreen, RocketFuelScreen}.java` |
| 星球天空渲染 | `client/render/{MoonEffects, AtmosphericPlanetEffects, PlanetSkyRenderer, OverworldPlanetSky}.java`；行星贴图 `src/main/resources/assets/ctnhastral/textures/environment/planets/` |
| 供氧机 | `common/machine/simple/OxygenEnricherMachine.java`, `registry/CAMachines.java` |
| 月球矿脉与矿块 | `common/ore/{MoonVein, OreGrade, OreKind}.java`, `registry/worldgen/AstralOreBlocks.java`, `data/worldgen/ore/{PlanetOres, PlanetVeinLayout}.java` |
| 基岩矿储量账本 | `common/ore/PlanetReserves.java`（`record` / `mine` / `remaining` / `composition` / `ready`），SavedData 键 `ctnhastral_planet_reserves` |
| 勘探仪与手持基岩矿机 | `common/ore/PlanetMiningTools.java`（`planetary_prospector`、`bedrock_drill_1`～`bedrock_drill_4`、`addRecipes`） |
| 粗矿物品与矿石加工配方 | `registry/worldgen/AstralOreItems.java`（`poorRaw` / `richRaw` 前缀）、`data/AstralOreRecipes.java`（粗矿研磨）、`client/emi/GradedOreProcessing.java`（贫瘠 / 富集粗矿 EMI 矿石加工图与矿脉图注册入口） |
| 月球矿脉 EMI 图 | `client/emi/LunarVeinDiagram.java`（按 `MoonVein` 注册 `GTOreVeinEmiCategory` 矿脉图，`PlanetMiningTools.PROSPECTOR` 作工作站；显示矿脉名、矿物权重、生成范围与基岩标记） |
| 材料 / 元素 / tag prefix | `data/{CAMaterials, CAElements, CATagPrefixes, GTMateralAdjust}.java` |
| 配方 | `data/{CARecipes, AstralOreRecipes}.java`, `registry/{CARecipeTypes, CARecipeConditions, CARecipeModifiers}.java` |
| 世界生成键表 | `data/worldgen/WorldgenKeys.java`（`Biomes`, `Dimensions`, `DimensionTypes`, `NoiseSettings`, `Density`, `ConfiguredFeatures`, `PlacedFeatures`, `Structures`, `StructureSets`, `BiomeTags`） |
| 世界生成注册与装配 | `data/worldgen/CAWorldgen.java`, `common/CommonProxy.gatherData()` |
| 各世界数值预设 | `data/worldgen/preset/`（`MoonWorldgen`, `MarsWorldgen`, `VenusWorldgen`, `AstralWorldgen`, `VanillaWorldgen`, `PlanetTerrain`） |
| 月球地形与流体分层 | `data/worldgen/terrain/`（`MoonSubsurfaceSea`, `MoonCanyonTerrain`, `MoonGeologyTerrain`, `MoonBasaltPlateau`, `MoonLavaTubes`, `LayeredFluidPicker`） |
| 月球群系源与区域适配 | `data/worldgen/biome/{MoonBiomeSource, ParameterOverlayRegion, WorldgenBiomes}.java` |
| 世界生成方块 | `registry/worldgen/{AstralBlocks, MarsBlocks, MoonBlocks}.java`, `registry/CTNHBlockInfo.java` |
| 数据生成 | `common/CommonProxy.gatherData()`（`CAWorldgen.addRegistries(...)` + `Registries.DAMAGE_TYPE`）、`data/{CADamageTypeTagsProvider, tags/CABiomeTagsProvider, tags/CAFluidTagsProvider}.java`, `registry/sound/CASoundDefinitionsProvider.java` |
| 语言 | `data/lang/{ChineseLangHandler, EnglishLangHandler}.java` |
| 上游 / 原版补丁 | `mixin/`（`minecraft/`, `gtceu/`）, `src/main/resources/ctnhastral.mixins.json` |
| 资源 | `src/main/resources/assets/ctnhastral/`（models, shaders, sounds, textures；行星天空贴图在 `textures/environment/planets/`；流体贴图在 `textures/block/fluids/`；矿块母岩贴图在 `textures/block/stones/`、`textures/block/moon/geology/`、`textures/block/mars/`、`textures/block/silicon_crystal/`，矿块叠加贴图在 `textures/block/ore/`）、`src/main/resources/assets/gtceu/`（`material_sets/starsteel`）、`src/main/resources/data/ctnhastral/`（biome, tags）、`src/main/resources/data/minecraft/tags/worldgen/biome/`、`src/main/resources/licenses/`（`galacticraft-sky.txt`）、`src/generated/resources/` |

## DOMAIN GUIDE ROUTING
| Source area | Guide | Read before |
|-------------|-------|-------------|
| `api/**` | `ctnh-docs/references/CTNH-Astral/api/AGENTS.md` | 新增战利品表构建器或公共 API 面 |
| `client/**` | `ctnh-docs/references/CTNH-Astral/client/AGENTS.md` | 修改代理启动、火箭 HUD、星图与燃料界面、天空行星渲染与着色器、EMI 粗矿加工图与月球矿脉图 |
| `common/**` | `ctnh-docs/references/CTNH-Astral/common/AGENTS.md` | 修改机器、火箭 / 燃料与转移、航天物理、环境 / 氧气系统、医疗与背景辐射、方块、网络、月球矿脉与储量、矿机 |
| `data/**` | `ctnh-docs/references/CTNH-Astral/data/AGENTS.md` | 新增材料、元素、tag prefix、配方、燃料标签、环境定义、世界生成（含月球矿脉与玄武岩地貌）、语言 |
| `mixin/**` | `ctnh-docs/references/CTNH-Astral/mixin/AGENTS.md` | 打补丁到 MC 区块生成 / 网络包处理 / GT 勘探地图 |
| `registry/**` | `ctnh-docs/references/CTNH-Astral/registry/AGENTS.md` | 新增任何注册对象（方块 / 矿块 / 粗矿物品 / 方块实体 / 菜单 / 机器 / 多方块 / 实体 / 音效 / 配方类型 / 环境类型） |
| `utils/**` | `ctnh-docs/references/CTNH-Astral/utils/AGENTS.md` | 复用工具类而非另起实现 |

## CONVENTIONS
- **命名空间与前缀**：包根 `com.ctnh.ctnhastral`，mod id `ctnhastral`；注册类统一 `CA` 前缀（`CARegistrate`, `CABlocks`, `CAItems`, `CAMachines`, `CARocketBlocks`, `CAEnvironments` ...）。资源 id 一律经 `CTNHAstral.id(name)` 构造。
- **GTM 动态包**：GT/GMT 配方经 `CTNHAstralGTAddon.addRecipes()` 注册为运行时动态数据包（`GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其**不产出 JSON**；静态 `src/generated/resources` 只含 tags / lang / models / blockstates / loot_tables / worldgen / 非 GT 配方。验证方式为游戏内或 `ConfigHolder.dev.dumpRecipes`。
- **注册对象优先**：引用物品 / 方块 / 流体**必须**使用静态注册对象（`CABlocks.X`, `CAItems.X`, `CAMaterials.X`, `MoonBlocks.X`, `GTMaterials.X`, `TagPrefix.ingot`），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找；字符串 ID 仅限无注册对象的场景（上游 mod 专属 ID、配方 ID、tag key、维度 ID）。
- **环境模型**：所有环境数值是 `EnvironmentType<V, D>` 登记的不可变值 + 有符号增量；来源（维度基准、群系修饰、方块温度、机器 / 设备排放）只贡献增量，`Environment.applyDelta` 是唯一合成路径。类型与静态修饰在 `FMLLoadCompleteEvent` 经 `EnvironmentType.freeze()` 冻结，之后不再接受新类型。
- **维度环境显式声明**：`CAEnvironments.init()` 从 `CACelestialBodies.all()` 逐个登记天体维度，另加 `Level.NETHER` / `Level.END`；未登记的维度读 `VanillaEnvironments.FALLBACK`。
- **世界生成三层分工**：`WorldgenKeys` 只持有 `ResourceKey` / `TagKey` 身份，不含数值与注册副作用；`CAWorldgen` 负责 Forge `DeferredRegister`（feature / biome source / structure type / piece type）与 `RegistrySetBuilder` 装配；`data/worldgen/preset/` 的每个世界类提供该世界的数值（群系、地物、噪声设置、维度、结构集）。
- **注册触发顺序**：`CTNHAstralGTAddon.registerTagPrefixes()` 依次调 `CABlocks.init()`（`AstralBlocks` / `MarsBlocks` / `MoonBlocks` / `CARocketBlocks`）、`CAItems.init()`、`AstralOreItems.init()`、`AstralOreBlocks.init()`、`PlanetMiningTools.init()`、`CTNHBlockInfo.init()`、`CATagPrefixes.init()`；矿脉 tag prefix 与矿块 / 粗矿初始化在 `CATagPrefixes.init()` 之前完成；`CAWorldgen.init(eventBus)` 在 `CommonProxy.init()` 内、`REGISTRATE.registerRegistrate()` 之前调用。
- **火箭燃料与飞行预算**：`common/space/RocketFuelTypes` 维护内置燃料表与 `ctnhastral:rocket_fuel/tierN` 标签默认值，`common/space/RocketPhysics` 把一次星际任务拆成升空 / 转移 / 降落三段 Δv 并用齐奥尔科夫斯基公式换算燃料体积；`CASpaceTiers` 的 tier 只作推荐档位提示，目的地可达性由 Δv 需求与火箭实体余量决定。燃料权威值保存在 `RocketContraptionEntity`，组装平台字段只做镜像。
- **背景辐射单向接入**：`AstralRadiationBackground` 以 `CTNHRadiation.registerBackground(...)` 注册 Astral 本底 provider，把 `CAEnvironments.RADIATION` 的 `rate()` 换算成 Sv/h；环境辐射为 0 时不表态，上方有遮挡方块时返回 0。`MedicalConditionEventHandler` 不直接推进辐射医疗条件。
- **月球液体分层**：`NoiseGeneratorSettings` 的 defaultFluid 只描述海平面流体，月球噪声设置的 defaultFluid 为空气；`CAWorldgen.LAVA_LEVELS` 只登记 `MOON` / `MARS` / `ASTRAL_PLANET` / `ORBIT` 四个噪声设置，`CAWorldgen.fluidPicker(...)` 对未登记的设置返回 `null`（不改写 `globalFluidPicker`）。月球卤水由 `MoonSubsurfaceSea` 的地形调色板写入。
- **月球矿脉与基岩储量**：`MoonVein` / `OreKind` / `OreGrade` 决定矿脉矿物组合与品位；`PlanetVeinLayout.at` 生成 1～3 区块深层矿点，`PlanetVeinLayout.shallowAt` 生成独立 1 区块浅层矿点，`PlanetOres.generate` 在月球装饰阶段由 `ChunkGeneratorMixin.ctnhastral$mineralize` 调用并对深层 / 浅层分别矿化，区块矿藏计数经 `PlanetReserves.record` 写入服务端 SavedData；`PlanetReserves` 只允许服务端线程访问，`ready` 要求整个矿藏区块集齐，`mine` 按等级在 `COST` 上扣除储量并产出 `AstralOreItems.product` 分级产物。`AstralOreBlocks` 按 `MoonVein` 逐脉注册基岩矿块与枯竭矿块（`OreKind.hasLegacyBedrock()` 的 8 种矿物按 `OreGrade` 另注册单矿基岩矿块）。`PlanetMiningTools` 的 `planetary_prospector` 读取浅层 / 深层矿脉组成、品位与基岩矿余量，`bedrock_drill_1`～`bedrock_drill_4` 开采月球基岩矿。
- **粗矿分级**：`AstralOreItems` 以 `poorRaw` / `richRaw` 两个 GT `TagPrefix` 生成 `poor_raw_<material>` / `rich_raw_<material>` 物品（普通粗矿走 `TagPrefix.rawOre`），`OreGrade.crushedCount()` 决定研磨产量；`AstralOreRecipes` 为每个材料与 `POOR` / `RICH` 生成 `MACERATOR_RECIPES` 粗矿→粉碎矿（`ORE_CRUSHING` 分类）；`GradedOreProcessing` 先经 `LunarVeinDiagram` 为每条 `MoonVein` 注册 `GTOreVeinEmiCategory` 矿脉图，再为 `POOR` / `RICH` 注册 EMI 矿石加工图（`ConfigHolder.INSTANCE.compat.hideOreProcessingDiagrams` 开启时只跳过矿石加工图）。
- **Astral 自有流体贴图**：`assets/ctnhastral/textures/block/fluids/`，每种流体（`acid`、`moon_enriched_brine`、`seawater`、`starlight`、`starmetal`）都有 `fluid.<name>.png`、`fluid.<name>_flow.png` 与对应 `.png.mcmeta` 动画配置（`frametime: 2`）。
- **静态材料模型**：`assets/gtceu/models/item/material_sets/starsteel/**` 与 `assets/gtceu/textures/item/material_sets/starsteel/` 是 `StarsteelIcon` 的静态模型 / 贴图资源，随 GTCEu 命名空间查找，不是生成物；vanilla 金属粗矿模型在 `assets/gtceu/models/item/` 的 `poor_raw_*` / `rich_raw_*` 文件与 `material_sets/` 下的 `poor_raw_ore` / `rich_raw_ore` 模型。

## ANTI-PATTERNS
- 假定 `assets/gtceu/**` 下的资源归 Astral 所有；Astral 自有流体贴图在 `assets/ctnhastral/textures/block/fluids/`。
- 只改一个世界生成注册表而不检查关联的 biome / feature / preset / noise / dimension 类。
- 绕过 `WorldgenKeys` 在 preset 里直接写 `ResourceLocation` 字符串构造注册键。
- 在环境来源里写覆盖路径或提前截断负增量；来源只贡献增量，约束只在 `apply` 阶段执行。
- 在 `FMLLoadCompleteEvent` 之后注册新的 `EnvironmentType` 或静态群系修饰。
- 用字符串 ID + `ForgeRegistries` 查找代替已存在的静态注册对象。
- 期望 `runData` 产出 GT 配方 JSON 并据此验证配方。
- 在 `common/**` 内直接注册方块 / 机器，绕过 `registry/**`（勘探仪与基岩矿机物品由 `common/ore/PlanetMiningTools` 经 `REGISTRATE.item` 注册）。
- 在服务端线程之外访问或修改 `PlanetReserves` 的 SavedData；储量登记与开采一律走 `record` / `mine`。
- 在 `PlanetOres` 之外直接向区块写入矿块或跳过 `PlanetReserves.record` 登记。
- 把 `CASpaceTiers` 的 tier 当作目的地或燃料放行条件；可达性只由 Δv 需求与燃料余量决定。
- 绕过 `RocketContraptionEntity` 在组装平台或燃料界面另存一份燃料权威值。
- 在 `MedicalConditionEventHandler` 中直接推进辐射医疗条件，绕过 `AstralRadiationBackground` 注册的辐射本底 provider。

## COMMANDS
```bash
./gradlew :modules:CTNH-Astral:build              # 编译 + 校验
./gradlew :modules:CTNH-Astral:spotlessApply      # 格式化（提交前必跑）
./gradlew :modules:CTNH-Astral:runData            # 数据生成（不含 GT 动态配方）
./gradlew :modules:CTNH-Astral:runClient          # 游戏内验证火箭 / 环境 / 星图 / 维度
```

## SCOPE
适用于 `modules/CTNH-Astral` 及其子模块仓库。它是通过根路由表加载的参考指南，不是额外的源码树指令文件。

## READ WHEN
- 新增或修改星界内容、材料、世界生成、维度、火箭、环境或氧气代码。
- 调整月球矿脉、基岩矿储量、粗矿物品 / 研磨配方、月球矿脉 EMI 图、勘探仪或基岩矿机。
- 改动区块生成 / 网络包处理 / GT 勘探地图相关的 mixin 钩子。
- 修改火箭跨维度转移的状态持久化与落点逻辑。
- 修改火箭燃料储罐、燃料加注界面或 Δv / 燃料消耗模型。
- 调整天空行星渲染、背景辐射或天体参数（重力 / 半径）。
- 调整环境类型、维度基准或排放生命周期。
- 调整月球玄武岩地貌、熔岩管道地形或流体贴图动画。

## SOURCE OF TRUTH
- 注册与生命周期：`CTNHAstral.java`, `CTNHAstralGTAddon.java`, `common/CommonProxy.java`。
- Forge 元数据与 mixin：`src/main/resources/META-INF/mods.toml`, `src/main/resources/ctnhastral.mixins.json`。
- 世界生成：`data/worldgen/CAWorldgen.java` 的注册与 `RegistrySetBuilder` 装配，`data/worldgen/WorldgenKeys.java` 的键表。
- 月球矿脉与储量：`common/ore/{MoonVein, OreGrade, OreKind, PlanetReserves, PlanetMiningTools}.java`, `data/worldgen/ore/{PlanetOres, PlanetVeinLayout}.java`, `registry/worldgen/{AstralOreBlocks, AstralOreItems}.java`, `data/AstralOreRecipes.java`。
- 月球玄武岩与管道地形：`data/worldgen/terrain/{MoonBasaltPlateau, MoonLavaTubes, MoonGeologyTerrain}.java`。
- 环境：`common/environment/**` 的模型与 `registry/CAEnvironments.java` 的登记。
- 火箭与燃料：`common/entity/RocketContraptionEntity.java`, `common/space/{RocketPhysics, RocketFuelTypes, CASpaceTiers}.java`, `common/rocket/RocketFuelHandler.java`, `registry/CARocketBlocks.java`。
- 辐射接入：`common/medical/AstralRadiationBackground.java`。
- 本目录层级文档：`ctnh-docs/references/CTNH-Astral/**`。

## WORKFLOW
1. 把改动的符号映射到域，先读该域的 `AGENTS.md`（见 DOMAIN GUIDE ROUTING）。
2. 检查 GT addon 钩子顺序与 `CommonProxy.gatherData()` 里的世界生成引导是否同步。
3. 跑最窄的 Gradle 任务（`runData` 处理数据生成，`build` 编译校验）。
4. 结构变化（新增 / 删除类、新子包）时同步更新本文件与对应域文档。
