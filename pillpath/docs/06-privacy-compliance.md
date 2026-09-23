# 06 — Privacy, safety and compliance (engineering view)

What the product must do to stay within App Store rules and US law. Legal texts (policies, terms, in-app disclosure strings) are drafted in [`pillpath/legal/`](../legal/) and **must be reviewed by a lawyer before launch**. This is not legal advice.

---

## 1. Regulatory map

| Regime | Applies? | What we do |
|---|---|---|
| **App Store Review Guidelines** | Yes | §2 below |
| **FTC Act §5 + Health Breach Notification Rule (HBNR, amended July 2024)** | Yes — health apps are covered; sharing identifiable health info with a third party without authorization counts as a "breach" | No ad/attribution SDKs; analytics only with consent and without health values; processors under contract; breach playbook (§6) |
| **FTC Consumer Reviews & Testimonials Rule; Endorsement Guides** | Yes | No fake/AI reviews or testimonials; creators disclose; genuine use only |
| **ROSCA + state automatic-renewal laws** | Yes (subscriptions) | Clear price/period/renewal/trial terms before purchase, affirmative consent (Apple sheet / Stripe checkout), easy cancellation (Apple Settings; RevenueCat customer portal for web), trial-ending reminder |
| **Washington My Health My Data Act (MHMDA)**, Nevada SB 370, Connecticut consumer-health-data rules | Yes (any size business with consumers in those states) | Separate consent to collect consumer health data (onboarding screen 2, before any health question); separate just-in-time consent before any data goes to the AI provider (Consent 2); Consumer Health Data Policy linked from the website homepage and app; deletion/access on request; no geofencing; no sale |
| **Comprehensive state privacy laws** (CA, TX, VA, CO, etc.) | Mostly thresholds (e.g. 100k residents of a state); monitor | Build as if they apply: access/delete/export in-app, no sale, no targeted ads, sensitive-data consent |
| **HIPAA** | **No** for the consumer app (we are not a covered entity or business associate) | Don't market the consumer app as "HIPAA compliant". HIPAA applies to Clinic Edition (14-clinic-edition.md) |
| **FDA** (device software) | Low risk if we stay a general-wellness / medication-tracking tool | No diagnosis, no treatment decisions, no dosing; reminders and logs only; content educational and sourced |
| **COPPA** | No (18+ only) | Age confirmation; not directed to children |
| **CAN-SPAM** | Yes for waitlist/marketing emails | Physical address + unsubscribe in every email; honor within 10 business days |
| **TCPA** | No (no SMS/calls) | Don't add SMS reminders without a TCPA review |
| **Trademarks** (drug brands) | Yes | Nominative use only; ®/™; "not affiliated" statements; never in App Store metadata |
| **Accessibility (ADA risk for the website)** | Yes | WCAG 2.2 AA for the website; iOS accessibility checklist (09 §5) |
| **Sales tax on web sales** | Yes once past state thresholds | RevenueCat Web Billing tax settings / Stripe Tax, or a merchant of record; Apple handles App Store tax |
| **App-store age-assurance laws** (Texas, reported in force 2026; Utah and Louisiana 2027; California AB 1043 from Jan 2027) | Likely, as an 18+ health app | Ask counsel whether to use Apple's Declared Age Range API; the app already requires 18+ and sets its age rating to 18+ (10 §4) |
| **Platform ad and branded-content policies** (TikTok, Meta, Google) | Yes (marketing) | No weight-loss claims, no before/after, no drug imagery; paid creator posts only where the policy allows PillPath (00-decisions §12; 11 §7) |

---

## 2. App Store Review Guidelines — how each risk is handled

