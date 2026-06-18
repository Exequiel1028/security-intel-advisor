# 06 — OSINT (defensive: self-OSINT first)

OSINT = open-source intelligence: collecting **only publicly available**
information. In your situation its highest-value use is **self-OSINT** — looking
at yourself exactly the way a PI or adversary would, so you can *remove* what you
find (feeds the data-broker removal in file 04). A distant second is **lawfully
documenting** public information tied to surveillance/cut-outs for your counsel.

> **Boundary (same as the rest of the skill).** Public sources only. No
> pretexting/social engineering, no logging into or guessing into anything you're
> not authorized for, no accessing non-public areas, no buying another party's
> private data, no scraping that breaks a site's terms or local law. Within those
> lines, **OSINT on the adversary/counterparty is legitimate** — passive
> collection of public information is *not* stalking; stalking is a *course of
> conduct* that surveils, follows, contacts, or instills fear. Keep adversary
> OSINT (a) **public + passive**, (b) **purpose-bound** to the dispute, (c)
> **episodic, not a monitoring campaign** (repeated targeted monitoring — even of
> public posts — can cross into harassment or breach a protective/no-contact
> order), (d) **collect → document → hand to counsel**, never confront, contact,
> publish, or act. Best practice: run it **at counsel's direction** so it's
> privileged work product rather than freelance, discoverable activity.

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

## Use 3 — Adversary / counterparty OSINT (lawful, public, counsel-directed)

Legitimate for the dispute: surfacing **publicly** available facts about the
other party — assets, business interests, corporate links, prior litigation,
public statements, and the PIs/cut-outs they use. All tools below are **free /
open-source** (no paid services). Group by what you're after:

- **Entities, courts, assets, records (start here):** OpenCorporates, SEC EDGAR,
  state secretary-of-state business registries, county assessor/property sites,
  **CourtListener / RECAP** (court dockets), OFAC/sanctions lists. All free,
  authoritative, and exactly what counsel can act on.
- **People & accounts:** `Sherlock`, `Maigret`, **WhatsMyName** (username →
  public accounts), `holehe` (email → accounts), **HaveIBeenPwned**.
- **Domains / web / infra** (if they run companies or sites): `whois`, **crt.sh**
  (certificate transparency), DNSDumpster, `theHarvester`, `Recon-ng`.
- **Images & media:** reverse image on **Yandex / Google Lens / Bing** (free);
  `exiftool` for EXIF metadata on photos *they* have published. (PimEyes is
  freemium — skip; the free engines cover it.)
- **Aggregation & link-mapping:** **Maltego CE** (free community edition),
  **SpiderFoot** (OSS) — to connect entities/accounts/domains into a picture.
- **Preservation:** **Wayback Machine / archive.today** — timestamp public pages
  before they change.
- **The long tail, lazily:** **OSINT Framework** (osintframework.com) and
  **Bellingcat's Online Investigation Toolkit** are free directories that index
  the rest — one bookmark each instead of memorizing fifty tools.

Do: public + passive, purpose-bound, timestamp everything, log it like
`templates/incident-log.md`, hand to counsel. Don't: pretext, log in, monitor
on a schedule, or act on findings (see boundary box).

### Philippines note (records + legal)

The global/technical tools above work anywhere. Swap the **US record sources**
for PH equivalents (all free/public):
- **Companies / business names:** **SEC Philippines** company search + **DTI**
  business-name search (sole proprietors).
- **Listed-company disclosures:** **PSE EDGE**.
- **Professional licenses:** **PRC** online verification.
- **Case law / jurisprudence:** **Supreme Court E-Library** (published decisions —
  note: *decisions*, not live trial-court dockets).

Caveat that changes the playbook here: unlike the US, PH **trial-court dockets,
land titles (LRA / Registry of Deeds), vehicle (LTO), and voter records are NOT
openly searchable online** — they're request-based or restricted. Pulling those
is a **counsel/PI route**, not a DIY web search. Also, the **Data Privacy Act of
2012 (RA 10173)** governs processing other people's personal data (with
carve-outs, e.g. for establishing/defending legal claims), and the **Safe Spaces
Act (RA 11313)** + cyber-libel (RA 10175) bound what becomes harassment or
defamation. Net effect: in PH, adversary OSINT leans even harder on being
**counsel-directed**. Confirm specifics with your PH counsel.

## Household / network angle

Your exposure includes family and associates (Trinquier's "population", file 05).
Run the Tier 1 self-search for close household members too (with their consent),
since a relative's open profile leaks *your* address, schedule, and relationships.

## What this is NOT
Profiling the adversary from *public* sources is fine (Use 3). The line that
loses a legitimacy-based case is **method, not target**: no pretext/social
engineering, no unauthorized or guessed account access, no trackers or comms
interception (that's physical surveillance — file 03), no scheduled monitoring of
a person that becomes a course of conduct or breaches a protective order, and no
confronting/contacting/publishing based on what you find. Stay public, passive,
and counsel-directed — collect and hand off, never act.
