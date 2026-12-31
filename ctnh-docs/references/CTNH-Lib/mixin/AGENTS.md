# CTNH-LIB MIXIN DOMAIN

## OVERVIEW
面向 GTM、`RecipeManager`、GT 物料危害与 Create Ponder 的字节码补丁（8 个 Java 文件）。配置 `src/main/resources/ctnhlib.mixins.json`。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| GT 物料辐射接管 | `GTInventoryHazardMixin.java`：`@Mixin(value = ForgeCommonEventListener.class, remap = false)`，`@Redirect` 拦 `tickPlayerInventoryHazards` 内的 `IMedicalConditionTracker.progressRelatedCondition(Material)`，`RadiationTakeover.suppresses(material)` 为真时跳过，其余材料照常调用 |
| 数据包配方剔除 | `RecipeManagerApplyMixin.java`：`@Mixin(value = RecipeManager.class, priority = 1100)`、`@Inject(method = "apply*", at = @At("HEAD"))`、`map.keySet().removeIf(...)` + `RemoveFilter.matches` |
| 静态过滤表清理 | `GTRecipesMixin.java`：`@Mixin(value = GTRecipes.class, remap = false)`，在 `recipeRemoval` HEAD 调 `DataFilterPack.FILTERED.clear()` |
| 机器构建器 lang 注入 | `MachineBuilderMixin.java`：`@Redirect` 拦 `MachineBuilder.register()` 内的 `BlockBuilder.register()`，实例实现 `ICNBuilder` 且 `getCNLangValue()` 非空时用 `ProviderTypes.CNLANG` 写入 descriptionId |
| TMRV 配方 id 保留 | `TMRVMixin.java`：`@Redirect` 拦 `RecipeManager.Category.Recipe.getID` 内的 `ResourceLocation.fromNamespaceAndPath`，返回 `@Shadow` 的 `getOriginalID()` |
| 思索 UI 详情按钮与导出屏接线 | `PonderUIMixin.java`：`@Mixin(PonderUI.class)`，在 `init`（RETURN）/ `renderWindow`（HEAD + RETURN）/ `mouseClicked`（HEAD，cancellable）/ `tick`（HEAD，cancellable；另有 RETURN）/ `getPartialTicks`（HEAD，cancellable）注入，委托 `PonderUiButtons`；`@Shadow(remap = false) userViewMode` 在实例为 `PonderExportScreen` 时被 `init` 置 true 并跳过 `PonderUiButtons.attach`；`renderWindow` 与静态 `getPartialTicks` 带 `remap = false`，MC 侧方法不标；`MachineUiInteraction.enabled()` 时取消 `tick`、让 `getPartialTicks` 返回 `PonderUI.ponderPartialTicksPaused` 冻结场景，导出屏下 `getPartialTicks` 返回 `PonderExportScreen.exportPartialTick()` |
| 思索场景指令表访问 | `ponder/PonderSceneAccessor.java`：`@Mixin(value = PonderScene.class, remap = false)` 访问器接口，`@Accessor("activeSchedule")` 暴露 `ctnhlib$activeSchedule()`，供 `PonderExportScreen` 判断指令全部跑完后的结尾帧 |
| Ponder tag 条目折叠与轮播 | `ponder/PonderTagScreenMixin.java`：`@Mixin(PonderTagScreen.class)`；`init` 上 `@ModifyExpressionValue` 拦 `TagRegistryAccess.getItems(PonderTag)` → `PonderTagItemGroups.collapse(tag, entries, variants)`，两个 `@WrapOperation` 拦 `PonderButton.showing(ItemStack)` / `withCallback(BiConsumer)`（`ordinal = 0`）→ 生成 `CyclingPonderButton` 并按当前显示物品开 `PonderUI`；`renderWindow` HEAD 按 `CyclingPonderButton.currentCycleStep()` 每 1000 ms 刷新一轮，悬停按钮跳过 |
| 注册与 refmap | `ctnhlib.mixins.json`：`package = tech.vixhentx.mcmod.ctnhlib.mixin`、`compatibilityLevel = JAVA_8`、`injectors.defaultRequire = 1`、`overwrites.requireAnnotations = true`；`mixins=[GTInventoryHazardMixin, GTRecipesMixin, MachineBuilderMixin, RecipeManagerApplyMixin, TMRVMixin]`（5 个），`client=[PonderUIMixin, ponder.PonderSceneAccessor, ponder.PonderTagScreenMixin]`（3 个）；`refmap` 指向构建期按 mod id 生成的映射表，源码树内不存放该文件 |

