# 14 — Clinic Edition (B2B)

*Status: planned, not built. Build only after the gate in §10.1 passes.*

*This file follows [00-decisions.md](00-decisions.md). Where the two differ, 00-decisions.md wins; §2.12 lists the changes it would need. Strategy background is in [PLAN.md](../../research/1m-plan/PLAN.md) §3.3 and §5.7.*

*This is practical information, not legal advice. A health-tech lawyer must review the BAA, the Clinic Terms and the patient consent copy before the first real patient joins.*

## At a glance

| Item | Decision |
|---|---|
| What it is | Clinics link their GLP-1 patients to the same PillPath app with a clinic code or an invite link. Linked patients see the clinic's branding and get Premium included. The clinic gets a web dashboard of the metrics each patient agreed to share. |
| Buyers | Med spas, medical weight-loss clinics, primary-care practices with cash-pay GLP-1 programs, and small telehealth brands. The brands are often built on white-label platforms: Qualiphy, LegUpRx, RxP Now, MD Integrations, OpenLoop. |
| Price | **$399 per location per month**, including 150 linked patients. **$2 per patient per month** above that. **30-day free pilot.** Annual prepay gets 2 months free. |
| Where clinic data lives | A separate "clinic lane" on Google Cloud, under Google's BAA. The consumer lane (Cloudflare Worker, RevenueCat, PostHog) never receives clinic data. |
| AI | None on patient data in the MVP |
| Gate | Build only when consumer revenue reaches **$50k in a trailing 30 days**, or **5+ clinics request a pilot** (§10.1) |
| Build | About 3–4 weeks of Claude Code work (§2.11) |
| Targets (plan) | Pilots from Mon 4 Jan 2027 (00-decisions §9). New paying clinics Feb–Sep 2027: 3, 5, 7, 9, 10, 12, 12, 14, as in `pillpath/finance/model.py`. After 3% monthly churn that gives **≈67 active clinics and ≈$26.6k MRR by September 2027**. Starting design partners in mid-December is the upside case (≈79 clinics, §10.5). |
| Weight in the plan | About $98k of the model's $1.53M 12-month revenue (≈6%; 15-financial-model §1.1). The consumer app passes $1M without it, so clinic work never displaces the consumer engine. |

---

## 1. Product spec

### 1.1 Principles

- **One app.** Clinic branding is configuration inside PillPath, never a separate App Store app (Apple 4.2.6).
- **The patient decides.** Sharing is opt-in, listed item by item on one screen, and can be revoked at any time. Nothing else leaves the phone.
- **Minimum necessary.** The sync schema carries only numbers, dates and fixed choices. There is no free text, no photos and no chat.
- **No clinical advice from PillPath.**
  - The clinic sees what the patient entered, and PillPath never interprets doses (00-decisions §11.1).
  - The patient app never gives missed-dose advice (00-decisions §6).
- **Not an emergency channel.**
  - Patients are told their clinic may not see logs right away.
  - The app's fixed red-flag escalation stays unchanged (00-decisions §11.8).

### 1.2 Patient linking flow

There are two ways in, and both lead to the same consent screen.

