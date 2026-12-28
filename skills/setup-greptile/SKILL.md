---
name: setup-greptile
description: Set up or refresh repository-specific Greptile engineering review rules when requested.
---

# Configure engineering review

Inspect tracked architecture docs, project instructions, representative code, tests, CI and existing Greptile settings including legacy greptile.json and nested .greptile directories. Identify actual module boundaries, compatibility contracts and failure modes. Respect local-only instructions. Keep product and feature philosophy local. Never turn preferences into mandatory engineering checks. Never publish private decision records or ignored docs as review context.

Create or update a clearly delimited section between `<!-- mstack:engineering -->` and `<!-- /mstack:engineering -->` in root `.greptile/rules.md`. Preserve unrelated content and custom edits. On reruns reconcile in place and avoid duplicates. Use nested rules.md only for module-specific checks, accounting for inherited rules. Leave settings, triggers and scores alone. If legacy configuration would be displaced, explain the conflict before migrating. Use only tracked, accessible paths for references.

Adapt these checks into short rules with repository examples. For each finding require a changed line, a concrete failure or maintenance cost and the smallest compatible correction. Skip speculative rewrites, style preferences and unrelated debt.

- Trace the root cause and identify simpler existing code when new abstractions or duplicated business rules can diverge.
- Check domain invariants, ownership boundaries, authorization and old-client contracts across callers.
- Trace concurrent writes, retries, partial failures and duplicate side effects. Identify the failing sequence.
- Flag unbounded queries, repeated work and unexplained limits when they cause a concrete regression.
- Identify missing behavioural coverage for changed outcomes and tests that pass despite a broken user flow.

Check the diff, inherited scope and referenced paths. Confirm a second pass would make no changes. Report files, coverage and any remaining integration steps. Local rules take effect only when available to the configured reviewer. Do not claim a live review without evidence or publish without permission.
