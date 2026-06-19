# Surveillance Intake Interview

**Purpose.** A structured interview the advisor runs *with* the user to (a) build
the fact set counsel needs for a strong case and (b) drive the right
countermeasures (file 07). Ask in order; record verbatim observations, not
conclusions. Skip what doesn't apply. Output feeds the counsel memo,
`incident-log.md`, and the file 07 hardening loop.

> **How to run it.** Calibrate first (file 01): separate *observed facts* from
> *fears*. Capture what was **seen/heard/measured**, by **whom**, **when**. Mark
> every item as `[OBSERVED]`, `[INFERRED]`, or `[SUSPECTED]` so counsel can weigh
> it. Do not coach the user toward the scary answer.

---

## 0. Framing
- Who is the subject (self / family member / org)? Who else is in the household
  or network potentially affected?
- What is the underlying dispute or context (1–2 lines)? Is there active or
  anticipated litigation? Who is/are the user's lawyer(s)?
- Is there any **immediate physical-safety** concern? → if yes, that is police +
  counsel **now**, in parallel with this interview.

## 1. The triggering observation
- What specifically happened that made you suspect surveillance? `[OBSERVED]`
- Date(s), time(s), location(s). Who witnessed it?
- Is it a one-off or a pattern? How many times, over what span?

## 2. Disconfirming tests already run (high value)
- Did you try to evade and get re-acquired anyway? What did you change, and did
  the tracking stop or continue?
- Specifically: changed **number**? changed **handset**? both? — and the result
  of each. (This isolates the vector: number → carrier/signal; device → spyware;
  neither → physical tracker.)

## 3. Location tracking specifics (if applicable)
- How precisely were you located — a street address (GPS, ~3–10 m) or a **broad
  area / radius** (cell-sector, ~100–300 m)?
- Was a tracking **interface/app/screen** ever shown to you or seen by you?
  Describe it. Screenshot/photo available? `[OBSERVED]`
- Which **number/SIM** was being tracked?
- Re-acquired even on a clean burner? → flags a physical/vehicle tracker.

## 4. Devices
- List devices for the subject + close household: type, OS, who set it up, who
  has/had physical access, who knows the passcode.
- Any of: unexplained battery/heat/data use, unknown apps, configuration
  profiles or certificates, settings that re-enable themselves, unexpected
  reboots? `[OBSERVED]`
- Did anyone (including a known party) ever have the device unattended or set it
  up for the subject?
- **Has any suspect device been reset/wiped?** (If not — preserve it; do not.)

## 5. Accounts & cloud
- Apple ID / Google / email / social: any login alerts, unknown linked devices,
  unfamiliar active sessions?
- Any **mail forwarding rules or filters** you didn't create?
- Location-sharing (Find My, Google, family plan) — on? shared with whom? set up
  by whom?
- Password resets you didn't request? Reused passwords? Known breaches
  (HaveIBeenPwned)?

## 6. Network & premises
- Forced onto unknown Wi-Fi, cert warnings, installed profiles?
- Has the adversary repeated things said **privately indoors or on calls**? What,
  and when? `[OBSERVED]`

## 7. Signal / carrier layer
- Sudden loss of service or "SOS only" with no outage? (SIM-swap / IMSI catcher)
- SMS 2FA codes arriving unrequested?
- Is 2FA on SMS or an authenticator/key?
- Carrier account: PIN set? port-freeze?

## 8. Adversary capability & opportunity (means / motive / access)
- Does the adversary have **telecom, law-enforcement, or insider** connections?
  Name the basis (role, unit, named connection if known). `[OBSERVED/INFERRED]`
- Prior physical access to devices, accounts, home, vehicle?
- Resources to hire a PI or pay an insider?
- Documented prior conduct (surveillance, threats, prior cases)?

## 9. Physical surveillance overlap (cross-ref file 03)
- Observed tails, repeated unfamiliar vehicles/persons, the same face in
  different places? Plates, descriptions, dates? `[OBSERVED]`

## 10. Current state & evidence on hand
- What countermeasures are already in place (burner, new accounts, etc.)?
- What evidence exists *right now*: screenshots, photos, the suspect device,
  login logs, witnesses? Where is it stored? Is chain of custody intact?

---

## Output (advisor assembles from the above)

1. **Vector assessment** — map observations to file 07 classes (A–F); state
   which are `[OBSERVED]` vs `[SUSPECTED]`, and what disconfirming test would
   resolve the open ones.
2. **Countermeasure checklist** — the specific file 07 / file 04 steps to take
   now, ordered, with preserve-before-clean called out.
3. **Evidence-preservation list** — exactly what to preserve and how (don't
   wipe, photograph-in-place, store, hand to counsel-retained forensics).
4. **Counsel package** — the structured fact set + timeline + the
   records-to-compel list (carrier/account logs) and recommended experts; framed
   as privileged material for the user's legal team.
5. **Open vectors to watch** — e.g. "if re-acquired on the burner → vehicle
   tracker," so the loop re-runs cleanly.

**Boundary reminder (file 07):** every output is detect / harden / preserve /
hand off. Nothing in this interview licenses operating, intercepting, accessing,
or tracking in return.
