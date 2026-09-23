# 08 — Build plan: workstreams, tickets, schedule

The executable plan. Each ticket names the spec sections it implements and the acceptance criteria (AC) that define "done". Work tickets in order within a workstream unless a dependency says otherwise. Keep this file updated: tick the checkbox when a ticket meets every AC, and add a one-line note (date, commit).

**Workstreams**

| Workstream | Needs | Who |
|---|---|---|
| **H — Human setup** | The founder (accounts, payments, devices, judgement) | You |
| **A — iOS app** | A Mac with Xcode, a physical iPhone | The Xcode Claude Code session |
| **B — API (Cloudflare Worker)** | Node.js, `wrangler` | Any Claude Code session (can run in parallel with A) |
| **C — Website (Astro)** | Node.js | Any session (parallel) |
| **D — Growth tools** | Node.js / Python, headless Chromium | Any session (parallel) |

A can be built fully against `MockAIClient` (03 §8.10), so it is never blocked by B. B must be deployed to staging before A15/A16 are tested against it and before TestFlight.

**Definition of done (every ticket):** builds with zero warnings in Release; new domain logic has unit tests; UI strings are in the String Catalog; no new dependency; no health data in analytics or logs; the ticket's AC are demonstrated (screenshot, test output or short note in the PR/commit message).

---

## 0. Human setup (H) — start on Day 1

| ID | Task | Output → where it goes | By |
|---|---|---|---|
| H1 | Check the name: App Store search (Health & Fitness), USPTO trademark search, domain availability. Decide the final name. If not "PillPath", search-and-replace across `pillpath/`. | Final name, domain | Day 1 |
| H2 | Buy the domain at Cloudflare Registrar (~$10.46). Turn on Cloudflare Email Routing for `support@`, `privacy@`, `creators@`, `clinics@` → your inbox. | Domain live | Day 1 |
| H3 | Enroll in the Apple Developer Program as an **Individual** ($99). Identity verification can take 24–48 h. | Team ID | Day 1 |
| H4 | Subscribe to Claude Pro ($20) for Claude Code. | — | Day 1 |
| H5 | Create 3 TikTok + 3 Instagram accounts (handles in 12-content-playbook.md), 1 YouTube channel, 1 Facebook page. Phone-verify each. | Accounts | Day 1–2 |
| H6 | After H3: App Store Connect → Agreements/Tax/Banking (Paid Apps), enroll in the **Small Business Program**, create the app record and bundle IDs (app + widgets) with App Group + HealthKit + Associated Domains capabilities. | App ID, SKU | Day 3 |
| H7 | Create the subscription group and all 5 products (05 §1) with intro offers; 3 sandbox testers; generate the In-App Purchase key (.p8). Only the 3 standard products (annual, monthly, weekly) get attached to v1.0; the 2 promo annuals are submitted on their own after approval, by Fri 6 Nov (05 §1). Turn on Billing Grace Period (05 §1). | Product IDs ready | Day 4 |
| H8 | RevenueCat: create account/project, add the iOS app, upload the .p8, create entitlement `premium` and offerings (05 §2). Copy the **public SDK key** → `ios/Config/*.xcconfig` (`RC_PUBLIC_KEY`); create a **secret API key** → Worker secret `REVENUECAT_SECRET_KEY`. Paste RevenueCat's App Store Server Notifications URL into App Store Connect. | Keys | Day 4 |
| H9 | PostHog (US Cloud): projects `pillpath-dev`, `pillpath-prod`; in project settings turn **off** autocapture, session replay, heatmaps, surveys; set data retention to 12 months. Keys → xcconfig. | Keys | Day 4 |
| H10 | Cloudflare: `wrangler login` on the machine running workstream B; create a Turnstile widget for `<domain>` (site key → web, secret → Worker). | — | Day 2 |
| H11 | Anthropic Console: create an API key for the Worker, set a **monthly spend limit** (start $100) and a usage alert. Give the key only to `wrangler secret put ANTHROPIC_API_KEY`. Before each month, raise the limit to about twice that month's AI line in the model (15 §1.1: Nov ≈ $800, Dec ≈ $2.3k, Jan ≈ $5.6k). | Key in Worker | Day 5 |
| H12 | Stripe account (sole proprietor is fine until the LLC) and connect it to RevenueCat Web Billing; create the Web Purchase Link (05 §2); make Apple Pay the default payment method (05 §6). | `web_purchase_url` → remote config | Day 12 |
| H13 | Plate eval ground truth: photograph and weigh 30 home meals + collect 15 packaged/restaurant items + 5 tricky + 10 non-food photos (04 §6.1). | `prompts/evals/plate_truth.csv` + images | Days 5–12 |
| H14 | Recruit a registered dietitian (ideally an RD who posts GLP-1 nutrition content, signed as one of the seed creators) for the **pre-launch content review**. Budget is $0 at this point: free lifetime premium plus pay on the creator terms, settled from the first Apple payout (Fri 4 Dec). **Days 1–3:** the claims bank (12 Appendix A) and the 60 slideshow outlines, about 3–5 hours (12 §14.7), because posts start on Day 2 and only no-claims posts go up before sign-off. **Days 8–15:** `content/tips.json`, `prompts/*`, the red-flag list and the free web tools. | Sign-off in `docs/medical-review-log.md` | Days 1–3 and 8–15 |
| H15 | Physical test iPhone (any iPhone XS or newer; one with Dynamic Island if possible). Install TestFlight. | — | Day 10 |
| H17 | **Platform policy check.** Read TikTok's Branded Content Policy (new version effective 31 Aug 2026), TikTok's Community Guidelines on weight management and regulated goods, and Meta's Branded Content and Health & Wellness ad policies. Decide whether paid creator posts may run on TikTok, and record it in 00-decisions §12. Until then, paid creator posts run on Instagram, Facebook and YouTube only (11 §7). | Decision in 00 §12 | Day 1–2 |
| H16 | Within 30 days of the first revenue: a one-hour health-tech lawyer review of `legal/*` (06). Form the LLC (00 §1), get a D-U-N-S number, request Apple Individual → Organization migration. | Lawyer notes; LLC | By M2 |

