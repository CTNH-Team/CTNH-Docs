# CTNH-MANA DATA DOMAIN

## OVERVIEW
`data/` 是 CTNH-Mana 的数据层（55 个 Java 文件）：datagen 接线、SavedData、GT 配方注册源、跨 mod 配方 builder、元素仪式配方表、tag 与双语 lang、材料定义。

## STRUCTURE
```text
data/
├── ArcaneWandData.java, CMDatagen.java, ManaData.java
├── lang/                      # 3: AHCCRuneLang, ChineseLangHandler, EnglishLangHandler
├── materials/                 # BotaniaMaterials
├── recipe/                    # 顶层 36 个文件
│   ├── 33 个由 CTNHManaGTAddon.addRecipes() 直接调用
│   ├── ElementRitualRecipes.java       # 元素共鸣仪式配方表（仪式台与 EMI 共用）
│   ├── ManaRecipeRemoval.java          # 精确 ID 移除清单
│   ├── RuneSalvagingRecipes.java       # 由 SalvagingRecipes 间接调用
│   ├── builder/apotheosis/    # 2: GemCuttingRecipeBuilder, SalvagingRecipeBuilder
│   ├── builder/bloodmagic/    # 2: BloodAltarRecipeBuilder, TartaricForgeRecipeBuilder
│   ├── builder/botania/       # 5: ElvenTradeRecipeBuilder, ManaInfusionRecipeBuilder, PetalRecipeBuilder, RuneAltarRecipeBuilder, TerraPlateRecipeBuilder
│   └── utils/                 # BotaniaIngredients
└── tags/                      # 2: FluidTypeTags, ItemTags
```
`addRecipes()` 直接接线的 33 个类：`FadedDreamwoodRecipes`, `ManaReactorRecipes`, `HellForgeRecipes`, `WishingWillRecipes`, `ElvenTradeRecipes`, `BloodAltarRecipes`, `MeteorCapturerRecipes`, `DemonWillGeneratorRecipes`, `ManaCondenserRecipes`, `BotaniaRecipes`, `MachineRecipes`, `ManaRecipes`, `BeamsRecipes`, `RuneAltarRecipes`, `TerraPlateRecipes`, `ManaPoolRecipes`, `ManaMachineBlockRecipes`, `GaiaReactorRecipes`, `ManaMachineRecipes`, `ManaHatchRecipes`, `EternalGardenRecipes`, `EternalGardenSpecialRecipes`, `ManaCircuitRecipes`, `ManaMachineUpgradeRecipes`, `ZenithRecipes`, `TwistCollapseRecipes`, `RitualMechanicalRecipes`, `MeteorRitualGuideRecipes`, `SalvagingRecipes`, `GemCuttingRecipes`, `EternalWosRecipes`, `ManaTransformerRecipes`, `PerfectMineKeyRecipes`。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 配方移除清单 | `data/recipe/ManaRecipeRemoval.java`（`final`，`REMOVED_RECIPE_IDS: List<String>` 共 34 条精确 ID，含 `extrabotany:pleiades_combat_maid_headgear/skirt/suit/boots` 四件女仆套与 `gtceu:laser_engraver/engrave_psionic_medulla_*` 两条；`init()` 无参，逐条 `RecipeRemovalHelper.remove(new RemoveFilter().id(recipeId))`） |
| GTAddon 移除入口 | `CTNHManaGTAddon.removeRecipes(Consumer<ResourceLocation> ignoredConsumer)`：先 `ManaRecipeRemoval.init()`，再用 `RemoveFilter` 的 `.type(...)` 删除 `bloodmagic:altar`、`botania:petal_apothecary`、`botania:runic_altar`、`botania:terra_plate`、`extrabotany:petal_apothecary`、`bloodmagic:soulforge` |
| 配方重注册 | `CTNHManaGTAddon.changeId(Consumer<FinishedRecipe>)`：包装 `FinishedRecipe` 并把 ID 改写为 `ctnhmana:<namespace>/<path>` 后交给传入的 `Consumer` |
| GT/机器配方 | `data/recipe/` 顶层 33 个直接接线的 `*Recipes` 类；`ElementRitualRecipes.ALL` 的 `Ritual` 记录由 `ElementRitualAltar` 与 `ElementRitualEmiRecipe` 共用 |
| 配方移除与重注册配对 | `SalvagingRecipes` 调 `SalvagingRecipeBuilder` 产出 `ctnhmana:salvaging/*`（物品输入配方同时镜像到 `CMRecipeTypes.INDUSTRIAL_SALVAGING_RECIPES`，native affix/gem 输入不镜像）且调用 `RuneSalvagingRecipes`；`ManaRecipeRemoval` 移除对应 `apotheosis:salvaging/*` |
| 跨 mod builder | `data/recipe/builder/{botania(5), bloodmagic(2), apotheosis(2)}` + `data/recipe/utils/BotaniaIngredients` |
| 条件与自定义逻辑（被配方引用） | `api/recipe/condition/*`、`api/recipe/customlogic/*` |
| datagen 接线 | `data/CMDatagen.java`：先 `REGISTRATE.addLangProcessor()`；`ProviderType.LANG` → `EnglishLangHandler`、CTNH-Lib `CNLANG` → `ChineseLangHandler`、`FLUID_TAGS` → `FluidTypeTags`、`ITEM_TAGS` → `ItemTags` |
| SavedData | `data/ManaData.java`（SavedData 名 `ctnhmana_manadata`，`PATHS` 为 `BT/BM/ARS/GT`，`TAG_ZENITH_OPEN` 与 `getBooleanTag` / `setBooleanTag` 通用 tag，`getShroudContactLevel` 读取 GT 路线并夹紧 0..5，`hasInstrumentDiffuser` / `hasAwakenedMachineSoul` 判定等级 ≥2）；`data/ArcaneWandData.java`（SavedData 名 `ctnhmana_arcane_wands`，只读写主世界一份；按玩家保存技能冷却截止时间、个人/全局解锁版本，`bind` / `remaining` / `startCooldown` / `finishCooldowns` / `unlockVersion` / `unlockWands` / `unlockAllWands`） |
| tag 与 lang | `data/tags/ItemTags.java`（花格箱元素标签、元素/符文阶级/尖塔升级/`APOTHEOSIS_GEMS`）、`data/tags/FluidTypeTags.java`（`BLOOD`）、`data/lang/{EnglishLangHandler, ChineseLangHandler, AHCCRuneLang}`（`ChineseLangHandler.init` 先调 `AHCCRuneLang.init`） |
| 材料 | `data/materials/BotaniaMaterials.java`（`BotaniaMaterials.init()` 配合 `registry/CMMaterials` 与 `registry/GTMaterialAddon`） |

