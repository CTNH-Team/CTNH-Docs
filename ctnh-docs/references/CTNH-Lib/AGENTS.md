# CTNH-LIB MODULE

## OVERVIEW
CTNH 全模块共享库，**两个包根**：`tech.vixhentx.mcmod.ctnhlib`（116 个 Java 文件）+ `com.ctnhlang`（11 个 Java 文件），合计 **127 个 Java 文件**。入口 `CTNHLib`（`@Mod("ctnhlib")`），代理 `common/CommonProxy` / `client/ClientProxy`。只放共享基础设施与横切引擎，无游戏内容；消费方为 CTNH-Core、CTNH-Energy、CTNH-Bio、CTNH-Mana、CTNH-Astral、CTPP、Create-Enough-Items。

## STRUCTURE
源码根 `modules/CTNH-Lib/src/main/java/`（括号内为该域 Java 文件数）

```text
com/ctnhlang/ (11)
├── CN, EN, Lang, LangFactory, Key, Prefix, Suffix, Domain, Category, IgnoreLang
└── langprovider/LangKeyBuilder
tech/vixhentx/mcmod/ctnhlib/ (116)
├── CTNHLib.java
├── api/         (3)  CTNHValues, CrossParallelRecipeLogic, ICrossParallelRecipeLogicMachine
├── client/      (40) ClientProxy；ponder/{ButtonRow, CTNHPonderItemTags, CTNHPonderLang, CTNHPonderSceneBuilder,
│                     CTNHPonderTagHelper, CyclingPonderButton, FrameGuard, PonderTagItemGroups, PonderUiButtons}；
│                     ponder/machine/{MachineEdit, MachineEditInstruction, MachineEdits, CoverChange,
│                                      AutoOutputChange, FrontFacingChange, WorkingModelChange, ParallelChange, MaintenanceChange}；
│                     ponder/ui/{MachineUI, MachineUiStart, MachineUiAnchor, MachineUiPlacement, MachineUiElement, MachineUiOverlay, MachineUiPanel,
│                                MachineUiPanelBuilder, MachineUiInteraction, MachineUiWrites, RecipeFiller,
│                                ConfiguratorTabs, CircuitSlots, ShowMachineUiInstruction, StackWrite,
│                                ShowToolGridInstruction, ToolGridElement, ToolGridPlacement}；
│                     render/ColorData；render/highlight/{HighlightHandler, HighlightRender}
├── command/     (3)  CTNHCommands, CTNHCommandChatHelper, CTNHCommandInspector
├── common/      (2)  CommonProxy, MultiblockHelper
├── data/        (3)  CTNHDynamicDataPack, DataFilterPack, recipe/RecipeRemovalHelper
├── langprovider/ (2) Lang, LangProcessor
├── mixin/       (7)  GTInventoryHazardMixin, GTRecipesMixin, MachineBuilderMixin, PonderUIMixin,
│                     RecipeManagerApplyMixin, TMRVMixin；ponder/PonderTagScreenMixin
├── network/     (1)  packets/BlockHighlightPacket
├── radiation/   (31) CTNHRadiation（门面）, RadiationConfig, BuiltinIsotopes, IsotopeRegistry, Isotope,
│                     IsotopeStack, RadiationQuality, DecayEdge, Dose, RadiationProfile, RadiationUnits,
│                     RadiationCompat, MaterialRadiationBinding, RadiationBindings, RadiationBackground,
│                     IBackgroundRadiation, RadiationInventorySource, RadiationSourceRegistry, RadiationSource,
│                     RadiationField, SubChunkRadVector, ShieldingResolver, RadiationChunkData, RadiationSavedData,
│                     RadiationDoseStore, RadiationSymptoms, RadiationTakeover, RadiationTicker,
│                     RadiationWorldEvents, RadiationIds, package-info
├── registrate/  (15) CNRegistrate, CTNHCopyright, CTNHLibNetworking；builders/*（10）；data/ProviderTypes；
│                     lang/RegistrateCNLangProvider
└── utils/       (8)  AllBuilder2, ChunkList, CodecBuilder, EnvUtils, ExtendNbtUtils,
                     InfiniteMeteorTerrain, LockIdentityHashMap, MachineUtils
src/main/resources/ctnhlib.mixins.json
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| mod 入口 / 代理 | `CTNHLib`, `common/CommonProxy`, `client/ClientProxy` |
| 跨并行配方逻辑与共享常量 | `api/CrossParallelRecipeLogic`, `api/ICrossParallelRecipeLogicMachine`, `api/CTNHValues` |
| 动态数据包 / 静态包过滤 / 配方移除 | `data/CTNHDynamicDataPack`, `data/DataFilterPack`, `data/recipe/RecipeRemovalHelper` |
| Mixin 补丁 | `mixin/{RecipeManagerApplyMixin, GTRecipesMixin, MachineBuilderMixin, TMRVMixin, GTInventoryHazardMixin, PonderUIMixin}`, `mixin/ponder/PonderTagScreenMixin` |
| 辐射引擎门面 / 剂量 / 同位素 / 屏蔽 | `radiation/CTNHRadiation`, `radiation/Dose`, `radiation/BuiltinIsotopes`, `radiation/MaterialRadiationBinding`, `radiation/ShieldingResolver` |
| 辐射世界源 / 污染 / 症状 / GT 接管 | `radiation/{RadiationSourceRegistry, RadiationField, RadiationChunkData, RadiationSavedData, RadiationSymptoms, RadiationTakeover, RadiationConfig}` |
| Registrate 与构建器 | `registrate/CNRegistrate`, `registrate/builders/*` |
| 双语 lang 管线 | `com/ctnhlang/*`, `langprovider/{Lang, LangProcessor}`, `registrate/lang/RegistrateCNLangProvider`, `registrate/data/ProviderTypes` |
| 网络与方块高亮 | `registrate/CTNHLibNetworking`, `network/packets/BlockHighlightPacket`, `client/render/highlight/*` |
| 共享命令 | `command/CTNHCommands`, `command/CTNHCommandInspector`, `command/CTNHCommandChatHelper` |
| 物品 tag 驱动的思索与 tag 条目轮播 | `client/ponder/CTNHPonderItemTags`, `client/ponder/PonderTagItemGroups`, `client/ponder/CyclingPonderButton` |
| 机器版权行 | `registrate/CNRegistrate#copyrightTooltip`, `registrate/CTNHCopyright`, `registrate/builders/CTNHMultiblockMachineBuilder#addUnderTooltip` |
| 客户端 Ponder 框架 / 机器 UI 栈 / 九宫格工具覆盖层 | `client/ponder/{CTNHPonderSceneBuilder, CTNHPonderLang, CTNHPonderTagHelper, PonderUiButtons, ButtonRow, FrameGuard}`；`client/ponder/ui/*`（`MachineUI` 门面 + `MachineUiPlacement` 链式 API + `ToolGridPlacement` 九宫格覆盖层）；`client/ponder/machine/*` |
| 通用工具 | `utils/*` |
| Mixin 配置 | `src/main/resources/ctnhlib.mixins.json` |

## DOMAIN GUIDE ROUTING
| Source area | Guide | Read before |
|-------------|-------|-------------|
| `api/**` | `ctnh-docs/references/CTNH-Lib/api/AGENTS.md` | 新增共享常量或跨并行配方逻辑 |
| `client/**` | `ctnh-docs/references/CTNH-Lib/client/AGENTS.md` | 改高亮渲染 / Ponder 场景基类 / tag 助手 / 机器 UI 栈 / 九宫格工具覆盖层 |
| `command/**` | `ctnh-docs/references/CTNH-Lib/command/AGENTS.md` | 改 `/ctnh` 检查命令或 `showores` 开发工具 |
| `common/**` | `ctnh-docs/references/CTNH-Lib/common/AGENTS.md` | 改 Lib 引导、数据包注册或辅助物品 |
| `data/**` | `ctnh-docs/references/CTNH-Lib/data/AGENTS.md` | 改动态包 / 过滤 / 配方移除 |
| `com/ctnhlang/**`, `langprovider/**` | `ctnh-docs/references/CTNH-Lib/langprovider/AGENTS.md` | 改 lang 注解或注解处理器 |
| `mixin/**` | `ctnh-docs/references/CTNH-Lib/mixin/AGENTS.md` | 加改 mixin 或 mixins json |
| `network/**` | `ctnh-docs/references/CTNH-Lib/network/AGENTS.md` | 加改共享数据包 |
| `radiation/**` | `ctnh-docs/references/CTNH-Lib/radiation/AGENTS.md` | 改剂量模型、同位素绑定、世界源 / 污染、屏蔽或症状接线 |
| `registrate/**` | `ctnh-docs/references/CTNH-Lib/registrate/AGENTS.md` | 加共享构建器 / registrate 助手 / 版权行 |
| `utils/**` | `ctnh-docs/references/CTNH-Lib/utils/AGENTS.md` | 复用共享工具而非另起实现 |

## CONVENTIONS
- **GTM 动态包**：GT/GMT 配方经 `*GTAddon.addRecipes()` 注册为运行时动态数据包（`GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其**不产出 JSON**；静态 `src/generated/resources` 只含 tags/lang/models/worldgen/非 GT 配方。验证方式为游戏内或 `ConfigHolder.dev.dumpRecipes`。
- **注册对象优先**：引用物品/方块/流体**必须**使用静态注册对象（`GTMaterials.Iron`, `CTNHBlocks.MY_BLOCK`, `TagPrefix.ingot`, `AEItems.X`, `CBBlocks.X`, `CEItems.X`, `CMItems.X`, `CABlocks.X`, `CTPPBlocks.X`），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找；字符串 ID 仅限无注册对象的场景（上游 mod 专属 ID、配方 ID、tag key、维度 ID）。
- **移除注册集中**：`data/recipe/RecipeRemovalHelper` 独占 `FILTERS`；`remove()` / `clear()` / `getFilters()` 是唯一入口，模块重载规则前先 `clear()`。
- **静态包过滤集中**：`data/DataFilterPack` 的 `FILTERED` 与 `removeRecipe/removeRecipeType/removeData` 是静态数据包剔除的唯一入口，由 `mixin/GTRecipesMixin` 在 `GTRecipes.recipeRemoval` HEAD 清空。
- **注册与 lang 统一走 `CNRegistrate`**：物品/方块/实体/机器/配方类型/材料全部经 `registrate/builders/*`；双语条目经 `com.ctnhlang` 注解 + `LangProcessor`，或 `CNRegistrate.genLang/addRawLang`。
- **`ProviderTypes.CNLANG` 的注册 id 必须是 `ctnhlib_cnlang`**（裸 `cnlang` 会被第三方 mod `ae2pw` 的同名拷贝顶掉，静默产出空 `zh_cn.json`）。
- **新增 mixin 必须登记** `src/main/resources/ctnhlib.mixins.json` 的 `mixins`（或 `client`）数组。
- **Ponder 机器 UI 栈集中在 `client/ponder`**：门面 `MachineUI`（`of(MachineDefinition)` / `of(Block)`）经 `CTNHPonderSceneBuilder.showUI(MachineUI)` 返回起点态 `MachineUiStart`，链式 API 完成摆放（`at` / `machinePos` / `scale` / `pointing`）、物品与流体写入（`slot(index).withItem(...)` / `tank(index).withFluid(...)`）、配方回放（`recipe(recipeId)`）、红框（`outline*`）与 `show(ticks)`；面板构建、写入时间线、点击转发、配方填充分别由 `MachineUiPanelBuilder`、`MachineUiWrites`、`MachineUiInteraction`、`RecipeFiller` 承担，`ponder/machine/*` 的 `MachineEdits` / `MachineEdit` 负责盖板、自动输出、正面朝向与工作模型的施加与还原（`setFrontFacing` 走 `MetaMachine.setFrontFacing` 并在场景里回读方块状态确认）。使用示例见 CTNH-Core `client/ponder/example/ChemicalReactorUi`。
- **九宫格工具覆盖层**：`CTNHPonderSceneBuilder.showToolGrid(BlockPos, Direction)` 返回 `ToolGridPlacement`，在指定面画出 GT 手持工具时的 3x3 覆盖层（`ToolGridElement` 负责网格线、格子动作图标与明暗渲染，`ShowToolGridInstruction` 负责淡入淡出显隐）。默认工具为 `GTToolType.WRENCH`；格子内容由方块实现的 `IToolGridHighlight.sideTips(...)` 提供，`shouldRenderGrid(...)` 为 false 的工具（软锤 / 硬锤这类整面只有一个动作）只在面中央画一个图标，此时 `highlight(...)` 不生效并打一行 warn。`tool(GTToolType)` 换工具、`toolItem(ItemStack)` 换按键提示里的物品、`toolIcon(Pointing)` / `toolIconLift(double)` / `hideTool()` 调整外侧按键提示图标，`sneakClick()` 在提示前加「蹲下 +」，`hideTips()` 去掉格子动作图标，`highlight(cell[, delayTicks])` 把行优先编号的格子画满、其余压到 `0x44`（0 左上、4 中心、8 右下，可点名多格；一格都不点名时取正对这一面的中心格），`show(ticks)` 落地。
- **思索「查看 UI 详情」按钮**：`client/ponder/PonderUiButtons` 把按钮挂进 `PonderUI` 自己的控件表，点击与开关状态经 `mixin/PonderUIMixin` 转给 `MachineUiInteraction`；按钮文案 lang key 为 `ctnhlib.ponder.ui.ui_details`，思索编辑模式下的槽位 / 储罐 / 机器页按钮序号提示用 `ctnhlib.tooltip.slot_index` / `ctnhlib.tooltip.tank_index` / `ctnhlib.tooltip.button_index`。
- **物品 tag 驱动的思索**：`client/ponder/CTNHPonderItemTags.forItemTags(helper, datagenAnchor, tags)` 在 `registerScenes` 里按 `List<TagKey<Item>>` 批量挂场景，返回 `MultiSceneBuilder`，可直接链 `.addStoryBoard(...)`；`components(explicit, tags)` 合并显式条目与 tag 成员。`GTCEu.isDataGen()` 为真时只登记 `datagenAnchor` 一个 id（`components` 在 datagen 期不展开 tag）；运行期只挂 tag 全部成员，成员取自 `TagsUpdatedEvent`（`CLIENT_PACKET_RECEIVED`）缓存的物品 registry，剔除 `Items.AIR`、按 id 排序。缓存变化时 `PonderIndex.reload()`，当前界面为 `PonderTagScreen` / `PonderIndexScreen` 时按窗口尺寸重设界面让控件跟随重建后的索引；`ClientPlayerNetworkEvent.LoggingOut` 清空 registry 并重载。调用点必须在 Ponder 注册回调内，勿在静态初始化期读取 tag。
- **Ponder tag 条目折叠为轮播**：`client/ponder/PonderTagItemGroups.addItemTagGroup(helper, ponderTag, itemTag)` 在 `registerTags` 里把 tag 当前成员并入类别并登记为一组，`addGroup(ponderTag, items)` 只登记显式条目；`mixin/ponder/PonderTagScreenMixin` 在 `PonderTagScreen.init` 里用 `collapse(tag, entries, variants)` 把组内合格条目折成一条，代表按钮为 `CyclingPonderButton`，按 `currentCycleStep()` 每 1000 ms 轮换显示物品，点击按当前显示物品开 `PonderUI`。折叠条件：组内多于一个条目、条目在类别内且 `doScenesExistForId`、不是类别主物品、未作为其他组的代表。
- **版权行统一走 `CTNHCopyright`**：`CNRegistrate` 构造可传 `CTNHCopyright(suffix, colors...)`，`copyrightTooltip()` 有品牌对象时返回 `CTNHCopyright.tooltip()`，否则回落 `Component.translatable(getModid() + ".copyright.info")`；`CTNHMultiblockMachineBuilder.register()` 在分隔线后追加版权行，`addUnderTooltip(key)` 指定自定义 key 时覆盖默认版权行。
- **辐射引擎唯一门面是 `radiation/CTNHRadiation`**：`common/CommonProxy.init()` 在 mod 构造期调 `CTNHRadiation.init(modEventBus)`，由它注册配置、挂 Forge 总线（`RadiationTicker` / `RadiationWorldEvents`）、在 `PostMaterialEvent` 预热材料绑定、在 `FMLLoadCompleteEvent` 里 `IsotopeRegistry.freeze()` + `RadiationBackground.freeze()`。消费模块只调门面（`doseOf` / `resetDose` / `backgroundSvPerHour` / `registerBackground` / `bindMaterial` / `profileOf` / `inventorySvPerHour` / `fieldSvPerHour` / `contaminationSvPerHour` / `attenuation` / `releaseContamination` / `scanChunkNow`），不直接碰 `IsotopeRegistry` / `RadiationDoseStore` / `RadiationSourceRegistry` 的内部状态。
- **辐射配置独立成文件**：`config/ctnhlib_radiation.yaml`（`@Config(id = "ctnhlib_radiation")` 的 `radiation/RadiationConfig`，Toma Configuration + YAML），只放"引擎怎么算"的开关与常数（`simulation` / `features` / `physics` / `dose` / `symptoms` / `debug`）；维度与物品数值属于数据层 `RadiationBindings` 和消费模块。访问器在 `init()` 之前被读到会返回内置默认值。
- **剂量是唯一对外物理量**：`Dose` 只含累积 Sv 与平滑 Sv/h；同位素运行时只存原子数，Bq 由半衰期现算（`RadiationUnits.atomsToBq`），存档只写原子数。
- **GT 物料辐射由 `RadiationTakeover` 接管**：`suppresses(material)` 只跳过本引擎能推导出同位素成分的材料（`MaterialRadiationBinding.has`），石棉 / 砷 / 二氧化硅等粉尘危害继续走 GT 路径；唯一注入点是 `mixin/GTInventoryHazardMixin`（`ForgeCommonEventListener#tickPlayerInventoryHazards` 上的 `@Redirect`），开关为 `radiation.features.takeoverGtHazards`。
- **遍历全量材料只在 `PostMaterialEvent` 及之后**：GT 在 `MaterialEvent → closeRegistries()` 之前调 `getRegisteredMaterials()` 会抛 `IllegalStateException`。
- **Lib 不做游戏内容**：模块专属命令、包、构建器、Ponder 场景、Jade provider 一律放所属模块；辐射的物品、方块、机器、HUD 文案与盖革音效同样留在消费模块，`radiation/` 只有引擎。

## ANTI-PATTERNS
- 用字符串 ID + `ForgeRegistries` 查找代替已存在的静态注册对象。
- 期望 `runData` 产出 GT 动态配方 JSON 并据此验证配方。
- 在模块内重复实现 `RecipeRemovalHelper` / `DataFilterPack` 的移除逻辑。
- 在 Lib 内加模块专属命令、数据包、构建器或 Ponder 场景。
- 在消费模块自行拼接版权行或逐字着色文本；传 `CTNHCopyright`，由 `CNRegistrate#copyrightTooltip` 产出。
- 用静态物品列表代替 `CTNHPonderItemTags` / `PonderTagItemGroups` 写死 tag 成员；tag 成员只在客户端同步后完整可读。
- 新增 mixin `.java` 却不登记 `ctnhlib.mixins.json`。
- 在 Lib 内重建 `jade/GTProvidersRegistrar` / `jade/JadePriorityManager`（Lib 无 `jade/` 包）。
- 绕过 `CTNHRadiation` 直接读写 `IsotopeRegistry` / `RadiationDoseStore` / `RadiationSourceRegistry`，或让消费模块自行换算 Bq ↔ Sv（换算锚点只在 `RadiationCompat`）。
- 在 `FMLLoadCompleteEvent` 之后注册同位素或本底 provider：注册表已冻结。
- 把维度 / 物品的辐射数值写进 `RadiationConfig`；配置只放引擎常数。

## COMMANDS
```bash
./gradlew :modules:CTNH-Lib:build            # 编译 + 校验
./gradlew :modules:CTNH-Lib:spotlessApply    # 格式化（提交前必跑）
./gradlew :modules:CTNH-Lib:runData          # 数据生成；Lib 无 GatherDataEvent 入口，通常不产出内容
./gradlew :modules:CTNH-Lib:runClient        # 游戏内验证高亮 / Ponder / 命令
```
- 新增 mixin 后确认 `src/main/resources/ctnhlib.mixins.json` 已登记。
- lang 生成验证放到消费模块（其 `*Datagen` 调 `REGISTRATE.addLangProcessor()`）。

## SCOPE
仅 CTNH-Lib 共享代码。无游戏内容、无模块专属配方与注册对象。

## READ WHEN
- 改跨模块工具类、动态包、配方移除过滤或 Mixin。
- 加共享 registrate 构建器或双语 lang 条目。
- 接入或调整辐射剂量、屏蔽、世界源与症状（见 `radiation/AGENTS.md`）。
- 判断某段逻辑该放 Lib 还是所属功能模块。

## SOURCE OF TRUTH
- 源码：`modules/CTNH-Lib/src/main/java`（`tech/vixhentx/mcmod/ctnhlib` + `com/ctnhlang`）
- 资源与 mixin 配置：`src/main/resources/`（`ctnhlib.mixins.json`、`assets/ctnhlib/lang/{en_us,zh_cn}.json`）
- 代码优先于文档。

## WORKFLOW
1. 先读本文件与对应域的 `AGENTS.md`（见 DOMAIN GUIDE ROUTING）。
2. 改动落在正确域：注册/构建器 → `registrate/`，配方过滤 → `data/`，字节码补丁 → `mixin/`，共享工具 → `utils/`，辐射引擎 → `radiation/`（消费模块只经 `CTNHRadiation` 接入）。
3. 新增 mixin 类登记 `ctnhlib.mixins.json`。
4. 跑 `spotlessApply` 与 `:modules:CTNH-Lib:build`；行为改动在消费模块内验证。
5. 结构变化（新增/删除类、新子包）时同步更新本文件与对应域文档。
