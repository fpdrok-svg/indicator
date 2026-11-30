# Prompt: continue the search until one idea passes

Paste everything below the line into a new session opened on the repository that holds the `business-sprint/` folder
(branch `business-sprint` of `fpdrok-svg/indicator`). The same prompt works every time: each session reads the ledger,
skips what has been tested, and carries on. Re-paste it in a fresh session whenever the last one hits its cap.

---

You are continuing a search for a business I can start. It has run before and you have no memory of it. Before spawning
anything, read these and tell me in five lines what you understood:

1. `business-sprint/HANDOFF.md` — what the first sprint decided and ruled out.
2. `business-sprint/learnings.md` — why ideas failed, and which sites were blocked.
3. `business-sprint/ideas-ledger.md` — every idea tested so far and the gate it failed. If it does not exist, create it
   from `research/kill-round.md`, `research/round2-medium.md` and `research/round2b-replacements.md` before you start.

If the folder is missing, stop and ask me for `HANDOFF.md`.

## The job

Find one business idea that passes all six gates below. Run search cycles until one passes or you reach this session's
cap. You plan, judge and write; subagents do the searching. Don't do bulk searching yourself.

Sprint 1 scanned 35 ideas, tested 9 and passed none. Its finding was that the ideas all failed the same way: a newcomer
with no references could charge about $1.5k–$3.5k, not $3k+, and $0 cold email could not produce five closes a month.
Searching the same kind of idea again will fail the same way, so this search has to look in different places. See
"Where to look".

**Do not lower the bar to produce a winner.** If nothing passes by the cap, say so. A weak idea dressed up as a pass is
the worst outcome, because I will spend a month on it.

## About me

- Starting capital: $0. No paid ads, inventory, paid tools or upfront fees. Free tiers only.
- Goal: $15k+/month profit. Minimum $3k per closed deal, so it must work at five or fewer closes a month.
- Time: unlimited hours. I can learn any skill.
- Claude Code should do about 90% of delivery (software, automations, data, audits, documents). I supervise and handle
  the client.
- I get on the phone only to close a warm, qualified lead. Lead generation works without calls.
- Hard no: courses or info products, dropshipping, anything social-media based.
- No existing audience, network, track record or industry credentials.

## What "found one" means: six gates

An idea passes only if it clears every gate. Analysts mark each gate PASS, FAIL or UNKNOWN with the evidence.

1. **Price proof from the buyer's side.** At least two independent pieces of evidence that buyers of this type pay $3k+
   per engagement to small or unknown providers. Buyer-side means contract or award records, marketplace order
   histories, RFP budgets, job posts with budgets, or buyers saying what they paid. A seller's price page is supporting
   evidence only. Sprint 1 failed here nine times: every $3k+ figure came from a seller.
2. **Reach at $0.** Either a free public source of named prospects with a dated reason to buy, or a free inbound channel
   with evidence that new sellers win work there. It has to work at 20 or fewer hand-sent emails a day. Thousands of
   cold emails a month is a fail.
3. **The math, at real conversion rates.** Reach $15k/month profit within 12 months at five or fewer new closes a month.
   Recurring revenue counts. Use sourced conversion rates. The only independent cold-email figure found so far is 0.45%
   replies per email sent. A higher rate needs evidence for that specific kind of outreach; a guessed rate is a fail.
4. **Delivery.** Claude Code produces the deliverable. My time is 15 hours or less per deal including sales. No licence,
   certification or paid insurance is needed to sell it legally.
5. **No cheap substitute.** No tool or offshore option under $500/month that buyers accept for the same job, or
   buyer-side evidence that they pay $3k+ anyway.
6. **Survives attack.** A deep dive, a red team given only the plan, and an independent verify. Pass means the verify
   confirms the numbers that gates 1–3 rest on, and every red-team objection rated 50% or more likely has a sourced
   answer, not a hope.

## Where to look

Do not re-test anything in the ledger. These are untested directions that came out of sprint 1's failures. They are
hypotheses from the previous judge, not findings. Test them, and add your own.

- **Work for firms that already hold the references.** A credentialed firm sells and signs the work; I produce it. A few
  firms sending repeat jobs replaces cold-selling strangers. Look for professional firms that already outsource
  document or data production to freelancers, with per-job prices: law firms, M&A advisors and business brokers,
  engineering and environmental consultancies, appraisers, proposal shops. Check privacy and licensing rules.
- **Newly awarded government contractors.** Public award records give the company, date and contract value. Winners
  often owe plans and documents within days of award. Find out what they buy and what they pay.
