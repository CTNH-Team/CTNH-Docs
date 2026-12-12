# CTNH-LIB RADIATION DOMAIN

## OVERVIEW
辐射引擎（31 个 Java 文件）：同位素与活度、GT 材料绑定、本底 / 背包 / 世界源 / 区块污染四条剂量来源、屏蔽衰减、剂量存档与阶梯症状。门面 `CTNHRadiation`，初始化由 `common/CommonProxy` 触发。Lib 只有引擎，物品、方块、机器、HUD 文案与音效留在消费模块。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 引擎门面 / 初始化 | `radiation/CTNHRadiation.java`（`init` / `doseOf` / `resetDose` / `backgroundSvPerHour` / `registerBackground` / `bindMaterial` / `profileOf` / `inventorySvPerHour` / `fieldSvPerHour` / `contaminationSvPerHour` / `attenuation` / `releaseContamination` / `scanChunkNow`） |
| 配置 | `radiation/RadiationConfig.java`（`@Config(id = "ctnhlib_radiation")` → `config/ctnhlib_radiation.yaml`；分组 `simulation` / `features` / `physics` / `dose` / `symptoms` / `debug`） |
| 数据模型 | `Isotope`（四通道发射强度、半衰期、品质因数、`DecayEdge` 分支）、`IsotopeStack`（原子数 + 时间戳）、`RadiationProfile`（同位素 → 原子数，Bq 现算）、`RadiationQuality`、`Dose`（累积 Sv + 平滑 Sv/h）、`RadiationUnits`（半衰期 / Bq / 剂量换算常数） |
| NC 标度换算 | `radiation/RadiationCompat.java`（`svPerRad` / `svPerHourOfRadsPerTick` / `toRads` / `toProgress` / `debuffThresholdSv`、`NC_DEFAULT_MAX_PLAYER_RADS`、`NC_DEBUFF_PERCENTAGES`、`NC_SHIELDING_LEVELS`） |
| 同位素注册表 | `IsotopeRegistry`（`register` / `get` / `require` / `all` / `freeze`）、`BuiltinIsotopes`（`registerAll` 装 44 个内置核素，`isotopeForElement` 按质子数 / 质量数匹配元素与同位素名） |
| GT 材料绑定 | `MaterialRadiationBinding`（`bind` / `has` / `sharesOf` / `profileOf` / `isRadioactiveState` / `nuclearCraftRadiation`，从元素与合金成分推导占比，显式登记优先，结果按材料缓存） |
| 显式数据绑定 | `RadiationBindings`（`bindItem` / `bindBlock` / `bindFluid` / `of` / `isRadioactive` / `clear`，优先于材料推导） |
| 本底层 | `RadiationBackground`（`register(priority, provider)` / `freeze` / `svPerHour` / `constant` / `dimension` / `biomes` / `describe`）、`IBackgroundRadiation` |
| 背包源 | `RadiationInventorySource`（`svPerHour` / `contributions` / `svPerHourOfChannels` / `invalidate`，按物品构成 hash 缓存快照） |
| 世界源与区块污染 | `RadiationSourceRegistry`（`scanAroundPlayers` / `scanChunkNow` / `registerBlock` / `removeBlock` / `activeSources` / `contaminate` / `decayContamination` / `contaminationSvPerHour` / `nearestSourcePos` / `ScanReport`）、`RadiationSource`（`Kind` / `activityBq` / `isActive` / `advanceDecay`）、`RadiationChunkData`（air / water / soil 三份 profile）、`RadiationSavedData`（`SavedData`，`getAt` / `getOrCreate` / `advanceDecay` / `pruneEmpty`） |
| 辐射场 | `RadiationField`（`submit` / `sampleSvPerHour` / `sampleDirectSvPerHour` / `drainMainThreadTasks` / `startWorker` / `stopWorker`）、`SubChunkRadVector`（`classify` / `key` / `keyOf`，16³ 子区块六方向向量） |
| 屏蔽 | `ShieldingResolver`（`cast` 体素 DDA + Beer–Lambert、`castToBlock`、`bindBlock` 覆盖 μ、`Attenuation.xRayPass` / `neutronPass`） |
| 剂量存档 | `RadiationDoseStore`（`get` / `reset` / `setSvPerHour` / `addExposure` / `recover`，写在实体 `getPersistentData()` 的 `ctnhlib_radiation_*` 键上） |
| 症状 | `RadiationSymptoms`（`stageOf` 0~5、`chronicStage` / `acuteStage`、`apply`、`applyToGtCondition`、`stageComponent`、`MAX_STAGE`） |
| GT 接管判定 | `RadiationTakeover`（`suppresses` / `isActive`）+ `mixin/GTInventoryHazardMixin` |
| 事件接线 | `RadiationTicker`（`LevelTickEvent.END`：先回投 worker 结果，再按 `entityIntervalTicks` / `worldIntervalTicks` 采样）、`RadiationWorldEvents`（服务器启停、维度 / 区块卸载、方块放置与破坏、掉落物进出） |
| 常量 | `RadiationIds`（`ctnhlib` 命名空间、`radiation` 数据根与 `isotopes` / `bindings` / `shielding` / `armor_protection` 路径常量、`ctnhlib_radiation_*` NBT 键） |

