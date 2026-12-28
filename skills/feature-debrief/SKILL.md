---
name: feature-debrief
description: After you finish building a feature, fix, or refactor, run this as a step-by-step debrief, one stage per message, waiting for the user each time - first what they missed in their request (with reasons) for them to accept or act on, or only new gaps if these were checked earlier, then every decision and assumption you made for them to confirm, then a report on the change with flow charts, then a quiz that checks the user really understands what changed, and last one new idea to learn if the change has one. Small fixes get one short report instead. Use it right after any non-trivial code change is done, and whenever the user says "feature debrief", "post feature review", "wrap up", "walk me through what you did", "what did you assume", "quiz me", or "make sure I understand this change", even if they don't name the skill.
---

# Feature debrief

First read the [shared decision protocol](../feature-assumptions/records.md) and applicable active decisions. Reuse settled choices within scope. Surface conflicts before proceeding with affected work. Include relevant product and feature tensions, corrections and trade-offs in the existing stages. Hand these to the feature owner for the post-merge retrospective. Do not promote lessons during PR review.

You just built something. The user now owns code they did not write line by line. This debrief closes that gap in stages, one at a time: what their request left out, what you decided for them, what changed, a check that they understand it, and one new idea to learn when there is one.

Write for the person who will maintain this code, review the PR, or get paged about it. Be specific and honest. A review that says "everything went great" does not help them.

## Step 1: Gather the facts first

Run once per coherent business flow across commits and agents. Use the original builder's explanation where available. Reconcile the approved stories, assumption audit and verification report against the latest diff. If missing, derive undocumented choices from the diff before reading the author's reasoning and check expected versus observed outcomes. Identify missing independent review. Recheck affected stories and proofs after any correction.

Do not write the review from memory. Look at what actually changed:

- Run `git status` and `git diff` (plus `git diff --staged`, and `git log` / `git diff <base>...HEAD` if the work is already committed) to see every changed file.
- Re-read the user's original request and any later corrections in the conversation. If a feature brief was written before the build (from the `feature-brief` skill), use it: check what was built against its scope, and note anything that drifted from it.
- Read the project rules the change had to follow (`AGENTS.md`, `CLAUDE.md`, contributing docs). Gaps against these rules belong in Stage 1.
- Note what you actually ran to check the work (typecheck, tests, a build, the app on a device) and what you did not run.

If there is no diff and no feature in the conversation, say so and ask which change to review. Do not invent one.

## Step 2: Choose the short report or the full debrief

Use the **short report** for a small change: a bug fix, refactor or edit to one behaviour that had no feature brief. Send it in one message with no quiz:

- **What changed:** before → after, in one or two lines, with a [flow chart](../feature-brief/flow-charts.md) only if a check or a write changed.
- **Decisions and assumptions:** only ones the user might disagree with, and every unverified one.
- **Checked:** what you ran, its result and what you did not run.
- **Still open:** real gaps and every `manual_check_required` item, or "nothing".

If a bug had a surprising cause, add one line offering [Something new](something-new.md).

Use the **full debrief** when the change had a brief, when the user asks for it, or when even a small change affects permissions, privacy, money, stored data structure, or messages and other effects outside the app.

## Step 3: Run the full debrief, one stage per message

Do not send the whole debrief at once. Send one stage, end the message with its question, and stop. Move to the next stage only after the user replies. Do all of Step 1 before Stage 1, so every stage rests on the same facts.

If the user asks to see everything at once, or says "skip" to a stage, do what they ask.

### Stage 1: What you may have missed

**If gaps were already checked** in the brief and again before the PR opened, list only what is new since then: gaps caused by review fixes, and ones the earlier checks missed. Do not repeat accepted or declined gaps. If nothing is new and no item below needs attention, say so in one line and send Stage 2 in the same message. Suggest a follow-up PR for each new gap by default. Suggest changing this PR only for a serious problem, such as lost data, wrong permissions, a privacy leak, a money error or a broken main flow.

**If either check did not happen**, do the full walkthrough below.

Automatically include every `manual_check_required` item with story ID, missing check and consequence. Include triggered or uncertain reopening conditions from the audit.

Act as a product reviewer looking at the feature the user asked for. What did the user not think of that this feature still needs? These are things the feature is still missing, not a list of what you did. Things you already handled go in Stage 2 as decisions.

Walk through the feature as a real user would, screen by screen and step by step, and look for:

- **Edge cases that aren't covered**: empty data, one item vs many, very long names or text, duplicates, the same action done twice, past or future dates, time zones, slow or offline network, a request that fails partway, two people editing at once, a deleted or missing related record, a user without permission.
- **Design that needs to be added**: loading, empty, error, and success states; disabled and pending states on buttons; confirmation before destructive actions; feedback after an action (toast, haptic, updated count); how the screen looks with long content or on a small screen; dark mode; accessibility labels.
- **Missing flows around the feature**: how a user finds it, how they undo or edit it, what happens when they come back later, notifications or reminders it should trigger, the matching view for the other side (host vs guest, sender vs receiver).
- **Product questions nobody answered**: who is allowed to do this, limits (how many, how often), what happens on delete, what old app versions see.

For each item, give:

- **The gap**: one line.
- **Why it matters**: one line on what goes wrong for the user if it stays.
- **Suggestion**: a concrete fix (for example "add an empty state: 'No guests yet' with an **Invite guests** button").

Number the items so the user can answer by number. Put the items that affect the most users or cause the worst failure first. Mark small, safe ones as **quick fix**. Only list gaps that apply to this feature. If you truly found nothing, say "Nothing significant" and name what you walked through.

