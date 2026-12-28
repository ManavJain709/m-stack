# Something new

Keep the user able to read, write and fix code they did not write. Teach one idea, only when the change contains one that is new to them.

## Decide whether to run it

Read `context/learning.md` in the primary checkout, found as described in the [shared decision protocol](../feature-assumptions/records.md). It lists each idea as `learned` or `needs practice`.

- **Skip** basic create, read, update and delete, forms, lists, simple screens, styling, copy and anything marked `learned`. Say "Nothing new to learn here" in one line and finish.
- **Teach** an idea such as two people taking the last seat at once, retries that must not repeat an effect, queues, caching, a database change that must not break older clients, a tool the project uses for the first time, or a bug with a surprising cause. For a known idea used differently, explain only the difference.
- Judge the idea in the code, not the type of screen. Saving a reply is basic. Saving it when one seat is left is not.
- If several qualify, pick the most useful one. Prefer one marked `needs practice`.

If the file does not exist, first show a short numbered list of ideas this codebase uses and ask which ones the user already knows. Save those as `learned`.

## Run it

Send one message at a time. "Skip" always ends this stage. "I know this" marks the idea `learned` and ends it. This stage never blocks a merge.

1. **Follow the code.** Give 4 to 6 stops from the user's action to the stored result. Each has a file link and one line on why it is there.
2. **Explain the idea.** Show the real lines, the simpler version and a small [flow chart](../feature-brief/flow-charts.md) of how the simpler version breaks. Ask if they want to try the exercise.
3. **Fix one bug.** Create a throwaway worktree from the reviewed commit. Break one thing related to the idea there, and check that a test fails because of it. Tell the user the worktree path, the symptom and the test command, but not the cause. If they are stuck, give hints in this order: the area, the file, the line. Show the answer only when asked.
4. **Review their fix** as you would a teammate's: whether it works, what it misses and how it compares with the real code.

Never put the broken code on a real branch, and never commit or push it. Do not run it against a shared or production database. If no safe local test can run, ask the user to describe the fix instead. Remove the worktree when they are done, after checking with them if it holds work they may want to keep.

## Save the result

Update one line per idea in `context/learning.md`:

`- needs practice | Two people taking the last seat | 2026-12-28 | Needed a hint to find the check`

Mark it `learned` when the user fixed it without hints. Otherwise mark it `needs practice`, and bring it back only when it comes up in a real change.

This file is personal. Before creating it, run `git check-ignore context/learning.md`. If it is not ignored, add it to the repository's local exclude file (`git rev-parse --git-path info/exclude`), not to `.gitignore`. Never commit it or copy it into PRs or handoffs.
