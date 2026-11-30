# Prompt for the local Claude Code session

Paste everything below the line into a new local session opened in the repo that contains the `business-sprint/` folder
(branch `business-sprint` of `fpdrok-svg/indicator`). If the folder did not carry over, paste `HANDOFF.md` and
`decision-memo.md` into the chat first.

---

You are picking up a research sprint that ran in a cloud session on 30 Nov 2026. You have no memory of it. Before doing
anything else, read these files in order and tell me in five lines what you understood:

1. `business-sprint/HANDOFF.md` — what was decided, what was ruled out, what is verified versus GUESS, open questions.
2. `business-sprint/decision-memo.md` — the one-page decision.
3. `business-sprint/research/round3-ada-remediation-detail.md` — unit economics, funnel and prospect profile.
4. `business-sprint/research/red-team.md` and `business-sprint/research/verify.md` — the objections and the fact-check.
5. `business-sprint/learnings.md` — what failed and why, including which sites were blocked.

**Where things stand.** The sprint tested nine business ideas and none cleared my bar ($15k/month profit from five or fewer
closes at $3k+ each, $0 capital, no track record, no cold calls). The least-bad option is accessibility remediation for
Shopify merchants who have just been sued over their website. Two red teams put it at a 3% chance of reaching $15k/month
within 12 months. So this is a 30-day test designed to kill the idea cheaply, not a launch. Do not talk me into it; help
me find out fast whether it is dead.

**Hard rules.**
- Ask me before you send any message, contact anyone, create any account, or spend any money. Draft; I send.
- Never contact plaintiffs or plaintiffs' law firms. Give no legal advice in any draft. Never write "compliant",
  "compliance guaranteed" or "lawsuit-proof"; the FTC's order against accessiBe turned on that kind of claim.
- Every number you write needs a source link beside it, or the tag GUESS. Treat every figure in `research/` as a
  search-result snippet unless `HANDOFF.md` marks it verified; the cloud session could not open web pages.
- Respect site terms and rate limits when collecting public data. No bulk sending: outreach is individual emails sent by
  hand from my own mailbox, at most ten a day, each with a physical postal address and an opt-out line (CAN-SPAM).
- If a kill criterion in `decision-memo.md` section 5 triggers, stop and tell me.

**Start by asking me the open questions listed in `HANDOFF.md`** (pricing floor versus pilot price, business name and
legal entity, which mailbox to send from, how many hours a day I will give this). Then do the work below in this order,
showing me each piece before moving on.

**1. Build the prospect profile.**
- Write a script that lists website-accessibility lawsuits filed in the last 14 days from free public court data
  (CourtListener/RECAP search first; note where coverage is partial). Output a CSV with: case number, court, filing
  date, plaintiff firm, defendant name, defense counsel if listed, defendant website.
- For each defendant, detect whether the site runs on Shopify, record the theme and whether an overlay widget is
  installed, run an automated accessibility scan (axe-core or pa11y) on the home page, a product page and the cart, and
  record the three most serious failures in plain language. Take a contact email from the site's own contact page only.
- Count how many new Shopify defendants appear per week. The plan assumes about 20-30. If the real number is under 10,
  tell me immediately; the idea is dead on pool size alone.
- Build a second list: 15 defense attorneys who appear repeatedly as defense counsel in these cases, and 15 Shopify
  agencies that do not advertise accessibility work.

**2. Prove delivery before selling it.**
- On a free Shopify development store using the default theme, run the full job once with a timer: scan, fix the theme
  code, write the re-test report. Tell me exactly which steps you did and which I must do by hand (the keyboard pass and
  the NVDA screen-reader pass are mine). The plan assumes 26 founder hours per deal; report the real number.

**3. Draft the offer.**
- A one-page offer: scope (up to 15 templates), what is excluded (checkout, third-party apps, any legal outcome), price,
  the 60-day fix guarantee limited to theme-level issues in the listed templates, payment terms (50% upfront).
- An outline of a service agreement with a liability cap at the fee paid. Mark it clearly as a draft for a lawyer to
  review; do not present it as legal advice.
- A sample re-test report built from the practice run in step 2.

**4. Draft the outreach.**
- Three versions of the email to a newly sued merchant: under 120 words, plain, names three specific failures found on
  their site, makes no legal claims, offers the sample report, asks for a reply rather than a call.
- One email to defense attorneys (a remediation resource for their clients, sample report attached) and one to Shopify
  agencies (white-label remediation).
- A tracking sheet with one row per contact and the kill criteria at the top.

Finish by showing me the first ten prospects, the three email versions and the one-page offer side by side, and wait for
my go-ahead before anything is sent.
