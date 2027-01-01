# CTNH-MANA REGISTRY DOMAIN

## OVERVIEW
Mana 的 registrate 注册面（29 个 Java 文件：21 个根类 + `items/`1 + `multiblock/`5 + `sounds/`2）：物品、方块、方块实体、实体、机器、多方块定义、材料、元素、tag prefix、配方类型与条件、效果、伤害类型、动力设备、粒子、音效、模型层与 GUI 贴图。

## STRUCTURE
```text
registry/
├── 21 root classes: CMRegistrate, CMBlockEntities, CMBlocks, CMCreativeModeTabs, CMDamageTypes, CMElements,
│                    CMEntities, CMGuiTextures, CMItems, CMKinetics, CMMachines, CMMaterials, CMMobEffects,
│                    CMModelLayers, CMMultiblockMachines, CMParticleTypes, CMRecipeConditions, CMRecipeTypes,
│                    CMTagPrefixes, CMTags, GTMaterialAddon
├── items/                    # 1: CMFuelItems
├── multiblock/               # 5: BloodMagic(2), Botania(5), ManaMachine(9), Misc(7), ZenithMachine(6)
└── sounds/                   # 2: CMSoundDefinitionsProvider, CMSoundEvent
```
说明：`CMMultiblockMachines` 另含 13 个顶层 `MultiblockMachineDefinition` 字段；`registry/multiblock/` 5 个分组共 29 个活动定义（`ZenithMachine.BLOODLUST_ASCENDANT` 为注释状态、不计入）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Registrate 根 | `registry/CMRegistrate.java`（`CTNHMana.REGISTRATE = CMRegistrate.create()`，`CMRegistrate extends CNRegistrate`；构造传入 `new CTNHCopyright("Mana", 0xF481A3, 0xFFDB75, 0x79D895, 0xB39AFF)`；提供 `manamachine(...)` / `manaMultiblock(...)` 构建入口；由 `CommonProxy.init()` 调 `registerRegistrate()`） |
| 物品 | `registry/CMItems.java`（146 个 `ItemEntry` 字段，含 `ARCANE_WAND`, `COMPRESSION_ORB`, `SPIRIT_REALM_FRAGMENT`, `SHROUD_TERMINAL`, `SKY_DESTROYER`, `TERRA_BROADSWORD`, `SABER_WAND`, `CADUCEUS`, `MANA_BEE_SPAWN_EGG`, `PRESCIENT_EYE`, `HYPERLINK_CARD`, `MAGIC_COORDINATE_RELOCATOR`, `ABUNDANT_DESIRE_PLAN`, `INSTRUMENT_FRAGMENT`, `WISH_BEE`, `GLIMMERING_MANA_CRYSTAL`, `ACTIVE_GLIMMERING_MANA_CRYSTAL`, `ULTRA_PRECISION_DEMONIC_COMPONENT`, `INVERSE_DIMENSIONAL_CUBE` 等）；`registry/items/CMFuelItems.java` |
| 方块 / BE / 实体 | `registry/CMBlocks.java`（175 个 `BlockEntry` 字段，含 `MANA_HIVE`, `ELVEN_GRASS_BLOCK`, `IRIDESCENT_SAND`, `FADED_DREAMWOOD`, `DREAM_LEAVES`, `WORLD_TREE_HEART`, `ELEMENT_RELAY`, `FLOWER_BOX`, `RUNE_STAND`, `ELVEN_PLATE`, `PSIONIC_POWER_TRIGGER`, `FORGOTTEN_LANTERN`, `INSTRUMENT_CRYSTAL`, `CONCERTO_ROSE`, `CLOCKWORK_DANDELION`, `CRYSTAL_EPIPHYLLUM` 等）；`registry/CMBlockEntities.java`（17 项：`PIXIE_HOME`, `INSTRUMENT_CRYSTAL`, `ELEMENT_RELAY`, `FLOWER_BOX`, `RUNE_STAND`, `ELVEN_PLATE`, `CONCERTO_ROSE`, `DEMON_FLYTRAP`, `BLOOD_ANTIARIS`, `CLOCKWORK_DANDELION`, `CRYSTAL_EPIPHYLLUM`, `BLACKVEIN_MARIGOLD`, `SEMPER_AUGUSTUS`, `PARAROSIA`, `ANATTA_LOTUS`, `GENETHISTLE`, `WITHER_ACONITE_TRAP`）；`registry/CMEntities.java`（19 项：`WORLD_TREE_HEART`, `MANA_BEE`, `RAINBOW_FISH`, `CRESSON`, `CRESSON_MISSILE`, `KINGDOM`, `PIXIE`, `NULL_BODY`, `COLLAPSER`, `COLLAPSE`, `TERRA_WAVE`, `VOID_BULLET`, `DELTA_SPARK`, `OMEGA_SPARK`, `GIANT_BEE`, `ROYAL_SERVANT_BEE`, `WITHER_ACONITE_PROJECTILE`, `MALICIOUS_THERMALILY_PROJECTILE`, `BEE_NUKE_PROJECTILE`） |
| 单方块机器 / 动力设备 | `registry/CMMachines.java`（19 个 `MachineDefinition` 字段：17 个单一定义 `SUBSPACE_TUNNEL`, `DISPLACEMENT_MINER`, `STAR_FLOWER_CAKE`, `MANA_HATCH`, `ADVANCED_MANA_HATCH`, `GIGA_MANA_HATCH`, `SKY_MANA_HATCH`, `INDUSTRY_MANA_HATCH`, `BM_HATCH`, `BM_HATCH_T2`, `CREATIVE_MANA_HATCH`, `BROADCAST_HATCH`, `CENTRALCONTROL_BUS`, `ELEMENT_ENERGY_HATCH`, `ABUNDANCE_HATCH`, `SPIRIT_CATALYST_HATCH`, `EXTENDED_CENTRALCONTROL_BUS`，以及分级数组 `DIGITAL_WELL_OF_SUFFER`（LV..UV）、`GEM_SUBLIMATOR`（ULV..UV））；`registry/CMKinetics.java`（`VOID_ARM`, `ARCANE_COGWHEEL`, `SEER_HAND` 与 `VOID_ARM_ENTITY`, `ARCANE_COGWHEEL_ENTITY`, `SEER_HAND_ENTITY`，由静态块向 `CTNHMana.REGISTRATE` 注册，`CommonProxy.init()` 调 `CMKinetics.init()`） |
| 多方块 | `registry/CMMultiblockMachines.java`（13 个定义：`RUNIC_LOOM`, `MANA_REACTOR`, `MANA_FORCE_TRANSFORMER`, `HELLFORGE`, `WISHINGWILLER`, `SACRED_INSTRUMENT`, `ZENITH_MATRIX`, `ETERNAL_WELL_OF_SUFFER`, `INDUSTRIAL_ALTAR`, `RITUAL_MECHANICAL_ARRAY`, `MysticSpire`, `ZenithSpire`, `AHCC`；`RUNIC_LOOM` 实现 `common/multiblock/loom/RunicLoomMachine`、配方类型 `CMRecipeTypes.RUNE_WEAVING`；`WISHINGWILLER` 实现 `common/multiblock/WishingWill`、id `genshin_wishing_will`、配方类型 `CMRecipeTypes.WISHING_RECIPES`，`wishingWellTips` 要求主控下方三格活木原木处至少一条输入总线与一条输出总线）；`registry/multiblock/BloodMagic`（`DEMON_WILL_GENERATOR` 用 `.cnLangValue("觉恋贴贴发电机")`、实现 `DemonWillMachine`、id `demon_will_generator`、`recipeModifiers(DemonWillMachine::recipeModifier)`，`tooltipBuilder` 在 Ctrl 下追加 `DATA_TOOLTIPS`、Shift 下追加 `RUNE_TOOLTIPS`，及 `METEOR_CAPTURER`）、`Botania`（`ELEMENT_RITUAL_ALTAR`, `ETERNAL_GARDEN`, `GAIA_REACTOR`, `INDUSTRIAL_PETAL_APOTHECARY`, `MANA_CONDENSER`）、`ManaMachine`（`MANA_MACERATOR`, `MANA_BENDER`, `MANA_WIREMILL`, `MANA_LATHE`, `MANA_ASSEMBLER`, `MANA_MIXER`, `MANA_FUEL_INFUSER`, `INDUSTRIAL_SALVAGING`, `GEM_INLAY`）、`Misc`（`NICOLL_DYSON_BEAMS`, `EYE_OF_QUASAR`, `TWISTED_FUSION_MK1`, `TWISTED_FUSION_MK2`, `TWISTED_FUSION_MK3`, `TWISTED_FUSION_MKINFINITY`, `TWISTED_FUSION_MKALEPHNULL`）、`ZenithMachine`（`ZENITH_CUTTER`, `ZENITH_ELECTROLYZER`, `ZENITH_CIRCUIT_ASSEMBLER`, `ZENITH_LASER`, `ZENITH_EXTRUDER`, `ZENITH_DISTILLATION`） |
| 材料 / 元素 / tag prefix | `registry/CMMaterials.java`（材料与图标集，含液态材料 `ManaCrystalMatrix`、`SaturatedCrystalMatrix`、`GlimmeringSpring`、`CursedSpring`、`VoidSubstrate`）、`registry/CMElements.java`、`registry/CMTagPrefixes.java`（`oreLivingrock`）、`registry/GTMaterialAddon.java`（材料标志） |
| 配方类型 / 条件 | `registry/CMRecipeTypes.java`（31 个 `GTRecipeType` 字段，含 `DISPLACEMENT_MINING`, `RUNE_WEAVING`, `WISHING_RECIPES`（id `genshin_wishing`，MULTIBLOCK，`setXEIVisible(false)`，最大输入 2 / 输出 60）, `DEMON_WILL_GENERATOR_RECIPE`（id `demon_will_generator`，GENERATOR，`setEUIO(IO.OUT)`）, `DOOR_OF_SHROUD`, `INSTRUMENT_DIFFUSION`, `METEOR_RITUAL_GUIDE`, `TwistCollapse`, `GEM_SUBLIMATOR_RECIPES`, `GEM_INLAY_RECIPES` 等）；`registry/CMRecipeConditions.java`（4 项：`INFUSION_CELL_CASTING_CONDITION`, `MANA_REACTOR_CONDITION`, `HELL_FORGE_CONDITION`, `BLOOD_ALTAR_CONDITION`） |
| 效果 / 伤害类型 | `registry/CMMobEffects.java`（17 项，含 `COLLAPSE` 注册）；`registry/CMDamageTypes.java`（`TERRA_WAVE`, `SHROUD`, `IS_SHROUD`；`shroud(...)` 构造 DamageSource，死亡文案 `shroudDeath` / `shroudDeathPlayer` / `shroudDeathItem`） |
| 粒子 / 音效 / 贴图 / 模型层 | `registry/CMParticleTypes.java`（`INDEX_TARGET`, `CRYSTAL_EPIPHYLLUM_BURST`）；`registry/sounds/{CMSoundEvent, CMSoundDefinitionsProvider}`；`registry/CMGuiTextures.java`；`registry/CMModelLayers.java`（`COLLAPSE`, `NULL_BODY`, `COLLAPSER`, `MAGIC_CUBE_MODEL`） |
| 创造栏 / tag | `registry/CMCreativeModeTabs.java`；`registry/CMTags.java`（元素、符文阶级、尖塔升级、`APOTHEOSIS_GEMS`、`MANA_FUEL_STACK`、`MANA_UPDATE_TIER1` 等） |