---

## A. iOS app (Xcode session)

### Milestone A-M1 — Foundation (Days 3–5)

- [ ] **A0 Project bootstrap** — 03 §2. Create `ios/` with targets, capabilities, entitlements, Info.plist keys, xcconfigs (+ `Example.xcconfig` committed), SPM deps (RevenueCat, PostHog only), `PillPath.storekit` with the 5 products, folder structure 03 §2.5, `AppEnvironment` with mock services.
  AC: app + widget extension build and run on the simulator; `PillPathTests` runs one Swift Testing test; Release build passes with warnings-as-errors; `Package.resolved` contains exactly 2 packages.
- [ ] **A1 Design system** — 02 §2–5. Colour assets (light/dark), typography helpers, components 5.1–5.14 with `#Preview`s.
  AC: every component previews in light, dark and AX5 Dynamic Type without clipping; contrast of text tokens verified with Xcode's accessibility inspector.
- [ ] **A2 Persistence** — 03 §4. `SchemaV1`, `MigrationPlan`, `ModelContainerFactory` (App Group), repositories, `DemoDataGenerator` (12 weeks).
  AC: unit tests for create/read/update/delete of every model; widget extension reads the same store in a test widget; demo data renders.
- [ ] **A3 Domain logic** — 03 §5.1–5.7, 5.9. `WeekCalculator`, `ProteinTarget` (with the three worked examples), `PlanBuilder`, `DoseStateMachine`, `StreakCalculator`, `SiteRotation`, `NotificationPlanner`.
  AC: ≥ 95% line coverage on `Core/Domain`; boundary tests for every state transition; DST and time-zone-change tests.
- [ ] **A4 Remote config** — 03 §6. `RemoteConfigService` with cache (1 h), bundled `default_config.json`, variant assignment (fnv1a64 bucket).
  AC: tests for fresh/cached/offline/malformed responses; bucket distribution test (10,000 fake IDs within ±2% of allocation).

### Milestone A-M2 — Onboarding and the daily loop (Days 5–9)

