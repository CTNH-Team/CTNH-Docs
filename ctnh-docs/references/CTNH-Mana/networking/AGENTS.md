# CTNH-MANA NETWORKING DOMAIN

## OVERVIEW
Mana 的网络层（14 个 Java 文件）：`CMNetworking` 在 `LDLNetworking.NETWORK` 上注册 13 个顶层数据包（C2S 5 / S2C 8）与嵌套的 `EyeSurveyPacket.Permission` 回包，并注册 `EyeSurveyFactory` UI 工厂，覆盖 Caduceus 轮盘与命运、索引粒子与方块标记、拮抗提示、奥术精灵法杖与剑气、解构光束、偏移残影、季节演出、虚境入侵与空值信号、预知第三只眼视野权限与探矿/透视界面。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 网络注册 | `networking/packets/CMNetworking.java`（`init()` 基于 `LDLNetworking.NETWORK`：C2S 注册 `CaduceusPacket`, `IndexFortunaPacket`, `ArcaneWandPacket`, `TerraSwingPacket`, `EyeSurveyPacket`；S2C 注册 `IndexTargetParticlePacket`, `IndexTargetBlockPacket`, `AntagonismPacket`, `ZenithInvadePacket`, `DeconstructionBeamPacket`, `DisplacementPacket`, `NullSignalPacket`, `DreamSeasonPacket`, `EyeSurveyPacket.Permission`；并以 `UIFactory.register(EyeSurveyFactory.INSTANCE)` 注册视野界面工厂） |
| Caduceus 包 | `networking/packets/CaduceusPacket.java`（C2S；切换主手 `CaduceusItem` 工具类型） |
| 索引 / 命运 | `networking/packets/IndexFortunaPacket.java`（C2S；`CaduceusItem.switchFortuna`）；`networking/packets/IndexTargetBlockPacket.java`（S2C；在方块位置生成 `CMParticleTypes.INDEX_TARGET` 粒子）；`networking/packets/IndexTargetParticlePacket.java`（S2C；在实体位置生成 `INDEX_TARGET` 粒子） |
| 拮抗提示 | `networking/packets/AntagonismPacket.java`（S2C；实体 id + 效果 + 时长，客户端 `AntagonismRender.updateExpiry` 渲染头顶图标） |
| 奥术法杖 / 剑气 | `networking/packets/ArcaneWandPacket.java`（C2S；无参请求打开配置，带 UUID + 技能 ID 提交切换，服务端 `ArcaneWandItem.openConfiguration` / `select`）；`networking/packets/TerraSwingPacket.java`（C2S；`PlayerInteractEvent.LeftClickEmpty` 时主手 `CMItems.TERRA_BROADSWORD` 发空包，服务端校验主手、存活与攻击蓄力 >= 1 后 `TerraWave.fire` 并重置攻击计时） |
| 解构 / 位移 | `networking/packets/DeconstructionBeamPacket.java`（S2C；只同步解构光束两个端点，客户端按两端点绘制光束）；`networking/packets/DisplacementPacket.java`（S2C；同步偏移原点与朝向，客户端 `DisplacementEcho.add`） |
| 季节演出 | `networking/packets/DreamSeasonPacket.java`（S2C；维度 + 启用 + 是否演出，客户端 `DestructionTransition.sync`） |
| 虚境入侵 / 空值 | `networking/packets/ZenithInvadePacket.java`（S2C；`ACTION_START` / `ACTION_STOP` 携带 UUID、源坐标、总时长、剩余刻与开场标记，客户端交 `ZenithInvadeClient`）；`networking/packets/NullSignalPacket.java`（S2C；`entityId == -1` 更新 `NullField.update(eyes)`，否则给实体加 `NullDisguise.MASK`） |
| 预知第三只眼视野 | `networking/packets/EyeSurveyPacket.java`（C2S；空模式请求权限回包，带 `EyeSurveyFactory.Mode` 请求打开矿石/光环/流体探矿 UI；服务端以 `PrescientEyeItem.canSurvey` 复核佩戴与共鸣 III，地图模式要求主手未持探矿仪；嵌套 `EyeSurveyPacket.Permission` 为 S2C，客户端交 `EyeVision.authorize(boolean)`） |

