# HANDOFF — business sprint (cloud session, 30 Nov 2026)

You are starting cold. This file tells you what a two-hour research sprint decided, what it ruled out, how far to trust its numbers, and what to do next.

## The short version
- **Goal:** find a business that can start at $0, reach $15k+/month profit from five or fewer closes a month at $3k+ each, with Claude Code doing about 90% of delivery, leads without cold calls, and no social media, courses, dropshipping, audience, network or credentials.
- **Result: nothing cleared that bar.** 35 ideas were scanned, 9 tested, 2 deep-dived and red-teamed.
- **Least-bad option:** accessibility remediation for Shopify merchants who have just been sued over their website. Realistic revenue is $3k–7k/month by months 3–6. A red team that saw only the plan gave it a 3% chance of $15k/month within 12 months.
- **What comes next is a 30-day test built to kill the idea cheaply,** not a launch. The plan and kill criteria are in `decision-memo.md`.
- **Nothing was sent, no account was created, no money was spent.**

## Where everything is
- Repository `fpdrok-svg/indicator`, branch **`business-sprint`**, folder `business-sprint/`. The same commits are on `claude/business-sprint-research-1f3pu7`.
- A separate repository was requested but could not be created: GitHub returned 403 ("Resource not accessible by integration") twice. To move the work later, create an empty repository by hand and push this folder to it.

| File | What it holds |
|---|---|
| `decision-memo.md` | The one-page decision: offer, scores, math, objections, 30-day plan, first 7 days |
| `local-prompt.md` | Ready-to-paste prompt for the local session |
| `learnings.md` | Round-by-round log: what failed, why, blocked sites, subagent ledger |
| `research/round1-wide-scan.md` | 35 raw ideas from six scouts, with links |
| `research/kill-round.md` | Scoring table and the first top five |
| `research/round2-medium.md` | Five ideas tested; four killed |
| `research/round2b-replacements.md` | Four replacement ideas tested; summary table of all nine |
| `research/round3-deep-dives.md` | Summaries of the two deep dives |
| `research/round3-ada-remediation-detail.md` | Unit economics, funnel, offer, first-100-prospects profile for the winner |
| `research/round3-bid-desk-detail.md` | The same for the runner-up |
| `research/red-team.md` | Two red-team reports and the judge's read |
| `research/verify.md` | Independent re-check of 14 key claims |

## What was decided and why
1. **No idea meets the brief as written.** The binding constraint is the combination of a $3k minimum per deal, five or fewer closes a month, and zero track record. In every tested niche, $3k+ tickets exist but go to vendors with references. Analysts' estimates of a newcomer's realistic first price topped out at $3,500 or less in eight of nine ideas.
2. **$0 with no calls is the second constraint.** It limits outreach to low-volume cold email. The one independent benchmark found is 0.45% replies per email sent.
3. **Post-lawsuit ADA remediation was chosen as least-bad** for three reasons: prospects are named in public dockets and have to fix their site; the test needs about 150 hand-sent emails instead of thousands; the deliverable is code.
4. **Its path to $15k depends on referrals** from defense attorneys and Shopify agencies. No evidence was found that they refer unknown vendors. Direct outreach alone yields roughly $840–$4,200/month on the sprint's numbers.
5. **Founder time is 20–36 hours per deal** in both finalists (GUESS). Claude Code does the production work; sales, client inputs, manual screen-reader testing and QA stay with the founder.

## What was ruled out
| Idea | Why | Stage |
|---|---|---|
| CIPA tracking-privacy audits | California SB 690 ends private pen-register suits from 1 Jan 2027 | Round 2 |
| ADA Title II PDF/website remediation for public entities | Commodity $5–8 per page, bought through RFPs; deadline moved a year | Round 2 |
| VPAT/ACR for SaaS vendors | Market price $1.6k–$3k all-in; AI generators from $19/month | Round 2 |
| White-label dev retainer for agencies | Visible price ceiling about $1.5k/month; agencies adopt AI tools themselves | Round 2 |
| End-of-life web stack rescue | $12/month extended support and $149 upgrades anchor the price | Round 2b |
| Stale mobile app updates | Soft trigger; the old agency usually holds the code and store accounts | Round 2b |
| Automate-the-role builds | $720–$1,200/month offshore assistants and $49/month software undercut it; bespoke delivery | Round 2b (ranked third) |
| Bid desk for government contractors | Needs 2,500–7,350 cold emails a month; no buyer-side proof of $3k+; RFPs open about 21 days | Deep dive + red team (3%) |
| AI voice agents, chatbots, Zapier gigs, SEO audits, site-speed fixes, analytics dashboards | $50–$1,000 price points | Round 1 |
| Amazon FBA reimbursement, property tax appeals, merchant-fee audits, cloud cost savings, parcel and telecom audits | Saturated, automated, or under $3k per client | Round 1 |
| Duty drawback, workers' comp recovery, CMMC, HIPAA documents | Licence or credential gates, or trigger suspended | Round 1 |
| Upwork, Fiverr, Codeable, Toptal as channels | Paid bidding, race to the bottom, or vetting | Round 1 |
| SBIR proposal writing | Not researched in depth; two risks recalled from memory (NIH limits on AI-written applications, programme reauthorisation) are GUESS | Kill round |

