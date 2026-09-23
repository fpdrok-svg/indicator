# 03 — Technical architecture

How to build what [01-product-spec.md](01-product-spec.md) describes. Values (IDs, prices, limits) come from [00-decisions.md](00-decisions.md). Where this document names an Apple, RevenueCat, PostHog, Cloudflare or Anthropic API, **confirm the current signature in that vendor's docs before coding** — SDKs change; the behaviour described here is what matters. For every Claude API call, load the `claude-api` skill in your session and follow it.

---

## 1. System overview

```
┌──────────────────────────── iPhone ─────────────────────────────┐
│ PillPath app (SwiftUI)                                           │
│  • SwiftData store (App Group container)  ◄── Widget extension   │
│  • Local notifications, Live Activity, HealthKit                 │
│  • RevenueCat SDK (purchases)   • PostHog SDK (only if opted in) │
└───────────────┬───────────────────────────────┬──────────────────┘
                │ HTTPS (no health data stored) │ SDK traffic
                ▼                               ▼
┌──────── Cloudflare ────────┐        ┌── RevenueCat ──┐  ┌─ PostHog ─┐
│ Worker "pillpath-api"       │◄──────►│ entitlements   │  │ events,   │
│  /v1/config  /v1/plate      │  REST  │ web billing    │  │ flags     │
│  /v1/coach   /v1/feedback   │        └────────────────┘  └───────────┘
│  /v1/privacy/delete         │
│  /v1/waitlist /v1/creators  │──────► Anthropic Claude API (photo, chat)
│ KV · D1 · Durable Objects   │
└─────────────────────────────┘
┌──────── Cloudflare Pages ───┐
│ "pillpath-web" (Astro)      │  landing, tools, legal, SEO, AASA,
└─────────────────────────────┘  creator redirects
```

**Design stance:** local-first app; stateless server. Everything the user logs lives on the phone. The server only (a) proxies AI calls with entitlement checks, rate limits and a budget cap, (b) serves remote config, (c) stores waitlist/creator/clinic-lead rows and opt-in feedback.

---

## 2. Xcode project

### 2.1 Targets
| Target | Type | Bundle ID | Notes |
|---|---|---|---|
| `PillPath` | iOS App (SwiftUI lifecycle) | `com.<org>.pillpath` | iPhone only, portrait only, iOS 17.0 |
| `PillPathWidgets` | Widget Extension (include Live Activity) | `com.<org>.pillpath.widgets` | iOS 17.0 |
| `PillPathTests` | Unit tests | — | Swift Testing (`import Testing`) + XCTest where needed |
| `PillPathUITests` | UI tests | — | Uses the StoreKit configuration file |

### 2.2 Capabilities / entitlements
- App Groups: `group.com.<org>.pillpath` (both targets).
- HealthKit (app only). Do **not** enable Clinical Health Records.
- Associated Domains: `applinks:<domain>` (app).
- In-App Purchase (app; automatic).
- Keychain Sharing: `$(AppIdentifierPrefix)com.<org>.pillpath` (both, for the shared anonymous install flag).
- Push Notifications: **not needed** (all notifications are local; Live Activity updates are local).

### 2.3 Info.plist keys (app)
| Key | Value |
|---|---|
| `NSCameraUsageDescription` | "PillPath uses the camera to estimate the protein in your meals and to take progress photos. Photos stay on your iPhone." |
| `NSPhotoLibraryAddUsageDescription` | "PillPath saves your progress reel and streak cards to your photo library when you ask it to." |
| `NSHealthShareUsageDescription` | "PillPath reads your weight and steps from Apple Health to show your progress. Health data stays on your iPhone and is never used for advertising." |
| `NSHealthUpdateUsageDescription` | "PillPath can save the protein, fiber, water and weight you log to Apple Health." |
| `NSSupportsLiveActivities` | `YES` |
| `NSSupportsLiveActivitiesFrequentUpdates` | `NO` |
| `ITSAppUsesNonExemptEncryption` | `NO` (HTTPS only) |
| `UIUserInterfaceStyle` | not set (follow system) |
| `API_BASE_URL`, `RC_PUBLIC_KEY`, `POSTHOG_KEY`, `POSTHOG_HOST` | `$(API_BASE_URL)` etc. from xcconfig |
| `CFBundleURLTypes` | scheme `pillpath` |

### 2.4 Build configuration
- `Config/Debug.xcconfig`, `Config/Release.xcconfig` define `API_BASE_URL` (staging vs prod), `RC_PUBLIC_KEY`, `POSTHOG_KEY` (dev vs prod project), `POSTHOG_HOST = https:/$()/us.i.posthog.com`. These are public values; still keep `Config/*.xcconfig` out of git and commit `Config/Example.xcconfig`.
- Swift 6 language mode, strict concurrency **complete**. Treat warnings as errors in Release.
- Dependencies (Swift Package Manager only; pin exact versions in `Package.resolved`):
  - `RevenueCat/purchases-ios` (latest 5.x at build time) — product `RevenueCat`.
  - `PostHog/posthog-ios` (latest 3.x) — product `PostHog`.
  - Nothing else. No UI libraries, no networking libraries, no analytics wrappers.
- `StoreKit/PillPath.storekit`: StoreKit configuration file with all five products from 00 §5 (for simulator and UI tests). Select it in the Run scheme for local testing.