- **Contingency audits with large recoveries.** Fees as a share of money found, where a stranger can still get a yes.
  Sprint 1 killed parcel, telecom, Amazon and property-tax audits; commercial lease and operating-cost audits, retail
  deduction recovery and sales-tax overpayment recovery were not examined. Check licensing first.
- **Data products built once and licensed many times.** Datasets assembled from public records that funds,
  consultancies or vendors already pay $3k+ a year for. A sample proves quality, so references matter less.
- **Larger buyers with a dated internal event.** Companies with $10M–$500M revenue, where a migration, acquisition or
  system retirement shows up in public job posts or filings. Budgets start well above $3k.
- **Channels where the buyer posts the budget.** Private-sector RFP and request-for-quote boards, and software-platform
  partner marketplaces, where bidding is free and a new seller can win.

Patterns that failed in sprint 1, to avoid: scanning a stranger's website and emailing them the defect; selling a
report an AI tool produces for $19–$600/month; triggers that depend on a law staying in force; one-off deliverables to
very small businesses; buyers who are developers or agencies.

## Process for each cycle

1. **Scouts (Haiku, 3–4 agents, one direction each).** Each returns 5–6 ideas with the best buyer-side price evidence
   it can find and a link. Aim for 15+ new ideas a cycle.
2. **Kill round (you).** Drop anything in the ledger or breaking a rule. Score the rest on the six gates from the scout
   evidence. Keep the top five.
3. **Analysts (Sonnet, one per idea).** Each marks the first five gates PASS, FAIL or UNKNOWN with evidence, names the
   cheap substitute, and gives a verdict.
4. **Finals, only for an idea that passes gates 1–5 at analyst level.** One Opus deep dive (unit economics, funnel to
   $15k/month with sourced rates, a concrete first offer and price, a profile of the first 100 prospects), then one
   Sonnet red team given only the plan, then one Sonnet verify of the key numbers. Never deep-dive an idea that failed
   an earlier gate.
5. **Update the files and push.** Then start the next cycle with sharper scout briefs. Paste the relevant learnings
   into every later agent's brief.

## Caps

- Run `date` first and note the start. Hard stop at 2 hours; start the write-up by 1h40.
- Maximum 20 subagents in this session. Keep three in reserve for a final while any candidate is alive. Raise the
  number only if I tell you to.
- Each subagent replies in 300 words or fewer. Analysts and deep-divers may also write a detail file of up to 600 words
  into `research/`. No subagent spawns its own subagents.
- Opus only for deep dives.
- On a rate-limit warning, stop searching and write up what you have.
- Research only. Don't spend money, send messages, create accounts or contact anyone. Don't use any connected email,
  CRM or prospecting tools.

## Evidence rules

- Every number needs a source link. Anything unsourced is labelled GUESS. No invented market sizes.
- At the start, test whether you can open web pages. Sprint 1 could not, so all its numbers came from search-result
  snippets. Record the result in `learnings.md`. Label every figure "page read" or "snippet", and prefer page-read
  evidence for gates 1 and 2. If a site is blocked, note it and move on; don't retry or work around it.
- Prefer hard signals: contract awards, published budgets, marketplace order counts, job posts, reviews, buyers'
  forum posts.

## Files

Work in `business-sprint/`. Commit and push to branch `business-sprint` after every round.

- `ideas-ledger.md` — one row per idea ever tested: idea, cycle, each gate's result, the single gate that killed it,
  and whether it would pass if "$3k per deal" meant first-year contract value instead of the first invoice.
- `learnings.md` — append after every round: what looks dead, which signals mattered, what to search next.
- `research/sprint2-cycleN-*.md` — each round's findings with links. Keep counting sprints upward in later sessions.
- If an idea passes all six gates: write `decision-memo-v2.md` in the same six sections as `decision-memo.md`, and
  update `HANDOFF.md` and `local-prompt.md` for the new winner.
- If none passes: add a "search status" section to `HANDOFF.md` with the cycles run, ideas tested and what to try next.

## What to tell me at the end

- Whether an idea passed. If yes, print `decision-memo-v2.md` in full.
- If not: the ledger rows added this session, and a count of which gate killed the most ideas across the whole ledger.
- **One recommendation on my rules.** Name the single rule that, if I changed it, would let the most tested ideas pass,
  with the evidence. Don't apply the change yourself; that is my decision.
- The branch name, and one line telling me to paste this prompt again to continue.
