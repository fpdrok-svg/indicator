# 15 — Financial model

The 12-month model behind the plan: what it assumes, what it produces, how the cash works, and how to run the business with it week to week.

- **Files:** all in [`pillpath/finance/`](../finance/).
  - `PillPath_Financial_Model.xlsx` has 14 sheets and 2,729 live formulas, with zero errors after a full recalculation.
  - `model.py` is the reference engine. It computes the same logic in Python, and the workbook is checked against it on every rebuild.
  - `build_workbook.py` regenerates the workbook, recalculates it and fills the Scenarios and Sensitivity sheets. It stops if the workbook and `model.py` disagree by more than $1.
  - `snapshot.json` holds the values behind those two sheets.
- **Months are calendar months:** M1 = October 2026 (launch Tue 20 Oct), M12 = September 2027 (00-decisions §9).
- **Revenue** means what customers paid for subscriptions (after refunds) plus Clinic Edition fees. It's the number the $1M target refers to (§9.1).
- This is a planning model, not financial, tax or legal advice. Replace every assumption with actuals as soon as you have two weeks of data (§10).

---

## 1. The answer (Base scenario)

| Output | Base |
|---|---:|
| **12-month revenue (Oct 2026 – Sep 2027)** | **$1,532,281** |
| **Month cumulative revenue passes $1M** | **July 2027 (M10)** |
| Month-12 revenue (September 2027) | $217,600 (≈ $2.6M a year run-rate) |
| 12-month net revenue (after Apple, card and RevenueCat fees) | $1,331,631 |
| 12-month operating profit | $720,579 (47% margin) |
| Lowest month-end cash | $291 (October 2026) |
| Cash at the end of September 2027 | $606,354 |
| + Apple proceeds earned but not yet paid (arrive Oct–Dec 2027) | $141,881 |
| − Creator pay owed but not yet paid | $27,456 |
| Total installs | 427,574 |
| New paying users | 38,396 |
| Active paying users at month 12 | 24,796 |
| Active clinics at month 12 | 67 |
| Revenue per install, first year | $3.92 |
| Revenue per 1,000 creator views, first year | $7.84 |
| Creator cost per install | $0.72 |

### 1.1 Month by month (Base)

All figures in dollars unless stated. Totals may differ by $1 from rounding.

