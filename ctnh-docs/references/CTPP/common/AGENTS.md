# CTPP COMMON DOMAIN

## OVERVIEW
CTPP 的共享实现（89 个 Java 文件）：`CommonProxy`、方块与方块实体、动能机器逻辑、风扇处理、市场交易机（Market）、工具箱系统、可放置发射器/反射镜/光束（服务端追踪与按区块下发），以及接线柱线缆危害。

## STRUCTURE
```text
common/
|-- CommonProxy.java
|-- beam/                      # BeamChunkIndex, EmitterBeam, EmitterBeamTracker, IBeamRedirector
|-- block/                     # CTPPToolboxBlock, GeneratorCoilBlock, KineticMachineBlock, MagnetBlock（强度查询工具类）,
|                              MagnetPlacementHelper, MirrorBlock, VoltageTerminalBlock
|-- blockentity/               # CTPPToolboxBlockEntity, GeneratorCoilBlockEntity, IKineticBlockEntityExtension,
|                              KineticMachineBlockEntity, VoltageTerminalBlockEntity
|-- command/                   # CTPPTerminalCommands（/ctpp wire_damage_debug）、CTPPToolboxCommands
|-- condition/                 # MechanicalTierCondition（用 GTValues.VNF）、RPMCondition
|-- data/                      # GTArmInteractionPointTypes；model/CTPPMachineModels
|-- gui/widget/                # EmitterAngleDialWidget
|-- item/                      # CoinItem, CTPPToolboxItem, GTHammerItem, GTWireCutterItem, MarketTicketItem；
|                              debug/ContraptionDebugToolItem
|-- kinetic/fan/
|   |-- acidwashing/           # AcidWashingProcessingType, AcidwashingRecipe
|   |-- breathing/             # BreathingFanProcessingType, BreathingRecipe
|   `-- oiling/                # OilingRecipe
|-- machine/                   # IKineticMachine, NotifiableStressTrait, SimpleKineticElectricWorkableMachine
|   |-- market/                # 16: CoinDenomination, CoinDenominationRegistry, CoinTooltip, CurrencyUtil,
|   |                          # GoodsAccess, GoodsIoMode, KineticTradingMachine, MarketIoConfigHandler,
|   |                          # MarketTicket, MarketTicketEditor, MarketUI, PriceResolver, TradeEntry,
|   |                          # TradeExecutor, TradeRestriction, TradingMachine
|   |-- multiblock/            # BigDamMachine, ComplexRotatingMachine, KineticGeneratorMachine, KineticMultiblockMachine,
|   |                          # KineticOutputMachine, KineticTurbineMachine, KineticWorkableMultiblockMachine,
|   |                          # 以及定义在 KineticMultiblockMachine.java 内的 KineticRecipeLogic
|   |   |-- part/              # KineticPartMachine, MechanicalUpgradePartMachine
|   |   `-- windmillController/ # WindMillControlMachine, WindmillManager, WindmillSavedData
|   `-- simple/                # CarbonBrushesGeneratorMachine, ElectricGearBoxMachine, PlaceableEmitterMachine
|-- menu/                      # CTPPToolboxHostSlot, CTPPToolboxMenu, CTPPToolboxSlot
|-- terminal/                  # TerminalNetwork, TerminalWireDamageDebug, TerminalWireHazardManager, TerminalWirePayment
`-- toolbox/                   # 13: CTPPToolboxBinding(s), CTPPToolboxBlockRegistry, CTPPToolboxEvents, CTPPToolboxInventory,
                               CTPPToolboxItemCapability, CTPPToolboxOperations, CTPPToolboxSavedData, CTPPToolboxService,
                               CTPPToolboxSnapshot, CTPPToolboxSounds, CTPPToolboxSourceId, CTPPToolboxStackData
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 公共代理与初始化顺序 | `common/CommonProxy.java` |
| 动能机器基类与 trait | `common/machine/IKineticMachine.java`, `common/machine/NotifiableStressTrait.java`, `common/machine/SimpleKineticElectricWorkableMachine.java` |
| 动能多方块 | `common/machine/multiblock/`（同速判定、应力输出、涡轮、风力控制等） |
| 应力发电等级惩罚 | `common/machine/multiblock/KineticGeneratorMachine.java`（`maxKineticInputTier`、`getTierPenalty()`、显示行 `info4`） |
| 市场交易机 | `common/machine/market/`（16 个类）：基类 `TradingMachine`、应力变体 `KineticTradingMachine`；票据 `MarketTicket` / `TradeEntry` / `MarketTicketEditor`；结算 `TradeExecutor` / `PriceResolver`；货币 `CoinDenomination` / `CoinDenominationRegistry` / `CurrencyUtil` / `CoinTooltip`；货物 I/O `GoodsAccess` / `GoodsIoMode` / `MarketIoConfigHandler`；界面布局 `MarketUI` |
| 市场物品 | `common/item/{CoinItem, MarketTicketItem}.java` |
| 风扇处理配方类 | `common/kinetic/fan/{acidwashing,breathing,oiling}/`（类型注册在 `data/recipe/fanprocessing/`） |
| 工具箱系统 | `common/toolbox/`（13 个类；操作入口 `CTPPToolboxOperations`） |
| 工具箱菜单 | `common/menu/` |
| 机器模型 | `common/data/model/CTPPMachineModels.java`（含市场机器模板 `createMarketModel(boolean kinetic)`） |
| Create 手臂交互点 | `common/data/GTArmInteractionPointTypes.java`（在 `CommonProxy.commonSetup()` 注册） |
| 配方条件实现 | `common/condition/{RPMCondition, MechanicalTierCondition}.java` |
| 接线柱方块/实体 | `common/block/VoltageTerminalBlock.java`, `common/blockentity/VoltageTerminalBlockEntity.java`, `common/terminal/` |
| 反射镜与光束 | `common/block/MirrorBlock.java`（`IBeamRedirector` 实现）、`common/beam/{EmitterBeam, IBeamRedirector}.java`（`EmitterBeam` 为 `id/points/voltage/amps/tier` 不可变折线；`redirect(incoming, state)` 返回新方向或 `null` 表示吸收） |
| 光束服务端追踪与下发 | `common/beam/EmitterBeamTracker.java`（心跳与孤儿清扫、按区块 watch 下发）、`common/beam/BeamChunkIndex.java`（每维已加载区块索引与射线区间） |
| 可放置发射器 | `common/machine/simple/PlaceableEmitterMachine.java`（托管字段 `zenith` / `azimuth` / `transferDisabled` / `consumptionAmps`） |
| 线缆危害与支付 | `common/terminal/TerminalWireHazardManager.java`, `common/terminal/TerminalWirePayment.java`, `api/terminal/TerminalWireGeometry.java` |
| 线缆调试 | `common/terminal/TerminalWireDamageDebug.java`, `common/command/CTPPTerminalCommands.java`（`/ctpp wire_damage_debug on/off`） |

## CONVENTIONS
- `CommonProxy` 构造顺序：`init()` → `CTPPNetwork.init()` → `MainConfig.init()` → 注册自身到 mod 事件总线；`init()` 内依次做创造栏、菜单、Registrate、datagen、风扇 DeferredRegister、机器/配方条件/配方类型泛型监听。
- `CommonProxy.commonSetup()` 注册 Create 手臂交互点类型 `ctpp:gt_machine`，为所有 `VOLTAGE_TERMINALS` 注册自定义旋转行为，并经 `CombinedDirectionalFancyConfigurator.registerConfigHandler(...)` 为 `TradingMachine` 注册方向配置面板 `MarketIoConfigHandler`（左键选物品面、右键选流体面）。
- `CTPPGTAddon.initializeAddon()` 初始化方块/BE/方块映射并注册放置助手；`registerRecipeCapabilities()` 调 `CTPPRecipeCapabilities.init()`；`registerMultiblockPreviewHighlighters()` 注册三个 part 能力的高亮色；`addRecipes()` 调 `CTPPRecipes.init(provider)`。
- 配方 builder 在顶层 `data/recipe/`，不在 `common/` 下；风扇处理类型在 `data/recipe/fanprocessing/`。
- `CTPPToolboxItem.initCapabilities()` 提供 `CTPPToolboxItemCapability`；工具箱的装备/卸下/补充/存放全部经 `CTPPToolboxOperations`。
- `TerminalNetwork.handleUse()` 经 `TerminalWirePayment.prepare(...)` 生成全有或全无的细线抽取计划，不直接扣物品栏。
- 动能多方块要求所有输入仓同速：`KineticWorkableMultiblockMachine.checkInputSpeedConsistent()`（容差 0.01）设置 `speedConsistent`，未通过时 `onWorking()` 失败并显示 `sameSpeedRequired`。
- `RPMCondition` 对 `IKineticMachine` 用 `getKineticHolder().getSpeed()`、对 `KineticWorkableMultiblockMachine` 用 `Math.abs(controller.speed)` 与要求转速比较。
- `KineticGeneratorMachine`：`onStructureFormed()` 从 `KineticPartMachine`（`IO.IN`）取最大等级存入 `maxKineticInputTier`，`getTierPenalty() = (maxKineticInputTier - MV) * 0.1` 且仅在 `>= HV` 时生效；效率下限 10%（`Math.max(Math.min(base, 0.1), base - penalty)`）；`onStructureInvalid()` 重置等级与磁场强度；输出上限 `tier > 0 ? tier*4*V[tier] : 32`，显示行 `info0`–`info4`。
- `PlaceableEmitterMachine` 的 `zenith` / `azimuth` / `transferDisabled` / `consumptionAmps` 是托管字段，依赖 LDLib 的 ref 更新完成同步与脏标记；`adjustAngle()` / `setAngles()` 等 setter 内不要手动 `markDirty()`。
- `PlaceableEmitterMachine.beamTick()` 在服务端 tick 内推进光束：电压恒取 `GTValues.V[tier]`，安培取 `min(consumptionAmps, stored / voltage)`（不足一个 packet 时抽干余量并撤下光束）；路径追踪只在 `BeamChunkIndex.loadedRuns(...)` 给出的已加载区间内调 `level.clip`，命中 `IBeamRedirector` 时按 `redirect(dir, state)` 改向并累计 `bouncePenaltyBlocks(tier)`（`MAX_REFLECTIONS = 8`、`REFLECTION_VOLTAGE_KEEP = 0.95`），命中活体实体按 `DAMAGE_PER_TIER * tier` 造成魔法伤害，命中能量容器按到达电压 `acceptEnergyFromNetwork` 结算。光束与发射器可见性无关：`onLoad()` 订阅服务端 tick，`onUnload()` / `onMachineRemoved()` 撤下光束。
- `EmitterBeamTracker` 是服务端光束的所有者：`BEAMS` 按维度存 `id → (EmitterBeam, lastSeen)`；`setBeam` / `removeBeam` 只向正在监听光束所经区块的玩家发送 `SetEmitterBeamPacket` / `DelEmitterBeamPacket`（经 `GTNetwork.sendToPlayer`）；内容未变的存活光束每 tick 走 `touchBeam` 心跳，`ServerTickEvent`（`Phase.END`）每 `SWEEP_INTERVAL_TICKS`（20）清掉超过 `BEAM_TIMEOUT_TICKS`（100）无心跳的光束。`ChunkWatchEvent.Watch` 补发、`UnWatch` 撤销并清理空 watch 集，`PlayerEvent.PlayerLoggedOutEvent` 丢弃该玩家的 watch 记录。
- `BeamChunkIndex` 由 `ChunkEvent.Load` / `Unload` 维护每维已加载区块集合、`ServerStoppingEvent` 清空；`loadedRuns` 在「射线跨列 DDA」与「已加载集合扫描」间取成本更小者，`coveredLoadedChunks` / `chunkCovered` 供 watch 匹配，候选区块一律用 `Level.hasChunk` 复核。
- `VoltageTerminalBlockEntity` 在 `addLink()` 与首次 `serverTick()`（`terminalWiresRegistered` 守卫）时把链路注册进 `TerminalWireHazardManager`，移除时反注册。
- `TradingMachine` 的资金是 `storedBalance` 与 `moneyInventory` 硬币槽的互斥拆分：`tickTrades()` 先 `CurrencyUtil.total(...)` 合并、交易只改数值、`finally` 中 `CurrencyUtil.project(...)` 重绘硬币槽；硬币槽只收 `CoinDenominationRegistry::isCoin`，票据槽只收 `MarketTicket::isTicket`，货物槽排除 `MarketTicketItem`。
- 票据 NBT 根为 `receite`，`entries` 列表每条为 `TradeEntry`（`content` 为 AE2 `AEKey`、`coin` 单价、`restriction` 为 `buy_only` / `sell_only`、`remaining_trade_count` 剩余次数）；`MarketTicket.MAX_ENTRIES = 8`，多条目按 `next_entry` 游标轮询。`TradeRestriction.fromTagName` 对缺失或未知标签按 `SELL_ONLY` 解析。
- `TradeExecutor.tryTrade(...)` / `probe(...)` 每次交易移动 `TradeEntry.UNIT_AMOUNT = 1`（1 件物品或 1 mB）；`BUY_ONLY` 由机器收货付款（货物入机器、余额减少），`SELL_ONLY` 由机器出货收款（货物出机器、余额增加）；价格一律经 `PriceResolver`（`TradingMachine.getPriceResolver()` 默认 `PriceResolver.FIXED`）。
- `TradingMachine` 的 `tradesPerTick()` 基准为 `0.05`，电力型按 `tier - LV` 左移倍率、每笔交易消耗 `32 × 2^tier` EU；`KineticTradingMachine` 固定 `LV` 等级、以 `|speed| / 256` 缩放速率，`canTrade()` 要求 `hasNetwork() && getSpeed() != 0`，应力值取机器定义（`MainConfig.INSTANCE.gtmConfig.marketStressPerRpm`），转轴只开在旋转朝向背面。
- 货物 I/O 分物品面与流体面：`GoodsIoMode` 为 `NONE` / `AUTO_OUTPUT` / `PROXY`；`PROXY` 经 `getGoodsHandler()` / `getGoodsFluids()` 直接对相邻方块能力交易，`AUTO_OUTPUT` 在 `tickAutoOutput()` 用 GT 过滤传输推出货物；`MarketIoConfigHandler` 的面按钮与点击都调 `selectItemFace` / `selectFluidFace` 循环切换。
- `MarketTicketItem.canEdit(player)` 要求创造模式且 `MainConfig.INSTANCE.ctnhConfig.allowTicketEditing` 为真；满足时右键经 `HeldItemUIFactory` 打开 `MarketTicketEditor`，保存校验单价为正、次数为 -1 或非负，条目为空的票据不保存。
- `OilingRecipe.matches()` 当前恒返回 `false`（1/12 槽位照常声明），涂油处理尚未接通。

## TRAIT / CAPABILITY LAYERING
动能应力的分层落点（约束以 `references/_architecture/AGENTS.md` §4 为准）：

| 层 | 实现 |
|----|------|
| Recipe capability | `api/StressRecipeCapability`（`"su"`, Float），并行上限经 `getMaxParallelByInput`；`CTPPRecipeCapabilities.SU` 是其别名 |
| Machine trait | `NotifiableStressTrait extends NotifiableRecipeHandlerTrait<Float> implements ICapabilityTrait`，持有应力 I/O 状态 |
| RecipeLogic | `KineticRecipeLogic`（定义在 `KineticMultiblockMachine.java` 内） |
| Machine 子类 | 只放动能机器特有规则（RPM/tier 判定、结构约束） |

- 应力 I/O 不要用裸 JSON 键拼；`StressRecipeCapability` 与 `CTPPRecipeBuilder`（`.inputStress()` / `.outputStress()`）配套使用。
- 并行计算属 recipe capability 与 `CTPPParallelLogic`，不要在机器子类里重算。
- 机器字段与 trait 字段禁止并存形成双重所有权。

## ANTI-PATTERNS
- 改动能/电动机器等级时只改注册代码，不核对生成的模型与配方。
- 绕过 `TerminalWirePayment` 直接扣线材；必须走计划以保证原子性。
- 在 `PlaceableEmitterMachine` 的角度/功耗 setter 里手动 `markDirty()`。
- 在 `VoltageTerminalRenderer` 或 `TerminalWireHazardManager` 中重复 `TerminalWireGeometry` 的数学。
- 对未加载区块做光束命中判定：`level.clip` / `getBlockState` 必须限制在 `BeamChunkIndex.loadedRuns(...)` 给出的区间内，否则会同步加载甚至生成区块。
- 在 `common/` 内用物品/方块 ID 字符串反查注册对象，而非 `CTPPBlocks.*` / `CTPPItems.*` 等静态对象。
- 用硬币槽直接加减金额或跳过 `CurrencyUtil.project()`：余额以 `storedBalance + 硬币槽` 为准，硬币只是展示的投影。
- 在交易/GUI 中硬编码货币面额换算或绕过 `PriceResolver` 取价。
- 在票据 NBT 中改写 `restriction` 标签名（`buy_only` / `sell_only` 为存档数据），或假设单条 `TradeEntry` 可同时买卖。

## SCOPE
适用于 `src/main/java/com/mo_guang/ctpp/common` 及其子包。

## READ WHEN
- 在 CTPP 中实现动能机器、风扇处理、工具箱系统或 `CommonProxy` 接线。
- 修改接线柱、线缆危害、反射镜/光束或可放置发射器逻辑。
- 修改市场交易机、票据/货币或货物 I/O。

## SOURCE OF TRUTH
- `common/CommonProxy.java` 与 `CTPPGTAddon.java` 的挂钩顺序。
- `common/terminal/TerminalWirePayment.java` 与 `common/terminal/TerminalNetwork.java`。
- `common/machine/multiblock/KineticGeneratorMachine.java` 的等级惩罚与效率。
- `common/machine/simple/PlaceableEmitterMachine.java` 的托管字段。
- `common/beam/EmitterBeamTracker.java` 的心跳/清扫与 `common/beam/BeamChunkIndex.java` 的已加载区块索引。
- 市场：`common/machine/market/TradingMachine.java`（资金合并/投影）、`common/machine/market/TradeExecutor.java`、`common/machine/market/MarketTicket.java`、`common/machine/market/CurrencyUtil.java`。

## WORKFLOW
1. 加行为前先核对 `CommonProxy` 的初始化顺序。
2. 涉及应力 I/O 时确认 recipe capability 注册与 builder 用法。
3. 跑 `:modules:CTPP:build`；涉及机器行为在游戏内验证。
