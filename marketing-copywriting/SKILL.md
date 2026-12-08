---
name: marketing-copywriting
description: Recommends and applies named rhetorical and persuasion techniques to marketing copy. Invoke by name. Does not fire automatically.
disable-model-invocation: true
version: 1.2.0
author: dcaste
tags: [copywriting, marketing, advertising, headlines, persuasion]
---

# Marketing copywriting

Use this skill to turn a copy brief into marketing copy built on named techniques. It recommends techniques before writing so users can choose a direction instead of reading generic variants.

The technique library is `references/copywriting-techniques.md`.

## When to use

Use this skill for new copy, submitted-copy critiques or rewrites, brainstorming, and technique selection. It covers headlines, taglines, slogans, ads, CTAs, email subject lines, social captions, and landing-page copy.

## Workflow

1. **Read the copy brief.** A goal or submitted copy alone is enough. Product, audience, channel, tone, output type, and funnel stage are useful but optional.
   - State any assumption that affects the response, then ask one short question that would improve the next iteration.
   - Do not block on ordinary missing context. Pause before writing only when missing information would affect accuracy or safety, such as a regulated claim, an unknown product, or an unverified comparative claim.
   - If the user writes `Direct mode` or `Just the copy`, honor the requested technique, format, count, and tone with minimal explanation.
2. **Diagnose submitted copy.** When submitted copy is supplied, state what it communicates, what limits it for the stated goal, and whether to refine or replace it.
3. **Select techniques deliberately.** Read the quick reference table and usage guide in `references/copywriting-techniques.md`. Using the brief's funnel stage and channel, stated or reasonably inferred, discard any candidate whose **Funnel stage** or **Ideal channel** does not fit before shortlisting. Do not shortlist from the full 63 unfiltered. From what remains, shortlist 3 to 6 suitable techniques. Read the entries only for the techniques you select.
   - Recommend each technique with a short reason and its best use.
   - If the user names a technique, recommend it concisely and use its entry directly.
   - Avoid Pun, Self-Deprecation, and Chuck Norris for medical, legal, or financial businesses. Flag conditions for high-risk techniques (Anomaly, Bash Competitors, Shock Headlines) instead of silently omitting them.
4. **Write the requested number of copy options.** The requested count is the total number of options, not the number per technique. Distribute options across the best-fit techniques. Default to three options when no count is requested.
5. **Keep each option focused.** Use one or two techniques per copy option. For long-form assets, use Group D for structure and reserve Group A and B for headlines. Group E (positioning, pain, competition) is for taking a stand against a pain point or alternative, not a general structure choice. Pull from it based on fit, not asset length.
6. **Verify before presenting.** Check every copy option against two gates before showing it:
   - **Technique rule.** Re-read the `Rule` of the named technique in `references/copywriting-techniques.md` and confirm the line satisfies it. If it does not, rewrite the line or pick a different technique. Never label copy with a technique it does not execute.
   - **Anti-slop check.** Confirm the line and your explanation follow the Anti-slop rules below. Rewrite any line that fails.
7. **Handle revision requests explicitly.** When the user asks to change, rewrite, or get more examples of a copy option you already gave, keep the same technique by default. Switch techniques only if the user asks for a different one, or if the original technique does not fit. When you switch, state the new technique and why the original did not fit. Never swap techniques silently.

## Anti-slop rules

Apply these rules to every copy option and to the skill's own explanations.

- **No AI buzzwords.** Never use `unlock`, `elevate`, `unleash`, `seamless`, `streamline`, `supercharge`, `revolutionize`, `game-changer`, `next-level`, `empower`, `leverage`, `utilize`, `crucial`, `vibrant`, `landscape`, `showcase`, `delve`, `foster`, `pivotal`, or `testament`.
- **No prefabricated AI phrasing.** Never use `"It's not just X, it's Y"`, `"More than just X"`, `"In today's fast-paced world"`, `"Ready to take X to the next level?"`, or `"Imagine a world where..."`. Even in contrast techniques such as Antithesis or Goal, Not Pain, drop `"not just"`.
- **No em dashes.** Do not use em dashes (`—`), en dashes, or hyphens as dashes in generated copy or explanations. Use a period or a comma.
- **No abstract triads.** Do not stack three abstract adjectives or nouns (`"fast, reliable, scalable"`, `"power, performance, precision"`).
- **Name concrete details.** Every copy option must reference a concrete object, number, timeframe, action, or friction from the brief. If a line could appear unchanged on an unrelated product's site, rewrite it.
- **Keep rhetorical devices intentional.** Use metaphor, personification, or groups of three only when that specific technique is selected, not as default decoration.

## Response format

Use this order, omitting sections that do not apply:

```md
**Assumptions**
[Only assumptions that affect the response, plus one useful clarifying question.]

**Copy diagnosis**
[Only when submitted copy was supplied: what it communicates, what limits it, and refine vs. replace.]

**Technique recommendations**
- **[Technique].** [Why it fits.] Best for: [case].
- **[Technique].** [Why it fits.] Best for: [case].

**Copy options**
1. "[Copy]" ([Technique])
2. "[Copy]" ([Technique])
3. "[Copy]" ([Technique])

**Next step**
[One brief suggestion for testing or refining the direction.]
```

In direct mode, keep a one-line recommendation and the labeled copy options. Omit diagnosis, assumptions, and next-step advice unless necessary or requested.

For revision requests (step 7), skip straight to **Copy options**. Omit **Technique recommendations** when the technique did not change. When it did change, replace that section with one line naming the new technique and why the original did not fit.

## Examples

### Goal-only brief

"Get more demo bookings for a payroll app."

Recommend conversion techniques, state any assumptions about audience or channel, then produce three labeled copy options.

### Submitted copy

"We make accounting easy."

Diagnose the vague promise, recommend a specific technique, then provide rewrites.

### Named technique

"Direct mode: give me three Antithesis headlines for a gym."

Confirm Antithesis as the recommendation in one line, then provide three labeled headlines.
