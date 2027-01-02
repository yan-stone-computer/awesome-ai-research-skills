<p align="center">
  <img src="assets/aletheia-mark-preview.png" width="76" alt="">
</p>

<h1 align="center">Awesome AI Research Skills</h1>

<p align="center"><strong>Trace every result back to its source.</strong></p>

<p align="center">
  Read papers, review code and plot results with Codex.<br>
  Check the numbers, find exceptions and write up the evidence.
</p>

<p align="center">
  <a href="#workflow"><img src="assets/readme/skills.svg" alt="16 skills"></a>
  <a href="#tools-and-checks"><img src="assets/readme/mcp.svg" alt="4 MCP tools"></a>
  <a href="LICENSE"><img src="assets/readme/license.svg" alt="MITNC-1.0"></a>
</p>

<p align="center"><a href="README.md">简体中文</a>　·　<strong>English</strong></p>

<p align="center">
  <a href="#quick-start"><img src="assets/readme/start.svg" alt="Get started"></a>
  <a href="#paper-figures"><img src="assets/readme/papers.svg" alt="Paper figures"></a>
  <a href="GALLERY.md"><img src="assets/readme/gallery.svg" alt="Gallery"></a>
</p>

## Paper figures

### With only 100 transactions to review, which model catches more fraud?

![Precision and recall on the left, cumulative fraud cases found by review depth on the right.](assets/papers/fraud-01.png)

In this 12-hour test window, the random forest caught **79 cases** in its top 100 and logistic regression caught **67**. That 12-case difference applies to a ranked batch. For live alerts, we would also need to know how often a fixed threshold triggers a review.

<sub>Credit card fraud detection · p. 10, Fig. 1 · <a href="assets/papers/fraud-01.png">Full resolution</a></sub>

### How does elevation vary across forest cover types?

![Class counts and elevation box plots aligned by forest cover type.](assets/papers/forest-05.png)

Of **581,012 observations**, 48.76% were Lodgepole and just 0.47% were Cottonwood. Follow those rows across to see how far apart their median elevations are. A useful next check is recall for each rare class.

<sub>Forest cover classification · p. 10, Fig. 5 · <a href="assets/papers/forest-05.png">Full resolution</a></sub>

Both figures are excerpts from the original course reports. [Explore block resampling, GPU speedups and system architecture →](GALLERY.md)

## Quick start