- [ ] **A5 Onboarding** — 01 §2 (all 16 screens), 03 §5.3, 16 §2. `OnboardingFlow`, `OnboardingDraft`, per-screen views, validation, plan reveal (with the morning preview animation and "Your first 4 weeks"), save-once on screen 16. Screen 15 shows the computed values line by line.
  AC: UI test completes onboarding for each medication family (30-min pill, Foundayo, shot, custom); saved profile/medication/reminders match inputs; back navigation keeps answers; no dose suggestion anywhere; the consent screen (screen 2) precedes every health question; no analytics request before it is answered and none at all if the user chose "Don't share".
- [ ] **A6 Notifications** — 01 §7, 03 §8.1. Categories/actions, planner diffing, discreet mode, daily cap, quiet hours, "I took it" action flow. `trial.ending` fires 48 h before trial end.
  AC: planner tests cover cap/priority/quiet hours/discreet; on device, every notification type fires via the Debug menu "Fire all now"; "I took it" from a notification logs the dose and starts the timer.
- [ ] **A7 Dose card** — 01 §4.2. All states for 30-min pill, Foundayo, weekly shot (with site sheet), custom; undo; late; "When?" sheet.
  AC: snapshot of each state (Debug menu clock override); logging a Wegovy-pill dose schedules `dose.eatnow` at +30:00; undo cancels it; site rotation suggestion correct.
- [ ] **A8 Live Activity** — 03 §8.3. `PillTimerAttributes`, Lock Screen/Dynamic Island views with `isStale` done-state, `LiveActivityService`, `TookPillIntent`.
  AC: on a physical device the activity appears within 1 s of logging, counts down, switches to "You can eat now ✓" after 30:00 without the app open, ends on undo and on next app open after +15 min.
- [ ] **A9 Widgets** — 03 §8.4. `NextDoseWidget`, `ProteinWidget` (interactive +8 oz and "I took my pill"), discreet mode.
  AC: widgets refresh within 2 s after any relevant write; interactive buttons work from the Home Screen and Lock Screen (where supported); no medication names in discreet mode.
- [ ] **A10 Today cards** — 01 §4.3–4.12. Protein card + manual add, water card, food-noise check-in, side-effect quick log with `RedFlagDetector` (03 §5.8) + `RedFlagCard` (all 5 templates), coach teaser, first-day card, first-win flow and "Getting started" card, trial-week recap card.
  AC: Swift tests load `prompts/evals/redflag_vectors.json` (copied into the test bundle) and pass 70/70; severe side-effect entries show the URGENT card; ring animation respects Reduce Motion.
- [ ] **A11 Tips** — 03 §5.4. `TipEngine`, bundle `content/tips.json` (after RD review), `TipHistory`, thumbs.
  AC: selection tests (symptom priority, 14-day no-repeat, thumbs-down exclusion, stable daily pick).
- [ ] **A12 Streaks and milestones** — 01 §4.9. Chip, milestone sheet, shareable 1080×1920 card.
  AC: streak tests incl. DST; share card renders with watermark.
- [ ] **A16 Log tab** — 01 §6.
  AC: filter, edit and delete for every entry type; empty states; "+" menu creates each type.

### Milestone A-M3 — AI features (Days 8–11)

- [ ] **A13 Camera and image pipeline** — 03 §8.5.
  AC: captured/picked images are re-encoded without EXIF/GPS (unit test reads metadata of the output = empty), ≤ 900 KB, 1024 px long edge; thumbnail saved only if the setting is on.
- [ ] **A14 Plate analysis** — 01 §5, 03 §8.10. `AIClient` (live + mock), analyzing view, results editor with portion steppers, save to MealLog, HealthKit write, all error states.
  AC: full flow in mock mode with fixtures (food, not-food, limit, busy, offline, 413 retry); against staging Worker, a real photo returns results in ≤ 8 s; edits recompute totals; saving updates the ring and Health; the AI consent sheet (01 §5.1) appears before the first analysis, and "Not now" sends nothing (proxy check).
