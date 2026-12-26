# CTNH-MANA REGISTRY DOMAIN

## OVERVIEW
Mana 的 registrate 注册面（29 个 Java 文件：21 个根类 + 8 个子包类）：物品、方块、方块实体、实体、机器、多方块定义、材料、元素、tag prefix、配方类型与条件、效果、音效、粒子、GUI 贴图、动力方块、伤害类型与模型层。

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
| Registrate 根 | `registry/CMRegistrate.java`（`CTNHMana.REGISTRATE = CMRegistrate.create()`，由 `CommonProxy.init()` 调 `registerRegistrate()`；提供 `manamachine` / `manaMultiblock` builder 入口） |
| 物品 | `registry/CMItems.java`, `registry/items/CMFuelItems.java`（含 `ARCANE_WAND`, `COMPRESSION_ORB`, `SHROUD_TERMINAL`, `SPIRIT_REALM_FRAGMENT`, `INSTRUMENT_FRAGMENT`, `SKY_DESTROYER`, `TERRA_BROADSWORD`, 四阶符文等） |
| 方块 / BE / 实体 | `registry/CMBlocks.java`（另含花格箱/元素中继/符文座/精灵板/亚空间隧道/梦境树与亚尔夫海姆植物）、`registry/CMBlockEntities.java`（`PIXIE_HOME`, `ELEMENT_RELAY`, `FLOWER_BOX`, `RUNE_STAND`, `ELVEN_PLATE` 等）、`registry/CMEntities.java`（含 `COLLAPSE`, `COLLAPSER`, `NULL_BODY`, `CRESSON`, `PIXIE`, `RAINBOW_FISH` 等） |
| 机器与多方块 | `registry/CMMachines.java`（含 `SUBSPACE_TUNNEL`, `DISPLACEMENT_MINER`, `STAR_FLOWER_CAKE`, 魔力仓室与总线、`DIGITAL_WELL_OF_SUFFER` / `GEM_SUBLIMATOR` 分级机）、`registry/CMMultiblockMachines.java`（含 `SACRED_INSTRUMENT`, `ZENITH_MATRIX`, `AHCC` 等），分组定义在 `registry/multiblock/`（BloodMagic 1277 行、Botania 2057 行、ManaMachine 539 行、Misc 3025 行、ZenithMachine 425 行）；`registry/multiblock/Botania` 另含 `ELEMENT_RITUAL_ALTAR`；`BloodMagic.DEMON_WILL_GENERATOR` 用 `.cnLangValue("觉恋贴贴发电机")`，实现类 `DemonWillMachine`、id `demon_will_generator` |
| 动力设备 | `registry/CMKinetics.java`（`VOID_ARM` / `VOID_ARM_ENTITY`, `ARCANE_COGWHEEL` / `ARCANE_COGWHEEL_ENTITY`, `SEER_HAND` / `SEER_HAND_ENTITY`，并登记 Create 应力/转速与渲染器） |
| 伤害类型 | `registry/CMDamageTypes.java`（`TERRA_WAVE`, `SHROUD`, `IS_SHROUD` 标签与 `shroud(Level, Entity, Entity)` 构造） |
| 材料 / 元素 / tag prefix | `registry/CMMaterials.java`（含 `Dragonstone` 与图标集）, `registry/CMElements.java`, `registry/CMTagPrefixes.java`, `registry/GTMaterialAddon.java` |
| 配方类型 / 条件 | `registry/CMRecipeTypes.java`（30 个 `GTRecipeType`，含 `DISPLACEMENT_MINING`, `INSTRUMENT_DIFFUSION`, `DOOR_OF_SHROUD`）, `registry/CMRecipeConditions.java` |
| 效果 / 音效 / 粒子 / 贴图 / 模型层 | `registry/CMMobEffects.java`, `registry/sounds/{CMSoundEvent, CMSoundDefinitionsProvider}`, `registry/CMParticleTypes.java`, `registry/CMGuiTextures.java`, `registry/CMModelLayers.java`（`COLLAPSE`, `NULL_BODY`, `COLLAPSER`, `MAGIC_CUBE_MODEL`） |
| 创造栏 / tag | `registry/CMCreativeModeTabs.java`, `registry/CMTags.java` |

