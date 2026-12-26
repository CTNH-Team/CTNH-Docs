# CTNH-MANA MIXIN DOMAIN

## OVERVIEW
对 Ars Nouveau、Blood Magic、Botania、AE2、Create、Embeddium、EMI、Forge 与 Minecraft 本体的兼容补丁（44 个 Java 文件，其中 1 个整体注释），配置写在 `src/main/resources/ctnhmana.mixins.json`。

## STRUCTURE
```text
mixin/
├── ae2/                       # 7: GridNodeAccessor, InterferenceNodeMixin, NetworkStorageMixin, TunnelCapacityMixin, TunnelPathingMixin, WirelessTerminalItemMixin, WirelessTerminalMenuHostMixin
├── ars/                       # 4: MixinEmiLecternRecipeHandler, PotionJarMixin, PotionTankMixin, StoredItemStackMixin(整体注释，未注册)
├── bloodmagic/                # 4: BloodAltarMixin, DemonWillHolderMixin, DungeonSynthesizerMixin, TileAltarAccessor
├── botania/                   # 5: BotaniaEntitiesMixin, BoxedFlowerMixin, ManaPoolBlockEntityMixin, MixinForgePacketHandler, MushroomSparkleMixin
├── create/                    # 7: ArmBlockEntityAccessor, ArmInteractionPointHandlerMixin, ArmRendererMixin, DeployerBlockEntityMixin, DeployerFakePlayerAccessor, SeerBeltMixin, SeerDepotMixin
├── embeddium/                 # RuinWaterSpriteCacheMixin
├── emi/                       # TagEmiIngredientMixin
├── forge/                     # 2: RuinWaterTextureMixin, ShroudDamageMixin
└── minecraft/                 # 13: CurseEyeMixin, EntityAccessor, FlowerDecayMixin, GlimmeringWaterMixin, ItemEntityAccessor, NullAttackMixin, NullBeeAccessor, NullDeviceData, NullShulkerMixin, PixieDuplicationMixin, RuinSpriteMixin, ShroudArmorMixin, SkyDestroyerExhaustionMixin
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Mixin 配置 | `src/main/resources/ctnhmana.mixins.json`（`package: com.magicbee.ctnhmana.mixin`、`compatibilityLevel: JAVA_17`、`refmap: mixins.ctnhmana.refmap.json`、`mixins` 35 条目、`client` 8 条目、`minVersion: 0.1`） |
| AE2 补丁 | `mixin/ae2/`（7）：`GridNodeAccessor` 暴露 `updateState`；`InterferenceNodeMixin` / `TunnelCapacityMixin` / `TunnelPathingMixin` 实现虚境干扰节点与亚空间隧道频道/寻路；`NetworkStorageMixin` 在 ME 网络 `insert` 时解包 `CompressionOrbItem`；`WirelessTerminalItemMixin` / `WirelessTerminalMenuHostMixin` 在入侵时拒绝无线终端 |
| Ars Nouveau 补丁 | `mixin/ars/`（3 生效 + `StoredItemStackMixin` 注释态）：讲台配方处理、药水罐/药水槽交互 |
| Blood Magic 补丁 | `mixin/bloodmagic/`（4）：`BloodAltarMixin`（经 `api/mixin/IBloodAltarLogic` 暴露契约）、`DemonWillHolderMixin`、`DungeonSynthesizerMixin`（调 `MinerEliteHandler.trySpawnMinerElite`）、`TileAltarAccessor` |
| Botania 补丁 | `mixin/botania/`（5）：`BotaniaEntitiesMixin`、`BoxedFlowerMixin`（花格箱）、`ManaPoolBlockEntityMixin`、`MixinForgePacketHandler`、`MushroomSparkleMixin`（client） |
| Create 补丁 | `mixin/create/`（7）：`ArmBlockEntityAccessor`、`ArmInteractionPointHandlerMixin`、`ArmRendererMixin`（client）、`DeployerBlockEntityMixin`、`DeployerFakePlayerAccessor`、`SeerBeltMixin`、`SeerDepotMixin` |
| Embeddium / Forge 补丁 | `mixin/embeddium/RuinWaterSpriteCacheMixin.java`（client 水体精灵缓存）、`mixin/forge/RuinWaterTextureMixin.java`（client 水体贴图）、`mixin/forge/ShroudDamageMixin.java`（虚境伤害与克雷松诅咒结算） |
| EMI 补丁 | `mixin/emi/TagEmiIngredientMixin.java` |
| Minecraft 补丁 | `mixin/minecraft/`（13）：`CurseEyeMixin` / `GlimmeringWaterMixin` / `RuinSpriteMixin`（client 渲染与贴图）、`FlowerDecayMixin`、`ItemEntityAccessor`、`NullAttackMixin`、`NullBeeAccessor`、`NullDeviceData`、`NullShulkerMixin`、`PixieDuplicationMixin`、`ShroudArmorMixin`、`SkyDestroyerExhaustionMixin`、`EntityAccessor` |

## CONVENTIONS
- mixin JSON 的条目与 `mixin/` 下的类保持同步：新增类必须按客户端/通用分区加入 `mixins` 或 `client` 列表，否则不会被加载。
- `mixin/ars/StoredItemStackMixin.java` 的类体已整体注释，因此不在 JSON 中；恢复它需连同 JSON 条目一起改。
- refmap 名 `mixins.ctnhmana.refmap.json` 与 mod id 一致，勿改名。
- 兼容补丁按目标 mod 分包（`mixin/<mod>/`）；仅客户端类加入 `client` 列表，服务端通用类加入 `mixins`。
- 魔法兼容面横跨 mixin、配方 builder、集成与客户端包四处，改动一个集成面时四处同查。
- Accessor / Invoker 接口（`TileAltarAccessor`, `GridNodeAccessor`, `ArmBlockEntityAccessor`, `DeployerFakePlayerAccessor`, `ItemEntityAccessor`, `EntityAccessor`, `NullBeeAccessor`, `NullDeviceData`）只暴露访问器，不放业务逻辑。
- 虚境干扰与设备行为分属 `ae2/*` 与 `forge/ShroudDamageMixin`：`ShroudDamageMixin` 调用 `CressonCurse.adjust` 与 `ShroudEntityEvents` 的判定，`NullAttackMixin` / `ShroudArmorMixin` / `NullShulkerMixin` 等只做点状修正。

## ANTI-PATTERNS
- 改动注入点前不核对上游目标成员（成员名/描述符随上游版本变化）。
- 新增 mixin 类但漏加 `ctnhmana.mixins.json` 条目，或删除类后留下多余条目。
- 把 `StoredItemStackMixin` 当作生效补丁引用（其源码处于注释状态）。
- 修改 refmap 名称或在 `mixin/` 下新建未在 JSON 注册的包。
- 在 mixin 中复制 `common/` 现有的业务判定（如光环、伤害阵营、法杖冷却），应回调对应处理器/管理器。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/mixin` 与 `src/main/resources/ctnhmana.mixins.json`。

## READ WHEN
- 给 Ars Nouveau、Blood Magic、Botania、AE2、Create、Embeddium、EMI、Forge 或 Minecraft 实体/渲染打补丁。
- 新增、删除或重命名 mixin 类。
- 改动访问器暴露的成员。

## SOURCE OF TRUTH
- `src/main/resources/ctnhmana.mixins.json` 与 `mixin/` 下的类定义。
- 上游目标成员以当前依赖版本与本地参考源码为准；只有任务明确指向 GTCEu 内部时才改动依赖或 vendored 代码。

## WORKFLOW
1. 定位目标 mod 的 mixin 包与 JSON 条目（区分 `mixins` / `client`）。
2. 对照当前加载的上游 mod 版本核对目标成员名与描述符。
3. 跑 `:modules:CTNH-Mana:build`，在游戏内验证注入是否生效（启动日志中的 mixin 应用记录）。
