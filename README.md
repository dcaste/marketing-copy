# Marketing copywriting

![Marketing copywriting skill](marketing-copywriting-skill.png)

## Named copywriting techniques for AI agents

Marketing copywriting gives any AI agent 63 named rhetorical and persuasion techniques instead of generic copy variants. Use it for headlines, taglines, slogans, ads, CTAs, email subject lines, social captions, radio or audio spots, and landing-page copy.

**This skill runs only when you invoke it by name.** See [How to use it](#how-to-use-it).

## What it does

Given a copy brief, submitted copy, or both, the skill:

1. states its assumptions and asks one clarifying question when context is missing;
2. diagnoses submitted copy before rewriting it;
3. filters techniques by funnel stage, channel, visual requirements, and sensitive-sector limits, then recommends the best fits with reasons;
4. writes the requested number of labeled copy options, or one structured draft for a singular long-form asset;
5. checks each option against its technique rule, factual restraint using placeholders instead of invented numbers or guarantees, and anti-slop rules before showing it; and
6. suggests a next refinement or test.

When you ask to change or expand a copy option later, the skill keeps the same technique unless you ask for another. A goal or submitted copy is enough to start. The skill pauses only when missing facts would make a claim inaccurate or unsafe.

## How to use it

Install the skill with `npx`:

```bash
npx skills add https://github.com/dcaste/marketing-copy
```

Or copy the `marketing-copywriting/` directory, including `references/`, into your agent's skills directory. The directory is self-contained, so the same copy works across agents.

| Agent | Project install location |
| --- | --- |
| Claude Code | `.claude/skills/marketing-copywriting/` |
| Codex CLI | `.agents/skills/marketing-copywriting/` |
| Cursor | `.cursor/skills/marketing-copywriting/` |
| Gemini CLI | `.gemini/skills/marketing-copywriting/` |
| Pi | `.agents/skills/marketing-copywriting/` or `~/.pi/agent/skills/marketing-copywriting/` |

Restart or reload your agent after installing.

Name the skill every time. In Claude Code, `disable-model-invocation: true` blocks automatic invocation, so call `/marketing-copywriting`. Other agents may not support that setting; call the skill by name or slash command there too, such as "use the marketing-copywriting skill to...".

Include any details you have: goal, product, audience, channel, tone, output type, or submitted copy. A goal or submitted copy is enough to start.

For a terse response, start with `Direct mode:` or `Just the copy:`. The skill still names the recommended technique, but skips exploratory advice unless you ask for it.

### Goal-only copy

> Write three homepage headlines to get demo bookings for a payroll app for small businesses.

The skill recommends conversion techniques, explains the fit, and returns three labeled headlines.

### Diagnose and rewrite submitted copy

> Improve this line for a bookkeeping service: "We make accounting easy." Our goal is more consultation bookings.

The skill explains what the line communicates, identifies its limitation, recommends better-fitting techniques, and provides rewrites.

### Direct mode

> Direct mode: give me three email subject lines for a spring restaurant promotion. Playful tone.

The skill returns a one-line recommendation and three labeled subject lines.

## Technique examples

The library has 63 techniques. These examples show one from each group. See the [complete technique library](marketing-copywriting/references/index.md) for construction rules, examples, usage guidance, and risks for every technique.

| Group | Example technique | Example |
| --- | --- | --- |
| Sound and rhythm | Asyndeton | "Plan, publish, grow." |
| Meaning and contrast | Antithesis | "Less busywork. More best work." |
| Tone and brand personality | Self-Deprecation | "Our first prototype was ugly. It still cut onboarding time in half." |
| Persuasion structures | Time to Value | "First report in ten minutes after signup." |
| Positioning, pain, and competition | Stop the Pain | "Stop losing leads to an inbox nobody owns. Assign every reply to one owner automatically." |

## Contents

```text
marketing-copywriting/
├── SKILL.md                    # Agent-neutral workflow and anti-slop rules
└── references/
    ├── index.md                # Table of contents, quick reference, and usage guide
    ├── group-a.md              # Group A: Sound and rhythm (1-12)
    ├── group-b.md              # Group B: Meaning and contrast (13-25)
    ├── group-c.md              # Group C: Tone, voice, and brand (26-35)
    ├── group-d.md              # Group D: Persuasion structures (36-52)
    └── group-e.md              # Group E: Positioning, pain, and competition (53-63)
```

## License

MIT © Dax Castellón
