# PillPath — handoff (start here)

This folder is a complete, build-ready package for **PillPath**: a native iPhone app (Swift 6 / SwiftUI, iOS 17+) for people on GLP-1 medications, plus its Cloudflare backend, website, content engine, financial model and launch plan. The aim is $1M of revenue in 12 months from a $200 start (Base plan: $1.53M, passing $1M in July 2027; [docs/15](docs/15-financial-model.md)).

Everything a Claude Code session needs to build it is written down here. Where the founder must act, it says so.

---

## 1. How to start a Claude Code session on this package

1. Clone the repo on your Mac, then start Claude Code **inside `pillpath/`** so [`CLAUDE.md`](CLAUDE.md) loads automatically:
   ```bash
   cd <repo>/pillpath && claude
   ```
2. First message to the session:
   > Read `HANDOFF.md`, `CLAUDE.md` and `docs/00-decisions.md`. Then read the documents listed for the **[iOS | API | Web | Growth tools]** workstream in HANDOFF §3, and start with the first unticked ticket for that workstream in `docs/08-build-plan.md`. Work one ticket at a time; show me the acceptance criteria passing before you tick it.
3. One session per workstream works best:
   - the **Xcode session** does workstream A (iOS);
   - B (API), C (web) and D (growth tools) can run in parallel in other sessions, on the Mac or in the cloud.
   - A never waits for B: the app runs fully on `MockAIClient` and the StoreKit configuration file (§5).

---

## 2. What's in the package

| Path | What it is |
|---|---|
| [`CLAUDE.md`](CLAUDE.md) | Rules every session follows. Non-negotiable. |
| [`docs/00-decisions.md`](docs/00-decisions.md) | **Single source of truth**: identity, stack, services, IDs, prices, medications, AI, dates, rules. Wins every conflict. |
| [`docs/01-product-spec.md`](docs/01-product-spec.md) | Every screen, flow, state and string key of v1.0 |
| [`docs/02-design-system.md`](docs/02-design-system.md) | Colour tokens, type, components, icons, app icon |
| [`docs/03-architecture.md`](docs/03-architecture.md) | Xcode targets, folders, data model, domain algorithms, remote config, deep links, platform integrations, Worker API and schema, website structure |
| [`docs/04-ai-spec.md`](docs/04-ai-spec.md) | Meal-photo analysis, coach, red-flag layer, evals |
| [`docs/05-monetization.md`](docs/05-monetization.md) | App Store Connect and RevenueCat setup, paywalls, disclosures, web checkout, offer codes, experiments |
| [`docs/06-privacy-compliance.md`](docs/06-privacy-compliance.md) | Regulatory map, App Review mapping, privacy label, consent design, retention, breach playbook |
| [`docs/07-analytics.md`](docs/07-analytics.md) | Allowlisted events, KPIs, attribution, dashboards, daily digest |
| [`docs/08-build-plan.md`](docs/08-build-plan.md) | **The executable plan:** tickets H/A/B/C/D with acceptance criteria and the day-by-day schedule |
| [`docs/09-qa-release.md`](docs/09-qa-release.md) | Test layers, device matrix, regression script, accessibility, TestFlight, submission checklist, rejection responses |
| [`docs/10-app-store-listing.md`](docs/10-app-store-listing.md) | Paste-ready App Store metadata, keywords, screenshots, review notes, custom product pages, ratings |
| [`docs/11-launch-plan.md`](docs/11-launch-plan.md) | Go-to-market: pre-launch days, launch run of show, gates, channels, paid ads, platform-policy response, seasonal campaigns, month-by-month targets |
| [`docs/12-content-playbook.md`](docs/12-content-playbook.md) | Brand accounts, formats, cadence, hooks, compliance, community, RD review |
| [`docs/13-creator-program.md`](docs/13-creator-program.md) | Creator sourcing, offers, pay formulas, payout calendar, compliance, tracking |
| [`docs/14-clinic-edition.md`](docs/14-clinic-edition.md) | B2B Clinic Edition: product, HIPAA-ready lane, pricing, sales, gate and timeline |
| [`docs/15-financial-model.md`](docs/15-financial-model.md) | The 12-month model: assumptions, outputs, scenarios, sensitivity, cash, unit economics |
| [`docs/16-conversion-playbook.md`](docs/16-conversion-playbook.md) | How onboarding and the paywall get people to pay: the evidence, exact screen tactics, experiments, and the never list |
| [`docs/17-competitive-strategy.md`](docs/17-competitive-strategy.md) | Competitors (MeAgain, Shotsy, Noom, MyFitnessPal, Apple and others), our wedge and positioning, channel battles, war-gaming, monitoring |
| [`prompts/`](prompts/) | AI system prompts, output schema, red-flag rules and keywords, evals (70 red-flag vectors, 120 coach prompts) |
| [`content/`](content/) | 150 hooks, 60 slideshow outlines, 30-day calendar, 100 in-app tips, 20 coach quick replies, creator brief and tracker template |
| [`legal/`](legal/) | Drafts: privacy policy, consumer health data policy, terms, in-app disclosure strings, creator agreement. **Lawyer review required.** |
| [`finance/`](finance/) | `PillPath_Financial_Model.xlsx` (live formulas), `model.py` (reference engine), `build_workbook.py`, `snapshot.json` |
| `ios/`, `api/`, `web/`, `tools/` | Created by the build sessions (00 §10) |

