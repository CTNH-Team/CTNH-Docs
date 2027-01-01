# CTNH-CORE DATA DOMAIN

## OVERVIEW
`src/generated/resources` 的数据生成源码（146 个 Java 文件）：按 age/chain/域拆分的配方生成器、tags、材料（25 个材料集）与世界生成 provider。

## STRUCTURE
```text
data/
|-- CTNHCoreDatagen.java          # datagen 入口
|-- CTNHMaterialFlags.java
|-- CreateRecipeTypes.java        # mechanicalTier 用 Math.min(tier, 5)，不是 *2
|-- item/                         # CrystalItems
|-- machines/                     # GTNNMachines
|-- materials/                    # 25 个材料集：BauxiteProcessingMaterials、BoronChainMaterials、GoldChainMaterials、NaquadahMaterials、PlatinumLineMaterials、RareEarthMaterials、SecondMaterials、SpecialMaterials、WetWareLineMaterials、ZrHfSeparationMaterials ...
|-- tags/                         # CTNHBiomeTagsProvider, CTNHEntityTypeTagsProvider, CTNHExtraBlockTagsProvider, CTNHExtraFluidTagsProvider, CTNHExtraItemTagsProvider, ItemTags, StoneTags, TagClearHelper
|-- worldgen/                     # CTNHBiomeModifiers（remove_worldgen_ores / remove_ancient_debris 与 worldgen_removal_biomes / worldgen_removal_ores 可选移除 tag）
`-- recipe/
    |-- CTNHCoreRecipeAddition.java  # addRecipes() 分发根
    |-- RecipeRemoval.java           # 只登记 ID 过滤规则（通用过滤在 CTNH-Lib）
    |-- WaferRecipes.java            # 精密电路晶圆掩膜
    |--（33 个顶层类）
    |-- age/                      # 10：LV..ZPM, PrimitiveKinetic
    |-- chain/                    # 30：AlumiumChain, BoronChain, BrineChain ...
    |-- cogniassembly/            # WetwareCircuit
    |-- create/                   # CafeRecipes, CreateOreExcavationRecipes, CreateRecipeJsonHelper, CreateRecipes, CreateVintageRecipe, DieselGeneratorRecipes
    |-- generated/                # HyperRotorRecipes
    |-- immersiveaircraft/        # ImmersiveAircraftRecipes
    |-- mana/                     # DigesterRecipes, MiscManaRecipes, TwistedFusionRecipes
    |-- migrated/                 # AE2ScriptRecipe, AvaritiaScriptRecipes, BioScriptRecipes, GtceuScriptRecipes
    |-- modmodify/                # EIORecipes
    |   `-- omnicells/            # QuantumOmniRecipes
    |-- multiblock/               # 10：AcceleratorRecipes, AstronomicalObservatoryRecipes, NaquadahReactorRecipes ...
    |-- utils/                    # ComputationModifier, KeepIngredientRecipeHelper, NuclearComposition
    `-- wood/                     # WoodMachineRecipes, WoodTypeEntries, WoodTypeEntry
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Datagen 入口 | `data/CTNHCoreDatagen.java` |
| 配方分发根 | `data/recipe/CTNHCoreRecipeAddition.java` |
| 铝土矿链 | `data/materials/BauxiteProcessingMaterials.java`（IMPURE/PURE_SODIUM_ALUMINATE_SOLUTION, RED_MUD, TITANYL_SULFATE）, `data/recipe/chain/AlumiumChain.java` |
| 硼链 | `data/materials/BoronChainMaterials.java`, `data/recipe/chain/BoronChain.java` |
| 金链材料 | `data/materials/GoldChainMaterials.java` |
| 晶圆/精密电路 | `data/recipe/WaferRecipes.java` |
| Create 动力换算 | `data/CreateRecipeTypes.java`（tier 换算） |
| 按 age 的配方 | `data/recipe/age/`（LV..ZPM, PrimitiveKinetic） |
| 加工链 | `data/recipe/chain/`（30 条链） |
| Create/联动配方 | `data/recipe/create/`, `data/recipe/immersiveaircraft/`, `data/recipe/multiblock/` |
| 木材机器配方 | `data/recipe/wood/` |
| 迁移/脚本配方 | `data/recipe/migrated/` |
| 修改他 mod 配方 | `data/recipe/modmodify/`, `data/recipe/modmodify/omnicells/` |
| Mana 桥接配方 | `data/recipe/mana/`（`MiscManaRecipes` 的烹饪锅配方、`HELL_FORGE_RECIPES` 的 `wither_soul_vial` 配方与 `MANA_TRANSFORMER_RECIPES` 锭转换、`DigesterRecipes`, `TwistedFusionRecipes`） |
| 生成的配方 Java | `data/recipe/generated/` |
| 配方辅助 | `data/recipe/utils/` |
| 材料 | `data/materials/`（25 个材料集）, `data/CTNHMaterialFlags.java` |
| Tags/世界生成 | `data/tags/`, `data/worldgen/`（`CTNHBiomeModifiers` 写出 `ctnhcore:remove_worldgen_ores` / `ctnhcore:remove_ancient_debris` 与 `ctnhcore:worldgen_removal_biomes` / `ctnhcore:worldgen_removal_ores`） |
| 物品/方块 tag provider | `data/tags/ItemTags.java`（含 `DRUMS`）、`data/tags/StoneTags.java`，由 `CTNHCoreDatagen` 的 `ProviderType.ITEM_TAGS` / `BLOCK_TAGS` 接线 |

