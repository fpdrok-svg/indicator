# Learnings log — business sprint

Sprint start: 2026-11-30 20:41:30 UTC. Hard stop 22:41:30 UTC. Final write-up must begin by 22:21:30 UTC.
Caps: max 20 subagents, each returns <=300 words, no nested subagents, research only.

## Environment notes
- 20:45 UTC — Creating a new GitHub repository was REFUSED (HTTP 403 "Resource not accessible by integration",
  tried twice via the documented `gh api user/repos` call). Not retried further. Fallback: all sprint files live in
  the `business-sprint/` folder of `fpdrok-svg/indicator`, pushed to a branch named `business-sprint`.

## Subagent ledger
| # | Round | Model | Angle | Status |
|---|-------|-------|-------|--------|
| 1 | R1 | Haiku | Custom builds SMBs pay $3k+ for | done |
| 2 | R1 | Haiku | Boring industries, manual pain | done |
| 3 | R1 | Haiku | Agency productized services | done |
| 4 | R1 | Haiku | Commission / performance deals | done |
| 5 | R1 | Haiku | Compliance-driven needs | done |
| 6 | R1 | Haiku | Marketplaces + document deliverables | done |
| 7 | R2 | Sonnet | VPAT/ACR + audit for SaaS vendors | done — fails $3k floor |
| 8 | R2 | Sonnet | ADA/WCAG remediation for e-commerce | done — weak, narrowed |
| 9 | R2 | Sonnet | Title II public-entity web + PDF remediation | done — killed |
| 10 | R2 | Sonnet | CIPA tracking audit + remediation | done — killed (SB 690) |
| 11 | R2 | Sonnet | White-label dev retainer for agencies | done — killed (price) |
| 12 | R2b | Sonnet | Bid/proposal production for gov contractors | done — borderline, finalist |
| 13 | R2b | Sonnet | End-of-life web stack rescue | done — fails floor |
| 14 | R2b | Sonnet | Stale mobile app compliance updates | done — weak |
| 15 | R2b | Sonnet | Automate-the-role builds (job-post trigger) | done — borderline, third |
| 16 | R3 | Opus | Deep dive: post-lawsuit ADA remediation | done — does not clear the bar |
| 17 | R3 | Opus | Deep dive: bid desk for gov contractors | done — does not clear the bar |
| 18 | Red team | Sonnet | ADA remediation plan (plan only) | done — 3% |
| 19 | Red team | Sonnet | Bid desk plan (plan only) | done — 3% |
| 20 | Verify | Sonnet | Re-check 14 key claims from scratch | done — 4 confirmed, 9 partly, 1 unconfirmed |

## After Round 1 (wide scan) — 20:50 UTC
**Signals that mattered**
- The strongest ideas share a pattern: the prospect's problem is publicly detectable (a free, prospect-specific
  finding can ride in the cold email), a lawsuit or deadline forces spending, competitors publish prices, and the
  deliverable is code or a document. Accessibility and tracking-privacy fit; generic "we build software" does not.
- Hard price evidence at $3k+ was rare. Most scout prices were vendor blogs or search snippets, not fetched pages.
  No forum complaints surfaced in any scout's searches.

**Looks dead (do not re-research)**
- AI voice receptionists, generic chatbots, Zapier/Airtable gigs: $59-$299/mo SaaS or ~$100 gigs.
- SEO audits, Core Web Vitals, GA4/server-side tagging, Looker dashboards: $50-$1,000.
- Amazon FBA reimbursement, property tax appeals, merchant processing audits, AWS cost optimization: saturated or automated.
- CMMC (Phase 2 suspended Jul 2026), EU AI Act (deadlines pushed), PCI script monitoring (SaaS), HIPAA docs (no deadline).
- Upwork (paid Connects break $0), Fiverr (race to bottom), Shopify Experts (sunset 2023), Codeable/Toptal (vetted).
- Duty drawback, workers' comp recovery: probable license gates.

**What to search next (Round 2)**
- Fetch primary pricing pages; find buyer-side evidence (RFPs, job posts, forum threads).
- For each of the five: the cheap substitute and its price, the manual part Claude Code cannot do, and the legal gate.
- Verify Title II dates (scout: 26 Apr 2027 for 50k+, 26 Apr 2028 for smaller entities).

## After Round 2 (medium) — 20:52 UTC
**All five ideas failed or weakened.** Why:
1. Price ceilings. Published prices for one-off deliverables to small buyers cluster at $1k-$3k: accessibility audit
   $1,250-2,750, VPAT/ACR $350-550, PDF remediation $5-8/page, unlimited white-label dev about $749-1,497/mo. The $3k floor
   needs a bundle, a bigger buyer, or real hands-on work in the client's code.
2. AI SaaS undercuts report-type deliverables (AI VPAT generator from $19/mo; tracking scanners sold as SaaS).
3. Legal triggers are fragile. California SB 690 (signed 30 Sep 2026) ends private CIPA pen-register suits from
   1 Jan 2027. DOJ's 20 Apr 2026 interim rule pushed ADA Title II dates out a year and signals further softening.
4. Cold email that points at legal exposure reads as a shakedown.
5. Buyers who are developers or agencies can adopt AI coding tools themselves.

**What survived:** ADA remediation narrowed to companies already sued (public dockets, settlement obligation to fix).

