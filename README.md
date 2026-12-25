# Feature brief skills

Review product behaviour across a feature, including the small choices made during coding. Install the whole workflow or use individual skills.

| Skill | What it does |
| --- | --- |
| [feature-brief](skills/feature-brief/SKILL.md) | Ask four questions one at a time, then review numbered stories, assumptions and examples before coding. |
| [feature-orchestrate](skills/feature-orchestrate/SKILL.md) | Coordinate parallel work, track dependencies and carry approved work through review. |
| [feature-assumptions](skills/feature-assumptions/SKILL.md) | Log decisions and independently reconstruct hidden behaviour from the diff. |
| [feature-verify](skills/feature-verify/SKILL.md) | Match each claim to evidence and flag unverified outcomes. |
| [feature-debrief](skills/feature-debrief/SKILL.md) | Review gaps, remaining choices, evidence and a quiz once per business flow. |
| [stack-prs](skills/stack-prs/SKILL.md) | Split or consolidate PRs by independent decisions and deployment risk. |

The workflow borrows stories from [Prompt Driven Development](https://github.com/promptdriven/pdd) and selective formal verification from [Proof-Driven Development Kit](https://github.com/githubnext/pdd-kit). Neither tool is bundled or required. Formal proof requires a supported verifier. Independent agents, PR monitoring and Greptile depend on your environment and permissions.

## Install

With the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add ManavJain709/feature-brief-skills
```

Or copy the folders by hand into your agent's skills directory:

```sh
git clone https://github.com/ManavJain709/feature-brief-skills
cp -r feature-brief-skills/skills/* ~/.claude/skills/   # Claude Code
```

For other agents (Cursor, Codex, and others that read `SKILL.md`), copy the folders under `skills/` into that agent's skills folder.

## Use

The skills trigger on their own: the brief when you ask for a new feature, and the debrief when a non-trivial change is done. You can also call them directly:

```
/feature-brief add a waitlist when an event is full
/feature-orchestrate build the approved waitlist stories with parallel agents
/feature-assumptions audit the current diff
/feature-verify check waitlist ordering and retries
/feature-debrief
/stack-prs break up this branch
```

Say "skip" or "just build it" to skip the brief.

### What the debrief contains

The agent sends one stage per message and waits for your reply before the next.

1. **What you may have missed**: edge cases, missing states (loading, empty, error), missing flows, and product questions nobody answered, each with why it matters and a concrete fix. You say which to build, or that you are fine.
2. **Decisions and assumptions**: new and changed choices, with the main alternative and why it chose this one, and every assumption, marked verified or unverified. You just say "fine" or name the ones you disagree with; no reasons needed.
3. **Change report**: summary, before → after, files changed, how it works, what was and wasn't tested, risks.
4. **Quiz**: 5–8 questions about how the feature behaves — what happens when a request fails halfway, how the system makes sure something can't happen, why it was built this way. No questions about function or file names. Reply with your answers and the agent grades them.

## License

MIT
