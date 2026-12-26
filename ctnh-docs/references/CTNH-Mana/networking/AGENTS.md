# CTNH-MANA NETWORKING DOMAIN

## OVERVIEW
Mana 的网络层（13 个 Java 文件）：`CMNetworking` 注册 12 个数据包，覆盖 Caduceus 轮盘、索引/命运、奥术精灵法杖、拮抗、虚境入侵、设备干扰、克雷松/泰拉阔剑表现、解构光束与季节状态。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 网络注册 | `networking/packets/CMNetworking.java`（`init()` 基于 `LDLNetworking.NETWORK`：C2S 注册 `CaduceusPacket`, `IndexFortunaPacket`, `ArcaneWandPacket`, `TerraSwingPacket`；S2C 注册 `IndexTargetParticlePacket`, `IndexTargetBlockPacket`, `AntagonismPacket`, `ZenithInvadePacket`, `DeconstructionBeamPacket`, `DisplacementPacket`, `NullSignalPacket`, `DreamSeasonPacket`） |
| 拮抗包 | `networking/packets/AntagonismPacket.java` |
| Caduceus 包 | `networking/packets/CaduceusPacket.java` |
| 索引包 | `networking/packets/IndexFortunaPacket.java`, `IndexTargetBlockPacket.java`, `IndexTargetParticlePacket.java` |
| 法杖与剑气包 | `networking/packets/ArcaneWandPacket.java`（无参请求开配置面板；带法杖 UUID 与技能 ID 提交选技）、`TerraSwingPacket.java`（客户端空挥泰拉阔剑上报，服务端 `TerraWave.fire`） |
| 虚境入侵包 | `networking/packets/ZenithInvadePacket.java`（`ACTION_START` / `ACTION_STOP` 与持续时间） |
| 设备干扰与伪装包 | `networking/packets/NullSignalPacket.java`（`entityId` 伪装标签或 `eyes: Map<BlockPos,Long>` 坍缩眼位置） |
| 解构光束 / 位移特效 | `networking/packets/DeconstructionBeamPacket.java`（两端点粒子束）、`networking/packets/DisplacementPacket.java`（偏移原点与朝向 → `DisplacementEcho`） |
| 季节同步 | `networking/packets/DreamSeasonPacket.java`（维度、激活、是否播放进入动画 → `DestructionTransition.sync`） |

## CONVENTIONS
- `CMNetworking.init()` 由 `common/CommonProxy.onCommonSetup(FMLCommonSetupEvent)` 调用；注册入口不在 `event/`。
- 方向约定明确：客户端发起的操作（轮盘选择、命运抽取、法杖配置/选技、泰拉阔剑空挥）走 C2S；服务端驱动的表现（索引标记、拮抗提示、虚境入侵、解构光束、位移残影、设备坍缩眼/伪装、季节切换）走 S2C。
- 发送统一用 `LDLNetworking.NETWORK` 的 helper（如 `sendToServer` / `sendToPlayer` / `sendToTrackingChunk`），不新建独立通道。
- 客户端接收侧的表现分发落在 `client/`（如 `ZenithInvadePacket` → `client/ZenithInvadeClient`、`DisplacementPacket` → `client/render/DisplacementEcho`、`NullSignalPacket` → `client/render/NullField` 或实体标签、`DreamSeasonPacket` → `client/render/DestructionTransition`、`DeconstructionBeamPacket` 客户端粒子），数据包类本身不写渲染逻辑。
- 长距离/多点表现只同步端点或最终状态（解构光束两端点、季节维度状态、设备眼睛位置表），不逐粒子或逐方块发包。

## ANTI-PATTERNS
- 在 `event/EventHandler` 或其它类里另行初始化网络（注册入口只在 `CMNetworking.init()`）。
- 新增数据包后漏掉 `CMNetworking.init()` 的注册调用，或放错 C2S/S2C 分区。
- 在数据包类中直接操作客户端界面/渲染，或让服务端侧依赖客户端类。
- 改动 Caduceus / Saber 行为时只改包不改 `ClientProxy` 的物品属性谓词（反之亦然）；改动法杖选技时只改客户端预览而不走 `ArcaneWandPacket`。
- 为每束粒子或每个受影响方块单独发包，而不发送端点/状态汇总。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/networking` 及其子包。

## READ WHEN
- 新增或修改 Mana 数据包、收发方向或注册入口。
- 改动索引标记、拮抗提示、法杖选技、虚境入侵、设备干扰表现或季节状态同步。

## SOURCE OF TRUTH
- `networking/packets/` 各数据包类与 `CMNetworking.init()`。
- 初始化调用点：`common/CommonProxy.onCommonSetup()`。

## WORKFLOW
1. 新增数据包 → 写类，再在 `CMNetworking.init()` 按 C2S/S2C 注册。
2. 同步更新客户端接收侧（`client/`）或服务端处理侧。
3. 跑 `:modules:CTNH-Mana:build`，在游戏内验证收发。