---

## 3. Read order by workstream

| Workstream | Read, in this order |
|---|---|
| **Everyone** | `CLAUDE.md` → `docs/00-decisions.md` → this file |
| **A — iOS (Xcode session)** | 01 (all) → 02 → 03 §2–§9 → 04 §4 (client red-flag layer) → 05 §3–§7 → **16 §2–§4 and §7** → 07 → 06 §3–§4 and §7 → 08 section A → 09. Load `prompts/redflag_keywords.json`, `prompts/evals/redflag_vectors.json`, `content/tips.json` and `content/coach_quick_replies.json` into the app bundle and tests as 03 says. Copy strings from `legal/in-app-disclosures.md`. |
| **B — API (Worker)** | 03 §10 → 04 (all) → `prompts/*` → 06 §5–§6 → 08 section B. **Load the `claude-api` skill** before B4, B5, B10 and B11. |
| **C — Website** | 03 §11 → 02 → 12 §10 and §14 (content rules) → `legal/*` → 13 (Creators page) → 14 §10.2 (Clinics page) → 08 section C |
| **D — Growth tools** | 12 §13.3 (slideshow factory contract) → 12 §5.5 (hook tracker) → 13 §5.5 and §10 (payouts) → 07 §5 (digest) → 08 section D |
| **Founder** | 11 → 15 → 16 → 17 → 08 section H → 12 → 13 → 10 → 14 → `legal/*` → 06 |

---

## 4. The founder's checklist (only a human can do these)

From 08 section H, with dates (Day 1 = Mon 28 Sep 2026):

| When | Task |
|---|---|
| **Day 1** | **H1** name check (App Store, USPTO, domain) → final name. **H2** domain at Cloudflare + email routing. **H3** Apple Developer Program ($99). **H4** Claude Pro. **H5** social accounts. **H14** start recruiting the RD. **H17** platform policy check: read TikTok's Branded Content Policy and Community Guidelines and Meta's branded-content and health ad rules; record the result in 00 §12. |
| Day 2 | **H10** Cloudflare login and Turnstile; first posts go up (12). |
| Day 3 | **H6** App Store Connect: agreements, tax, banking, Small Business Program, app record and bundle IDs. RD sign-off on the claims bank (12 §14.7). |
| Day 4 | **H7** subscription group and 5 products; **H8** RevenueCat; **H9** PostHog. |
| Day 5 | **H11** Anthropic key and spend limit; **H13** start photographing plate-eval meals; creator DMs start (13 §3.1). |
| Day 10 | **H15** a physical test iPhone. |
| Day 12 | **H12** Stripe + RevenueCat Web Billing; Web Purchase Link into remote config. |
| Days 13–16 | Sign 3 seed creators (by Sat 10 Oct); TestFlight external beta (Sun 11 Oct); submit (Tue 13 Oct). |
| On approval | Quiet release; create the offer `CR-TRIAL14` and its custom codes (05 §1). |
| Tue 20 Oct | Public launch (11 §4). |
| By M2 | **H16** lawyer review of `legal/*`; LLC; D-U-N-S; Apple Individual → Organization. |