| Line | Oct-26 | Nov-26 | Dec-26 | Jan-27 | Feb-27 | Mar-27 | Apr-27 | May-27 | Jun-27 | Jul-27 | Aug-27 | Sep-27 | 12 months |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Creator videos | 9 | 60 | 132 | 216 | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 240 | 2,337 |
| Creator views (thousands) | 90 | 1,500 | 5,016 | 10,800 | 12,000 | 12,000 | 12,000 | 12,000 | 12,000 | 12,000 | 12,000 | 12,000 | 113,406 |
| Installs — creators | 180 | 3,000 | 10,032 | 21,600 | 24,000 | 24,000 | 24,000 | 24,000 | 24,000 | 24,000 | 24,000 | 24,000 | 226,812 |
| Installs — brand accounts | 216 | 1,620 | 2,790 | 4,464 | 4,284 | 5,022 | 4,860 | 5,022 | 4,860 | 5,022 | 5,022 | 4,860 | 48,042 |
| Installs — community | 300 | 1,500 | 2,000 | 3,000 | 3,000 | 3,000 | 3,000 | 3,000 | 3,000 | 3,000 | 3,000 | 3,000 | 30,800 |
| Installs — organic (ASO, SEO, word of mouth) | 150 | 500 | 1,000 | 2,000 | 3,000 | 4,000 | 4,500 | 5,000 | 6,000 | 6,500 | 7,000 | 8,000 | 47,650 |
| Installs — paid | 0 | 0 | 0 | 3,000 | 5,000 | 4,791 | 7,000 | 8,000 | 9,000 | 10,000 | 11,000 | 12,000 | 69,791 |
| Installs — clinic patients | 0 | 0 | 0 | 0 | 0 | 75 | 198 | 367 | 581 | 813 | 1,089 | 1,356 | 4,479 |
| **Total installs** | 846 | 6,620 | 15,822 | 34,064 | 39,284 | 40,888 | 43,558 | 45,389 | 47,441 | 49,335 | 51,111 | 53,216 | 427,574 |
| New payers | 76 | 626 | 1,467 | 3,311 | 3,536 | 3,673 | 3,902 | 4,052 | 4,217 | 4,367 | 4,502 | 4,667 | 38,396 |
| Active paying users (end of month) | 72 | 643 | 1,879 | 4,624 | 7,096 | 9,479 | 11,940 | 14,412 | 16,935 | 19,503 | 22,112 | 24,796 | — |
| Annual-plan revenue (gross) | 1,903 | 14,073 | 35,193 | 76,965 | 88,371 | 91,810 | 97,540 | 101,279 | 105,414 | 109,153 | 112,527 | 116,662 | 950,890 |
| Monthly-plan revenue (gross) | 346 | 3,024 | 8,275 | 19,674 | 27,277 | 33,314 | 38,967 | 43,971 | 48,635 | 52,977 | 57,033 | 60,997 | 394,491 |
| Weekly-plan revenue (gross) | 178 | 1,537 | 4,089 | 9,581 | 12,663 | 14,799 | 16,726 | 18,302 | 19,744 | 21,051 | 22,233 | 23,412 | 164,315 |
| App revenue net of refunds | 2,306 | 17,702 | 45,180 | 100,908 | 121,896 | 132,927 | 145,572 | 155,375 | 165,104 | 174,021 | 182,203 | 191,017 | 1,434,211 |
| Clinic Edition revenue | 0 | 0 | 0 | 0 | 1,197 | 3,156 | 5,854 | 9,270 | 12,982 | 17,380 | 21,647 | 26,583 | 98,069 |
| **Total revenue** | 2,306 | 17,702 | 45,180 | 100,908 | 123,093 | 136,083 | 151,427 | 164,645 | 178,085 | 191,402 | 203,850 | 217,600 | 1,532,281 |
| Cumulative revenue | 2,306 | 20,008 | 65,188 | 166,096 | 289,190 | 425,272 | 576,699 | 741,344 | 919,429 | **1,110,831** | 1,314,680 | 1,532,281 | — |
| Net revenue (after Apple, card, RevenueCat) | 2,013 | 15,267 | 38,967 | 87,031 | 106,288 | 117,691 | 131,202 | 142,952 | 154,925 | 166,861 | 178,035 | 190,400 | 1,331,631 |
| AI cost (meal photos + coach) | 94 | 807 | 2,304 | 5,576 | 7,555 | 10,911 | 13,387 | 16,764 | 19,238 | 23,046 | 26,272 | 28,772 | 154,726 |
| Creator pay (fees + retainers) | 225 | 2,400 | 7,696 | 15,444 | 17,160 | 17,160 | 17,160 | 17,160 | 17,160 | 17,160 | 17,160 | 17,160 | 163,045 |
| Creator web commission | 25 | 401 | 1,432 | 3,199 | 3,724 | 3,908 | 4,029 | 4,141 | 4,228 | 4,304 | 4,371 | 4,420 | 38,182 |
| Paid ads | 0 | 0 | 0 | 6,000 | 10,000 | 9,581 | 14,000 | 16,000 | 18,000 | 20,000 | 22,000 | 24,000 | 139,581 |
| Tools and team | 129 | 135 | 955 | 2,355 | 4,209 | 7,209 | 8,709 | 7,209 | 7,209 | 7,209 | 7,209 | 7,308 | 59,845 |
| **Operating profit** | 1,494 | 11,020 | 24,926 | 51,141 | 59,768 | 64,315 | 68,528 | 75,548 | 82,438 | 87,745 | 93,347 | 100,309 | 720,579 |
| Apple payouts received | 0 | 0 | 12,803 | 26,570 | 0 | 71,359 | 163,830 | 0 | 114,061 | 199,548 | 0 | 245,212 | 833,382 |
| **Closing cash** | 291 | 1,674 | 14,671 | 28,556 | 19,162 | 65,225 | 186,239 | 169,860 | 251,874 | 409,378 | 392,554 | 606,354 | — |

"Tools and team" is scheduled tools plus the costs that switch on as revenue grows (§8). Operating profit also subtracts card and RevenueCat fees, analytics, the creator manager's install bonus, the clinic appointment setter, one-time costs and a 2%-of-revenue contingency. The PnL sheet shows every line.

**Where the installs come from (12 months):** creators 53%, paid 16%, brand accounts 11%, organic 11%, community 7%, clinic patients 1%. No single channel other than creators exceeds 16%. Creators are also the channel most exposed to platform policy (§7.4), which is why the brand, community, organic and paid channels are built in parallel from Day 2 (docs/11).

---

## 2. How the model works

Every line is a driver multiplied by a rate. Nothing is a hard-coded result.

### 2.1 Installs (Acquisition sheet)

| Channel | Formula | Base inputs |
|---|---|---|
| Creators | active creators × videos per creator × views per video × creator installs per 1,000 views ÷ 1,000 | Creators 3 → 10 → 22 → 36 → 40; 3 videos each in October, then 6 a month; average views 10k → 25k → 38k → 50k; **2.0 installs per 1,000 views** |
| Brand accounts | 9 posts a day × days × views per post × brand installs per 1,000 views ÷ 1,000 × share of the month the app is live | Views per post 2k (Oct) → 18k (from Mar); 1.0 install per 1,000 views; October counts only from launch day |
| Community (Reddit, Facebook groups) | monthly input × scenario multiplier | 300 → 1,500 → 2,000 → 3,000 a month |
| Organic (App Store search, SEO, word of mouth) | monthly input × scenario multiplier | 150 → 8,000 a month, compounding |
| Paid ads | budget ÷ cost per install; on only when paid is profitable *and* a prior month reached $40k; capped at 50% of last month's closing cash | Budget $6k (Jan) → $24k (Sep); CPI $2.00 |
| Clinic patients | active clinics last month × 25 new linked patients | Covered by the clinic fee, so they don't pay the subscription |

