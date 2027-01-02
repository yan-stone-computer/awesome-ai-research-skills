# 从来源到结论的核验

以下示例从技能根目录运行。输入用 UTF-8，路径可改成项目中的绝对路径。只调用与当前研究问题有关的脚本。现有项目用独立环境安装所需依赖，整套自测依赖见 [requirements-check.txt](../requirements-check.txt)。脚本只读取本地输入，输出 JSON。返回码为 0 只代表对应检查未发现异常。非零时查看报告或错误，保留原文件并标注尚未解决的问题。不要把遇到的错误当作无结果。

## triage

**题录去重** 使用 RapidFuzz。将现有题录导出为三列 CSV，第一行为 `id,title,doi`。给不同来源的记录分配唯一 ID，DOI 缺失时保留空字段。

```bash
python scripts/literature.py triage refs.csv
```

先核对同一 DOI 下不同的标题，再检查缺失 DOI、预印本和正式版之间的关系。题名仅与此前记录比较，列出相似度至少 90 的前五项候选，再排除相同 DOI。相似度只用于筛查。按出版信息和全文决定合并、保留或排除，记录理由。此脚本不联网解析 DOI，也不会删题录。

## locate

**原文定位** 使用 pypdf 和 PyMuPDF。只处理有权访问且可信的 PDF，未发表原文保持本地。使用从 1 开始的 PDF 物理页码。替换示例引句，选择包含上下文的完整短语。

```bash
python scripts/literature.py locate source.pdf --page 3 --quote "Trial A had 19 runs"
```

两种解析器各在同一页匹配一次才标 `located`。只规范 Unicode NFC 和空白。扫描页、断词、上标、图表、重复句子或解析冲突都要回看渲染页。即便命中，也要检查否定、限定、样本、版本、正文引用关系，判断是否支持当前主张。用输出的 PDF 哈希和页码写入论文卡。

## split

**划分检查** 使用 pandas 与 DuckDB。CSV 第一行为 `sample_id,group_id,split`，保留前导零。每个样本一行，group_id 填入要求隔离的实际实体，如设备或用户。划分值为 train、test 和可选的 validation。

```bash
python scripts/split_audit.py split.csv
```

每折单独执行。先核对计数单位和指标分母。两条等权测试样本的普通准确率只能是 0%、50% 或 100%。若按窗口计分，分开记录设备、样本和窗口数，再按预设规则聚合。两套聚合都检查重复样本和跨集合实体，输出计数与输入哈希，不输出实体名。若违反协议，停止采用受影响的指标，按组重划分后重跑。没有 ID 重叠仍要核查近重复样本、时间穿越、全量拟合和调参污染。时序任务或允许实体跨集的协议应按预设规则另查。

时间外评价可用 `sample_id,group_id,split,row_key,event_time`，无实体 ID 时用 `sample_id,split,row_key,event_time`。时间为统一单位的整数时间戳。按预先声明的字段生成内容键，不可用唯一行号充当内容键。完整行和去掉时间、标签的特征各跑一次，分别解释。`group_id` 仅用于协议规定必须隔离的实体。

```bash
python scripts/split_audit.py examples/time-split.csv
```

每个集合统计相对首条多出的行数，各集合对统计共同的不同键数。共享内容键、时间倒序或同刻跨集触发复核，不能直接判定泄漏。重复样本 ID 或应隔离实体跨集会阻止采信。无实体列时 `overlapping_groups` 为空，即使时间严格有序也不能宣称实体隔离。示例训练集多出一行，三个集合两两没有共享键。[处置方法](empirical.md#split)

## trace

**核对证据版本** 仅需 Python 标准库。对需要长期追踪的主张，在项目根目录保存 `anchors.jsonl`，可从原有证据账本导出。每行一个“主张、文件、定位”组合。同一数据文件可以支持多个主张。示例中的 SHA256 必须替换为首次核验时实际记录的 64 位摘要。

```json
{"claim_id":"C1","kind":"source","artifact":"papers/source.pdf","sha256":"SHA256","locator":"PDF p.3, Table 1, row A","status":"PARTIAL"}
{"claim_id":"C2","kind":"computed","artifact":"runs/r1/result.csv","sha256":"SHA256","locator":"run_id=r1, metric=accuracy","status":"UNVERIFIED","code_review":"INCOMPLETE"}
```

```bash
python scripts/trace.py anchors.jsonl
```

文件路径相对于清单目录，状态按[证据契约](evidence-contract.md)填写。计算结果的 `code_review` 只在[完整审查](../skills/research-code-review/SKILL.md)完成后才能写 PASS。为代码、数据、配置和审核报告分别保留锚点。可用 `Get-FileHash -Algorithm SHA256` 或 `sha256sum` 记录初值。

用 `recheck` 找到内容变动、证据不足或审核未完成的主张，再回查依赖它们的图、表、摘要和回复信。先查原因并复验，再另存新版本。脚本只比较已登记的文件和状态，不证明行号或引句正确，不验证签字，也不能发现从未登记的主张。

## budget

每个模型单独准备 UTF-8 CSV，表头为 `window,sample_id,score,label`。每个样本只出现一次，按实际复核周期分组。使用未舍入分数、二元标签、全局唯一且不含标签信息的 ID。先核对模型之间的样本、窗口、标签与预算一致，阈值来自各自独立验证记录。只输出汇总，窗口名请匿名化。

```bash
python scripts/budget_audit.py examples/review-budget.csv --k 2 --threshold 0.8
```

脚本按分数降序、同分按 ID 字符串升序选择最多 K 项，阈值策略选取所有大于或等于阈值的项。示例第一天固定两席命中 1 个，阈值触发 3 次，超额 1 次。边界并列使可能命中数介于 1 和 2，仅表示同分处理范围。无正例时召回率为空，无报警时精确率为空。脚本不验证阈值来源，不模拟实时队列。详见[决策规则](empirical.md#decision)。

## docx

只在可信 DOCX 副本上运行。按需加 `--require-toc` 或重复 `--forbid` 指定非敏感的模板占位词。避免在终端历史中记录私人标识。

```bash
python scripts/docx_check.py draft.docx --require-toc --forbid TEMPLATE_NAME
```

检查常规 WordprocessingML 主文档的目录域、PAGEREF 目标和书签配对，列出显式分节页码属性。扫描正文、页眉页脚、注释和脚注尾注段落里的普通文本，支持跨 run 查找，不覆盖图片、属性和所有修订。计数的是绘图对象、原生表格与数学对象，不能直接解释为论文图表和公式编号数。不会刷新目录、计算页码或修改文件。命中疑点返回非零。仍须按[成品验收](paper-delivery.md#layout)逐页核对。
