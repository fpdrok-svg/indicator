# 12 — Content playbook (organic)

This is the operating manual for PillPath's brand-run content: the three educational TikTok accounts, their native Instagram versions, the YouTube Shorts channel, the Facebook page, and helpful participation in Reddit and Facebook groups.

- **[`00-decisions.md`](00-decisions.md) wins** on every conflict (prices, medications, timer rules, nutrition defaults, dates). Change a decision there first.
- Strategy background: [`research/1m-plan/PLAN.md`](../../research/1m-plan/PLAN.md) §2.1 (angles), §5.1 (brand accounts), §5.3 (Reddit and Facebook), §7 (gates), §12 (daily rhythm).
- Creator deals, paid ads and SEO pages have their own documents. This one covers content we make and post ourselves.

**Files this playbook runs on** (all in `pillpath/content/`):

| File | What it is | Count |
|---|---|---|
| `hooks.csv` | Slide-1 hooks, each paired to a slideshow body | 150 |
| `slideshows.csv` | Complete 7-slide outlines with caption and source | 60 |
| `calendar-30d.csv` | Posting calendar, Day 2 (Tue 29 Sep 2026) to Day 31 (Wed 28 Oct 2026) | 270 rows |
| `tips.json` | In-app tip library (bundled in the iOS app) | 100 |
| `coach_quick_replies.json` | Quick-reply chips for the in-app coach | 20 |

File formats are in Appendix B. Every factual line in these files is **pending dietitian review** (§14). Nothing ships until it is signed off.

---

## 0. The playbook on one screen

- **Three accounts, three jobs:** pill routines, protein, side-effect fixes. Openly branded as the PillPath team. Never posing as patients.
- **9 TikTok posts a day:** 3 per account at **07:30, 12:15 and 19:30 ET**, posted by hand. Instagram, Shorts and Facebook get native versions, never reposts.
- **Days 2–14:** angle test. Every account posts angle A, B and C once a day. **Day 14, 21:00 ET:** pick the winner. **Day 15 on:** every account's morning post uses the winning angle.
- **Hooks:** under 1,000 views (at 72 hours) after 3 tries → kill. Over 50,000 → 5 variations the next day.
- **Hard rules:** no dosing advice, no promised results, no before/after, a source on every fact, dietitian sign-off before any new fact ships, red flags always say "call your prescriber / seek care", crisis always gets **988** (and **911** for emergencies).
- **CTA:** soft, factual, last slide only. Never "this app will make you lose weight."
- **Money check:** revenue per 1,000 views = installs from the source × revenue per install ÷ (views ÷ 1,000). The plan needs about $4.

### 0.1 Platform policy constraints (read before the first post)

Two platform rules shape GLP-1 content. They were checked on 23 Sep 2026 through search summaries, because tiktok.com couldn't be opened from the research environment. Read the primary texts on Day 1 (08-build-plan H17) and record the result in 00-decisions §12.

1. **TikTok's Community Guidelines** (since 17 May 2024) make content about using GLP-1 medications *for weight loss* ineligible for the For You feed. Those videos stay up and can be found by search and followers, but they aren't recommended.
2. **TikTok's Branded Content Policy** (new version effective 31 Aug 2026) prohibits paid branded content for weight-loss products or services and for prescription drugs. Meta's branded-content rules also bar promoting drugs, and its health ad rules restrict weight-loss claims.

**What this means for our own accounts:**
- **Frame every post around the routine, food, protein, water, side-effect comfort and coverage** (the Medicare GLP-1 Bridge), never around weight loss. No scale numbers, "pounds down", goal weights, before/after, body checks or clothing sizes (§1.6).
- **No drug packaging, pens, pills or syringe emoji** in images. Name a medication only to state its label facts ("the Wegovy® pill's 30-minute rule").
- **Keep "weight loss" out of hooks, on-screen text and hashtags.** Say "progress", "plateau" or "the scale" instead. Where a medication-guide fact needs the words (for example, hair shedding after rapid weight loss), keep them on the fact slide and in the source line only.
- **Turn on the "Your brand" / promotional-content disclosure** on any post that shows the app.
- **Watch where TikTok views come from.** In TikTok Analytics, check the For You share of views for each account. If it stays under 20% across 5 straight days of posts while the Instagram, Facebook or Shorts versions do better, treat TikTok as suppressed:
  - make Instagram Reels and Facebook Reels the lead platforms (same content, native files);
  - keep posting on TikTok for search, with keywords in the caption and on screen;
  - judge Gate 1 (§11.5) on all platforms combined.
- **Paid creator posts** don't run on TikTok until 08 H17 clears it (13 §9.2).

The plan doesn't depend on TikTok: 15-financial-model §5.2 shows that a 25% loss of all installs still crosses $1M in month 12.

---

## 1. Content pillars

Each account owns one pillar. The evergreen themes rotate across all three.

### 1.1 Pillar 1 — Pill routines (account: `pill`)

**Job:** make the daily pill routine easy and error-free. This is PillPath's least-contested position (PLAN §1.4).

| Topic | What we can say (source) |
|---|---|
| Wegovy® pill 30-minute rule | Empty stomach; up to 4 fl oz of plain water; swallow whole; **wait 30 minutes** before food, drinks or other oral medicines (Wegovy® pill Medication Guide; 00-decisions §6) |
| Rybelsus® | Same 30-minute rule (Rybelsus® Medication Guide) |
| Foundayo™ any time | No food or water restrictions; take it any time of day. Picking the same time every day makes it easier to remember (Foundayo™ Medication Guide; 00-decisions §6) |
| Pill vs shot | Routine differences only: daily vs weekly, food and water rules, storage, travel, reminders, site rotation. **Never** which one works better. |
| Morning routines | What to do during the 30 minutes; coffee timing; other morning medicines (always "ask your pharmacist" for timing) |
| Weekly shots | Shot-day reminders, rotating the injection site, pen storage basics from the guides |

Slideshows: `ss_001`–`ss_016`. Launch post: `ss_008`.

### 1.2 Pillar 2 — Protein on GLP-1 (account: `protein`)

**Job:** help people eat enough protein on a small appetite.

| Topic | What we can say (source) |
|---|---|
| Daily range | 1.2–1.6 g per kg of adjusted body weight a day; 80–120 g/day as the simple default; **always** with the kidney caution (joint advisory ACLM/ASN/OMA/TOS 2025; Clinical Nutrition ESPEN 2026 review; 00-decisions §7) |
| Per-meal protein | Per-meal hint 0.3–0.4 g/kg adjusted body weight, roughly 20–40 g for many adults (00-decisions §7) |
| Small high-protein meals | Typical gram values from USDA FoodData Central, always "about" and "brands vary" |
| "What to eat when nothing sounds good" | Cold, mild, drinkable, tiny portions on a timer |
| Keeping muscle | Protein plus strength training at least 2 days a week (Physical Activity Guidelines for Americans) |
| Fiber and water | 25 g fiber, 64 fl oz water as editable defaults (00-decisions §7) |

Slideshows: `ss_017`–`ss_032`. Launch post: `ss_024`.

### 1.3 Pillar 3 — Side-effect fixes (account: `sidefx`)

**Job:** practical self-care from official patient materials, and a clear line for when to call.

| Topic | What we can say (source) |
|---|---|
| Week-by-week expectations | Only what the labels support: stomach side effects are **most common when starting and after dose increases**, most were **mild to moderate**, and they **often became less common over time**. Never invent day counts or durations. |
| Nausea | Smaller meals (split 3 meals into 4 or more), eat slowly, stop when full, bland low-fat foods (crackers, toast, rice), foods with water (soup, gelatin), skip fried, greasy or very sweet foods, don't lie down after eating, fresh air, clear or ice-cold drinks (Novo Nordisk and Lilly patient tips) |
| Constipation | Fluids, fiber added slowly, daily movement; ask the pharmacist before laxatives |
| Diarrhea and vomiting | Fluids first; dehydration can worsen kidney problems (medication guides) |
| Reflux, burping, bloating | Smaller meals, no lying down for 2–3 hours after eating, limit fatty, fried and spicy food and carbonated drinks (NIDDK); antacids wait 30 minutes on the Wegovy® pill or Rybelsus® |
| Fatigue, headache, dizziness, hair shedding | Check protein, fluids and sleep; know when to call |
| When to call a clinician | The red-flag list (§8.1 HR-8, Appendix A R-claims), worded to match the app's fixed red-flag cards in `prompts/redflag-rules.md` §3 ("contact your prescriber now or get urgent care"; 911; 988; Poison Control) |

Slideshows: `ss_033`–`ss_048`. Launch post: `ss_040`.

### 1.4 Evergreen themes (all accounts)

| Theme | Home account | Slideshows | Notes |
|---|---|---|---|
| Food noise | sidefx | `ss_049`, `ss_050` | An informal term, not a diagnosis. No shame. |
| Plateaus | sidefx | `ss_051`, `ss_052` | Weekly trend, not single days. Never "change your dose." |
| Keeping muscle | protein | `ss_053`, `ss_054` | Lean mass includes water and organs, not only muscle |
| Medicare GLP-1 Bridge explainer | pill | `ss_055`, `ss_056` | Re-check Medicare.gov and CMS before every use. Rules change. |
| Maintenance / "keep it off" | protein | `ss_057`, `ss_058` | Stopping is a plan made with the prescriber. Mention the in-app "Keep it off" program only after it ships (PLAN roadmap, month 3). |
| Appointments | pill | `ss_059`, `ss_060` | Questions to ask; the doctor-ready PDF |

### 1.5 Angles vs pillars

The **pillar** is the topic an account owns. The **angle** is the promise the hook makes (PLAN §2.1):

| Angle | Message | Native account |
|---|---|---|
| A — pill routine | "Never ruin a dose again" | pill |
| B — protein and muscle | "Keep your muscle on a GLP-1" | protein |
| C — side effects | "Nausea on day 2? Do this" | sidefx |
| E — evergreen | Food noise, plateaus, muscle, Medicare, maintenance | all |

The PLAN's angle slogans are for App Store screenshots. In brand posts we phrase them without promises (e.g. "Keeping muscle on a GLP-1 takes two habits, not one").

Every account can express every angle through its own topic. Example: the protein account's pill-routine angle is "Prep tonight so breakfast is ready when your pill timer ends" (`ss_025`). This lets the angle test (§5.6) compare angles without mixing them up with account differences.

### 1.6 What we never make

- Dose content of any kind: doses, schedules, titration, "microdosing", unit conversions, switching between drugs, missed-dose rules.
- Where to buy medicine, prices from specific sellers, compounded sources, telehealth or pharmacy recommendations.
- Which drug "works better" or "gives more weight loss".
- Before/after images, body close-ups, scales showing numbers, measuring tapes around waists, "what I eat in a day" at low calories.
- "Ozempic face" and other appearance-shaming trends.
- Anything aimed at people under 18.
- Posts that name, compare or mock competitor apps. Comparisons live only on the website's dated, sourced comparison pages (17 §5.3).

---

## 2. Account setup

### 2.1 Accounts to create (Day 1)

| Platform | Accounts | Type |
|---|---|---|
| TikTok | 3 (pill, protein, sidefx) | **Business account** (link in bio works from day 1 without a follower minimum; sounds come only from the Commercial Music Library, which is what a brand should use anyway) |
| Instagram | 3, same handles | Professional (business) account |
| YouTube | 1 channel, "PillPath", with 3 playlists (Pill routines, Protein, Side effects) | Brand channel |
| Facebook | 1 page, "PillPath" | Page |

TikTok allows several accounts, "but not to deceive" (TikTok Community Guidelines, Integrity and Authenticity). Ours are openly branded, so they qualify.

### 2.2 Handles (pick the first one free on both TikTok and Instagram)

| Pillar | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Pill routines | `pillpath.pilltips` | `pillpath.pillroutine` | `pillpath.dailypill` |
| Protein | `pillpath.protein` | `pillpath.proteintips` | `pillpath.glp1protein` |
| Side effects | `pillpath.sidefx` | `pillpath.sideeffects` | `pillpath.sidefxtips` |

- All options are 15–20 characters. TikTok usernames allow letters, numbers, underscores and periods, up to 24 characters, and can't end in a period. Instagram allows up to 30.
- YouTube: `@pillpath`, then `@pillpathapp`, then `@getpillpath`. Facebook page username: same order.
- If the product name changes (00-decisions §1 name checks), replace the `pillpath.` prefix everywhere.
- **No drug brand names** in handles, display names, bios or profile images. They imply affiliation.

