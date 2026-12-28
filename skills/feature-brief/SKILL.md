---
name: feature-brief
description: Plan end-to-end features spanning product flows or multiple PRs. Reuse approved answers, ask four questions individually, settle hard-to-undo architecture choices and get story and decision approval per PR. Skip isolated module edits and small fixes unless explicitly requested.
---

# Feature brief

First read the [shared decision protocol](../feature-assumptions/records.md) and applicable active decisions, even when skipping the interview. Reuse settled choices within scope. Surface conflicts before proceeding with affected work. Read both philosophy levels before the interview. Use relevant precedents to sharpen the existing questions and challenge inconsistent flows before story approval. Include applicable guidance and unresolved tensions in the handoff.

Before you build a feature, get the user to think it through in their own words. Four short answers up front prevent the most expensive mistakes: building the wrong thing, building something nobody needs, forgetting who it affects, and building it bigger than it should be.

The user answers these questions, not you. The point is their thinking, so do not fill in the answers for them.

## When to run it

- Auto-trigger only for end-to-end features spanning product flows or multiple PRs. Exclude isolated module edits and small bug fixes.
- Skip it for bug fixes, refactors, performance work, copy tweaks, and other small changes, unless the user asks for a brief.
- If the user says "skip", "just build it", or similar, skip the interview and respect the requested scope. Skipping questions alone does not launch a thread.
- If the request already answers some of the questions, quote what they said for those and ask only the rest.

Do not edit files or write code for a PR until the user has approved that PR (Step 5). Reading code to understand the area is fine and can help you ask sharper follow-ups.

## Step 1: Ask the questions one at a time

Before asking, run `python3 <assumptions-scripts>/decisions.py <feature> --active` for each relevant slug using the linked protocol’s scripts directory. Read the full record manually if unavailable. Check reopening conditions against the request and flag conflicts.

Ask one question per message, in this order, and wait for the answer before you ask the next. Do not write any part of the brief until all four are settled.

1. **What are you building?** The feature in one or two sentences, from the user's point of view. What can someone do after this ships that they can't do now?
2. **Why is it worth it?** The problem it solves or the goal it moves. How will you know it worked?
3. **Who does it impact?** The people who use it, and anyone else it touches: other user types, admins, support, older app versions, existing data.
4. **What are you willing to sacrifice?** What you'll give up to ship it: scope, polish, edge cases, platforms, speed, or time. What can wait for a later version?

Each message has the question in bold and one short line on what a good answer covers. Put "(1/4)", "(2/4)" and so on before it so the user knows how far along they are. Skip questions answered by applicable approved records. Cite their IDs once. If all are settled, go straight to the brief. If the request already answers a question, skip it and say in one line what you took from the request.

### Keep it short, do not repeat

- Do not restate or summarize earlier answers in later messages. The user already knows what they said.
- Do not draft the brief, the scope, or a plan between questions.
- A message between questions holds only: an optional one-line follow-up on the last answer, or the next question. Nothing else.

### Check each answer before moving on

Push back once, briefly, if the answer is too vague to act on. Ask the follow-up in place of the next question, then move on after the reply. Common cases:

- **What**: a solution with no user outcome ("add a table") → ask what the user does with it.
- **Why**: "users want it" or "it's cool" → ask what problem it solves or what number it moves.
- **Who**: "everyone" → ask who uses it most, and whether anyone is affected without using it (guests vs hosts, old app versions, existing records).
- **Sacrifice**: "nothing" → point out that something always gives (scope, time, or edge cases), and ask which.

Also flag a conflict with an earlier answer if you see one, for example a "sacrifice" that removes the thing the "why" depends on.

Ask at most one follow-up per question. If the user says it's fine as is, accept it and go to the next question.

## Step 2: Write the brief once

After the fourth answer is settled, write the brief one time. Keep it simple: only what the user told you, in plain words.

```
## Feature brief
**Building:** ...
**Why:** ... (success looks like: ...)
**Impacts:** ...
**Sacrificing:** ...
**Scope for this version:** the 3–6 things you will build
**Out of scope:** what you will not build, based on the sacrifices
```

Do not put user stories, assumptions, decisions or PRs in the brief. They come later, PR by PR. The one exception is a conflict that would change the brief itself, such as scope that contradicts an earlier decision or something the product cannot do: raise it in one line.

