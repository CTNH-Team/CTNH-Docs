# CTNH-MANA DATA DOMAIN

## OVERVIEW
`data/` 是 CTNH-Mana 的数据层（58 个 Java 文件）：datagen 接线、`ManaData` 与 `ArcaneWandData` 两份 `SavedData`、`AbundanceProject` 丰饶献祭进度、`HyperlinkDestinations` 跨维度航点表、GT/跨 mod 配方源与 builder（含许愿池、魔导晶体与产魔花配方）、配方移除清单、tag 与双语 lang、材料定义。

## STRUCTURE
```text
data/
├── AbundanceProject.java, ArcaneWandData.java, CMDatagen.java, HyperlinkDestinations.java, ManaData.java
├── lang/                      # 3: AHCCRuneLang, ChineseLangHandler, EnglishLangHandler
├── materials/                 # 1: BotaniaMaterials
├── recipe/                    # 47: 顶层 37 + builder/9 + utils/1
│   ├── 34 个由 CTNHManaGTAddon.addRecipes() 直接调用；SalvagingRecipes 内再调 RuneSalvagingRecipes
│   ├── ManaRecipeRemoval.java          # 精确 ID 移除清单
│   ├── ElementRitualRecipes.java       # ALL 仪式表，供 ElementRitualAltar / RitualMatch / EMI 读取
│   ├── MagicCrystalRecipes.java        # 晶体基质/闪光魔导晶体/活性晶体与蚀晶昙花花药台配方
│   ├── WishingWillRecipes.java         # WISHING_RECIPES 共用查找配方，卡池与奖励由运行时代码生成
│   ├── builder/apotheosis/    # 2: GemCuttingRecipeBuilder, SalvagingRecipeBuilder
│   ├── builder/bloodmagic/    # 2: BloodAltarRecipeBuilder, TartaricForgeRecipeBuilder
│   ├── builder/botania/       # 5: ElvenTradeRecipeBuilder, ManaInfusionRecipeBuilder, PetalRecipeBuilder, RuneAltarRecipeBuilder, TerraPlateRecipeBuilder
│   └── utils/                 # BotaniaIngredients
└── tags/                      # 2: FluidTypeTags, ItemTags
```
`addRecipes()` 直接接线的 34 个类：`BeamsRecipes`, `BloodAltarRecipes`, `BotaniaRecipes`, `DemonWillGeneratorRecipes`, `ElvenTradeRecipes`, `EternalGardenRecipes`, `EternalGardenSpecialRecipes`, `EternalWosRecipes`, `FadedDreamwoodRecipes`, `GaiaReactorRecipes`, `GemCuttingRecipes`, `HellForgeRecipes`, `MachineRecipes`, `MagicCrystalRecipes`, `ManaCircuitRecipes`, `ManaCondenserRecipes`, `ManaHatchRecipes`, `ManaMachineBlockRecipes`, `ManaMachineRecipes`, `ManaMachineUpgradeRecipes`, `ManaPoolRecipes`, `ManaReactorRecipes`, `ManaRecipes`, `ManaTransformerRecipes`, `MeteorCapturerRecipes`, `MeteorRitualGuideRecipes`, `PerfectMineKeyRecipes`, `RitualMechanicalRecipes`, `RuneAltarRecipes`, `SalvagingRecipes`, `TerraPlateRecipes`, `TwistCollapseRecipes`, `WishingWillRecipes`, `ZenithRecipes`。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 配方移除清单 | `data/recipe/ManaRecipeRemoval.java`（`final`，`REMOVED_RECIPE_IDS: List<String>` 共 34 条精确 ID，含 `extrabotany:pleiades_combat_maid_*` 四件、`apotheosis:salvaging/*`；`init()` 逐条 `RecipeRemovalHelper.remove(new RemoveFilter().id(recipeId))`） |
| GTAddon 移除入口 | `CTNHManaGTAddon.removeRecipes(Consumer<ResourceLocation> ignoredConsumer)`：先 `ManaRecipeRemoval.init()`，再用 `RemoveFilter` 删除 `bloodmagic:altar`、`botania:petal_apothecary`、`botania:runic_altar`、`botania:terra_plate`、`extrabotany:petal_apothecary`、`bloodmagic:soulforge`（均 `.type(...)`） |
| 配方重注册 | `CTNHManaGTAddon.changeId(Consumer<FinishedRecipe>)`：返回包装 provider，把输入配方 ID 改写为 `ctnhmana:<命名空间>/<路径>`（`CTNHMana.id(...)`）后交给下游 |
| GT/机器配方 | `data/recipe/` 顶层 34 个 `*Recipes` 类（由 `addRecipes()` 调用） |
| 许愿池配方 | `data/recipe/WishingWillRecipes.java`（`CMRecipeTypes.WISHING_RECIPES` 单条查找配方 `ctnhmana:rune_feast`：输入 `WishPool.COST` 1 枚、`duration` `WishPool.DURATION` = 200 tick；卡池额外输入、十连 ×10 与整批奖励由 `WishingWill.recipeModifier` 在运行时写入） |
| 恶魔意志发电配方 | `data/recipe/DemonWillGeneratorRecipes.java`（`CMRecipeTypes.DEMON_WILL_GENERATOR_RECIPE` 的 `generator` 配方 `circuitMeta(0)` / `EUt(-1)` / `duration 66`，以及 `CMRecipeTypes.QUASAR_EYE` 的 `generator1` 配方：`Mana` 100000 mB、`EUt` 为 `-33,554,432 × 2`、`duration 200`，附 `consumption` / `tier` / `active` 数据键） |
| 魔导晶体与产魔花配方 | `data/recipe/MagicCrystalRecipes.java`（`mana_crystal_matrix` / `saturated_crystal_matrix` / `glimmering_mana_crystal` / `active_glimmering_mana_crystal` 与 `crystal_epiphyllum` 花药台）；`data/recipe/BotaniaRecipes.java` 的 `clockwork_dandelion` 花药台配方 |
| 元素仪式表 | `data/recipe/ElementRitualRecipes.java`（`ALL: List<Ritual>`，`Ritual(id, core, offerings, cost, ticks, result, trader)`、`Offering`）；`ElementRitualAltar` / `RitualMatch` 匹配与 EMI 展示共用，不经 `addRecipes()` 注册 |
| 花格箱元素映射 | `common/flowerbox/FlowerElements.java`（统一供物品提示、`ItemTags` 与 EMI 读取；元素 tag 在 `registry/CMTags`） |
| 跨 mod builder | `data/recipe/builder/{botania(5), bloodmagic(2), apotheosis(2)}` + `data/recipe/utils/BotaniaIngredients` |
| 条件与自定义逻辑（被配方引用） | `api/recipe/condition/*`、`api/recipe/customlogic/*` |
| datagen 接线 | `data/CMDatagen.java`：`REGISTRATE.addLangProcessor()` 后接 `LANG`→`EnglishLangHandler`、`CNLANG`→`ChineseLangHandler`、`FLUID_TAGS`→`FluidTypeTags`、`ITEM_TAGS`→`ItemTags` |
| SavedData（世界魔法状态） | `data/ManaData.java`（名 `ctnhmana_manadata`）：`PATHS = List.of("BT", "BM", "ARS", "GT")` 存 `ManaLevel`；`isZenithOpen` / `setZenithOpen`、`getBooleanTag` / `setBooleanTag`；共鸣表经 `resonanceOwner()` 统一读写主世界这份数据，`get()` 返回只读视图，`ChangeLevel(String, int)` 写入主世界表；`getShroudContactLevel()` 取 `GT` 路线（空表时 -1，否则夹到 0..5），`hasInstrumentDiffuser()` / `hasAwakenedMachineSoul()` 由 `GT` 等级 >= 2 判定，`hasIndustrialBroadcaster()` 由 `GT` 等级 >= 4 判定；`abundance` 字段承载 `AbundanceProject` 并随 `ManaData` 持久化 |
| 丰饶献祭进度 | `data/AbundanceProject.java`（常量 `TYPES` = 20、`PER_TYPE` = 10 万、`GOAL` = 200 万）：`start()` / `started()` / `total()` / `amounts()` / `complete()` 与 `offer(Item, int, boolean simulate)`；按注册物品统计，单种上限 10 万、总量上限 200 万，`offer` 只计入实际收下部分并跳过 NBT 差异；进度由 `AbundanceHatch` 与 `ShroudUi` 读写 |
| SavedData（超链接航点） | `data/HyperlinkDestinations.java`（名 `ctnhmana_hyperlink_destinations`，存放在主世界、所有维度共用）：`Set<GlobalPos>` 只保存坐标；`Destination.hasLinkedCard()` 标记有效机器；`update(MetaMachine)` / `remove(MetaMachine)` / `remove(ServerLevel, BlockPos)` 在服务端主线程维护航点；`navigate(ServerPlayer)` 从快照随机抽取已绑定卡片的机器并寻找附近安全落点，单次最多加载 3 个冷区块，传送失败不消耗目标 |
| SavedData（法杖状态） | `data/ArcaneWandData.java`（名 `ctnhmana_arcane_wands`，所有维度读写主世界这一份）：`bind` / `remaining` / `startCooldown` / `finishCooldowns` 管理按玩家与技能 ID 的冷却；`unlockVersion` / `unlockWands` / `unlockAllWands` 管理个人与全局解锁计数 |
| tag 与 lang | `data/tags/ItemTags.java`（元素、`TIER1_RUNES`..`TIER5_RUNES` 符文阶级、尖塔升级、`APOTHEOSIS_GEMS`）、`data/tags/FluidTypeTags.java`（`BLOOD`）、`data/lang/{EnglishLangHandler, ChineseLangHandler, AHCCRuneLang}` |
| 材料 | `data/materials/BotaniaMaterials.java`（配合 `registry/CMMaterials` 与 `registry/GTMaterialAddon`） |