## CONVENTIONS
- 注册类统一 `CM` 前缀（材料添加器为 `GTMaterialAddon`）。
- 注册入口按归属分发，不要跨类重复注册：
  - `CTNHManaGTAddon.initializeAddon()` → `CMItems.init()`, `CMBlocks.init()`, `CMBlockEntities.init()`；`registerTagPrefixes()` → `CMTagPrefixes.init()`；`registerElements()` → `CMElements.init()`；`registerWorldgenLayers()` / `registerOreVeins()` → `LivingrockLayer.registerLayer()` / `registerVeins()`。
  - `CommonProxy.init()` → `CMParticleTypes`, `CMMobEffects`, `CMSoundEvent` 的 DeferredRegister 注册，`CMEntities.init()`, `CMCreativeModeTabs.init()`, `CMKinetics.init()`, `CTNHMana.REGISTRATE.registerRegistrate()`, `CMDatagen.init()`, `CMConfig.init()`；同时注册 `Alfheim` 的 `FEATURES` / `CARVERS` / `DENSITIES` DeferredRegister。
  - `CommonProxy` 的 GTCEu 泛型监听 → `CMMachines.init()` + `CMMultiblockMachines.init()`（`MachineDefinition`）、`CMRecipeTypes.init()`（`GTRecipeType`）、`CMRecipeConditions.init()`（`RecipeConditionType`）；`registerDimensionMarker` 为 `Alfheim.LEVEL` 注册维度标记。
  - `CommonProxy` 的 `registerSpawns` 为 `CMEntities.RAINBOW_FISH` 注册水生生成放置。
  - 材质：`registerMaterial` 建 `ctnhmana` 材质注册表，`registerMaterials`/`addMaterialFlag` → `CMMaterials.init()` / `GTMaterialAddon.init()`。
- 配方移除经 `CTNHManaGTAddon.removeRecipes(...)` → `data/recipe/ManaRecipeRemoval`，不在注册类里写删除逻辑。
- 多方块图案、中文名、tooltip 与配方类型接线写在 `registry/multiblock/<分组>`，实现留在 `common/multiblock/`。
- **多方块署名 tooltip**：`CMRegistrate` 构造向 `CNRegistrate` 传 `new CTNHCopyright("Mana", 0xF481A3, 0xFFDB75, 0x79D895, 0xB39AFF)`；经 `CTNHMana.REGISTRATE` 注册的多方块由 `CTNHMultiblockMachineBuilder.register()` 在物品工具提示末尾追加分隔线与 `copyrightTooltip()`（`ctnhlib.tooltip.added_by` 填入 `CTNH` + 后缀；`CTNH` 固定 `0xFFB703`，`Mana` 逐字母取上述四色）。多方块定义不自行拼署名行。
- Create 动力方块在 `CMKinetics` 中统一登记 `BlockStressValues`、模型/物品与 BE 渲染器，不把渲染或应力注册散落到 `ClientProxy` 之外。
- `CMDamageTypes` 只定义伤害类型 key/标签与 `shroud` 构造；阵营判定与伤害倍率在 `event/ShroudEntityEvents` 与 `mixin/forge/ShroudDamageMixin`。
- 新增 tag 常量放 `registry/CMTags`，tag 数据生成在 `data/tags/`。

## ANTI-PATTERNS
- 同一注册项同时从 `registry/` 与 `CommonProxy` / `CTNHManaGTAddon` 两条路径注册。
- 在 `registry/` 里写机器行为或配方逻辑（应在 `common/` 与 `data/`）。
- 绕过 `CMRegistrate` 自行 new 注册表，或跳过 CTNH-Lib 的 registrate 基类。
- 在 `registry/multiblock/` 之外定义多方块图案与名称。
- 在 `CMKinetics` 之外另建 Create 动力方块/物品注册入口，或遗漏其应力/渲染器登记。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/registry` 及其子包。

## READ WHEN
- 新增或修改 Mana 物品、方块、BE、实体、机器、多方块、材料、元素、tag prefix、配方类型/条件、效果、音效、粒子、动力设备或伤害类型。
- 调整注册入口的调用顺序。

## SOURCE OF TRUTH
- `registry/CMRegistrate.java` 与各 `CM*` 注册类的定义。
- 调用顺序以 `CTNHManaGTAddon.java`、`common/CommonProxy.java` 为准。

## WORKFLOW
1. 确定条目属于哪个注册类分组。
2. 按归属在 GT addon 钩子或 `CommonProxy` 生命周期中接线，不重复注册。
3. 涉及数据时跑 `:modules:CTNH-Mana:runData`，否则跑 `:modules:CTNH-Mana:build`。
