# CTNH-LIB MODULE

## OVERVIEW
CTNH 全模块共享库，**两个包根**：`tech.vixhentx.mcmod.ctnhlib`（122 个 Java 文件）+ `com.ctnhlang`（11 个 Java 文件），合计 **133 个 Java 文件**。入口 `CTNHLib`（`@Mod("ctnhlib")`），代理 `common/CommonProxy` / `client/ClientProxy`。只放共享基础设施、辐射引擎与模块根 `ponder/` 思索录制工作室，无游戏内容；消费方为 CTNH-Core、CTNH-Energy、CTNH-Bio、CTNH-Mana、CTNH-Astral、CTPP、Create-Enough-Items。

## STRUCTURE
源码根 `modules/CTNH-Lib/src/main/java/`（括号内为该域 Java 文件数）

```text
com/ctnhlang/ (11)
├── CN, EN, Lang, LangFactory, Key, Prefix, Suffix, Domain, Category, IgnoreLang
└── langprovider/LangKeyBuilder
tech/vixhentx/mcmod/ctnhlib/ (122)
├── CTNHLib.java
├── api/         (3)  CTNHValues, CrossParallelRecipeLogic, ICrossParallelRecipeLogicMachine
├── client/      (45) ClientProxy；ponder/{AE2CablePonderHelper, ButtonRow, CTNHPonderItemTags, CTNHPonderLang,
│                     CTNHPonderSceneBuilder, CTNHPonderTagHelper, CyclingPonderButton, FrameGuard, PonderPlayback,
│                     PonderTagItemGroups, PonderUiButtons}；
│                     ponder/export/{PonderExportCommand, PonderExportScreen, PonderVideoWriter}；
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
├── mixin/       (8)  GTInventoryHazardMixin, GTRecipesMixin, MachineBuilderMixin, PonderUIMixin, RecipeManagerApplyMixin, TMRVMixin；
│                     ponder/{PonderSceneAccessor, PonderTagScreenMixin}
├── network/     (1)  packets/BlockHighlightPacket
├── radiation/   (31) CTNHRadiation, BuiltinIsotopes, Isotope, IsotopeRegistry, IsotopeStack, DecayEdge,
│                     RadiationQuality, RadiationProfile, RadiationBindings, MaterialRadiationBinding,
│                     RadiationBackground, IBackgroundRadiation, RadiationInventorySource, RadiationSource,
│                     RadiationSourceRegistry, RadiationChunkData, RadiationSavedData, RadiationField,
│                     SubChunkRadVector, ShieldingResolver, RadiationDoseStore, Dose, RadiationSymptoms,
│                     RadiationTakeover, RadiationTicker, RadiationWorldEvents, RadiationUnits,
│                     RadiationCompat, RadiationConfig, RadiationIds, package-info
├── registrate/  (15) CNRegistrate, CTNHCopyright, CTNHLibNetworking；builders/*（10）；data/ProviderTypes；
│                     lang/RegistrateCNLangProvider
└── utils/       (8)  AllBuilder2, ChunkList, CodecBuilder, EnvUtils, ExtendNbtUtils,
                     InfiniteMeteorTerrain, LockIdentityHashMap, MachineUtils
src/main/resources/ctnhlib.mixins.json
```

模块根 `ponder/` 录制工作室（位于 `src/main/java` 之外，不计入按 `src/main/java` 统计的 133 个 Java 文件）：

