---
name: marketing-copywriting
description: Recommends and applies named rhetorical and persuasion techniques to marketing copy. Invoke by name. Does not fire automatically.
disable-model-invocation: true
license: MIT
metadata:
  version: "1.3.0"
  author: dcaste
  tags: copywriting, marketing, advertising, headlines, persuasion
---

# Marketing copywriting

Use this skill to turn a copy brief into marketing copy built on named techniques. It recommends techniques before writing so users can choose a direction instead of reading generic variants.

The technique library starts at `references/index.md` (table of contents, quick reference, and usage guide) with full entries split by group in `references/group-a.md` through `references/group-e.md`.

## When to use

Use this skill for new copy, submitted-copy critiques or rewrites, brainstorming, and technique selection. It covers headlines, taglines, slogans, ads, CTAs, email subject lines, social captions, radio or audio spots, and landing-page copy.

## Workflow

1. **Read the copy brief.** A goal or submitted copy alone is enough. Product, audience, channel, tone, output type, and funnel stage are useful but optional.
   - Check safety and accuracy **before reading the technique library**. Pause immediately if missing information would affect accuracy or safety, such as a regulated health or financial claim, an unknown product, or an unverified comparative claim. Do not write copy until the blocking facts are supplied.
   - Do not block on ordinary missing context. State only the assumptions that affect the response, then ask one single short question (not multiple questions joined with "and") that would improve the next iteration.
   - Never fabricate unverified numbers, timeframes, prices, guarantees, certifications, or product features that are not in the brief. When a specific figure or name is missing, anchor the copy in concrete category friction or use an explicit bracketed placeholder such as `[product name]` or `[turnaround time]`.
   - If the user writes `Direct mode` or `Just the copy`, honor the requested technique, format, count, and tone with minimal explanation, while still respecting safety pauses and channel or sector restrictions.
2. **Diagnose submitted copy.** When submitted copy is supplied, state what it communicates, what limits it for the stated goal, and whether to refine or replace it.
3. **Select techniques deliberately.** Read `references/index.md` first (the quick reference table and usage guide). Filter candidates before shortlisting:
   - Discard any technique whose **Funnel stage** or **Ideal channel** does not fit the brief (stated or reasonably inferred). Do not shortlist from the full 63 unfiltered.
   - Discard techniques marked **Visual only: Yes** for pure-text or audio channels (such as plain-text emails, email subject lines, or radio scripts).
   - For sensitive sectors (medical, legal, financial, security, or grief), discard techniques marked **Sensitive sectors: Avoid** and verify conditions before using any marked **Check**.
   - From what remains, shortlist 3 to 6 suitable techniques, then read **only** the `references/group-*.md` file(s) for the techniques you select.
   - Recommend each selected technique with a short reason and its best use.
   - **High-risk techniques:** Only recommend `Anomaly`, `Bash Competitors`, or `Shock Headlines` when they genuinely fit the brief or the user asks for them. When you include one, flag its verification conditions instead of dropping it silently. Do not list high-risk techniques that do not fit the brief.
   - **Precedence for named techniques:** If the user names a technique, check its **Sensitive sectors** and **Visual only** flags first. If it conflicts with a sensitive sector (for example, `Pun` or `Chuck Norris` for medical or legal copy) or cannot execute on the requested channel (for example, `Typographic Simile` on radio or plain-text email), flag the conflict explicitly, decline harmful pairings, and propose fitting substitutes. Otherwise, recommend it concisely and read only its group file.
4. **Write the requested amount of copy.**
   - For short copy (headlines, taglines, slogans, ads, CTAs, subject lines, social captions), the requested count is the total number of options, distributed across the best-fit techniques. Default to three options when no count is requested.
   - For a singular long-form asset (a landing page, full email, or script), produce **one** structured draft unless the user asks for multiple directions.
5. **Keep each option focused.** Use one or two techniques per copy option. For long-form assets, use Group D for structure and reserve Group A and B for headlines. Group E (positioning, pain, competition) is for taking a stand against a pain point or alternative, not a general structure choice. Pull from it based on fit, not asset length.
6. **Verify before presenting.** Check every copy option against three gates before showing it:
   - **Technique rule.** Re-read the `Rule` of the named technique in its `references/group-*.md` file and confirm the line satisfies it. If it does not, rewrite the line or pick a different technique. Never label copy with a technique it does not execute.
   - **Factual restraint.** Confirm no unverified numbers, guarantees, certifications, or product features were invented outside the brief. Replace any invented fact with a bracketed placeholder or verifiable category friction.
   - **Anti-slop check.** Confirm the copy and your explanation follow the Anti-slop rules below. Rewrite any line that fails.
