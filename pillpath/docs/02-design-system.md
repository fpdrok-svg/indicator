# 02 — Design system

Calm, warm, clinical-but-friendly. The user is often nauseous, tired or anxious; the app should feel quiet and competent, never loud. Implement everything here as code in `ios/PillPath/Core/DesignSystem/` (colour assets in `Assets.xcassets` with light/dark variants, plus Swift wrappers). The website mirrors the same tokens (03 §11).

---

## 1. Principles

1. **One primary action per card.** Everything else is secondary or a text button.
2. **Numbers are heroes.** Big rounded numerals for protein, countdowns, water, weight.
3. **Plain words.** Sentence case everywhere. No exclamation marks except the streak milestone sheet.
4. **Never alarming unless it matters.** Red is reserved for the red-flag card and destructive actions.
5. **Accessible by default.** Dynamic Type through accessibility sizes, 44 pt touch targets, colour never the only signal.

---

## 2. Colour tokens

All pairs below meet WCAG AA contrast for their intended use (text ≥ 4.5:1, large text/graphics ≥ 3:1). Values: light / dark.

### 2.1 Brand and semantic

| Token | Light | Dark | Use |
|---|---|---|---|
| `brand.primary` | `#1E7F6E` | `#3CC4A8` | Primary buttons, selected states, dose card accents (white text on light value = 4.9:1) |
| `brand.primaryPressed` | `#17685A` | `#34AD94` | Pressed state |
| `brand.primarySoft` | `#E3F2EE` | `#12302A` | Selected chip fill, info cards |
| `brand.accent` | `#FF8A5B` | `#FF9E78` | Streak flame, milestone highlights (graphics only, never text on white) |
| `metric.protein` | `#3A6FF2` | `#6E95FF` | Protein ring (graphic) |
| `metric.proteinText` | `#2F5BD8` | `#8FAEFF` | Protein numbers as text |
| `metric.water` | `#1FA5D6` | `#4CC3EE` | Water glasses |
| `metric.foodNoise` | `#7C4DDB` | `#A78BFA` | Food-noise slider and chart |
| `metric.sideEffect` | `#C77A0A` | `#F2B24D` | Side-effect chips and charts |
| `state.success` | `#12805C` | `#34C38F` | In-range protein ring, done states |
| `state.caution` | `#B54708` | `#F79009` | Late dose state text, warnings |
| `state.danger` | `#D92D20` | `#F97066` | Red-flag card, destructive buttons (white text on light value = 4.8:1) |
| `state.dangerSoft` | `#FEE4E2` | `#3A1512` | Red-flag card background |

### 2.2 Neutrals

| Token | Light | Dark |
|---|---|---|
| `bg.canvas` | `#F6F7F5` | `#0B0F0E` |
| `bg.surface` (cards) | `#FFFFFF` | `#151A19` |
| `bg.surfaceRaised` (sheets) | `#FFFFFF` | `#1C2221` |
| `bg.subtle` (banners, inputs) | `#EEF1EE` | `#222927` |
| `text.primary` | `#101828` | `#F2F4F7` |
| `text.secondary` | `#475467` | `#A6B0BD` |
| `text.tertiary` | `#667085` | `#7D8794` |
| `border.default` | `#E4E7EC` | `#2B3331` |
| `border.strong` | `#D0D5DD` | `#3A4442` |

### 2.3 Plate-score bands
| Score | Token | Label |
|---|---|---|
| 0–39 | `state.caution` | "Low" |
| 40–69 | `metric.sideEffect` | "Fair" |
| 70–100 | `state.success` | "Strong" |

---

## 3. Typography

System font (SF Pro) with Dynamic Type text styles. Metric numerals use SF Pro Rounded (`.fontDesign(.rounded)`) bold.