## CONVENTIONS
- 新增 mixin 类必须登记到 `ctnhlib.mixins.json` 的 `mixins`（客户端专用进 `client`）数组，否则不会加载。
- 顺序敏感时显式写 `priority`（`RecipeManagerApplyMixin` = 1100）。
- mixin 只读 Lib 自身状态（`RecipeRemovalHelper.getFilters()`、`DataFilterPack.FILTERED`、`RadiationTakeover.suppresses` / `isActive`），不引用任何功能模块。
- `GTInventoryHazardMixin` 只重定向单次 `progressRelatedCondition(material)` 调用：被 `RadiationTakeover.suppresses(material)` 判为已接管的材料跳过，其余材料（石棉 / 砷 / 二氧化硅等粉尘危害）继续走 GT 路径；`tracker.tick()` 与 PPE 耐久损耗不受影响。开关为 `RadiationConfig#takeoverGtHazards`（`ctnhlib_radiation.yaml` 的 `radiation.features.takeoverGtHazards`）。
- 过滤器列表为空时提前 return（`RecipeManagerApplyMixin`）。
- 目标类在 GTCEu、Create 等非 MC 包下时标 `remap = false`：`GTRecipesMixin` / `GTInventoryHazardMixin` / `MachineBuilderMixin` / `TMRVMixin` 打在 `@Mixin` 上；`PonderUIMixin` 逐方法打在 `renderWindow` / `getPartialTicks` 上，MC 侧的 `init` / `mouseClicked` / `tick` 不标；`ponder/PonderSceneAccessor` 在 `@Mixin(value = PonderScene.class, remap = false)` 上标。
- 客户端 mixin 登记到 `client` 数组，且只委托 Lib 客户端类（`PonderUIMixin` → `PonderUiButtons` / `MachineUiInteraction` / `PonderExportScreen.exportPartialTick()`；`ponder/PonderSceneAccessor` 是 `PonderScene` 的访问器接口；`ponder/PonderTagScreenMixin` → `PonderTagItemGroups` / `CyclingPonderButton`），不直接引用功能模块。
- Ponder 目标类（`PonderTagScreen` / `PonderButton` / `TagRegistryAccess` / `PonderScene`）非 MC 包：`@Shadow`、`@Inject` 标 `remap = false`；`@WrapOperation` / `@ModifyExpressionValue` 的 `@At` 写全限定方法签名并带 `remap = false`。

## ANTI-PATTERNS
- 加了 mixin `.java` 却不登记 `ctnhlib.mixins.json`。
- 在 mixin 里解析配方内容；这里只剔 map 键，解析留给 `RecipeManager`。
- 在这里处理动态 GT 配方。
- 在 mixin 内直接引用功能模块的类，破坏 Lib 的独立性。
- 在 `GTInventoryHazardMixin` 里取消整个 `tickPlayerInventoryHazards`；只跳过 `RadiationTakeover.suppresses(material)` 的材料，其余调用照常转发。

## SCOPE
仅 Lib 自有的 bytecode 补丁。不放游戏逻辑。

## READ WHEN
- 新增或修改任何 `ctnhlib` mixin 与 `ctnhlib.mixins.json`。

## SOURCE OF TRUTH
- `tech.vixhentx.mcmod.ctnhlib.mixin` 源代码与 `src/main/resources/ctnhlib.mixins.json`。

## WORKFLOW
1. 加类 → 在 `ctnhlib.mixins.json` 登记 → 确认注入点（HEAD / Redirect 目标签名）与委托逻辑。
2. 跑 `:modules:CTNH-Lib:build`，进游戏验证注入未失败（`defaultRequire: 1`）。