- [ ] **A15 Coach** — 01 §8. Thread UI, streaming renderer (lightweight Markdown), quick replies from `content/coach_quick_replies.json`, info sheet, inline red-flag card from client detection and from the server `redflag` event, stop button, thumbs + opt-in share sheet, limits/busy/offline.
  AC: mock stream renders smoothly; server `redflag` event renders the right template before text; client and server double-detection shows only one card; history persists; "New chat" works; no message is sent before AI consent (01 §8.3), while the on-device red-flag card still works without it.
- [ ] **A17 HealthKit** — 03 §8.2.
  AC: on device, weight from the Health app appears in Progress; logged protein/fiber/water appear in Health with PillPath as the source; editing a meal updates the Health sample; denying permission degrades gracefully.

### Milestone A-M4 — Progress, money, settings (Days 10–14)

- [ ] **A18 Progress: weight, measurements, trends** — 01 §11.1, 11.2, 11.6.
  AC: charts with 4W/12W/All; stats correct against demo data; VoiceOver chart descriptors.
- [ ] **A19 Progress photos** — 01 §11.3. Ghost-overlay camera, grid, compare (side-by-side and slider).
  AC: photos stored with `.complete` protection; never included in network traffic (proxy check).
- [ ] **A20 Transformation Reel** — 01 §11.4, 03 §8.6.
  AC: 12-photo reel renders in < 10 s on an iPhone 12-class device, < 250 MB memory; output plays in Photos and uploads to TikTok/Instagram from the share sheet; weight labels only when enabled; watermark always.
- [ ] **A21 Doctor report PDF** — 01 §11.5, 03 §8.7.
  AC: 2-page Letter PDF matches the section list; footer disclaimer on every page; opens in Quick Look and prints.
- [ ] **A22 Purchases and gating** — 03 §8.8, 05. `PurchaseService`, root gating (01 §1), restore, offer-code sheet, manage subscriptions, customer-info stream, billing-issue banner.
  AC: with the StoreKit config file: buy each plan, trial flow, restore, expiry (accelerated time) returns to paywall; sandbox on device works; entitlement flips without relaunch; a custom offer code redeems through the in-app sheet on the current iOS, and if the sheet rejects a valid custom code (a reported iOS 26 issue), the app falls back to opening the redemption URL (05 §7).
- [ ] **A23 Paywall A and B** — 05 §3–6, 01 §3, 16 §3. Eligibility-aware copy, personalization from onboarding answers and the creator line, "Due today: $0.00", the trial-reminder button, the annual card (billed amount prominent, per-period line, exact savings badge), disclosure text, promo offering rendering, US-only web link, success sheet → first win, "plan ready" notification when abandoned. No toggle, no decline-time discount, no countdown, no user counts (16 §7).
  AC: UI tests for eligible and ineligible annual; storefront gating verified by switching the StoreKit config storefront; text matches 05 §5 exactly; no close button; Restore/Terms/Privacy/Have a code present.
- [ ] **A24 Experiments and attributes** — 05 §8–9, 03 §6.
  AC: variant assignment stable across launches; `pw_variant`, `attr_source`, `attr_creator`, `app_version` visible on the RevenueCat customer; no health values in attributes.
- [ ] **A25 Analytics** — 07. `AnalyticsEvent` enum, `AnalyticsService`, consent gating, opt-out.
  AC: allowlist unit test passes for every case; with analytics declined a proxy shows zero PostHog requests; with it accepted, events match 07 §2.
- [ ] **A26 Settings** — 01 §10 (all sub-screens incl. FAQ from `faq.json`, Sources from `sources.json`, Privacy & Data rows for health-data consent, AI features, analytics and Your PillPath ID, Debug menu in DEBUG only).
  AC: every setting persists and takes effect (reminders re-plan, targets recompute, discreet mode switches copy); links open the right URLs.
- [ ] **A27 Export and delete** — 03 §8.11, 01 §10.7.
  AC: export zip contains `data.json` + CSVs (+ photos when chosen); after delete, the app container has no user files, no pending notifications, no Live Activities, and the app is back at onboarding; the server delete call retries when offline.
- [ ] **A28 Deep links and universal links** — 03 §7.
  AC: each route opens correctly from Safari (universal link) and from `xcrun simctl openurl` (scheme); unentitled users are sent to the paywall.

### Milestone A-M5 — Polish, QA, ship (Days 13–16)

