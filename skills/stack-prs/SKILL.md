---
name: stack-prs
description: Turn one big PR, branch, or existing stack into stacked PRs where each PR does one thing and is easy to review - migration, contracts, then one PR per user action (API and UI together when that stays simple), with risky logic, refactors, and mechanical changes split out, then docs. Size is a warning sign (~300 lines), not the rule. Shared code ships with its first caller. Also restacks after merges. Use when the user says "stack this", "stacked PRs", "break this PR up", "make this easier to review", or asks to restack, re-split, or update an existing stack, even if they don't name the skill.
---

# Stack PRs

Turn a big change into a stack of PRs where **each PR does one thing**. A reviewer should be able to say what a PR does in one sentence, check it without keeping the rest of the feature in their head, approve it quickly, and know which PR comes next.

## Hard rules

- Do not create branches, commit, push, force-push, retarget PR bases, or open PRs until the user approves the plan. Pushing waits until every slice has been reviewed locally.
- Never lose work. Before rewriting anything, save every current branch tip under `refs/backup/<feature>-<unix-ts>/<branch>`. Never delete backups or original branches unless the user asks.
- Build in a scratch git worktree off the base. Never touch the user's checkout.
- Stage only named files or hunks. No `git add .` / `git add -A`.
- Force-push only with `--force-with-lease`, and only to branches of this stack.
- Every PR passes the one-thing test below before it's built.

## One PR, one thing

A PR does one thing when all of these hold:

- **One-sentence title, no "and".** "Let guests add plus ones to a waitlist request" passes. "Add plus ones request and host review" fails, so it's two PRs.
- **One behavior change.** The PR adds, changes, or removes one thing a user or caller can notice: one procedure, one screen, one rule, one table. Tests and wiring for that thing come along with it.
- **One kind of change.** Never mix a refactor, rename, file move, or dependency bump with a behavior change. The mechanical change goes in its own PR, before the behavior that needs it.
- **At most one hard part.** The hard parts are things a reviewer has to think through carefully: locking or concurrency, permissions, money, data migrations or backfills, older-client compatibility, and tricky state. If a PR has two, split it so each hard part gets its own PR, with the simple surrounding code in the same PR.

### Size is a warning sign

Count changed lines (added plus deleted), including tests. Lockfiles, generated files, generated migration SQL, and pure moves don't count:

```bash
git diff --numstat -M <base> <branch> -- . ':!<excluded paths>' | awk '{s+=$1+$2} END {print s}'
```

Above about 300 lines (about 500 when most of it is UI markup), look again for a second thing hiding in the PR. If it really is one easy thing, keep it whole and say why in the plan. Examples: a rename across 40 files, a static screen that's mostly markup, a long table of test cases. A short PR with two hard parts still gets split.

## Code ships with its caller

Every PR must contain code that something runs: a procedure, a screen, a test, or a migration. Reviewers can't judge a helper without seeing what calls it.

- **Shared helpers go in the first PR that calls them.** Later flows that reuse a helper stack on that PR. There is no standalone "helpers" layer.
- **Exception: the helper is the hard part.** If the helper holds tricky logic (locking, matching, money) and its caller has another hard part, put the helper in its own PR with unit tests, right before the caller. The PR body names the PR that uses it ("Used by #N").
- Migrations and contracts are exempt. Their tests count as the caller.

## The layers

Every stack follows this order. Leave out any layer the change doesn't touch.

1. **Prep.** Refactors, renames, moves, and dependency bumps that the feature needs, each in its own PR, with no behavior change.
2. **Migration.** Schema and migration files. Data-lifecycle code for new tables (such as account-deletion cleanup) goes here too, plus schema tests. A backfill gets its own PR.
3. **Contracts.** API input and output types, Zod schemas, enums and constants in the shared types package, with tests that parse valid and invalid inputs. If contracts for different flows aren't related, give each flow its own contracts, at the start of that flow's PR.
4. **Flows.** One PR per user action (see below).
5. **Docs.** Help articles for the whole feature, last.

