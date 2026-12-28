---
name: feature-verify
description: Verify approved stories and technical assumptions against implementation evidence. Use for independent acceptance checks, behavioural parity, formal proof planning or post-correction verification.
---

# Verify behaviour

First read the [shared decision protocol](../feature-assumptions/records.md) and applicable active decisions. Reuse settled choices within scope. Surface conflicts before proceeding with affected work. Read both levels of philosophy. Test approved behaviour independently. Report philosophical tensions separately from failed acceptance checks. A preference alone cannot fail a test.

Pin the story revision, code version and environment. Derive expected results from the request, approved examples and established product behaviour before reading the author's tests. Flag conflicts instead of choosing quietly. Prefer an authorized independent reviewer. Identify self-review explicitly.

## Choose evidence for each claim

- Product preference — cite the user's decision or mark open. A passing test cannot approve a default.
- Deterministic rule — state the domain, preconditions, invariant and counterexample first. For critical supported logic use PDD Kit or an available verifier. Check that valid inputs exist, boundary cases are included and an intentionally wrong example violates the rule. Run the verifier on the actual function. Record command, result, trusted dependencies and exclusions. A separate model proves only that model. If unavailable, report unproved and use boundary or property tests. Never weaken a rule to pass.
- Existing behaviour — run both surfaces on the same fixture and compare values and meanings. For example one reply with two companions means one reply and three attendees. Include an independently calculated expectation when both share a helper.
- Persistence or external effects — exercise retries, simultaneous requests and partial failures in an isolated environment. Inspect stored state and queued effects. A proof of a predicate alone cannot establish delivery behaviour.
- Client capability — try the actual client with a harmless action. Distinguish documentation, mocks and observed runs. Avoid real sends and production writes without authorization.

## Return evidence

Prose alone never verifies a claim. Attach one or more explicit tags per criterion, with concrete evidence for the current version.

- `test_output` — exact command run and observed result or relevant output.
- `diff_line` — file and line range implementing the specific change.
- `runtime_trace` — observed log, HTTP response or UI result with reproduction context.
- `static_analysis` — inspected paths and line ranges plus the reasoning or analyzer result.
- `formal_proof` — property, proof artifact, command, result and assumptions.
- `manual_check_required` — specify the missing check and expected result. The claim remains unverified even alongside other tags until checked.

Source evidence supports inspection claims only. Require execution evidence for runtime outcomes. Record intent separately by decision ID.

Give one row per criterion with story ID, input, expected, observed, evidence pointer or reproduction command, status and remaining limits. Use inspected, proved, tested, failed, blocked or unchecked. Show failures and unknowns first. For visible flows include a short demo when useful, clearly labelled live or simulated. Redact private data.

Check the integrated change and relevant regressions. Reproduce ambiguous failures on the base. After edits invalidate affected results and rerun them against the new version. Keep unresolved assumptions visible even when every test passes.
