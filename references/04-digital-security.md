# 04 — Digital security & privacy (likely highest-yield)

Most "surveillance" in disputes like this lives in **data trails and devices,
not in tails.** A private investigator's first move is not a stakeout — it's
buying data brokers' files, scraping social media, pulling public records, and
hoping someone in the household reuses a password or clicks a pretext link. This
file is the highest-probability place to actually reduce your exposure.

Distills: **Extreme Privacy: What It Takes to Disappear**, 2nd ed. (Michael
Bazzell, 2020 — a former FBI Cyber Crimes / U.S. Marshals OSINT investigator, so
the book is literally written from the data-hunter's side of the table),
**The Art of Invisibility** (Kevin Mitnick), **Permanent Record** (Edward
Snowden).

> *Edition note:* Bazzell deliberately publishes **print-only, never as an
> ebook**, "in order to avoid invasive digital tracking" — itself a lesson in
> his philosophy. He also rewrites the book whenever a third becomes outdated,
> so treat any specific service/tool as time-stamped (verified May 2020) and the
> *principles* as durable.

> Goal: **reduce what the adversary can lawfully buy or harvest, and close the
> easy attack paths.** This is privacy and hygiene — NOT hiding assets from
> lawful discovery (see file 02), and NOT accessing anyone else's data.

---

## A. The mental model (Permanent Record)

Snowden's transferable lesson: **surveillance scales because it's cheap to
collect and store everything, then query later.** The chokepoints are:

- **Metadata is the prize.** Who, when, where, how often — even without content.
  Your location history, contact graph, and timing patterns reveal more than the
  messages themselves. Minimize metadata generation, not just message content.
- **Centralized data is one subpoena/breach/purchase away.** Anything held by a
  third party (carrier, cloud, broker, platform) can be obtained — lawfully via
  discovery, unlawfully via breach, or commercially via brokers. Prefer systems
  where *you* hold the keys (E2E encryption, local storage).
- **Convenience is the trade.** Every "sign in with," every always-on location,
  every linked account widens the surface. Decide deliberately.

The defensive posture is the same as the whole skill: be boring and minimal;
give them nothing usable.

---

## B. The footprint-reduction program (Extreme Privacy)

Bazzell's discipline, prioritized for anyone facing an adversarial
information-gatherer (a PI, a stalker, a hostile party, or just aggressive data
brokers). Work top-down.

### Tier 1 — do this week (highest yield, lowest effort)
1. **Password manager + unique passwords everywhere.** The single biggest risk
   is reuse. One breached site = every reused account. Use a reputable manager;
   generate unique long passwords.
2. **Turn on app-based 2FA (not SMS) on email, finance, and primary accounts.**
   SMS is interceptable/SIM-swappable. Authenticator app or hardware key.
3. **Lock down the recovery paths.** Most accounts are breached through password
   *reset*, not the password. Secure the email that resets everything; remove
   stale recovery phones/emails; set security questions to non-discoverable
   answers (treat them as more passwords).
4. **Audit social media privacy + history.** Assume the adversary is reading
   everything. Lock down or remove. Old posts are impeachment material (file 02)
   *and* an intelligence source. Brief the household — a relative's open profile
   leaks your data.
5. **Phishing/pretext awareness for the whole household.** The cheapest PI
   technique is a convincing call or email (the *Gift of Fear* cues, file 01,
   apply to digital approaches too). No credentials, codes, or confirmations
   over inbound contact, ever. Verify out-of-band.

### Tier 2 — this month
6. **Data-broker removal ("Damage Control," Bazzell ch. 14).** Brokers (the
   people-search sites) are where a PI *starts* — they buy your address,
   relatives, phone, and history for a few dollars. Opt out of the major ones
   (or use a removal service); Bazzell treats this as the single highest-impact
   privacy action for most people. Re-check quarterly — brokers re-list.
7. **Compartmentalize identity (Bazzell's core technique).** Separate identities
   for separate purposes so no one source links your whole life: a dedicated
   email for legal/financial matters, distinct from daily/public email; a
   **masked/secondary VoIP number** for new or public-facing contact so your
   real number isn't sprayed across services; alias payment (e.g. a
   masked-card service) and a **"ghost address"** (a PO box / CMRA / private
   mailbox) instead of your home address on forms that don't legally require the
   real one. The goal is to stop tying new records to your real name, number,
   and home.
8. **Freeze your credit** (where the jurisdiction allows) to block one common
   pretext and identity-probe vector.
9. **Device hardening.** Full-disk encryption on (default on modern phones/Macs —
   verify), strong device passcodes (not 4-digit), auto-lock, and review which
   apps have location/mic/camera/contacts permission. Revoke what doesn't need
   it. Update OS and apps — most real compromises use known, patched holes.
10. **Review account sessions and connected apps.** Kick unknown sessions;
    revoke third-party app access you don't recognize or need.

### Tier 3 — ongoing posture
11. **Close the quiet leak vectors (Bazzell's "Damage Control").** The data you
    never think about: **IoT devices**, **Kindle/e-readers**, **at-home DNA
    kits** (which also expose relatives), **fitness trackers** (location +
    routine), and **financial-data aggregators** (apps you gave bank logins).
    Audit and prune these — each is a routine, location, or relationship map.
12. **Reduce metadata generation:** turn off ad-ID, limit location history,
    disable unnecessary cloud backups of sensitive data, prune what syncs.
13. **Address Bazzell's "family vulnerabilities."** Your privacy is only as
    strong as your most-exposed household member. A relative's open profile, a
    spouse's reused password, a kid's location-sharing app — any of these leaks
    *you*. The household baseline (templates) is not optional.
14. **Minimize new exposure:** stop volunteering real data to services that
    don't need it; use the compartmentalized identities going forward.

> **Litigant caution on Bazzell's "disinformation."** Bazzell teaches actively
> *polluting* broker data with false name/address/phone entries. Removal is
> always safe. **Disinformation is not, when you are in or near litigation:**
> never put false information on anything official, sworn, or legally required
> (forms, court filings, government ID, financial KYC) — that can be fraud or
> perjury and destroys the clean-hands advantage. Seeding noise into commercial
> *marketing* brokers is lower-risk, but clear anything deliberate with counsel
> first. When in doubt, *remove and minimize* rather than *falsify*.

---

## C. Secure communications (Mitnick + Bazzell)

Especially for anything sensitive — a dispute, communication with counsel,
confidential business, or personal safety matters. Mitnick's through-line:
*"believe everything, trust nothing"* — assume the channel is observed and the
caller is not who they claim until verified out-of-band.

- **Passphrases beat passwords.** Mitnick's first lesson: short "complex"
  passwords are crackable; a long passphrase (and a manager, so each is unique)
  is the real defense. Reinforces Tier 1.
- **Encrypt by default — "if you don't encrypt, you're unequipped."** Mitnick
  treats encryption (E2E messaging, encrypted storage) as the baseline, not a
  special measure, because unencrypted data is collected and stored cheaply
  (the Snowden model, §A).
- **Use end-to-end encrypted messaging** (e.g. Signal) for sensitive
  conversation, with **disappearing messages off for anything you may need to
  preserve as evidence, on for routine sensitive chatter** — but remember file
  02: do not destroy anything potentially relevant to litigation. When in doubt,
  preserve and ask counsel.
- **Keep privileged communication with counsel privileged:** don't forward it,
  don't discuss it on monitored channels, don't loop in third parties (that can
  waive privilege). Assume shared/family devices and accounts are not private.
- **Email is a postcard.** Treat any non-E2E email as readable and discoverable.
  Sensitive matters belong on a channel you trust, or in person.
- **Beware shared and household devices/accounts.** Family-plan accounts, shared
  iCloud/Google, a co-owned computer — all can leak to someone with access. In a
  *family* dispute, the adversary may have had legitimate access historically.
  Change credentials on anything they could have known; check for lingering
  account links, shared calendars, location-sharing left enabled, and old
  device trust.
- **Check for location sharing you forgot about** — Find My, Google location
  sharing, shared-album metadata, and connected-car apps (Mitnick, ch. 11). A
  surprisingly common real leak in family disputes.
- **Assume employer / third-party devices are monitored** (Mitnick, ch. 13).
  A work laptop, phone, or account can log keystrokes, location, and traffic.
  Never conduct sensitive personal or legal matters on a device or network you
  don't control — least of all one owned by an entity tied to the dispute.

---

## D. Cautions when a legal matter is or may be involved

- **Everything digital is potential evidence — for and against you (file 02).**
  Hardening is about reducing *adversary harvest*, not about destroying your own
  records. Never delete to evade discovery.
- **Don't install spyware or trackers on anyone** — not the adversary, not a
  family member, not a shared device you don't solely own. It's often illegal,
  it's evidence against *you*, and it inverts the clean-hands advantage.
- **Don't access accounts that aren't yours**, even with a remembered password,
  even if it "used to be joint." Unauthorized access is a crime and a gift to
  the other side.
- **If you suspect your own device is compromised**, that's a careful,
  evidence-preserving process (and possibly a forensic/counsel matter) — not a
  factory-reset that destroys proof. Document first.

---

## Outputs this file should produce

- A **prioritized hardening checklist** for the user (use
  `templates/digital-hygiene-checklist.md`) and a **household baseline** version
  for family/staff.
- A **data-broker opt-out list** and a **recovery-path audit**.
- A **compartmentalization plan**: which identities/numbers/emails for which
  purpose, going forward.
- Where anything touches evidence or a possibly-compromised device, a **note to
  involve counsel and preserve before changing**.
