# CTNH-ASTRAL CLIENT DOMAIN

## OVERVIEW
Astral 的客户端启动、界面与渲染（12 个 Java 文件）：`ClientProxy`（客户端代理，继承 `CommonProxy`）、`RocketLaunchHud`（火箭发射 HUD）、`CelestialSelectionScreen`（星图目的地选择界面）、`RocketFuelScreen`（火箭燃料界面）、`MoonEffects`（星界维度星空与行星天空效果基类）、`AtmosphericPlanetEffects`（火星与金星的大气天空层）、`PlanetSkyRenderer`（行星天空渲染）、`OverworldPlanetSky`（主世界夜晚行星天空）、`SiliconCrystalColors`（硅晶方块位置着色）、`ClientEnvironmentTemperature`（服务端温度快照的客户端缓存）、`GradedOreProcessing`（EMI 插件，注册贫瘠 / 富集粗矿的 GT 矿石加工图与月球矿脉图入口）、`LunarVeinDiagram`（月球矿脉 EMI 图，按 `MoonVein` 注册 `GTOreVeinEmiCategory` 配方）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端代理与事件注册 | `client/ClientProxy.java` |
| 维度天空效果注册 | `client/ClientProxy.registerDimensionEffects` → `moon` / `astral_planet` / `astral_orbit` 注册 `MoonEffects`，`mars` / `venus` 注册 `AtmosphericPlanetEffects(false/true)` |
| `galaxy` 着色器 | `client/ClientProxy.registerShaders`, `ClientProxy.getGalaxyShader()`；资源 `assets/ctnhastral/shaders/core/galaxy.{json,fsh,vsh}` |
| 硅晶方块 / 物品着色 | `client/ClientProxy.registerSiliconBlockColors` / `registerSiliconItemColors`, `client/render/SiliconCrystalColors.color(x, y, z, saturation)` |
| 粗矿物品着色 | `client/ClientProxy.registerRawMetalColors`（`EventPriority.LOWEST`；`OreKind.COPPER` / `IRON` / `GOLD` 的 `POOR` 与 `RICH` 粗矿返回 `-1`） |
| 粗矿 EMI 加工图 | `client/emi/GradedOreProcessing.java`（`@EmiEntrypoint`；先调 `LunarVeinDiagram.register(registry)`，再为 `AstralOreItems.CUSTOM_GRADES` 的 `POOR` / `RICH` 各注册一个 `GTOreProcessingEmiCategory.CATEGORY` 配方） |
| 月球矿脉 EMI 图 | `client/emi/LunarVeinDiagram.java`（`register(EmiRegistry)` 把 `PlanetMiningTools.PROSPECTOR` 设为 `GTOreVeinEmiCategory.CATEGORY` 工作站，并为每个 `MoonVein` 注册一个 `ModularEmiRecipe<WidgetGroup>`） |
| 火箭 HUD | `client/RocketLaunchHud.java`；贴图 `assets/ctnhastral/textures/gui/rocket_booster.png` |
| 星图目的地选择界面 | `client/gui/screen/CelestialSelectionScreen.java`；贴图 `assets/ctnhastral/textures/gui/selection_cursor.png` 与 `textures/gui/celestialbodies/*.png` |
| 火箭燃料界面 | `client/gui/screen/RocketFuelScreen.java`（菜单 `common/menu/RocketFuelMenu.java`） |
| 维度天空渲染 | `client/render/MoonEffects.java`（`galaxy` 着色器星空球 + `PlanetSkyRenderer.render`） |
| 大气天空层 | `client/render/AtmosphericPlanetEffects.java`（火星 / 金星大气与太阳圆盘） |
| 行星天空渲染 | `client/render/PlanetSkyRenderer.java`；贴图 `assets/ctnhastral/textures/environment/planets/{earth,moon,mars,venus}.png`、`CREDITS.txt` |
| 主世界夜晚行星天空 | `client/render/OverworldPlanetSky.java`（`RenderLevelStageEvent` 的 `AFTER_SKY` 阶段） |
| 客户端温度快照 | `client/ClientEnvironmentTemperature.java` |

