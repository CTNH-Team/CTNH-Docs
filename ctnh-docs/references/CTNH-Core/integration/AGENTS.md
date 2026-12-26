# CTNH-CORE INTEGRATION DOMAIN

## OVERVIEW
Core 负责的可选第三方集成（5 个 Java 文件）：EMI、Create Diesel、FTB Essentials，以及 CTPP（可放置发射器隐藏）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| EMI 插件 | `integration/emi/CTNHCoreEmiPlugin.java`, `integration/emi/CTNHExtraEmiPlugin.java` |
| Create Diesel | `integration/creatediesel/DistillationCategoryLayout.java`, `integration/creatediesel/GTBedrockOilBridge.java` |
| FTB Essentials | `integration/ftbessentials/AsyncRtpManager.java`（`/rtp` 并发参数来自 `CTNHConfig.Rtp`：`rtpWindowSize` 默认 4/范围 1..8、`rtpMaxGlobalInFlight` 默认 4/范围 1..32、`rtpFallbackConcurrency` 默认 2/范围 1..8） |
| CTPP 发射器隐藏 | `integration/emi/CTNHCoreEmiPlugin.java#CTPPDisable()`，遍历 `CTPPMachines.PLACEABLE_EMITTER` |

## CONVENTIONS
- 集成保持隔离与可选；不得成为 common 代码的硬依赖。
- 宽泛的跨 mod 配方兼容一般归 Core（聚合方），feature 模块只保留各自的机制集成。
- FTB Essentials 经 `modImplementation("dev.ftb.mods:ftb-essentials-forge:...")` 引入（编译与运行都在类路径上）；`AsyncRtpManager` 以滑动窗口的异步区块加载搜索实现 `/rtp`，依赖 `mixin/mc/ServerChunkCacheAccessor`。
- `/rtp` 的三档并发只由 `CTNHConfig.rtp` 提供：`rtpWindowSize`（单搜索上限，默认 4，范围 1..8）、`rtpMaxGlobalInFlight`（全局上限，默认 4，范围 1..32）、`rtpFallbackConcurrency`（3x3 兜底扫描并发上限，默认 2，范围 1..8）；每次派发经 `windowSize()` / `maxGlobalInFlight()` / `fallbackConcurrency()` 读取，类内没有同名常量。单搜索窗口在 `Search.windowSize()` 内自适应：从 2 起步，上限为配置值、全局名额在活跃搜索间的均分与 `3 + rejected` 三者中的最小值；已派发且处于非兜底状态时，`inFlight` 达到当前窗口且距上次扩窗满延迟则追加 1；延迟下限为 `EXPAND_AFTER_TICKS`（10 tick），并按平均区块加载耗时拉长，窗口达到 4 后至少 20 tick。全局并发经 `maxGlobalInFlight()` 受 `loadLimit` 压制（服务器 MSPT ≥45 降到 1、≥35 降到 2，恢复需连续 20 tick 低于对应阈值），只限制后续派发，已启动的生成自然收尾。调度在 `onServerTick` 的 `TickEvent.ServerTickEvent` 末尾执行，单 tick 预算 `TICK_BUDGET_NS`（2ms）、最多派发 `MAX_DISPATCH`（4）个请求、每批采样 `SAMPLE_BATCH`（8）。
- 候选区块按 `ChunkStatus.FEATURES` 生成（`SCAN_STATUS`），以玩家 UUID 为键的 `RTP_TICKET` 按 `TicketKey(chunk, level)` 引用计数；请求在构造时挂票，`release` 递减，所有票据操作与 `DistanceManager` 写入都在服务端主线程（`onServerTick` 或事件回调）完成；单次请求的 `future` 超过 `CHUNK_TIMEOUT_SECONDS`（30s）即丢弃并记录错误堆栈，`releaseAllTickets` 释放该搜索所有尚未释放请求的票据（取消/失败/完成与转 FULL 落地前路径）。取样阶段跳过已尝试区块、世界边界外、`TeleportCommands.IGNORE_RTP_BIOMES` 与暮色森林未解锁群系（`Restrictions.isBiomeSafeFor`）、暮色森林地标中心 2 区块内及被 `FTBEssentialsEvents.RTP_EVENT` 否决的点；单次搜索最多重采样 `MAX_RESAMPLE`（128）次。
- 落点扫描按维度建筑高度 `[getMinBuildHeight, getMaxBuildHeight - 4]` 检查 `MOTION_BLOCKING_NO_LEAVES` 高度图，要求落脚方块可站立（排除树叶、栅栏/墙/栅栏门、滴水石、`TeleportCommands.IGNORE_RTP_BLOCKS` 与暮色森林云/塔木）且上方 3 格无碰撞、无流体；候选列无落点且当前未处于兜底扫描时发起 3x3 邻区块兜底（逐块加载，受 `rtpFallbackConcurrency` 限制；水列达到 `WATER_CHUNK_THRESHOLD` 161 列的近乎全水区块跳过兜底直接重采样）。命中点提升至 `ChunkStatus.FULL` 后复核实际落点（`isExposedSurface` 防高度图偏低、`isLandable`、`hasRoomAbove`、暮色森林地标与群系）；FULL 校验失败经 `retryLanding` 保留尝试计数重采样，成功后 `finish` 释放全部搜索票据、经 `keepChunkResident` 给目标区块挂 10s（200 tick）自过期 `RTP_KEEP_TICKET`（FULL 级，使传送直接命中已生成区块），再传送到地面上方。
- Create Diesel 集成核心是 `DistillationCategoryLayout`，为可变高度的蒸馏配方动态居中；其客户端 mixin 在 `mixin/creatediesel/` 与 `mixin/emi/`。
- EMI `CTNHCoreEmiPlugin.initialize()` 在 `EIODisable()`/`CreateDisable()` 之外还会调用 `CTPPDisable()`：遍历 `CTPPMachines.PLACEABLE_EMITTER`，把 `definition::getItem` 加进禁用栈 —— 可放置发射器机器物品是无法获取的中间产物（放置/掉落走原版 GT 发射器部件，注册在空创造栏，不应出现在 EMI 中）。禁用方式为 `registry.disableStack(EmiStack.of(item.get()))`。

## ANTI-PATTERNS
- 把可选集成搬进基础模块。
- 让非集成代码在类加载期就要求集成类存在。

## SCOPE
适用于 `src/main/java/io/github/cpearl0/ctnhcore/integration`。

## READ WHEN
- 改动 Core 中的 EMI、Create Diesel、FTB Essentials 或 CTPP 兼容。

## SOURCE OF TRUTH
- `integration/emi/`、`integration/creatediesel/`、`integration/ftbessentials/` 下的类；接线在 `common/CommonProxy.java`。

## WORKFLOW
1. 改钩子前先确认集成目标 mod 的版本。
2. 集成依赖 mixin 时检查 mixin JSON 条目。
3. 跑 `:modules:CTNH-Core:build`，并在装有目标 mod 的运行时验证。
