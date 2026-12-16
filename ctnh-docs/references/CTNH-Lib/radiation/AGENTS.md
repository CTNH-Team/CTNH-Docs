# CTNH-LIB RADIATION DOMAIN

## OVERVIEW
CTNH 跨模块共用的辐射引擎（31 个 Java 文件，包根 `tech.vixhentx.mcmod.ctnhlib.radiation`）：同位素与衰变、GT 材料绑定、背包 / 本底 / 世界源 / 区块污染剂量、射线屏蔽、症状阶梯与 GT 医疗条件桥、GT 物料危害接管。本包只放引擎，不放物品、方块、机器或 HUD 文案（均留给消费模块）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 对外门面 | `radiation/CTNHRadiation.java`（`init` / `isEnabled` / `doseOf` / `resetDose` / `backgroundSvPerHour` / `registerBackground` / `bindMaterial` / `profileOf` / `inventorySvPerHour` / `inventoryContributions` / `radioactiveMaterialCount` / `isotopeCount` / `isGtTakeoverActive` / `fieldSvPerHour` / `attenuation` / `contaminationSvPerHour` / `worldSourceCount` / `contaminatedChunkCount` / `fieldSubChunkCount` / `nearestSourcePos` / `scanChunkNow` / `contaminationBq` / `releaseContamination`） |
| 配置 | `radiation/RadiationConfig.java`（`@Config(id = "ctnhlib_radiation")` → `config/ctnhlib_radiation.yaml`；段 `radiation.enabled` / `radiation.simulation` / `radiation.features` / `radiation.physics` / `radiation.dose` / `radiation.symptoms` / `radiation.debug`；未初始化时访问器回退内置默认值） |
| 标识符与 NBT 键 | `radiation/RadiationIds.java`（`MOD_ID = "ctnhlib"`；`NBT_SV_TOTAL` / `NBT_SV_PER_HOUR` / `NBT_LAST_TICK` / `NBT_INTERNAL` / `NBT_STAGE`；数据路径常量 `DATA_ROOT` / `PATH_ISOTOPES` / `PATH_BINDINGS` / `PATH_SHIELDING` / `PATH_ARMOR_PROTECTION`） |
| 同位素数据 | `radiation/BuiltinIsotopes.java`（44 种内置同位素：半衰期、四通道发射强度、NC Rad/tick 标度、衰变出边与元素映射 `isotopeForElement`）、`radiation/Isotope.java`（`Builder`）、`radiation/IsotopeRegistry.java`（`register` / `get` / `freeze`）、`radiation/IsotopeStack.java`（原子数 + 时间戳，`currentActivityBq` / `advanceDecay` / `expiryTick` / `isStatic`）、`radiation/DecayEdge.java`、`radiation/RadiationQuality.java`（默认 γ/β=1、α=20、中子=10） |
| 成分、剂量与换算 | `radiation/RadiationProfile.java`（四通道活度、`mergeAtoms` / `advanceDecay` / `expiryTick`）、`radiation/Dose.java`（`svTotal` + `svPerHour`，`formatTotal` / `formatRate` / `formatBq`）、`radiation/RadiationUnits.java`（tick↔秒↔小时、`atomsToBq` / `decayAtoms` / `doseOfInterval`）、`radiation/RadiationCompat.java`（NC 换算锚点 `svPerRad` / `toRads` / `toProgress` / `debuffThresholdSv`） |
| 显式绑定与 GT 材料推导 | `radiation/RadiationBindings.java`（`bindItem` / `bindBlock` / `bindFluid` / `of`）、`radiation/MaterialRadiationBinding.java`（`bind` / `has` / `sharesOf` / `profileOf` / `isRadioactiveState` / `nuclearCraftRadiation`；按材料元素与合金成分递归推导，物品经 `ChemicalHelper#getMaterialEntry` 与 `TagPrefix#getMaterialAmount` 折算含料量，方块按对应物品、流体一格 1000 材料单位） |
| 环境本底 provider 链 | `radiation/RadiationBackground.java`（按 priority 降序询问、首个非 null 决定、`freeze` 后拒绝注册、`constant` / `dimension` / `biomes` 工厂）、`radiation/IBackgroundRadiation.java`（返回 null 不表态，返回 0 终止后续 provider） |
| 背包辐射 | `radiation/RadiationInventorySource.java`（`svPerHour` / `contributions` / `invalidate` / `svPerHourOfChannels`；扫 `inventory.items/armor/offhand`，按物品构成 hash 缓存快照；α 透过 `inventoryAlphaPass` 默认 0、β 透过 `inventoryBetaPass` 默认 0.2；开启 `useNuclearCraftValues` 且材料有 NC 标度时按 NC 通道计，否则走 Bq 通道） |
| 世界源与生命周期 | `radiation/RadiationWorldEvents.java`（方块放置 / 破坏、掉落物 join / leave、区块与维度卸载、服务端启停；便捷 `registerBlockSource` / `unregisterBlockSource` / `moveSource`）、`radiation/RadiationSource.java`（`Kind.BLOCK` / `FLUID` / `ITEM_ENTITY`）、`radiation/RadiationSourceRegistry.java`（玩家附近区块扫描 `scanAroundPlayers` / 立即扫描 `scanChunkNow` / `ScanReport`、掉落物坐标同步 `refreshItemSources`、源衰变 `tickDecay`、污染沉积 `contaminate` / `contaminationSvPerHour`、`activeSources` / `nearestSourcePos`） |
| 世界场与工作线程 | `radiation/RadiationField.java`（按玩家子区块 `submit`，独立 worker 线程计算，`drainMainThreadTasks` 每 tick 回投；TTL 缓存；`sampleDirectSvPerHour` 逐源 1/(d²+1) 采样并对最近 `nearFieldMaxSources` 个做屏蔽、`sampleSvPerHour` 经子区块向量采样）、`radiation/SubChunkRadVector.java`（16³ 六方向活度与加权中心） |
| 区块污染存档 | `radiation/RadiationSavedData.java`（每维度 `SavedData`，数据名 `ctnhlib_radiation_chunks`）、`radiation/RadiationChunkData.java`（`air` / `water` / `soil` 三份 `RadiationProfile`，`deposit` / `advanceDecay` / `expiryTick`） |
| 射线屏蔽 | `radiation/ShieldingResolver.java`（`cast` / `castToBlock` / `bindBlock` / `coeffsOf` / `Attenuation`；体素 DDA + Beer–Lambert，单射线最多 512 步，只处理 γ 与中子；GT 方块 μ_γ 由 `Material#getProtons` 推导、μ_n 按含氢量，非 GT 实心方块用 `defaultBlockXRayMu` / `defaultBlockNeutronMu`，未加载区块按无屏蔽跳过） |
| 剂量存取与症状 | `radiation/RadiationDoseStore.java`（实体 `getPersistentData()` 存累积 Sv 与 EMA 剂量率；`get` / `addExposure` / `recover` / `reset` / `setSvPerHour`）、`radiation/RadiationSymptoms.java`（`stageOf` 取慢性阈值与急性剩余时间两档较大值 0～5；`apply` 施加阶段效果、播报档位变化、调用 `applyToGtCondition`、满 `svPerFullProgression` 致死；`stageComponent`）、`radiation/RadiationTakeover.java`（`suppresses` / `isActive`） |
| 节拍器与初始化接线 | `radiation/RadiationTicker.java`（世界时钟：污染衰变、区块扫描、掉落物同步、源衰变、污染沉积、提交场；实体时钟：本底 + 背包 + 世界源场 + 区块污染求和后累加剂量并调 `RadiationSymptoms.apply`）、`common/CommonProxy#init` → `CTNHRadiation.init`；`PostMaterialEvent` 预热材料绑定，`FMLLoadCompleteEvent` 冻结 `IsotopeRegistry` 与 `RadiationBackground` |
| GT 物料危害接管 | `mixin/GTInventoryHazardMixin.java` 重定向 `ForgeCommonEventListener#tickPlayerInventoryHazards` 内的 `progressRelatedCondition(material)`，只跳过 `RadiationTakeover.suppresses(material)` 的材料；开关 `RadiationConfig#takeoverGtHazards` |
| 消费方与命令 | CTNH-Astral `common/medical/AstralRadiationBackground` 经 `CTNHRadiation.registerBackground(100, ...)` 注册行星 / 轨道本底；`command/CTNHCommands` 的 `/ctnh radiation` / `radiation scan` 只经 `CTNHRadiation` 门面读取数据 |