```text
ponder/
├── export.gradle                         # -PponderExport 触发的批量录制任务扩展
├── README.md                             # 后台录制用法说明
├── java/dev/ctnh/ponder/HeadlessPonder.java
├── java/dev/ctnh/ponder/mixin/HiddenWindowMixin.java
└── resources/ctnh.ponder.headless.json   # 录制用 mixin 配置
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| mod 入口 / 代理 | `CTNHLib`, `common/CommonProxy`, `client/ClientProxy` |
| 跨并行配方逻辑与共享常量 | `api/CrossParallelRecipeLogic`, `api/ICrossParallelRecipeLogicMachine`, `api/CTNHValues` |
| 动态数据包 / 静态包过滤 / 配方移除 | `data/CTNHDynamicDataPack`, `data/DataFilterPack`, `data/recipe/RecipeRemovalHelper` |
| Mixin 补丁 | `mixin/{RecipeManagerApplyMixin, GTRecipesMixin, MachineBuilderMixin, TMRVMixin, PonderUIMixin, GTInventoryHazardMixin}`, `mixin/ponder/{PonderSceneAccessor, PonderTagScreenMixin}` |
| Registrate 与构建器 | `registrate/CNRegistrate`, `registrate/builders/*` |
| 双语 lang 管线 | `com/ctnhlang/*`, `langprovider/{Lang, LangProcessor}`, `registrate/lang/RegistrateCNLangProvider`, `registrate/data/ProviderTypes` |
| 网络与方块高亮 | `registrate/CTNHLibNetworking`, `network/packets/BlockHighlightPacket`, `client/render/highlight/*` |
| 共享命令 | `command/CTNHCommands`, `command/CTNHCommandInspector`, `command/CTNHCommandChatHelper`（含 `/ctnh hand` / `showtag` / `dim <dimension> [pos]` / `radiation` / `radiation scan`） |
| 辐射引擎（同位素 / 剂量 / 世界源 / 屏蔽 / 症状 / 接管） | `radiation/CTNHRadiation` 门面，`radiation/{RadiationConfig, BuiltinIsotopes, MaterialRadiationBinding, RadiationSourceRegistry, RadiationField, ShieldingResolver, RadiationSymptoms, RadiationTakeover}` |
| 物品 tag 驱动的思索与 tag 条目轮播 | `client/ponder/CTNHPonderItemTags`, `client/ponder/PonderTagItemGroups`, `client/ponder/CyclingPonderButton` |
| 思索播放档位与导出 | `client/ponder/PonderPlayback`（`MAX_SPEED` / `advance`）, `client/ponder/export/{PonderExportCommand, PonderExportScreen, PonderVideoWriter}`（`/ctnh ponder export <ponderId>`） |
| 思索隐藏窗口批量录制 | `ponder/export.gradle`, `ponder/README.md`, `ponder/java/dev/ctnh/ponder/HeadlessPonder.java`, `ponder/java/dev/ctnh/ponder/mixin/HiddenWindowMixin.java`, `ponder/resources/ctnh.ponder.headless.json`；`-PponderExport=modid:scene_id[,...]` 经唯一的 `:modules:<Module>:runClient` 任务触发，产物默认 `modules/<Module>/build/ponder-run/ctnh-exports/ponder/`，日志 `modules/<Module>/build/ponder-run/logs/latest.log` |
| 机器版权行 | `registrate/CNRegistrate#copyrightTooltip`, `registrate/CTNHCopyright`, `registrate/builders/CTNHMultiblockMachineBuilder#addUnderTooltip` |
| 客户端 Ponder 框架 / 机器 UI 栈 / 九宫格工具覆盖层 | `client/ponder/{CTNHPonderSceneBuilder, CTNHPonderLang, CTNHPonderTagHelper, PonderUiButtons, ButtonRow, FrameGuard}`；`client/ponder/ui/*`（`MachineUI` 门面 + `MachineUiPlacement` 链式 API，含 `outlineDirectionalTab`；`ToolGridPlacement` 九宫格覆盖层）；`client/ponder/machine/*` |
| AE2 线缆思索辅助 | `client/ponder/AE2CablePonderHelper`（`showSectionAndConnect` / `hideSectionAndDisconnect` / `markVisibleAndConnect` / `markHiddenAndConnect`，静态 `connectAllVisibleCableBuses` / `connectVisibleCableBuses`） |
| 通用工具 | `utils/*` |
| Mixin 配置 | `src/main/resources/ctnhlib.mixins.json`；录制工作室用 `ponder/resources/ctnh.ponder.headless.json` |

## DOMAIN GUIDE ROUTING
| Source area | Guide | Read before |
|-------------|-------|-------------|
| `api/**` | `ctnh-docs/references/CTNH-Lib/api/AGENTS.md` | 新增共享常量或跨并行配方逻辑 |
| `client/**` | `ctnh-docs/references/CTNH-Lib/client/AGENTS.md` | 改高亮渲染 / Ponder 场景基类 / tag 助手 / 机器 UI 栈（含流体过滤槽红框与方向配置页签）/ 九宫格工具覆盖层 / 思索播放档位与视频导出 / AE2 线缆连接辅助 |
| `command/**` | `ctnh-docs/references/CTNH-Lib/command/AGENTS.md` | 改 `/ctnh` 检查命令、`/ctnh dim` 维度传送、辐射状态命令、`showores` 开发工具或 `/ctnh ponder export` 客户端命令注册 |
| `common/**` | `ctnh-docs/references/CTNH-Lib/common/AGENTS.md` | 改 Lib 引导（含辐射引擎初始化）、数据包注册或辅助物品 |
| `data/**` | `ctnh-docs/references/CTNH-Lib/data/AGENTS.md` | 改动态包 / 过滤 / 配方移除 |
| `com/ctnhlang/**`, `langprovider/**` | `ctnh-docs/references/CTNH-Lib/langprovider/AGENTS.md` | 改 lang 注解或注解处理器 |
| `mixin/**` | `ctnh-docs/references/CTNH-Lib/mixin/AGENTS.md` | 加改 mixin、mixins json 或 GT 物料辐射接管 |
| `network/**` | `ctnh-docs/references/CTNH-Lib/network/AGENTS.md` | 加改共享数据包 |
| `radiation/**` | `ctnh-docs/references/CTNH-Lib/radiation/AGENTS.md` | 接入剂量 / 本底 provider / 世界源 / 屏蔽 / 症状或改 GT 物料辐射接管 |
| `registrate/**` | `ctnh-docs/references/CTNH-Lib/registrate/AGENTS.md` | 加共享构建器 / registrate 助手 / 版权行 |
| `utils/**` | `ctnh-docs/references/CTNH-Lib/utils/AGENTS.md` | 复用共享工具而非另起实现 |

## CONVENTIONS
- **GTM 动态包**：GT/GMT 配方经 `*GTAddon.addRecipes()` 注册为运行时动态数据包（`GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其**不产出 JSON**；静态 `src/generated/resources` 只含 tags/lang/models/worldgen/非 GT 配方。验证方式为游戏内或 `ConfigHolder.dev.dumpRecipes`。
- **注册对象优先**：引用物品/方块/流体**必须**使用静态注册对象（`GTMaterials.Iron`, `CTNHBlocks.MY_BLOCK`, `TagPrefix.ingot`, `AEItems.X`, `CBBlocks.X`, `CEItems.X`, `CMItems.X`, `CABlocks.X`, `CTPPBlocks.X`），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找；字符串 ID 仅限无注册对象的场景（上游 mod 专属 ID、配方 ID、tag key、维度 ID）。
- **移除注册集中**：`data/recipe/RecipeRemovalHelper` 独占 `FILTERS`；`remove()` / `clear()` / `getFilters()` 是唯一入口，模块重载规则前先 `clear()`。
- **静态包过滤集中**：`data/DataFilterPack` 的 `FILTERED` 与 `removeRecipe/removeRecipeType/removeData` 是静态数据包剔除的唯一入口，由 `mixin/GTRecipesMixin` 在 `GTRecipes.recipeRemoval` HEAD 清空。
- **注册与 lang 统一走 `CNRegistrate`**：物品/方块/实体/机器/配方类型/材料全部经 `registrate/builders/*`；双语条目经 `com.ctnhlang` 注解 + `LangProcessor`，或 `CNRegistrate.genLang/addRawLang`。
- **`ProviderTypes.CNLANG` 的注册 id 必须是 `ctnhlib_cnlang`**（裸 `cnlang` 会被第三方 mod `ae2pw` 的同名拷贝顶掉，静默产出空 `zh_cn.json`）。
- **正式 mixin 必须登记** `src/main/resources/ctnhlib.mixins.json` 的 `mixins`（或 `client`）数组；录制工作室的 `HiddenWindowMixin` 登记在 `ponder/resources/ctnh.ponder.headless.json`。
- **Ponder 机器 UI 栈集中在 `client/ponder`**：门面 `MachineUI`（`of(MachineDefinition)` / `of(Block)`）经 `CTNHPonderSceneBuilder.showUI(MachineUI)` 返回起点态 `MachineUiStart`，链式 API 完成摆放（`at` / `machinePos` / `scale` / `pointing`）、物品与流体写入（`slot(index).withItem(...)` / `tank(index).withFluid(...)`）、配方回放（`recipe(recipeId)`）、红框（`outline*`，含 `outlineDirectionalTab` / `Part.DIRECTIONAL_TAB` 框 GT 侧栏的方向配置页签）与 `show(ticks)`；面板构建、写入时间线、点击转发、配方填充分别由 `MachineUiPanelBuilder`、`MachineUiWrites`、`MachineUiInteraction`、`RecipeFiller` 承担，`ponder/machine/*` 的 `MachineEdits` / `MachineEdit` 负责盖板、自动输出、正面朝向与工作模型的施加与还原（`setFrontFacing` 走 `MetaMachine.setFrontFacing` 并在场景里回读方块状态确认）。使用示例见 CTNH-Core `client/ponder/example/ChemicalReactorUi`。
- **九宫格工具覆盖层**：`CTNHPonderSceneBuilder.showToolGrid(BlockPos, Direction)` 返回 `ToolGridPlacement`，在指定面画出 GT 手持工具时的 3x3 覆盖层（`ToolGridElement` 负责网格线、格子动作图标与明暗渲染，`ShowToolGridInstruction` 负责淡入淡出显隐）。默认工具为 `GTToolType.WRENCH`；格子内容由方块实现的 `IToolGridHighlight.sideTips(...)` 提供，`shouldRenderGrid(...)` 为 false 的工具（软锤 / 硬锤这类整面只有一个动作）只在面中央画一个图标，此时 `highlight(...)` 不生效并打一行 warn。`tool(GTToolType)` 换工具、`toolItem(ItemStack)` 换按键提示里的物品、`toolIcon(Pointing)` / `toolIconLift(double)` / `hideTool()` 调整外侧按键提示图标，`sneakClick()` 在提示前加「蹲下 +」，`hideTips()` 去掉格子动作图标，`highlight(cell[, delayTicks])` 把行优先编号的格子画满、其余压到 `0x44`（0 左上、4 中心、8 右下，可点名多格；一格都不点名时取正对这一面的中心格），`show(ticks)` 落地。
- **思索「查看 UI 详情」按钮**：`client/ponder/PonderUiButtons` 把按钮挂进 `PonderUI` 自己的控件表，点击与开关状态经 `mixin/PonderUIMixin` 转给 `MachineUiInteraction`；`PonderExportScreen` 不挂该按钮，`PonderUIMixin` 在 `init` 里对导出屏置 `userViewMode = true` 后返回；按钮文案 lang key 为 `ctnhlib.ponder.ui.ui_details`，思索编辑模式下的槽位 / 储罐 / 流体过滤槽 / 机器页按钮序号提示用 `ctnhlib.tooltip.slot_index` / `ctnhlib.tooltip.tank_index` / `ctnhlib.tooltip.fluid_filter_index` / `ctnhlib.tooltip.button_index`；流体过滤槽独立编号，用 `outline(Part.FLUID_FILTER, index)` 框出。
- **思索播放档位与视频导出**：`client/ponder/PonderPlayback` 提供 `MAX_SPEED`（10）与 `advance(PonderScene, int)`，普通变速播放（CTNH-Core `PonderUISpeederMixin`）与导出屏共用；客户端命令 `/ctnh ponder export <ponderId>`（`client/ponder/export/PonderExportCommand`，`RegisterClientCommandsEvent`）按场景 id 打开 `PonderExportScreen`（继承 `PonderUI`），以最高倍速录制并输出 `ctnh-exports/ponder/*.mp4`（FFmpeg：优先探测 `h264_nvenc`，不可用回落 `libx264`，`yuv420p`；默认 `ffmpeg` 取自 PATH，可用 `-Dctnhlib.ffmpeg` 覆盖）；`PonderVideoWriter` 用 3 个直接缓冲在编码忙时暂停场景推进，`mixin/ponder/PonderSceneAccessor` 读 `PonderScene.activeSchedule` 判指令全部跑完后的结尾帧；导出屏不发布鼠标交互 / tooltip（`MachineUiOverlay` 特判 `PonderExportScreen`），`PonderUIMixin` 在 `getPartialTicks` 返回 `exportPartialTick()`。
- **思索隐藏窗口批量录制**：模块根 `ponder/export.gradle` 由 `build.gradle` 在存在 `-PponderExport` 时应用到唯一的 `:modules:<Module>:runClient` 任务（任务数不为 1 时抛 `GradleException`）；脚本把 `ponder/java`、`ponder/resources` 加入客户端源集，`runClient` 的游戏目录设为 `build/ponder-run`，程序参数含 `--mixin.config ctnh.ponder.headless.json` 与 1280×720，`HiddenWindowMixin` 在 `Window` 构造时置 `GLFW_VISIBLE` / `GLFW_FOCUSED` 为 false，`HeadlessPonder` 读取 `ctnh.ponder.export` 场景列表，在独立超平坦存档 `PonderStudio` 中逐场执行 `/ctnh ponder export <scene>` 后退出。`-PponderExport=modid:scene_id[,modid:scene_id...]` 支持逗号分隔与去重，场景 id 须匹配 `[a-z0-9_.-]+:[a-z0-9_./-]+`；`-PponderFfmpeg=<路径>` 写入 `ctnhlib.ffmpeg`，未指定时按 PATH 的 `ffmpeg`、再尝试 Python `imageio_ffmpeg` 解析。构建结束时核对新生成的 `ctnh-exports/ponder/<modid>_<scene>_<时间戳>.mp4` 数量并打印 `Ponder MP4: <路径>`；产物默认 `modules/<Module>/build/ponder-run/ctnh-exports/ponder/`，失败日志 `modules/<Module>/build/ponder-run/logs/latest.log`；运行前提与用法见 `ponder/README.md`（需 OpenGL 图形环境，改场景或文案先跑对应模块 `runData`）。
- **AE2 线缆思索辅助**：`client/ponder/AE2CablePonderHelper` 按可见位置重算 AE2 线缆的连接外观：`showSectionAndConnect` / `hideSectionAndDisconnect` / `markVisibleAndConnect` / `markHiddenAndConnect` 与静态 `connectAllVisibleCableBuses` / `connectVisibleCableBuses` 写 `CableBusBlockEntity` 的 `cable.visual.connections`；线缆本体用 `AEBlocks.CABLE_BUS.block()` 判断，可连接邻居按已知 `ae2:*` ID 集合与 `proxy` NBT 判断；Lib 在 `dependencies.gradle` 以 `modCompileOnly(ctnh.ae2)` 引入 AE2 编译期依赖。
- **物品 tag 驱动的思索**：`client/ponder/CTNHPonderItemTags.forItemTags(helper, datagenAnchor, tags)` 在 `registerScenes` 里按 `List<TagKey<Item>>` 批量挂场景，返回 `MultiSceneBuilder`，可直接链 `.addStoryBoard(...)`；`components(explicit, tags)` 合并显式条目与 tag 成员。`GTCEu.isDataGen()` 为真时只登记 `datagenAnchor` 一个 id（`components` 在 datagen 期不展开 tag）；运行期只挂 tag 全部成员，成员取自 `TagsUpdatedEvent`（`CLIENT_PACKET_RECEIVED`）缓存的物品 registry，剔除 `Items.AIR`、按 id 排序。缓存变化时 `PonderIndex.reload()`，当前界面为 `PonderTagScreen` / `PonderIndexScreen` 时按窗口尺寸重设界面让控件跟随重建后的索引；`ClientPlayerNetworkEvent.LoggingOut` 清空 registry 并重载。调用点必须在 Ponder 注册回调内，勿在静态初始化期读取 tag。
- **Ponder tag 条目折叠为轮播**：`client/ponder/PonderTagItemGroups.addItemTagGroup(helper, ponderTag, itemTag)` 在 `registerTags` 里把 tag 当前成员并入类别并登记为一组，`addGroup(ponderTag, items)` 只登记显式条目；`mixin/ponder/PonderTagScreenMixin` 在 `PonderTagScreen.init` 里用 `collapse(tag, entries, variants)` 把组内合格条目折成一条，代表按钮为 `CyclingPonderButton`，按 `currentCycleStep()` 每 1000 ms 轮换显示物品，点击按当前显示物品开 `PonderUI`。折叠条件：组内多于一个条目、条目在类别内且 `doScenesExistForId`、不是类别主物品、未作为其他组的代表。
- **版权行统一走 `CTNHCopyright`**：`CNRegistrate` 构造可传 `CTNHCopyright(suffix, colors...)`，`copyrightTooltip()` 有品牌对象时返回 `CTNHCopyright.tooltip()`，否则回落 `Component.translatable(getModid() + ".copyright.info")`；`CTNHMultiblockMachineBuilder.register()` 在分隔线后追加版权行，`addUnderTooltip(key)` 指定自定义 key 时覆盖默认版权行。
- **辐射引擎统一经 `CTNHRadiation` 门面**：Lib 在 `common/CommonProxy#init` 调 `radiation/CTNHRadiation.init`，消费模块只调其余门面方法（读清零剂量 / 注册本底 provider / 绑定材料与查询成分 / 世界源与屏蔽查询）；配置在 `config/ctnhlib_radiation.yaml`（`@Config(id = "ctnhlib_radiation")`），GT 物料辐射由 `RadiationTakeover` + `mixin/GTInventoryHazardMixin` 接管。消费模块不直接实现同位素、剂量或屏蔽逻辑。
- **Lib 不做游戏内容**：模块专属命令、包、构建器、Ponder 场景、Jade provider 一律放所属模块。

## ANTI-PATTERNS
- 用字符串 ID + `ForgeRegistries` 查找代替已存在的静态注册对象。
- 期望 `runData` 产出 GT 动态配方 JSON 并据此验证配方。
- 在模块内重复实现 `RecipeRemovalHelper` / `DataFilterPack` 的移除逻辑。
- 在 Lib 内加模块专属命令、数据包、构建器或 Ponder 场景。
- 在消费模块自行拼接版权行或逐字着色文本；传 `CTNHCopyright`，由 `CNRegistrate#copyrightTooltip` 产出。
- 用静态物品列表代替 `CTNHPonderItemTags` / `PonderTagItemGroups` 写死 tag 成员；tag 成员只在客户端同步后完整可读。
- 在 `mixin/` 新增正式 mixin 而不登记 `ctnhlib.mixins.json`；录制工作室的 `HiddenWindowMixin.java` 只登记在 `ponder/resources/ctnh.ponder.headless.json`，在 `-PponderExport` 的独立 mixin 配置下加载。
- 在 Lib 内重建 `jade/GTProvidersRegistrar` / `jade/JadePriorityManager`（Lib 无 `jade/` 包）。

## COMMANDS
```bash
./gradlew :modules:CTNH-Lib:build            # 编译 + 校验
./gradlew :modules:CTNH-Lib:spotlessApply    # 格式化（提交前必跑）
./gradlew :modules:CTNH-Lib:runData          # 数据生成；Lib 无 GatherDataEvent 入口，通常不产出内容
./gradlew :modules:CTNH-Lib:runClient        # 游戏内验证高亮 / Ponder / 命令
```
- 新增正式 mixin 后确认 `src/main/resources/ctnhlib.mixins.json` 已登记；录制工作室 mixin 确认 `ponder/resources/ctnh.ponder.headless.json`。
- lang 生成验证放到消费模块（其 `*Datagen` 调 `REGISTRATE.addLangProcessor()`）。
- 思索批量录制：`./gradlew :modules:<Module>:runClient "-PponderExport=modid:scene_id[,modid:scene_id...]"`（仅一个 `:modules:<Module>:runClient` 任务；可选 `-PponderFfmpeg=<ffmpeg 路径>`；产物默认 `modules/<Module>/build/ponder-run/ctnh-exports/ponder/`，日志 `modules/<Module>/build/ponder-run/logs/latest.log`）。

## SCOPE
仅 CTNH-Lib 共享代码与模块根 `ponder/` 思索录制工作室。无游戏内容、无模块专属配方与注册对象。

## READ WHEN
- 改跨模块工具类、动态包、配方移除过滤或 Mixin。
- 加共享 registrate 构建器或双语 lang 条目。
- 改思索视频导出、播放档位、AE2 线缆连接辅助或机器 UI 红框。
- 改思索隐藏窗口批量录制（`-PponderExport` / `ponder/export.gradle` / `HeadlessPonder` / `HiddenWindowMixin`）。
- 判断某段逻辑该放 Lib 还是所属功能模块。

## SOURCE OF TRUTH
- 源码：`modules/CTNH-Lib/src/main/java`（`tech/vixhentx/mcmod/ctnhlib` + `com/ctnhlang`）
- 资源与 mixin 配置：`src/main/resources/`（`ctnhlib.mixins.json`、`assets/ctnhlib/lang/{en_us,zh_cn}.json`）
- 录制工作室：`modules/CTNH-Lib/ponder/`（`ponder/export.gradle`、`ponder/README.md`、`ponder/java/dev/ctnh/ponder/HeadlessPonder.java`、`ponder/java/dev/ctnh/ponder/mixin/HiddenWindowMixin.java`、`ponder/resources/ctnh.ponder.headless.json`）与 `build.gradle` 的 `-PponderExport` 分支
- 代码优先于文档。

## WORKFLOW
1. 先读本文件与对应域的 `AGENTS.md`（见 DOMAIN GUIDE ROUTING）。
2. 改动落在正确域：注册/构建器 → `registrate/`，配方过滤 → `data/`，字节码补丁 → `mixin/`，辐射引擎 → `radiation/`，共享工具 → `utils/`。
3. 新增正式 mixin 类登记 `ctnhlib.mixins.json`；录制工作室 mixin 登记 `ponder/resources/ctnh.ponder.headless.json`。
4. 跑 `spotlessApply` 与 `:modules:CTNH-Lib:build`；行为改动在消费模块内验证。
5. 结构变化（新增/删除类、新子包）时同步更新本文件与对应域文档。