## CONVENTIONS
- **存量与导出量分离**：运行时只持有原子数（`IsotopeStack.atoms()`），Bq 由 `Isotope.halfLifeTicks()` 现算（`RadiationUnits.atomsToBq` / `decayAtoms`），存档里只有原子数；不要每 tick 维护活度。
- **四通道 + 品质因数**：`xRay` / `alpha` / `beta` / `neutron` 各有发射强度（`Isotope`）与品质因数（`RadiationQuality`，`DEFAULT` = 1 / 1 / 20 / 10），吸收剂量按 Σ Bq·强度·Q·Δt 计；α 不穿透、β 按 `inventoryAlphaPass` / `inventoryBetaPass` 透过，γ 与中子全透。
- **剂量是唯一对外物理量**：`Dose` 只含累积 Sv 与平滑 Sv/h，下游（GT 医疗条件、HUD、盖革）只消费它，不感知同位素。
- **本底层可插拔**：Lib 不写死任何维度或群系数值；`RadiationBackground.register(priority, provider)` 数值越大越先询问，第一个返回非 null 的 provider 生效，全部落空回落 `RadiationConfig.defaultBackgroundSvPerHour()`，单个 provider 抛异常直接跳过。注册必须在 `FMLLoadCompleteEvent`（`RadiationBackground.freeze()`）之前，之后调用抛 `IllegalStateException`。Astral 的行星 / 轨道本底就是其中一个 provider。
- **初始化时机固定**：`CTNHRadiation.init(IEventBus)` 只生效一次——注册配置、`BuiltinIsotopes.registerAll()`、把 `RadiationTicker` / `RadiationWorldEvents` 挂到 Forge 总线、在 `PostMaterialEvent` 预热材料绑定、在 `FMLLoadCompleteEvent` 里 `IsotopeRegistry.freeze()` + `RadiationBackground.freeze()` 并打一行 `engine ready` 统计。
- **遍历全量材料只在 `PostMaterialEvent` 及之后**：GT 的顺序是 `MaterialEvent → closeRegistries() → PostMaterialEvent → freezeRegistries()`，在此之前调 `getRegisteredMaterials()` 抛 `IllegalStateException`。
- **GT 物料辐射按材料粒度接管**：`RadiationTakeover.suppresses(material)` 只跳过本引擎能推导出同位素成分的材料（`MaterialRadiationBinding.has`），石棉 / 砷 / 二氧化硅等粉尘危害继续走 GT 路径；注入点是 `ForgeCommonEventListener#tickPlayerInventoryHazards` 上的单个 `@Redirect`（`mixin/GTInventoryHazardMixin`），`tracker.tick()` 与 PPE 耐久损耗不受影响。开关为 `radiation.features.takeoverGtHazards`。
- **世界源扫描围绕玩家**：每 `worldIntervalTicks` 从玩家周围 `chunksPerPlayerRadius` 个候选区块里按距离取最多 `chunksPerScanInterval` 个尚未扫过的区块；section 先过 `maybeHas(MaterialRadiationBinding::isRadioactiveState)` 预筛，活度低于 `worldSourceMinBq` 的方块不登记。玩家不在场的区块不扫描。`scanChunkNow` 是不排队、不走预算的同步入口，供调试命令使用。
- **污染只在源所在区块累积**：`RadiationSourceRegistry.contaminate` 把活度按 soil / air（掉落物源为 0.4 / 0.6，方块源为 0.7 / 0.3）沉积进源所在区块，不向邻区块扩散；`decayContamination` 每世界周期独立跑，源消失后残留污染继续按半衰期衰减。事件级一次性释放走 `CTNHRadiation.releaseContamination(level, pos, profile, toSoil, toAir, toWater)`。
- **场的 worker 线程**：`RadiationField.startWorker()` / `stopWorker()` 由 `RadiationWorldEvents` 在服务器启停时调用；worker 结果经 `MAIN_TASKS` 每 tick 由 `drainMainThreadTasks()` 回投，回投不受引擎开关影响（关掉引擎后残留任务也要能收尾）。
- **剂量写入按采样间隔**：默认每 `entityIntervalTicks` 采一次，`RadiationDoseStore.addExposure` 用 `EMA_ALPHA = 0.2` 平滑速率；创造 / 旁观 / 死亡玩家只做模拟与显示，不累积剂量。`recover(hours)` 按 `careerDecayPerHourSv` 与 `maxCareerSv` 回落生涯剂量。
- **症状阶梯取慢性与急性的大者**：`stageOf(careerSv, svPerHour) = max(chronicStage, acuteStage)`——慢性看累积 Sv 对 `symptomThresholds`，急性看"剩余致死量 ÷ 当前速率"还剩多少小时（`ACUTE_HOURS`）。阶段效果、致死判定、GT 条件桥接分别由 `symptomStageEffects` / `symptomLethal` / `medicalBridge` 控制，`applyToGtCondition` 把本区间吸收剂量折算成 GT CARCINOGEN 进度（`svPerFullProgression` 满进度）。
- **屏蔽 μ 自动推导**：`ShieldingResolver.coeffsOf` 由 GT 材料的质子数与含氢量推导吸收系数，`bindBlock` 可显式覆盖；`cast` 从眼睛到目标做体素 DDA，`castToBlock` 取到方块中心。
- **护甲只作为源**：`RadiationInventorySource` 扫 `inventory.items` / `armor` / `offhand` 三处，护甲物品自身按含料量折算原子数，不额外提供屏蔽衰减。
- **消费模块只经门面**：外部读剂量、清零、注册本底、登记材料占比、取 `RadiationProfile`、取屏蔽透过率、一次性释放污染都走 `CTNHRadiation` 的静态方法。

