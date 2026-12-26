# CTNH-MANA EVENT DOMAIN

## OVERVIEW
`event/` 是 CTNH-Mana 的事件层（21 个 Java 文件）：1 个 MOD 总线空标记类、1 个客户端按键绑定类、18 个事件处理器类（效果副作用、伤害管线、虚境伪装与光环事件、Boss 精英怪），以及 1 个 mythic Boss 池。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| MOD 总线标记 | `event/EventHandler.java`（`@Mod.EventBusSubscriber(modid = ctnhmana, bus = MOD)`，类体为空，不含任何注册逻辑） |
| 组合 Forge 事件 | `event/ForgeEventHandler.java`（`attachDamageClamp` 挂载能力、`onItemTooltip` 物品 tooltip、`LivingDeathEvent` 地狱锻炉意志与生命源质方块转换、`keyEvent` 客户端按键） |
| 按键绑定 | `event/CMKeyBindings.java`（CLIENT + MOD 总线；`OPEN_CADUCEUS` 默认 N、`FORTUNA` 默认 C、`CONFIGURE_ARCANE_WAND` 默认 N、`SELECT_ARCANE_SKILL` 默认 V，分类 `key.category.ctnhmana.general`；法杖两键使用 `WAND_CONTEXT`，仅主手持 `ArcaneWandItem` 且无界面时生效） |
| 伤害钳制 | `event/DamageClampHandler.java` + `common/capability/DamageClampCapability` |
| 破甲 | `event/ArmorBreakEventHandler.java`（施加破甲时削一层抗性提升） |
| 索引 / 业力 | `event/IndexEventHandler.java` |
| 奥法拮抗 / 物理拮抗 | `event/MagicalAntagonismEventHandler.java`, `event/PhysicalAntagonismEventHandler.java` |
| 苦难护盾 | `event/PainShieldEventHandler.java` |
| 现实解离 | `event/RealityDissociationEventHandler.java`（大蜜蜂/皇家蜜蜂攻击追加 3 秒现实解离；非自然回血每级 -10%） |
| 灵魂汲取 | `event/SoulLeechEventHandler.java` |
| 污血泣泪 | `event/TaintedBloodWeepingEyeEventHandler.java` |
| 第三只眼 | `event/ThirdEyeEventHandler.java` |
| 百合子戒指 | `event/YurikoRingEventHandler.java` |
| 矿工精英怪 | `event/MinerEliteHandler.java` + `event/MythicBossPool.java` |
| 苦痛诅咒 | `event/CressonCurse.java`（武器 NBT `ctnhmana:CressonCurse` 记录 `Until`/`Percent`，投射物以 `ctnhmana:CursedShot` 快照伤害倍率；`adjust` 修改伤害，`clean` 清理过期标签） |
| 虚境伪装 | `event/NullDisguise.java`（标签 `ctnhmana.null_mask` 标记宿主；`HOSTS` 为僵尸/骷髅/烈焰人/潜影贝/幻翼/蜜蜂；40 血触发 `ctnhmana:reveal` 露形计时；投射物标记 `ctnhmana.null_shot`；`NullSignalPacket` 同步眼位；`LivingConversionEvent.Pre` 取消被伪装者转化） |
| 虚境实体规则 | `event/ShroudEntityEvents.java`（`SHROUD_ENTITY` 标签 `ctnhmana:shroud_entity` 或 `ManaBee.ruined()` 判定虚境；同阵营 `LivingChangeTargetEvent` 取消；`LivingAttackEvent` 取消虚境互伤与火/溺水/窒息伤害；非虚境伤害对虚境实体减半） |
| 灵能光环事件 | `event/PsionicAuraEvents.java`（区块加载/卸载、维度 tick、实体 tick/死亡/进出维度、实体加入与 `LivingHurtEvent` 转发到 `PsionicAuraManager`；`onAuraChanged` 刷新所在区块 `BaseManaMultiBlockMachine.refreshAuraSpeed()`） |
| 天顶扫荡 | `event/SkyDestroyerMining.java`（`start(ServerPlayer, ItemStack, BlockPos, int)` 记录 `SkyDestroyerItem` 扫荡任务；`tick` 每 tick 最多破坏 64 格，中心方块未破坏/换手/耗尽/离开时停止） |

