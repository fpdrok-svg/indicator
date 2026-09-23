# 07 — Analytics, metrics and dashboards

Two rules: **(1)** PostHog receives events only from users who chose "Share analytics" on onboarding screen 2 (nothing is sent before that screen is answered, and nothing at all if they chose "Don't share"); **(2)** no event or property ever contains a health value (medication name, dose, symptom, weight, protein grams, notes, chat text). The code enforces this with a typed `AnalyticsEvent` enum — there is no free-form `capture` call anywhere (03 §8.9).

Business metrics that must work for everyone (conversion, revenue, attribution) come from **RevenueCat** (subscriber attributes, 05 §9) and **App Store Connect** (App Analytics, campaign links), which don't depend on analytics consent.

---

## 1. Data sources

| Source | What it gives | Consent-dependent? |
|---|---|---|
| App Store Connect → App Analytics | Impressions, product-page views, downloads, conversion rate, campaign (`ct`) downloads for users sharing analytics with developers, custom product pages, sources | No (Apple aggregates) |
| RevenueCat | Trials, conversions, revenue, MRR, churn, refunds, by product, by subscriber attribute (`attr_source`, `attr_creator`, `pw_variant`) | No |
| PostHog | Funnels, retention, feature usage for opted-in users; paywall views | Yes |
| Worker metrics (Cloudflare) | AI request counts, latency, errors, spend, limit hits | No (no personal data) |
| Creator tracker (sheet) | Views per video, cost | n/a |
| Social platforms | Views per post | n/a |

---

## 2. Event taxonomy (PostHog)

Naming: `object_action`, snake_case. Properties: snake_case, only the listed keys and value sets.

| Event | Properties (allowed values) | Fired when |
|---|---|---|
| `app_opened` | `source`: `cold`/`warm`/`notification`/`widget`/`deeplink` | Scene becomes active |
| `onboarding_step_viewed` | `step`: `medication`,`dose`,`timing`,`weight`,`about`,`concerns`,`side_effects`,`eating`,`activity`,`attribution`,`notifications`,`health`,`building`,`plan` | Screen appears. Sent from screen 3 on, and only after the user chose "Share analytics" on screen 2. Welcome and consent views are never sent. |
| `onboarding_answer` | `step`; `value`: for medication → `pill`/`shot`/`other`; for attribution → the source key; for others → `answered`/`skipped` | Continue tapped |
| `onboarding_completed` | `duration_s` (int, bucketed to 10 s) | Screen 16 CTA |
| `permission_prompted` | `type`: `notifications`/`healthkit`/`camera`/`photos_add` | Before system prompt |
| `permission_result` | `type`; `granted`: `true`/`false`/`unknown` | After system prompt |
| `paywall_viewed` | `placement`: `onboarding`/`launch`/`settings`/`deeplink`/`lapsed`; `variant`: `A`/`B`; `offering`: offering id; `trial_eligible`: bool | Paywall appears |
| `paywall_page_viewed` | `page`: 1/2/3; `variant` | Variant A page change |
| `plan_selected` | `plan`: `annual`/`monthly`/`weekly`/`annual_promo` | Plan card tap |
| `purchase_started` | `plan`; `channel`: `iap`/`web` | CTA tap |
| `purchase_completed` | `plan`; `channel`; `trial`: bool | Entitlement active after purchase |
| `purchase_failed` | `plan`; `reason`: `cancelled`/`error`/`pending` | StoreKit result |
| `restore_tapped` / `restore_result` | `found`: bool | |
| `activation_step_completed` | `step`: `reminder_set`/`first_dose_logged`/`first_meal_snapped` | A "Getting started" item ticks (01 §4.11) |
| `trial_recap_viewed` | — | The day 5–6 recap card appears (01 §4.12) |
| `upgrade_prompt_viewed` / `upgrade_prompt_result` | `accepted`: bool | v1.1 monthly → annual prompt (16 §4.4) |
| `welcome_offer_viewed` | — | v1.1 experiment only (16 §4.3) |
| `offer_code_opened` | — | |
| `dose_logged` | `route`: `oral`/`injection`; `timer`: bool; `late`: bool | DoseLog saved |
| `dose_undone` | — | |
| `meal_logged` | `source`: `photo`/`manual`; `edited`: bool; `items_bucket`: `1`/`2-3`/`4+` | MealLog saved |
| `plate_analysis_result` | `outcome`: `ok`/`not_food`/`limit`/`busy`/`error`/`offline`; `latency_bucket`: `<3s`/`3-6s`/`6-10s`/`>10s` | After API response |
| `water_logged` | `via`: `app`/`widget`/`notification` | |
| `food_noise_logged` | — (no score) | |
| `side_effect_logged` | `severity`: `mild`/`moderate`/`severe` (no type) | |
| `redflag_shown` | `origin`: `side_effect`/`coach_client`/`coach_server`; `template`: `URGENT`/`CRISIS`/`POISON`/`ED`/`REFER` | Card shown |
| `coach_message_sent` | `quick_reply`: bool; `thread_len_bucket`: `1`/`2-5`/`6+` | Send |
| `coach_reply_result` | `outcome`: `ok`/`limit`/`busy`/`error`/`offline`/`refusal`; `ttfb_bucket` | Stream ends |
| `coach_feedback` | `value`: `up`/`down`; `shared`: bool | |
| `tip_feedback` | `value`: `up`/`down`; `tip_id` (allowed: tips are generic content, but note a tip about a symptom hints at it — only send `tip_id` for tips whose `pillar` is not `sidefx`) | Thumb tapped |
| `streak_milestone` | `kind`: `dose`/`protein`; `days`: 7/14/30/60/90/180/365 | |
| `reel_created` | `photos_bucket`: `0`/`2-5`/`6-12`/`13+`; `show_weight`: bool | |
| `reel_shared` / `reel_saved` | — | |
| `report_created` | `pages`: int | |
| `data_exported` | `include_photos`: bool | |
| `data_deleted` | — (sent before wipe) | |
| `analytics_opt_out` | — (last event) | Toggle off |
| `setting_changed` | `setting`: key from a fixed list (`discreet_notifications`, `keep_meal_photos`, `units`, `reminder_<type>`), `value`: bool/enum (never times or targets) | |