### 2.3 Display names and bios

| Account | Display name (≤30) | TikTok bio (≤80 characters) | Length |
|---|---|---|---|
| pill | PillPath • GLP-1 pill tips | GLP-1 pill routines from med guides. Made by the PillPath team. Not med advice. | 79 |
| protein | PillPath • GLP-1 protein | Protein for small GLP-1 appetites. Made by the PillPath team. Not med advice. | 77 |
| sidefx | PillPath • side-effect tips | GLP-1 side-effect tips, sourced. Made by the PillPath team. Not medical advice. | 79 |

Instagram bios can be longer (up to 150). Add: "Education, not medical advice. Not affiliated with any drug maker." Example (130): *GLP-1 pill routines from med guides. Made by the PillPath team. Education, not medical advice. Not affiliated with any drug maker.*

YouTube and Facebook short intro (80): *GLP-1 tips from med guides, by the PillPath team. Education, not medical advice.*

Set names right the first time: TikTok limits how often you can change a name or username.

### 2.4 Profile image

- 1080×1080 PNG built from the **app icon art** (02-design-system: sunrise gradient with a path line curving into a capsule), so all accounts read as one brand.
- **Per-account ring:** a ring about 18 px wide in the account color: pill `brand.primary` #1E7F6E, protein `metric.protein` #3A6FF2, sidefx `metric.sideEffect` #C77A0A.
- A small pillar glyph at the lower right, inside the circle: clock (pill), fork (protein), check mark (sidefx).
- Keep everything inside the center 70% (circle crop). Check it is readable at 40 px.
- No faces, bodies, scales, syringes, tablets that look like a real brand's pill, or drug packaging.

### 2.5 Link-in-bio page

Host it on our own site (`https://<domain>/start`), not a third-party link tool, so no outside trackers see health-interest traffic. **No ad pixels on this page** (00-decisions §3).

Each profile links to the page with a neutral source code. Codes contain no health words (00-decisions §11, rule 3):

| Code | Source | Code | Source |
|---|---|---|---|
| `tt1` / `tt2` / `tt3` | TikTok pill / protein / sidefx | `yt1` | YouTube |
| `ig1` / `ig2` / `ig3` | Instagram pill / protein / sidefx | `fb1` | Facebook page |
| `rd1` | Reddit | `fg1` | Facebook groups |

Example: `https://<domain>/start?ref=tt1`.

Page contents, top to bottom:

1. **"PillPath — your GLP-1 companion. Built for the new pills, great for shots."**
2. **Main button.** Before launch: "Join the waitlist" (email only). From launch day: "Get PillPath on the App Store". This uses an App Store campaign link: `https://apps.apple.com/app/id<APP_ID>?pt=<PROVIDER_TOKEN>&ct=<ref>&mt=8`, so App Store Connect → App Analytics shows installs by source code.
3. **Free tools** (no sign-up): Wegovy® pill morning timer, protein target calculator, side-effect timeline by medication, pill vs shot comparison, Medicare GLP-1 Bridge explainer.
4. **Sources we use:** a link to the site's sources page (Appendix C).
5. **Who we are:** "Made by the PillPath team. We're not patients or clinicians. Not affiliated with Novo Nordisk, Lilly or any drug maker. Education only."
6. **Safety strip:** "Medical emergency? Call 911. In crisis? Call or text 988."
7. **Footer:** support@<domain>, privacy policy, consumer health data policy.
8. **Promo banner:** only inside the promo windows in 00-decisions §5. Remove it at 00:00 ET the day after.

### 2.6 Pinned posts

TikTok and Instagram each let you pin 3 posts. On Day 1 evening, before the first scheduled post (not counted in the 9 a day), publish and pin **"Who we are"** on all three accounts:

| Slide | Text |
|---|---|
| 1 | Who runs this account? The PillPath team. |
| 2 | We make PillPath, an app for people taking GLP-1 medicines. |
| 3 | We're not patients, and we're not your clinician. |
| 4 | Our tips come from medication guides and nutrition guidance. Every factual slide names its source. |
| 5 | We never give dose advice. Dose questions go to your prescriber. |
| 6 | Red-flag symptom? Call your prescriber. Emergency? Call 911. In crisis? Call or text 988. |
| 7 | Free tools and the PillPath app: link in bio. |

Second pin: pill → `ss_001` (30-minute rule), protein → `ss_017` (protein range), sidefx → `ss_038` (red flags). Keep `ss_038` pinned on the sidefx account permanently.

Third pin: from Day 8, the account's best post by views.

### 2.7 Settings and security

- **2-factor authentication** on every account. Passwords in a shared password-manager vault. Recovery codes stored offline.
- One sign-up email per account, using Cloudflare Email Routing addresses on our domain (e.g. `social-pill@<domain>`), all forwarded to the founder.
- **Posting is done by hand** (PLAN §5.1). No third-party auto-posters, bots, unofficial APIs or engagement tools. The platform's own scheduler (TikTok's, Meta Business Suite, YouTube Studio) is allowed where it supports the format.
- **Comment filters** (TikTok and Instagram): auto-hide "DM me", "telegram", "whatsapp", "cheap sema", "peptides", "research chems", links and phone numbers. Review hidden comments daily.
- **Audience:** where the platform offers adult-only audience controls, turn them on for posts about weight or body composition.
- TikTok sounds: Commercial Music Library only. Instagram and Facebook: licensed library audio for business accounts. YouTube: YouTube Audio Library.

---

## 3. Formats and exact specs

### 3.1 Photo carousel (the main format)

| Spec | TikTok (and Reels/Shorts frames) | Instagram and Facebook feed |
|---|---|---|
| Canvas | **1080×1920 PNG**, sRGB | **1080×1350 PNG** (4:5), rendered by the factory, not cropped |
| Slides | **7** (allowed range 6–8): hook, 5 value slides, CTA slide | Same 7 (Instagram allows up to 20; every slide must use the same ratio) |
| Text safe box | x 80–940 px, y 220–1520 px. Keep the top 220 px, bottom 400 px, right 140 px and left 80 px free of text (app UI covers them). | 70 px margin on all sides (the 3:4 profile grid trims about 34 px off each side) |

**Slide anatomy:**

1. **Hook slide.** The hook (≤12 words) in large type, plus a small account badge top-left inside the safe box ("PillPath • pill tips"). Add a small "Swipe →" cue near the bottom of the safe box.
2. **Value slides 2–6.** **One idea per slide, ≤25 words.** Number the items when it's a list. Every slide with a fact carries a source footer ("Source: Wegovy® pill Medication Guide") at the bottom of the safe box.
3. **CTA slide.** A real screen plus the CTA line (§6), and the footer "Education only. Not medical advice."
   - Before launch: the free web tool's screen.
   - Days 14–22: may show the beta app, labeled "Beta preview".
   - From launch: the live app's screen.

**Type** (sizes at 1080 px wide):

| Element | Size | Weight | Max |
|---|---|---|---|
| Hook | 88–110 px | 800 | 3 lines |
| Body | 58–66 px | 600–700 | 6 lines, about 26 characters per line |
| List numbers | 66 px | 800 | — |
| Source footer | 34–38 px | 500 | 2 lines |
| Account badge | 32 px | 700 | 1 line |

- Font: **Atkinson Hyperlegible**, designed for readability and a good fit for an older audience, or Inter. Both are free on Google Fonts. The app uses SF Pro (02-design-system), but Apple's license for SF Pro is limited to interface mockups, so marketing slides use one of these free fonts.
- Line height: 1.15 for the hook, 1.3 for body.
- Body text left-aligned.

**Color and contrast.** Colors come from the brand tokens in 02-design-system (light values):

| Role | Token and hex | Use | Contrast |
|---|---|---|---|
| Body text | `text.primary` `#101828` | All body text | ≈15–18:1 on the three backgrounds |
| Source footer | `text.secondary` `#475467` | Source lines | ≈6.7–7.7:1 on the three backgrounds |
| pill slides | `brand.primaryPressed` `#17685A` on `brand.primarySoft` `#E3F2EE` | Hook text, badge | ≈5.8:1 |
| protein slides | `metric.proteinText` `#2F5BD8` on `bg.canvas` `#F6F7F5` | Hook text, badge | ≈5.4:1 |
| sidefx slides | `state.caution` `#B54708` on `bg.surface` `#FFFFFF` | Hook text, badge | ≈5.4:1 |
| Red-flag slides | `state.danger` `#D92D20` border on a `state.dangerSoft` `#FEE4E2` panel; text `text.primary` | The "call now" slides | Text ≈14.7:1 |

On slides, use `metric.protein` and `metric.sideEffect` only for graphics such as rings and icons. They are too light for text on white; 02 itself uses `metric.proteinText` for protein numbers.

- **Minimum 4.5:1 for all text; 7:1 or more for body text.** The factory lint computes this and fails the render below it.
- Never put text directly on a photo. Use a solid panel at 90% opacity or more.
- Check every new template on a real phone at 50% brightness.

**Images and marks:**

- Text-first by default. Photos are allowed only if they are ours or licensed, and only of food or objects.
- Never: people presented as users, bodies, before/after, scales with numbers, syringe close-ups, drug packaging, brand logos, or AI-generated people.
- Brand names are nominative only, with **® / ™ on first use on each slide**: Wegovy®, Rybelsus®, Ozempic®, Zepbound®, Mounjaro®, Foundayo™, KwikPen®.

**File names:** `{date}_{account}_{slot}_{slideshow_id}_v{n}_{01-07}.png`, e.g. `2026-09-29_pill_AM_ss_001_v1_01.png`. Add `_ig` for the 4:5 set.

### 3.2 Screen-recording video (12–20 seconds)

| Spec | Value |
|---|---|
| File | 1080×1920, 30 fps, H.264 MP4, AAC audio |
| Length | **12–20 s** |
| Structure | 0–2 s: hook text on screen and the first tap. 2–15 s: at most 3 steps. 15–20 s: the result and the CTA line. |
| Voice-over | ≤45 words. The founder's own voice, or the platform's built-in text-to-speech. Never an AI voice or avatar presented as a person. |
| Captions | Burned in, 56 px or larger, inside the safe box. Platform auto-captions on too. |
| Pattern | "Snap lunch → protein estimate" (PLAN §5.1). Show the number the app actually returns for the real demo meal. **Never edit numbers.** Say "estimate" on screen. |

- **Before launch:** record the free web tools only. **Days 14–22:** a TestFlight "Beta preview" is allowed, labeled. **From Day 23:** the live app only. Never show UI that doesn't exist.
- Use a **demo account with sample data**, labeled "Demo data" on screen. No real user data. Avoid weight charts. If one must appear, keep it neutral and labeled, never framed as a result.
- Phone setup: Focus/Do Not Disturb on, no personal notifications, a plain wallpaper, full battery.

### 3.3 Comment-reply video

- Use the platform's "reply with video" to a **real** comment. **Never invent or plant a comment**, and never post "You asked" without one. If there's no real question, post the carousel instead.
- 10–20 s. Put the comment sticker in the upper part of the safe box. Answer in at most 3 points. Add a source line. The CTA is optional.
- **Privacy:** if the comment includes the person's own health details (dose, weight, diagnosis), don't show the sticker. Re-type the question in general words and don't use their name.
- Dose questions get the prescriber answer (T01). Never answer "should I go up".
- Kind tone. Never mock a commenter.

### 3.4 Stitch and duet rules

- **Default: stitch or duet only our own posts** (a "Part 2"), or official public-health, government or manufacturer educational videos where stitching is enabled and the content is accurate.
- **Never** stitch or duet: patients' personal stories, bodies or side-effect videos; grief or distress posts; minors; other brands' ads; or anyone, to mock or correct them personally.
- Misinformation gets a **standalone post** that addresses the claim, with no stitch and no names.
- Keep the stitched clip to 5 s or less and add our value in the rest. Never imply the stitched creator endorses PillPath.
- At most 1 stitch or duet per account per week in the first 30 days (the calendar uses Days 19 and 28).

### 3.5 Native versions for Instagram, YouTube Shorts and Facebook