## CONVENTIONS
- 遵循模块主文档的动态包与注册对象规则：`addRecipes()` 产出为运行时动态包，`runData` 不生成对应 JSON。
- 移除只能走 CTNH-Lib `RecipeRemovalHelper.RemoveFilter`：`.id(String)` 精确 ID、`.type(String)` 匹配 `modid:类型`；顶层字段按 AND 组合，另有 `.not(...)` / `.or(...)`。精确 ID 批量维护在 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`。
- `apotheosis:salvaging/*` 的移除与重注册（经 `changeId(...)` 改挂到 `ctnhmana` 命名空间）必须与 `SalvagingRecipes` / `RuneSalvagingRecipes` 成对修改。
- 所有文案经 CTNH-Lib lang provider（`com.ctnhlang.CN` / `EN` 注解或 `Lang#translate()`）；lang handler 只做接线，不硬编码中文。
- `ITEM_TAGS` / `FLUID_TAGS` 用 `addOptional(ForgeRegistries.…getKey(...))` 写入，新增 tag 常量放 `registry/CMTags`。
- `ElementRitualRecipes.ALL` 是元素仪式匹配（`RitualMatch`）与 EMI 展示的唯一数据源；新增/调整仪式只改该表。
- `ManaData` 的通用标志走 `TAG_ZENITH_OPEN` / `tags`，`ArcaneWandData` 的冷却与解锁经其公开方法读写，调用方不直接改内部 `CompoundTag`。
- 共鸣表由 `resonanceOwner()` 统一落到主世界 `ManaData`，虚境之门开启状态与丰饶献祭进度仍按维度保存；跨维度读取共鸣走 `get()` 或 `getShroudContactLevel()`，不要直接遍历各维度存档。
- `HyperlinkDestinations` 只存 `GlobalPos`、不持有机器、区块或玩家引用；机器增删与拔卡通过 `update` / `remove` 维护航点，传送选点只读主世界这份表并通过 `Destination.hasLinkedCard()` 复核机器状态。
- `AbundanceProject.offer` 同时承担模拟与结算：`simulate=true` 不修改进度，实际结算只增加实际接收的数量，上限与种类约束由项目自身维护。
- `WishingWillRecipes` 只注册共用 `WISHING_RECIPES` 查找配方，权重、循环保底与奖励组统一来自 `WishPool`，额外输入与整批奖励在 `WishingWill.recipeModifier` 运行时追加；不要在静态配方里写死卡池奖励。
- `MagicCrystalRecipes` 串联晶体基质 → 饱和晶体基质 → 闪光/活性闪光魔导晶体，`BotaniaRecipes` 注册 `clockwork_dandelion` 花药台配方；两处均经 `data/recipe/builder/`（`PetalRecipeBuilder` 等）生成并随 `addRecipes()` 接线。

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
- 编辑任意 `data/recipe/*`、`data/recipe/builder/*`、`ElementRitualRecipes`、`ManaRecipeRemoval`、`WishingWillRecipes` 或 `MagicCrystalRecipes`。
- 新增/修改 tag 或双语 lang 条目。
- 新增材料或改动 `ManaData` / `ArcaneWandData` / `AbundanceProject` / `HyperlinkDestinations` 的持久化字段与方法。

## SOURCE OF TRUTH
- `com.magicbee.ctnhmana.data` 目录树与 `CTNHManaGTAddon.addRecipes()` / `removeRecipes()` / `changeId(...)`；`data/ManaData.java`、`data/AbundanceProject.java`、`data/HyperlinkDestinations.java`。
- CTNH-Lib 的 `tech.vixhentx.mcmod.ctnhlib.data.recipe.RecipeRemovalHelper`（`RemoveFilter` 语义以此为准）。

## WORKFLOW
1. 新增配方 → 在对应 `*Recipes` 类里写，并确认已在 `CTNHManaGTAddon.addRecipes()` 接线。
2. 删除外部配方 → 精确 ID 进 `ManaRecipeRemoval.REMOVED_RECIPE_IDS`，按类型的进 `removeRecipes(...)`。
3. 元素仪式 → 改 `ElementRitualRecipes.ALL`；EMI/祭坛匹配自动共用。
4. tag/lang 改动跑 `:modules:CTNH-Mana:runData`；配方改动在游戏内或 `ConfigHolder.dev.dumpRecipes` 验证。
5. `data/recipe/*` 增删、builder 增减或移除规则变化时同步更新本文件。