Creators post only from launch day, so creator installs are not scaled down for October. Brand accounts post from Day 2 (Tue 29 Sep) but can only produce installs from Tue 20 Oct, so their October installs are multiplied by 12/31. Views before launch build the waitlist, which the model doesn't count as revenue.

### 2.2 Payers and subscription revenue (Cohorts sheet)

- **New payers** = consumer installs × install→payer conversion (Base 9%). Conversion is raised in promotion months: November +5% relative (Black Friday, 27–30 Nov), December +3% and January +8% (New Year campaign, 26 Dec – 10 Jan).
- **Plan mix of new payers:** 50% annual, 35% monthly, 15% weekly.
- **Annual plans** are charged $49.99 up front, when the trial converts. During promotions a share of annual buyers pay the promo price: 25% at $29.99 in November, 20% at $39.99 in December, 35% at $39.99 in January.
- **Monthly plans** renew along a survival curve. The share still paying k months after purchase is 100%, 52%, 37%, 29%, 24%, 20%, 17%, 15%, 13%, 11%, 10%, 9%. RevenueCat's 2026 report puts 12-month retention of monthly plans at 6–14%.
- **Weekly plans** use expected charges per month since purchase: 2.60, 1.10, 0.65, 0.45 … 0.08.
- **Refunds and chargebacks** are 5% of gross app revenue.
- **Web checkout** (US storefront, RevenueCat Web Purchase Links on Stripe) takes 20% of app revenue. Apple takes no commission on it; card fees of 3.5% apply.
- **Clinic Edition** = active clinics × $399 a month. New paying clinics: 3, 5, 7, 9, 10, 12, 12, 14 from February, with 3% monthly churn. Clinics can only be sold once a prior month's revenue reaches $50k, which switches on the HIPAA-ready stack (§8).

The matrices on the Cohorts sheet show every cohort's revenue by billing month, so any single number can be traced.

### 2.3 Fees and cost of revenue (PnL sheet)

| Item | Rule |
|---|---|
| Apple commission | 15% (Small Business Program). Switches to 30% for the rest of a calendar year once that year's Apple proceeds pass $1M. In Base, 2027 proceeds reach $930,936 by September, so the switch happens in **October 2027**, just after the model ends (§9.4). |
| Card processing | 3.5% of web checkout and clinic revenue |
| RevenueCat | Free up to $2,500 of monthly tracked revenue, then 1% of all of it |
| AI | Active users (payers + trial users + linked clinic patients) × days × (1.2 meal photos × cost per photo + 0.5 coach messages × cost per reply) |
| Analytics (PostHog) | Events above the free 1M a month × $0.00005. Only the 60% of users who opt in send events. |

### 2.4 Operating costs (PnL and Costs sheets)

| Item | Rule |
|---|---|
| Creator pay | Per video: $20 base + $1 per 1,000 views above 5,000, capped at $250 extra. Plus a 10% uplift from December for top creators on retainers (docs/13 §5.3). The program's own ceiling is $1.50 per 1,000 views. |
| Creator web commission | 25% of web payments from creator-attributed subscribers, estimated as this month's web revenue × creators' share of this month's installs × 25% (docs/13 §5.1) |
| Creator manager bonus | $0.03 per creator install, once the creator manager is hired |
| Paid ads | §2.1 |
| Clinic appointment setter | 3 held demos per new clinic × $75 |
| Scheduled costs | Claude Pro $20/month, Apple Developer Program $99 (Oct 2026 and Sep 2027), domain $10.46, Cloudflare Workers $5/month, Resend $20/month, bookkeeping $30/month, accountant $1,500 (April) |
| Costs that switch on with revenue | §8 — each starts the month after a prior month's revenue first reaches its trigger, and stays on |
| One-time costs | §8 — paid in the first month the trigger is reached |
| Contingency | 2% of revenue |

### 2.5 Cash (CashFlow sheet)