## CONVENTIONS
- 注册类统一 `CM` 前缀（材料添加器为 `GTMaterialAddon`）。
- 注册入口按归属分发，不要跨类重复注册：
  - `CTNHManaGTAddon.initializeAddon()` → `CMItems.init()`, `CMBlocks.init()`, `CMBlockEntities.init()`；`registerTagPrefixes()` → `CMTagPrefixes.init()`；`registerElements()` → `CMElements.init()`；`registerWorldgenLayers()` → `LivingrockLayer.registerLayer()`；`registerOreVeins()` → `LivingrockLayer.registerVeins()`；`registerFluidVeins()` → `AlfheimFluidVeins.register()`。
  - `CommonProxy.init()` → 注册泛型监听（`MachineDefinition`, `DimensionMarker`, `GTRecipeType`, `RecipeConditionType`）、`Alfheim.FEATURES`/`CARVERS`/`DENSITIES`、`PicnicStructure.register(modEventBus)` 与 `ManaHiveBlock.POIS`，以及 `CMParticleTypes.PARTICLE_TYPES`, `CMMobEffects.MOB_EFFECTS`, `CMSoundEvent.SOUNDS` 的 DeferredRegister；随后 `CMEntities.init()`, `CMCreativeModeTabs.init()`, `CMKinetics.init()`, `CTNHMana.REGISTRATE.registerRegistrate()`, `CMDatagen.init()`, `CMConfig.init()`。`onCommonSetup()` 注册 `GridLinkables.register(CMItems.HYPERLINK_CARD.get(), CMItems.HYPERLINK_CARD.get())`、偏移挖掘者区块校验、花盆植物与 `CMNetworking.init()`。
  - `CommonProxy.registerMachines()` → `CMMachines.init()` + `CMMultiblockMachines.init()`；`registerDimensionMarker()` → `Alfheim.LEVEL`；`registerRecipeTypes()` → `CMRecipeTypes.init()`；`registerRecipeConditions()` → `CMRecipeConditions.init()`。
  - 材质：`registerMaterial()` 建 `ctnhmana` 材质注册表；`registerMaterials()` → `CMMaterials.init()`；`addMaterialFlag()` → `GTMaterialAddon.init()`；`registerSpawns()` 注册 `CMEntities.RAINBOW_FISH` 的水生生成放置。