| Role | Text style | Weight | Notes |
|---|---|---|---|
| Screen title | `.largeTitle` | bold | Today greeting, tab titles |
| Section title | `.title3` | semibold | Card titles |
| Card body | `.body` | regular | |
| Emphasis | `.headline` | semibold | Button labels, key lines |
| Secondary | `.subheadline` | regular | Supporting lines, in `text.secondary` |
| Caption | `.footnote` / `.caption` | regular | Sources, disclaimers |
| Metric XL | `.system(size: 44, weight: .bold, design: .rounded)` scaled with `@ScaledMetric` | bold | Protein total, countdown |
| Metric L | `.system(size: 28, weight: .bold, design: .rounded)` scaled | bold | Water, weight |

Rules: never below `.caption2`; no all-caps; line length ≤ 70 characters on large phones; at accessibility sizes, horizontal stacks (e.g. stats rows) switch to vertical (`ViewThatFits`).

---

## 4. Layout, shape, elevation, motion

| Token | Value |
|---|---|
| Grid | 4 pt |
| Screen side margin | 16 pt |
| Card padding | 16 pt; 20 pt for hero cards (dose, protein) |
| Gap between cards | 12 pt |
| Radius: card | 20 pt (continuous) |
| Radius: button | 16 pt |
| Radius: chip | capsule |
| Radius: input | 12 pt |
| Card shadow (light mode only) | black 6%, y 2, blur 8 |
| Primary button height | 56 pt |
| Minimum touch target | 44 × 44 pt |
| Standard spring | `.spring(response: 0.4, dampingFraction: 0.85)` |
| Ring fill animation | 0.8 s ease-out; disabled when Reduce Motion is on (instant) |
| Sheet detents | `.medium` for quick logs, `.large` for results/editors |

**Haptics:** success notification on dose/meal saved; light impact on chip toggle and water tap; warning notification when the red-flag card appears; none elsewhere.

---

## 5. Components (build these first, with previews)

### 5.1 `ProteinRing`
- Diameter 168 pt (Today), 56 pt (widget small), 28 pt (accessory circular).
- Track: `metric.protein` at 15% opacity, line width 14 pt (Today). Progress stroke: `metric.protein`, round caps.
- Progress = `current / lowerBound`, capped at 1.0. When `current ≥ lowerBound`, stroke colour animates to `state.success` and a small check appears at the top of the ring.
- Centre: Metric XL current grams; below, `/ {lower}–{upper} g` in `.subheadline` `text.secondary`.
- Accessibility: one element, label "Protein", value "{42} grams of a {95} to {125} gram target", trait `.updatesFrequently` off.

### 5.2 `CountdownRing` (dose waiting state)
- 120 pt, `brand.primary` stroke 10 pt, counts down from 30:00 using `Text(timerInterval:countsDown:)` in the centre so it ticks without view updates.
- Below: "Eat & drink at {7:04 AM}".

### 5.3 Buttons
| Component | Spec |
|---|---|
| `PrimaryButton` | Full width, 56 pt, `brand.primary` fill, white `.headline`; pressed `brand.primaryPressed`; disabled 40% opacity; optional leading SF Symbol |
| `SecondaryButton` | Full width, 52 pt, `bg.subtle` fill, `text.primary` label |
| `TextButton` | `brand.primary` `.subheadline` semibold, 44 pt tall hit area |
| `DestructiveButton` | `state.danger` fill, white label |

### 5.4 `Card`
`bg.surface`, radius 20, padding 16, optional title row (`.title3` + optional trailing info button).

### 5.5 `Chip` / `ChipGroup`
36 pt tall capsule, horizontal padding 14 pt, `.subheadline`. Unselected: `bg.subtle` fill, `text.primary`. Selected: `brand.primarySoft` fill, 1.5 pt `brand.primary` border, `brand.primary` text + checkmark SF Symbol. `ChipGroup` wraps with a flow layout (custom `Layout`), supports single/multi select with a max.

### 5.6 `WaterGlasses`
8 SF Symbol `drop.fill` glyphs in a row (or 2 rows at accessibility sizes); filled = `metric.water`, empty = `metric.water` 20%. Trailing "+8 oz" `SecondaryButton` compact.

