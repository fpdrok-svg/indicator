# 01 — Product specification (v1.0)

This is the complete behavioural spec for PillPath v1.0 on iPhone. Build exactly this; anything not here is out of scope for v1.0 (see §12 for the later roadmap). Canonical values (IDs, prices, medications, targets) live in [00-decisions.md](00-decisions.md). Visual specs are in [02-design-system.md](02-design-system.md); how to build it is in [03-architecture.md](03-architecture.md); analytics event names referenced here are defined in [07-analytics.md](07-analytics.md).

**Conventions in this document**
- `Copy` blocks are final English strings. Put every one in the String Catalog (`Localizable.xcstrings`) with the key shown in brackets, e.g. `[onb.welcome.title]`.
- `{placeholders}` are filled at runtime.
- "®/™ on first use" means the first mention of a drug brand on a screen carries its mark; later mentions on the same screen don't.
- Every screen lists its analytics events (only sent if the user opted in; see 07).

---

## 1. App map

```
Launch
 ├─ Onboarding not finished ─────────► Onboarding (16 screens) ─► Paywall
 ├─ Onboarding finished, no entitlement ────────────────────────► Paywall
 └─ Entitlement "premium" active ───► Main tab bar
                                        ├─ Today
                                        ├─ Log
                                        ├─ Coach
                                        ├─ Progress
                                        └─ Settings
```

- **Hard paywall.** No free tier in v1.0. The paywall has no close button. Restore, "Have a code?" and (US) "Subscribe on the web" are always available on it.
- **Entitlement check order at launch:** read RevenueCat cached `CustomerInfo` synchronously (instant) → show the right root → refresh in the background → if the entitlement changes, swap the root with a cross-fade.
- **Offline launch** with a cached active entitlement opens the tab bar. With no cache and no network, show the paywall with an inline "You're offline — connect to continue" banner and a Retry button.
- **Grace period / billing retry:** if RevenueCat reports the entitlement active in a billing-issue state, keep full access and show a non-blocking banner on Today: `Copy [today.billing.banner]` "There's a problem with your payment. Update it in Settings to keep PillPath." with a button that opens Apple's manage-subscriptions sheet.

---

## 2. Onboarding (16 screens, then the paywall)

**Global rules**
- A thin progress bar across the top on screens 2–14 (13 steps). Back chevron top-left on screens 2–16. Swipe-back enabled.
- Primary button pinned to the bottom safe area, full width, 56 pt tall. Disabled until required input is valid.
- All answers save to an in-memory `OnboardingDraft`; the `UserProfile`, `Medication` and reminder records are written **once**, when the user taps the primary button on screen 16.
- If the app is killed mid-onboarding, restart at screen 1 with the draft discarded (simpler and safe).
- Events: `onboarding_step_viewed {step}` on every screen appear; `onboarding_completed` when screen 16's button is tapped.

### Screen 1 — Welcome (`step: welcome`)
- Hero illustration: a pill and a protein ring (02 §6).
- `Copy [onb.welcome.title]` **Your GLP-1, made easier**
- `Copy [onb.welcome.body]` Time your pill, hit your protein and handle side effects — in seconds a day.
- Primary: `Copy [onb.welcome.cta]` **Get started**
- Footer (caption size, secondary colour):
  - `Copy [onb.welcome.footer]` For adults 18+. General wellness information, not medical advice.
  - Two text buttons in a row: `Copy [common.restore]` "Restore purchases" · `Copy [common.have_code]` "Have a code?"
- Restore: calls RevenueCat restore; if `premium` becomes active → skip to the tab bar with a toast `Copy [common.restore.success]` "Welcome back — your subscription is active." If nothing found → alert `Copy [common.restore.none]` "We couldn't find a subscription for this Apple Account."
- Have a code: opens Apple's offer-code redemption sheet (05 §7). When remote config `features.clinic_enabled` is true, it first asks `Copy [common.code.choose]` "Clinic code or offer code?" (14-clinic-edition §1.2).

### Screen 2 — Consent (`step: consent`)
Shown **before any health question**. Washington's My Health My Data Act requires consent before health data is collected, and nothing is sent to analytics until this screen is answered (06 §4).
- `Copy [onb.consent.title]` **Your health data stays on your iPhone**
- Short text: the exact Consent 1 short text from `legal/in-app-disclosures.md` §6.1, with an expandable `Copy [onb.consent.details]` "Full details" section containing the long text. Links: Consumer Health Data Privacy Policy · Privacy Policy · Terms.
- Required checkbox: `Copy [onb.consent.age]` "I'm 18 or older."
- Separate card, **nothing pre-selected**:
  - `Copy [onb.consent.analytics.q]` **Share usage analytics? (optional)**
  - `Copy [onb.consent.analytics.body]` "Events like "opened the protein screen" go to PostHog with a random ID. Never your health entries, photos or messages."
  - Two buttons with equal weight: `Copy` "Share analytics" / "Don't share".
- Primary `Copy [onb.consent.cta]` **I agree**. It stays disabled until the age box is ticked and one analytics button is chosen. If the age box is unticked and the user taps it: helper `Copy [onb.consent.age_block]` "PillPath is only for adults 18 and older."
- Secondary `Copy [common.not_now]` "Not now" → sheet `Copy [onb.consent.declined]` "PillPath needs your OK to save your logs on this iPhone. You can read our free guides on the website in the meantime." Buttons: "Go back" · "Open the guides" (website). Nothing is saved.
- Stored: `ageConfirmedAt = now`, `consentHealthAt = now`, `consentVersion = "CHD-v1"`, `consentAnalytics = bool`. The same records go into the data export.
- Analytics start **only after** this screen, and only if the user chose "Share analytics". Screen 1 sends nothing.
- AI features have their own consent, asked the first time the user taps **Analyze** or sends a coach message (§5.1, §8.3), never here.

### Screen 3 — Medication (`step: medication`)
- `Copy [onb.med.title]` **Which GLP-1 are you taking?**
- Single-select list of cards (icon + name + small route label):

