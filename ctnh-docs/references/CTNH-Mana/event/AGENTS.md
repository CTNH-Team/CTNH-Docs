# CTNH-MANA EVENT DOMAIN

## OVERVIEW
`event/` 是 CTNH-Mana 的事件层（21 个 Java 文件）：1 个 MOD 总线空标记类、1 个 MOD 总线按键绑定类、1 个 mythic Boss 池，以及 18 个 Forge 总线事件处理器（效果副作用、伤害管线、光环、虚境实体、法杖诅咒、群挖与矿工精英怪）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| MOD 总线标记 | `event/EventHandler.java`（`@Mod.EventBusSubscriber(modid = ctnhmana, bus = MOD)`，类体为空，不含任何注册逻辑） |
| 组合 Forge 事件 | `event/ForgeEventHandler.java`（capability 挂载、物品 tooltip、生物死亡、客户端 Caduceus 按键） |
| 按键绑定 | `event/CMKeyBindings.java`（CLIENT + MOD 总线；`OPEN_CADUCEUS` 默认 N、`FORTUNA` 默认 C、`CONFIGURE_ARCANE_WAND` 默认 N、`SELECT_ARCANE_SKILL` 默认 V，分类 `key.category.ctnhmana.general`；后两者使用仅主手持 `ArcaneWandItem` 时激活的 `WAND_CONTEXT`） |
| 伤害钳制 | `event/DamageClampHandler.java` + `common/capability/DamageClampCapability` + `CMConfig.damageClamp` |
| 破甲 | `event/ArmorBreakEventHandler.java`（施加破甲时削一层抗性提升） |
| 索引 / 业力 | `event/IndexEventHandler.java` |
| 奥法拮抗 / 物理拮抗 | `event/MagicalAntagonismEventHandler.java`, `event/PhysicalAntagonismEventHandler.java` |
| 苦难护盾 | `event/PainShieldEventHandler.java` |
| 现实解离 | `event/RealityDissociationEventHandler.java`（叠层与回血削减） |
| 灵魂汲取 | `event/SoulLeechEventHandler.java` |
| 污血泣泪 | `event/TaintedBloodWeepingEyeEventHandler.java` |
| 第三只眼 | `event/ThirdEyeEventHandler.java` |
| 百合子戒指 | `event/YurikoRingEventHandler.java` |
| 灵能光环事件 | `event/PsionicAuraEvents.java`（区块加载/卸载同步休眠数据、世界刻衰减与刷新、生物 tick/死亡/离开、碎片投掷物追踪、受击时执行光环类型回调、`ChunkChanged` 刷新多方块速度） |
| 虚境伤害与伪装 | `event/ShroudEntityEvents.java`（`SHROUD_ENTITY` 标签、虚境生物互不仇恨且友伤取消、火焰/溺水/窒息取消、非虚境伤害减半）、`event/NullDisguise.java`（`NullBody` 伪装为 6 种宿主、面具标签 `ctnhmana.null_mask`、伤害转换与网络同步） |
| 克雷松诅咒 | `event/CressonCurse.java`（玩家命中克雷松使其实际损血后，主手武器附带 `ctnhmana:CressonCurse`，按损血量提高减伤百分比，持续 300 tick；投射物发射时写入 `ctnhmana:CursedShot`，命中伤害按发射时诅咒结算） |
| 天域毁灭者群挖 | `event/SkyDestroyerMining.java`（`start(ServerPlayer, ItemStack, BlockPos, int)`，每 tick 最多 64 格的螺旋群挖任务；左击空挥经 `TerraSwingPacket` 处理泰拉阔剑剑气） |
| 矿工精英怪 | `event/MinerEliteHandler.java` + `event/MythicBossPool.java` |

