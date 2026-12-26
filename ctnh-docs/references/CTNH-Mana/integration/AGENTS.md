# CTNH-MANA INTEGRATION DOMAIN

## OVERVIEW
EMI 与 Jade 集成（6 个 Java 文件），负责把 Mana 的配方工作站、自定义元素堆与第三方信息面板接入外部查看器。

## STRUCTURE
```text
integration/
├── emi/                       # 4: CTNHManaEmiPlugin, ElementEmiStack, ElementRitualEmiRecipe, FlowerBoxEmiRecipe
└── jade/                      # 2: CTNHManaJadePlugin, ThirdEyeStatusProvider
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| EMI 插件 | `integration/emi/CTNHManaEmiPlugin.java`（`@EmiEntrypoint`；`initialize` 注册 `ElementEmiStack.Serializer`；`register` 调 `FlowerBoxEmiRecipe.register`、`ElementRitualEmiRecipe.register`，并为 `CMRecipeTypes.TwistCollapse` 挂 `AHCC`、为 `CMRecipeTypes.METEOR_RITUAL_GUIDE` 挂 `RITUAL_MECHANICAL_ARRAY` 工作站） |
| EMI 元素堆与配方页 | `integration/emi/ElementEmiStack.java`（`EmiStack` 子类 + `Serializer`）、`integration/emi/FlowerBoxEmiRecipe.java`（花、花格箱、元素产出与 `FlowerElements.ratio`/`choice` 文案）、`integration/emi/ElementRitualEmiRecipe.java`（`ElementRitualRecipes.ALL` 配方页、元素费用与流浪商人提示；工作站为 `Botania.ELEMENT_RITUAL_ALTAR`、`CMBlocks.ELEMENT_RELAY`、`CMBlocks.RUNE_STAND`） |
| Jade 插件 | `integration/jade/CTNHManaJadePlugin.java`（`@WailaPlugin`，`register` 用 `registerBlockDataProvider(new ThirdEyeStatusProvider(), BlockEntity.class)`，`registerClient` 用 `registerBlockComponent(..., Block.class)`） |
| Jade provider | `integration/jade/ThirdEyeStatusProvider.java`（`IBlockComponentProvider` + `IServerDataProvider<BlockAccessor>`；携带第三只眼时显示魔力/合成进度，覆盖 `ManaPoolBlockEntity`、`FlowerCakeBlockEntity`、`BindableSpecialFlowerBlockEntity`、`ManaReceiver`、`TerrestrialAgglomerationPlateBlockEntity` 与 `ElvenPlateBlockEntity`） |

## CONVENTIONS
- 集成类保持隔离与可选：不成为 `common/` 的硬依赖。
- Jade 注册集中在 `CTNHManaJadePlugin`；`CommonProxy` 不注册任何 Jade provider，新增 provider 只在插件里注册，且必须同时给出服务端 data 与客户端 component 两侧目标类型。
- 魔法集成面横跨配方 builder、mixin、集成与客户端包四处，改动前四处同查。
- GT/GMT 配方是运行时动态包数据，集成层不得假定存在静态 JSON。
- 物品/方块/流体引用使用静态注册对象（`CMItems.X` 等），不用字符串查找。
- EMI 侧接入 GT 配方类别时统一用 `GTRecipeEMICategory.CATEGORIES.apply(...)` + `EmiStack.of(machineDefinition.asStack())` 的写法；Mana 自有配方页登记自定义 `EmiRecipeCategory` 与工作站，并复用 `data/recipe` 的数据表（`ElementRitualRecipes.ALL`、`FlowerElements.defaults()`）。
- 元素额度在 EMI 中以 `ElementEmiStack` 表示，经 `ElementEmiStack.Serializer` 编解码；不把元素当作普通物品/流体堆叠处理。

## ANTI-PATTERNS
- 让集成类成为 `common/` 的硬依赖，或在 `common/` 中直接引用 EMI / Jade API。
- 在 `CTNHManaJadePlugin` 之外注册 Jade provider（例如塞回 `CommonProxy`）。
- 假设 `src/generated/resources` 下存在 GT 配方 JSON 来做集成展示。
- 在 EMI 配方页另存一份元素仪式/花格箱映射，而不读 `ElementRitualRecipes` / `FlowerElements`。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/integration` 及其子包。

## READ WHEN
- 改动 Mana 的 EMI 工作站映射、元素配方页或 Jade 信息展示。
- 新增第三方查看器的集成入口。

## SOURCE OF TRUTH
- `integration/emi/CTNHManaEmiPlugin.java`、`integration/emi/{ElementEmiStack, ElementRitualEmiRecipe, FlowerBoxEmiRecipe}.java`、`integration/jade/CTNHManaJadePlugin.java` 及其 provider。
- 数据表来源：`data/recipe/ElementRitualRecipes.java`、`common/flowerbox/FlowerElements.java`。
- 注册对象与配方类型来源：`registry/CMMultiblockMachines`、`registry/CMRecipeTypes`、`registry/CMBlocks`。

## WORKFLOW
1. 确认目标 mod 版本与注解入口（`@EmiEntrypoint` / `@WailaPlugin`）未被上游改动。
2. 新增 Jade provider 时同时实现服务端数据与客户端组件两侧，并在插件内注册。
3. 跑 `:modules:CTNH-Mana:build`，在装有目标 mod 的运行时验证。
