# $200 → $1,000,000 in 12 months: the exact business I would run

*Research completed 22 September 2026. The plan starts on 23 September 2026 and runs to 22 September 2027.*

> **For execution, use [`pillpath/`](../../pillpath/HANDOFF.md) (23 Sep 2026).** This document is the strategy and research record. The build spec, launch plan and financial model live in `pillpath/`, and [`pillpath/docs/00-decisions.md`](../../pillpath/docs/00-decisions.md) wins wherever the two differ. The main changes since this plan:
> - **Stack:** a native Swift/SwiftUI iPhone app (Xcode available) instead of Expo; iPhone only at launch; no Supabase or Superwall.
> - **Model:** rebuilt with calendar months (M1 = October 2026, launch Tue 20 Oct), Apple's real fiscal payout calendar, the creator program's pay terms and cash-safety rules. Base: **$1,532,281** in 12 months, passing $1M in **July 2027** ([`pillpath/docs/15`](../../pillpath/docs/15-financial-model.md)).
> - **Platform policy:** TikTok's For You feed doesn't recommend GLP-1 weight-loss content, and its Branded Content Policy (31 Aug 2026) bars paid weight-loss and prescription-drug promotion. Paid creators start on Instagram, Facebook and YouTube; marketing never sells weight loss; angle B is now "Keep your muscle on a GLP-1" ([`pillpath/docs/11`](../../pillpath/docs/11-launch-plan.md) §7).
> - **Privacy:** consent comes before any health question, analytics are opt-in, and AI features have their own consent. The server stores no AI conversations except opt-in feedback transcripts (no ID, 90 days), which replaces §9's "log AI answers".
> - **Clinic Edition:** build only after $50k of trailing-30-day revenue or 5 written pilot requests; pilots from Mon 4 Jan 2027, paid from February ([`pillpath/docs/14`](../../pillpath/docs/14-clinic-edition.md) §10).
> - **Claude Code on a budget:** Claude Pro at launch; Max plans switch on only as revenue triggers them.
> - **Competition:** the pill niche is no longer uncontested. MeAgain (a reported $400K month with a TikTok-creator playbook, $99.99/yr) and Shotsy (free core, pill countdown on iOS 26) both market pill features, and Noom and MyFitnessPal now give GLP-1 features away free. The wedge, positioning and responses are in [`pillpath/docs/17`](../../pillpath/docs/17-competitive-strategy.md); conversion tactics are in [`pillpath/docs/16`](../../pillpath/docs/16-conversion-playbook.md).

This plan comes from ten parallel research passes plus targeted checks:
- real cases that went from $0 to $1M with no audience;
- consumer-app economics;
- AI voice agents;
- niche documentation AI;
- 2026 regulatory and market events;
- costs and distribution channels;
- trader tools;
- public-records data;
- AI ad studios;
- lead-generation agencies.

Every fact has a source (Appendix B). Numbers I assumed or derived are labelled **(model)**. The spreadsheet logic is in [`model/model.py`](model/model.py) so you can change any assumption and re-run it.

---

## 0. The answer on one screen

**The business.** A paid iPhone app, later also Android and web, for people taking GLP-1 weight-loss medication.
- It is built first for the two new daily pills, the **Wegovy® pill** and **Foundayo™**, and works just as well for weekly shots.
- Working name: **PillPath** (check the name is free before you buy the domain).
- It does four jobs in under five seconds each:
  1. Times the daily pill routine.
  2. Estimates the protein on a plate from a photo.
  3. Coaches you through side effects.
  4. Turns your progress into a shareable before/after video.

**The business model.**
- **Paywall right after onboarding.** Annual **$49.99 with a 7-day free trial**, monthly **$12.99**, weekly **$5.99**.
- **US web checkout** alongside Apple in-app purchase. It currently costs 0% Apple commission.
- **Seasonal promotions:** Black Friday, then New Year.
- **From month 4, a Clinic Edition at $399 per clinic per month** for med spas, weight-loss clinics and GLP-1 telehealth brands. Their patients use the same app under the clinic's branding.

**The growth engine.**
- **Paid short-form creators.** Real GLP-1 users on TikTok and Instagram are paid per video plus a bonus per view. Money is paid out *after* the platform pays you.
- **3 brand-run educational accounts** posting 9 times a day between them.
- **Free web tools and genuinely helpful posts** in Reddit and Facebook communities. This is how the category leader reached a $1M run-rate.
- **Paid ads only once they pay back within 60 days.**

**The math (model).**
- About **418,500 installs** in 12 months.
- **9%** become paying users. That is below the 10.7% median for apps that ask for payment right after onboarding.
- Each payer brings about **$43.55** in the first year.
- Clinic Edition adds recurring revenue.
- **Cumulative revenue passes $1M in month 10 and reaches about $1.54M by month 12.**
- The plan is deliberately oversized. A **35% shortfall in installs still gives about $1.05M** within the 12 months.

**The one number that decides everything.** The plan needs about **$4 or more of first-year revenue per 1,000 creator views**, and the day-45 gate's hard floor is $3 (Gate 2 in §7). At the plan's funnel of 2 installs per 1,000 views and $3.92 per install, it comes to about $7.80. The research found that casual entertainment apps earn only $0.40–0.67 per 1,000 views, so they cannot pay for creators. High-intent health and addiction apps such as Quittr earn around $10. This is why the niche matters.

**Why this, not something else.**
1. **It is the only archetype with repeated evidence of $0 to $1M within about a year, with no audience and almost no money.** 7 of 13 documented fast cases were consumer subscription apps that asked for payment up front and grew through short-form video creators: Cal AI, Quittr, RizzGPT, Umax, Coconote, Turbo AI, Halo AI. RizzGPT started on about $100, Turbo AI on $300, Quittr on $3,000.
2. **The niche is high-intent and has a 2026 demand wave behind it:**
   - About 1 in 8 US adults are currently taking a GLP-1 (KFF).
   - The Wegovy pill passed **3 million prescriptions in about 5 months** and runs at about 172k prescriptions a week.
   - Foundayo was approved on 1 April 2026; its weekly prescriptions rose 16% in the latest week, after four straight weeks of growth.
   - Since 1 July 2026, Medicare covers these drugs for obesity at a **$50 copay**.
