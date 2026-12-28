# m-stack

Review product behaviour across a feature, including the small choices made during coding. Install the whole workflow or use individual skills.

[Walk through a waitlist feature](examples/walkthrough.md) · [Interactive demo](examples/walkthrough.html) (download and open locally)

| Skill | What it does |
| --- | --- |
| [setup-greptile](skills/setup-greptile/SKILL.md) | Tailor Greptile engineering checks to the repository. |
| [feature-brief](skills/feature-brief/SKILL.md) | Ask four questions one at a time, settle hard-to-undo architecture choices, then approve a small PR plan one PR at a time. |
| [feature-orchestrate](skills/feature-orchestrate/SKILL.md) | Coordinate parallel work, track dependencies and carry approved work through review. |
| [feature-assumptions](skills/feature-assumptions/SKILL.md) | Log decisions and independently reconstruct hidden behaviour from the diff. |
| [feature-verify](skills/feature-verify/SKILL.md) | Match each claim to evidence and flag unverified outcomes. |
| [feature-debrief](skills/feature-debrief/SKILL.md) | Review gaps, choices and evidence, take a quiz and learn one new idea. Small fixes get one short report. |
| [feature-retrospective](skills/feature-retrospective/SKILL.md) | Compare the whole merged feature with prior thinking and propose lessons for approval. |
| [stack-prs](skills/stack-prs/SKILL.md) | Plan 3 to 5 PRs grouped by the job the user is doing, or restack existing ones. |

