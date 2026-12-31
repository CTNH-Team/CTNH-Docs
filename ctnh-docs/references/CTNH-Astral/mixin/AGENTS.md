# CTNH-ASTRAL MIXIN DOMAIN

## OVERVIEW
MC 区块生成、矿脉矿化、GT 勘探地图与网络包处理的补丁（4 个 Java 文件）。`mixin/minecraft/` 有 `ChunkGeneratorMixin`、`NoiseBasedChunkGeneratorMixin`、`ServerGamePacketListenerImplMixin` 三个 Mixin，`mixin/gtceu/` 有 `ProspectingMapWidgetMixin`；四个都在 `ctnhastral.mixins.json` 的 `mixins` 列表中登记，`client` 列表为空。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 月球地形布局初始化 | `mixin/minecraft/ChunkGeneratorMixin.java` → `ChunkGenerator.createState` 的 `HEAD` |
| 月球矿脉矿化 | `mixin/minecraft/ChunkGeneratorMixin.java` → `ChunkGenerator.applyBiomeDecoration` 的 `RETURN`，转发 `PlanetOres.generate(level, chunk)` |
| 月球地表群系替换 | `mixin/minecraft/NoiseBasedChunkGeneratorMixin.java` → `buildSurface` 的 `@ModifyArg` |
| 月球峡谷雕刻与地表收尾 | `mixin/minecraft/NoiseBasedChunkGeneratorMixin.java` → `applyCarvers` 的 `RETURN` |
| 分层流体选择器绑定 | `mixin/minecraft/NoiseBasedChunkGeneratorMixin.java` → 构造器 `RETURN` + `@Shadow @Final @Mutable globalFluidPicker` |
| 跳跃触发发射 | `mixin/minecraft/ServerGamePacketListenerImplMixin.java` → `handlePlayerInput` 的 `TAIL`，转发 `RocketContraptionEntity.handlePassengerJump(player)` |
| GT 矿脉扫描图归一化 | `mixin/gtceu/ProspectingMapWidgetMixin.java` → `ProspectingMapWidget.detectAndSendChanges` 的 `@WrapOperation` 包裹 `ProspectorMode.scan`，对 `ProspectorMode.ORE` 调 `AstralOreBlocks.normalizeScan` |
| Mixin 配置 | `src/main/resources/ctnhastral.mixins.json` |

