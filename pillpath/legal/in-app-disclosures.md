DRAFT — not legal advice. Have a qualified lawyer review before publishing.

# PillPath — In-App Disclosure Strings

Exact text for use inside the PillPath iPhone app. Copy strings as written. If you change what a string promises, update the [Privacy Policy](privacy-policy.md), the [Consumer Health Data Privacy Policy](consumer-health-data-policy.md) and the [Terms of Service](terms-of-service.md) at the same time.

> **Drafting note (delete before shipping).**
> - **Character limits** count every character, including spaces and punctuation (Swift `String.count`). Counts were checked for the English strings below.
> - **`{braces}`** are values the app fills in at runtime. Prices must come from StoreKit (`product.displayPrice`) so they are localized and always match what Apple charges. The US prices in examples come from `pillpath/docs/00-decisions.md` §5.
> - **`[brackets]`** are placeholders to fill in before release: [Company Name], [domain].
> - **`[confirm: …]`** marks text that depends on how a feature is built. Check it against the real app before release.
> - **Settings paths.** Strings assume this layout inside PillPath (rename both the screens and the strings together if the app differs):
>   - **Settings > Privacy & Data:** Health data consent · AI features · Share usage analytics · Your PillPath ID · Export my data · Delete all my data · Privacy Policy · Consumer Health Data Privacy Policy · Terms of Service
>   - **Settings > Subscription:** Manage subscription · Restore purchases · Have a code?
> - Rules from `00-decisions.md` §11 apply to every string. The app never suggests, calculates or converts a dose (rule 1), and no health value goes into analytics (rule 3).

---

## 1. Onboarding medical disclaimer (≤200 characters)

**Where:** on the Welcome screen, directly above the "Continue" button, before any health question.

> PillPath is a tracking and education tool, not medical advice. It never tells you what dose to take. Follow your prescriber and your medication guide. In an emergency, call 911.

*177 characters.*

**Below the Continue button** (not length-limited; "Terms of Service" and "Privacy Policy" are links):

> By continuing, you confirm you're 18 or older and agree to the Terms of Service. Our Privacy Policy explains how PillPath handles your data.

---

## 2. AI coach disclaimer banner (≤120 characters)

**Where:** pinned at the top of the coach chat, always visible. Also show it as the first bubble in a new conversation.

> AI coach, not a clinician. Answers can be wrong and aren't medical advice. Urgent? Call your prescriber or 911.

*111 characters.*

---

## 3. Meal-analysis estimate note (≤90 characters)

**Where:** directly under every meal-photo result card, above the "Edit" control.

> AI estimate from your photo. Protein and calories can be off, so check and edit.

*80 characters.*

---

## 4. Red-flag escalation screen

**When:** shown instead of any AI reply when the on-device or server red-flag rules match, whether in coach chat or side-effect logging.

**Fixed text.** The model never writes or rewords this screen (`00-decisions.md` §11 rule 8). `00-decisions.md` names `04-ai-spec.md` §4 as the home of the fixed escalation message. Keep the two word-for-word identical; if they differ, fix both.

