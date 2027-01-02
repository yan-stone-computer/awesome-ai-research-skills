<p align="center"><a href="README.md">简体中文</a>　·　<a href="README.en.md">English</a></p>

<h1 align="center">科研图集 · Selected figures</h1>

<p align="center">论文原图与可复用的绘图示例<br>Figures from course reports and reusable examples</p>

## 01　漏报与不确定性 · Missed cases and uncertainty

![配对时间分块重抽样与共同漏报的逐时分布 / Paired block resampling and missed cases by hour](assets/papers/fraud-02.png)

**信用卡欺诈检测，第 13 页图 2。** 左图固定两个已训练模型，按时间块配对重抽样。平均精度（AP）相差 0.1811，95% 区间为 [0.1051, 0.2701]。右图把两个模型共同漏掉的交易按小时标出。

**Credit card fraud detection, p. 13, Fig. 2.** The average precision gap was 0.1811. The 95% interval [0.1051, 0.2701] reflects resampling time blocks with both models held fixed. It excludes retraining variation. The second panel shows fraud cases missed by both models.

[原图 1 · Ranking curves](assets/papers/fraud-01.png)　/　[原图 2 · Block resampling](assets/papers/fraud-02.png)

## 02　加速与一致性 · Speed and agreement

![CPU 与 GPU 训练耗时、加速比和预测一致性 / Training time, speedup and prediction agreement](assets/papers/forest-17.png)

**森林覆盖类型分类，第 20 页图 17。** 在这组 120,000 条样本的实验中，训练耗时取三次运行的中位数。CatBoost 的 GPU 加速比为 9.01×，两种设备的预测一致率为 0.9649。

**Forest cover classification, p. 20, Fig. 17.** Training times are medians of three runs on 120,000 samples. CatBoost trained 9.01× faster on the GPU in this experiment. The agreement of 0.9649 compares CPU and GPU predictions with each other, not with ground truth.

[原图 5 · Class distributions](assets/papers/forest-05.png)　/　[原图 17 · Timing](assets/papers/forest-17.png)

## 03　系统架构 · System architecture

![Andes 的请求调度与输出缓冲 / Request scheduling and output buffering in Andes](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/fig_andes_architecture.png)

[Orchestra Research](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/README.md) 的生成式架构示意图。顺着箭头从客户端读到服务端，再看输出如何交付给用户。

A generated illustration from Orchestra Research. Follow a request to the server and trace the response back through the client buffer.

[生成脚本 · Source](sources/ai-research/AI-Research-SKILLs/demos/scientific-plotting-demo/figures/gen_fig_andes_architecture_gemini.py)　/　[科研工作流 · Workflow](assets/workflow.svg)　/　[可编辑图源 · FigureSpec](examples/workflow.json)

## 04　项目交集 · Project overlap

![六类工具的项目数和交集热力图 / Counts and overlap across six research categories](assets/corpus.svg)

同一个项目可以有多个标签。422 个文献类项目中，有 **80 个**也标为写作工具。右图按仓库 ID 统计交集。

Projects can have multiple labels. Of 422 literature tools, **80** also carry the writing label. Each heatmap cell counts shared repository IDs.

[快照 · Snapshot](catalog/README.md)　/　[统计量 · CSV](examples/catalog-profile.csv)　/　[分位数 · Percentiles](assets/interval.svg)

## 05　配对实验 · Paired measurements

![设备配对延迟与差值 / Paired device latencies and differences](assets/results.svg)

![模拟配对结果的黑白三线表 / Three-rule table for simulated measurements](assets/table.svg)

五台设备等权。图中保留了每一台的方向，表中汇总了均值和目标差距。这里使用模拟数据，和上面两篇论文无关。

Each of the five devices has equal weight. The plot shows individual changes. The table compares the mean with the target. These simulated data are independent of the two course reports.

[模拟数据 · CSV](examples/paired.csv)　/　[复算脚本 · Source](scripts/paired.py)　/　[表格规范 · Table style](references/document-tables.md)

---

[图例许可 · Image rights](THIRD_PARTY_NOTICES.md)　·　[简体中文](README.md)　·　[English](README.en.md)