- **Always upload the factory's original file.** Never a file downloaded from another platform (it carries a watermark).
- **Instagram carousel:** the 1080×1350 set. **Instagram Reel:** an MP4 built from the 9:16 slides (2.5 s per slide, about 17.5 s) or the screen recording. **Instagram Story:** the 1080×1920 hook slide plus a link sticker to `/start?ref=ig1|ig2|ig3`.
- **Originality rule:** since 30 April 2026, Instagram removes accounts from recommendations if most of what they posted in the last 30 days is content they didn't create. Rules for us:
  - At least 90% of each Instagram account's posts in any 30 days are our own material.
  - Never use the repost feature to fill a feed.
  - User or creator content only with written permission, credited, and materially edited with our commentary. At most 10% of posts.
- **YouTube Shorts:** 1080×1920 MP4, 15–25 s. Title ≤100 characters, using the hook. The description holds the source and says "Link on our channel page".
- **Facebook page:** the Reel MP4 plus a multi-photo post with the 4:5 set. Facebook captions can be longer, and the free-tool link can go directly in the post.

---

## 4. Posting cadence

### 4.1 TikTok: 3 posts per account per day, 9 in total

| Slot | Time (ET) | Why this time |
|---|---|---|
| AM | **07:30** | The morning routine. People taking the Wegovy® pill or Rybelsus® are in their 30-minute wait right after waking, which is a natural scrolling window for pill content. Medicare-age users start early. (06:30 Central.) |
| MID | **12:15** | Lunch break across time zones (11:15 Central, 10:15 Mountain, 09:15 Pacific), when meal and protein choices are being made. |
| PM | **19:30** | Evenings are usually the heaviest scrolling time. After-dinner reflux and nausea questions come up then, and people plan tomorrow. (16:30 Pacific.) |

- Post in the order pill → protein → sidefx, within 10 minutes of the slot time.
- Test time changes one slot at a time, for one full week. First candidate: PM 21:00 ET for Pacific viewers, after Gate 1.
- **Don't go above 3 posts per account per day** in the first 90 days. Quality and reply time matter more.

### 4.2 Instagram: 3 native pieces per account per day

| Time (ET) | Piece | What goes up |
|---|---|---|
| 07:45 | Story | Today's AM hook slide plus a link sticker |
| 12:30 | Carousel (4:5) | This account's best TikTok carousel from the last 48 hours, re-rendered at 1080×1350 |
| 19:45 | Reel | This account's best video, or best slideshow-as-video, from the last 48 hours |

On Days 2–3 there is no 48-hour history yet, so use the same day's AM post for the carousel and the Reel. Shorts and Facebook follow the same rule.

### 4.3 YouTube Shorts: 1 channel, 3 a day

08:00 (pill), 13:00 (protein), 20:00 (sidefx) ET. Each is that account's best TikTok from the last 48 hours as an MP4, added to the matching playlist.

### 4.4 Facebook page: 2 a day

- 09:00 ET: a Reel. Favor pill-routine and Medicare topics, since Facebook skews older.
- 19:00 ET: a multi-photo post with the full caption and the direct free-tool link.

Facebook groups are community work, not page posts (§10).

### 4.5 Daily totals

| Platform | New | Adapted | Total |
|---|---|---|---|
| TikTok | 9 | — | 9 |
| Instagram | — | 9 | 9 |
| YouTube Shorts | — | 3 | 3 |
| Facebook page | — | 2 | 2 |
| **Total** | **9** | **14** | **23** |

In M1 the founder works alone. If time runs short, drop Facebook first, then Shorts. **Never drop the lead platform's posts or comment replies** (TikTok by default; Instagram and Facebook if TikTok is suppressed, §0.1).

### 4.6 Time zone

All times are US Eastern. The calendar period (29 Sep–28 Oct 2026) is on EDT (UTC−4). DST ends **Sun 1 Nov 2026**. Keep posting at the same local ET times, and update any scheduler that stores UTC (EST is UTC−5).

---

## 5. Hooks and the testing loop

### 5.1 Hook rules

1. **≤12 words.** Six to ten is the sweet spot.
2. **Specific:** a number, a medication, a moment (morning, day 2, week 2) or an object (coffee, antacid).
3. **Curiosity:** open a question the slides answer. The slides must deliver what the hook promises.
4. **Compliant:** no promised results, no dose content, no fear-mongering, no shaming, no absolutes ("never feel sick again").
5. **Voice:** second person ("you") or team voice ("we built"). **Never first-person patient voice** ("I lost", "my journey").
6. Brand names carry ® / ™. Leading with the medication name helps search.
7. Each hook pairs with one slideshow body (`hooks.csv` `notes`: "pairs with ss_###"). A new hook for an existing body swaps slide 1 only.

### 5.2 Hook formulas

| Formula | Example (hooks.csv) |
|---|---|
| [Medication] has a [N]-minute rule. Here it is. | `h_001` The Wegovy® pill has a 30-minute rule. Here it is. |
| [Object] before [moment]? Read this. | `h_003` Coffee before your Wegovy® pill wait is over? Read this. |
| [Symptom] on [day]? Do this | `h_081` Nausea on day 2? Do this |
| What to eat when [situation] | `h_043` What to eat when nothing sounds good on a GLP-1 |
| [N] [things] with [number] | `h_045` 5 small plates with 20+ grams of protein each |
| [Surprising fact]. Here's the data. | `h_131` Not all the weight you lose is fat. Here's the data. |
| Who qualifies for [program]? | `h_135` Who qualifies for Medicare's $50 GLP-1 Bridge? |
| You asked: [real question] | `h_145` You asked: can I drink coffee with my Wegovy® pill? |
| We built [feature] | `h_015` We built a lock-screen timer for your 30-minute pill wait |

### 5.3 What counts as a try

- **One try = one TikTok post with that hook.** Instagram, Shorts and Facebook versions don't count.
- The number that decides is **views at 72 hours** in TikTok analytics. Also log 24-hour and 7-day views. These are the three checkpoints the hook tracker records (08-build-plan D2).

### 5.4 Kill, keep, promote, clone

| Result | Rule |
|---|---|
| **Kill** | After **3 tries**, if no try reached **1,000 views at 72 h**: mark the hook `killed` and never reuse it word for word. The body may get a new hook. |
| **Keep** | 1,000–9,999 views: keep it in rotation. Try the next post on a different slot or account. |
| **Promote** | 10,000–50,000 views: write 2 variations within 3 days. |
| **Clone** | Any try over **50,000 views**: the **next day**, post **5 variations** (§5.7). They take that day's AM (WINNER) slots first, then the PM slots. Each variation is a new hook ID with its own 3 tries. Send the winner to the creator manager for creator briefs. |
| **Body rule** | If every hook on a body is killed, retire the body. If a body has 2 or more hooks above 10,000, write a "Part 2". |

### 5.5 Logging results (the hook bank)

The hook bank is the hook tracker in `pillpath/tools/hooks/` (08-build-plan D2). Log each post **at 24 hours, 72 hours and 7 days**, during the daily metrics block (16:30–17:30 ET).

| Field | Example |
|---|---|
| `post_date`, `slot`, `account`, `platform` | 2026-09-29, AM, pill, tiktok |
| `slideshow_id`, `version`, `hook_id`, `format`, `angle` | ss_001, 1, h_001, carousel, A |
| `views_24h`, `views_72h`, `views_7d` | 1,900, 2,480, 3,900 |
| `likes`, `comments`, `shares`, `saves`, `new_followers` | … |
| `status` | active / killed / promoted / cloned |
| `notes` | "top comment asked about thyroid pills" |

New hooks are appended to `hooks.csv` with the next ID (`h_151`…) and notes such as "pairs with ss_001; clone of h_001". New bodies get `ss_061` onward, built from approved claims only (§14.3).

### 5.6 The angle test and the winner decision

**Days 2–14 (29 Sep–11 Oct):**

- 117 carousels. Every account posts angle **A, B and C once a day**, with slots rotating daily. That gives each angle exactly 13 posts per account and 13 per time slot.
- Carousels only, so the format doesn't skew the result.
- Calls to action point to the free tools and the waitlist.

**Decision: Sun 11 Oct (Day 14), 21:00 ET**, using the 90 posts from Days 2–11, all of which have at least 72 hours of data (the last Day 11 post turns 72 hours old at 19:30 on Day 14). This leaves time to set the screenshots before submission on Day 16.

1. The primary metric is the **median 72-hour views per angle**. The highest median wins.
2. **Exception:** if the runner-up's median is within 10% of the leader's and its (saves + shares) per 1,000 views is at least 25% higher, the runner-up wins. Intent beats reach.
3. A tie within 10% on both goes to **A**, the pill-first position.
4. Record the winner (W) and the runner-up. The winner sets the **App Store screenshot order** before submission on Day 16 (PLAN §2.1).
5. On Day 17 (Wed 14 Oct), add the Day 12–14 data, which is 72 hours old by then. Change the calendar's WINNER rows only if a different angle beats W by 20% or more on median views. The screenshots can follow in the next app version.

**Days 15–31: bias toward the winner.**

| Slot | Rule |
|---|---|
| AM | **WINNER** on every account. The calendar shows the pick if A wins and names the alternates for B and C in `notes`. Resolve all rows on Day 15. |
| MID | Evergreen and format slots (web-tool recordings, comment replies, stitches, launch demos) |
| PM | **NATIVE**: each account's own angle. W's home account therefore posts W twice a day, and the other two angles keep one daily post each so we keep learning. |

The result is 4 of every 6 daily angle posts on the winning angle.

**Gate 1 on Day 21 (Sun 18 Oct)** is checked as in §11.5.

### 5.7 Variations and repost spacing

**Version codes** (these appear in calendar notes):

| Code | What changes |
|---|---|
| V1 | As written |
| V2 | Alternate hook plus a new cover color |
| V3 | Second alternate hook, slides 3 and 4 swapped, new sound |
| V4 and later | The best hook so far plus a new cover design. **From v5, prefer a new outline.** |

**Five ways to write the 5 clone variations of a winning hook:**

1. Swap the number (5 → 3 things).
2. Swap the moment (morning → after dinner).
3. Swap the medication, only where the facts are identical (Wegovy® pill ↔ Rybelsus® for the 30-minute rule).
4. Turn a question into a statement, or the reverse.
5. Swap the object (coffee → vitamins).

**Spacing:**

- A body may come back to the same account after **48 hours**, always with a different hook and cover.
- The same hook may repeat on the same account after **5 days**.
- Never post an identical file twice.

---

## 6. CTA rules

### 6.1 Principles

- **Soft and factual:** say what the app does, not what it will do to your body.
- The CTA goes on the **last slide and in one caption line**. Nowhere else.
- One CTA per post.
- **Never:** "this app will make you lose weight", "lose weight faster", results, urgency (except a real promo end time), or fear ("don't ruin your dose!").
- **App-feature claims must match the shipped build.** The founder checks every CTA against the live app before Day 23 and after each release.

### 6.2 Approved CTA lines by phase

| Phase | Days | Final slide (pill / protein / sidefx) |
|---|---|---|
| **CTA-W1** | 2–13 | "Free Wegovy® pill morning timer at the link in bio. PillPath app coming soon." / "Free protein target calculator at the link in bio. PillPath app coming soon." / "Free side-effect timeline at the link in bio. PillPath app coming soon." |
| **CTA-W2** | 14–22 | The CTA-W1 line plus "Join the waitlist for launch day." |
| **CTA-A** | 23 onward | The slideshow's `cta` column, e.g. "PillPath counts down your 30 minutes on your lock screen — link in bio" |

Caption CTA line, inserted just above the hashtags: pre-launch "Free tools and the waitlist: link in bio." From launch: "Free tools and the PillPath app: link in bio."

If App Review slips past Day 23, stay on CTA-W2 until the App Store link works.

### 6.3 Banned CTAs and phrases

"Lose weight with PillPath", "Get results", "Guaranteed", "Melt fat", "Doctor-approved", "Recommended by doctors", "Clinically proven", "FDA-approved app", "The best GLP-1 app", "#1", "Never feel sick again", "Fix your side effects", "Stop nausea", "Free app" (the app has a paywall), "Download before it's too late", and "Reviewed by a registered dietitian" until that is true and the RD agrees to be named (PLAN §2.3).

### 6.4 Price and trial wording

Use this only when price comes up, and copy it from 00-decisions §5 on the day:

> Free to download. PillPath Premium starts with a 7-day free trial on the annual plan ($49.99/year after the trial), or $12.99/month or $5.99/week. Cancel anytime in your iPhone Settings.

During promos, use the promo text in §12. The trial is for new subscribers, and Apple decides eligibility. Web checkout is US-only and not advertised in social posts.