## Flows

A flow is one user action that runs from end to end: "guest requests plus ones", "host approves a plus one", "host exports the list". Split CRUD into separate flows (create, read, update, delete). There is no minimum size.

### API and UI together when it stays simple

By default, a flow is **one PR**: its procedure, its web UI, its mobile UI, and their tests. A reviewer sees what the user does and what the server does in one place.

Split the flow only when that PR fails the one-thing test. Use the first option that makes every PR pass:

1. **API + web**, then **mobile** stacked on it. Use this when mobile has its own hard part, such as native components or offline state.
2. **API** alone, then **web + mobile** stacked on it. Use this when the API holds the hard part and the UI is simple.
3. **API**, **web**, and **mobile** as three PRs, with web and mobile side by side on the API PR.
4. Still too much: split the flow into steps (see Splitting), then apply this list to each step.

A combined PR must still be safe to deploy alone. Mobile code in it ships only with the next app build, which comes out after the API is deployed, so it doesn't break the rule that the API deploys first. Say so in the PR body.

## Splitting a flow into steps

Try these in order. Stop at the first one where every piece does one thing:

1. **One procedure or screen per PR.** For example, `decide` and `undoDecision` become two PRs.
2. **Read before write.** The query or list view goes first. The mutation or form stacks on it.
3. **Main case, then edge cases.** The first PR handles the main case and its tests. The next adds limits, conflicts, and error states with their own tests. Each PR must be correct and safe to deploy alone: the first PR rejects the edge cases it doesn't handle yet instead of mishandling them.
4. **Hard part first.** The tricky helper (locking, matching, permissions) goes in its own PR with unit tests, right before the caller (see Code ships with its caller).

Never split by file type, for example "all types", then "all components", then "all tests". Each piece must make sense to review by itself.

## Stack shape

Make the stack wide, not deep. Stack a PR on another only when it needs that PR's code, and prove that need in step 3.

```
main → prep → migration → contracts ─┬→ flow A (API + UI)
                                     ├→ flow B API ─┬→ web B
                                     │              └→ mobile B
                                     └→ …
                                                docs → on the last PR in merge order
```

- Prep → migration → contracts form one chain.
- Each flow's first PR stacks on contracts. It stacks on another flow's PR only if it reuses that flow's helper or procedure.
- In a flow split into API, web, and mobile, web and mobile each stack on the API PR, side by side. Mobile stacks on web only if it imports code the web PR adds.
- Aim for no more than 6 PRs from `main` to any tip. If the plan is deeper, look for false dependencies: a slice that applies and typechecks on a lower base belongs there.
- Docs stack on the last PR in merge order. Note in the docs PR that it merges last.

## Steps

### 1. Gather

- Find the work: the PR or branch, or every branch in an existing stack (`gh pr list`, `git branch -vv`). Diff the combined tip against the default branch. That diff is the source of truth.
- Read the project rules (`AGENTS.md`, `CLAUDE.md`). Note the checks every PR must pass, such as older-client compatibility, docs and naming.
- Note how far the base is behind the default branch, and whether the work still merges cleanly onto it.

### 2. Map hunks to layers and flows

- Group every hunk into a layer, and into a flow for the flows layer. Shared files such as a router or a types index get split by hunk.
- Pull out refactors, renames, and moves mixed into behavior hunks, and put them in prep PRs.
- Move each test, test-mock update, type, export, and helper into the first slice that needs it.
- Start each flow as one PR. Write its one-sentence title and list its hard parts. Split it only if it fails the one-thing test (see API and UI together when it stays simple).
- List anything you can't place, and ask about it.

### 3. Prove the dependencies

Check each dependency instead of guessing. Cherry-pick or build a slice onto its candidate base, then run the typecheck for every affected app and the tests. A clean apply plus a passing typecheck means the slice doesn't need anything it was stacked on, so it can move lower in the stack. Record which dependencies are real.

