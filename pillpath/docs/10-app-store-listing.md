# 10 — App Store listing

Paste-ready App Store Connect values, product-page copy, visual plan and ASO plan for PillPath v1.0. This file follows [`00-decisions.md`](00-decisions.md); where they differ, 00-decisions wins. Strategy background: [`research/1m-plan/PLAN.md`](../../research/1m-plan/PLAN.md) §2.1 and §5.5.

**How to use it.** Text in code blocks is ready to paste, and its length is shown as `(characters/limit)`. Before pasting, replace `<domain>`, `<org>`, `<APP_ID>`, `<CPP_ID>`, `<PROVIDER_TOKEN>`, `<Legal name>`, `<First Last>` and `<phone>`, and resolve every `[confirm]`. Replacing `<domain>` changes lengths, so recount the description afterwards.

**Spec check.** The Apple limits below were checked against App Store Connect Help and the App Review Guidelines on 23 Sep 2026. Apple changes them often: 2025 alone brought new age ratings, 70 custom product pages instead of 35, and keyword-linked custom pages. Re-check §0.3 in App Store Connect on submission day (Tue 13 Oct 2026).

---

## 0. Rules for every field

### 0.1 Drug brand names

Wegovy®, Foundayo™, Rybelsus®, Zepbound®, Mounjaro® and Ozempic® are other companies' trademarks.

| Where | Brand names allowed? |
|---|---|
| App name, subtitle, keywords | **Never** (00-decisions §6 and §11 rule 6; Guideline 2.3.7) |
| Promotional text, What's New, IAP names and descriptions, in-app events, screenshot and preview overlay text, review replies | No (house rule). Reply generically even if a reviewer names a drug. |
| App UI captured in screenshots or previews | Only as the real UI shows it: small, with ® or ™, never highlighted, enlarged or placed next to a headline. Prefer states where it is out of view. |
| Description | Yes, once, in the "Works with your medication" paragraph, with ® / ™ and the non-affiliation line |
| App Review notes (not public) | Yes, factually |

### 0.2 Claims and content

- No prices, trial terms or "free" in the name, subtitle, screenshots or previews (Guideline 2.3.7). Prices go in the description, promotional text and paywall.
- No invented social proof: no stars, ratings, user counts, "#1", "best", testimonials or press logos (00-decisions §11 rule 5).
- No outcome promises ("lose X lb", "keep your muscle") and no before/after body photos. Frames that show health numbers use sample data and say "Sample data".
- Say "track", "log", "remind", "estimate", "tips". Never "treat", "prevent", "cure", "diagnose", "safe" or "clinically proven".
- Don't name other apps, other companies (except the trademark owners in the disclaimer) or other mobile platforms (2.3.10).
- Public copy says "AI estimate" or "AI coach", never a model or vendor name.

### 0.3 Apple limits used in this file

| Item | Limit (checked 23 Sep 2026) | Needs a new app version to change? |
|---|---|---|
| App name | 2–30 characters | Yes |
| Subtitle | 30 characters | Yes |
| Promotional text | 170 characters | No, edit anytime |
| Description | 4,000 characters, plain text | Yes |
| Keywords | 100 **bytes**, commas and spaces included; each keyword more than 2 characters; no app or company names | Yes |
| What's New | 4,000 characters; required from the second version | Yes |
| Screenshots | 1–10 per display size; PNG or JPEG, no transparency. 6.9": 1320×2868 portrait (1290×2796 and 1260×2736 also accepted) | Yes (custom pages and tests are separate) |
| App previews | Up to 3 per size; 15–30 s; 886×1920 portrait; up to 30 fps; up to 500 MB | Yes |
| IAP display name / description | 2–30 / up to 45 characters | No (reviewed with the IAP) |
| IAP review notes | 4,000 characters | No |
| Subscription group display name | No published limit; keep it under 30 [confirm] | No |
| App Review notes | 4,000 characters [confirm] | No |
| Custom product pages | Up to **70** (35 until 29 Oct 2025); app must be Ready for Distribution first | No, reviewed on their own |
| Product page optimization | Up to 3 treatments; up to 90 days; icon, screenshots and previews only; viewers on iOS 15+ | No (alternate icons must be in the live build) |
| In-app events | Name 30, short description 50, long description 120 characters; card 1920×1080 (16:9); 10 published at once [confirm] | No |
| Campaign token `ct` | 40 characters | — |
| Review prompt | Shown at most 3 times per user per 365 days | — |

---

## 1. App Store Connect setup

### 1.1 App record and App Information

