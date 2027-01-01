# CTNH-MANA MODULE

## OVERVIEW
CTNH-Mana 是 CTNH 的魔法内容模块，包根 `com.magicbee.ctnhmana`，mod id `ctnhmana`，565 个 Java 文件。承载 Botania / Blood Magic / Ars Nouveau / Apotheosis 集成、魔力驱动的 GTCEu 多方块、血魔法仪式适配、自定义物品与生物效果、灵能光环与器具共鸣、奥术精灵法杖与压缩球、万象符文锻刻与元素能量网络、丰饶献祭、许愿池、恶魔意志发电、魔导晶体产业链与工业产魔花、超链接卡与跨维度航点、预知的第三只眼、亚尔夫海姆维度与世界生成（含流体矿脉）、觉恋野餐结构、Create 虚境动力设备，以及「虚境(Zenith)」入侵与敌人。入口类：`CTNHMana`（`@Mod`）、`CTNHManaGTAddon`（`@GTAddon`，`addRecipes` / `removeRecipes`）、`CMConfig`；代理为 `common/CommonProxy` 与 `client/ClientProxy`（`ClientProxy extends CommonProxy`）。

## STRUCTURE
源码根 `modules/CTNH-Mana/src/main/java/com/magicbee/ctnhmana/`（括号内为该域 Java 文件数）

```
com.magicbee.ctnhmana/                        # 565 个 Java 文件（根目录 3 个）
├── CTNHMana / CTNHManaGTAddon / CMConfig     # mod 入口、GT addon、配置（damageClamp / psionicAura）
├── api/        (36)  效果(17)、配方条件(4)、自定义配方逻辑(6)、图案谓词、机器 trait(3)、宝石规则、Botania 网络扩展、Mixin 契约
├── client/     (94)  代理与入口(7)、utils(1)、轮盘(4)、模型(13)、Ponder(21)、渲染(48，含 particle/2)、奥术法杖输入、远视者之手预览、预知视野、亚尔夫海姆与虚境客户端表现
├── common/     (248) 代理、光环(4)、多方块(42，含 loom/7)、机器(8)、方块(22)、BE(20)、实体(31)、物品(42)、GUI(11)、仓室(10)、能力/flowerbox(2)、动力设备(6)、仪式(2+6)、世界(32)、事件(8)
├── data/       (58)  CMDatagen、ManaData、ArcaneWandData、AbundanceProject、HyperlinkDestinations、配方(47：顶层37 + builder/9 + utils/1)、lang(3)、tags(2)、materials(1)
├── event/      (21)  MOD 空标记、按键绑定、Boss 池与 18 个事件处理器
├── integration/(8)   emi(6)、jade(2)
├── mixin/      (51)  ae2(7)、ars(4)、bloodmagic(4)、botania(5)、create(7)、embeddium(1)、emi(1)、forge(2)、gtceu(2)、minecraft(18)
├── networking/ (14)  CMNetworking + 13 个数据包
├── registry/   (29)  21 个根类、items(1)、multiblock(5)、sounds(2)
└── utils/      (3)   CTNHManaUtils、EnvUtils、ModUtils
```