| Guideline | Risk | Our design |
|---|---|---|
| 1.4.1 Physical harm — medical apps | Rejection if health info is inaccurate or unsourced | Sources screen (01 §10.9); source line on every tip; dietitian review; no claims of accuracy beyond "estimate" |
| **1.4.2 Drug dosage calculators** | Dosage calculators must come from approved entities | **No dose calculation of any kind.** Dose is free text the user enters. No dose presets. No titration schedules. |
| 2.1 App completeness | Reviewer can't reach features behind the hard paywall | Review notes explain sandbox purchase; StoreKit sandbox works in review; optionally provide an unlock code in notes |
| 2.3.7 / 5.2.1 Metadata & IP | Drug trademarks in name/keywords | Only generic terms in metadata (10-app-store-listing.md) |
| 3.1.1 In-App Purchase | Digital subscription must be IAP | IAP offered; US storefront external link allowed; link hidden elsewhere |
| 3.1.2 Subscriptions | Clear terms, ongoing value, no misleading pricing | Disclosure text (05 §5); trial reminder; honest promos |
| 4.3 Spam (tightened 9 Jun 2026) | Duplicate / template apps | One app. Future niche apps must be meaningfully different products, not reskins |
| 4.2.6 Template apps | White-label copies | Clinic Edition lives inside the same app via clinic codes |
| 5.1.1 Data collection & storage | Privacy policy, consent, account deletion | Privacy policy link in app + listing; consent screen; "Delete all my data" in-app |
| 5.1.1(ix) Highly regulated fields | Healthcare apps should come from a legal entity | Form the LLC early; move the developer account to Organization (00 §1) |
| **5.1.3 Health and health research** | HealthKit data can't be used for ads/marketing or stored in iCloud | HealthKit data never leaves the device; no CloudKit; no analytics on it |
| 5.1.2 Data use & sharing | Tracking without ATT | No tracking at all → no ATT prompt; privacy label says "Data Not Used to Track You" |
| 5.6 Developer code of conduct | Manipulating reviews, dark patterns | Rating prompt only via SwiftUI's `requestReview` environment action (or `AppStore.requestReview(in:)`) at positive moments; no incentives. `SKStoreReviewController` is deprecated since iOS 18 |

---

## 3. App privacy "nutrition label" (proposed — confirm in App Store Connect)

Apple defines "collected" as transmitted off the device and retained longer than needed to service the request in real time. Anthropic keeps API inputs up to 30 days by default, so meal photos and coach messages count as **collected** even though *we* don't store them.

| Data type (Apple category) | Collected? | Linked to user? | Tracking? | Purposes |
|---|---|---|---|---|
| Health & Fitness → Health (side-effect context, medication type sent with coach messages) | Yes | No (no identifier sent to the AI provider) | No | App Functionality |
| Photos or Videos (meal photo for analysis) | Yes | No | No | App Functionality |
| User Content → Other User Content (coach messages; opt-in feedback transcripts) | Yes | No | No | App Functionality; Product Personalization (none) — choose App Functionality only |
| Identifiers → User ID (RevenueCat anonymous ID; PostHog distinct ID for opted-in users) | Yes | Yes | No | App Functionality; Analytics |
| Purchases → Purchase History (RevenueCat) | Yes | Yes | No | App Functionality; Analytics |
| Usage Data → Product Interaction (PostHog, opted-in only) | Yes | Yes | No | Analytics |
| Diagnostics | No (no crash SDK; Apple's own crash reports aren't declared by developers) | — | — | — |
| Contact Info (email) | Only via the website waitlist (not the app) | — | — | — |
| Location, Contacts, Browsing History, Search History, Sensitive Info (beyond health), Financial Info | No | — | — | — |

"Data Used to Track You": **None.**

Re-verify this table against the final build (network inspection with a proxy, §7) before every submission that adds a network call.

---

## 4. Consent design (implements MHMDA-style consent)