## ANTI-PATTERNS
- 在 `radiation/` 里加物品、方块、机器、HUD 或音效；这些属于消费模块。
- 绕过 `CTNHRadiation` 直接读写 `IsotopeRegistry` / `RadiationDoseStore` / `RadiationSourceRegistry` / `RadiationField` 的内部状态。
- 在 `FMLLoadCompleteEvent` 之后注册同位素或本底 provider（注册表已冻结，直接抛异常）。
- 在 `MaterialEvent` 阶段遍历全量材料或解析材料绑定。
- 每 tick 维护并保存活度，而不是存原子数、按半衰期现算。
- 把维度 / 群系 / 物品的辐射数值硬编码进 Lib；本底走 `RadiationBackground` provider，物品与方块走 `RadiationBindings` 或 `MaterialRadiationBinding`。
- 在 `RadiationField` 的 worker 线程里直接改世界或方块实体；结果只能回投主线程执行。
- 用 `ResourceLocation` 字符串解析去查物品 / 方块 / 流体来取辐射值；用静态注册对象配 `RadiationBindings.bindItem` / `bindBlock` / `bindFluid`。

## SCOPE
适用于 `src/main/java/tech/vixhentx/mcmod/ctnhlib/radiation`。只放引擎；游戏内容、HUD、音效、机器源与维度本底由消费模块提供。

## READ WHEN
- 加同位素、改半衰期 / 发射强度 / 品质因数，或调整 NC 标度换算。
- 改材料 → 同位素推导、显式物品 / 方块 / 流体绑定。
- 改世界源扫描、区块污染、辐射场 worker 或屏蔽算法。
- 接症状、GT 医疗条件桥接或 `takeoverGtHazards` 行为。

## SOURCE OF TRUTH
- `radiation/CTNHRadiation.java`（对外契约）、`radiation/RadiationConfig.java`（全部可调常数）、`radiation/BuiltinIsotopes.java`（核素数据）。
- 消费方接线：`common/CommonProxy` 调 `CTNHRadiation.init`，`command/CTNHCommands` 的 `/ctnh radiation` 只读门面。
- 代码优先于文档。

## WORKFLOW
1. 先确认改动属于引擎还是消费模块；引擎侧只动 `radiation/`，游戏内容放回所属模块。
2. 新增核素走 `BuiltinIsotopes` + `IsotopeRegistry.register`，注册必须早于 `FMLLoadCompleteEvent`。
3. 新增本底 provider 走 `CTNHRadiation.registerBackground(priority, provider)`，在消费模块 init 期调用。
4. 跑 `:modules:CTNH-Lib:build`；剂量、屏蔽与污染的行为验证进游戏，用 `/ctnh radiation` 与 `/ctnh radiation scan` 对账。