## CONVENTIONS
- `ClientProxy` 构造时先 `super()` 再执行 `MinecraftForge.EVENT_BUS.addListener(RocketLaunchHud::render)` 与 `addListener(OverworldPlanetSky::render)`，随后调用 `init()`（当前为空实现）；客户端钩子一律挂在这里。
- `ClientProxy.registerDimensionEffects` 为 `moon` / `astral_planet` / `astral_orbit` 注册 `MoonEffects`，为 `mars` / `venus` 分别注册 `new AtmosphericPlanetEffects(false)` / `new AtmosphericPlanetEffects(true)`；新增 Astral 维度时同步补这一处的 `event.register(...)`。
- `MoonEffects` 标注 `@OnlyIn(Dist.CLIENT)`，继承 `DimensionSpecialEffects`（`SkyType.NORMAL`），用 `ClientProxy.getGalaxyShader()` 绘制星空球（半径 512，48 stacks × 96 slices），并向着色器传入 `GameTime` 与 `CameraYawPitch` uniform；着色器为 `null` 时跳过绘制。星空球之后调用 `PlanetSkyRenderer.render(level, partialTick, poseStack)` 绘制当前天体系统的行星。不得从 common 构造路径触达。
- `MoonEffects` 的 `getBrightnessDependentFogColor` 返回 `Vec3.ZERO`、`isFoggyAt` 返回 `false`、`getSunriseColor` 返回 `null`——修改天空观感时这三个覆写要一起考虑；`AtmosphericPlanetEffects` 覆写 `getBrightnessDependentFogColor` 返回按亮度缩放的火星 / 金星雾色。
- `AtmosphericPlanetEffects` 继承 `MoonEffects`，构造参数 `venus` 切换色调与透明度：先调 `super.renderSky(...)` 绘制星空与行星，再用 `GameRenderer.getPositionColorShader` 绘制大气球壳（18 环 × 64 段）与太阳圆盘；金星大气常年不透明，火星在大气透明度上随昼夜变化。它只追加氛围层，不重复实现星空球或行星绘制。
- `PlanetSkyRenderer.render(...)` 以 `CACelestialBodies.get(level.dimension())` 作为观察天体，只绘制 `isPlanet()` 且与观察者同属太阳系 / 星辉行星系的天体；`overworld=true` 时跳过 `MOON`（原版天空已绘制月亮）并略过地平线以下的天体。`EARTH` / `MOON` / `MARS` / `VENUS` 使用 `textures/environment/planets/<id>.png` 的 4×3 立方体展开图，其余天体用 `CelestialDisplay.texture()`；视直径按 `radius()` 相对地球半径与距离缩放，光照来自 `SOL` 方向，月球上的 `EARTH` 固定在 Zenith 46° / Azimuth 32°；轨道时钟按 `ORBIT_TIME_DIVISOR = 5` 放慢，使地表天空比星图更慢。
- `OverworldPlanetSky.render(RenderLevelStageEvent)` 只在 `Stage.AFTER_SKY`、`Level.OVERWORLD` 且相机不处于流体中时生效，不透明度 = 夜晚星空亮度 × 天气晴朗度，调用 `FogRenderer.setupNoFog()` 后以 `overworld=true` 交给 `PlanetSkyRenderer.render(...)`。
- `ClientProxy` 的着色器回调把 `galaxy` 实例写进 `private static ShaderInstance galaxyShader`（Lombok `@Getter`），自定义着色器只走 `RegisterShadersEvent`，不要另建加载路径。
- 硅晶着色是位置连续函数：`SiliconCrystalColors.color(...)` 只用坐标与饱和度算 hue / strength，不读世界种子、方块实体或动画 tick；`IRIDESCENT_SILICON_CRYSTAL` 饱和度 `.78`、`SILICON_CRUST` `.30`、`SILICON_GRAVEL` `.40`，非 0 tint 层直接返回 `-1`。
- `RocketLaunchHud` 为工具类（私有构造 + 静态 `render`）：通过乘客链查找 `RocketContraptionEntity`，未组装或正在降落时直接返回；未发射时显示跳跃键发射提示与 `rocket_booster.png` 图标，并在下方一行显示按背包键打开燃料界面的提示；发射中在屏幕中央显示倒计时秒数，并在屏幕左侧按 `CASpaceConstants.ORBIT_ALTITUDE` 绘制高度进度条。文案用 `@Key/@EN/@CN` 注解的 `Lang` 字段声明，不硬编码字符串。
- `CelestialSelectionScreen` 只负责绘制与请求：按 `CelestialBody.position()` 逐级叠加父天体位置算出星图坐标并绘制轨道环，悬停显示名称提示，底部面板展示悬停 / 选中天体的名称、所需 Δv（`RocketPhysics.transferDeltaV` + `RocketPhysics.landingDeltaV` 向上取整）与推荐燃料等级、燃料需求 / 剩余或不可到达提示，本星球显示 `land_here`（返回本星球降落，不要求额外燃料）；左键只选中可旅行天体（`isTravelTarget()`），右下 `Travel` 按钮在服务端 `fuelCosts` 存在、非负且不超过 `availableFuel` 时启用，点击后进入 100 tick 的 `travelling` 等待态并发送 `C2STeleportToBodyPacket(selectedBody.id())`。`receive(...)` 只更新燃料 / 成本或按服务端 `completed` 关闭界面；目标校验、燃料扣除与传送全部在服务端 `CelestialTravelHandler`。`isPauseScreen()` 返回 `false`。
- `RocketFuelScreen` 继承 `AbstractContainerScreen<RocketFuelMenu>`，不使用 GUI 贴图，全部用 `GuiGraphics.fill` 绘制面板、槽位边框与左侧燃料液位计；高度比例取自 `RocketFuelMenu.getFuelAmount()` / `getFuelCapacity()`，液位颜色经 `GTMaterials.RocketFuel.getMaterialRGB()` 取得；标题、燃料量提示与操作提示来自 `RocketFuelMenu` / `RocketFuelScreen` 的 `@Key/@EN/@CN` `Lang` 字段。
- `ClientEnvironmentTemperature` 是唯一的客户端温度来源：`celsius(level, pos)` 在无快照时返回 `Float.NaN`（不以维度底数冒充当前温度），每 20 tick 重新请求一次，缓存超过 2048 条时清理 100 tick 前的读数；`receive(...)` 把服务端开尔文转摄氏度；切换世界或登出（`ClientPlayerNetworkEvent.LoggingOut`）时清空。
- `GradedOreProcessing` 以 `@EmiEntrypoint` 注册 EMI 插件：先调 `LunarVeinDiagram.register(registry)`，随后遍历 `AstralOreItems.materials()`（跳过 `MaterialFlags.NO_ORE_PROCESSING_TAB`），为 `POOR` / `RICH` 各生成一个 `ModularEmiRecipe<GTOreByProductWidget>`，配方 id 由 `material.getResourceLocation().withPrefix("/ore_processing/" + grade.getSerializedName() + "/")` 构造，分类 `GTOreProcessingEmiCategory.CATEGORY`，`supportsRecipeTree()` 返回 `false`；`GradedProducts` 继承 `GTOreByProduct`，输入槽 0 放 `AstralOreItems.raw(material, grade)`、输入槽 1 清空，输出槽 1 放 `AstralOreItems.crushed(material, grade)`、输出槽 0 与 2 清空，`hasDirectSmelt()` 返回 `false`。`ConfigHolder.INSTANCE.compat.hideOreProcessingDiagrams` 开启时绕过后续矿石加工图注册，`LunarVeinDiagram` 不受该开关影响。
- `LunarVeinDiagram` 以 `ModularEmiRecipe<WidgetGroup>` 注册到 `GTOreVeinEmiCategory.CATEGORY`：`register(EmiRegistry)` 为每个 `MoonVein` 注册一个配方（`getId()` 为 `CTNHAstral.id("/ore_vein_diagram/" + vein.id)`），`outputs` 收录每个脉内 `OreKind` 的 `TagPrefix.ORES` 物品、各品位粗矿与 `AstralOreBlocks.oreStack(kind, grade)` 矿块（`poorOnly()` 脉只收 `POOR` / `NORMAL` 粗矿与 `POOR` 矿块）；图内按 `mineralWeight(i)` 显示矿物占比，按 `inLavaTube()` / `allowsShallow()` 标注范围（`emi.ctnhastral.vein.tube` / `both` / `deep`）与基岩标记（`emi.ctnhastral.vein.bedrock` / `deep_bedrock`），月球图标取自 `textures/environment/planets/moon.png`，`supportsRecipeTree()` 返回 `false`。
- `ClientProxy.registerRawMetalColors` 监听 `RegisterColorHandlersEvent.Item` 且优先级 `LOWEST`，为 `OreKind.COPPER` / `IRON` / `GOLD` 的 `POOR` 与 `RICH` 粗矿物品注册恒返回 `-1` 的层着色，保留 vanilla 金属粗矿纹理自带的颜色，不叠加金属着色层。