## CONVENTIONS
- 消费模块只经 `CTNHRadiation` 门面接入（初始化、读 / 清零剂量、注册本底 provider、绑定材料与查询成分、世界源与屏蔽查询）；不直接实现同位素、剂量或屏蔽逻辑。
- 剂量是唯一对外物理量：下游只读 `Dose`（累积 Sv + EMA 平滑 Sv/h），不读同位素与 Bq；调辐射强度优先改 `RadiationConfig#gyPerBqSecond` 或阈值，不在消费模块叠系数。
- 同位素注册与本底 provider 注册必须在 `FMLLoadCompleteEvent` 之前完成；`CTNHRadiation` 在该事件里调用 `IsotopeRegistry.freeze()` 与 `RadiationBackground.freeze()`，冻结后 `register` / `clear` 抛 `IllegalStateException`。
- 材料绑定：显式 `CTNHRadiation.bindMaterial` / `MaterialRadiationBinding.bind` 优先，否则从 GT 材料元素或合金成分递归自动推导；物品 / 方块 / 流体显式 `RadiationBindings` 又优先于材料推导（`CTNHRadiation.profileOf` 先查显式表）。
- 配置独立成 `ctnhlib_radiation.yaml`，只放引擎开关与常数；具体维度 / 物品 / 材料数值放 `RadiationBindings`、`bindMaterial` 或消费模块。默认 `radiation.enabled=true`、`worldSources` / `inventoryRadiation` / `droppedItemRadiation` / `chunkContamination` / `rayShielding` / `takeoverGtHazards` / `medicalBridge` 开启，`useNuclearCraftValues=false`。
- 世界源按事件与扫描维护：放置 / 破坏立即增删方块源，掉落物按实体 UUID 登记并在世界时钟同步坐标、离开即撤；区块卸载撤掉该区块方块源；区块扫描只在玩家附近、每轮受 `chunksPerScanInterval` 预算限制，世界源门槛为 `worldSourceMinBq`（掉落物门槛 `droppedItemMinBq`）。
- `RadiationTicker` 把世界时钟与实体时钟分开；污染衰变不受 `worldSources` 开关影响；创造 / 旁观玩家不采样剂量。
- `RadiationField` 只在主线程快照源并 `submit`，worker 线程算完经 `drainMainThreadTasks()` 回投主线程；缓存靠 TTL 过期重算，不做显式失效广播。
- 症状阶段 0～5 由 `RadiationSymptoms.chronicStage`（`symptomThresholds()`）与 `acuteStage`（按当前速率多久攒满致死量）取大；阶段效果按 `effectRefreshTicks` 刷新、`effectDurationTicks` 持续，`lethalAtFullProgression` 开启时只在累积剂量达到 `svPerFullProgression` 时致死；`medicalBridge` 开启时仍把 `svDelta` 折算成 GT `CARCINOGEN` 进度。

