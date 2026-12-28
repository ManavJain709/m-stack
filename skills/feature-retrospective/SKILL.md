---
name: feature-retrospective
description: After the entire feature merges, compare earlier product and feature philosophy with new decisions, corrections and shipped code. Report learning, challenge inconsistencies and seek approval before saving principles. Also use for retrospective requests about previously merged features.
---

# Learn from a merged feature

Read the [shared protocol](../feature-assumptions/records.md). The feature owner runs this once across all PRs. A PR debrief is an input.

## Establish what landed

Recover the approved scope and complete PR list from the brief and handoffs. Check each merge and final target using host evidence or integrated Git history, including the destination of stacked branches, follow-up fixes and reversions. Record PR links and final commit IDs. A closed PR or a merge only into an intermediate branch is insufficient. If incomplete or uncertain, list missing evidence and defer final learning. Never merge, deploy or start monitoring on this skill's authority.

Use the feature slug and ordered final merge IDs to identify the run. Check previous reports, handoffs and approved sources. Resume outstanding proposals, skip repeated prompts for settled items and report only new evidence on reruns. If history is unavailable disclose that limit. Return the report and run identity to the owner for future handoffs.

## Compare before and after

1. Reconstruct the baseline immediately before this feature from dated decisions (including superseded ones), earlier product and feature guidance, related flows and the original brief. Separate changes made during this feature using provenance, not dates alone. If there is no baseline say so.
2. Trace new approved choices, rejected alternatives, user corrections and debrief trade-offs to final behaviour, tests and integrated changes. Cite IDs, PRs or file locations. Distinguish intent, implementation and observed outcomes. Flag unexplained deviations as possible defects. Never infer adoption or user intent from a merge.
3. Independently compare against both levels. Look for a counterexample in another flow. Explain whether differences arise from audience, risk, temporary constraints, deliberate exceptions, changing priorities or unresolved conflict. Keep a one-off insight feature-scoped unless cross-flow evidence or explicit user direction supports wider application.
4. Review the old philosophy critically too. Explain when the new approach might improve older flows. Suggest concrete flows to revisit without expanding scope or changing them.

## Report to the user

Start with the most important lesson in plain language. Keep the report short. For product and feature separately show prior thinking, what changed or stayed consistent, supporting evidence and the practical consequence. Include tensions, plausible alternative explanations and one useful challenge when warranted. Say when there is no meaningful change. Never manufacture a new rule.

Offer numbered proposals with scope, kind, suggested wording, reason, evidence, limits, reopening condition and any superseded ID. Label inferences explicitly. Ask which to approve, revise or reject. Approval of code, a merge or silence grants no approval to save a lesson. Leave rejected and pending ideas out of shared knowledge. For approved items follow the shared protocol, reread both scopes, verify active entries and notify affected owners. A changed interpretation needs fresh approval. Report what was saved and any outstanding conflicts. Respect read-only requests.