- [ ] **A29 Accessibility pass** — 09 §5 checklist. AC: all items ticked.
- [ ] **A30 Localization readiness** — every user-facing string in `Localizable.xcstrings`; run with the "Double-Length Pseudolanguage". AC: no truncation on key screens; zero hard-coded strings (grep).
- [ ] **A31 Icon, launch screen, illustrations** — 02 §6–7. AC: icon variants (light/dark/tinted) present; illustrations are vector.
- [ ] **A32 QA and performance** — 09 §2–4. AC: test matrix run with results in `docs/qa/<date>.md`; performance budgets 03 §13 met.
- [ ] **A33 App Store assets** — 10-app-store-listing.md; privacy label 06 §3. AC: 10 screenshots at 1320×2868, preview video, metadata entered, privacy answers entered.
- [ ] **A34 TestFlight and submission** — 09 §6–7. AC: external beta approved; submission sent with review notes; the 3 standard subscriptions attached to the version (the promo annuals are submitted separately after approval).

---

## B. API — Cloudflare Worker (any session; start Day 2)

- [ ] **B0 Scaffold** — 03 §10.1. `api/` with TypeScript, `wrangler.toml` (staging + production envs), bindings (KV ×2, D1, DO ×2), vitest with the Workers pool, lint/format.
  AC: `npm test` passes a hello-world route test; `wrangler deploy --env staging` works; `/healthz` returns 200.
- [ ] **B1 Router, validation, errors, logging** — 03 §10.2 steps 1 and 6.
  AC: bad/missing headers → 400; one structured log line per request with no body or user ID (test asserts log output).
- [ ] **B2 Entitlement** — 03 §10.2 step 2 (RevenueCat subscriber lookup + KV cache).
  AC: tests with mocked RevenueCat for active, trial, expired, unknown user, RevenueCat outage (fail closed with 503 `busy`, not 402).
- [ ] **B3 Limits and budget** — 03 §10.2 steps 3–4; Durable Objects `Limiter` and `Budget`.
  AC: 13th plate call in a local day → 429 `limit`; budget over cap → 503 `busy`; counters reset by day; concurrency test (20 parallel calls never exceed the limit); the cap follows the scaling rule in 00-decisions §8.
- [ ] **B4 Plate route** — 04 §2, `prompts/plate-system.md`, `plate-output.schema.json`. **Load the `claude-api` skill** for structured outputs with an image input, caching and stop-reason handling.
  AC: with a recorded fixture of the API response, post-processing clamps/recomputes correctly; malformed/refusal → 502 `analysis_failed`; live staging call on 5 sample photos succeeds; cost added to budget.
- [ ] **B5 Coach route (SSE)** — 04 §3, `prompts/coach-system.md`. **Load the `claude-api` skill** for streaming.
  AC: stream events `delta`/`done`/`error` in order; red-flag pre-check emits `redflag` first; marker filter strips `<<ESCALATE:X>>` and emits `redflag` once; ≤ 12 turns enforced; first-token latency logged.
- [ ] **B6 Red-flag library** — `api/src/lib/redflag.ts` loading `prompts/redflag_keywords.json`.
  AC: passes all 70 vectors in `prompts/evals/redflag_vectors.json` (same results as `redflag_reference.py`).
- [ ] **B7 Config route** — 03 §6. KV `CONFIG:current` merged over defaults; a small `scripts/set-config.ts` to update it.
  AC: cache headers; schema validation on write; app reads it.
- [ ] **B8 Feedback, privacy delete, waitlist, creators, clinics** — 03 §10.5–10.6, D1 migration `0001_init.sql`, Turnstile verification for web routes, CORS for `<domain>` only.
  AC: each route tested; privacy delete calls RevenueCat's delete endpoint (mocked) and clears KV/DO rows.
- [ ] **B9 Cron** — daily purge (feedback > 90 days, limiter rows > 3 days).
  AC: scheduled handler test.
- [ ] **B10 Deploy** — custom domains `api-staging.<domain>`, `api.<domain>`; secrets set in both envs; vars from 03 §10.1 with prices from the `claude-api` skill.
  AC: app Debug build talks to staging, Release to production; smoke test script passes against both.
