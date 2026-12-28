---
name: stack-prs
description: Plan 3 to 5 pull requests grouped by the job the user is doing, or restack existing ones, and ask to cut the scope when it does not fit. Use for stacked PRs, splitting or consolidating branches, and updating a stack after merges.
---

# Stack PRs

First read the [shared decision protocol](../feature-assumptions/records.md) and applicable active decisions. Reuse settled choices within scope. Surface conflicts before proceeding with affected work. Carry both levels of philosophy into the plan. Identify cross-flow tensions, preserve the complete feature scope and name one owner for the post-merge retrospective across all PRs.

Optimize for the human reviewing behaviour. A single PR is a valid plan.

## Hard rules

- Do not create branches, commit, push, force-push, retarget PR bases, or open PRs until the user approves the plan. For a new feature, approval of the gist is not enough: each PR needs its own approval before work on it starts. When splitting or restacking existing work, pushing waits until every slice has been reviewed locally. For a new feature, each approved PR can be pushed from its own thread once its own checks pass and the user has allowed pushing.
- Never lose work. Before rewriting anything, save every current branch tip under `refs/backup/<feature>-<unix-ts>/<branch>`. Never delete backups or original branches unless the user asks.
- Build in a scratch git worktree off the base. Never touch the user's checkout.
- Stage only named files or hunks. No `git add .` / `git add -A`.
- Force-push only with `--force-with-lease`, and only to branches of this stack.

## Choose review boundaries

Aim for 3 to 5 PRs, however large the feature is. Fewer is fine. Every PR costs the user a review, so start with the fewest and split only when you must.

- Group by the job the user is doing, such as "Guests" or "Forms and messages". Never use one PR per tool, screen, endpoint, file type or agent, and never split by line count.
- Keep contracts, API, web, mobile, tests and docs for the same job together. Put shared groundwork in the PR that first uses it: an approval step ships with the first action that needs it, not alone.
- Put the riskiest unknown as early as possible, so a failure shows up before other work depends on it.
- Put small unrelated fixes together in one PR.
- Split only if one part must go live before another (such as a migration), could hold up the rest, or may need to be undone by itself. "It could be reviewed separately" is not a reason. Say the reason for each split.
- Give each part of a PR its own commit, so a large PR is easy to review.
- Plan from what the user needs, not from branches that already exist. Then fit existing work into the plan.
- Prefer sibling branches on the lowest safe base. Stack only on required dependencies.

### When it does not fit in 5

Merge first. If it still does not fit without breaking these rules, the scope is too big for one round. Do not show a longer plan. Stop and ask the user to update the scope:

- Say how many PRs the current scope needs.
- Suggest what to move to a later round, starting with what helps the goal least, and how many PRs that leaves.
- Let the user choose: cut the scope, or keep it and accept the higher number.

The user can set a different limit at any time. When splitting work that is already built, the scope cannot be cut, so ask before going over 5 instead.

For a new feature without a diff, propose story groups and tentative dependencies only. Skip rewrite steps until there is existing work to restack.

## Steps

### 1. Gather

- Find the work: the PR or branch, or every branch in an existing stack (`gh pr list`, `git branch -vv`). Diff the combined tip against the default branch. That diff is the source of truth.
- Read the project rules (`AGENTS.md`, `CLAUDE.md`). Note the checks every PR must pass, such as older-client compatibility, docs and naming.
- Note how far the base is behind the default branch, and whether the work still merges cleanly onto it.

### 2. Map hunks to outcomes

Assign each hunk to a story group. Include shared code with its first caller. Identify compatibility constraints and unassigned work. Preserve existing PR history where feasible.

### 3. Check dependencies

Inspect imports, runtime assumptions, migrations and deployment order before approval. Mark uncertain edges provisional. After approval test candidate bases in the scratch worktree. A passing typecheck alone cannot establish a safe rollout.

### 4. Propose the plan, then stop

For a new feature without a diff, show only a gist: a numbered list with one line per PR in build order, and dependencies as "(needs 1)". Settle hard-to-undo architecture choices first. Stories, assumptions and decisions follow one PR at a time, as in feature-brief. Skip the rest of this step.

For existing work to split or restack, show:
- A Mermaid graph of the stack.
- A table with one row per PR, in merge order: the one-sentence title, base branch, stories, business decision, verification plan and deployment risk. Explain why each split is needed.
- For each PR with code that nothing calls yet, the PR that will call it.
- Judgment calls, such as a hunk that fits in two places, or a split that could go another way.
- Which existing PRs and branches will be reused (this keeps review history), which are new, and which get closed.

Wait for approval.

### 5. Back up

Record and verify each local and remote tip separately with git update-ref under distinct backup refs. Include unpublished commits. Leave unrelated uncommitted work untouched. If the requested change includes uncommitted work, preserve staged and unstaged binary patches and copies of relevant untracked files outside the checkout. Verify the reconstructed baseline in isolation before splitting it. Stop if any requested work is missing.

### 6. Build one slice at a time

For each slice, in merge order:

1. In the scratch worktree, `git checkout -B <branch> <base>`.
2. Take whole files with `git checkout <backup-tip> -- <path>`. For a shared file, insert only this slice's hunks, anchored on exact text, and assert each anchor matches exactly once.
3. Run `git diff <base>` and read it. Remove stray lines, such as a comment that belongs to the next hunk.
4. Check the approved review boundary. Surface newly discovered independent risks.
5. Run the typecheck for every app, plus the tests. Run the same tests on the base, so failures that were already there aren't blamed on the slice.
6. Check the project's deploy rules. Each slice must be safe to deploy alone, for example older mobile builds still work and migrations are additive.
7. Commit with a message saying what the slice does and what it leaves for later slices.
8. Record the evidence and continue through approved groups. Batch review by business outcome before publishing.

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
- Each PR body starts with a stack table: every PR in merge order, its line count, and a marker on this PR (👉). Then: the business outcome and stories, what this PR depends on, which later PR uses any code that nothing calls yet, and the checks run on this slice alone. For contract and helper PRs, the tests serve as the usage example.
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
6. Keep related fixes together. Add a PR only for a reason listed under "Choose review boundaries".