### 2.5 Folder structure
```
ios/
  PillPath.xcodeproj
  Config/                         Debug.xcconfig, Release.xcconfig, Example.xcconfig
  StoreKit/PillPath.storekit
  Shared/                         (member of BOTH targets)
    AppGroup.swift                constants: group ID, store URL
    Models/                       SwiftData @Model types (§4) + enums
    PillTimerAttributes.swift     ActivityKit attributes (§8.3)
    Intents/                      TookPillIntent, AddWaterIntent (§8.4)
    Formatting/                   units, dates, number formatters
  PillPath/
    App/                          PillPathApp.swift, RootView.swift, AppEnvironment.swift, DeepLinkRouter.swift
    Features/
      Onboarding/                 OnboardingFlow, OnboardingDraft, Step views (one file per screen), PlanBuilder
      Paywall/                    PaywallView, PaywallVariantA, PaywallVariantB, PaywallModel
      Today/                      TodayView, DoseCard, ProteinCard, WaterCard, FoodNoiseCard, SideEffectQuickLog, TipCard, StreakChip
      Plate/                      CameraView, PlatePreview, PlateAnalysisModel, PlateResultsView
      Log/                        LogView, entry detail views
      Coach/                      CoachView, CoachModel, MessageBubble, QuickReplies, CoachInfoSheet
      Progress/                   ProgressView, WeightSection, MeasurementsSection, PhotosSection, ReelBuilderView, ReportBuilderView
      Settings/                   SettingsView and sub-screens, FAQ, Sources
      Shared/                     RedFlagCard, Banners, Toasts
    Core/
      DesignSystem/               Colors, Typography, Components (02 §5)
      Domain/                     ProteinTarget, WeekCalculator, StreakCalculator, DoseStateMachine, SiteRotation, RedFlagDetector, TipEngine, NotificationPlanner
      Services/                   AIClient, PurchaseService, AnalyticsService, RemoteConfigService, NotificationService, LiveActivityService, HealthKitService, ImagePipeline, ReelRenderer, ReportRenderer, ExportService, DeletionService, Clock
      Persistence/                ModelContainerFactory, SchemaV1, MigrationPlan, Repositories
      Resources/                  Localizable.xcstrings, tips.json, coach_quick_replies.json, redflag_keywords.json, medication_catalog.json, faq.json, sources.json, Assets.xcassets
  PillPathWidgets/                WidgetBundle, NextDoseWidget, ProteinWidget, PillTimerLiveActivity
  PillPathTests/                  one test file per Domain type + service tests with mocks
  PillPathUITests/                onboarding, paywall purchase, dose logging, meal manual log, delete-all
```

### 2.6 Architecture pattern
- **SwiftUI + Observation.** Feature models are `@Observable @MainActor final class` types owned by their view (`@State private var model = …`).
- **One `AppEnvironment`** (a struct of protocol-typed services) created in `PillPathApp` and injected with `.environment(\.app, env)`. Every service has a protocol, a live implementation and a mock used in previews and tests.
- **Persistence:** views read with `@Query`; writes go through small repository functions in `Persistence/Repositories` so side effects (widget reload, notification reschedule, HealthKit write) happen in one place.
- **Domain logic is pure** (inputs → outputs, no I/O), in `Core/Domain`, 100% unit-tested.
- **Time is injected** through a `Clock` protocol (`now`, `calendar`, `timeZone`) so tests can freeze time.
- **Concurrency:** async/await; services that touch UI are `@MainActor`; network and rendering run in `Task.detached(priority: .userInitiated)` or actors.

---

## 3. App lifecycle and routing

- `PillPathApp.init` configures, in order: `ModelContainerFactory` → `PurchaseService.configure()` (RevenueCat with public key, anonymous ID) → `RemoteConfigService.loadCached()` → `AnalyticsService.configureIfConsented()` → `NotificationService.registerCategories()`.
- `RootView` decides the root from `(onboardingCompleted, entitlementActive)`; see 01 §1.
- On every `scenePhase == .active`: refresh remote config (if older than 1 h), refresh `CustomerInfo`, re-plan notifications (§8.1), end stale Live Activities, reload widgets, update the re-engagement notification.
- `DeepLinkRouter` handles `pillpath://` and `https://<domain>/open/*` (§7).

---

## 4. Data model (SwiftData, `SchemaV1`)

Put every model in `Shared/Models` (both targets). Use a `VersionedSchema` (`SchemaV1`) and a `SchemaMigrationPlan` from day one so later changes are lightweight migrations. Store every enum as its `String` raw value. All `Date`s are absolute; store the IANA time-zone identifier where the local wall-clock matters.

