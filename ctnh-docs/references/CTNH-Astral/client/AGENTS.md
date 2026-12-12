# CTNH-ASTRAL CLIENT DOMAIN

## OVERVIEW
Astral 的客户端启动与渲染（9 个 Java 文件）：`ClientProxy`（客户端代理，继承 `CommonProxy`）、`RocketLaunchHud`（火箭发射 HUD）、`CelestialSelectionScreen`（星图选点界面）、`MoonEffects`（五个 Astral 维度的天空效果：`galaxy` 星空球 + 行星层）、`PlanetSkyRenderer`（地表行星绘制：位置 / 视直径 / 光照 / 立方体展开贴图）、`AtmosphericPlanetEffects`（`MoonEffects` 的大气罩与太阳圆盘子类）、`OverworldPlanetSky`（主世界 `AFTER_SKY` 行星层入口）、`SiliconCrystalColors`（硅晶方块位置着色）、`ClientEnvironmentTemperature`（服务端温度快照的客户端缓存）。

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端代理与事件注册 | `client/ClientProxy.java` |
| 维度天空效果注册 | `client/ClientProxy.registerDimensionEffects` → `moon`, `mars`, `venus`, `astral_planet`, `astral_orbit`（五个 id 均为 `new MoonEffects()`） |
| `galaxy` 着色器 | `client/ClientProxy.registerShaders`, `ClientProxy.getGalaxyShader()`；资源 `assets/ctnhastral/shaders/core/galaxy.{json,fsh,vsh}` |
| 硅晶方块 / 物品着色 | `client/ClientProxy.registerSiliconBlockColors` / `registerSiliconItemColors`, `client/render/SiliconCrystalColors.color(x, y, z, saturation)` |
| 火箭 HUD | `client/RocketLaunchHud.java`；贴图 `assets/ctnhastral/textures/gui/rocket_booster.png` |
| 星图选点界面 | `client/gui/screen/CelestialSelectionScreen.java`；贴图 `assets/ctnhastral/textures/gui/selection_cursor.png` 与 `textures/gui/celestialbodies/*.png` |
| 维度天空基类（星空球） | `client/render/MoonEffects.java` |
| 行星位置 / 视直径 / 光照 | `client/render/PlanetSkyRenderer.java`（`render(...)`、`apparentDiameter`、`drawPlanet`、`vertex`） |
| 行星立方体展开贴图 | `assets/ctnhastral/textures/environment/planets/{earth,moon,mars,venus}.png` + 同目录 `CREDITS.txt` |
| 大气罩 / 太阳圆盘 | `client/render/AtmosphericPlanetEffects.java` |
| 主世界夜空行星层 | `client/render/OverworldPlanetSky.java` |
| 客户端温度快照 | `client/ClientEnvironmentTemperature.java` |

