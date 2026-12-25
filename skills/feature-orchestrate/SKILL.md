---
name: feature-orchestrate
description: Coordinate a multi-part feature from approved stories through parallel implementation, assumption review, verification, debrief and authorized PR follow-up. Use for end-to-end feature delivery or coordinating related PRs.
---

# Coordinate a feature

Own the status and handoffs. Respect the requested stopping point. A plan, review or brief alone grants no permission to build or publish.

1. Resume from the latest approved brief. Otherwise use feature-brief if available, or collect purpose, users, scope, sacrifices and approval of numbered stories with observable outcomes. Preserve explicit constraints verbatim. Record changes against the story IDs.
2. Group stories by business decision and independent deployment risk using stack-prs when available. Plan one review per coherent group. Run the cheapest authorized experiment for each uncertain dependency that could invalidate the design before building on it. If blocked, isolate dependent work and continue elsewhere.
3. Maintain a compact table in the conversation or existing project tracker. Use one row per group with story IDs, owner, dependencies, implementation, evidence, unresolved decisions, PR/head and deployment state. Update at handoffs. Surface changes and blockers without burying pending questions under progress reports.
4. Where delegation is available and permitted, start independent work in parallel. Assign disjoint files or isolated checkouts, a shared interface and a single integration owner. Give each builder the approved stories and require continuous decision logging as in feature-assumptions. Give a separate verifier the original request and approved examples to derive expected outcomes before seeing implementation. Keep workers from launching separate debriefs or publishing on their own. Without delegation, sequence these passes and disclose the missing independence.
5. Integrate and review the combined diff for regressions, code quality, permissions and cross-module effects. Run feature-assumptions and feature-verify when available. Otherwise reconstruct undocumented behaviour from the diff and compare each story to observed results. Resolve clear in-scope contradictions, record the change and rerun affected checks. Bring unresolved choices together once. Wait on decisions that change behaviour.
6. Have the original builder explain the result where possible. Deliver one feature-debrief per review group, incorporating the decisions already settled. Without that skill cover gaps, remaining decisions, change evidence and a behaviour quiz. Recheck after corrections.
7. Within explicit authorization, publish using the approved stack plan. Track CI and applicable reviews against the latest head using the host's watch mechanism. If Greptile 5/5 is requested, require that score on the current change. Investigate feedback, fix valid issues and reverify. Escalate disputed findings, unavailable checks or repeated failures without progress. Never change behaviour just to raise a score. Merge only when authorized and gates pass. Report merge, deploy and live verification separately.