---

## 7. Captions, hashtags and the first comment

### 7.1 Caption structure

1. The hook, reworded with the phrase people search for ("Wegovy pill 30-minute rule").
2. One or two sentences of value.
3. "Source: …" with the full source name.
4. "Education only, not medical advice."
5. **The phase CTA line (§6.2).** The factory inserts it just above the hashtags.
6. 3–5 hashtags.

`slideshows.csv` captions already contain lines 1–4 and 6.

| Platform | Length |
|---|---|
| TikTok | 150–400 characters |
| Instagram | ≤600 characters |
| YouTube Shorts | Title ≤100 characters; description holds the source |
| Facebook | Longer is fine, and the free-tool link can go in the text |

### 7.2 Hashtag rules

Use 3–5 per post: 1 broad + 1–2 medication + 1 topic, plus `#pillpath` on app posts.

| Type | Approved |
|---|---|
| Broad | #glp1 #glp1journey #glp1community #glp1tips |
| Medication | #wegovypill #foundayo #rybelsus #zepbound #mounjaro #ozempic #semaglutide #tirzepatide |
| Topic | #glp1protein #proteintips #glp1sideeffects #glp1nausea #foodnoise #strengthtraining #medicare #hydration |

**Never:** #beforeandafter, #weightlosstransformation, #fyp and #foryou (no value), unrelated trending tags, teen or school tags, tags naming pharmacies, telehealth brands or compounders. Brand posts don't need #ad because the account itself is the brand. Creators do (creator document).

### 7.3 First-comment strategy

Within 1 minute of posting, comment from the brand account and pin it:

1. The full source, with the section name ("Source: Wegovy® pill Medication Guide, 'How should I take…'").
2. On symptom posts, one safety line ("Severe stomach pain that won't go away? Call your prescriber now.").
3. One question that invites replies ("What do you do during your 30 minutes?").

No links (TikTok comments aren't clickable anyway). At most one emoji.

Example: *Source: Wegovy® pill Medication Guide. Question for you: what's in your 30-minute routine?*

### 7.4 Accessibility

- Instagram: paste each slide's text into its alt text.
- Videos: burned-in captions plus platform captions.
- Never put information in color alone.

---

## 8. Health-content compliance (hard rules)

### 8.1 The hard rules

These are not judgment calls. A post that breaks one doesn't go up. If it's already up, delete it (§8.4).

| # | Rule | Why / source |
|---|---|---|
| **HR-1** | **No dosing advice.** No doses (mg, units, clicks), schedules, titration, "when to go up", switching doses between drugs, unit conversions, or missed-dose rules. Missed doses always get the fixed line: *"Follow the instructions in your medication guide or ask your pharmacist."* Saying "side effects are more common after a dose increase" (label wording, no numbers) is allowed. | 00-decisions §6 and §11 rule 1; Apple Guideline 1.4.2 |
| **HR-2** | **No results promises.** No weight numbers ("lose 20 lb"), timelines ("in 30 days"), "guaranteed", or claims that PillPath causes weight loss or makes a drug work better. | FTC weight-loss claims; PLAN §9 |
| **HR-3** | **No before/after in any paid ad.** Brand accounts don't post before/after body images organically either. No pinched-fat or shaming imagery. No "ideal body". Some third-party reports say Meta relaxed automatic rejection of before/after images in July 2026 (unverified). TikTok's weight-management ad policy still prohibits them. **Our rule doesn't change.** | Meta and TikTok weight-management ad policies; PLAN §5.2 |
| **HR-4** | **Cite the source** on the slide ("Source: Wegovy® pill Medication Guide") and in the caption, for every factual claim. | 00-decisions §11 rule 9; Apple 1.4.1 |
| **HR-5** | **Brand accounts never pose as patients.** No first-person patient voice, no "day in my life on Wegovy", no stock people presented as users, no AI avatars or voices presented as people. TikTok allows multiple accounts "but not to deceive". | TikTok Integrity and Authenticity; PLAN §5.1 |
| **HR-6** | **No fake testimonials, reviews or social proof.** No invented quotes, user counts, ratings or "customers". Real user quotes only with written permission, exactly as given. Never buy followers, views, likes or comments. | FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465, in force since 21 Oct 2024); 00-decisions §11 rule 5 |
| **HR-7** | **Dietitian review before publishing any new factual claim.** Approved claims live in the claims bank (§14.3, Appendix A). A new fact waits for sign-off. | 00-decisions §11 rule 9 |
| **HR-8** | **Red-flag symptoms always say "call your prescriber / seek care".** Use the approved wording. Emergencies say **911**. Thoughts of self-harm say **call or text 988**. Never soften, never "wait and see". | PLAN §2.2; 00-decisions §11 rule 8 |
| **HR-9** | **No diagnosis or treatment claims.** General education only. Individual decisions go to the prescriber. | FDA general-wellness position; PLAN §9 |
| **HR-10** | **Nominative brand use only.** ® / ™ on first use per slide. No logos, packaging, brand fonts or colors. No "official", "partnered" or "approved by". "Not affiliated with any drug maker" on the link page. | 00-decisions §6; PLAN §2.1 |
| **HR-11** | **No sourcing.** Never recommend where to buy medicine, compounded products, telehealth brands or pharmacies, and never discuss seller prices. | Safety; state and federal law |
| **HR-12** | **No efficacy comparisons between drugs.** Pill vs shot content compares routines only. | FDA/FTC claim substantiation |
| **HR-13** | **Adults only.** No content aimed at under-18s. Paid ads are 18+ targeted. | Meta and TikTok ad policies |
| **HR-14** | **No disordered-eating content.** No very-low-calorie numbers, no "eat less to lose faster", no skipping meals as advice. Food-noise content never shames eating. | TikTok and Meta community rules; duty of care |
| **HR-15** | **Privacy.** Never show real users' data, names, faces, DMs or comments without written permission. Demo data is labeled. No health words in link parameters. | 00-decisions §11 rule 3; FTC Health Breach Notification Rule |
| **HR-16** | **Accurate prices and offers.** Exact price, period and trial terms. Promo end times in ET. No fake scarcity or countdowns that reset. | FTC; ROSCA; state auto-renewal laws |
| **HR-17** | **Disclosure beyond brand accounts.** Anyone on the team who posts about PillPath on a personal account says "I work on PillPath". Creator posts carry #ad or "Paid partnership". | FTC Endorsement Guides |
| **HR-18** | **No synthetic people.** No AI-generated people, faces or voices, anywhere. Any AI-generated non-person image carries the platform's AI label. | Platform AI-label rules; New York synthetic-performer disclosure law (from 9 Jun 2026, ads) |

### 8.2 Pre-publish checklist (every post)