## CONVENTIONS
- `event/EventHandler` 只是 MOD 总线的空标记类；注册编排在 `common/CommonProxy`，不要在 `EventHandler` 里加注册或 `gatherData` 逻辑。
- 各类分工：`DamageClampHandler` 在 `LivingHurtEvent` 上以 `HIGHEST` 记录护甲前伤害、`LOWEST` 把累计非护甲减伤按 sigmoid 收缩到 `CMConfig.INSTANCE.damageClamp` 的 `cap` 上限（`enabled` 控制开关，`applyCap` 计算上限），仅对玩家生效，且跳过已取消事件；极低伤害分支在启用时锁定到 `cap`。
- 拮抗类效果在服务端判定，经 `CMMobEffects.*` 取效果实例；魔法/物理伤害白名单以伤害类型 id 的 path 匹配，爆炸与弹射物走 `DamageTypeTags`。
- `CMKeyBindings` 是唯一在 `event/` 内注册客户端按键的地方：Caduceus 行为在 `ForgeEventHandler.keyEvent`（`OnlyIn(Dist.CLIENT)`，主手 `CaduceusItem` 时开轮盘或发 `IndexFortunaPacket`）；奥术精灵法杖输入行为在 `client/ArcaneWandInput`（读取 `CONFIGURE_ARCANE_WAND` / `SELECT_ARCANE_SKILL` 并发送 `ArcaneWandPacket`）。
- `PainShieldEventHandler` 的意志消耗只检索 Curios 饰品栏中的 `IDemonWillGem`；等级下降需先 `removeEffect` 再按降低后的 amplifier 重新添加。
- `MinerEliteHandler.trySpawnMinerElite(ServerLevel, DungeonRoomPlacement)` 由 `mixin/bloodmagic/DungeonSynthesizerMixin` 在矿工房间放置成功后调用；精英怪用 NBT 标记 `ctnhmana_miner_elite` 判定死亡落箱（战利品表 `ctnhmana:chests/miner_elite`）。
- `MythicBossPool` 是代码内构造的 mythic 品质 Boss 池（主世界 6 / 下界 6 / 末地 2），供 `MinerEliteHandler` 按权重抽取。
- `PsionicAuraEvents` 只在服务端工作；按服务端方向读取 `PsionicAuraManager.get(level)`，区块 tick 起始执行 `tickDecay()`、刻末执行 `flushChanges()`，不额外加载区块。`ShroudEntityEvents` 通过实体类型标签 `ctnhmana:shroud_entity` 与 `NullDisguise.masked` 统一判断虚境阵营，先于受击/击退/反击逻辑拦截友伤。
- `CressonCurse` / `NullDisguise` / `SkyDestroyerMining` / `ShroudEntityEvents` / `PsionicAuraEvents` 用无 `bus` 或默认 FORGE 总线的 `@Mod.EventBusSubscriber`；只有 `EventHandler` 与 `CMKeyBindings` 显式走 MOD 总线。
- 所有文案经 CTNH-Lib lang provider（`classify` 到 `data/lang/*` 的 `Lang` 数组），不硬编码中文。

## ANTI-PATTERNS
- 把注册、datagen 或生命周期逻辑放回 `event/EventHandler`（该类为空标记）。
- 在 `event/` 内直接注册网络包（应在 `common/CommonProxy.onCommonSetup()`）。
- 在客户端与服务端双侧同时执行效果判定（效果处理器统一在服务端判定，客户端分支只做表现）。
- 在 `MinerEliteHandler` 之外复制精英怪生成或落箱逻辑，而不复用 `TAG_MINER_ELITE` 标记。
- 在 `ShroudEntityEvents` 之外另写虚境阵营判定，或让虚境生物互相建立仇恨/友伤。
- 在 `ArcaneWandInput` 之外另处理法杖滚轮选技与按键提交，或在 `CressonCurse` 之外另存武器诅咒 NBT。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/event`。

## READ WHEN
- 新增或修改生物效果的事件副作用。
- 改动伤害管线（减伤钳制、拮抗免疫、伤害倍率）、虚境伤害阵营或武器诅咒。
- 改动索引 / 业力 / 光环 / 虚境相关的事件判定。
- 新增或改动矿工房间精英怪与 Boss 池、天域毁灭者群挖或按键绑定。

## SOURCE OF TRUTH
- `event/` 各类的 `@Mod.EventBusSubscriber` 声明与订阅方法。
- 事件编排与注册：`common/CommonProxy.java`；按键定义：`event/CMKeyBindings.java`。

## WORKFLOW
1. 先判断事件属于 MOD 总线还是 FORGE 总线，选对应订阅方式。
2. 效果类改动同步检查 `api/effect/*` 与 `registry/CMMobEffects` 的注册项。
3. 光环事件改动同步检查 `common/aura/PsionicAuraManager` 与 `common/aura/AuraType`；虚境事件改动同步检查 `ShroudEntityEvents` 与 `registry/CMDamageTypes`。
4. 跑 `:modules:CTNH-Mana:build`；伤害、光环或生成改动在游戏内验证。