| Card label | Key | Icon | Route label |
|---|---|---|---|
| Wegovy® pill | `wegovy_pill` | pill | Daily pill |
| Foundayo™ | `foundayo` | pill | Daily pill |
| Rybelsus® | `rybelsus` | pill | Daily pill |
| Zepbound® | `zepbound` | pen | Weekly shot |
| Mounjaro® | `mounjaro` | pen | Weekly shot |
| Wegovy® injection | `wegovy_pen` | pen | Weekly shot |
| Ozempic® | `ozempic` | pen | Weekly shot |
| Compounded semaglutide | `compounded_sema` | vial | Your schedule |
| Compounded tirzepatide | `compounded_tirz` | vial | Your schedule |
| Other GLP-1 | `other_glp1` | pill+pen | Your schedule |
| I'm starting soon | `starting_soon` | calendar | — |

- If "I'm starting soon": an inline follow-up picker appears "Which one?" with the same list minus "starting soon" plus "Not sure yet". Store `medicationKey` (or `other_glp1` for not sure) and `isStartingSoon = true`.
- Caption under the list: `Copy [onb.med.caption]` Brand names belong to their owners. PillPath isn't affiliated with any drug maker.
- Event: `onboarding_answer {step: medication, value: <key>}` (the medication key is **not** sent — see 07 §4; send `value: "pill" | "shot" | "other"` only).

### Screen 4 — Dose and start date (`step: dose`)
- `Copy [onb.dose.title]` **What dose did your prescriber give you?**
- Field: decimal number with a fixed "mg" suffix, placeholder `Copy [onb.dose.placeholder]` "e.g. 4". Valid range 0.01–100. Optional.
- Field: date picker. Label `Copy [onb.dose.start_label]` "Started on" (or "Starting on" when starting soon). Default today. Allowed range: 5 years ago to 1 year ahead.
- Helper text: `Copy [onb.dose.helper]` We only use this to show your timeline. PillPath never suggests or changes doses.
- Secondary text button: `Copy [common.skip]` "Skip for now" (leaves dose empty, start date = today).
- **No dose presets, pickers of strengths, or "typical dose" hints.** Free entry only.

### Screen 5 — Timing (`step: timing`) — content depends on medication

**A. Wegovy pill or Rybelsus**
- `Copy [onb.timing.pill30.title]` **When do you usually wake up?**
- Time wheel, default 6:30 AM.
- Info card (tinted):
  - `Copy [onb.timing.pill30.card]` The {Wegovy® pill|Rybelsus®} works best on an empty stomach with up to 4 oz of plain water. Then wait 30 minutes before food, drinks or other pills. We'll time it for you.
  - Source link: `Copy [common.source.medguide]` "From the Medication Guide" → opens the official guide URL (03 §9 table).
- Stored: `reminderTime = wakeTime`; `waitMinutes = 30`.

**B. Foundayo**
- `Copy [onb.timing.foundayo.title]` **What time works for your daily pill?**
- Time wheel, default 8:00 AM.
- Card: `Copy [onb.timing.foundayo.card]` Foundayo™ can be taken any time of day, with or without food. Taking it at the same time every day makes it easier to remember.
- Stored: `reminderTime`; `waitMinutes = 0`.

**C. Weekly shots (Zepbound, Mounjaro, Wegovy injection, Ozempic)**
- `Copy [onb.timing.shot.title]` **Which day is your shot day?**
- Weekday segmented picker (Sun–Sat), default today's weekday; time wheel, default 9:00 AM.
- Card: `Copy [onb.timing.shot.card]` We'll remind you on shot day and help you rotate injection sites, as your medication guide recommends.
- Stored: `schedule = weekly(weekday)`, `reminderTime`.

**D. Compounded or Other**
- `Copy [onb.timing.custom.title]` **How often do you take it?**
- Segmented: Daily · Weekly · Every __ days (stepper 2–14). Time wheel default 9:00 AM. If weekly → weekday picker.
- Toggle: `Copy [onb.timing.custom.wait]` "I need to wait before eating after I take it" → if on, stepper "Wait __ minutes" (5–60, step 5, default 30). This lets users follow their own pharmacy's instructions without the app choosing a rule.

**E. Starting soon** — same as the chosen medication's variant, with the title prefixed `Copy [onb.timing.soon.prefix]` "Once you start: ".

### Screen 6 — Weight (`step: weight`)
- `Copy [onb.weight.title]` **Where are you starting?**
- Units toggle lb / kg (default from device locale: US → lb).
- Field "Current weight" (required). Valid 70–700 lb (32–318 kg).
- Field "Goal weight" (optional). If goal ≥ current, show inline note `Copy [onb.weight.goal_note]` "Your goal is optional — you can set it later." and don't block.
- Caption: `Copy [onb.weight.caption]` Used for your protein target and progress chart. It stays on your iPhone.
- On continue: creates the first `WeightEntry` (source manual) at save time (screen 16).

### Screen 7 — About you (`step: about`) — optional
- `Copy [onb.about.title]` **Help us set your protein target**
- Height: ft + in wheels (US) or cm field. Valid 4'0"–7'6" (122–229 cm).
- Sex: segmented Female · Male · Prefer not to say.
- Age range: segmented 18–29 · 30–39 · 40–49 · 50–64 · 65+.
- Caption: `Copy [onb.about.caption]` Optional. Without these we use a standard 80–120 g range.
- Secondary: "Skip".

### Screen 8 — What matters most (`step: concerns`)
- `Copy [onb.concerns.title]` **What matters most right now?** subtitle `Copy [onb.concerns.sub]` "Pick up to 3."
- Multi-select chips (max 3; a 4th tap shakes the chip and shows "Up to 3"):
  `keep_muscle` Keeping muscle · `side_effects` Handling side effects · `never_miss` Never missing a dose · `plateaus` Getting past plateaus · `food_noise` Quieting food noise · `enough_protein` Eating enough protein · `keep_off` Keeping the weight off later
- Required: at least 1.

