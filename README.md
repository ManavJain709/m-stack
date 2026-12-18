# feature-brief, feature-debrief, and stack-prs

Agent skills that keep you in charge of code an AI agent writes for you.

- **`feature-brief`** runs *before* the build. The agent asks you four questions one at a time — what are you building, why is it worth it, who does it impact, and what are you willing to sacrifice — then writes a short brief with the scope for this version once, at the end, instead of repeating it after every answer. You answer in your own words; the agent does not answer for you.
- **`feature-debrief`** runs *after* the build, one step at a time. The agent first tells you what your request missed and why it matters, and waits for you to accept or ask for fixes. Then it lists every decision and assumption it made for you to confirm, then reports what changed and how it was checked, and ends with a quiz on how the feature behaves, so you actually understand the code you now own.
- **`stack-prs`** runs *before review*. It turns one big PR or branch into a stack of PRs where each PR does one thing: prep refactors, migration, contracts, then one PR per user action (API and UI together when that stays simple, split when it doesn't), then docs. Size is a warning sign, not the rule. It checks each dependency, builds one slice at a time with your approval, and checks that the final stack matches the original change exactly.

They work on their own, and better together: the debrief checks the finished work against the brief.

## Why

When an agent writes the code, two things go wrong. Before the build, the request is half thought through, so the agent fills the gaps with its own guesses. After the build, you own code you did not write line by line and may not understand. The brief fixes the first problem and the debrief fixes the second.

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
/feature-debrief
/stack-prs break up this branch
```

Say "skip" or "just build it" to skip the brief.

### What the debrief contains

The agent sends one stage per message and waits for your reply before the next.

1. **What you may have missed**: edge cases, missing states (loading, empty, error), missing flows, and product questions nobody answered, each with why it matters and a concrete fix. You say which to build, or that you are fine.
2. **Decisions and assumptions**: every choice the agent made for you, with the main alternative and why it chose this one, and every assumption, marked verified or unverified. You just say "fine" or name the ones you disagree with; no reasons needed.
3. **Change report**: summary, before → after, files changed, how it works, what was and wasn't tested, risks.
4. **Quiz**: 5–8 questions about how the feature behaves — what happens when a request fails halfway, how the system makes sure something can't happen, why it was built this way. No questions about function or file names. Reply with your answers and the agent grades them.

## License

MIT
