# 13 — Creator program (operating manual)

The creator program is PillPath's main growth engine: real GLP-1 users post short videos about how they use the app, and we pay per video plus view bonuses, mostly after Apple pays us.

- **Follows:** [`00-decisions.md`](00-decisions.md) (wins on any conflict). Strategy: [`PLAN.md` §5.2 and §7](../../research/1m-plan/PLAN.md).
- **Companion files:** [`legal/creator-agreement.md`](../legal/creator-agreement.md) (contract template), [`content/creator-brief.md`](../content/creator-brief.md) (one-page brief sent to every creator), [`content/creator-tracker-template.csv`](../content/creator-tracker-template.csv) (tracker columns).
- **Owner:** the founder in M1–M2. The creator manager takes over day-to-day work from M3 (December 2026, see §12). The founder always approves payouts, retainers and endings.
- **Months** are calendar months (00-decisions §9): M1 = October 2026, M2 = November 2026 … M12 = September 2027.
- **Legal and tax content in this file is information, not legal or tax advice.** Have a lawyer review the agreement and an accountant confirm tax handling before the first payout.

---

## 1. Goals, targets and unit-economics guardrails

### 1.1 What the program must deliver

1. **Installs at a cost the model can carry:** at least 2 installs per 1,000 views, at about $1.43 per 1,000 views once videos average 50,000 views (retainers included), so each creator-driven install costs about $0.72 and never more than $1.00.
2. **Revenue per 1,000 views above the Gate 2 floor:** at least $3 of first-year revenue per 1,000 creator views (target $4 or more; the plan's funnel implies about $7.80).
3. **Enough active creators for the New Year push:** 36 active in January 2027, the biggest weight-loss month of the year.
4. **Zero compliance incidents that reach a regulator or a platform:** every paid post disclosed, no medical claims, no dosing advice.

### 1.2 Monthly targets (model)

Formulas: videos = active creators × videos per creator (3 in October, then 6); views = videos × average views per video; installs = views × 2 ÷ 1,000; creator pay = videos × ($20 + view bonus at the average) × (1 + retainer uplift).

| Month | Model month | New signings | Signed to date | Active creators | Paid videos | Avg views per video | Creator views | Installs (2 per 1,000) | Creator pay (formula + retainers) | Pay per 1,000 views | Cost per install |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oct 2026 | M1 | 13 | 13 | 3 (seed) | 9 | 10,000 | 0.09M | 180 | $225 | $2.50 | $1.25 |
| Nov 2026 | M2 | 15 | 28 | 10 | 60 | 25,000 | 1.5M | 3,000 | $2,400 | $1.60 | $0.80 |
| Dec 2026 | M3 | 20 | 48 | 22 | 132 | 38,000 | 5.0M | 10,032 | $7,696 | $1.53 | $0.77 |
| Jan 2027 | M4 | 12 | 60 | 36 | 216 | 50,000 | 10.8M | 21,600 | $15,444 | $1.43 | $0.72 |
| Feb 2027 | M5 | 8 | 68 | 40 | 240 | 50,000 | 12.0M | 24,000 | $17,160 | $1.43 | $0.72 |
| Mar 2027 | M6 | 8 | 76 | 40 | 240 | 50,000 | 12.0M | 24,000 | $17,160 | $1.43 | $0.72 |
| Apr–Sep 2027 | M7–M12 | ~8 a month (replacements) | — | ~40 | ~240 a month | 50,000 | ~12M a month | ~24,000 a month | ~$17,160 a month | $1.43 | $0.72 |

These rows are the finance model's (15-financial-model §1.1): pay per video = $20 + $1 per 1,000 views above 5,000 at the month's average views, plus a 10% uplift from December for top creators on retainers (§5.3). Web commission is on top (§5.1): about $38k over the year in the model.

How to read it:
- **October** is a seed test. Posting starts at launch (Tue 20 Oct 2026), so each seed creator posts about 3 videos. Their first video each is prepaid ($60 in total, from the $200 launch budget, PLAN §6.1). The 10 other October signings start posting in November.
- **Pay per 1,000 views is higher before January** because the $20 base fee dominates when videos are small (a 10,000-view video costs $25, which is $2.50 per 1,000). It settles at about $1.43 once average views reach about 50,000. A cost per install above $1.00 is accepted in October only.
- **Signed to date vs active:** about half of signed creators are active in a given month (slow starters, pauses, endings). Sign ahead of need, especially in December for the New Year campaign (Sat 26 Dec 2026 – Sun 10 Jan 2027). Creator posts are pre-booked for 26 Dec – 15 Jan (12-content-playbook).
- **Averages hide a long tail.** Most videos get a few thousand views and a few get hundreds of thousands. The pay formula (§5) is built for that: small videos cost little, and big ones are capped.
- If the finance model changes these inputs, update this table first.

### 1.3 Program guardrails (reviewed every Monday, decided at each pay period)

| Metric | How it's calculated | Target | Act when |
|---|---|---|---|
| Installs per 1,000 creator views | Adjusted attributed installs ÷ 7-day views × 1,000 (§10.3) | ≥ 2.0 | Below 1.5 for 2 weeks: refresh the brief and hooks, and pause the bottom 20% of creators |
| Creator cost per 1,000 views | Acquisition pay (base + view bonus + retainer and Ambassador fees; commission excluded because it's a share of revenue already earned) ÷ 28-day views × 1,000 | ≤ $1.45 from January (model $1.43 including retainers; ramp in §1.2) | Above $1.50 for a pay period: freeze new retainers and review caps |
| Cost per install | Acquisition pay ÷ adjusted attributed installs | ≤ $0.72 plan, **$1.00 ceiling** | Above $1.00 for a pay period: stop new signings until it's fixed (also a Gate 3 criterion) |
| Revenue per 1,000 creator views | (Adjusted attributed installs × revenue per install) ÷ (creator views ÷ 1,000), as defined in 07-analytics. Use the latest cohort revenue per install from 07 (plan $3.92), and check against actual RevenueCat revenue by `attr_creator` at each statement date | ≥ $4 (plan ≈ $7.80) | Below $3: run the Gate 2 response (PLAN §7.3) |
| Creator spend as a share of revenue | All creator pay, including commission ÷ that month's revenue | ≤ 25% | Above 25%: pause the lowest-return creators first |
| Concentration | Largest single creator's share of creator installs | ≤ 25% | Above 25% for 2 pay periods: sign more creators in that niche |

The daily digest (07 §5) reports these metrics on unadjusted, lower-bound installs. The decisions in this document use adjusted installs (§10.3).

**Gates that use creator data** (00-decisions §9; PLAN §7.3):
- **Gate 2, Wed 11 Nov 2026:** at least $3 of revenue per 1,000 creator views.
- **Gate 3, Sat 26 Dec 2026:** 15 or more active creators and creator installs costing $1.00 or less.
- **Gate 4, Fri 22 Jan 2027:** the New Year result. With $35–70k of M4 revenue, double the creators and pause paid ads. Under $35k, start the backup niche while keeping PillPath running.

### 1.4 When to pause a creator (summary; full rules in §11)

Judge a creator only after at least **4 videos and 20,000 total views**. Before that, check only compliance and fraud. Pause a creator when any of these is true:
- revenue per 1,000 views is below $2 over the last 4 videos;
- adjusted cost per install is above $2.00 (twice the ceiling) over the last 4 videos;
- installs per 1,000 views are below 1.0 over the last 4 videos;
- median views are below 3,000 across 6 videos (the $20 base alone would then cost more than $6.67 per 1,000 views);
- there's a compliance breach they have not fixed in time (§9.5: 24 hours for serious claims, 48 hours for disclosure), or a second strike of any kind;
- there's an unexplained fraud signal (§10.5);
- they post fewer than 4 videos in two pay periods in a row without telling us.

---

## 2. Ideal creator profile and scoring

### 2.1 Who we want

A **US adult who is really taking a GLP-1 medication** and films their real routine: mornings, meals, side effects and check-ins. They talk to camera or voice over, post at least twice a week, reply to comments, and are liked because they're honest.

Priority segments, in order:
1. **Daily-pill users:** the Wegovy® pill and Foundayo™. It has no dominant brand yet, although MeAgain and Shotsy now market pill features (17 §1), so aim for at least 40% of active creators here.
2. **Switchers** moving from a weekly shot to a pill, or the other way round.
3. **50+ and Medicare starters.** The Medicare GLP-1 Bridge ($50 copay) brought in a large group of older adults, and this audience trusts peers. Hashtag #glp1over50.
4. **Weekly-shot users** (Zepbound®, Mounjaro®, Wegovy®, Ozempic®, compounded) whose content is about food, protein and routine.

Never sign: anyone under 18 or with an audience that looks mostly under 18; clinics, telehealth or pharmacy brand accounts (these are businesses, not creators); accounts that sell or point to gray-market "research peptides" or "DM me for a source"; accounts that teach microdosing or dose changes; accounts with a pattern of shaming bodies or promoting extreme restriction.

Licensed clinicians (nurses, NPs, dietitians and so on) who are also GLP-1 users are welcome, but they post **as users**. No "as a nurse, I recommend…" and no clinical advice in paid posts.

### 2.2 The 100-point scoring rubric

Score from the creator's public profile before the first DM. Confirm the audience items from their analytics screenshots at signing. **Three items are gates: a 0 on "real GLP-1 user", "brand safety" or "no medical misinformation" means no, whatever the total.**

| # | Criterion | Points | How to score |
|---|---|---:|---|
| 1 | **Real GLP-1 user** (gate) | 20 | 20: currently taking one, visible across several posts over 2+ months (routine, pen or pill pack, pharmacy updates). 12: clearly taking one but started less than 2 months ago. 0: no evidence. |
| 2 | **Niche fit** | 15 | 15: on the Wegovy pill or Foundayo and posts routines, food or side effects. 11: weekly-shot user posting routines, food or progress. 6: general weight-loss or fitness content with occasional GLP-1 posts. 0: unrelated. |
| 3 | **Followers, 2k–100k** | 10 | 10: 5k–50k. 7: 2k–5k or 50k–100k. 0: outside the range (an exception needs founder approval). |
| 4 | **Posting frequency, at least 2 a week** | 10 | 10: 4+ posts a week over the last 4 weeks. 7: 2–3 a week. 0: fewer than 2 a week. |
| 5 | **Engagement, at least 3%** | 15 | Median of the last 10 videos: (likes + comments + shares) ÷ views. On Instagram, if views are hidden, use (likes + comments) ÷ followers. 15: 6%+. 10: 4–6%. 6: 3–4%. 0: under 3%. |
| 6 | **US audience share** | 10 | From their analytics (TikTok: Analytics → Viewers → locations; Instagram: Insights → audience → top countries). 10: 70%+ US. 6: 50–69%. 0: under 50%. Before you have screenshots, estimate from US references (insurance, pharmacies, Medicare) and score 6 at most. |
| 7 | **Comment quality** | 10 | 10: real questions about meds, food or side effects, and the creator replies. 5: mostly generic praise. 0: bot-like (emoji-only, repeated phrases, giveaway spam). |
| 8 | **Brand safety** (gate) | 5 | 5: no hate, harassment, explicit content, drug-sourcing, or pile-ons against other creators. 0: any of these. |
| 9 | **No medical misinformation history** (gate) | 5 | 5: no dosing advice, no microdosing tutorials, no "cure" or anti-medical claims, no unapproved-product promotion. 0: any of these. |
| | **Total** | **100** | |

**Thresholds:** 75 or more: DM today, in priority order. 60–74: DM. Under 60: log it as `sourced` with a note, and don't DM. If you're signing faster than the budget allows, raise the threshold instead of signing more creators.

---

## 3. Sourcing

### 3.1 Daily quota and routine

- **30 DMs a day, Monday to Saturday** (about 180 a week). From M3, the creator manager does Monday to Friday and the founder covers Saturday if needed.
- **Routine (about 75 minutes):** 40 minutes finding and scoring about 40 candidates, 25 minutes sending 30 DMs, 10 minutes on follow-ups due today (§4.2, §4.3). Log every candidate in the tracker the moment you score them (status `sourced`, then `contacted`).
- **Inbound applications:** the Creators page form on the website (`https://<domain>/creators`, 03 §11) stores applications in D1 `creator_applications`, kept for up to 24 months (06). Score them with the same rubric every weekday before sending outbound DMs, and reply within 2 business days (§4.5–§4.7).
- **Planning funnel (replace with real rates after 2 weeks):** 30 DMs → about 6 replies (20%) → about 1.5 signed (25% of replies) → about 1 active creator. That gives about 23 new active creators a month, which is more than the targets in §1.2 need. Use the headroom to be selective.

### 3.2 TikTok search strings

Type these into TikTok search, open the **Videos** tab, and set the filter to recent posts (this month, or the last 3 months). Open profiles from videos posted in the last 14 days.

- Daily pills: `wegovy pill day 1` · `wegovy pill week 2` · `wegovy pill morning routine` · `wegovy pill 30 minutes` · `wegovy pill side effects` · `oral wegovy` · `starting the wegovy pill` · `foundayo` · `foundayo week 1` · `foundayo side effects` · `orforglipron` · `glp1 pill` · `rybelsus weight loss journey`
- Switchers: `switched from shot to pill` · `wegovy pill vs shot` · `zepbound to wegovy pill` · `ozempic to pill`
- Food and protein: `what i eat in a day glp1` · `glp1 protein` · `high protein glp1 meals` · `glp1 no appetite what i eat` · `food noise glp1`
- Weekly shots: `zepbound week` · `mounjaro journey` · `wegovy journey` · `ozempic journey` · `compounded tirzepatide journey` · `shot day routine`
- Older starters: `glp1 over 50` · `glp1 over 60` · `medicare glp1` · `wegovy at 60`

### 3.3 Hashtags (TikTok and Instagram)

`#wegovypill` `#oralwegovy` `#foundayo` `#orforglipron` `#glp1pill` `#glp1journey` `#glp1community` `#glp1support` `#glp1over50` `#glp1over40` `#zepbound` `#zepboundjourney` `#mounjaro` `#mounjarojourney` `#ozempicjourney` `#wegovyjourney` `#semaglutidejourney` `#tirzepatidejourney` `#glp1protein` `#foodnoise` `#glp1sideeffects` `#rybelsus`

**Instagram:** search each hashtag and keyword above, open the Reels results, and favor accounts whose last 3 Reels are less than 2 weeks old. Instagram's "Suggested for you" on a good creator's profile often surfaces two or three more.

### 3.4 Qualification checklist (2 minutes, before any DM)

- [ ] At least 2 posts in the last 60 days show they're taking a GLP-1 now.
- [ ] 2k–100k followers.
- [ ] 2 or more posts a week over the last 4 weeks.
- [ ] Median engagement of 3% or more on the last 10 videos.
- [ ] Comments come from real people asking real questions.
- [ ] The audience looks mostly US.
- [ ] Clearly an adult; content isn't aimed at minors.
- [ ] No dosing advice, microdosing tutorials, "DM me for a source", or gray-market peptide links.
- [ ] No brand-safety problems in the last 3 months of posts.
- [ ] Note any competing app they promoted in the last 30 days. That doesn't disqualify them at Launch tier; just record it.
- [ ] Score ≥ 60. Log the score, then DM.

### 3.5 Tools to add later, and when

| Tool | What it's for | Adopt when |
|---|---|---|
| **SideShift** (about $299 a month in PLAN §6.2; check current pricing) | A marketplace of short-form creators, typically paid per video or per view | Revenue ≥ $20k a month **and** manual sourcing can't keep up: DM reply rate below 10% for 2 weeks, or fewer than 20 qualified candidates a day, **and** the creator manager is in place to run it. |
| **JoinBrands** (check current pricing) | UGC marketplace. Useful for ad-ready videos, not only posts on creators' own channels | Paid ads are live and passing the payback rule (PLAN §5.6, from M4), and you need more ad creatives than creators' 90-day usage rights provide. |
| Platform creator marketplaces (TikTok One, Instagram's creator marketplace) | Free search by audience and category | From M2, if our category is eligible there (§9.2). |

For any tool, check that its terms let us keep our disclosure and content rules (§9), our pay-after-Apple timing (or that we can fund any escrow it requires), and our attribution (§10). Never pay a platform's upfront escrow with money needed for payouts that are already owed.

---

## 4. Outreach scripts

**Rules for every message:**
- **Personal:** mention one real video and one specific detail from it.
- **Short:** DMs stay under 80 words.
- **One ask:** no pressure and no scripts. Creators only post if they genuinely like the app.
- **Send from an honest account:** a PillPath-branded account, or the founder's own account that says "founder of PillPath". Never from an account that looks like a patient.
- **Stay under spam filters:** no links in the first DM, space DMs out across the hour, and never paste identical text.
- **Never:** promise health results, offer pay for App Store reviews, or message anyone who looks under 18.

Log every message in the tracker (`dm_date`, then follow-up dates in `notes`).

### 4.1 First DM (day 0)

> Hi [first name]! Your [specific video, e.g. "week 3 on the Wegovy pill"] video was so real, especially [one detail]. I'm [your name], and I'm building PillPath, an iPhone app for GLP-1 pills and shots: a pill timer, protein from a photo, and side-effect tips. Want premium free to try? If you like it, we pay $20 per video plus view bonuses. No script, only your honest take. No pressure at all!

### 4.2 Follow-up 1 (day 3, only if no reply)

> Hi [first name], bumping this in case it got buried! Happy to set you up with free PillPath premium so you can try it on your [morning pill / shot day] routine for a week. You only post if you genuinely like it. Either way, love your content!

### 4.3 Follow-up 2 (day 7, the last one)

> Last note from me, promise! If trying PillPath free and getting paid per video ever sounds good, just reply "yes" and I'll send the details. If now's not the time, no worries at all. Rooting for you on your journey!

No reply after day 7: add "no reply" to `notes` and don't contact them again for 60 days.

### 4.4 Email version (for creators with an email in their bio)

**Subject:** Paid collab? PillPath (GLP-1 pill + shot app) · or · Loved your [video topic] video

> Hi [first name],
>
> I'm [your name], founder of PillPath, an iPhone app for people on GLP-1 pills and shots. It times the Wegovy® pill's 30-minute wait, estimates protein from a photo of your plate, and logs side effects with tips.
>
> Your [specific video] stood out, especially [detail]. Would you like to try premium free for a week? If it fits your routine, here's the deal:
> - $20 per video (4+ a month), plus $1 per 1,000 views above 5,000, up to $250 extra per video
> - 25% of web subscriptions from your link
> - free premium for life
>
> No script: just your honest take, with #ad on paid posts. Pay follows Apple's payout calendar, and I'll send you the exact dates.
>
> Interested? Reply here or DM [@brand handle].
>
> [Your name] · PillPath · creators@<domain> · [business postal address]
> Not interested? Reply "no" and I won't email again.

Commercial email rules (CAN-SPAM) call for an accurate subject line, a valid postal address and honoring opt-outs. This is information, not legal advice.

### 4.5 Replies to the 10 most common questions and objections

1. **"What's your rate?" / "My rate is $X."**
   > Totally fair! Everyone starts on the same terms: $20 per video plus $1 per 1,000 views above 5,000 (up to $250 extra per video), plus 25% of web subscriptions from your link. A 48k-view video pays $63. From December, our top creators can move to monthly retainers ($300–1,200) with guaranteed views. Want to start there and see how your videos do?

   Don't change the formula in M1–M2. For a creator scoring 85+ who insists, the founder may offer a retainer from December, after their first 4 videos. Apart from the 3 seed fees and a retainer's 20%, nothing is paid up front.
2. **"When and how do I get paid? Why so late?"**
   > Apple pays app makers about 33 days after each of its fiscal months ends, and we pay you within 5 days of that. So a video posted in late October is paid in early December. When our web sales allow it, we pay weekly instead. You get a statement for every period, paid by PayPal, Wise or bank transfer.
3. **"Do I have to be exclusive?"**
   > Nope! You can work with other brands. The only ask is that each PillPath video is honest and about PillPath. Exclusivity only comes with our Ambassador tier later, and it's paid extra.
4. **"I don't really use apps." / "I track in my notes."**
   > Honestly, that's the best test! Try it for a week on your normal routine. If it doesn't earn a spot on your phone, don't post, and no hard feelings. We only want videos from people who actually like it.
5. **"Can I say it helped me lose weight?"**
   > Please share your real journey, but don't credit PillPath for weight loss. It's a tracker; your results come from your treatment and your work. Say what it actually does for you, like "it keeps my protein on track" or "I stopped messing up my 30-minute wait". If you mention your numbers, make clear they're yours, not what everyone gets.
6. **"Do I have to follow a script? Do you approve videos?"**
   > No script. You get a one-page brief with talking points and a few rules (disclosure, no medical advice). We may ask to preview your first 2 videos, only to check those rules, never to change your style.
7. **"Do I really need #ad?"**
   > Yes, on every PillPath video, even if all you got is free premium. It's required by the FTC and by the platforms. Turn on the "Paid partnership" label and start your caption with #ad. Audiences are used to it, and it protects you.
8. **"I'm on shots (or compounded), not the pill."**
   > Perfect. PillPath works for weekly shots too: shot-day reminders, site rotation, protein and side effects. Just show the parts you'd really use.
9. **"Is my health data safe? Do you sell data?"**
   > Good question! Your logs are stored on your phone, we don't sell data, and there are no ad trackers in the app. Meal photos and coach chats are processed to answer you and aren't stored on our servers. Full details: [privacy policy link].
10. **"Do I have to show my face, body or weight?"**
    > Not at all. Show your phone screen, your food or your routine. What you share about your body and health is always your choice. We'll never ask for before/after photos or your weight.

### 4.6 When we decline them

> Thanks so much for your interest in PillPath! Right now we're focusing on creators whose audience is mostly [in the US / on the GLP-1 pills], so it's not a fit at the moment. I'll keep your details and reach out if that changes. Wishing you the best on your journey!

Never share their score. Never argue or explain a brand-safety decision. Set status `ended` with the note "declined by us".

### 4.7 When they say "not now" or "no"

"Not now":
> No problem at all, thanks for letting me know! Would it be OK if I checked back in [a month / after the holidays]? Either way, I'll keep cheering you on.

Keep status `replied` and add the note "not now; recontact [date]".

"No":
> Totally understand, thanks for replying! I won't message again. All the best on your journey.

Set status `ended` with the note "declined by creator". Don't contact them again unless they reach out.

---

## 5. Offer tiers and payment formulas

### 5.1 Included in every tier

- **Free lifetime premium.** Granted as a lifetime promotional entitlement (§7). It stays after the partnership ends, unless we end it for a breach.
- **A personal App Store offer code** (for example `SARAH`) that gives their followers a **14-day free trial** of the annual plan (`pillpath.premium.annual`, $49.99 a year after the trial). They also get a **bio link**, `https://<domain>/r/<CODE>`, which goes straight to the App Store, and a **web link with ref** (`?ref=<CODE>` works on any page of our site; §7).
- **25% commission on web subscriptions** from subscribers attributed to them (§10.2). It's 25% of each payment the subscriber makes in their first 12 months (after refunds and chargebacks, excluding sales tax), while the agreement is in effect. Round each payment's commission to the cent. An annual web plan at $49.99 pays **$12.50**. A monthly web plan at $12.99 pays **$3.25** for each month paid. Web checkout is US only and has no weekly plan (00-decisions §5).
- **The brief, a direct line to us, and fast answers.**

### 5.2 Launch tier (M1–M2; also where every new creator starts later)

**Pay per video** = **$20** + **$1 × (full thousands of views above 5,000)**, capped at **$250** of bonus.

In spreadsheet form: `20 + MIN(250, MAX(0, FLOOR((V - 5000) / 1000)))`

**V** is the video's views on day 28 after posting. If the same video is posted on both TikTok and Instagram, add the two view counts together: it's one video, with one $20 base and one cap.

**What counts as a paid video:**
- An original TikTok video or Instagram Reel of at least 15 seconds.
- PillPath is clearly shown or discussed.
- The disclosure is correct (§9.1).
- It stays live for at least 60 days.

**Limits and exclusions:**
- **Volume:** minimum 4 videos per pay period; we pay for at most 10 per pay period unless we agree to more in writing.
- **Not counted:** views bought by boosting (TikTok Promote, Instagram boost), and views after day 28. Boosting a PillPath post needs our written OK, because a boosted post becomes an ad under the platforms' ad policies.
- **Not paid unless agreed:** Stories, Lives and photo posts. They still need disclosure.

**Worked examples:**

| Views at day 28 | Base | View bonus | Pay for the video | Cost per 1,000 views |
|---:|---:|---:|---:|---:|
| 3,200 | $20 | $0 | $20 | $6.25 |
| 5,900 | $20 | $0 (only 900 above 5,000) | $20 | $3.39 |
| 12,400 | $20 | $7 | $27 | $2.18 |
| **48,000** | **$20** | **$43** | **$63** | **$1.31** |
| 180,000 | $20 | $175 | $195 | $1.08 |
| 255,000 | $20 | $250 (cap reached) | $270 | $1.06 |
| 1,200,000 | $20 | $250 (capped) | $270 | $0.23 |

**Worked month:** a creator posts 6 videos in a pay period, with day-28 views of 4,000; 9,000; 15,000; 36,000; 48,000; 190,000 (302,000 in total, an average of about 50,000).
- Base: 6 × $20 = **$120**.
- View bonus: $0 + $4 + $10 + $31 + $43 + $185 = **$273**.
- Acquisition pay: $393, which is **$1.30 per 1,000 views**.
- Web commission: 3 annual web subscriptions (3 × $12.50) + 2 monthly payments (2 × $3.25) = **$44.00**.
- Total for the period: **$437.00**.

### 5.3 Growth retainer (from M3, December 2026)

**Who is eligible** (all of these must be true):
- 8 or more paid videos and 150,000 or more total views with us;
- in the top 20% of active creators by revenue per 1,000 views over the last 2 pay periods;
- no compliance strikes in the last 60 days;
- passes the **economics test**: their trailing revenue per 1,000 views is **at least 2.5 times** the retainer's price per 1,000 guaranteed views. For example, $6.00 or more is needed for the $2.40 tier.

**Terms:** a monthly fee **F** ($300–1,200 per pay period) covers an agreed number of videos and a **guaranteed total G of day-28 views**, priced at about $2–3 per 1,000.

| Fee F | Videos | Guaranteed views G | Price per 1,000 guaranteed views |
|---:|---:|---:|---:|
| $300 | 6 | 120,000 | $2.50 |
| $600 | 6 | 250,000 | $2.40 |
| $900 | 7 | 400,000 | $2.25 |
| $1,200 | 8 | 600,000 | $2.00 |

**How it's paid:**
- **Upfront:** 20% of F on the first Friday of the pay period (the next business day if that's a holiday), once the month's plan is agreed.
- **Balance:** 80% of F × MIN(1, actual views ÷ G), paid within 5 days of Apple's payout for that period.
- **Overage:** $1 per full 1,000 views above G, capped at 50% of F.
- **Also:** web commission and free premium continue. The per-video Launch formula doesn't apply while a creator is on a retainer. If fewer than half the agreed videos are posted, we deduct the upfront from the next payout.
- **Resizing:** below 70% of G for 2 pay periods in a row: back to Launch terms or a smaller retainer. At 130% or more of G for 2 periods, and still passing the economics test: offer the next tier.

**Worked examples** ($600 retainer, G = 250,000):
- **310,000 views:** $120 upfront + $480 balance + $60 overage = **$660**, which is $2.13 per 1,000.
- **175,000 views:** $120 upfront + $480 × 175/250 = $336 balance, so **$456** in total, which is $2.61 per 1,000.

Retainers cost more per view than the Launch formula. They buy guaranteed, planned volume (for example, the New Year window) and keep top creators from being poached. Only offer one when the creator's revenue per view pays for it (the economics test), and only while the program stays under the $1.50 per 1,000 views ceiling (§1.3). **Retainer and Ambassador fees together may not exceed 40% of a pay period's creator budget.** "Top 20%" is the most who can qualify, not a quota.

### 5.4 Ambassador tier (top 5)

**Who is eligible:**
- 3 or more months with us, including 2 or more pay periods on a Growth retainer;
- in the top 5 by attributed first-year revenue over the last 2 pay periods;
- no compliance strikes in the last 90 days;
- passes the economics test.

So the first Ambassadors start around February 2027.

**Terms:**
- **Term:** fixed for 3 pay periods, then renewable. After the fixed term, either side may end with 30 days' notice. Either side may end immediately for a material breach.
- **Retainer:** $1,000–1,500 per pay period for 8–10 videos, with guaranteed views at about $2.00 per 1,000 (for example, $1,250 buys 625,000 views).
- **Category exclusivity:** for the term plus 30 days, no paid or gifted partnerships with competing apps. That means GLP-1 medication trackers and companion apps, food, protein and calorie-tracking apps, and weight-loss coaching apps. Telehealth, pharmacy, food and fitness brands remain allowed.
- **Exclusivity fee:** +20% of the retainer, paid with the upfront portion each period.
- **Payment:** upfront = 20% of the retainer + the exclusivity fee. The balance, overage and commission work as in the Growth tier.
- **Extras:** early access to new features (TestFlight), a monthly 20-minute feedback call, and credit on our website if they want it.

**Worked example** ($1,250 retainer, G = 625,000, exclusivity fee $250). At 700,000 views: upfront $250 + $250 = $500; balance $1,000; overage $75. Total **$1,575**, which is $2.25 per 1,000 views, plus commission.

### 5.5 Formula reference (for the payouts tool, 08 D3)

**Per video (Launch tier):**
- `views` = day-28 views summed across platforms, minus any boosted views.
- `base` = 20 if the disclosure is verified, otherwise 0 (held until fixed).
- `bonus` = `MIN(250, MAX(0, FLOOR((views - 5000) / 1000)))`.
- Pay for at most 10 videos per pay period, the first 10 by post date, unless a written exception is logged.

**Per pay period (retainer tiers):**
- `upfront` = 0.20 × `F`; Ambassadors add `excl` = 0.20 × `F`. Both are paid on the first Friday of the period.
- `balance` = 0.80 × `F` × `MIN(1, SUM(views) / G)`.
- `overage` = `MIN(0.50 × F, FLOOR(MAX(0, SUM(views) - G) / 1000))`.
- If fewer than half the agreed videos are posted, deduct `upfront` from the next payout.

**Commission (per web payment `p`):**
- `p` is net of refunds and excludes tax. It counts only for customers whose `attr_creator` = the code, and only in the subscription's first 12 months.
- Commission = `ROUND(0.25 × p, 2)`, rounding half up.
- Pay in the weekly Friday run once the payment is at least 14 days old. Totals under $25 roll over, and any remainder goes on the period statement.

**Timing:**
- A video's pay period is the Apple fiscal month that contains its post date (table in §6.2, confirmed against Apple).
- Pay date = Apple's payment date + up to 5 days: the next Friday, or the next business day after a holiday.

**Deductions and money format:**
- Refunds and chargebacks on commissioned payments, fraud holds (§10.5), and upfront clawbacks.
- All amounts in USD, rounded to cents. Report totals per creator per pay period.

---

## 6. Payment operations

### 6.1 Pay periods follow Apple's fiscal months

- **Why:** Apple pays developers **about 33 days after the end of each Apple fiscal month**, usually on a Thursday. We use Apple's fiscal months as our pay periods, so each creator statement is funded by exactly one Apple payment. The standard promise is: **paid within 5 days of Apple's payout for the period in which the video was posted.**
- **Estimated calendar:** Apple's fiscal year 2027 starts on Sunday 27 September 2026. Months run Sunday to Saturday in a 5-4-4-week pattern each quarter, and the payout comes 33 days after the month ends. The dates below come from that pattern and agree with published third-party calendars.
- **Always use Apple's own dates.** Read the exact dates from **Apple's fiscal calendar** in App Store Connect (Payments and Financial Reports, and the fiscal calendar in App Store Connect Help) and correct the table if they differ. Apple sometimes pays a period early around the holidays.
- **Payout conditions:** Apple pays only once your balance is above its minimum payment threshold and your banking and tax details are complete. The deposit can take a business day or two to show up.
- **Day 28 always arrives in time.** The day-28 view count for the last video of a period falls 5 days before Apple pays for that period, so every statement uses final numbers.

### 6.2 Payout calendar, October 2026 – March 2027 (estimated; confirm against Apple)

| Pay period (Apple fiscal month) | Dates (Sun–Sat) | Weeks | Last day-28 count | Statement sent | Apple pays (Thu) | Creators paid (target) | Latest date (Apple + 5 days) | Retainer 20% upfront |
|---|---|---:|---|---|---|---|---|---|
| Oct 2026 | 27 Sep – 31 Oct 2026 | 5 | Sat 28 Nov | Mon 30 Nov | Thu 3 Dec 2026 | Fri 4 Dec | Tue 8 Dec | — |
| Nov 2026 | 1 Nov – 28 Nov 2026 | 4 | Sat 26 Dec | Mon 28 Dec | Thu 31 Dec 2026 | Mon 4 Jan 2027 (Fri 1 Jan is a holiday) | Tue 5 Jan | — |
| Dec 2026 | 29 Nov – 26 Dec 2026 | 4 | Sat 23 Jan 2027 | Mon 25 Jan | Thu 28 Jan 2027 | Fri 29 Jan | Tue 2 Feb | Fri 4 Dec 2026 |
| Jan 2027 | 27 Dec 2026 – 30 Jan 2027 | 5 | Sat 27 Feb | Mon 1 Mar | Thu 4 Mar 2027 | Fri 5 Mar | Tue 9 Mar | Mon 4 Jan 2027 |
| Feb 2027 | 31 Jan – 27 Feb 2027 | 4 | Sat 27 Mar | Mon 29 Mar | Thu 1 Apr 2027 | Fri 2 Apr | Tue 6 Apr | Fri 5 Feb 2027 |
| Mar 2027 | 28 Feb – 27 Mar 2027 | 4 | Sat 24 Apr | Mon 26 Apr | Thu 29 Apr 2027 | Fri 30 Apr | Tue 4 May | Fri 5 Mar 2027 |

**What this means for a creator:**
- **Launch-day video:** posted Tue 20 Oct 2026, counted on Tue 17 Nov, paid Fri 4 Dec. The 3 seed creators already got their $20 when they posted, so their December payment covers the rest.
- **Black Friday:** posts on Fri 27 or Sat 28 Nov fall in the November period (paid in early January). Posts on Sun 29 or Mon 30 Nov fall in the December period (paid Fri 29 Jan).
- **New Year window** (26 Dec – 10 Jan) spans two periods. Sat 26 Dec is in December (paid Fri 29 Jan). Sun 27 Dec onward is in January (paid Fri 5 Mar).
- **The wait is 5–9 weeks from posting to payment.** Say so clearly before signing, and share this table.

### 6.3 Weekly payments from web revenue

- **Commission is paid weekly by default** (Fridays), because it's a share of web cash we've already received. A payment qualifies once it's 14 days old and hasn't been refunded or disputed. Weekly amounts under $25 roll into the next week, and any rolled-over balance is paid with the next period payout.
- **Base and view bonus can also move to weekly** when web (Stripe) revenue allows. On a weekly schedule, a video is paid on the Friday after its day-28 count. Only do this if, after paying, the web balance still covers 2 weeks of fixed costs plus everything owed in the next 14 days. Decide at the start of each pay period, tell creators in writing, and never pay later than the standard date.
- **Retainer balances** always follow the standard (Apple) schedule.
- **Clawbacks:** refunds or chargebacks on web payments that already earned commission are deducted from the next payouts.

### 6.4 Statements and invoicing

- **We self-bill.** On the statement date in §6.2, each creator gets a statement numbered `PP-[creator_id]-[YYYY-MM]` (for example `PP-CR001-2026-10`). It lists each video (URL, post date, day-28 views, base, bonus), any retainer lines, commission lines, deductions, the total, the pay date and the payment method.
- **Disputes:** creators have 2 days to flag an error. Pay the undisputed amount on time, and pay any corrected amount within 5 days of resolving it.
- **The statement is the invoice.** Creators who run a business may send their own invoice quoting the statement number.

### 6.5 Payment methods

| Method | Best for | Notes |
|---|---|---|
| **US bank transfer (ACH)** | US creators | Cheapest. Send from the business bank account once the LLC exists (00-decisions §1). |
| **PayPal** | US creators who prefer it | Fees depend on the account and funding source, so agree in writing who bears any receiving fee. PayPal business payments are generally reported to the IRS by PayPal on Form 1099-K (see §6.6). |
| **Wise** | Non-US creators | Low currency-conversion cost; pay in USD or local currency. |

- **Never** pay in cash, gift cards or crypto.
- **Payment details** come only from the secure onboarding form. Confirm any change on a second channel (email plus DM), because scams that redirect payouts are common.
- **The founder approves every payout run.**

### 6.6 Tax forms and 1099-NEC (information, not tax advice; confirm with an accountant)

- **US creators: collect Form W-9 before the first payment.** No W-9, no payment. Paying without a taxpayer ID would require 24% backup withholding.
- **Non-US creators: collect Form W-8BEN** (W-8BEN-E if they invoice through a company). Pay for services performed entirely outside the US is generally not US-source income, so usually nothing is withheld.
- **Form 1099-NEC:**
  - **When:** file it with the IRS and give a copy to each US contractor you paid at least the threshold in a calendar year.
  - **Threshold:** **$2,000 for payments made in 2026.** It was $600 for payments through 2025, and it's indexed for inflation from 2027.
  - **Payment date, not video date:** payments are counted by the date you paid them. The November 2026 period, paid in January 2027, counts toward 2027. Few creators will pass $2,000 in 2026, because only the seed fees, the October-period payout and any weekly payments land in 2026.
  - **Deadline:** 31 January of the following year. For 2026 payments that's **Mon 1 Feb 2027**, because 31 Jan 2027 is a Sunday.
  - **How to file:** e-file through the IRS's free IRIS portal or a 1099 service. E-filing is required once you file 10 or more information returns in a year.
- **Payments through PayPal (goods and services) or by card** are generally reported by the processor on Form 1099-K. Don't also report them on 1099-NEC.
- **Free premium:** ask your accountant whether to include its value (list price $49.99 a year) in reported totals.
- **State rules:** some states have their own contractor-reporting rules (for example, California's DE 542).

### 6.7 Record keeping

Keep these for **at least 4 years**, in a private folder per creator (`creators/[creator_id]/` in a private cloud drive, **never in the code repository**):
- the signed agreement and any schedules or changes;
- statements and payment confirmations;
- view evidence for every paid video (screenshots or screen recordings);
- each post's URL plus a screenshot showing the disclosure;
- compliance notes, fix requests and fixes;
- monthly exports of attribution data (offer-code redemptions, onboarding-answer counts, web purchases).

**Handling sensitive data:**
- **W-9 and W-8BEN forms contain taxpayer ID numbers.** Collect them through a 1099 service's secure form request, or an encrypted upload. Never collect them by DM or email attachment, and never put them in the tracker.
- **Access:** only the founder and the creator manager can open creator records.
- **Deletion:** delete personal data once the retention period ends.

---

## 7. Onboarding checklist

Target: **first post within 10 days of the "yes"**. Pre-launch seed creators use the TestFlight external beta (from Sun 11 Oct 2026) so they have used the app for 7 days by launch day. Seed posts go live only once the app is live on the App Store (target Tue 20 Oct 2026); if launch slips, the posts slip with it.

| # | Step | Done when | Tracker field |
|---|---|---|---|
| 1 | **Agreement signed.** Fill in [`legal/creator-agreement.md`](../legal/creator-agreement.md) and its Schedule A (tier, rates, code, link), then send it for e-signature. | Countersigned PDF is in `creators/[creator_id]/` | `signed_date`, status `signed` |
| 2 | **Tax form.** W-9 for US creators, W-8BEN for non-US creators, collected through the secure form (§6.7). | Form received and checked (name matches the payee) | `w9_received` |
| 3 | **Payment details** (ACH, PayPal or Wise) through the secure onboarding form, never by DM. | Details saved; test payment not needed | `notes` |
| 4 | **Audience screenshots:** locations, age split, and views on the last 10 videos. Re-score rubric items 5–6. | Score confirmed | `score`, `engagement_rate` |
| 5 | **Free premium.** The creator installs PillPath, finishes onboarding, and sends us their RevenueCat app user ID (the support ID; see §14, open item 1). They must never redeem their own creator code, because it would count as one of their own installs. In the RevenueCat dashboard, open that customer and grant the `premium` entitlement for **Lifetime**. If they reinstall or change phones, look up the new ID and grant it again. Fallback: an App Store one-time-use offer code for a free year, repeated yearly. | The creator sees premium unlocked | `notes` |
| 6 | **Personal offer code** (can only be created once v1.0 is approved; see 10-app-store-listing). Apple allows at most 10 active offers per subscription, so all creators share **one offer** (05 §1): in App Store Connect → PillPath → Subscriptions → PillPath Premium → `pillpath.premium.annual` → Offer Codes, the offer `CR-TRIAL14` (new subscribers, free for 2 weeks) holds **one custom code per creator**, `<CODE>`. App Store Connect reports redemptions per custom code; custom codes expire after at most 6 months, so diary the renewal. Codes use capital letters and numbers only, 40 characters at most, because they double as the `ct` and `?ref=` token (07 §6). Example: `SARAH`; if it's taken or rejected, add digits (`SARAH14`). Set the highest redemption limit App Store Connect allows, and diary a reminder before any expiry. No drug names or result claims in codes (no `WEGOVY`, no `LOSE20`). **Add the creator to the remote-config `creators` list** (03 §6) so onboarding autocompletes their name. | Code redeems for an Apple Account that has never subscribed; the creator appears in the onboarding autocomplete | `offer_code` |
| 7 | **Links.** **Bio link:** `https://<domain>/r/<CODE>`. It redirects to the App Store campaign link (`ct=<CODE>`) with the custom product page that matches their angle (10 §6): pill → `cpp_pill`, food/protein → `cpp_protein`, side effects → `cpp_sidefx`, 60+ → `cpp_medicare`, general journey → `cpp_creators`. **Web link with ref:** `https://<domain>/?ref=<CODE>` (the ref works on any page, 07 §6). **For followers who already have the app:** `https://apps.apple.com/redeem?ctx=offercodes&id=<APP_ID>&code=<CODE>`. | Every link tested inside the TikTok and Instagram in-app browsers | `web_ref` |
| 8 | **Brief sent:** [`content/creator-brief.md`](../content/creator-brief.md) with their code and link filled in, plus the payout calendar (§6.2). | Creator confirms they've read it | `notes` |
| 9 | **7-day try-out** on their own routine before the first paid post (genuine experience, §9.3). | Day-7 check-in message sent | `notes` |
| 10 | **First-video review window.** For their first 2 videos, the creator sends the draft (file or private link) before posting. We reply within 1 business day (the agreement allows up to 2) and check only the compliance list in §9. After posting, confirm the disclosure label is on and take a screenshot. | Two reviewed posts live | `video_url`, `post_date`, status `active` |
| 11 | **Weekly habit:** every Monday, the creator sends screenshots (or a screen recording) of views for each video posted in the last 28 days. | First screenshots received | `views_7d`, `views_28d` |

---

## 8. Creative brief summary and video concepts

The full one-page brief is [`content/creator-brief.md`](../content/creator-brief.md). The short version: **show the app doing a real job in your real routine, in the first 3 seconds.**

**The four features and the content pillars they map to:**

| Pillar | Feature on screen | What it proves |
|---|---|---|
| **P1 Pill routine** | Pill timer: tap "I took my pill" → lock-screen countdown (Live Activity) → "food, drinks and other meds at 7:04 AM". Foundayo: same-time daily reminder. Shots: shot-day reminder and site rotation. | It fixes a daily job that's easy to get wrong |
| **P2 Protein** | Snap your plate: photo → protein, fiber and calorie estimate, plate score, one suggestion; the daily protein ring | Eating enough protein on a tiny appetite is doable |
| **P3 Side effects and food noise** | One-tap side-effect log, reviewed tips, the Ask coach (with guardrails), the daily food-noise 1–10 check-in | You're not alone, and you can see your patterns |
| **P4 Progress and doctor visits** | Weight trend (numbers optional), the one-tap Transformation Reel, the doctor-ready PDF | Your journey, organized and yours |

**Angle notes:**
- Angle A, "Never ruin a dose again", is the strongest creator hook.
- Angle C, "Nausea on day 2?", works as "here's what I log and what helped *me*".
- Angle B's wording ("Keep the muscle, lose the fat") is for brand accounts only, after dietitian review. Creators talk about protein **habits**, never muscle or fat-loss outcomes.

### 8.1 Twelve video concepts (talking points, not scripts)

| # | Concept | Pillar | Show on screen | Talking points | Watch-outs |
|---|---|---|---|---|---|
| 1 | My 30-minute pill morning | P1 | "I took my pill" → lock-screen countdown → first coffee at the time shown | What your morning looks like; what you do during the wait; how you used to lose track | Only the medication-guide rule (empty stomach, up to 4 fl oz of plain water, wait 30 minutes). Foundayo users show the same-time reminder instead. |
| 2 | The things that almost messed up my dose | P1 | Timer and reminder | Real mistakes (coffee too soon, lost track of time, vitamins at the same time) and what changed | Rules only from the official medication guide. "What if I messed up?" → "ask your pharmacist" |
| 3 | Pill vs shot: my routine (not medical advice) | P1 | Pill timer next to shot-day reminder and site rotation | What changed day to day after switching, or why you chose one; the app handles both | Never compare how well the drugs work. The switch was your prescriber's call |
| 4 | Guess the protein | P2 | Snap a plate → estimate → suggestion | Your guess vs the estimate; the suggestion you got | Call it an estimate |
| 5 | What I eat when nothing sounds good | P2 | Protein ring filling across a day of small meals | Small portions, how you fit protein in, the one swap that helped | No calorie targets; no "I barely eat" framing |
| 6 | Hitting my protein range on a tiny appetite | P2 | Protein range in the plan, ring, nudges | How your range was set (from your details, editable), 3 swaps, how it feels | Say "my clinician or dietitian may set a different target". Never tell viewers to eat more protein (kidney caution) |
| 7 | Week [N] side effects, honestly | P3 | One-tap log plus the tip that helped you | What you felt, what you logged, which tip helped, when you called your clinician | No treatment advice. Serious symptoms → "contact your clinician or seek care now" |
| 8 | My food noise, 1 to 10 | P3 | Daily slider and the weekly chart | What food noise was like before and now, and your chart | The app measures food noise; don't say it reduces it |
| 9 | What I ask the coach, and what it won't answer | P3 | A real Ask question; a dose question routed to the pharmacist or medication guide | The kind of questions you ask, one useful answer, why you like that it stays in its lane | Real, unedited answers only |
| 10 | My [N]-week check-in | P4 | Weight trend (numbers optional), streaks, protein days hit, food-noise chart | How the routine is going, what you're proud of, what's hard | "My results, not typical." Never credit the app for weight loss |
| 11 | Getting ready for my doctor's appointment | P4 | Doctor-ready PDF: weeks on medication, weight trend, side-effect log, dose consistency | Why you bring it; what's useful to have written down | Don't suggest your doctor endorses the app |
| 12 | Making my progress reel | P4 | The one-tap Transformation Reel | Making it, and how it felt to see the whole journey; photos are optional and stay on your phone | Before/after is your choice in your own post. We never use it in ads. On TikTok, keep the focus on the routine (§9.2) |

**Hooks that work in the first 2 seconds:** "My pill timer says coffee at 7:04" · "I guessed 20 grams of protein. The app said…" · "Week 3 on Foundayo, honest side effects" · "What I log on shot day" · "Things I wish I'd set up on day 1 of the Wegovy pill". Keep hooks factual. No shock or shame hooks.

---

## 9. Compliance rules (hard rules; information, not legal advice)

**Why this matters to us:** under the FTC Endorsement Guides (16 CFR Part 255, revised 2023), an advertiser can be liable for what its paid endorsers say, and is expected to train them, monitor their posts and fix problems. The FTC's rule on fake reviews and testimonials, and its position that weight-loss claims need proof, apply too (PLAN §9). These rules go into every agreement (§4 and §5 of the agreement) and the brief.

### 9.1 Disclosure on every paid post

Every post that mentions PillPath while the creator has any material connection to us needs all three of these. That includes a post where the only benefit was free premium.
1. **The platform's label turned on:** TikTok "Content disclosure → Paid partnership"; Instagram/Facebook "Paid partnership" label.
2. **`#ad` at the very start of the caption**, not buried among hashtags or after "more".
3. **In the video itself:** on-screen text "#ad" or "Paid partnership with PillPath" in the first 3 seconds, or said out loud. On Lives, say it at the start and again every few minutes.

**Also:**
- The disclosure is in the same language as the post.
- A disclosure only in the bio doesn't count. Neither do vague tags like `#sp`, `#spon`, `#collab` or `#thanks` on their own.
- When we reshare a creator's post, we keep the disclosure.
- The creator manager checks every new PillPath post within 48 hours and saves a screenshot of the disclosure (§6.7). **A video isn't paid until its disclosure is correct.**

### 9.2 Platform policies: a gate before scaling TikTok

- **TikTok:** the Branded Content Policy (new version in effect from 31 Aug 2026) **prohibits branded content that promotes weight-loss products or services, or prescription drugs**. TikTok's weight-management rules (enforced from 8 Aug 2026) also target comparisons with GLP-1 medications, including coded references. Its Community Guidelines already make content about using GLP-1s for weight loss ineligible for the For You feed (12 §0.1).
  - **Default until the Day 1–2 policy check (08 H17) says otherwise:** paid creator posts run on **Instagram Reels, Facebook Reels and YouTube Shorts**, not TikTok. If H17 finds that a routine-and-protein tracker is allowed as TikTok branded content, run the October seed test below; if the text is unclear, ask TikTok for a written category decision first.
  - **Present PillPath as what it is:** a medication-routine, protein and side-effect tracker. Never pitch it as a weight-loss product, never promote any drug, and never use "nature's Ozempic"-style comparisons.
  - **Seed test (October):** the 3 seed creators post with the paid-partnership label on. Watch for policy notices, label rejections, removals or reach penalties for 14 days.
  - **If anything is flagged:** stop paid TikTok posts. Ask TikTok support (or TikTok One) for a written category decision, and move the paid program to Instagram/Facebook Reels and YouTube Shorts while you wait. The brand-run accounts continue.
  - **Hiding the disclosure is never an option.**
  - Re-read the policy text on the 1st of every month.
- **Meta (Instagram/Facebook):**
  - Weight-loss content is a restricted category. Creators must use the "Paid partnership" label.
  - When we run a creator's post as a Partnership Ad, Meta's ad policies also apply: adults only, no before/after images, no negative self-image, no specific weight-loss amounts, no time-bound claims.
  - Where a platform lets creators restrict branded content to 18+, they turn it on.
- **Ads built from creator videos** (Spark Ads, Partnership Ads, whitelisting, from M4) must also pass each platform's current healthcare, prescription-drug and weight-management ad policies. A drug name on screen can be fine in an organic post and still be rejected in an ad, so review every video against the ad policy before spending on it.

### 9.3 Content rules for every paid post

1. **Genuine personal experience only.**
   - Creators are real GLP-1 users and use the app for at least 7 days before their first paid post.
   - They only show features they have used, and they give their honest opinion. Mild criticism is fine.
2. **No promised or typical-results claims.**
   - No "you'll lose…", no "everyone", no "this app will make you lose weight".
   - Weight loss is never credited to PillPath.
   - If creators share their own numbers, they present them as *their* results, not typical ones.
3. **No medical claims.**
   - PillPath doesn't diagnose, treat, cure or prevent anything, doesn't reduce side effects, doesn't make a drug work better, and doesn't replace a clinician.
   - No claims about how well any medication works, and no drug-vs-drug comparisons.
4. **No dosing advice.**
   - No dose recommendations, titration schedules, dose splitting, "microdosing" or missed-dose advice. Missed doses always get: "follow your medication guide or ask your pharmacist."
   - A creator may state their own prescribed dose as a fact about them ("my prescriber has me on…").
   - Never imply the app calculates or suggests doses; it doesn't (00-decisions §11).
5. **No drug promotion or sourcing.**
   - No telling people where or how to get a GLP-1.
   - No telehealth, pharmacy or compounder links or codes in PillPath posts.
   - Nothing gray-market.
6. **No before/after images in paid ads.**
   - We never use before/after images, weight numbers or body close-ups in any ad (Spark Ads, Partnership Ads, whitelisting). Meta's and TikTok's weight-loss ad policies ban them.
   - Organic posts about the creator's own journey are **their choice**. We never ask for before/after content and never pay more for it.
7. **No disparaging competitors.**
   - Don't name or mock other apps, and don't say "better than X".
   - "I used to use a spreadsheet" is fine.
8. **No body shaming or disordered-eating framing.**
   - No "starving", no extreme restriction, no hooks that play on shame or insecurity.
9. **Trademarks.**
   - Name drugs only as what you take.
   - Never suggest that Novo Nordisk, Lilly or any drug maker endorses PillPath.
   - Our supplied on-screen text uses ® / ™ on first use (00-decisions §6).
10. **No incentivized reviews.**
    - We never pay or reward anyone for App Store ratings or reviews, and creators never offer followers anything for them (FTC; Apple rules).
11. **Accurate app facts.**
    - Annual is $49.99 after a 7-day free trial, or 14 days with the creator's code. Monthly is $12.99 and weekly is $5.99.
    - Say "Cancel anytime in Settings", never say "free" without "free trial", and make clear it's iPhone-only for now.
12. **Other people's privacy.**
    - No showing other people's faces or health details without their consent.

### 9.4 Crisis language

Creators and our team **never counsel**. We point to real help, calmly, every time.

- **Serious physical symptoms** in a comment or DM (severe stomach pain that won't go away, vomiting you can't stop, signs of dehydration, trouble breathing or swallowing, an allergic reaction):
  > That sounds serious. Please contact your prescriber now. In an emergency, call 911.
- **Self-harm or suicide:**
  > I'm really glad you said something. Please call or text 988 (the Suicide & Crisis Lifeline) or call 911 if you're in danger right now.

  If the post suggests immediate danger, report it to the platform too.
- **Eating-disorder behavior** (purging, starving, extreme restriction): encourage them to talk to their clinician, and point to 988 if they're in crisis. Don't debate food choices.
- **The creator's own crisis or health emergency:** pause all PillPath content at once and check in kindly. There are no posting obligations while paused. Pay everything owed on schedule.
- **Never use crisis stories** in content, ads or marketing.

### 9.5 Enforcement

| Issue | What the creator must do | Pay | Strike? |
|---|---|---|---|
| Disclosure missing or wrong | Fix within **48 hours**: edit the caption or label, or delete and repost if the in-video disclosure is missing | Not paid until fixed | 1st time: warning. Repeat: strike |
| Serious claim: promised results, medical claim, dosing advice, drug sourcing | Remove the post within **24 hours** | Not paid | Strike |
| Minor factual slip (old price, missing ®) | Fix at the next edit | Paid | No |
| Fake views, bots, or refusing to remove dangerous content | — | Not paid; unpaid bonuses withheld | End immediately |

Two strikes end the partnership (§11.5). Log every issue and fix in `notes` and in the creator's folder.

---

## 10. Tracking and attribution

PillPath has **no attribution SDK** (00-decisions §3), so attribution is built from first-party signals. None of them is perfect. Used together, and reconciled every week, they are good enough to make pay and keep/pause decisions.

### 10.1 Signals

| Signal | Where it comes from | Per creator? | Strength | Weakness |
|---|---|---|---|---|
| **Onboarding answer** (the "who told you about us?" question) | 01 Screen 12, "How did you find PillPath?" (TikTok · Instagram · Facebook · YouTube · … · Other). After a social answer, an optional "Creator name or code" field autocompletes from the remote-config creator list (03 §6). The screen can't be skipped. The answer is saved as RevenueCat subscriber attributes `attr_source` and `attr_creator` (05 §9), which work without analytics consent (07) | Yes (`attr_creator`) | The main signal; it also ties later purchases, App Store or web, to the creator | Self-reported; many people pick "TikTok" and leave the name blank |
| **Offer-code redemptions** | App Store Connect → Subscription Offer Redemption Report (redemptions per code, by day). After a redemption the app sets `attr_creator` to the code if it was empty (05 §7) | Yes | Hard evidence of a trial started because of the creator | Only counts people who type the code; App Store purchases only |
| **Creator link** | `https://<domain>/r/<CODE>` redirects to the App Store campaign link with `ct=<CODE>` (03 §7; 10 §6). App Store Connect → App Analytics → Campaigns shows page views, downloads and proceeds per `ct` | Yes | Doesn't depend on the survey | Only counts users who share analytics with developers; appears once a campaign has 5+ first-time downloads |
| **Web ref** | `?ref=<CODE>` on any `https://<domain>` page, e.g. `https://<domain>/?ref=SARAH` (07 §6) | Yes (visits) | Shows who sends web traffic (landing page, free tools) | Visits, not installs |
| **App Store sources** | App Analytics → Sources (App Referrer: TikTok, Instagram; Web Referrer) | No (program level) | Total installs arriving from social apps | Includes installs from our own brand-run accounts |
| **View screenshots** | Every Monday, a screenshot or screen recording of each video's views at day 7 and day 28 | Per video | The basis for pay | Can be faked; see §10.5 |

### 10.2 How credit works

- **Credit follows `attr_creator`.** It's set once, from the onboarding answer, or from the creator's offer code if no creator was named (05 §7). Each customer belongs to one creator, and the first one named wins.
- **Installs (07 §4):** an install counts for a creator if (a) the onboarding answer names them, (b) their code was redeemed, or (c) it's a campaign download with their `ct`. **Attributed installs are the larger of:**
  - (a) and (b) de-duplicated, which is the number of RevenueCat customers with `attr_creator` = their code;
  - (c).

  This is a **lower bound**: many viewers simply search for the app by name.
- **Trials, payers and revenue:** from RevenueCat, filtered by `attr_creator` (07 §5).
- **Web commission:** a web purchase carries the buyer's RevenueCat app user ID (05 §6). So each web transaction by a customer whose `attr_creator` is the creator's code is credited to that creator. In practice, this is what "web subscriptions bought through their link or code" means. We use no attribution SDK, so a link click on its own can't be tied to a purchase.

### 10.3 Weekly reconciliation (every Monday, about 30 minutes)

1. **Export the last 7 days of:**
   - new RevenueCat customers by `attr_creator` and by `attr_source`;
   - App Store campaign downloads by `ct`;
   - offer-code redemptions by code;
   - 7-day views per video.
2. **Attributed installs** per creator use the 07 rule (§10.2). Example: 74 new customers have `attr_creator = JENNY` (answers and code redemptions, de-duplicated), and there were 38 campaign downloads with `ct=JENNY`. Attributed = **74**.
3. **Program multiplier M (for decisions only).** Some creator-driven installs name no one: the person picks TikTok or Instagram and leaves the creator field blank.
   - **Formula:** M = 1 + (social answers with no creator named × creators' share of this week's social views) ÷ (sum of attributed installs across creators).
   - **Creators' share** = creator views ÷ (creator views + brand-account views).
   - **Limits:** keep M between 1.0 and 2.0.
   - **Example:** 900 unnamed social answers × 0.7 = 630; the sum of attributed installs is 1,400; so M = 1 + 630 ÷ 1,400 = **1.45**.
   - **Adjusted installs** = attributed × M. Use them for every guardrail and scorecard in this document. The daily digest (07 §5) keeps reporting the lower bound. No pay depends on installs.
4. **Cross-checks:**
   - App Referrer installs (TikTok, Instagram) against posting days.
   - Code redemptions against `attr_creator` counts. If redemptions run well above the attribute counts, check that the app sets `attr_creator` after a redemption.
5. **Update the tracker:** `installs_attributed` (adjusted), `trials`, `payers` and `revenue_attributed` (RevenueCat by `attr_creator`). When a creator posted several videos in the week, split these across the videos in proportion to their views.

**At each statement date** (§6.2), reconcile the web-commission lines and refunds against RevenueCat's web transactions.

### 10.4 Tracker definitions (match [`creator-tracker-template.csv`](../content/creator-tracker-template.csv))

- **One row per video.** A creator's pipeline row (sourced → signed) becomes their first video row. Copy the creator fields into each new video row.
- **Allowed values:**
  - `status`: `sourced` → `contacted` → `replied` → `signed` → `active`, `paused` or `ended`;
  - `tier`: `launch`, `growth` or `ambassador`;
  - `platform`: `tiktok`, `instagram` or `both`;
  - `w9_received`: `W-9`, `W-8BEN`, or blank if not yet received.

  Dates are YYYY-MM-DD, `engagement_rate` is a decimal (0.052 = 5.2%), and money is in USD without the $ sign.
- `views_7d`, `views_28d`: views at day 7 and day 28 after posting, summed across platforms if the same video was cross-posted. **Pay uses `views_28d`.**
- `revenue_attributed`: what attributed subscribers have paid to date (App Store + web), after refunds, before Apple/Stripe fees and taxes. This is the same basis as the plan's $3.92 per install.
- `base_fee`, `view_bonus`: Launch-formula amounts. For retainer creators, `base_fee` holds the video's share (by views) of the period's retainer (upfront + balance, plus any exclusivity fee), and `view_bonus` holds its share of any overage.
- `commission`: web commission credited to that video's period (split by views).
- `total_owed` = `base_fee` + `view_bonus` + `commission`.
- `cost_per_1k_views` = (`base_fee` + `view_bonus`) ÷ `views_28d` × 1,000. `cost_per_install` = (`base_fee` + `view_bonus`) ÷ `installs_attributed`. Both leave out commission, as in §1.3.
- `revenue_per_1k_views` = `revenue_attributed` ÷ `views_28d` × 1,000. This is the actual figure to date; it lags the 07 estimate while cohorts are young (see §11.2).

### 10.5 Fraud checks (weekly) and the response

| Signal | Check | Flag when |
|---|---|---|
| View spike with no installs | A video's 7-day views vs the creator's median; installs per 1,000; code redemptions that week | Views ≥ 5× their median, installs below 0.3 per 1,000, and no rise in code redemptions |
| Bot comments | The first 50 comments | 20% or more are generic, emoji-only or from empty accounts; bursts within minutes; a language that doesn't match the audience |
| Sudden follower jump | Follower count week on week (a public stats tracker such as Social Blade helps) | +20% in a week with no viral post to explain it |
| Geography mismatch | The video's viewer locations | Under 50% US, when their profile audience is mostly US |
| Screenshot doubts | Screenshot vs the public view count on their profile | Numbers don't match, or the image looks edited. Ask for a screen recording from the profile into the video's analytics |
| Paid boosting | "Promoted" labels; ad-like reach | Boosted views are excluded from pay (§5.2) |

**Response ladder** (private and factual; never accuse anyone publicly):
1. **Hold the view bonus** for that video. The base is still paid on schedule. Ask kindly for a screen recording of the video's analytics (traffic sources, viewer locations) within 5 days.
2. **If there's a real explanation**, such as a stitch by a big account or a For You page surge: pay the bonus and note it.
3. **If there's no explanation:** no bonus for that video, and a written warning (strike).
4. **Second unexplained flag, or confirmed bought views or bots:** end immediately (§11.5). Deactivate their custom code in App Store Connect, and withhold unpaid bonuses as the agreement allows.

---

## 11. Performance reviews: scale, keep, pause, upgrade, end

### 11.1 Weekly rhythm (PLAN §12)

- **Monday:** data pull and reconciliation (§10.3), scorecards, growth review with the founder, scale/keep/pause decisions, and a short note to each creator that includes the week's top brand-account hooks (12-content-playbook).
- **Wednesday:** compliance sweep of new posts (§9), plus a hook and concept refresh sent to all creators.
- **Friday:** payouts on payout weeks (§6.2), weekly commission (§6.3), new agreements.

### 11.2 The scorecard (per creator, last 4 videos, minimum 20,000 views)

| Signal | Scale | Keep | Watch | Pause |
|---|---|---|---|---|
| Revenue per 1,000 views | ≥ $6 | $4–6 | $2–4 | < $2 |
| Adjusted cost per install | ≤ $0.60 | $0.61–1.00 | $1.01–2.00 | > $2.00 |
| Installs per 1,000 views (adjusted) | ≥ 3 | 2–3 | 1–2 | < 1 |
| Compliance | Clean | Clean | One issue, fixed | Unfixed issue, or a 2nd strike |

**Revenue per 1,000 views** here uses the 07 formula (adjusted installs × current revenue per install ÷ views × 1,000). To catch audiences that install but don't pay, also compare the tracker's actual `revenue_per_1k_views` once videos are 35 or more days old. If it's under half the average of creators whose videos are the same age, treat that as a Watch signal.

**The rules:**
- **Pause** if any signal is in the Pause column, or if two signals sit in Watch for two weekly reviews in a row. Also pause for the reach, volume and fraud rules in §1.4.
- **Scale** needs revenue per 1,000 of $6 or more, cost per install of $0.60 or less, and clean compliance. Then ask for more videos (up to 10 per period) and put the creator on the retainer shortlist.
- **Watch:** send one new concept from §8.1 and a hook suggestion, and check again next week.
- **What pausing means:** no new paid videos from the next day. Compliant videos already posted are paid on schedule. The code stays active for 30 days, and free premium stays. A paused creator can come back after 30 days to test 4 videos of a new concept.

### 11.3 Upgrading to a retainer (at each statement date)

1. Rank active creators by revenue per 1,000 views over the last 2 pay periods. Shortlist the top 20% who meet every condition in §5.3.
2. Offer the tier whose price per 1,000 is no more than their revenue per 1,000 ÷ 2.5, and whose guaranteed views are about 90% of their recent monthly views, so they can beat it.
3. Check the caps: retainer and Ambassador fees at or below 40% of the period's creator budget, and the program at or below $1.50 per 1,000 views.
4. Send the offer:

> [Name], your videos were some of our best this month. Thank you! We'd love to move you to a monthly retainer: $[F] for [N] videos with [G] guaranteed views, 20% up front on [date] and the rest after Apple pays us. Your commission and premium stay the same. Want the details?

Ambassador invitations follow the same steps, using §5.4, and need founder sign-off.

### 11.4 Checklist before ending

Always end in writing. Give 7 days' notice under Launch and Growth terms, or follow the Ambassador terms. Pay everything owed for compliant posts on the normal schedule. Deactivate the custom code 30 days later (performance ending) or immediately (breach). Set the tracker status to `ended` and remove them from the creator update list.

### 11.5 Ending a partnership politely

**Performance or budget ending:**
> Hi [name], thank you so much for everything you've made for PillPath. We're changing our creator mix, so we're pausing new paid videos after [date]. Everything posted through then is paid on the usual schedule ([date]), your free premium stays, and your code keeps working for 30 days. It's been a real pleasure, and I hope our paths cross again.

**Breach ending** (after the strike rules in §9.5):
> Hi [name], as we discussed on [date], [issue] [wasn't fixed by the deadline / happened a second time], so we're ending our agreement under section [9] as of today. Please remove [post] if it's still up. Anything owed for compliant posts will be paid on [date]. Thank you for the work you did with us.

---

## 12. The creator manager (from M3, December 2026)

**Role:** a part-time independent contractor (about 20 hours a week) who runs the program day to day. The founder keeps money, contracts and rates: the founder approves every payout run and sends the money, signs agreements, and approves retainers, Ambassador invitations and endings. Hire around the $20k-a-month revenue step (PLAN §6.2), with a 2-week paid trial. Look for someone who knows the GLP-1 creator community (a former creator is ideal), writes warm, short messages, and is comfortable with spreadsheets.

**Responsibilities:**
- Sourcing and outreach: 30 DMs a day, Monday to Friday, plus follow-ups and replies (§3, §4).
- Onboarding (§7), sending the brief, and reviewing first videos.
- Weekly data pull, reconciliation and tracker upkeep (§10).
- Checking every new post within 48 hours for disclosure and claims, and requesting fixes (§9).
- Fraud checks (§10.5).
- Preparing statements and the payout file for the founder (§6).
- A weekly note to every active creator: what worked, one idea for next week.
- Planning seasonal pushes: pre-book creators for the New Year window by early December.

**No access to:** bank, PayPal or Wise sending, App Store Connect finance roles, or anyone's W-9 contents (they see only whether it was received, in the 1099 service).

**Weekly calendar:**

| Day | Focus | Hours |
|---|---|---:|
| Mon | Data pull and reconciliation; scorecards; growth review with the founder; notes to creators; 30 DMs | 5 |
| Tue | Sourcing and 30 DMs; follow-ups; onboarding | 4 |
| Wed | Compliance sweep and fix requests; hook and concept refresh to all creators; 30 DMs | 4 |
| Thu | Sourcing and 30 DMs; retainer conversations; fraud checks | 4 |
| Fri | 30 DMs; statements and payout file (on payout weeks); new agreements; weekly report | 4 |

**KPIs (reviewed monthly):**
- Active creators within ±10% of the §1.2 target.
- 5 or more paid videos per active creator per pay period.
- Adjusted installs per 1,000 views ≥ 2.0.
- Cost per install ≤ $1.00 (target $0.63).
- Revenue per 1,000 views ≥ $4.
- Median time from "yes" to first post ≤ 10 days.
- 100% of new paid posts checked within 48 hours, and zero unresolved compliance issues at month end.
- Fewer than 2% of statement lines corrected after sending, and 100% of payouts made by the deadline.
- DM reply rate ≥ 15%.

**Suggested pay:**
- **Base:** about **$1,000 a month**.
- **Install bonus:** **$0.02 per adjusted creator install** in the month, capped at $500. At January's 21,600 installs that's about $430.
- **Conditions:** the bonus is paid only if the program's cost per install is $1.00 or less and no compliance issue is left unresolved at month end.
- **Paperwork and review:** the manager signs a contractor agreement with confidentiality terms and gives a W-9. Review the pay after 3 months.

---

## 13. Creator-specific risks and mitigations

| Risk | Mitigation |
|---|---|
| **TikTok classifies PillPath paid posts as weight-loss or prescription-drug promotion** (Branded Content Policy from 31 Aug 2026) and rejects, removes or limits them | Position PillPath as a routine and nutrition tracker; follow the content rules in §9.3; run the October seed test (§9.2); fall back to Instagram, Facebook and YouTube for paid posts; keep the brand-run accounts going; re-read the policy monthly |
| **An FTC or state action over undisclosed or misleading endorsements** | Triple disclosure (§9.1), a 48-hour monitoring check, no pay until the post is fixed, a strike system, and records of every check (§6.7) |
| **A creator gives dosing advice or makes medical claims** | Screening (rubric gate), the brief, review of the first 2 videos, 24-hour takedowns, and ending the partnership on a second strike |
| **Fake views, bots, or edited screenshots** | Pay based on day-28 views with checks against public counts; the fraud ladder in §10.5; no pay tied only to installs we can't verify |
| **The 5–9-week wait for pay drives creators away** | Say so clearly before signing and share the calendar; prepaid seed fees; weekly commission, and weekly pay when web cash allows; never pay late |
| **Top creators get poached** by telehealth brands or competing apps | Growth retainers, Ambassador exclusivity (paid), quick and reliable payouts, early access, a real relationship |
| **Over-reliance on a few creators** | Concentration guardrail (≤ 25% of creator installs from one creator); keep sourcing 30 a day even when on target |
| **A creator stops taking the medication, has a health problem, or feels pressure to keep going** | Nothing ever requires a creator to start, continue or change a medication; pause kindly; posts about maintenance or stopping are fine if genuine |
| **A creator is involved in a controversy** (brand safety) | Rubric gate; the agreement's standards clause; pause immediately, end if needed; never argue in public |
| **Attribution errors lead to wrong keep/pause decisions** | Several signals, the program multiplier, a minimum-data rule (4 videos and 20,000 views), and monthly reconciliation with RevenueCat |
| **Budget overrun from viral hits or too many retainers** | $250 bonus cap per video, 10 paid videos per period, retainer and Ambassador fees ≤ 40% of the budget, program ≤ $1.50 per 1,000 views, creator spend ≤ 25% of revenue |
| **Cash crunch if Apple's payout is late or smaller than expected** | Pay periods mirror Apple's; the weekly option only when a web-cash buffer exists; statements promise Apple date + 5 days |
| **Contractor misclassification** | Creators choose how, when and what to film; no set hours; no exclusivity except paid Ambassador terms; no equipment or training requirements beyond the compliance rules |
| **A leak of creators' personal data** (tax IDs, payout details) | Collected through secure forms only; never in DMs, email or the tracker; minimum access (§6.7) |
| **A trademark complaint from a drug maker** | Nominative use only, no logos as the focus, no implied endorsement; drug names never in codes (§7, §9.3) |
| **Offer-code capacity or expiry runs out mid-campaign** | Maximum redemption limit, expiry reminders, a new batch before a big push (for example, early December for the New Year) |

---

## 14. How this program connects to the rest of the package

**Already specified elsewhere** (keep these in sync):
- The onboarding attribution screen and the RevenueCat attributes `attr_source` and `attr_creator`: 01 Screen 12, 05 §9, 03 §8.8.
- The remote-config creator list that powers the onboarding autocomplete: 03 §6 (`creators: [{code, name}]`). Add each creator when you onboard them (§7).
- "Have a code?" on the welcome screen, the paywall and Settings, and `attr_creator` set after a redemption: 05 §7.
- The creator redirect `https://<domain>/r/<CODE>`, the campaign links and the custom product page for each content angle: 03 §7, 03 §11, 10 §6.
- Naming: a creator code is uppercase and doubles as the `ct` and `?ref=` token (40 characters at most): 07 §6, 10 §6.
- The attribution rule and the revenue-per-1,000-creator-views metric: 07 §4.
- The Creators page and application form (`/v1/creators/apply`): 03 §10.5, 03 §11, 08 C7.
- The payout tool `tools/creators/payouts.py`, which reads the tracker and applies §5.5 and §6.2: 08 D3.
- The week's top brand-account hooks feed creator briefs every Monday: 12-content-playbook.

**Open items** (not yet covered by the other specs):
1. **Granting lifetime premium needs a way to read a creator's RevenueCat app user ID.** Add either a copyable support ID in Settings, or the ID in the prefilled "Contact support" email (01 Settings; the ID isn't health data). Until then, use the fallback in §7 step 5.
2. **Offer-code limits (resolved).** Apple allows up to 10 active offers per subscription, so the program uses one offer (`CR-TRIAL14`) with a custom code per creator (§7 step 6; 05 §1). App Store Connect still reports redemptions per custom code. The transaction may only carry the offer's reference name, so `attr_creator` comes from the onboarding answer and the `/r/<CODE>` link, with per-code redemption counts as the cross-check.
