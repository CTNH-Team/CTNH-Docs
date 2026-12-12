# CTNH-CORE COMMON DOMAIN

## OVERVIEW
Core 的（客户端 + 服务端）共享实现：CommonProxy、方块、方块实体、capability、附魔、实体、GUI、物品、机器、配方与世界处理。这是最大的域（129 个 Java 文件），以多方块机器层级为主。

## STRUCTURE
```text
common/
|-- CommonProxy.java              # 注册中枢
|-- block/                        # CoilType, CTNHFusionCasingType, MaterialTurbineRotorBlock, PhotovoltaicBlock, SpaceStructuralFramework, TurbineRotorBlock
|   `-- blockdata/                # IPBData, ISSFData, PlanetMinerData（方块数据附加）
|-- blockentity/                  # TurbineRotorBE
|-- capability/                   # EIOCapacitorProvider（EIO 电容 capability 与命名空间/remap 辅助）
|-- enchantment/                  # TemperatureEnchantment
|-- entity/monster/               # astralslime/AstralSlime, sightseerspitter/SightSeerSpitter
|-- gui/                          # WPAAcceleratorGui, MachineModeFancyConfiguratorTest, SimpleNumberInputWidget
|   |-- terminal/                 # TerminalInputWidget
|   `-- widget/                   # SimpleNumberInputWidget
|-- item/                         # ArkOfHomoItem, ArkOfHomoCombat, AstronomyCircuitItem, MEAdvancedTerminalItem/Behavior, SnowCitySwordItem, ThrowableSummoner, TurbineRotorItem, MaterialTurbineRotorItem, ConnectTerminalItem, ProgramItem, MultiblockHelper, SingleItemHandler, TagPrefixBehavior, CatalystBehavior, IThrowableItem, IDroneItem, IDataItem, TestingTerminalBehavior
|   `-- debug/                    # ReloadItem
|-- machine/
|   |-- cover/                    # CreativeEnergyCover
|   |-- fermentation/             # FermentationMaterials（登记物品/流体 → 营养单元）, FermentationState（纯核算状态）
|   |-- multiblock/               # KineticElectricMultiblockMachine, LargeBottleMachine（MultiblockFluidRendererTrait）, MultiblockComputationMachine（attachTrait NetworkedComputationContainer）, SlaughterHouseMachine（attachTrait storage）
|   |   |-- electric/             # 29 个顶层机器（含 multithread/ 与 rareearth/ 共 34 个 Java 文件）: WideParticleAccelerator, NeutronActivatorMachine, PlanetMiner, LargeDigitalMinerMachine, BlazeBlastFurnaceMachine（CoilMachineTrait）, FermentingTankMachine（CoilMachineTrait）, LargeFermentingTankMachine, PlasmaAlloyBlast, NeuroMatrixCompiler, SpacePhotovoltaicBaseStation ...
|   |   |   |-- multithread/      # CNCAlloySmelter
|   |   |   `-- rareearth/        # ProcessControlMachine, ProcessControlProfile, ProcessControlledCoilMultiblockMachine, ProcessControlledElectricMultiblockMachine
|   |   |-- generator/            # 12 台：Arc_Generator, Arc_Reactor, ChemicalGeneratorMachine, HyperPlasmaTurbineMachine, LargeNaquadahReactorMachine, MegaTurbineMachine, NanoscaleTriboelectricGenerator, NaqReactorMachine, PhotoVoltaicDroneStation, PhotovoltaicPowerStationMachine, WaterPowerStationMachine, WindPowerArrayMachine
|   |   |-- kinetic/              # 5 台：IndustrialPrimitiveBlastFurnaceMachine, KineticCentrifugeMachine, KineticMixerMachine, MeadowMachine, NoEnergyMachine
|   |   |-- part/                 # 14 个部件：CTNHPartAbility, CatalystHatchPartMachine, CircuitBusPartMachine, CompilerMachine, CreativeEnergyHatchPartMachine, CreativeInputBusPartMachine, CreativeInputHatchPartMachine, CreativeLaserHatchPartMachine, DroneHolderMachine, FermentationInputPartMachine, FermentationOutputPartMachine, HighSpeedPipeBlock, NeutronAcceleratorMachine, NeutronSensorMachine
|   |   `-- quantum/              # quantum_core
|   |-- simple/                   # DigitalMiner, EfficiencyGeneratorMachine, HighPerformanceComputerMachine, SimpleComputationMachine
|   `-- trait/                    # ScalableReservoirComputingLogic, SimpleComputationContainer
|       `-- providable_net/       # ProvidableNetInfo, ProvidableNetTrait, ProviderInfo
|-- network/                      # ArkOfHomoNetwork（ark_of_homo 通道，PLAY_TO_SERVER 输入包）
|-- recipe/                       # KeepIngredientShapedRecipe, NeutronActivatorCondition, PlantCasingCondition, TierCasingCondition
|   `-- builder/                  # CTNHRecipeBuilder
`-- world/                        # CTNHChunkLoading
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| Common 代理 | `common/CommonProxy.java` |
| 方块/方块数据 | `common/block/`, `common/block/blockdata/` |
| 方块实体 | `common/blockentity/` |
| Capability | `common/capability/EIOCapacitorProvider.java` |
| 附魔 | `common/enchantment/TemperatureEnchantment.java` |
| 实体 | `common/entity/monster/` |
| GUI | `common/gui/`, `common/gui/terminal/`, `common/gui/widget/` |
| 物品 | `common/item/`, `common/item/debug/` |
| 鸿蒙方舟 | `common/item/ArkOfHomoItem.java`（`PickaxeItem` 子类，`MAX_CHARGE` 充能条与 tooltip）、`common/item/ArkOfHomoCombat.java`（五段连斩与投掷剑刃的战技状态机，`handleInput`/`tick`/`forget`）、`common/network/ArkOfHomoNetwork.java`（`Action` 枚举 ATTACK/RELEASE/CANCEL/USE/USE_FORWARD 的单通道输入包） |
| 电力多方块 | `common/machine/multiblock/electric/`（29 个顶层 + multithread + rareearth）—— 线圈走 `CoilMachineTrait` |
| 发电机多方块 | `common/machine/multiblock/generator/`（12） |
| 动力多方块 | `common/machine/multiblock/kinetic/`（5） |
| 机器部件 | `common/machine/multiblock/part/`（14） |
| 发酵核算 | `common/machine/fermentation/FermentationState.java`（`CAPACITY`=128000 mB、g/L 浓度、`step()` 生长、`drain(amount, execute)` 按同一比例带出溶质与生物量）、`FermentationMaterials.java`（`dustFactor` 整粉 1 / 小撮 1/4 / 小堆 1/9，`yeast(strain)`/`broth(strain)` 映射 `YeastRelatedMaterials`） |
| 发酵罐 | `common/machine/multiblock/electric/FermentingTankMachine.java`（`protected final FermentationState culture` 单一所有者）、`LargeFermentingTankMachine.java`（`capacity` ×64，跨 `HARVEST_CONCENTRATION` 时把一半发酵液送进贴邻的 `MultiblocksA.LARGE_BOTTLE`） |
| 发酵接口 | `common/machine/multiblock/part/FermentationInputPartMachine.java`（缓冲进料口，`getRecipeHandlers()` 返回空表、`canShared()`/`swapIO()` 为 false）、`FermentationOutputPartMachine.java`（只读排液 capability，无独立输出缓冲） |
| 单方块机器 | `common/machine/simple/`（4）；`DigitalMiner` 的 `speed` 有下限 1（`serverTick` 取模除数） |
| 机器 trait | `common/machine/trait/`, `common/machine/trait/providable_net/` |
| 算力机器 | `common/machine/multiblock/MultiblockComputationMachine.java`（`attachTrait(new NetworkedComputationContainer(...))`） |
| 流体瓶机器 | `common/machine/multiblock/LargeBottleMachine.java`（`attachTrait(new MultiblockFluidRendererTrait(this, this::saveOffsets))`，`saveOffsets()` 返回 `Set<BlockPos>`） |
| 存储 trait | `common/machine/multiblock/SlaughterHouseMachine.java`, `electric/FactoryMachine.java`（`attachTrait(createMachineStorage(...))`，订阅经 `getRecipeLogic().getTraitSubscriptions()`） |
| 配方构建器 | `common/recipe/`, `common/recipe/builder/` |
| 世界 | `common/world/CTNHChunkLoading.java` |

