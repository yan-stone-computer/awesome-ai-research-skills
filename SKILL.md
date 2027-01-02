---
name: awesome-ai-research-skills
description: Evidence-first STEM research workflow for scoping questions, reviewing literature, designing and running reproducible experiments, analyzing results, editing Chinese and English manuscripts without changing meaning or data, selecting existing figure skills for Vision and Visio, writing papers, checking citations, cross-reviewing claims, revising manuscripts, and maintaining research state. Use for academic or engineering research that needs traceable evidence and explicit uncertainty, not for non-research writing or unsupported scientific claims.
metadata:
  short-description: Evidence-first STEM research and paper workflow
---

# Awesome AI Research Skills

Organize research as `FRAME → BUILD → COMMUNICATE → CHALLENGE`. The outcome is a falsifiable question, reproducible evidence, and a paper whose claims match its artifacts—not a larger pile of documents.

For research code, notebooks, experiment settings and computed claims, run [research-code-review](skills/research-code-review/SKILL.md) before accepting results. Require AI review, complementary checks from different projects and independent numerical evidence. Keep affected claims pending on incomplete coverage.

Default to [three-line tables](references/document-tables.md) in generated documents. Use only top, header-bottom and bottom rules, without vertical or body grid lines. Follow any format or template the user specifies.

For manuscript edits, use [academic-humanizer](skills/academic-humanizer/SKILL.md). Preserve meaning and data. Only a specific review finding verified against original evidence may open a [separate correction](references/studio.md#correction). Keep the source intact. For figures reuse existing tools through [academic-figures](skills/academic-figures/SKILL.md). See [local MCP tools](references/studio.md).

For empirical papers, use the [study and decision checks](references/empirical.md) before training. Match the primary metric to the actual decision. For DOCX, WPS, template delivery or revisions, use the [render and regression checklist](references/paper-delivery.md). Inspect every instance of a reported defect and recheck previously confirmed requirements. Distinguish comments based on a summary from direct inspection and independent replication.

## Start from the available evidence

- For an existing bibliography, PDF, split manifest or changed artifact, use the relevant [local check](references/verification.md). A matching quote establishes location only. A stable hash establishes file identity only.
- For competing methods, consult the [upstream comparisons](references/method-updates.md). Prefer tested tools with `python scripts/find.py --tested`. Treat search results and vendored snapshots as references. Do not run arbitrary projects from the catalog.
- For a resumed study, identify affected claims first. Carry forward intact work. Revisit failed checks and downstream figures or prose that depend on them.

## First reads

- For a new or cross-stage task, read [references/workflow.md](references/workflow.md).
- For review or revision, read [references/cross-review-protocol.md](references/cross-review-protocol.md).
- When facts, numbers, citations, or experiments matter, read [references/evidence-contract.md](references/evidence-contract.md).
- For project selection, read [project routes](references/project-routes.md). For connectors, read [references/stem-tooling.md](references/stem-tooling.md).
- For source provenance and available methods, read [references/source-catalog.md](references/source-catalog.md) and only load the entries needed for the current stage.

## Route narrowly

Choose one primary capability for the current stage. Load a second capability only when it adds a distinct check. Read the selected capability file only when its workflow is needed:

| Request | Capability |
| --- | --- |
| Judge whether a direction is worth pursuing | [skills/research-scoping/SKILL.md](skills/research-scoping/SKILL.md) |
| Map literature and build an evidence base | [skills/literature-map/SKILL.md](skills/literature-map/SKILL.md) |
| Deep-read a paper | [skills/paper-deep-read/SKILL.md](skills/paper-deep-read/SKILL.md) |
| Turn a hypothesis into an experiment protocol | [skills/experiment-protocol/SKILL.md](skills/experiment-protocol/SKILL.md) |
| Run or reproduce GPU/AI experiments | [skills/experiment-operations/SKILL.md](skills/experiment-operations/SKILL.md) |
| Audit research code and data splits | [skills/research-code-review/SKILL.md](skills/research-code-review/SKILL.md) |
| Analyze results, uncertainty, or attribution | [skills/results-statistics/SKILL.md](skills/results-statistics/SKILL.md) |
| Create or audit research figures | [skills/academic-figures/SKILL.md](skills/academic-figures/SKILL.md) |
| 保义润色、去 AI 味、Humanizer 与 AIGCkiller | [academic-humanizer](skills/academic-humanizer/SKILL.md) |
| Draft or revise paper sections | [skills/manuscript-craft/SKILL.md](skills/manuscript-craft/SKILL.md) |
| Verify citations and DOI/claim consistency | [skills/citation-integrity/SKILL.md](skills/citation-integrity/SKILL.md) |
| Perform adversarial or cross-model review | [skills/adversarial-review/SKILL.md](skills/adversarial-review/SKILL.md) |
| Respond to reviewers or plan resubmission | [skills/revision-response/SKILL.md](skills/revision-response/SKILL.md) |
| Produce LaTeX, PDF, DOCX, slides, or posters | [skills/research-dissemination/SKILL.md](skills/research-dissemination/SKILL.md) |
| Maintain long-term project state, evidence, or handoffs | [skills/research-ops/SKILL.md](skills/research-ops/SKILL.md) |

The complete orchestration guide remains available at [skills/research-command/SKILL.md](skills/research-command/SKILL.md).

## Operating rules

1. Inventory existing materials, results, constraints, and state before repeating searches or experiments.
2. State the current lane, success criterion, and stopping condition.
3. Keep claims tied to artifacts and distinguish observed results from inference.
4. Use F1/B1/C1/H1 gates for problem framing, build reproducibility, manuscript consistency, and independent challenge.
5. Continue through the authorized scope. Stop for missing author decisions, resources, ethics approval, upload, or submission authority.
6. After two revision rounds without material improvement, report residual risk and the smallest useful next action.
7. When a tool, dataset, API, GPU, TeX stack, or external reviewer is unavailable, report the degradation. Never invent literature, executions, results, reviews, or citations.

Long-running projects should maintain `research_brief.md`, `research_state.yaml`, `research_log.md`, `evidence_ledger.jsonl`, and `claim_matrix.md`.

## First-principles gate

Before substantive work, establish: Does the core question hold? What is the strongest counterexample? Can current evidence distinguish the main hypothesis from alternatives? What observable trace would failure leave? If not, return to the relevant FRAME lane instead of polishing an unsupported answer.
