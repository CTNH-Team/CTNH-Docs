# CTNH-ENERGY NETWORK DOMAIN

## OVERVIEW
CTNH-Energy 的网络层（3 个 Java 文件）：LDLib 网络包与同步载荷。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 网络注册 | `registry/CENetWorking.init()`（`LDLNetworking.NETWORK.registerC2S(QCOpenCPUMenuPacket.class)` 与 `registerC2S(LocatePatternProviderPacket.class)`），由 `common/CommonProxy.init()` 调用 |
| C2S 包（打开量子计算机菜单） | `network/packets/QCOpenCPUMenuPacket`（继承 LDLib `PacketIntLocation`；校验目标是 `QuantumComputerMENetworkPortBlockEntity` 后经 `MenuOpener.open` 打开 `AEMenus.QUANTUM_COMPUTER`） |
| C2S 包（定位样板提供者） | `network/packets/LocatePatternProviderPacket`（实现 LDLib `IPacket`；构造参数为 `AEKey`，`encode/decode` 走 `AEKey.writeKey/readKey`；`execute` 要求 `player.containerMenu instanceof CraftingCPUMenu` 且 target 为 `IActionHost`，在该节点 grid 内过滤同维度节点，经 `ICraftingProvider.getAvailablePatterns()` 匹配主产物或副产物输出，主产物优先且仅在无主产物时回退副产物；按位置回发 CTNH-Lib `BlockHighlightPacket`，最多 32 处高亮，前 4 处经 `MessageUtil.createEnhancedHighlightMessage(player, pos, dimension, "chat.ex_pattern_access_terminal.pos")` 追加聊天提示；位置解析覆盖 `BlockEntity`、`AEBasePart`、GT `MetaMachine`） |
| 同步载荷 | `network/syncdata/AEKeyPayLoad`（继承 LDLib `ObjectTypedPayload<AEKey>`；NBT 走 `AEKey.toTagGeneric/fromTagGeneric`，网络走 `AEKey.writeKey/readKey`） |
| 载荷类型注册 | `integration/ldlib/CELDLibPlugin.onLoad()`（`registerSimple(AEKeyPayLoad.class, AEKeyPayLoad::new, AEKey.class, 100)`） |

## CONVENTIONS
- 网络包走 LDLib 网络通道（`CENetWorking` 集中注册），不要另起 Forge `SimpleChannel`。
- 载荷的数据部分用 LDLib `ObjectTypedPayload` 注册类型，序列化只做编解码，不夹带业务判断。
- 服务端处理包前必须校验方块实体类型与区块已加载，再打开菜单。
- `LocatePatternProviderPacket` 只读当前打开的 `CraftingCPUMenu` 所属 `IActionHost` 的 grid，不扫描世界、不跨维度定位；高亮复用 CTNH-Lib `BlockHighlightPacket`，聊天提示复用 ExtendedAE `MessageUtil` 的 `chat.ex_pattern_access_terminal.pos` 文案。
- 新增载荷类型要同时在 `CELDLibPlugin` 登记，否则同步时无法解析。

## ANTI-PATTERNS
- 在 `common/` 机器类里直接构造并发送网络包而绕过注册的包类型。
- 为同一个载荷同时提供 LDLib 与 Forge 两套编解码路径。
- 在包处理里跳过方块实体类型校验直接开菜单。

## SCOPE
`modules/CTNH-Energy/src/main/java/tech/luckyblock/mcmod/ctnhenergy/network/` 及其子包，注册入口在 `registry/CENetWorking`。

## READ WHEN
- 新增或修改 Energy 的网络包、同步载荷
- 调整量子计算机 CPU 菜单的打开流程
- 修改合成状态界面 Shift 点击定位样板提供者的服务端解析或高亮回包

## SOURCE OF TRUTH
`network/` 下的包与载荷类，以及 `registry/CENetWorking`、`common/CommonProxy.init()` 的注册顺序。

## WORKFLOW
1. 先在 `CENetWorking` 注册包类型；载荷类型在 `CELDLibPlugin` 注册。
2. `:modules:CTNH-Energy:build` 编译；联机行为在游戏内验证（客户端 + 服务端）。