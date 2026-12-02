---
name: stack-prs
description: Turn one big PR, branch, or existing stack into layered stacked PRs that are fast to review - migration, contracts, shared helpers, then one API → web → mobile chain per flow, then docs. Use when the user says "stack this", "stacked PRs", "break this PR up", "make this easier to review", or asks to restack or re-split an existing stack, even if they don't name the skill.
---

# Stack PRs

Turn a big change into a stack of small PRs. Each PR covers one layer, or one flow within a layer. A reviewer should be able to understand each PR on its own, approve it quickly, and know which PR comes next.

## Hard rules

- Do not create branches, commit, push, force-push, retarget PR bases, or open PRs until the user approves the plan. Pushing waits until every slice has been reviewed locally.
- Never lose work. Before rewriting anything, save every current branch tip under `refs/backup/<feature>-<unix-ts>/<branch>`. Never delete backups or original branches unless the user asks.
- Build in a scratch git worktree off the base. Never touch the user's checkout.
- Stage only named files or hunks. No `git add .` / `git add -A`.
- Force-push only with `--force-with-lease`, and only to branches of this stack.

## The layers

Every stack follows this order. Leave out any layer the change doesn't touch.

1. **Migration.** Schema and migration files, which decide the database's structure. Data-lifecycle code for new tables (such as account-deletion cleanup) goes here too, plus schema tests.
2. **Contracts.** API input and output types, Zod schemas, enums and constants in the shared types package. Add tests that parse valid and invalid inputs: the tests are what show the contract is right, because nothing calls it yet.
3. **Shared helpers.** Pure server or shared helpers that two or more flows use. Unit tests are required: they're the only thing exercising this code until the APIs land. A helper only one flow uses ships with that flow's API PR instead.
4. **API, one PR per flow.** One flow's procedures, its single-flow helpers, its test-mock updates, and its tests.
5. **Web, one PR per flow.** That flow's web UI, plus the hooks and client helpers it adds. Hooks or client utilities that mobile will also need go here too: mobile stacks on this PR and reuses them instead of adding them a second time.
6. **Mobile, one PR per flow.** That flow's mobile UI and hooks.
7. **Docs.** Help articles for the whole feature, last, after every mobile PR.

### Flows

A flow is one user action that runs from end to end: "guest requests plus ones", "host decides", "host exports the list". Split CRUD into separate flows (create, read, update, delete), each with its own API → web → mobile chain. Many small PRs are fine: smaller PRs mean faster reviews. There is no minimum size.

### Stack shape

```
main → 1 migration → 2 contracts → 3 helpers ─┬→ 4a API flow A → 5a web A → 6a mobile A ─┐
                                              ├→ 4b API flow B → 5b web B → 6b mobile B ─┼→ 7 docs
                                              └→ …                                        ┘
```

- Layers 1 → 2 → 3 form one chain.
- Each flow's API PR stacks on layer 3. Stack flow B's API on flow A's API only when B really needs A, for example B's tests create rows through A's procedure.
- Within a flow, web stacks on API and mobile stacks on web.
- Docs stack on the last mobile PR. If flows end on separate tips, stack docs on the last flow in merge order and note that it merges last.

## Steps

### 1. Gather

- Find the work: the PR or branch, or every branch in an existing stack (`gh pr list`, `git branch -vv`). Diff the combined tip against the default branch. That diff is the source of truth.
- Read the project rules (`AGENTS.md`, `CLAUDE.md`). Note the checks every PR must pass, such as older-client compatibility, docs and naming.
- Note how far the base is behind the default branch, and whether the work still merges cleanly onto it.

### 2. Map hunks to layers and flows

- Group every hunk into a layer, and into a flow for layers 4–6. Shared files such as a router or a types index get split by hunk.
- Move each test, test-mock update, type, and export into the first slice that needs it.
- List anything you can't place, and ask about it.

### 3. Prove the dependencies

Check each dependency instead of guessing. Cherry-pick or build a slice onto its candidate base, then run the typecheck for every affected app and the tests. A clean apply plus a passing typecheck means the slice doesn't need anything it was stacked on, so it can move lower in the stack. Record which dependencies are real.

### 4. Propose the plan, then stop

Show:
- A Mermaid graph of the stack.
- A table with one row per PR, in merge order: title, base branch, rough line count, and a one-line description of what's in it.
- Judgment calls, such as a hunk that fits in two places or a helper that might be single-flow.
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
4. Run the typecheck for every app, plus the tests. Run the same tests on the base, so failures that were already there aren't blamed on the slice.
5. Check the project's deploy rules. Each slice must be safe to deploy alone, for example older mobile builds still work and migrations are additive.
6. Commit with a message saying what the slice does and what it leaves for later slices.
7. Show the user the slice: files, line count, what's deferred, and any check results. Wait for an OK before building the next slice.

### 7. Prove nothing was lost

The new stack must contain exactly the original change:

```bash
git diff <backup-final-tip> <new-final-tip>   # must be empty
```

If flows end on separate tips, merge them into a throwaway branch and compare that. Any difference means a dropped or changed hunk: fix it before pushing.

### 8. Publish, after approval

- Reuse existing PRs where a slice matches one: push its branch with `--force-with-lease`, then update the base with `gh pr edit <n> --base <branch>` and update the title and body.
- Open new PRs with `gh pr create --base <parent-branch>`.
- Each PR body includes: the layer and flow, the stack list with this PR marked, what it depends on, the merge order, and the checks run on this slice alone. Tests count as the usage example for contract and helper PRs.
- Close PRs the new stack replaces, after the user confirms.
- Link every PR you create or push to, if the host has a PR-linking tool.

### 9. Report

Keep it short:
- PRs in merge order with their URLs.
- Where the backups are.
- Anything left over or not run.
