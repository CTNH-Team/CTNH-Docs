# CTNH-CORE INTEGRATION DOMAIN

## OVERVIEW
Core 负责的可选第三方集成（5 个 Java 文件）：EMI、Create Diesel、FTB Essentials，以及 CTPP（可放置发射器隐藏）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| EMI 插件 | `integration/emi/CTNHCoreEmiPlugin.java`, `integration/emi/CTNHExtraEmiPlugin.java` |
| Create Diesel | `integration/creatediesel/DistillationCategoryLayout.java`, `integration/creatediesel/GTBedrockOilBridge.java` |
| FTB Essentials | `integration/ftbessentials/AsyncRtpManager.java`（`/rtp` 并发参数来自 `CTNHConfig.Rtp.rtpWindowSize` / `rtpMaxGlobalInFlight` / `rtpFallbackConcurrency`） |
| CTPP 发射器隐藏 | `integration/emi/CTNHCoreEmiPlugin.java#CTPPDisable()`，遍历 `CTPPMachines.PLACEABLE_EMITTER` |

## CONVENTIONS
- 集成保持隔离与可选；不得成为 common 代码的硬依赖。
- 宽泛的跨 mod 配方兼容一般归 Core（聚合方），feature 模块只保留各自的机制集成。
- FTB Essentials 经 `modImplementation("dev.ftb.mods:ftb-essentials-forge:...")` 引入（编译与运行都在类路径上）；`AsyncRtpManager` 以滑动窗口的异步区块加载搜索实现 `/rtp`，依赖 `mixin/mc/ServerChunkCacheAccessor`。
- `/rtp` 的并发参数只由 `CTNHConfig.rtp` 提供，类内没有同名常量：`windowSize()` 读 `rtpWindowSize`（默认 4），`maxGlobalInFlight()` 读 `rtpMaxGlobalInFlight`（默认 4）并经 `configuredCap()` 与 `updateLoadLimit()` 的服务器 MSPT 限流（≥45 ms 限 1、≥35 ms 限 2，持续低于阈值 20 tick 恢复），`fallbackConcurrency()` 读 `rtpFallbackConcurrency`（默认 2）。每玩家搜索的 `Search` 的 `windowSize()` 从 `targetWindow = 2` 起步，无失败反馈时上限 3，等待间隔取 `EXPAND_AFTER_TICKS`（10）与 `averageLoadNanos / 100_000_000L` 的较大值并封顶 30 tick（`targetWindow >= 4` 时下限 20 tick），据此逐步放宽到玩家均分份额与配置上限的较小值；派发在服务端 `onServerTick` 按 `TICK_BUDGET_NS`（2 ms）预算执行，单 tick 至多启动 `MAX_DISPATCH`（4）个请求，采样每批 `SAMPLE_BATCH`（8）个候选。
- 候选区块按 `ChunkStatus.FEATURES`（`SCAN_STATUS`）生成扫描，`RTP_TICKET` 以玩家 UUID 为 key、按 `TicketKey`（chunk 与 level）在 `search.tickets` 引用计数；单请求超过 `CHUNK_TIMEOUT_SECONDS`（30s）丢弃，票据在 `onServerTick` 的 `Request` 的 `deliver()`/`release()` 主线程路径释放（`DistanceManager` 与 `search.tickets` 只在主线程写）。命中落点经 `prepareLanding` 提升到 `ChunkStatus.FULL` 并复检世界边界、忽略/未解锁群系、`isLandable`、`hasRoomAbove`（地表上方 3 格净空）与 `isExposedSurface`（高度图之上至建筑上限只有空气/树叶，排除洞穴/洞底误判）；复检失败由 `Search` 的 `retryLanding` 重置窗口继续搜索，成功后 `keepChunkResident` 挂 200 tick（10s）自过期 `RTP_KEEP_TICKET` 再传送。
- 落点扫描只取 `Heightmap.Types.MOTION_BLOCKING_NO_LEAVES` 地表（`scanColumn` 限 `ScanBand` 的 minY..maxBuildHeight-4），`isLandable` 要求上方为可站立面（`isFaceSturdy`、无液体）并排除树叶、栅栏/栅栏门、墙、滴水石、`IGNORE_RTP_BLOCKS` 与暮色森林云/塔木方块。3x3 兜底（`requestFallbackArea`/`dispatchFallbackNeighbor`）逐块扫描邻区块；`isMostlyWater`（`WATER_CHUNK_THRESHOLD` = 161）为真的整块水域直接重采样而不启动兜底。暮色森林维度额外过滤 `LandmarkStructure` 地标区块（`Twilight.nearLandmark`/`hasLandmark`）、未解锁群系（`Twilight.unlocked` 走 `Restrictions.isBiomeSafeFor`）与 `Twilight.unsafeFloor` 方块。
- Create Diesel 集成核心是 `DistillationCategoryLayout`，为可变高度的蒸馏配方动态居中；其客户端 mixin 在 `mixin/creatediesel/` 与 `mixin/emi/`。
- EMI `CTNHCoreEmiPlugin.initialize()` 在 `EIODisable()`/`CreateDisable()` 之外还会调用 `CTPPDisable()`：遍历 `CTPPMachines.PLACEABLE_EMITTER`，把 `definition::getItem` 加进禁用栈 —— 可放置发射器机器物品是无法获取的中间产物（放置/掉落走原版 GT 发射器部件，注册在空创造栏，不应出现在 EMI 中）。禁用方式为 `registry.disableStack(EmiStack.of(item.get()))`。

## ANTI-PATTERNS
- 把可选集成搬进基础模块。
- 让非集成代码在类加载期就要求集成类存在。
- 在 `AsyncRtpManager` 内复制并发配置默认值，或在服务端 tick 调度之外写 `DistanceManager`/票据计数；并发只经 `CTNHConfig.rtp` 与 `windowSize()`/`maxGlobalInFlight()`/`fallbackConcurrency()` 读取。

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
