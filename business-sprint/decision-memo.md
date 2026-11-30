# Decision memo — business sprint, 30 Nov 2026

**Nothing cleared your bar.** 35 ideas scanned, 9 tested, 2 deep-dived and red-teamed. The least-bad option realistically earns $3k–7k/month by months 3–6 (the deep dive's estimate), and its red team gave it a 3% chance of $15k/month within a year. All numbers come from search-result snippets, because this environment could not open web pages; anything without a link is marked GUESS.

## 1. The winner (least-bad, not a pass)
- **Offer:** post-lawsuit accessibility remediation for Shopify stores: WCAG 2.1 AA audit, theme code fixes, overlay removal, accessibility statement, and a re-test report for the merchant's attorney. Excluded: checkout, third-party apps, any promise of "compliance".
- **Price:** $3,500 fixed, 50% upfront, plus $300/month monitoring. An established competitor publishes $2,750–$6,250 for an audit plus small-site remediation [3]. For a stranger, $2,500 is more likely (GUESS).
- **Buyer:** the owner or e-commerce manager of a Shopify store sued over its website in the last 14 days, named in a public docket.

**The constraint that breaks it** is three of yours combined: $3k minimum per deal, five or fewer closes a month, and no track record. In every tested niche, $3k+ tickets go to vendors with references; a newcomer's realistic first price topped out at $3,500 or less in eight of nine (analyst estimates, `research/round2b-replacements.md`). Second: $0 with no calls limits you to low-volume cold email, where the one independent benchmark is 0.45% replies per email sent [4].

## 2. Why it beat the other finalist
Scores 1–5, 5 best (competition: 5 = least), redone after the deep dives and red team.

| | Buyer spends | Reach | Claude Code 90% | Speed | $0 | Competition | Repeat | Total /35 | Realistic revenue | Red team |
|---|---|---|---|---|---|---|---|---|---|---|
| ADA remediation | 4 | 3 | 3 | 3 | 5 | 2 | 3 | **23** | $3k–7k/mo, months 3–6 | 3% |
| Bid desk for government contractors | 3 | 2 | 3 | 2 | 2 | 2 | 4 | **18** | $2k–5k/mo early | 3% |

ADA wins because its prospects are named in public and obliged to act, and its test needs about 150 hand-sent emails where the bid desk needs 2,500+ a month, which $0 cannot send.

## 3. The math to $15k/month
- **Target:** 5 deals × $3,500 = $17,500. At a 20% close rate [10] that takes 25 sales calls a month.
- **Pool:** 3,117 federal suits in 2025, about 260 a month [1]. Shopify stores were 653 of 2,014 in one half-year dataset, 32% [2]: about 84 a month, perhaps 120 with state courts (GUESS).
- **Direct outreach, optimistic:** 120 emails × 5% booking a call (GUESS) = 6 calls = 1.2 deals = **$4,200/month**.
- **Direct outreach at a 1% booking rate** (GUESS, closer to benchmarks): 0.24 deals = **$840/month**.
- **The gap:** about 4 deals a month must come from defense attorneys and Shopify agencies referring work. No evidence was found that they refer unknown vendors.
- **Founder time:** about 36 hours per deal (GUESS). Claude Code does the build, not 90% of the job.

## 4. Red team's strongest objections, and my answers
| Objection (red team's likelihood) | Honest answer |
|---|---|
| Cold email to freshly sued merchants converts far below plan (80%) | Agreed. The 5% is a guess; the 30-day test measures it. |
| The referral channel carrying 3–4 of the 5 deals is invented (85%) | Agreed, and it is the only route to $15k. Test it in the same 30 days. |
| The merchant wants the lawsuit gone, not an audit (65%) | Partly. WCAG 2.1 AA remediation is standard in settlements [12] and 45% of 2025 suits hit repeat defendants [6], but $3,500 competes with legal bills. |
| An uninsured founder with no legal entity offers an open-ended fix guarantee (60%) | Agreed. Limit the guarantee to theme issues in listed templates; cap liability at the fee. Insurance costs money — a real gap under $0. |
| Audits sell for hundreds on Fiverr; agencies charge $1,500–$5,000 (50%) | Agreed. The bundle sits mid-range [3]; only references justify it. |

## 5. 30-day validation at $0
- **Week 1:** build the docket watcher, count the real number of new Shopify defendants, run one timed practice remediation on a free development store, draft the offer and emails. Send nothing.
- **Weeks 2–4:** by hand, at most 10 a day, email every new Shopify defendant (100–150 in total), 15 defense attorneys and 15 Shopify agencies.

**Kill it if any one of these is true:**
1. Fewer than 40 new Shopify defendants turn up in 30 days.
2. After 100+ defendant emails and 30 partner emails, fewer than 3 calls are booked in total.
3. No attorney or agency agrees to a referral or trial job. The $15k path is then gone; continue only if $3k–7k/month is acceptable.
4. The practice job takes more than 30 founder hours.
5. Calls happen but nobody pays $2,500 or more.

## 6. First 7 days
| Day | Claude Code does | You do |
|---|---|---|
| 1 | Script listing website-accessibility suits filed in the last 14 days from CourtListener (5 free daily alerts [9]); PACER only under the $30/quarter waiver [8] | Open the free CourtListener, PACER and Shopify Partner [13] accounts |
| 2 | Per defendant: detect Shopify, theme, overlay; run an axe scan; pull the contact email from the site; build the prospect sheet | Spot-check 10 rows; log the weekly count |
| 3 | Practice remediation on a development store: scan, fix theme code, re-test | Keyboard and NVDA screen-reader pass; time everything |
| 4 | Draft the one-page offer, a sample re-test report, a service-agreement outline with a liability cap | Review; choose $3,500 or a $2,500 pilot |
| 5 | Draft three defendant emails, one attorney email, one agency email; list 15 attorneys and 15 agencies | Edit to your voice; approve |
| 6 | Log sends in the tracking sheet | Send the first 10 defendant and 10 partner emails by hand |
| 7 | Refresh the list with new filings; tally against the kill criteria | Answer replies; decide whether to continue |

**If it dies,** don't pick another niche under the same rules. Change one rule first — a $1.5k floor with up to 10 closes a month, a credentialed partner, or about $100/month plus discovery calls — and re-rank the nine tested ideas.

## Sources
Verify-round status in brackets; details in `research/verify.md`.
- [1] Seyfarth federal count [confirmed]: https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/
- [2] Shopify share, EcomBack data [partly; one half-year dataset]: https://www.bestlawyers.com/article/the-rising-tide-of-ada-website-accessibility/8355
- [3] Accessible.org: audit $1,250–$2,750, small-site remediation $1,500–$3,500 [partly; vendor's own page]: https://accessible.org/pricing/
- [4] Belkins, 7.5M net-new emails in 2025 [partly; figure real]: https://belkins.io/blog/cold-email-response-rates
- [6] UsableNet 2025 year-end report [partly; 45% is all cases]: https://info.usablenet.com/2025-year-end-report-on-web-accessibility-lawsuits
- [8] PACER fees and waiver [confirmed]: https://pacer.uscourts.gov/help/faqs/pricing
- [9] CourtListener/RECAP alerts [partly]: https://free.law/2025/06/18/recap-search-alerts-for-pacer/
- [10] Close rate 15–20% [not checked]: https://prospeo.io/s/average-sales-close-rate
- [12] Settlement requirements [partly; deadlines vary, 90 days to 18 months]: https://accessible.org/ada-website-lawsuit-settlement-requirements/
- [13] Shopify Partner and collaborator access free [partly]: https://help.shopify.com/en/partners/about
