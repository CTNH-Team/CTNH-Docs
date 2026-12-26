# CTNH-MANA NETWORKING DOMAIN

## OVERVIEW
Mana 的网络层（13 个 Java 文件）：`CMNetworking` 注册 12 个数据包，覆盖 Caduceus 轮盘与命运、索引标记、奥术法杖、泰拉阔剑、拮抗提示、虚境伪装/入侵、毁灭季与采矿/解构特效。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 网络注册 | `networking/packets/CMNetworking.java`（`init()` 基于 `LDLNetworking.NETWORK`：C2S 注册 `CaduceusPacket`, `IndexFortunaPacket`, `ArcaneWandPacket`, `TerraSwingPacket`；S2C 注册 `IndexTargetParticlePacket`, `IndexTargetBlockPacket`, `AntagonismPacket`, `ZenithInvadePacket`, `DeconstructionBeamPacket`, `DisplacementPacket`, `NullSignalPacket`, `DreamSeasonPacket`） |
| Caduceus 包 | `networking/packets/CaduceusPacket.java`（轮盘选择 tool type；服务端校验 `CaduceusItem.CYCLE_TYPES` 并写主手物品） |
| 命运包 | `networking/packets/IndexFortunaPacket.java`（主手 `CaduceusItem` 时调 `CaduceusItem.switchFortuna`） |
| 奥术法杖包 | `networking/packets/ArcaneWandPacket.java`（无参数请求打开配置面板；带法杖 UUID + 技能 ID 提交技能选择，服务端校验主手 `ArcaneWandItem`） |
| 泰拉剑包 | `networking/packets/TerraSwingPacket.java`（客户端空挥上报，服务端检查主手 `CMItems.TERRA_BROADSWORD` 并 `TerraWave.fire`） |
| 索引标记包 | `networking/packets/IndexTargetParticlePacket.java`（实体 id 粒子）、`IndexTargetBlockPacket.java`（方块坐标数组） |
| 拮抗 / 苦痛包 | `networking/packets/AntagonismPacket.java`（实体 id + `MobEffect` + 持续时间） |
| 虚境入侵包 | `networking/packets/ZenithInvadePacket.java`（`start(ZenithInvadeEvent)` / `stop(UUID)` 构造；客户端交给 `client/ZenithInvadeClient`） |
| 虚境信号包 | `networking/packets/NullSignalPacket.java`（伪装实体 id 或眼位 `Map<BlockPos, Long>` 同步） |
| 特效 / 环境包 | `networking/packets/DeconstructionBeamPacket.java`（起止 `Vec3`）、`DisplacementPacket.java`（起点与朝向）、`DreamSeasonPacket.java`（维度 + active + animate，客户端调 `DestructionTransition.sync`） |

## CONVENTIONS
- `CMNetworking.init()` 由 `common/CommonProxy.onCommonSetup(FMLCommonSetupEvent)` 调用；注册入口不在 `event/`。
- 方向约定明确：客户端发起的操作（轮盘选择、命运抽取、法杖配置/选技、泰拉剑空挥）走 C2S；服务端驱动的表现（索引标记、拮抗提示、虚境入侵/信号、毁灭季、解构光束、偏移挖掘）走 S2C。
- 发送统一用 `LDLNetworking.NETWORK` 的 helper（`sendToServer` / `sendToTrackingChunk` / `sendToPlayer`），不新建独立通道。
- 客户端接收侧的表现分发落在 `client/`（如 `DreamSeasonPacket` → `DestructionTransition.sync`、`ZenithInvadePacket` → `client/ZenithInvadeClient`）或客户端 mixin，数据包类本身不写渲染逻辑。
- 服务端接收包必须校验玩家状态与主手物品（`CaduceusItem`, `ArcaneWandItem`, `CMItems.TERRA_BROADSWORD`），不能只信任客户端载荷。

## ANTI-PATTERNS
- 在 `event/EventHandler` 或其它类里另行初始化网络（注册入口只在 `CMNetworking.init()`）。
- 新增数据包后漏掉 `CMNetworking.init()` 的注册调用，或把 C2S/S2C 方向注册反。
- 在数据包类中直接操作客户端界面/渲染，或让服务端侧依赖客户端类。
- 改动 Caduceus / Saber / ArcaneWand 行为时只改包不改 `ClientProxy` / `ArcaneWandInput` / 物品逻辑（反之亦然）。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/networking` 及其子包。

## READ WHEN
- 新增或修改 Mana 数据包、收发方向或注册入口。
- 改动轮盘/法杖/泰拉剑同步，或索引标记、拮抗提示、虚境伪装/入侵、毁灭季的同步表现。

## SOURCE OF TRUTH
- `networking/packets/` 各数据包类与 `CMNetworking.init()`。
- 初始化调用点：`common/CommonProxy.onCommonSetup()`。

## WORKFLOW
1. 新增数据包 → 写类，再在 `CMNetworking.init()` 按 C2S/S2C 注册。
2. 同步更新客户端接收侧（`client/`）或服务端处理侧，并在接收端校验玩家与主手。
3. 跑 `:modules:CTNH-Mana:build`，在游戏内验证收发。
