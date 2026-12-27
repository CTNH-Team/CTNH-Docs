# CTNH-MANA DATA DOMAIN

## OVERVIEW
`data/` 是 CTNH-Mana 的数据层（55 个 Java 文件）：datagen 接线、`ManaData` 与 `ArcaneWandData` 两份 `SavedData`、GT/跨 mod 配方源与 builder、配方移除清单、tag 与双语 lang、材料定义。

## STRUCTURE
```text
data/
├── ArcaneWandData.java, CMDatagen.java, ManaData.java
├── lang/                      # 3: AHCCRuneLang, ChineseLangHandler, EnglishLangHandler
├── materials/                 # 1: BotaniaMaterials
├── recipe/                    # 46: 顶层 36 + builder/9 + utils/1
│   ├── 33 个由 CTNHManaGTAddon.addRecipes() 直接调用；SalvagingRecipes 内再调 RuneSalvagingRecipes
│   ├── ManaRecipeRemoval.java          # 精确 ID 移除清单
│   ├── ElementRitualRecipes.java       # ALL 仪式表，供 ElementRitualAltar / RitualMatch / EMI 读取
│   ├── builder/apotheosis/    # 2: GemCuttingRecipeBuilder, SalvagingRecipeBuilder
│   ├── builder/bloodmagic/    # 2: BloodAltarRecipeBuilder, TartaricForgeRecipeBuilder
│   ├── builder/botania/       # 5: ElvenTradeRecipeBuilder, ManaInfusionRecipeBuilder, PetalRecipeBuilder, RuneAltarRecipeBuilder, TerraPlateRecipeBuilder
│   └── utils/                 # BotaniaIngredients
└── tags/                      # 2: FluidTypeTags, ItemTags
```
`addRecipes()` 直接接线的 33 个类：`BeamsRecipes`, `BloodAltarRecipes`, `BotaniaRecipes`, `DemonWillGeneratorRecipes`, `ElvenTradeRecipes`, `EternalGardenRecipes`, `EternalGardenSpecialRecipes`, `EternalWosRecipes`, `FadedDreamwoodRecipes`, `GaiaReactorRecipes`, `GemCuttingRecipes`, `HellForgeRecipes`, `MachineRecipes`, `ManaCircuitRecipes`, `ManaCondenserRecipes`, `ManaHatchRecipes`, `ManaMachineBlockRecipes`, `ManaMachineRecipes`, `ManaMachineUpgradeRecipes`, `ManaPoolRecipes`, `ManaReactorRecipes`, `ManaRecipes`, `ManaTransformerRecipes`, `MeteorCapturerRecipes`, `MeteorRitualGuideRecipes`, `PerfectMineKeyRecipes`, `RitualMechanicalRecipes`, `RuneAltarRecipes`, `SalvagingRecipes`, `TerraPlateRecipes`, `TwistCollapseRecipes`, `WishingWillRecipes`, `ZenithRecipes`。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 配方移除清单 | `data/recipe/ManaRecipeRemoval.java`（`final`，`REMOVED_RECIPE_IDS: List<String>` 共 34 条精确 ID，含 `extrabotany:pleiades_combat_maid_*` 四件、`apotheosis:salvaging/*`；`init()` 逐条 `RecipeRemovalHelper.remove(new RemoveFilter().id(recipeId))`） |
| GTAddon 移除入口 | `CTNHManaGTAddon.removeRecipes(Consumer<ResourceLocation> ignoredConsumer)`：先 `ManaRecipeRemoval.init()`，再用 `RemoveFilter` 删除 `bloodmagic:altar`、`botania:petal_apothecary`、`botania:runic_altar`、`botania:terra_plate`、`extrabotany:petal_apothecary`、`bloodmagic:soulforge`（均 `.type(...)`） |
| 配方重注册 | `CTNHManaGTAddon.changeId(Consumer<FinishedRecipe>)`：返回包装 provider，把输入配方 ID 改写为 `ctnhmana:<命名空间>/<路径>`（`CTNHMana.id(...)`）后交给下游 |
| GT/机器配方 | `data/recipe/` 顶层 33 个 `*Recipes` 类（由 `addRecipes()` 调用） |
| 元素仪式表 | `data/recipe/ElementRitualRecipes.java`（`ALL: List<Ritual>`，`Ritual(id, core, offerings, cost, ticks, result, trader)`、`Offering`）；`ElementRitualAltar` / `RitualMatch` 匹配与 EMI 展示共用，不经 `addRecipes()` 注册 |
| 花格箱元素映射 | `common/flowerbox/FlowerElements.java`（统一供物品提示、`ItemTags` 与 EMI 读取；元素 tag 在 `registry/CMTags`） |
| 跨 mod builder | `data/recipe/builder/{botania(5), bloodmagic(2), apotheosis(2)}` + `data/recipe/utils/BotaniaIngredients` |
| 条件与自定义逻辑（被配方引用） | `api/recipe/condition/*`、`api/recipe/customlogic/*` |
| datagen 接线 | `data/CMDatagen.java`：`REGISTRATE.addLangProcessor()` 后接 `LANG`→`EnglishLangHandler`、`CNLANG`→`ChineseLangHandler`、`FLUID_TAGS`→`FluidTypeTags`、`ITEM_TAGS`→`ItemTags` |
| SavedData（世界魔法状态） | `data/ManaData.java`（名 `ctnhmana_manadata`）：`PATHS = List.of("BT", "BM", "ARS", "GT")` 存 `ManaLevel`；`isZenithOpen` / `setZenithOpen`、`getBooleanTag` / `setBooleanTag`；`getShroudContactLevel()` 取 `GT` 路线 0..5，`hasInstrumentDiffuser()` / `hasAwakenedMachineSoul()` 由 `GT` 等级 >= 2 判定 |
| SavedData（法杖状态） | `data/ArcaneWandData.java`（名 `ctnhmana_arcane_wands`，所有维度读写主世界这一份）：`bind` / `remaining` / `startCooldown` / `finishCooldowns` 管理按玩家与技能 ID 的冷却；`unlockVersion` / `unlockWands` / `unlockAllWands` 管理个人与全局解锁计数 |
| tag 与 lang | `data/tags/ItemTags.java`（元素、符文阶级、尖塔升级、`APOTHEOSIS_GEMS`）、`data/tags/FluidTypeTags.java`（`BLOOD`）、`data/lang/{EnglishLangHandler, ChineseLangHandler, AHCCRuneLang}` |
| 材料 | `data/materials/BotaniaMaterials.java`（配合 `registry/CMMaterials` 与 `registry/GTMaterialAddon`） |