## ANTI-PATTERNS
- 让仅客户端的类可从 common 路径触达。
- 在 `MoonEffects` 里硬编码单个维度的天空逻辑；维度效果通过 `ClientProxy.registerDimensionEffects` 绑定。
- 在 `AtmosphericPlanetEffects` 或 `OverworldPlanetSky` 里重复实现星空球 / 行星绘制，绕过 `MoonEffects` 与 `PlanetSkyRenderer`。
- 在 HUD 或星图界面直接持有服务端状态或自行发新网络包——数据一律走既有 packet 记录与 `RocketContraptionEntity` 的同步字段。
- 在星图界面按 `CelestialBody.tier()` 自行判定目的地可达性；可达性来自服务端 `S2COpenCelestialScreenPacket` 的 `fuelCosts` 与 `availableFuel`。
- 在客户端用维度基准温度兜底展示；无快照时必须返回 `NaN` 并触发重新请求。
- 给硅晶着色引入随机数或 `Math.random()` 之类按帧变化的输入，破坏相邻面的连续光谱。
- 在 `GradedOreProcessing` 里调整 GT `GTOreByProduct` 的槽位顺序或直接改 `itemInputs` / `itemOutputs` 以外的字段；下游机器与副产品显示依赖 GT 的固定槽位顺序，只在 `GradedProducts` 构造器里替换输入 / 输出槽。
- 给 `COPPER` / `IRON` / `GOLD` 的粗矿物品叠加金属着色层，或改写它们的 vanilla 纹理。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/client` 及其子包。

## READ WHEN
- 修改 Astral 维度天空效果、`galaxy` 着色器、火箭 HUD、星图界面、火箭燃料界面或客户端渲染。
- 调整行星天空渲染（`PlanetSkyRenderer` / `OverworldPlanetSky`）或大气层（`AtmosphericPlanetEffects`）。
- 新增客户端事件监听、渲染层或颜色处理器。
- 修改粗矿 EMI 加工图、月球矿脉 EMI 图、粗矿物品着色或 EMI 插件注册。

## SOURCE OF TRUTH
- `client/` 下的类，以及 `CTNHAstral` 里 `DistExecutor.unsafeRunForDist` 的代理选择。
- 粗矿 EMI 插件与粗矿着色：`client/emi/GradedOreProcessing.java`, `client/emi/LunarVeinDiagram.java`, `client/ClientProxy.java`。
- 行星天空贴图与许可：`src/main/resources/assets/ctnhastral/textures/environment/planets/`、`src/main/resources/licenses/galacticraft-sky.txt`。

## WORKFLOW
1. 先确认客户端代理接线在 `CTNHAstral` 的 `DistExecutor.unsafeRunForDist` 路径上。
2. 新增维度时同时补 `ClientProxy.registerDimensionEffects` 与 `ClientProxy` 的渲染接线。
3. 跑 `:modules:CTNH-Astral:build`；渲染 / Sky / HUD / 界面变更需进 `runClient` 实际观察。