- 配方移除经 `CTNHManaGTAddon.removeRecipes(...)` → `data/recipe/ManaRecipeRemoval`，不在注册类里写删除逻辑。
- 多方块图案、中文名、tooltip 与配方类型接线写在 `registry/multiblock/<分组>` 或 `CMMultiblockMachines`，实现留在 `common/multiblock/`。
- **多方块署名 tooltip**：`CMRegistrate` 构造向 `CNRegistrate` 传 `new CTNHCopyright("Mana", 0xF481A3, 0xFFDB75, 0x79D895, 0xB39AFF)`；经 `CTNHMana.REGISTRATE` 注册的多方块由 `CTNHMultiblockMachineBuilder.register()` 在物品工具提示末尾追加分隔线与 `copyrightTooltip()`（`ctnhlib.tooltip.added_by` 填入 `CTNH` + 后缀；`CTNH` 固定 `0xFFB703`，`Mana` 逐字母取上述四色）。多方块定义不自行拼署名行。
- **伤害类型与 tag**：`CMDamageTypes` 拥有 `SHROUD` / `IS_SHROUD` / `TERRA_WAVE`；实体、事件与 `mixin/{forge,minecraft}/` 都引用这些常量，不自行构造 `ResourceKey<DamageType>` 或 tag。
- **动力设备**：`CMKinetics` 的方块与 BE 成对注册（`VOID_ARM` / `VOID_ARM_ENTITY`、`ARCANE_COGWHEEL` / `ARCANE_COGWHEEL_ENTITY`、`SEER_HAND` / `SEER_HAND_ENTITY`），实现类在 `common/kinetics/`。
- 新增 tag 常量放 `registry/CMTags`，tag 数据生成在 `data/tags/`。