```bash
codex plugin marketplace add yan-stone-computer/awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

Open a new Codex session. Attach your own CSV or try the [five simulated observations](examples/paired.csv) from the repository root.

```text
Use $research-command to analyze examples/paired.csv. Weight each device equally.
Plot the paired differences and make a black-and-white three-rule table.
Write two sentences about the 15 ms target. Did every device get faster?
```

**Check your result**　Mean latency fell from 20.2 to 18.4 ms, but device C went from 17 to 18 ms. The mean still exceeded the target by 3.4 ms. [Paired plot](assets/results.svg) · [Three-rule table](assets/table.svg)

<details>
<summary><strong>Upgrade the plugin or install the standalone skill</strong></summary>

Previously called Aletheia Research. Avoid enabling both versions. If the marketplace is already registered, run the following commands.

```bash
codex plugin marketplace upgrade awesome-ai-research-skills
codex plugin add awesome-ai-research-skills@awesome-ai-research-skills
```

For the [standalone skill](SKILL.md), choose one command and invoke `$awesome-ai-research-skills` in a new session.

**Windows · PowerShell 7**

```powershell
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$env:USERPROFILE\.codex\skills\awesome-ai-research-skills"
```

**macOS / Linux**

```bash
git clone https://github.com/yan-stone-computer/awesome-ai-research-skills.git "$HOME/.codex/skills/awesome-ai-research-skills"
```

</details>

## Workflow

Use [`$research-command`](skills/research-command/SKILL.md) for the [full workflow](references/workflow.md) or pick a single task below.

**Scope a project**　Find the three closest studies. Quote the evidence for the gap that remains.

[Scoping](skills/research-scoping/SKILL.md) · [Literature map](skills/literature-map/SKILL.md) · [Close reading](skills/paper-deep-read/SKILL.md)

**Audit an experiment**　Check split overlap, preprocessing and threshold selection. Recompute the main metric from raw predictions.

[Protocol](skills/experiment-protocol/SKILL.md) · [Execution](skills/experiment-operations/SKILL.md) · [Code review](skills/research-code-review/SKILL.md) · [Statistics](skills/results-statistics/SKILL.md)

**Prepare a manuscript**　Compare both abstracts and the captions against the results. Flag qualifications lost during editing.

[Figures](skills/academic-figures/SKILL.md) · [Writing](skills/manuscript-craft/SKILL.md) · [Editing](skills/academic-humanizer/SKILL.md) · [Citations](skills/citation-integrity/SKILL.md)

**Respond to reviewers**　Test the objections that could change the main conclusion. Attach the checks to each response.

[Review](skills/adversarial-review/SKILL.md) · [Rebuttal](skills/revision-response/SKILL.md) · [Delivery](skills/research-dissemination/SKILL.md) · [Research log](skills/research-ops/SKILL.md)

> Documents default to [black-and-white three-rule tables](references/document-tables.md) unless a template specifies otherwise. Editing preserves meaning, numbers and scope. Correct data only in a separate revision after review identifies an error and source evidence confirms it. Recheck all affected figures and tables.

## Tools and checks

**Project index**　The [January 1, 2027 snapshot](catalog/README.md) lists 5,047 GitHub projects with over 500 stars each at collection time. Coverage is partial. [12 have recorded tests](catalog/tested.json). [Upstream methods](references/method-updates.md)

**Figures**　Browse 284 AgentFigureGallery references. Reuse existing Python or R plots, or choose FigureSpec, Draw.io or Visio for diagrams. Vision can inspect source figures and exports. Native VSDX output requires Visio. [Figure and editing guide](references/studio.md)

<details>
<summary><strong>Four local MCP tools</strong></summary>

The plugin includes a [read-only service](references/studio.md#mcp) requiring Python 3.10+ on PATH. Local searches and comparisons need no API key. Remote previews require a connection.

- `find_projects`　Find candidate projects and test records.
- `figure_skill`　Match a plotting task to an existing skill.
- `figure_references`　Look up references by figure type.
- `check_revision`　Check numbers, units, citations and qualifiers.

</details>

<details>
<summary><strong>Reproduce the examples and review the code</strong></summary>

Run in an isolated Python environment at the root of a trusted checkout. Use a fresh report path each time.

```bash
python -m pip install -r requirements-check.txt
python scripts/paired.py examples/paired.csv
python scripts/edit_guard.py examples/before.txt examples/after.txt
python scripts/budget_audit.py examples/review-budget.csv --k 2 --threshold 0.8
python scripts/split_audit.py examples/time-split.csv
python scripts/review.py scripts --tests tests --output ../checks-001.json
```

Expect 5 pairs with a mean difference of −1.8 ms, `semantic_review_required` for the edit and `over_budget = 1` on day one. The split example has no shared record keys across partitions. Entity overlap remains unknown because IDs are missing.

`review.py` runs Ruff, mypy and pytest. The assistant separately inspects the diff using [Open Code Review Delegate](https://github.com/alibaba/open-code-review) and independently recomputes key results. Unfinished checks stay open.

[Verification](references/verification.md) · [Tool selection](references/project-routes.md) · [Final layout](references/paper-delivery.md) · [CI](https://github.com/yan-stone-computer/awesome-ai-research-skills/actions/workflows/check.yml)

</details>

## License

Original work under the project’s control uses [MIT + NO CLAUDE 1.0](LICENSE) (MITNC). [Third-party materials](THIRD_PARTY_NOTICES.md) retain their own terms, including noncommercial restrictions where applicable. Paper excerpts are for display only and remain with their respective rights holders.
