# CTNH-MANA INTEGRATION DOMAIN

## OVERVIEW
EMI 与 Jade 集成（8 个 Java 文件）：`integration/emi/`（6）把花格箱、元素仪式、元素栈、万象符文锻刻、许愿池（含卡池概率页）与 `TwistCollapse` / `METEOR_RITUAL_GUIDE` 工作站接入 EMI；`integration/jade/`（2）经 `CTNHManaJadePlugin` 注册 `ThirdEyeStatusProvider`，在 `ThirdEyeItem` 装备下展示魔力与仪式进度。

## STRUCTURE
```text
integration/
├── emi/                       # 6: CTNHManaEmiPlugin, ElementEmiStack, ElementRitualEmiRecipe, FlowerBoxEmiRecipe, RuneWeavingEmiRecipe, WishEmiRecipe
└── jade/                      # 2: CTNHManaJadePlugin, ThirdEyeStatusProvider
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| EMI 插件 | `integration/emi/CTNHManaEmiPlugin.java`（`@EmiEntrypoint`；`initialize` 注册 `ElementEmiStack.Serializer`；`register` 调 `FlowerBoxEmiRecipe.register` / `ElementRitualEmiRecipe.register` / `RuneWeavingEmiRecipe.register` / `WishEmiRecipe.register`，并为 `CMRecipeTypes.TwistCollapse` 挂 `AHCC`、为 `CMRecipeTypes.METEOR_RITUAL_GUIDE` 挂 `RITUAL_MECHANICAL_ARRAY` 作为工作站） |
| 元素 EMI 栈 | `integration/emi/ElementEmiStack.java`（`extends EmiStack`，id `ctnhmana:element/<type>`，名称/图标共用 `RuneElementType` 与 `FlowerElements`；内部序列化器类型 `ctnhmana_element`） |
| 花格箱 EMI 配方 | `integration/emi/FlowerBoxEmiRecipe.java`（类别 `ctnhmana:flower_box`，工作站 `CMBlocks.FLOWER_BOX`；扫描 `ForgeRegistries.ITEMS` 中 `FlowerElements.of` 非空的物品，输出互斥的 `ElementEmiStack`，`supportsRecipeTree()` 为 `false`） |
| 元素仪式 EMI 配方 | `integration/emi/ElementRitualEmiRecipe.java`（类别 `ctnhmana:element_ritual`，工作站 `Botania.ELEMENT_RITUAL_ALTAR` / `CMBlocks.ELEMENT_RELAY` / `CMBlocks.RUNE_STAND`；读取 `ElementRitualRecipes.ALL`，按 `Offering` 拆分槽位并显示元素费用与商人条件） |
| 符文锻刻 EMI 配方 | `integration/emi/RuneWeavingEmiRecipe.java`（类别 `ctnhmana:rune_weaving_guide`，图标/名称取 `CMMultiblockMachines.RUNIC_LOOM`，工作站 `RUNIC_LOOM` / `CMMachines.ELEMENT_ENERGY_HATCH` / `CMMachines.SPIRIT_CATALYST_HATCH`；按 `Rune.values()` 为每个符文生成单枚基础成本页，输入 `CMItems.EMPTY_RUNE`、对应阶级 `Rune.essence()` 与 `ElementEmiStack` 元素费用，输出 `Rune.result()`；`supportsRecipeTree()` 为 `false`，基岩槽为占位提示） |
| 许愿池 EMI 配方 | `integration/emi/WishEmiRecipe.java`（类别 `ctnhmana:wishing_well`，图标/工作站 `CMMultiblockMachines.WISHINGWILLER`；按 `WishPool.values()` 为三池各生成一页，页面复用 `WishPanel.banner(pool, 240)`，输入 `WishPool.COST` 与 `pool.extraCost()`，输出 `pool.rewards()` 全部奖励；`supportsRecipeTree()` 为 `false`，卡池概率与保底直接读取 `WishPool`） |
| Jade 插件 | `integration/jade/CTNHManaJadePlugin.java`（`@WailaPlugin`；`register` 用 `registerBlockDataProvider(new ThirdEyeStatusProvider(), BlockEntity.class)`，`registerClient` 用 `registerBlockComponent(new ThirdEyeStatusProvider(), Block.class)`） |
| Jade provider | `integration/jade/ThirdEyeStatusProvider.java`（`IBlockComponentProvider` + `IServerDataProvider<BlockAccessor>`；佩戴 `ThirdEyeItem`（含 `PrescientEyeItem`）时显示魔力与仪式进度，`uid` 为 `ctnhmana:mana_pool_status`，覆盖 `BindableSpecialFlowerBlockEntity` / `ManaReceiver`、`TerrestrialAgglomerationPlateBlockEntity`、`ElvenPlateBlockEntity`、`FlowerCakeBlockEntity`、`ManaPoolBlockEntity`） |

## CONVENTIONS
- 集成类保持隔离与可选：不成为 `common/` 的硬依赖。
- EMI 侧接入 GT 配方类别时统一用 `GTRecipeEMICategory.CATEGORIES.apply(...)` + `EmiStack.of(machineDefinition.asStack())` 的写法。
- EMI 类别与配方由各 `*EmiRecipe.register(EmiRegistry)` 自行登记类别、工作站与配方；`CTNHManaEmiPlugin.register` 负责汇总调用与两个 GT 配方工作站映射。
- 花格箱/元素仪式/元素栈共用 `FlowerElements`、`RuneElementType` 与 `ElementRitualRecipes.ALL`；EMI 侧不另存元素映射或仪式数据表。
- 符文锻刻 EMI 页面只展示单枚符文基础成本，读取 `Rune.values()` 与 `Rune.forEachCost(...)`；实际产物由 `RunicLoomMachine` 按库存随机抽取，`RuneWeavingEmiRecipe.supportsRecipeTree()` 固定为 `false`。
- `ElementEmiStack` 的 `Serializer` 用固定类型名 `ctnhmana_element` 与 `ctnhmana:element/<type>` id 反序列化堆叠，新增元素只扩 `RuneElementType`。
- 许愿池 EMI 页面与机器界面 `WishPanel` 共用 `WishPool` 与 `WishPanel.banner`，概率/保底提示取 `WishPool.odds()`；EMI 侧不复制卡池权重或奖励表。
- Jade 注册集中在 `CTNHManaJadePlugin`；`CommonProxy` 不注册任何 Jade provider，新增 provider 只在插件里注册，且必须同时给出服务端 data 与客户端 component 两侧目标类型。
- 魔法集成面横跨配方 builder、mixin、集成与客户端包四处，改动前四处同查。
- GT/GMT 配方是运行时动态包数据，集成层不得假定存在静态 JSON。
- 物品/方块/流体引用使用静态注册对象（`CMItems.X`, `CMBlocks.X` 等），不用字符串查找。

## ANTI-PATTERNS
- 让集成类成为 `common/` 的硬依赖，或在 `common/` 中直接引用 EMI / Jade API。
- 在 `CTNHManaJadePlugin` 之外注册 Jade provider（例如塞回 `CommonProxy`）。
- 假设 `src/generated/resources` 下存在 GT 配方 JSON 来做集成展示。
- 在 EMI 配方类里复制 `FlowerElements` 的元素映射或 `ElementRitualRecipes.ALL` 的仪式数据。
- 新增元素仪式/花格箱元素时只改 EMI 侧数据结构，不更新共享的 `ElementRitualRecipes` / `FlowerElements`。
- 在 `RuneWeavingEmiRecipe` 里写入固定产出或复制 `Rune` 成本表，而不读取 `Rune` 枚举。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/integration` 及其子包。

