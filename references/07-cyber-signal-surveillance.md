# 07 — Cyber & Signal Surveillance Defense (detect · harden · preserve · hand off)

This file is the standing protocol for when the threat is **technical**: the
adversary may be tracking location, reading communications, or watching devices
through software or the cellular/RF layer. It has two jobs that run together:

1. **Counter the surveillance** — contain it and harden so it stops working.
2. **Build the case** — preserve what the surveillance leaves behind so it
   becomes evidence for the user's counsel and the proper authority.

> **Boundary (unchanged from the rest of the skill).** This is **defensive
> only**. Detect and DOCUMENT — never operate. No building or using interception
> tools, IMSI catchers, SS7 queries, stalkerware, RATs, account access, or
> trackers, even "to test" or "to do back to them." Replicating the adversary's
> method is a crime and forfeits the legitimacy that is the weaker party's center
> of gravity (file 05). Specialized work — forensic imaging, RF detection, TSCM
> "bug sweeps" — is **professional-first, and best retained through counsel** so
> it is privileged and admissible. The user's role is: notice, preserve, harden,
> log, hand off.

Grounding: Bazzell *Extreme Privacy* and Mitnick *Art of Invisibility* (file 04
hardening); Magee *Surveillance Countermeasures* and Van Horne/Riley *Left of
Bang* (indicators); de Becker + Heuer (file 01 calibration). Distilled, not
reproduced.

---

## The loop (run in this order, every time)

**Calibrate → Identify vector → Contain & harden → Preserve evidence → Document
→ Escalate.** Do not skip Calibrate. Do not let "contain" destroy evidence
(see §Preserve — the most common self-inflicted wound is wiping the proof).

### Step 0 — Calibrate (file 01 first)
Is this an evidence-based indicator or an anxiety spike? Technical fear is
especially prone to false positives (a hot battery is usually a bad app, not
spyware). Demand a **specific, observed** anomaly before treating it as real.
The strongest signal is a **disconfirming test that the user already ran** — e.g.
"we evaded the physical tail but were re-acquired; tracking stopped only when we
changed the number and handset." That isolates the vector and is worth more than
any hunch.

### Step 1 — Identify the vector (the table below)
Map the observed indicator to a class of method. The class tells you both the
countermeasure and what evidence exists to preserve. Don't over-specify the
exact technique — class is enough to act.

### Step 2 — Contain & harden
Apply the countermeasures for that vector (and the baseline in §Baseline). Goal:
make the surveillance stop producing useful output without tipping the adversary
more than necessary.

### Step 3 — Preserve evidence (BEFORE cleaning)
Whatever the surveillance left — a suspect app, a login alert, a forwarding
rule, a screenshot of a tracking interface — is evidence. Preserve it first;
clean second. Forensics through counsel.

### Step 4 — Document
Log every observation in `templates/incident-log.md` and, where it implicates a
specific capability/actor, feed `templates/surveillance-intake-interview.md`
(this produces the structured fact set counsel needs).

### Step 5 — Escalate
Hand the package to counsel. Where there's misuse of authority, illegal
interception, or threat to physical safety, that's also a matter for the proper
authority (and, on safety, police now — not at the next check-in).

---

## Vector table — indicator → method class → countermeasure → evidence

### A. Device-level (the phone/computer is compromised)
- **Indicators:** battery/heat/data spikes with no cause; unknown
  apps/profiles/certs; settings re-enabling themselves; adversary knows things
  only said near the device; tracking that follows the *device* regardless of
  number.
- **Class:** stalkerware / spyware / RAT / malicious MDM profile.
- **Countermeasure:** stop using the suspect device for anything sensitive; move
  to a **clean device** with **new accounts**; do **not** sign compromised
  accounts into the clean device (re-links it). App-based 2FA, OS updated,
  remove unknown profiles only *after* preservation.
- **Preserve:** do **not** factory reset or "clean" the device — that destroys
  proof and can read as spoliation. Power off / airplane mode, set aside, image
  via counsel-retained forensics. Photograph the suspect app/profile screens
  first.

### B. Account / cloud (no device access needed)
- **Indicators:** login alerts from unknown places/devices; unfamiliar devices
  in Apple ID / Google security; location-sharing you didn't enable; mail
  **auto-forwarding or filter rules** you didn't create; password reset emails
  you didn't request.
- **Class:** account compromise / abused location-sharing (Find My, Google
  location sharing, shared family plan) / silent mail forwarding.
- **Countermeasure:** from a **clean** device, audit linked devices & active
  sessions, revoke unknowns, change passwords, enable app-based 2FA, **delete
  rogue forwarding/filter rules**, turn off location-sharing. Never reset
  credentials from a possibly-compromised device (keylogger risk).
- **Preserve:** screenshot the linked-devices list, the login-history/alerts,
  and any forwarding rule **before** deleting; export account activity if the
  provider allows.

### C. Network (traffic interception / MITM)
- **Indicators:** forced onto an open/unknown Wi-Fi; cert warnings; a configuration
  profile or root cert you didn't install; a "free" hotspot near home/office.