> **Drafting note.** The symptom examples paraphrase the "serious side effects" sections of the FDA-approved Medication Guides for the semaglutide and tirzepatide products the app supports. Examples include pancreatitis (stomach pain that won't go away and may spread to the back), gallbladder problems (yellow skin or eyes), dehydration and kidney problems, and serious allergic reactions. The medication guides also tell users to call Poison Help if they take too much. Rule 9 requires a qualified reviewer (clinician or registered dietitian) to confirm this wording before it ships.

**Title**
> Please get help now

**Intro**
> What you described could be serious. PillPath can't check symptoms. Please contact a person who can.

**Block 1**
> **Emergency: call 911**
> Call 911 or go to the nearest emergency room for trouble breathing, chest pain, fainting, swelling of your face, lips, tongue or throat, or severe pain.

Button: `Call 911` (tel:911)

**Block 2**
> **Mental-health crisis: call or text 988**
> If you're thinking about suicide or hurting yourself, or you feel unsafe, call or text 988 to reach the 988 Suicide & Crisis Lifeline, any time, day or night. You can also chat at 988lifeline.org.

Buttons: `Call 988` (tel:988) · `Text 988` (sms:988)

**Block 3**
> **Severe or persistent symptoms: contact your prescriber today**
> For example: stomach pain that won't go away (it may spread to your back), vomiting or diarrhea that keeps you from holding down fluids, signs of dehydration such as dizziness or passing very little urine, or yellowing of your skin or eyes. If you can't reach your prescriber, go to urgent care or an emergency room.

Button: `Contact my prescriber` [confirm: show only if the user saved a prescriber phone number; otherwise hide the button, not the text]

**Block 4**
> **Took more than your prescribed dose?**
> Call Poison Help at 1-800-222-1222. It's free and open 24/7.

Button: `Call Poison Help` (tel:18002221222)

**Footer**
> The coach can't advise on this. You can keep using PillPath for everyday tracking.

Button: `Back`

**Implementer notes**
- Don't send an analytics event when this screen appears. Even an event name like "red_flag_shown" reveals health information (rule 3).
- The screen must work offline: on-device rules show it without contacting the server.

---

## 5. Paywall subscription disclosures

### 5.1 Layout rules (App Store Guideline 3.1.2, ROSCA and state automatic-renewal laws)

1. **The billed amount is the most prominent price.** "$49.99/year" is the largest price text. The per-period equivalent ("$4.17/month" by default, or "$0.96/week" in the experiment, 16 §6), savings badges and "7-day free trial" must be smaller and placed below it. Apple rejects paywalls where the trial or a per-period price stands out more than the amount billed. Never use a free-trial toggle (rejected under 3.1.2 since January 2026).
2. **Show trial wording only to eligible users.** Check introductory-offer eligibility (StoreKit or RevenueCat) before showing any trial text, and use the no-trial variant otherwise.
3. **Put the disclosure directly under the purchase button.** Use readable size and contrast, visible without scrolling or tapping. No light-grey fine print.
4. **Always show** Restore Purchases, Terms of Use, Privacy Policy and "Have a code?". PillPath uses a hard paywall with no close button (decided: 01 §1), which App Review permits when the terms and restore are visible. [confirm: counsel is comfortable with the hard paywall under state automatic-renewal laws]
5. **Match the button to the selected plan.** Pre-selecting annual is fine.

### 5.2 Plan tiles (US examples)

| Plan | Main price (largest) | Secondary line (smaller) |
|---|---|---|
| Annual, trial-eligible | $49.99/year | 7-day free trial · $4.17/month (experiment: $0.96/week) |
| Annual, not trial-eligible | $49.99/year | $4.17/month (experiment: $0.96/week) |
| Monthly | $12.99/month | — |
| Weekly | $5.99/week | — |
| Promotional annual (e.g. Black Friday) | $29.99/year | 7-day free trial · renews at $29.99/year (price lock, decided in 00-decisions §5) |

> **Decided.** The promotional products `pillpath.premium.annual.p29` and `.p39` are separate annual products that renew at $29.99 and $39.99. That price lock is intentional (00-decisions §5; 05 §3), and the tile and disclosure state the renewal price.

### 5.3 Purchase button

- Annual, trial-eligible: `Start 7-day free trial`
- Every other case: `Subscribe for {price}/{period}`, e.g. `Subscribe for $12.99/month`

### 5.4 Disclosure text under the button

**With a free trial:**
> Free for {trialDays} days, then {price} per year. Your Apple Account will be charged {price} when your trial ends on {trialEndDate} unless you cancel at least 24 hours before then. After that, your subscription renews automatically every year at {price} until you cancel. Cancel anytime in iPhone Settings > tap your name > Subscriptions.

**Without a trial** (annual, monthly or weekly):
> {price} per {period}, charged to your Apple Account when you confirm. Your subscription renews automatically every {period} at {price} unless you cancel at least 24 hours before the end of the current period. Cancel anytime in iPhone Settings > tap your name > Subscriptions.

**Footer links** (each one tappable):
> Restore Purchases · Terms of Use · Privacy Policy · Have a code?

- "Terms of Use" opens https://[domain]/terms, which is also the app's EULA; see the note at the top of the Terms of Service.
- "Privacy Policy" opens https://[domain]/privacy.

### 5.5 Offer-code confirmation

**When:** after Apple's redemption sheet reports success, for example with a creator code worth a 14-day free trial.

> Your code is active: {trialDays} days free, then {price} per year. You'll be charged when the free period ends on {trialEndDate} unless you cancel at least 24 hours before then. Cancel anytime in iPhone Settings > tap your name > Subscriptions.

### 5.6 Web checkout link (US storefront only)

**Link label:**
> Subscribe on the web

**Sub-label:**
> Opens [domain] in your browser. Billed by [Company Name] through Stripe, not Apple. Manage or cancel at [domain]/manage.

### 5.7 Web checkout consent (shown on the checkout page)

**Where:** next to an **unchecked** checkbox that the buyer must tick before paying. [confirm: RevenueCat's hosted checkout supports custom consent text. If it doesn't, show this on our own page before opening checkout.]

**Annual with trial:**
> I agree that PillPath Premium starts with a 7-day free trial and then renews automatically at $49.99 per year, charged to my card, until I cancel. I can cancel anytime at [domain]/manage or from the link in my receipt email. See the Terms of Service.

**Monthly:**
> I agree that PillPath Premium renews automatically at $12.99 per month, charged to my card, until I cancel. I can cancel anytime at [domain]/manage or from the link in my receipt email. See the Terms of Service.

**The confirmation email** must include: the plan, the price and how often it's billed, the trial end date and first charge date, how to cancel (with a link), the refund policy, and how to contact us. [confirm: RevenueCat Billing email template]

### 5.8 Reminders before a charge

**Trial ending (App Store trials).** A local notification sent 48 hours before the trial ends. Apple requires cancelling at least 24 hours before the end, so a reminder sent 24 hours before arrives too late. Send it only if notifications are allowed.

Title:
> Your free trial ends in 2 days

Body:
> On {trialEndDate}, you'll be charged {price} for a year of PillPath Premium. To cancel, go to iPhone Settings > tap your name > Subscriptions.

**Trial ending (web trials, by email):** same wording, with "To cancel, visit [domain]/manage." [confirm: sent by RevenueCat Billing or by us]

**Annual renewal (web, by email)** — send [confirm: window set by counsel for state automatic-renewal laws] before each renewal:
> Your PillPath Premium renews on {renewalDate} for {price}. To cancel, visit [domain]/manage.

### 5.9 Settings > Subscription

> Subscribed on the web? Manage or cancel at [domain]/manage, or use the link in your receipt email.

---

## 6. Health-data consent screens

These are the consents required by Washington's My Health My Data Act and by the Nevada and Connecticut consumer health data laws. **This wording appears word for word in the Consumer Health Data Privacy Policy (§5). Change both together.**

### Placement rules

- **Consent 1 comes before the first health question.** It is onboarding screen 2, right after Welcome (01-product-spec §2). MHMDA requires consent before collection.
- **No analytics before Consent 1.** Don't send any usage event until the user has answered Consent 1, and afterwards only if they chose "Share analytics".
- **Analytics is a separate, optional choice on the same screen**, shown as two equal buttons ("Share analytics" / "Don't share") with nothing pre-selected:
  > **Share usage analytics? (optional)**
  > Events like "opened the protein screen" go to PostHog with a random ID. Never your health entries, photos or messages.
- **Apple Health's permission sheet comes after Consent 1.**
- **Consent 2 is just-in-time.** Show it the first time the user taps "Analyze" or opens the coach. Never bundle it into Consent 1.
- **No pre-checked boxes.** The two buttons get equal visual weight, and "Not now" must work.
- **Record each choice on the device:** consent type, text version (`[CHD-v1]`), timestamp and choice. Include these records in the export.

### 6.1 Consent 1 — Health data (consent to collect)

**Screen title**
> Your health data stays on your iPhone

**Short text (on screen)**
> To track your routine, PillPath needs your OK to collect and store the health information you add: your medications and doses, meals, protein, water, side effects, food-noise scores, weight, measurements, progress photos and coach chats.
>
> - **Where it's kept:** only on this iPhone. It isn't uploaded to our servers, and we can't see it.
> - **What it's for:** your pill timer, reminders, logs, charts, protein range, reels and doctor-ready PDF. Never ads. Never sold.
> - **Who else gets it:** no one. Usage analytics (which screens you open, never your health entries) are separate and optional: you choose below.
> - **Change your mind anytime** in Settings > Privacy & Data. You can also export or delete everything there.

**Buttons:** `I agree` · `Not now`
**Links:** `Full details` (expands the long text below) · `Consumer Health Data Privacy Policy`

**Long text ("Full details")**
> **What PillPath collects**
> - Medication details you enter: the medication, the dose your prescriber gave you, your schedule, start date, and dose and injection-site logs.
> - Nutrition: meals, meal-photo results, protein, fiber and water.
> - Symptoms: side effects and daily food-noise scores.
> - Body: weight, goal weight and measurements, and, if you choose, height, age range and sex.
> - Photos: progress photos and Transformation Reels.
> - Coach: your chat history.
> - Setup answers, such as what worries you most.
> - Apple Health, only if you allow it: the data types you approve (such as weight), read from and saved to the Health app on this iPhone.
>
> **How it's used**
> - To run your pill timer, reminders, logs, charts and protein range.
> - To make reels and your doctor-ready PDF when you ask.
> - To show a safety screen with emergency and crisis numbers if you log or type a serious symptom.
>
> We never use your health data for ads or marketing, never sell it, and never use it to train AI.
>
> **Where it's stored**
> In PillPath's private storage on this iPhone, shared only with PillPath's own widgets. Not on our servers. If you delete the app without exporting, the data is gone.
>
> **Who receives it**
> - Your health entries: no one, unless you use AI features, which ask for separate permission first.
> - Usage analytics, only if you choose "Share analytics": PillPath sends events like "opened the protein screen" or "started a trial", with a random ID and basic device details, to PostHog, our analytics provider in the US. These events never include health values, photos or messages. Because PillPath is a GLP-1 app, we still treat them as health data. Analytics stay off unless you turn them on, and you can turn them off anytime in Settings > Privacy & Data > Share usage analytics.
>
> **Your choices**
> - Withdraw this consent anytime in Settings > Privacy & Data > Health data consent. PillPath will stop saving new health data, and you can delete what's already stored.
> - Export or delete everything in Settings > Privacy & Data.
> - If you tap "Not now", [confirm: you can still read the guides, but PillPath can't save your logs].
>
> Questions: privacy@[domain]. Full policy: [domain]/health-data-privacy

### 6.2 Consent 2 — AI features (consent to share with our AI provider)

**Screen title**
> Use AI features?

**Short text (on screen)**
> Meal-photo analysis and the coach use Anthropic's Claude API. Each time you use them, PillPath sends:
>
> - **Meal analysis:** the one photo you choose, made smaller.
> - **Coach:** your message, recent chat turns, your medication type, week number and recently logged side effects.
>
> It goes through our server to Anthropic. We don't keep it, and we don't send Anthropic your name, email or any ID. Anthropic deletes it within 30 days by default (longer only if its safety systems flag it) and doesn't train its models on it.
>
> Turn this off anytime in Settings > Privacy & Data > AI features.

**Buttons:** `Allow AI features` · `Not now`
**Links:** `Full details` · `Consumer Health Data Privacy Policy`

**Long text ("Full details")**
> **What's sent, and when**
> Only when you tap Analyze or send a coach message:
> - Meal analysis: that one photo, downscaled. Nothing else from your logs.
> - Coach: your message, recent turns of the conversation, and three pieces of context: your medication type (for example, "Wegovy® pill"), how many weeks you've been taking it, and side effects you logged recently.
> - Never sent: your weight, progress photos, Apple Health data, name or email.
>
> **Who receives it**
> - Our API, run on Cloudflare, checks that you have Premium and haven't reached today's limit using your app's random ID, then passes your request on without that ID. It doesn't store the photo, message or reply, and our logs don't record them.
> - Anthropic, PBC, our AI provider, creates the estimate or reply through its Claude API. Anthropic deletes API inputs and outputs within 30 days by default. If its automated safety systems flag content under its Usage Policy, Anthropic may keep it longer (it says up to 2 years). Anthropic's terms don't allow it to train its models on this data.
>
> **How it's used**
> Only to create your meal estimate or coach reply, which comes back to your iPhone and is saved there, and to show a safety screen if you describe a serious symptom.
>
> **Your choices**
> - Tapping "Allow AI features" is your consent for PillPath to collect this data for AI features and to send it to Anthropic as described. This is separate from your consent to store health data on your iPhone.
> - If you tap "Not now", AI features stay off. Everything else works.
> - Turn AI features off anytime in Settings > Privacy & Data > AI features. This stops future sending. Anything already sent follows the timelines above.
> - Photograph just the food, and leave out faces, other people and personal details.
>
> Questions: privacy@[domain]. Full policy: [domain]/health-data-privacy

### 6.3 Settings rows and withdrawal

**Health data consent**
- Row subtitle when on:
  > On · Your health entries are stored only on this iPhone.
- Alert when the user turns it off:
  > **Stop collecting health data?**
  > PillPath will stop saving new health entries. What's already stored stays on this iPhone until you delete it.

  Buttons: `Stop collecting` · `Delete all data…` · `Cancel`

**AI features**
- Row subtitle when on:
  > On · Meal photos you analyze and coach messages are sent through our server to Anthropic's Claude API. Nothing is stored on our server.
- Row subtitle when off:
  > Off · Nothing is sent. Meal analysis and the coach are unavailable.

### 6.4 Analytics is opt-in (decided)

Analytics is **off unless the user turns it on**. That's the product decision in 00-decisions §3 and 06 §4, because events from a GLP-1 app may count as consumer health data and MHMDA consent must be an affirmative act. The consent screen asks with two equal buttons and nothing pre-selected, and the setting in §7 starts off for anyone who chose "Don't share". Counsel should still confirm the reading.

---

## 7. Analytics setting

**Where:** Settings > Privacy & Data > Share usage analytics (switch).

**Explanation under the switch**
> Helps us see which features people use and test improvements, like new paywall designs. PillPath sends events such as "opened the protein screen" or "started a trial" to PostHog, our analytics provider, with a random ID and basic device details (app version, iPhone model, iOS version). It never sends your health entries, photos or messages. Turning this off takes effect immediately.

**Subtitle when off** (the default unless the user chose "Share analytics")
> Analytics is off. PillPath doesn't send usage events from this iPhone.

**Implementer notes**
- Turning the switch off must stop sending right away. Call PostHog's opt-out, and drop any queued events.
- Keep events to the allowlist in `07-analytics.md`. Avoid event names that reveal health information by themselves (for example "logged_side_effect").

---

## 8. Delete all data

**Where:** Settings > Privacy & Data > Delete all my data.

**Title**
> Delete all PillPath data?

**Body**
> This permanently erases everything PillPath stores on this iPhone: medications and doses, meals, side effects, food-noise scores, weight, measurements, progress photos, reels, coach chats, settings and consent choices. It can't be undone.
>
> - **Want a copy?** Export your data first.
> - **Your subscription isn't canceled.** Manage it in iPhone Settings > tap your name > Subscriptions, or at [domain]/manage if you subscribed on the web.
> - **Apple Health keeps its copy.** Data PillPath saved to Apple Health stays in the Health app. You can delete it there.
> - **Old backups.** Earlier iPhone backups may still contain PillPath data until they're replaced. [confirm: keep this line only if PillPath data is included in device backups, see Privacy Policy §2.1]
>
> Our service providers hold a little data linked to a random ID (your subscription record and analytics events). To delete that too, email privacy@[domain] with your PillPath ID: {pillpathID}.

**Buttons:** `Export first` · `Email deletion request` · `Delete everything` (destructive) · `Cancel`

- `Email deletion request` opens a pre-filled email to privacy@[domain].
  - Subject: `Delete my PillPath data`
  - Body: `Please delete the data you hold for PillPath ID {pillpathID} and analytics ID {analyticsID}.`

**Second confirmation**
> **Are you sure?**
> All PillPath data on this iPhone will be erased.

Buttons: `Delete` (destructive) · `Cancel`

**After deletion**
> Your PillPath data has been deleted from this iPhone.

**Implementer notes**
- Read both IDs before anything is reset, so the deletion email can include them.
- After deleting, reset the PostHog ID.
- Keep the RevenueCat app user ID so Premium keeps working. [confirm]
- Remove widget and Live Activity data and cancel all scheduled reminders.

---

## 9. Export

**Where:** Settings > Privacy & Data > Export my data.

**Explanation**
> Creates a copy of everything PillPath stores on this iPhone: medications and doses, meals, protein, water, side effects, food-noise scores, weight, measurements, coach chats and your consent history, as JSON (complete) and CSV (spreadsheet) files. [confirm: progress photos are included as image files.]
>
> The export is made on your iPhone. We don't receive a copy.
>
> It contains sensitive health information. Share or store it only with people and apps you trust. Once it leaves PillPath, their privacy terms apply.

**Button:** `Export`

**Share sheet file name:** `PillPath export {date}`

---

## 10. Other required strings

### 10.1 iOS permission purpose strings (Info.plist)

| Key | String |
|---|---|
| `NSCameraUsageDescription` | PillPath uses the camera for meal photos and progress photos. Progress photos stay on your iPhone. A meal photo is sent for AI analysis only when you tap Analyze. |
| `NSPhotoLibraryAddUsageDescription` | PillPath saves your Transformation Reel to your photo library so you can share it. |
| `NSPhotoLibraryUsageDescription` | Choose a meal or progress photo from your library. (Only needed if the app reads the photo library directly. The system photo picker needs no permission.) |
| `NSHealthShareUsageDescription` | PillPath reads your weight [confirm types] from Apple Health to show your progress. Apple Health data stays on your iPhone and is never used for ads or marketing. |
| `NSHealthUpdateUsageDescription` | PillPath saves the weight [confirm types] you log to Apple Health, if you allow it. |

### 10.2 Notification pre-prompt

**When:** before the system permission prompt.

> **Turn on reminders?**
> PillPath can remind you to take your medication, tell you when your pill timer is done, and let you know before a free trial ends. Reminders are set up on your iPhone.

Buttons: `Turn on` · `Not now`

### 10.3 Privacy & Data links and ID

- `Privacy Policy` → https://[domain]/privacy
- `Consumer Health Data Privacy Policy` → https://[domain]/health-data-privacy. Required: MHMDA counts a link inside the app, on a settings or "About" page, as part of the policy's "homepage".
- `Terms of Service` → https://[domain]/terms
- `Your PillPath ID` row: shows `{pillpathID}` with a Copy button. Subtitle:
  > A random ID for your subscription and analytics. Include it in privacy requests so we can find your data. It doesn't reveal who you are.

### 10.4 AI limits and availability

**Meal-analysis limit reached**
> You've used today's {n} meal analyses. They reset at midnight [confirm: local time or UTC]. You can still log meals by hand.

**Coach limit reached**
> You've reached today's {n} coach messages. The coach will be back tomorrow.

**AI temporarily unavailable** (daily budget cap or provider outage)
> AI features are busy right now. Please try again later. Everything else in PillPath still works.
