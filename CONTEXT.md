# Marketing copywriting

A skill that helps users select and apply rhetorical and persuasion techniques to marketing copy.

## Language

**Technique recommendation.**
A short, reasoned selection of copywriting techniques suited to a copy brief; it is included in every response before examples.
_Avoid_: method suggestion, optional recommendation

**Copy option.**
One labeled piece of generated marketing copy. For short copy, the requested number of options is the total response count, distributed across recommended techniques (defaulting to three when omitted). For a singular long-form asset such as a landing page, the default is one structured draft unless multiple directions are requested.
_Avoid_: variants per technique

**Copy brief.**
A natural-language request containing any combination of goal, submitted copy, product, audience, channel, tone, and output type. A goal or submitted copy alone is sufficient to start; the skill states its assumptions and generates copy by default, pausing only when missing context materially affects accuracy or safety.
_Avoid_: required form, mandatory template

**Copy diagnosis.**
A concise assessment of submitted copy: what it communicates, what limits it for the stated goal, and whether to refine or replace it. It precedes technique recommendations and rewrites.
_Avoid_: rewrite without critique

**Revision request.**
A follow-up asking to change, rewrite, or get more examples of a copy option already given in the session, as opposed to a new copy brief. The skill keeps the same technique by default and switches only if the user asks or the original technique does not fit, stating the change explicitly. Every option, new or revised, is verified against its technique's Rule and the anti-slop rules before being shown.
_Avoid_: silent technique switching, treating a revision as a fresh brief

**Direct mode.**
A portable request style, such as "Direct mode" or "Just the copy", for users who want a terse response. It still names the recommendation but skips exploratory advice unless requested.
_Avoid_: agent-specific slash command

**Technique library.**
The complete reference of 63 copywriting techniques in `references/index.md` (index, quick reference, and usage guide) and `references/group-a.md` through `references/group-e.md` (full rules and examples by group). Together they are the single source of truth without duplication; the README shows representative examples and links to `references/index.md`.
_Avoid_: duplicated technique catalog

**Agent integration.**
Agent-specific instructions for installing or invoking this otherwise agent-agnostic skill. Supported examples are Claude Code, Codex CLI, Cursor, Gemini CLI, and Pi; none is the primary audience.
_Avoid_: Claude-only setup