| Model | Fields (type) | Notes |
|---|---|---|
| `UserProfile` (singleton) | `id: UUID`, `createdAt: Date`, `displayName: String?`, `units: UnitsPreference` (`imperial`/`metric`), `heightCm: Double?`, `sex: Sex?` (`female`/`male`/`undisclosed`), `ageRange: AgeRange?`, `goalWeightKg: Double?`, `concerns: [Concern]`, `mealsPerDay: MealsPerDay`, `skipsMeals: Bool`, `proteinFoods: [String]`, `strength: StrengthLevel`, `proteinMode: TargetMode` (`automatic`/`custom`), `proteinMinG: Int`, `proteinMaxG: Int`, `fiberTargetG: Int` (25), `waterTargetOz: Int` (64), `attributionSource: String?`, `attributionCreator: String?`, `onboardingCompletedAt: Date?`, `ageConfirmedAt: Date?`, `consentHealthAt: Date?`, `consentVersion: String?`, `consentAnalytics: Bool` (false unless the user chose "Share analytics"), `consentAIAt: Date?`, `consentAIVersion: String?`, `discreetNotifications: Bool`, `keepMealPhotos: Bool` (true) | Only one row; repository enforces |
| `Medication` | `id: UUID`, `key: MedicationKey`, `isActive: Bool`, `isStartingSoon: Bool`, `startDate: Date`, `schedule: DoseSchedule` (codable struct: `kind` daily/weekly/everyNDays, `weekday: Int?`, `intervalDays: Int?`), `reminderTime: DateComponents` (hour, minute), `timeZoneID: String`, `waitMinutes: Int` (30 / 0 / custom), `refillDate: Date?`, `createdAt: Date` | One active at a time in v1 |
| `DoseChange` | `id`, `medicationID: UUID`, `effectiveDate: Date`, `amount: Double?`, `unit: String` ("mg"), `note: String?` | User-entered dose history; the "current dose" is the latest `DoseChange` |
| `DoseLog` | `id`, `medicationID: UUID`, `takenAt: Date`, `waitUntil: Date?`, `route: Route` (oral/injection), `site: InjectionSite?`, `amount: Double?`, `unit: String?`, `note: String?`, `createdAt: Date` | `amount` copied from the current `DoseChange` at log time |
| `MealLog` | `id`, `loggedAt: Date`, `source: MealSource` (photo/manual), `name: String?`, `items: [MealItem]` (codable: `name`, `portion`, `portionMultiplier: Double`, `proteinG`, `fiberG`, `kcal`, `confidence`), `proteinG: Double`, `fiberG: Double`, `kcal: Double`, `plateScore: Int?`, `scoreReason: String?`, `suggestion: String?`, `thumbnailFile: String?`, `edited: Bool`, `analysisVersion: String?` | Totals are recomputed from items on edit |
| `WaterLog` | `id`, `loggedAt`, `amountMl: Double` | |
| `SideEffectLog` | `id`, `loggedAt`, `type: SideEffectType`, `severity: Severity` (mild/moderate/severe), `note: String?` | |
| `FoodNoiseLog` | `id`, `day: Date` (start of local day), `score: Int` (1–10) | One per day (upsert) |
| `WeightEntry` | `id`, `measuredAt: Date`, `weightKg: Double`, `source: WeightSource` (manual/healthkit), `healthKitUUID: UUID?` | Dedupe HealthKit by UUID |
| `MeasurementEntry` | `id`, `measuredAt`, `waistCm: Double?`, `hipsCm: Double?`, `chestCm: Double?`, `armCm: Double?`, `thighCm: Double?` | |
| `ProgressPhoto` | `id`, `takenAt: Date`, `pose: Pose` (front/side), `fileName: String`, `weightKgAtTime: Double?` | File in `Application Support/Photos`, protection `.complete` |
| `ChatThread` | `id`, `createdAt`, `title: String?` | |
| `ChatMessage` | `id`, `threadID: UUID`, `createdAt`, `role: ChatRole` (user/assistant/notice), `text: String`, `redFlag: Bool`, `feedback: Int?` (−1/1) | |
| `TipHistory` | `tipID: String`, `shownOn: Date`, `feedback: Int?` | For the 14-day no-repeat rule |
| `MilestoneLog` | `kind: String`, `value: Int`, `achievedAt: Date` | Streak milestones shown |

Enum raw values are exactly the keys in 00-decisions.md and 01-product-spec.md (e.g. `MedicationKey.wegovyPill = "wegovy_pill"`, `SideEffectType.nausea = "nausea"`, `InjectionSite.thighLeft = "thigh_left"`).

**Store location:** `ModelConfiguration(schema:, groupContainer: .identifier("group.com.<org>.pillpath"))`. Default file protection (`completeUntilFirstUserAuthentication`) so widgets can read while locked. Photos are separate files with `.complete` protection.

---

## 5. Domain logic (pure, unit-tested)

### 5.1 `WeekCalculator`
`week(startDate, now, calendar) = floor(daysBetween(startOfDay(startDate), startOfDay(now)) / 7) + 1`, minimum 1. If `startDate > now` → "starting soon" with `daysUntil`.

### 5.2 `ProteinTarget`
```
input: currentWeightKg, heightCm?, sex?, mode, customMin?, customMax?
if mode == custom → (customMin, customMax)
if heightCm == nil or sex in [nil, undisclosed] → (80, 120)
inches = heightCm / 2.54
over60 = max(0, inches - 60)
ibw = (sex == male ? 50.0 : 45.5) + 2.3 * over60
abw = ibw + 0.4 * max(0, currentWeightKg - ibw)        // if current < ibw, abw = current
lower = round5(1.2 * abw); upper = round5(1.6 * abw)
clamp both to 60...160; ensure upper >= lower + 10
perMeal = round5(0.35 * abw)   // midpoint of 0.3–0.4 g/kg, clamp 20...45
```
Worked examples (tests):
- Female, 5'5" (165.1 cm), 100 kg → IBW 57.0 kg, ABW 74.2 kg → **90–120 g**, per meal 25 g.
- Male, 6'0" (182.9 cm), 130 kg → IBW 77.6 kg, ABW 98.6 kg → **120–160 g**, per meal 35 g.
- Height missing → **80–120 g**, per meal 30 g.
Recompute whenever weight changes by ≥ 2 kg (automatic mode) and tell the user with a small banner "Your protein range updated to {90–120} g."

### 5.3 `PlanBuilder` (onboarding screen 15)
Outputs: protein range + per-meal hint (5.2), routine summary (from medication catalog §9 + schedule), "this week's focus" (top concern → 3 tips via 5.4), water target (64 oz default), fiber (25 g).

### 5.4 `TipEngine`
Candidates = tips where `medications` contains the active key or "all", `weeks` range contains the current week, and (if any side effects logged in the last 3 days) `symptoms` intersects them — else pillar matches the top concern. Exclude tips shown in the last 14 days and tips with thumbs-down. Rank: symptom match (3) + concern-pillar match (2) + medication-specific (1) + stable daily random tiebreak (hash of tipID + date). Pick the top one per day.

