# CTNH-MANA EVENT DOMAIN

## OVERVIEW
`event/` 是 CTNH-Mana 的事件层（21 个 Java 文件）：`EventHandler` 是 MOD 总线空标记类，`CMKeyBindings` 注册客户端按键，`MythicBossPool` 构造矿工精英怪 Boss 池；其余 18 个类为 Forge/默认总线事件处理器（伤害与拮抗、效果副作用、灵能光环、虚境伪装与虚境实体、Cresson 诅咒与群挖辅助、矿工精英怪）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| MOD 总线标记 | `event/EventHandler.java`（`@Mod.EventBusSubscriber(modid = ctnhmana, bus = MOD)`，类体为空，不含任何注册逻辑） |
| 组合 Forge 事件 | `event/ForgeEventHandler.java`（capability 挂载、物品 tooltip、生物死亡、客户端按键） |
| 按键绑定 | `event/CMKeyBindings.java`（CLIENT + MOD 总线；`OPEN_CADUCEUS` 默认 N、`FORTUNA` 默认 C、`CONFIGURE_ARCANE_WAND` 默认 N、`SELECT_ARCANE_SKILL` 默认 V，分类 `key.category.ctnhmana.general`；法杖两键绑定 `WAND_CONTEXT`；`EYE_SIGHT` 默认 V、`EYE_ORE` 默认 B、`EYE_AURA` 默认 N、`EYE_FLUID` 默认 M，均在 `RegisterKeyMappingsEvent` 注册） |
| 伤害钳制 | `event/DamageClampHandler.java` + `common/capability/DamageClampCapability` + `CMConfig.INSTANCE.damageClamp` |
| 破甲 | `event/ArmorBreakEventHandler.java`（施加破甲时削一层抗性提升） |
| 索引 / 业力 | `event/IndexEventHandler.java` |
| 奥法拮抗 / 物理拮抗 | `event/MagicalAntagonismEventHandler.java`, `event/PhysicalAntagonismEventHandler.java` |
| 苦难护盾 | `event/PainShieldEventHandler.java` |
| 现实解离 | `event/RealityDissociationEventHandler.java` |
| 灵魂汲取 | `event/SoulLeechEventHandler.java` |
| 污血泣泪 | `event/TaintedBloodWeepingEyeEventHandler.java` |
| 第三只眼 | `event/ThirdEyeEventHandler.java`（攻击者为佩戴 `ThirdEyeItem` 的玩家时伤害 ×1.5；佩戴 `ThirdEyeItem` 的玩家 tick 使 8 格内非 `GiantBee` 的 `NeutralMob` 以玩家为目标） |
| 百合子戒指 | `event/YurikoRingEventHandler.java` |
| 矿工精英怪 | `event/MinerEliteHandler.java` + `event/MythicBossPool.java` |
| 虚境伪装 | `event/NullDisguise.java`（`HOSTS`、`MASK`、`attack` / `convert` / `transform` / `limitDamage` / `tick` / `projectile` / `track` / `conversion`） |
| 虚境实体判定 | `event/ShroudEntityEvents.java`（`SHROUD_ENTITY` tag、`isShroud`、`isShroudAttack`、友伤拦截与 50% 减伤） |
| 灵能光环事件 | `event/PsionicAuraEvents.java`（区块加载/卸载、维度 tick、光环变化刷新多方块、实体加入/离开/死亡/受击） |
| 群挖 | `event/SkyDestroyerMining.java`（`SkyDestroyerItem` 的按玩家群挖队列，每 tick 64 块） |
| Cresson 诅咒 | `event/CressonCurse.java`（武器 NBT `ctnhmana:CressonCurse` / 弹射物 `ctnhmana:CursedShot`、`penalty` / `apply` / `clean` / `onLaunch` / `adjust`） |