## READ WHEN
- 改动 Mana 的 EMI 配方类别、工作站映射、元素栈展示、`RuneWeavingEmiRecipe`、`WishEmiRecipe` 或 Jade 信息展示。
- 新增第三方查看器的集成入口。
- 改动元素仪式/花格箱数据后需要同步 EMI 展示。

## SOURCE OF TRUTH
- `integration/emi/CTNHManaEmiPlugin.java`、`integration/emi/FlowerBoxEmiRecipe.java`、`integration/emi/ElementRitualEmiRecipe.java`、`integration/emi/ElementEmiStack.java`、`integration/emi/RuneWeavingEmiRecipe.java`、`integration/emi/WishEmiRecipe.java`。
- `integration/jade/CTNHManaJadePlugin.java`、`integration/jade/ThirdEyeStatusProvider.java`。
- 注册对象与配方类型来源：`registry/CMMultiblockMachines`、`registry/CMRecipeTypes`、`registry/CMBlocks`。
- 元素映射与仪式数据：`common/flowerbox/FlowerElements`、`data/recipe/ElementRitualRecipes`。

## WORKFLOW
1. 确认目标 mod 版本与注解入口（`@EmiEntrypoint` / `@WailaPlugin`）可用。
2. 新增 Jade provider 时同时实现服务端数据与客户端组件两侧，并在插件内注册。
3. 新增 EMI 类别/配方时在对应 `*EmiRecipe.register` 登记类别与工作站，再由 `CTNHManaEmiPlugin.register` 汇总调用。
4. 跑 `:modules:CTNH-Mana:build`，在装有目标 mod 的运行时验证展示。