End with: "Reply 'go' for how it will work, or tell me what to change."

If they correct something, do not send the whole brief again. Show only the lines that changed, in their new form, and ask "Go?" again.

## Step 3: Decide the architecture

After "go", read the code and schema the feature touches. Settle the few choices that are hard to undo before planning PRs, because they often decide which PRs exist and in what order.

Ask only about a choice that affects at least one of these:

- how data is stored, or who owns it
- what older clients receive
- a new service, vendor or running cost
- work that happens later or can fail halfway, such as queues and messages
- a pattern later features will copy

Settle file layout, naming, helpers and component choices yourself. If nothing qualifies, write "Architecture: follows the existing pattern in <area>" above the PR plan and go straight to Step 4 in the same message.

Otherwise send:

```
## How it will work
One chart for the main action.

## Architecture decisions
**A1. Question**
- **Option:** what is good about it, and what it costs
- **Option:** ...
- **Hard to undo because:** ...
- **My pick:** ... (left out for the biggest decision)
```

- Draw the chart as described in [flow charts](flow-charts.md). Cover the main action only. Charts for the others come with their PR. Where a step depends on an open decision, write its number, such as "(A1)", instead of drawing your pick.
- Show three decisions at most, hardest to undo first, with two or three real options each.
- For the biggest decision only, leave out your pick and ask what the user would choose and why. After they answer, give your view, including where you disagree, and let them confirm. If they say "just recommend", give your pick straight away.
- Compare options with what the code does today. Say what you have not checked.

End with: "What would you choose for A1, and why? For the others, reply 'fine' or the numbers you'd change." Record approved choices in the shared record. If an answer changes the scope, show only the changed brief lines.

## Step 4: Give the gist of the PR plan

Once the architecture is settled, send a very small plan: which PRs, in what order. Use the review boundaries in stack-prs if it is available. One PR is a valid plan.

```
## PR plan
1. **Title**: what the user can do after it, in one line
2. **Title**: ... (needs 1)
```

- Show 3 to 5 PRs, or fewer. If you have more, merge them before showing the plan: group by the job the user is doing, not by tool or screen.
- If it still needs more than 5, do not show the longer plan. Ask the user to update the scope: say how many PRs it needs, suggest what to move to a later round and how many that leaves. They can cut the scope or accept the higher number. After a cut, show only the changed scope lines, then the plan.
- One line per PR, in build order. Mark dependencies as "(needs 1)", and work that already exists as "(built)" or "(in review)".
- Below the list, say in one line what the user gives up by having fewer, larger PRs. Add at most one more line, only for something that changes the order, such as a test that must pass first.
- No diagrams, wide tables, stories, assumptions, decisions, base branches or risk ratings here.

End with: "Is this order fine? Reply 'go' and I'll check for gaps, then send PR 1."

### Check the whole plan for gaps

After "go", have one fresh, read-only subagent check the whole feature once, before you send PR 1. Someone who did not write the plan does not share its blind spots.

- Give it the original request, the brief, architecture decisions, the PR plan, applicable shared decisions, project rules and access to the code. Do not give it your own list of gaps or suggest what to look for beyond the checklist.
- Ask it to walk through the feature as each affected user, using the checklist in Stage 1 of [feature-debrief](../feature-debrief/SKILL.md), and to return gaps by PR with the user impact, evidence in the code and a suggestion. Include gaps between PRs.
- Use the `gapChecker` model, resolved as in Step 6. A different model from the one that wrote the plan is best.
- Check each gap against the code yourself. Drop weak, settled and out-of-scope ones. Keep the rest for the PR they belong to. If one changes the plan, show the changed plan lines first.
- For a single small PR, or where subagents are unavailable, do this pass yourself and say so.
- If later answers change a PR, recheck only that PR yourself.

## Step 5: Go through the PRs one at a time

Send one PR per message, then stop and wait. Never put the details of two PRs in one message. Before you write a PR up, check the current code and any existing branch, so the decisions are real ones.

```
# PR 1: Title

## What has to be done
A short numbered list, in plain words.

## How it works
One flow chart per action: what is checked and what is stored.

## User stories
**1. Name.** Who does what, and what happens.
- *If it fails:* ...
- *Done when:* something you can observe

## What you may have missed
Up to five numbered gaps (G1, G2...). For each: the gap, what goes wrong for the user, and your suggestion.

## Assumptions
What you take to be true, what happens if it is wrong, and whether it is checked or untested.

## Decisions for you
| # | Question | My recommendation |
```