细则：
- `common/` 子包：`aura/`(4)、`blockentity/{根9, flower/10, machine/1}`(20)、`blocks/`(22)、`capability/`(1)、`entity/{根15, ai/8, navigation/2, projectile/6}`(31)、`event/{BeeAdvancements, DestructionSeason, zenith/6}`(8)、`flowerbox/`(1)、`gui/`(11)、`item/{根4, bloodmagicjade/1, bosssummoner/4, caduceus/2, dungeon/1, equipment/17, manafuelstick/1, manamachineupgrade/9, rune/3}`(42)、`kinetics/`(6)、`machine/{根5, miner/3}`(8)、`multiblock/{根35, loom/7}`(42)、`parts/{根7, ManaHatches/3}`(10)、`ritual/`(2)、`ritualtypes/`(6)、`world/`(32)。
- `data/recipe/` 顶层 37 个文件 = `CTNHManaGTAddon.addRecipes()` 直接调用的 34 个 `*Recipes` + `ManaRecipeRemoval` + 由 `SalvagingRecipes` 间接调用的 `RuneSalvagingRecipes` + 供 `ElementRitualAltar` / `RitualMatch` / EMI 读取 `ALL` 的 `ElementRitualRecipes`（不经 `addRecipes()` 注册）。
- Mixin 配置 `src/main/resources/ctnhmana.mixins.json`：`mixins` 41 条目 + `client` 9 条目 = 50 条目，refmap `mixins.ctnhmana.refmap.json`；`mixin/ars/StoredItemStackMixin` 整体注释、未登记。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| mod 入口 / GT addon / 配置 | `CTNHMana.java`, `CTNHManaGTAddon.java`, `CMConfig.java` |
| 生命周期与注册编排 | `common/CommonProxy.java`（机器/配方类型/条件/维度标记泛型监听、Alfheim features/carvers/densities 与 `PicnicStructure`、材质、物品/方块/BE/实体、创造栏、`CMKinetics`、粒子、音效、网络、datagen、配置；`onCommonSetup` 注册 `HyperlinkCardItem` 的 AE2 绑定、偏移挖掘者区块校验与盆栽、`CMNetworking.init()`；`onFMLoadComplete` 注册 Blood Magic 祭坛组件） |
| 客户端编排 | `client/ClientProxy.java`（动态渲染类型、维度特效与 shader、物品属性、Ponder 插件、`DreamTreeModel` / `UltraManaMistModel` 烘焙模型包装） |
| GT 配方增删 | `CTNHManaGTAddon.addRecipes()` → `data/recipe/*`；`removeRecipes()` → `data/recipe/ManaRecipeRemoval` + 类型过滤 + CTNH-Lib `RecipeRemovalHelper` |
| GT addon 世界生成钩子 | `CTNHManaGTAddon.registerWorldgenLayers()` / `registerOreVeins()` → `common/world/LivingrockLayer`；`registerFluidVeins()` → `common/world/AlfheimFluidVeins`（亚尔夫海姆泉矿脉，季节切换经 `mixin/gtceu/{BedrockFluidVeinMixin, FluidDrillLogicMixin}`） |
| 注册对象 | `registry/CM*`（`CMRegistrate`, `CMItems`, `CMBlocks`, `CMBlockEntities`, `CMEntities`, `CMMachines`, `CMMultiblockMachines`, `CMRecipeTypes`, `CMRecipeConditions`, `CMMobEffects`, `CMMaterials`, `CMTags`, `CMDamageTypes`, `CMKinetics`, `GTMaterialAddon` ...） |
| 多方块与机器 | `common/multiblock/*`（42：`ManaMultiBlockMachine`, `BaseManaMultiBlockMachine`, `ManaReactor`, `HellForgeMachine`, `MysticSpire`, `ZenithMatrixMachine`, `EternalGarden`, `SacredInstrumentMachine`, `ElementRitualAltar`, `loom/RunicLoomMachine` ...）、`common/machine/*`（含 `HyperlinkConnection`, `SubspaceTunnelMachine`, `miner/DisplacementMiner`）、`common/kinetics/*`、`common/parts/*`、`registry/multiblock/*` |
| 许愿池 / 恶魔意志发电 / 工业产魔花 | `common/multiblock/{WishPool, WishingWill, DemonWillMachine}`、`common/gui/WishPanel`、`common/blockentity/flower/{CrystalEpiphyllumBlockEntity, ClockworkDandelionBlockEntity}`、`data/recipe/{WishingWillRecipes, DemonWillGeneratorRecipes, MagicCrystalRecipes}`、`client/render/WishMeteors`、`client/ponder/mana/DemonWillScenes`、`integration/emi/WishEmiRecipe` |
| 魔导晶体产业链 | `data/recipe/MagicCrystalRecipes`、`registry/CMMaterials`（`ManaCrystalMatrix`, `SaturatedCrystalMatrix`, `GlimmeringSpring`, `CursedSpring`, `VoidSubstrate`）、`registry/CMItems`（`GLIMMERING_MANA_CRYSTAL`, `ACTIVE_GLIMMERING_MANA_CRYSTAL`） |
| 符文锻刻与元素能量 | `common/multiblock/loom/*`（`RunicLoomMachine`, `ElementEnergyHatch`, `SpiritCatalystHatch`, `Rune`, `RuneDraw`, `LoomItems`, `LoomPanel`）、`common/blockentity/ElementReceiver`、`common/blockentity/ElementRelayBlockEntity`、`common/blockentity/flower/ConcertoRoseBlockEntity` |
| 器具共鸣 / 丰饶献祭 | `common/blocks/InstrumentCrystalBlock`、`common/blockentity/InstrumentCrystalBlockEntity`、`common/multiblock/SacredInstrumentMachine`、`common/parts/AbundanceHatch`、`common/parts/AbundancePanel`、`data/AbundanceProject`、`data/ManaData`、`common/aura/*` |
| 超链接网络 / 亚空间隧道 | `common/item/equipment/HyperlinkCardItem`、`common/machine/HyperlinkConnection`、`common/machine/SubspaceTunnelMachine`、`common/machine/miner/DisplacementMiner`、`data/HyperlinkDestinations` |
| 预知第三只眼 / 视野 | `common/item/equipment/PrescientEyeItem`、`client/EyeVision`、`networking/packets/EyeSurveyPacket`、`common/gui/EyeSurveyFactory`、`event/ThirdEyeEventHandler` |
| 机器 trait 契约 | `api/machine/trait/{BTManaContainerTrait, MysticSpireManaTrait, ExtendedControlBusCircuitTrait}` |
| 灵能光环 / 奥术精灵法杖 | `common/aura/*`、`common/item/equipment/ArcaneWandItem`、`data/ArcaneWandData`、`client/ArcaneWandInput`、`common/gui/ArcaneWandUi`、`event/PsionicAuraEvents` |
| 亚尔夫海姆世界生成 / 觉恋野餐 | `common/world/*`（`Alfheim`, `AlfheimFluidVeins`, `LivingrockLayer`, `WorldTreeCollapse`, `ForgottenLand`, `ForgottenCity`, `BurialSite`, `DesertBasin`, `Picnic`, `PicnicScene`, `PicnicStructure` ...）、`registry/CMBlocks`、`registry/CMTagPrefixes`、`client/render/AlfheimSky`、`common/event/BeeAdvancements` |
| 虚境入侵 / 敌人 | `common/event/zenith/*`、`common/entity/{NullBody, NullInterference, Collapse, Collapser, ManaBee, WorldTreeHeart}`、`event/{NullDisguise, ShroudEntityEvents}`、`registry/CMDamageTypes`、`client/ZenithInvadeClient` |
| 数据生成 / 静态数据 | `data/CMDatagen.java`, `data/ManaData.java`, `data/recipe/*`, `data/tags/*`, `data/lang/*` |
| 客户端渲染 / 模型 / Ponder | `client/render/*`, `client/model/*`, `client/ponder/*` |
| 网络与集成 | `networking/packets/CMNetworking.java`, `integration/{emi, jade}/*`（EMI 含许愿池概率页 `WishEmiRecipe`） |
| Mixin 补丁 | `mixin/*` + `api/mixin/IBloodAltarLogic.java` |

