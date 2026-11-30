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
| 7 | R2 | Sonnet | VPAT/ACR + audit for SaaS vendors | launched 20:48 |
| 8 | R2 | Sonnet | ADA/WCAG remediation for e-commerce | launched 20:48 |
| 9 | R2 | Sonnet | Title II public-entity web + PDF remediation | launched 20:48 |
| 10 | R2 | Sonnet | CIPA tracking audit + remediation | launched 20:48 |
| 11 | R2 | Sonnet | White-label dev retainer for agencies | launched 20:48 |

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
