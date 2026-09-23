# 16 — Conversion playbook: getting people to pay (effectively and honestly)

How PillPath turns installs into paying subscribers. Every tactic below has published evidence behind it and passes three tests:
- it's allowed by App Review as enforced in 2026;
- it's legal under FTC and state subscription and dark-pattern rules;
- it's true.

Where a popular tactic fails one of those tests, §7 says so and says what we do instead.

- **Follows** [`00-decisions.md`](00-decisions.md). Screen behaviour lives in [`01`](01-product-spec.md) §2–§3; paywall build details in [`05`](05-monetization.md); events in [`07`](07-analytics.md); tickets in [`08`](08-build-plan.md).
- **Why it matters:** install → payer is the second most powerful number in the model after creator installs per 1,000 views. Each 1.5 points of conversion is worth about $250k of 12-month revenue (15 §5.1: 7.5% → $1.28M, 9% → $1.53M, 10.5% → $1.78M). The Base plan assumes 9%, below the 10.7% hard-paywall median, so everything here is upside to the plan.

---

## 1. What the evidence says (2025–2026 data)

| Finding | Number | Source | What we do |
|---|---|---|---|
| Hard paywalls convert far better than freemium | Median day-35 download → paid: **10.7% vs 2.1%**. RPI at day 60: **$3.09 vs $0.38**. | RevenueCat *State of Subscription Apps 2026* | Hard paywall after onboarding (00 §5) |
| Almost every trial starts in the first session | **90%** of trial starts happen on Day 0 | Adapty *State of In-App Subscriptions 2026* | The onboarding paywall is the one that matters; make it excellent |
| The first session also decides cancellations | **55%** of 3-day-trial cancellations happen on Day 0 | RevenueCat 2026 | A guided "first win" right after purchase (§4.1) |
| Multi-page paywalls beat single-page | **12.41% vs 9.07%** conversion (+37%), 40M+ paywall opens, Feb–May 2026 | Superwall | Variant A (3 pages) is the default (05 §3) |
| Referencing the user's own goals lifts conversion | **+10–15%** | Superwall | Page 1 is built from their answers (§3.1) |
| An honest trial timeline with a reminder lifts trial starts | **+23%** trial sign-ups; push opt-in rose from 6% to 74% | Blinkist case (Growth.Design; Purchasely) | Timeline plus a day-5 reminder (§3.2) |
| Pre-selecting the annual plan | **69%** annual selection vs 28% when monthly is the default | Adapty 2026 | Annual pre-selected (05 §3) |
| Showing the annual price as a per-period equivalent | Annual selection **+28–34%** (monthly equivalent) | Adapty 2026 | Secondary line; test monthly vs weekly equivalent (§6) |
| Paywall after a value moment | **2.1×** higher trial-start rates than an immediate paywall | Adapty 2026 via RocketShip HQ | A value moment inside onboarding: the plan and the morning preview (§2.3) |
| Structured onboarding before the paywall | Gating the paywall behind short, valuable onboarding lifts trial starts **2–3×** | Adapty / Airbridge summaries | 16-screen onboarding that builds a real plan (01 §2) |
| In-app purchase beats web checkout on conversion | **1.60% vs 1.10%**; in-app LTV $40.10 vs $35.80 | Adapty, June 2026 | IAP is the primary button; web is the secondary link, with Apple Pay as the default (05 §6) |
| Weekly plans convert best, and weekly + trial has the highest 12-month LTV | Weekly converts **1.7–7.4×** better than annual; weekly + trial LTV **$49.27** | Adapty 2026 | Keep weekly as the third plan; test weekly with a 3-day trial (§6) |
| Toggle paywalls get rejected | Systematic Guideline 3.1.2 rejections since **January 2026** | Adapty; RevenueCat; Superwall | Never use a free-trial toggle (§7) |
| Discounts right after a "no" get rejected | Guideline 5.6 ("manipulative") and 3.1.2 rejections in 2026. Superwall reports Apple allows one post-cancel offer, but no repeated nagging. | Superwall; developer reports | Nothing at the moment of decline in v1.0. One later-session offer is tested in v1.1 (§4.3). |

These are cross-category medians and case studies, not promises. PillPath's own A/B tests (§6) decide.

---

## 2. Onboarding: build intent, then show real value

### 2.1 The psychology, applied honestly