## ANTI-PATTERNS
- 在消费模块另起同位素、剂量、屏蔽或症状逻辑而不走 `CTNHRadiation` 门面。
- 在本包加具体维度、物品、方块、机器或 HUD 文案；这些属于消费模块。
- 用字符串 ID + `ForgeRegistries` 反查来绑定物品 / 方块 / 流体；用注册对象调 `RadiationBindings.bindItem` / `bindBlock` / `bindFluid` 或依赖材料自动推导。
- 在 `FMLLoadCompleteEvent` 之后调用 `CTNHRadiation.registerBackground` 或 `IsotopeRegistry.register`。
- 在 worker 线程或其它线程访问世界、直接改 `RadiationField` 缓存；统一走 `submit` 与 `drainMainThreadTasks`。
- 在 `GTInventoryHazardMixin` 里取消整个 `tickPlayerInventoryHazards`；只跳过 `RadiationTakeover.suppresses(material)` 的材料，`tracker.tick()` 与 PPE 耐久损耗需保持生效。
- 在消费模块复制 `RadiationConfig` 的阈值或 `RadiationCompat` 的换算常数当本地魔数。

## SCOPE
适用于 `src/main/java/tech/vixhentx/mcmod/ctnhlib/radiation`，以及 `common/CommonProxy` 的辐射初始化接线与 `mixin/GTInventoryHazardMixin` 的 GT 物料危害接管。

## READ WHEN
- 在消费模块接入辐射剂量、注册行星 / 轨道本底 provider 或读取 `Dose`。
- 改同位素表、GT 材料绑定、世界源 / 区块污染、射线屏蔽、症状阶梯或 GT 物料危害接管。
- 排查 `/ctnh radiation` 与 `/ctnh radiation scan` 的输出。

## SOURCE OF TRUTH
- 门面契约：`radiation/CTNHRadiation.java`；配置键与默认值：`radiation/RadiationConfig.java`。
- 同位素与材料推导：`radiation/BuiltinIsotopes.java`、`radiation/MaterialRadiationBinding.java`。
- 剂量与症状：`radiation/RadiationDoseStore.java`、`radiation/RadiationSymptoms.java`、`radiation/RadiationCompat.java`。
- 接管注入点：`mixin/GTInventoryHazardMixin.java`；命令输出：`command/CTNHCommands.java`。

## WORKFLOW
1. 新消费方先确认只依赖 `CTNHRadiation` 门面；本底 provider 在 `FMLLoadCompleteEvent` 之前注册，并正确处理返回 null（不表态）与 0（终止后续 provider）。
2. 改剂量或症状阈值走 `RadiationConfig`，改材料辐射成分走 `bindMaterial` 或 `MaterialRadiationBinding.bind`，不往消费模块加换算常数。
3. 改世界源 / 污染 / 屏蔽后进游戏用 `/ctnh radiation` 与 `/ctnh radiation scan` 核对分解数值、屏蔽透过率与 GT 接管开关。
4. 跑 `:modules:CTNH-Lib:build`；改动本底 provider 或 `Dose` 语义时同步验证 CTNH-Astral 的 `AstralRadiationBackground`。
