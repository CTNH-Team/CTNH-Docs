# CTNH-MANA MIXIN DOMAIN

## OVERVIEW
对 Ars Nouveau、Blood Magic、Botania、AE2、Create、Embeddium、EMI、Forge、GTCEu 与 Minecraft 本体的兼容补丁（51 个 Java 文件；`mixin/ars/StoredItemStackMixin` 整体注释、未登记），配置写在 `src/main/resources/ctnhmana.mixins.json`（`mixins` 41 条 + `client` 9 条）。

## STRUCTURE
```text
mixin/
├── ae2/                       # 7: GridNodeAccessor, InterferenceNodeMixin, NetworkStorageMixin, TunnelCapacityMixin, TunnelPathingMixin, WirelessTerminalItemMixin, WirelessTerminalMenuHostMixin
├── ars/                       # 4: MixinEmiLecternRecipeHandler, PotionJarMixin, PotionTankMixin, StoredItemStackMixin(整体注释，未登记)
├── bloodmagic/                # 4: BloodAltarMixin, DemonWillHolderMixin, DungeonSynthesizerMixin, TileAltarAccessor
├── botania/                   # 5: BotaniaEntitiesMixin, BoxedFlowerMixin, ManaPoolBlockEntityMixin, MixinForgePacketHandler, MushroomSparkleMixin
├── create/                    # 7: ArmBlockEntityAccessor, ArmInteractionPointHandlerMixin, ArmRendererMixin, DeployerBlockEntityMixin, DeployerFakePlayerAccessor, SeerBeltMixin, SeerDepotMixin
├── embeddium/                 # 1: RuinWaterSpriteCacheMixin
├── emi/                       # 1: TagEmiIngredientMixin
├── forge/                     # 2: RuinWaterTextureMixin, ShroudDamageMixin
├── gtceu/                     # 2: BedrockFluidVeinMixin, FluidDrillLogicMixin
└── minecraft/                 # 18: CurseEyeMixin, EntityAccessor, FieldBlackstoneMixin, FlowerDecayMixin, GlimmeringWaterMixin, ItemEntityAccessor, ManaBeeHomeMixin, ManaHiveTypeMixin, ManaHoneyDispenserMixin, ManaHoneyMixin, NullAttackMixin, NullBeeAccessor, NullDeviceData, NullShulkerMixin, PixieDuplicationMixin, RuinSpriteMixin, ShroudArmorMixin, SkyDestroyerExhaustionMixin
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Mixin 配置 | `src/main/resources/ctnhmana.mixins.json`（`package: com.magicbee.ctnhmana.mixin`、`compatibilityLevel: JAVA_17`、`refmap: mixins.ctnhmana.refmap.json`、`mixins` 41 条、`client` 9 条、`minVersion: 0.1`） |
| 客户端条目 | `minecraft.FieldBlackstoneMixin`, `botania.MushroomSparkleMixin`, `minecraft.GlimmeringWaterMixin`, `minecraft.RuinSpriteMixin`, `forge.RuinWaterTextureMixin`, `embeddium.RuinWaterSpriteCacheMixin`, `minecraft.CurseEyeMixin`, `create.ArmInteractionPointHandlerMixin`, `create.ArmRendererMixin` |
| AE2 补丁 | `mixin/ae2/`（7）：网格节点/干扰节点/网络存储/量子隧道容量与路径，以及入侵期间的无线终端与菜单主机封锁（`WirelessTerminalItemMixin`, `WirelessTerminalMenuHostMixin`） |
| Ars Nouveau 补丁 | `mixin/ars/`（4）：容器/药水瓶与 EMI 讲台处理器；`StoredItemStackMixin` 全文件注释、未登记 |
| Blood Magic 补丁 | `mixin/bloodmagic/`（4，含 `TileAltarAccessor`）：`BloodAltarMixin` 实现 `api/mixin/IBloodAltarLogic`；`DungeonSynthesizerMixin` 调 `MinerEliteHandler.trySpawnMinerElite`；`DemonWillHolderMixin` 与 `TileAltarAccessor` 暴露祭坛/意志持有者内部状态 |
| Botania 补丁 | `mixin/botania/`（5）：实体、箱中花、魔力池方块实体、Forge 网络包与蘑菇粒子 |
| Create 补丁 | `mixin/create/`（7）：动力臂/机械手/部署器/远视者之手相关访问器与行为适配（`ArmBlockEntityAccessor`, `DeployerFakePlayerAccessor`, `ArmInteractionPointHandlerMixin`, `ArmRendererMixin`, `DeployerBlockEntityMixin`, `SeerBeltMixin`, `SeerDepotMixin`） |
| Embeddium / EMI / Forge 补丁 | `mixin/embeddium/RuinWaterSpriteCacheMixin.java`；`mixin/emi/TagEmiIngredientMixin.java`；`mixin/forge/{RuinWaterTextureMixin, ShroudDamageMixin}.java`（`ShroudDamageMixin` 读 `CMDamageTypes.IS_SHROUD`） |
| GTCEu 补丁 | `mixin/gtceu/`（2）：`BedrockFluidVeinMixin`（`@Mixin(BedrockFluidVeinSavedData)`：初始化时移除亚尔夫海姆 `veinId == null` 缓存，`getFluidVeinWorldEntry` 经 `AlfheimFluidVeins.seasonalEntry` 切换泉矿脉并写回条目）；`FluidDrillLogicMixin`（`@Pseudo` `@Mixin(FluidDrillLogic.class, targets = "io.github.cpearl0.ctnhcore.common.machine.multiblock.electric.INFFluidDrillLogic")`：`getFluidDrillRecipe` 开头按当前区块重取 `veinFluid`） |
| Minecraft 补丁 | `mixin/minecraft/`（18）：`ManaBee*` / `ManaHoney*` / `ManaHiveTypeMixin`、`Null*` / `NullAttackMixin`、`ShroudArmorMixin`、`SkyDestroyerExhaustionMixin`、`PixieDuplicationMixin`、`GlimmeringWaterMixin`、`FieldBlackstoneMixin`、`RuinSpriteMixin`、`FlowerDecayMixin`、`CurseEyeMixin` 与 `EntityAccessor` / `ItemEntityAccessor` |

## CONVENTIONS
- mixin JSON 的条目与 `mixin/` 下的类保持同步：新增类必须按客户端/通用加入 `mixins` 或 `client` 列表，否则不会被加载；文件数与登记条目数分离核对。
- `mixin/ars/StoredItemStackMixin.java` 全文件注释、不在 JSON 中；启用它需恢复类体并同步加入 `mixins` 列表。
- refmap 名 `mixins.ctnhmana.refmap.json` 与 mod id 一致，勿改名；`package` 固定 `com.magicbee.ctnhmana.mixin`。
- 兼容补丁按目标 mod 分包（`mixin/<mod>/`），不要堆进 `mixin/minecraft/`；纯客户端补丁只登记在 `client` 列表。
- Accessor 类（`GridNodeAccessor`, `TileAltarAccessor`, `EntityAccessor`, `ItemEntityAccessor`, `NullBeeAccessor`, `ArmBlockEntityAccessor`, `DeployerFakePlayerAccessor`）只暴露访问器/调用器，不放业务逻辑。
- `BloodAltarMixin` 通过 `api/mixin/IBloodAltarLogic` 的 `CM$` 方法暴露祭坛逻辑；`DungeonSynthesizerMixin` 只负责在矿工房间放置成功后调用 `MinerEliteHandler.trySpawnMinerElite`。
- 魔法兼容面横跨 mixin、配方 builder、集成与客户端包四处，改动一个集成面时四处同查。
- 虚境伤害相关补丁统一识别 `CMDamageTypes.IS_SHROUD`；Create 动力设备补丁与 `common/kinetics/*`、`registry/CMKinetics` 成对检查。
- `mixin/gtceu/` 只处理亚尔夫海姆流体矿脉：`BedrockFluidVeinMixin` 在 `BedrockFluidVeinSavedData` 初始化时清理空矿脉缓存，并在 `getFluidVeinWorldEntry` 把季节切换结果写回 `veinFluids` 与标脏，保证探矿、钻井与消耗次数共用同一存档条目；`FluidDrillLogicMixin` 用 `@Pseudo` 同时作用于上游 `FluidDrillLogic` 与 CTNH-Core 的 `INFFluidDrillLogic`，仅在 `Alfheim.LEVEL` 重查区块流体，不改正在运行的配方结算。

## ANTI-PATTERNS
- 改动注入点前不核对上游目标成员（成员名/描述符随上游版本变化）。
- 新增 mixin 类但漏加 `ctnhmana.mixins.json` 条目，或反之删除类后残留条目。
- 把 `StoredItemStackMixin` 当作生效补丁引用（其源码处于注释状态且未登记）。
- 修改 refmap 名称或在 `mixin/` 下新建未经 JSON 注册的包。
- 把客户端专用补丁登记进 `mixins` 列表，或把通用补丁只登记进 `client` 列表。
- 在 Accessor 或 Mixin 中写入可归属 `common/`/`registry/` 的业务逻辑或注册流程。

## SCOPE
适用于 `src/main/java/com/magicbee/ctnhmana/mixin` 与 `src/main/resources/ctnhmana.mixins.json`。

## READ WHEN
- 给 Ars Nouveau、Blood Magic、Botania、AE2、Create、Embeddium、EMI、Forge、GTCEu 或 Minecraft 实体/方块/渲染打补丁。
- 改动亚尔夫海姆泉矿脉的季节切换或钻机取配方逻辑（`mixin/gtceu/*`）。
- 新增、删除或重命名 mixin 类并同步 JSON 条目。
- 改动访问器暴露的成员或 `IBloodAltarLogic` 契约。

## SOURCE OF TRUTH
- `src/main/resources/ctnhmana.mixins.json` 与 `mixin/` 下的类定义。
- 上游目标成员以 vendored 上游参考副本为准；只有任务明确指向 GTCEu 内部时才改动 vendored 代码。

## WORKFLOW
1. 定位目标 mod 的 mixin 包与 JSON 条目（区分 `mixins` / `client`）。
2. 对照加载的上游 mod 版本核对目标成员名与描述符。
3. 访问器/契约改动同步检查 `api/mixin/IBloodAltarLogic` 与调用方；虚境/Create 补丁同步检查 `CMDamageTypes` / `CMKinetics`。
4. 跑 `:modules:CTNH-Mana:build`，在游戏内验证注入（启动日志中的 mixin 应用记录）。