| Principle | How it works | Where it lives |
|---|---|---|
| **Investment** | People value what they helped build. Eleven short questions about *their* medication, routine and worries make the plan theirs. | 01 screens 3–12 |
| **Personalization you can see** | Every later screen reflects their answers: their pill time, their protein range, their top concern. | 01 screens 15–16; paywall page 1 |
| **Progress (goal-gradient)** | A progress bar across screens 2–14 moves users toward the finish. | 01 §2 global rules |
| **Permission priming** | Explain the benefit before the system prompt: "Never miss a dose — or a meal window". | 01 screens 13–14 |
| **Trust first** | Consent comes on screen 2 in plain words: "Your health data stays on your iPhone." For this audience that's a selling point, not friction. | 01 screen 2 |
| **A visible payoff** | The "building your plan" screen shows the real outputs being computed (§2.2), then the plan itself (§2.3). | 01 screens 15–16 |

### 2.2 The "building your plan" screen, done honestly

The loading screen that says it's curating a plan, as many apps use, works because showing work being done raises perceived value (the "labor illusion"). The problem is apps that compute nothing. **PillPath's plan is real**:
- the protein range comes from the user's adjusted body weight (03 §5.2);
- the routine comes from their wake time and their medication's label rule;
- the tips are picked for their concerns, side effects and week;
- the water target comes from their inputs.

So screen 15 shows those actual results as each line completes:

> Setting your protein range… **95–125 g a day** ✓
> Timing your pill routine… **pill 6:30 AM → eat from 7:00 AM** ✓
> Picking tips for week 3… **3 tips for nausea** ✓

- About 3.5–4 seconds in total.
- **No fake progress percentages, no invented "analyzing 10,000 data points".** Every line states something that was computed.
- Reduce Motion shows the finished list at once.

### 2.3 The value moment before the paywall

Screen 16 ("Your plan") is the value moment. It shows:
1. **Protein:** their range and the per-meal amount, plus the kidney caution.
2. **Routine, with a morning preview:** a short looping animation of the Lock Screen countdown. For example, "7:00 AM · You can eat now ✓" for 30-minute pill users, "Shot day: Sunday 9:00 AM" for shots, or the daily time for Foundayo™. This is the product's signature moment, shown before any payment.
3. **Your first 4 weeks,** built from their concern and medication:
   - Week 1: "Lock in your {pill|shot} routine";
   - Week 2: "Hit your protein range 4 days out of 7";
   - Week 3: "Spot your side-effect patterns";
   - Week 4: "Your first progress reel and a doctor-ready report".

   **No weight-loss predictions or goal dates, ever** (§7).
4. **This week's focus:** 3 items from `content/tips.json`, and water.

Primary button: **Start my plan** → the paywall.

---

## 3. The paywall (variant A default; 05 §3)

### 3.1 Page 1 — "Your plan is ready" (personalized)

- **Title:** "Your {Wegovy® pill} plan for week {n} is ready". The medication is shown with ® / ™ on first use; for "Other", say "GLP-1".
- **Chips built from their answers:** their top concern, "{95–125} g protein", and "Pill {6:30} → eat {7:00}" (or their shot day).
- **Four benefit rows**, ordered so their top concern comes first:
  - "Pill timer and 'you can eat now' alerts"
  - "Protein from a photo in seconds"
  - "Side-effect help, day or night"
  - "Progress reel and doctor-ready report"
- **Creator line** (only if `attr_creator` is set): "{Creator name} sent you: use code {CODE} for 14 days free →". It opens the offer-code sheet (05 §7). It uses their own code and makes no claims.

### 3.2 Page 2 — "How your free week works" (only if trial-eligible)

**Timeline (the Blinkist pattern):**
- **Today:** "Full access to everything"
- **Day 5:** "We'll remind you that your trial ends in 2 days"
- **Day 7:** "{$49.99}/year starts on {date}. Cancel anytime before then in Settings."

**Other elements:**
- **"Due today: $0.00"** line. It's accurate for a trial and tells anxious buyers they won't be charged today.
- **If notifications are off:** a button, "Turn on the trial reminder", that asks for permission. It's a plain button, not a toggle (§7).
- **Caption:** "Cancel anytime in Settings → [your name] → Subscriptions."

### 3.3 Page 3 — Plans

| Card | Main line (most prominent) | Secondary line | Badge |
|---|---|---|---|
| **Annual (pre-selected)** | **$49.99/year** | "7 days free · just {$4.17}/month" (test: "{$0.96}/week", §6) | "Best value · Save 68%" (vs 12 × $12.99 = $155.88; exact math) |
| Monthly | **$12.99/month** | — | — |
| Weekly | **$5.99/week** | — | — |