### 5.5 `DoseStateMachine`
Inputs: medication (schedule, reminderTime, waitMinutes, timeZone), today's logs, now. Output: one of `due`, `waiting(until)`, `done(at)`, `late`, `notToday(next)`, `overdue(since)` exactly as 01 §4.2. Pure function; test every boundary (e.g. log at 06:59:59, now 07:29:59 → waiting; 07:30:00 → done).

### 5.6 `StreakCalculator`
Daily: count back from today (today counts only if logged) while each day has ≥ 1 DoseLog. Weekly: for each past scheduled shot day, logged within [shotDay − 1 day, shotDay + 1 day]. Protein: days with protein ≥ lower bound. DST-safe (use calendar days, not 86,400 s).

### 5.7 `SiteRotation`
Fixed cycle `[abdomen_left, abdomen_right, thigh_left, thigh_right, arm_left, arm_right]`; suggestion = next after the last logged site; if none, `abdomen_left`.

### 5.8 `RedFlagDetector`
Loads `redflag_keywords.json` (generated from `prompts/redflag-rules.md`). Case-insensitive, diacritic-insensitive, word-boundary matching on normalised text, with simple negation handling ("no chest pain" does not match). Returns `[RuleID]`. Also exposes `isSevereSideEffect(type, severity)` for 01 §4.6.

### 5.9 `NotificationPlanner`
Pure: from profile + medication + today's logs + settings + now → list of `PlannedNotification(id, fireDate, content, category)` for the next 7 days, applying the daily cap (4), quiet hours and priority drops (01 §7). `NotificationService` diffs this against pending requests and adds/removes (iOS allows 64 pending).

---

## 6. Remote config

`GET /v1/config` (cached 5 min at the edge; app refreshes when older than 1 h; bundled `default_config.json` as fallback). Schema:

```json
{
  "version": 12,
  "min_app_version": "1.0.0",
  "maintenance": null,
  "limits": { "plate_per_day": 12, "coach_per_day": 40 },
  "paywall": {
    "experiment_id": "pw_layout_v1",
    "allocation": { "A": 50, "B": 50 },
    "default_variant": "A",
    "offering_schedule": [
      { "offering": "promo_bf", "start": "2026-11-27T05:00:00Z", "end": "2026-12-01T04:59:59Z" },
      { "offering": "promo_ny", "start": "2026-12-26T05:00:00Z", "end": "2027-01-11T04:59:59Z" }
    ],
    "default_offering": "default",
    "web_purchase_url": "https://pay.rev.cat/<link-id>",
    "show_web_link": true
  },
  "creators": [ { "code": "SARAH", "name": "Sarah M." } ],
  "medication_guides": { "wegovy_pill": "https://…", "foundayo": "https://…" },
  "social": { "tiktok": "https://…", "instagram": "https://…" },
  "features": { "coach_enabled": true, "plate_enabled": true, "reel_enabled": true, "clinic_enabled": false }
}
```
- **Paywall variant assignment** happens on device: `bucket = fnv1a64("\(experiment_id):\(rcAppUserID)") % 100`, mapped through `allocation`. Store the assigned variant; send it as RevenueCat subscriber attribute `pw_variant` and (if opted in) as the PostHog property `paywall_variant`. This keeps experiments measurable even for users who decline analytics (05 §8).
- If `min_app_version` > installed version → blocking "Please update" screen with an App Store button.
- If `maintenance` is set → banner on Today and AI features disabled.
- `features.clinic_enabled` stays false until Clinic Edition pilots start (00-decisions §9, §13). While false, no clinic UI or clinic code path is reachable.

---

## 7. Deep links and URLs

| URL | Opens |
|---|---|
| `pillpath://today` | Today tab |
| `pillpath://plate` | Plate camera (if entitled) |
| `pillpath://coach?prompt=<urlencoded>` | Coach with a prefilled message (not auto-sent) |
| `pillpath://paywall?offering=<id>` | Paywall with that offering (if not entitled) |
| `pillpath://settings/subscription` | Settings → Subscription |
| `https://<domain>/open/<same paths>` | Universal-link equivalents (AASA on the website) |
| `https://<domain>/open/clinic#<code>` | Clinic join flow (14 §1.2), only when `features.clinic_enabled` is true. The code sits after `#`, so it never reaches a server log. |

**Creator links** (website, §11): `https://<domain>/r/<code>` → 302 to the App Store campaign URL `https://apps.apple.com/app/apple-store/id<APP_ID>?pt=<PROVIDER_TOKEN>&ct=<code>` (App Store Connect → App Analytics → Campaigns then reports installs per creator for users who share analytics with developers). If a custom product page exists for that creator's angle, append `&ppid=<page-id>`.

**Offer-code link for creators:** `https://apps.apple.com/redeem?ctx=offercodes&id=<APP_ID>&code=<CODE>`.

---

## 8. Platform integrations

