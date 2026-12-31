# CTNH-CORE REGISTRY DOMAIN

## OVERVIEW
Core 的 Registrate 注册面（47 个 Java 文件：根包 26 + 子包 21）：物品、方块、方块实体、创造栏、tags、模型、配方类型/修饰符/条件、GTCEu 机器与多方块、材料、矿石、流体矿脉、世界生成层与音效。GT/GCYM 机器的定义改写与精准装配线装在 `GTMachineModify`。

## STRUCTURE
```
registry/
|-- CTNHRegistrate.java        # registrate 根（extends CNRegistrate）
|-- CTNHRegistration.java      # 注册入口（abstract，提供 REGISTRATE 单例）
|-- CTNHItems.java / CTNHBlocks.java / CTNHBlockEntities.java / CTNHMultiblockMachines.java
|-- CTNHCreativeModeTabs.java / CTNHTags.java / CTNHModels.java / CTNHModelLayers.java / CTNHRenders.java
|-- CTNHRecipeTypes.java / CTNHRecipeModifiers.java / CTNHRecipeConditions.java / CTNHRecipeCategories.java / CTNHRecipes.java
|-- CTNHChanceLogic.java / CTNHGuiTextures.java
|-- CTNHDamageTypes.java / CTNHDimensionMarkers.java / CTNHWorlds.java
|-- CTNHElements.java / CTNHMaterialFlags.java (注册层)
|-- CTNHFluidVeins.java / CTNHOres.java / CTNHTagPrefixes.java / CTNHWorldgenLayers.java
|-- adventure/                 # CTNHEnchantments
|-- jade/                      # CTNHJadePlugin（Jade 注册已整体注释停用，见 api 域文档）
|-- machines/                  # CTNHMachines, GTMachineModify（LARGE_ASSEMBLER -> MultiblockComputationMachine + PRECISION_ASSEMBLY_RECIPES）
|   `-- multiblock/            # GTNNMultiblocks, HyperPlasmaTurbineRegister, Mechanical, MultiblocksA/B/C, WindPowerArrayRegister；配方驱动多方块基类为 RecipeElectricMultiblockMachine 或其子类
|-- material/                  # CTNHMaterialBlocks, CTNHMaterialFlags, CTNHMaterials, GTMaterialAddon
|-- ores/                      # AetherOres, EndOres, NetherOres, OverworldOres, TwilightForestOres
`-- sound/                     # CTNHSoundEvents（easter_egg_clown）
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Registrate/根 | `registry/CTNHRegistrate.java`, `registry/CTNHRegistration.java` |
| 物品/方块/方块实体 | `registry/CTNHItems.java`, `registry/CTNHBlocks.java`, `registry/CTNHBlockEntities.java` |
| 创造栏/tags/模型 | `registry/CTNHCreativeModeTabs.java`, `registry/CTNHTags.java`, `registry/CTNHModels.java`, `registry/CTNHModelLayers.java` |
| GTCEu 机器 | `registry/machines/CTNHMachines.java`；多方块在 `registry/machines/multiblock/` 与 `registry/CTNHMultiblockMachines.java` |
| 亚尔夫海姆传送门主控 | `registry/CTNHMultiblockMachines.java` 的 `ALFHEIM_PORTAL_CONTROLLER`（`AlfheimPortalMachine::new`，中文名 `"亚尔夫海姆传送门主控"`，`GTRecipeTypes.DUMMY_RECIPES`，5×5 微光活木原木门框加一个能源仓；外壳模型 `botania:block/glimmering_livingwood_log` / `gtportal:block/single_dimensional_portal_controller_overlay`） |
| 精准装配线 | `registry/machines/GTMachineModify.java#modifyGTAssembly()` —— `GCYMMachines.LARGE_ASSEMBLER` 的 supplier 为 `MultiblockComputationMachine::new`，把 `CTNHRecipeTypes.PRECISION_ASSEMBLY_RECIPES` 追加进 recipeTypes，并装专属图案与 `assemblyRecipeModifier`（精密组装走 `OC_NON_PERFECT`，其余先 `PARALLEL_HATCH` 再超频） |
| GT/GCYM 机器改写 | `registry/machines/GTMachineModify.java`：`init()` 给 22 台 GCYM 机器设 `{GCYM_REDUCTION, PARALLEL_HATCH, OC_NON_PERFECT, BATCH_MODE}` 并追加 `gcymReduction`（配方耗时 ×0.8、耗能 ×0.6）tooltip；`modifyCleanroom()` 使清洁室高度超过长或宽时停工；`modifyOxygenGenerators()` 给燃烧/燃气/蒸汽轮机家族追加 CTNH-Astral `CARecipeModifiers.environmentRequirements(OxygenCondition::new)`；`PRIMITIVE_BLAST_FURNACE` 的配方类型为单一 `DUMMY_RECIPES` |
| 物品 tooltip 声明 | `registry/CTNHItems.java` 的 `@CN`/`@EN` + `Lang` 字段（类级 `@Suffix("tooltip")` 拼 lang 键），经 `.onRegister(attach(new TooltipBehavior(...)))` 挂载；`GTMachineModify` 的 `@Prefix("multiblock")` + `@Suffix("tooltip")` 同理 |
| 配方驱动多方块基类 | `registry/machines/multiblock/*.java` 的 `REGISTRATE.multiblock(name, factory)`：factory 为 `RecipeElectricMultiblockMachine` 或其子类（如 `FactoryMachine`, `BioMachine` 等自定义机器直接注册；无自定义行为时用 `RecipeElectricMultiblockMachine::new`）；线圈机 `CoilWorkableElectricMultiblockMachine::new`；类型判断在 `registry/CTNHRecipeModifiers.java#ebfOverclock()` |
| 材料/世界生成 | `registry/material/CTNHMaterials.java`, `registry/material/GTMaterialAddon.java`, `registry/CTNHTagPrefixes.java`, `registry/CTNHOres.java`, `registry/CTNHFluidVeins.java`, `registry/CTNHWorldgenLayers.java` |
| 配方类型/修饰符/条件 | `registry/CTNHRecipeTypes.java`, `registry/CTNHRecipeModifiers.java`, `registry/CTNHRecipeConditions.java`, `registry/CTNHRecipeCategories.java` |
| 发酵罐 | `registry/machines/CTNHMachines.java` 的 `FERMENTATION_INPUT`/`FERMENTATION_OUTPUT`（`fermentation_input`/`fermentation_output`，MV，`FermentationInputPartMachine`/`FermentationOutputPartMachine`，能力 `CTNHPartAbility.FERMENTATION_INPUT`/`FERMENTATION_OUTPUT`）；`MultiblocksA.FERMENTING_TANK`/`LARGE_FERMENTING_TANK`（`CTNHRecipeTypes.FERMENTING`，`FermentingTankMachine::recipeModifier` + `GTRecipeModifiers::ebfOverclock`） |
| 附魔 | `registry/adventure/CTNHEnchantments.java` |
| Jade（停用） | `registry/jade/CTNHJadePlugin.java` —— `init()` 全体注释，当前不注册任何 provider |
| 音效 | `registry/sound/CTNHSoundEvents.java` |

