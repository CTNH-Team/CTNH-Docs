# CTNH-ENERGY CLIENT DOMAIN

## OVERVIEW
CTNH-Energy 的客户端侧（20 个 Java 文件）：AE2 原生方块与部件的 Ponder 思索场景、思索 tag 与线缆族条目分组、思索场景适配器、EU 键渲染，以及菜单/界面与物品属性注册。

## STRUCTURE
```
client/
├─ ClientProxy.java              # 客户端代理：菜单界面、EU 键渲染、Ponder 插件、物品属性
├─ render/                       # EUKeyRenderHandler
└─ ponder/
   ├─ CTNHEnergyPonderPlugin.java, CTNHEnergyPonderSceneBuilder.java,
   │  CTNHEnergyPonderScenes.java, CTNHEnergyPonderTags.java
   └─ ae2/                       # 14 个场景
                                  # AnnihilationPlane, BuddingQuartz, Cable, Controller,
                                  # CraftingProcessUnit, CraftingSystem, FormationPlane,
                                  # ImportExportBus, Interface, IOPort, MolecularAssembler,
                                  # PatternProvider, QuantumNetworkBridge, StorageBus
```

## WHERE TO LOOK
| Concern | Location |
|---------|----------|
| 客户端代理与注册 | `client/ClientProxy`（`InitScreens.register` 注册 `QuantumComputerScreen`；`AEKeyRendering.register` 注册 `EUKeyRenderHandler`；`PonderIndex.addPlugin`；`ItemProperties.register` 注册 `cell_content` / `voltage` 属性） |
| Ponder 插件 | `client/ponder/CTNHEnergyPonderPlugin` |
| Ponder 场景注册 | `client/ponder/CTNHEnergyPonderScenes`（`forComponents` + `addStoryBoard`，全部挂 `AEOriginal`） |
| Ponder tag 与线缆成员 | `client/ponder/CTNHEnergyPonderTags`（tag `AEOriginal` = `ctnhenergy:ae_original`；`cableComponents()` 合并线缆部件 ID 与 `ae2:` 线缆物品 tag） |
| 线缆族条目分组 | `CTNHEnergyPonderTags.register` 内 `PonderTagItemGroups.addGroup(AEOriginal, items)`：5 个 `AEParts` 线缆族 × `AEColor.values()`，`AEColor.TRANSPARENT` 排首 |
| 线缆变体轮播按钮 | CTNH-Lib `CyclingPonderButton`（`tech.vixhentx.mcmod.ctnhlib.client.ponder.CyclingPonderButton`），由 `tech.vixhentx.mcmod.ctnhlib.mixin.ponder.PonderTagScreenMixin` 把同组条目的 `PonderButton` 换成它 |
| AE2 思索场景 | `client/ponder/ae2/`（14 个场景类；石英母岩为 `BuddingQuartz` 的 `obtain` / `grow`） |
| Ponder 场景适配器 | `client/ponder/CTNHEnergyPonderSceneBuilder`（继承 CTNH-Lib `CTNHPonderSceneBuilder`） |
| AE2 线缆可视化辅助 | CTNH-Lib `tech.vixhentx.mcmod.ctnhlib.client.ponder.AE2CablePonderHelper`（维护 AE2 可连接方块白名单与线缆连接视觉；构造器与 `connectAllVisibleCableBuses` / `connectVisibleCableBuses` 以 CTNH-Lib `CTNHPonderSceneBuilder` 为参数类型，接收场景构造的 `CTNHEnergyPonderSceneBuilder`） |
| EU 键渲染 | `client/render/EUKeyRenderHandler` |

## CONVENTIONS
- 场景文案用 `scene.title(..., en, cn)` / `scene.showText(..., en, cn)` 双语直接内联在场景类里；datagen 时由 `CTNHEnergyPonderSceneBuilder.registerLang` 经 `REGISTRATE.genLang(key, en, cn)` 产出 lang 条目（仅 `GTCEu.isDataGen()` 时写入）。
- Ponder 插件注册在 `ClientProxy.onClientSetup`；思索 lang 抽取在 `common/CommonProxy.gatherData()` 调 CTNH-Lib `CTNHPonderLang.init(new CTNHEnergyPonderPlugin())`。
- AE2 线缆可视化辅助统一使用 CTNH-Lib `tech.vixhentx.mcmod.ctnhlib.client.ponder.AE2CablePonderHelper` 维护 AE2 可连接方块白名单与线缆连接视觉；本模块场景直接构造使用，不复制其实现。
- 线缆场景与 tag 成员统一由 `CTNHEnergyPonderTags.cableComponents()` 提供：显式 `AEPartIds.CABLE_GLASS` / `CABLE_COVERED` / `CABLE_DENSE_COVERED` / `CABLE_SMART` / `CABLE_DENSE_SMART` 的 `values()` 与 `ae2:` 物品 tag（`glass_cable` / `covered_cable` / `covered_dense_cable` / `smart_cable` / `smart_dense_cable`）经 CTNH-Lib `CTNHPonderItemTags.components` 合并；`GTCEu.isDataGen()` 为真时只取显式部件 ID，tag 成员在客户端 tag 同步后解析。
- tag 界面把同一线缆族的各颜色折叠成一个条目，条目组由 `PonderTagItemGroups.addGroup(AEOriginal, items)` 声明；组内首个可展示物品作主条目，其余进入变体轮播，颜色序以 `AEColor.TRANSPARENT` 起首。

## ANTI-PATTERNS
- 把 Energy 的 Ponder 场景 / tag / 插件搬到 CTNH-Lib（它们是 Energy 专属），或在 `client/` 内复制 CTNH-Lib `AE2CablePonderHelper` 的线缆连接逻辑。
- 在场景类里硬编码单语文本，或在非 datagen 路径调用 `genLang`。
- 逐个遍历 `AEPartIds.CABLE_*` 的 `values()` 组装线缆场景或 tag 成员而绕过 `cableComponents()`，`ae2:` 线缆 tag 的成员会进不了思索。
- 在 `client/` 内做注册表声明（应走 `registry/`）。

## SCOPE
`modules/CTNH-Energy/src/main/java/tech/luckyblock/mcmod/ctnhenergy/client/` 及其子包。

## READ WHEN
- 新增或修改 Energy 的 Ponder 场景、tag、双语文案
- 修改客户端菜单界面注册、EU 键渲染或物品属性

## SOURCE OF TRUTH
`client/ponder/CTNHEnergyPonderPlugin` 与 `client/ClientProxy` 的注册顺序；场景实现以 `client/ponder/ae2/` 为准。

## WORKFLOW
1. 先读 CTNH-Lib 的共享 Ponder 指南 `references/CTNH-Lib/client/AGENTS.md`。
2. 在 `CTNHEnergyPonderScenes` / `CTNHEnergyPonderTags` 中登记场景与 tag，场景实现放 `client/ponder/ae2/`；线缆成员统一走 `cableComponents()`。
3. 文案改动后跑 `:modules:CTNH-Energy:runData` 刷新 lang，再 `:modules:CTNH-Energy:build`。