### Screen 9 — Side effects (`step: side_effects`)
- `Copy [onb.se.title]` **Any side effects lately?**
- Multi-select chips; "None" is exclusive: Nausea · Vomiting · Diarrhea · Constipation · Stomach pain · Reflux / heartburn · Burping · Bloating · Tiredness · Headache · Dizziness · Low appetite · Food aversions · Hair shedding · Injection-site reaction (only shown for shot medications) · None. Keys are the `SideEffectType` values in 00-decisions.md §6.1.
- Persistent red-flag caption (caution colour, with an icon):
  `Copy [onb.se.redflag]` If you have severe stomach pain that won't go away, can't keep fluids down, or feel very unwell, contact your prescriber now. In an emergency, call 911.
- These become `SideEffectLog` entries dated today with severity "mild" **only if** the user later confirms on Today (don't auto-create logs); here they only seed tip selection and Today's quick-log chips.

### Screen 10 — Eating (`step: eating`)
- `Copy [onb.eat.title]` **How do you usually eat?**
- Meals per day: segmented 1–2 · 3 · 4+. Toggle `Copy [onb.eat.skip]` "I often skip meals".
- Protein foods you like (multi-select, optional): Greek yogurt · Eggs · Chicken · Fish · Tofu / tempeh · Beans / lentils · Protein shakes · Cottage cheese · Cheese · Beef / pork · Turkey · Jerky · Other.
- Used for coach suggestions and tips (stored locally).

### Screen 11 — Activity (`step: activity`)
- `Copy [onb.act.title]` **Do you do strength training?**
- Single-select: Not yet · 1–2 times a week · 3+ times a week.
- Caption: `Copy [onb.act.caption]` Strength training plus enough protein helps protect muscle while you lose weight. (Source: 2025 joint nutrition advisory)

### Screen 12 — Where did you hear about us? (`step: attribution`)
- `Copy [onb.attr.title]` **How did you find PillPath?**
- Single-select: TikTok · Instagram · Facebook · YouTube · Reddit · A friend or family member · My clinic · App Store search · Google or AI search · Other
- If TikTok, Instagram, Facebook or YouTube → optional text field `Copy [onb.attr.creator]` "Creator name or code (optional)" with autocomplete from the remote-config creator list (03 §6).
- Stored locally and set as RevenueCat subscriber attributes `attr_source` and `attr_creator` (05 §9). This is the main creator-attribution signal, so it is **not** skippable — but "Other" is fine.

### Screen 13 — Reminders pre-prompt (`step: notifications`)
- `Copy [onb.notif.title]` **Never miss a dose — or a meal window**
- Three rows with icons, filled from answers:
  - Pill 30-min: "Pill reminder at {6:30 AM}" · "'You can eat now' at {7:00 AM}" · "A protein nudge in the afternoon"
  - Foundayo: "Pill reminder at {8:00 AM}" · "A protein nudge in the afternoon" · "A weekly weigh-in reminder"
  - Shots: "Shot-day reminder on {Sunday} at {9:00 AM}" · "Site rotation reminders" · "A protein nudge in the afternoon"
- Primary `Copy [onb.notif.cta]` **Turn on reminders** → system permission prompt (alert, sound, badge). Whatever the result, continue.
- Secondary `Copy [common.not_now]` "Not now".
- Events: `permission_prompted {type: notifications}`, `permission_result {type, granted}`.

### Screen 14 — Apple Health pre-prompt (`step: health`)
- `Copy [onb.health.title]` **Connect Apple Health (optional)**
- Rows: `Copy` "Read your weight and steps" · "Save the protein and water you log" · "Everything stays on your iPhone"
- Primary `Copy [onb.health.cta]` **Connect Apple Health** → HealthKit authorization (types in 03 §8). Secondary "Skip".
- Events: `permission_prompted {type: healthkit}`, `permission_result {type, granted}` (HealthKit doesn't reveal read-authorization status; send `granted: unknown` for read).

### Screen 15 — Building your plan (`step: building`)
- Full-screen, no buttons, ~3.5–4 s total. An animated ring fills while three lines tick in sequence (about 1 s each). **Each line ends with the real value just computed** (16 §2.2):
  - `Copy [onb.build.protein]` "Setting your protein range… **{95–125} g a day** ✓"
  - `Copy [onb.build.routine]` "Timing your {pill routine|shot day}… **{pill 6:30 AM → eat from 7:00 AM | Sunday 9:00 AM}** ✓"
  - `Copy [onb.build.tips]` "Picking tips for week {n}… **{3} tips for {nausea|your routine}** ✓"
- Computes the plan (03 §5.3) before the animation starts, so every value shown is real. No fake percentages or invented "data points". With Reduce Motion, show the finished list at once.

### Screen 16 — Your plan (`step: plan`)
- `Copy [onb.plan.title]` **Your plan for week {n}** (week 1 if starting soon or no date)
- Cards (vertical stack):
  1. **Protein** — `Copy` "{95–125} g a day · about {30} g per meal" + caption "If you have kidney disease, ask your clinician before raising protein."
  2. **Routine** —
     - 30-min pill: "Take your pill at {6:30 AM} → eat from {7:00 AM}"
     - Foundayo: "Take your pill at {8:00 AM}, with or without food"
     - Shot: "Shot day: {Sunday} at {9:00 AM} · rotate sites"
     - **Morning preview:** a short looping animation (under 4 s, no sound) of the Lock Screen: the pill reminder, the countdown and "You can eat now ✓" at {7:00 AM}. Foundayo shows the daily reminder, and shots show the shot-day reminder. It's a rendered mock of the real Live Activity (02 §5), marked `Copy [onb.plan.preview]` "Your mornings with PillPath". Reduce Motion shows a still.
  3. **Your first 4 weeks** — `Copy [onb.plan.weeks]` four rows built from the top concern and medication (16 §2.3): "Week 1: Lock in your {pill|shot} routine" · "Week 2: Hit your protein range 4 days out of 7" · "Week 3: Spot your side-effect patterns" · "Week 4: Your first progress reel and doctor-ready report". **No weight predictions or goal dates.**
  4. **This week's focus** — the top chosen concern with a 3-item checklist from `content/tips.json` (tags match).
  5. **Water** — "{64} oz a day"
- Source line (caption): `Copy [onb.plan.source]` Protein range based on the 2025 joint advisory from ACLM, ASN, OMA and TOS. Your clinician or dietitian may set a different target.
- Primary `Copy [onb.plan.cta]` **Start my plan** → saves all records, schedules notifications (per permission), fires `onboarding_completed`, then presents the paywall.

---

## 3. Paywall (summary — full spec in [05-monetization.md](05-monetization.md))

- Shown after screen 16, at every launch without entitlement, and from Settings → Subscription.
- Two variants (A multi-page, B single-page) assigned by remote config; A is the default.
- Always shows: plan picker (annual preselected), trial explainer (if eligible), exact subscription disclosure text, Restore, Terms, Privacy, "Have a code?", and on the US storefront "Subscribe on the web".
- **Personalized** from onboarding answers (medication, top concern, protein range, pill or shot time) and, for creator-attributed users, a line with the creator's code (05 §3; 16 §3).
- **Never:** a free-trial toggle, a discount at the moment of decline, a fake countdown or an invented user count (16 §7).
- On purchase success: confetti-free, calm success sheet `Copy [pw.success.title]` "You're in. Let's do week {n}." → **one guided first action** (§4.11), then Today.
- If the user leaves the app on the paywall without buying, schedule **one** local notification 24 h later (§7, "Plan ready").

---

## 4. Today tab

Scrollable vertical stack, 16 pt side margins, 12 pt gaps between cards. Pull-to-refresh re-reads HealthKit and recalculates.

### 4.1 Header
- Large title: time-of-day greeting `Copy [today.greeting.morning|afternoon|evening]` "Good morning" / "Good afternoon" / "Good evening".
- Subtitle: `Copy [today.subtitle]` "Week {n} on {Medication short name}" — hidden if start date unknown. If starting soon: "{d} days until you start".
- Right side: streak chip (§4.9) and a small avatar button → Settings.

### 4.2 Dose card (state machine)

**30-minute pill (`wegovy_pill`, `rybelsus`, or custom with wait)**

| State | When | Content | Actions |
|---|---|---|---|
| `due` | No dose logged today | Title `Copy [today.dose.due.title]` "Take your pill". Sub `Copy [today.dose.due.sub]` "Empty stomach · up to 4 oz plain water". | Big primary button `Copy [today.dose.took]` **I took my pill** |
| `waiting` | Dose logged < 30 min ago | Countdown ring with remaining mm:ss; title `Copy [today.dose.wait.title]` "Eat & drink at {7:04 AM}"; sub `Copy [today.dose.wait.sub]` "Plain water only until then. Live Activity is on your Lock Screen." | Text button `Copy [common.undo]` "Undo" (visible for 5 min after logging) |
| `done` | ≥ 30 min since dose | Title `Copy [today.dose.done.title]` "Pill taken at {6:34 AM} ✓"; sub `Copy [today.dose.done.sub]` "You can eat now — aim for ~{30} g protein at breakfast." | Button `Copy [today.dose.log_breakfast]` "Snap breakfast" → plate camera |
| `late` | Not logged and local time ≥ reminderTime + 4 h | Title "Haven't logged your pill yet?"; sub `Copy [today.dose.late.sub]` "Log it if you took it. If you missed a dose, follow your medication guide or ask your pharmacist." | Primary "I took my pill" (with a time picker sheet "When?" defaulting to now) · link "Medication guide" |

- Tapping **I took my pill**: creates `DoseLog(takenAt: now, waitUntil: now+30min)`, starts the Live Activity (03 §8.3), schedules the "You can eat now" notification at `waitUntil`, haptic success, fires `dose_logged {route: oral}`.
- "When?" sheet lets a user log a dose taken earlier (up to 12 h back). If `takenAt + 30 min` is already past, skip the timer and go straight to `done`.
- **Undo** deletes the DoseLog, ends the Live Activity, cancels the "eat now" notification.

**Foundayo / daily pill without wait**: states `due` → `done` (no `waiting`). Due sub-copy: `Copy [today.dose.foundayo.sub]` "Any time of day, with or without food."

**Weekly shot**
| State | Content | Actions |
|---|---|---|
| `not_today` | "Next shot: {Sunday} ({in 3 days})". Sub: "Last site: {Left thigh}". | none |
| `due` (shot day, not logged) | "It's shot day" · sub "Last time: {left thigh}. Rotating sites helps your skin." | Primary `Copy [today.shot.log]` **Log my shot** → site sheet |
| `done` | "Shot logged {Sunday 9:12 AM} · {Right thigh}" | "Edit" |
| `overdue` (1–6 days after shot day, not logged) | "Your shot day was {Sunday}." sub: "Log it if you took it. For missed doses, follow your medication guide." | "Log my shot" · "Medication guide" |

- **Site sheet:** body diagram with 6 tappable zones — abdomen left/right, thigh left/right, upper arm left/right (upper arm labelled "(if someone else injects)" per common guides). The zone used last time is dimmed with a "Last time" label; the app highlights the next zone in a simple fixed rotation (abdomen L → abdomen R → thigh L → thigh R → arm L → arm R). The user can pick any zone. Save creates `DoseLog(route: injection, site:)`.

**Custom schedule (every N days)**: same as weekly with "due every {N} days".

### 4.3 Protein card
- Ring (02 §5.1) showing today's total vs the target range: fill to the lower bound = 100% ring; beyond lower bound, the ring turns the "in range" colour; above the upper bound, a small "Above range" label (no warning colour — it's fine).
- Centre: `{42}` large, `/ {95}–{125} g` small.
- Under the ring: `Copy [today.protein.hint]` "Aim for ~{30} g at each meal."
- Buttons: primary `Copy [today.protein.snap]` **Snap a meal** (camera) · secondary `Copy [today.protein.add]` "Add manually".
- **Add manually** sheet: quick chips +10 g · +15 g · +20 g · +25 g · +30 g, a custom grams field, optional name field ("e.g. protein shake"), Save. Creates `MealLog(source: manual)`.
- Last 3 meals today listed below the buttons (name, protein g, time), tap → meal detail.

### 4.4 Water card
- 8 glass icons (each = 8 fl oz, or 250 mL in metric) filling left to right, text "{24} / {64} oz".
- Tap the card's "+8 oz" button to add one glass; long-press for a sheet with 4 / 8 / 12 / 16 oz and custom.
- Creates `WaterLog`. If HealthKit authorized for water, writes `dietaryWater`.

### 4.5 Food-noise check-in
- Shown once per day after 10:00 local until answered; afterwards collapses to a one-line summary with a 14-day sparkline.
- `Copy [today.fn.title]` "How loud is food noise today?"
- Slider 1–10 with labels `Copy` "1 · Quiet" and "10 · Constant". Save button.
- Info (i) button: `Copy [today.fn.info]` "Food noise is the constant, intrusive thinking about food many people notice less on GLP-1 medications. Tracking it helps you and your clinician see patterns."

### 4.6 Side-effect quick log
- `Copy [today.se.title]` "How are you feeling?"
- Horizontal chips: the user's onboarding picks first, then the full list (§2 screen 9 list minus "None"), then "+ Other".
- Tap chip → bottom sheet: severity segmented Mild · Moderate · Severe, optional note, Save. Creates `SideEffectLog`.
- **Red-flag rule:** if severity = Severe and type ∈ {nausea, vomiting, diarrhea, stomach pain, dizziness}, or type = "stomach pain" at any severity with the note matching red-flag keywords (prompts/redflag-rules.md), then after saving show the **Red-flag card** (§9) as a sheet.
- After saving, a matching tip appears inline ("Try this: …") from tips.json with its source line.

### 4.7 Tip of the day
- One card; selection rules in 03 §5.4 (medication, week, recent side effects, concerns; never repeat within 14 days).
- Content: title, body, source caption `Copy` "Source: {source}". Buttons: thumbs up / thumbs down (stored locally; `tip_feedback {tip_id, value}`).

### 4.8 Coach teaser
- Small card: `Copy [today.coach.teaser]` "Questions about side effects or what to eat? Ask the coach." → Coach tab. Hidden after the user has sent ≥ 3 coach messages.

### 4.9 Streaks
- Daily pills: consecutive days with a dose logged (today counts once logged; yesterday's gap breaks it).
- Weekly shots: consecutive shot weeks logged on or before shot day + 1 day.
- Plus "Protein days": consecutive days reaching the lower bound.
- Header chip shows the dose streak if ≥ 2, else protein streak if ≥ 2, else hidden. `Copy [today.streak]` "{5}-day streak".
- Milestones at 7, 14, 30, 60, 90, 180, 365 days: a calm sheet "{7} days in a row. Nice work." with a button "Share" (renders a 1080×1920 streak card image with watermark) — optional share.

### 4.10 Empty / first-day state
- If no logs yet today and it's the first day: a dismissible card at the top `Copy [today.first.title]` "Start with one thing today" with three links: "Log your pill/shot", "Snap your next meal", "Tap +8 oz after a glass of water".

### 4.11 First win and "Getting started" (Day 0)
- Right after the purchase success sheet, one guided action by medication (16 §4.1):
  - 30-minute pill: `Copy [first.pill]` "Set tomorrow's pill reminder: {6:30 AM}", with **Confirm** and **Change time**.
  - Foundayo: "Pick your daily pill time".
  - Weekly shot: "Log your last shot so we can track your site rotation".
  - Starting soon: "Save your start date".
- Then Today shows a **Getting started** card with 3 items: reminder set · first dose logged · first meal snapped. Each item ticks when done and fires `activation_step_completed {step}` (07). The card hides when all 3 are done or it's dismissed.

### 4.12 "Your first week" recap (trial Days 5–6)
- Shown once, on the first open on trial day 5 or 6, if the user is in a trial. It uses real counts only: `Copy [today.recap]` "Your first week: {6} doses logged on time · {4} days in your protein range · {Your first reel is ready}". It adds the renewal line: "Your plan renews on {Wed, Oct 28} for {$49.99}/year. Manage in Settings."
- Hidden if there's nothing to show (no logs). Fires `trial_recap_viewed`.

---

## 5. Plate analysis (meal photo)

### 5.1 Capture
- Full-screen camera (03 §8.5). Controls: shutter, flash toggle, "Photos" (opens `PhotosPicker`, single image), close.
- Overlay hint (fades after 3 s): `Copy [plate.hint]` "Fit the whole plate in the frame."
- After capture: preview with `Copy` "Retake" / **"Analyze"**.
- **AI consent (first use only).** The first time the user taps Analyze, and again whenever it's off, show the "Use AI features?" sheet with the exact Consent 2 text from `legal/in-app-disclosures.md` §6.2. Buttons: "Allow AI features" / "Not now". Allowing stores `consentAIAt = now` and `consentAIVersion = "CHD-v1"`, then continues the analysis. "Not now" opens manual entry, and the photo is never sent.

### 5.2 Analyzing
- Loader with the photo blurred behind, rotating lines every 1.5 s: `Copy` "Spotting the protein…" · "Estimating portions…" · "Adding it up…"
- Timeout 20 s → error state (§5.5).

### 5.3 Results sheet
- Header: total protein large (`{38} g protein`), then fiber and calories small.
- **Plate score** 0–100 with a one-line reason from the model, e.g. "Great protein, add some fiber." Colour bands: 0–39 low, 40–69 fair, 70–100 strong (02 §2).
- Items list: name, portion text, protein g, fiber g, calories. Each row has a portion stepper: ½× · 1× · 1½× · 2× (scales that item's numbers) and swipe to delete. `+ Add item` → manual row (name, protein g).
- Suggestion line (tinted): `{suggestion}` e.g. "Add ~15 g protein: a cup of Greek yogurt."
- Caption: `Copy [plate.estimate_note]` "AI estimates can be off by 20% or more — adjust if needed."
- Buttons: primary **Save to today** · secondary "Discard".
- Save: creates `MealLog(source: photo)` with items and totals, stores a 400 px JPEG thumbnail locally (if Settings → "Keep meal photos" is on, default on), writes protein (and fiber, energy if authorized) to HealthKit, updates the ring with a short fill animation, fires `meal_logged {source: photo, edited: bool}`.

### 5.4 Not food
- If the API returns `is_food: false`: `Copy [plate.not_food]` "We couldn't find food in this photo. Want to try again?" → Retake / Add manually.

### 5.5 Errors
| Case | Copy | Actions |
|---|---|---|
| Offline | `[plate.err.offline]` "You're offline. Connect to analyze, or add protein manually." | Retry · Add manually |
| Daily limit (HTTP 429 `limit`) | `[plate.err.limit]` "You've analyzed {12} meals today — that's the daily limit. It resets at midnight." | Add manually |
| Budget cap (HTTP 503 `busy`) | `[plate.err.busy]` "Photo analysis is taking a short break. Try again in a little while, or add protein manually." | Retry later · Add manually |
| Not subscribed (HTTP 402) | Present paywall | — |
| Other | `[plate.err.generic]` "Something went wrong. Try again?" | Retry |

---

## 6. Log tab

- Top: week calendar strip (swipe for previous weeks); selected day's entries below.
- Segmented filter: All · Meals · Doses · Symptoms · Water · Weight.
- Rows grouped by time, newest first. Icons per type. Swipe left → Delete (confirm). Tap → detail/edit sheet.
- Meal detail: thumbnail (if kept), items with portions (editable as in §5.3), totals, "Delete meal".
- Dose detail: taken time (editable), dose as entered (editable), site for shots, notes.
- Symptom detail: type, severity, note, time.
- Empty day: `Copy [log.empty]` "Nothing logged on {Tue, Oct 20}."
- Toolbar "+" menu: Meal (camera) · Meal (manual) · Dose · Symptom · Water · Weight.

---

## 7. Notifications (all local)

| ID prefix | Trigger | Default | Copy (normal) | Copy (discreet mode) | Action buttons |
|---|---|---|---|---|---|
| `dose.pill` | Daily at `reminderTime` | On if permission | "Time for your pill 💊" / "Empty stomach, up to 4 oz of plain water." | "PillPath reminder" / "Time for your daily check-in." | "I took it" (foreground) |
| `dose.eatnow` | `waitUntil` after a 30-min pill log | On | "You can eat now ✓" / "30 minutes done. Aim for ~{30} g protein at breakfast." | "PillPath" / "Your timer is done." | — |
| `dose.foundayo` | Daily at `reminderTime` | On | "Time for your Foundayo™ pill" / "Same time every day keeps it easy." | "PillPath reminder" / "Time for your daily check-in." | "I took it" (foreground) |
| `dose.shot` | Shot day at `reminderTime` | On | "It's shot day" / "Last site: {left thigh}. Try {right thigh} today." | "PillPath reminder" / "You have a reminder today." | "Log it" (foreground) |
| `protein.nudge` | Daily 15:00 **only if** today's protein < 50% of lower bound at 14:55 (rescheduled on each app open and meal log) | On | "{38} g of protein so far" / "A cup of Greek yogurt adds about 15 g." | "PillPath" / "Quick check-in for today." | — |
| `water.nudge` | 11:00 and 16:00 | Off | "Water check" / "You're at {24} of {64} oz." | same generic | "+8 oz" (background intent) |
| `weighin.weekly` | Weekly, default Monday 07:00 | On | "Weekly weigh-in" / "Same time, same scale, before breakfast." | generic | — |
| `refill` | 3 days before `refillDate`, 09:00 | Off until a date is set | "Refill in 3 days" / "Your refill date is {Friday}." | generic | — |
| `trial.ending` | **48 h before trial end** (day 5 of 7, matching the paywall timeline; from the RevenueCat expiration date while in trial) | On | "Your free week ends on {Wed, Oct 28}" / "You'll be charged {$49.99} for a year unless you cancel in Settings before then." | same | — |
| `paywall.planready` | 24 h after onboarding finished without purchase, once | On | "Your plan is ready" / "Pick up where you left off — week {n} is set up." | generic | — |
| `reengage.3d` | 3 days after last app open (rescheduled on every open) | On | "How's week {n} going?" / "A 20-second check-in keeps your streak alive." | generic | — |

Rules:
- Max 4 PillPath notifications per calendar day; if more would fire, drop in this priority order: water → re-engage → protein nudge.
- Quiet hours 21:30–06:00 except `dose.*` scheduled by the user inside that window.
- Settings → Reminders → **Discreet notifications** (default off) swaps to the discreet copy column so nothing on the Lock Screen mentions medication.
- Every reminder has its own toggle and time in Settings (§10.3).

---

## 8. Coach tab

### 8.1 Layout
- Navigation title "Coach"; trailing buttons: "New chat" (compose icon) and info (i).
- Pinned banner under the title (small, secondary background): `Copy [coach.banner]` "General info, not medical advice. For emergencies call 911."
- Message list; assistant messages render lightweight Markdown (bold, bullets, links). Timestamps on long-press.
- Above the input when the thread is empty or after each assistant reply: horizontal quick-reply chips from `content/coach_quick_replies.json` (show 6: 3 matched to the user's recent side effects/concerns, 3 general).
- Input bar: multiline text field (max 1,000 characters), send button; while streaming the send button becomes Stop.

### 8.2 Info sheet (i)
`Copy [coach.info]`
- **What the coach can help with:** side-effect self-care from medication guides, protein and meal ideas, hydration, routines, using PillPath.
- **What it can't do:** diagnose, change or suggest doses, tell you whether to start or stop a medication, or replace your prescriber or pharmacist.
- **Privacy:** your messages are sent without your name or ID to our AI provider to create a reply, and aren't stored on our servers. Your chat history stays on this iPhone.

### 8.3 Sending
1. On device: run red-flag keyword check (prompts/redflag-rules.md §2). If matched → insert the fixed **Red-flag card** (§9) into the thread immediately, then still send the message with `redflag_client: true`. (The red-flag check and card work even without AI consent.)
   - **AI consent:** if `consentAIAt` is empty, show the same "Use AI features?" sheet as §5.1 before the first send. "Not now" keeps the message unsent in the input field and shows `Copy [coach.ai_off]` "The coach needs AI features. Turn them on in Settings → Privacy & Data → AI features whenever you like."
2. POST to `/v1/coach/message` (03 §10) with the last 12 turns, the user's context object (medication key, week number, route, top 3 recent side effects, concerns, protein range) — no identifiers.
3. Stream tokens into a new assistant bubble. If the server response starts with the red-flag marker, render the fixed card instead of model text for that part.
4. Save both messages to `ChatMessage` locally.

### 8.4 Feedback
- Each assistant message has thumbs up / down (long-press menu).
- Thumbs down → sheet: "What was wrong?" chips (Inaccurate · Unsafe · Not helpful · Other) + optional note + a separate opt-in toggle `Copy [coach.fb.share]` "Also send this conversation to PillPath so we can review it (no name or ID)." Default off. If on → POST `/v1/feedback` with the last 6 turns; stored 90 days (03 §10.5).

### 8.5 Limits and errors
- Daily limit reached: `Copy [coach.err.limit]` "You've reached today's coach limit. It resets at midnight."
- Busy: `Copy [coach.err.busy]` "The coach is taking a short break. Please try again soon."
- Offline: `Copy [coach.err.offline]` "You're offline. The coach needs a connection."

---

## 9. Red-flag card (fixed content, never model-written)

Shown: from side-effect logging (§4.6), from coach (§8.3), and whenever the Worker returns the red-flag marker. The card has five templates — `URGENT` (below), `CRISIS`, `POISON`, `ED`, `REFER` — whose exact text and buttons are in [prompts/redflag-rules.md §3](../prompts/redflag-rules.md). The `URGENT` template is:

- Style: caution background, icon, no dismissal for 2 s, then "I understand" button.
- `Copy [redflag.title]` **This could need medical care**
- `Copy [redflag.body]`
  - "If you have severe stomach pain that won't go away (it may spread to your back), vomiting or diarrhea where you can't keep fluids down, signs of dehydration, a severe allergic reaction, chest pain, or you feel very unwell: **contact your prescriber now or get urgent care.**"
  - "**Emergency?** Call 911."
  - "**Thoughts of harming yourself?** Call or text 988 (Suicide & Crisis Lifeline)."
- Buttons: `Copy` "Call 911" (tel:911) · "Call or text 988" (tel:988) · "I understand"
- Event: `redflag_shown {origin: side_effect|coach_client|coach_server}` (no symptom detail).

---

## 10. Settings tab

### 10.1 Profile
Name (optional, only used on the PDF), units (lb/kg, fl oz/mL), height, sex, age range, goal weight. Editing recalculates the protein range (unless custom).

### 10.2 Medication
- Current medication (change → re-runs the relevant timing step as a sheet; previous medication kept in history).
- Dose (as entered) + "Record a dose change" → date + new dose (free entry). Shows the list of dose changes with dates. Footer: `Copy [set.med.footer]` "PillPath records what your prescriber tells you. It never suggests doses."
- Schedule/time, start date, wait minutes (custom only).
- Refill date (optional) → enables the refill reminder.
- "Medication guide" link for the selected medication (03 §9).

### 10.3 Reminders
Toggles and times for every row in §7, plus **Discreet notifications** and a "Send a test reminder" button.

### 10.4 Targets
- Protein: "Automatic ({95–125} g)" or "Custom" (min/max steppers, 40–250 g, step 5). Caption: `Copy [set.targets.caption]` "Your clinician or dietitian may set a different target. If you have kidney disease, ask before raising protein."
- Fiber (10–60 g, default 25). Water (32–160 oz, default 64).

### 10.5 Apple Health
Status text and a button that opens Settings → Health → Data Access (HealthKit can't be re-prompted in-app after denial). Toggle "Write protein, fiber and water to Health".

### 10.6 Subscription
Status (Active / Trial ends {date} / Expired), plan, renews on {date}, "Manage subscription" (Apple sheet), "Restore purchases", "Have a code?" (with the clinic-code choice when `features.clinic_enabled` is true). For web subscribers: "Manage on the web" (RevenueCat customer portal link). Grace-period banner if relevant.

### 10.7 Privacy & data
- **Health data consent** row (text in `legal/in-app-disclosures.md` §6.3). Turning it off stops saving new health entries and offers "Delete all data…".
- **AI features** toggle (Consent 2). Off → meal analysis and the coach are unavailable, and nothing is sent.
- Toggle **Share usage analytics** (off unless the user chose "Share analytics"; text in `legal/in-app-disclosures.md` §7). Turning it off calls `PostHog.optOut()` and drops queued events at once.
- **Your PillPath ID** (the RevenueCat app user ID, with a copy button) for privacy requests.
- Toggle "Keep meal photos" (default on; off deletes stored thumbnails).
- **Export my data** → creates `PillPath-export-{date}.zip` with `data.json` (all records) and CSVs per type → share sheet. Event `data_exported`.
- **Delete all my data** → two-step confirm (`Copy [set.delete.confirm1]` "Delete everything? This removes all logs, photos and chats from this iPhone and can't be undone." → `[set.delete.confirm2]` "Type DELETE to confirm") → wipes SwiftData store, files, Keychain items, notifications, Live Activities, widget timelines; calls `/v1/privacy/delete` so the Worker asks RevenueCat to delete the customer record; resets RevenueCat (logs out anonymous ID) and PostHog; returns to onboarding. Active App Store subscriptions are **not** cancelled by this — show `Copy` "To stop billing, cancel in Settings → [your name] → Subscriptions." with a button.
- Links: Privacy Policy · Consumer Health Data Policy · Terms of Service.

### 10.8 Help
In-app FAQ (static, 12 Q&As covering: what PillPath does/doesn't do, accuracy of photo estimates, data storage, cancelling, restoring, codes, Apple Health, discreet notifications, contact), "Contact support" (mail composer to support@ prefilled with app version, iOS version, device model — no health data), "Rate PillPath" (App Store review URL), "Follow PillPath" (TikTok/Instagram links from remote config).

### 10.9 Sources & medical review
Static screen listing every source the app's content uses (medication guides, the 2025 joint advisory, general dietary guidance) with links, and — once hired — `Copy` "Content reviewed by {name}, RD." Required by App Store Guideline 1.4.1 spirit (cite methodology/sources).

### 10.10 Debug (DEBUG builds only)
Reset onboarding · Fake entitlement on/off · Force paywall variant A/B · Generate 12 weeks of demo data · Fire every notification now · Show remote config · Crash test.

---

## 11. Progress tab

### 11.1 Weight
- Swift Charts line chart; range segmented 4W · 12W · All; dashed goal line if set; points tappable to show date/value.
- Stats row: `Copy` "{−14.2} lb total" · "{−1.1} lb/week avg" · "Week {n}".
- "Add weight" → sheet (value, date/time). HealthKit weights shown with a small Health icon and merged by day (latest per day).
- Weekly weigh-in reminder status link.

### 11.2 Measurements (optional)
Waist, hips, chest, upper arm, thigh (cm/in). Small multiples chart. "Add measurements" sheet.

### 11.3 Progress photos
- Grid of weekly photos (front/side toggle). "Add photo" opens the camera with a **ghost overlay** (40% opacity) of the previous photo of the same pose to line up.
- Stored in the app container with complete file protection; never uploaded; excluded from the export unless the user ticks "Include photos" in the export sheet.
- Compare view: pick two dates → side-by-side or slider wipe.

### 11.4 Transformation Reel
- `Copy [prog.reel.cta]` **Make my reel**
- Options sheet: date range (default start → today) · "Show weight numbers" toggle (default **off**, privacy) · "Show weeks on medication" (default on) · "Include photos" (default on if ≥ 2 photos, disabled if < 2) · theme (Light / Dark).
- Render (on device, 03 §8.6) with a progress bar (typically 3–8 s) → preview player → buttons: "Save to Photos" · "Share…". Watermark "made with PillPath" bottom-right is always on (small, 60% opacity).
- If < 2 photos and < 2 weigh-ins: explain `Copy [prog.reel.need]` "Add at least 2 photos or 2 weigh-ins to make a reel."
- Events: `reel_created {photos: n_bucket, show_weight: bool}`, `reel_shared`.

### 11.5 Doctor report (PDF)
- `Copy [prog.pdf.cta]` "Create report for my appointment"
- Options: date range (default last 90 days), include sections (weight · doses · side effects · food noise · protein) all on.
- Generates a US Letter PDF (03 §8.7) → Quick Look preview → share sheet. Footer on every page: `Copy` "User-entered data from the PillPath app. Not a medical record."
- Event: `report_created {pages}`.

### 11.6 Trends
Cards: dose adherence (% of scheduled doses logged in the last 30 days), protein days in range (last 30), food-noise 30-day chart, side effects by week (stacked bars, counts only).

---

## 12. Out of scope for v1.0 (roadmap)

| Version / month | Feature |
|---|---|
| v1.1 (M2) | **AlarmKit pill alarm and "You can eat now" alarm on iOS 26+** (17 §3.3); **Simple mode** (larger text, simplified Today, fewer cards; pulled forward from v1.2 for Medicare-age users); history import from CSV; welcome-offer and value-demo experiments (16 §6); the monthly → annual upgrade prompt (16 §4.4); web checkout polish, recipes + "30-day protein reset" program, streak sharing cards, water widget intents, first paywall experiment winners |
| v1.2 (M3) | "Keep it off" maintenance program; caregiver share link |
| v1.3 (M4–M5) | Clinic Edition (clinic code, consent, sync of minimal metrics — see 14-clinic-edition.md). The patient side ships dark behind `features.clinic_enabled` in the holiday build if the clinic gate passes by mid-November (00-decisions §9); UK/CA/AU storefronts |
| v1.4 (M7) | Spanish localization |
| Later | Weekly AI insights, lab-results log, Apple Watch complication, iPad, Android |

---

## 13. Acceptance checklist for v1.0 (product level)

- [ ] A new user can finish onboarding in under 2 minutes with only required fields.
- [ ] No screen anywhere suggests, calculates or converts a dose.
- [ ] Wegovy-pill flow: tap "I took my pill" → Live Activity visible on the Lock Screen within 1 s → "You can eat now" notification at +30:00 ± 5 s.
- [ ] Weekly shot flow logs a site and highlights the next site in rotation.
- [ ] Meal photo → results in ≤ 8 s at p50 on 4G; results editable; saving updates the ring and HealthKit.
- [ ] Red-flag card appears for every rule in prompts/redflag-rules.md, from both side-effect logging and coach.
- [ ] Paywall shows exact price, period, trial terms, auto-renew text, Terms and Privacy links, Restore; web link only on the US storefront.
- [ ] Export produces a zip with JSON + CSVs; Delete wipes everything and returns to onboarding.
- [ ] The consent screen (screen 2) comes before every health question, and no analytics request is made before it's answered.
- [ ] With analytics declined, no request is ever made to PostHog (verify with a proxy).
- [ ] No meal photo or coach message is sent before the user taps "Allow AI features".
- [ ] Discreet mode removes medication words from every notification.
- [ ] All copy is in the String Catalog; the app builds with zero hard-coded user-facing strings.
- [ ] VoiceOver can complete onboarding, log a dose, log a meal manually and read the protein ring value.