## CONVENTIONS
- 注册类统一 `CTNH` 前缀。
- **中文名在注册处声明**（本域最重要的写法）：
  - 纯方块在 `CTNHBlocks` 注册时传入 `cnName`：`createCoilBlock(ICoilType, cnName)`、`createFireboxCasing(BoilerFireboxType, cnName)`、`createTurbineRotorBlock(name, R, G, B, A, cnName)`、`createRotateCasing(name, map, cnName)`（`(name, map)` 形参等价于 `cnName = null`，不声明中文名），内部统一 `.cnlang(cnName)`。
  - 普通多方块在 registrate 链上直接 `.cnLangValue("中文名")`（如 `GTNNMultiblocks.CHEMICAL_PLANT` = `"埃克森美孚化工厂"`、`MultiblocksA` 的 `"屠宰场"`/`"焦化塔"`/`"发酵罐"`/`"大型发酵罐"`、`Mechanical` 的五个机械厂）。
  - 工厂方法同样要求 `cnName` 形参：`WindPowerArrayRegister.register(name, tier, casing, frame, renderCasing, cnName)`、`MultiblocksA.registerPhotovoltaicPowerStation(tier, basicRate, photovoltaicBlock, cnName)`、`utils/CTNHMachineUtils.registerLargeCombustionEngine(..., cnName)`。
  - 分级机器走 `utils/CTNHMachineUtils.registerTieredMachines(name, cnname, factory, builder, tiers...)`，内部 `.cnLangValue(VNF[tier] + cnname)`。
  - `CTNHMachines` 中 50 个分级机器/仓室用 `@Key("block.ctnhcore.*")` + `@CN` + `Lang` 字段逐级声明中文名（无公式）；不要以它们为模板新增内容。
  - lang 键名与玩家可见文案保持不变；方块的 `cnlang`/`cnLangValue` 只影响生成的中文 lang 条目。