## DOMAIN GUIDE ROUTING
| Source area | Guide | Read before |
|-------------|-------|-------------|
| `api/**` | `ctnh-docs/references/CTNH-Mana/api/AGENTS.md` | 新增效果 / 配方条件 / 自定义配方逻辑 / 机器 trait / 宝石规则 |
| `client/**` | `ctnh-docs/references/CTNH-Mana/client/AGENTS.md` | 改动渲染、模型、轮盘、奥术法杖输入、Ponder 或维度/虚境表现 |
| `common/**` | `ctnh-docs/references/CTNH-Mana/common/AGENTS.md` | 新增或修改光环、多方块、机器、仓室、符文锻刻、器具共鸣、超链接、物品、实体、GUI、仪式或世界生成 |
| `data/**` | `ctnh-docs/references/CTNH-Mana/data/AGENTS.md` | 改动任意 `data/recipe/*`、配方移除、builder、tags、lang、`ManaData` 或 `ArcaneWandData` |
| `event/**` | `ctnh-docs/references/CTNH-Mana/event/AGENTS.md` | 新增 Forge 事件处理器或效果/光环/虚境副作用 |
| `integration/**` | `ctnh-docs/references/CTNH-Mana/integration/AGENTS.md` | 对接 EMI / Jade |
| `mixin/**` | `ctnh-docs/references/CTNH-Mana/mixin/AGENTS.md` | 打补丁到 Botania / Blood Magic / Ars Nouveau / AE2 / Create / Embeddium / EMI / Forge / GTCEu / MC |
| `networking/**` | `ctnh-docs/references/CTNH-Mana/networking/AGENTS.md` | 新增或修改数据包 |
| `registry/**` | `ctnh-docs/references/CTNH-Mana/registry/AGENTS.md` | 新增任何注册对象（物品/方块/BE/实体/机器/配方类型/效果/伤害类型/动力设备/音效） |
| `utils/**` | `ctnh-docs/references/CTNH-Mana/utils/AGENTS.md` | 复用或新增工具类 |