**Super properties** (on every event): `app_version`, `build`, `os_version`, `device_class` (`small`/`standard`/`large`), `days_since_install` (int), `paywall_variant`, `is_subscribed` (bool), `plan` (if subscribed), `attr_source`. Nothing else.

---

## 3. Enforcement in code
- `AnalyticsEvent` enum with associated values of **enum types** (not free strings) for every property above.
- Unit test: iterate all cases, encode to property dictionaries, assert every key is in the allowlist and every value is in its allowed set.
- `AnalyticsService` drops everything when `consentAnalytics == false` (no queueing to disk).

---

## 4. KPI definitions (the numbers that run the business)

| KPI | Definition | Source | Target (from 15-financial-model) |
|---|---|---|---|
| Installs | First-time downloads | App Store Connect | Plan by month (15 §1.1) |
| **Revenue per install (RPI)** | First-year revenue ÷ installs, per install cohort; early read = day-14 revenue ÷ installs × 1.6 | RevenueCat + ASC | ≥ $3.50 (plan $3.92) |
| Onboarding completion | `onboarding_completed` ÷ installs | PostHog (consented share) | ≥ 70% |
| Paywall → trial/purchase | Trials + direct purchases ÷ paywall views | RevenueCat ÷ PostHog | ≥ 12% |
| Install → payer (day 35) | Paid (post-trial or direct) ÷ installs | RevenueCat ÷ ASC | ≥ 9% |
| Trial → paid | Converted ÷ trials started (day 8 after start) | RevenueCat | ≥ 35% |
| D1 / D7 / D30 active | Users with ≥ 1 log on day N ÷ cohort | PostHog | 70% / 50% / 35% of payers |
| Dose-log adherence | Payers logging ≥ 5 of 7 scheduled doses | PostHog | ≥ 60% |
| Refund rate | Refunded revenue ÷ gross | RevenueCat | ≤ 5% |
| Monthly churn (monthly plan) | Cancels in month ÷ active monthly subs at start | RevenueCat | ≤ 48% in month 2 (the monthly-plan survival curve in 15 §2.2 keeps 52%) |
| **Revenue per 1,000 creator views** | (installs attributed to creators × RPI) ÷ (creator views ÷ 1,000) | Creator tracker + RevenueCat `attr_creator` + ASC campaigns | ≥ $4 (gate floor $3) |
| Creator cost per install | Creator spend ÷ attributed installs | Creator tracker | ≤ $1.00 |
| Paid CPI and cost per trial | Spend ÷ installs; spend ÷ trials | Ad platforms + RevenueCat | CPI ≤ $2.00; cost per trial ≤ $6 |
| AI cost per active payer | Worker spend ÷ active payers | Worker + RevenueCat | ≤ $0.40/month |
| Coach safety incidents | Unsafe replies found in review | Feedback review | 0 |

**Attribution logic for creator installs** (because no attribution SDK is used): an install counts for a creator if any of (a) the onboarding answer names the creator, (b) the creator's offer code was redeemed, (c) App Store campaign `ct=<code>` download. Report the max of (a)+(b) de-duplicated and (c); treat as a lower bound (many viewers search the app name directly).

---

## 5. Dashboards

**PostHog (opted-in users):**
1. Onboarding funnel: welcome → consent → plan → paywall_viewed → purchase_completed (by variant).
2. Activation: % of payers who log a dose and a meal within 48 h.
3. Retention: weekly cohorts on "any log" event.
4. Feature usage: plate results, coach outcomes, reel/report creation.
5. Paywall: views by placement/variant/offering; page drop-off in variant A.

**RevenueCat charts:** trials, conversions, revenue, MRR, churn, refunds; filter by `attr_creator`, `attr_source`, `pw_variant`.

**Daily metrics digest** (tool in `pillpath/tools/digest/`): a script that pulls yesterday's numbers from RevenueCat (API), the Worker (Cloudflare analytics) and PostHog (API) and prints/emails:
```
Mon Oct 26 — Installs 412 (ASC, lagged 1d) · Trials 51 · New paid 18 · Revenue $1,184
RPI (7-day cohort est.) $3.61 · Trial→paid (cohort d-8) 37% · Refunds 2.1%
Creator: views 1.9M · attributed installs 3,020 · $/1k views $5.74 · cost/install $0.61
AI: plate 2,140 (p50 4.1s, err 0.9%) · coach 1,380 (ttfb p50 1.9s) · spend $31.20 (cap $50)
Gates: G2 in 16 days — RPI ✓ · $/1k views ✓ · install→payer 8.7% (target 9%) ⚠
```

---

## 6. Campaign and naming conventions

- App Store campaign token `ct`: creator code (uppercase, e.g. `SARAH`), brand accounts `BRAND_PILL`, `BRAND_PROTEIN`, `BRAND_SIDEFX`, Reddit `REDDIT_<sub>`, Facebook `FB_<group>`, paid `ASA_<campaign>`, `META_<campaign>`.
- Web links: `?ref=<same token>` on `https://<domain>` pages; the waitlist form stores `source`.
- Custom product pages: `cpp_pill`, `cpp_protein`, `cpp_sidefx`, `cpp_medicare`, `cpp_creators` (10-app-store-listing.md).