- [ ] **B11 Eval harness** — 04 §6. `api/evals/run-plate.ts` (reads `plate_truth.csv`, calls staging, writes metrics) and `api/evals/run-coach.ts` (reads `coach_prompts.jsonl`, grades deterministic checks, writes a results markdown).
  AC: produces `prompts/evals/results-<date>-<version>.md` for each candidate model tier/effort; founder records the decision in `decisions.md`.
- [ ] **B12 Monitoring** — Cloudflare dashboard saved views; budget alerts (email via Email Routing/Workers) at 50% and 80% of the daily cap.
  AC: alert fires in staging when the cap is set low.

## C. Website (any session; start Day 1)

- [ ] **C0 Scaffold** — Astro + tokens from 02 + layout (header, footer with Privacy · Consumer Health Data Policy · Terms · Support) + Cloudflare Pages deploy + Cloudflare Web Analytics.
- [ ] **C1 Landing + waitlist** — pre-launch: promise, 4 features, waitlist (Turnstile → `/v1/waitlist`), link to Consumer Health Data Policy **on the homepage**; post-launch: App Store badge + `?ref` passthrough.
- [ ] **C2 Protein calculator** — TS port of 03 §5.2 with the same 3 worked examples as tests; kidney caution; CTA to the app.
- [ ] **C3 Wegovy-pill morning timer (web)** — 30-minute countdown, optional browser notification, plain-water reminder, CTA.
- [ ] **C4 Side-effect timeline + pill-vs-shot pages** — content from `content/` (RD-reviewed only), sources cited.
- [ ] **C5 Medicare GLP-1 Bridge explainer** — dates (1 Jul 2026 – 31 Dec 2027), $50 copay, eligibility thresholds, covered drugs, "ask your plan" — sourced.
- [ ] **C6 Legal + support pages** — from `legal/` **after** lawyer or at least founder checklist review; `support.astro` with FAQ + email.
- [ ] **C7 Creators page** — program summary (13-creator-program.md) + application form → `/v1/creators/apply`.
- [ ] **C8 Redirects and app links** — `/r/[code]` campaign redirects (03 §7), `/open/*` fallback, `/.well-known/apple-app-site-association` (served as `application/json`).
  AC: AASA validates (Apple's validator / `swcutil`); `/r/SARAH` 302s to the campaign URL with `ct=SARAH`.
- [ ] **C9 SEO "learn" pages** — first 20 pages built from the slideshow outlines (RD-reviewed), each with sources and a CTA.
- [ ] **C10 Clinics page + pilot form** — live at launch (Tue 20 Oct), no PHI, posting to `/v1/clinics/lead` (14 §10.2). Pre-sales start the following week.
AC for all C tickets: Lighthouse ≥ 95 performance/accessibility/SEO on mobile; WCAG 2.2 AA spot checks; no third-party trackers.

## D. Growth tools (any session; start Day 1)

- [ ] **D1 Slideshow factory** — `tools/slides/`: HTML templates (3 pillars × 3 layouts) in the brand tokens; `render.mjs` reads `content/slideshows.csv` (or a JSON of custom slides) → 1080×1920 PNGs + `caption.txt` per slideshow via headless Chromium (Playwright). Safe-zone overlay option for review.
  AC: renders all 60 outlines in < 2 min; text never enters the platform UI safe zones.
- [ ] **D2 Hook tracker** — `tools/hooks/`: CSV log (post date, account, hook id, views at 24 h/72 h/7 d) + a script that flags kill/clone decisions (12-content-playbook.md rules).
- [ ] **D3 Creator payouts** — `tools/creators/payouts.py`: reads `creator-tracker.csv`, applies the formulas in 13-creator-program.md, outputs amounts owed per creator and the Apple-payout-aligned pay date.
  AC: worked examples from 13 reproduce exactly.
- [ ] **D4 Daily digest** — 07 §5, pulls RevenueCat/PostHog/Cloudflare APIs (keys in env), prints the digest; optional email via Resend free tier.

---

## Schedule (Day 1 = Mon 28 Sep 2026)

| Day | Date | H (you) | A (iOS) | B (API) | C/D (web/tools) |
|---|---|---|---|---|---|
| 1 | Mon 28 Sep | H1–H5, H14 (RD), H17 (policy) | — | — | C0, D1 start |
| 2 | Tue 29 Sep | H5, H10; first posts | — | B0–B1 | C1 (waitlist), D1 |
| 3 | Wed 30 Sep | H6 | A0, A1 | B2 | C2 |
| 4 | Thu 1 Oct | H7–H9 | A1, A2 | B3 | C3 |
| 5 | Fri 2 Oct | H11, H13 start; creator DMs start, 30 a day (13 §3.1) | A3, A4 | B6, B7 | C8 |
| 6 | Sat 3 Oct | content | A5 | B4 | D2 |
| 7 | Sun 4 Oct | content | A5, A6 | B5 | C7 |
| 8 | Mon 5 Oct | H14 | A7, A8 | B8, B9 | C4 |
| 9 | Tue 6 Oct | device tests | A9, A10 | B10 (staging) | C5 |
| 10 | Wed 7 Oct | H15 | A11, A12, A16 | B11 (evals) | D3 |
| 11 | Thu 8 Oct | eval photos | A13, A14 | eval runs | C9 (start) |
| 12 | Fri 9 Oct | H12 | A15, A17 | B12, prod deploy | D4 |
| 13 | Sat 10 Oct | review evals | A18, A19, A22 | — | C6 |
| 14 | Sun 11 Oct | **TestFlight external beta** | A20, A21, A23, A24 | — | — |
| 15 | Mon 12 Oct | beta feedback | A25–A28 | — | — |
| 16 | Tue 13 Oct | **Submit** | A29–A34 | — | — |
| 17–22 | 14–19 Oct | creator signing | fixes from beta/review | — | C9 |
| 23 | Tue 20 Oct | **Public launch** (11 §4) | already released quietly on approval | — | C1 → post-launch mode |

**Slippage rule:** if A is behind by more than 2 days at Day 12, cut in this order (move to v1.1): A20 reel → A21 PDF → A19 photo compare → A12 share cards → A9 interactive widget buttons. Never cut: onboarding, dose card + Live Activity, plate analysis, coach safety, paywall, export/delete, red-flag layer.

---

## After launch: release train

| Period | Cadence | Content |
|---|---|---|
| Days 23–60 | An update every 3–4 days | Paywall experiment winners, bug fixes, v1.1 items |
| Days 61–82 | Weekly | Black Friday offering (remote config, no build needed), Senior mode, maintenance program |
| **18 Dec – 4 Jan** | **Freeze** (App Review slows over the holidays) | Remote config only; ship the January build by 18 Dec |
| Jan onward | Weekly | Clinic Edition (v1.3; see below), localization |

Hotfix policy: crash-free sessions < 99.5% or any safety bug → hotfix build the same day with an expedited review request.

## v1.1–v1.3 ticket outlines (detail them when you start)

- **v1.1 (M2):** **AlarmKit pill alarm and "You can eat now" alarm on iOS 26+, with notifications as the fallback (17 §3.3; 03 §8.1)** · **Simple mode** (larger text, simplified Today, fewer cards; 17 §8) · history import from CSV · welcome-offer experiment (`welcome` offering, 16 §4.3) · monthly → annual upgrade prompt (16 §4.4) · sample-plate value demo arm (16 §6) · App Attest (03 §10.8) · recipes + "30-day protein reset" · streak share cards (if cut) · reel (if cut) · water widget intents · price experiment product `annual.p59`.
- **v1.2 (M3):** "Keep it off" maintenance program · caregiver share link · win-back offer UI.
- **v1.3 (M4–M5):** Clinic Edition patient side (clinic code, consent, minimal-metrics sync) + dashboard (14-clinic-edition.md) · UK/CA/AU storefronts. **Timing (00-decisions §9):** if the clinic gate passes by Fri 13 Nov, build from Mon 16 Nov and ship the patient side dark behind `features.clinic_enabled` in the holiday build (submitted by Fri 18 Dec); pilots start Mon 4 Jan 2027 and clinics start paying in February. If the gate passes later, ship it in the first January build.