## CONVENTIONS
- **GTM 动态包**：GT/GMT 配方经 `CTNHManaGTAddon.addRecipes()` 注册为运行时动态数据包（`GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其**不产出 JSON**；静态 `src/generated/resources` 只含 tags/lang/models/worldgen/非 GT 配方。验证方式为游戏内或 `ConfigHolder.dev.dumpRecipes`。
- **注册对象优先**：引用物品/方块/流体**必须**用静态注册对象（`CMItems.X`, `CMBlocks.X`, `CMMaterials.X`, `GTMaterials.*`, `TagPrefix.ingot`, `AEItems.X`, `CBBlocks.X`, `CEItems.X`, `CABlocks.X`, `CTPPBlocks.X`），**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找；字符串 ID 仅限无注册对象的场景（上游 mod 专属 ID、配方 ID、tag key、维度 ID）。
- **命名空间**：包名固定 `com.magicbee.ctnhmana`，注册对象统一 `CM` 前缀。
- **配方移除走 CTNH-Lib**：`ManaRecipeRemoval.init()` 用 `RecipeRemovalHelper.remove(new RemoveFilter().id(...))` 批量删除精确 ID；按类型删除写在 `CTNHManaGTAddon.removeRecipes(Consumer<ResourceLocation>)` 内；本模块不建 `Consumer<ResourceLocation>` 删除循环或 `DataFilterPack`。
- **重注册改命名空间**：被删除配方即使重新注册也会被过滤，需经 `CTNHManaGTAddon.changeId(...)` 把 ID 改到 `ctnhmana` 命名空间。
- **双语文本**：所有文案走 CTNH-Lib lang provider（`com.ctnhlang.CN` / `com.ctnhlang.EN` 注解或 `Lang#translate()`），不硬编码中文文案。
- **魔改四面同步**：改动 Blood Magic / Botania / Ars Nouveau / Apotheosis 集成面时，同时检查配方 builder（`data/recipe/builder/<mod>/`）、mixin（`mixin/<mod>/`）、集成（`integration/`）、客户端包四处。
- **注册编排集中**：全部注册流程写在 `common/CommonProxy` 与各 `CM*` 注册类；`event/EventHandler` 是 MOD 总线空标记类，不承载注册逻辑。
- **灵能光环**：每个服务端维度一份 `common/aura/PsionicAuraManager`（`SavedData`，名 `ctnhmana_psionic_aura`）；光环读写只在服务端主线程，由 `event/PsionicAuraEvents` 驱动区块加载/卸载与实体事件；衰减参数取 `CMConfig.INSTANCE.psionicAura`，多方块倍率由 `BaseManaMultiBlockMachine.refreshAuraSpeed()` 读取。
- **虚境伤害**：虚境伤害经 `registry/CMDamageTypes` 的 `SHROUD` / `IS_SHROUD` tag 与 `shroud(...)` 构造；护甲与减伤由 `mixin/forge/ShroudDamageMixin`、`mixin/minecraft/ShroudArmorMixin` 识别该 tag。
- **许愿池**：卡池、权重、循环保底与抽数统一由 `common/multiblock/WishPool` 维护；机器界面 `common/gui/WishPanel`、流星演出 `client/render/WishMeteors` 与 EMI `integration/emi/WishEmiRecipe` 共用同一枚举；`WishingWill` 经 `WISHING_RECIPES` 整批预生成奖励并送入输出总线。
- **亚尔夫海姆流体矿脉**：`CTNHManaGTAddon.registerFluidVeins()` 调 `common/world/AlfheimFluidVeins.register()` 注册泉矿脉与空无基质；泉矿脉按 `DestructionSeason` 在 `CMMaterials.GlimmeringSpring` / `CursedSpring` 间切换，`mixin/gtceu/{BedrockFluidVeinMixin, FluidDrillLogicMixin}` 负责探矿条目替换与钻机取配方前重查流体。

