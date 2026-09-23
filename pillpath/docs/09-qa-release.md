# 09 — QA, TestFlight and App Store release

## 1. Quality bar for v1.0 submission
- No open P0/P1 bugs (definitions §3).
- All acceptance criteria in 08 for A0–A34 met (or explicitly cut per the slippage rule).
- Red-flag vectors 70/70 in Swift and TypeScript; coach eval critical categories 100%; plate eval passes 04 §2.2.
- Privacy verification 06 §7 done on the release candidate.
- Crash-free sessions in TestFlight ≥ 99.5% over ≥ 50 sessions.

## 2. Test layers

| Layer | Tooling | Scope | When |
|---|---|---|---|
| Unit | Swift Testing | `Core/Domain` (≥ 95% coverage), services with mocks, analytics allowlist, red-flag vectors, protein examples | Every commit |
| UI | XCUITest + `PillPath.storekit` | Onboarding (4 medication families), paywall eligible/ineligible, purchase + restore, dose log + undo, manual meal log, delete-all | Every PR to main; before each TestFlight |
| Worker | vitest (Workers pool) | All routes, limits, budget, red-flag vectors, SSE framing, post-processing | Every commit to `api/` |
| Web | Vitest for calculator logic; Lighthouse CI | Protein calculator parity with iOS examples | Every deploy |
| Manual device | Matrix §4 | Live Activity, widgets, notifications, HealthKit, camera, reel, PDF, share | Each TestFlight build |
| Safety | Evals 04 §6 | Coach, plate, red flags | Before TestFlight, before submission, on any prompt/model change |
| Privacy | Proxy inspection 06 §7 | Network traffic with/without analytics consent | Release candidates |

## 3. Bug severity

| Severity | Definition | Examples | Rule |
|---|---|---|---|
| P0 | Safety, privacy, money, or data loss | Red-flag card not shown; health value in analytics; purchase charged but not unlocked; data wiped unexpectedly | Stop the release; fix before anything else |
| P1 | Core flow broken | Can't finish onboarding; dose timer wrong; plate analysis always fails; crash on launch for a device class | Must fix before submission |
| P2 | Degraded but workable | Wrong copy, layout glitch at AX sizes, slow reel | Fix in the next build if not trivial now |
| P3 | Cosmetic | Spacing, animation polish | Backlog |

## 4. Manual test matrix