## CONVENTIONS
- `src/generated/resources` 由 `:modules:CTNH-Core:runData` 产出；绝不手工编辑生成的 JSON。
- 物品 tag：`CTNHCoreDatagen` 把 `ProviderType.ITEM_TAGS` 接到 `ItemTags::init`（`BLOCK_TAGS` 接 `StoneTags::init`）。`data/tags/ItemTags.java` 定义 `DRUMS`（`ctnhcore:drums`），收 `GTMachines` 的 8 种桶（`WOODEN_DRUM`、`BRONZE_DRUM`、`STEEL_DRUM`、`ALUMINIUM_DRUM`、`STAINLESS_STEEL_DRUM`、`GOLD_DRUM`、`TITANIUM_DRUM`、`TUNGSTENSTEEL_DRUM`），产出 `src/generated/resources/data/ctnhcore/tags/items/drums.json`；客户端 Ponder 按该 tag 绑定 `drum/common`，新增桶变体加入该 tag 即可。
- 经 `CTNHCoreGTAddon.addRecipes()` 注册的 GT/GMT 配方属运行时动态数据包（`GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`）：`runData` 对其**不产出 JSON**，它们不出现在 `src/generated/resources` 是预期行为，不是失败。完整声明见模块主文档 CONVENTIONS。
- 配方生成器按 age、chain、Create/联动、迁移脚本、mod 修改、mana 桥接、多方块与木材域拆分。
- 配方删除：`data/recipe/RecipeRemoval.java` 只登记过滤规则（`id`/`idRegex`/`mod`/`type`/`not`/`or`），通用过滤与 `RecipeManager.apply()` 注入由 CTNH-Lib `RecipeRemovalHelper`（`mixin/RecipeManagerApplyMixin`）提供，Core 侧不重复实现。动态配方刻意不过滤。GT 配方删除的 id 含配方类型路径（GT `FinishedRecipe#getId()` 为 `gtceu:<recipeType>/<name>`），按 `gtceu:centrifuge/<name>`、`gtceu:shaped/<name>` 这类完整 id 登记。
- 覆写 GTCEu 工作台配方经 `VanillaRecipeHelper.addShapedRecipe`：它会给 id 自动补配方类型前缀（`shaped/`），所以传 `CTNHCore.id("crafttable/<name>")` 这类不含前缀、且与 `RecipeRemoval.gtceuRemovals()` 删除的 `gtceu:shaped/<name>` 不重名的值（如 ULV 机器外壳、LV 热力离心机）。同一产物不同来源的配方 id 必须唯一，否则 Forge provider 以 `Duplicate recipe ignored with ID` 丢弃后注册的那条；`PrimitiveKineticAgeRecipes` 的焦炉砖与焦黑砖两条烧炼各自用独立 id。
- 引用物品/方块/流体**必须**使用静态注册对象（`GTMaterials.Iron`, `CTNHBlocks.*`, `TagPrefix.ingot`, `AEItems.X` 等），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找，除非该对象不存在。见模块主文档 CONVENTIONS。
- `MiscManaRecipes`：烹饪锅配方（`cooking/miracle_preserves`、`cooking/collapse_layer_pancake`、`cooking/iridescent_candy`）经 `CookingPotRecipeBuilder.save(provider, id)` 写出；`HELL_FORGE_RECIPES` 的 `wither_soul_vial` 以 `HellForgeCondition(450)` 为条件，消耗下界之星块、`REAGENT_BLOOD_LIGHT`、`REAGENT_BINDING`、`EIOItems.EMPTY_SOUL_VIAL` 与 6666 mB `BloodMagicFluids.DOUBT_FLUID`，产出装有 `minecraft:wither` 的 `EIOItems.FILLED_SOUL_VIAL`（`EUt(8000)`、200 tick、`circuitMeta(1)`）；`registerIngotConversions` 为 9 种材料（`Gold`、`Silver`、`Copper`、`Iron`、`Steel`、`Cupronickel`、`RedstoneAlloy`、`Aluminium`、`Manganese`）两两配对生成 `MANA_TRANSFORMER_RECIPES` 锭转换（1 锭→1 锭、跳过同种，共 72 条），输出由 `circuitMeta(i + 1)` 按数组下标选定，带 `ZenithCondition(true, "GT", 1)`、不消耗 `ExtraBotanyBlocks.dimensionCatalyst`、`VA[MV]`、20 tick。
- `CreateRecipeTypes` 的 mechanicalTier 换算为 `Math.min(GTUtil.getTierByVoltage(EUt), 5)`，适用于 MECHANICAL_PRESSOR/MIXER/CENTRIFUGE/SIFTER/LATHE。
- 铝土矿材料：`IMPURE_SODIUM_ALUMINATE_SOLUTION` 公式 `(TiO2)(?)+4NaAl(OH)4+nH2O`、`PURE_SODIUM_ALUMINATE_SOLUTION` `NaAl(OH)4+H2O`、`RED_MUD` `(TiO2)(Fe(OH)3)(?)+nH2O`、`SODIUM_HYDROXIDE_BAUXITE` `(TiO2)(?)(Al2O3)2+4NaOH+nH2O` 等；lang 键 `impure/pure_sodium_aluminate_solution`。
- AlumiumChain 离心电压：绿蓝宝石/蓝宝石/红宝石 `VA[HV]`，硅/镁 `VA[MV]`。
- 硼链材料：`LEACHED_BORAX_SOLUTION`（`2NaCl+4H3BO3+nH2O`，酸浸硼砂溶液）、`BORON_TRIOXIDE`、`LEACHED_OLIVINE_SOLUTION`（`MgCl2+FeCl3+nH2O`，酸浸橄榄石溶液）、`MAGNESIUM_HYDROXIDE`（`Mg(OH)2`）、`IRON_HYDROXIDE`（`Fe(OH)3`）。
- 硼链配方：硼砂酸浸与蒸馏走 `LEACHED_BORAX_SOLUTION`；`BoronChain` 同时产出镁线——菱镁矿煅烧、盐酸浸取菱镁矿/氧化镁、橄榄石酸浸与碱沉、氢氧化镁/氢氧化铁转氯化物与煅烧、氯化镁与氧化镁电解。