End the message with: "Are you fine leaving these as they are? Reply with the numbers you want me to build or change, or 'fine' to move on." Then stop.

When the user replies:

- If they pick items to build, build them now, or note them as follow-ups if they agreed to that, then re-check the diff. Changes made here count in the later stages.
- If they push back on an item, discuss it briefly.
- Once they are fine, go to Stage 2.

### Stage 2: Decisions and assumptions

Append newly confirmed or revised choices to the shared record after the user responds. Group previously reviewed choices in a short recap with a pointer to the decision record. Explain each new or changed choice and show how small defaults interact. If all are settled, say so and continue to Stage 3 without another approval. The user only confirms or objects; they do not have to give reasons.

- **Decisions**: choices where you picked between real options (library, data shape, where code lives, naming, UX behavior, what to leave out). For each one, give the choice, the main other option, and why you picked this one.
- **Assumptions**: things you took to be true (how the user wants it to behave, what data looks like in production, that an API behaves a certain way). For each one, say why you assumed it and mark it **verified** (say how you checked) or **unverified**. Do not hide unverified ones; they matter most.

Number the items. Put the decisions that are hardest to reverse, or that the user would most likely disagree with, at the top.

End the message with: "Are you fine with these? Reply 'fine' to move on, or with the numbers you disagree with. You don't need to give reasons." Then stop.

When the user replies:

- If they disagree with a decision, change the code to match and re-check the diff.
- If they say "fine", treat every decision as accepted. An assumption about what the user wants is now settled. An assumption about how something works or what data looks like is **accepted, still unverified**: approval is not evidence, so keep it visible in Stage 3 under risks. Do not ask them to explain.
- If they question an item, answer it.
- Once they are fine, go to Stage 3.

### Stage 3: Change report

Carry every `manual_check_required` item into this report. Keep unresolved checks under risks even after approval. For resolved items show replacement evidence. Report reopening outcomes by ID.

Lead with failed or unverified stories, then link each remaining outcome to evidence. Distinguish formal proof, exercised examples and untested assumptions. Report the change as it stands now, including anything changed in Stages 1 and 2.

- **Summary**: two or three sentences on what the feature does now, in user terms.
- **Before → after**: the behavior change, for the user and for the system.
- **Files changed**: group them by area (API, database, mobile, web, shared, docs, tests). Give each file one line on its role. Link files by path.
- **How it works**: one [flow chart](../feature-brief/flow-charts.md) per action that changed, drawn from the final code: what is checked, what is stored and what happens later. Mark differences from the planned chart. Below it, link the key functions or procedures.
- **Verification**: what you ran and its result, and what you did not run. Say "not run" plainly. Do not imply testing that did not happen.
- **Risks and follow-ups**: what could break, what to watch after release, and what is left to do.

End the message with: "Any questions on this? Say 'quiz' when you are ready for the quiz." Then stop. Answer any questions before the quiz.

### Stage 4: Quiz

Send a quiz that checks understanding of *this* change, not general knowledge. Someone who only read the summary line should not be able to pass it.

The quiz tests reasoning about behavior, not recall of code. The user should be able to answer every question by understanding how the feature works, without remembering any identifier.

- **Never ask about code names or locations.** No "what does `fooBar()` do", "which function handles X", "which file contains Y", "what is the procedure called", or "what field stores Z". Do not put function, file, variable, or table names in the options of a multiple-choice question either.
- **Ask about flows, cases, and guarantees.** Good question shapes:
  - "What happens when …?" — trace a specific case through the system (the request fails halfway, the user taps twice, the record was deleted, two people do it at once, the user goes offline).
  - "How does the system make sure … does (or does not) happen?" — the mechanism behind a guarantee, described in plain terms (for example "it checks permission before writing", not the name of the check).
  - "Why was it built this way instead of …?" — the reasoning behind a decision and what the other option would have cost.
  - "What could go wrong if … turns out to be false?" — the consequence of an unverified assumption or risk.
  - "In what order do these things happen, and why does the order matter?"
- Write 5 to 8 questions. Use about 5 for a small change and up to 8 for a large one.
- Mix the types: multiple choice (3 or 4 plausible options, each a behavior or outcome, not a code name), short answer, and at least two scenario questions that make them trace the flow.
- Cover the parts that matter most: the main flow, at least one edge case or failure path, at least one decision and its reason, and at least one unverified assumption or risk.
- Number the questions. Do not show the answers. The point is for the user to recall them, and an answer key just below the questions defeats that.
- After the last question, write: "Reply with your answers (for example `1: B, 2: …`) and I'll grade them."

When the user replies with answers, grade each one as correct, partly correct, or wrong. Give the right answer and one line on why, explaining the behavior or decision behind it (you may name a file for reference, but grade on understanding of the logic, not on naming code). Finish with a score. For each wrong answer, say which stage of the debrief covers it. If they got most of them wrong, offer a short walkthrough of those parts.

### Stage 5: Something new

After grading, or if the user skips the quiz, follow [Something new](something-new.md). It teaches one idea that is new to the user and lets them fix one bug in a throwaway copy. Most changes have nothing new, so this is often one line at the end of the grading message.

## Tone and length

- Plain and direct. No praise for the work, no filler.
- Prefer concrete names (`orders.list`, `src/server/orders.ts`) over vague words ("the backend").
- Keep each stage short enough to read in a minute or two. For a one-file change, a stage might be two or three lines. For a large feature, use more, but stay skimmable.
- Follow the project's own writing rules (for example, product terms and sentence case) when you quote UI copy.
