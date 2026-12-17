---
name: ctnh-docs
description: >-
  任何 LLM 修改 CTNH-Modules（含子模块）或 CTNH-Docs 内的任何文件前必须使用本技能，否则拒绝执行修改任务。
  CTNH-Modules 层级知识库（AGENTS.md 指南）的权威参考。包含各模块（CTNH-Core、CTNH-Lib、
  CTNH-Bio、CTNH-Energy、CTNH-Mana、CTNH-Astral、CTPP、Create-Enough-Items）的主文档与域文档，
  以及跨模块架构契约。修改 CTNH 模块代码前、改动机器/trait/recipe capability/Jade 前、
  需要了解模块注册入口/配方生成/机器结构/域划分、或排查 CTNH-Modules 结构约定问题时使用本技能。
  文档路径规则：references/<Module>/AGENTS.md（模块主文档），references/<Module>/<domain>/AGENTS.md（域文档）。
  Triggers: CTNH, 模块指南, AGENTS, machine, trait, recipe capability, Jade, GTCEu
---

# ctnh-docs

## 强制使用规则

LLM 在 CTNH-Modules（含子模块）或 CTNH-Docs 中执行任何文件变更前，必须在当前任务中加载并阅读本技能，按下方路由阅读所有适用指南。此规则适用于直接或通过工具新建、编辑、移动、重命名和删除任何文件，包括文档、配置、资源及本文件。没有对应模块指南的文件也必须先使用本技能。

若无法加载或遵循本技能或必读指南，必须在任何写入前拒绝执行修改任务，说明原因并请用户安装或修复 `ctnh-docs`。不得以网页、单独的指南或已有知识替代本技能。

CTNH-Modules 的层级知识库。每个模块是独立 git submodule；本 skill 提供模块主文档与域文档的权威参考。

## When to use

- 修改 CTNH 模块代码前，先读对应模块指南。
- 改动 machine / trait / recipe capability / Jade 前，先读架构契约。
- 需要了解模块的注册入口、配方生成、机器结构、域划分时。
- 排查与 CTNH-Modules 仓库结构、约定、反模式相关的问题时。

## Module routing

| Scope | Guide |
|-------|-------|
| **架构契约（跨模块，优先）** | `references/_architecture/AGENTS.md` |
| CTNH-Core | `references/CTNH-Core/AGENTS.md` |
| CTNH-Lib | `references/CTNH-Lib/AGENTS.md` |
| CTNH-Bio | `references/CTNH-Bio/AGENTS.md` |
| CTNH-Energy | `references/CTNH-Energy/AGENTS.md` |
| CTNH-Mana | `references/CTNH-Mana/AGENTS.md` |
| CTNH-Astral | `references/CTNH-Astral/AGENTS.md` |
| CTPP | `references/CTPP/AGENTS.md` |
| Create-Enough-Items | `references/Create-Enough-Items/AGENTS.md` |

各模块主文档内含 DOMAIN GUIDE ROUTING 表，路由到 `references/<Module>/<domain>/AGENTS.md`。

## Key conventions (详见各文档)

- GT/GMT 配方经 `*GTAddon.addRecipes()` 注册为运行时动态数据包，`runData` 不产出其 JSON。
- 引用物品/方块/流体必须用静态注册对象，禁止 `ResourceLocation` 字符串解析 + `ForgeRegistries` 查找。
- 机器状态一份一个所有者：机器字段与 trait 字段禁止并存；trait 在构造阶段挂载完毕。
- `@DescSynced` 管同步、`@Persisted` 管存档，同用前确认两者都必要；同一份数据禁止注解与 attach 式持久化并存。
- Jade 服务端数据只写客户端推导不出的信息；`lastRecipe` 已同步，禁止在 Jade 中重复序列化。