- **The billed amount is always the most prominent price** (Guideline 3.1.2). The per-period equivalent is smaller.
- All prices come from StoreKit's localized strings.
- **Button:** "Start my free week" when trial-eligible, otherwise "Subscribe".
  - Under it: "Due today: $0.00", then the exact disclosure (05 §5).
  - Links: Restore · Terms · Privacy · Have a code?
  - US storefront only: "Subscribe on the web".
- **Social proof:** only what's true (§3.5).

### 3.4 The web option (US)

- "Subscribe on the web" stays a **secondary** text link, because in-app purchase converts about 45% better (Adapty 2026).
- Make **Apple Pay** the default payment method on the RevenueCat Web Billing checkout (05 §6).
- Web saves the 15% Apple commission, but that's only worth it when the buyer would pay either way.

### 3.5 Social proof rules (FTC Endorsement Guides; Consumer Reviews and Testimonials Rule)

| Allowed | Not allowed |
|---|---|
| The App Store rating and count, once they're **≥ 4.6 with ≥ 50 ratings**, pulled live or updated each release | Invented counts ("Join 100,000 users") before they're true, rounded up, or counting installs as "users" |
| "Content reviewed by {name}, RD", once it's true (01 §10.9) | Implying medical endorsement |
| Quotes from real users, with written permission, about **routine, protein or ease** ("I finally stopped guessing when I can have coffee") | Weight-loss results in testimonials; AI-written or composite quotes; paying for positive reviews |
| "Based on the 2025 joint nutrition advisory" (the source of the protein range) | "Clinically proven" or "doctor recommended" |

---

## 4. After the paywall

### 4.1 If they buy: the first-session "first win" (Day 0)

55% of 3-day-trial cancellations happen on Day 0. So the success sheet ("You're in. Let's do week {n}.") leads straight into **one guided action**, then Today:

| Medication | First action | Second prompt (a card on Today) |
|---|---|---|
| 30-minute pill (Wegovy pill, Rybelsus) | "Set tomorrow's pill reminder" (shows their time; one tap to confirm) | "Snap your next meal to see its protein" |
| Foundayo | "Pick your daily pill time" (confirm) | Same |
| Weekly shot | "Log your last shot so we can track your site rotation" | Same |
| Starting soon | "Save your start date" | "Read: your first week on {medication}" |

Then a **3-item "Getting started" card** on Today: set reminder ✓, log first dose, snap first meal. It stays until done or dismissed, and each step fires `activation_step_completed` (07).

### 4.2 During the trial (Days 1–7)

- **The daily loop does the selling:** the pill reminder, the Live Activity, "you can eat now", and the afternoon protein nudge (01 §7). Most of these don't depend on AI, so they work even if AI is busy.
- **Day 5, 48 hours before the trial ends:** the `trial.ending` notification.
  - Copy: "Your free week ends on {Wed, Oct 28}. You'll be charged {$49.99} for a year unless you cancel in Settings."
  - It's honest and matches the paywall timeline (01 §7).
- **Day 5–6: an in-app "Your first week" recap card** built from their real data:
  - "{6} doses logged on time";
  - "{4} days in your protein range";
  - "Your first reel is ready";
  - plus the renewal date and price.

  It's shown once. It reminds people of real value just before the charge, and nothing in it is invented.

### 4.3 If they don't buy