- **Class:** rogue AP / MITM / installed root certificate.
- **Countermeasure:** avoid untrusted Wi-Fi; reputable VPN on untrusted networks;
  remove unknown root certs/profiles; use apps with certificate pinning; cellular
  data over sketchy Wi-Fi.
- **Preserve:** screenshot the profile/cert and the network name; note when/where.

### D. Signal / RF & carrier layer (locates the SIM/number, not the handset)
- **Indicators:** location resolved to a **~100–300 m radius** (cell-sector
  precision, *not* GPS); tracking keyed to the **number** and broken by changing
  the number (not just the handset); sudden loss of service / "SOS" with no
  outage (possible **SIM-swap** or **IMSI catcher**); SMS 2FA codes you didn't
  request; an adversary with telecom or law-enforcement reach.
- **Class:** carrier-side location (cell-sector / lawful-intercept channel),
  SS7-type signaling query, IMSI catcher / cell-site simulator, SIM-swap, SMS
  interception.
- **Countermeasure:** the variable is the **MSISDN/IMSI** — a **burner with a
  compartmented number** the adversary cannot associate with the user defeats
  carrier-side tracking. Compartment the number hard (see §Burner). Move 2FA
  **off SMS** to an authenticator/security key. Carrier account PIN/port-freeze
  to blunt SIM-swap. **You cannot "scan" for an IMSI catcher yourself — that's a
  professional TSCM task via counsel.**
- **Preserve:** screenshot/record the tracking interface if it was *shown to or
  observed by* the user (this is eyewitness evidence of capability); log the
  radius, the number tracked, who was present, the timing. The technical *how* is
  proven later by **carrier records subpoenaed by counsel** + a **telecom expert**
  — not by the user. (See `templates/` counsel-memo pattern.)

### E. Physical tracker (locates the vehicle/object, not the phone)
- **Indicators:** adversary re-acquires location **despite a clean burner**;
  unexplained battery/magnetic box in/under the vehicle; a planted item
  (AirTag/Tile "unknown tracker" alert).
- **Class:** GPS vehicle tracker / Bluetooth tag.
- **Countermeasure:** this is the vector a phone swap does **not** fix — flag it
  whenever carrier/device fixes don't stop tracking. Physical inspection by a
  **trusted mechanic or security professional**; use the phone's "unknown
  tracker" detection for tags.
- **Preserve:** do **not** rip it out and bin it. Photograph in place; have it
  removed/handled by a professional so chain of custody holds; it may carry
  forensic links to whoever planted it.

### F. Premises / comms interception (eavesdropping)
- **Indicators:** adversary repeats things said privately indoors/on calls;
  physical "bug" concerns.
- **Class:** wiretap / hidden audio-video / recording.
- **Countermeasure:** treat sensitive conversations as potentially overheard
  until a professional sweep clears the space; hold them elsewhere meanwhile.
  **TSCM sweeps are professional-first via counsel.**
- **Preserve:** note specifics of what was repeated back and when — that pattern
  is itself evidence; don't tear walls apart hunting for a device.

---

## Baseline hardening (do this regardless of vector — pulls from file 04)
- Clean device + **new accounts**; never relink compromised accounts.
- **App-based 2FA or hardware keys**, not SMS, on every important account.
- Unique passphrases via a manager; check HaveIBeenPwned for exposed creds.
- OS/app updates current; remove unknown profiles/certs/apps (after preservation).
- Location-sharing off; audit linked devices/sessions on every major account.
- Carrier account PIN + port-freeze.
- **Compartmentation is the whole game on the signal layer** — see §Burner.
- Extend the audit to **household members' devices and accounts** — a relative's
  compromised account or open location-sharing leaks the user's location too
  (file 05 "population" angle).

## §Burner — keeping a clean number clean
A burner only works if the number never becomes associatable with the user's
identity in any database the adversary can reach:
- New device, **new** Apple/Google accounts — never sign in the old ones.
- Number given **only** to a tight, vetted list; never to anyone connected to
  the adversary's network, even trusted-but-leaky contacts.
- Not used to log into old/compromised accounts; not synced to old contacts;
  minimal apps; location-sharing off; app-based 2FA.
- If tracking resumes anyway, the number leaked **or** the vector is physical
  (Vector E) — re-run the loop.

---

## What the user supplies vs. what professionals/counsel supply
- **User:** notices the indicator, preserves it intact, hardens, logs, runs the
  intake interview, hands off. Eyewitness observation of a tool *in use* is
  high-value and squarely the user's to give.
- **Professionals (via counsel, for privilege/admissibility):** forensic device
  imaging, malware identification & attribution, RF/TSCM sweeps, telecom expert
  affidavits.
- **Counsel:** compels carrier/account records by subpoena, frames offenses,
  decides Ombudsman/NBI/police referrals, runs the litigation.

The division is the safety rail: the user never has to *do* the technical or
offensive thing to win — they document that it was done **to** them, and the
lawful machinery establishes the rest.
