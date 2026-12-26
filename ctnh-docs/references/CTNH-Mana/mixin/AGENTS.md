# CTNH-MANA MIXIN DOMAIN

## OVERVIEW
对 AE2、Ars Nouveau、Blood Magic、Botania、Create、Embeddium、EMI、Forge 与 Minecraft 本体的兼容补丁（49 个 Java 文件，其中 1 个整体注释），配置写在 `src/main/resources/ctnhmana.mixins.json`。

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
└── minecraft/                 # 18: CurseEyeMixin, EntityAccessor, FieldBlackstoneMixin, FlowerDecayMixin, GlimmeringWaterMixin, ItemEntityAccessor, ManaBeeHomeMixin, ManaHiveTypeMixin, ManaHoneyDispenserMixin, ManaHoneyMixin, NullAttackMixin, NullBeeAccessor, NullDeviceData, NullShulkerMixin, PixieDuplicationMixin, RuinSpriteMixin, ShroudArmorMixin, SkyDestroyerExhaustionMixin
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Mixin 配置 | `src/main/resources/ctnhmana.mixins.json`（`package: com.magicbee.ctnhmana.mixin`、`compatibilityLevel: JAVA_17`、`refmap: mixins.ctnhmana.refmap.json`、`mixins` 39 条目 + `client` 9 条目 = 48 条） |
| AE2 补丁 | `mixin/ae2/`（7：`GridNodeAccessor` 暴露 `GridNode.updateState`，`InterferenceNodeMixin` 改 `InWorldGridNode`，`NetworkStorageMixin` 改 `NetworkStorage`，`TunnelCapacityMixin` 改 `GridNode`，`TunnelPathingMixin` 改 `PathingService`，`WirelessTerminalItemMixin` 与 `WirelessTerminalMenuHostMixin`） |
| Ars Nouveau 补丁 | `mixin/ars/`（`MixinEmiLecternRecipeHandler`, `PotionJarMixin`, `PotionTankMixin` 生效；`StoredItemStackMixin` 整体注释，不在 JSON 中） |
| Blood Magic 补丁 | `mixin/bloodmagic/`（4：`BloodAltarMixin implements IBloodAltarLogic`、`DemonWillHolderMixin`、`DungeonSynthesizerMixin` 调 `MinerEliteHandler.trySpawnMinerElite`、`TileAltarAccessor` 暴露 `bloodAltar`） |
| Botania 补丁 | `mixin/botania/`（5：`BotaniaEntitiesMixin`, `BoxedFlowerMixin`, `ManaPoolBlockEntityMixin`, `MixinForgePacketHandler`, `MushroomSparkleMixin`） |
| Create 补丁 | `mixin/create/`（7：`ArmBlockEntityAccessor` 暴露 `interactionPointTag`、`DeployerFakePlayerAccessor` 暴露 `blockBreakingProgress`、`DeployerBlockEntityMixin`、`ArmInteractionPointHandlerMixin`、`ArmRendererMixin`、`SeerBeltMixin`（`BeltInventory`）、`SeerDepotMixin`（`DepotBehaviour`）） |
| Embeddium / Forge 补丁 | `mixin/embeddium/RuinWaterSpriteCacheMixin.java`（`EmbeddiumFluidSpriteCache`）、`mixin/forge/RuinWaterTextureMixin.java`（`ForgeHooksClient`）、`mixin/forge/ShroudDamageMixin.java`（`ForgeHooks`） |
| EMI 补丁 | `mixin/emi/TagEmiIngredientMixin.java`（`TagEmiIngredient`） |
| Minecraft 补丁 | `mixin/minecraft/`（18：覆盖 `GuiGraphics`、`Entity`、`ClientLevel`、`Level`、`BiomeColors`、`ItemEntity`、`Bee`、`BlockEntityType`、`DispenserBlock`、`BeehiveBlock`、`LivingEntity`、`Player`、`BlockEntity`、`Shulker`、`Allay`、`SpriteLoader`、`Block` 等目标） |

## CONVENTIONS
- mixin JSON 的条目与 `mixin/` 下的类保持同步：新增类必须加入 `mixins` / `client` 列表，否则不会被加载；删减类时同步删除 JSON 条目。
- `mixin/ars/StoredItemStackMixin.java` 的类体已整体注释，因此不在 JSON 中；恢复它需连同 JSON 条目一起改。
- refmap 名 `mixins.ctnhmana.refmap.json` 与 mod id 一致，勿改名。
- 兼容补丁按目标 mod 分包（`mixin/<mod>/`），不要堆进 `mixin/minecraft/`；`client` 列表包含需要客户端环境的 `FieldBlackstoneMixin`, `MushroomSparkleMixin`, `GlimmeringWaterMixin`, `RuinSpriteMixin`, `RuinWaterTextureMixin`, `RuinWaterSpriteCacheMixin`, `CurseEyeMixin`, `ArmInteractionPointHandlerMixin`, `ArmRendererMixin`。
- 魔法兼容面横跨 mixin、配方 builder、集成与客户端包四处，改动一个集成面时四处同查。
- Accessor 类（`GridNodeAccessor`, `TileAltarAccessor`, `ArmBlockEntityAccessor`, `DeployerFakePlayerAccessor`, `EntityAccessor`, `ItemEntityAccessor`, `NullBeeAccessor`, `NullDeviceData`）只暴露访问器，不放业务逻辑。
- 虚境相关补丁分工：`NullAttackMixin` / `NullShulkerMixin` / `NullBeeAccessor` / `NullDeviceData` 服务 `NullDisguise` 伪装，`ShroudArmorMixin` / `ShroudDamageMixin` 服务虚境阵营减伤，`SkyDestroyerExhaustionMixin` 服务天顶破坏者疲劳。

## ANTI-PATTERNS
- 改动注入点前不核对上游目标成员（成员名/描述符随上游版本变化）。
- 新增 mixin 类但漏加 `ctnhmana.mixins.json` 条目，或反之删除类后残留条目。
- 把 `StoredItemStackMixin` 当作生效补丁引用（其源码处于注释状态）。
- 修改 refmap 名称或在 `mixin/` 下新建未经 JSON 注册的包。
- 把客户端专用目标（如 `GuiGraphics` / `ClientLevel` / `BiomeColors` / `SpriteLoader` / 贴图与渲染缓存相关补丁）放进 `mixins` 公共列表，或把服务端目标放进 `client` 列表。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/mixin` 与 `src/main/resources/ctnhmana.mixins.json`。

## READ WHEN
- 给 Ars Nouveau、Blood Magic、Botania、AE2、Create、Embeddium、EMI、Forge 或 Minecraft 实体打补丁。
- 新增、删除或重命名 mixin 类。
- 改动访问器暴露的成员或 `client` 列表。

## SOURCE OF TRUTH
- `src/main/resources/ctnhmana.mixins.json` 与 `mixin/` 下的类定义。
- 上游目标成员以 vendored 上游参考副本为准；只有任务明确指向 GTCEu 内部时才改动 vendored 代码。

## WORKFLOW
1. 定位目标 mod 的 mixin 包与 JSON 条目（服务端/公共或 client）。
2. 对照当前加载的上游 mod 版本核对目标成员名与描述符。
3. 跑 `:modules:CTNH-Mana:build`，在游戏内验证注入是否生效（启动日志中的 mixin 应用记录）。