### 8.1 Notifications — `NotificationService`
- Categories: `DOSE_PILL` (action `took` "I took it", `.foreground`), `DOSE_SHOT` (action `logshot` "Log it", `.foreground`), `WATER` (action `water8` "+8 oz", background via `AddWaterIntent`), `GENERIC`.
- Identifiers: `<prefix>.<yyyymmdd>[.<n>]` using the prefixes in 01 §7 so the planner can diff.
- Triggers: `UNCalendarNotificationTrigger` with local `DateComponents` for scheduled reminders (DST-correct); `UNTimeIntervalNotificationTrigger` for `dose.eatnow`.
- Re-plan on: app active, any DoseLog/MealLog/WaterLog change, settings change, medication change, time-zone change (`NSSystemTimeZoneDidChange`).
- Handling "I took it" from a notification: the app opens (foreground), `DeepLinkRouter` logs the dose with `takenAt = notification delivery time` if the user tapped within 10 minutes, else asks "When did you take it?".
- **v1.1, iOS 26+ only: AlarmKit** (17 §3.3).
  - An `AlarmService` schedules the daily pill alarm and the "You can eat now" alarm as true alarms, which sound even in Silent mode or a Focus. It asks for alarm permission the first time the user turns on "Use a real alarm" in Settings → Reminders.
  - AlarmKit's countdown uses a Live Activity with `AlarmAttributes`; reuse the pill-timer design (02 §5).
  - On iOS 17–25, keep the local notifications above. Never schedule both for the same event.

### 8.2 HealthKit — `HealthKitService`
- Read: `bodyMass`, `stepCount`. Write: `dietaryProtein`, `dietaryFiber`, `dietaryWater`, `dietaryEnergyConsumed`, `bodyMass` (only weights the user enters in PillPath).
- Each written sample carries metadata `HKMetadataKeyExternalUUID = <our record UUID>` so edits/deletes can update or delete the same sample.
- Sync: on app active and Progress appear, query `bodyMass` samples since the last anchor (`HKAnchoredObjectQuery`), upsert as `WeightEntry(source: healthkit)`, skipping samples whose source is PillPath.
- HealthKit data is never sent to the server, analytics, or AI (App Store Guideline 5.1.3).