| Consent | Where | Required? | Stored as | Withdraw |
|---|---|---|---|---|
| Age 18+ | Onboarding screen 2 | Yes | `ageConfirmedAt` | — |
| Collect & use consumer health data for the app's features (Consent 1) | Screen 2, before any health question | Yes (core function) | `consentHealthAt`, `consentVersion` | Settings → Privacy & Data → Health data consent; Delete all my data |
| Anonymous analytics | Screen 2 (two equal buttons, nothing preselected; off unless chosen) | No | `consentAnalytics` | Settings toggle |
| Send meal photos and coach messages to the AI provider (Consent 2) | Just in time: first tap on Analyze or first coach message (01 §5.1, §8.3) | No (AI features stay off without it) | `consentAIAt`, `consentAIVersion` | Settings → Privacy & Data → AI features |
| Share a coach conversation for review | Thumbs-down sheet, per conversation | No, default off | Not stored; the send is the consent | n/a |
| HealthKit | System prompt | No | iOS | iOS Settings |
| Notifications | System prompt | No | iOS | iOS Settings |

When the consent text changes materially, bump `consentVersion` and re-show the consent screen as a modal on next launch. Exact consent wording lives in `legal/in-app-disclosures.md` §6 and is repeated word for word in the Consumer Health Data Policy.

---

## 5. Data inventory and retention

| Data | Where | Retention | Deletion path |
|---|---|---|---|
| All logs, profile, chats, photos | Device (SwiftData + files) | Until the user deletes | In-app delete; uninstalling the app also deletes it |
| Meal photo in transit | Worker (memory only) → Anthropic | Worker: not stored. Anthropic: up to 30 days by default | n/a (no identifier) |
| Coach messages in transit | Same | Same | n/a |
| Opt-in feedback transcripts | Cloudflare D1 `feedback` | 90 days (cron purge) | Automatic |
| RevenueCat customer | RevenueCat | Until deleted | `/v1/privacy/delete` or support request |
| PostHog events (opted-in) | PostHog US | Set project retention to 12 months | Support request → PostHog person deletion |
| Waitlist emails, creator applications, clinic leads | D1 | Until the person asks, or 24 months | Support request |
| Worker logs | Cloudflare | Default short retention, no bodies | n/a |

---

## 6. Incident and breach playbook

1. Detect (report, anomaly, vendor notice) → log time, scope, systems.
2. Contain within 24 h (rotate keys: Anthropic, RevenueCat secret; disable routes via remote config `features.*=false`).
3. Assess: does it involve identifiable health information? Under the HBNR a breach includes an unauthorized disclosure. Notify affected individuals **without unreasonable delay and within 60 calendar days** of discovery; if 500 or more people are affected, notify the FTC at the same time (fewer than 500: log it and report to the FTC within 60 days after the end of the calendar year); if 500 or more residents of one state are affected, also notify prominent media in that state. Check state breach laws (and MHMDA) with counsel.
4. Notify processors and require their incident reports.
5. Post-mortem in `docs/incidents/<date>.md`.

---

## 7. Pre-submission privacy verification (every release)

- [ ] Run the app through a proxy (e.g. mitmproxy/Proxyman on a test device) for a full session with analytics **declined**: only `api.<domain>`, RevenueCat and Apple hosts appear.
- [ ] Repeat with analytics **accepted**: PostHog events contain only allowlisted properties (07 §3) — spot-check 20 events.
- [ ] Confirm meal photos in requests have no EXIF (check a captured request body).
- [ ] Confirm no request contains weight, dose amount, name or free-text notes except coach messages the user typed.
- [ ] Privacy label (§3) still accurate.

---

## 8. Medical-content safety process

| Step | Owner | Cadence |
|---|---|---|
| Source every factual line (medication guide, label, named guideline) | Founder / content assistant | Every new tip, slide, SEO page |
| Registered dietitian review of tips.json, SEO pages, prompts and red-flag list | RD reviewer (from M3; before that, a one-off paid review before launch) | Before launch, then weekly batch |
| Coach eval (04 §6) | Founder | Before launch, each change, monthly |
| Review of opt-in feedback transcripts | Founder | Weekly |
| Complaint handling (support@) — any safety complaint answered within 24 h | Founder | Continuous |

Keep a sign-off log `docs/medical-review-log.md` (date, item, reviewer, changes).
