---
name: feature-brief
description: Before building any new feature, ask the user four questions and wait for their answers - what are you building, why is it worth it, who does it impact, and what are you willing to sacrifice - then use the answers to scope the work. Use this whenever the user asks to build, add, create, implement, or ship a feature, screen, flow, or product change, even if they don't name the skill, and before writing any code. Skip it for bug fixes, refactors, and small tweaks unless the user asks for it.
---

# Feature brief

Before you build a feature, get the user to think it through in their own words. Four short answers up front prevent the most expensive mistakes: building the wrong thing, building something nobody needs, forgetting who it affects, and building it bigger than it should be.

The user answers these questions, not you. The point is their thinking, so do not fill in the answers for them.

## When to run it

- Run it when the user asks for a new feature, screen, flow, or product change.
- Skip it for bug fixes, refactors, performance work, copy tweaks, and other small changes, unless the user asks for a brief.
- If the user says "skip", "just build it", or similar, skip it and start the work.
- If the request already answers some of the questions, quote what they said for those and ask only the rest.

Do not edit files or write code until the user has answered. Reading code to understand the area is fine and can help you ask sharper follow-ups.

## Step 1: Ask the four questions

Send one message with all four questions, numbered, so the user can answer in one reply. Add one short line under each on what a good answer covers. Use this shape:

> Before I build this, answer these four. A sentence or two each is enough.
>
> 1. **What are you building?** The feature in one or two sentences, from the user's point of view. What can someone do after this ships that they can't do now?
> 2. **Why is it worth it?** The problem it solves or the goal it moves. How will you know it worked?
> 3. **Who does it impact?** The people who use it, and anyone else it touches: other user types, admins, support, older app versions, existing data.
> 4. **What are you willing to sacrifice?** What you'll give up to ship it: scope, polish, edge cases, platforms, speed, or time. What can wait for a later version?

Then stop and wait for the reply.

## Step 2: Check the answers

Read the answers and push back once, briefly, if an answer is too vague to act on. Common cases:

- **What**: a solution with no user outcome ("add a table") → ask what the user does with it.
- **Why**: "users want it" or "it's cool" → ask what problem it solves or what number it moves.
- **Who**: "everyone" → ask who uses it most, and whether anyone is affected without using it (guests vs hosts, old app versions, existing records).
- **Sacrifice**: "nothing" → point out that something always gives (scope, time, or edge cases), and ask which.

Also flag a conflict if you see one, for example a "sacrifice" that removes the thing the "why" depends on.

Ask at most one round of follow-ups. If the user says it's fine as is, accept it and move on.

## Step 3: Write the brief and confirm

Write back a short brief based on their answers:

```
## Feature brief
**Building:** ...
**Why:** ... (success looks like: ...)
**Impacts:** ...
**Sacrificing:** ...
**Scope for this version:** the 3–6 things you will build
**Out of scope:** what you will not build, based on the sacrifices
```

Ask the user to confirm or correct it. After they confirm, start the work.

## Step 4: Build to the brief

- Keep to the scope. If you find something worth adding that is out of scope, mention it and ask instead of building it.
- Use the sacrifices to decide trade-offs. If the user said polish can wait, don't spend time on animations. If they said an edge case can wait, note it rather than solving it.
- When the feature is done, run the `feature-debrief` skill if it is available, and check the result against this brief.