The workflow borrows stories from [Prompt Driven Development](https://github.com/promptdriven/pdd) and selective formal verification from [Proof-Driven Development Kit](https://github.com/githubnext/pdd-kit). Neither tool is bundled or required. Formal proof requires a supported verifier. Independent agents, PR monitoring and Greptile depend on your environment and permissions.

## Install

**Claude Code**

```sh
claude plugin marketplace add ManavJain709/m-stack
claude plugin install mstack@mstack
```

**Codex**

```sh
codex plugin marketplace add ManavJain709/m-stack
codex plugin add mstack@mstack
```

**Antigravity**

```sh
git clone https://github.com/ManavJain709/m-stack
agy plugin install ./m-stack
```

**Cursor**

```sh
git clone https://github.com/ManavJain709/m-stack ~/.cursor/plugins/local/mstack
```

**OpenCode**

```sh
git clone https://github.com/ManavJain709/m-stack ~/.config/opencode/skills/mstack
```

For other agents that read `SKILL.md`, use the [skills CLI](https://github.com/vercel-labs/skills): `npx skills add ManavJain709/m-stack`.

## Use

The skills trigger on their own: the brief for end-to-end features spanning product flows or multiple PRs, excluding isolated edits and small fixes, and the debrief when a non-trivial change is done. You can also call them directly. In Claude Code, add the plugin name, as in `/mstack:feature-brief`:

```
/setup-greptile
/feature-brief add a waitlist when an event is full
/feature-orchestrate build the approved waitlist stories with parallel agents
/feature-assumptions audit the current diff
/feature-verify check waitlist ordering and retries
/feature-debrief
/feature-retrospective
/stack-prs break up this branch
```

Say "skip" or "just build it" to skip the brief.

### Across threads and PRs

The feature owner runs one retrospective when the last change reaches its final target. If the session ends before merge, resume with `/feature-retrospective` and the feature or PR list. There is no background service. The report compares earlier decisions with merged behaviour and calls out exceptions, contradictions and other flows worth revisiting. Only explicitly approved lessons enter `context/philosophy/product.md` or `context/philosophy/feature-<flow>.md`. Future briefs use both to challenge inconsistent choices. Install the skills together for shared references.

Each workflow reads [shared decisions](skills/feature-assumptions/records.md) from the primary checkout’s `context/decisions/<feature>.md`. Linked worktrees share that file. Separate clones and remote agents need an explicit handoff for untracked records. Approved entries preserve the choice, reason, date, source and reopening conditions. The optional Python 3.9+ Unix helper serializes updates and rejects stale writes.

Run `/setup-greptile` in a target repository to generate scoped engineering review rules. Greptile needs access to the committed rules and an active integration. The orchestrator still audits product decisions independently.

### How the brief works

1. **Four questions**, skipping settled answers: what, why, who and what you'll sacrifice.
2. **A short brief** with only your answers, the scope and what's out of scope.
3. **Architecture**: a [flow chart](skills/feature-brief/flow-charts.md) of what is checked and stored, and at most three choices that are hard to undo. You pick first on the biggest one. Skipped when the feature follows an existing pattern.
4. **A small PR plan**: 3 to 5 PRs, one line each, in order. If the work needs more, the agent asks you to cut the scope. A separate subagent then checks the whole plan for gaps.
5. **One PR at a time**: what has to be done, flow charts, user stories, up to five gaps you may have missed, assumptions and the decisions you need to make. Gaps you accept become stories. Approval records the plan. You can keep planning or say “Start PR 1 in a separate T3 Code thread.”

### Model selection

Set personal defaults in `~/.mstack/config.json` or override individual roles in the project root’s `.mstack/config.json`. Example for T3 Code

```json
{
  "models": {
    "orchestrator": "claude-opus-5-6",
    "builder": "claude-sonnet-5-6",
    "verifier": "claude-sonnet-5-6",
    "gapChecker": "claude-sonnet-5-6"
  }
}
```

Explicit role requests take priority, followed by project settings, then personal defaults. Unspecified roles inherit the current model. Unavailable selections pause the affected launch. The brief selects the new PR thread’s orchestrator. The orchestrator selects both workers. The brief uses `gapChecker` to look for gaps in the plan. A different model from the one writing or building usually catches more. Changes apply to future launches.

### After approval

With isolated worktrees the builder and verifier start in parallel. In one checkout a verifier subagent records expectations before the build and audits afterward. A single agent follows the same order and labels the result self-review. The orchestrator audits the diff before reading the builder’s decision log. It batches product questions and escalates critical risks immediately. Before the PR opens, the verifier checks the built feature for gaps, so they are fixed before CI and Greptile run.

To authorize publication too, say “Start each approved PR in its own T3 Code thread, push and open PRs, and address review feedback. Ask before merging.” After CI passes and Greptile scores the current head 5/5, the orchestrator reverifies and runs the debrief. Later fixes go through the same checks with a shorter review covering only changes.

### What the debrief contains

Small fixes without a brief get one short report. For features, the agent sends one stage per message and waits for your reply before the next.

1. **What you may have missed**: edge cases, missing states (loading, empty, error), missing flows, and product questions nobody answered, each with why it matters and a concrete fix. You say which to build, or that you are fine. If gaps were checked in the brief and before the PR opened, this stage lists only new ones and suggests a follow-up PR unless the problem is serious.
2. **Decisions and assumptions**: new and changed choices, with the main alternative and why it chose this one, and every assumption, marked verified or unverified. You just say "fine" or name the ones you disagree with; no reasons needed.
3. **Change report**: summary, before → after, files changed, flow charts of what is checked and stored with differences from the plan, what was and wasn't tested, risks.
4. **Quiz**: 5–8 questions about how the feature behaves — what happens when a request fails halfway, how the system makes sure something can't happen, why it was built this way. No questions about function or file names. Reply with your answers and the agent grades them.
5. **Something new**: one idea that is new to you, then one bug to fix in a throwaway copy. Basic CRUD is skipped. Progress stays in a private `context/learning.md`.

## License

MIT

## Optional preflight

Run `python3 scripts/doctor.py` from this checkout. To inspect another project, run the script by absolute path from that project. It checks Python 3.9+, Unix locking, Git worktrees, model config structure and decision directory permissions without creating files. Missing configs, omitted roles and Greptile rules are optional. Model availability is checked at launch.

Run `python3 scripts/smoke.py` to check manifest parity and exercise the helpers in a temporary repository.
