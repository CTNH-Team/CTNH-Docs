# CTNH Ponder 离线预览

**直接双击 `preview.cmd`**。首次构建需要 Python（本机 3.13.14）、pip 和 npm 安装解析器及前端依赖，后续可断网重建。生成的 `exports/ctnh.html` 可独立打开或分享，不需要 Minecraft、JDK、Gradle、服务器或联网。修改 Java / NBT 后重新运行即可。输出和依赖目录不提交。

在本目录手动构建：

```powershell
python -m pip install --target .deps tree-sitter==0.27.0 tree-sitter-java==0.23.5
npm install --prefix .deps three@0.160.1 lucide@0.468.0 --no-audit --no-fund
python -B -X utf8 preview.py
python -B -X utf8 preview.py --scene coke_oven -o exports/coke.html
python -B -X utf8 preview.py --modules C:\Git\CTNH\CTNH-Modules\modules
```

`--scene` 按 ID、模块、标题、注册路径或 Java 方法做子串筛选。页面初始停在一段讲解上；双左箭头从零播放，左右方向键逐 tick，空格播放/暂停，拖动旋转、滚轮缩放、悬停查看方块，图层按钮切换原始结构。地址末尾可加 `#coke_oven_building` 直接定位。

`preview.py` 读取 `*PonderScenes` 中的方法引用与对应 NBT，复用 `scripts/build_storyboard_nbt.py`。`story.py` 解释 Java AST 的有限子集，使用源码内嵌双语文本，不执行 Java。页面将场景事件按 20 tick/s 在 Three.js 中重放。支持常用选区、显隐、替换、文字、指向、轮廓、镜头转动、独立选区移动和旋转。贴图从本地模块、工作区 assets 和已有 Gradle 缓存读取。缺失贴图时使用示意材质。浏览器需开启 WebGL。

**不是像素级复刻。** 视野自动适配结构，方块使用简化几何，部分材质和注册 ID 通过命名推断。动态机器 UI、工具格、点击提示只是示意，未运行游戏的配方、粒子、实体或方块实体逻辑。复杂 Java 控制流、外部助手和动态注册可能漏算。右上角信息按钮列出已识别的缺失贴图和未还原调用，不能保证发现所有差异。

验证：`python -B -m unittest discover`。在完整构建后，另装 Playwright 并使用本机 Chrome 执行 `node check.cjs`，检查桌面及移动端画布、播放、旋转及每场景三个采样点。

---

## 可选：客户端逐帧导出（与上面的离线预览无关）

适用 CTNH-Modules 的 Forge 1.20.1 / Ponder 1.0.78 开发客户端。使用真实 PonderUI 重放当前场景并逐 tick 保存 PNG，不解析 Java 或模拟机器。观看时不需要游戏、服务器或网络。

## 录制

在 `C:\Git\CTNH\CTNH-Modules` 下使用项目构建所需的 JDK 运行：

```powershell
.\gradlew.bat -I ../CTNH-Docs/ctnh-ponder/html/export.gradle -PponderModule=CTNH-Energy :modules:CTNH-Energy:runClient
```

要换模块，同时替换命令里的两个 `CTNH-Energy`。默认模块为 `CTNH-Core`。非相邻检出可传 `"-PponderHome=C:\完整路径\ctnh-ponder\html"`。该初始化脚本只为指定模块的 client 源集添加导出器，正常启动不需要它。

1. 在游戏里选择语言、窗口大小、GUI 比例和资源包，打开目标思索，关闭机器 UI 详情。
2. 按 **F8** 从头录制当前一条。保持窗口尺寸不变。每次渲染推进一个逻辑 tick，写盘慢时导出耗时会变长。可按 Esc 取消。
3. 完成后返回思索，聊天栏和日志显示路径。双击 `html/exports/<场景名-随机后缀>/index.html`。取消或中断会保留已写 PNG，但不会生成完成页。

## 分享

一起分发整个场景目录，或用 Python 3.9+ 标准库合并成单文件。在本 README 所在目录执行：

```powershell
python pack.py .\exports\<场景目录名> .\preview.html
python -B test_pack.py
```

目标 HTML 如已存在会被替换。60 秒场景约 1200 张图，请预留磁盘空间。单文件采用 Base64，体积额外增加约三分之一，长场景推荐目录版。播放器按 20 tick/s 回放，支持关键帧、逐帧、拖动、倍速、原始尺寸和全屏。

## 还原边界

1:1 指保留录制的帧缓冲像素，非浏览器内运行 Minecraft。原始尺寸按一个源像素对应一个 CSS 像素显示，浏览器缩放和系统 DPI 仍会影响物理显示。单场景重放不保留相邻章节导航，固定普通阅读速度和 tick 采样，不包含音频、鼠标悬停、自由旋转或可点击的机器界面。依赖系统时间、背景世界或渲染帧率的效果与实时观看可能不同。

实机验收建议：选有机器面板、镜头和关键帧的思索，分别核对首尾、关键帧前后、文字落点、槽位变化及遮挡。浏览器回放测试不能替代客户端验收。