### 8.3 Live Activity — `LiveActivityService` + `PillTimerLiveActivity`
```swift
struct PillTimerAttributes: ActivityAttributes {
  struct ContentState: Codable, Hashable {
    var takenAt: Date
    var endsAt: Date
  }
  var medicationDisplayName: String     // "Wegovy® pill" or "your pill" in discreet mode
}
```
- Start when a 30-minute-wait dose is logged: request with `ActivityContent(state:, staleDate: endsAt)`. One activity at a time; end any existing one first.
- Views: Lock Screen — title "Eat & drink at {endsAt, time}", subtitle "Plain water only until then", a `ProgressView(timerInterval: takenAt...endsAt)` and `Text(timerInterval:countsDown:)`. When `context.isStale` (i.e. after `endsAt`), show "You can eat now ✓" instead.
- Dynamic Island: compact leading pill icon, compact trailing countdown; minimal = pill icon; expanded = title + countdown + "Up to 4 oz water only".
- End: on app active if `now > endsAt + 15 min` (`dismissalPolicy: .immediate`), on Undo, on Delete-all. (If the app isn't opened, iOS removes it after its maximum lifetime — acceptable.)
- `TookPillIntent: LiveActivityIntent` lets the widget button start the timer without opening the app.

### 8.4 Widgets — `PillPathWidgets`
| Widget | Families | Content | Refresh |
|---|---|---|---|
| `NextDoseWidget` | systemSmall, accessoryRectangular, accessoryInline | Due / waiting ("Eat at 7:04") / done / next shot day | Timeline entries at reminder time, at `waitUntil`, midnight |
| `ProteinWidget` | systemSmall, systemMedium, accessoryCircular | Ring + grams; medium adds water and next dose; **interactive** buttons `AddWaterIntent` (+8 oz) and `TookPillIntent` (if due) | Reload on every relevant write via `WidgetCenter.shared.reloadAllTimelines()` |
Widgets read SwiftData through the same `ModelContainerFactory` (App Group). Intents write through the same repositories (in `Shared`), then reload timelines. Discreet mode hides medication names in widgets too.

### 8.5 Camera and image pipeline — `ImagePipeline`
- Capture with a SwiftUI wrapper around `AVCaptureSession` (photo output, back wide camera, flash toggle), or `UIImagePickerController` as a fallback on older devices. Library: `PhotosPicker` (no permission prompt needed).
- Before upload: orient, **redraw into a fresh bitmap** (drops all EXIF/GPS metadata), downscale so the long edge is 1024 px, JPEG quality 0.7, reject if > 900 KB after compression (retry at 0.5).
- Thumbnail: 400 px long edge JPEG 0.6, saved only if "Keep meal photos" is on.

### 8.6 Transformation Reel — `ReelRenderer`
- Output: H.264 MP4, 1080×1920, 30 fps, ~8 Mbps, no audio track, 8–16 s.
- Timeline: intro card 1.5 s ("My GLP-1 journey · {12} weeks") → photo sequence (each photo 1.0 s hold + 0.4 s cross-fade, oldest → newest, date label, optional weight label) → animated weight chart 2.5 s (line draws left→right) → outro 1.5 s ("made with PillPath").
- Implementation: build each frame as a SwiftUI view, render with `ImageRenderer` (scale 1) into `CVPixelBuffer`s from an `AVAssetWriterInputPixelBufferAdaptor` pool; write off the main thread; report progress; cancellable. Memory: never hold more than 2 decoded photos at once.
- Watermark always composited. Weight labels only if the user turned "Show weight numbers" on.
- Save via `PHPhotoLibrary` (add-only permission) or share through `ShareLink` with the file URL.

### 8.7 Doctor report — `ReportRenderer`
- `UIGraphicsPDFRenderer`, US Letter 612×792 pt, 36 pt margins, system fonts.
- Page 1: title, name (if set), date range, medication + dose history table (as entered), adherence %, weight chart (Swift Charts rendered via `ImageRenderer`) + start/current/change.
- Page 2: side effects by week (table of counts by type and max severity), food-noise weekly averages, protein average vs target, notes.
- Footer every page: "User-entered data from the PillPath app. Not a medical record. Generated {date}."

### 8.8 Purchases — `PurchaseService` (RevenueCat)
- Configure at launch with `RC_PUBLIC_KEY`, anonymous app user ID (RevenueCat generates and persists it). Never call `logIn` in v1.0.
- Fetch offerings; choose the offering: active window in `paywall.offering_schedule` → that offering; lapsed ≥ 14 days → `winback`; else `default`.
- Purchase a package; restore; observe customer-info updates (async stream) to flip `entitlementActive`.
- Trial eligibility: check intro-offer eligibility for the annual product before rendering copy (05 §4).
- Subscriber attributes to set (05 §9): `attr_source`, `attr_creator`, `pw_variant`, `onboarding_completed_at`, `app_version`.
- Offer codes: present Apple's redemption sheet; after dismissal refresh customer info.
- Web purchase: build `web_purchase_url` + `?app_user_id=<urlencoded id>` and open with `UIApplication.shared.open` (system browser, not an in-app web view). Show only if `Storefront.current?.countryCode == "USA"` and `show_web_link`. On return (`scenePhase` active), refresh customer info.
- Manage subscription: Apple's manage-subscriptions sheet; for web subscribers, RevenueCat's customer-portal URL from customer info.

### 8.9 Analytics — `AnalyticsService` (PostHog)
- Initialize **only** if `consentAnalytics == true`. Config: US host, `captureApplicationLifecycleEvents = true`, screen-view autocapture **off**, session replay **off**, autocapture **off**, person profiles for identified users only; distinct ID = RevenueCat app user ID.
- API: `track(_ event: AnalyticsEvent)` where `AnalyticsEvent` is an enum whose cases carry only allowlisted, typed properties (07 §3). There is no stringly-typed `capture` call anywhere else in the codebase.
- Turning analytics off: opt out, reset, clear queue.

### 8.10 AI client — `AIClient`
- `analyzePlate(imageJPEG, units) async throws -> PlateAnalysis` and `coachStream(messages, context) -> AsyncThrowingStream<CoachEvent, Error>`.
- Headers on every request: `X-PP-User: <rcAppUserID>`, `X-PP-App: <version>(<build>)`, `X-PP-TZ: <minutes offset>`, `Content-Type: application/json`.
- Timeouts: plate 20 s; coach first byte 15 s, total 60 s.
- Map HTTP errors to 01 §5.5 / §8.5 states: 401/402 → paywall, 413 → image too large (retry smaller), 429 `limit`, 503 `busy`, 5xx → generic.
- `MockAIClient` returns fixtures from `PillPathTests/Fixtures/plate_*.json` and a canned stream, so the whole iOS app can be built before the Worker exists.

### 8.11 Export and deletion
- `ExportService`: JSON (all models, ISO-8601 dates, units in metric with a `units` field) + one CSV per model type, zipped with `Foundation`'s `FileManager`/`NSFileCoordinator` zip trick or a tiny pure-Swift zip writer (no dependency). Photos only if requested.
- `DeletionService.deleteEverything()`: delete the SwiftData store files, photo directory, thumbnails, Keychain items, pending/delivered notifications, all Live Activities, widget timelines reload, `UserDefaults` suite; call `POST /v1/privacy/delete`; RevenueCat reset; PostHog reset; relaunch to onboarding.

---

## 9. Medication catalog (`medication_catalog.json`, overridable by remote config)

```json
[
  {"key":"wegovy_pill","display":"Wegovy® pill","short":"Wegovy pill","route":"oral","default_schedule":"daily","wait_minutes":30,"mark":"®","maker":"Novo Nordisk","guide_url":"<official medication guide URL>"},
  {"key":"rybelsus","display":"Rybelsus®","short":"Rybelsus","route":"oral","default_schedule":"daily","wait_minutes":30,"mark":"®","maker":"Novo Nordisk","guide_url":"<…>"},
  {"key":"foundayo","display":"Foundayo™","short":"Foundayo","route":"oral","default_schedule":"daily","wait_minutes":0,"mark":"™","maker":"Eli Lilly","guide_url":"<…>"},
  {"key":"zepbound","display":"Zepbound®","short":"Zepbound","route":"injection","default_schedule":"weekly","wait_minutes":0,"mark":"®","maker":"Eli Lilly","guide_url":"<…>"},
  {"key":"mounjaro","display":"Mounjaro®","short":"Mounjaro","route":"injection","default_schedule":"weekly","wait_minutes":0,"mark":"®","maker":"Eli Lilly","guide_url":"<…>"},
  {"key":"wegovy_pen","display":"Wegovy® injection","short":"Wegovy","route":"injection","default_schedule":"weekly","wait_minutes":0,"mark":"®","maker":"Novo Nordisk","guide_url":"<…>"},
  {"key":"ozempic","display":"Ozempic®","short":"Ozempic","route":"injection","default_schedule":"weekly","wait_minutes":0,"mark":"®","maker":"Novo Nordisk","guide_url":"<…>"},
  {"key":"compounded_sema","display":"Compounded semaglutide","short":"semaglutide","route":"injection","default_schedule":"custom","wait_minutes":0,"mark":"","maker":"","guide_url":""},
  {"key":"compounded_tirz","display":"Compounded tirzepatide","short":"tirzepatide","route":"injection","default_schedule":"custom","wait_minutes":0,"mark":"","maker":"","guide_url":""},
  {"key":"other_glp1","display":"Other GLP-1","short":"your GLP-1","route":"custom","default_schedule":"custom","wait_minutes":0,"mark":"","maker":"","guide_url":""}
]
```
**Guide URLs:** use the FDA-approved label / Medication Guide for each product, found on DailyMed (`https://dailymed.nlm.nih.gov`, search the brand) or the manufacturer's official "Medication Guide" link on the brand site. Verify each link opens the current document before release; update later through remote config. For compounded/other, the guide button reads "Ask your pharmacy for the instructions that came with your medication."

---

## 10. Backend — Cloudflare Worker `pillpath-api`

### 10.1 Project
```
api/
  wrangler.toml            name, compatibility_date, routes (api.<domain>, api-staging.<domain>), bindings
  src/index.ts             router
  src/routes/{config,plate,coach,feedback,privacy,waitlist,creators}.ts
  src/lib/{entitlement,limits,budget,anthropic,redflag,errors,log}.ts
  src/do/{Limiter,Budget}.ts   Durable Objects (SQLite-backed)
  src/prompts/             copies of pillpath/prompts/* (built in at deploy; see 04)
  migrations/0001_init.sql D1 schema
  test/                    vitest (Workers pool): routes with mocked Anthropic + RevenueCat
```
Bindings: KV `ENTITLEMENTS`, KV `CONFIG`, D1 `DB`, Durable Objects `LIMITER`, `BUDGET`.
Secrets (`wrangler secret put`): `ANTHROPIC_API_KEY`, `REVENUECAT_SECRET_KEY`.
Vars: `PLATE_MODEL`, `COACH_MODEL`, `PLATE_PRICE_IN`, `PLATE_PRICE_OUT`, `COACH_PRICE_IN`, `COACH_PRICE_OUT` (USD per million tokens, from current Anthropic pricing), `DAILY_BUDGET_USD` (25 at launch; reset every Monday to max(25, 3 × the highest daily spend of the last 7 days), 00-decisions §8), `LIMIT_PLATE_PER_DAY` (12), `LIMIT_COACH_PER_DAY` (40), `ENV` (staging/production).

### 10.2 Request pipeline (every `/v1/plate` and `/v1/coach` call)
1. Validate headers (`X-PP-User` present, ≤ 128 chars, `X-PP-App` present). 400 on failure.
2. **Entitlement:** KV `ENTITLEMENTS:<user>` hit → use; miss → `GET https://api.revenuecat.com/v1/subscribers/<user>` with the secret key → active if `entitlements.premium.expires_date` is null or in the future (trials count). Cache positive 10 min, negative 2 min. Not active → **402** `{"error":"not_entitled"}`.
3. **Rate limit:** Durable Object `LIMITER` id `<user>` increments `plate:<localDay>` or `coach:<localDay>` (local day from `X-PP-TZ`). Over limit → **429** `{"error":"limit","limit":12}`.
4. **Budget:** Durable Object `BUDGET` id `global` checks `spent:<utcDay>` < `DAILY_BUDGET_USD`. Over → **503** `{"error":"busy"}`.
5. Call Anthropic (04). After the call add `input_tokens × price_in + output_tokens × price_out` (plus cache read/write tokens at their rates) to the budget.
6. Log one structured line: route, status, latency ms, token counts, model version returned, error code. **Never log bodies, photos, messages or the user ID** (log a salted hash if needed for debugging abuse).

### 10.3 `POST /v1/plate/analyze`
Request:
```json
{ "image_base64": "<jpeg>", "mime": "image/jpeg", "units": "imperial", "locale": "en_US" }
```
Max body 1.5 MB (413 otherwise). Response 200 (schema in `prompts/plate-output.schema.json`):
```json
{
  "is_food": true,
  "items": [
    {"name":"Grilled chicken breast","portion":"about 5 oz (140 g)","protein_g":43,"fiber_g":0,"kcal":230,"confidence":0.8},
    {"name":"Roasted broccoli","portion":"about 1 cup","protein_g":3,"fiber_g":3,"kcal":55,"confidence":0.7}
  ],
  "totals": {"protein_g":46,"fiber_g":3,"kcal":285},
  "plate_score": 78,
  "score_reason": "Strong protein; add a little fiber.",
  "suggestion": "Add ½ cup of beans for about 4 g more fiber.",
  "analysis_version": "plate-v1"
}
```
The Worker recomputes `totals` from `items` (never trusts the model's arithmetic) and clamps each number to sane ranges (protein 0–150 g per item, kcal 0–2,500).

### 10.4 `POST /v1/coach/message` (Server-Sent Events)
Request:
```json
{
  "messages": [ {"role":"user","text":"I feel sick after my pill, what can I eat?"} ],
  "context": { "medication": "wegovy_pill", "route": "oral", "week": 3,
               "recent_side_effects": ["nausea"], "concerns": ["side_effects","keep_muscle"],
               "protein_range_g": [90,120], "units": "imperial" },
  "redflag_client": false
}
```
- At most 12 messages, each ≤ 1,000 chars (truncate oldest first).
- Server red-flag check (same rules) on the latest user message. If matched, the stream **starts** with `event: redflag` `data: {"rules":["R1"]}` — the app renders the fixed card (01 §9) — and the model is told (system addendum) that the escalation has already been shown.
- Stream events: `event: delta` `data: {"text":"…"}` repeated; `event: done` `data: {"analysis_version":"coach-v1"}`; `event: error` `data: {"error":"busy"}`.
- Use the Anthropic SDK's streaming helper (see `claude-api` skill) and forward text deltas.

### 10.5 Other routes
| Route | Body | Behaviour |
|---|---|---|
| `GET /v1/config` | — | Returns KV `CONFIG:current` merged over code defaults; `Cache-Control: public, max-age=300` |
| `POST /v1/feedback` | `{kind:"coach", reason, note, transcript:[{role,text}]}` (≤ 6 turns) | Only sent after the user's explicit opt-in (01 §8.4). Stored in D1 `feedback` with `created_at`; **no user ID**; deleted after 90 days by a daily cron trigger |
| `POST /v1/privacy/delete` | — (uses `X-PP-User`) | Calls RevenueCat's delete-customer endpoint for that app user ID; deletes KV cache and limiter rows; 204 |
| `POST /v1/waitlist` | `{email, source, angle}` | Web only (CORS: `https://<domain>`); validates email; stores in D1 `waitlist`; Turnstile token required |
| `POST /v1/creators/apply` | `{handle, platform, followers, email, medication_user: bool, note}` | Web only; Turnstile; D1 `creator_applications` |
| `POST /v1/clinics/lead` | `{clinic, name, email, phone?, patients_estimate}` | Web only (live at launch, 14 §10.2); Turnstile; D1 `clinic_leads`. Pilot requests only; no patient data. |

### 10.6 D1 schema (`migrations/0001_init.sql`)
```sql
CREATE TABLE waitlist (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, source TEXT, angle TEXT, created_at TEXT NOT NULL);
CREATE TABLE creator_applications (id INTEGER PRIMARY KEY, handle TEXT NOT NULL, platform TEXT NOT NULL, followers INTEGER, email TEXT NOT NULL, medication_user INTEGER NOT NULL, note TEXT, created_at TEXT NOT NULL);
CREATE TABLE clinic_leads (id INTEGER PRIMARY KEY, clinic TEXT NOT NULL, name TEXT, email TEXT NOT NULL, phone TEXT, patients_estimate INTEGER, created_at TEXT NOT NULL);
CREATE TABLE feedback (id INTEGER PRIMARY KEY, kind TEXT NOT NULL, reason TEXT, note TEXT, transcript TEXT NOT NULL, created_at TEXT NOT NULL);
CREATE INDEX feedback_created ON feedback(created_at);
```

### 10.7 Environments and deploy
- `wrangler deploy --env staging` / `--env production`. Custom domains `api-staging.<domain>`, `api.<domain>`.
- The app's Debug config points at staging; Release at production.
- Cron trigger daily 03:00 UTC: purge `feedback` older than 90 days; purge limiter rows older than 3 days.

### 10.8 Abuse hardening (v1.1)
Add **App Attest** (DeviceCheck) — the app attests a key once and signs each AI request; the Worker verifies. Until then, RevenueCat entitlement + per-user limits + the global budget cap bound the risk.

---

## 11. Website — Astro on Cloudflare Pages (`pillpath-web`)

```
web/
  src/pages/index.astro                  landing: promise, 4 features, screenshots, waitlist form (pre-launch) → App Store button (post-launch)
  src/pages/tools/protein-calculator.astro   same formula as 5.2 (share a TS port + unit tests against the same examples)
  src/pages/tools/wegovy-pill-timer.astro    web version of the 30-minute timer (Notification API optional)
  src/pages/tools/side-effect-timeline.astro medication × week table from label data (content from content/)
  src/pages/tools/pill-vs-shot.astro
  src/pages/medicare-glp1-bridge.astro       plain-English explainer (eligibility thresholds, $50 copay, dates)
  src/pages/learn/[slug].astro               SEO pages from src/content/learn/*.md (RD-reviewed only)
  src/pages/creators.astro                   program summary + application form
  src/pages/clinics.astro                    Clinic Edition + pilot form (live at launch; no PHI)
  src/pages/privacy.astro, health-data-policy.astro, terms.astro, support.astro   (from legal/, after lawyer review)
  src/pages/r/[code].ts                      creator redirect (§7)
  src/pages/open/[...path].astro             universal-link fallback → App Store
  src/pages/open/clinic.astro                clinic-link fallback: shows the code from the URL fragment and loads no analytics (14 §1.2)
  public/review/meal.jpg                     sample meal photo App Review can use to test meal analysis (10 §8)
  public/.well-known/apple-app-site-association   JSON, served as application/json, paths ["/open/*"]
```
- Consumer Health Data Policy link in the site footer **and** on the homepage (Washington MHMDA requirement).
- Analytics: Cloudflare Web Analytics (cookieless) only. No Google Analytics, no pixels.
- Forms use Cloudflare Turnstile.
- Same colour tokens and type scale as the app (02).

---

## 12. Security and privacy engineering checklist

- [ ] No secrets in the app; Anthropic key only in Worker secrets.
- [ ] ATS on; HTTPS only; no arbitrary loads.
- [ ] Photos: EXIF stripped before upload; progress photos `.complete` file protection; never uploaded.
- [ ] Worker logs contain no bodies or user IDs; Cloudflare Logpush off.
- [ ] Analytics events typed and allowlisted (07); PostHog off without consent; no ad SDKs; no ATT prompt.
- [ ] HealthKit data never leaves the device.
- [ ] Export and delete work offline (delete queues the server call and retries).
- [ ] Dependency list = RevenueCat + PostHog only (checked in CI by listing `Package.resolved`).

---

## 13. Performance budgets

| Metric | Budget |
|---|---|
| Cold launch to first frame (iPhone 12) | < 1.2 s |
| Today tab render with 90 days of data | < 150 ms |
| Plate analysis round trip p50 / p95 (4G) | < 6 s / < 12 s |
| Coach first token p50 | < 2.5 s |
| Reel render (12 photos) iPhone 12 | < 10 s |
| App size (download) | < 25 MB |
| Memory during reel render | < 250 MB |
