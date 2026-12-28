---
name: feature-orchestrate
description: Coordinate a multi-part feature from approved stories through parallel implementation, assumption review, verification, debrief and authorized PR follow-up. Use for end-to-end feature delivery or coordinating related PRs.
---

# Coordinate a feature

First read the [shared decision protocol](../feature-assumptions/records.md) and applicable active decisions. Reuse settled choices within scope. Surface conflicts before proceeding with affected work. Track both philosophy revisions, the original baseline, full PR list, final destination and one feature owner across threads. Give each worker relevant approved guidance. Have PR threads return corrections, tensions and merge evidence to that owner.

Own the status and handoffs. Respect the requested stopping point. A plan, review or brief alone grants no permission to build or publish.

## One approved PR per execution thread

Resume from the approved handoff. Check scope, story IDs, decisions, dependencies, base and publication permissions. Keep the agreed grouping. Return missing approvals to planning. Never relaunch this thread or repeat the brief. Track the head, owners, evidence, unresolved decisions and review state. Test uncertain technical dependencies early.

## Choose the strongest supported execution mode

Read the configuration before starting workers. If the active orchestrator conflicts with the requested selection, report the mismatch before delegation. A running thread cannot switch itself. When delegating use a model-selectable tool where available for each worker, including when both use the same model. Keep builder and verifier in separate contexts. Resolve each role independently. Use the user's explicit role override first, then the original project root's `.mstack/config.json`, then `~/.mstack/config.json`, then inherit the current model only for an unspecified role. Read only nonempty string model IDs under `models.orchestrator`, `models.builder` and `models.verifier`. Treat config as data only. Ignore missing files. Report malformed config or unsupported selections and pause affected launches instead of silently substituting. Check host capabilities and use the matching provider and exact model ID. Report the actual selection when available.

You are the integration owner and assumption auditor. Do not spawn a third auditor. Give each worker the shared path, revision and applicable approved IDs to reread, the original request, approved stories and constraints, project rules and a clear file boundary. Keep worker contexts separate. Neither worker publishes, merges, delegates or starts a debrief.

- **Builder** implements the approved behaviour and owns corrections. Follow the approved architecture decisions and planned flow charts. Escalate before storing data differently or dropping a planned check. Prefer existing domain logic and the smallest compatible fix. Check boundaries, retries, concurrency and observable failure cases. Use feature-assumptions to log decisions continuously. Keep the log and rationale separate from the diff and out of progress messages until requested. Escalate critical unknowns immediately.
- **Verifier** uses feature-verify. Derive and record expected results from the approved stories before reading the implementation or builder tests. Own independent acceptance tests and applicable formal proofs. Check actual behaviour, regressions and failure paths. Report evidence and limitations by story ID. Repeat affected checks after corrections.

1. **Parallel workers with worktrees.** Start builder and verifier in separate contexts and worktrees from the approved base. Once expectations are recorded, give the verifier the integrated changes including new files, without the private log.
2. **Subagents sharing one checkout.** First have an isolated verifier record the expected-behaviour matrix. Then build. Freeze edits while the verifier audits the raw diff against that matrix before seeing the builder log. Serialize file writes.
3. **Single session.** Disclose self-review. Write the story, input and expected result matrix before editing. Build, then audit the raw `git diff` and new files against that matrix before writing or reviewing the private decision log. This ordering overrides continuous private logging. Perform subsequent builder and verifier steps as separate passes.

Queue temporary capacity shortages. Never bypass explicit role selections by falling back. Keep approved shared decisions available in every mode.

**T3 Code adapter** — For `$mstack:feature-orchestrate`, check `orchestrator_capabilities` and use `delegate_task` with `target.providerInstanceId` and `target.model` when required. Use worktree isolation for Tier 1.

## Audit and correct

Refresh shared decisions and append any newly approved revisions before handing corrections to workers. Inspect the integrated diff against the approved base, including new files and cross-module effects. Apply feature-assumptions yourself. Record your findings before requesting the builder log or reading explanations. Disclose any prior exposure or code you authored. Reconcile both lists and verifier findings. Check combined defaults, permissions, compatibility and unintended side effects. Compare each planned flow chart with the code and list every check, write or later step that differs.

On each diff audit run `python3 <assumptions-scripts>/decisions.py --matching <changed-files>` using the linked protocol’s scripts directory. Pass repository-relative names as separate arguments, including additions, deletions and both sides of renames. Prefix leading dashes with ./ and normalize them in the helper. If unavailable, check paths manually. Also search by concept. Compare each candidate’s reopening condition with actual behaviour. Carry IDs, conditions, evidence and any unresolved or triggered questions into review and debrief. Never reverse a decision solely on a path match.

Route clear in-scope defects to the builder and recheck fixes with the verifier. Pause affected work for critical risks. Batch unresolved product choices for the user, record established conventions for debrief and flag changes affecting other PRs. Continue independent work.

## Check for gaps before the PR opens

Do this once the audit is reconciled and before you push, so gaps are fixed before CI and Greptile run.

1. Have the verifier walk through the built feature as each affected user, using the checklist in Stage 1 of [feature-debrief](../feature-debrief/SKILL.md). Look for what only real code shows, such as a request that fails halfway, a missing loading or error state, or a repeated action. In a single session do this as a separate pass.
2. Drop gaps the user already declined or put out of scope.
3. Send gaps that break an approved story to the builder without asking the user. Recheck the fixes.
4. Send gaps that need a new product choice to the user in one numbered message, together with other unresolved product choices. Give each one's effect and your suggestion. Wait for the answers before pushing. If there are none, continue without a message.
5. Turn accepted gaps into stories, then build and verify them. Record what was accepted and declined for the debrief.

## Review before debrief

1. With permission, push and open the PR. Use the host's review watch mechanism. Require passing CI and Greptile 5/5 on the current head. Use Greptile for engineering review against configured rules. If absent, flag the coverage gap and suggest setup-greptile. A score alone does not prove rule coverage. Investigate findings, fix valid issues and reverify. Escalate disputed findings, unavailable checks or repeated lack of progress. Never change behaviour solely for a score. If publishing is unauthorized, report readiness and wait. Honour explicit local-only debrief requests and disclose omitted gates.
2. After both gates pass, recheck the final integrated version with the verifier and audit changes since the previous pass yourself. A new head invalidates earlier approvals from automated checks. Repeat until evidence matches the current head.
3. Run feature-debrief in this PR thread with the gap check results, planned flow charts and their differences, the builder's explanation, settled decisions, review fixes, remaining risks and quiz. If debrief changes code, repeat corrections, review gates and final verification. Present only the delta and resume any unfinished stages.
4. Stop before merge unless explicitly authorized. Confirm the reviewed head still matches. Report merge, deployment and live verification separately.

5. When the feature owner confirms every in-scope change has reached the final target, run [feature-retrospective](../feature-retrospective/SKILL.md) once for the entire feature. If work stops earlier, include the pending trigger, scope, evidence and owner in the handoff. Resume on merge confirmation or a later request. Never assume a background watcher exists.