### 4. Propose the plan, then stop

Show:
- A Mermaid graph of the stack.
- A table with one row per PR, in merge order: the one-sentence title, base branch, its hard part (or "none"), and measured line count. For a PR over about 300 lines, say why it is still one easy thing.
- For each PR with code that nothing calls yet, the PR that will call it.
- Judgment calls, such as a hunk that fits in two places, or a split that could go another way.
- Which existing PRs and branches will be reused (this keeps review history), which are new, and which get closed.

Wait for approval.

### 5. Back up

```bash
ts=$(date +%s)
for b in <branches>; do git update-ref "refs/backup/<feature>-$ts/$b" "origin/$b"; done
```

If anything is uncommitted, also snapshot it: `git update-ref refs/backup/<feature>-$ts/wip "$(git stash create)"`.

### 6. Build one slice at a time

For each slice, in merge order:

1. In the scratch worktree, `git checkout -B <branch> <base>`.
2. Take whole files with `git checkout <backup-tip> -- <path>`. For a shared file, insert only this slice's hunks, anchored on exact text, and assert each anchor matches exactly once.
3. Run `git diff <base>` and read it. Remove stray lines, such as a comment that belongs to the next hunk.
4. Check it against the one-thing test. If the diff shows a second behavior, a mixed-in refactor, or a second hard part, stop and propose a split.
5. Run the typecheck for every app, plus the tests. Run the same tests on the base, so failures that were already there aren't blamed on the slice.
6. Check the project's deploy rules. Each slice must be safe to deploy alone, for example older mobile builds still work and migrations are additive.
7. Commit with a message saying what the slice does and what it leaves for later slices.
8. Show the user the slice: files, line count, what's deferred, and any check results. Wait for an OK before building the next slice.

### 7. Prove nothing was lost

The new stack must contain exactly the original change:

```bash
git diff <backup-final-tip> <new-final-tip>   # must be empty
```

If flows end on separate tips, merge them into a throwaway branch and compare that. Any difference means a dropped or changed hunk: fix it before pushing.

### 8. Publish, after approval

- Reuse existing PRs where a slice matches one: push its branch with `--force-with-lease`, then update the base with `gh pr edit <n> --base <branch>` and update the title and body.
- Open new PRs with `gh pr create --base <parent-branch>`.
- Push a few branches at a time, bottom first. Each push can start a preview build. If those builds share a resource, such as running migrations against one database, they block each other. Wait until a batch's checks start before pushing the next batch.
- Each PR body starts with a stack table: every PR in merge order, its line count, and a marker on this PR (👉). Then: the layer and flow, what this PR depends on, which later PR uses any code that nothing calls yet, and the checks run on this slice alone. For contract and helper PRs, the tests serve as the usage example.
- Close PRs the new stack replaces, after the user confirms.
- Link every PR you create or push to, if the host has a PR-linking tool.

### 9. Report

Keep it short:
- PRs in merge order with their URLs and line counts.
- Where the backups are.
- Anything left over or not run.

## Maintain the stack

Use this when the user asks to update, sync, or restack after a PR merges or the base moves:

1. Back up every branch tip (step 5).
2. For each child of the merged PR, rebase it onto the new base: `git rebase --onto origin/<new-base> <old-parent-tip> <child>`. With squash merges, `<old-parent-tip>` is the parent branch's tip from before the merge, which you can read from the backup ref. Then rebase that PR's own children onto it, and continue up the stack.
3. Retarget each child PR: `gh pr edit <n> --base <new-base>`.
4. Typecheck and test each rebased branch, then push with `--force-with-lease`, a few branches at a time.
5. Update the stack table in every PR body: mark merged PRs ✅ and drop their line counts.
6. If review feedback adds a second thing to a PR, such as a new behavior or a refactor, put it in a PR stacked on top. Fixes to the PR's own thing stay in the PR.
