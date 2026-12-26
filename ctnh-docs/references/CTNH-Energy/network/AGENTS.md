# CTNH-ENERGY NETWORK DOMAIN

## OVERVIEW
CTNH-Energy 的网络层（3 个 Java 文件）：LDLib 网络包与同步载荷。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 网络注册 | `registry/CENetWorking.init()`（`LDLNetworking.NETWORK.registerC2S(QCOpenCPUMenuPacket.class)`、`LDLNetworking.NETWORK.registerC2S(LocatePatternProviderPacket.class)`），由 `common/CommonProxy.init()` 调用 |
| 菜单打开包 | `network/packets/QCOpenCPUMenuPacket`（继承 LDLib `PacketIntLocation`；校验目标是 `QuantumComputerMENetworkPortBlockEntity` 后经 `MenuOpener.open` 打开 `AEMenus.QUANTUM_COMPUTER`） |
| 样板定位包 | `network/packets/LocatePatternProviderPacket`（C2S，载荷 `AEKey` 经 `AEKey.writeKey/readKey`；仅接受 `player.containerMenu` 为 `CraftingCPUMenu` 且目标为 `IActionHost`；遍历 `host.getActionableNode().getGrid().getNodes()` 中与玩家同 `Level` 的 `ICraftingProvider`，按 `getAvailablePatterns()` 匹配，主产物优先于副产物；向玩家发送 CTNH-Lib `BlockHighlightPacket`，最多 32 个位置；前 4 个位置另发 extendedae `MessageUtil.createEnhancedHighlightMessage` 聊天提示（键 `chat.ex_pattern_access_terminal.pos`）） |
| 定位包触发 | `event/ForgeClientEventHandler.onCraftingStatusClick`（Shift+左键点击 `CraftingCPUScreen` 合成状态表条目且 `getSlotUnderMouse() == null`；`mixin/ae2/emi/EmiAeBaseScreenStackProviderMixin` 在 Shift 按住时让该屏幕条目对 EMI 不可点击） |
| 同步载荷 | `network/syncdata/AEKeyPayLoad`（继承 LDLib `ObjectTypedPayload<AEKey>`；NBT 走 `AEKey.toTagGeneric/fromTagGeneric`，网络走 `AEKey.writeKey/readKey`） |
| 载荷类型注册 | `integration/ldlib/CELDLibPlugin.onLoad()`（`registerSimple(AEKeyPayLoad.class, AEKeyPayLoad::new, AEKey.class, 100)`） |

## CONVENTIONS
- 网络包走 LDLib 网络通道（`CENetWorking` 集中注册），不要另起 Forge `SimpleChannel`。
- 载荷的数据部分用 LDLib `ObjectTypedPayload` 注册类型，序列化只做编解码，不夹带业务判断。
- 打开量子计算机菜单的包（`QCOpenCPUMenuPacket`）处理前必须校验方块实体类型与区块已加载。
- 样板定位只查询玩家当前打开的 `CraftingCPUMenu` 所属 `IActionHost` 的网格，且跳过与 `player.level()` 不同的节点；请求只携带 `AEKey`，位置由服务端解析。
- 新增载荷类型要同时在 `CELDLibPlugin` 登记，否则同步时无法解析。

## ANTI-PATTERNS
- 在 `common/` 机器类里直接构造并发送网络包而绕过注册的包类型。
- 为同一个载荷同时提供 LDLib 与 Forge 两套编解码路径。
- 在包处理里跳过方块实体类型校验直接开菜单。
- 在 `LocatePatternProviderPacket` 中跨玩家当前 `Level` 查询提供者，或绕过 `ICraftingProvider.getAvailablePatterns()` 扫描方块实体。

## SCOPE
`modules/CTNH-Energy/src/main/java/tech/luckyblock/mcmod/ctnhenergy/network/` 及其子包，注册入口在 `registry/CENetWorking`。

## READ WHEN
- 新增或修改 Energy 的网络包、同步载荷
- 调整量子计算机 CPU 菜单的打开流程
- 调整合成状态表 Shift 点击定位样板的高亮与聊天提示

## SOURCE OF TRUTH
`network/` 下的包与载荷类、`event/ForgeClientEventHandler.onCraftingStatusClick` 的触发，以及 `registry/CENetWorking`、`common/CommonProxy.init()` 的注册顺序。

## WORKFLOW
1. 先在 `CENetWorking` 注册包类型；载荷类型在 `CELDLibPlugin` 注册。
2. `:modules:CTNH-Energy:build` 编译；联机行为在游戏内验证（客户端 + 服务端）。