## ANTI-PATTERNS
- 同一注册项同时从 `registry/` 与 `CommonProxy` / `CTNHManaGTAddon` 两条路径注册。
- 在 `registry/` 里写机器行为或配方逻辑（应在 `common/` 与 `data/`）。
- 绕过 `CMRegistrate` 自行 new 注册表，或跳过 CTNH-Lib 的 registrate 基类。
- 在 `registry/multiblock/<分组>` 与 `CMMultiblockMachines` 之外定义多方块图案与名称。
- 在 `CMMachines` / `CMMultiblockMachines` / `CMKinetics` 之外直接向 `REGISTRATE` 注册机器、动力设备或其 BE。
- 绕过 `CMDamageTypes` 自建虚境伤害类型或 `IS_SHROUD` tag；或在 `CMModelLayers` 之外声明实体模型层。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/registry` 及其子包。

## READ WHEN
- 新增或修改 Mana 物品、方块、BE、实体、机器、多方块、动力设备、材料、元素、tag prefix、配方类型/条件、效果、伤害类型、音效、粒子、模型层或 GUI 贴图。
- 调整注册入口的调用顺序（`CTNHManaGTAddon` / `CommonProxy` / `CMRegistrate`）。
- 修改多方块中文名、tooltip 或署名声明。
- 改动 GT addon 流体矿脉钩子（`registerFluidVeins()` → `AlfheimFluidVeins`）。

## SOURCE OF TRUTH
- `registry/CMRegistrate.java` 与各 `CM*` 注册类的定义。
- 调用顺序以 `CTNHManaGTAddon.java`、`common/CommonProxy.java` 为准。
- 世界生成 layer/vein 钩子：`common/world/LivingrockLayer.java`、`common/world/AlfheimFluidVeins.java`。

## WORKFLOW
1. 确定条目属于哪个注册类分组（物品/方块/BE/实体 → 对应 `CM*`；机器 → `CMMachines`/`CMMultiblockMachines`/`registry/multiblock`；动力设备 → `CMKinetics`；伤害类型 → `CMDamageTypes`）。
2. 按归属在 GT addon 钩子或 `CommonProxy` 生命周期中接线，不重复注册。
3. 涉及数据时跑 `:modules:CTNH-Mana:runData`，否则跑 `:modules:CTNH-Mana:build`。