## CONVENTIONS
- `event/EventHandler` 只是 MOD 总线的空标记类；注册编排在 `common/CommonProxy`，不要在 `EventHandler` 里加注册或 `gatherData` 逻辑。
- 各类分工：`DamageClampHandler` 在 `LivingHurtEvent` 上以 `HIGHEST` 记录护甲前伤害、`LOWEST` 把累计非护甲减伤按 sigmoid 收缩到 `CMConfig.INSTANCE.damageClamp` 上限，仅对玩家生效，且跳过已取消事件；`current <= 1.0F` 且钳制启用时锁定到 `cap`。
- 拮抗类效果在服务端判定，经 `CMMobEffects.*` 取效果实例；`MagicalAntagonismEventHandler` 匹配 `DamageTypeTags.WITCH_RESISTANT_TO` 与伤害 type path 白名单，`PhysicalAntagonismEventHandler` 匹配 `IS_EXPLOSION`/`IS_PROJECTILE` 与 path 白名单。
- `CMKeyBindings` 是唯一在 `event/` 内注册客户端按键的地方；`ForgeEventHandler.keyEvent` 仅在主手为 `CaduceusItem` 时开轮盘或发 `IndexFortunaPacket`，奥术法杖的滚动预览与松键提交走 `client/ArcaneWandInput`。
- `PainShieldEventHandler` 的意志消耗只检索 Curios 饰品栏中的 `IDemonWillGem`；每级减伤 75% + 5%（上限 95%），触发消耗 25 点意志并进入 6 秒冷却；等级下降需先 `removeEffect` 再按降低后的 amplifier 重新添加。
- `MinerEliteHandler.trySpawnMinerElite(ServerLevel, DungeonRoomPlacement)` 由 `mixin/bloodmagic/DungeonSynthesizerMixin` 在矿工房间放置成功后调用；精英怪用 NBT 标记 `ctnhmana_miner_elite` 判定死亡落箱（战利品表 `ctnhmana:chests/miner_elite`）。
- `MythicBossPool` 是代码内构造的 mythic 品质 Boss 池（主世界 6 / 下界 6 / 末地 2），供 `MinerEliteHandler` 按权重抽取。
- 虚境阵营判定以 `ShroudEntityEvents.SHROUD_ENTITY` 与 `NullDisguise.MASK` 为准；伪装伤害转换走 `CMDamageTypes.shroud(Level, Entity, Entity)`，`is_shroud` 为虚境伤害标签。
- 光环服务端状态只归 `PsionicAuraManager`；`PsionicAuraEvents` 只做事件转发与缓存失效，不主动加载区块、不在实体/方块上持久化光环。
- 所有文案经 CTNH-Lib lang provider（`classify` 到 `data/lang/*` 的 `Lang` 数组），不硬编码中文。

## ANTI-PATTERNS
- 把注册、datagen 或生命周期逻辑塞回 `event/EventHandler`（该类为空标记）。
- 在 `event/` 内直接注册网络包（应在 `common/CommonProxy.onCommonSetup()`）。
- 在客户端与服务端双侧同时执行效果判定（效果处理器统一在服务端判定，客户端分支只做表现）。
- 在 `MinerEliteHandler` 之外复制精英怪生成或落箱逻辑，而不复用 `TAG_MINER_ELITE` 标记。
- 绕开 `PsionicAuraEvents` / `PsionicAuraManager` 在别处复制光环 tick 或玩家进出维度处理。
- 在 `event/` 内对 `NullDisguise` / `ShroudEntityEvents` 的阵营判定另写一套标签或实体白名单。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/event`。

## READ WHEN
- 新增或修改生物效果的事件副作用。
- 改动伤害管线（减伤钳制、拮抗免疫、伤害倍率）。
- 改动索引 / 业力 / 虚境相关的事件判定与伪装、虚境实体规则。
- 新增或改动矿工房间精英怪与 Boss 池。
- 增删按键绑定或调整按键默认值。

## SOURCE OF TRUTH
- `event/` 各类的 `@Mod.EventBusSubscriber` 声明与订阅方法。
- 事件编排与注册：`common/CommonProxy.java`。
- 虚境伤害类型与标签：`registry/CMDamageTypes.java`。

## WORKFLOW
1. 先判断事件属于 MOD 总线还是 FORGE 总线，选对应订阅方式。
2. 效果类改动同步检查 `api/effect/*` 与 `registry/CMMobEffects` 的注册项。
3. 跑 `:modules:CTNH-Mana:build`；伤害或生成改动在游戏内验证。
