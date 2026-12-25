---
name: feature-brief
description: Before building any new feature, ask the user four questions one at a time, waiting for each answer - what are you building, why is it worth it, who does it impact, and what are you willing to sacrifice - then propose stories, assumptions and verification criteria for approval. Use this whenever the user asks to build, add, create, implement, or ship a feature, screen, flow, or product change, even if they don't name the skill, and before writing any code. Skip it for bug fixes, refactors, and small tweaks unless the user asks for it.
---

# Feature brief

Before you build a feature, get the user to think it through in their own words. Four short answers up front prevent the most expensive mistakes: building the wrong thing, building something nobody needs, forgetting who it affects, and building it bigger than it should be.

The user answers these questions, not you. The point is their thinking, so do not fill in the answers for them.

## When to run it

- Run it when the user asks for a new feature, screen, flow, or product change.
- Skip it for bug fixes, refactors, performance work, copy tweaks, and other small changes, unless the user asks for a brief.
- If the user says "skip", "just build it", or similar, skip it and start the work.
- If the request already answers some of the questions, quote what they said for those and ask only the rest.

Do not edit files or write code until the user has confirmed the brief. Reading code to understand the area is fine and can help you ask sharper follow-ups.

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

After the fourth answer is settled, write the brief one time:

```
## Feature brief
**Building:** ...
**Why:** ... (success looks like: ...)
**Impacts:** ...
**Sacrificing:** ...
**Scope for this version:** the 3–6 things you will build
**Out of scope:** what you will not build, based on the sacrifices
```

Include a compact review with the brief. Keep it in the conversation until file edits are authorized.

- Number each user journey. State actor, trigger, expected outcome, failure behaviour and an observable acceptance example. Preserve exact constraints and distinguish requirements from proposals.
- List assumptions with source, alternative, consequence and recommended choice. Separate product choices from technical claims. Identify the cheapest way to falsify each important claim and mark untested dependencies.
- Challenge the draft against the original request and existing behaviour before presenting it. Use a fresh reviewer when authorized and available. Surface conflicts and missing decisions. For important deterministic rules, describe the invariant and a violating example in plain language.
- Ask for decisions on unresolved choices together. Clarify that approval covers the stated proposals. Keep unknown capabilities unverified.

End with: "Reply 'go' to start building, or tell me what to change."

## Step 3: Confirm

- If the user says "go" (or anything like it), start the work.
- If they correct something, do not send the whole brief again. Show only the lines that changed, in their new form, and ask "Go?" again.

## Step 4: Build to the brief

- For a multi-part build, hand the approved stories to feature-orchestrate if available and let it own the remaining workflow. Do not repeat the brief. Respect planning-only requests.
- Otherwise log decisions as they arise. Before debrief, audit the diff for unrecorded behaviour and verify each story with evidence. Use feature-assumptions and feature-verify when available.

- Keep to the scope. If you find something worth adding that is out of scope, mention it and ask instead of building it.
- Use the sacrifices to decide trade-offs. If the user said polish can wait, don't spend time on animations. If they said an edge case can wait, note it rather than solving it.
- When the feature is done, run the `feature-debrief` skill if it is available, and check the result against this brief.
