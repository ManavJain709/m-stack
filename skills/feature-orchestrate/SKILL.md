---
name: feature-orchestrate
description: Coordinate a multi-part feature from approved stories through parallel implementation, assumption review, verification, debrief and authorized PR follow-up. Use for end-to-end feature delivery or coordinating related PRs.
---

# Coordinate a feature

Own the status and handoffs. Respect the requested stopping point. A plan, review or brief alone grants no permission to build or publish.

## One approved PR per execution thread

Resume from the approved handoff. Check scope, story IDs, decisions, dependencies, base and publication permissions. Keep the agreed grouping. Return missing approvals to planning. Never relaunch this thread or repeat the brief. Track the head, owners, evidence, unresolved decisions and review state. Test uncertain technical dependencies early.

## Start two workers in parallel

You are the integration owner and assumption auditor. Do not spawn a third auditor. Give each worker the original request, approved stories and constraints, project rules and a clear file boundary. Keep worker contexts separate. Neither worker publishes, merges, delegates or starts a debrief.

- **Builder** implements the approved behaviour and owns corrections. Use feature-assumptions to log decisions continuously. Keep the log and rationale separate from the diff and out of progress messages until requested. Escalate critical unknowns immediately.
- **Verifier** uses feature-verify. Derive and record expected results from the approved stories before reading the implementation or builder tests. Own independent acceptance tests and applicable formal proofs. Check actual behaviour, regressions and failure paths. Report evidence and limitations by story ID. Repeat affected checks after corrections.

If capacity is limited, queue work. If delegation is unavailable, disclose the loss of independence and conduct separate passes without claiming independent review.

## Audit and correct

Inspect the integrated diff against the approved base, including new files and cross-module effects. Apply feature-assumptions yourself. Record your findings before requesting the builder log or reading explanations. Disclose any prior exposure or code you authored. Reconcile both lists and verifier findings. Check combined defaults, permissions, compatibility and unintended side effects.

Route clear in-scope defects to the builder and recheck fixes with the verifier. Pause affected work for critical risks. Batch unresolved product choices for the user, record established conventions for debrief and flag changes affecting other PRs. Continue independent work.

## Review before debrief

1. With permission, push and open the PR. Use the host's review watch mechanism. Require passing CI and Greptile 5/5 on the current head. Investigate findings, fix valid issues and reverify. Escalate disputed findings, unavailable checks or repeated lack of progress. Never change behaviour solely for a score. If publishing is unauthorized, report readiness and wait. Honour explicit local-only debrief requests and disclose omitted gates.
2. After both gates pass, recheck the final integrated version with the verifier and audit changes since the previous pass yourself. A new head invalidates earlier approvals from automated checks. Repeat until evidence matches the current head.
3. Run feature-debrief in this PR thread with the builder's explanation, settled decisions, review fixes, remaining risks and quiz. If debrief changes code, repeat corrections, review gates and final verification. Present only the delta and resume any unfinished stages.
4. Stop before merge unless explicitly authorized. Confirm the reviewed head still matches. Report merge, deployment and live verification separately.