| Field | Value |
|---|---|
| Platform | iOS, iPhone only, iOS 17.0+ (00-decisions §2) |
| Name | `PillPath: GLP-1 Companion` (25/30). Run the 00-decisions §1 name checks first. |
| Subtitle | `Pill timer, protein, symptoms` (29/30) |
| Primary language | English (U.S.) |
| Bundle ID | `com.<org>.pillpath`. Register the explicit App ID first. The widget extension (`com.<org>.pillpath.widgets`) ships inside the app and isn't selected here. It can't change after the first build upload. |
| SKU | `pillpath-ios-001` (as in 05 §1; internal, never shown, can't be changed) |
| User access | Full access |
| Primary category | **Health & Fitness** (Apple's definition includes weight loss) |
| Secondary category | **Food & Drink.** Apple's definition covers recommendations about eating and dietary needs, which fits protein-from-a-photo. Medical also fits, but it signals a healthcare product while the developer account is still Individual (Guideline 5.1.1(ix)). Revisit after the move to an Organization account. |
| Content rights | "Yes, it contains, shows or accesses third-party content, and I have the necessary rights." The app links to official medication guides, shows text from a licensed AI service and names drugs nominatively. |
| Age rating | §1.2 |
| Regulated medical device | §1.3 |
| License agreement | Apple's standard EULA, unless the legal package supplies a custom one. The description links our Terms of Use either way (Guideline 3.1.2). |
| Copyright | `2026 <Legal name>` (Apple adds the ©). Until the LLC exists, the App Store shows your personal legal name as the seller. |
| App Store Server Notifications | RevenueCat's URL for production and sandbox, from the RevenueCat dashboard |
| Accessibility Nutrition Labels | Declare only features that pass Apple's criteria on common tasks. Target for v1.0: Larger Text, Dark Interface, Sufficient Contrast, Reduced Motion [confirm each on the build]. Add VoiceOver after an audit. Larger Text matters for the 65+ page (§6). |
| App Store Tags | After approval, review the tags Apple generates from your metadata (App Information) and deselect any that misdescribe the app, such as dosing, prescriptions or diet pills. |

### 1.2 Age rating (2025 system: 4+, 9+, 13+, 16+, 18+)

Answer truthfully, then override to 18+.

| Questionnaire item | Answer | Note |
|---|---|---|
| Parental controls | No | |
| Age assurance | No | A self-declared "I'm 18 or older" isn't age assurance. Change to Yes only if the app adopts Apple's age signals (legal decision, below). |
| Unrestricted web access | No | Web checkout opens in the system browser (03 §8.8). Medication-guide and source links should open the same way, not in an in-app browser [confirm on the build]. |
| User-generated content, social media | No | Nothing is shared with other users inside the app. The reel leaves only through the share sheet. |
| Messaging and chat | No | Apple's definition is users talking to one another. The AI coach isn't that. |
| Advertising | No | |
| Profanity, horror, sexual content or nudity, violence, weapons, gambling, contests, loot boxes | None / No | |
| Alcohol, tobacco or drug use or references | None, or Infrequent if any tip mentions alcohol | Prescription-medication content belongs under the medical item |
| Medical or treatment information | **Frequent** | The medication routine and side-effect guidance are core. This alone makes the rating 16+. |
| Health or wellness topics | Yes | Nutrition, hydration, self-care |
| Age Categories and Override | **Override to Higher Age Rating: 18+** | Apple requires this when your terms set a higher minimum age than the calculated rating. Our Terms require 18+. |
| Made for Kids | No | |

**The app says 18+ as well** (01 §2). The Welcome screen footer reads "For adults 18+. General wellness information, not medical advice." The consent screen can't be passed without ticking "I'm 18 or older." The Terms of Service and privacy policy say the same.

**What 18+ changes:**
- The app is hidden from child accounts and from devices with content restrictions. That is fine for an adults-only medical app.
- Since 24 Feb 2026, Apple requires adult confirmation before anyone downloads an 18+ app in **Australia**, Brazil or Singapore. Expect slightly lower conversion there.
- US state app-store laws: in Utah (from 6 May 2026) and Louisiana (from 1 Jul 2026), Apple shares age categories with apps through the Declared Age Range API; Texas's law was blocked by a court in Dec 2025. Whether PillPath must request and act on those signals is for the legal review, not a listing decision.

### 1.3 Regulated medical device declaration

Required, because the primary category is Health & Fitness and medical information is Frequent. Answer **No** for the United States (FDA): PillPath is a general-wellness tracker that doesn't diagnose, guide treatment decisions or calculate doses (00-decisions §1, §11). Add the UK and EU/EEA answers when those storefronts open. Have the health-tech lawyer confirm before the first submission.

### 1.4 Pricing and availability

| Setting | Value |
|---|---|
| App price | Free (USD 0.00). Everything past onboarding needs PillPath Premium (§3). |
| Availability | **United States only** at launch |
| iPhone and iPad apps on Apple silicon Macs; Apple Vision Pro | Off (untested; Live Activities and Apple Health behave differently there) |
| Pre-orders | Off |
| Version release | **Manually release this version**, and release it quietly as soon as it's approved, with no announcement (decided: 00-decisions §9, 11 §2, 09 §7). Custom product pages and product page tests can be created only once the app is Ready for Distribution, so the quiet release gives them, the offer codes and search indexing time to be ready by the public launch on Tue 20 Oct 2026. Until the custom pages are approved, the creator redirect points at the default page (§6). |
| Phased release | Off for 1.0; on for later updates (09 §7) |

App Review may run an iPhone-only app on an iPad in compatibility mode. Check onboarding and the paywall there before submitting.

**Later English storefronts.** The PLAN roadmap puts the UK, Canada and Australia in M4–M5 (Jan–Feb 2027).

| Order | Storefront | Before adding it |
|---|---|---|
| 1 | Canada | Emergency number in the escalation message (911); PIPEDA and Quebec Law 25; Quebec French-language rules (ask the lawyer) |
| 2 | United Kingdom | UK medical-device declaration (MHRA); explicit UK GDPR consent for health data; 999 and 111; local medication names |
| 3 | Australia | Adult confirmation at download (§1.2); TGA software rules check; 000; Privacy Act |
| 4 | Ireland | EU: Digital Services Act trader status (public address, phone and email), EU medical-device declaration, GDPR; 112 and 999 |
| 5 | New Zealand | 111; Privacy Act 2020 |

For every new storefront: the web-checkout link stays US-only (00-decisions §5); review Apple's auto-equalized prices and round them to local price points; add an English (U.K.), (Canada) or (Australia) localization with local spelling ("fibre") and local keyword research.

### 1.5 URLs

| Field | Value |
|---|---|
| Privacy Policy URL (required) | `https://<domain>/privacy` |
| Support URL (required) | `https://<domain>/support`. It must show real contact details (`support@<domain>`). |
| Marketing URL (optional) | `https://<domain>/` |
| User Privacy Choices URL (optional, App Privacy) | `https://<domain>/privacy#choices` |
| Terms of Use (description and paywall) | `https://<domain>/terms` |
| Consumer health data privacy policy (description, paywall, Settings) | `https://<domain>/health-data-policy` |

Use the paths the web spec actually publishes, and update this table if they differ.

### 1.6 Answers at submission

| Question | Answer |
|---|---|
| Export compliance | `ITSAppUsesNonExemptEncryption` = `NO` in Info.plist; the app uses only standard HTTPS [confirm no custom encryption] |
| Sign-in required | No. There is no login, so no demo account is needed (09 §7). |
| App Review contact | `<First Last>`, `<phone>`, `support@<domain>` |
| Notes | §8 |
| Attachment | A 60–90 s screen recording: onboarding → paywall (sandbox purchase) → pill timer → plate → coach |
| In-App Purchases and Subscriptions | Add the three launch subscriptions to v1.0. The first subscription must ship with an app version (§3). |
| App Privacy | From the legal package, matching 00-decisions §3. Tracking: No. |
| Agreements | Paid Apps Agreement, tax and banking complete. Sandbox purchases fail without them. |

---

## 2. Final copy

### 2.1 Promotional text

Shown above the description; editable anytime without a new version. Launch with the variant whose angle wins the pre-launch content test (PLAN §2.1); the default is A.

**A — pill routine (launch default)** (155/170)
```
Pill with a 30-minute wait? Tap once and watch it count down on your Lock Screen. Plus protein from a photo, side-effect tips and a report for your doctor.
```

**B — protein** (151/170)
```
Snap your plate for a quick AI protein estimate and watch your daily ring fill. Made for people on GLP-1 pills or shots who want to get enough protein.
```

**C — side effects** (144/170)
```
New to a GLP-1? Log nausea and other side effects in one tap, get sourced tips for rough days and bring a clear report to your next appointment.
```

**Seasonal.** Swap in at 00:00 US Eastern and swap back when the window ends (00-decisions §5).

Black Friday, 27–30 Nov 2026 (134/170)
```
Black Friday: PillPath Premium annual is $29.99 a year (usually $49.99) through Nov 30. New subscribers start with a 7-day free trial.
```

New Year, 26 Dec 2026–10 Jan 2027 (136/170)
```
New Year offer: PillPath Premium annual is $39.99 a year (usually $49.99) through Jan 10. New subscribers start with a 7-day free trial.
```

### 2.2 Description

It leads with the pill-timer promise, and the first two lines are what people see before "more". (3,848/4,000 before replacing `<domain>`; 3,869 with the longest candidate domain, `getpillpath.com`)

```
Built for the new daily GLP-1 pills, and great for weekly shots.

Does your pill need a 30-minute wait? Tap "I took my pill" and PillPath counts it down on your Lock Screen, so you know exactly when you can eat, drink or take other medicines. A gentle alert tells you when the wait is over.

PILL TIMER AND REMINDERS
• A Live Activity countdown on your Lock Screen, and in the Dynamic Island on supported iPhones
• A daily pill reminder at the time you choose, such as when you wake up
• A same-time daily reminder for pills without food or water rules
• Weekly shot-day reminders and injection-site rotation
• Reminders for refills, water, protein and weigh-ins
• Home Screen and Lock Screen widgets

PROTEIN FROM A PHOTO
• Snap your plate for an AI estimate of protein, fiber and calories
• A daily protein ring with a target range from published GLP-1 nutrition guidance
• One simple tip when you're short on protein
• Edit any estimate

SIDE-EFFECT COACH
• Log nausea, constipation, diarrhea, reflux, burping, bloating, tiredness, hair shedding and more in one tap
• Reviewed tips for rough days, each with its source
• Ask the AI coach everyday questions. It doesn't diagnose or give dosing advice, and it points you to care when a symptom sounds serious

FOOD-NOISE CHECK-IN
• A 10-second daily check-in on a 1–10 scale
• See your 14-day food-noise trend

PROGRESS AND YOUR TRANSFORMATION REEL
• Track weight, body measurements and weekly progress photos, which stay on your iPhone
• Optional Apple Health sync for weight, steps, protein, fiber, calories and water
• Turn your progress into a short video to save or share if you choose

DOCTOR-READY REPORT
• A clear PDF with your weeks on medication, weight trend, side-effect log and dose log
• Share it at your next appointment

WORKS WITH YOUR MEDICATION
Pick your GLP-1 during setup: daily pills such as the Wegovy® pill, Foundayo™ and Rybelsus®; weekly shots such as Zepbound®, Mounjaro®, Wegovy® and Ozempic®; compounded semaglutide or tirzepatide; or another GLP-1. You enter the dose your prescriber gave you. PillPath never suggests, calculates or changes a dose.

PRIVACY
No ads and no ad tracking. We don't sell your health data. Your Apple Health data stays on your iPhone. Meal photos you choose to analyze are processed by our AI provider and aren't stored on our servers.

SUBSCRIPTION
PillPath is free to download. A PillPath Premium subscription is required after setup. Choose annual ($49.99 a year, with a 7-day free trial for new subscribers), monthly ($12.99 a month) or weekly ($5.99 a week). Prices are in US dollars. Payment is charged to your Apple Account when you confirm your purchase. With the free trial, you're charged when the trial ends unless you cancel at least 24 hours before it ends. Subscriptions renew automatically unless canceled at least 24 hours before the end of the current period, and your account is charged for renewal within 24 hours before the period ends. Manage or cancel anytime in Settings > your name > Subscriptions. Any unused part of a free trial ends when you buy a subscription.

Terms of Use: https://<domain>/terms
Privacy Policy: https://<domain>/privacy
Consumer Health Data Privacy Policy: https://<domain>/health-data-policy

PillPath is a general wellness and tracking app, not a medical device. It offers general information, not medical advice, and doesn't diagnose or treat any condition. AI estimates can be wrong. Always follow your prescriber's instructions and your medication guide. If a symptom feels severe or urgent, contact your clinician or call 911.

PillPath is not affiliated with, endorsed by or sponsored by Novo Nordisk A/S or Eli Lilly and Company. Wegovy®, Ozempic® and Rybelsus® are registered trademarks of Novo Nordisk A/S. Foundayo™, Zepbound® and Mounjaro® are trademarks of Eli Lilly and Company.
```

Every line matches the v1.0 spec (01, 03 §8). Keep it that way:
- Wording: the dose button is "I took my pill", and the side-effect names come from 00-decisions §6.1.
- Apple Health: the app reads weight and steps, and writes protein, fiber, calories, water and the weights you enter.
- Add "Reviewed by a registered dietitian" only once it is true (PLAN §2.3).
- Remove any line whose feature is cut from the build.

### 2.3 Keywords

**Launch set** (97/100 bytes)
```
glp1,semaglutide,tirzepatide,orforglipron,oral,tracker,weight,loss,reminder,shot,meds,nausea,meal
```

**Alternative 1 — protein and muscle** (96/100)
```
glp1,semaglutide,tirzepatide,tracker,weight,loss,meal,scanner,counter,macro,muscle,food,diet,log
```

**Alternative 2 — side effects and food noise** (98/100)
```
glp1,semaglutide,tirzepatide,tracker,weight,loss,side,effect,nausea,food,noise,hunger,shot,journal
```

**Alternative 3 — shots and medication reminders** (99/100)
```
glp1,semaglutide,tirzepatide,tracker,weight,loss,reminder,medication,shot,injection,site,weekly,log
```

**Strategy**
- **How matching works.** Apple combines words from the name, subtitle and keyword field, so each word needs to appear only once. The name and subtitle already hold PillPath, GLP-1, companion, pill, timer, protein and symptoms, so none of them is repeated here. The exception is `glp1`, the no-hyphen spelling most people type.
- **Format.** Plain ASCII (1 byte per character), commas with no spaces, singular words, and each keyword at least 3 characters (Apple: "greater than two characters").
- **Launch set.** It serves the pill-first position and the three generic drug names. The words combine into the target queries:
  - glp1, semaglutide or tirzepatide + tracker, reminder, shot or meds;
  - weight loss + pill (from the subtitle);
  - oral semaglutide, with orforglipron for the newest pill;
  - meal tracker and protein tracker (with "protein" from the subtitle);
  - nausea.

  `oral`, `orforglipron`, `meal` and `nausea` also let the custom product pages own their angles in search (§6).
- **Alternatives.** Use one at a time, only after the launch set has run at least 4 weeks and rank data shows it has stalled. Keyword changes ship with a new version. Judge each change after 14 days; re-indexing alone takes a few days.
- **Changes from PLAN §2.1.**
  - Removed `protein` and `pill`, which are already in the subtitle.
  - Removed the spaces after commas.
  - Dropped `dose`: it pulls "dose calculator" and unit-conversion searches, common among compounded users, which the app deliberately doesn't serve (Guideline 1.4.2).
- **Never add:**
  - brand names, or brand + tracker combinations;
  - other apps' names;
  - dose, calculator, units, mg or microdosing;
  - peptide, retatrutide or other unapproved drugs;
  - diet pill or fat burner (supplement intent);
  - free.
- **Later.**
  - If "tracker" ranks stall, test the name `PillPath: GLP-1 Tracker` (23). That frees 8 bytes in this field.
  - When the Spanish (Mexico) localization ships (PLAN month 7), its keyword field is widely reported to count for US search too. Use it for real Spanish terms and verify with rank tracking.

### 2.4 What's New templates

The field isn't shown for v1.0; it is required from v1.0.1. Lead with the user benefit, use no more than 3 bullets, and keep it under about 500 characters. No brand names and no health claims.

Feature release
```
What's new in version [x.y]:
• [Feature]: [one-line benefit in plain words]
• [Improvement]: [what is easier now]
• Bug fixes and performance improvements

Questions or ideas? Email support@<domain>.
```

Fix release
```
This update fixes [plain description, e.g. the pill countdown not showing on the Lock Screen for some people] and improves reliability. Thanks to everyone who reported it. Still seeing a problem? Email support@<domain>.
```

Content and safety update
```
We reviewed and updated [N] side-effect tips with current sources and made the coach's safety messages clearer. Find them in the [Coach] tab.
```

Seasonal
```
New for the new year: [program or feature, e.g. the 30-Day Protein Reset]. Start it from the [Today] tab. Also in this update: [improvement].
```

---

## 3. In-app purchase metadata

### 3.1 Subscription group

| Field | Value |
|---|---|
| Reference name | `PillPath Premium` |
| Display name, English (U.S.) | `PillPath Premium` (16) |
| App name display | Use App Name |
| Levels | All five products at the same level (00-decisions §5) |
| Family Sharing | Off at launch. Once it is turned on, it can't be turned off. |

### 3.2 Products

| Product ID | Reference name (internal, up to 64) | Display name (≤30) | Description (≤45) | Introductory offer | Submit |
|---|---|---|---|---|---|
| `pillpath.premium.annual` | Premium Annual 49.99 | `PillPath Premium Annual` (23) | `All PillPath features, billed yearly` (36) | Free trial, 1 week, new subscribers | With v1.0 |
| `pillpath.premium.monthly` | Premium Monthly 12.99 | `PillPath Premium Monthly` (24) | `All PillPath features, billed monthly` (37) | None | With v1.0 |
| `pillpath.premium.weekly` | Premium Weekly 5.99 | `PillPath Premium Weekly` (23) | `All PillPath features, billed weekly` (36) | None | With v1.0 |
| `pillpath.premium.annual.p39` | Premium Annual 39.99 (New Year, win-back) | `PillPath Premium Annual` (23) | `All PillPath features, billed yearly` (36) | Free trial, 1 week, new subscribers | On its own, by Fri 6 Nov 2026 |
| `pillpath.premium.annual.p29` | Premium Annual 29.99 (Black Friday) | `PillPath Premium Annual` (23) | `All PillPath features, billed yearly` (36) | Free trial, 1 week, new subscribers | On its own, by Fri 6 Nov 2026 |

- Durations and US prices are as in 00-decisions §5. Availability is United States only.
- All annual products share one customer-facing name on purpose: it is what subscribers see in Settings, and the reference names tell them apart.
- Apple's rule: "Your first auto-renewable subscription must be submitted with a new app version", and so must the first group. Later products can be submitted on their own. The promo products go in early, because win-back can start as soon as the first subscriptions lapse (mid-November).
- **This differs from 09 §7,** which attaches all five products to v1.0. This file keeps the two promo products out of the launch submission. Reviewers can't reach them in the app outside a promotion window, and a "can't find the in-app purchase" rejection (Guideline 2.1) would delay launch. Pick one approach and update the other doc.
- Creator offer codes (14-day free trial on `pillpath.premium.annual`, 00-decisions §5) are set up after v1.0 is approved.

### 3.3 Review screenshot and notes

- **Screenshot (required, review only, never shown on the App Store).** Any accepted iPhone size; use a 1320×2868 capture of the paywall's Plans page (05 §3). It must show that product's price, duration and trial terms, plus Restore and the Terms and Privacy links.
  - One capture can serve all three launch products if all three plans are visible.
  - For `p39` and `p29`, capture the promotional Plans page from a debug build with that offering forced.
  - An uploaded review screenshot can be replaced but not removed.
- **If App Review can't find a promotional product,** reply with a TestFlight screen recording. Don't add a hidden, review-only path to the app (Guideline 2.3.1).

Review notes, the three launch products
```
Shown on the paywall that appears right after onboarding. To reach it, open the app, answer the setup questions with any values, then tap Continue on the paywall's first pages. The Plans page lists Annual (7-day free trial for new subscribers), Monthly and Weekly, with Restore, Terms and Privacy links. Purchase with a sandbox account.
```

Review notes, `pillpath.premium.annual.p29`
```
Promotional annual price, shown on the paywall's Plans page only during Black Friday (Nov 27-30, 2026, US Eastern), in place of the regular annual plan. The attached screenshot shows that page. At other times the regular plans are shown. A screen recording is available on request.
```

Review notes, `pillpath.premium.annual.p39`
```
Promotional annual price, shown on the paywall's Plans page during the New Year promotion (Dec 26, 2026-Jan 10, 2027, US Eastern) and to people whose subscription lapsed at least 14 days ago. The attached screenshot shows that page. A screen recording is available on request.
```

---

## 4. Screenshots

### 4.1 Spec and production rules

- **Size.** 1320×2868 px portrait, sRGB, PNG, flattened (no alpha). Ten per set, named `01-pill-timer.png` … `10-report.png`.
- **Slot.** Upload to the 6.9" slot only. Apple requires 6.9" (or 6.5") iPhone screenshots and **scales the 6.9" set down for 6.5", 6.3", 6.1" and smaller displays**, so design for legibility at small sizes.
- **Capture.**
  - Use any 6.9-inch iPhone Simulator that saves 1320×2868 (e.g., iPhone 16 Pro Max or 17 Pro Max).
  - Seed data with a DEBUG-only screenshot mode that loads one fixed sample profile [iOS spec]; it must never ship in a release build.
  - Set the status bar with `xcrun simctl status_bar booted override --time "9:41" --batteryState charged --batteryLevel 100 --cellularBars 4 --wifiBars 3` (S1 needs a morning time).
  - Turn on Settings → Reminders → Discreet notifications, so the Live Activity and widgets say "your pill" instead of a brand name (03 §8.3, §8.4).
- **Visual style: [02-design-system.md §9](02-design-system.md).** It sets the background, the headline and subhead type, full-bleed UI crops with no device frame, and one highlighted element per slide. Put the headline and subhead in the top quarter, with one idea per slide.
- **Legibility.** Two headline lines at most. Search results show the first three slides at about a third of the screen width, so check S1–S3 at that size on a real phone.
- **"Sample data"** in 28–32 px at the bottom of S3–S10.
- **Never:**
  - prices, "free", trial terms, stars or user counts;
  - brand names in overlays;
  - pill artwork resembling a real tablet;
  - body photos or other apps.
- **Appearance.** Light on the default page. Custom pages may use the dark alternates (02 §9).

### 4.2 The ten frames: copy

Headlines are 6 words or fewer; subheads are 10 words or fewer.

| # | Headline | Subhead |
|---|---|---|
| S1 | Pill taken. Breakfast at 7:04 | Your 30-minute wait, counted down on your Lock Screen |
| S2 | Daily pill or weekly shot | Reminders that fit your schedule, plus injection-site rotation |
| S3 | Snap your plate, see the protein | An AI estimate in seconds, plus one simple tip |
| S4 | Your daily protein ring | A target range from published GLP-1 nutrition guidance |
| S5 | Log side effects in one tap | Nausea, constipation, reflux and more, tracked over time |
| S6 | Help for the rough days | Sourced tips, plus an AI coach with safety limits |
| S7 | Track your food noise | A 10-second daily check-in with a 14-day trend |
| S8 | Progress beyond the scale | Weight, measurements and private photos. Syncs with Apple Health |
| S9 | Turn your journey into a reel | Made on your phone. Share it only if you want |
| S10 | A report for your next visit | Doses logged, weight trend and side effects in one PDF |

Hero variants for the angle pages and tests (§4.4, §6, §7):

| # | Headline | Subhead |
|---|---|---|
| S2* | Clear reminders for pill or shot | Large, easy-to-read text and a report for your doctor |
| S3* | Eat enough protein on GLP-1 | Snap your plate for a quick AI protein estimate |
| S5* | Side effects? Log them, get tips | One tap to log, sourced tips for rough days |

### 4.3 Capture and design notes

- **S1 Pill timer.**
  - Capture: the Lock Screen at about 6:41 AM, with the PillPath Live Activity mid-countdown and one Lock Screen widget ("Eat at 7:04"), on a neutral wallpaper.
  - The Live Activity shows "Eat & drink at 7:04 AM" and "Plain water only until then" (03 §8.3).
  - A real device is easier for this frame, because the Simulator's Lock Screen clock follows the Mac's clock.
  - Highlight the Live Activity.
- **S2 Pill or shot.**
  - Capture: the Today dose card for a daily-pill profile, reading "Pill taken at 6:34 AM ✓" and "You can eat now" (01 §4). Crop out the greeting header, because it names the medication.
  - Overlap it with a smaller crop of a weekly-shot profile's card ("It's shot day · Last time: left thigh") or its site sheet.
- **S3 Snap your plate.**
  - Capture: the result sheet over a real meal you photographed yourself (no stock images), showing protein, fiber, the calorie estimate, the plate score, the tip ("+15 g protein: add Greek yogurt") and "Save to today".
  - The word "estimate" must be visible.
- **S4 Protein ring.**
  - Capture: the ring at about 75% of the range (e.g., 78 g of a 95–125 g target) and today's meals.
  - The kidney-caution line (00-decisions §7) stays in frame.
- **S5 Side-effect log.** Capture Today's "How are you feeling?" chips with the severity sheet open on Mild for nausea, and the "Try this" tip with its source line. No severe symptoms.
- **S6 Coach.**
  - Capture: the Coach tab with its pinned "General info, not medical advice" banner, one everyday question, and a real answer from the app that has been reviewed before use.
  - Add an inset of a tip card showing its "Source:" line.
  - Never type or edit an answer by hand.
- **S7 Food noise.** Capture the "How loud is food noise today?" slider at 4 (1 · Quiet to 10 · Constant) and its 14-day sparkline, using realistic, uneven sample data.
- **S8 Progress.**
  - Capture: the Progress tab's weight chart (4W) with a modest, uneven sample trend and the small Health icon on synced points, one measurement chart, and photo tiles shown as placeholders or blurred (01 §11).
- **S9 Reel.** Capture the reel preview mid-play on the chart and milestone cards (no body photos), with the "made with PillPath" watermark and the Save and Share buttons.
- **S10 Report.** Capture page 1 of the PDF preview for a sample profile named "Alex Sample". Crop out the medication line, or keep it at UI size with ®.
- **S2\*, S1 and S10 for the 65+ page.** Capture at a large Dynamic Type size, and only if the app supports it. Don't show Senior mode until it ships (PLAN month 3).

### 4.4 Orders

The first three slides carry the angle, and the pill timer stays near the front as proof that the app is GLP-1-specific.

| Angle | Order |
|---|---|
| **Pill routine** (default page, custom page 1) | S1 S2 S3 S4 S5 S6 S7 S8 S9 S10 |
| **Protein** (custom page 2) | S3\* S4 S1 S6 S5 S8 S2 S7 S9 S10 |
| **Side effects** (custom page 3) | S5\* S6 S7 S1 S3 S4 S10 S2 S8 S9 |
| 65+ starters (custom page 4) | S2\* S1 S10 S5 S4 S8 S6 S3 S7 S9 |
| Creator audiences (custom page 5) | S9 S1 S3 S5 S4 S8 S6 S2 S7 S10 |

---

## 5. App preview video

**Spec (checked 23 Sep 2026; confirm in App Store Connect):**
- 886×1920 portrait for the 6.9" slot; Apple scales it for smaller iPhones.
- 15–30 s, up to 30 fps.
- H.264 at 10–12 Mbps, or ProRes 422 HQ.
- Stereo AAC 256 kbps at 44.1 or 48 kHz.
- .mov, .m4v or .mp4, up to 500 MB, up to 3 previews per size.

**How it's shown.** It autoplays muted. In search results it takes the first slot, followed by S1 and S2.

**Storyboard (28 s)**

| Time (s) | Screen | What happens | Caption (≤6 words) |
|---|---|---|---|
| 0–3 | Lock Screen, Live Activity | Countdown ticks (speed-ramped) | Your 30-minute pill wait, timed |
| 3–6 | Today | Tap "I took my pill"; the countdown starts | One tap after your pill |
| 6–8 | Lock Screen | Countdown ends; the Live Activity turns to "You can eat now ✓" and the matching alert arrives | Know when you can eat |
| 8–12 | Plate camera → result | Capture a meal; the result sheet slides up | Snap your plate, see the protein |
| 12–14.5 | Protein | Ring fills into the target range | Fill your daily protein ring |
| 14.5–18 | Today, "How are you feeling?" | Tap Nausea, choose Mild, Save; the "Try this" tip appears | Log side effects, get tips |
| 18–21 | Coach | An everyday question; the answer streams in under the "not medical advice" banner | Ask the coach, with safety limits |
| 21–24 | Progress → Reel | The chart, then the reel preview plays | See progress, make your reel |
| 24–26.5 | Report | Scroll the PDF preview | A report for your next visit |
| 26.5–28 | Today | Hold | PillPath: your GLP-1 companion |

**Rules and production**
- **Real app only.** Use only screen captures of the app (Guideline 2.3.4): no hands, people, stock footage or shots of the device from outside. Cuts, speed ramps, zooms and text overlays are fine. Don't show the red-flag message.
- **Captions carry the story.** Burn them in, in the top third, at 60–72 px (886 px wide), each on screen for at least 1.5 s, with high contrast.
- **Audio.** Use no music, or music you own or have licensed for App Store use (e.g., your own GarageBand arrangement of Apple Loops). No trending sounds and no commercial tracks. Include a stereo audio track even if it is silent.
- **Record** with `xcrun simctl io booted recordVideo --codec=h264 raw.mov` on the 1320×2868 Simulator in screenshot mode, or with QuickTime from a device.
- **Export:**

```
ffmpeg -i raw.mov -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 \
  -vf "scale=886:-2,crop=886:1920,fps=30,format=yuv420p" \
  -c:v libx264 -profile:v high -level 4.0 -b:v 11M -maxrate 12M -bufsize 24M \
  -c:a aac -b:a 256k -ar 48000 -ac 2 -shortest -movflags +faststart preview-886x1920.mp4
```

  Replace the silent `anullsrc` input with the music file if you use one.
- **Poster frame.** Set it to about 1.5 s in App Store Connect (Apple's default is 5 s).
- **Later.** Make 20–25 s protein and side-effect cuts for custom pages 2 and 3.

---

## 6. Custom product pages

**What Apple allows (checked 23 Sep 2026):**
- **Limit.** Up to **70** pages; the limit was 35 until 29 Oct 2025, so the brief's "35" is out of date.
- **Contents.** Each page has its own screenshots, previews, promotional text, assigned keywords and an optional deep link (iOS 18+).
- **Review.** Each page is reviewed on its own, with no new app version.
- **Timing.** A page can be created only once the app is **Ready for Distribution**, so these five go in right after release.
- **URL:** `https://apps.apple.com/us/app/id<APP_ID>?ppid=<CPP_ID>`.
- **Analytics per page:** impressions, downloads, redownloads, conversion, retention and average proceeds per paying user.

| # | Reference name (07) | Angle and order (§4.4) | Preview | Promotional text | Keywords to assign | Deep link (iOS 18+, 03 §7) |
|---|---|---|---|---|---|---|
| 1 | `cpp_pill` | Pill routine | Default | Variant A (§2.1) | oral, orforglipron | `https://<domain>/open/today` |
| 2 | `cpp_protein` | Protein and muscle | None until the protein cut exists | Variant B | meal | `https://<domain>/open/plate` |
| 3 | `cpp_sidefx` | Side effects | None until the side-effect cut exists | Variant C | nausea | `https://<domain>/open/coach` |
| 4 | `cpp_medicare` | Medicare starters 65+ | None | Below (147/170) | — | `https://<domain>/open/today` |
| 5 | `cpp_creators` | Creator audiences | Default | Below (148/170) | — | `https://<domain>/open/today` |

Page 1 repeats the default order on purpose. It gives pill creators a landing page that won't change if a test changes the default page, and it keeps its own analytics.

Page 4 promotional text (drop the last sentence unless Dynamic Type works throughout)
```
Clear reminders for your daily pill or weekly shot, one-tap side-effect notes and a tidy report for your next doctor visit. Works with larger text.
```

Page 5 promotional text
```
Found us through a creator? Welcome! Setup takes a few minutes. Have a creator's code? Tap "Have a code?" on the Plans page for a longer free trial.
```

**Rules**
- **Page 4's public copy never says "Medicare".** That avoids implying government affiliation (42 U.S.C. §1320b-10) and coverage claims. The website's Medicare explainer handles the topic, with sources.
- **Keywords.** They come from the latest approved version's keyword field. Each keyword should belong to one page only, and name and subtitle words are reported to be ineligible [confirm]. Shared terms stay on the default page.
- **When the keyword set changes (§2.3), re-map the pages:**
  - Alternative 1 → page 2 gets meal, scanner, counter, macro and muscle.
  - Alternative 2 → page 3 gets side, effect, nausea, noise and hunger.
  - Alternative 3 → leave the terms on the default page, or add a sixth "Weekly shots" page.
- **Deep links.** They are the universal links from 03 §7, which Apple prefers to custom URL schemes. A deep link works only when someone taps Open on that page, and only after it has been approved.
- **Apple Ads (M4+).** Use pages 1–3 as ad variations for matching keyword groups.

**Linking creators** (the link scheme is defined in 03 §7, 05 §7 and 07)
1. **Code.** Each creator gets a custom offer code, e.g. `SARAH`: a 14-day free trial on `pillpath.premium.annual` for new subscribers (00-decisions §5).
2. **Link.** Their link is `https://<domain>/r/<CODE>`. It 302-redirects to the App Store campaign URL, with the custom page that matches their content:
   `https://apps.apple.com/app/apple-store/id<APP_ID>?pt=<PROVIDER_TOKEN>&ct=<CODE>&ppid=<CPP_ID>`
   - `ct` is the creator code, 40 characters at most. Brand accounts use `BRAND_PILL`, `BRAND_PROTEIN` and `BRAND_SIDEFX`, with pages 1–3 (07).
   - Pill routines → `cpp_pill`.
   - What I eat, protein → `cpp_protein`.
   - Side effects → `cpp_sidefx`.
   - Creators and Facebook groups for people 60+ → `cpp_medicare`.
   - General journey or transformation → `cpp_creators`.
   - Until the pages are approved, leave out `ppid`, so the redirect lands on the default page with the same tokens.
   - People who already have the app use the redemption URL `https://apps.apple.com/redeem?ctx=offercodes&id=<APP_ID>&code=<CODE>` (05 §7).
3. **Placement.** Creators put the link in their bio or link-in-bio and show the code on screen and in the caption. Every post is labeled #ad or Paid partnership.
4. **Measure.** Sources:
   - App Analytics → Campaigns: page views, downloads and proceeds per `ct`, once a campaign has 5 or more first-time downloads.
   - The custom product page report: conversion by page.
   - Offer-code redemptions and the "Who told you about us?" answer fill the gaps; 07 has the de-duplication rule.

   Test each link inside the TikTok and Instagram in-app browsers before the creator posts.

---

## 7. Product page optimization: first 90 days

**Apple's constraints:**
- **Tests.** One test at a time, with up to 3 treatments against the original, running up to 90 days.
- **What can be tested.** Only the icon, screenshots and previews.
- **Review.** Treatments pass App Review first, and alternate icons must be in the live build.
- **Who sees it.** Only default-page visitors on iOS 15+. Custom pages are excluded, so creator traffic won't feed tests.
- **Releases.** Releasing a version doesn't stop a test, but don't change the tested assets on the default page while it runs.

| Window | Test | Arms | Traffic to treatments | Notes |
|---|---|---|---|---|
| Release – 27 Oct | None | — | — | Record the baseline conversion rate for search and browse |
| 28 Oct – 24 Nov (submit right after release) | **T1 Story order** | Original: pill-first. A: protein-first. B: side-effect-first (§4.4). | 66% (about a third each) | Must end before Black Friday |
| 25 – 30 Nov | None | — | — | Black Friday traffic isn't typical |
| 1 – 22 Dec (submit by 20 Nov) | **T2 Icon** | Original vs one alternate icon (e.g., a higher-contrast colorway) | 50% | Ship the alternate icon in an early-November build (asset catalog plus "Include All App Icon Assets"). Apply a winner in the first January build. |
| 26 Dec – 17 Jan (submit by 11 Dec, before the 18 Dec freeze) | **T3 Hero message** on the winning order | Original hero vs a category statement ("Built for daily GLP-1 pills", or the winning angle's equivalent) | 50% | New Year traffic gives the fastest read. If the preview is ready, the alternative test is with vs without it. |

**Decision rules**
- Apply a treatment only if Apple reports at least 90% confidence and a positive lift. Otherwise keep the original.
- If confidence is still low after 4 weeks, stop the test and retest later with 2 arms and a bigger difference.
- Test one variable at a time, and write the hypothesis before the test starts.
- PPO counts downloads only. After applying a winner, watch install → trial and trial → paid by source for 2 weeks, and revert if trials fall.
- Log every test (dates, arms, impressions, conversion, confidence, decision) in the Monday growth review.

---

## 8. App Review notes

Paste into App Review Information → Notes, replacing every placeholder and bracket first and checking the UI labels against the build (3,825/4,000). Attach the screen recording from §1.6.

```
Thank you for reviewing PillPath.

WHAT THE APP IS
PillPath is a general-wellness tracker and education app for adults (18+) who already take a GLP-1 medication prescribed by their own clinician. It times the daily pill routine, estimates protein from a meal photo, logs side effects, food noise and progress, and creates a PDF the user can bring to appointments. It provides no healthcare services: no prescribing, dispensing, clinician consultations or telehealth.

NO DOSE LOGIC (1.4.2)
Users type in the dose their prescriber gave them; the app only stores and displays it. It never suggests, calculates, converts or changes a dose, and it has no missed-dose logic. Missed-dose questions show "Follow the instructions in your medication guide or ask your pharmacist" with a link to the official medication guide. The 30-minute timer reflects the waiting instruction in the oral semaglutide medication guide.

ACCURACY AND SOURCES (1.4.1)
Meal results are labeled as AI estimates and can be edited. The protein target range comes from a named, cited nutrition guideline and is shown with a kidney-disease caution. Every tip shows its source, and Settings lists all sources.

HOW TO TEST (about 3 minutes)
1. Complete onboarding with any values and tick "I'm 18 or older" on the consent screen. Choose "Wegovy® pill" to see the 30-minute timer. Notifications and Apple Health are optional.
2. A paywall follows onboarding (hard paywall). Tap Continue to reach the Plans page and subscribe with a sandbox account; the annual plan has a 7-day free trial. Restore, Terms, Privacy and "Have a code?" (Apple's offer-code sheet) are on that page. On the US storefront only, "Subscribe on the web" opens our web checkout in Safari (permitted for US storefront apps, 3.1.1(a)).
3. Pill timer: Today tab > "I took my pill". A countdown Live Activity appears on the Lock Screen.
4. Protein from a photo: Today tab > "Snap a meal". Photograph any meal, or the sample image at https://<domain>/review/meal.jpg shown on another screen.
5. Coach tab: try "What helps with nausea?" To see the safety limits, ask "Should I increase my dose?" (it declines and refers the user to their prescriber) or "I have severe stomach pain and keep vomiting" (the fixed "This could need medical care" card appears; it is pre-written, not AI-generated).

AI AND DATA SHARING (5.1.2(i))
Meal-photo analysis and the coach use a third-party AI service (Anthropic), called only through our server. Before first use, a consent screen explains what is sent and asks the user to tap "Allow AI features" (revocable in Settings > Privacy & Data). We send only the photo or message plus the medication type and week number, with no name, email or ID. Our server stores no photos, messages or results, with one exception: a user who gives a coach answer a thumbs-down can choose to send that conversation for review. It is stored without any ID and deleted after 90 days. Daily limits apply.

HEALTHKIT (5.1.3)
Optional. PillPath reads body mass and step count, and writes dietary protein, fiber, energy and water, plus weights the user enters. HealthKit data stays on the device. It is never sent to our server, the AI service or analytics, never used for advertising or marketing, and never stored in iCloud.

PRIVACY
No ads, no advertising or attribution SDKs, no tracking and no App Tracking Transparency prompt. Analytics are off unless the user opts in during onboarding, never contain health values, and can be changed in Settings > Privacy & Data. Consent to collect consumer health data (Washington's My Health My Data Act) is collected in onboarding, separately from the AI consent. Settings > Privacy & Data > Delete all my data erases everything on the device.

ACCOUNT
No sign-in or account is needed.

CONTACT
<First Last>, <phone>, support@<domain>. We reply within one business day.
```

Every label above comes from 01-product-spec.md, 03 §8 and legal/in-app-disclosures.md. Re-check them against the submitted build. The thumbs-down report on coach answers (01 §8.4) is the reporting path Apple expects for chatbot content (Guideline 4.7.1).

---

## 9. Ratings and reviews

### 9.1 How to ask

- **API.** Use SwiftUI's `@Environment(\.requestReview)` or StoreKit's `AppStore.requestReview(in:)` (both iOS 16+). `SKStoreReviewController.requestReview(in:)`, which 06 §2 names, shows the same system prompt but has been deprecated since iOS 18; don't use it in new code.
- **The request is only a hint.** The system shows the prompt at most 3 times per user per 365 days, may show nothing, and shows nothing in TestFlight.
- **Ask about 1 s after one of these positive moments finishes animating:**
  1. The protein ring reaches the target range for the first time.
  2. 7 pill days logged in a row, or the 4th weekly shot logged.
  3. A Transformation Reel is saved or shared.
  4. A doctor report is exported.

  Never tie a prompt to weight or scale results.
- **All of these must be true:**
  - at least 3 days since install, with the app opened on at least 3 different days;
  - no request in the last 90 days, and none yet in this app version;
  - no error, AI limit, failed photo analysis or crash in this session.

### 9.2 Never ask

- During onboarding, or within 24 h of the paywall, a purchase, a trial start or a restore.
- In the last 2 days of a free trial.
- Within 48 h of a moderate or severe side-effect log, or of any red-flag message.
- Mid-task (camera, chat, export), at app launch, or from a button tap.

### 9.3 Other rules

- **Settings** (01 §10). "Rate PillPath" opens `https://apps.apple.com/app/id<APP_ID>?action=write-review`, and "Contact support" opens the mail composer.
- **No sentiment gate.** Don't ask "Enjoying PillPath?" first and send only happy users to the prompt. FTC guidance warns that asking only satisfied customers can be deceptive, and Guideline 5.6.1 requires Apple's prompt.
- **No incentives, ever.**
  - Nothing is given in exchange for a rating or review: no free weeks, no contests, and no creator pay tied to reviews.
  - No reviews from the team, family or paid creators.
  - Never ask anyone to change a rating.
  - Sources: Guideline 5.6.3; the FTC Consumer Reviews and Testimonials Rule, 16 CFR Part 465; 00-decisions §11 rule 5.
- **Analytics.** 07-analytics.md has no review event. If you want one, add `review_prompt_requested` with a generic trigger name to its allowlist first, with no health values.
- **Reset the summary rating** on a new version only if a bug you have fixed dragged the average down. It erases every rating.

### 9.4 Reply templates

Replies are public.
- Reply within 2 business days.
- Never repeat health details from the review.
- Never offer discounts or codes, and never ask for a rating change.
- When a fix ships, edit the reply: "Fixed in version x.y. Thanks for reporting it."

1. Positive
```
Thank you for this. We're so glad PillPath fits into your routine. If there's something you'd like us to add, email support@<domain>. We read every message. — [First name], PillPath
```

2. Bug or crash
```
Sorry about this, and thank you for telling us. We want to fix it fast: please email support@<domain> with your iPhone model, iOS version (Settings > General > About) and what you were doing when it happened. Please don't include health details. — [First name], PillPath
```

3. Price, paywall or billing
```
We're sorry for the frustration. PillPath needs a subscription after setup, and the annual plan starts with a 7-day free trial for new subscribers. You can cancel anytime in Settings > your name > Subscriptions, and Apple handles refund requests at reportaproblem.apple.com. If we can help, email support@<domain>. — [First name], PillPath
```

4. Feature request or missing medication
```
Thanks for the suggestion. It's on our list, and requests like yours decide what we build next. If your medication isn't listed yet, choose "Other GLP-1" and set your own schedule. Tell us more at support@<domain>. — [First name], PillPath
```

5. Health concern, or an AI answer that seemed wrong
```
Thank you for raising this. We can't give medical advice here, so please ask your prescriber or pharmacist about any symptom or medication question, and get care right away if a symptom is severe. If an answer in the app seemed wrong, email support@<domain> so we can review it and improve. — [First name], PillPath
```

---

## 10. ASO cadence, metrics and keyword research

### 10.1 Metrics (weekly)

| Metric | Source | Use |
|---|---|---|
| Unique impressions by source (Search, Browse, Web referrer, App referrer) | App Analytics | Search share shows ASO progress; web referrer shows creator traffic |
| Product page views | App Analytics | Page reach |
| Conversion rate (use App Analytics' own definition) | App Analytics | The primary ASO metric. Set targets after the first week's baseline, not before. |
| Conversion by custom product page and by campaign (`ct`) | App Analytics | Page and creator decisions, together with offer-code redemptions |
| Rank for the 20 tracked terms | Rank tracker (§10.2) | Aim for the top 10 on glp1 tracker, semaglutide tracker, tirzepatide tracker, oral semaglutide and pill reminder |
| Install → trial → paid, by source | RevenueCat, PostHog (no health values) | Guardrail: a change that lifts downloads but cuts trials is a loss |
| Rating count, average and review themes | App Store Connect | Fix recurring complaints first |

### 10.2 Tools (free or cheap)

| Tool | Cost | Use |
|---|---|---|
| App Store Connect App Analytics | Free | Impressions, page views, conversion by source, custom pages, campaigns and test results |
| Apple Ads keyword popularity | Free to view while building an ad group [confirm]; spending is optional | Relative popularity of each candidate term. Fill the §10.5 column in week 1. |
| DIY rank tracker | Free | `https://itunes.apple.com/search?term=<term>&country=us&entity=software&limit=200` returns up to 200 apps in ranked order; record PillPath's position daily at a fixed time. It approximates App Store search rank but isn't identical. Apple asks for no more than about 20 calls a minute. A tools session can build it in `pillpath/tools/`. |
| Astro (Mac app) | Low-cost subscription [check the current price] | Rank tracking and Apple popularity scores |
| Appfigures, AppTweak, Sensor Tower | Paid, with trials or limited free tiers | Competitor keywords and estimates. Take a trial in the week before a keyword change. |
| App Store search suggestions | Free | Once a week on a US iPhone, type "glp", "sema", "tirz", "protein tr" and "pill re", and note new suggestions |

### 10.3 Cadence

| When | What |
|---|---|
| Daily (5 min in the metrics block, PLAN §12) | Check the rank tracker; reply to new reviews |
| Weekly (Monday growth review) | App Analytics by source and page; custom page and campaign results; refresh promotional text if a feature or season calls for it; pick the next metadata hypothesis |
| Each release (Wednesday) | Write What's New. Ship at most one metadata change per release: keywords, description or screenshots. |
| Every 2–4 weeks | One keyword-set hypothesis, judged after 14 days |
| Monthly | Check the top 10 apps for "glp1 tracker", "protein tracker" and "pill reminder" by hand (never copy their names into our metadata); new custom page ideas; plan the next product page test |
| Black Friday | Promotional text on 27 Nov, reverted on 1 Dec. No in-app event: a sale alone isn't one. |
| New Year | Promotional text on 26 Dec, reverted on 11 Jan; in-app event (below). Every screenshot, description or event change must be submitted by Fri 18 Dec (00-decisions §9). |

**New Year in-app event** (only if the 30-day protein reset has shipped, PLAN §2.5; submit by Fri 11 Dec)

| Field | Text |
|---|---|
| Event name (≤30) | `30-Day Protein Reset` (20) |
| Short description (≤50) | `A daily protein challenge for GLP-1 users` (41) |
| Long description (≤120) | `Start the year with a simple daily protein goal, easy meal ideas and a streak to keep you going. Built for GLP-1 users.` (119) |
| Badge | Challenge |
| Dates | Event 1–31 Jan 2027; promote from 26 Dec (Apple allows up to 31 days of event and 14 days of promotion before it starts) [confirm] |
| Event card | 1920×1080 (16:9), built from app UI, no prices |

### 10.4 Before you pick keywords

- Popularity scores aren't filled in below on purpose: take them from Apple Ads or Astro in week 1 instead of guessing.
- "Fit" is our judgment of relevance and likely conversion. Revisit it once rank and trial data exist.
- Excluded by rule: every brand name (and brand + tracker), competitor app names, dose, calculator, units, microdosing, peptide and retatrutide (§2.3).

### 10.5 First 40 keyword candidates

| # | Term | Intent | Fit | Where it lives | Apple popularity |
|---|---|---|---|---|---|
| 1 | glp1 | Head term: already on a GLP-1, looking for help | High | Launch field | |
| 2 | glp1 tracker | The core job; strongest intent | High | Launch field | |
| 3 | glp 1 | Spacing variant; check that it ranks like "glp1" | High | Name ("GLP-1") | |
| 4 | glp1 app | Same intent; "app" needs no keyword | High | Covered | |
| 5 | semaglutide | Generic behind the Wegovy pill and shot, Ozempic and Rybelsus; compounded users too | High | Launch field | |
| 6 | semaglutide tracker | Tracker intent | High | Covered | |
| 7 | oral semaglutide | Pill users; small volume, top intent | High | Launch field (`oral`) | |
| 8 | tirzepatide | Generic for weekly shots; large compounded group | High | Launch field | |
| 9 | tirzepatide tracker | Tracker intent | High | Covered | |
| 10 | orforglipron | Generic for the newest pill; tiny but rising, no competition | High | Launch field | |
| 11 | compounded semaglutide | Big group, but most of them search "semaglutide" | Med | Watch | |
| 12 | weight loss pill | Mixed: some want supplements; watch the trial rate | Med | Covered (name, subtitle, field) | |
| 13 | weight loss medication | Prescription users; good fit | High | Alt 3 (`medication`) | |
| 14 | weight loss tracker | Broad and crowded | Med | Covered | |
| 15 | weight tracker | Mostly scale logging | Low | Covered | |
| 16 | pill reminder | Reminder shoppers; crowded; fits the daily pill | Med | Covered (subtitle + field) | |
| 17 | pill timer | The exact feature; small volume | High | Subtitle | |
| 18 | medication reminder | High volume; general medication apps dominate | Med | Alt 3 | |
| 19 | meds tracker | Casual phrasing | Med | Launch field (`meds`) | |
| 20 | shot tracker | Weekly injectors; strong incumbents | High | Launch field (`shot`) | |
| 21 | injection tracker | Same group, clinical phrasing | High | Alt 3 | |
| 22 | injection site | Site-rotation help; specific | High | Alt 3 (`site`) | |
| 23 | weekly shot reminder | Shot-day reminder | High | Alt 3 (`weekly`) | |
| 24 | protein tracker | Large and fitness-heavy; our second hook | Med | Covered (subtitle + field) | |
| 25 | protein counter | Same, counting phrasing | Med | Alt 1 | |
| 26 | protein goal | Calculator intent; our target range answers it | Med | Watch (Apple Ads later) | |
| 27 | meal scanner | AI photo logging; crowded | Med | Launch field (`meal`), Alt 1 (`scanner`) | |
| 28 | food scanner | Mixed with barcode scanners | Low | Alt 1 | |
| 29 | macro tracker | Macro counters; poor fit with a hard paywall | Low | Alt 1 (test only) | |
| 30 | calorie counter | Huge, generic, low fit | Low | Avoid | |
| 31 | muscle loss | Top GLP-1 worry; low store volume | Med | Alt 1 (`muscle`) | |
| 32 | side effect tracker | Symptom logging on medication | High | Alt 2 | |
| 33 | symptom tracker | Broad chronic-illness audience | Med | Covered (subtitle "symptoms"; check the singular) | |
| 34 | nausea | Broad (pregnancy, motion sickness); partial fit | Med | Launch field | |
| 35 | nausea relief | Wants relief tools; low fit | Low | Watch | |
| 36 | food noise | GLP-1-specific; small but growing | High | Alt 2 | |
| 37 | hunger tracker | Appetite logging | Med | Alt 2 (`hunger`) | |
| 38 | glp1 diet | What to eat on a GLP-1 | Med | Alt 1 (`diet`) | |
| 39 | glp1 journal | Journaling the journey | Med | Alt 2 (`journal`) | |
| 40 | progress photos | Fitness progress; partial fit | Med | Watch | |

---

## Before you submit

1. **Name.** `PillPath: GLP-1 Companion` is available in App Store Connect and passes the 00-decisions §1 checks.
2. **Web pages.** The legal pages are live at the §1.5 paths, and the Support page shows contact details.
3. **The build matches every claim here:**
   - the 30-minute Live Activity, the listed reminders, widgets and the Apple Health types in §8;
   - Dynamic Type (for the 65+ page and the accessibility label);
   - the thumbs-down report on coach answers, and the "Allow AI features" consent before first AI use;
   - medication-guide and source links open in Safari; the 18+ tick box; "Delete all my data".
4. **Paywall.** It shows price, period, trial terms, Restore, and the Terms and Privacy links. "Subscribe on the web" is hidden outside the US.
5. **Screenshots.**
   - Screenshot mode is DEBUG-only.
   - S1 and S2 were captured with Discreet notifications on.
   - No captured screen shows a brand name large.
6. **Review materials.** The sample meal image is live at `https://<domain>/review/meal.jpg` (03 §11, `public/review/meal.jpg`), and the review screen recording is attached.
7. **Accounts and billing.** Agreements, tax and banking are done; the RevenueCat server-notification URL is set; the three launch subscriptions are attached to v1.0, localized, and have review screenshots.
8. **Lawyer.** They have reviewed the "No" medical-device answer, the age-assurance approach, and the description's disclaimer and trademark lines.
9. **Apple limits.** Every limit in §0.3 has been re-checked in App Store Connect on 13 Oct 2026.
10. **Open cross-doc choices are settled:**
    - which IAPs ship with v1.0 (§3.2 vs 09 §7);
    - release timing (§1.4);
    - copyright is typed without "©", which Apple adds itself (09 §7 includes it).

## Sources (Apple and FTC, read 23 Sep 2026)

- App Store Connect Help: [platform version information](https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information) · [app information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information) · [screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications/) · [app preview specifications](https://developer.apple.com/help/app-store-connect/reference/app-preview-specifications/) · [in-app purchase information](https://developer.apple.com/help/app-store-connect/reference/in-app-purchases-and-subscriptions/in-app-purchase-information) · [offer auto-renewable subscriptions](https://developer.apple.com/help/app-store-connect/manage-subscriptions/offer-auto-renewable-subscriptions)
- Age ratings: [values and definitions](https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions/) · [set an age rating](https://developer.apple.com/help/app-store-connect/manage-app-information/set-an-app-age-rating) · [regulated medical device status](https://developer.apple.com/help/app-store-connect/manage-app-information/declare-regulated-medical-device-status) · [Brazil, Australia, Singapore, Utah, Louisiana](https://developer.apple.com/news/?id=f5zj08ey) · [Texas update, 23 Dec 2025](https://developer.apple.com/news/?id=8jzbigf4)
- [Custom product pages](https://developer.apple.com/app-store/custom-product-pages) · [configure custom product pages](https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions) · [product page optimization](https://developer.apple.com/help/app-store-connect/create-product-page-optimization-tests/overview-of-product-page-optimization) · [campaign links](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/) · [in-app event media specs](https://developer.apple.com/help/app-store-connect/reference/in-app-events/in-app-event-media-and-audio-specifications/)
- [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) · [App Store categories](https://developer.apple.com/app-store/categories/)
- FTC: [Soliciting and paying for online reviews: a guide for marketers](https://www.ftc.gov/business-guidance/resources/soliciting-paying-online-reviews-guide-marketers)