**Decisions only you can make** (each is noted where it applies):
1. **The final name and domain** (H1). If it isn't PillPath, search-and-replace `PillPath`/`pillpath` across the package first.
2. **The platform policy result** (H17 → 00 §12). This decides whether paid creator posts can run on TikTok.
3. **LLC now or later** (00 §1): launching as an Individual is a known App Review risk for a health app.
4. **Standard Apple EULA or custom Terms** (`legal/terms-of-service.md`, top note).
5. **Backups** (00 §2 recommends including data in the user's own device backups): confirm with counsel.
6. **Model tier changes** after evals (04 §1). The plan starts every AI feature on the largest tier.
7. **Every `[confirm: …]` marker** in `legal/` (73) and `docs/10` (10): `grep -rn "\[confirm" pillpath/`.

---

## 5. Build notes for Claude Code sessions

- **Mock mode first.**
  - The iOS app builds and runs end to end with `MockAIClient` (fixtures in `PillPathTests/Fixtures/`) and `StoreKit/PillPath.storekit`, which holds all 5 products (03 §2.4, §8.10).
  - No keys are needed to start. Real keys go into `ios/Config/*.xcconfig`, which is git-ignored; commit `Example.xcconfig` only.
- **Anthropic API work (workstream B):**
  - Load the **`claude-api` skill** in your Claude Code session. Use it to get the current model IDs, prices, structured-output syntax for image input, streaming helpers and stop-reason handling.
  - Put the model IDs only in the Worker's `PLATE_MODEL` / `COACH_MODEL` vars, and the prices in `*_PRICE_IN/OUT` (03 §10.1).
  - **Never write a model ID into the repo**, the app, docs or comments.
  - Start on the largest tier (00 §8).
- **Secrets:**
  - The Anthropic key and the RevenueCat secret key exist only as Worker secrets (`wrangler secret put`).
  - The RevenueCat public key, PostHog project key and API base URL are public by design and go in xcconfig.
- **Shared test vectors:** the red-flag layer must pass `prompts/evals/redflag_vectors.json` at **70/70** in Swift, in TypeScript and in the Python reference:
  ```bash
  python3 prompts/evals/redflag_reference.py
  ```
- **Evals before TestFlight and before submission:** plate eval, coach eval and red flags (04 §6). Record decisions in `prompts/evals/decisions.md`.
- **Dependencies:** iOS may use exactly two packages, RevenueCat and PostHog. Anything else needs the founder's written OK in 00-decisions first.
- **Strings:** all user-facing copy goes in `Localizable.xcstrings`, with the keys given in 01. Legal and consent strings are copied **word for word** from `legal/in-app-disclosures.md`.
- **Tickets:** tick the box in 08 only when every acceptance criterion is demonstrated. Add a one-line note with the date and commit.
- **When a spec is unclear:** don't guess on anything touching health, privacy, money or App Review. Check 00-decisions, then ask the founder. For everything else, make the smallest sensible choice and note it in the ticket.

---

## 6. The numbers (Base plan, 15-financial-model)

| | |
|---|---|
| 12-month revenue (Oct 2026 – Sep 2027) | **$1,532,281** |
| Month revenue passes $1M | **July 2027** |
| Month-12 revenue | $217,600 |
| 12-month operating profit | $720,579 (47%) |
| Lowest cash | $291 (October 2026) |
| Installs / new payers / active payers at month 12 | 427,574 / 38,396 / 24,796 |
| The number to watch | First-year revenue per 1,000 creator views: plan $7.84, floor $3 (Gate 2) |

Rebuild the model after changing any assumption:
```bash
python3 finance/model.py --all
python3 finance/build_workbook.py   # needs openpyxl + LibreOffice Calc; see 15 §11
```

---

## 7. Key dates

| Date | Event |
|---|---|
| Mon 28 Sep 2026 | Day 1 |
| Tue 29 Sep | First posts |
| Sun 11 Oct | TestFlight external beta; angle decision |
| Tue 13 Oct | Submit v1.0 |
| Sun 18 Oct | Gate 1 |
| **Tue 20 Oct** | **Public launch** |
| Fri 6 Nov | Submit the promo annuals |
| Wed 11 Nov | Gate 2 |
| Fri 13 Nov | Clinic gate |
| Fri 27 – Mon 30 Nov | Black Friday |
| Thu 3 Dec | First Apple payout |
| Fri 18 Dec | Last App Review submission of 2026 |
| Sat 26 Dec | Gate 3; New Year campaign to Sun 10 Jan |
| Mon 4 Jan 2027 | Clinic pilots |
| Fri 22 Jan 2027 | Gate 4 |

---

## 8. How this package was checked

- **Financial model:** the workbook (2,729 formulas) recalculates with zero errors and matches `model.py` to the cent. That covers Base, Bear and Bull, AI tiers, a 5×5 sensitivity grid and install shocks.
- **Red flags:** the reference detector passes 70/70 vectors.
- **Limits:** App Store copy lengths, CSV column counts and hook word counts were checked by script.
- **Consistency:** the documents were reconciled against 00-decisions, including consent order, analytics opt-in, IAPs at launch, offer codes, clinic timing, creator pay and platform policy.
- **Not verified directly:** some sources, including tiktok.com and several vendor and label pages, were blocked from the research environment and were read through search summaries. Each document says where. Confirm those before relying on them, especially H17.

Not legal, medical, tax or financial advice. The drafts in `legal/` and every health fact in `content/` need professional review before use, as each file says.
