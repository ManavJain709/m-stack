# The last seat

[Try the interactive version](walkthrough.html) by opening the HTML file locally. This fictional run uses illustrative evidence.

> “Give guests a way to request a spot when my event fills up.”

## Brief and plan

The planner finds no prior decisions. It asks one question at a time, reusing the prompt for the first answer.

| Question | Host |
| --- | --- |
| What are we building? | “A waitlist for full events. I choose who gets in.” |
| Why? | “I lose requests in chat when someone cancels.” |
| Who is affected? | “Guests, their companions and hosts. Keep existing RSVPs intact.” |
| What can wait? | “Skip automatic promotion and notifications.” |

Guests request a place and hosts approve groups that fit. Success means the host can fill a cancellation without searching chat. The host approves each PR separately.

1. **Request a place** (S1). Save one pending request per guest, including retries.
2. **Review a group** (S2). Build on PR 1. Show party size and approve the whole group or leave everyone pending.
3. **See the result** (S3). Build on PR 2. Show pending or confirmed status after refresh.

## A decision changes

During PR 2 planning the host clarifies that companions need seats. The approval owner appends the second entry to `context/decisions/waitlist.md`.

```md
## waitlist-001 | 2026-12-25 | PR 2, S2
- Choice: Reserve one seat per request.
- Reason: Guests were expected to come alone.
- Paths: src/waitlist/**, src/capacity.py
- Reopen when: Guests can bring companions.
- Source: Host approved the initial plan.
- Supersedes: none

## waitlist-002 | 2026-12-26 | PR 2, S2
- Choice: Count every guest and companion. Approve only whole groups.
- Reason: Each person needs a seat.
- Paths: src/waitlist/**, src/capacity.py
- Reopen when: Hosts can split a group.
- Source: Host approved revised S2.
- Supersedes: waitlist-001
```

Only waitlist-002 is active. A change to `src/capacity.py` prompts the reviewer to check for split approvals. The host still requires whole groups.

## What the verifier caught

Before seeing the implementation the verifier writes down the boundary case. With 9 of 10 seats taken, a guest plus one companion must remain pending. The builder checked only the lead guest. The orchestrator compares the diff with S2 before asking for the builder’s reasoning.

- S2 failed — `test_output` · `python3 -m unittest tests.test_waitlist.TestApproval.test_last_seat` → `AssertionError: 'confirmed' != 'pending'`.
- After counting both people, the same command returns `Ran 1 test ... OK` (`test_output`). This covers the example only.
- S3 — `manual_check_required` · Refresh an older client after approval and check that it displays the confirmed party.

## Condensed debrief

1. **What you may have missed** — The older client may still show pending after refresh.
2. **Decisions** — Keep groups together. A smaller group can use the last seat.
3. **Change report** — S2 passed the last-seat test. S3 remains unverified on older clients (`manual_check_required`). Publication and merge are separate decisions.
4. **Quiz** — What happens if a guest plus one requests the last seat? What happens if the same guest retries the request?

<details><summary>Answers</summary>Both people stay pending. A retry leaves one request.</details>
