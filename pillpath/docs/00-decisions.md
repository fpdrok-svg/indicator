# 00 — Decisions (single source of truth)

Every other document in `pillpath/` follows this file. If something elsewhere contradicts it, **this file wins**. Change a decision here first, then search the rest of the package for the old value.

Strategy background: [`research/1m-plan/PLAN.md`](../../research/1m-plan/PLAN.md).

---

## 1. Product identity

| Item | Decision |
|---|---|
| Working name | **PillPath**. Before anything is purchased, verify (a) no App Store app uses the name in Health & Fitness, (b) a USPTO trademark search shows no conflict in classes 9/42/44, (c) the domain is available. If any check fails, choose a new name and search-and-replace `PillPath` / `pillpath` across the package. |
| One-line promise | "Your GLP-1 companion — built for the new pills, great for shots." |
| Who it's for | US adults (18+) taking a GLP-1 medication, especially the daily pills (Wegovy® pill, Foundayo™, Rybelsus®), plus weekly-injection users. |
| What it is not | Not a medical device, not a pharmacy, not telehealth. It never recommends, calculates or changes doses. |
| Company | An LLC formed after the first revenue (15-financial-model §8: November 2026). Until then the Apple Developer account is an **Individual** account; it moves to **Organization** once the LLC and D-U-N-S number exist. Apple Guideline 5.1.1(ix) says apps in highly regulated fields such as healthcare should come from a legal entity, so launching as an Individual is a known review risk (09 §8). If you can form an LLC in your state without touching the $200, do it on Day 1 and enroll as an Organization instead (a D-U-N-S number can take up to about 2 weeks). |
| Domain | `<domain>` placeholder. Preference order: `pillpath.app`, `getpillpath.com`, `pillpathapp.com`. |
| Emails | `support@<domain>`, `privacy@<domain>`, `creators@<domain>`, `clinics@<domain>` (Cloudflare Email Routing forwards to the founder's inbox). Once the Clinic Edition lane exists (§13), `clinics@` moves to a Google Workspace mailbox covered by Google's BAA. |

## 2. Platforms and stack

| Layer | Decision | Why |
|---|---|---|
| iOS app | **Native Swift + SwiftUI**, Swift 6 language mode, **iOS 17.0 minimum**, iPhone only at launch | You have Xcode, so native gives first-class Live Activities, widgets, HealthKit, StoreKit 2 and AVFoundation with no bridge. iOS 17 keeps older devices (iPhone XS/XR) that iOS 26 dropped; this audience skews older. |
| Persistence | **SwiftData**, store in the App Group container so the widget extension can read it. **No CloudKit or iCloud Drive sync.** The store and photos are included in the user's own device backups (iCloud Backup or a computer), so a new iPhone restores them; counsel confirms this reading of Guideline 5.1.3(ii) (legal/privacy-policy §2.1, Option A). | Built in, no dependency; no data loss when a user changes phones (v1.0 has export but no import). |
| Extensions | One **widget extension** containing home-screen/lock-screen widgets and the **Live Activity** | ActivityKit + WidgetKit share one target. |
| Backend | **Cloudflare Worker** (TypeScript), project `pillpath-api`, with **KV** (entitlement cache), **D1** (waitlist, creator applications, clinic leads) and one **Durable Object** (global daily AI budget counter and per-user rate limits) | Stateless AI proxy; no health data stored server-side; free tier covers launch. |
| Website | **Astro** static site on **Cloudflare Pages**, project `pillpath-web` | Landing page, free tools, legal pages, SEO pages. Commercial use allowed on the free tier. |
| Content tools | Node.js + Playwright scripts in `pillpath/tools/` | Renders slideshow PNGs from HTML templates. |
| Android | **Not at launch.** Reconsider in M5 (Feb 2027) if iOS is on plan. | The revenue model is iOS-driven; Android adds 30% more work for about 10% more revenue. |
| CI | Optional **Xcode Cloud** (free compute hours are included with the Apple Developer Program) for TestFlight builds | No extra vendor. |

## 3. Third-party services and exactly what each receives

| Service | Purpose | Data it receives | Key in app? |
|---|---|---|---|
| Apple (App Store, StoreKit, HealthKit, APNs not used) | Distribution, payments, health data on device | Purchases (Apple); HealthKit stays on device | — |
| **RevenueCat** | Subscriptions, entitlements, web purchases via Web Purchase Links (Stripe) | Anonymous app user ID, purchase history, storefront | Public SDK key (safe to ship) |
| **PostHog** (US Cloud) | Product analytics and feature flags (paywall experiments) | **Only for users who chose "Share analytics" on onboarding screen 2 (opt-in, nothing pre-selected).** Anonymous ID + allowlisted events/properties only (07-analytics.md). No autocapture, no session replay, no health values. | Project API key (public) |
| **Cloudflare** | API hosting, website hosting, email routing | Requests in transit; the Worker logs no bodies | — |
| **Anthropic (Claude API)** | Meal-photo analysis and coach chat, called **only from the Worker**, and only after the user taps "Allow AI features" (Consent 2, 01 §5.1) | Meal photo or chat text plus minimal context (medication type, week number, recent side effects). **No user identifiers.** Anthropic deletes API inputs/outputs within 30 days by default (content flagged by its safety systems can be kept up to 2 years). | **Never in the app.** Worker secret only. |
| Stripe (through RevenueCat Web Billing) | Web checkout for US users | Payment details (on Stripe's hosted page) | — |

**Clinic Edition only (after its gate, §13):** Google Cloud under Google's BAA, and a Google Workspace mailbox for `clinics@`. They never receive consumer-app data.

**Not used at launch (deliberately):** Meta SDK, TikTok SDK, AppsFlyer/Adjust/Branch, Firebase, Sentry, Superwall, Supabase, any ad network. Reason: the FTC Health Breach Notification Rule and Washington's My Health My Data Act make ad/attribution SDKs in a health app a legal liability, and every SDK is another processor to disclose.

**The app bundle contains no secrets.** RevenueCat's public key, PostHog's project key and the API base URL are public by design.

## 4. Identifiers

| Item | Value |
|---|---|
| Bundle ID (app) | `com.<org>.pillpath` |
| Bundle ID (widgets) | `com.<org>.pillpath.widgets` |
| App Group | `group.com.<org>.pillpath` |
| URL scheme | `pillpath://` (routes in 03-architecture.md §7) |
| Universal links | `https://<domain>/open/*` via `apple-app-site-association` on the website |
| Keychain access group | `$(AppIdentifierPrefix)com.<org>.pillpath` |
| API base URL | `https://api.<domain>` (Worker custom domain); staging `https://api-staging.<domain>` |
| RevenueCat entitlement | `premium` |
| PostHog project | `pillpath-prod`, plus `pillpath-dev` for debug builds |

`<org>` is a reverse-DNS token you control (e.g. `com.yourname`). Pick it once; bundle IDs cannot be renamed after the App Store record exists.

## 5. Subscriptions and prices

**Subscription group (App Store Connect):** reference name `PillPath Premium`, display name "PillPath Premium". All products below are in this one group at the same level.

| Product ID | Duration | US price | Introductory offer | Used in offering |
|---|---|---|---|---|
| `pillpath.premium.annual` | 1 year | **$49.99** | 7-day free trial (new subscribers) | `default` |
| `pillpath.premium.monthly` | 1 month | **$12.99** | none | `default`, `promo_bf`, `promo_ny` |
| `pillpath.premium.weekly` | 1 week | **$5.99** | none | `default`, `promo_bf`, `promo_ny` |
| `pillpath.premium.annual.p39` | 1 year | $39.99 | 7-day free trial | `promo_ny`, `winback` |
| `pillpath.premium.annual.p29` | 1 year | $29.99 | 7-day free trial | `promo_bf` |

**RevenueCat offerings:** `default` (current), `promo_bf`, `promo_ny`, `winback`, `welcome` (v1.1 experiment only: `annual.p39`, shown once per install and never at the moment of decline; 16 §4.3), and `web_default` (Web Billing: annual $49.99 with 7-day trial and monthly $12.99; no weekly on web because Stripe's fixed 30¢ fee is 5% of $5.99).

**Promo calendar (the app switches offering via remote config, 03-architecture.md §6):**

| Window (US Eastern) | Offering | Note |
|---|---|---|
| Fri 27 Nov 2026 00:00 – Mon 30 Nov 2026 23:59 | `promo_bf` | Black Friday → Cyber Monday |
| Sat 26 Dec 2026 00:00 – Sun 10 Jan 2027 23:59 | `promo_ny` | New Year push |
| Any time, users whose subscription lapsed ≥ 14 days | `winback` | Plus Apple win-back offers where supported |

**Launch submission:** only the three standard products (annual, monthly, weekly) are attached to v1.0. The two promo annuals are submitted on their own after v1.0 is approved, by **Fri 6 Nov 2026**, so they're approved before Black Friday.

**Promo annuals renew at their own price** ($29.99 or $39.99 a year for as long as the subscription continues). This price lock is intentional and is stated on the paywall (05 §3).

**Offer codes:** one App Store offer, `CR-TRIAL14`, on `pillpath.premium.annual` gives new subscribers a **14-day free trial**. It holds **one custom code per creator** (e.g. `SARAH`), because Apple allows at most 10 active offers per subscription. Codes are redeemed through the in-app "Have a code?" link (Apple's redemption sheet, with the redemption URL as a fallback).

**Web checkout (US storefront only):** a "Subscribe on the web" link on the paywall opens a **RevenueCat Web Purchase Link** in the system browser with the RevenueCat app user ID appended. It is shown only when `Storefront.current?.countryCode == "USA"`.

## 6. Medications supported in v1.0

| Key | Display name | Route | Schedule | In-app timer rule (from the official medication guides) |
|---|---|---|---|---|
| `wegovy_pill` | Wegovy® pill (oral semaglutide) | oral | daily | Empty stomach; up to 4 fl oz plain water; swallow whole; **wait 30 minutes** before food, drinks or other oral medicines |
| `rybelsus` | Rybelsus® (oral semaglutide) | oral | daily | Same 30-minute rule |
| `foundayo` | Foundayo™ (orforglipron) | oral | daily | No food or water restrictions; any time of day. The app suggests one consistent daily time as a habit, not as a label rule. |
| `zepbound` | Zepbound® (tirzepatide) | injection | weekly | Weekly shot day; rotate site |
| `mounjaro` | Mounjaro® (tirzepatide) | injection | weekly | Weekly shot day; rotate site |
| `wegovy_pen` | Wegovy® injection (semaglutide) | injection | weekly | Weekly shot day; rotate site |
| `ozempic` | Ozempic® (semaglutide) | injection | weekly | Weekly shot day; rotate site |
| `compounded_sema` | Compounded semaglutide | injection | user-set | User-set schedule |
| `compounded_tirz` | Compounded tirzepatide | injection | user-set | User-set schedule |
| `other_glp1` | Other GLP-1 | user-set | user-set | User-set schedule |

### 6.1 Side-effect types (`SideEffectType` raw values)

`nausea` · `vomiting` · `diarrhea` · `constipation` · `stomach_pain` · `reflux` · `burping` · `bloating` · `fatigue` (label "Tiredness") · `headache` · `dizziness` · `low_appetite` · `food_aversion` · `hair_shedding` · `injection_site` (shots only) · `other`

Rules that apply everywhere:
- The user **types in** the dose their prescriber gave them. The app stores and displays it; it **never** suggests, calculates, increases or converts a dose (App Store Guideline 1.4.2).
- Missed-dose questions always route to "Follow the instructions in your medication guide or ask your pharmacist", with a link to the official medication guide. No missed-dose logic.
- Brand names appear in the medication picker and content (nominative use, ® / ™ on first use per screen) but **never** in the App Store name, subtitle or keywords.

## 7. Nutrition defaults (a registered dietitian must confirm before launch)

| Target | Default rule | Source |
|---|---|---|
| Protein (daily range) | **1.2–1.6 g per kg of adjusted body weight (ABW)**, where ABW = IBW + 0.4 × (current weight − IBW) and IBW uses the Devine formula (men 50 kg, women 45.5 kg, +2.3 kg per inch over 5 ft). If sex or height is missing: **80–120 g/day**. Round to the nearest 5 g; clamp to 60–160 g/day. Per-meal hint: 0.3–0.4 g/kg ABW. | Joint advisory (ACLM, ASN, OMA, TOS, 2025); Clinical Nutrition ESPEN 2026 review ("≥1.2 g/kg, up to 1.6 g/kg in appropriate adults without chronic kidney disease; absolute target 80–120 g/day may help adherence") |
| Kidney caution | Always shown next to the protein target: "If you have kidney disease, ask your clinician before raising protein." | Same |
| Fiber | 25 g/day | General dietary guidance |
| Water | 64 fl oz (1.9 L)/day | Common GLP-1 hydration guidance; editable |

Every target is editable in Settings and shows "Your clinician or dietitian may set a different target."

## 8. AI

| Item | Decision |
|---|---|
| Where | Only in the Worker. The app never talks to Anthropic directly. |
| Features | (1) Meal-photo analysis → structured JSON; (2) Coach chat (streamed); (3) Red-flag detection (deterministic keyword rules on device **and** in the Worker, plus the model's own escalation instructions). |
| Models | Set by Worker environment variables `PLATE_MODEL` and `COACH_MODEL`. **Model IDs are not hard-coded anywhere in the repo.** Get current IDs and prices with the `claude-api` skill in your Claude Code session. Start with the largest (most capable) tier; move a feature to a cheaper tier only after it passes the eval in 04-ai-spec.md §6 — that choice is the founder's. |
| Limits (per user per day, trial and paid alike) | 12 photo analyses, 40 coach messages. Remote-configurable. |
| Budget cap | A circuit breaker against runaway cost, never a ration for paying users. The Worker refuses AI calls once the global daily spend estimate passes `DAILY_BUDGET_USD` and the app shows a friendly "try again later" message. Start at **$25/day**. **Every Monday** set it to the larger of $25 and 3× the highest daily spend of the last 7 days. Alerts fire at 50% and 80% (08 B12); an 80% alert means raise the cap that day. Per-user daily limits are the real protection. |
| Storage | The Worker stores **no** photos, messages or results. One exception: when a user gives a coach answer a thumbs-down and switches on "Also send this conversation", the last 6 turns are stored in D1 **without any ID** and deleted after 90 days (01 §8.4; 03 §10.5). The app stores results and chat history locally (user can delete). |

## 9. Timeline anchors

`Day 1` = **Monday 28 September 2026**. If you start later, shift the Day numbers but **keep the fixed calendar events** (Black Friday, holiday freeze, New Year).

| Anchor | Date | Day |
|---|---|---|
| Build starts; accounts and first posts | Mon 28 Sep 2026 | 1 |
| TestFlight external beta | Sun 11 Oct 2026 | 14 |
| App Store submission | Tue 13 Oct 2026 | 16 |
| Quiet release (press release as soon as approved, no announcement) | Target Thu 15 – Fri 16 Oct 2026 | 18–19 |
| **Target public launch** | **Tue 20 Oct 2026** | 23 |
| Gate 1 — content signal | Sun 18 Oct 2026 | 21 |
| Gate 2 — views → money | Wed 11 Nov 2026 | 45 |
| Black Friday → Cyber Monday | Fri 27 – Mon 30 Nov 2026 | 61–64 |
| Holiday build freeze (last App Review submission) | Fri 18 Dec 2026 | 82 |
| Gate 3 — run-rate | Sat 26 Dec 2026 | 90 |
| New Year campaign | Sat 26 Dec 2026 – Sun 10 Jan 2027 | 90–105 |
| Gate 4 — New Year result | Fri 22 Jan 2027 | 117 |
| Clinic page and pilot form live (no PHI) | Tue 20 Oct 2026 | 23 |
| Clinic gate check (build only if it passes) | Every Monday from 2 Nov; target Fri 13 Nov 2026 | 47 |
| Clinic Edition pilots (design partners) | Mon 4 Jan 2027 (M4) | 99 |
| Clinic Edition generally available; first paid clinics | Feb 2027 (M5) | — |

**Gate pass lines** (full responses in 11-launch-plan §3):
- **G1, Sun 18 Oct:** at least 1 post above 100k views, a median of 1,500+ views per post on the best account, and 300+ waitlist signups (all platforms combined if TikTok is suppressed, 12 §0.1).
- **G2, Wed 11 Nov:** at least 6% of installs pay, at least 30% of trials convert, and at least $3 of first-year revenue per 1,000 creator views.
- **G3, Sat 26 Dec:** December revenue of $30k+, 15+ active creators, and creator installs costing $1.00 or less.
- **G4, Fri 22 Jan:** January revenue of $70k+.

**Clinic gate:** start building Clinic Edition only when (a) consumer revenue reaches **$50k over a trailing 30 days**, or (b) **5 or more clinics** have requested a pilot in writing, had a 15-minute call and accepted our BAA (14 §10.1). The plan assumes route (b) by Fri 13 Nov: build from Mon 16 Nov, ship the patient side dark in the holiday build, pilots from Mon 4 Jan, first paid clinics in February (14 §10.2). The financial model books clinic revenue from February (15 §2.2).

**Model months are calendar months:** M1 = October 2026 (the setup days 28–30 Sep are counted in M1), M2 = November … M12 = September 2027.

## 10. Repository layout

```
pillpath/
  HANDOFF.md            start here
  CLAUDE.md             rules every Claude Code session must follow
  docs/                 00–17 specifications
  prompts/              AI system prompts, JSON schema, red-flag rules, eval set spec
  content/              hooks, slideshow outlines, 30-day calendar, in-app tips, creator templates
  legal/                policy and agreement drafts (lawyer review required)
  finance/              financial model workbook + Python model
  clinic/               Clinic Edition dashboard and clinic-lane backend (created only after the clinic gate, 14 §2.11)
  ios/                  Xcode project        (created by the iOS session)
  api/                  Cloudflare Worker    (created by the backend session)
  web/                  Astro website        (created by the web session)
  tools/                content tools        (created by any session)
```

## 11. Non-negotiable rules (repeated in CLAUDE.md)

1. No dose calculation, suggestion, titration or missed-dose logic. Ever.
2. No diagnosis or treatment claims. General-wellness tracker plus education.
3. No health values in analytics events, logs, crash reports or URLs.
4. No ad/attribution SDKs. No App Tracking Transparency prompt (we don't track).
5. No invented social proof: no fake reviews, testimonials, user counts or AI "customers".
6. Drug brand names never in App Store metadata; nominative use only in content.
7. The Anthropic API key lives only in the Worker's secrets.
8. Red-flag symptoms always get the fixed escalation message (04-ai-spec.md §4), never a model-written one.
9. Every health claim in content cites its source (medication guide, label, or named guideline) and passes dietitian review before it ships.
10. Photos never leave the device except the single meal photo sent for analysis, which the Worker does not store.
11. **No PHI outside the clinic lane.** Health data is stored server-side only for patients linked to a clinic, only in the Clinic Edition lane on Google Cloud under a BAA (§13), and never reaches the Worker, RevenueCat, PostHog or Anthropic from that lane.
12. **Marketing never sells weight loss.** No weight-loss claims, scale numbers, before/after or body-check content, drug packaging, pens, pills or syringe emoji in brand or paid content; paid creator posts only on platforms whose branded-content policy allows PillPath (§12).
13. **No dark patterns in onboarding or the paywall.** No free-trial toggles, no discount at the moment of decline, no fake loaders, countdowns or user counts, no weight-loss predictions, no confirmshaming (16 §7).

## 12. Marketing and platform policy

| Item | Decision |
|---|---|
| Positioning in all marketing | A protein, meals and medication-routine companion for people on GLP-1 medications. Never a weight-loss product. |
| TikTok organic (brand accounts) | Allowed with the framing above. Since May 2024, content about using GLP-1s for weight loss is ineligible for TikTok's For You feed, so watch the For You share of views (12 §0.1) and shift the lead platform to Instagram and Facebook Reels if TikTok suppresses reach. |
| TikTok paid creator posts | **Not until the Day 1–2 policy check (08 H17) clears it.** TikTok's Branded Content Policy (new version effective 31 Aug 2026) prohibits branded content for weight-loss products or services and prescription drugs. Record the H17 result here: `H17 result: [pending]`. |
| Paid creator posts | Instagram Reels, Facebook Reels and YouTube Shorts, with platform labels and #ad (13 §9) |
| Paid ads | Apple Ads first, then Meta app campaigns using creator videos, under the payback rule (11 §6). No before/after, no weight-loss amounts, 18+ targeting, no health events sent to any ad platform. |

## 13. Clinic Edition lane (only after the clinic gate)

| Item | Decision |
|---|---|
| Where clinic data lives | A separate lane on Google Cloud under Google's BAA (14 §2). It's the only place health data is stored server-side, and only for linked patients who opted in item by item. |
| Hostname | `clinic.<domain>`, DNS-only at Cloudflare, so Cloudflare never handles clinic traffic. No new associated domain for the app. |
| App hooks | Remote config `features.clinic_enabled` (default false); universal link `/open/clinic#<code>` (the code after `#` never reaches a server log); "Have a code?" asks "Clinic code or offer code?" only when the flag is on. |
| Consumer side | Unchanged. The Worker, RevenueCat and PostHog never learn that a patient is linked to a clinic. Linked patients get Premium through a signed 7-day token (14 §2.8). No AI runs on clinic-lane data. |
