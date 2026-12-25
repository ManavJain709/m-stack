---
name: feature-brief
description: Before building any new feature, ask the user four questions one at a time, waiting for each answer - what are you building, why is it worth it, who does it impact, and what are you willing to sacrifice - then write a short brief, give a small PR plan, and go through the PRs one at a time with user stories, assumptions and decisions for approval. Use this whenever the user asks to build, add, create, implement, or ship a feature, screen, flow, or product change, even if they don't name the skill, and before writing any code. Skip it for bug fixes, refactors, and small tweaks unless the user asks for it.
---

# Feature brief

Before you build a feature, get the user to think it through in their own words. Four short answers up front prevent the most expensive mistakes: building the wrong thing, building something nobody needs, forgetting who it affects, and building it bigger than it should be.

The user answers these questions, not you. The point is their thinking, so do not fill in the answers for them.

## When to run it

- Run it when the user asks for a new feature, screen, flow, or product change.
- Skip it for bug fixes, refactors, performance work, copy tweaks, and other small changes, unless the user asks for a brief.
- If the user says "skip", "just build it", or similar, skip it and start the work.
- If the request already answers some of the questions, quote what they said for those and ask only the rest.

Do not edit files or write code for a PR until the user has approved that PR (Step 4). Reading code to understand the area is fine and can help you ask sharper follow-ups.

## Step 1: Ask the questions one at a time

Ask one question per message, in this order, and wait for the answer before you ask the next. Do not write any part of the brief until all four are settled.

1. **What are you building?** The feature in one or two sentences, from the user's point of view. What can someone do after this ships that they can't do now?
2. **Why is it worth it?** The problem it solves or the goal it moves. How will you know it worked?
3. **Who does it impact?** The people who use it, and anyone else it touches: other user types, admins, support, older app versions, existing data.
4. **What are you willing to sacrifice?** What you'll give up to ship it: scope, polish, edge cases, platforms, speed, or time. What can wait for a later version?

Each message has the question in bold and one short line on what a good answer covers. Put "(1/4)", "(2/4)" and so on before it so the user knows how far along they are. Start the first message with one line: "Before I build this, four quick questions, one at a time." If the request already answers a question, skip it and say in one line what you took from the request.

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

End with: "Reply 'go' for the PR plan, or tell me what to change."

If they correct something, do not send the whole brief again. Show only the lines that changed, in their new form, and ask "Go?" again.

## Step 3: Give the gist of the PR plan

After "go", read the code the feature touches and send a very small plan: which PRs, in what order. Use the review boundaries in stack-prs if it is available. One PR is a valid plan.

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

End with: "Is this order fine? Reply 'go' and I'll send PR 1."

## Step 4: Go through the PRs one at a time

Send one PR per message, then stop and wait. Never put the details of two PRs in one message. Before you write a PR up, check the current code and any existing branch, so the decisions are real ones.

```
# PR 1: Title

## What has to be done
A short numbered list, in plain words.

## User stories
**1. Name.** Who does what, and what happens.
- *If it fails:* ...
- *Done when:* something you can observe

## Assumptions
What you take to be true, what happens if it is wrong, and whether it is checked or untested.

## Decisions for you
| # | Question | My recommendation |
```

- Include only stories, assumptions and decisions that belong to this PR. Do not repeat ones settled earlier.
- Ask only about choices that are the user's to make: behaviour, permissions, privacy, money, limits, copy. Settle routine technical choices yourself and log them. If there are no decisions, say "None".
- Phrase each decision so that "yes" or a number answers it, and always recommend one option.
- Keep the user's exact constraints. Say when something is your proposal and not their requirement. Never call an untested claim true; name the cheapest way to check it.

End with: "Reply 'approve' to accept the recommendations, or give me the numbers you'd change."

When the user replies:

- **Approved:** start a subagent on that PR in its own checkout, then send the next PR in the same reply. The user reviews the next PR while this one is built. Without subagents, ask whether to build now or finish reviewing the other PRs first.
- **Changes:** show only the changed lines and ask again. Start nothing until the PR is approved.
- **A question:** answer it. It is not an approval.
- **"Approve all":** this covers only PRs whose decisions the user has seen. Keep sending the rest.

Approving a PR covers building it. It does not cover pushing, opening a PR or merging, unless the user said so.

If a PR needs an earlier one that is not finished, still review it with the user, but start its subagent only when the earlier work is ready to build on. If a build turns up something that changes an approved decision, or a later PR, tell the user before going on.

## Step 5: Build to the approved PRs

- Give each subagent the brief, its PR's approved stories and decisions, the project rules, and the instruction to log every new decision. It must not push or start its own debrief.
- For several PRs running at once, use feature-orchestrate if available to track them. Do not repeat the brief or re-ask settled decisions.
- Before debrief, audit the diff for unrecorded behaviour and check each story with evidence. Use feature-assumptions and feature-verify when available.
- Keep to the scope. If you find something worth adding that is out of scope, mention it and ask instead of building it.
- Use the sacrifices to decide trade-offs. If the user said polish can wait, don't spend time on animations. If they said an edge case can wait, note it rather than solving it.
- When a PR is done, run the `feature-debrief` skill for it if it is available, and check the result against its approved stories. Do not interrupt a PR the user is still reviewing: finish that exchange first.
