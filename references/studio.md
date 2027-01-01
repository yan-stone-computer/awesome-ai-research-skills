# 写作与绘图的复核方法

## correction

只有评审明确指出错误，才允许启动数据更正。记录评审编号、具体问题、原稿位置、原值、单位、证据文件与行号、复算方法、候选新值和受影响的主张。依据不足或结果冲突时原值不动，在评审记录中注明疑点。

经原始证据核实后，在授权范围内另存更正版，保留原始数据和旧稿。涉及计算先按[代码审查流程](../skills/research-code-review/SKILL.md)独立复算。重新生成依赖的图、表、摘要、正文、补充材料和审稿回复，复核单位、分母和结论。核对人记录复验结果和版本。润色分支不接收数值改动。

## 文字处理的方法来源

按固定版本审读方法，保留适合科研写作的部分。未打包这些项目的代码和提示词。

- [Humanizer](https://github.com/blader/humanizer/tree/4440bf266fc1958ed52729e830c0c9139f6dbfc3) 帮助去除空泛的评价、机械排比和过度强调。[Humanizer-zh](https://github.com/op7418/Humanizer-zh/tree/f4518a8eab97b8bfebc66a89d34320a89bef6930) 用于检查中文搭配和生硬转折。
- [academic-humanizer](https://github.com/AIScientists-Dev/academic-humanizer/tree/63e1582601e48ca227b47be447007ad321dd85e4) 用于按专业语域复核主张、数据和限制。上游许可标识未确定。
- [AIGCkiller](https://github.com/FuChuanPro/AIGCkiller/tree/836cdc0e58fe7bdad06c41adb4d546cba76bdc45) 仅吸收局部拆句和将抽象表述改为动作的方法。应用户指定单独研究，核对时为 61 星，未计入 500 星以上项目库。

## MCP

Codex 插件通过 [插件清单](../.codex-plugin/plugin.json) 加载 [.mcp.json](../.mcp.json)。`research-studio` 需要 PATH 中有 Python 3.10+，启动目录是插件根目录。重开会话后检查 `tools/list`。独立 Skill 可将同一配置中的 cwd 改为仓库绝对路径导入支持 stdio 的宿主，或直接用下述命令。不重复注册全局服务。

- `find_projects` 接受 `{"term":"ruff","tested":true}`。复用 [find.py](../scripts/find.py)，proof 为空表示只有检索记录。
- `figure_skill` 接受 `{"task":"svg"}`，返回插件内的技能路径，按需读取。可选 data、ml、layout、drawio、visio、svg、story、vision、vision_pastel。available 仅表示指引文件存在，实际软件和授权单独检查。
- `figure_references` 接受 `{"kind":"line_chart","limit":3}`。类型见工具 schema。返回固定版本的预览链接，最多 20 条。离线索引来自 [AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery/tree/53fbfa2c566bcf577fc7944184709a0f8b798e71) 的 minimal 包。未缓存图像。未看图时标为未复核。
- `check_revision` 接受 `{"before":"甲 4","after":"甲 4","locked":["甲 4"]}`。单次每稿至多 24,000 字符，最多 100 个锁定片段。逐次检查数字、常见单位、限定语、公式、表格、引用及锁定文本。结果不证明语义相同。

服务只从插件读取固定文件，处理传入的文字，不接受文件路径、不联网、不运行绘图程序。宿主可能记录工具参数，敏感稿件可在本地用 CLI 比对。Vision 使用宿主可用的视觉能力，Visio 需要相应软件，均不由 MCP 代为上传。

```bash
python scripts/find.py --tested
python scripts/edit_guard.py examples/before.txt examples/after.txt
python -c "from scripts.research_mcp import references; print(references('line_chart', 3))"
python -X utf8 -I -B -S sources/figure-spec/figure_renderer.py validate examples/workflow.json
python -X utf8 -I -B -S sources/figure-spec/figure_renderer.py render examples/workflow.json --output workflow-copy.svg
```

## 看图与改图

先读[科研绘图入口](../skills/academic-figures/SKILL.md)。已有 AgentFigureGallery 时可用 `agentfiguregallery query --task "paired latency across devices"` 对照原有偏好，必要时用 `agentfiguregallery gallery --plot-type line_chart --task "paired latency" --limit 5 --serve` 在本机预览。只在用户明确选择时记录偏好。不要自动执行参考图关联的代码。图库质量分只用于排序。例如 [BAR-108E0B470A](https://github.com/Dsadd4/AgentFigureGallery/blob/53fbfa2c566bcf577fc7944184709a0f8b798e71/assets/packs/minimal/previews/bar_chart/BAR-108E0B470A.png) 的分组标签不能代替对箱线与须的目视判断。

用 Vision 先从参考图列出面板、图元、方向、层级和未知项。按本研究的证据改写绘图规格。生成式绘图只用于示意草图，完成后再打开真实导出物，按阅读尺寸和放大视图交叉检查。对低置信文字和连线回到原稿查证，无法读图就标明哪些检查未做。

Visio 采用 [visio-image-rebuilder](https://github.com/pengjunchi0/codex-visio-paper-figure-skill/tree/bd6e7d22c2494b17cd13c8e1b17afb3567e4a7f6) 的[分区校准指南](../sources/visio/rebuild-guidelines.md)。若已安装该 Skill，在副本上重建原生文本、形状和连接线，检查分组、箭头与拖动行为，另存 VSDX，再导出预览比对。原图层不得充当成品。未安装时优先提供 Draw.io 或 FigureSpec 源，说明尚缺的 VSDX 验收。