## ANTI-PATTERNS
- 在 `ManaRecipeRemoval` / `CTNHManaGTAddon.removeRecipes` 之外自建 `Consumer<ResourceLocation>` 删除循环，或使用 `DataFilterPack` 删除配方。
- 在已有静态注册对象时用 `ResourceLocation.parse` + `ForgeRegistries` 查找。
- 期望在 `src/generated/resources` 下找到 `addRecipes()` 产出的 GT 配方 JSON。
- 把生命周期/注册编排塞回 `event/EventHandler`（空标记类）或 `CTNHMana` 入口类。
- 在魔力容器上重新引入 BlockEntity 侧魔力字段，或让 `ManaMultiBlockMachine` 自己持有 `BTManaContainerTrait`（仓室 `ManaHatch` 才是归属方）。
- 在 `common/aura` 之外读写区块光环，或在客户端决定光环衰减/刷新增益。
- 绕过 `CMDamageTypes` 拼装虚境伤害，或忽略 `IS_SHROUD` tag。
- 手改 `src/generated/resources`、`build/`、run 目录产物。

## COMMANDS
```bash
./gradlew :modules:CTNH-Mana:build           # 编译 + 校验
./gradlew :modules:CTNH-Mana:spotlessApply   # 格式化（提交前必跑）
./gradlew :modules:CTNH-Mana:runData         # 数据生成（lang/tags/models/sounds；不含 GT 动态配方）
./gradlew :modules:CTNH-Mana:spotlessCheck   # 仅校验格式
```
GT 配方与配方移除必须在游戏内验证，或用 `ConfigHolder.dev.dumpRecipes` 转储。

## SCOPE
仅覆盖 Mana 的魔法系统、多方块/机器、动力设备、物品与实体、效果、光环、世界生成、集成与兼容 Mixin。核心 GT/registrate 基础设施与跨模块共享工具归 CTNH-Core / CTNH-Lib。

## READ WHEN
- 改动 `CTNHManaGTAddon`（增删配方、移除规则、tag prefix、element、worldgen layer/ore vein）
- 改动 `data/recipe/*`、`data/recipe/builder/*`、`data/tags/*`、`data/lang/*`、`ManaData` 或 `ArcaneWandData`
- 新增注册对象、多方块、机器、仓室、物品、实体、效果或伤害类型
- 改动 `common/aura/*`、`common/world/*`、`common/kinetics/*`、`common/machine/*` 或 `client/` 表现
- 改动 `common/multiblock/loom/*`、`common/parts/AbundanceHatch`、`common/item/equipment/{HyperlinkCardItem, MagicCoordinateRelocatorItem, PrescientEyeItem}` 或 `data/{AbundanceProject, HyperlinkDestinations}`
- 改动许愿池（`common/multiblock/{WishPool, WishingWill}`、`common/gui/WishPanel`、`client/render/WishMeteors`、`integration/emi/WishEmiRecipe`）或恶魔意志发电机（`common/multiblock/DemonWillMachine`、`client/ponder/mana/DemonWillScenes`）
- 改动产魔花（`common/blockentity/flower/{CrystalEpiphyllumBlockEntity, ClockworkDandelionBlockEntity}`、`data/recipe/{MagicCrystalRecipes, BotaniaRecipes}`、`common/flowerbox/FlowerElements`）或魔导晶体配方
- 改动亚尔夫海姆流体矿脉（`common/world/AlfheimFluidVeins`、`mixin/gtceu/*`）
- 改动任意 `mixin/<mod>/`、`integration/` 或 `networking/packets/`
- 改动机器 trait（魔力容器、尖塔魔力、扩展总成电路）

## SOURCE OF TRUTH
- 源码：`modules/CTNH-Mana/src/main/java/com/magicbee/ctnhmana/`
- 资源与 mixin 配置：`modules/CTNH-Mana/src/main/resources/`（`ctnhmana.mixins.json`、`META-INF/mods.toml`）
- 生成物：`modules/CTNH-Mana/src/generated/resources/`
- 本目录层级文档：`ctnh-docs/references/CTNH-Mana/**`

## WORKFLOW
1. 先读本文件与对应域的 `AGENTS.md`（见 DOMAIN GUIDE ROUTING）。
2. 改动落在正确域：注册 → `registry/`，机器/多方块 → `common/multiblock/`，配方 → `data/recipe/`，渲染 → `client/render/`，事件 → `event/`，光环/世界/流体矿脉 → `common/world/`。
3. 新增 GT 配方时先在 `CTNHManaGTAddon.addRecipes()` 接线，被删配方的重注册走 `changeId(...)`。
4. 修改后跑 `spotlessApply` 与 `:modules:CTNH-Mana:build`；datagen/lang/Ponder 改动跑 `runData`。
5. GT 配方与配方移除改动在游戏内验证，不要依赖 `runData` 产物。
6. 结构变化（新增/删除类、新子包、mixin 条目增减、文件数变化）时同步更新本文件与对应域文档。
