# CTNH-MANA REGISTRY DOMAIN

## OVERVIEW
Mana 的 registrate 注册面（29 个 Java 文件：21 个根类 + 8 个子包类）：物品、方块、方块实体、实体、机器、多方块定义、材料、元素、tag prefix、配方类型与条件、效果、伤害类型、音效、粒子、动力设备与 GUI 贴图。

## STRUCTURE
```text
registry/
├── 21 root classes: CMBlockEntities, CMBlocks, CMCreativeModeTabs, CMDamageTypes, CMElements, CMEntities,
│                    CMGuiTextures, CMItems, CMKinetics, CMMachines, CMMaterials, CMMobEffects, CMModelLayers,
│                    CMMultiblockMachines, CMParticleTypes, CMRecipeConditions, CMRecipeTypes, CMRegistrate,
│                    CMTagPrefixes, CMTags, GTMaterialAddon
├── items/                    # CMFuelItems
├── multiblock/               # 5 分组: BloodMagic, Botania, ManaMachine, Misc, ZenithMachine
└── sounds/                   # CMSoundDefinitionsProvider, CMSoundEvent
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Registrate 根 | `registry/CMRegistrate.java`（`CTNHMana.REGISTRATE = CMRegistrate.create()`，由 `CommonProxy.init()` 调 `registerRegistrate()`） |
| 物品 | `registry/CMItems.java`（129 个 `ItemEntry` 字段：召唤物、符文、升级符文、处理器、法杖、眼睛、饰品、材料部件等）, `registry/items/CMFuelItems.java` |
| 方块 / BE / 实体 | `registry/CMBlocks.java`（163 个 `BlockEntry` 字段，含活石/精灵方块、世界树、仪式方块、机器外壳、管线与建筑方块）, `registry/CMBlockEntities.java`（13 个条目：`PIXIE_HOME`, `ELEMENT_RELAY`, `FLOWER_BOX`, `RUNE_STAND`, `ELVEN_PLATE`、7 种花 BE（`DEMON_FLYTRAP`, `BLOOD_ANTIARIS`, `BLACKVEIN_MARIGOLD`, `SEMPER_AUGUSTUS`, `PARAROSIA`, `ANATTA_LOTUS`, `GENETHISTLE`）与 `WITHER_ACONITE_TRAP`）, `registry/CMEntities.java`（`WORLD_TREE_HEART`, `MANA_BEE`, `RAINBOW_FISH`, `CRESSON`, `CRESSON_MISSILE`, `KINGDOM`, `PIXIE`, `NULL_BODY`, `COLLAPSER`, `COLLAPSE`, `TERRA_WAVE`, `VOID_BULLET` 等） |
| 机器与多方块 | `registry/CMMachines.java`（16 个定义字段：`SUBSPACE_TUNNEL`, `DISPLACEMENT_MINER`, `STAR_FLOWER_CAKE`, `MANA_HATCH`, `ADVANCED_MANA_HATCH`, `GIGA_MANA_HATCH`, `SKY_MANA_HATCH`, `INDUSTRY_MANA_HATCH`, `BM_HATCH`, `BM_HATCH_T2`, `CREATIVE_MANA_HATCH`, `DIGITAL_WELL_OF_SUFFER[]`, `GEM_SUBLIMATOR[]`, `BROADCAST_HATCH`, `CENTRALCONTROL_BUS`, `EXTENDED_CENTRALCONTROL_BUS`）；`registry/CMMultiblockMachines.java`（12 个多方块定义 + 分组定义，含 `MANA_REACTOR`, `MANA_FORCE_TRANSFORMER`, `HELLFORGE`, `WISHINGWILLER`, `SACRED_INSTRUMENT`, `ZENITH_MATRIX`, `ETERNAL_WELL_OF_SUFFER`, `INDUSTRIAL_ALTAR`, `RITUAL_MECHANICAL_ARRAY`, `MysticSpire`, `ZenithSpire`, `AHCC`）；分组定义在 `registry/multiblock/`（BloodMagic 1277 行、Botania 2057 行、ManaMachine 539 行、Misc 3025 行、ZenithMachine 425 行，共 29 个定义）；`BloodMagic.DEMON_WILL_GENERATOR` 用 `.cnLangValue("觉恋贴贴发电机")`，实现类 `DemonWillMachine`、id `demon_will_generator` |
| 材料 / 元素 / tag prefix | `registry/CMMaterials.java`（`ManaSteel`, `TerraSteel`, `Elementium`, `AlfSteel`, `Orichalcos`, `Photonium`, `Aerialite`, `DEMON`, `SHADOWIUM`, `Livingrock`, `Dragonstone` 等字段与图标集，`init()` 调 `BotaniaMaterials.init()` 与 `tagPrefixIgnore()`）, `registry/CMElements.java`, `registry/CMTagPrefixes.java`（`oreLivingrock`）, `registry/GTMaterialAddon.java`（`HazardProperty radioactive(float)` 与 `init()`） |
| 配方类型 / 条件 | `registry/CMRecipeTypes.java`（30 个 `GTRecipeType` 字段）, `registry/CMRecipeConditions.java`（`INFUSION_CELL_CASTING_CONDITION`, `MANA_REACTOR_CONDITION`, `HELL_FORGE_CONDITION`, `BLOOD_ALTAR_CONDITION`） |
| 效果 / 音效 / 粒子 / 贴图 / 模型层 | `registry/CMMobEffects.java`（16 个效果）, `registry/sounds/{CMSoundEvent, CMSoundDefinitionsProvider}`（`SHROUD_WHISPER_EFFECT`, `INDEX_BEEP_EFFECT`）, `registry/CMParticleTypes.java`（`INDEX_TARGET`）, `registry/CMGuiTextures.java`, `registry/CMModelLayers.java`（`COLLAPSE`, `NULL_BODY`, `COLLAPSER`, `MAGIC_CUBE_MODEL`） |
| 创造栏 / tag / 伤害类型 / 动力设备 | `registry/CMCreativeModeTabs.java`（`MACHINE`, `ITEM`, `BLOCK`）, `registry/CMTags.java`（`TIER1_RUNES`..`TIER5_RUNES`, `ELEMENT_*`, `MANA_FUEL_STACK`, `MANA_UPDATE_TIER1`, `SPIRE_UPDATE`, `APOTHEOSIS_GEMS`）, `registry/CMDamageTypes.java`（`TERRA_WAVE`, `SHROUD`, `IS_SHROUD`, `shroud(Level, Entity, Entity)`）, `registry/CMKinetics.java`（`VOID_ARM`, `ARCANE_COGWHEEL`, `SEER_HAND` 方块与 `SEER_HAND_ENTITY`, `VOID_ARM_ENTITY`, `ARCANE_COGWHEEL_ENTITY`） |

## CONVENTIONS
- 注册类统一 `CM` 前缀（材料添加器为 `GTMaterialAddon`）。
- 注册入口按归属分发，不要跨类重复注册：
  - `CTNHManaGTAddon.initializeAddon()` → `CMItems.init()`, `CMBlocks.init()`, `CMBlockEntities.init()`；`registerTagPrefixes()` → `CMTagPrefixes.init()`；`registerElements()` → `CMElements.init()`；`registerWorldgenLayers()` / `registerOreVeins()` → `LivingrockLayer.registerLayer()` / `registerVeins()`；`registerSounds()` 为空实现。
  - `CommonProxy.init()` → `CMParticleTypes`, `CMMobEffects`, `CMSoundEvent` 的 DeferredRegister 注册、`Alfheim.FEATURES/CARVERS/DENSITIES` 与 `ManaHiveBlock.POIS` 的 mod 总线注册、`CMEntities.init()`, `CMCreativeModeTabs.init()`, `CMKinetics.init()`, `CTNHMana.REGISTRATE.registerRegistrate()`, `CMDatagen.init()`, `CMConfig.init()`。
  - `CommonProxy` 的 GTCEu 泛型监听 → `CMMachines.init()` + `CMMultiblockMachines.init()`（`MachineDefinition`）、`CMRecipeTypes.init()`（`GTRecipeType`）、`CMRecipeConditions.init()`（`RecipeConditionType`）、`registerDimensionMarker`（`Alfheim.LEVEL` 的维度标记）。
  - 材质：`registerMaterial` 建 `ctnhmana` 材质注册表；`registerMaterials` → `CMMaterials.init()`；`addMaterialFlag`（`MaterialEvent`）→ `GTMaterialAddon.init()`。`registerSpawns` 注册 `CMEntities.RAINBOW_FISH` 的水生生成放置。
  - `onCommonSetup` 调 `DisplacementMiner::registerChunkValidation`、把 `FADED_MYSTICAL_FLOWER` 与 `POTTED_FADED_MYSTICAL_FLOWER` 注册进 `FlowerPotBlock`、调用 `CMNetworking.init()`。
- 配方移除经 `CTNHManaGTAddon.removeRecipes(...)` → `data/recipe/ManaRecipeRemoval`，不在注册类里写删除逻辑。
- 多方块图案、中文名、tooltip 与配方类型接线写在 `registry/multiblock/<分组>`，实现留在 `common/multiblock/`。
- **多方块署名 tooltip**：`CMRegistrate` 构造向 `CNRegistrate` 传 `new CTNHCopyright("Mana", 0xF481A3, 0xFFDB75, 0x79D895, 0xB39AFF)`；经 `CTNHMana.REGISTRATE` 注册的多方块由 `CTNHMultiblockMachineBuilder.register()` 在物品工具提示末尾追加分隔线与 `copyrightTooltip()`（`ctnhlib.tooltip.added_by` 填入 `CTNH` + 后缀；`CTNH` 固定 `0xFFB703`，`Mana` 逐字母取上述四色）。多方块定义不自行拼署名行。
- 新增 tag 常量放 `registry/CMTags`，tag 数据生成在 `data/tags/`；新增动力设备方块与 BE 放 `registry/CMKinetics`，行为实现放 `common/kinetics/`。

## ANTI-PATTERNS
- 同一注册项同时从 `registry/` 与 `CommonProxy` / `CTNHManaGTAddon` 两条路径注册。
- 在 `registry/` 里写机器行为或配方逻辑（应在 `common/` 与 `data/`）。
- 绕过 `CMRegistrate` 自行 new 注册表，或跳过 CTNH-Lib 的 registrate 基类。
- 在 `registry/multiblock/` 之外定义多方块图案与名称。
- 在 `registry/` 中硬编码中文文案而不使用 `.cnLangValue(...)` / `.cnlang(...)` / `Lang`。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/registry` 及其子包。

## READ WHEN
- 新增或修改 Mana 物品、方块、BE、实体、机器、多方块、材料、元素、tag prefix、配方类型/条件、效果、音效、粒子或动力设备。
- 调整注册入口的调用顺序。
- 修改多方块定义或署名 tooltip。

## SOURCE OF TRUTH
- `registry/CMRegistrate.java` 与各 `CM*` 注册类的定义。
- 调用顺序以 `CTNHManaGTAddon.java`、`common/CommonProxy.java` 为准。

## WORKFLOW
1. 确定条目属于哪个注册类分组。
2. 按归属在 GT addon 钩子或 `CommonProxy` 生命周期中接线，不重复注册。
3. 涉及数据时跑 `:modules:CTNH-Mana:runData`，否则跑 `:modules:CTNH-Mana:build`。