## CONVENTIONS
- `ClientProxy` 构造时先 `super()` 再执行 `MinecraftForge.EVENT_BUS.addListener(RocketLaunchHud::render)`，随后调用 `init()`（当前为空实现）；客户端钩子一律挂在这里。
- `ClientProxy` 为 `moon` / `mars` / `venus` / `astral_planet` / `astral_orbit` 五个维度效果 id 各注册一个 `new MoonEffects()`；新增 Astral 维度时同步补这一处的 `event.register(...)`。`AtmosphericPlanetEffects` 没有任何实例化点，接入金星 / 火星大气罩时在 `registerDimensionEffects` 里换成 `new AtmosphericPlanetEffects(true)` / `new AtmosphericPlanetEffects(false)`。
- `MoonEffects` 标注 `@OnlyIn(Dist.CLIENT)`，继承 `DimensionSpecialEffects`（`SkyType.NORMAL`），用 `ClientProxy.getGalaxyShader()` 绘制星空球（半径 512，48 stacks × 96 slices），并向着色器传入 `GameTime` 与 `CameraYawPitch` uniform；着色器为 `null` 时跳过绘制。`renderSky` 末尾调用 `PlanetSkyRenderer.render(level, partialTick, poseStack)` 叠加行星层。不得从 common 构造路径触达。
- `MoonEffects` 的 `getBrightnessDependentFogColor` 返回 `Vec3.ZERO`、`isFoggyAt` 返回 `false`、`getSunriseColor` 返回 `null`——修改天空观感时这三个覆写要一起考虑。
- `PlanetSkyRenderer` 的观察者是 `CACelestialBodies.get(level.dimension())`，取不到直接返回；只绘制 `CelestialBodyType.PLANET` 天体（`ASTRAL_ORBIT` 是 `SATELLITE`，只参与 `isAstralSystem(...)` 的系统归属判定），跳过观察者自身。`isAstralSystem(...)` 把 `ASTRAL_PLANET` / `ASTRAL_ORBIT` 与太阳系天体分成两套，互相不可见。
- `PlanetSkyRenderer` 的距离口径：绘制半径 `SKY_DISTANCE = 100`，轨道时钟按 `ORBIT_TIME_DIVISOR = 5` 放慢（星图轨道快，地表天空慢 5 倍），天体位置由 `CelestialBody.position()` 逐级叠加 `parent()` 得到。
- `PlanetSkyRenderer.apparentDiameter(...)`：基准 3.5°（参考距离 75）；月球看地球固定 16°；观察者的父天体即被观察天体时基准 48°、参考距离取 `observer.position().distance()`；再乘 `radius / EARTH_RADIUS`（`6.371e6`）与 `sqrt(referenceDistance / distance)`。视直径因此直接吃 `CelestialBody.radius()`，单位必须是米。
- `PlanetSkyRenderer.drawPlanet(...)` 只为 `EARTH` / `MOON` / `MARS` / `VENUS` 拼 `textures/environment/planets/<body id>.png` 的立方体展开网（4 列 × 3 行、每面 32px，UV 在面内缩半像素防串色），其余天体用 `display().texture()`；亮度为 `0.16 + 0.84 × max(0, 法线·太阳方向)`，自转按 `(gameTime % 24000) / 24000` 转一圈，背面按 `transform(spin, normal).dot(center) >= -halfSize` 剔除。月球天空中的地球固定在 zenith 46°、azimuth 32°。
- `PlanetSkyRenderer` 的主世界模式（`overworld = true`）跳过 `MOON`（原版天空自带）、只画地平线以上（`direction.y > 0`），并按 `min(1, direction.y / 0.12)` 做地平线淡出。
- `OverworldPlanetSky.render(RenderLevelStageEvent)` 只处理 `Stage.AFTER_SKY`：限定 `Level.OVERWORLD`、相机不在流体中、且不处于旁观 / 实体方块遮挡状态；不透明度为 `clamp(starBrightness × 2, 0, 1) × (1 - rain) × (1 - thunder)`，≤ `0.001` 直接返回；绘制前 `FogRenderer.setupNoFog()`，地形 pass 会在 `AFTER_SKY` 之后重设自己的雾。**当前没有监听器注册它**（`ClientProxy` 只挂了 `RocketLaunchHud::render`），要生效须在 `ClientProxy` 里 `MinecraftForge.EVENT_BUS.addListener(OverworldPlanetSky::render)`。
- `AtmosphericPlanetEffects` 先 `super.renderSky(...)` 再叠大气罩（18 环 × 64 段球壳，半径 150）与太阳圆盘（4 层叠加圆盘）；`venus = true` 用金星配色且夜面近乎不透明，`false` 用火星配色并在日落后透出星空；`getBrightnessDependentFogColor` 同样按 `venus` 分支。
- `ClientProxy` 的着色器回调把 `galaxy` 实例写进 `private static ShaderInstance galaxyShader`（Lombok `@Getter`），自定义着色器只走 `RegisterShadersEvent`，不要另建加载路径。
- 硅晶着色是位置连续函数：`SiliconCrystalColors.color(...)` 只用坐标与饱和度算 hue / strength，不读世界种子、方块实体或动画 tick；`IRIDESCENT_SILICON_CRYSTAL` 饱和度 `.78`、`SILICON_CRUST` `.30`、`SILICON_GRAVEL` `.40`，非 0 tint 层直接返回 `-1`。
- `RocketLaunchHud` 为工具类（私有构造 + 静态 `render`）：通过乘客链查找 `RocketContraptionEntity`，未组装或正在降落时直接返回；未发射时显示跳跃键提示与 `rocket_booster.png` 图标，发射中在屏幕中央显示倒计时秒数，并在屏幕左侧按 `CASpaceConstants.ORBIT_ALTITUDE` 绘制高度进度条。文案用 `@Key/@EN/@CN` 注解的 `Lang` 字段声明，不硬编码字符串。
- `CelestialSelectionScreen` 只负责绘制与请求：按 `CelestialBody.position()` 逐级叠加父天体位置算出星图坐标，悬停显示名称提示，左键可选中天体时发 `C2STeleportToBodyPacket` 并关屏；目标校验、tier 判定与传送全部在服务端 `CelestialTravelHandler`。`isPauseScreen()` 返回 `false`。
- `ClientEnvironmentTemperature` 是唯一的客户端温度来源：`celsius(level, pos)` 在无快照时返回 `Float.NaN`（不以维度底数冒充当前温度），每 20 tick 重新请求一次，缓存超过 2048 条时清理 100 tick 前的读数；`receive(...)` 把服务端开尔文转摄氏度；切换世界或登出（`ClientPlayerNetworkEvent.LoggingOut`）时清空。

