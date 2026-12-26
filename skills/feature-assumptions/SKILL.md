---
name: feature-assumptions
description: Log product decisions during implementation or independently discover unapproved defaults and behaviour in a diff. Use for assumption audits, hidden decisions and consolidated product review.
---

# Find decisions that slipped into code

## During implementation

Keep a running log in the task record or agreed project artifact. Include minor choices even when they seem obvious. Each entry needs an ID, story, triggering input, observable outcome, source, alternative, consequence, code pointer and decision state. Separate product approval from evidence that the behaviour exists.

- Pause affected work for unclear permissions, privacy, money, irreversible effects or costly architecture choices. Continue independent work.
- Where allowed, implement reversible defaults provisionally, mark them pending and batch for review before shipping. Respect project rules requiring earlier clarification.
- Record established conventions with their source. Group routine internal details unless they affect behaviour. Existing behaviour establishes precedent only.

## Independent discovery

Start with the original request, accepted revisions and the actual change. Under feature-orchestrate, the main orchestrator performs this pass itself before requesting the builder log. Builders only log decisions. Do not delegate a second audit. For standalone audits, use a fresh reviewer when permitted, withholding the author's rationale and log. Otherwise do a separate pass and label it self-review. For review-only requests make no edits.

1. Establish the base and head. Include relevant staged, unstaged and new files. Trace changed values through callers, storage, jobs and user-visible output. Inspect omitted paths as well as additions.
2. Derive concrete examples for missing, zero, conflicting, delayed and repeated inputs. Check implicit schema defaults, sorting, truncation, timezone, retries, cancellation, partial success, permissions and older clients where relevant. Combine individually small defaults into realistic journeys.
3. Write findings before reading the builder log. Then reconcile both lists against approved stories. Classify as explicit, inherited, provisional, undocumented or contradictory. Cite file and line, evidence and the affected user. Flag uncertainty.
4. Present a numbered batch of unresolved decisions ordered by consequence. Give the current outcome, alternative and recommendation for each. Summarize settled choices with an accessible full record. Ask once for corrections by number. Never infer acceptance from silence.
5. Record the response, update affected stories and recheck code, tests and proofs. Revisit only new or changed decisions.

Example — A missing year selects this year. A past date rolls forward. A correction creates another draft. Check a December invitation for January followed by a correction. Show how many drafts remain and their dates.