## ANTI-PATTERNS
- 手工编辑 `src/generated/resources`；应改 datagen Java 后跑 `runData`。
- 把宽泛的跨 mod 配方塞进 feature 模块；Core 才是聚合方。
- 新增加工链却不注册进分发根（`CTNHCoreRecipeAddition`）。
- 在 Core 侧重新实现配方删除的通用过滤逻辑（已由 CTNH-Lib `RecipeRemovalHelper` 提供）。
- 用无输入输出的空 `recipeBuilder(id).save()` 冒充删除上游配方；删除一律走 `RecipeRemoval` 按真实 id 登记。
- 直接把方块标签（如 `minecraft:soul_fire_base_blocks`）当物品 `Ingredient` 传入；`Registries.ITEM` 下的同名标签为空，会生成匹配不到任何输入的 `Ingredient`，须引用标签内的方块物品或其物品标签。

## SCOPE
适用于 `src/main/java/io/github/cpearl0/ctnhcore/data` 及其子包。

## READ WHEN
- 在 Core 中新增或修改配方、tags、材料或世界生成 provider。
- 排查生成的资源与 datagen 输出不一致。

## SOURCE OF TRUTH
- `data/CTNHCoreDatagen.java`、`data/recipe/CTNHCoreRecipeAddition.java` 与 `data/recipe/` 下的 provider。
- 生成产物：`src/generated/resources`。

## WORKFLOW
1. 找到匹配的配方域（age/chain/create/migrated/modmodify/mana/multiblock/wood）。
2. 改生成器，然后跑 `:modules:CTNH-Core:runData`。
3. 检查生成资源 diff；datagen 后跑 `spotlessCheck`。