## CONVENTIONS
- `event/EventHandler` 只是 MOD 总线的空标记类；注册编排在 `common/CommonProxy`，不要在 `EventHandler` 里加注册或 `gatherData` 逻辑。
- 各类分工：`DamageClampHandler` 在 `LivingHurtEvent` 上以 `HIGHEST` 记录护甲前伤害、`LOWEST` 把累计非护甲减伤按 sigmoid 收缩到上限，仅对 `Player` 生效，且跳过已取消事件；`ratio >= 1` 放行，`current <= 1` 且启用时直接锁定 `damageClamp.cap`。
- 拮抗类效果在服务端判定，经 `CMMobEffects.*` 取效果实例；魔法/物理伤害白名单以伤害类型 id 的 path 匹配，爆炸与弹射物走 `DamageTypeTags`。
- `CMKeyBindings` 是唯一在 `event/` 内注册客户端按键的地方；`ForgeEventHandler.keyEvent`（`OnlyIn(Dist.CLIENT)`）处理主手 `CaduceusItem` 的轮盘/发包；法杖两键由 `client/ArcaneWandInput` 消费，`CONFIGURE_ARCANE_WAND` 发空参 `ArcaneWandPacket`，`SELECT_ARCANE_SKILL` 松开时发带法杖标识与技能 ID 的包；`EYE_SIGHT` / `EYE_ORE` / `EYE_AURA` / `EYE_FLUID` 由 `client/EyeVision` 消费并经 `EyeSurveyPacket` 请求服务端视野。
- `ForgeEventHandler.onItemTooltip` 在工具提示中汇总 `FlowerElements` 元素、`CMTags` 符文阶级与元素标签以及 `ThirdEyeItem` 文本，并在 `ELEMENT_RITUAL_ALTAR` 提示中移除 GT 多方块尺寸行。
- `PainShieldEventHandler` 的意志消耗只检索 Curios 饰品栏中的 `IDemonWillGem`；等级下降需先 `removeEffect` 再按降低后的 amplifier 重新添加。
- `MinerEliteHandler.trySpawnMinerElite(ServerLevel, DungeonRoomPlacement)` 由 `mixin/bloodmagic/DungeonSynthesizerMixin` 在矿工房间放置成功后调用；精英怪用 NBT 标记 `ctnhmana_miner_elite` 判定死亡落箱（战利品表 `ctnhmana:chests/miner_elite`）。
- `MythicBossPool` 是代码内构造的 mythic 品质 Boss 池（主世界 6 / 下界 6 / 末地 2），供 `MinerEliteHandler` 按权重抽取。
- `NullDisguise` 用 `ctnhmana.null_mask` 标记伪装宿主、`ctnhmana.null_shot` 记录发射时诅咒、`ctnhmana:reveal` 处理显形窗口；已是 `CMDamageTypes.IS_SHROUD` 的伤害原样返回。
- `ShroudEntityEvents` 认 `shroud_entity` 实体 tag、`ManaBee.ruined()` 与 `NullDisguise.masked(...)` 为虚境实体；虚境实体间的目标切换取消，虚境攻击不伤友方，非虚境伤害只造成 50%。
- `PsionicAuraEvents` 只接收服务端事件；区块加载/卸载回调不读取方块、不请求相邻区块；实体加入/离开/死亡/受击与区块变化直接操作 `PsionicAuraManager`。
- `SkyDestroyerMining.start(...)` 只入队可挖掘方块，`tick(...)` 每 tick 最多破坏 64 块并校验玩家主手、工具等级与范围；`CressonCurse` 的诅咒按武器/弹射物保存并在每 20 tick 清理过期条目。
- 所有文案经 CTNH-Lib lang provider（`classify` 到 `data/lang/*` 的 `Lang` 数组），不硬编码中文。

## ANTI-PATTERNS
- 把注册、datagen 或生命周期逻辑放回 `event/EventHandler`（该类为空标记）。
- 在 `event/` 内直接注册网络包（应在 `common/CommonProxy.onCommonSetup()`）。
- 在客户端与服务端双侧同时执行效果判定（效果处理器统一在服务端判定，客户端分支只做表现）。
- 在 `MinerEliteHandler` 之外复制精英怪生成或落箱逻辑，而不复用 `TAG_MINER_ELITE` 标记。
- 绕过 `CMDamageTypes` 构造虚境伤害，或忽略 `IS_SHROUD` / `SHROUD_ENTITY` 判断。
- 在区块加载事件里读取方块或请求相邻区块，或在客户端侧写光环/季节状态。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/event`。

## READ WHEN
- 新增或修改生物效果的事件副作用。
- 改动伤害管线（减伤钳制、拮抗免疫、虚境伤害倍率）或虚境伪装/实体判定。
- 改动索引 / 业力 / 灵能光环相关的事件判定。
- 新增或改动矿工房间精英怪、Boss 池、群挖或 Cresson 诅咒。
- 调整客户端按键绑定（`CMKeyBindings`）。

## SOURCE OF TRUTH
- `event/` 各类的 `@Mod.EventBusSubscriber` 声明与订阅方法。
- 事件编排与注册：`common/CommonProxy.java`。
- 虚境伤害类型：`registry/CMDamageTypes.java`。

## WORKFLOW
1. 先判断事件属于 MOD 总线还是 FORGE 总线，选对应订阅方式。
2. 效果类改动同步检查 `api/effect/*` 与 `registry/CMMobEffects` 的注册项；虚境伤害同步检查 `registry/CMDamageTypes` 与 `mixin/{forge, minecraft}/` 的 `IS_SHROUD` 读取点。
3. 跑 `:modules:CTNH-Mana:build`；伤害、生成或光环改动在游戏内验证。