**Environment — BLOCKED hosts (noted, not retried, no workaround)**
WebFetch failed for almost every vendor host (network allowlist / DNS not allowed): thewhitelabelagency.com, g2.com,
geeksforgrowth.com, morganlewis.com, troutman.com, privado.ai, federalregister.gov, das.osu.edu, co.dakota.mn.us,
accessible.org, ada.gov, accessibe.com, ftc.gov, community.shopify.com.
Consequence: every Round 2 number is a search-result snippet, not a page anyone read. Later rounds are told to skip
WebFetch and to label snippet-level figures.

**Conflict to resolve in Verify:** Title II large-entity date — two sources say 26 Apr 2027, one analyst said 26 Apr 2028.

**Decision:** added Round 2b (4 Sonnet) on replacement ideas that avoid the failure modes above — hands-on work, a dated
non-legal trigger visible in free public data, and a budget anchor far above $3k. Agent budget: 11 used + 4 = 15, leaving
5 for two finalists (2 Opus, 2 red team, 1 verify).

## After Round 2b (replacements) — 20:57 UTC
- All four replacements landed at $1.5k-$4k for a newcomer's realistic first offer (analyst estimates). Eight of the nine
  tested ideas top out at $3,500 or less on day one; the ninth reaches $4,000. The pattern is now the finding: **the
  $3k-per-deal floor with zero track record is the binding constraint**, not the choice of niche.
- Cheap substitutes anchor every "detectable technical defect" pitch: $12/month PHP extended support, $149 PHP bumps,
  $720-$1,200/month offshore assistants, $49/month AP software.
- Unsolicited "I found a problem on your site" emails are read as "beg bounty" — a second strike against scan-based hooks.
- What still differentiates the two finalists: a free public list of named prospects tied to a dated event the prospect
  did not choose (a lawsuit filed, a solicitation due), and a price band that does reach $3k+ for part of the market.
- Bid proposals: plan-holder lists with emails are public (San Mateo County example); federal success fees are barred
  (FAR 52.203-5); open question is how many listed solicitations need a narrative proposal at all (sealed bids do not).
- Agent budget: 15 used. Remaining 5 = 2 Opus deep dives + 2 Sonnet red teams + 1 Sonnet verify. No spare.

## After Round 3 (deep dives) — 21:01 UTC
- Both finalists fail the bar on the deep dive's own numbers. ADA remediation: about 1.2 deals/month from direct outreach
  because the pool of new Shopify defendants is small (~84-120/month); realistic $3k-7k/month by months 3-6.
  Bid desk: needs 2,500-7,350 cold emails a month, which no free source or free sending setup supports; realistic
  $2k-5k/month early, maybe $8k-12k by months 9-12.
- New signal: founder time per deal is 20-36 hours even with the agent doing the build — "90% delivered by Claude Code"
  holds for the production work, not for sales, client inputs, manual testing and QA.
- New signal: volume cold email is itself in tension with $0 (thousands of sends a month need paid sending infrastructure).
  Low-volume, trigger-based outreach is the only kind that fits the constraint.
- Both deep-dive agents returned <=300 words and also wrote a detail file (536 and 599 words) to research/.

## After red team — 21:03 UTC
- Both plans: 3% chance of $15k/month within 12 months, per red teams that saw only the plan.
- Shared top objection: funnel rates are guesses well above independent cold-email benchmarks, and a sender with no
  reputation, references or insurance converts worse than the benchmark, not better.
- ADA-specific: the referral channel that carries 3-4 of the 5 monthly deals has no evidence behind it.
- Bid-desk-specific: RFPs are open about 21 days, so the time to find, email, close and onboard a bidder is too short.
- Decision: no idea clears the bar. Least-bad for a $0 test is post-lawsuit ADA remediation — the test costs about
  150 hand-sent emails and 30 partner pitches, against 2,500+ emails for the bid desk.
- All 20 subagents are now used. No further searching.

## After Verify — 21:06 UTC (final)
- 4 of 14 claims confirmed, 9 partly, 1 unconfirmed, none flatly wrong. See research/verify.md.
- Corrections that matter: Accessible.org remediation is $1,500-$3,500 (small) / $3,500-$7,500 (medium), higher than the
  earlier snippet, so a $3,500 audit-plus-fix bundle is inside an established vendor's published range. The Shopify share
  (32.4%) is EcomBack data, not UsableNet, from one half-year. Repeat-defendant share is 45% across all cases.
- Title II dates settled: 26 Apr 2027 (50k+) and 26 Apr 2028 (smaller). SB 690 signing confirmed.
- Funnel conversion rates are still guesses; the only independent figure is 0.45% replies per cold email sent (Belkins).

## What I would search next (not done — agent cap reached)
1. Real count of new Shopify defendants per week from the dockets themselves (this is a build task, not a search).
2. Whether any defense firm publicly lists remediation vendors it refers to.
3. Buyer-side price evidence: forum threads or reviews where a sued merchant says what they paid for remediation.
4. Whether relaxing one constraint (a $1.5k floor, a small monthly budget, or a credentialed partner) changes the ranking
   of the nine tested ideas — "automate-the-role" and the bid desk both improve most with references.

## Meta-learnings about running this sprint
- Scouts finished in under a minute each because page fetching was blocked; breadth was cheap, depth was not available.
- The 20-agent cap, not the 2-hour clock, was the binding limit. The whole sprint took about 30 minutes.
- Every "detectable defect + cold email" idea hit the same two walls: a cheap substitute and the shakedown/"beg bounty" read.
- Giving the red team only the plan worked: both arrived at the deep dives' conclusions without seeing them.