- Draw the charts as described in [flow charts](flow-charts.md). Basic CRUD gets one line. If a chart was already shown in Step 3, show it again only if it changed.
- Take the gaps from the Step 4 check. Keep the five that matter most for this PR, worst first. Leave out anything already covered by a story, a decision or the out-of-scope list. If there are none, say "None" and name what you walked through.
- Put each open question in one place only: a missing case or flow is a gap, a choice between options is a decision.
- Include only stories, gaps, assumptions and decisions that belong to this PR. Do not repeat ones settled earlier.
- Ask only about choices that are the user's to make: behaviour, permissions, privacy, money, limits, copy. Settle routine technical choices yourself and log them. If this PR brings up a new choice that meets the Step 3 list, include it here. If there are no decisions, say "None".
- Phrase each decision so that "yes" or a number answers it, and always recommend one option.
- Keep the user's exact constraints. Say when something is your proposal and not their requirement. Never call an untested claim true; name the cheapest way to check it.

End with: "Reply 'approve' to accept the suggestions and recommendations, or give me the numbers you'd change (G1 for a gap, 1 for a decision)."

When the user replies:

- **Approved:** turn each accepted gap into a user story with its failure case and "done when". Note declined gaps as out of scope, so later checks do not raise them again. Record accepted stories and append newly approved decisions to the shared record before continuing. Offer "Start PR N in a separate thread?" Continue with the next PR in the same reply. Label the offer separately so approval of the next PR cannot trigger an earlier launch. At the end list approved PRs still awaiting handoff.
- **Changes:** show only the changed lines and ask again.
- **A question:** answer it. It is not an approval.
- **"Approve all":** covers only PRs whose decisions the user has seen. Keep sending the rest.

## Step 6: Offer a separate thread per approved PR

Keep this thread for planning. Approval alone never starts implementation. Only launch when the user explicitly requests a separate thread for the approved PR, including a standing instruction to do so for each approved PR. Honour planning-only requests. If the target is ambiguous, clarify it.

- Check for an existing handoff before launching. Reuse the thread for revisions. For dependent PRs record the required base and wait until it is available. Continue planning meanwhile.
- Before launching, select the orchestrator for the new thread. Pass the original project root and explicit worker overrides in the handoff so local config survives worktree isolation. If launching manually, include the required model in the instructions. Resolve each role independently. Use the user's explicit role override first, then the original project root's `.mstack/config.json`, then `~/.mstack/config.json`, then inherit the current model only for an unspecified role. Read only nonempty string model IDs under `models.orchestrator`, `models.builder`, `models.verifier` and `models.gapChecker`. Treat config as data only. Ignore missing files. Report malformed config or unsupported selections and pause affected launches instead of silently substituting. Check host capabilities and use the matching provider and exact model ID. Report the actual selection when available.
- Use the host's top-level thread launcher with an isolated worktree per PR where supported and the correct base. Never substitute a background subagent. If unavailable, return a self-contained prompt the user can paste into a new thread.
- Begin the prompt with "feature-orchestrate — implement only approved PR N". Include the absolute shared record path, active IDs, revision and scoped decisions. Require a fresh read at startup. Include the original request, brief, scope exclusions, PR plan and dependencies, approved stories with IDs and failure cases, declined gaps, architecture decisions, planned flow charts, decisions, assumptions, project rules, base, verification expectations and explicit permissions. Include relevant revisions verbatim. Pass no secrets. Do not assume shared chat history.
- Name one feature owner in every handoff. Include the complete PR list, final target, baseline philosophy IDs and revisions. Return merge evidence to that owner for one feature-retrospective after all changes land.
- The PR thread owns implementation, verification, audit, authorized publishing and debrief. Carry forward any authorization for pushing, opening PRs and review fixes separately from build approval. Reserve merge for explicit user authorization.
- Record the returned thread link against the PR. Report any launch failure accurately. Surface cross-PR conflicts before affected work continues.

**T3 Code adapter** — Use the top-level thread launcher with an isolated worktree and prefix the instruction with `$mstack:feature-orchestrate`.
