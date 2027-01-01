# 文档表格排版

新建或重新排版的表格默认使用三线表。用户指定的样式、模板或保留原格式要求优先。仅修改内容时保留无关表格的原样。字体、列宽和数字精度等要求与三线表兼容时同时满足。

- 表顶和表底各一条较粗的通栏横线，完整表头下方一条较细的通栏横线。多行表头只在最后一行下方画线。默认无竖线、左右外框、表体行间线或单元格网格。
- 表题和表注放在三条线之外。跨页表重复完整表头，检查续页边界和表头线。保留可编辑表格、数据精度和单位。
- 调用其他技能、套用上游示例或转换文件时传递本规则。导出后复查最终文档，特别检查模板是否重新加上网格。

## 按格式实现

**Word / WPS** 使用原生表格。清除表格和单元格继承的网格边框。表格只开上、下边框，表头末行的各单元格只加下边框。建议外横线 1.5 磅，表头线 0.75 磅。直接写 OOXML 时对应 `w:sz="12"` 和 `w:sz="6"`，其余表格边框显式设为 `nil`。

**LaTeX / PDF** 在导言区加载 `booktabs`，列定义中不加竖线。以下示例只演示排版。

```latex
\begin{tabular}{lrr}
\toprule
Group & Sample A & Sample B \\
\midrule
A & 1 & 2 \\
B & 3 & 4 \\
\bottomrule
\end{tabular}
```

**HTML / Markdown** 支持样式时用语义化表格。以下样式只作用于指定的三线表。纯 Markdown 无法控制边框时保留结构化表头与表体，在可控的导出阶段应用三线样式，不声称已控制阅读器的显示。

```css
table.three-line { border-collapse: collapse; border: 0; border-block: 1.5pt solid currentColor; }
table.three-line :is(thead, tbody, tfoot, tr, th, td) { border: 0; }
table.three-line > thead { border-bottom: .75pt solid currentColor; }
```