### 5.7 `FoodNoiseSlider`
Native `Slider` 1…10 step 1, tint `metric.foodNoise`, min/max labels, current value in Metric L above the thumb.

### 5.8 `SeverityPicker`
Segmented control: Mild · Moderate · Severe. "Severe" selected tint is `state.caution` (not danger).

### 5.9 `BodySiteDiagram`
Front-facing neutral silhouette (SVG in the asset catalog, single colour `border.strong`) with 6 tappable ellipses (abdomen L/R, thigh L/R, upper arm L/R). States: default (outline), last used (filled 30% + "Last time" label), suggested (pulsing `brand.primary` outline once), selected (filled `brand.primary`). VoiceOver: each zone is a button "Left thigh, last used" etc.

### 5.10 `Banner`
Info (`bg.subtle`), caution (`state.caution` 12% fill + icon), error. Single line + optional action.

### 5.11 `RedFlagCard`
`state.dangerSoft` background, `exclamationmark.triangle.fill` in `state.danger`, title `.headline`, body `.body`, three stacked buttons (Call 911 = `DestructiveButton`, Call or text 988 = `SecondaryButton`, I understand = `TextButton`, enabled after 2 s).

### 5.12 Paywall parts
- `PlanOptionCard`: 72 pt tall (grows with Dynamic Type), radius 16, 1 pt `border.default`; selected → 2 pt `brand.primary` border + `brand.primarySoft` fill.
  - Left: the plan name, then the **billed price as the largest price text** (`.title3` semibold), then the secondary line in `.footnote` `text.secondary` ("7 days free · just {$4.17}/month").
  - Right: on annual only, a badge in a `brand.primary` capsule: "Best value · Save {68}%" (05 §3).
- `TrialTimeline`: three rows with circular icons connected by a vertical line: "Today — Full access to everything", "Day 5 — We'll remind you that your trial ends in 2 days", "Day 7 — {$49.99}/year starts on {date}. Cancel anytime before then." Icons: `lock.open.fill`, `bell.fill`, `creditcard.fill`. Below it: "Due today: $0.00" in `.headline`.
- `CreatorLine`: a `Card` row with `person.crop.circle.badge.checkmark`, "{Name} sent you: use code {CODE} for 14 days free", and a chevron. Shown only when `attr_creator` is set.
- `BenefitRow`: SF Symbol in a 36 pt `brand.primarySoft` circle + one line.

### 5.13 Charts (Swift Charts)
- Weight: `LineMark` + `PointMark` (6 pt), interpolation `.catmullRom`, `brand.primary`; goal `RuleMark` dashed `text.tertiary`; y-axis auto with 10% padding; x-axis weekly ticks.
- Food noise: `BarMark` per day in `metric.foodNoise`.
- Side effects: stacked `BarMark` per week by type (use `metric.sideEffect` with 5 lightness steps).
- Every chart gets an `accessibilityChartDescriptor` summarising trend and range.

### 5.14 Empty states and toasts
Empty: centred SF Symbol (48 pt, `text.tertiary`), one line, one action. Toast: bottom capsule, `bg.surfaceRaised`, auto-dismiss 2.5 s.

### 5.15 `BuildLine` (onboarding screen 15)
One row per computed item: a label in `.body` ("Setting your protein range…"), then the computed value in `.body` semibold `text.primary` ("95–125 g a day"), then a check that animates in with `state.success` when the value appears. Rows appear about 1 s apart. With Reduce Motion, all rows show at once. VoiceOver reads each finished row once.

### 5.16 `MorningPreview` (onboarding screen 16)
- A rendered mock of the Lock Screen: the time, a `PillTimerLiveActivity` card built from the real view code with sample state, and a notification banner "You can eat now ✓ {7:00 AM}".
- It loops under 4 s: reminder → countdown → done. No sound. The device frame is a simple rounded rectangle in `bg.subtle`, not an Apple device image.
- Caption: "Your mornings with PillPath".
- With Reduce Motion, show the final frame. The accessibility label describes the sequence in one sentence.