| When | What | Status |
|---|---|---|
| Leave the paywall | **Nothing immediate.** No discount at the moment of "no" (§7). | v1.0 |
| +24 hours | One local notification: "Your plan is ready. Pick up where you left off — week {n} is set up." (01 §7 `paywall.planready`) | v1.0 |
| Every later launch | The paywall at the regular price. Seasonal promotions apply in their real windows (Black Friday, New Year; 00 §5). | v1.0 |
| Third launch or later, at least 48 hours after onboarding, **once per install** | **Welcome-offer test (v1.1):** `annual.p39` at $39.99/year with the trial. Real terms, price-locked, a real 48-hour expiry, never shown right after a decline. Half of users are held out. | v1.1 experiment (§6, #8) |
| Lapsed subscribers (≥ 14 days) | The `winback` offering plus Apple's win-back offers (05 §1) | v1.0 |

### 4.4 Keep and grow payers

- **Billing grace period on** in App Store Connect (05 §1). It recovers failed renewals without cutting access.
- **Monthly → annual upgrade**, shown once in-app after a monthly subscriber's 2nd renewal: "Switch to annual: $49.99/year instead of $155.88 at monthly prices." StoreKit handles the change at the next renewal, and the "Not now" button is equally prominent.
- **Annual renewal pre-sell** in August–September 2027 (11 §8.3).
- **Easy cancellation** through Apple's manage-subscriptions sheet, with no interstitial or retention maze. That's required in spirit by Apple 5.6 and state auto-renewal laws, and it keeps refunds and complaints down.

---

## 5. Metrics for the funnel (07)

| Step | Metric | Plan / target |
|---|---|---|
| Install → onboarding completed | `onboarding_completed` ÷ installs | ≥ 70% |
| Paywall → trial or purchase | trials + direct purchases ÷ paywall views (RevenueCat ÷ PostHog) | ≥ 12% |
| Trial → paid | RevenueCat, day 8 | ≥ 35% |
| **Install → payer (day 35)** | RevenueCat ÷ App Store Connect | **9% plan**; 10.7% is the hard-paywall median |
| Day-0 activation | at least 1 `activation_step_completed` ÷ new trials | ≥ 80% |
| Refunds | RevenueCat | ≤ 5% |

**Where a drop points:**
- **Low onboarding completion:** find the screen with the biggest drop-off (`onboarding_step_viewed`).
- **Low paywall → trial:** test page 1 personalization, then the trial terms.
- **Low trial → paid:** check Day-0 activation and the day-5 recap.

---

## 6. Experiment roadmap

One test at a time, assigned on device and measured in RevenueCat by `pw_variant` (05 §8). The table's "Needs" column is the sample each arm needs to detect the change reliably (two-sided 5%, 80% power, baseline ~10% conversion per paywall view): about **3,800 per arm for a 20% relative lift** and about **15,000 per arm for a 10% lift**. November traffic (about 4,600 paywall views) can only detect big swings, so run the big levers first.

| # | Test | Arms | Start | Why | Needs |
|---|---|---|---|---|---|
| 1 | Paywall layout | A (3 pages) vs B (1 page) | Launch | Superwall +37% for multi-page | 3,800/arm |
| 2 | Trial length | 7 days vs 3 days | After #1 | Trial-start and cash trade-off | 3,800/arm |
| 3 | Per-period display | "$4.17/month" vs "$0.96/week" under $49.99/year | December | Adapty +28–34% annual selection | 3,800/arm |
| 4 | Annual price | $49.99 vs $59.99 (`annual.p59`) | January (volume) | MeAgain charges $99.99/yr | 15,000/arm |
| 5 | Plan set | current vs a weekly plan with a 3-day trial | February | Weekly + trial has the highest LTV (Adapty) | 15,000/arm |
| 6 | Commitment step | none vs "I'm ready to start" (a hold-to-confirm micro-commitment) on screen 16 | February | Commitment and consistency | 15,000/arm |
| 7 | Value demo | morning preview only vs + one sample plate analysis (a pre-computed demo plate, no AI call) | March | Value-moment effect (2.1×) | 3,800/arm |
| 8 | Welcome offer (v1.1) | no offer vs a single later-session `annual.p39` offer (§4.3) | December (after Black Friday) | Recovers non-converters | Holdout 50%; judge on 30-day revenue per install, not conversion |
| 9 | Onboarding length | 16 screens vs a 10-screen version (drops eating and activity) | April | Adapty: 3–5 questions can beat longer; health apps often gain from more | 15,000/arm |

**Decision rule:** ship the winner only when the primary metric improves by at least the size the test was designed for, with 95% confidence, and the guardrails aren't worse by more than 10%.
- **Primary metric:** paid conversions per install at day 14.
- **Guardrails:** refunds, trial → paid, and day-30 retention.
- **Early read:** trial starts per paywall view.

Log every result in `docs/experiments-log.md`.

---

## 7. What we never do (and what we do instead)

| Tactic | Why not | Instead |
|---|---|---|
| **Free-trial toggle** ("Enable free trial" switch) | Rejected under Guideline 3.1.2 since January 2026 | Trial terms shown plainly on the annual card and the timeline |
| **A discount the moment someone closes the paywall or cancels the purchase sheet** | Rejected under Guideline 5.6 ("manipulative") and 3.1.2; it also teaches users to say no | Nothing at decline. One later-session welcome offer is tested in v1.1 (§4.3). |
| **A fake "curating your plan" loader** that computes nothing, or fake percentages | Deceptive (FTC Act §5); users notice | A real plan, with its real outputs shown (§2.2) |
| **Fake urgency:** countdown timers, "only today", "3 spots left" | FTC and state dark-pattern enforcement; Apple 3.1.2 and 5.6 | Real promotion end dates only (Black Friday and New Year) |
| **Weight-loss predictions** ("You'll reach 180 lb by March") | A weight-loss claim needing substantiation (FTC); a medical prediction (Apple 1.4.1); against platform policy (00 §12) | Non-weight milestones: routine, protein days, reel, report (§2.3) |
| **Fake social proof** | FTC Consumer Reviews and Testimonials Rule; Apple 5.6 | §3.5 |
| **Confirmshaming** ("No thanks, I don't care about my health") | Dark pattern; FTC | Neutral "Not now" |
| **Hiding the price, renewal terms or restore** | Apple 3.1.2; ROSCA and state auto-renewal laws | The exact disclosure under the button (05 §5) |
| **Retention mazes before cancellation** | Apple 5.6; state click-to-cancel laws | One tap to Apple's manage sheet |
| **Pre-checked add-ons, or hard-to-find close controls on non-paywall screens** | Dark patterns | None |
| **Notifications used for promotions** without an explicit opt-in | Guideline 4.5.4 | Promotions show only on the paywall and in content |

---

## 8. Build checklist (maps to 08 tickets)

- [ ] Screen 15 shows computed values line by line (A5).
- [ ] Screen 16 has the morning preview and "Your first 4 weeks" (A5).
- [ ] Paywall page 1 personalization and the creator line (A23).
- [ ] Page 2 timeline with "Due today $0.00" and the reminder button (A23).
- [ ] Page 3 annual card: billed amount prominent, per-period line, "Best value · Save 68%" (A23).
- [ ] `trial.ending` moved to 48 hours before trial end (A6).
- [ ] First-win flow and the "Getting started" card (A10, A22).
- [ ] Day 5–6 "Your first week" recap card (A10).
- [ ] Billing grace period on (H7).
- [ ] Apple Pay default on web checkout (H12).
- [ ] Events: `activation_step_completed`, `trial_recap_viewed`, `upgrade_prompt_viewed` / `upgrade_prompt_result` (A25; 07).
- [ ] v1.1: welcome-offer experiment, monthly → annual upgrade prompt, sample-plate demo arm.

---

## Sources

- RevenueCat, *State of Subscription Apps 2026*: https://www.revenuecat.com/state-of-subscription-apps ; summary: https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026
- Adapty, *State of In-App Subscriptions 2026*: https://adapty.io/state-of-in-app-subscriptions/ ; high-performing paywall 2026: https://adapty.io/blog/high-performing-paywall-2026/ ; app-to-web one year in: https://adapty.io/blog/app-to-web-paywalls-ios-one-year-data/ ; toggle rejections: https://adapty.io/blog/your-toggle-paywall-is-about-to-get-rejected/
- Superwall, multi-page paywalls (May 2026): https://superwall.com/blog/new-postmulti-page-onboarding-paywalls-convert-37-better-than-single-page-heres-why ; Apple rules confirmed: https://superwall.com/blog/external-checkout-a-b-testing-and-trial-toggles-confirmed-apples-rules-for-ios ; transaction-abandon case study: https://superwall.com/blog/17-revenue-boost-with-transaction-abandon-paywalls-a-case-study/
- RevenueCat, "R.I.P. toggle paywall": https://www.revenuecat.com/blog/growth/rip-toggle-paywall
- Blinkist trial timeline: https://growth.design/case-studies/trial-paywall-challenge ; https://www.purchasely.com/blog/blinkist-paywall-transformation-revolutionizes-app-user-engagement
- RocketShip HQ on the Adapty 2026 benchmarks: https://www.rocketshiphq.com/adapty-subscription-app-benchmark-2025-summary/ ; https://www.rocketshiphq.com/paywall-optimization-fitness-apps/
- Guideline 5.6 discussion of post-decline discounts: https://x.com/seraleev/status/2042371117361352793
- Apple App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/

Several vendor pages were read through search summaries because the research environment blocked them. Treat the numbers as directional, and let PillPath's own tests decide.