3. **Willingness to pay is proven.** Shotsy, a solo-built GLP-1 shot tracker, hit a **$1M run-rate in 8 months from Reddit alone** while charging just $19.99 a year. A third-party estimate now puts it near $200k a month on iPhone. The leaders were built around weekly shots (Shotsy's name says it), so the daily pill routine is the least-contested position.
4. **The timing works.** Launching in October puts **month 4 on January 2027**, the biggest weight-loss month of the year.
5. **It costs $200 to start.** Claude Code writes every line of code. Everything else runs on free tiers until revenue pays for upgrades.

**The $200.**

| Item | Cost |
|---|---|
| Apple Developer Program | $99.00 |
| Claude Pro, month 1 | $20.00 |
| .com domain | $10.46 |
| Seed payments for 3 creator videos | $60.00 |
| Claude API credit | $10.54 |
| **Total** | **$200.00** |

**The four gates** (details in §7). Each has a pass line and a pre-decided response if you miss it.
- **Day 21:** content is finding its audience.
- **Day 45:** views are turning into money.
- **Day 90:** revenue run-rate.
- **22 January:** the New Year result.

---

## 1. How I chose it

### 1.1 What actually worked: $0 → $1M in about 12 months, no audience, little capital

| Case | What it sold | How it grew early | Speed | Starting capital |
|---|---|---|---|---|
| Cal AI (May 2024) | Photo calorie counter, $29.99/yr | Paid TikTok/Instagram creators, then ads | $28k in month 1, $115k in month 2; ~$1M cumulative by ~month 4 | A ~$2k marketing test. Founders covered 6 months of costs until store payouts arrived. Acquired by MyFitnessPal. |
| Quittr (late 2024) | Quit-porn app, paywall up front, $12.99/mo or $45/yr | Creators paid $2–3 per 1,000 views: 20% up front, the rest after Apple paid | $37k in month 1, $250k/month by month 4, ~$1M cumulative by ~month 6 | $3,000 |
| RizzGPT (2023) | AI dating replies | Two $50 promos on faceless TikTok accounts | $80k/month in about 6 days | ~$100 |
| Coconote (2024) | AI lecture notes | 10–12 part-time creators, no paid ads | $1M annual run-rate in 4 months | $0 raised |
| Turbo AI (2024) | AI study notes | Founders' own TikToks, then creators at $5 per video | ~$500k/month by March 2025 | $300 to start |
| Halo AI (2025–26) | AI photo edits, $8.99/wk | 85 creators at $20 per video plus view bonuses | $300k/month in 45 days (self-reported) | $100k personal loan |
| Shotsy (2024) | GLP-1 shot tracker | Reddit | $1M run-rate at 8 months | Solo engineer |
| Chatbase, Base44 (web tools) | AI tools launched the moment a new capability arrived | Launch virality on X, LinkedIn, Reddit | ~$1M run-rate in 3 weeks to 5 months | ~$0 |

**The pattern:**
- **Short-form creators drove 7 of the 13** no-audience cases that took about 12 months or less. All 7 were consumer subscription apps that asked for payment up front.
- **Paid ads came later, never first.**
- **SEO did not start any of the fast cases.**
- **High-ticket B2B and lifetime deals** appear in none of the fast no-audience cases.

**The base rates this plan has to beat** (RevenueCat 2026, 115k apps):
- Only **4.6%** of new subscription apps reach $10k a month within two years.
- The median app makes **$72 a month** one year after launch.
- New subscription-app launches rose from about 2,000 a month (2022) to **14,700+ a month** (January 2026).

Everything in §2–§7 exists to beat those odds. The main levers are a high-intent niche, the demand wave behind it, and a creator machine run with discipline.

### 1.2 The options I scored

| Option | Best evidence for it | What kills it in 2026 | Verdict |
|---|---|---|---|
| **Consumer AI subscription app in a high-intent health niche, grown by creators** | 7 of 13 fast no-audience cases; Quittr earns ~$10 per 1,000 views | Crowded app market; a poor views-to-revenue ratio if the niche is low-intent | **Pick** |
| Outbound "we book your meetings" agency | Agencies charge $3–15k a month; cash comes in fast | $1M collected in year one needs about 51 client signings and 3–5 staff. Strict reply rates fell to 0.45% (Belkins, 2025). The fast agencies had LinkedIn audiences. | Solid for cash, but the ceiling is capped by headcount |
| High-ticket AI implementation work | $10–60k per project | Trust from zero; one person can run 2–4 builds at once; no verified solo operator at $80k+ a month | Plan B for a pure services person |
| AI ad-creative studio | Arcads began as a service and reached a $1M run-rate in 5 months as a product | Meta and TikTok now give ad generation away free; AI UGC tools sell for $1–11 a video; NY disclosure law since 9 June 2026; FTC testimonial rules; 30–50% client churn a year | A way to get first cash, not a path to $1M |
| AI receptionist or voice agent for small businesses | Missed calls are a real pain | Now bundled by the big platforms: ServiceTitan at $2.75 a call, Jobber at $29 a month, CareFunnels at $97 a month. Avoca raised at a $1B valuation. No bootstrapped case found reaching $1M in 12 months. | Avoid |
| Niche AI documentation (ABA, therapy, vet, physical therapy) | Freed went from $8M to $19M ARR | Incumbents bundle it within 12–18 months: CentralReach launched ReportDraftAI on 22 September 2026, and Headway's AI notes are free. Prices fall from $99 to $49 to free. | Avoid |
| Public-records lead data | Real buyers exist | Prices have collapsed to cents per row; do-it-yourself county scrapers appeared on GitHub in 2026; the realistic ceiling is $10–50k a month | Avoid |
| Trader tools (indicators, copiers, journals) | LuxAlgo, TradeZella | Growth depends on already having an audience. Churn is high: only 16.8% passed Topstep's evaluation in 2025. Platform shocks hit: ProjectX went exclusive on 28 February 2026. | Avoid for this goal. Your FVG indicator makes a good *free* lead magnet if you ever enter that market. |
| IEEPA tariff-refund services | $166B being refunded; deadlines start February 2027 | Only the importer or its licensed customs broker may file. Preparing refund filings for others counts as regulated "customs business" (19 CFR 111.1), with penalties up to $10k per transaction. | Legal only as software sold to brokers and lawyers; a class-action ruling could wipe out the market |
| GEO dashboards, vibe-code security scanners, ChatGPT/Claude apps | Buzz | Profound is valued at $1.8B and HubSpot sells AEO at $50 a month. Lovable ships its own pentests and auto-fix scans. ChatGPT apps can't sell subscriptions. | Traps |
| Paid education community (Skool + YouTube) | Maker School ~$217k a month; AI Automation Society Plus has 3,800+ members at $99–129 a month | You must build an audience first, and it's an info business rather than a tech business | Not what you asked for |

### 1.3 Why a consumer app beats B2B for *this* goal

Your target is a tail outcome: $1M in 12 months. B2B services have a better *median* but a capped *tail*, because revenue grows only as fast as clients and staff. Consumer subscription apps have a worse median but the fattest tail. RizzGPT, Cal AI and Quittr each went from $0 to six figures a month within about four months.

Consumer apps also:
- **Need no trust-building sales cycle** — people buy on impulse.
- **Collect annual plans up front**, so revenue lands early.
- **Let Claude Code shape the outcome directly.** Product speed and funnel experiments are code.

### 1.4 Why GLP-1, and why pills first

**Size.** About 12% of US adults are currently taking a GLP-1 (KFF 2026). GLP-1 prescribing per 100,000 adults more than quadrupled from 2021 to 2026, from 1,884 to 8,819.

**The 2026 pill wave:**
- **Wegovy pill**
  - Approved December 2025.
  - Launched early January 2026 at **$149 a month** for the starter dose.
  - **3M+ prescriptions in about 5 months.**
  - About **172k prescriptions a week** (August 2026).
- **Foundayo** (orforglipron)
  - Approved 1 April 2026.
  - $149 a month self-pay.
  - **34,219 prescriptions a week, up 16%, with four straight weeks of growth.**

**New payers.** The **Medicare GLP-1 Bridge** runs from 1 July 2026 to 31 December 2027 and covers the Wegovy pill and injection, Foundayo and Zepbound at a **$50 monthly copay**. A large group of older adults can now afford to start.

**The pill routine is a daily job, and it is the least-contested position.** The Wegovy pill must be taken on an empty stomach with at most 4 oz of plain water. You then wait **30 minutes** before eating, drinking or taking other pills, or the drug absorbs poorly. That is a real reason to open the app every morning, which matters because daily use drives retention. Weekly shot trackers only get opened once a week.

**Proven demand and pricing.**
- Shotsy reached a $1M run-rate in 8 months from Reddit alone at $19.99 a year.
- It now charges $49.99 a year for premium after raising venture money.
- It has 31k+ ratings and is estimated at about $200k a month on iPhone.

**Competition is real, and the plan wins on positioning, product magic and distribution.** Rivals include Shotsy, MeAgain, Pep, Glapp, Gila, Regimen, Dose AI, BodyBuddy, Gilly, ShotClock, Noom and WeightWatchers. Most are shot-first and free to start. Cal AI grew past free incumbents the same way — one magical feature, payment up front, creators — and MyFitnessPal ended up buying it.

### 1.5 The honest constraint: turning views into revenue

The disclosed low-intent apps earn about **$0.40–0.67 of monthly revenue per 1,000 monthly views**. At creator rates of $1–2 per 1,000 views, they lose money on every view. Quittr, a high-intent niche, earned about **$10 per 1,000 views**: one 9.9M-view video brought in $100k in 65 hours.

**This plan assumes 2 installs per 1,000 views and $3.92 of first-year revenue per install (model), which is about $7.80 per 1,000 views.**
- **$4 or more by day 45:** you are on plan.
- **$3–4:** still profitable, but you need roughly twice the creator volume for the same revenue.
- **Under $3:** the pre-decided fixes in §7.3 kick in.

---

## 2. The product: exact specification

### 2.1 Positioning and App Store listing

**Promise:** "Your GLP-1 companion: built for the new pills, great for shots."

| Field | Value |
|---|---|
| App Store name | **PillPath: GLP-1 Companion** (25 of 30 characters) |
| Subtitle | "Pill timer, protein, symptoms" (29 of 30) |
| Keywords | glp1, semaglutide, tirzepatide, orforglipron, protein, pill, dose, reminder, nausea, weight, tracker |

**Never put drug brand names in the app name, subtitle or keywords.** Apple's rules forbid other companies' trademarks in your listing. In content and on the website, name drugs as the thing they are ("for people taking the Wegovy® pill"), with no logos and no suggestion of endorsement.

**Pre-launch test.** Test three angles in the first 14 days of content. The winner becomes the App Store screenshot order.

| Angle | Message |
|---|---|
| A — pill routine | "Never ruin a dose again" |
| B — protein and muscle | "Keep the muscle, lose the fat" |
| C — side effects | "Nausea on day 2? Do this" |

### 2.2 Version 1.0 features, built in 14 days

1. **Pill timer (the daily hook).**
   - **Wegovy pill:** tap "Took my pill". A countdown appears on the lock screen as a Live Activity plus a widget: "Food, drinks and other meds at 7:04 AM". It includes an optional wake-up alarm and a gentle reminder at the 30-minute mark.
   - **Foundayo:** a same-time-every-day reminder, since it has no food or water restrictions.
   - **Shots:** weekly shot-day reminder and injection-site rotation.
   - The user enters their prescribed dose. **The app never calculates or suggests a dose** (Apple Guideline 1.4.2).
2. **Snap your plate.**
   - Take a photo of a meal. The server calls Claude's vision model and returns protein grams, fiber, estimated calories, a simple "GLP-1 plate score", and one suggestion, e.g. "+15 g protein: add Greek yogurt".
   - A daily **protein ring** fills against a target range. The range comes from published nutrition guidance for GLP-1 users and is reviewed by a registered dietitian from month 3.
3. **Side-effect coach.**
   - One-tap logging for nausea, constipation, diarrhea, reflux, fatigue, hair shedding, sulfur burps and food aversion.
   - A reviewed tip library, plus an AI "Ask" feature with strict limits:
     - no diagnosis;
     - no dosing advice;
     - red-flag symptoms (e.g. severe abdominal pain, persistent vomiting, signs of dehydration) show "contact your clinician / seek care now".
4. **Food-noise check-in.** A daily 1–10 slider. The metric only matters to GLP-1 users, few apps make it central, and its chart makes great content.
5. **Progress and the Transformation Reel.**
   - Weight (read from and written to Apple Health), body measurements, and weekly photos stored on the device by default.
   - One tap renders a 9:16 video on the phone: photo morph, weight chart and milestones, with a small "made with PillPath" watermark.
   - This is the built-in viral loop: users post their own reels.
6. **Doctor-ready PDF.** Weeks on medication, weight trend, side-effect log and how consistently doses were taken.
7. **Reminders and widgets.** Pill or shot, protein nudges, water, weekly weigh-in, refill due.

### 2.3 Onboarding (16 screens) and paywall

**The screens:**
1. Welcome.
2. Your medication. Choices: Wegovy pill, Foundayo, Zepbound, Mounjaro, Wegovy pen, Ozempic, compounded, starting soon, other.
3. Prescribed dose and start date, entered by the user.
4. What time you take it (wake-up time for the Wegovy pill).
5. Current and goal weight.
6. Height, age range and sex (optional, used for the protein range).
7. What worries you most (multi-select): muscle loss, nausea, plateaus, regain, food noise, cost.
8. Side effects so far.
9. Meals per day and usual protein sources.
10. Strength training yes/no.
11. Notification permission, with the reason explained.
12. Apple Health permission (optional), with the reason explained.
13. **Separate consent to collect consumer health data**, required by Washington's My Health My Data Act (details in §9).
14. "Building your plan…"
15. Plan reveal: protein range, pill-timer schedule, week-1 checklist.
16. Paywall.

**Paywall design:**
- **Show several screens, not one.** In Superwall's data, multi-screen paywalls convert 12.41% vs 9.07% for a single screen.
- **Annual is pre-selected** and shown as "$0.96/week".
- **Always include:** Restore Purchases, the trial terms, and "Cancel anytime in Settings" (Apple 3.1.2).
- **Send a reminder 24 hours before the trial ends.** It builds trust and cuts refunds.
- **Use only real social proof.** No invented user counts or testimonials (FTC rule, §9). Early on, use "Reviewed by a registered dietitian" once that is true.

**First A/B tests, one at a time, in Superwall:**

| Test | Variants |
|---|---|
| Trial length on the annual plan | 7 days vs 3 days. RevenueCat: trials of 4 days or less convert 25.5% vs 37.4% for 5–9 days, and 55% of 3-day-trial cancellations happen on day 0. |
| Annual price | $49.99 vs $39.99 vs $59.99 |
| Plan-reveal copy | Protein-first vs pill-first |

### 2.4 What the app never does

- **No doses.** It never calculates, suggests or changes a dose, and never gives titration advice (Apple 1.4.2).
- **No diagnosis or treatment claims.** It stays a general-wellness tracker.
- **No advertising or analytics SDKs that receive health events.** The FTC's Health Breach Notification Rule and Washington's My Health My Data Act both apply (§9).
- **No drug brand names or logos** in app metadata.
- **Nothing fake.** No fake reviews, AI "testimonials" or invented stats.

### 2.5 Roadmap

| When | Release |
|---|---|
| Month 2 | Android (same Expo codebase); web checkout; recipes and a "30-day protein reset" program; streaks |
| Month 3 | "Keep it off": a maintenance program for tapering or stopping the medication (fear of regaining weight is a big driver); Senior mode (large text, an adult child can follow along) for Medicare starters |
| Month 4–5 | **Clinic Edition**; the UK, Canada and Australia with English creators |
| Month 7 | Spanish localization (US Hispanic users, then Mexico) |
| Month 9+ | Weekly AI insights ("what's working") and a lab-results log |

---

## 3. The business model

### 3.1 Pricing and packaging

**The plans:**

| Plan | Price | Model assumption: share of payers |
|---|---|---|
| Annual, 7-day free trial | **$49.99** | 50% |
| Monthly | **$12.99** | 35% |
| Weekly, no trial | **$5.99** | 15% |

**Web checkout (US):**
- A "Subscribe on the web" button sits next to Apple's in-app purchase. Apple's US rules now allow the link.
- **Today it costs 0% Apple commission.** No link-out fee has been approved, although Apple has proposed 15% (10% on renewals, 5% for small developers). The Supreme Court agreed on 30 June 2026 to hear Apple's appeal.
- Use RevenueCat Web Billing with Stripe (2.9% + 30¢) so both kinds of purchase unlock the same subscription.
- Stripe pays out within days, whereas Apple pays about 33 days after its fiscal month ends.
- The model assumes 20% of revenue comes through web checkout. It treats the 0% as temporary: a 5% fee would cost about 1% of revenue.

**Seasonal promotions:**
- **Black Friday to Cyber Monday** (27–30 Nov 2026): annual at $29.99.
- **New Year** (26 Dec–10 Jan): annual at $39.99 plus the free "30-day protein reset".

**Win-back:** Apple offer codes and promotional offers for people whose subscription lapsed.

### 3.2 Unit economics (model; RevenueCat 2026 benchmarks in brackets)

**Revenue:**
- **Install → payer: 9%** [hard-paywall median 10.7%; top quartile 20%].
- **First-year revenue per payer: $43.55** [North America median $32, top quartile $44+]. It sits high because prices sit in the top quartile.
- **Revenue per install: $3.92** [paywall-first apps, day 60: median $3.09, top quartile $5.50].

**Costs:**
- **Fees:** Apple 15% (Small Business Program) on 80% of revenue, Stripe about 3.5% on the 20% via web, 5% refunds.
- **Acquisition:**
  - Creator-driven installs cost **$0.625** (2 installs per 1,000 views at $1.25 per 1,000 views).
  - Paid-ad installs cost **$2.00**, and you buy them only while payback is under 60 days.
- **AI per active payer: about $0.40 a month**, assuming Claude's mid-size model tier at about two photos a day.

**AI cost per meal photo** (about 1,600 image tokens + 500 prompt tokens in, 300 out):

| Model | Cost per photo | Cost per heavy user per month (60 photos) |
|---|---|---|
| Claude, smallest tier ($1/$5 per million tokens) | ~$0.0036 | $0.22 |
| Claude, mid tier ($2/$10) | ~$0.0072 | $0.43 |
| Claude, largest tier ($5/$25) | ~$0.018 | $1.08 |

Test all three on 50 real meal photos and choose the cheapest one that meets your accuracy bar. That choice is yours.

**Contribution per creator-driven install: about $3.92 × 0.87 − $0.625 − AI ≈ $2.65.** Annual plans pay back on day 0.

### 3.3 Clinic Edition: B2B, from month 4

**What the customer gets:**
- **Patient side:** patients join their clinic's program inside PillPath with a clinic code and see the clinic's logo and contact details. It is one app rather than a separate copy per clinic, which keeps you clear of Apple's 4.2.6 rule against template apps.
- **Clinic side:** a web dashboard with:
  - how consistently each patient takes doses, and weight trend;
  - side-effect flags (e.g. "vomiting 2+ days");
  - refill-due list;
  - messages to all patients;
  - exports.

**Price:**
- **$399 per month per location**, including 150 linked patients; $2 per patient per month above that.
- 30-day free pilot.
- Annual prepay gets 2 months free.

**Buyers:**
- med spas and weight-loss clinics;
- primary-care practices running cash-pay GLP-1 programs;
- small telehealth brands, reached through the white-label GLP-1 platforms that power them (e.g. Qualiphy, LegUpRx, RxP Now).

**Compliance:**
- It requires HIPAA agreements (BAAs) with clinics and with each supplier that touches patient data:
  - Anthropic's API BAA is self-serve for eligible organizations;
  - Supabase needs its Team plan at $599 a month plus a HIPAA add-on, or use Google Cloud.
- **Only flat software fees.** Never pay or take per-patient referral fees: state patient-brokering laws apply, plus the federal anti-kickback law for Medicare patients.

**Target (model):** 3 clinics in month 4, rising to about **79 paying by month 12**, about $31k a month.

---

## 4. Tech stack and build plan (all code by Claude Code)

### 4.1 Stack and cost

| Layer | Choice | Cost to start |
|---|---|---|
| App | Expo (React Native + TypeScript). EAS Build and Submit work without a Mac. Live Activity and widgets as native Swift targets. | Free: 15 iOS + 15 Android builds a month; Starter plan $19/mo if needed |
| Subscriptions | RevenueCat, including Web Billing | Free up to $2.5k monthly tracked revenue, then 1% |
| Paywall tests | Superwall | Free up to $10k/mo of paywall revenue, then 1% |
| Backend | Supabase (auth, Postgres, storage) | Free: 500 MB, 50k monthly users. Pro $25 |
| AI proxy | Cloudflare Worker that calls the Claude API (the key never ships in the app), with per-user rate limits | Free: 100k requests a day |
| Web | Cloudflare Pages for the landing page, free tools, SEO pages and web checkout | Free, and commercial use is allowed (unlike Vercel's free Hobby plan) |
| Email | Resend | Free: 3,000 emails a month |
| Analytics | PostHog, with **no health details in events** | Free: 1M events a month |
| Attribution | Apple's AdAttributionKit/SKAN, a "Who told you about us?" onboarding question, one offer code per creator, and web links with a referral tag | Free |
| Clinic Edition (month 4+) | A setup that can sign HIPAA agreements: Supabase Team + HIPAA add-on, or Google Cloud (Cloud Run + Firestore) | $599+/mo, bought once revenue passes $80k/mo |

### 4.2 How to run Claude Code

**Plan upgrades:**
- **Month 1:** Claude Pro ($20).
- **Month 2:** Max 5x ($100), at the first ~$1k of revenue.
- **Month 3:** Max 20x ($200), once you run several sessions in parallel.
- Weekly usage caps have applied since August 2025. As of 14 September 2026 they sit 25% above the pre-promotion level.

**One repository, four folders:** `app/`, `worker/`, `web/`, `tools/`.

**Write a `CLAUDE.md` with the hard rules:**
- no dose logic;
- no health data in analytics;
- no fabricated social proof;
- the test commands to run.

**Run parallel sessions:** one each for the app, backend, web, and growth tools.

**The growth tools Claude Code builds, in week 1:**
1. **Slideshow factory.** HTML templates rendered to 1080×1920 PNGs with a headless browser. You give it a topic and it produces 6–8 slides plus a caption and hashtags. A person reviews and posts by hand; TikTok bans automated posting.
2. **Hook bank.** Every hook with its view results; hooks get killed or cloned automatically.
3. **Creator tracker.** Deals, videos, views, payouts owed, and the payout date tied to Apple's payment calendar.
4. **Daily metrics digest.** Installs → trials → payers by source, and revenue per 1,000 views.

### 4.3 The 14-day build (days 4–17)

| Day | Build |
|---|---|
| 4 | Expo scaffold, navigation, design system; Supabase schema; RevenueCat and Superwall wired up |
| 5 | The 16-screen onboarding and plan generation |
| 6 | Paywall, subscription access, restore purchases; sandbox purchase tests |
| 7 | Today screen, pill timer, notifications, widget and Live Activity |
| 8 | Snap-your-plate: camera → Worker → Claude vision → structured protein/fiber data; protein ring |
| 9 | Side-effect log, tip library, AI Ask with guardrails and red-flag routing |
| 10 | Weight, Apple Health, photos stored on the device, doctor PDF |
| 11 | Transformation Reel rendered on the phone |
| 12 | Settings, consent screens, privacy policy and health-data policy, **in-app account deletion** (Apple requires it) |
| 13 | QA pass; analytics events; crash reporting |
| 14 | TestFlight beta for 20–50 waitlist users |
| 15–16 | Fixes; screenshots and preview video; metadata; **submit to the App Store** |
| 17–20 | App Review, usually 24–48 hours; **launch on approval** |

---

## 5. The distribution machine

### 5.1 Brand-run educational accounts (from day 2)

**The accounts.** Three TikTok accounts, mirrored as three native Instagram accounts, plus one YouTube Shorts channel and one Facebook page:
1. **Pill routines:** Wegovy pill and Foundayo tips, pill vs shot, the morning routine.
2. **Protein on GLP-1:** small high-protein meals, "what to eat when nothing sounds good".
3. **Side-effect fixes:** week-by-week timelines taken from the drug labels and trial data.

**Honesty rules:**
- **The accounts are openly branded** (e.g. "PillPath • GLP-1 pill tips") and never pose as independent patients. TikTok allows multiple accounts "but not to deceive".
- **Posting is done by hand**, because TikTok bans automation.
- **Instagram posts are native, not reposts.** Since 30 April 2026, Instagram has dropped accounts that mostly repost from its recommendations.

**Formats:**
- 6-slide carousels: hook, 4 value slides, then the app screen with a call to action.
- 12–20-second screen recordings with voice-over ("Snap lunch → 38 g protein").
- Replies to comments.

**Cadence:**
- **3 posts a day per TikTok account** (about 270 a month), plus the same content natively on Instagram and Shorts.
- A virtual assistant takes over production in month 2 using the slideshow factory.

**The rule:** any hook that gets under 1,000 views after 3 tries is dropped. Hooks that pass 50,000 get 5 variations the next day.

### 5.2 The creator program (the main engine)

**Who.**
- **Real GLP-1 users** posting about their journey:
  - 2k–100k followers;
  - posting at least twice a week;
  - 3% or better engagement.
- **Where to find them:**
  - TikTok and Instagram hashtags: #wegovypill, #foundayo, #glp1journey, #zepbound, #mounjarojourney, #glp1community;
  - SideShift or JoinBrands, once there's revenue.

**Volume.** DM 30 creators a day. Targets for active creators (model): **8 in month 2, 20 in month 3, 35 from month 4.**

**The launch offer (months 1–2):**
- **Base pay:** free lifetime premium, plus **$20 per posted video** with a minimum of 4 a month.
- **View bonus:** $1 per 1,000 views above 5,000, capped at $250 per video.
- **Commission:** 25% on web subscriptions bought through their link or code.
- **Payment timing:** paid **within 5 days of Apple's payout** for that month, or weekly out of web revenue. This is how Quittr grew on $3,000.

**From month 3:**
- The top 20% move to monthly retainers ($300–1,200) with a guaranteed number of views, around $2–3 per 1,000.
- Pay 20% up front and the rest after the platform pays.

**Rules written into a one-page agreement:**
- A #ad or "Paid partnership" label on every post (FTC Endorsement Guides).
- Creators describe only their own real experience: no promised results, no medical advice.
- **No before/after images in *paid* ads.** Meta's and TikTok's weight-loss ad policies ban them.
- 90 days of rights to reuse their videos as ads.

**The DM:**
> "Hi [name] — I loved your [specific video]. I'm building PillPath, a free-to-try app for people on the Wegovy pill/Foundayo/shots: pill timer, protein-from-a-photo, side-effect tips. Would you try it free for a week? If you like it, we pay $20 per video plus view bonuses, and you get 25% of web subscriptions from your code. No script — only your honest take."

**Tracking:**
- One Apple offer code per creator.
- One web referral link per creator.
- A "Who told you about us?" question in onboarding.
- Weekly screenshots of view counts.

**The target:** creator installs cost **no more than $1.00**; at the plan's 2 installs per 1,000 views that works out to about $0.625.

### 5.3 Reddit and Facebook groups (how Shotsy grew)

- **Be useful first.** Answer questions in r/Semaglutide, r/Zepbound, r/Mounjaro, r/Ozempic and r/tirzepatidecompound, plus any pill-specific subreddits. **Read and follow each subreddit's rules.**
- **Say you're the developer.** Share the **free** web tools and ask for feedback; never post fake reviews or pose as a user.
- **Facebook groups reach the older users starting on Medicare.** Ask admins for permission before sharing the free tools, and offer a free-month code for each group.

### 5.4 Free web tools and SEO

**The tools (Cloudflare Pages, free, built on days 1–3):**
- Protein-target calculator.
- Wegovy-pill morning timer, as a web version.
- Side-effect timeline by medication, from label data.
- Pill-vs-shot comparison.
- A plain-English explainer of the Medicare GLP-1 Bridge (eligibility thresholds, $50 copay).

**The pages.** One page for each medication × topic (e.g. "Foundayo nausea: what helps"):
- each cites its sources and is reviewed by the dietitian;
- the goal is long-tail search traffic and being cited in AI answers.

**Timing:** these compound from month 3 onward.

### 5.5 App Store optimization

- **Metadata** as in §2.1.
- **Screenshots** in the order of the winning angle, plus a 20-second preview video.
- **Ratings:** ask for a rating right after a positive moment, e.g. hitting the protein ring or a 4-week streak. Never offer rewards for reviews.

### 5.6 Paid ads (month 4+, only when they pay back)

**Start:**
- Apple Ads (formerly Apple Search Ads) on exact generic terms (glp1 tracker, semaglutide app, protein tracker).
- Then Meta app campaigns using creators' videos, with no before/after images.
- **No health events sent to ad platforms**; measure through Apple's SKAN/AdAttributionKit only.

**Scale rule:** keep spending only while **cost per trial is $6 or less and at least 30% of trials convert** (roughly 60-day payback). Stop any campaign that misses this for 7 days.

### 5.7 How Clinic Edition is sold (month 4+)

**Sending setup** (about $105 a month, from the cost research):
- 10 inboxes through Zapmail: $39.
- Smartlead: $39.
- Outscraper for Google Maps data: about $15.
- Reoon email verification: $11.90.

**Volume:**
- Warm the inboxes up for 2–4 weeks.
- Send 15–30 emails per inbox per day, about 6,000 a month.
- Never send from the product's own domain.
- Owner-led healthcare businesses reply to about 0.56–0.60% of cold emails under a strict count (Belkins).

**The email:**
> "Your GLP-1 patients get a branded app (pill timer, protein, side-effect flags to your staff) in 48 hours — free for 30 days."

**Other channels:**
- partner deals with white-label GLP-1 telehealth platforms at 20% revenue share;
- direct LinkedIn messages, sent by hand.

**Who sells:** you close the deals. From month 5, a commission-only appointment setter books demos for **$75 per demo that actually happens**.

---

## 6. The $200 and the reinvestment ladder

### 6.1 Day 1

| Item | $ |
|---|---:|
| Apple Developer Program, 1 year (enroll as an individual today; see the note below) | 99.00 |
| Claude Pro, month 1 | 20.00 |
| .com domain at Cloudflare (at cost; buy before 1 November, when the price rises to about $11.15) | 10.46 |
| Seed payments for 3 creator videos at $20 each | 60.00 |
| Claude API credit (vision and chat for beta and launch) | 10.54 |
| **Total** | **200.00** |

**Free until revenue:** Expo EAS, Supabase, Cloudflare Workers and Pages, RevenueCat, Superwall, PostHog, Resend, and the social accounts.

**Company note:**
- **Form an LLC with the first revenue**, in your home state if that's cheap. Otherwise New Mexico ($50, no annual report) plus a registered agent. You may still have to register in your home state.
- **Then ask Apple to move the account from Individual to Organization.** Apple asks apps in highly regulated fields such as healthcare to come from a legal entity, and moving early removes that review risk.
- **An EIN is free.**

### 6.2 What you add, and when

| Trigger | Add |
|---|---|
| First ~$1k revenue (weeks 4–6) | Claude Max 5x ($100/mo); LLC, EIN and business bank account; Google Play ($25, one-time) |
| $5k/month | Supabase Pro ($25); content assistant, part-time (~$400/mo); creator budget of 15–25% of revenue |
| $20k/month | Claude Max 20x ($200); registered-dietitian reviewer (~$300/mo); creator manager (~$1,000/mo); optionally SideShift ($299/mo) |
| $50k/month | Support assistant (~$600/mo); Apple Ads test (~$3k/mo); Meta tests |
| $80k/month | Clinic Edition's HIPAA-ready setup; cold-email setup (§5.7); commission-only appointment setter |
| $150k/month | Spanish; UK, Canada and Australia creators; a second app on the same platform |

---

## 7. Month-by-month plan, targets and gates

### 7.1 The first 30 days

| Days | What happens |
|---|---|
| **1** | Buy the domain. Enroll in Apple Developer. Subscribe to Claude Pro. Create the TikTok, Instagram, YouTube and Facebook accounts. Write `CLAUDE.md`. |
| **1–3** | Claude Code builds the landing page with a waitlist and the 3 free web tools, plus the slideshow factory and hook bank. **Post your first 9 slideshows on day 2.** |
| **2–21** | 9 TikTok posts a day across the 3 accounts, testing angles A/B/C (§2.1). Reply to every comment. Answer 10 Reddit or Facebook questions a day. |
| **4–17** | The 14-day build (§4.3). TestFlight on day 14. Submit on day 16. |
| **15–21** | DM 30 creators a day. Sign the 3 seed creators ($60) and 10+ more on revenue-deferred terms. |
| **18–21** | **Launch.** Email the waitlist a 14-day extended-trial code. Post a launch thread on Reddit where the rules allow, as the developer. |
| **21** | **Gate 1** (§7.3) |
| **22–30** | Paywall test #1 (trial length). Daily metrics digest. Ship an app update every 3–4 days. First revenue lands. |

### 7.2 The 12-month plan (model output)

| Month | Installs | Creator-driven installs | Creator views needed | Active creators | Paying users | App revenue | Clinics | Clinic revenue | Month revenue | Cumulative revenue |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M1 Sep23–Oct22 | 1,500 | 0 | 0.0M | 0 | 127 | $4,088 | 0 | $0 | $4,088 | **$4,088** |
| M2 Oct23–Nov22 | 7,000 | 3,000 | 1.5M | 8 | 689 | $19,509 | 0 | $0 | $19,509 | **$23,597** |
| M3 Nov23–Dec22 | 16,000 | 10,000 | 5.0M | 20 | 1,895 | $45,906 | 0 | $0 | $45,906 | **$69,503** |
| M4 Dec23–Jan22 | 34,000 | 21,000 | 10.5M | 35 | 4,408 | $98,832 | 3 | $1,197 | $100,029 | **$169,531** |
| M5 Jan23–Feb22 | 38,000 | 21,700 | 10.8M | 36 | 6,827 | $117,624 | 8 | $3,156 | $120,780 | **$290,312** |
| M6 Feb23–Mar22 | 40,000 | 21,400 | 10.7M | 36 | 9,184 | $129,829 | 15 | $5,854 | $135,683 | **$425,995** |
| M7 Mar23–Apr22 | 42,000 | 21,600 | 10.8M | 36 | 11,562 | $140,996 | 23 | $9,270 | $150,266 | **$576,261** |
| M8 Apr23–May22 | 44,000 | 21,300 | 10.7M | 36 | 13,989 | $151,545 | 33 | $12,982 | $164,527 | **$740,788** |
| M9 May23–Jun22 | 46,000 | 21,000 | 10.5M | 35 | 16,477 | $161,681 | 44 | $17,380 | $179,061 | **$919,849** |
| M10 Jun23–Jul22 | 48,000 | 20,800 | 10.4M | 35 | 19,035 | $171,522 | 54 | $21,647 | $193,169 | **$1,113,018** |
| M11 Jul23–Aug22 | 50,000 | 21,100 | 10.6M | 35 | 21,668 | $181,151 | 67 | $26,583 | $207,734 | **$1,320,752** |
| M12 Aug23–Sep22 | 52,000 | 21,000 | 10.5M | 35 | 24,378 | $190,600 | 79 | $31,372 | $221,972 | **$1,542,724** |

**Where the installs come from, month 12:**
- creators, about 21k;
- paid ads, 12k;
- search and App Store, 8k;
- brand-run accounts, 6k;
- Reddit and Facebook, 3k;
- clinic patients, 2k.

**Profit and loss (model):**

| Month | Revenue | Apple, Stripe and refund fees | Creators and ads | People and tools | AI and servers | Cumulative profit |
|---|---:|---:|---:|---:|---:|---:|
| M1 | $4,088 | $519 | $0 | $30 | $51 | $3,488 |
| M2 | $19,509 | $2,478 | $1,875 | $450 | $276 | $17,919 |
| M3 | $45,906 | $5,830 | $6,250 | $1,600 | $758 | $49,386 |
| M4 | $100,029 | $12,594 | $19,125 | $3,500 | $1,763 | $112,433 |
| M5 | $120,780 | $15,049 | $23,562 | $5,200 | $2,731 | $186,672 |
| M6 | $135,683 | $16,693 | $25,375 | $6,500 | $3,674 | $270,114 |
| M7 | $150,266 | $18,231 | $27,500 | $7,500 | $4,625 | $362,524 |
| M8 | $164,527 | $19,701 | $29,312 | $8,500 | $5,596 | $463,942 |
| M9 | $179,061 | $21,142 | $31,125 | $9,500 | $6,591 | $574,646 |
| M10 | $193,169 | $22,541 | $33,000 | $10,500 | $7,614 | $694,159 |
| M11 | $207,734 | $23,937 | $35,188 | $11,500 | $8,667 | $822,602 |
| M12 | $221,972 | $25,304 | $37,125 | $12,500 | $9,751 | $959,894 |

**Cash timing.** Apple pays about 33 days after the end of each of its fiscal months, so the App Store share of any month's revenue arrives 5–9 weeks later.
- Creator pay is deferred until those payouts arrive.
- Web checkout (Stripe) pays out within days.
- In the plan, cash actually received passes $1M around month 11.

**What each month is about:**

| Month | Focus |
|---|---|
| M1 | Build, launch, reach Gate 1 |
| M2 | Android, web checkout, 8 creators, first paywall wins |
| M3 | Black Friday (27–30 Nov). Build a bank of **300 January slideshows** and pre-book creators for 26 Dec–15 Jan. **Ship the January build by about 18 Dec** to avoid slow holiday reviews. |
| M4 | **New Year push.** Every hand on content. Start Apple Ads and Meta ads under the payback rule. 3 clinic pilots. |
| M5–M6 | Clinic Edition generally available; "Keep it off" maintenance program; UK, Canada and Australia |
| M7–M9 | Spanish; summer push; upgrade retainers for the top creators |
| M10–M12 | Cross $1M. Pre-sell annual renewals with a loyalty price, since the first annual renewals land in month 13. Launch app #2 on the same platform if the numbers justify it. |

### 7.3 Gates: pass lines and pre-decided responses

| Gate | Pass line | If you miss it |
|---|---|---|
| **G1 – Day 21: content finds its audience** | At least 1 post above 100k views; median of 1,500+ views per post on the best account; 300+ waitlist signups | Spend 10 more days on new hooks, concentrating on the best angle. If you still miss by day 31, switch niche (§11). |
| **G2 – Day 45: views become money** | At least 6% of installs pay (target 9%); at least 30% of trials convert; **at least $3 per 1,000 creator views** (target $4+) | A 10-day paywall sprint: three tests covering trial length, price, and plan-reveal copy. After the sprint, **$2–3 per 1,000 views** → one more sprint on onboarding and creator formats; **under $2** → reposition around protein for *all* GLP-1 users, or switch niche. |
| **G3 – Day 90 (end of M3)** | M3 revenue of $30k+ (plan: $46k); 15+ active creators; creator installs costing $1.00 or less | **Under $20k:** keep PillPath running and start app #2 with the same machine. **$20–30k:** fix the weakest funnel step before scaling. |
| **G4 – 22 January (end of M4)** | M4 revenue of $70k+ (plan: $100k) | **$70k or more:** stay the course and open Clinic Edition. **$35–70k:** double the creators and pause paid ads. **Under $35k:** launch the backup niche while keeping PillPath. |

### 7.4 Sensitivity (model)

| Scenario | Revenue over 12 months | Month-12 revenue | Cumulative profit |
|---|---:|---:|---:|
| **Plan** | **$1,542,724** | $221,972 | $959,894 |
| Installs 35% below plan | $1,048,075 | $155,262 | $640,602 |
| 6% of installs pay (not 9%) | $1,071,630 | $158,439 | $565,994 |
| Installs 25% below plan *and* 7% pay | $953,856 | $142,555 | $534,878 |
| Half the installs | $836,083 | $126,672 | $503,762 |
| Upside: installs +40%, 11% pay | $2,547,725 | $357,510 | $1,692,439 |

---

## 8. Team: no hired coders, ever

| When | Role | Cost |
|---|---|---|
| M1 | You: product, content, creator deals. Claude Code writes all the code. | — |
| M2 | Content assistant, part-time (runs the slideshow factory and posts by hand) | ~$400/mo |
| M3 | Creator manager, part-time, with a bonus tied to installs | ~$1,000/mo |
| M3 | Registered-dietitian reviewer, about 5 hours a month (accuracy and credibility) | ~$300/mo |
| M4 | Support assistant; a second content assistant | ~$1,000/mo |
| M5 | Commission-only appointment setter for Clinic Edition; you close | $75 per demo held |

---

## 9. Legal and compliance checklist

This is not legal advice. Book a one-hour review with a health-tech lawyer once revenue passes $20k a month.

**Apple:**
- **1.4.1:** health information must be accurate and cite its sources.
- **1.4.2:** no dosage calculators.
- **5.1.1:** a privacy policy, health-data consent, and account deletion inside the app.
- **Apple Health data** may not be used for advertising.
- **3.1.1 / 3.1.2:** in-app purchase plus clear subscription terms; the US external purchase link is allowed.
- **2.3.7 / 5.2:** no third-party trademarks in the app's name or keywords.
- **4.3 (tightened 9 June 2026):** don't publish near-duplicate apps.
- **5.1.1(ix):** highly regulated fields should publish from a legal entity. Move to an Organization account once the LLC exists.

**FTC:**
- **Health Breach Notification Rule** (amended July 2024). It explicitly covers health apps. Sharing health data with an ad platform without authorization **counts as a breach**; GoodRx and Easy Healthcare were both penalized for this.
- **Endorsement Guides:** creator disclosures, and only genuine use.
- **Consumer Reviews & Testimonials Rule:** no fake or AI-generated reviews or testimonials.
- **Weight-loss claims** need proof, so don't promise results.
- **Subscription rules** (ROSCA and state automatic-renewal laws): clear terms, clear consent, and easy online cancellation for web subscriptions.

**State health-data laws:**
- **Washington's My Health My Data Act** requires *separate* opt-in consent to collect or share consumer health data, plus a published health-data policy.
- It lets consumers sue directly, and class actions are already targeting advertising SDKs inside apps.
- Nevada and Connecticut have similar rules.

**FDA:** stay a general-wellness and tracking tool: no diagnosis, treatment decisions or dosing.

**AI safety:**
- The system prompt enforces the "never" list.
- Red-flag symptoms are always sent to "contact your clinician / seek care".
- Log AI answers and review a sample weekly.

**Trademarks:** name drugs only as what they are ("for people taking the Wegovy® pill"). No logos, no implied endorsement.

**Web sales tax:** use Stripe Tax, or a merchant of record for web sales (Paddle or Lemon Squeezy, about 5% + 50¢), before you cross state sales thresholds.

**Clinic Edition (HIPAA):**
- Sign BAAs with each clinic and each supplier.
- Run a risk assessment using the free HHS/ONC SRA tool.
- Keep no patient health information in push notifications or emails.
- Keep audit logs and require MFA everywhere.

---

## 10. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Too few views turn into revenue (the killer) | Gate 2 at day 45; high-intent formats (pill how-tos, "week 2 on Foundayo"); creators who are genuinely on the pills |
| Crowded category (Shotsy, MeAgain, Pep, Noom, WeightWatchers, MyFitnessPal/Cal AI) | Pill-first positioning; the Transformation Reel loop; ship every 3–4 days with Claude Code; category exclusivity for your top creators |
| App Review rejection (health or regulated field) | No dose logic; sources in the app; Organization account; submit early; for the January build, use expedited review only if needed |
| Reach swings on TikTok (new US owners retrained the algorithm in 2026) | Instagram, Shorts, Facebook groups, Reddit, SEO and Apple Ads all run alongside, so no single channel exceeds about 50% of installs |
| Creator fraud or bot views | Pay per video plus verified views; check views-to-installs by offer code; kill deals with poor view-to-install ratios |
| Cash gap from Apple's payment lag | Deferred creator pay; web checkout; annual plans; no paid ads before month 4 |
| Health misinformation or liability | Dietitian review; source every claim; guardrails; weekly review of AI answers |
| Apple starts charging a link-out fee | Already modeled: at 5% it costs about 1% of revenue |
| Seasonality after January | A spring push ahead of summer, the maintenance-program launch, and new-market launches |
| Competitors copy you | Brand, creator relationships and the clinic channel compound; features alone don't |

---

## 11. Backup plan (decided now, so a miss never costs more than 10 days)

If Gate 1 fails twice, or Gate 2 and Gate 3 both fail, run a 10-day content test for two backup niches, using the same Gate 1 criteria. Build whichever wins.

- **B: HRT/menopause companion.**
  - **Why:** the FDA removed the boxed warnings from menopausal hormone therapy (announced November 2025, new labels February 2026). HRT prescriptions rose 26% among women aged 45–54 between July 2025 and February 2026.
  - **Cost:** it reuses about 70% of the code: medication log, symptoms, coach and reports.
- **C: Quit sports betting.**
  - **Why:** the audience is young men, and outlets such as STAT and NPR now call sports betting a public-health crisis. There are many small blocker and streak apps but no Quittr-scale brand.
  - **Cost:** this needs new blocking code using Apple's Screen Time API, which requires Apple to grant the Family Controls permission. Keep 1-800-GAMBLER and crisis resources visible in the app.

PillPath keeps running either way: it's an asset.

---

## 12. The daily rhythm

| Time | Block |
|---|---|
| 06:30–08:30 | Content: 9 slideshows through the factory; post the first batch |
| 08:30–12:30 | Build with Claude Code: one meaningful feature or experiment a day |
| 12:30–13:30 | Creators: 30 DMs, deals, contracts |
| 13:30–16:30 | Build, test, release (a release every 3–4 days) |
| 16:30–17:30 | Metrics: installs → trials → payers by source, and revenue per 1,000 views |
| 18:00–20:00 | Second content batch; Reddit and Facebook replies |

**Weekly:**
- **Monday:** growth review and kill/scale decisions.
- **Wednesday:** release.
- **Friday:** creator payouts and new contracts.

---

## Appendix A: How to use the model

```bash
python3 research/1m-plan/model/model.py
```

Edit the constants at the top of `model.py`:
- `TARGET` (installs per month)
- `PAY` (conversion to payer)
- `PRICES`
- `MIX` (plan mix)
- the retention curves
- `CPI_*` (cost per install)
- `CLINICS_NEW`

The script prints the plan, the profit and loss, and the sensitivity scenarios above.

---

## Appendix B: Sources

**How reliable this is.** Research ran on 22 September 2026. Some vendor pages could not be fetched directly and were read through search extracts or a secondary service. **Company revenue figures are mostly founder-reported**, and app revenue "estimates" (e.g. Shotsy's ~$200k/mo) come from third-party app-intelligence sites. Treat them as directional.

**Base rates and case studies**
- RevenueCat, State of Subscription Apps 2026 — https://www.revenuecat.com/state-of-subscription-apps ; summary — https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026
- Adapty, State of In-App Subscriptions 2026 — https://adapty.io/state-of-in-app-subscriptions/
- Superwall, multi-page paywalls (May 2026) — https://superwall.com/blog/new-postmulti-page-onboarding-paywalls-convert-37-better-than-single-page-heres-why
- Cal AI — CNBC (6 Sep 2025) https://www.cnbc.com/2025/09/06/cal-ai-how-a-teenage-ceo-built-a-fast-growing-calorie-tracking-app.html ; TechCrunch (2 Mar 2026) https://techcrunch.com/2026/03/02/myfitnesspal-has-acquired-cal-ai-the-viral-calorie-app-built-by-teens/
- Quittr — https://startupspells.com/p/porn-addiction-app-quittr-250k-mrr-4-months ; https://nymag.com/intelligencer/article/porn-addiction-app-quittr-alex-slater-connor-mclaren.html
- Blake Anderson apps — Forbes (7 Oct 2024) https://www.forbes.com/sites/josipamajic/2024/10/07/hacking-the-app-store-gen-zs-15m-arr-bootstrapped-success-story/
- Turbo AI — https://finance.yahoo.com/news/20-old-dropouts-built-ai-192500155.html
- Coconote — https://x.com/zackhargett/status/2034302405643551137
- Chatbase — https://www.indiehackers.com/post/tech/from-viral-side-project-to-a-5m-yr-b2b-ai-platform-TpbhTVyp1sjBk0uzo4tR
- Base44 — https://techcrunch.com/2025/06/18/six-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash
- Sprout / Glam Up creator economics — https://www.betterlaunch.co/playbooks/episodes/nicole-glamup-sprout
- Whop Content Rewards CPMs — https://findclout.com/blog/whop-content-rewards ; SideShift — https://sideshift.app/

**GLP-1 market**
- GLP-1 statistics compilation (prescribing per 100,000 adults, 2021–2026) — https://pabau.com/blog/glp-1-statistics/
- KFF poll, 1 in 8 adults currently taking a GLP-1 — https://www.kff.org/public-opinion/poll-1-in-8-adults-say-they-are-currently-taking-a-glp-1-drug-for-weight-loss-diabetes-or-another-condition-even-as-half-say-the-drugs-are-difficult-to-afford/
- Wegovy pill passes 3M prescriptions — https://www.prnewswire.com/news-releases/wegovy-pill-prescriptions-surpass-3-million-1-filled-roughly-every-5-seconds-bringing-glp-1-therapy-to-people-with-obesity-previously-untreated-while-novo-nordisk-unveils-new-data-at-ada-2026-302793337.html
- Weekly prescriptions for the Wegovy pill (~172k) and Foundayo (34,219) — https://hlth.com/insights/news/eli-lilly-s-foundayo-prescriptions-rise-as-novo-nordisk-s-wegovy-pill-maintains-lead ; https://uk.finance.yahoo.com/news/novo-nordisks-wegovy-pill-maintains-120500232.html
- Wegovy pill approval and $149 starter dose — https://www.fiercepharma.com/pharma/novo-nordisk-wins-fda-approval-wegovy-pill-introducing-first-oral-glp-1-option-obesity ; https://www.cnn.com/2026/01/05/health/wegovy-pill-weight-loss
- How to take the Wegovy pill — https://www.wegovy.com/obesity/starting-wegovy/starting-wegovy-pill.html ; https://www.goodrx.com/wegovy/wegovy-pill-form
- Foundayo approval (1 Apr 2026) — https://investor.lilly.com/news-releases/news-release-details/fda-approves-lillys-foundayotm-orforglipron-only-glp-1-pill ; pricing — https://www.goodrx.com/foundayo
- Medicare GLP-1 Bridge — https://www.kff.org/medicare/what-to-know-about-the-balance-model-for-glp-1s-in-medicare-and-medicaid/ ; https://www.medicarerights.org/medicare-watch/2026/06/04/glp-1-weight-loss-drug-demonstration-begins-july-2026
- Shotsy traction — https://www.businessinsider.com/startup-shotsy-raises-funding-glp1-shot-tracking-app-2025-2 ; revenue estimate — https://trendapps.dev/app/ios/6499510249/ ; price — https://glp3planner.com/resources/shotsy-alternatives
- Competitor comparisons — https://meagain.com/best-glp-1-tracker-apps ; https://shotsyapp.com/best-glp-1-tracker-apps/ ; https://gila.coach/learn/best-glp1-tracking-apps-compared-2026
- White-label GLP-1 telehealth platforms — https://qualiphy.me/products/ ; https://leguprx.com/white-label-weight-loss-program ; https://www.rxpnow.com/
- HRT label change and prescription growth (backup niche B) — https://www.fda.gov/news-events/press-announcements/hhs-advances-womens-health-removes-misleading-fda-warnings-hormone-replacement-therapy ; https://www.emarketer.com/content/hormone-therapy-prescriptions-climb-safety-label-changes-drive-women-s-health-demand
- Sports betting harm (backup niche C) — https://www.statnews.com/2025/11/11/sports-betting-apps-public-health-crisis/ ; https://www.npr.org/2026/02/14/nx-s1-5648263/the-rising-cost-of-online-betting-addiction-among-young-people

**Platforms, fees and tooling**
- Apple App Review Guidelines — https://developer.apple.com/app-store/review/guidelines/ ; the 9 Jun 2026 changes — https://appcompliance.io/blog/apple-2026-app-review-guideline-changes/
- Apple payment dates — https://www.revenuecat.com/blog/growth/apple-fiscal-calendar-year-payment-dates
- Epic v. Apple: Ninth Circuit (11 Dec 2025) — https://law.justia.com/cases/federal/appellate-courts/ca9/25-2935/25-2935-2025-12-11.html ; Supreme Court review (30 Jun 2026) — https://ipwatchdog.com/2026/06/30/high-court-grants-cert-in-apples-challenge-to-ninth-circuit-contempt-ruling-in-app-store-dispute/ ; Apple's proposed fee — https://www.eweek.com/news/apple-external-purchase-fee-developers/ ; no rate set yet — https://www.macobserver.com/news/app-store-link-out-commission-rate-not-set-us/
- Google Play 2026 fees — https://www.coda.co/blog/epic-v-google-policy-update-2026/
- Expo EAS limits — https://newly.app/guides/eas-build ; RevenueCat and Superwall tiers — https://www.strataigize.com/insights/revenuecat-alternatives/
- Apple Foundation Models on Private Cloud Compute — https://www.apple.com/newsroom/2026/06/apple-aids-app-development-with-new-intelligence-frameworks-and-advanced-tools/
- TikTok US joint venture — https://www.cnn.com/2026/01/22/tech/tiktok-us-deal-closes ; TikTok integrity rules — https://www.tiktok.com/community-guidelines/en/integrity-authenticity ; Instagram originality update — https://mwm.ai/articles/instagram-algorithm-update-in-april-2026-prioritizes-original-content
- Claude plans — https://claude.com/pricing ; Max — https://support.claude.com/en/articles/11049741-what-is-the-max-plan ; 2026 limit changes — https://devops.com/claude-codes-temporary-usage-boost-expires-tonight-heres-what-actually-changes/
- Claude API pricing — https://platform.claude.com/docs/en/about-claude/pricing ; BAA and data retention — https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- Cloudflare .com price — https://domainoffer.net/tld/com/cloudflare ; Workers pricing — https://developers.cloudflare.com/workers/platform/pricing/
- Supabase pricing — https://supabase.com/pricing ; HIPAA responsibilities — https://supabase.com/docs/guides/deployment/shared-responsibility-model
- Stripe — https://stripe.com/pricing ; Resend — https://resend.com/pricing ; PostHog — https://posthog.com/
- LLC fees — https://www.registryfee.com/guides/cheapest-states-to-form-an-llc
- Cold-email setup for Clinic Edition — https://zapmail.ai/ ; https://www.smartlead.ai/pricing ; https://belkins.io/blog/cold-email-response-rates ; https://instantly.ai/cold-email-benchmark-report-2026

**Legal**
- FTC Health Breach Notification Rule — https://www.ftc.gov/business-guidance/blog/2024/04/updated-ftc-health-breach-notification-rule-puts-new-provisions-place-protect-users-health-apps
- Washington My Health My Data Act — https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy ; https://iapp.org/resources/article/washington-my-health-my-data-act-overview
- FTC rule on fake reviews and testimonials — https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials

**Rejected options (evidence for §1.2)**
- AI receptionists — https://www.servicetitan.com/features/pro/contact-center/voice-agents ; https://help.getjobber.com/hc/en-us/articles/25315927533847-Receptionist-powered-by-Jobber-AI ; https://fortune.com/2026/04/27/avoca-ai-agents-missed-calls-hvac-plumbing-roofing-kleiner-perkins-chen-shrivastava-braswell/ ; https://www.carefunnels.com/ai-voice/
- Documentation AI — https://www.prnewswire.com/news-releases/centralreach-launches-reportdraftai-to-cut-the-manual-work-behind-aba-reports-302885090.html ; https://medcitynews.com/2025/09/headway-ehr-ai/ ; https://sacra.com/research/freed-at-19m-arr/
- AI ad studio — https://getlatka.com/blog/arcads-revenue-ceo ; https://www.mediapost.com/publications/article/416925/q2-meta-boosts-ad-revenue-tries-to-assure-invest.html ; https://www.cooley.com/news/insight/2026/2026-01-29-new-york-enacts-synthetic-performer-disclosure-law-for-advertisements-including-those-using-generative-ai
- Lead-generation agencies — https://fuelfinance.me/case-studies/coldiq-case-study ; https://saleshive.com/blog/pay-per-meeting-models-best-practices-deals
- Trader tools — https://www.topstep.com/our-program ; https://www.financemagnates.com/forex/prop-firms-report-futures-prop-tech-provider-projectx-to-end-its-third-party-service-offering/ ; https://www.tradingview.com/support/solutions/43000549951-vendor-requirements/
- Public-records data — https://www.tracerfy.com/leads/pre-foreclosure/ ; https://github.com/sailakshmi01/tx-motivated-seller-leads
- IEEPA refunds — https://www.cbp.gov/trade/programs-administration/trade-remedies/ieepa-duty-refunds ; https://www.law.cornell.edu/cfr/text/19/111.1 ; https://www.hklaw.com/en/insights/publications/2026/06/ieepa-tariff-refund-update-government-appeals
- GEO, vibe-code security and ChatGPT apps — https://siliconangle.com/2026/09/15/profound-raises-180m-to-boost-brands-visibility-in-ai-services/ ; https://ppc.land/hubspot-launches-aeo-tool-as-organic-traffic-drops-27-for-its-customers/ ; https://x.com/Lovable/status/2036495427105857716 ; https://runtimewire.com/article/openai-is-building-subscription-sharing-for-ai-apps
- Skool education communities — https://www.skoolfiles.com/blog/maker-school-nick-saraev-skool ; https://aifunnelinsider.com/ai-automation-society-plus-skool-review/