- 大型多方块注册文件使用 `spotless:off/on`；保留该局部格式化边界。
- **版权尾行**：`CTNHRegistrate` 构造为 `super(CTNHCore.MODID, new CTNHCopyright(""))` —— 空后缀表示品牌行只含 `CTNH`（文案键 `ctnhlib.tooltip.added_by`）。`CTNHMultiblockMachineBuilder#register()` 给每台经 `REGISTRATE.multiblock(...)` 注册的多方块在 tooltip 末尾追加分隔线与 `CNRegistrate.copyrightTooltip()`；要换自定义尾行用 `.addUnderTooltip("<lang key>")`（该键替换版权行）。版权行由构建器统一挂载，注册链上不要重复添加。
- **`MultiblocksA.FERMENTING_TANK` 图案**：空格位为 `Predicates.any()`、中轴 `O` 位为 `Predicates.air()`；内腔允许放方块，中轴保持通气。空格位保持 `Predicates.any()`，不要把内腔整体限制为空气。`FERMENTING_TANK` 与 `LARGE_FERMENTING_TANK` 的图案对 `CTNHPartAbility.FERMENTATION_INPUT`/`FERMENTATION_OUTPUT` 各设 `setExactLimit(1)`，`FERMENTING_TANK` 另设 `PartAbility.MUFFLER` 与 `PartAbility.MAINTENANCE` 各 `setExactLimit(1)`。
- **发酵罐注册**：`FERMENTATION_INPUT` / `FERMENTATION_OUTPUT` 为 MV 级单方块接口，中文名分别 `"发酵罐输入接口"` / `"发酵罐输出接口"`（`.cnLangValue` 声明）；`FERMENTING_TANK`（`"发酵罐"`）与 `LARGE_FERMENTING_TANK`（`"大型发酵罐"`）的 `cnLangValue` 直接写在 registrate 链上。
- `CTNHCoreGTAddon.initializeAddon()` 初始化物品、方块、方块实体与方块映射；后续 hook 注册 tag prefix、元素、矿石/流体矿脉、世界生成层、配方与配方删除。
- `CTNHRegistrate` 与 `CTNHRegistration` 并存：`CTNHRegistration` 是装配 registrate 的入口（`REGISTRATE` 单例），不是重复实现。
- 音效经 `CommonProxy.init()` 中的 `CTNHSoundEvents.SOUND_EVENTS` 注册；对应 `sounds.json` 与音频资源在 `src/main/resources/assets/ctnhcore/`。
- 引用物品/方块/流体**必须**使用静态注册对象（`GTMaterials.Iron`, `CTNHBlocks.*`, `TagPrefix.ingot`, `AEItems.X` 等），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries.ITEMS/BLOCKS/FLUIDS.getValue(...)`；字符串 ID 仅限无注册对象的场景（上游 mod 专属 ID、配方 ID、tag key、维度 ID）。
- GT/GMT 配方属运行时动态数据包（`*GTAddon.addRecipes()` → `GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其不产出 JSON。
- **配方驱动多方块基类**：需要配方类型/机器模式页签的电力多方块，注册 factory 的类必须是 `RecipeElectricMultiblockMachine` 或其子类（无自定义行为时直接用 `RecipeElectricMultiblockMachine::new`，否则用 `FactoryMachine::new`、`BioMachine::new` 等自定义子类），并照常在链上 `.recipeTypes(...)`。`RecipeElectricMultiblockMachine extends RecipeMultiblockMachine`，后者 `implements IRecipeLogicMachine`。`WorkableElectricMultiblockMachine` 只 `extends WorkableMultiblockMachine`、**不**实现 `IRecipeLogicMachine`，用它注册会导致模式页签不显示、已注册配方类型不生效（`IFancyUIMachine.attachSideTabs()` 仅在 `instanceof IRecipeLogicMachine && getRecipeTypes().length > 1` 时挂 `MachineModeFancyConfigurator`）。线圈多方块用其子类 `CoilWorkableElectricMultiblockMachine::new`（`extends RecipeElectricMultiblockMachine`）。
- `CTNHRecipeModifiers.ebfOverclock()` 的类型判断对象为 `RecipeElectricMultiblockMachine`；线圈机器匹配失败时经 `RecipeModifier.nullWrongType(CoilWorkableElectricMultiblockMachine.class, machine)` 报类型错误。
- **产出型 / 发电机配方修饰符链**：`utils/CTNHMachineUtils.registerEfficiencyGeneratorMachines(name, recipeType, recipeModifier, ...)` 在链上写 `.recipeModifiers(GTRecipeModifiers.TIER_CHECK, recipeModifier)`，调用方传 `EfficiencyGeneratorMachine::recipeModifier`（`CTNHMachines.NAQUADAH_REACTOR`）。需要显式覆盖配方类型的产出型多方块用 `.recipeModifiers(true, GTRecipeModifiers.TIER_CHECK, <MachineClass>::recipeModifier)`：`HyperPlasmaTurbineRegister` 的 `hyper_plasma_turbine`（`HyperPlasmaTurbineMachine::recipeModifier`）与 `MultiblocksA` 的 `CHEMICAL_GENERATOR`（`ChemicalGeneratorMachine::recipeModifier`）。
- 精准装配线：`GTMachineModify` 在 `modifyGTAssembly()` 改写原版 `GCYMMachines.LARGE_ASSEMBLER` 定义 —— supplier 替换必须在机器注册之后、tooltip 构建之前。
- **材料集初始化顺序**：`CTNHMaterials.init()` 按依赖顺序调用各材料集的 `init()`，`NaquadahMaterials` 排在最前（其 `EnrichedNaquadahOxideMixture` / `NaquadriaOxideMixture` 字段被 `Naquadah` 的 `OreProperty` 与多条加工链引用）。`CTNHMaterials.addOre(main, companion)` 的两参形式把伴生矿同时设为直熔产物、伴生矿与分离产物；`companion == null` 说明前置材料集的 `init()` 还没跑，此时经 `CTNHCore.LOGGER.error` 报错并返回，避免 `OreProperty` 丢掉这三类产物；新增依赖伴生矿字段的材料集要排到其前置材料集之后。