## Verified versus GUESS
**Important limit:** the environment blocked page fetching for almost every site. No agent opened a web page. "Confirmed" below means a primary or independent source supports the claim in a search-result snippet.

**Confirmed (snippet level)**
- 3,117 federal website-accessibility suits in 2025, up 27% from 2,452 (Seyfarth).
- FTC final order, April 2025: accessiBe pays $1M.
- PACER: $0.10 per page, fees waived at $30 or less per quarter.
- ADA Title II dates: 26 Apr 2027 (entities serving 50,000+) and 26 Apr 2028 (smaller).

**Partly confirmed, with corrections**
- Shopify share of suits: 653 of 2,014 in one half-year dataset (EcomBack), not a UsableNet figure.
- Repeat defendants: 45% of all 2025 cases (UsableNet), not 46% of federal cases.
- Total 2025 suits: "more than 5,000" (UsableNet); 5,114 is a third-party sum.
- Accessible.org prices: audit $1,250–$2,750; remediation $1,500–$3,500 (small site) and $3,500–$7,500 (medium). An earlier $750–$4,500 figure was wrong.
- Settlement terms: WCAG 2.1 AA is standard; deadlines vary from 90 days to 18 months.
- CourtListener alerts: 5 daily search alerts and 5 docket alerts free; real-time needs a membership.
- Shopify Partner and collaborator access are free; checkout customisation is limited outside Shopify Plus.
- Cold email: 0.45% replies per email sent (Belkins, 7.5M emails); 3.43% is Instantly's own platform average.
- SB 690: signed 30 Sep 2026; effective date and retroactivity come from law-firm summaries.

**GUESS — no source**
- 5% of sued merchants book a call; 20% of calls close for a newcomer.
- About 120 reachable new Shopify defendants a month; state-court coverage; New York e-filing being free.
- Defendants will pay $3,500 on top of a settlement; $2,500 as the likely newcomer price.
- Defense firms or agencies will refer an unknown vendor; agencies will pay $2,000+ white-label.
- 36 founder hours per deal; monitoring retention.
- Small-business settlements of $5k–$20k (vendor blogs only).
- Email-to-meeting rates of 0.34% median and 0.87% top quartile (no source found — do not reuse).
- Adashield's $1,495 audit and $499/month retainer (not found on re-check).

## Open questions
**For the owner to decide**
1. Hold the $3k floor at $3,500, or run the first three deals as a $2,500 pilot in exchange for references?
2. Is $3k–7k/month by months 3–6 worth 30 days of testing, given a 3% red-team estimate for $15k?
3. If the test dies, which rule changes first: the price floor, the cap of five closes, $0 (about $100/month for a domain, mailbox and insurance), no discovery calls, or no credentialed partner?
4. Business name, legal entity, sending mailbox and hours per day.

**For the test to answer**
1. How many new Shopify defendants actually appear per week in free docket data?
2. What share of sued merchants reply, and what have they already bought?
3. Will any defense attorney or Shopify agency refer or trial an unknown vendor?
4. How many founder hours does one remediation really take, and how much is outside the theme (apps, checkout)?
5. Does anyone pay $2,500 or more?

## Exact next steps
1. Open a local Claude Code session in this repository on branch `business-sprint` and paste `local-prompt.md`.
2. Answer the four owner questions above.
3. Have Claude Code build the docket watcher and prospect sheet. Count new Shopify defendants for a week before writing a single email. Under 10 a week means stop.
4. Run one timed practice remediation on a free Shopify development store. Over 30 founder hours means stop.
5. Have Claude Code draft the offer, the sample re-test report, the service-agreement outline and the emails. Review all of them. Have a lawyer look at the agreement before it is used.
6. Send by hand, at most 10 a day: every new Shopify defendant, 15 defense attorneys, 15 Shopify agencies. Each email carries a postal address and an opt-out. Never contact plaintiffs. Never promise compliance.
7. At day 30, apply the five kill criteria in `decision-memo.md` section 5.
8. If it dies, change one rule and re-rank the nine tested ideas before researching new niches.

## How the sprint ran
- Started 20:41 UTC, finished about 21:10 UTC. The 20-subagent cap, not the two-hour clock, was the limit.
- 20 subagents: 6 Haiku scouts, 5 + 4 Sonnet analysts, 2 Opus deep dives, 2 Sonnet red teams, 1 Sonnet verifier. Each returned 300 words or fewer.
- **Deviations from the brief:**
  - A second medium round (four Sonnet agents) was added because the first killed four of five ideas. That left budget for two finalists, not three.
  - Two of the four allowed Opus agents were used.
  - The two deep-dive agents also wrote detail files of 536 and 599 words into `research/`, beyond their 300-word replies.
  - The work lives in a folder of the `indicator` repository because a new repository could not be created.
- Blocked hosts are listed in `learnings.md`. They were noted and not worked around.