## CONVENTIONS
- 遵循模块主文档的动态包与注册对象规则：`addRecipes()` 产出为运行时动态包，`runData` 不生成对应 JSON。
- 移除只能走 CTNH-Lib `RecipeRemovalHelper.RemoveFilter`：`.id(String)` 精确 ID、`.type(String)` 匹配 `modid:类型`（取配方 path 首段）、`.idRegex(String)` 正则；顶层字段按 AND 组合，另有 `.not(...)` / `.or(...)`。精确 ID 批量维护在 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`。
- `apotheosis:salvaging/*` 的移除与重注册（改挂 `ctnhmana:salvaging/*`）必须与 `SalvagingRecipes` / `RuneSalvagingRecipes` / `SalvagingRecipeBuilder` 成对修改；`SalvagingRecipeBuilder` 的 native affix/gem 输入不镜像机器配方，机器镜像写入 `GTCEu.id("industrial_salvaging_" + path)`。
- 所有文案经 CTNH-Lib lang provider（`com.ctnhlang.CN` / `EN` 注解或 `Lang#translate()`）；lang handler 只做接线，不硬编码中文。
- `ITEM_TAGS` / `FLUID_TAGS` 用 `addOptional(ForgeRegistries.…getKey(...))` 写入，新增 tag 常量放 `registry/CMTags`。
- `ElementRitualRecipes` 是元素仪式配方与 EMI 展示共用的唯一数据源；修改仪式材料/费用/产物时同时检查 `ElementRitualAltar` 与 `ElementRitualEmiRecipe`。

## ANTI-PATTERNS
- 使用 `DataFilterPack.removeRecipeType` / `removeRecipe`，或自建 `Consumer<ResourceLocation>` 删除循环。
- 在 `ManaRecipeRemoval` + `CTNHManaGTAddon.removeRecipes` 之外用字符串 ID 删配方。
- 期望 `runData` 为 GT/动态配方产出 JSON。
- 用不变的 ID 重新注册被删配方（会被过滤），而不走 `changeId(...)`。
- 手改 `src/generated/resources` 下的产物。
- 单独维护元素仪式配方表副本，而不扩展 `ElementRitualRecipes.ALL` / `Ritual` 记录。

## SCOPE
数据定义与配方数据；游戏逻辑落在 `api/recipe/*` 与 `common/multiblock/`，注册对象定义落在 `registry/*`。

## READ WHEN
- 编辑任意 `data/recipe/*`、`data/recipe/builder/*`、`ElementRitualRecipes` 或 `ManaRecipeRemoval`。
- 新增/修改 tag 或双语 lang 条目。
- 新增材料或改动 `ManaData` / `ArcaneWandData` 的持久化字段。

## SOURCE OF TRUTH
- `com.magicbee.ctnhmana.data` 目录树与 `CTNHManaGTAddon.addRecipes()` / `removeRecipes()` / `changeId(...)`。
- CTNH-Lib 的 `tech.vixhentx.mcmod.ctnhlib.data.recipe.RecipeRemovalHelper`（`RemoveFilter` 语义以此为准）。

## WORKFLOW
1. 新增配方 → 在对应 `*Recipes` 类里写，并确认已在 `CTNHManaGTAddon.addRecipes()` 接线。
2. 删除外部配方 → 精确 ID 进 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`，按类型/正则的进 `removeRecipes(...)`。
3. tag/lang 改动跑 `:modules:CTNH-Mana:runData`；配方改动在游戏内或 `ConfigHolder.dev.dumpRecipes` 验证。
4. `data/recipe/*` 增删或移除规则变化时同步更新本文件。