## ANTI-PATTERNS
- 手工重排受 spotless 开关保护的大型多方块注册段。
- 从 registry 与 `CommonProxy` 两条路径注册同一条目。
- 在别处重复 `GTMachineModify` 的 supplier 改写；保持单点变更。
- 给已支持注册处声明中文名的方块/多方块再补 `@Key("block.ctnhcore.*")` + `Lang` 字段伪造翻译。
- 删除注册对象后留下悬空 lang 条目。
- 用 `WorkableElectricMultiblockMachine::new` 注册需要配方类型的多方块（不实现 `IRecipeLogicMachine`，模式页签不显示、配方类型不生效）；正确做法是用 `RecipeElectricMultiblockMachine` 或其子类。

## SCOPE
`modules/CTNH-Core/src/main/java/io/github/cpearl0/ctnhcore/registry/` 及其全部子包。

## READ WHEN
- 在 Core 中新增或修改物品、方块、机器、配方类型、材料、音效或世界生成注册
- 需要给方块/多方块/分级机器补中文名或改翻译声明方式

## SOURCE OF TRUTH
- `registry/CTNHRegistrate.java`, `registry/CTNHRegistration.java` 与 `CTNHCoreGTAddon.java` 的 hook 顺序。
- 生成数据：`data/` 下的 provider 与 `src/generated/resources`。
- 音效：`registry/sound/CTNHSoundEvents.java` 与 `src/main/resources/assets/ctnhcore/sounds.json`。

## WORKFLOW
1. 定位条目所属注册类组（items、machines、materials、recipe types、sound events ...）；多方块 factory 用 `RecipeElectricMultiblockMachine` 或其子类（线圈 `CoilWorkableElectricMultiblockMachine::new`），不要用 `WorkableElectricMultiblockMachine::new`。
2. 确认中文名声明位置：纯方块 → `CTNHBlocks` 注册参数；多方块 → chain 上的 `.cnLangValue`；分级机器 → `cnname` 形参。
3. 检查 GT addon hook 顺序与 datagen 引用。
4. 涉及数据时跑 `:modules:CTNH-Core:runData`，再跑 `spotlessCheck`。