- **Apple payouts** follow Apple's fiscal calendar. Apple pays about 33 days after each fiscal month ends; the calendar is in §6.1 and on Monthly_Inputs.
- **Web checkout and clinic receipts** arrive in the same month, net of card fees. Stripe pays out within days.
- **Creators** are paid in three parts:
  - the upfront share in the month of the video (October: the 3 seed creators' first videos, $60 of $225; from December, 20% of retainers);
  - the rest the day after Apple pays for the fiscal month the video was posted in (§6.2);
  - web commission weekly, out of web cash already received.
- Everything else is paid in the month it's incurred.

### 2.6 Rules the model enforces (so the plan never spends money it doesn't have)

1. **Gate 2 decides whether the creator program scales.** If first-year revenue per 1,000 creator views is below $3, creators are held at 10 from December instead of ramping to 40. In Base, $7.84 passes.
2. **Paid ads run only when a paid install's first-year net revenue beats its CPI** ($3.38 vs $2.00 in Base). They also need a prior month at $40k+ of revenue.
3. **Paid spend never exceeds half of last month's closing cash.** In Base this trims March from $12,000 to $9,581, because no Apple payout arrives in February.
4. **Costs switch on only after revenue has already paid for them.** Triggers use the best *prior* month, never the current one. That includes the Claude Max upgrades.
5. **Creators are paid after Apple pays,** apart from small upfront amounts.

---

## 3. Assumptions and sources

Base values. Change them on the Assumptions sheet (scenario levers in rows 12–23, constants from row 27) or on Monthly_Inputs (month-by-month drivers).

| Assumption | Base (Bear / Bull) | Source or reasoning | Replace with |
|---|---|---|---|
| **Install → paying user** | **9%** (6% / 11%) | RevenueCat *State of Subscription Apps 2026*: hard-paywall apps convert a median 10.7% of downloads to paid by day 35. Base sits below the median. | RevenueCat: new payers ÷ App Store installs, from week 2 |
| **Creator installs per 1,000 views** | **2.0** (1.2 / 2.8) | The key driver. High-intent niches convert far better than entertainment apps. Quittr's founders report about $10 of revenue per 1,000 views; Base implies $7.84. | Adjusted attributed installs per 1,000 views (07 §4; docs/13 §10.3) |
| Refunds and chargebacks | 5% (7% / 4%) | Assumption; hard paywalls with trials see low single digits | RevenueCat refunds |
| Web checkout share of app revenue | 20% (10% / 25%) | RevenueCat 2026: web is 3.2% of subscription revenue globally, but that's mostly apps that don't push it. PillPath shows a US-only link on the paywall (05 §6). | RevenueCat Web Billing ÷ total |
| Retention multiplier | 1.0 (0.85 / 1.1) | Scales both renewal curves | Cohort retention in RevenueCat |
| Reach multiplier | 1.0 (0.7 / 1.3) | Scales creator and brand views | Views per video and per post |
| Brand-account installs per 1,000 views | 1.0 (0.6 / 1.4) | Assumption; brand accounts convert below creators | Installs from brand-account links |
| Community + organic multiplier | 1.0 (0.6 / 1.3) | Reddit, Facebook, ASO, SEO; Shotsy grew mostly through communities (PLAN §5.3) | "How did you find PillPath?" answers |
| Paid budget multiplier; paid CPI | 1.0, $2.00 (0.5, $2.60 / 1.3, $1.70) | Apple Ads and Meta app campaigns in health & fitness; assumption | Apple Ads and Meta reporting |
| Clinic sales multiplier; clinic churn | 1.0, 3% (0.5, 3% / 1.4, 2%) | docs/14 funnel (0.5% cold-email reply rate, 50% demo → pilot, 60% pilot → paid) | Pipeline sheet in docs/14 |
| Prices | $49.99/yr (7-day trial), $12.99/mo, $5.99/wk | 00-decisions §5 | — |
| Plan mix | 50% annual, 35% monthly, 15% weekly | North America yearly share is about 40% (RevenueCat 2026); the trial pushes annual | RevenueCat by product |
| Trial → paid | 35% | North America median 34.2% (RevenueCat 2026). Used only to size trial users' AI cost; conversion is already in install → payer. | RevenueCat trials |
| Apple commission | 15%, 30% above $1M | Apple Small Business Program terms | — |
| Card fees | 3.5% | Stripe 2.9% + 30¢ on a $49.99 plan | Stripe |
| Creator pay formula | $20 + $1/1,000 views above 5,000 (cap $250) | docs/13 §5.2 | Creator tracker |
| Views per creator video | 10k → 25k → 38k → 50k | docs/13 §1.2; micro-creators with 2k–100k followers | Day-28 views |
| Views per brand post | 2k → 18k | Brand slideshows on new accounts; docs/12 | Per-post views |
| Meal photos / coach messages per active user per day | 1.2 / 0.5 | Assumption | PostHog (opted-in users) |
| AI cost per photo / per coach reply | Largest tier $0.018 / $0.02; mid $0.0072 / $0.008; smallest $0.0036 / $0.004 | About 2,100 input + 300 output tokens per photo and 2,000 input (system prompt cached) + 400 output tokens per reply, at current API list prices (04 §1). Re-check prices before launch. | Worker cost logs (04 §5) |
| Analytics opt-in | 60% | Assumption; the choice is not preselected (06 §4) | PostHog |
| Clinic price | $399 a month per location | docs/14 | — |
| Starting cash | $200 | The plan's constraint | — |

The main sources are listed in [PLAN.md Appendix B](../../research/1m-plan/PLAN.md#appendix-b-sources): RevenueCat *State of Subscription Apps 2026*, Apple's Small Business Program and payment-date pages, and the Stripe, RevenueCat, PostHog, Cloudflare, Resend and Claude pricing pages. Company revenue figures there (Quittr, Shotsy) are founder-reported or third-party estimates, so treat them as directional.

---

## 4. Scenarios

Switch the scenario on Assumptions!B4 (1 Bear, 2 Base, 3 Bull). Every scenario row in the table in §3 moves together.

| Metric | Bear | **Base** | Bull |
|---|---:|---:|---:|
| 12-month revenue | $200,918 | **$1,532,281** | $3,179,170 |
| Month cumulative revenue passes $1M | Not within 12 months | **Jul 2027** | Apr 2027 |
| Month-12 revenue | $25,787 | $217,600 | $437,828 |
| 12-month operating profit | $93,702 | $720,579 | $1,667,553 |
| Operating margin | 47% | 47% | 52% |
| Lowest month-end cash | $36 | $291 | $683 |
| Cash at month 12 | $77,648 | $606,354 | $1,472,280 |
| Total installs | 93,178 | 427,574 | 717,179 |
| Active paying users at month 12 | 3,550 | 24,796 | 51,526 |
| Revenue per install | $2.44 | $3.92 | $4.99 |
| Revenue per 1,000 creator views | $2.93 | $7.84 | $13.97 |
| Gate 2 passes? | **No** | Yes | Yes |
| Paid ads run? | No (not profitable) | Yes | Yes |
| Active clinics at month 12 | 0 | 67 | 96 |

**What Bear means.** Bear is the case in which Gate 2 fails: conversion is 6% and creators drive 1.2 installs per 1,000 views, so revenue per 1,000 views is $2.93, just under the $3 floor. The model does what the plan says to do:
- it stops scaling creators at 10;
- paid ads never start, because they would lose money;
- the business still makes a profit and never runs out of cash, but it reaches about $26k a month rather than $1M in a year.

In real life you wouldn't sit in Bear for 12 months. Gate 2 on Wed 11 Nov triggers the 10-day paywall sprint; if that fails, the repositioning or backup-niche response in docs/11 §3 follows. Bear exists to show that a miss costs time, not solvency.

**Bull** is what the plan looks like if the niche converts like the best hard-paywall apps (11%, 2.8 installs per 1,000 views). It crosses $1M in April.

---

## 5. Sensitivity

### 5.1 The two numbers that matter most

12-month revenue in Base, by creator installs per 1,000 views (columns) and install → payer conversion (rows). **Bold = at least $1M within 12 months.**

| Conversion \ installs per 1,000 views | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 |
|---|---:|---:|---:|---:|---:|
| **6.0%** | $406,641 † | $898,663 | **$1,036,409** | **$1,169,970** | **$1,302,418** |
| **7.5%** | $940,438 | **$1,113,345** | **$1,280,016** | **$1,452,060** | **$1,618,626** |
| **9.0%** | **$1,123,310** | **$1,324,402** | **$1,532,281** | **$1,730,845** | **$1,924,995** |
| **10.5%** | **$1,302,027** | **$1,546,129** | **$1,776,465** | **$2,002,974** | **$2,229,483** |
| **12.0%** | **$1,492,450** | **$1,757,369** | **$2,016,236** | **$2,275,103** | **$2,533,970** |

† Gate 2 fails in this cell ($2.61 per 1,000 views), so creators are held at 10.

**22 of the 25 combinations reach $1M within 12 months.** The three that don't are all at the bottom-left, where both conversion and creator reach are weak. Lowest month-end cash stays between $184 and $375 across the whole grid, so no combination runs out of cash. The Sensitivity sheet has both grids.

**How to read your first two weeks against this grid:**
- Revenue per 1,000 creator views is conversion × first-year revenue per payer ($43.55) × installs per 1,000 views.
- At **$4 or more**, you're on a $1M path.
- Between **$3 and $4**, you're in the marginal cells: fix conversion first (paywall tests, 05 §8), because it multiplies every channel, not just creators.
- Below **$3**, Gate 2 fails (docs/11 §3).

### 5.2 Install volume shock (platform risk)

Every consumer install channel multiplied by a factor (Assumptions!B7), Base scenario:

| Install multiplier | 12-month revenue | Passes $1M | Lowest cash | Cash at month 12 |
|---:|---:|---|---:|---:|
| 0.50 | $782,705 | Not within 12 months | $151 | $192,825 |
| 0.75 | $1,158,620 | Sep 2027 | $221 | $395,981 |
| 1.00 | $1,532,281 | Jul 2027 | $291 | $606,354 |
| 1.25 | $1,896,351 | Jun 2027 | $330 | $821,598 |

Use this for a platform shock, such as TikTok limiting the reach of GLP-1 content (§7.4). **The plan survives losing a quarter of all installs and still crosses $1M in September.** At half the installs it reaches about $783k in 12 months and is still profitable.

### 5.3 AI model tier

The plan starts every AI feature on the **largest** model tier (04 §1). A feature moves to a cheaper tier only after it passes the eval, and that is the founder's decision.

| Base, by AI tier | Smallest | Mid | **Largest (plan)** |
|---|---:|---:|---:|
| AI cost per active user per month | $0.19 | $0.38 | **$0.95** |
| 12-month operating profit | $845,539 | $814,489 | **$720,579** |
| Operating margin | 55% | 53% | **47%** |
| Cash at month 12 | $731,239 | $700,188 | **$606,354** |

AI is 10% of revenue on the largest tier. Staying on it costs about $125k of profit over the year, and it never threatens cash or the $1M target, so quality comes first. The Worker enforces per-user daily limits (12 photos, 40 coach messages) and a spend circuit breaker (03 §10; 04 §5).

---

## 6. Cash: why the first months are tight and how the plan stays solvent

The whole plan starts from $200.

**Pre-launch spend (late September to Tue 20 Oct):**
- Apple Developer Program $99
- domain $10.46
- Claude Pro $20
- the 3 seed creators' first videos $60

That totals $189.46. The last $10.54 buys Claude API credit for the evals and the TestFlight beta (PLAN §6.1); the model's October AI line covers it. Everything else runs on the free tiers of Cloudflare, RevenueCat, PostHog and Resend (00-decisions §3). The first cash in is web checkout revenue from launch day. Apple's first payout arrives **Thu 3 Dec 2026**.

### 6.1 Apple payout calendar (estimated — confirm in App Store Connect → Payments and Financial Reports)

Apple's fiscal months run Sunday to Saturday in a 5-4-4-week pattern. Fiscal 2027 runs Sun 27 Sep 2026 – Sat 25 Sep 2027 (52 weeks). Apple pays about 33 days after each fiscal month ends (RevenueCat's Apple payment-date guide, PLAN Appendix B).

| Apple fiscal month | Dates | Apple pays (Thu) | Creators paid |
|---|---|---|---|
| Oct 2026 | Sun 27 Sep – Sat 31 Oct 2026 | 3 Dec 2026 | Fri 4 Dec |
| Nov 2026 | Sun 1 Nov – Sat 28 Nov 2026 | 31 Dec 2026 | Mon 4 Jan 2027 |
| Dec 2026 | Sun 29 Nov – Sat 26 Dec 2026 | 28 Jan 2027 | Fri 29 Jan |
| Jan 2027 | Sun 27 Dec 2026 – Sat 30 Jan 2027 | 4 Mar 2027 | Fri 5 Mar |
| Feb 2027 | Sun 31 Jan – Sat 27 Feb 2027 | 1 Apr 2027 | Fri 2 Apr |
| Mar 2027 | Sun 28 Feb – Sat 27 Mar 2027 | 29 Apr 2027 | Fri 30 Apr |
| Apr 2027 | Sun 28 Mar – Sat 1 May 2027 | 3 Jun 2027 | Fri 4 Jun |
| May 2027 | Sun 2 May – Sat 29 May 2027 | 1 Jul 2027 | Fri 2 Jul |
| Jun 2027 | Sun 30 May – Sat 26 Jun 2027 | 29 Jul 2027 | Fri 30 Jul |
| Jul 2027 | Sun 27 Jun – Sat 31 Jul 2027 | 2 Sep 2027 | Fri 3 Sep |
| Aug 2027 | Sun 1 Aug – Sat 28 Aug 2027 | 30 Sep 2027 | Fri 1 Oct |
| Sep 2027 | Sun 29 Aug – Sat 25 Sep 2027 | 28 Oct 2027 | Fri 29 Oct |

**Consequences:**
- **No Apple money arrives in November 2026, February 2027, May 2027 or August 2027.** Plan every large payment for the week after an Apple payout.
- **January's New Year sales are paid on 4 March.** February is the tightest month after launch: in Base, cash falls from $28.6k to $19.2k while paid ads and the team ramp up.
- Sales on the last days of December (27–31 Dec) belong to Apple's January period, so they're paid on 4 March too.
- The workbook turns this calendar into a matrix: the share of each sales month's proceeds paid in each cash month (Monthly_Inputs). If Apple's actual dates differ, edit the matrix and everything follows.

### 6.2 The cash rules in practice

| Rule | Why |
|---|---|
| Creator balances are paid the day after the matching Apple payout (docs/13 §6.2) | Pay comes out of money already received |
| Paid ads are capped at 50% of last month's closing cash | Stops a February-style gap from turning negative |
| No recurring cost starts until a *prior* month's revenue reaches its trigger | Revenue pays for the ladder before you climb it |
| Web checkout is on from launch (US) | It's the fastest cash: Stripe pays in days, and Apple's cut is 0% |
| Any month-end cash under $500 before December: pause new upfront spend | The only months with little headroom are October and November |

### 6.3 Taxes (memo; ask an accountant)

- The model sets aside 25% of cumulative operating profit as a **memo** (PnL row 38; CashFlow row 22). It isn't deducted from closing cash.
- "Cash after tax reserve" is briefly negative in October, November and February, and positive from March.
- Operating profit for Oct–Dec 2026 is about $37k; the 2026 tax is due with the 2026 return (and possibly a 15 Jan 2027 estimated payment).
- Estimated payments for 2027 are due 15 Apr, 15 Jun and 15 Sep 2027 and 15 Jan 2028. Cash covers each date in Base.
- Web sales tax: RevenueCat Web Billing or Stripe Tax collects and remits it once you cross state thresholds (06 §1). The model's revenue excludes sales tax.

---

## 7. Unit economics

### 7.1 Per payer and per install (UnitEconomics sheet)

| Metric | Base | How |
|---|---:|---|
| First-year revenue per annual payer | $49.99 | Charged up front |
| First-year revenue per monthly payer | $43.78 | $12.99 × sum of the survival curve (3.37 payments) |
| First-year revenue per weekly payer | $36.84 | $5.99 × 6.15 expected charges |
| **Blended first-year revenue per payer** (after refunds) | **$43.55** | Plan-mix weighted; RevenueCat 2026's North America top quartile is $44+ |
| **Revenue per install (RPI)** | **$3.92** | × 9% conversion |
| Blended platform + payment fee rate | 13.7% | 80% in-app at 15% + 20% web at 3.5% + RevenueCat 1% |
| Net revenue per install | $3.38 | RPI after fees |

### 7.2 Creators

| Metric | Base (steady state from Jan 2027) | Guardrail |
|---|---:|---|
| Cost per creator video at 50k views | $71.50 ($20 + $45 bonus, + 10% retainer uplift) | — |
| Creator cost per 1,000 views | $1.43 | ≤ $1.50 (docs/13 §1.3) |
| Creator cost per install | $0.72 | ≤ $1.00 (Gate 3) |
| Revenue per 1,000 creator views | $7.84 | ≥ $3 (Gate 2), target $4+ |
| First-year contribution per creator install | $2.67 | Net RPI − creator cost per install, before AI |
| Break-even creator installs per 1,000 views | 0.42 | Below this, creator spend loses money in year 1 |
| First-year net revenue ÷ creator cost per install | 4.7× | LTV/CAC on year-one revenue only |

Creator cost per 1,000 views is higher before January because the $20 base fee dominates on small videos: $2.50 in October, $1.60 in November, $1.53 in December. Creator spend, commission included, peaks at 20% of revenue in December and falls to 10% by September. The program cap is 25% (docs/13 §1.3).

### 7.3 Paid ads

| Metric | Base |
|---|---:|
| Paid CPI | $2.00 |
| First-year contribution per paid install | $1.38 |
| First-year net revenue ÷ CPI | 1.7× |
| Profitable? | Yes → paid runs from January (after December passes $40k) |

The paid rule in docs/11 §6 is stricter than this first-year view. Keep spending only while cost per trial is $6 or less and at least 30% of trials convert (about a 60-day payback), and stop any campaign that misses for 7 days.

### 7.4 Platform policy risk and what it does to the numbers

Two platform rules constrain the channel mix (docs/11 §7):
- TikTok's Community Guidelines make content about using GLP-1 medications for weight loss ineligible for the For You feed (since May 2024).
- TikTok's Branded Content Policy (new version effective 31 Aug 2026) prohibits paid branded content for weight-loss products or services and for prescription drugs.

The plan's response is operational:
- position everything as protein, meals and medication routine, never weight loss;
- run paid creator posts on Instagram, Facebook and YouTube until TikTok's policy is confirmed to allow PillPath;
- keep TikTok for brand-account education;
- build community, SEO, App Store search and Apple Ads from the start.

The model doesn't split views by platform: a view is a view. The *risk* is covered by Bear (reach ×0.7, creator installs 1.2 per 1,000) and the install shock in §5.2: a 25% loss of installs still crosses $1M in September. If Instagram creator views come in well below plan, you'll see it in the first 4 weeks of actuals (§10), long before it matters for cash.

---

## 8. Cost structure and the reinvestment ladder

Base months in which each cost starts (the best prior month's revenue reaches the trigger):

| Starts | Cost | Monthly | Trigger (a prior month's revenue) |
|---|---|---:|---:|
| Oct 2026 | Claude Pro | $20 | scheduled |
| Nov 2026 | Claude Max 5x (upgrade) | +$80 | $2,000 |
| Nov 2026 | LLC + registered agent (one-time) | $150 | $1,000 |
| Dec 2026 | Claude Max 20x (upgrade) | +$100 | $10,000 |
| Dec 2026 | Content assistant #1 | $400 | $5,000 |
| Dec 2026 | Registered dietitian reviewer | $300 | $10,000 |
| Dec 2026 | Health-tech lawyer review (one-time) | $750 | $5,000 |
| Jan 2027 | Creator manager (+ $0.03 per creator install) | $1,000 | $20,000 |
| Jan 2027 | Content assistant #2 | $400 | $40,000 |
| Jan 2027 | Trademark application; designer refresh (one-time) | $350; $300 | $20,000 |
| Feb 2027 | Support assistant | $600 | $50,000 |
| Feb 2027 | SideShift creator platform | $299 | $50,000 |
| Feb 2027 | Business insurance (cyber / E&O) | $150 | $50,000 |
| Feb 2027 | Clinic Edition HIPAA-ready stack | $700 | $50,000 |
| Feb 2027 | Cold-email stack for clinics | $105 | $50,000 |
| Mar 2027 | Growth marketer, part-time | $3,000 | $120,000 |

Notes:
- **The dietitian and the lawyer come later than you'd like.** Before launch, the RD review is covered by an RD-creator in the seed cohort (docs/11 §2), and legal texts ship as reviewed drafts with the gaps flagged (legal/). The paid reviews start in December, as soon as revenue allows.
- **The HIPAA stack is budgeted at $700 a month;** docs/14 estimates $110–190 on Google Cloud under a BAA. The model keeps the higher figure as a buffer.
- Full-year Base cost of revenue is $155,595: AI $154,726 and analytics $869. Total operating costs are $455,457.

---

## 9. What the model simplifies (read before quoting it)

1. **Revenue is billings, not GAAP revenue.** An annual plan counts in full ($49.99) in the month it's charged, which is how RevenueCat and App Store Connect report it and what the $1M target means. Under accrual accounting, annual plans would be spread over 12 months and 12-month GAAP revenue would be lower. Talk to the accountant before quoting revenue to anyone formal.
2. **No annual renewals within the horizon.** The first annual plans renew in October 2027 (M13), so year-two revenue starts with a renewal wave the model doesn't show. Monthly and weekly renewals are fully modelled.
3. **Trials convert in the install month.** A trial started on 30 November converts on 7 December, but the model books it in November. The effect on any month is small.
4. **Apple's commission switches to 30% in October 2027,** when calendar-2027 proceeds pass $1M, for the rest of 2027. That's outside the horizon. The web checkout share is the main defence.
5. **The Apple payout calendar is estimated** from Apple's fiscal calendar and its usual ~33-day lag. Confirm it in App Store Connect.
6. **Creator web commission is approximated** from this month's web revenue and creators' share of this month's installs. The real figure comes from RevenueCat's `attr_creator` (docs/13 §10.2).
7. **No founder salary.** Profit is before paying yourself.
8. **US only.** No other storefronts, currencies, VAT or Android. Other English-speaking storefronts are upside (docs/11 §8).
9. **The HIPAA-stack budget is conservative** compared with docs/14 (§8).
10. **Platform policy risk** is represented by Bear and the install shock, not by a platform split (§7.4).

---

## 10. Using it week to week

**Every Monday, about 20 minutes:**
1. **Actuals sheet:** type last week's numbers into one row. That's week start date, installs (App Store Connect), trials, new payers, revenue (RevenueCat, net of refunds), creator views, creator-attributed installs, creator spend, paid spend and AI spend (Worker logs). Row 5 is an example; overwrite it with your first real week. The table from row 59 rolls weeks into months and shows plan vs actual revenue and installs, with variance.
2. **Gates sheet:** on each gate date, type the actual result into the yellow column. Status shows PASS or MISS, and the "If missed" column repeats the pre-decided response (docs/11 §3).
3. **After two weeks of launch data** (Mon 2 Nov), replace these assumptions:
   - install → payer on Assumptions row 12, Base column;
   - creator installs per 1,000 views, row 16;
   - web share, row 14;
   - plan mix, rows 30–32;
   - views per creator video, Monthly_Inputs row 9;
   - views per brand post, Monthly_Inputs row 10.
   Then read Summary: does the path still cross $1M, and in which month?
4. **Each month:** compare actual Apple payouts with the calendar (§6.1) and fix the matrix if the dates moved. Check that Summary rows 41–44 all say OK.

**Quick what-ifs without editing inputs:** type a conversion rate into Assumptions!B8 or creator installs per 1,000 views into B9 (blank = scenario value). Type an install multiplier into B7 or an AI tier into B6.

---

## 11. Rebuilding and checking

```bash
pip install openpyxl                       # once
sudo apt-get install -y libreoffice-calc   # once; the LibreOffice core package alone cannot open .xlsx files
python3 pillpath/finance/model.py --all    # reference engine: Base, Bear, Bull and AI tiers
python3 pillpath/finance/build_workbook.py # rebuild the workbook, recalculate, snapshot, cross-check (~75 s)
```

`build_workbook.py` needs the xlsx skill's `recalc.py`. It looks under `~/.claude/skills`; if it isn't there, pass `--recalc-script PATH`. The build stops with `MISMATCH` if:
- the recalculated workbook and `model.py` disagree by more than $1 on Base revenue, operating profit, lowest cash, ending cash, installs, Apple receivable or creator payable;
- or they disagree on Bear/Bull revenue, operating profit or lowest cash;
- or they disagree on the 0.5× install shock.

**Change assumptions in `model.py` first**, then rebuild, so the two never drift apart. Edits made only in the workbook are fine for what-ifs but are lost on rebuild.