## CONVENTIONS
- 新增 Mixin 必须同时补 `ctnhastral.mixins.json` 的 `mixins` 数组条目；`package` 固定为 `com.ctnh.ctnhastral.mixin`，按目标分组放子包：`minecraft/`（区块生成与网络包）与 `gtceu/`（勘探地图）。
- 注入方法命名用 `ctnhastral$` 前缀（`ctnhastral$initializeMoonLayouts`, `ctnhastral$mineralize`, `ctnhastral$surfaceBiomes`, `ctnhastral$carveCanyons`, `ctnhastral$bindFluidPicker`, `ctnhastral$launchRocketOnJump`, `ctnhastral$scanMinerals`），便于在崩溃日志里识别。
- 门控：`ChunkGeneratorMixin` 的 `createState` 注入以 `NoiseBasedChunkGenerator` + `MoonBiomeSource` 门控，`applyBiomeDecoration` 注入调用 `PlanetOres.generate`（非月球维度由 `PlanetOres.isMoon` 立即返回）；`NoiseBasedChunkGeneratorMixin` 的三个注入以 `getBiomeSource() instanceof MoonBiomeSource moon` 门控；`ServerGamePacketListenerImplMixin` 与 `ProspectingMapWidgetMixin` 不依赖群系源，勘探地图注入只在 `PlanetOres.isMoon` 的维度归一化扫描数据。
- `ChunkGeneratorMixin` 在 `createState` 的 `HEAD` 调 `moon.initialize(generator, randomState, seed)`，把结构集 lookup、随机状态与种子交给群系源，月球峡谷 / 陨石坑 / 硅晶地貌 / 地质布局在此绑定。
- `ChunkGeneratorMixin` 在 `applyBiomeDecoration` 的 `RETURN` 调 `PlanetOres.generate(level, chunk)`，在区块装饰结束后写入矿脉矿化计数与矿藏快照。
- `NoiseBasedChunkGeneratorMixin` 在 `buildSurface` 的 `SurfaceSystem.buildSurface` 调用点用 `@ModifyArg` 把 `BiomeManager` 实参换成 `moon.surfaceBiomes(original)`，使地表规则读取群系源维护的地表群系。
- `NoiseBasedChunkGeneratorMixin` 在 `applyCarvers` 的 `RETURN` 只在 `GenerationStep.Carving.AIR` 阶段执行 `MoonCanyonTerrain.carve(chunk, moon.canyons(), moon.canyonTerrain())`，随后 `moon.finishSurface(chunk)` 补齐地表（先应用 `MoonGeologyTerrain`，再应用 `MoonSurfaceTransition`）。
- `NoiseBasedChunkGeneratorMixin` 在构造器 `RETURN` 用 `CAWorldgen.fluidPicker(settings)` 覆盖 `globalFluidPicker`：返回 `null`（未登记 `LAVA_LEVELS` 的噪声设置）时不覆盖；群系源是 `MoonBiomeSource` 时再把最终 picker 传给它（`moon.bindTerrainFluids(globalFluidPicker)`）。
- `ProspectingMapWidgetMixin` 以 `@Mixin(value = ProspectingMapWidget.class, remap = false)` 用 `@WrapOperation` 包裹 `detectAndSendChanges` 内的 `ProspectorMode.scan(...)` 调用：执行原方法后，当 `mode == ProspectorMode.ORE` 且 `PlanetOres.isMoon(chunk.getLevel())` 时对 `String[][][] data` 调 `AstralOreBlocks.normalizeScan`，把分级矿块 ID 归一成 `material_<material>` 供 GTM 标准矿脉视图显示。
- `ServerGamePacketListenerImplMixin` 在 `handlePlayerInput` 的 `TAIL` 检测 `packet.isJumping()`，转交 `RocketContraptionEntity.handlePassengerJump(player)`；点火校验、燃料扣除与倒计时都在火箭实体侧，发射由乘员跳跃触发，不要求玩家位于组装平台上方，Mixin 只做转发。

## ANTI-PATTERNS
- 改动 MC 区块生成行为时不同步检查 `ctnhastral.mixins.json` 条目与目标方法签名（`buildSurface` / `applyCarvers` 的 `@ModifyArg` 索引与描述符必须与当前映射一致）。
- 只改一个注入点而让月球群系源的状态（布局、地表群系、流体）与其它注入点漂移。
- 在 `ServerGamePacketListenerImplMixin` 内实现发射逻辑，而不是转发给 `RocketContraptionEntity`。
- 在 Mixin 中直接引用 `client/` 的类导致双端类加载失败。
- 在 `ctnhastral$surfaceBiomes` 里无条件替换 `BiomeManager`，绕过 `MoonBiomeSource` 门控影响其他维度。
- 在 `ChunkGeneratorMixin` 的 `applyBiomeDecoration` 注入中省去 `PlanetOres.isMoon` 判定，向其他维度写入月球矿脉。
- 在 `ProspectingMapWidgetMixin` 中改写区块内容或矿块状态；该 Mixin 只归一化扫描数组。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/mixin` 与 `src/main/resources/ctnhastral.mixins.json`。

## READ WHEN
- 补丁 Minecraft 的区块生成、地表规则、网络包处理或 GT 勘探地图行为。
- 调整月球地形布局、峡谷雕刻、流体分层或矿脉矿化的注入点。
- 调整玩家跳跃触发火箭发射的转发路径。

## SOURCE OF TRUTH
- `src/main/resources/ctnhastral.mixins.json` 与 `mixin/` 下的类（`mixin/minecraft/*`, `mixin/gtceu/ProspectingMapWidgetMixin.java`）。

## WORKFLOW
1. 对照当前加载的 MC / GTCEu 版本核对目标成员是否存在（`ChunkGenerator.createState` / `applyBiomeDecoration`、`NoiseBasedChunkGenerator.buildSurface` / `applyCarvers` / `<init>`、`ServerGamePacketListenerImpl.handlePlayerInput`、`ProspectingMapWidget.detectAndSendChanges` / `ProspectorMode.scan`）。
2. 跑 `:modules:CTNH-Astral:build`；Mixin 变更必须在 `runClient` 中运行验证，编译通过不代表注入成功。