| | Invite link (preferred) | Clinic code |
|---|---|---|
| Who starts | Staff add the patient (name required; date of birth and chart number optional), then copy the link or print its QR code | Patient types the location's code (e.g. `GLOW-4827`) from a flyer, a card or a text |
| Identity match | Built in: the invite belongs to that patient record | Patient enters full name and date of birth; staff approve the request |
| Premium unlocks | Right after consent | Provisionally for up to 72 hours while the request waits; fully on staff approval. Requests expire after 14 days. |
| Format | `https://<domain>/open/clinic#K7Q2-MX9D`. The part after `#` is an 8-character invite code: no look-alike characters, single-use, valid 14 days, rate-limited. It always has a digit among its first four characters, so it can never look like a clinic code. It uses the existing universal-link path (03-architecture §7). Browsers never send the part after `#` to a server, so Cloudflare and our logs never see the code. | `GLOW-4827`: 4 letters (from the clinic's name) + 4 digits (2–9), case-insensitive. Staff can rotate or disable it; lookups are rate-limited. QR codes and links use `https://<domain>/open/clinic#GLOW-4827`. The app sends either kind of code to the same endpoint. |
| Sent by | The clinic, through its own text, email or portal. **PillPath never messages patients.** | The clinic's printed flyer, counter card or its own texts |

**Invite link, step by step**
1. Staff go to Patients → Add patient → Copy invite (or Print QR).
2. The patient taps the link on their iPhone.
   - If PillPath is installed, the universal link opens the Join screen.
   - If not, the website's existing `/open/*` fallback page shows the App Store button and the code, read from the fragment on the page itself: "After installing, tap this link again, or open PillPath → Have a code? → Clinic code → K7Q2-MX9D." This page loads no analytics or third-party scripts, since some of them record full URLs, fragment included.
   - If the patient hasn't finished onboarding, they join first, and onboarding then continues (medication, dose, schedule) with the paywall skipped.
3. The Join screen shows the clinic's logo and name: "Glow Med Spa invited you to their GLP-1 program in PillPath." The patient taps **Continue** and sees the consent screen.
4. The patient taps **Agree and join**. The link goes live, the branding appears, the first sync runs, and Premium unlocks ("Included by Glow Med Spa").

**Clinic code, step by step**
1. The patient opens the code entry in one of two ways:
   - **Have a code?** on the Welcome screen, the paywall or Settings. It now offers a choice: **Clinic code**, or **Offer code**, which opens Apple's sheet as today (01-product-spec Screen 1; 05-monetization).
   - Settings → Clinic → Join a clinic program.

   They enter the code.
2. The app shows the clinic's logo, name and location, and asks "Is this your clinic?"
3. The patient enters full name and date of birth, sees the consent screen, and taps **Request to join**.
4. The app shows "Waiting for Glow Med Spa to confirm." Only the request (name, date of birth and a random install ID) is uploaded before approval.
   - The app has a hard paywall with no free tier (01-product-spec §1). So that a waiting patient isn't stuck at it, the request comes with **provisional Premium for up to 72 hours**, once per device.
   - If staff haven't approved within 72 hours, the paywall returns with a "Still waiting for Glow Med Spa" banner.
   - The clinic isn't billed for pending requests.
5. Staff see the request at the top of Patients and choose **Approve** or **Decline**. When approving, they can match it to an existing record.
   - After approval, the next sync activates the link.
   - If the request is declined or expires, the app says so.

**Consent screen (exact copy, version `clinic-consent-v1`; lawyer review required before use)**

> **Share with Glow Med Spa?**
>
> If you join, PillPath will share the items below with Glow Med Spa's care team so they can follow your progress between visits. PillPath stores them for Glow Med Spa on secure US servers and updates them every few hours while you use the app.
>
> **What's shared**
> - Your name (and date of birth, if you enter it)
> - Your medication and dose, exactly as you entered them
> - Your dose schedule, and which doses you log as taken (doses you don't log show as "not logged")
> - Your weight entries, including weights from Apple Health
> - Side effects you log, with how bad they were
> - Your weekly check-in: food-noise score, and whether you'd like them to contact you
> - Your next refill date, if you enter one
> - When the app last shared
>
> [Toggle, off by default] **Also share my last 30 days**
>
> **Never shared:** your coach chats, meal photos and food logs, progress photos and measurements, and anything else not listed above.
>
> Glow Med Spa may not see what you log right away. If you feel very unwell, call them or 911.
>
> You can stop sharing anytime in Settings → Clinic. What was already shared stays in your clinic's records. Glow Med Spa includes PillPath Premium while you're sharing, and for 7 days after you stop.
>
> [**Agree and join**]  [Not now]  ·  How PillPath protects clinic data

Notes on the consent screen:
- The server stores the consent version, a hash of the text, the chosen scopes, a timestamp and the app version.
- This screen is also the separate sharing consent that Washington's My Health My Data Act requires: it names the categories, the recipient, the purpose and how to withdraw.
- **Not now** returns the patient to the normal PillPath flow, including the paywall. Nothing is shared.

**After linking**
- **Today screen:** a card with the clinic's logo and "Your program with Glow Med Spa".
- **Contact Glow Med Spa button:** call, text, email or website, whichever the clinic enabled. It opens the phone's own apps, so nothing passes through PillPath.
- **Messages:** clinic broadcasts appear as a card on Today and under Settings → Clinic → Messages.
- **Weekly clinic check-in:** this is separate from the daily food-noise check-in, which is never shared. On the clinic's chosen weekday, a card appears for 3 days and takes under 30 seconds. It asks for:
  - today's weight;
  - any side effects (this opens the normal logger);
  - food noise, from 1 to 10;
  - "Would you like Glow Med Spa to contact you?" (Yes/No).
- **If the patient answers Yes:** the app shows "We've let Glow Med Spa know. They may not see it right away. If it's urgent, call them now or 911.", with a Call button.
- **Settings → Clinic:** shows the clinic name, what's shared, "Last shared: 2 h ago", the messages, and **Stop sharing**.

**Unlink anytime**
- **Patient-initiated.** Settings → Clinic → Stop sharing shows a confirmation: "Glow Med Spa will stop receiving new information now. What they already received stays in their records. Premium from Glow Med Spa ends in 7 days."
  - The server revokes the link at once.
  - The app deletes the clinic tokens and branding.
  - All of the patient's own data stays on the phone.
- **Clinic-initiated.** Staff open the patient's detail page and choose End program, with a reason: completed, transferred, no longer a patient, or requested by patient.
  - On the next sync, the app shows "Glow Med Spa ended your program on {date}. Your data stays on this phone."
- **Clinic cancels, or a pilot ends without converting.** Links close at the end of the paid or pilot period, with the same in-app notice.
- **After Premium lapses.** The patient sees the standard paywall. There are no targeted offers based on clinic status (§9.6).

**Edge cases**
- **More than one clinic:** one clinic at a time in the MVP.
- **New phone, or a reinstall that cleared the Keychain:** tokens are stored for this device only, so the patient re-joins with a new invite or the code. Staff attach the new device to the existing record. Billing counts patients, not devices.
- **Patient already pays for PillPath:** after linking, the app says "Glow Med Spa now includes Premium. To avoid paying twice, cancel your own subscription." It offers a button to Apple's manage-subscriptions sheet. We cannot cancel or refund on the patient's behalf.
- **Under 18:** if a date of birth entered by the patient or the clinic shows under 18, joining is blocked. PillPath is for adults (00-decisions §1).
- **Offline:** logs queue on the phone and upload later. Staff always see "last synced".
- **Android:** not supported yet (00-decisions §2). Android patients aren't billed (§8.2).

### 1.3 What the clinic sees

| Item | Exact definition | Shown in |
|---|---|---|
| Identity | Name, plus date of birth and chart number if provided | Patients list, patient header |
| Medication and dose | Medication key (00-decisions §6), plus the dose in mg exactly as the patient typed it. The dose field is optional (01-product-spec, screen 4). It is labeled "as entered by patient", and PillPath never edits or interprets it. | Patient header |
| Adherence to the schedule the patient entered | Each dose the patient's own schedule expects gets one status: *taken* (logged for the scheduled day), *taken on another day* (weekly or custom schedules; the date is shown), or *not logged*. These come from the dose card's "I took my pill" and "Log my shot" actions (01-product-spec §4.2); the app has no skip action. **Logged adherence** = doses logged as taken ÷ doses scheduled, over 14 and 28 days (8 weeks for weekly medications). "Not logged" is never labeled "missed". | 28-day calendar; % in the list |
| Weight trend | Dated weight entries (typed, or read from Apple Health); change since the first shared entry, in lb and %; average weekly change over the last 4 weeks | Chart; list column |
| Side-effect flags | Each logged side effect with type, severity (mild, moderate or severe) and date, plus the alerts in §1.4 | Heat-map timeline; Alerts |
| Refill due | The next refill date the patient entered | Refills view: due within 7 days, or overdue |
| Check-in completion | Check-ins completed ÷ check-ins due, over the last 4 and 12 weeks, plus the answers (food noise, contact request) | List %; patient detail |
| Last synced | When the app last uploaded | List; "Inactive 7+ days" filter |

**Side-effect types in the sync** use the canonical `SideEffectType` values (00-decisions §6.1): `nausea`, `vomiting`, `diarrhea`, `constipation`, `stomach_pain`, `reflux`, `burping`, `bloating`, `fatigue`, `headache`, `dizziness`, `low_appetite`, `food_aversion`, `hair_shedding`, `injection_site`, `other`.
- Severity is Mild, Moderate or Severe, the same scale as the quick log in 01-product-spec §4.6.
- The log's optional note is never synced.

### 1.4 Alert rules

These defaults are starting points. At onboarding, the clinic's medical director confirms each rule, switches off any they don't want, and adjusts thresholds.

Every rule is deterministic and explainable:
- Each alert shows its exact rule next to the logs that triggered it.
- Rules run after each sync, and again nightly in the location's time zone.
- There are no scores and no AI.

| Rule | Triggers when | Default priority |
|---|---|---|
| `vomiting_2_days` | Vomiting logged on 2 or more consecutive days | High |
| `severe_any` | Any side effect logged as severe | High |
| `stomach_pain` | `stomach_pain` logged as moderate or severe | High |
| `gi_fluid_loss` | Vomiting or diarrhea logged on 3 or more of the last 7 days | High |
| `contact_request` | Patient answered "Yes, contact me" in a check-in | High |
| `persistent_gi` | Nausea, constipation, reflux or bloating logged as moderate or worse on 5 or more of the last 7 days | Medium |
| `doses_not_logged` | Daily medication: nothing logged for 3 days. Weekly medication: nothing logged 2 days after the scheduled day. | Medium |
| `refill_overdue` | Refill date passed 3 or more days ago and was not updated | Medium |
| `adherence_low` | Logged adherence below 70% over 28 days (at least 4 scheduled doses) | Low |
| `inactive_7d` | No sync for 7 days | Low |
| `checkins_missed_2` | Two check-ins in a row not completed | Low |
| `weight_change` | Off by default. The clinic sets the threshold (e.g. ≥X% over Y days). | Set by the clinic |

**Priorities**
- High alerts go to the top of the list and trigger the high-priority email (§1.8).
- Medium alerts are listed.
- Low alerts are listed and counted in the digest.

**Acknowledging and closing**
- An alert stays open until someone on staff acknowledges it with an outcome: called patient, messaged, reviewed with no action needed, scheduled a visit, or other. A note of up to 280 characters is optional.
- Medium and Low alerts auto-resolve if their condition clears before anyone acknowledges them. High alerts always need a person to acknowledge them.
- The same rule can't reopen for the same patient within 72 hours of being resolved, unless the severity rises.
- These flags are for staff only. The patient app still gives no missed-dose advice.
- On the patient's phone, the red-flag card (01-product-spec §9) still appears under the rule in §4.6, for example after a severe nausea, vomiting, diarrhea, stomach-pain or dizziness log. Clinic alerts add to it; they never replace it.

### 1.5 What the clinic never sees

- Coach chat (questions and answers).
- Meal photos, plate scores and food logs, including protein, fiber and water totals.
- Progress photos, body measurements and Transformation Reels.
- Daily food-noise check-in values. Only the weekly clinic check-in answer is shared.
- Notes added to side-effect logs, and any other free text.
- Any Apple Health data other than weight entries.
- Streaks, detailed app usage, purchases, location and contacts.
- Anything dated before the link, unless the patient turned on "Also share my last 30 days".

**Unless the patient explicitly shares.**
- In the MVP, this happens only outside the system: the patient exports the doctor-ready PDF and sends it themselves.
- v1.1 adds **Send to my clinic**. It uploads one PDF report at a time, after its own confirmation sheet. Nothing is ever shared automatically.

### 1.6 Dashboard pages (`clinic.<domain>`)

| Page | Contents |
|---|---|
| **Patients** | Join requests waiting for approval (Approve/Decline) at the top. Columns: name, status, last sync, 14-day logged adherence, weight change, open alerts, next refill, last check-in. Filters: needs attention, pending, refill due within 7 days, inactive 7+ days, ended. Search by name. Default sort is "needs attention first" (open-alert priority, then age), never a "risk score". Add patient / invite / QR. |
| **Patient detail** | Header: name, date of birth, medication and dose as entered, linked since, consent scopes, last sync. Then a 28-day adherence calendar, weight chart, side-effect timeline, check-ins, refill date, and alert history showing who acknowledged what. Actions: resend invite, move to another location, end program. |
| **Alerts** | Queue ordered by priority and age. Acknowledge each with an outcome and an optional note. Filter by rule and location. Bulk acknowledge is allowed for Low alerts only. |
| **Refills** | Refills due within 7 days, and overdue refills. A "handled" checkbox that stays on the clinic side. |
| **Broadcast** | Compose a plain-text message (up to 500 characters, with one optional link to the clinic's own site). Preview it in a phone frame, then send it to all active patients at the chosen locations. Shows the delivered count; messages can be recalled. Limits: at most 1 per day per location, and sending is blocked if the text contains the name of any patient at that location. |
| **Export** | CSV of the patient summary, daily metrics or alerts, by location and date range. Owner or Admin only, after re-entering MFA. The file expires after 15 minutes, formula-injection characters are escaped, and each export is written to the audit log and emailed to Owners as a security notice. |
| **Settings and branding** | Display name (up to 30 characters), logo (square PNG or SVG, at least 512 px), accent color (contrast-checked), contact options, business hours and time zone, check-in weekday (or off), alert rules, clinic code (view, rotate or disable), printable QR flyer, email preferences, support-access grant. |
| **Billing** | Plan (pilot, monthly or annual), days left in the pilot, locations × $399, this month's peak linked patients against the included amount, projected overage, invoices, payment method, switch to annual, cancel (through the Stripe Customer Portal). |
| **Team** | Invite by email. Set role and location access. See MFA status and last sign-in. Disable or remove members, and transfer ownership. An **Activity** tab shows the last 90 days of staff and support access events. |

### 1.7 Roles

| Permission | Owner | Admin | Clinician | Front desk | Billing |
|---|---|---|---|---|---|
| Patients list | Yes | Yes | Yes | Yes, without adherence or weight columns | — |
| Patient detail (adherence, weight, side effects, check-in answers) | Yes | Yes | Yes | — | — |
| Add patients, send invites, approve join requests | Yes | Yes | Yes | Yes | — |
| Alerts | All | All | All | Contact requests, refills, inactive | — |
| Edit alert rules | Yes | Yes | Yes | — | — |
| Broadcast | Yes | Yes | Yes | — | — |
| CSV export | Yes | Yes | — | — | — |
| Settings and branding | Yes | Yes | — | — | — |
| Team and roles | Yes | Yes, except Owners | — | — | — |
| Billing | Yes | — | — | — | Yes |
| Activity log | Yes | Yes | — | — | — |
| Accept the BAA, grant support access, close the account | Yes | Grant support access only | — | — | — |

- Staff can be limited to specific locations.
- The server enforces every permission, and anything not listed is denied.

### 1.8 Staff notification rules

Notifications go by email only, through Resend. There is no SMS or push.

**No PHI in email.**
- Email bodies carry clinic-level counts and a link to the dashboard (`/alerts` or `/`). They never link to a patient page.
- Emails never contain names, initials, dates of birth, symptoms, medications, dates of service or patient IDs.

| Email | When | Body (exact) |
|---|---|---|
| Daily digest | Business days at 8:00 AM location time. Weekends are optional. Skipped when every count is zero. | "Good morning. At Main St right now: 2 high-priority items, 6 other open items, 4 refills due in the next 7 days, 1 join request. [Open PillPath Clinic] Manage these emails in Settings." |
| High-priority notice | A new High alert. Sent during business hours; outside them, held until opening unless the clinic turns on after-hours notices. At most 1 per hour per location. | "There's a new high-priority item at Main St. Sign in to review it. [Open alerts]" |
| Security notices (Owners and Admins) | New team member, role change, export created, MFA reset, sign-in from a new device, support access granted | The event and the time, nothing else |

- Emails go only to staff whose role can see the underlying items.
- Anyone can opt out, but each location keeps at least one digest recipient.

### 1.9 Patient-side branding

**What the clinic sets:** logo, display name (up to 30 characters) and contact options. An optional accent color is used only on the clinic card; the app keeps PillPath's design system.

**Where branding appears:** the Today card, Settings → Clinic, the check-in card and Messages.

**Where branding never appears:** lock-screen and home-screen widgets, Live Activities, notifications, share sheets and Transformation Reel exports. Nobody glancing at a phone should learn which clinic treats its owner.
- Local notifications use generic text: "Time for your weekly check-in" and "New message in PillPath".
- There are no push notifications through APNs (00-decisions §3).

**What the clinic can't change:** app content, tips, AI behavior and health information, which all stay sourced and reviewed (00-decisions §11.9). Clinics control only their branding, contact options, check-in weekday and broadcasts.

**Broadcast label:** every broadcast is shown with "Sent to all Glow Med Spa patients in PillPath. For questions or anything urgent, contact the clinic."

### 1.10 Not in the MVP

- Android. 00-decisions §2 decides on it in February 2027.
- Two-way messaging.
- Per-item sharing toggles.
- **Send to my clinic** (v1.1).
- EHR and FHIR integrations.
- Staff SSO.
- An invite API and webhooks (v1.1, for partners).
- Refill dates set by the clinic.
- AI summaries.
- Content written by clinics.
- More than one clinic per patient.
- A web check-in page for Android patients. Evaluate it if clinics ask during pilots.

---

## 2. Architecture

### 2.1 Why this needs a HIPAA-ready stack

**Most buyers are HIPAA covered entities.** These are health care providers that bill insurance electronically.

**That makes PillPath a business associate.** HHS guidance says an app developer that does both of the following is a business associate:
- contracts with a covered entity to provide an app to its patients;
- receives the patients' data for patient management on the provider's behalf.

The data PillPath holds for the clinic is therefore protected health information (PHI).

**What business associates owe:**
- They are directly liable under the HIPAA Security Rule and parts of the Privacy Rule.
- They must sign a BAA with every subcontractor that creates, receives, stores or transmits PHI for them.

**Some cash-only med spas may not be covered entities. Treat them the same anyway:**
- They will still ask for a BAA.
- State laws still apply. Examples: Texas Health & Safety Code ch. 181, which reaches almost anyone who handles PHI, and Washington's My Health My Data Act (MHMDA).
- One standard is simpler than two.

**Unlinked users are unaffected.** Their data stays on the phone. It remains consumer health data under the FTC Health Breach Notification Rule and state law (00-decisions §3).

### 2.2 Two lanes

```
                           iPhone: one PillPath app
              ┌───────────────────────┴───────────────────────┐
   CONSUMER LANE (unchanged, no BAA)             CLINIC LANE (linked patients only, under BAA)
   Cloudflare Worker: AI proxy, entitlements     Google Cloud, us-central1
   RevenueCat · PostHog · Cloudflare Pages         Cloud Run: clinic-api + dashboard
                                                   Cloud SQL (PostgreSQL): all PHI
   Never receives: clinic IDs, link status,        Identity Platform: staff sign-in + MFA
   patient names, clinic events                    Cloud Storage: exports (1-day life), audit archive
                                                        ▲
                                                   Clinic staff browser (clinic.<domain>)

   Stripe: clinic billing, location and patient COUNTS only (no PHI)
   Resend: staff emails with counts only (no PHI)
```

**Rules**
1. **Where PHI lives.** Only in Cloud SQL, the clinic-api's memory, the exports bucket, the audit logs, and the patient's own phone.
2. **The clinic hostname bypasses Cloudflare's proxy.** `clinic.<domain>` serves both the dashboard and `/api`. It is **DNS-only ("grey cloud") at Cloudflare** and points to a Google load balancer, so Cloudflare never proxies, caches, routes or decrypts clinic traffic.

   Invite and clinic codes use the existing universal link `https://<domain>/open/clinic#<code>`. The code sits after `#`, so browsers never send it to a server; the website sees only a request for `/open/clinic`.
3. **The consumer lane knows nothing about clinics.** The app never sends the Worker, RevenueCat or PostHog any of these:
   - clinic IDs or link status;
   - clinic events;
   - whether Premium is sponsored.

   Clinic usage metrics come only from clinic-api aggregates.
4. **Nothing identifying goes to Stripe or Resend.** Invoice lines name locations and counts, never patients.
5. **PHI touches only products on Google's HIPAA covered-products list.** Following Google's own caveats, PHI never goes in resource names, labels, metric labels, alert-policy text or log fields.

### 2.3 BAA chain

| Party | Role | Agreement | Receives PHI |
|---|---|---|---|
| Clinic, or the covered entity behind a telehealth brand (often the platform's affiliated medical group) | Covered entity | Our BAA, between the clinic and PillPath LLC (placeholder for the company's legal name) | Owns it |
| PillPath LLC | Business associate | Signs with each clinic and with each subcontractor below | Yes |
| Google Cloud | Subcontractor. Services used: Cloud Run, Cloud SQL, Identity Platform, Cloud Storage, Secret Manager, Cloud KMS, Logging, Load Balancing, Cloud Armor. | Google Cloud BAA, accepted in the Cloud console | Yes |
| Google Workspace (clinic support mailbox) | Subcontractor. Staff will paste patient details into support emails whatever the policy says. | Workspace BAA, accepted in the Admin console; ≈$7–8.40 per user per month | Possibly |
| Telehealth platform acting as the business associate of a medical group | We are the platform's subcontractor | Subcontractor BAA between the platform and PillPath | Yes |
| Anthropic API | Not used on PHI in the MVP | Only needed if AI on PHI is added later; self-serve for eligible organizations | No |
| Stripe, Resend | Billing and staff email | None needed while they receive no PHI | No |
| Cloudflare (DNS and consumer lane), RevenueCat, PostHog, Apple | Consumer lane and app distribution | None; they must never receive PHI | No |

**Change to clinic support email.** Don't route it through Cloudflare Email Routing, which 00-decisions §1 currently specifies. Instead:
- point `clinics@<domain>` at the BAA-covered Workspace mailbox;
- add a Help form inside the dashboard, with a patient picker so staff don't type patient details.

### 2.4 Stack options and costs

| | A: Supabase | **B: Google Cloud (recommended)** |
|---|---|---|
| BAA | Paid HIPAA add-on, available on the Team plan or higher. The price isn't published; a Supabase maintainer quoted "from $350/month" in August 2025. | Self-serve: accept Google's BAA in the Cloud console, then use only covered products. |
| Required setup | Team plan at $599/month. Project marked High Compliance. MFA across the organization. Point-in-time recovery ($100/month for 7 days; needs at least Small compute). SSL enforcement, network restrictions and connection logging. | Covered products only. Identity Platform instead of Firebase Auth. No Firebase SDKs in the app. |
| Monthly cost at pilot scale | ≈$1,050–1,100 before usage | ≈$100–135 (breakdown below). ≈$160–190 once Cloud SQL high availability is on, from 10+ paying clinics. |
| Build effort | Less wiring: auth, row-level security and storage are built in | More wiring (infrastructure as code, auth checks, migrations), all written by Claude Code |
| Verdict | Viable if speed matters more than ≈$900/month | **Chosen.** About a tenth of the cost, pay-as-you-go, and keeps Postgres. |

**Google Cloud cost breakdown (us-central1, list prices, approximate):**
- Cloud Run (API and dashboard, 1 minimum instance): $10–30.
- Cloud SQL for PostgreSQL (1 vCPU and 3.75 GB, 20 GB SSD, daily backups plus 7-day point-in-time recovery): ≈$55–65.
- External HTTPS load balancer plus Cloud Armor: ≈$25–30.
- Identity Platform: $0 under 50,000 monthly active users. Use TOTP multi-factor authentication; SMS codes are billed per message.
- Secret Manager, KMS, Cloud Storage, Logging and Scheduler: ≈$5–10.

**Why Cloud SQL rather than Firestore.** Firestore would be cheaper at tiny scale, but this data is relational: patients, links, alerts, audit logs, billing counts and CSV exports.

**Before launch:** re-check Google's covered-products list.

### 2.5 AI and PHI

- **The MVP runs no AI on PHI.** Alerts are fixed rules. There are no summaries and no AI anywhere in the dashboard.
- **Linked patients keep using the consumer AI features** (meal photos, coach) through the Worker, which receives no user or clinic identifiers (00-decisions §3).
  - The BAA's "Services" definition covers only the clinic lane: linking, sync, dashboard, alerts, exports, notifications and billing counts. The lawyer must confirm this scope (§9.7).
  - If the lawyer disagrees, either route linked patients' AI calls through the clinic lane under an Anthropic API BAA, or pause those AI features for linked patients.
- **If AI on PHI is added later** (for example, weekly patient summaries for staff):
  - sign the Anthropic API BAA, which is self-serve for eligible organizations;
  - call it only from the clinic lane, with minimal inputs;
  - treat its outputs as PHI;
  - list it as a subprocessor, with 30 days' notice to clinics.

### 2.6 Data model (Cloud SQL, PostgreSQL)

Columns holding PHI are in **bold**. All IDs are random UUIDs.

| Table | Key columns | Notes |
|---|---|---|
| `clinics` | id, legal_name, display_name, segment, covered_entity_name, baa_version, baa_accepted_by/at, plan_status (`pilot`/`active`/`past_due`/`canceled`), pilot_ends_at, stripe_customer_id, partner_id | The customer business |
| `locations` | id, clinic_id, name, time_zone, business_hours, clinic_code, code_enabled, branding (logo_asset, display_name, accent, contact options), checkin_weekday, alert_settings (JSON) | The billing unit; one clinic code each |
| `staff_users` | id, idp_uid, email, full_name, status, mfa_enrolled_at, last_sign_in_at | Identity Platform users |
| `staff_roles` | staff_user_id, clinic_id, role, location_ids | One role per clinic, with optional location scope |
| `patients` | id, clinic_id, location_id, **full_name**, **date_of_birth**, **external_ref**, status (`pending`/`active`/`ended`), created_via, ended_at, ended_reason | The clinic's patient record |
| `patient_links` | id, patient_id, install_id (random; used only in the clinic lane), consent_version, consent_text_hash, scopes, history_30d, consented_at, app_version, status (`pending_approval`/`active`/`revoked`), approved_by/at, revoked_by/at/reason, sponsor_sub | One row per device binding |
| `link_tokens` | link_id, refresh_token_hash, created_at, last_used_at, replaced_by | Token rotation and reuse detection |
| `invites` | id, patient_id, code_hash, expires_at, used_at, created_by | Stores the hash of the 8-character code, never the code itself |
| `metric_days` | (patient_id, local_date) primary key, tz_offset, **medication_key, dose_mg, dose_events[], weight_value, weight_unit, side_effects[] (type, severity), checkin (completed_at, food_noise, contact_request), refill_due**, client_edited_at, received_at, payload_hash | The shared-metrics snapshot: one upserted row per patient per day |
| `alerts` | id, location_id, patient_id, rule_key, priority, status, opened_at, acknowledged_by/at, outcome, **note** | At most one open alert per rule per patient |
| `broadcasts` | id, location_id, author_id, body, link_url, created_at, recalled_at, delivered_count | Delivered to phones during sync |
| `exports` | id, staff_user_id, location_id, dataset, date_range, row_count, created_at, expires_at | The files sit in a bucket that deletes them after 1 day |
| `usage_daily` | location_id, date, active_links | Feeds peak-based billing |
| `support_grants` | clinic_id, granted_by, reason, starts_at, expires_at | Time-limited support access |
| `partners` | id, name, share_pct, payout_details | Revenue-share reports |
| `audit_log` | id, ts, actor_type (`staff`/`device`/`system`/`support`), actor_id, clinic_id, action, target_type, target_id, patient_id, ip, request_id, meta (no health values) | Append-only: the app's database role cannot UPDATE or DELETE rows. Kept 6 years. |

### 2.7 Sync design: only consented, minimal metrics

**When the app syncs**
- When the app comes to the foreground, if the last sync was more than 60 minutes ago.
- On `BGAppRefreshTask`, requested about every 6 hours (iOS decides the actual timing).
- Right after a check-in, a severe side-effect log or a contact request.
- When a link activates.

**What it sends**
- A rolling window of the last 14 local days, so edits and deletions reach the clinic.
- Plus a one-time 30-day backfill, but only if the patient turned it on.
- Days whose content hash hasn't changed are skipped.

**Validation**
- Payloads follow a strict, versioned JSON Schema: numbers, dates and enums only, with no free-text or binary fields.
- Unknown fields are rejected with a 422.
- The server also drops any field outside the link's consented scopes.

**How the server stores it**
- Idempotent upsert keyed by patient and local date.
- If two versions conflict, the one with the later `client_edited_at` wins.

**What the sync response returns**
- Link status and the branding version (the logo is fetched separately and cached).
- The check-in schedule and any new broadcasts.
- A fresh sponsored-Premium token (§2.8).
- `next_sync_after`.

**Authentication**
- At link time the app receives a 256-bit refresh token and stores it in the Keychain, this device only. The server keeps only a hash.
- Each use rotates the refresh token, and reusing an old one revokes the link.
- The refresh token buys 15-minute ES256 access tokens, signed with a Cloud KMS key.
- App Attest on link and refresh is an option for v1.1.

**Failures and revocation**
- Failed syncs retry with exponential backoff and never block the UI.
- A revoked link returns `410`. The app then wipes the clinic tokens and branding.

**Example `POST /api/v1/sync`**

```json
{
  "schema": 1,
  "days": [
    {
      "date": "2027-02-03", "tz": "-05:00", "edited_at": "2027-02-03T18:22:10Z",
      "medication": "wegovy_pill", "dose_mg": 4,
      "doses": [{ "scheduled": "2027-02-03", "status": "taken" }],
      "weight": { "value": 212.4, "unit": "lb" },
      "side_effects": [{ "type": "nausea", "severity": "moderate" }],
      "checkin": null,
      "refill_due": "2027-02-20"
    }
  ]
}
```

### 2.8 Sponsored Premium

**The token.** Each sync returns `{ sub: <random sponsor ID>, ent: "premium", exp: +7 days }`, signed with ES256. It carries no clinic ID, no patient ID and no health data.

**How the app uses it.**
- Premium unlocks when RevenueCat's `premium` entitlement is active, or when a valid sponsored token exists.
- The public key ships in the app; it is not a secret.

**How the Worker uses it.**
- The Worker accepts the token as the entitlement for AI calls, with the same per-user limits, keyed by `sub` (00-decisions §8).
- The Worker learns only that the request is sponsored.

**RevenueCat is never told.** There are no promotional entitlements, so clinic status stays out of the consumer lane.

**Pending code requests.** A pending request gets one token valid 72 hours, once per install, so the patient isn't stuck at the hard paywall (§1.2). Pending patients aren't billed.

**When it ends.**
- When a patient unlinks, a program ends or a clinic cancels, the server issues one final token valid for 7 days.
- After that no new tokens are issued, so Premium lapses 7 days later.

**Apple.**
- This is access acquired outside the app, while the same Premium stays on sale through in-app purchase (guideline 3.1.3(b)).
- Never show clinic prices or clinic sign-up inside the app.
- In the App Review notes (10-app-store-listing.md §8), include a demo clinic code and a short explanation of sponsorship.

### 2.9 Security controls

| Control | Implementation |
|---|---|
| MFA | **Staff** sign in through Identity Platform with email and password (at least 12 characters, checked against breached passwords) plus a **mandatory authenticator code (TOTP)**. The API rejects ID tokens that lack a second-factor claim. Sessions time out after 15 idle minutes and last at most 12 hours. Exports and team changes require signing in again. **Founder accounts** (Google Cloud, Workspace, Stripe, GitHub, the registrar, Apple, Resend) all use MFA, with hardware keys where supported. |
| Role-based access | The roles in §1.7 are enforced on the server for every route, with deny by default and location scoping. An automated test covers every route × role combination. |
| Least privilege | One service account per service. No service-account JSON keys: CI deploys through Workload Identity Federation. Cloud SQL is reachable only over a private IP. Access to production data only through a time-limited, logged break-glass IAM grant. |
| Support access | Off by default. A clinic Owner or Admin can grant 72 hours of access from Settings. Every view is logged and shows in the clinic's Activity tab. |
| Encryption | TLS 1.2+ with HSTS. Google's default encryption at rest (AES-256). Tokens and invites stored only as hashes. Signing key held in Cloud KMS. Exports downloaded through signed URLs that expire in 15 minutes. |
| Audit logs | The app keeps an append-only `audit_log` covering every PHI read, export, change, sign-in, role change and support session. It is copied nightly to a retention-locked bucket and kept 6 years. Cloud Audit Logs are on: Admin Activity, plus Data Access for Cloud SQL, IAM and KMS. |
| Log review | A 15-minute review each week. Automatic alerts for: more than 3 exports a day at one clinic, bursts of failed sign-ins, support grants, role escalations, and attempts to reach data outside a user's locations. |
| No PHI in logs, push, email or URLs | A structured logger with a field allowlist (IDs, route, status, latency); request bodies are never logged. URLs carry random IDs, and invite tokens sit in the URL fragment. Emails carry counts only, and push (APNs) isn't used. CI seeds "canary" patient names and fails the build if any appears in a log line or an email. |
| On the phone | Clinic tokens in the Keychain, this device only. Data stays in the existing SwiftData store under iOS Data Protection. No clinic data in widgets, Live Activities or notifications. |
| Abuse limits | Clinic-code lookups: 10 per hour per install and per IP. Limits on join requests. Cloud Armor rate rules. |
| Backups | Daily backups kept 30 days, plus 7-day point-in-time recovery. A restore drill every quarter. Targets: at most 5 minutes of lost data (RPO), back up within 4 hours (RTO). |
| Secure development | Branch protection. Dependency and container scanning in CI. Secrets only in Secret Manager. Staging holds synthetic data only; production data is never copied to staging or to laptops. |
| Laptop | FileVault on, auto-lock within 5 minutes, automatic OS updates, a password manager, and no PHI downloads. |

### 2.10 HIPAA Security Rule basics a solo founder must document

| Document | Minimum content | When |
|---|---|---|
| Security and privacy official | The founder, named in writing | Before the first pilot |
| **Risk analysis** | Use the free **HHS Security Risk Assessment (SRA) Tool** from ASTP/ONC and OCR. It comes as a Windows app, or as an Excel workbook for a Mac. Cover Cloud SQL, Cloud Run, Identity Platform, the buckets, the audit logs, app sync, the support mailbox, admin accounts and the laptop. For each, record the threats, likelihood, impact, controls and risk level. | Before the first real patient; yearly; after any major change |
| Risk management plan | For each medium or high risk: the fix, an owner and a due date | Reviewed monthly |
| Policies and procedures | Access control and MFA; audit logging and review; encryption and keys; contingency plan (backup, disaster recovery, emergency access); incident response and breach notification; devices, workstations and media; vendor and BAA management; secure development and change control; retention and disposal; minimum necessary and support access; sanctions | Before the first pilot; reviewed yearly |
| Workforce training | HIPAA basics (for example, CMS's free "HIPAA Basics for Providers") plus our own policies, for anyone with access. A signed confidentiality agreement. Log the date and content. | At start, then yearly |
| BAA register | Every clinic and subcontractor BAA, with version and date | Ongoing |
| Evaluation | Check that the controls in place still match the policies | Yearly |
| Retention | Keep everything above for **6 years** | Always |

Reference points:
- NIST SP 800-66 Rev. 2 (2024) maps the Security Rule to concrete controls.
- In January 2025 HHS proposed making MFA, encryption, asset inventories and annual audits explicit requirements. It was still only a proposal in September 2026. This design already meets those points.

**Breach notification (45 CFR 164.400–414)**
1. **Same day:** contain any suspected incident, preserve the logs and open an incident file.
2. **Assess** using the four factors: what PHI was involved, who received it, whether it was actually viewed or acquired, and how far the risk was mitigated. A breach is presumed unless that assessment shows a low probability of compromise.
3. **Tell the clinic.**
   - The law requires this without unreasonable delay, and within 60 days of discovery.
   - **Our BAA promises 5 business days**, with the affected patients and the facts.
4. **The clinic then notifies others.** It is responsible for:
   - telling patients within 60 days;
   - telling HHS: within 60 days for breaches affecting 500 or more people, or in an annual log (within 60 days after year end) for smaller ones;
   - telling the media if 500 or more residents of one state are affected.

   State laws may be stricter; some require notice within 30 days.
5. **Keep the incident file for 6 years**, including any decision not to notify.

The consumer lane keeps its own process under the FTC Health Breach Notification Rule.

### 2.11 Build plan (≈3–4 weeks of Claude Code work)

**Founder tasks before code (2–3 days, overlapping week 1)**
- Confirm the gate has passed (§10.1).
- Create the Google Cloud organization and the projects `pillpath-clinic-prod` and `pillpath-clinic-staging`.
- **Accept Google's BAA.** Set budget alerts.
- Set up the Workspace mailbox and accept its BAA.
- Engage the lawyer (§9).
- Start the SRA.
- Reserve the `clinic.` DNS record as DNS-only.

**How the work is run**
- Three Claude Code sessions in parallel: backend and dashboard; iOS; infrastructure and compliance documents.
- The code lives in `pillpath/clinic/`, with `api/`, `dashboard/` and `infra/` inside it.
- TypeScript on Node for the API, React for the dashboard.

| Week | Milestone | Acceptance criteria |
|---|---|---|
| 1 | **Foundations.** Terraform for Cloud Run; Cloud SQL (private IP, SSL only, backups and point-in-time recovery); load balancer with Cloud Armor; Identity Platform (email plus mandatory TOTP); KMS; Secret Manager; buckets (auto-deleting exports and a retention-locked audit archive); CI through Workload Identity Federation. Also: schema and migrations, role-based access and audit middleware, the allowlist logger, and synthetic seed data (40 patients at "Sample Med Spa"). | Staff sign-in fails without the TOTP code. The route × role tests pass with deny by default. Every PHI read writes an audit row. The canary-name scan finds nothing in the logs. CI deploys to staging without any stored keys. |
| 2 | **Patient lane.** *API:* resolve a code or invite, join, approve, refresh tokens with rotation, sync, unlink, branding, broadcasts, sponsored token. *iOS* (behind the remote-config flag `features.clinic_enabled`, 03-architecture §6): the "Have a code?" chooser (clinic code or Apple offer code), the `/open/clinic` universal-link route, the consent screen, the pending state with provisional Premium, the clinic card, the contact button, messages, the weekly clinic check-in, the sync engine, and Stop sharing. *Worker:* verify sponsored tokens. *Website:* the `/open/clinic` fallback page (no analytics). | On TestFlight: invite → consent → data appears in staging within 1 minute of opening the app. The code path waits for staff approval. After unlinking, the next sync gets `410` and nothing more uploads. A payload with any extra field is rejected. No clinic branding appears in widgets, Live Activities or notifications. Worker calls carry no clinic identifiers. |
| 3 | **Dashboard and alerts.** Every page in §1.6. The rule engine, run on each sync and nightly for each time zone. The digest and high-priority emails. The Activity tab and the Help form. | Rule fixtures pass: for example, vomiting on 2 consecutive local dates opens exactly one High alert, and dedupe and auto-resolve behave as specified. Front desk can't open clinical detail. Exports require Owner or Admin plus MFA, expire in 15 minutes and are audited. Email bodies pass the canary scan. |
| 4 | **Billing, hardening, launch kit.** *Billing:* Stripe products, Checkout, the Customer Portal, webhooks, daily usage counts and month-end overage. Pilot timers and emails. The cancel, read-only and deletion jobs. *Hardening:* an OWASP ZAP baseline scan, CSP, rate limits, a point-in-time-recovery restore drill and an incident runbook. *Compliance:* finish the SRA, the policy pack and the training log. Update the App Privacy labels and the privacy policy; submit the iOS update. *Launch kit:* QR flyer generator, invite texts, an auto-generated pilot report, a one-pager, a security overview and a 90-second demo video (synthetic data). | In Stripe test mode, the path pilot → monthly → overage → annual switch → cancel works end to end. A restore to a new instance takes under 1 hour. A dry run with "Test Clinic" and 3 TestFlight phones runs for 3 days with correct data. The SRA and policies are signed and dated. The lawyer-approved BAA, Clinic Terms and consent copy are live. |

**The first pilot can start when all of these are true:**
- every week-4 acceptance criterion passes;
- the clinic has accepted the BAA;
- the iOS build is live.

**General availability requires:**
- 3 pilots running for 14 days with no severity-1 incident;
- the restore drill documented;
- the covered-products check redone.

### 2.12 Changes other documents need (for the reviewer)

**00-decisions.md**
- §2: add the clinic lane. It is the only place health data is stored server-side, and only for linked patients.
- §3: add Google Cloud and the Workspace BAA mailbox.
- §1: move clinic support email off Cloudflare Email Routing (also 08-build-plan H2).
- §4: add the `clinic.<domain>` hostname (DNS-only). No new associated domain is needed.
- §9: add the gate and the timeline: pilots from January, first paid conversions in February (§10.2). **Done**, together with the other 00-decisions and CLAUDE.md changes listed here (00-decisions §13).
- §10: add the `clinic/` folder.
- §11: add the rule "No PHI outside the clinic lane".

**CLAUDE.md**
- Add the same "No PHI outside the clinic lane" rule.

**App and other specs**
- **01-product-spec and 05-monetization:**
  - "Have a code?" (Welcome, paywall and Settings) opens a chooser: Clinic code or Offer code.
  - Add a Settings → Clinic section.
  - Add the weekly clinic check-in card.
  - Add provisional Premium for pending requests.
- **03-architecture:**
  - §6: add `features.clinic_enabled`.
  - §7: add the route `/open/clinic#<code>`.
  - §11: the website's `/open/clinic` fallback page shows the code and loads no analytics.
  - The Worker accepts the sponsored-Premium token.
- **07-analytics.md:** no clinic events and no entitlement source.
- **08-build-plan:** the dates for C10 (Clinics page and lead form) and v1.3 depend on the §10.5 choice.
- **Finance model:** keep `NEW_CLINICS` in `pillpath/finance/model.py` in line with whichever §10.5 scenario happens, then rebuild the workbook (15 §11).

---

## 3. Pricing, packaging and billing

### 3.1 Price card

| Item | Price |
|---|---|
| Location subscription | **$399 per month per location**, including **150 linked patients** per location, pooled across all the clinic's locations |
| Extra linked patients | **$2 per patient per month** above the pool, billed monthly after the fact |
| Annual prepay | **$3,990 per location per year** (10 × $399, so 2 months free). Overage is still billed monthly. |
| Pilot | **30 days free**, no card, up to 3 locations and 150 patients per location |
| Patient Premium | Included for every linked patient while they stay linked |
| Setup or onboarding fee | None |
| Telehealth brands with 1,000+ linked patients | Quote on request |

Examples:
- 1 location with 90 patients: $399/month, about $4.43 per patient.
- 1 location with a peak of 210 patients: $399 + 60 × $2 = $519.
- 3 locations with 400 patients: $1,197/month with no overage, since the pool is 450. Annual: $11,970/year.

### 3.2 What counts as a linked patient

- A patient counts if their link is **active** on a given day.
- We count once a day, and the month's bill uses the **highest daily count**.
- Pending requests, declined requests and ended links don't count.
- One patient counts once, however many devices they use.
- The Billing page shows the running peak and the projected overage.

### 3.3 Stripe Billing setup

**Prices** (by lookup key):
- `clinic_location_monthly`: $399 per month, quantity = number of locations.
- `clinic_location_annual`: $3,990 per year, quantity = number of locations.
- `clinic_patient_overage`: $2 per unit per month, metered through a Stripe billing meter.

**Subscriptions:**
- **Monthly customers:** one subscription holding the location price and the overage price.
- **Annual customers:** an annual subscription for the locations, plus a separate monthly subscription holding only the overage price. A Stripe subscription's items normally share one billing interval.

**Overage:** at each month end, a job sends one meter event, max(0, peak − 150 × locations). It lands on the next invoice.

**Converting a pilot:**
- The Owner picks monthly or annual in Billing, which opens Stripe Checkout with `trial_end` set to the end of the pilot. The first charge falls on day 31, even for clinics that convert early.
- Annual plans can also pay by invoice (net 15), with ACH Direct Debit preferred.

**Fees:**
- Stripe Billing: 0.7% of volume.
- Cards: 2.9% + 30¢.
- ACH: 0.8%, capped at $5.
- On a $3,990 annual payment, ACH costs $5 versus about $116 by card.
- The model assumes about 3.5% in total.

**Other settings:**
- **Customer Portal:** update the payment method, see invoices, switch to annual (prorated) or cancel at the end of the period.
- **Stripe Tax:** turn it on. SaaS is taxable in some states, so confirm with an accountant where to register.
- **Webhooks and metadata:**
  - Webhooks update `clinics.plan_status`.
  - Each subscription carries `partner_id` in its metadata, for revenue-share reports.
  - Patient names never appear anywhere in Stripe.

### 3.4 Pilot terms

1. **Length and limits:** 30 days from the kickoff date. One pilot per clinic, up to 3 locations, and up to 150 linked patients per location.
2. **Before any patient joins:**
   - the clinic accepts the BAA and the Clinic Terms by click-through, which records the signer's name and title, the time and the IP address;
   - we hold a 30-minute kickoff call.
3. **No card is needed.** To keep the service from day 31, the Owner picks a plan before day 30.
4. **Success criteria** are agreed in writing at kickoff (§8.4).
5. **If the clinic doesn't convert:**
   - from day 31, the dashboard becomes **read-only, with export**, for 30 days;
   - patient links close and patients see the in-app notice, with Premium ending 7 days later;
   - PHI is deleted as in §3.5.
6. **Extensions:** up to 14 more days, only if 2 of the 5 success criteria are met. The founder decides.

### 3.5 Payment, dunning and cancellation

**Monthly plans**
- Locations are charged at the start of each month; overage is charged after the month ends.
- Clinics can cancel anytime in Billing. Cancellation takes effect at the end of the paid month, with no partial refunds.

**Annual plans**
- Paid up front and non-refundable. The renewal can be canceled anytime.
- A reminder email goes out 30 days before renewal.
- The price is locked for the term.

**Failed payments**
- Stripe Smart Retries plus reminder emails run for 14 days, with a banner in the dashboard.
- After 14 days the dashboard becomes read-only. After 30 days the subscription is canceled.
- During those first 14 days, patients keep syncing and keep Premium.

**After cancellation or a pilot that doesn't convert**
1. The clinic has 30 days of read-only access and export.
2. PHI is deleted from production within the next 30 days.
3. Backups age out within 30 days after that.
4. Audit logs are **pseudonymized**: patient IDs are replaced with a keyed hash, and the logs are kept 6 years.
5. Patients see the in-app notice, and their own data stays on their phones.

**Price changes:** 60 days' notice.

---

## 4. Market and ICP

### 4.1 Segments and how to size them

| Segment | Size signal (source) | Fit (model) | Accounts (model) |
|---|---|---|---|
| **Med spas** with GLP-1 programs, usually NP-led with a medical director | 10,488 US med spas (AmSpa, 2023) | About 60% sell GLP-1s (Guidepoint Qsight, early 2025) | ≈6,300 |
| **Medical weight-loss clinics** | 13,413 "weight loss services" businesses, including non-medical ones (IBISWorld, 2025) | Assume 25% prescribe GLP-1s; verify with the website keyword check (§5.1) | ≈3,300 |
| **Primary-care and obesity-medicine practices** with cash-pay programs (direct primary care, concierge, family medicine) | 11,500+ ABOM-certified obesity-medicine physicians in the US and Canada (ABOM, October 2025) | Assume 1 practice per 3 physicians, and half of those run a cash-pay program | ≈1,900 |
| **Small telehealth brands** on white-label platforms | OpenLoop: 400+ virtual-care brands. MD Integrations: 200+ companies. (Vendor claims.) | Assume half are GLP-1 brands, after removing duplicates | ≈300 |
| **Total** | | | ≈11,800 accounts, ≈**$56M/year** at $399 × 12 (model) |

The September 2027 target of about 79 clinics is roughly 0.7% of this estimate.

**Replace the model rows with real counts in the first week of selling:**
1. Run Outscraper counts by state for each query in §5.1.
2. Remove duplicates by domain and phone.
3. Run the website keyword check.
4. Count the accounts marked "GLP-1 confirmed".

### 4.2 Ideal customer profile

**Best fit**
- A US business with an active GLP-1 program and **30 or more active GLP-1 patients**. The sweet spot is 50–300 per location.
- Charges **$199–499 per month**.
- Checks in by phone, text or a monthly visit.
- Owner-led, with 1–5 locations.
- Has no good between-visit app for patients today.

**Disqualify**
- Fewer than 15 GLP-1 patients.
- Outside the US.
- Wants its own App Store app.
- Wants dosing features, RPM billing, per-patient referral deals or to buy leads.
- Hospital systems: their security reviews take too long for now.
- Pharmacies (§7.5).

### 4.3 Buyer roles

| Role | Cares about | Asks | Answer with |
|---|---|---|---|
| **Owner** (often an NP, a physician or an entrepreneur) | Revenue, retention, staff time, brand | "Will this keep patients longer?" | The value math (§4.5) and a pilot with written success criteria |
| **Medical director or supervising physician** | Safety, liability, scope | "What happens when a patient logs something serious?" | They set the rules. The app tells patients to call the clinic or 911. PillPath isn't monitored 24/7 and never gives dosing advice. |
| **Practice manager** | Workload, simplicity | "Is this more work for my team?" | About 10 minutes a day on Alerts; invites go out by text; check-ins arrive without phone calls |
| **Telehealth founder or head of operations** | Scale, integration, compliance | "BAA? API?" | We sign a BAA; invite links now, an invite API in v1.1; volume pricing on request |

### 4.4 Pains

**Patient drop-off**
- Among commercially insured adults without diabetes, only **1 in 12** was still on a GLP-1 for weight loss three years after starting (Prime Therapeutics, 2025).
- One-year persistence has improved: 33% for people who started in 2021, about 61% for those who started in the first half of 2024 (JMCP, 2026). The fight is for months 2–12.
- Cash-pay patients also leave over cost, side effects and plateaus. Each lost patient is $199–499 a month.

**Check-in burden**
- Staff chase weights and side effects by phone or text.
- Calls go unanswered, and the data ends up in free-text notes.

**Side-effect calls**
- Stomach and bowel side effects cluster at the start and after dose increases.
- Clinics hear about them late, through upset phone calls, or never, when the patient quietly quits.

**Refill gaps.** Refills shipped monthly that arrive late become treatment gaps, and gaps become drop-offs.

**Cross-selling at med spas**
- About 40% of GLP-1 patients at aesthetics practices in 2024 were new to the practice (Guidepoint Qsight).
- Keeping them keeps their future aesthetics revenue.

### 4.5 Value math (model)

The table shows extra program revenue per month of PillPath, and in brackets that amount as a multiple of the $399 fee.

| Patients per month who stay 2 extra months | $199/month program | $299/month | $499/month |
|---|---|---|---|
| 1 | $398 (1.0×) | $598 (1.5×) | $998 (2.5×) |
| 2 | $796 (2.0×) | $1,196 (3.0×) | $1,996 (5.0×) |
| 3 | $1,194 (3.0×) | $1,794 (4.5×) | $2,994 (7.5×) |

**Break-even:** keep one patient two extra months each month.

**This is revenue, not margin.** Medication and staff costs take a large share of a cash-pay program's revenue, so use the clinic's own margin. At a 50% margin, halve the multiples.

**Staff time is a secondary benefit.** At 100 patients and 8-minute calls:
- A clinic that calls every patient weekly spends about 58 staff hours a month on check-ins, and structured check-ins can remove a large share of that.
- A clinic that calls monthly spends about 13 hours, which roughly offsets the time spent reviewing the dashboard each day.
- So the ROI case rests on retention.

**One-line pitch:** "Keep one patient two extra months each month and PillPath pays for itself."

---

## 5. Lead generation

### 5.1 Sources

1. **Google Maps, through Outscraper.**
   - Search by state or city: "med spa", "medical spa", "medical weight loss", "weight loss clinic", "semaglutide", "tirzepatide", "GLP-1 weight loss", "direct primary care", "concierge medicine", "obesity medicine".
   - Fields: name, category, address, phone, website, rating, review count, place ID.
   - Add emails with Outscraper's emails and contacts add-on, then verify them with Reoon.
   - Cost: the first 500 records each month are free, then $3 per 1,000. Enrichment is billed separately. Expect ≈$15–30 a month at this plan's volume.
   - Remove duplicates by domain and phone. A group with several locations becomes one account with N locations.
2. **Website keyword check** (a small script Claude Code writes).
   - Fetch each homepage and its weight-loss pages, at 1 request per second per host, respecting robots.txt.
   - Record:
     - the URL that shows the GLP-1 program;
     - the program price, if public;
     - which medications are named (compounded, branded, pills);
     - whether care is by telehealth or in person;
     - the booking or EMR software;
     - platform footprints ("powered by …", or terms pages naming a platform or its affiliated medical group).
3. **NPPES NPI Registry API** (free).
   - Search by state for taxonomy codes 207QB0002X (Obesity Medicine, Family Medicine) and 207RB0002X (Obesity Medicine, Internal Medicine).
   - This gives practice names, addresses and phone numbers to match against the Google Maps records.
4. **State registries, where useful.**
   - State medical and nursing board license lookups: identify and verify the medical director or NP owner, and skip clinics with disciplinary actions.
   - Secretary of State business searches: find owner names and groups with several locations.
   - Any state list of registered med spas or weight-loss facilities, where one exists.
5. **Telehealth platform ecosystems.**
   - Partner and customer pages, case studies, and webinar speaker lists.
   - Brand websites whose terms name the platform or its medical group.
   - Approach the platforms as partners first (§7), and their brands second.
6. **LinkedIn Sales Navigator (later, from about April).**
   - Cost: the Core plan is ≈$119.99 a month, or ≈$89.99 a month billed annually.
   - Titles: owner, founder, medical director, practice manager, director of operations.
   - Industries: medical practices; wellness and fitness services.
   - Keywords: semaglutide OR tirzepatide OR "GLP-1" OR "medical weight loss".
   - Company size and location: 2–50 employees, US.
   - Send messages by hand only; LinkedIn prohibits automation.
7. **Inbound.**
   - The website's Clinic page, with a pilot form that feeds D1 `clinic_leads` (00-decisions §2). The form says "Please don't include any patient information."
   - A **Recommend PillPath to your clinic** share sheet in the app. The patient sends a prewritten message from their own phone. PillPath collects nothing and offers no reward.
   - Clinic-to-clinic referrals: one free month when a referred clinic converts. This is a business credit and is never tied to patients.

### 5.2 Qualification fields (CRM: free HubSpot, or a spreadsheet to start)

| Field | Example | Why |
|---|---|---|
| Account name and segment | "Glow Med Spa", med spa | Routing and choosing the copy variant |
| Locations (count, cities, states) | 2: Austin TX, Round Rock TX | Price quote; state rules |
| Website, phone, Google place IDs | glowmedspa.com | Removing duplicates; setter calls |
| URL showing the GLP-1 program | /semaglutide-weight-loss | Proof of fit; fills the `{{glp1_evidence}}` token |
| Program price, if public | $299/month | Value math |
| Medications named | Compounded semaglutide, tirzepatide, pills | Talk track |
| Care model | In person, telehealth or hybrid | Invite plan |
| Platform or EMR detected | Qualiphy, OpenLoop, … | Route to the partner program |
| Google rating and review count | 4.8, 312 | Rough size |
| Estimated GLP-1 patients (asked on the call) | 120 | Qualification |
| Decision-maker's name, title and verified email | Dana Lee, NP, owner | Who the sequence targets |
| Medical director's name and license state | Dr. R. Patel, TX | Demo invite; verification |
| Practice manager's name and email | | Second contact |
| LinkedIn URLs | | Manual touches |
| Source and date captured | Outscraper, 2027-01-06 | Freshness |
| Tier (A/B/C), status, owner | A, "sequenced", founder | Workflow |
| Do-not-contact flag and date | | CAN-SPAM and calls |

**Tiers**
- **A:** GLP-1 program confirmed, a verified decision-maker email, and at least one of: 100+ reviews, 2+ locations, or a public price of $199 or more. Put these in the sequence and have the setter call.
- **B:** GLP-1 program confirmed, but only a generic inbox. The setter calls to get the owner's or manager's name.
- **C:** Not confirmed. Check again in 90 days.
- **Never contact:** anyone marked do-not-contact, existing customers, competitors, businesses outside the US, and hospital systems.

---

## 6. Cold email

### 6.1 Infrastructure

| Item | Choice | Cost |
|---|---|---|
| Sending domains | Start with 3 look-alike domains (e.g. `getpillpathclinic.com`, `pillpathforclinics.com`, `trypillpathclinic.com`), each redirecting to the website. **Never send from the product domain.** | ≈$10–12 per year each |
| Inboxes | 10 Google inboxes on the **Zapmail** Starter plan, 3–4 per domain, with real sender names. 30 inboxes are on the Growth plan. | **$39/month** (Growth: $99/month) |
| Sequencer | **Smartlead** Basic: 2,000 active leads and 6,000 emails a month, warm-up included. Move to Pro (30,000 leads, 150,000 emails) once you send more than 6,000 a month. | **$39/month**, then $94/month |
| Lead data | Outscraper | ≈$15–30/month |
| Email verification | Reoon: $11.90 per 10,000 credits, or daily plans from $9/month | ≈$12/month |
| CRM and booking | Free HubSpot CRM. Free Cal.com with a 15-minute "PillPath demo" event. | $0 |
| **Total** | | ≈**$105/month** with 10 inboxes, ≈$250/month with 30 |

### 6.2 Setup and deliverability

**DNS for each sending domain**
- SPF listing only the mail provider.
- DKIM with a 2048-bit key.
- DMARC at `p=none` with `rua` reports at first; move to `p=quarantine` after 30 clean days.
- A custom tracking domain, but only if you track.

**Warm-up and volume**
- Warm up **2–4 weeks** before emailing any prospect, and keep warm-up running at about 20–30% of volume afterwards.
- Start at 15 sends per inbox per day, add 5 a week, and cap at **30 per inbox per day**.
- With 10 inboxes, that is ≈3,000–6,000 emails a month.

**Format and timing**
- Plain text: no images and no attachments.
- No links in steps 1 and 2.
- Open tracking off.
- Send Tuesday to Thursday, 8–11 AM in the recipient's time zone, and skip US federal holidays.

**Stop rules**
- **Bounces:** above 3% on a list, pause and re-verify.
- **Spam complaints:** review every one.
- **Gmail spam rate:** keep it under 0.1% (Google's limit is 0.3%).
- **Inbox placement:** check it weekly with seed tests.
- **Domain reputation:** replace any domain whose reputation drops.

### 6.3 Compliance (CAN-SPAM and more)

**Honest sending**
- The From, Reply-To and routing information must be truthful, and the sender is a real person at PillPath.
- Subject lines must match the content. Use "Re:" only on genuine replies in the same thread.

**Every email includes**
- A line saying it's a sales email.
- A **valid physical postal address**. A USPS PO box or a registered private mailbox is fine.
- A clear **opt-out**. "Reply 'no'" counts as a valid opt-out method.

**Handling opt-outs**
- Honor them the same day in practice; the legal maximum is 10 business days.
- The opt-out must keep working for at least 30 days after sending.
- Never charge for opting out or ask for more than the email address.
- Keep one shared suppression list across Smartlead, the CRM and the setter.

**Other rules**
- You are liable for anyone who emails on your behalf. Penalties reach **$53,088 per violating email** (the FTC's 2025 figure).
- Email US business addresses only. Skip Canada (its anti-spam law requires consent), the EU and the UK.
- Never include PHI, patient names or patient stories, and never claim "HIPAA certified" (§9.4).

### 6.4 The 4-step sequence (exact copy)

**Personalization tokens**
- `{{first_name|there}}`
- `{{company}}`, with legal suffixes such as "LLC" stripped
- `{{glp1_evidence|your weight-loss program}}`, e.g. "your semaglutide page"
- `{{segment_line}}`
- `{{sender_first_name}}`
- `{{physical_address}}`

The text after `|` is the fallback when the field is empty.

**`{{segment_line}}` by segment**
- Med spa: "At a med spa, a GLP-1 patient who stays is also a patient who comes back for everything else."
- Clinic or practice: "Most of a GLP-1 program happens between visits, and that's where patients drift."
- Telehealth: "Your patients never walk into your office, so the app on their phone is the clinic they see."

**Footer on every step**
> {{sender_first_name}} · PillPath · {{physical_address}}
> Sales email to {{company}}. Reply "no" and I won't email again.

**Step 1 (day 1)**

Subject A: `GLP-1 patients at {{company}}` · Subject B: `between visits at {{company}}`

> Hi {{first_name|there}},
>
> I saw {{glp1_evidence|your weight-loss program}} and had a quick question: how does your team keep up with GLP-1 patients between visits?
>
> We built PillPath, an iPhone app your patients use under {{company}}'s name and logo. They log doses, weight and side effects in seconds. Your team gets a dashboard that flags who has stopped logging doses, who logged vomiting two days in a row, and whose refill is due.
>
> We sign a BAA, and the first 30 days are free.
>
> Worth a 15-minute look?

**Step 2 (day 4, same thread)**

> Hi {{first_name|there}},
>
> {{segment_line}}
>
> Simple math: if one patient on a $299/month program stays two extra months, that's about $600, more than a month of PillPath ($399 per location, 150 patients included, and each patient gets our Premium app at no extra cost).
>
> Patients join with your clinic code or a texted link, see exactly what they're sharing, and can stop anytime. Weekly check-ins arrive in your dashboard instead of by phone.
>
> Want me to set up a free 30-day pilot for {{company}}?

**Step 3 (day 9, same thread)**

> Hi {{first_name|there}},
>
> One more thing: what your patients see. A morning pill timer (including the 30-minute wait for the Wegovy® pill), shot-day reminders, protein from a photo of their plate, and sourced side-effect tips, with your logo on top and a button to call or text you.
>
> Chats and photos stay on their phone. Your team sees only what each patient agrees to share.
>
> Want the 90-second video of the patient app and the clinic dashboard? It uses sample data only.

**Step 4 (day 15, new thread)**

Subject: `{{company}} + PillPath?`

> Hi {{first_name|there}},
>
> I'll stop here so I'm not cluttering your inbox.
>
> If GLP-1 check-ins ever start eating your team's week, reply "pilot" and I'll set up 30 free days for {{company}}: your logo, your patients, no card, and a BAA signed before any patient joins.
>
> If someone else runs the program, who should I talk to?

**Rules for the sequence**
- Any reply stops the sequence.
- A/B test one thing at a time, starting with the step 1 subject, with at least 500 sends per variant.

### 6.5 Reply-handling templates

| Reply | Response |
|---|---|
| Interested | "Great, here's my calendar for a 15-minute look: {{booking_link}}. Or send two times that work and I'll send the invite. Should your medical director or practice manager join?" |
| "How much?" | "$399/month per location, including 150 linked patients ($2/patient/month after that), and every linked patient gets PillPath Premium included. The first 30 days are free, no card. Annual prepay gets 2 months free. Want to see it first? {{booking_link}}" |
| "Send info" | "Here's a one-page overview: {{one_pager_link}}. In short: a branded patient app plus a dashboard (adherence, weight trend, side-effect flags, refills), a BAA, and a 30-day free pilot. A 15-minute demo is faster than the PDF: {{booking_link}}?" |
| "Not now" | "Totally fair. Should I check back in {{month}}?" Then set a task, and don't put them back in a sequence for 90 days. |
| "We already use X" | "Makes sense. What do patients use between visits alongside X? PillPath sits next to your EHR: patients get a daily companion with your branding, and your team gets the flags. Happy to show it in 15 minutes." |
| "Is it HIPAA compliant?" | "We sign a BAA with every clinic before any patient joins. Clinic data runs on a separate HIPAA-eligible Google Cloud setup with MFA, role-based access and audit logs, and patients choose exactly what's shared. I can send our security overview." |
| "Android?" | "iPhone only today, and Android patients aren't counted or billed. Most clinics start with their iPhone patients. I'll let you know when Android has a date." |
| Wrong person | "Thanks. Who runs the GLP-1 program at {{company}}? I'll reach out to them directly." |
| Not interested | No reply needed. Mark them do-not-contact. |
| "Remove me", or an angry reply | "Sorry about that. You're removed and won't hear from us again." Suppress the address everywhere the same day. |
| Out of office | Pause, and resume 2 business days after their return date. |
| Reply contains patient details | "Thanks, but please don't send patient details by email. Let's cover it on a call." Then delete the message from every inbox and note it in the incident log. |

### 6.6 Benchmarks and funnel math

**Benchmark.** Owner-led healthcare businesses reply to about **0.56–0.60%** of cold emails on a strict count (Belkins; PLAN §5.7). **Plan at 0.5%.**

**Conservative funnel per 1,000 sends (model):**
1. 5 replies.
2. 1.75 positive replies (35%).
3. **1.05 held demos** (60%).
4. 0.53 pilots (50%).
5. **0.32 paying clinics** (60%).

**What this means**
- 6,000 sends a month from 10 inboxes gives about 6 held demos and about 2 paying clinics a month.
- Reaching the plan's 14 new clinics a month by August takes 30 inboxes (≈13,000 sends, ≈14 demos) **plus** the setter, partners and inbound (§10.4). Cold email alone can't carry it.

**The market runs out.**
- At four emails per prospect, 13,000 sends reach about 3,300 new contacts a month.
- With ≈11,800 accounts (§4.1), most reachable accounts will have had one sequence by late 2027. So:
  - retry "not now" replies after 90 days;
  - never sequence a "no" again;
  - rely on newly opened clinics (≈1,000 new med spas a year) for fresh leads.

**Weekly review**
- Report sends, bounce %, reply %, positive %, and demos booked and held, by domain and by step.
- Kill any step or subject whose reply rate is under half the average after 1,000 sends.

---

## 7. Partner program (white-label telehealth platforms)

### 7.1 Who

| Platform | What it does |
|---|---|
| **Qualiphy** | White-label telehealth, good-faith exams and GLP-1 programs for med spas and clinics |
| **LegUpRx** | White-label weight-loss programs |
| **RxP Now** | Turnkey telehealth and weight-loss programs |
| **MD Integrations** | A physician network plus an API; serves 200+ healthcare companies |
| **OpenLoop** | Clinicians, pharmacy and technology for 400+ virtual-care brands |

- **Later:** marketplaces run by med spa booking and EMR software.
- **Never:** pharmacies, compounders, labs, or anyone paid per prescription or per dispense.

### 7.2 Terms

**Revenue share**
- **20% of the location subscription fees collected** from each referred clinic, for 24 months from its first payment.
- The share excludes per-patient overage, taxes and refunds, so it never scales with patient counts (§9.3).
- Paid monthly by ACH, 30 days after collection. The minimum payout is $100; smaller amounts roll over.

**Attribution**
- Through a partner link (`<domain>/clinics?p=<partner>`), or a deal registered by email. A registration is valid 90 days.
- The first registration wins.
- Accounts that were already active in our CRM in the last 90 days don't count.

**Pricing to clinics**
- Clinics pay list price.
- Reseller option: the platform bills its brands and pays us 80% of list, under a subcontractor BAA.

**Term**
- 12 months, renewing automatically. Either side can end it with 30 days' notice.
- Shares already earned keep being paid unless the agreement ends because of a breach.
- No exclusivity in 2027.

### 7.3 Co-marketing

- A co-branded one-pager.
- One 20-minute joint webinar per quarter for the platform's clients: "Keeping GLP-1 patients past month 3".
- A listing on the platform's partner or resources page, and a feature in its newsletter.
- A "PillPath-ready" kit for the platform's brands: invite texts, the QR flyer and a patient FAQ.
- A sandbox dashboard with sample data for the platform's sales team.

**Rules for partner marketing**
- Partners use only our approved claims (§9.4).
- Partners disclose that they're paid whenever they recommend us (FTC Endorsement Guides).

### 7.4 Integration notes

**MVP (no engineering)**
- The brand adds the invite link or QR code to its existing welcome email or text for patients. It can use:
  - one code for the whole brand, with staff approving each join; or
  - a separate invite link per patient.
- The brand's own patient ID goes in `external_ref`.
- Each brand is one clinic. A virtual brand uses a single "location".

**v1.1 (for partners with 3+ live brands)**
- `POST /api/v1/invites` with a per-clinic API key returns a join URL, so the platform can call it when it approves a patient.
- Webhooks `alert.created` and `link.ended`, signed with HMAC.
- Webhook payloads carry only patient IDs and rule keys, and are sent only where a BAA covers the receiver.

**v1.2**
- Staff single sign-on over SAML or OIDC (Identity Platform supports both).
- A nightly CSV drop.

**Who signs the BAA.** In white-label models, the prescribers usually belong to the platform's affiliated medical group. That group is often the covered entity, not the brand. Before any brand goes live, get the platform's compliance team to say in writing which of these applies:
- **The medical group signs** our BAA directly, as the covered entity.
- **The platform signs** as the group's business associate, plus a subcontractor BAA with us.

### 7.5 Partner rules

- Pay a flat percentage of SaaS fees only. Never pay or accept anything per patient, prescription, consult or lead.
- Make no payments to individual prescribers.
- No partner pays patients or clinics to join.
- Share no PHI with a partner unless a BAA is in place.
- Have the lawyer review every partner agreement.

---

## 8. Sales process

### 8.1 Demo script (15 minutes, sample data only)

**0:00–2:00: Open and qualify**
- Say: "I'll ask two questions, show the patient side and the clinic side, and leave time for yours."
- **Q1:** "How many patients are in your GLP-1 program, and roughly how many use iPhones?"
- **Q2:** "How do you check in between visits today, and where does it break?"
- Optional: "What do you charge, and when do most people drop off?"

**2:00–5:00: Patient app** (phone screen mirrored, logged in to "Sample Med Spa")
1. Join with the clinic code.
2. On the consent screen, say: "Patients see exactly what's shared and can stop anytime. Chats and photos never leave the phone."
3. Show the Today card with the clinic's logo and the pill timer.
4. Log a moderate nausea entry.
5. Do a check-in and choose "contact me".

**5:00–10:00: Dashboard**
1. Show the patient list sorted by who needs attention.
2. Open the vomiting-two-days alert, go to the patient's detail page, and acknowledge it as "Called patient".
3. Show refills due, check-in completion, a broadcast ("Closed Monday") and the export.
4. Say: "Your medical director turns the rules on and sets the thresholds. PillPath never gives dosing advice."

**10:00–12:00: Security and price**
- Say: "We sign a BAA before any patient joins. Clinic data runs on a separate HIPAA-eligible Google Cloud setup with MFA, roles and audit logs, and the emails your team gets never contain patient details."
- Say: "It's $399 a month per location with 150 patients included, and your patients get Premium. The first 30 days are free."
- Tie it to their numbers: "At $X a month, keeping N patients two extra months covers it."

**12:00–15:00: Close**
- Say: "Want to run a 30-day pilot? We agree on success measures now, like 30 patients linked and half of them doing weekly check-ins. Hit them and you convert; miss them and you walk away."
- Say: "I'll send the BAA and terms now. Kickoff takes 30 minutes. Does {{date}} work?"
- If the medical director has to weigh in: "Let's book 10 minutes with them this week. I'll show just the alerts and the safety pieces."

### 8.2 Objection handling

| Objection | Response |
|---|---|
| "We have a patient portal" or "Our EHR does this" | "Portals are for records and billing. PillPath is the app patients open every morning for their pill or shot, and it sends your team the flags. It sits alongside your EHR, and you can export to CSV." |
| "We already text patients." | "Keep texting. PillPath turns the answers into structured data and flags. The pilot will show whether it saves calls." |
| "Our patients won't download another app." | "It's an app they'd want anyway, for the timer, protein and side effects, and Premium is included. The pilot target is 30 patients linked in two weeks, so we'll find out." |
| "What about Android?" | "iPhone only today, and Android patients aren't billed. Start with your iPhone patients." |
| "HIPAA? Will you sign our BAA?" | "Yes. We sign a BAA before any patient joins. If you have your own BAA, we'll review it within 2 business days." |
| "What if we miss an alert?" | "Your team sets the rules and the review routine. The app tells patients it isn't monitored in real time and to call you or 911 for anything urgent. Every alert shows the logs behind it." |
| "Does it give dosing advice?" | "Never. It shows the dose the patient entered, and that's all." |
| "We use compounded medication." | "That's supported. Patients pick compounded semaglutide or tirzepatide, set their own schedule, and enter their dose in mg." |
| "Can we bill Medicare RPM with it?" | "No. PillPath isn't a medical device, and data patients type in doesn't qualify. Ask your billing advisor about RPM." |
| "Can it be our own app?" | "It's your branding inside PillPath. Apple doesn't allow template copies of one app, and this way your patients get updates every week." |
| "It's too expensive" or "We're small" | "You break even if one patient a month stays two extra months. If you have fewer than 30 GLP-1 patients, it's probably too early, and I'd tell you so." |
| "I need to talk to my partner or medical director." | "Of course. Let's book 10 minutes with them, and I'll send the one-pager and security overview first." |
| "What happens to our data if we cancel?" | "You get 30 days of read-only access to export it. Then we delete it and confirm in writing." |

### 8.3 Pilot playbook (30 days)

| Day | Milestone | Target |
|---|---|---|
| −2 to 0 | BAA and Clinic Terms accepted. 30-minute kickoff: success criteria, alert rules reviewed with the medical director, invite plan, roles. | Criteria written in the CRM |
| 0 | Set up the location, branding, staff accounts with MFA and the check-in weekday. Print flyers. Load the invite texts into the clinic's own messaging tool. | A staff member's test phone links and unlinks |
| 1–3 | Invite every active GLP-1 patient who uses an iPhone, by text and at visits | At least 50% invited |
| 7 | 15-minute check-in call: linked count, pending joins, first alerts | At least 20 patients linked |
| 14 | Email a mid-pilot report, then a 10-minute call | At least 30 linked, and at least 60% of them synced in the last 7 days |
| 21 | 20-minute results review using the auto-generated pilot report; send the link to choose a plan | A decision date |
| 28 | Reminder that 2 days are left | Plan chosen |
| 30 | Convert (billing starts on day 31), or wind down (read-only with export) | — |

### 8.4 Success criteria to convert (defaults; agree the numbers at kickoff)

1. At least **30** patients linked by day 21, or 40% of active iPhone GLP-1 patients if that is smaller.
2. At least **60%** of linked patients synced in the last 7 days.
3. Weekly check-in completion of at least **50%**.
4. At least **90%** of High alerts acknowledged within 1 business day.
5. The Owner or practice manager answers yes to "Would your team miss this if it went away?"

**Decision rule**
- 3 or more met: convert.
- 2 met: extend by 14 days.
- 1 or none met: part as friends, and record why.

### 8.5 Onboarding checklist

**Legal and billing**
- [ ] BAA accepted before any patient joins (record the version, signer, title and date)
- [ ] Clinic Terms accepted; pilot end date set
- [ ] Name of the covered entity confirmed (especially for telehealth brands)
- [ ] Stripe customer created (no card needed during the pilot)

**Setup**
- [ ] Locations created, each with time zone, business hours and clinic code
- [ ] Branding: square logo (PNG or SVG, at least 512 px), display name of 30 characters or fewer, contact options, accent color
- [ ] Staff invited with roles; everyone enrolled in MFA; at least two people able to acknowledge alerts
- [ ] Alert rules confirmed by the medical director (record the name and date)
- [ ] Review routine written down:
  - who checks the dashboard;
  - how often (suggested: twice per business day);
  - the clinic's own clinical protocol for each alert type
- [ ] Check-in weekday set, welcome broadcast drafted, digest recipients chosen

**Patient invite materials**
- [ ] Printable QR flyer and counter card (generated in Settings)
- [ ] SMS and email invite text loaded into the clinic's own tools
- [ ] Front-desk script and a patient FAQ (what's shared, how to stop)

**Go-live**
- [ ] Test link done with a staff member's phone
- [ ] Calls booked for days 7, 14 and 21

### 8.6 Patient invite materials (exact copy)

**QR flyer (US Letter) and counter card**
> **Join {{Clinic}}'s GLP-1 program in PillPath**
> Log doses, weight and side effects in seconds. Our team sees your progress between visits.
> - Morning pill timer and shot-day reminders
> - Protein from a photo of your plate
> - Side-effect tips and a 30-second weekly check-in
> - PillPath Premium included while you're in our program
>
> [QR → `https://<domain>/open/clinic#{{CODE}}`]  Or open PillPath → "Have a code?" → "Clinic code" → **{{CODE}}**
>
> You choose what's shared and can stop anytime. Your chats and photos are never shared. iPhone only for now. Not for emergencies: call us at {{phone}} or 911.

**SMS.** Send it from the clinic's own texting tool, which adds its own opt-out wording. With a short clinic name and the link, it fits in one 160-character message.
> {{Clinic}}: join our GLP-1 program in the PillPath app to log doses, weight & side effects between visits: {{invite_link}}

**Email.** Send it from the clinic's own system.
> Subject: Your GLP-1 program app from {{Clinic}}
>
> Hi {{patient_first_name}},
>
> We're using PillPath to support you between visits. It's an iPhone app for your GLP-1 medication, with:
> - a pill timer or shot-day reminder
> - protein from a photo of your plate
> - side-effect tips
> - a quick weekly check-in
>
> Premium is included while you're in our program.
>
> Tap on your iPhone to join: {{invite_link}}. Before you agree, you'll see exactly what's shared with us, and you can stop anytime.
>
> PillPath isn't for emergencies. Call us at {{phone}} or 911.
>
> The {{Clinic}} team

**Front-desk script**
> "We use an app called PillPath for our GLP-1 patients. It reminds you about doses, helps with protein and side effects, and lets us see how you're doing between visits. It's included in your program. Can I text you the link?"

### 8.7 Commission-only appointment setter (from February 2027, month 5)

**Job description**
- **Role:** Appointment Setter for GLP-1 clinic software. Remote, US-based, commission only, independent contractor.
- **Pay:**
  - **$75 per held demo**, paid every other Friday for demos held in the previous two weeks. No base pay.
  - Up to 20 paid demos a month at first, raised while quality holds.
- **The work:**
  - Call and hand-message med spas, weight-loss clinics and practices from our lists.
  - Reach the owner, medical director or practice manager.
  - Book 15-minute demos on the founder's calendar, and confirm them the day before.
  - Log everything in the CRM.
- **Who we're looking for:**
  - At least 1 year of phone prospecting to small businesses or healthcare.
  - Clear, friendly English.
  - A headset and reliable internet.
  - Comfortable making 60–80 calls a day.
- **We provide:** a CRM seat, lead lists, scripts and a PillPath email alias.

**Rules (written into the contract)**
1. **What counts as a held demo.** All of these must be true:
   - The owner, medical director or practice manager (or a telehealth founder or operations lead) attends a scheduled video demo with the founder for **at least 10 minutes**.
   - The business is in the US and has an active GLP-1 program of **at least 30 patients**, as the prospect states.
   - It isn't an active opportunity already, and we haven't contacted it in the last 90 days.

   No-shows and reschedules are paid only once the demo actually happens.
2. **Quality.** If more than 30% of a month's held demos fail this definition on review, the excess isn't paid.
3. **Honesty.**
   - Always say you're calling for PillPath.
   - Never pose as a patient, pharmacy, platform or regulator.
   - Promise nothing on price, discounts, features or dates beyond the script.
4. **Calls.**
   - Dial by hand only: no autodialers and no prerecorded messages.
   - Don't text prospects unless they ask.
   - Call business numbers only, 9 AM–5 PM local time on business days.
   - Log any "don't call" request immediately.
5. **Email and LinkedIn.** Send by hand, from the provided alias or your own profile. The opt-out rules in §6.3 apply.
6. **No PHI.** Never ask for or record patient information. If a prospect shares some, don't write it down, and tell the founder.
7. **No kickbacks.** No gifts, money or referral fees to prospects.
8. **Before starting.** Sign a confidentiality agreement and complete basic HIPAA awareness training. The setter never gets access to PHI.
9. **Classification.** Rules for commission-only contractors vary by state (e.g. California's ABC test). Check before engaging someone there.

---

## 9. Legal and compliance

### 9.1 Documents needed before the first pilot

| Document | Notes |
|---|---|
| **BAA** (our template, §9.2) | Lawyer-reviewed, with fallback positions ready for clinics that send their own |
| **Clinic Terms of Service and order form** | Fees, pilot and cancellation. The clinic's responsibilities: patient notices, how alerts are reviewed, and clinical decisions. Limitation of liability and acceptable use. |
| **Data processing terms and subprocessor list** (§9.5) | An annex to the Clinic Terms |
| **Security overview** (2 pages) | For clinics' due diligence |
| **Consent copy** (§1.2), plus the updated privacy policy, consumer-health-data policy and App Store privacy labels | The consumer side; lawyer-reviewed |
| **Partner agreement** and **setter contractor agreement** | See §7 and §8.7 |
| **HIPAA policy pack** (§2.10) | Internal |

**Budget (model):**
- About $1,500–3,000 for a health-tech lawyer to review the whole set.
- Get a cyber-liability insurance quote as well; clinics' vendor forms often ask for $1M or more of cover.

### 9.2 BAA template outline

1. **Parties and definitions.** Definitions come from 45 CFR Parts 160 and 164.
2. **Services.** The Clinic Edition lane only: linking, sync, dashboard, alerts, exports, notifications and billing counts. Consumer app features are excluded.
3. **Permitted uses and disclosures.**
   - Allowed: providing the Services, uses required by law, and PillPath's proper management and administration.
   - Not allowed without written permission: sale, marketing, AI training, de-identification or data aggregation.
4. **Safeguards.** Compliance with the Security Rule, minimum-necessary use, and the security annex (§2.9).
5. **Subcontractors.** A BAA with each one, a current list, and 30 days' notice of changes.
6. **Reporting.**
   - Breaches of unsecured PHI: within **5 business days** of discovery, with the known facts and the affected patients.
   - Other security incidents: promptly.
   - Unsuccessful attempts such as pings and scans: in aggregate, on request.
7. **Individual rights.** Help the clinic answer requests for access, amendment and an accounting of disclosures within 10 business days. Requests that reach us go to the clinic.
8. **HHS access.** Books and records are available to the Secretary of HHS.
9. **Term and termination.** Ends with the Clinic Terms. A material breach has 30 days to be cured.
10. **Return or destruction.**
    - Export available for 30 days, then deletion within 30 days, with written certification.
    - Where destruction isn't feasible, the protections continue. Examples: backups until they age out, and pseudonymized audit logs.
11. **Data location.** Stored and processed in the US.
12. **Liability.** A cap and cost reimbursement for breaches we cause, at levels the lawyer sets, plus insurance.
13. **Miscellaneous.** Governing law. Amendments to keep up with changes in the law. For PHI, this agreement takes precedence over the Clinic Terms.

### 9.3 Referral fees and kickbacks

**The rule: PillPath earns flat SaaS fees only.** Never pay or accept anything per patient referred, per prescription, per consult or per lead. That applies to clinics, platforms, pharmacies, creators and patients, in both directions.

**Why**
- Many state patient-brokering and anti-kickback laws apply to every payer, including patients paying cash. Examples:
  - Florida Patient Brokering Act (Fla. Stat. § 817.505).
  - Texas Patient Solicitation Act (Tex. Occ. Code ch. 102).
  - California Business and Professions Code § 650.
- The federal Anti-Kickback Statute (42 U.S.C. § 1320a-7b(b)) covers Medicare and Medicaid patients. That now matters here: the Medicare GLP-1 Bridge (July 2026–December 2027) covers these drugs at a $50 copay.

**This rules out:**
- A "find a GLP-1 clinic" directory with paid placement or per-lead fees.
- Selling or passing consumer users' details to clinics.
- Rewarding patients for joining a clinic.
- Partner revenue shares tied to patient counts, which is why the share excludes overage.
- Any payment to prescribers.

**The $2 overage** is a software-capacity fee the clinic pays for its own patients' use. We never send patients to clinics, and that must not change.

**Gifts to Medicare and Medicaid patients.**
- Premium's retail value is above the HHS Office of Inspector General's "nominal value" limits ($15 per item, $75 per year).
- Clinics should offer PillPath as part of care the patient has already chosen. They should not advertise "a free $50 app" to attract Medicare or Medicaid patients.
- Our own patient-facing copy says "included in your program" and never gives a dollar value.

**Remote-monitoring billing (RPM and RTM): don't market it.**
- Medicare's remote patient monitoring (RPM) needs data sent automatically from an FDA-defined medical device.
- PillPath's logs are typed in by patients, so they don't qualify.

### 9.4 Marketing claims rules

**Security**
- Say "We sign a BAA" and describe the safeguards factually.
- Never use "HIPAA certified" or a "HIPAA compliant" badge. No official certification exists, and the FTC has acted against overstated security claims.

**Outcomes**
- Make no claims like "reduces drop-off by X%" or "improves adherence" until they have been measured across enough clinics with a written method.
- Once measured, state the method and the sample.

**Testimonials**
- Use testimonials only from real clinics, with their written permission.
- Never use patient stories or patient data in marketing unless the clinic authorizes it in writing and the data is properly de-identified.
- Never use invented or AI-written testimonials (FTC rule; 00-decisions §11.5).

**Drug names**
- Use them only to name the drug (nominative use), with ® or ™ on first use.
- No manufacturer logos.
- Don't imply that any manufacturer or platform endorses PillPath.

**What PillPath does**
- Never say PillPath diagnoses, monitors in real time, detects emergencies or guides dosing.
- Say instead: "flags patient-logged side effects using rules your team sets."

**Price and platform**
- Prices must match §3.1.
- "Free pilot" means no charge and no card.
- Always state that it's iPhone-only.

**Clinics' own materials.** Any patient-facing material a clinic makes that uses our name comes from our invite kit, or needs our approval.

### 9.5 Data processing terms (summary)

**Roles**
- The clinic is the covered entity and controls the PHI.
- PillPath is a business associate and processes PHI only to provide the Services.
- The data on the patient's phone stays theirs, under the consumer privacy policy.

**Data and location**
- Exactly the fields listed in §1.3. No sale, no advertising use and no AI training.
- Stored in Google Cloud `us-central1`, with support from the US.

**Processors**

| Processor | PHI? |
|---|---|
| Google Cloud | Yes |
| Google Workspace support mailbox (under BAA) | Only if staff email it |
| Stripe (billing) | No |
| Resend (staff email) | No |

Clinics get 30 days' notice of any change to this list, and may object and terminate.

**Retention and security**
- **Retention:** data is kept while the clinic subscribes, then exported and deleted as in §3.5. Audit logs are pseudonymized and kept 6 years.
- **Security:** the controls in the §2.9 annex, reviewed yearly. An SRA summary is available on request. No on-site audits on standard plans.

**Incidents and patient rights:** as in §9.2.

### 9.6 Other rules specific to Clinic Edition

**FDA**
- The dashboard shows what patients entered and flags it with transparent rules the clinic sets.
- It gives no diagnoses, predictions, risk scores, treatment or dose recommendations, and no time-critical alarms. Every alert shows its rule and the logs behind it.
- Have the lawyer confirm this stays outside the FDA's definition of a device, under the criteria for non-device clinical decision support in FD&C Act § 520(o)(1)(E).
- Check again before adding any scoring or AI.

**Apple**
- One app, configured per clinic (guideline 4.2.6).
- Health data is shared only with permission, and only for health management (5.1.3).
- Sponsored Premium falls under 3.1.3(b), with no clinic sales inside the app.
- Before the linking build ships, update the App Privacy labels (health data collected, linked to the user, used for app functionality) and the privacy policy.

**Washington's MHMDA and similar state laws.** The consent screen is the separate consent for sharing. Keep its version and timestamp.

**HIPAA marketing limits**
- Never use clinic-lane facts, such as who is linked or to which clinic, for consumer marketing or targeted offers.
- After a link ends, the phone shows the standard paywall.

**Clinical responsibility**
- The Clinic Terms say the clinic decides how and when alerts are reviewed.
- PillPath isn't monitored 24/7 and isn't an emergency service.
- The app keeps its fixed red-flag escalation.

### 9.7 Questions for the one-hour lawyer session

1. Does the BAA's definition of "Services" cleanly exclude the consumer AI features that linked patients use (§2.5)?
2. Is a cash-only med spa a covered entity? What state-law duties apply either way (Texas ch. 181, Washington's MHMDA, California's CMIA)?
3. What is the FDA status of the rule-based alerts (§9.6)?
4. Is the partner revenue share sound under patient-brokering laws in Florida, Texas, California, New Jersey and New York?
5. Is it acceptable to tie sponsored Premium to an active sharing link under MHMDA-style "freely given" consent? And to keep shared data after a patient unlinks?
6. For small-clinic contracts: what liability cap, what cyber-insurance level, and what B2B auto-renewal notice rules apply?

---

## 10. Launch timeline, targets and the gate

### 10.1 The gate

**Start building (§2.11) only when one of these is true:**
- **(a)** Consumer revenue is **at least $50,000 over the trailing 30 days**, measured as RevenueCat gross revenue from the app and the web.
- **(b)** **5 or more separate clinics** (not platforms) have **requested a pilot** in writing, had a 15-minute call, and confirmed they would accept our BAA.

**When to check.** Every Monday at the growth review (PLAN §12), starting 2 November 2026.

**Before the gate: pre-sell only, capped at 3 hours a week.**
- The Clinic page and pilot form go live with the website.
- The founder sends about 5 hand-written LinkedIn messages or one-to-one emails per weekday.
- Demos use mockups and synthetic data.
- No PHI, no building.

**Why there's a gate.**
- Clinic Edition is only about 6% of the model's 12-month revenue (15-financial-model §1.1).
- The HIPAA lane adds fixed costs and compliance work.
- It must not slow the consumer engine during Black Friday or the New Year push.

**One rule.** PLAN §6.2 set the trigger for the HIPAA stack at $80k a month. This gate replaces it and is recorded in 00-decisions §9.

### 10.2 The plan: pilots from January

January pilots need gate route (b) to pass by mid-November, so pre-selling starts the week after launch. This is the timeline in 00-decisions §9, 08-build-plan (C10 and the release train) and `pillpath/finance/model.py`.

| Date | Step |
|---|---|
| Tue 20 Oct 2026 | The website launches with the Clinic page and pilot form (no PHI; 08-build-plan C10). The lead endpoint `POST /v1/clinics/lead` already exists (03-architecture). |
| 26 Oct – 13 Nov | Pre-sell: about 5 messages per weekday. Target: 10 discovery calls leading to 5+ written pilot requests. |
| By Fri 13 Nov | Gate (b) is met: engage the lawyer, accept the Google Cloud BAA, start the SRA. |
| Mon 16 Nov – Fri 11 Dec | Build (§2.11). The iOS clinic features ship **dark behind `features.clinic_enabled`** in the holiday build, submitted by Fri 18 Dec (the last submission before the holiday freeze). |
| Tue 1 Dec | Buy the sending domains and start warming up the inboxes (≈$105/month). Emails to prospects start in January. |
| Mon 4 Jan 2027 | Up to 5 design-partner pilots start. Turn on `features.clinic_enabled` for their clinic codes. |
| February 2027 | First paid conversions (target: 3). General availability; the setter starts. The Android decision is due (00-decisions §2), with clinic demand as one input. |

**If gate (b) hasn't passed by Fri 13 Nov,** keep pre-selling. Route (a) then passes in January in the Base plan (January revenue ≈ $101k):
- build in January and ship it in the first January build;
- pilots start in February;
- first conversions come in March (§10.5, row 3).

**Upside:** if 5 design partners are ready and the build is finished early, their pilots can start Mon 14 Dec (§10.5, row 1). Only do this if it takes nothing away from the New Year push.

### 10.3 Monthly targets, January–September 2027 (plan)

**Assumptions (model)**
- 50% of held demos become pilots.
- 60% of pilots convert to paid, one month later.
- 3% of paying clinics churn each month.
- MRR is at the $399 list price, as in the model; annual discounts and overage aren't modeled.

| Month | Focus | Demos held | Pilots started | New paying (model) | Active paying at month end | Clinic MRR |
|---|---|---:|---:|---:|---:|---:|
| Oct–Dec 2026 | Pre-sell; build and ship dark; sign 5 design partners | 10 | — | — | — | — |
| Jan 2027 | 5 design-partner pilots start Mon 4 Jan; cold email starts; first talks with platforms | 10 | 5 | — | — | — |
| Feb | General availability; setter starts; Zapmail Growth plan, with 20 more inboxes warming up | 18 | 9 | 3 | 3 | $1,197 |
| Mar | About 20 inboxes sending; Smartlead Pro | 24 | 12 | 5 | 8 | $3,156 |
| Apr | First partner signed; Sales Navigator | 30 | 15 | 7 | 15 | $5,854 |
| May | First partner webinar | 34 | 17 | 9 | 23 | $9,270 |
| Jun | 30 inboxes sending; onboarding help if clinic work passes 10 hours a week | 40 | 20 | 10 | 33 | $12,982 |
| Jul | Invite API and webhooks (v1.1) for partners | 40 | 20 | 12 | 44 | $17,380 |
| Aug | Second partner live; case studies, with permission | 48 | 24 | 12 | 54 | $21,647 |
| Sep | Push the annual plan (2 months free); year-2 plan; price review | 48 | 24 | 14 | **67** | **$26,583** |
| **Jan–Sep total** | | **292** | **146** | **72** | | ≈**$98,069** revenue (model) |

September's 24 pilots feed October's conversions. The MRR column matches the Clinic Edition revenue row in 15-financial-model §1.1.

### 10.4 Where the held demos come from (targets)

| Month | Founder outreach | Cold email | Setter | Partners | Inbound and referrals | Total |
|---|---:|---:|---:|---:|---:|---:|
| Oct–Dec | 6 | 0 | 0 | 0 | 4 | 10 |
| Jan | 6 | 4 | 0 | 2 | 6 | 18 |
| Feb | 4 | 6 | 6 | 3 | 5 | 24 |
| Mar | 3 | 8 | 10 | 4 | 5 | 30 |
| Apr | 2 | 10 | 12 | 5 | 5 | 34 |
| May | 2 | 12 | 14 | 7 | 5 | 40 |
| Jun | 2 | 12 | 14 | 7 | 5 | 40 |
| Jul–Sep (each month) | 2 | 14 | 16 | 10 | 6 | 48 |

Under the January-pilot plan (§10.2), each row from January on applies one month later than labeled (the "Jan" row is February's mix, and so on); January itself runs at the Oct–Dec pace.

At 1.05 held demos per 1,000 sends, cold email needs about:
- 3,800 sends in January;
- 7,600 in March;
- 13,300 a month from July, which means 30 inboxes at about 22 sends a day each.

### 10.5 If the gate passes late

| Scenario | First paid conversions | Active paying, Sep 2027 | Clinic MRR, Sep 2027 | Clinic revenue, Jan–Sep 2027 |
|---|---|---:|---:|---:|
| Upside: gate (b) passes by mid-November and design partners start Mon 14 Dec | January | ≈79 | $31,372 | $129,441 |
| **Plan:** gate (b) passes by Fri 13 Nov; pilots start Mon 4 Jan (00-decisions §9). **This is what `pillpath/finance/model.py` models.** | February | ≈67 | $26,583 | $98,069 |
| Gate (a) passes at the end of December; build in January, pilots in February | March | ≈54 | $21,647 | $71,486 |
| Neither route passes by 30 Apr 2027: shelve Clinic Edition for 2027 | — | 0 | $0 | $0 (the consumer app still passes $1M) |

Keep both models in line with whichever row happens:
- `NEW_CLINICS` in `pillpath/finance/model.py` is `(0, 0, 0, 0, 3, 5, 7, 9, 10, 12, 12, 14)`, the plan row.
- The older research model (`research/1m-plan/model/model.py`) has the upside row; `pillpath/finance/` supersedes it.

The finance model also turns clinic sales on only through gate route (a), when the best month so far reaches $50k of revenue.

### 10.6 Checkpoints and pre-decided responses

| When | Pass line | If missed |
|---|---|---|
| End of February | At least 40% of the design-partner pilots convert (plan: 3 of 5 paying) | Add no inboxes. Interview every clinic that didn't convert, and fix the pilot playbook before adding volume. |
| End of April | At least 10 active paying clinics (plan: 15) | **5–10:** keep the current channels, with no new spending beyond the setter. **Fewer than 5:** stop expanding outbound, keep serving existing customers, and decide in June whether to continue. |
| Every month | Clinic churn stays at or below 6% a month | If it's above that 2 months in a row, pause acquisition and fix onboarding and value first. |
| Every week | The founder spends at most 12 hours a week on Clinic Edition while consumer revenue is below plan | Add onboarding help or slow outbound. |
| Any time | No breach of PHI | Stop onboarding until the root cause is fixed and documented. |

### 10.7 Monthly cost of running Clinic Edition (model)

| Cost | Jan 2027 | Apr 2027 | Sep 2027 |
|---|---:|---:|---:|
| Google Cloud clinic lane | ≈$110 | ≈$130 | ≈$180 (high availability on) |
| Workspace support mailbox (BAA) | ≈$8 | ≈$8 | ≈$8 |
| Cold email stack | ≈$105 | ≈$200 | ≈$250 |
| Sales Navigator | — | ≈$120 | ≈$120 |
| Setter ($75 per held demo) | — | ≈$900 | ≈$1,200 |
| Partner share (20% of location fees from partner-sourced clinics) | — | ≈$180 | ≈$1,000 |
| Stripe (≈3.5%) | ≈$40 | ≈$325 | ≈$1,100 |
| **Total** | ≈**$265** | ≈**$1,860** | ≈**$3,860** |
| Clinic MRR | $1,197 | $9,270 | $31,372 |

One-time costs: the lawyer's review (≈$1,500–3,000) and cyber insurance (get quotes).

`pillpath/finance/model.py` is more conservative on costs:
- HIPAA stack: $700/month, against ≈$110–190 here.
- Cold-email stack: $105/month.
- Cyber/E&O insurance: $150/month.
- Setter: 3 paid demos per new clinic at $75, against about a third of demos coming from the setter here.

Its costs switch on at $50k of monthly revenue. The difference only makes the model safer.

---

## Sources

Checked on 23 September 2026. Vendor prices change, so re-check before buying. Numbers labeled (model) are assumptions.

**HIPAA, FDA, FTC and Apple rules**
- HHS, health apps and HIPAA: https://www.hhs.gov/hipaa/for-professionals/special-topics/health-apps/index.html
- HHS, business associates: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html
- HHS, Breach Notification Rule: https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html
- HHS, risk analysis guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/guidance-risk-analysis/index.html
- SRA Tool (ASTP/ONC and OCR): https://healthit.gov/privacy-security/security-risk-assessment-tool/
- NIST SP 800-66 Rev. 2: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- Proposed Security Rule update, 6 Jan 2025: https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- OIG, gifts of nominal value: https://oig.hhs.gov/documents/special-advisory-bulletins/887/OIG-Policy-Statement-Gifts-of-Nominal-Value.pdf
- FDA, clinical decision support software: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software
- Apple App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- FTC, CAN-SPAM compliance guide: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- FTC, 2025 penalty amounts: https://www.ftc.gov/news-events/news/press-releases/2025/02/ftc-publishes-inflation-adjusted-civil-penalty-amounts-2025

**Stack and billing**
- Google Cloud HIPAA and covered products: https://cloud.google.com/security/compliance/hipaa
- Cloud SQL pricing: https://cloud.google.com/sql/pricing
- Identity Platform pricing: https://cloud.google.com/identity-platform/pricing
- Supabase pricing: https://supabase.com/pricing
- Supabase shared responsibility model: https://supabase.com/docs/guides/deployment/shared-responsibility-model
- Supabase point-in-time recovery: https://supabase.com/docs/guides/platform/manage-your-usage/point-in-time-recovery
- Supabase HIPAA add-on quote (secondary source): https://axonbuild.com/blog/is-supabase-hipaa-compliant/
- Stripe pricing: https://stripe.com/pricing
- Stripe ACH Direct Debit pricing: https://support.stripe.com/questions/ach-direct-debit-pricing

**Outreach tools and data**
- Zapmail: https://zapmail.ai/ (plan prices via https://ditlead.com/blog/zapmail-pricing)
- Smartlead: https://www.smartlead.ai/pricing
- Outscraper: https://outscraper.com/pricing/
- Reoon: https://www.reoon.com/email-verifier/
- LinkedIn Sales Navigator: https://business.linkedin.com/sell/sales-navigator/compare-plans
- Belkins, cold email reply rates: https://belkins.io/blog/cold-email-response-rates
- NPPES NPI Registry API: https://npiregistry.cms.hhs.gov/api-page
- Obesity-medicine taxonomy codes: https://abomfoundation.org/obesity-medicine-taxonomy-codes/

**Market**
- AmSpa, med spa statistics: https://www.americanmedspa.org/med-spa-statistics/
- Guidepoint Qsight, GLP-1 report (April 2025): https://qsight.guidepoint.com/wp-content/uploads/2025/04/GLP-1-Report_April2025.pdf
- IBISWorld, weight-loss services business count: https://www.ibisworld.com/united-states/number-of-businesses/weight-loss-services/1719/
- ABOM, certification numbers (October 2025): https://www.abom.org/abom-announces-october-25-test-results-2/
- Prime Therapeutics, three-year persistence: https://www.primetherapeutics.com/w/prime-therapeutics-leading-research-shows-only-1-in-12-remain-on-a-glp-1-drug-for-obesity-at-three-years
- JMCP (2026), one-year persistence trends: https://www.jmcp.org/doi/10.18553/jmcp.2026.32.3.281

**White-label platforms**
- Qualiphy: https://qualiphy.me/products/
- LegUpRx: https://leguprx.com/white-label-weight-loss-program
- RxP Now: https://www.rxpnow.com/
- MD Integrations: https://mdintegrations.com/
- OpenLoop: https://openloophealth.com/
