# CTNH-LIB COMMAND DOMAIN

## OVERVIEW
共享聊天辅助与 `/ctnh` 检查命令，外加仅开发用的矿脉观察命令、辐射状态命令与维度传送命令（3 个 Java 文件）；客户端另有思索导出命令 `/ctnh ponder export <ponderId>`，实现位于 `client/ponder/export/PonderExportCommand`。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 命令注册 | `command/CTNHCommands.java`（`/ctnh` 根，permission 0；`/ctnh dim` permission 2；`/ctnh showores` permission 2；`/ctnh radiation <target>` permission 2） |
| 手持检查 | `command/CTNHCommands.java#executeHand`（`/ctnh hand`） |
| 标签检查 | `command/CTNHCommands.java#executeShowTag`（`/ctnh showtag item\|block\|fluid <tag>`，带标签补全） |
| 维度传送 | `command/CTNHCommands.java#teleportDimension`（`/ctnh dim <dimension> [pos]`，`DimensionArgument.dimension()` + 可选 `Vec3Argument.vec3()`，permission 2、仅玩家；无 `pos` 时取来源位置；目标须在目标维度 `isInWorldBounds` 与 `WorldBorder` 内，否则报 `argument.pos.outofworld` 返回 0；成功后清零 `fallDistance` 并广播 `command.ctnhlib.dim.done`，参数为目标维度 id） |
| 开发用矿脉观察 | `command/CTNHCommands.java#executeShowOres`（`/ctnh showores <radius 1-4>`，仅玩家） |
| 辐射状态 | `command/CTNHCommands.java#showRadiation`（`/ctnh radiation` 读自身，`/ctnh radiation <target>` 读指定玩家，permission 2；输出累积剂量、平滑剂量率、症状阶段、本底 / 背包 / 世界源场 / 区块污染分解、NC 等值、世界源 / 污染区块 / 场子区块计数、同位素 / 放射性材料计数、GT 接管开关与背包来源前 5 项） |
| 辐射区块扫描 | `command/CTNHCommands.java#executeRadiationScan`（`/ctnh radiation scan`，仅玩家；经 `CTNHRadiation.scanChunkNow` 报本区块放射性方块数 / 已登记源数 / 总活度 / 登记门槛，另报本区块污染总量与朝最近源的 γ / 中子屏蔽透过率） |
| 思索导出（客户端命令） | `client/ponder/export/PonderExportCommand.java`（`RegisterClientCommandsEvent` 注册 `/ctnh ponder export <ponderId>`，仅客户端；场景 id 补全取自已注册思索条目按 `title()` 编译的结果，执行时核对编译出的场景 id） |
| 注册表 / NBT 读取 | `command/CTNHCommandInspector.java` |
| 点击复制聊天行 | `command/CTNHCommandChatHelper.java`（`MAX_VALUE_LINE_LENGTH = 256`） |
| Lang keys | `src/main/resources/assets/ctnhlib/lang/{en_us,zh_cn}.json`（`command.ctnhlib.*`，含 `command.ctnhlib.dim.done` 与 `command.ctnhlib.ponder.export.*`） |