## CONVENTIONS
- 遵循模块主文档的动态包与注册对象规则：`addRecipes()` 产出为运行时动态包，`runData` 不生成对应 JSON。
- 移除只能走 CTNH-Lib `RecipeRemovalHelper.RemoveFilter`：`.id(String)` 精确 ID、`.type(String)` 匹配 `modid:类型`；顶层字段按 AND 组合，另有 `.not(...)` / `.or(...)`。精确 ID 批量维护在 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`。
- `apotheosis:salvaging/*` 的移除与重注册（经 `changeId(...)` 改挂到 `ctnhmana` 命名空间）必须与 `SalvagingRecipes` / `RuneSalvagingRecipes` 成对修改。
- 所有文案经 CTNH-Lib lang provider（`com.ctnhlang.CN` / `EN` 注解或 `Lang#translate()`）；lang handler 只做接线，不硬编码中文。
- `ITEM_TAGS` / `FLUID_TAGS` 用 `addOptional(ForgeRegistries.…getKey(...))` 写入，新增 tag 常量放 `registry/CMTags`。
- `ElementRitualRecipes.ALL` 是元素仪式匹配（`RitualMatch`）与 EMI 展示的唯一数据源；新增/调整仪式只改该表。
- `ManaData` 的通用标志走 `TAG_ZENITH_OPEN` / `tags`，`ArcaneWandData` 的冷却与解锁经其公开方法读写，调用方不直接改内部 `CompoundTag`。

## ANTI-PATTERNS
- 使用 `DataFilterPack.removeRecipeType` / `removeRecipe`，或自建 `Consumer<ResourceLocation>` 删除循环。
- 在 `ManaRecipeRemoval` + `CTNHManaGTAddon.removeRecipes` 之外用字符串 ID 删配方。
- 期望 `runData` 为 GT/动态配方产出 JSON。
- 用不变的 ID 重新注册被删配方（会被过滤），而不走 `changeId(...)`。
- 在 `ElementRitualAltar`、EMI 配方或其它类里另存一份元素仪式定义，而非读 `ElementRitualRecipes.ALL`。
- 直接写 `ManaData` / `ArcaneWandData` 的内部 NBT 字段，绕过公开 setter/方法。
- 手改 `src/generated/resources` 下的产物。

## SCOPE
数据定义与配方数据；游戏逻辑落在 `api/recipe/*`、`common/multiblock/` 与 `common/item/equipment/`，注册对象定义落在 `registry/*`。

## READ WHEN
- 编辑任意 `data/recipe/*`、`data/recipe/builder/*`、`ElementRitualRecipes` 或 `ManaRecipeRemoval`。
- 新增/修改 tag 或双语 lang 条目。
- 新增材料或改动 `ManaData` / `ArcaneWandData` 的持久化字段与方法。

## SOURCE OF TRUTH
- `com.magicbee.ctnhmana.data` 目录树与 `CTNHManaGTAddon.addRecipes()` / `removeRecipes()` / `changeId(...)`。
- CTNH-Lib 的 `tech.vixhentx.mcmod.ctnhlib.data.recipe.RecipeRemovalHelper`（`RemoveFilter` 语义以此为准）。

## WORKFLOW
1. 新增配方 → 在对应 `*Recipes` 类里写，并确认已在 `CTNHManaGTAddon.addRecipes()` 接线。
2. 删除外部配方 → 精确 ID 进 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`，按类型的进 `removeRecipes(...)`。
3. 元素仪式 → 改 `ElementRitualRecipes.ALL`；EMI/祭坛匹配自动共用。
4. tag/lang 改动跑 `:modules:CTNH-Mana:runData`；配方改动在游戏内或 `ConfigHolder.dev.dumpRecipes` 验证。
5. `data/recipe/*` 增删、builder 增减或移除规则变化时同步更新本文件。
