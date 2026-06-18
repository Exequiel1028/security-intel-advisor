# 06 — OSINT (defensive: self-OSINT first)

OSINT = open-source intelligence: collecting **only publicly available**
information. In your situation its highest-value use is **self-OSINT** — looking
at yourself exactly the way a PI or adversary would, so you can *remove* what you
find (feeds the data-broker removal in file 04). A distant second is **lawfully
documenting** public information tied to surveillance/cut-outs for your counsel.

> **Boundary (same as the rest of the skill).** Public sources only. No
> pretexting, no logging into anything you're not authorized for, no buying
> another party's private data, no scraping that breaks a site's terms or local
> law. **Self-focused by default.** OSINT *against the adversary or third parties*
> is not a DIY operation — in a dispute it reads as stalking/harassment, can
> violate privacy law, and becomes impeachment material against you. If
> investigating someone else is warranted, it's your **counsel's call**, ideally
> run by a **licensed investigator they retain** (lawful, and shielded by
> privilege). You collect on *yourself*; you hand everything else to counsel.

## Use 1 — Self-OSINT: find your footprint, then remove it (do this)

Run yourself through these, log what's exposed, then opt out / lock down per
file 04. Bazzell's *Extreme Privacy* (in `resources/sources/`) is the keystone —
his **IntelTechniques.com** search tools and workbook are built for exactly this.

**Tier 1 — high value, low effort, free:**
- **IntelTechniques tools + Extreme Privacy workbook** (Bazzell) — the guided
  self-search and the data-removal workbook. Start here.
- **HaveIBeenPwned** — which breaches expose your emails/passwords (drives the
  password/2FA work in file 04).
- **People-search / data-broker sites** — search your own name, phone, address
  on the big ones (Spokeo, BeenVerified, Whitepages, Radaris, TruePeopleSearch,
  etc.). Whatever you find is what a PI buys for ~$20 → opt out of each.
- **Reverse image / face search** — Google Lens, Bing, Yandex, and **PimEyes** —
  to find where *your* photos/face appear publicly.
- **Username / email enumeration** — `holehe` (email → which sites have an
  account), `Sherlock` / **WhatsMyName** (username → accounts). Surfaces old,
  forgotten, or reused accounts to close.
- **Targeted Google ("dorking") on yourself** — `"your name" site:` , your phone,
  old addresses, employer — see what's indexed.

**Tier 2 — only if Tier 1 shows a sprawling footprint:**
- **SpiderFoot** (open source, automatable) or **Maltego CE** — map your own
  exposed surface and how data points link. Heavier; skip unless the manual pass
  reveals you're badly exposed.

## Use 2 — Lawful documentation for counsel (narrow)

- **Wayback Machine / archive.today** — preserve a public web page as timestamped
  evidence before it changes or disappears.
- **Public records** — court dockets, property, business/corporate registries
  relevant to the dispute are public; pulling them is fine. Give to counsel.
- Do **not** turn these into a profiling operation against the adversary — see
  the boundary box. Document, hand off, stop.

## Household / network angle

Your exposure includes family and associates (Trinquier's "population", file 05).
Run the Tier 1 self-search for close household members too (with their consent),
since a relative's open profile leaks *your* address, schedule, and relationships.

## What this is NOT
Not adversary surveillance, not profiling third parties, not pretext/social
engineering, not paid background-check services run on other people. Those cross
the line from defense into the very conduct that loses a legitimacy-based case.
If you think you need them, that sentence is your cue to call counsel, not a tool.