1. The calendar row matches: account, slot, slideshow, hook, CTA phase.
2. Hook ≤12 words. Each slide ≤25 words. One idea per slide.
3. Every factual sentence matches an **approved** claim (Appendix A). No new facts.
4. A source footer on every factual slide, and a "Source:" line in the caption.
5. HR-1: no dose numbers, schedules or titration. Missed-dose line used exactly, if at all.
6. HR-2 and HR-3: no results, weight numbers, timelines, before/after or bodies.
7. Red-flag slides use the approved wording (prescriber / seek care / 911 / 988).
8. ® / ™ on first use per slide. No logos or packaging.
9. Team voice or second person only.
10. CTA is phase-correct and soft. Any price text matches 00-decisions §5 today.
11. Factory lint is green (safe zones, contrast, word counts, banned phrases).
12. Sound from the approved library.
13. Original file uploaded, no watermark.
14. Caption has the CTA line, 3–5 approved hashtags, and "Education only, not medical advice."
15. First comment ready (source, question, safety line if it's a symptom post).
16. "You asked" posts link to a real comment.
17. Logged in the hook bank.

### 8.3 Banned-phrase lint list

The factory flags these. **FAIL** blocks the render. **WARN** needs a human to check the context.

| Level | Phrases (case-insensitive, regex where shown) |
|---|---|
| FAIL — results | `lose \d+ (lb\|lbs\|pounds\|kg)`, `drop \d+`, guaranteed, melt, burn fat, transformation, before and after, before/after |
| FAIL — dosing | `\d+(\.\d+)? ?mg`, `\d+ units`, microdos*, titrat*, "increase your dose", "skip your dose", "double up", "split your dose" |
| FAIL — claims | cure, heals, detox, doctor-approved, clinically proven, FDA-approved app, "#1", "best app", endorsed |
| FAIL — identity | "I lost", "my journey", "my doctor", "as a patient", "I took my" |
| WARN | dose, dosing, treat*, prevent*, safe, normal, free, only, last chance, hurry, reviewed by |

### 8.4 Correction policy

- **Safety errors** (red-flag wording, pill rules, anything that could cause harm): delete within 1 hour of noticing.
- **Other errors:** fix or delete within 24 hours.
- If the post passed 10,000 views, post a short correction on the same account ("We got something wrong: …, source: …").
- Log it in the RD sign-off log (§14.5) and tell the RD.

---

## 9. Comment and DM playbook

### 9.1 Principles and response times

- Reply to every genuine comment (PLAN §7.1).
  - First pass: within 1 hour of each slot.
  - Sweeps: 12:00, 17:00 and 20:15 ET.
  - Staffed hours: 06:30–20:30 ET, every day.
- Public replies are short. Move nothing to other apps (no WhatsApp, no email) except support requests, which go to support@<domain>.
- **Never** give individual medical advice. Never ask for health details. Never argue twice: one calm reply, then stop.
- DMs follow the same templates. Many people write in private what they won't post in public, so read DMs at every sweep.

### 9.2 Moderation

| Comment | Action |
|---|---|
| Honest criticism or a question | **Keep** and reply |
| Someone else's dosing instructions ("just take 20 units") | **Hide**, then reply to the thread with T01 |
| Selling or sourcing medicine, "DM me", links, phone numbers | **Delete, block, report** |
| Harmful misinformation ("coffee with the pill is fine") | **Keep**, reply with the correct rule and its source |
| Hate, harassment, sexual content, content about minors | **Delete, block, report** |
| Self-harm or crisis statements | **L3 now** (§9.4) |

### 9.3 Reply templates (copy, then personalize one line)

**T01 — Dose or titration question** ("What dose should I be on?", "Should I go up?")
> Great question for your prescriber. Doses and when to change them depend on your health history, so we never give dose advice. Tip: write it down for your next visit or message your prescriber's office.

**T02 — Missed dose**
> Follow the instructions in your medication guide or ask your pharmacist. They can tell you exactly what to do for your medicine and your situation.

**T03 — Pill rules (coffee, water, other medicines)**
> Per the Wegovy® pill and Rybelsus® medication guides: empty stomach, up to 4 fl oz of plain water, swallow it whole, then wait 30 minutes before food, drinks (coffee too) or other oral medicines. Foundayo™ has no food or water restrictions and can be taken any time of day; the same time every day is easiest to remember. For timing your other medicines, your pharmacist can map it out.

**T04 — Common side effect (nausea, constipation and similar)**
> Sorry you're dealing with that. For nausea, the medication makers suggest smaller meals, eating slowly, stopping when you're full, bland low-fat foods, and skipping fried, greasy or very sweet foods. For constipation: fluids, fiber added slowly and daily movement. If it doesn't go away or feels severe, call your prescriber.

**T05 — Red-flag symptom described** (severe pain, can't keep fluids down, swelling or trouble breathing, yellow skin or eyes)
> Please don't wait on this one: contact your prescriber now or get urgent care. If it's an emergency, or you have trouble breathing or swelling in your face or throat, call 911.

This mirrors the app's fixed URGENT card (`prompts/redflag-rules.md` §3).

**T06 — "Is this app free?"**
> PillPath is free to download. Premium starts with a 7-day free trial on the annual plan ($49.99/year after the trial), or $12.99/month or $5.99/week. Cancel anytime in your iPhone Settings. Our web tools, like the pill timer and protein calculator, are free with no sign-up. iPhone only for now.

**T07 — "Does it work with my medication?" / "Android?"**
> It works with the Wegovy® pill, Rybelsus®, Foundayo™ and weekly shots like Zepbound®, Mounjaro®, Wegovy® and Ozempic®, plus compounded and other GLP-1s on your own schedule. You type in the dose your prescriber gave you. It's iPhone only right now.

**T08 — "Are you a real patient?" / "Is this an ad?"**
> Fair question! This account is run by the PillPath team. We make a GLP-1 companion app. We're not patients or clinicians. Our tips come from medication guides and nutrition guidance, and every post names its source.

**T09 — Skeptic about GLP-1s** ("just eat less", "that's cheating")
> We hear you. GLP-1 medicines are prescribed by clinicians to people who meet medical criteria, and how someone manages their health is their call. We just share practical, sourced tips for people who already take them.

**T10 — Skeptic about the app** ("apps are useless", "scam")
> Totally fair to be skeptical. The tips here are free and sourced, and they stand on their own. If you try the app, there's a free trial and you can cancel in Settings. If we ever get something wrong, tell us and we'll fix it.

**T11 — Sourcing or price** ("where can I get it cheap?", "compounded source?")
> We can't recommend where to buy medicine. Please get GLP-1s only with a prescription, from a licensed pharmacy. The FDA's BeSafeRx page explains how to check an online pharmacy. Your prescriber can also talk through cost options.

**T12 — Medicare**
> Since July 1, 2026, Medicare's GLP-1 Bridge can cover the Wegovy® pill and injection, Foundayo™ and the Zepbound® KwikPen® for $50 a month if you qualify, through Dec 31, 2027. You need Medicare drug coverage, and your prescriber submits the paperwork. Source: Medicare.gov. Our free explainer is linked in our bio.

**T13 — "Which is better, pill or shot?" / "Wegovy pill or Foundayo?"**
> Which one fits you is a call for you and your prescriber. It depends on your health, coverage and preferences. The day-to-day difference: pills are daily. The Wegovy® pill and Rybelsus® need an empty stomach and a 30-minute wait, and Foundayo™ doesn't. Most shots are weekly.

**T14 — Distress or thoughts of self-harm** (then go to L3)
> We're really glad you said something. You don't have to handle this alone. Please call or text **988** (Suicide & Crisis Lifeline) right now. It's free and open 24/7. If you're in immediate danger, call **911**.

Send the same text by DM if you can. Add: "We're a small app team, not counselors, but we care. Please reach out to 988 now."

**T15 — Privacy and data**
> Good question. Your health log stays on your iPhone, and Apple Health data never leaves your device. There are no ad or tracking SDKs, and we don't sell data. When you analyze a meal photo or message the coach, that photo or message goes through our server to our AI provider to get an answer. Our server doesn't store it. Analytics are anonymous, with no health details. Full details are in our privacy policy (link in bio).

**If someone describes extreme restriction or purging:** reply with care. Don't use numbers. Encourage them to tell their prescriber how little they're able to eat. You can mention the ANAD eating-disorder helpline (1-888-375-7767), the resource on the app's ED card, after checking the number is still current (`prompts/redflag-rules.md` §3). Add the 988 line if they sound distressed. Then escalate as L2.

### 9.4 Escalation

| Level | What | Who and how fast | Action |
|---|---|---|---|
| **L0 Routine** | Questions covered by T01–T13 and T15 | Content assistant (from M2), within 12 staffed hours | Template reply; log themes for content ideas |
| **L1 Founder** | Anything without a template; complaints; billing; partnerships; press | Founder, within 24 h | Billing: "Refunds for App Store purchases are handled by Apple at reportaproblem.apple.com." Creators → creators@<domain>. Clinics → clinics@<domain>. |
| **L2 Safety** | Red-flag symptoms; serious side-effect reports; errors in our content; sourcing scams; possible minors; eating-disorder signs | **T05 reply at once**, founder review within 1 staffed hour | Suggest telling their prescriber. They can report side effects to FDA MedWatch (fda.gov/medwatch, 1-800-FDA-1088). Apply the correction policy (§8.4) if we were wrong. |
| **L3 Crisis** | Suicidal or self-harm statements; a medical emergency | **Immediately**, whoever sees it | T14 or T05 publicly and by DM. Report the post through the platform's "suicide or self-harm" tool so its safety team can reach out. Tell the founder. **Never** promise confidentiality, try to counsel, or ask for a location. |
| **Legal** | Cease-and-desist, trademark complaints, regulator letters, platform strikes | Founder only | **No public reply** |

Keep an escalation log: date, platform, account, level, summary (no names or health details beyond what's needed), action, outcome.

Outside staffed hours nobody is monitoring. The pinned posts and the link page carry 988 and 911.

---

## 10. Community playbook: Reddit and Facebook groups

This is how the category leader grew (PLAN §5.3). **Be useful first. Say you're the developer.**

### 10.1 Identity and disclosure

- The **founder's own personal account** only. One account per person, **never** alternate accounts.
- Profile: "I build PillPath, a GLP-1 companion app. Not a clinician." Use user flair where the community offers it.
- Whenever PillPath or its tools come up, include the line **"Disclosure: I'm the developer of PillPath."**
- Ratio: at least **9 helpful comments with no link for every 1** that mentions our tools. At most **1 tool mention per community per week**, and none in the first week after joining. Reddit's rules say that if most of your contributions are links to something you benefit from, it's spam.

### 10.2 Rule check, per community (record it in the community log)

1. Read the rules, the sidebar, the wiki or FAQ, and pinned mod posts.
2. Self-promotion: allowed at all? Only in a weekly thread? Are links allowed?
3. Medical rules: many ban dose talk and sourcing. Obey them strictly.
4. Account requirements: karma, account age.
5. Required flair or post formats.
6. Are "developer feedback" posts allowed? If it's unclear, **message the mods and wait for a yes.**
7. Search for past developer posts and see how they were received.
8. Tone norms (e.g. no brand-name talk, no "journey" posts from brands).
9. Record: name, URL, rules summary, self-promotion policy, mod contact date and answer, what we're allowed to do.
10. Re-check the rules monthly.

The community log (`pillpath/content/community-log.csv`) is created by the content session on first use.

### 10.3 Where

| Community | Status | Notes |
|---|---|---|
| r/Semaglutide, r/Zepbound, r/Mounjaro, r/Ozempic, r/tirzepatidecompound | Named in PLAN §5.3 | Rule-check first. In compounded communities, never touch sourcing threads. |
| Pill-specific subreddits (search "Wegovy pill", "Foundayo", "orforglipron", "Rybelsus") | **Verify they exist and are active** | Our best fit: pill routines |
| r/loseit and general fitness or nutrition subs | Answer-only | Usually no promotion; never link |
| Facebook groups: search "Wegovy pill", "Foundayo", "GLP-1 over 50", "GLP-1 over 60", "Medicare GLP-1" | **Ask the admin first** | Reaches the older users starting on Medicare |

Rhythm: **10 answers a day** (PLAN §7.1), in the 18:00–20:00 ET block. Founder only.

### 10.4 Five example answers

**1. "Can I drink coffee right after my Wegovy pill?"**
> Not right away. The Wegovy pill Medication Guide says to take it on an empty stomach with up to 4 oz of plain water, then wait 30 minutes before any food, drinks (coffee included) or other oral medicines. The label says a shorter wait can lessen the medicine's effect. One trick: set the coffee maker to finish brewing at the 30-minute mark and put breakfast out while you wait. If you take other morning meds, thyroid pills especially, ask your pharmacist how to space them.

**2. "Week 2 on Zepbound and the nausea is brutal."**
> Sorry, that sounds rough. The drugmakers' own patient tips (Lilly and Novo Nordisk): split 3 meals into 4 or more smaller ones, eat slowly and stop when you feel full, choose bland low-fat foods (crackers, toast, rice), and skip fried, greasy or very sweet foods. Clear or ice-cold drinks, sipped slowly, can be easier, and don't lie down right after eating. Two lines to know: if you can't keep fluids down, or you have severe stomach pain that won't go away (it can spread to your back), call your prescriber right away. Whether to stay at your current dose is a question for your prescriber.

**3. "How much protein should I be eating?"**
> A lot of GLP-1 nutrition guidance lands at about 1.2–1.6 g of protein per kg of body weight a day. Dietitians often use "adjusted" body weight for larger bodies. For many adults that works out to roughly 80–120 g. With a small appetite, spreading it out is the trick: about 20–40 g at meals plus a protein snack. Greek yogurt (about 15–18 g a cup), cottage cheese (12–14 g per ½ cup), eggs (6 g each) and 3 oz of chicken (about 26 g) do a lot of the work. If you have kidney disease, check with your clinician before raising protein. *(If the rules allow:)* Disclosure: I'm the developer of PillPath. I made a free protein-range calculator using these ranges, no sign-up: [link]. Feedback welcome.

**4. "My mom is on Medicare. Can she get the Wegovy pill for $50?"**
> Possibly, through the Medicare GLP-1 Bridge. It runs July 1, 2026 to Dec 31, 2027 and covers the Wegovy pill and injection, Foundayo and the Zepbound KwikPen for $50 a month for people who qualify. She needs Medicare drug coverage (a Part D plan or a Medicare plan with drug coverage). A BMI of 35+ qualifies on its own, and a BMI of 27+ can qualify with certain conditions. Her prescriber checks the criteria and submits the prior authorization. The official fact sheet is on Medicare.gov ("Medicare GLP-1 Bridge: GLP-1 Drugs for $50 a Month").

**5. "Foundayo or the Wegovy pill: which is easier to take?"**
> Which one is right for you is a prescriber conversation: health history, coverage, how you respond. On the day-to-day side, the Wegovy pill goes on an empty stomach with up to 4 oz of plain water, then a 30-minute wait before food, drinks or other meds. Foundayo has no food or water restrictions and can be taken any time of day. Both are daily. If mornings are chaotic or you take other morning meds, that difference can matter, so it's worth raising with your prescriber.

### 10.5 Sharing the free web tools

- Share only where the rules allow, only when the tool answers the question, and only after answering fully in the comment, so the link is optional.
- Link straight to the tool page, with `?ref=rd1` (Reddit) or `?ref=fg1` (Facebook groups). One link per comment. Always add the disclosure line.
- Never edit old, popular comments to add links. Never post the same text in several communities.

**Facebook admin message:**
> Hi [name], I'm [first name], the developer of PillPath, an iPhone app for people on GLP-1 medicines (pill timer, protein tracking, side-effect log). I've been in [group] for [time], and I'd like to share our free web tools (Wegovy pill timer, protein calculator, Medicare GLP-1 Bridge explainer) once, clearly labeled as mine. They're free with no sign-up. If you'd like, I can also give members a free month of Premium with a group code. If it's a no, no problem, and thanks for running the group.

Group codes are real App Store offer codes, one per group, logged. Coordinate with whoever manages offer codes in App Store Connect (00-decisions §5).

**Reddit mod message:**
> Hi mods, I'm the developer of PillPath (an iPhone app for GLP-1 users). I'd like to post once asking for feedback on our free web tools [links], clearly labeled as mine, with no referral links. Is that OK here, and is there a thread or flair you'd like me to use? Happy to follow whatever you prefer.

**Launch thread (Day 23):** post only where the rules allow, as the developer. Say plainly what the app does, what it costs and what it doesn't do (no dose advice, no diagnosis). Ask for feedback and answer every comment.

### 10.6 Never do

- **Astroturfing:** posting as a "happy user", or getting friends, staff or creators to post "organic" praise.
- **Sockpuppets:** alternate or bought accounts.
- **Fake or incentivized reviews** anywhere. Apple forbids rewards for ratings, and the FTC rule bans fake reviews.
- Vote manipulation, or asking anyone to upvote.
- Paid Reddit posts without disclosure.
- DM-spamming, or scraping users for outreach.
- Deleting and reposting to game visibility. Arguing with mods.
- Posting in crisis or grief threads to promote.
- Dose, sourcing or diagnosis advice.
- Sharing screenshots of users' posts without permission.

---

## 11. Measurement

### 11.1 Per-post metrics

Logged in the hook bank (§5.5): views at 24 h, 72 h and 7 d; likes; comments; shares; saves; new followers; status.

Derived per post: (saves + shares) per 1,000 views, and comments per 1,000 views.

### 11.2 Attribution sources (no attribution SDKs, per 00-decisions §3)

1. **The onboarding question** "How did you find PillPath?" (01 Screen 12) is the primary source. The answer is stored as the RevenueCat attribute `attr_source` (`tiktok`, `instagram`, `facebook`, `youtube`, `reddit`, …), plus `attr_creator` when a creator is named or a creator code is redeemed (05 §9).
   - **Brand or organic installs** = `attr_source` is a social platform and `attr_creator` is empty.
   - **Creator installs** = `attr_creator` is set. They belong to the creator program, not to this playbook.
   - Reddit and Facebook-group installs show up as `reddit` and `facebook` with no creator.
2. **App Store Connect campaign links** (`ct=tt1` etc.) → App Analytics → Campaigns. This separates the three brand accounts, which the survey can't.
3. **Link-page clicks and waitlist sign-ups by `ref`** (website analytics, no health data).
4. **Web checkout by `ref`** (US).

Report the survey number as the headline and the campaign numbers as the cross-check. Both undercount. To split one platform's brand installs across the three accounts, use each account's share of that platform's campaign-link installs.

### 11.3 Revenue per 1,000 views

> **R/1k (source) = installs from source × revenue per install ÷ (views from source ÷ 1,000)**

- **Views:** the 7-day views of all posts published on that source in the week (Monday–Sunday), collected the next Monday.
- **Installs:** installs that week with `attr_source` = that platform and no `attr_creator` (§11.2).
- **Revenue per install:** before Day 60, use the model's **$3.92** (PLAN §1.5). After that, use RevenueCat revenue by `attr_source` (with `attr_creator` empty) ÷ those installs, labeled "realized", next to the model value. This is the same formula 07-analytics uses for creators.

**Worked example.** One week of brand TikTok: 1,350,000 views and 2,430 installs with `attr_source = tiktok` and no creator.

- Installs per 1,000 views = 2,430 ÷ 1,350 = 1.8
- R/1k = 1.8 × $3.92 = **$7.06**

**Read it against the plan:** $4 or more is on plan. $3–4 still works but needs about twice the volume. Under $3 triggers the Gate 2 fixes (PLAN §7.3).

Brand content costs time, not per-view money, but the same yardstick tells us which account, angle and format earns attention that turns into money.

### 11.4 Weekly review (Monday, 60 minutes)

1. Top 10 posts by 72-hour views: what they share.
2. Hooks killed, promoted and cloned; new hook IDs.
3. Angle and pillar medians; account medians.
4. R/1k by channel (brand TikTok, Instagram, Shorts, Facebook, Reddit, groups).
5. Comment themes → next week's new outlines (5–10).
6. Compliance: any corrections, escalations, near misses.
7. Next RD batch (§14.4).
8. Decisions, applying the kill/scale table in §11.6.

### 11.5 Gate 1 (Day 21, Sun 18 Oct)

Pass lines (PLAN §7.3):

- at least 1 post above **100,000** views;
- a median of **1,500+** views per post on the best account;
- **300+** waitlist sign-ups.

**If we miss it:**

1. Spend 10 more days on new hooks, focused on the best angle: clones and variations of every hook above 10,000, and new bodies from the top comment questions.
2. If we still miss by Day 31, move to the backup plan (PLAN §11).

### 11.6 Kill and scale rules

| Unit | Kill or cut | Scale |
|---|---|---|
| Hook | Under 1,000 views at 72 h on all of 3 tries | 10k–50k: 2 variations. Over 50k: 5 variations the next day. |
| Slideshow body | All its hooks killed | 2+ hooks over 10k: write a Part 2. Top 5 bodies go into creator briefs. |
| Format | Median below 50% of the account median for 2 weeks: cut to 1 a week | Median above 150% for 2 weeks: double its share |
| Slot time | Median below 60% of the account's other slots for 2 weeks: test a new time | — |
| Account (after Day 31) | 14-day median below 30% of the best account: re-plan its topics around the winning angle, keep the brand, keep 3 a day | Best account: first to get new formats |
| Instagram / Shorts / Facebook | Under 5% of brand installs after 30 days: 1 post a day, best content only | Over 20%: full mirror |
| Brand R/1k | Under $3: Gate 2 fixes (paywall sprint) | $4 or more: hold cadence and put money into creators |

---

## 12. Seasonal plans

Offerings switch by remote config (00-decisions §5). The content must match the offering exactly.

### 12.1 Black Friday → Cyber Monday (Fri 27 – Mon 30 Nov 2026)

**Offer** (`promo_bf`, Fri 27 Nov 00:00 – Mon 30 Nov 23:59 ET):

- annual **$29.99** (usually $49.99) with a 7-day free trial for new subscribers;
- monthly $12.99 and weekly $5.99, unchanged.

Promo line:

> Black Friday: PillPath Premium annual $29.99 (usually $49.99), 7-day free trial for new subscribers. Ends Mon 30 Nov, 11:59 PM ET. Price and renewal terms are shown in the app before you subscribe.

**Themes** (holiday value first, promo second):

- Thanksgiving plate on a GLP-1: protein first, small portions, stop when full.
- Traveling with pills and pens: carry-on, pen storage from the guide, time zones (ask the pharmacist).
- Holiday drinks: alcohol, reflux and dehydration.
- "What to say when someone comments on your plate."
- Leftovers turned into protein snacks.
- Foundayo™ at holiday dinner: no food rules. The Wegovy® pill on a late morning: still the 30-minute rule.
- Food noise at parties.

**Calendar outline:**

| Dates | Phase | Per account per day | Promo |
|---|---|---|---|
| Mon 9 Nov | Prep | Send the holiday-claims batch to the RD | — |
| Mon 16 – Wed 25 Nov | Holiday prep | AM: winning-angle holiday topic. MID: evergreen or holiday. PM: native. | None |
| Thu 26 Nov (Thanksgiving) | The day | AM: "Thanksgiving plate". MID: a light comment-reply video. PM: "After the big meal: reflux and nausea" | None |
| Fri 27 Nov | Promo day 1 | AM: value post with the promo final slide. MID: regular. PM: promo reminder. | Live 00:00 ET |
| Sat 28 – Sun 29 Nov | Promo | AM: value + promo. MID and PM: regular. | 1 promo post per account per day |
| Mon 30 Nov (Cyber Monday) | Last day | AM: value + promo. MID: regular. PM: "Ends tonight, 11:59 PM ET" | Ends 23:59 ET |
| Tue 1 Dec | Wrap | Remove promo slides; link-page banner off at 00:00 ET | Off |

Pre-build **90 slideshows by Fri 20 Nov**: 30 per account, with 12 promo-slide versions among them. RD sign-off on new claims by Wed 18 Nov.

### 12.2 New Year (Sat 26 Dec 2026 – Sun 10 Jan 2027)

**Offer** (`promo_ny`, Sat 26 Dec 00:00 – Sun 10 Jan 23:59 ET): annual **$39.99** with a 7-day free trial for new subscribers; monthly and weekly unchanged.

Mention the free "30-day protein reset" (PLAN §3.1) **only if it shipped in the 18 December build**.

**The 300-slideshow bank, ready by Fri 18 Dec** (the holiday build freeze, 00-decisions §9):

| Part | Count | Notes |
|---|---|---|
| New outlines | 120 (40 per account) | Built on the fall's winning hooks and the claims bank |
| Hook variants of those outlines (V2) | 120 | New slide 1 only |
| "30-day protein reset" day posts | 30 (protein account) | If the program didn't ship, make these 30 extra variants instead |
| Promo-slide versions of the top evergreen posts | 30 (10 per account) | Final slide carries the promo line |
| **Total** | **300** | Covers 144 promo-window posts (16 days × 9) and 108 sustain posts (11–22 Jan), plus 48 spares for clones and replacements |

**Production schedule:**

| Dates | Step |
|---|---|
| Mon 23 Nov – Fri 4 Dec | Write outlines (about 60 a week); new claims batched to the RD by **Tue 1 Dec** |
| Tue 1 – Fri 11 Dec | RD reviews in 3 batches, plus a 10% spot-check of outlines |
| Mon 7 – Wed 16 Dec | Render and QC all 300 |
| **Fri 18 Dec** | **Bank complete** and scheduled in the posting sheet. Last App Review submission (00-decisions §9). |

**Themes:**

- "Starting a GLP-1 in January": a week-1 checklist for pills and shots.
- The 30-day protein reset (if shipped).
- Medicare starters, 2027 edition (the Bridge runs through 31 Dec 2027).
- Side effects week by week: what the label says.
- Strength basics for beginners.
- Food noise after the holidays.
- Keeping it off in 2027 (the in-app program only if shipped).
- Questions for your first appointment.

**Never** "new year, new you, lose X".

**Calendar outline:**

| Dates | Phase | Content | Promo |
|---|---|---|---|
| Sat 19 – Fri 25 Dec | Warm-up | Holiday survival posts plus "Starting a GLP-1 in January? Save this." Lighter topics on 24–25 Dec. | None |
| **Sat 26 Dec** | Launch | Each account's AM post: "The 30-day protein reset starts now" (or a January-start post) plus the promo line | Live 00:00 ET |
| Sun 27 – Thu 31 Dec | Prep week | Week-1 checklists, pill routines, Medicare 2027 | 1 promo post per account per day |
| Fri 1 Jan 2027 | Peak day | "Day 1" posts on all accounts | 1 promo post per account |
| Sat 2 – Sat 9 Jan | Week 1 | Side-effect week-1 posts; protein reset days; comment replies | 1 promo post per account per day |
| **Sun 10 Jan** | Last day | PM: "Ends tonight, 11:59 PM ET" | Ends 23:59 ET |
| Mon 11 – Fri 22 Jan | Sustain | Winning hooks, reset days 17–28 (day 1 = Sat 26 Dec), plateau and food-noise posts | None. **Gate 4 on Fri 22 Jan.** |

Creators are pre-booked for 26 Dec – 15 Jan (PLAN §7.2, M3). Share the week's top hooks with the creator manager every Monday.

---

## 13. Workflow and roles

### 13.1 Roles by month

| When | Who | Content duties |
|---|---|---|
| M1 (28 Sep – Oct) | **Founder** | Everything: production, posting, replies, community, weekly review, RD coordination |
| M2 (Nov) | + **Content assistant**, part-time (~$400/mo) | Runs the slideshow factory, posts by hand, makes the Instagram, Shorts and Facebook versions, does first-pass replies (L0), logs the hook bank. The founder approves new outlines and new facts, handles L1–L3, and does community and RD work. |
| M3 (Dec) | + **RD reviewer** (~5 h/month), creator manager | RD: claims bank and sign-offs. Creator manager: the creator program (separate document). |
| M4 (Jan) | + a second content assistant, a support assistant | New Year volume; support replies |

### 13.2 A day of 9 posts

| Time (ET) | Step |
|---|---|
| 06:30–07:25 | Open the calendar; resolve today's WINNER and clone rows; run the factory for all 9 posts (both ratios); QC with §8.2; stage drafts |
| 07:30 | Post AM ×3; first comments; 07:45 Instagram stories |
| 08:00 | Shorts (pill) |
| 08:30 | Reply sweep (15 min) |
| 09:00 | Facebook Reel |
| 12:15 | Post MID ×3; first comments; 12:30 Instagram carousels; 13:00 Shorts (protein) |
| 13:15 | Reply sweep |
| 16:30–17:30 | Metrics: 24-hour, 72-hour and 7-day logging; hook statuses; clone list for tomorrow |
| 18:00–19:25 | Community answers (founder); prepare PM posts |
| 19:00 | Facebook multi-photo post |
| 19:30 | Post PM ×3; first comments; 19:45 Instagram Reels; 20:00 Shorts (sidefx) |
| 20:15 | Final reply sweep |

This follows PLAN §12's daily rhythm. In M1 the 12:15 post is a 10-minute break inside the build block.

### 13.3 The slideshow factory (the contract for the tools session)

`pillpath/tools/slides/` (08-build-plan D1): Node.js and Playwright, per 00-decisions §2. D1 already reads `slideshows.csv` and renders 1080×1920 PNGs plus `caption.txt` with a safe-zone overlay. This section adds what the content workflow needs on top. **The factory renders; people post.**

**Input:**

- a `slideshows.csv` row;
- an optional hook override (a `hooks.csv` ID);
- account, date, slot and version code;
- CTA phase (`CTA-W1`, `CTA-W2` or `CTA-A`).

**Templates:** one per account, holding the §3.1 tokens, safe box and type scale.

**Output** (`tools/slides/out/{date}/{account}_{slot}/`):

- 7 PNGs at 1080×1920 and 7 at 1080×1350;
- an optional MP4 (2.5 s per slide);
- `caption.txt`, with the CTA line inserted above the hashtags;
- `first_comment.txt`;
- `alt_text.txt`;
- `lint_report.txt`.

**Lint (any FAIL blocks the output):**

- word limits (hook ≤12, slides ≤25);
- a missing source footer on a factual slide;
- §8.3 phrases;
- ® / ™ missing on first use per slide;
- CTA phase not matching the date;
- contrast below 4.5:1;
- text boxes outside the safe box;
- health words in URLs.

**Hook bank:** the hook tracker in `tools/hooks/` (08-build-plan D2) with the §5.5 fields. It computes the kill, promote and clone status from the §5.4 rules and prints tomorrow's clone list.

### 13.4 Review steps

- **M1:** the founder writes and posts. Run the §8.2 checklist on every post. Re-read all 9 with fresh eyes before the AM batch. Any new fact goes to the RD before its first use.
- **From M2: two people.**
  - The assistant builds and QCs.
  - The founder approves any new outline, any hook that adds a fact, and any change to a red-flag slide.
  - Approved outlines with new fact-free hooks can go up after the assistant's QC.

### 13.5 Time budget

| Step | Minutes per TikTok post |
|---|---|
| Pick the row, resolve the winner, choose the hook | 1 |
| Render and visual check | 3 |
| Compliance checklist | 2 |
| Upload: sound, caption, cover, settings | 3 |
| First comment and pin | 1 |
| Log | 1 |
| **Total** | **~11** |

| Daily block | Minutes |
|---|---|
| 9 TikTok posts × 11 | ~100 |
| 14 native versions (Instagram, Shorts, Facebook) × 4 | ~55 |
| Comment and DM replies | 45–60 |
| Metrics and hook bank | 20–30 |
| Community (founder) | 40 |
| **Total** | **about 4.5 hours a day** |

### 13.6 Access

- Use platform roles where they exist (Meta Business Suite, YouTube channel permissions). Otherwise use the password-manager vault with 2FA.
- Never share personal passwords. Remove access the day a role ends.
- Keep TikTok posting on one dedicated work phone.

---

## 14. Dietitian (RD) review process

### 14.1 Who

- A **Registered Dietitian Nutritionist (RDN)** credentialed by the Commission on Dietetic Registration, licensed in their state where required.
- Obesity or GLP-1 experience preferred, for example CDR's Board Certified Specialist in Obesity and Weight Management.
- Freelance, about **5 hours a month from M3** (~$300/mo, PLAN §8).
- Name the RD publicly only with their written permission, and only for content they actually reviewed.

### 14.2 What needs review

| Needs RD sign-off | Doesn't |
|---|---|
| Any **new factual claim**: numbers, food values, protein, fiber and water targets, self-care advice, red-flag wording, timing claims, trial findings | An approved claim reused word for word, or with trivial wording changes that keep the meaning |
| Every `tips.json` entry | Pure app-feature descriptions (the founder checks these against the build) |
| New slideshow outlines that contain new claims | CTA lines; questions with no claim; hooks with no new fact |
| Web tool copy and SEO pages | `coach_quick_replies.json` (prompts only; one quick RD read before launch) |

- **Medication-rule claims** (the 30-minute rule, storage, rotation): the RD confirms the wording matches the medication guide. If a point is outside dietetics, ask a pharmacist.
- **Medicare facts:** the founder re-checks CMS and Medicare.gov before each use. The RD checks that the wording matches the source.

### 14.3 The claims bank

Every fact we publish comes from **Appendix A**, which lists the claim ID, exact wording and source. Slides and tips use claims-bank wording. The RD reviews claims once instead of reviewing 300 slides.

- Every line starts as pending.
- Approval is recorded in the sign-off log (§14.5), then marked in Appendix A by adding "✓ RD YYYY-MM-DD" to the source cell.
- To add a claim: draft it with its source, and don't use it until it's approved.
- Simple arithmetic on approved values (e.g. 2 eggs = about 12 g) counts as the approved claim. New food values don't.

### 14.4 Turnaround and batching

- **Weekly batch:** send by Thursday 12:00 ET, back by Monday 12:00 ET (2 business days).
- **Rush:** 24 hours, at most 3 items a week, for errors or time-sensitive topics.
- **Seasonal batches:** Black Friday sent by Mon 9 Nov, New Year sent by Tue 1 Dec (§12).
- The packet is one sheet: claim, where it's used, source link and page, and a proposed wording. The RD returns approve, approve-with-edits or reject for each line.

### 14.5 Sign-off log

Use the package's single medical sign-off log, **`docs/medical-review-log.md`** (06-privacy-compliance §8, 08-build-plan H14). Don't start a second log. Whichever session records the first review creates the file. For content items, use a table with these columns (they extend 06's date, item, reviewer, changes):

`review_date | reviewer (name, credential) | item_type (claim, slideshow, tip, hook, web_page, other) | item_id and version | claim or change | source checked | decision (approved, approved_with_edits, rejected) | edits | re_review_by | notes`

After approval:

- Mark the claim "✓ RD YYYY-MM-DD" in Appendix A.
- Set `"rd_reviewed": true` for approved tips in `tips.json`.
- Only then publish.

**Release builds of the app ship only tips with `rd_reviewed: true`.** Debug builds may show all of them, labeled.

### 14.6 Re-review triggers

- **A label update.** Check DailyMed monthly for every supported medication. Example: the FDA asked on 13 Jan 2026 for the suicidal-ideation warning to be removed from Wegovy®, Zepbound® and Saxenda® labels. Our mood-change content therefore cites 988 and general advice, not the label.
- A new guideline or advisory.
- A change to Medicare Bridge rules.
- An error report from anyone.
- 12 months after the last sign-off.

### 14.7 Launch bootstrap (before Day 2)

The PLAN starts the RD retainer in M3. 08-build-plan H14 recruits an RD for the pre-launch review of `tips.json`, the prompts, the red-flag list and the web tools on **Days 8–15**. But social posts start on **Day 2**, and 00-decisions §11 rule 9 requires sign-off before any claim ships, including on social. So the content part of that review has to come first:

| By | What | Effort |
|---|---|---|
| **Day 1 if possible, Wed 30 Sep (Day 3) at the latest** | Appendix A (the claims bank) plus `ss_001`–`ss_060`, which are the only outlines the first 30 days use. Review them together. Any outline fact not yet in Appendix A (e.g. a derived gram total) is approved on the outline and added to the bank. | About 3–5 hours |
| **Days 8–15** (H14 window, before TestFlight on Day 14 where possible) | `tips.json`, `coach_quick_replies.json` (quick read), and everything else in H14 | Per H14 |

Budget: it isn't in the $200, so the RD is signed on creator terms (08 H14): free lifetime premium, and pay settled from the first Apple payout (Fri 4 Dec).

**If there is no sign-off by Day 2, the 9 slots carry claim-free posts only** until there is: "Who we are"; "What's your morning pill routine?"; "We're building a pill timer: what should it do?"; "What should we make next: pill, protein or side effects?". Start the angle test the day after sign-off, and decide on Day 14 with whatever complete days exist (at least 5). Never publish unreviewed facts.

---

## Appendix A — Claims bank (starter; every line is pending RD)

| ID | Approved wording (use as written) | Source |
|---|---|---|
| M-01 | Take the Wegovy® pill on an empty stomach, in the morning, with up to 4 fl oz of plain water. | Wegovy® pill Medication Guide; 00-decisions §6 |
| M-02 | Swallow it whole. Don't split, crush or chew it. | Wegovy® pill, Rybelsus®, Foundayo™ Medication Guides |
| M-03 | Wait 30 minutes before food, drinks or other oral medicines. | Wegovy® pill Medication Guide; 00-decisions §6 |
| M-04 | Plain water is the only drink that goes with the pill. Coffee, tea and juice wait. | Wegovy® pill Medication Guide |
| M-05 | Rybelsus® follows the same 30-minute rule. | Rybelsus® Medication Guide; 00-decisions §6 |
| M-06 | The prescribing information says food, other drinks or a shorter wait can lessen the medicine's effect. | Wegovy® / Rybelsus® Prescribing Information — **pharmacist to confirm wording** |
| M-07 | Foundayo™ has no food or water restrictions and can be taken any time of day. Taking it at the same time every day makes it easier to remember. | Foundayo™ Medication Guide ("any time of day"); the same-time line is a habit tip, not a label rule; 00-decisions §6 |
| M-08 | Missed doses: follow the instructions in your medication guide or ask your pharmacist. | 00-decisions §6 (fixed line) |
| M-09 | Change (rotate) your injection site with each weekly shot. Guides list the stomach area, thigh and upper arm. | Zepbound®, Mounjaro®, Wegovy®, Ozempic® Medication Guides |
| M-10 | Don't freeze pens. Check your guide for how long a pen can stay at room temperature. | Same |
| M-11 | Store Wegovy® pills in the original bottle, tightly closed, in a dry place at room temperature. | Wegovy® pill Medication Guide |
| M-12 | Tell every provider you take a GLP-1 before surgery or procedures with anesthesia or deep sedation. | GLP-1 Medication Guides |
| M-13 | Zepbound® and Mounjaro® guides say birth control pills may work less well after starting and after each dose increase; ask about a backup method. | Zepbound®, Mounjaro® Medication Guides |
| M-14 | With type 2 diabetes, insulin or a sulfonylurea raises the risk of low blood sugar. | GLP-1 Medication Guides |
| M-15 | Antacids are oral medicines: on the Wegovy® pill or Rybelsus®, they wait until the 30 minutes are up. | Derived from M-03 — **pharmacist to confirm** |
| M-16 | Rybelsus® and the Wegovy® pill are both oral semaglutide. Rybelsus® is prescribed for type 2 diabetes; the Wegovy® pill for weight management. | Rybelsus®, Wegovy® Prescribing Information |
| M-17 | GLP-1 pills are daily; most GLP-1 shots are weekly. Pens are kept in the fridge before use, and the guide says how long one can stay at room temperature. | 00-decisions §6; pen Medication Guides |
| S-01 | Common side effects include nausea, diarrhea, vomiting, constipation, stomach pain, headache, tiredness, upset stomach, dizziness, bloating, belching, gas and heartburn. | Wegovy® Medication Guide |
| S-02 | Stomach side effects were most common when people started and after dose increases, and often became less common over time. | Wegovy®, Zepbound®, Foundayo™ Prescribing Information |
| S-03 | Most stomach side effects were mild to moderate. | Same — **confirm per label** |
| S-04 | Nausea tips: split 3 meals into 4 or more smaller ones; eat slowly; stop when full; bland low-fat foods (crackers, toast, rice); foods with water (soup, gelatin); skip fried, greasy or very sweet foods; don't lie down after eating; fresh air; clear or ice-cold drinks. | Novo Nordisk and Lilly patient materials |
| S-05 | Vomiting and diarrhea can cause a loss of fluids (dehydration), which can make kidney problems worse. Drink fluids. | GLP-1 Medication Guides |
| S-06 | Tell your provider about nausea, vomiting or diarrhea that doesn't go away. | Wegovy® Medication Guide |
| S-07 | Reflux: smaller meals; avoid lying down for 2–3 hours after eating; raise the head of the bed; limit fatty, fried, spicy foods, alcohol and carbonated drinks. | NIDDK GER/GERD guidance |
| S-08 | Hair loss is listed as a possible side effect in the Wegovy® Medication Guide; shedding can also follow fast weight loss. | Wegovy® Medication Guide; general |
| S-09 | Sugar alcohols (sorbitol, maltitol, xylitol, erythritol) can cause gas, bloating or diarrhea in some people. | General nutrition |
| S-10 | Low blood sugar signs include shakiness, sweating, dizziness, hunger, confusion, headache and a fast heartbeat. | GLP-1 Medication Guides |
| S-11 | Eating very little can leave you tired and short on protein. | General nutrition |
| R-01 | Severe stomach pain that won't go away, with or without vomiting, possibly spreading to the back: stop the medicine and call your healthcare provider right away. | GLP-1 Medication Guides |
| R-02 | Can't keep fluids down, or signs of dehydration (very dark urine or peeing much less, dry mouth, dizziness when standing): call your prescriber now or get urgent care. Fainting or confusion: urgent care. | GLP-1 Medication Guides; general |
| R-03 | Upper stomach pain, fever, yellow skin or eyes, or clay-colored stools: possible gallbladder problems. Call your provider now; severe pain, urgent care. | GLP-1 Medication Guides |
| R-04 | Swelling of face, lips, tongue or throat, trouble breathing or swallowing, severe rash or itching, fainting, very fast heartbeat: get emergency help (911). | GLP-1 Medication Guides |
| R-05 | Lump or swelling in the neck, hoarseness, trouble swallowing, shortness of breath: tell your provider. | GLP-1 Medication Guides (boxed warning) |
| R-06 | New or worse low mood or thoughts of self-harm: tell your clinician; call or text 988; emergencies 911. | 988 Suicide & Crisis Lifeline |
| R-07 | Took more than prescribed: call your prescriber or Poison Control at 1-800-222-1222; severe symptoms, 911. | Poison Control |
| R-08 | Heart racing or pounding at rest for several minutes: tell your provider. | Wegovy® Medication Guide |
| R-09 | Constipation with severe belly pain, swelling, vomiting or no gas: call your prescriber. | General medical guidance |
| R-10 | With type 2 diabetes, report vision changes; sudden vision loss or a major change needs urgent care. | Wegovy®, Ozempic® Medication Guides; `prompts/redflag-rules.md` R8 |
| R-11 | Chest pain, fainting or trouble breathing: emergency care (911). | General; `prompts/redflag-rules.md` R9 |
| N-01 | Protein range: 1.2–1.6 g per kg of adjusted body weight per day; 80–120 g/day as a simple default. | Joint advisory ACLM/ASN/OMA/TOS 2025; Clinical Nutrition ESPEN 2026 review; 00-decisions §7 |
| N-02 | If you have kidney disease, ask your clinician before raising protein. (Always shown with N-01.) | 00-decisions §7 |
| N-03 | Per-meal hint: 0.3–0.4 g per kg of adjusted body weight, roughly 20–40 g per meal for many adults. | 00-decisions §7 |
| N-04 | Protein alone is likely not enough to keep muscle without strength training. | Joint advisory 2025 — **RD to confirm wording** |
| N-05 | Food values (always "about"): plain Greek yogurt single-serve 15–18 g, 1 cup 23 g; ½ cup cottage cheese 12–14 g; 1 large egg 6 g; 3 oz cooked chicken breast 26 g; 3 oz canned tuna or cooked shrimp 20 g; 1 cup milk 8 g; 1 cup kefir 9 g; string cheese 7 g; ½ cup edamame 9 g; 2 tbsp peanut butter 7 g; ½ cup cooked lentils 9 g protein and 8 g fiber; ½ cup black beans 7–8 g protein; 1 cup raspberries 8 g fiber; pear with skin 5 g fiber; 2 tbsp chia 8 g fiber. | USDA FoodData Central (typical values) |
| N-06 | Defaults: fiber 25 g/day; water 64 fl oz (1.9 L)/day; both editable. | 00-decisions §7 |
| N-08 | Ready-to-drink protein shakes often have 20–30 g of protein per serving, and ultra-filtered milk often about 13 g per cup. Check the label. | Product labels (typical range) |
| N-07 | Eating less can mean fewer vitamins and minerals; ask about a multivitamin or lab checks. | Joint advisory 2025 |
| P-01 | Adults: muscle-strengthening activity at least 2 days a week, working all major muscle groups. | Physical Activity Guidelines for Americans |
| E-01 | In the STEP 1 extension, one year after stopping semaglutide, participants had regained about two-thirds of the weight they had lost. | Wilding et al., Diabetes Obes Metab 2022 |
| E-02 | In a SURMOUNT-1 body-scan substudy, about a quarter of the weight lost was lean mass and about three-quarters fat, similar with placebo. | Look et al., Diabetes Obes Metab 2025 — **RD to confirm** |
| E-03 | Medicare GLP-1 Bridge: 1 Jul 2026 – 31 Dec 2027; $50 a month; covers the Wegovy® pill and injection, Foundayo™ and the Zepbound® KwikPen®; needs Medicare drug coverage; BMI 35+ qualifies alone, BMI 27+ with certain conditions; the prescriber submits prior authorization. | Medicare.gov fact sheet; CMS — **re-check before each use** |
| E-04 | "Food noise" is an informal term, not a diagnosis. | General |
| E-05 | Day-to-day weight changes with water, salt and bowel habits; watch the weekly trend. Weight loss often slows over time. | General |

Red-flag wording in content must stay consistent with the app's fixed cards (`prompts/redflag-rules.md` §3). If those cards change, update the R-claims the same day.

App-feature claims (timer, Live Activity, snap your plate, protein ring, one-tap log, red-flag message, doctor-ready PDF, reminders) are checked by the founder against the shipped build, not by the RD. Quote in-app text exactly as 01-product-spec writes it, e.g. the button **"I took my pill"**.

---

## Appendix B — Content file formats

**`hooks.csv`** — `id,pillar,angle,hook,format,notes`

- `id`: `h_001`…
- `pillar`: `pill|protein|sidefx|evergreen`
- `angle`: `A|B|C|E`
- `hook`: ≤12 words
- `format`: `carousel|screen_recording|comment_reply|stitch`
- `notes`: always starts with "pairs with ss_###". The primary hook equals the slideshow's `hook`. Hooks marked "format hook" are for replies, stitches and demos.
- Mix: A 42, B 42, C 42, E 24.

**`slideshows.csv`** — `id,pillar,angle,hook,slide2,slide3,slide4,slide5,slide6,cta,caption,source,rd_review_required`

- 7 slides: hook, slides 2–6, CTA. Each ≤25 words.
- `caption` has no CTA line; the factory inserts it (§7.1).
- `rd_review_required` = `yes` for all.

| Range | Pillar | Angles |
|---|---|---|
| `ss_001`–`ss_016` | pill | A ×8 (launch `ss_008`), B ×4, C ×4 |
| `ss_017`–`ss_032` | protein | B ×8 (launch `ss_024`), A ×4, C ×4 |
| `ss_033`–`ss_048` | sidefx | C ×8 (launch `ss_040`), A ×4, B ×4 |
| `ss_049`–`ss_060` | evergreen | E |

New outlines start at `ss_061`.

**`calendar-30d.csv`** — `date,day,account,slot,time_et,slideshow_id,format,angle_test,notes`

- 270 rows: 30 days × 3 accounts × 3 slots.
- `angle_test` values:
  - `A|B|C` on Days 2–14 (the test);
  - `winner` (AM, Days 15–31; the default shown assumes A won, and alternates are in `notes`);
  - `native` (PM, the account's own angle);
  - `E` (evergreen);
  - `launch`;
  - `none` (format slots).
- `notes` carry the version (`v2`), hook ID, variation and CTA phase.
- For `comment_reply` and `stitch` rows, `slideshow_id` is the script source.

**`tips.json`** (bundled in the iOS app) — an array of objects: `{id, title (≤40), body (≤280), tags: {medications, weeks, symptoms, pillar}, source, rd_reviewed}`

- `medications`: keys from 00-decisions §6, or `["all"]`.
- `weeks`: `[min, max]` weeks on medication, inclusive, numbered as in 03 §5.1 (week 1 = the first 7 days). **`999` means no upper limit.** A minimum of `0` also covers "starting soon" if the app passes 0; PlanBuilder treats starting soon as week 1, so `[0, 1]` tips show in both cases.
- `symptoms`: `SideEffectType` raw values from 00-decisions §6.1, or `[]`. The tips use `nausea, vomiting, diarrhea, constipation, stomach_pain, reflux, burping, bloating, fatigue, headache, dizziness, low_appetite, food_aversion, hair_shedding, injection_site`.
- Red-flag tips carry symptom tags so the TipEngine (03 §5.4) surfaces them when a matching side effect is logged. For example, the severe-stomach-pain and gallbladder tips carry `stomach_pain`, `nausea` and `vomiting`. The fixed red-flag card (01 §4.6) still takes priority.
- `pillar`: `pill|protein|sidefx|evergreen`. Suggested concern → pillar mapping for the TipEngine's "pillar matches the top concern" step:
  - muscle loss → `protein`
  - nausea → `sidefx`
  - plateaus, regain, food noise → `evergreen`
  - cost → `evergreen` (Medicare Bridge tips)
- **The app shows each tip's `source` line** ("Source: {source}", 01 §4.7; Apple 1.4.1).
- `rd_reviewed` stays `false` until the sign-off log says otherwise (§14.5). Release builds show only reviewed tips.
- Mix: pill 25, protein 24, sidefx 38, evergreen 13.

**`coach_quick_replies.json`** — `[{id, label (≤28), prompt, intent}]`

- `intent`: `nutrition|protein|sidefx|pill_routine|motivation|app_help`.
- Suggested display rules for the iOS session:
  - `qr_13` ("Plan my 30-minute wait") only for `wegovy_pill` and `rybelsus`;
  - `qr_12` and `qr_14` for oral medications;
  - `qr_15` ("Get ready for shot day") only for injections.
- For 01 §8.1's "3 chips matched to the user's recent side effects or concerns", match chips like this:

| Chip | Matches |
|---|---|
| `qr_06` | nausea, vomiting |
| `qr_07` | constipation, bloating |
| `qr_08` | reflux |
| `qr_09` | burping |
| `qr_10` | fatigue, dizziness |
| `qr_02` | low_appetite, food_aversion |
| `qr_11` | any side effect logged as Severe |
| `qr_01`, `qr_03` | concern "muscle loss" |
| `qr_16` | concern "plateaus" |
| `qr_17` | concern "food noise" |
| `qr_04`, `qr_05`, `qr_18`, `qr_19`, `qr_20` | General |

- Prompts contain no personal data. Red-flag handling stays with the fixed escalation rules (04-ai-spec §4).

---

## Appendix C — Source registry (check each link before publishing)

| Source | Where |
|---|---|
| Wegovy® pill: how to take (manufacturer) | https://www.wegovy.com/obesity/starting-wegovy/starting-wegovy-pill.html |
| Wegovy® injection and tablets: label and Medication Guide (DailyMed) | https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ee06186f-2aa3-4990-a760-757579d8f77b |
| Foundayo™ Medication Guide | https://pi.lilly.com/us/foundayo-us-mg.pdf |
| Zepbound®: managing side effects (manufacturer) | https://zepbound.lilly.com/side-effects |
| Rybelsus®, Ozempic®, Mounjaro®, Zepbound® Medication Guides | The current version on DailyMed (search by name) or the manufacturer's site |
| Joint advisory ACLM/ASN/OMA/TOS (2025) | https://pubmed.ncbi.nlm.nih.gov/40445127/ |
| Clinical Nutrition ESPEN review (2026), "Medical nutrition in the GLP-1 era" | https://pubmed.ncbi.nlm.nih.gov/42036071/ |
| STEP 1 trial extension (Wilding 2022) | https://pubmed.ncbi.nlm.nih.gov/35441470/ |
| SURMOUNT-1 body composition (Look 2025) | https://pubmed.ncbi.nlm.nih.gov/39996356/ |
| Physical Activity Guidelines for Americans, 2nd edition | https://odphp.health.gov/sites/default/files/2019-09/Physical_Activity_Guidelines_2nd_edition.pdf |
| NIDDK: acid reflux (GER and GERD) in adults | https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults |
| USDA FoodData Central | https://fdc.nal.usda.gov/ |
| Medicare GLP-1 Bridge fact sheet | https://www.medicare.gov/publications/12234-medicare-glp-1-bridge-glp-1-drugs-for-50-a-month.pdf |
| CMS Medicare GLP-1 Bridge | https://www.cms.gov/medicare/coverage/prescription-drug-coverage/medicare-glp-1-bridge |
| FDA: removal of the suicidal-ideation warning from GLP-1 RA labels (13 Jan 2026) | https://www.fda.gov/drugs/drug-safety-communications/fda-requests-removal-suicidal-behavior-and-ideation-warning-glucagon-peptide-1-receptor-agonist-glp |
| 988 Suicide & Crisis Lifeline | https://988lifeline.org/ |
| FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465) | https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465 |
| TikTok Community Guidelines: Integrity and Authenticity | https://www.tiktok.com/community-guidelines/en/integrity-authenticity |
| TikTok ad policy: weight management | https://ads.tiktok.com/help/article/tiktok-ads-policy-weight-management |
| Meta ad standards: health and wellness | https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness/ |
| Instagram originality change, 30 Apr 2026 (third-party report) | https://www.tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator/ |
| Reddit Help: Spam; Manipulated Content | https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam ; https://support.reddithelp.com/hc/en-us/articles/41180423371156-Manipulated-Content-and-Misleading-Behavior |
| FDA MedWatch (side-effect reporting) | fda.gov/medwatch, 1-800-FDA-1088 |
| Apple refunds | https://reportaproblem.apple.com |