## CONVENTIONS
- `CMNetworking.init()` 由 `common/CommonProxy.onCommonSetup(FMLCommonSetupEvent)` 调用；注册入口只在 `networking/`，不在 `event/`。
- 方向约定明确：客户端发起的操作（轮盘切换、命运抽取、法杖配置/选技能、剑气挥空、视野请求）走 C2S；服务端驱动的表现（索引标记/粒子、拮抗图标、解构/位移、季节、空值信号、虚境入侵、视野权限回包）走 S2C。
- 发送统一用 `LDLNetworking.NETWORK` 的 helper（如 `sendToServer` / `sendToPlayer`），不新建独立通道。
- 客户端接收侧的表现分发落在 `client/`（`ZenithInvadePacket`→`ZenithInvadeClient`、`DreamSeasonPacket`→`DestructionTransition`、`DisplacementPacket`→`DisplacementEcho`、`NullSignalPacket`→`NullField`、`AntagonismPacket`→`AntagonismRender`、`EyeSurveyPacket.Permission`→`EyeVision.authorize`）；数据包类本身不写渲染实现。
- `ArcaneWandPacket` 的空参语义固定为“请求打开配置面板”，带 `wand`/`skill` 时只做技能切换；服务端在 `execute` 中重新校验主手法杖与玩家状态。
- `TerraSwingPacket` 是 `TerraBroadswordItem` 挥空时的 C2S 入口，不携带方向/目标，服务端按玩家当前朝向、攻击蓄力与主手物品判定。
- `EyeSurveyPacket` 不传客户端坐标：空模式只请求权限，带 `Mode` 时由 `EyeSurveyFactory` 打开服务端 UI；服务端在 `execute` 中重新校验 `PrescientEyeItem.canSurvey`，`Permission` 只回传给请求玩家并驱动 `EyeVision.authorize`。
- 改动 Caduceus / Saber 行为时，同时检查网络包与 `ClientProxy`/`ArcaneWandInput` 的物品属性谓词或输入消费。

## ANTI-PATTERNS
- 在 `event/EventHandler` 或其它类里另行初始化网络（注册入口只在 `CMNetworking.init()`）。
- 新增数据包后漏掉 `CMNetworking.init()` 中对应方向（C2S/S2C）的注册调用。
- 在数据包类中直接操作客户端界面/渲染，或让服务端侧依赖客户端类。
- 改动 Caduceus / Saber 行为时只改包不改物品属性谓词/输入，或只改客户端入口不改包。
- 在包载荷里放客户端可伪造的结算结论（技能冷却、伤害、范围等由服务端重算）。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/networking` 及其子包。

## READ WHEN
- 新增或修改 Mana 数据包、收发方向或注册入口。
- 改动索引标记、拮抗提示、虚境入侵/空值信号、季节演出、位移残影、解构光束同步或预知第三只眼视野包。
- 改动奥术精灵法杖/法器剑气、Caduceus 轮盘或索引命运的客户端—服务端交互。

## SOURCE OF TRUTH
- `networking/packets/` 各数据包类与 `CMNetworking.init()`。
- 初始化调用点：`common/CommonProxy.onCommonSetup()`；视野界面工厂：`common/gui/EyeSurveyFactory`。
- 客户端接收侧：`client/ZenithInvadeClient`、`client/render/{DestructionTransition, DisplacementEcho, NullField, AntagonismRender}`。

## WORKFLOW
1. 新增数据包 → 写类，再在 `CMNetworking.init()` 按 C2S/S2C 注册。
2. 同步更新客户端接收侧（`client/`）或服务端处理侧；涉及生成/伤害的结论在服务端复核。
3. 跑 `:modules:CTNH-Mana:build`，在游戏内验证收发与表现。