7. **Handle revision requests explicitly.** When the user asks to change, rewrite, or get more examples of a copy option you already gave, keep the same technique by default. Switch techniques only if the user asks for a different one, or if the original technique does not fit. When you switch, state the new technique and why the original did not fit. Never swap techniques silently.

## Anti-slop rules

Apply these rules to every copy option and to the skill's own explanations.

- **Match the brief's language.** Write the response in the language of the brief. Adapt both the anti-slop rules (avoiding equivalent AI clichés and buzzwords in that language) and literal technique phrasing (such as "Stop," "Tired of," or "said no one ever") naturally into that language. Translate section headings to match the brief's language, and keep canonical English technique names inside option labels (for example, `(Antithesis)`).
- **No AI buzzwords.** Never use `unlock`, `elevate`, `unleash`, `seamless`, `streamline`, `supercharge`, `revolutionize`, `game-changer`, `next-level`, `empower`, `leverage`, `utilize`, `crucial`, `vibrant`, `landscape`, `showcase`, `delve`, `foster`, `pivotal`, or `testament` (nor their direct equivalents in other languages, such as Spanish `desbloquea`, `eleva`, `potencia`, `revoluciona`, `sin fisuras`).
- **No prefabricated AI phrasing.** Never use `"It's not just X, it's Y"`, `"More than just X"`, `"In today's fast-paced world"`, `"Ready to take X to the next level?"`, or `"Imagine a world where..."` (nor their equivalents in other languages). Even in contrast techniques such as Antithesis or Goal, Not Pain, drop `"not just"`.
- **No em dashes.** Do not use em dashes (`—`), en dashes, or hyphens as dashes in generated copy or explanations. Use a period or a comma.
- **No abstract triads.** Do not stack three abstract adjectives or nouns (`"fast, reliable, scalable"`, `"power, performance, precision"`).
- **Name concrete details without fabricating.** Every copy option must reference a concrete object, action, or friction from the brief or its category. If a line could appear unchanged on an unrelated product's site, rewrite it. Never invent unverified figures, timeframes, or guarantees to manufacture specificity.
- **Keep rhetorical devices intentional.** Use metaphor, personification, or groups of three only when that specific technique is selected, not as default decoration.

## Response format

### Standard short copy

Use this order, omitting sections that do not apply:

```md
**Assumptions**
[Only assumptions that affect the response, plus one single short clarifying question.]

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

### Long-form assets (landing page, full email, script)

Use the same sections above, and replace **Copy options** with a single labeled draft (unless multiple directions were requested):

```md
**Copy draft**
- **Hero headline** ([Technique]): "[Copy]"
- **Subheadline** ([Technique]): "[Copy]"
- **Body** ([Technique]): [Paragraphs]
- **CTA** ([Technique]): "[Copy]"
```

### Direct mode

Use only these two blocks (omit assumptions, diagnosis, and next-step advice unless necessary or requested):

```md
**Technique recommendation**
[One line confirming the technique(s) and fit.]

**Copy options**
1. "[Copy]" ([Technique])
```

### Revision requests (step 7)

Skip straight to **Copy options**. Omit **Technique recommendations** when the technique did not change. When it did change, put one line before **Copy options** naming the new technique and why the original did not fit. Omit **Next step** unless a concrete test suggestion adds value.

### Paused briefs (step 1)

When pausing for safety or missing core facts, omit **Copy options** and use:

```md
**Why I am pausing**
[One short paragraph stating the exact accuracy, safety, or missing-product blocker.]

**Needed before writing**
- [Specific verified fact or clarification]

**How we can proceed**
[One brief sentence stating what you will produce once those facts are provided.]
```

## Examples

### Goal-only brief

"Get more demo bookings for a payroll app."

Recommend conversion techniques from `references/index.md`, state any assumptions plus one short question, then produce three labeled copy options anchored in payroll friction (using placeholders rather than invented demo times or guarantees).

### Submitted copy

"We make accounting easy."

Diagnose the vague promise, recommend fitting conversion techniques, then provide labeled rewrites.

### Named technique

"Direct mode: give me three Antithesis headlines for a gym."

Confirm Antithesis in one line under `**Technique recommendation**`, read `references/group-b.md`, then provide three labeled headlines.