## ANTI-PATTERNS
- 让仅客户端的类可从 common 路径触达。
- 在 `MoonEffects` 里硬编码单个维度的天空逻辑；维度效果通过 `ClientProxy.registerDimensionEffects` 绑定，配色差异走 `AtmosphericPlanetEffects` 的 `venus` 开关。
- 绕开 `PlanetSkyRenderer` 另算行星位置、视直径或光照；这三项只在 `PlanetSkyRenderer` 内维护。
- 在 `OverworldPlanetSky.render` 里省掉 `FogRenderer.setupNoFog()`，让天空几何吃地形距离雾。
- 假定 `OverworldPlanetSky` / `AtmosphericPlanetEffects` 会自动生效：两者没有注册点，需在 `ClientProxy` 显式挂监听器与 `event.register(...)`。
- 在 HUD 或星图界面直接持有服务端状态或自行发新网络包——数据一律走既有 packet 记录与 `RocketContraptionEntity` 的同步字段。
- 在客户端用维度基准温度兜底展示；无快照时必须返回 `NaN` 并触发重新请求。
- 给硅晶着色引入随机数或 `Math.random()` 之类按帧变化的输入，破坏相邻面的连续光谱。

## SCOPE
适用于 `src/main/java/com/ctnh/ctnhastral/client` 及其子包。

## READ WHEN
- 修改 Astral 维度天空效果、行星天空、`galaxy` 着色器、火箭 HUD、星图界面或客户端渲染。
- 新增客户端事件监听、渲染层或颜色处理器。
- 调整行星视直径、立方体展开贴图或大气罩配色。

## SOURCE OF TRUTH
- `client/` 下的类，以及 `CTNHAstral` 里 `DistExecutor.unsafeRunForDist` 的代理选择。
- 行星天空：`client/render/{PlanetSkyRenderer, MoonEffects, AtmosphericPlanetEffects, OverworldPlanetSky}.java`；天体数据来自 `common/universe/CACelestialBodies.java`。
- 行星贴图与许可：`src/main/resources/assets/ctnhastral/textures/environment/planets/`（含 `CREDITS.txt`）、`src/main/resources/licenses/galacticraft-sky.txt`。

## WORKFLOW
1. 先确认客户端代理接线在 `CTNHAstral` 的 `DistExecutor.unsafeRunForDist` 路径上。
2. 新增维度时同时补 `ClientProxy.registerDimensionEffects` 与 `ClientProxy` 的渲染接线。
3. 改行星天空时同步核对 `CelestialBody.radius()` 数值与贴图面尺寸（32px 面、4 × 3 网格）。
4. 跑 `:modules:CTNH-Astral:build`；渲染 / Sky / HUD 变更需进 `runClient` 实际观察。