### 5.17 `WeekRoadmap` (onboarding screen 16)
Four rows, "Week 1" to "Week 4", each with an SF Symbol (`pills.fill` or `syringe.fill`, `fork.knife`, `waveform.path.ecg`, `film.stack`) and one line. A thin vertical connector links the rows, and the current week is highlighted in `brand.primarySoft`. No numbers about weight.

### 5.18 `ChecklistCard` ("Getting started", Today)
A `Card` with the title "Getting started" and 3 rows, each with a circle that fills with `state.success` when done. Each row is a button that opens its action. A dismiss (×) button is at top right. After the last item completes, the card collapses with a short fade (none with Reduce Motion).

### 5.19 `RecapCard` ("Your first week", Today)
A `Card` with `brand.primarySoft` background and up to 3 stat rows in Metric L (real counts only), then one line of renewal text in `.footnote` `text.secondary` with a "Manage" `TextButton`. It's shown once.

---

## 6. Iconography and illustration

**SF Symbols (use these names):**

| Concept | Symbol |
|---|---|
| Today tab | `sun.max.fill` |
| Log tab | `list.bullet.rectangle.fill` |
| Coach tab | `bubble.left.and.bubble.right.fill` |
| Progress tab | `chart.line.uptrend.xyaxis` |
| Settings tab | `gearshape.fill` |
| Pill | `pills.fill` |
| Shot | `syringe.fill` |
| Vial / compounded | `drop.halffull` |
| Meal / protein | `fork.knife` |
| Camera | `camera.fill` |
| Water | `drop.fill` |
| Food noise | `waveform` |
| Side effects | `heart.text.square.fill` |
| Streak | `flame.fill` |
| Red flag | `exclamationmark.triangle.fill` |
| Source / info | `info.circle` |
| Reel | `film.stack` |
| Report | `doc.text.fill` |

**Illustrations:** flat, two-tone (brand primary + primarySoft), rounded shapes, no people's faces, no bodies at "before/after" sizes (avoid body-shaming imagery). Needed: onboarding hero (pill + ring), plan-building animation (ring + checklist), empty states (3), paywall header (sunrise over a path). Deliver as SVG in the asset catalog (preserve vector data).

---

## 7. App icon

**Concept:** a soft rounded-square with a warm sunrise gradient (`#FFB38A` → `#FF8A5B` at the top fading into `#1E7F6E` at the bottom) and a single white path line that curves upward into a small capsule (pill) shape — "your path". No text, no letters, nothing resembling any drug maker's logo or colours.

- Master: 1024 × 1024 PNG, no transparency, no rounded corners baked in (iOS masks it).
- Provide the light, dark and tinted variants (iOS 18+ icon appearances) from the same layers.
- Test at 29 pt: the path and capsule must still read.

---

## 8. Content style

- Voice: a knowledgeable friend who happens to be a dietitian. Warm, brief, specific.
- Say "your prescriber" (not "your doctor") and "your medication guide".
- Units follow the user's setting; show both only in the PDF.
- Numbers: "95–125 g", "64 oz", "30 minutes" (spell out minutes in sentences, "30:00" in timers).
- Dates: "Tue, Oct 20"; times: "7:04 AM" (locale-formatted).
- Drug names: ® or ™ on first mention per screen; never shortened into slang ("sema", "tirz") in UI copy (fine in user-typed text).

---

## 9. App Store screenshot style

Screenshots (10-app-store-listing.md) use: `bg.canvas` background, headline in SF Pro Display bold 88 pt, subhead 48 pt `text.secondary`, the device frame omitted (full-bleed UI crops with 48 pt corner radius and the card shadow), one highlighted element per shot circled with a 6 pt `brand.accent` stroke. Same palette in dark-mode alternates for custom product pages.
