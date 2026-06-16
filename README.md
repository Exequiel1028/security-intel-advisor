# security-intel-advisor

A general-purpose **personal & organizational security and intelligence
advisor** skill — built around one rule:

> **Be boring, documented, and clean. Assume you're observed and give them
> nothing usable. Turn any genuine surveillance into evidence for counsel or
> the proper authority. Win on legitimacy and patience, not escalation.**

It is **defensive and legitimacy-first**. It helps you calibrate real threats vs.
anxiety, build an evidence-based threat picture, reduce your digital/physical
footprint, practice everyday OPSEC, *detect and document* (never operate
against) surveillance, manage legal/procedural exposure, harden travel and
household security, and reason about an adversary from a defensive position.

It applies across contexts — personal safety, privacy and digital hardening,
travel and event security, stalking/harassment concerns, protecting yourself or
an organization from hostile information-gathering, and contested legal or
family-corporate disputes (one important use case among many). It does **not**
do anything offensive, deceptive, illegal, or escalatory, and it never
substitutes for your own licensed professionals (lawyers, etc.).

## What's inside

```
security-intel-advisor/
├── SKILL.md                    # entry point + operating procedure
├── references/
│   ├── 00-sources-and-status.md      # the reading list; free vs. buy; how to obtain
│   ├── 01-judgment-calibration.md    # READ FIRST — threat vs. anxiety, anti-bias, ACH
│   ├── 02-legal-exposure.md          # testimony, evidence, being a strong client, assets
│   ├── 03-surveillance-detection.md  # recognize + DOCUMENT surveillance (not operate)
│   ├── 04-digital-security.md        # footprint removal, comms, household baseline
│   └── 05-strategy-reasoning.md      # weaker-position reasoning, tempo, legitimacy
└── templates/
    ├── threat-assessment.md          # per-concern worksheet
    ├── incident-log.md               # contemporaneous record for counsel
    ├── ach-matrix.md                 # competing-hypotheses grid
    └── digital-hygiene-checklist.md  # personal + household hardening
```

## Source material

Synthesizes the protective reading list: *The Gift of Fear*, *Psychology of
Intelligence Analysis* (free, CIA), *Left of Bang*, *Just 2 Seconds*, *Trial*,
*Asset Protection*, *Surveillance Countermeasures*, *Countering Hostile
Surveillance*, *Extreme Privacy*, *The Art of Invisibility*, *Permanent Record*,
*The Art of War*, *On War*, *Strategy* (Liddell Hart), *Boyd*, *The 33 Strategies
of War*, *On Guerrilla Warfare*, *Modern Warfare*, *Learning to Eat Soup with a
Knife*. See `references/00-sources-and-status.md` for status and how to obtain
each legally. (This repo distills publicly-documented frameworks; it does not
reproduce copyrighted text.)

## Using it

**Claude Code** — installed in `~/.claude/skills/`. It auto-triggers on relevant
asks ("am I being followed?", "harden my security", "what should I document",
"how do I handle this without making it worse"), or invoke explicitly:
`/security-intel-advisor`.

**OpenAI Codex** — symlinked into `~/.codex/skills/security-intel-advisor`
(per the standard install convention). Available there as a skill of the same
name.

## The boundary, restated

Detect → document → hand to the right party (your lawyer(s), police, HR, or
building security). Never confront, follow, intercept, access accounts that
aren't yours, install trackers, deceive a court, or destroy records. If the
picture ever shifts toward coordinated covert action or a threat to physical
safety, that's a conversation for your legal team and possibly authorities —
evidence-first — not a solo operation.