## CONVENTIONS
- 命令经 `common/CommonProxy#registerCommands(RegisterCommandsEvent)` 调 `CTNHCommands.register(dispatcher, buildContext)` 注册（Forge 总线事件）；客户端显示 `/ctnh ponder export` 由 `client/ponder/export/PonderExportCommand` 经 `@Mod.EventBusSubscriber(value = Dist.CLIENT)` 在 `RegisterClientCommandsEvent` 上另行注册，不经 `CommonProxy`。
- 玩家可见输出统一经 `CTNHCommandChatHelper`：`labeledLines` 超过 `MAX_VALUE_LINE_LENGTH`（256）时拆成可复制续行并追加 `command.ctnhlib.value.truncated` 摘要行；值行统一带 `ClickEvent.Action.COPY_TO_CLIPBOARD` 与悬浮提示。
- `/ctnh` 根命令 `requires(src -> src.hasPermission(0))`，管理子命令各自 `requires(src -> src.hasPermission(2))`（`dim`、`showores`、`radiation <target>`）；`/ctnh dim <dimension> [pos]` 经 `DimensionArgument` 取目标维度、`Vec3Argument` 取可选坐标，`teleportDimension` 用 `source.getPlayerOrException()` 要求玩家执行，越界或超世界边界报 `argument.pos.outofworld` 返回 0，成功后 `teleportTo` 保留执行者朝向并清零 `fallDistance`，再以 `sendSuccess(..., true)` 广播 `command.ctnhlib.dim.done`（参数为目标维度 id）。
- `CTNHCommandInspector` 用 `ForgeRegistries.{ITEMS,BLOCKS,FLUIDS}.getKey(...)` 只为渲染注册键（`/ctnh hand` 的 id 行、`showtag` 成员），不做字符串 → 对象的反查；Lib 内唯一的同类用法在 `common/MultiblockHelper`（生成模式代码文本时渲染方块 id）。
- `/ctnh showores <radius>` 是开发用命令（permission 2、仅玩家）：遍历玩家周围 `radius`（1-4）个区块柱，跳过未加载区块与 `hasOnlyAir` 段，保留匹配 `forge:ores` 方块标签的方块，其余非空气方块经 `level.setBlock(..., Blocks.AIR.defaultBlockState(), Block.UPDATE_CLIENTS)` 清除，最后用 `command.ctnhlib.showores.done` 汇报 cleared / kept / skipped / elapsedMs。
- `/ctnh showtag` 用 `SUGGEST_TAGS` 按请求的注册表补全已知标签；未知标签与空标签分别报 `command.ctnhlib.error.unknown_tag` / `empty_tag`。
- `/ctnh radiation` 只经 `CTNHRadiation` 门面读取剂量与分布（`doseOf` / `backgroundSvPerHour` / `inventorySvPerHour` / `fieldSvPerHour` / `contaminationSvPerHour` / `inventoryContributions` / `scanChunkNow` / `nearestSourcePos` / `attenuation` / `isGtTakeoverActive` 等）；`radiation` 子命令无参数时仅玩家可用并报 `command.ctnhlib.error.player_only`，`scan` 同样仅玩家可用，`radiation <target>` 由 `EntityArgument.player()` 指定目标。
- 辐射输出 lang key 为 `command.ctnhlib.radiation.*`（阶段名 `command.ctnhlib.radiation.stage.0`～`.5`），剂量 / 活度格式化走 `Dose`（`formatTotal` / `formatRate` / `formatBq`），剂量率配色由 `rateColor` 分档、阶段配色由 `stageColor` 决定，背包来源最多列 `MAX_RADIATION_SOURCES`（5）条。
- `@SuppressWarnings("removal")` 标在 `CTNHCommands` 上，用于压制 Brigadier/Forge 弃用 API 警告。

## ANTI-PATTERNS
- 把模块专属命令加进 Lib；应注册在所属模块。
- 把 `showores` 半径放宽到 4 以上或在正式存档执行；它会破坏性清除方块。
- 在命令里用字符串 ID + `ForgeRegistries` 反查注册对象（只允许渲染注册键）。
- 在辐射命令里绕过 `CTNHRadiation` 门面直接调 `RadiationDoseStore` / `RadiationSourceRegistry` / `RadiationField` 内部方法。

## SCOPE
适用于 `src/main/java/tech/vixhentx/mcmod/ctnhlib/command`。

## READ WHEN
- 改共享聊天辅助、检查命令行为、`/ctnh dim` 维度传送、辐射状态 / 扫描命令或 `showores` 开发工具。
- 改 `/ctnh ponder export` 客户端命令注册（实现在 `client/ponder/export/PonderExportCommand`）。

## SOURCE OF TRUTH
- `command/CTNHCommands.java` 及其注册点（`common/CommonProxy` 的 `RegisterCommandsEvent`）。
- `client/ponder/export/PonderExportCommand.java` 及其客户端 `RegisterClientCommandsEvent` 注册点。
- 文案以 `src/main/resources/assets/ctnhlib/lang/{en_us,zh_cn}.json` 为准。

## WORKFLOW
1. 先判断命令属于 Lib 还是功能模块。
2. 改 `showores` 后在测试存档验证 `forge:ores` 过滤与 `Block.UPDATE_CLIENTS` 传播。
3. 跑 `:modules:CTNH-Lib:build`。