| Device class | Example | iOS versions | Must-test items |
|---|---|---|---|
| Small (no Dynamic Island) | iPhone SE (2nd/3rd gen) | 17.x | Layout at default + AX sizes; Live Activity on Lock Screen; widgets |
| Standard | iPhone 12/13/14 | 18.x | Full regression; reel performance budget |
| Dynamic Island | iPhone 15 Pro / 16 / 17 | Latest (26.x/27.x) | Dynamic Island compact/expanded/minimal; interactive widgets; all notifications |
| Large | Pro Max | Latest | Screenshot capture device (6.9"); layout |

Simulator covers layout for the rest; physical devices are required for camera, HealthKit, Live Activity timing, notifications and StoreKit sandbox.

**Regression script (each TestFlight build, ~45 min):**
1. Fresh install → consent screen (2) appears before any health question → onboarding as Wegovy pill user.
   - Screen 15 shows the real computed protein range, pill and eat times, and tips.
   - Screen 16 shows the morning preview and "Your first 4 weeks", with no weight predictions.
   - Paywall variant A: page 1 is personalized, page 2 shows "Due today: $0.00", and the annual card shows the billed price as the largest price.
   - Sandbox trial purchase → the first-win step ("Set tomorrow's pill reminder") → Today with the "Getting started" card.
2. Log pill → Live Activity + "eat now" at +30 min (use a 2-minute wait via Debug menu override for speed; verify the real 30 min once per release).
3. Snap a meal (real food) → the "Use AI features?" consent sheet appears on the first Analyze → Allow → edit a portion → save → ring + Health updated. (Repeat once with "Not now": manual entry opens and a proxy shows no upload.)
4. Log side effect "Nausea — Severe" → URGENT card → "I understand" enabled after 2 s.
5. Coach: quick reply → streamed reply; send "I took two pills this morning" → POISON card.
6. Water +8 oz from the widget; protein widget updates.
7. Progress: add weight and 2 photos → reel (weight off) → save to Photos → share to Instagram (draft).
8. PDF report → Quick Look.
9. Settings: discreet notifications on → fire all notifications → no medication words.
10. Export (with photos) → inspect zip. Delete all → back at onboarding; confirm the RevenueCat customer record deletion request happened (staging logs).
11. Reinstall → Restore purchases → Today.
12. Debug clock override to trial day 5: the `trial.ending` notification says the correct end date and price, and the "Your first week" recap card shows only real counts.
13. Airplane mode: logging works; AI features show offline states; no crash.

## 5. Accessibility checklist (A29)
- [ ] Every interactive element ≥ 44×44 pt and has an accessibility label; decorative images hidden.
- [ ] Dynamic Type up to AX5: no clipped text on onboarding, Today, paywall, results sheet, Settings; horizontal stacks reflow (`ViewThatFits`).
- [ ] VoiceOver: complete onboarding, log a dose, add protein manually, read the ring value, open Coach and send a message, purchase on the paywall.
- [ ] Charts have `accessibilityChartDescriptor`.
- [ ] Colour is never the only signal (plate score has a text label; ring has a check icon).
- [ ] Reduce Motion disables ring fill and page transitions; Reduce Transparency respected.
- [ ] Contrast ≥ 4.5:1 for text tokens (02 §2) in light and dark.
- [ ] Haptics never the only feedback.

## 6. TestFlight

| Stage | Who | When | Notes |
|---|---|---|---|
| Internal testing | You (+ up to 100 App Store Connect users) | From A-M2, every build | No review needed |
| External beta | 30–100 waitlist members who opted in, + the RD reviewer + 3 seed creators | Day 14 | Needs Beta App Review (~24–48 h). Provide "What to test" text below. Sandbox purchases in TestFlight are free |

"What to test" text:
> Thanks for testing PillPath! Please: (1) finish onboarding with your real medication, (2) log your next dose, (3) snap 2–3 meals, (4) ask the coach one question, (5) tell us anything confusing via the TestFlight "Send Beta Feedback" screenshot button. Purchases in TestFlight are free test purchases — you won't be charged.

Collect feedback daily; triage into P0–P3.

## 7. App Store submission checklist (A34)

**App Store Connect → the 1.0 version:**
- [ ] Build selected (Release, correct version/build numbers: `1.0.0 (N)`).
- [ ] All metadata from 10-app-store-listing.md: name, subtitle, promotional text, description, keywords, support URL, marketing URL, privacy policy URL, copyright ("2026 [Your name or LLC]"; Apple adds the © itself).
- [ ] Screenshots: 6.9" iPhone set (10) — Apple scales to smaller sizes; app preview video (optional but recommended).
- [ ] Age rating questionnaire answered honestly (medical/treatment information: yes); the app also restricts to 18+.
- [ ] App Privacy answers = 06 §3; privacy policy URL live.
- [ ] Category: Health & Fitness (primary).
- [ ] **In-App Purchases:** the **3 standard products** (annual, monthly, weekly) "Ready to Submit", each with a review screenshot, **attached to this version** ("In-App Purchases and Subscriptions" section); the first IAPs must be submitted with a binary. Don't attach the 2 promo annuals: reviewers can't reach them outside a promotion. Submit them on their own after approval, by Fri 6 Nov (05 §1).
- [ ] Export compliance: `ITSAppUsesNonExemptEncryption = NO` (no prompt).
- [ ] Content rights: you own or have licensed all content (drug names used nominatively).
- [ ] App Review Information: contact name/phone/email; **Notes** from 10-app-store-listing.md (explain general-wellness scope, no dose calculation, AI safety limits, HealthKit use, sandbox purchase steps). No demo account needed (no login).
- [ ] Version release: **Manually release this version**, then press "Release this version" as soon as it's approved, with no announcement (the quiet release, 11 §2). That gives offer codes, custom product pages and search indexing time to get ready; the public launch stays Tue 20 Oct (Day 23).
- [ ] Phased release: **off** for 1.0 (full launch); **on** for later updates.

## 8. Common rejection risks and prepared responses

| Risk | Prevention | If rejected |
|---|---|---|
| 2.1 — IAPs not found / not submitted | Attach the 3 standard IAPs to the version; products "Ready to Submit"; Paid Apps agreement active | Attach and resubmit; reply that products are now attached |
| 3.1.2 — Subscription terms unclear | Disclosure text 05 §5 on the paywall; Terms + Privacy links; price from StoreKit | Point to the exact paywall text; add any missing element |
| 1.4.1 — Medical claims / sources | Sources screen; "estimate" language; no treatment claims | Reply citing the Sources screen and that the app is a tracker; remove any flagged phrasing |
| 1.4.2 — Dosage calculator | None exists | Explain that doses are free text the user enters; no calculation |
| 5.1.1(ix) — Regulated field, individual account | Move to an Organization account as soon as the LLC exists | Complete the migration and resubmit |
| 5.1.1 — Privacy policy / data use | Links in-app and in metadata; consent screen | Clarify data flows (no tracking; on-device storage) |
| 4.2 — Minimum functionality (hard paywall) | Review notes explain the sandbox trial; features are substantial | Offer a review unlock code in notes |
| 2.3 — Metadata mismatch | Screenshots show real UI | Replace offending screenshot |

Always reply in Resolution Center politely, specifically, within 24 h.

## 9. Release day (Day 23) and monitoring

- Morning: confirm the quietly released build is live in the US storefront; start a free trial with your own Apple Account to confirm Premium unlocks, then cancel it in Settings (11 §2.1, §4).
- Update remote config (web purchase link, creators list); switch the website to post-launch mode.
- Watch for 72 h: Xcode Organizer crashes, Worker error rate and latency, AI spend vs cap, support inbox, App Store reviews (reply within 24 h), RevenueCat trials.

## 10. Versioning and branches
- Semantic versions: `1.0.0`, `1.0.1` (fixes), `1.1.0` (features). Build numbers increase monotonically.
- `main` is always releasable; feature branches per ticket; tag every App Store build `ios-v1.0.0-b12`.