## CONVENTIONS
- `CommonProxy.java` 注册 config、registrate、配方条件、机器、配方类型、datagen、创造栏，以及客户端/服务端 setup 监听器。
- 机器实现放在本域；其 registrate 条目在 `registry/machines/` 与 `registry/CTNHMachines.java`。
- 电力多方块遵循 `*Machine` 命名；`WPA_old.java` 整文件注释、不提供可用实现，勿作为模板；部件能力名声明在 `CTNHPartAbility`（`fermentation_input`、`fermentation_output`、`circuit`、`drone`、`compiler`、`catalyst`、`neutron_accelerator`、`neutron_sensor`）。
- electric 下的 `rareearth/` 子包是过程控制机器抽象与其 profile，属于电力多方块层级的一部分。
- GT/GMT 配方属运行时动态数据包（`*GTAddon.addRecipes()` → `GTDynamicPackContents` / CTNH-Lib `CTNHDynamicDataPack`），`runData` 对其不产出 JSON。
- 引用物品/方块/流体**必须**使用静态注册对象，**禁止** `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找，除非该对象不存在。
- Trait 所有权：`NetworkedComputationContainer`、`NotifiableItemStackHandler`、`MultiblockFluidRendererTrait`、`CoilMachineTrait` 都在构造阶段经 `attachTrait()` 挂载，同一份状态不得再复制成机器字段。`BlazeBlastFurnaceMachine`/`FermentingTankMachine` 经 `getTraitOrThrow(CoilMachineTrait.class)` 查询线圈。
- **发酵核算单一所有者**：`FermentingTankMachine.culture` 是 `FermentationState` 的唯一实例；`FermentationState` 保持纯计算（无世界/机器引用），机器只做喂料、供电与持久化。`FermentationOutputPartMachine` 的流体 handler 直接读 `controller().drainCulture(...)`，不得另存一份发酵液副本；`FermentationInputPartMachine` 不进 GT 配方匹配，`shareTank`/`getShareInventory()` 过滤器返回 `false`，避免隐藏共享仓吞掉培养料。
- **发酵罐能量与线圈门槛**：每 tick 按 `culturePower(strain)` 扣 EU，且要求 `CoilMachineTrait.getWorkingTemperature() >= cultureCoilRequirement(strain)`；`recipeModifier` 返回 `null`，让非培养配方的线圈要求与超频照旧由 GTCEu 处理。培养状态经 `saveCustomPersistedData`/`loadCustomPersistedData` 存取，`volume` 读回时钳到 `[0, capacity]`。
- **配方修饰符签名**：机器配方修饰符为 `public static Component recipeModifier(MetaMachine machine, RecipeHandlerGroup group, GTRecipe recipe)`——返回 `null` 表示成功，返回 `Component` 表示失败原因（如 `SinopeChemical`, `WideParticleAccelerator`, `MegaTurbineMachine`, `PhotoVoltaicDroneStation`, `PlasmaAlloyBlast`）。机器类型不匹配经 `RecipeModifier.nullWrongType(<MachineClass>.class, machine)` 返回：它同时 `GTCEu.LOGGER.error` 记录开发期类型错误并返回 `RecipeModifier.DEFAULT_FAILURE`（`gtceu.recipe_modifier.default_fail`），是开发期类型错误的信号，不冒充玩家可见的真实失败原因；真实失败原因由 GTCEu `RecipeHelper.matchContents` 给出。发电机类机器读取 `recipe.getOutputEUt()`（见模块主文档）。
- **除零守卫**：修饰符里凡是用配方 `data` 当除数的地方都要先判零——`SpacePhotovoltaicBaseStation` 的 `input` 缺失时 `getInt` 返回 0，直接相除会得 `Infinity` 再被 `(int)` 收窄成 `Integer.MAX_VALUE`，故写作 `input > 0 ? ... : 1.0`；`NeuroMatrixCompiler` 的 `CalculateEquation*` 在 `true_answer == 0` 时直接返回 `0.0`，避免 NaN/Infinity 写进 NBT。
- **展示面板回退**：`SlaughterHouseMachine.addDisplayText` 对 `mobList` 里可能残留的非法 id 用 `EntityType.byString(...).orElse(mob)` 回退显示原始字符串，不得对 `Optional` 直接 `get()`。
- 机器中文名在注册处声明（`.cnLangValue(...)` / 工厂 `cnName` 形参），不在 `common/` 里写 `@Key` + `Lang` 字段。见 registry 域文档。

## TRAIT OWNERSHIP
所有权与字段规则以 `references/_architecture/AGENTS.md` 为准（§1 边界、§2 字段、§4 capability 分层）。Core 侧落点：

- `common/machine/trait/`：`ScalableReservoirComputingLogic`（`RecipeLogic` 子类）、`SimpleComputationContainer`（`NetworkedComputationContainer` 子类）、`providable_net/`（`ProvidableNetTrait`、`ProvidableNetInfo`、`ProviderInfo`）。
- 机器内联 `RecipeLogic` 子类：`INFFluidDrillLogic`、`VoidMinerRecipeLogic`、`NeutronActivatorLogic`、`DigestingTankLogic`、`ProcessControlRecipeLogic`。
- 部件侧 `Notifiable*` 子类：`CircuitItemHandler`、`InfinityEnergyContainer`、`InfinityItemStackHandler`、`InfinityFluidTank`、`DroneHolderHandler`。
- trait 单一所有者：`MultiblockComputationMachine.computationContainer`、`SlaughterHouseMachine.machineStorage`、`FactoryMachine.machineStorage`、`NanoscaleTriboelectricGenerator.machineStorage`、`LargeBottleMachine` 流体偏移、`BlazeBlastFurnaceMachine`/`FermentingTankMachine` 线圈、`FermentingTankMachine.culture` 培养状态。

硬约束：

- **一份状态只能有一个所有者。** 机器字段与 trait 字段禁止并存形成双重所有权；改造时先让 trait 成为唯一所有者，再删机器字段与委托方法。
- trait 在构造阶段挂载完毕（`attachTraits` 不支持运行期添加）；父类工厂需要的子类参数用构造时传入的工厂闭包，禁止 `Object... args` 与延迟绑定。
- `@DescSynced` 与 `@Persisted` 各有语义，同用前确认字段确实既需同步又需保存；managed field 装不下的走 `saveCustomPersistedData` / `loadCustomPersistedData`。同一份数据禁止注解与 attach 式持久化并存。
- 新增 trait 不要在机器基类堆类型特判；让 trait 自己实现能力与生命周期。

## ANTI-PATTERNS
- 绕过 `CommonProxy` 的注册顺序；注册表依赖是刻意安排的。
- 在 common 机器类里放仅客户端渲染。
- 把整文件注释的 `WPA_old.java` 当成现行实现。`MachineModeFancyConfiguratorTest` 是 `CryotheumFreezer` 专用的侧栏子页签实现，不要照抄为通用模板（通用模式页签走 GTCEu `MachineModeFancyConfigurator`）。
- 重新引入机器自有的 `@DescSynced fluidBlockOffsets` 或 `ICoilMachine`；应使用 `MultiblockFluidRendererTrait` 与 `CoilMachineTrait`。
- 在 `FermentationOutputPartMachine` 里加输出缓冲、或在 `FermentingTankMachine` 外再存一份 `FermentationState`：培养液与溶质只能由控制器的 `culture` 持有。
- 在本域给方块/机器补 `@Key("block.ctnhcore.*")` + `Lang` 字段伪造翻译（正确写法见 registry 域文档）。

## SCOPE
适用于 `src/main/java/io/github/cpearl0/ctnhcore/common` 及其子包。

## READ WHEN
- 在 Core 中实现方块、机器、物品、capability 或实体。
- 改动 `CommonProxy` 注册或 Forge 事件接线。
- 调整发酵产线的核算、喂料/排液接口或线圈门槛。

## SOURCE OF TRUTH
- `common/CommonProxy.java`（注册）、`registry/`（条目）、`event/ForgeEventHandler.java`（运行时钩子）。
- 发酵核算与常量：`common/machine/fermentation/FermentationState.java`、`FermentationMaterials.java`。

## WORKFLOW
1. 先确认行为属于 Core 而非某个 feature 模块。
2. 检查 `CommonProxy` 注册与引用该内容的 GT addon 钩子。
3. 跑最窄的 Gradle 任务；datagen 输入变化时重新生成数据。
