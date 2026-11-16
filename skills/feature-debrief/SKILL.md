---
name: feature-debrief
description: After you finish building a feature, fix, or refactor, run this to tell the user what they missed in their request, list every decision and assumption you made, write a report on the change, and end with a quiz that checks the user really understands what changed. Use it right after any non-trivial code change is done, and whenever the user says "feature debrief", "post feature review", "wrap up", "walk me through what you did", "what did you assume", "quiz me", or "make sure I understand this change", even if they don't name the skill.
---

# Feature debrief

You just built something. The user now owns code they did not write line by line. This review closes that gap: it shows them what their request left out, what you decided for them, what changed, and then checks that they understand it.

Write for the person who will maintain this code, review the PR, or get paged about it. Be specific and honest. A review that says "everything went great" does not help them.

## Step 1: Gather the facts first

Do not write the review from memory. Look at what actually changed:

- Run `git status` and `git diff` (plus `git diff --staged`, and `git log` / `git diff <base>...HEAD` if the work is already committed) to see every changed file.
- Re-read the user's original request and any later corrections in the conversation. If a feature brief was written before the build (from the `feature-brief` skill), use it: check what was built against its scope, and note anything that drifted from it.
- Read the project rules the change had to follow (`AGENTS.md`, `CLAUDE.md`, contributing docs). Gaps against these rules belong in section 1.
- Note what you actually ran to check the work (typecheck, tests, a build, the app on a device) and what you did not run.

If there is no diff and no feature in the conversation, say so and ask which change to review. Do not invent one.

## Step 2: Write the review

Use these four sections, in this order, with these headings. Keep each item short: one or two lines that a person can skim.

### 1. What you may have missed

Act as a product reviewer looking at the feature the user asked for. What did the user not think of that this feature still needs? These are things the feature is still missing, not a list of what you did. Things you already handled go in section 2 as decisions.

Walk through the feature as a real user would, screen by screen and step by step, and look for:

- **Edge cases that aren't covered**: empty data, one item vs many, very long names or text, duplicates, the same action done twice, past or future dates, time zones, slow or offline network, a request that fails partway, two people editing at once, a deleted or missing related record, a user without permission.
- **Design that needs to be added**: loading, empty, error, and success states; disabled and pending states on buttons; confirmation before destructive actions; feedback after an action (toast, haptic, updated count); how the screen looks with long content or on a small screen; dark mode; accessibility labels.
- **Missing flows around the feature**: how a user finds it, how they undo or edit it, what happens when they come back later, notifications or reminders it should trigger, the matching view for the other side (host vs guest, sender vs receiver).
- **Product questions nobody answered**: who is allowed to do this, limits (how many, how often), what happens on delete, what old app versions see.

For each item, write one line on the gap, one line on what goes wrong for the user if it stays, and a concrete suggestion (for example "add an empty state: 'No guests yet' with an **Invite guests** button"). Put the items that affect the most users or cause the worst failure first. Mark small, safe ones as **quick fix**.

Only list gaps that apply to this feature. If you truly found nothing, say "Nothing significant" and name what you walked through. End the section by offering to build any of the items.

### 2. Decisions and assumptions

List every choice you made that the user did not tell you to make. Split them into two groups:

- **Decisions**: choices where you picked between real options (library, data shape, where code lives, naming, UX behavior, what to leave out). For each one, give the choice, the main other option, and why you picked this one.
- **Assumptions**: things you took to be true without checking (how the user wants it to behave, what data looks like in production, that an API behaves a certain way). Mark each as **verified** (you checked it, and say how) or **unverified**. Unverified assumptions are the most useful thing in this review, so do not hide them.

Put the decisions that are hardest to reverse, or that the user would most likely disagree with, at the top.

### 3. Change report

- **Summary**: two or three sentences on what the feature does now, in user terms.
- **Before → after**: the behavior change, for the user and for the system.
- **Files changed**: group them by area (API, database, mobile, web, shared, docs, tests). Give each file one line on its role. Link files by path.
- **How it works**: the main flow in a few steps, from the user's action to the stored result. Name the key functions or procedures.
- **Verification**: what you ran and its result, and what you did not run. Say "not run" plainly. Do not imply testing that did not happen.
- **Risks and follow-ups**: what could break, what to watch after release, and what is left to do.

### 4. Quiz

End with a quiz that checks understanding of *this* change, not general knowledge. Someone who only read the summary line should not be able to pass it.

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

When the user replies with answers, grade each one as correct, partly correct, or wrong. Give the right answer and one line on why, explaining the behavior or decision behind it (you may name a file for reference, but grade on understanding of the logic, not on naming code). Finish with a score. For each wrong answer, say which section of the review covers it. If they got most of them wrong, offer a short walkthrough of those parts.

## Tone and length

- Plain and direct. No praise for the work, no filler.
- Prefer concrete names (`orders.list`, `src/server/orders.ts`) over vague words ("the backend").
- Keep the whole review short enough to read in a few minutes. For a one-file change, each section might be two or three lines. For a large feature, use more, but stay skimmable.
- Follow the project's own writing rules (for example, product terms and sentence case) when you quote UI copy.
