# CTPP COMMON DOMAIN

## OVERVIEW
CTPP 的共享实现（89 个 Java 文件）：`CommonProxy`、方块与方块实体、动能机器逻辑、风扇处理、工具箱系统、市场交易机器与货币/票据数据模型、可放置发射器/反射镜/光束（服务端追踪与按区块下发），以及接线柱线缆危害。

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
|-- item/                      # 6: CTPPToolboxItem, CoinItem, GTHammerItem, GTWireCutterItem, MarketTicketItem；
                               debug/ContraptionDebugToolItem
|-- kinetic/fan/
|   |-- acidwashing/           # AcidWashingProcessingType, AcidwashingRecipe
|   |-- breathing/             # BreathingFanProcessingType, BreathingRecipe
|   `-- oiling/                # OilingRecipe
|-- machine/                   # 34: IKineticMachine, NotifiableStressTrait, SimpleKineticElectricWorkableMachine
|   |-- market/                 # 16: TradingMachine, KineticTradingMachine, MarketTicket, TradeEntry, TradeRestriction,
|   |                           TradeExecutor, PriceResolver, CurrencyUtil, CoinTooltip, CoinDenomination,
|   |                           CoinDenominationRegistry, GoodsAccess, GoodsIoMode, MarketIoConfigHandler,
|   |                           MarketTicketEditor, MarketUI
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
| 风扇处理配方类 | `common/kinetic/fan/{acidwashing,breathing,oiling}/`（类型注册在 `data/recipe/fanprocessing/`） |
| 工具箱系统 | `common/toolbox/`（13 个类；操作入口 `CTPPToolboxOperations`） |
| 工具箱菜单 | `common/menu/` |
| 机器模型 | `common/data/model/CTPPMachineModels.java`（`createMarketModel(boolean)` 用于交易机） |
| 市场交易机 | `common/machine/market/TradingMachine.java`（EU 交易机，`tradesPerTick()` 按等级缩放）、`common/machine/market/KineticTradingMachine.java`（应力驱动，仅背面可接轴） |
| 市场票据与货币数据模型 | `common/machine/market/`：`MarketTicket`、`TradeEntry`、`TradeRestriction`、`TradeExecutor`、`PriceResolver`、`CurrencyUtil`、`CoinDenomination`、`CoinDenominationRegistry`、`CoinTooltip` |
| 市场货物 I/O 与配置行 | `common/machine/market/GoodsAccess.java`、`common/machine/market/GoodsIoMode.java`、`common/machine/market/MarketIoConfigHandler.java`；由 `CommonProxy.commonSetup()` 经 `CombinedDirectionalFancyConfigurator.registerConfigHandler(...)` 注册到 `TradingMachine` |
| 市场票据编辑与界面 | `common/machine/market/MarketTicketEditor.java`、`common/machine/market/MarketUI.java`、`common/item/CoinItem.java`、`common/item/MarketTicketItem.java` |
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
- `CommonProxy.commonSetup()` 注册 Create 手臂交互点类型 `ctpp:gt_machine`，为 `TradingMachine` 注册 `MarketIoConfigHandler` 方向配置行，并为所有 `VOLTAGE_TERMINALS` 注册自定义旋转行为。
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
- `OilingRecipe.matches()` 当前恒返回 `false`（1/12 槽位照常声明），涂油处理尚未接通。
- `TradingMachine`：`ticketInventory`（9 槽，过滤 `MarketTicket::isTicket`）、`goodsInventory`（27 槽，拒绝 `MarketTicketItem`）、`moneyInventory`（8 槽，过滤 `CoinDenominationRegistry::isCoin`）、`goodsTank`（`GOODS_TANK_CAPACITY = 16_000` mB）；`tradesPerTick()` 为 `TRADES_PER_TICK`（0.05）× `2^(tier - LV)`，每笔交易耗电 `EU_PER_TRADE`（32）× `2^tier` EU，`tradeDebt` 上限 `MAX_TRADE_DEBT`（16.0）。每 tick 先把硬币折算进 `storedBalance`（`CurrencyUtil.total`）、交易后再 `CurrencyUtil.project` 重绘硬币槽；`advanceTrading()` 先经 `TradeExecutor.probe` 做 `readiness()` 干跑，避免进度条对无法成交的票据累积。
- `KineticTradingMachine`：`hasShaftTowards(face)` 只允许 `getRotationFacing().getOpposite()`；`canTrade()` 要求 `getKineticHolder().hasNetwork()` 且 `getKineticHolder().getSpeed() != 0`，否则 `powerFailure()` 返回 `NO_STRESS`；交易速率为 `TRADES_PER_TICK × |getKineticHolder().getSpeed()| / NOMINAL_RPM`（256 RPM 为基准），tooltip 的应力影响取 `getKineticDefinition().getTorque()`（来源 `MainConfig.INSTANCE.gtmConfig.marketStressPerRpm`）。
- 市场货物 I/O：`GoodsIoMode` 只有 `NONE`、`AUTO_OUTPUT`、`PROXY`；物品/流体各有一个面选择与模式循环（`selectItemFace` / `selectFluidFace`）。`AUTO_OUTPUT` 经 `GTTransferUtils` 把内部货物推进相邻容器；`PROXY` 经相邻方块的 capability 交易，相邻无对应 capability 时回退到机器内部 `goodsInventory` / `goodsTank`。
- 市场票据 NBT：外层 `receite`，条目字段 `content`、`coin`、`restriction`、`remaining_trade_count`；`MarketTicket.MAX_ENTRIES` 为 8，`remainingTrades` 小于 0 表示无限。`TradeRestriction` 只含 `BUY_ONLY`（`buy_only`）与 `SELL_ONLY`（`sell_only`）；无 `restriction` 标签或未知标签的单据按 `SELL_ONLY` 读取。`TradeEntry.tradeAmount()` 固定为 1（1 个物品或 1 mB），`PriceResolver.FIXED` 直接采用票面 `coin` 单价。
- `MarketTicketItem.canEdit(player)` 要求 `player.isCreative()` 且 `MainConfig.INSTANCE.ctnhConfig.allowTicketEditing`；编辑界面为 `MarketTicketEditor`，票面为空时物品模型经 `ClientProxy.onClientSetup()` 的 `CTPP.id("blank")` item property 切到空白贴图。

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
- 直接操作市场 `moneyInventory` 扣款或找零；货币变动必须经 `CurrencyUtil.total` / `CurrencyUtil.project` 的余额与硬币槽拆分。

## SCOPE
适用于 `src/main/java/com/mo_guang/ctpp/common` 及其子包。

## READ WHEN
- 在 CTPP 中实现动能机器、风扇处理、工具箱系统或 `CommonProxy` 接线。
- 修改接线柱、线缆危害、反射镜/光束或可放置发射器逻辑。
- 改动市场交易机、货币/票据数据模型或交易机货物 I/O。

## SOURCE OF TRUTH
- `common/CommonProxy.java` 与 `CTPPGTAddon.java` 的挂钩顺序。
- `common/terminal/TerminalWirePayment.java` 与 `common/terminal/TerminalNetwork.java`。
- `common/machine/multiblock/KineticGeneratorMachine.java` 的等级惩罚与效率。
- `common/machine/simple/PlaceableEmitterMachine.java` 的托管字段。
- `common/beam/EmitterBeamTracker.java` 的心跳/清扫与 `common/beam/BeamChunkIndex.java` 的已加载区块索引。
- `common/machine/market/TradingMachine.java`、`common/machine/market/KineticTradingMachine.java` 与 `common/machine/market/MarketTicket.java`。

## WORKFLOW
1. 加行为前先核对 `CommonProxy` 的初始化顺序。
2. 涉及应力 I/O 时确认 recipe capability 注册与 builder 用法。
3. 跑 `:modules:CTPP:build`；涉及机器行为在游戏内验证。
