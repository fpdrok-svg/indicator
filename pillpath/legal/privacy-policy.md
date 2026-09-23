DRAFT — not legal advice. Have a qualified lawyer review before publishing.

# PillPath Privacy Policy

**Effective date:** [Effective Date]
**Last updated:** [Effective Date]

> **Drafting note (delete before publishing).**
> - **Placeholders:** [Company Name], [Company Address], [domain], [Effective Date], [Email Provider].
> - **`[confirm: …]`** marks a statement that depends on how the app, API or a vendor setting is built. Check each one before publishing.
> - **Source of truth:** data flows follow `pillpath/docs/00-decisions.md` §3 (services) and §8 (AI). If a flow changes, update this policy, the Consumer Health Data Privacy Policy, Appendix A and `in-app-disclosures.md` together.
> - **Where to publish:** https://[domain]/privacy. Enter that URL in App Store Connect. Put a link to the Consumer Health Data Privacy Policy at the top of the published page.
> - **Anthropic figures:** 30-day default deletion, flagged content kept up to 2 years, and no training on API data. These come from Anthropic's privacy center and commercial terms as of September 2026. Re-check them before publishing.
> - **Conflict with the plan:** `research/1m-plan/PLAN.md` §9 says "log AI answers and review a sample weekly". This policy follows `00-decisions.md` §8: the server stores no messages or results. Any future review of AI answers needs opt-in consent and an update to this policy first.
> - **Implementer-only material:** Appendix A (App Store privacy label) is for the implementer. Remove it from the published page.

## The short version

- **Your health logs stay on your iPhone.** Medications, doses, meals, side effects, weight, photos and coach chats are stored in PillPath on your phone. We don't upload them to our servers, and we can't see them.
- **Two AI features send data, and only when you use them:** a meal photo you choose to analyze, and the messages you send the coach. They go through our server to Anthropic's Claude API. We don't store them, and we don't send your name, email or any account ID to Anthropic.
- **Subscriptions and analytics use a few service providers.** They get random IDs, purchase records and usage events, never your health entries.
- **No selling, no targeted ads, no tracking.** We don't sell your data, we don't use it for ads, and we don't track you across other apps or websites. PillPath has no advertising SDKs.
- **You're in control.** Analytics and AI features are off until you turn them on. You can export or delete everything in the app, and turn analytics and AI features off at any time.
- **Health-data laws.** Our [Consumer Health Data Privacy Policy](https://[domain]/health-data-privacy) explains how we handle health data under the laws of Washington, Nevada and Connecticut. We apply it to all PillPath users.

## 1. Who we are

PillPath is made by [Company Name] ("we", "us", "our"), [Company Address].

This policy covers:
- the PillPath iPhone app;
- our website, [domain], including the waitlist, creator-program and clinic forms;
- web checkout for PillPath Premium.

It doesn't cover:
- PillPath Clinic Edition for clinics, which will have its own privacy notice when it launches;
- other companies' apps and websites that PillPath links to, such as official medication-guide pages.

PillPath is a general-wellness tracker and education app for adults taking GLP-1 medications. We're not a health care provider, pharmacy, telehealth service or health plan. That means HIPAA, the federal law that covers doctors and insurers, generally doesn't apply to PillPath. We protect your information as this policy describes and as state health-privacy laws require.

## 2. What we collect

### 2.1 Information that stays on your iPhone

Most of what you put into PillPath never leaves your phone:

- **Medications:** the medication you take, the dose your prescriber gave you (you type it in; PillPath never suggests or calculates doses), your schedule and start date, pill-timer and dose logs, and injection sites.
- **Nutrition:** meals, meal-photo results, protein, fiber and water.
- **Symptoms:** side effects and daily food-noise scores.
- **Body:** weight, goal weight and body measurements. If you choose to give them: height, age range and sex, which PillPath uses to set your protein range.
- **Setup answers:** for example, what worries you most, your usual protein sources and whether you strength-train.
- **Photos:** progress photos and the Transformation Reels you create.
- **Coach:** your chat history with the AI coach.
- **Settings:** reminders, widget settings and your privacy choices, including a record of your consents.

**Where it's stored.** In PillPath's private storage on your iPhone: a database inside an app container that only PillPath and its own widgets can open. It isn't uploaded to our servers, and we have no way to see it. [confirm: iCloud/CloudKit sync is off]

**Why that matters.** Because we don't hold a copy, we can't restore your data if you delete the app, or if your phone is reset or lost. Use Export (Settings > Privacy & Data) to keep your own copy.

**Backups.** [confirm: the product default is Option A (00-decisions §2); counsel confirms, then delete the other option]
- *[Option A]* If you back up your iPhone with iCloud Backup or to a computer, the backup includes your PillPath data, protected by Apple or your computer under your own settings.
- *[Option B]* PillPath's data is excluded from iCloud and computer backups. It can't be restored to a new phone unless you exported it.

> **Drafting note.** App Store Guideline 5.1.3(ii) says apps may not store personal health information in iCloud. It's unclear whether a normal device backup counts. Decide with counsel which option to use, and set `isExcludedFromBackup` on the store to match.

**Widgets, Live Activities and reminders.** Widgets and the pill-timer Live Activity can show things like your next dose time or protein progress on your Home Screen and Lock Screen, where anyone looking at your phone can see them. Reminders are scheduled on your iPhone — we don't send notifications from a server — and their text can appear on your Lock Screen. [confirm: reminder text doesn't include dose amounts by default]

**Apple Health (optional).** If you allow it:
- PillPath reads [confirm: weight] from Apple Health, and saves the [confirm: weight] you log in PillPath to Apple Health.
- This happens on your iPhone. We never send Apple Health data to our servers or to our AI provider.
- We never use it for advertising, marketing or data mining, and never share it with anyone.
- You can change access anytime in the Health app, or in iPhone Settings > Privacy & Security > Health.

**Photos and reels.** Progress photos and Transformation Reels are made and stored on your iPhone. They leave it only if you save or share them, for example to your photo library or a social app, where that company's terms apply. PillPath doesn't use your photos to identify you. [confirm: the reel renderer doesn't create or keep face geometry]

**Doctor-ready PDF and exports.** These are created on your iPhone. If you share them, whoever receives them handles them under their own policies.

### 2.2 Information that leaves your iPhone

**a) Meal-photo analysis (when you tap Analyze)**
- **What's sent:** the one photo you choose, made smaller. It goes over an encrypted (HTTPS) connection to our API, which runs on Cloudflare.
- **What happens:** our API forwards the photo to Anthropic's Claude API, which returns an estimate: protein, fiber, estimated calories, a plate score and one suggestion. The result is saved on your iPhone.
- **Your app's random ID:** our API receives it too, to check that you have Premium and haven't reached today's limit. The ID is not sent to Anthropic.
- **What's stored:**
  - Our API doesn't store the photo or the result, and our logs don't record them.
  - Anthropic deletes API inputs and outputs within 30 days by default. If Anthropic's automated safety systems flag content under its Usage Policy, Anthropic may keep it longer (it says up to 2 years).
  - Anthropic's commercial terms don't allow it to train its models on this data.
- **Tip:** photograph just your plate. Leave faces, other people and anything personal out of the frame.

**b) AI coach (when you send a message)**
- **What's sent:** your message, recent turns of the conversation, and three pieces of context: your medication type, your week number on it, and side effects you logged recently. It takes the same path as a meal photo (our API, then Anthropic) under the same rules.
- **Never sent:** your weight, progress photos, Apple Health data, name or email.
- **What's stored:** your chat history is saved only on your iPhone. Our API doesn't store messages or replies.
- **Safety checks:** keyword rules on your iPhone and on our API look for serious symptoms and show a fixed safety screen with emergency and crisis numbers. [confirm: these checks create no record]
- **Tip:** don't put your full name, address or other identifying details in messages.

Both AI features need your separate permission first (section 3). You can turn them off in Settings > Privacy & Data > AI features.

**c) Subscriptions and purchases**
- **App Store purchases:** Apple processes your payment. We never see your card or your Apple Account details.
- **RevenueCat, our subscription service,** receives:
  - a random app ID;
  - your purchase and subscription history: plan, price, dates, trial and renewal status, and refunds;
  - your App Store country.

  This lets PillPath unlock Premium and restore purchases.
- **Web checkout (US only):** if you subscribe on our website, RevenueCat's web checkout takes the payment through Stripe.
  - You enter your email and card on their hosted pages. We never see your full card number.
  - RevenueCat links the web purchase to your app's random ID so Premium unlocks in the app.
  - We can see your email address and purchase details.
- **Creator codes and links:** if you use a creator's offer code or web link, we record which one, so we can pay that creator. Creators see only totals, never who you are.

**d) Usage analytics (only if you turn it on)**
- **Why:** we use PostHog (US servers) to understand how PillPath is used and to test improvements, such as different paywall designs.
- **What's sent:**
  - a random analytics ID;
  - events from a fixed list, such as "opened the protein screen", "used meal analysis" or "started a trial";
  - how you heard about us, if you answer that setup question;
  - basic technical details: app version, iPhone model, iOS version and language.
- **What's never sent:** health values or entries, photos, coach messages, your name or your email. We don't use automatic event capture or session recording.
- **Your IP address:** [confirm: PostHog is set to discard IP addresses and not to add location]
- **Off unless you choose it.** Setup asks you, with nothing pre-selected, and nothing is sent if you choose "Don't share". Change your answer anytime in Settings > Privacy & Data > Share usage analytics.

**e) Our API and website hosting (Cloudflare)**
- **Request details:** when your app or browser contacts our API or website, Cloudflare processes technical details such as your IP address, the time and the address requested. It uses them to deliver the request and to protect against abuse.
- **Daily AI limits:** our API counts requests per random ID, keeping the count for [confirm: up to 48 hours]. It also briefly caches whether that ID has Premium, for [confirm: up to 24 hours].
- **Logs:** Cloudflare keeps operational logs of request details, not contents, for [confirm: up to 7 days].

**f) Our website**
- **Waitlist:** your email address.
- **Creator program applications:** your name, email, social handles, audience details and anything else you tell us, which may include your own experience with GLP-1 medication.
- **Clinic inquiries:** your name, clinic name, work email, phone number and message.
- **Where these are stored:** in our database on Cloudflare (D1).
- **Free web tools:** the calculators run in your browser, and what you type isn't sent to us. [confirm]
- **Website analytics:** [confirm: "We don't use website analytics," or name the tool used, e.g. Cloudflare Web Analytics, which doesn't use cookies]. We don't use advertising cookies or pixels.
- **Web checkout pages:** these are run by RevenueCat and Stripe, which use cookies needed for payment and fraud prevention.

**g) When you contact us**
If you email support@[domain] or privacy@[domain], we get your email address, your message and anything you include. Mail sent to our addresses passes through Cloudflare Email Routing to our inbox at [Email Provider].

**h) Age checks** [confirm: include only if implemented]
Where state law requires it, PillPath may ask Apple for an age-range signal (for example, "18 or older") to confirm you're an adult. We get an age range, not your birth date, and use it only to check eligibility. [confirm: not kept after the check]

**What we don't collect:** your precise location, your contacts, your advertising identifier (IDFA), your browsing history, or recordings from your microphone. PillPath contains no advertising or attribution SDKs.

## 3. Consent

Before PillPath stores any health information, we ask for your consent on a dedicated screen. Before an AI feature sends anything, we ask again, separately. You can withdraw either consent anytime in Settings > Privacy & Data. The exact wording is in our [Consumer Health Data Privacy Policy](https://[domain]/health-data-privacy).

## 4. How we use information

We use information to:
- **Run the features you ask for:** your timer, reminders, logs, protein range, charts, reels, PDF, meal analysis and coach.
- **Manage your subscription:** unlock Premium, restore purchases, apply trials and offer codes, and answer billing questions.
- **Keep AI features safe and affordable:** daily limits, abuse prevention and fixed safety screens.
- **Improve PillPath:** analytics without health values, and experiments such as testing paywall designs.
- **Talk to you:**
  - answer support emails;
  - send launch news if you joined the waitlist (you can unsubscribe anytime);
  - reply to creator and clinic inquiries;
  - send receipts and account messages for web purchases.
- **Pay creators,** based on totals of codes and links used.
- **Protect PillPath and follow the law:** security, fraud prevention, enforcing our Terms, and meeting legal obligations.

We don't:
- sell personal information or health data;
- use your data for targeted advertising, or share it with data brokers;
- use Apple Health data for advertising, marketing or data mining;
- use your personal data to train AI models, including large language models. We don't train any, and Anthropic's terms don't allow it to train on data from our API;
- make automated decisions about you that have legal or similarly significant effects.

## 5. Who we share information with

We share information only with the service providers below, which work for us under contracts that limit how they can use it [confirm: data processing terms accepted with each]. Apple and Stripe also handle payment information as independent companies under their own policies, for example for fraud prevention.

| Company | What it does for us | What it receives | Where it processes data | Privacy policy |
|---|---|---|---|---|
| Anthropic, PBC (Claude API) | Analyzes meal photos and writes coach replies | The meal photo you choose (downscaled). Your coach message, recent chat turns, medication type, week number and recently logged side effects. No name, email or ID. | United States [confirm] | https://www.anthropic.com/legal/privacy |
| Cloudflare, Inc. | Runs our API and website, routes our email, stores website sign-ups | IP address and request details. AI requests in transit only (not stored). Waitlist, creator and clinic form entries. Emails sent to our addresses. | Global network; database in [confirm: North America] | https://www.cloudflare.com/privacypolicy/ |
| RevenueCat, Inc. | Manages subscriptions and web checkout | Random app ID, purchase and subscription history, App Store country. For web purchases: your email and any creator code or link used. | United States | https://www.revenuecat.com/privacy |
| PostHog, Inc. (US Cloud) | Product analytics and experiments | Random analytics ID, usage events without health values, app version, iPhone model, iOS version, language | United States | https://posthog.com/privacy |
| Stripe, Inc. | Processes card payments for web checkout, through RevenueCat | Card details, billing email and postal code, and device and browser details for fraud prevention, all entered on Stripe's page | United States and other countries | https://stripe.com/privacy |
| Apple Inc. | App Store distribution and payments; Apple Health on your device [confirm: and age-range signals] | Your App Store purchases and payment details, which Apple collects under its own policy. Apple Health data stays on your device. | Under Apple's policy | https://www.apple.com/legal/privacy/ |
| [Email Provider] | Our email inbox | Emails you send us | [confirm] | [confirm link] |

We may also disclose information:
- **When the law requires it,** for example in response to a valid subpoena or court order. Your health logs stay on your iPhone, so we don't have them to give.
- **To protect people's safety,** or to prevent fraud or abuse of our services.
- **As part of a merger, acquisition or sale of our business.** The new owner must keep honoring this policy. We'll tell you before your information becomes subject to a different policy, and we'll ask for your consent where the law requires it.

## 6. How long we keep information

| Information | Where | How long |
|---|---|---|
| Health logs, photos, reels, coach chats, settings | Your iPhone | Until you delete them, use Delete all my data, or delete the app |
| A meal photo or coach message being processed | Our API (Cloudflare) | Only while the request is handled, in memory. Never stored. |
| Meal photos, coach messages and AI replies | Anthropic | Deleted within 30 days by default. Flagged content may be kept up to 2 years under Anthropic's policies. |
| Daily AI usage counts and Premium status | Our API (Cloudflare) | [confirm: up to 48 hours] |
| Request logs (no contents) | Cloudflare | [confirm: up to 7 days] |
| Subscription record | RevenueCat | While you subscribe, and for [confirm: 3 years] after, for billing questions and required records. Deleted sooner on request where the law allows. |
| Web payment records | Stripe | As long as financial, tax and fraud-prevention laws require |
| Analytics events | PostHog | [confirm: 12 months], then deleted |
| Waitlist email | Cloudflare | Until you unsubscribe or ask us to delete it, or [confirm: 12 months] after launch, whichever comes first |
| Creator applications | Cloudflare | [confirm: 12 months] after we reply. Longer if you join the program, as your creator agreement says. |
| Clinic inquiries | Cloudflare | [confirm: 24 months] after our last contact |
| Support and privacy emails | [Email Provider] | [confirm: 24 months] after your issue is resolved |
| Records of privacy requests | [Email Provider] | 24 months |

## 7. No sale, no targeted ads, no tracking

- **No sale, no ad sharing.** We don't sell personal information, and we don't share it for cross-context behavioral advertising.
- **No ad or attribution SDKs.** PillPath doesn't show Apple's App Tracking Transparency prompt, because we don't track you.
- **No third-party tracking.** No third party can use PillPath or our website to collect information about your activity over time and across other apps or websites.
- **Do Not Track and Global Privacy Control.** Because we don't sell your data, share it for ads or track you, there's nothing further to switch off. We still treat a Global Privacy Control signal as a request to opt out of any sale or sharing.
- **No marketing sharing.** We don't share personal information with other companies for their own direct marketing.

## 8. Your rights and choices

### In the app, anytime

- **Access and portability:** Settings > Privacy & Data > Export my data creates a JSON and CSV copy of everything PillPath stores on your iPhone.
- **Correction:** edit or delete any entry.
- **Deletion:** Settings > Privacy & Data > Delete all my data erases everything on your iPhone. It doesn't cancel your subscription, and it doesn't remove data PillPath saved to Apple Health (delete that in the Health app).
- **Withdraw consent:** Settings > Privacy & Data > Health data consent, or AI features.
- **Analytics:** Settings > Privacy & Data > Share usage analytics.
- **Emails:** use the unsubscribe link in any waitlist email.

### Data held by our service providers

Email privacy@[domain] and include your PillPath ID (Settings > Privacy & Data > Your PillPath ID). We can:
- tell you what we hold and send you a copy;
- correct it;
- delete it: your RevenueCat subscription record, your PostHog analytics events, and your waitlist, creator, clinic or support records. We'll also tell our providers to delete it.

Before asking us to delete your subscription record, cancel your subscription. Deleting the record doesn't cancel an App Store or web subscription, and using Restore Purchases later can create a new record.

We may need to keep some records the law requires, such as payment records Stripe must keep. Apple keeps its own purchase records under its own policy.

### Rights under state privacy laws

Depending on where you live — for example California, Colorado, Connecticut, Oregon, Texas, Virginia and a growing list of other states — you may have rights to:
- know about, access, correct, delete and port your personal information;
- opt out of sale, targeted advertising and certain profiling (we don't do any of these);
- limit the use of sensitive information;
- appeal our decision on your request.

**We give these rights to everyone in the US, whatever state you live in.** Washington, Nevada and Connecticut have extra rules for health data, covered in our [Consumer Health Data Privacy Policy](https://[domain]/health-data-privacy).

### How requests work

- **Where to send them:** privacy@[domain].
- **Verifying it's you:** PillPath has no accounts, so we match requests using your PillPath ID, the email you used for web checkout, or the email you signed up with. We won't ask for health information to verify you. We can't act on data stored on your iPhone, because we can't reach it; use Export and Delete in the app.
- **Timing:** we respond within 45 days. If we need more time, we'll tell you why and take up to 45 more days. We delete data within 30 days of verifying a deletion request.
- **Cost:** free.
- **Authorized agents:** someone can make a request for you with your signed permission. We may ask you to confirm it directly.
- **Appeals:** if we turn down a request, reply to our decision with "Appeal" in the subject line. We'll answer in writing within 45 days and explain why. If we deny your appeal, you can contact your state attorney general, and we'll tell you how.
- **No discrimination:** using these rights won't change your price or your service.

### State-specific notes

- **California.** If the California Consumer Privacy Act applies to us, here is how our data maps to its categories:
  - *identifiers:* random IDs, email addresses and IP addresses;
  - *commercial information:* purchase and subscription history;
  - *internet or network activity:* app usage events;
  - *sensitive personal information:* health information sent to AI features, and any health details in creator applications;
  - *audio or visual information:* meal photos, processed but not kept by us;
  - *professional information:* from creator and clinic applicants.

  Sources and purposes are in sections 2 and 4, and recipients in section 5. We haven't sold or shared personal information. We use sensitive personal information only to provide the services you ask for, so we don't offer a separate "limit" choice.
- **Nevada.** We don't sell covered information. You can still email privacy@[domain] with an opt-out request.
- **Washington, Nevada and Connecticut.** See our [Consumer Health Data Privacy Policy](https://[domain]/health-data-privacy).

## 9. Children

PillPath is only for adults 18 and older. It isn't designed for or directed to children or teens, and we don't knowingly collect personal information from anyone under 18.

If we learn that someone under 18 has given us information, for example by joining the waitlist or emailing us, we'll delete it. Health data in the app stays on the phone it was entered on, where we can't reach it. A parent or guardian can remove it with Settings > Privacy & Data > Delete all my data, and then delete the app. If you believe a minor is using PillPath, contact privacy@[domain].

## 10. Security

- **On your iPhone:** iOS encrypts app data when your iPhone has a passcode. Protect your phone with a passcode and Face ID or Touch ID, and think about what your widgets show on the Lock Screen.
- **In transit:** PillPath connects to our API over HTTPS.
- **On our side:**
  - Our API doesn't store photos, messages or AI results.
  - Secret keys, including our Anthropic API key, live only on our server, never in the app.
  - Only people who need access to our service accounts have it, and those accounts are protected with two-factor authentication. [confirm]
- **If something goes wrong:** if a breach affects your information, we'll notify you and the authorities as the law requires, including under the FTC's Health Breach Notification Rule and state breach laws.

No system is perfectly secure. Please report security concerns to privacy@[domain].

## 11. International users

PillPath is intended for people in the United States. [confirm: the app is offered only on the US App Store at launch] Our service providers process data in the United States, although Cloudflare's network may handle a request at the data center nearest you.

If you use PillPath from another country, your health logs still stay on your iPhone. Data that leaves it is processed in the US under US law. Before we offer PillPath in other countries, we'll update this policy for their laws.

## 12. Changes to this policy

When we change this policy, we'll update the date at the top. For material changes, we'll tell you in the app, and by email if we have your address, before they take effect.

We won't use health data in a new way, or collect a new kind of health data, without asking for your consent first. Earlier versions are available at [confirm: archive link].

## 13. Contact us

[Company Name]
[Company Address]
Privacy questions and requests: privacy@[domain]
Support: support@[domain]

---

## Appendix A — App Store privacy label mapping (for the implementer; remove before publishing)

**What Apple counts as "collected."** Apple treats data as *collected* when it's sent off the device and you or a partner can access it for longer than it takes to handle the request in real time.
- Data processed only on the iPhone is not collected. That covers the SwiftData logs, progress photos, reels and Apple Health data.
- Data that leaves the phone but is kept by a partner is collected, even if our server keeps nothing. Anthropic keeps API inputs and outputs for up to 30 days, so meal photos, coach messages and coach context count as collected.

**What "linked" means.** Data is *linked* when it's tied to a user or account identifier and nothing is done to break that link. **Tracking** means combining data with other companies' data for advertising, or sharing it with data brokers. PillPath does neither.

| Apple data type | Collected? | Linked to the user? | Used to track? | Purposes | Reasoning |
|---|---|---|---|---|---|
| Health & Fitness > **Health** | Yes | No | No | App Functionality | Coach context (medication type, week number, recent side effects) and meal-analysis results leave the device, and Anthropic keeps them up to 30 days. Our API removes the ID before forwarding, so they aren't linked. On-device logs and Apple Health data are not collected. [confirm: coach context never includes values read from Apple Health] |
| Health & Fitness > Fitness | No | — | — | — | Exercise answers stay on the device and aren't part of AI context. |
| User Content > **Photos or Videos** | Yes | No | No | App Functionality | The meal photo sent for analysis. Same reasoning as Health. Progress photos and reels never leave the device. |
| User Content > **Other User Content** | Yes | No | No | App Functionality | Coach messages and recent chat turns sent to Anthropic. |
| User Content > Customer Support | No | — | — | — | Support happens by email outside the app. Apple treats optional support requests as optional to disclose. Disclose it if you add an in-app support form. |
| Identifiers > **User ID** | Yes | Yes (recommended) | No | App Functionality, Analytics | The RevenueCat app user ID, the ID our API uses for limits, and the PostHog analytics ID. RevenueCat says anonymous IDs can be marked "not linked". Web checkout, though, ties the same ID to an email address, so "linked" is the safer answer once web checkout is live. |
| Identifiers > Device ID | No [confirm] | — | — | — | No SDK should read the IDFA. Check that PostHog and RevenueCat don't send `identifierForVendor`. If either does, disclose Device ID (linked; App Functionality/Analytics). |
| Purchases > **Purchase History** | Yes | Yes (recommended) | No | App Functionality, Analytics | RevenueCat requires every app using it to disclose purchase history for App Functionality and Analytics. It's linked for the same reason as User ID. |
| Usage Data > **Product Interaction** | Yes | Yes if the analytics ID equals, or is joined with, the RevenueCat ID; otherwise No | No | Analytics | PostHog allowlisted events and feature-flag (experiment) requests. |
| Usage Data > **Other Usage Data** | Yes | Yes | No | App Functionality | Our API's daily per-ID counters for AI limits, which are kept longer than real time. |
| Contact Info > Email Address | Not in the app (see note) | — | — | — | The web-checkout email is typed in the browser, outside the app. Because RevenueCat attaches it to the in-app ID, the cautious choice is to disclose Email Address (linked; App Functionality) once web checkout launches. Decide with counsel. |
| Location > Coarse Location | No [confirm] | — | — | — | Only true if PostHog's "Discard client IP data" setting is on and GeoIP enrichment is off. Otherwise disclose Coarse Location (Analytics). |
| Diagnostics (Crash, Performance, Other) | No [confirm] | — | — | — | There's no crash-reporting SDK (`00-decisions.md` §3). Disclose if you add one, upload MetricKit reports, or send errors to PostHog. |
| Financial Info > Payment Info | No | — | — | — | Apple and Stripe collect payment details outside the app, and we never receive them. |
| All other types* | No | — | — | — | Not collected by the app. |

\*The other types are: Name, Phone Number, Physical Address, Other User Contact Info, Credit Info, Other Financial Info, Precise Location, Sensitive Info, Contacts, Emails or Text Messages, Audio Data, Gameplay Content, Browsing History, Search History, Advertising Data, Surroundings, Body and Other Data. Height, age range and sex stay on the device.

**The label this produces**
- **Data Used to Track You:** none. Answer "No" to tracking, set `NSPrivacyTracking` to `false` in the privacy manifest, and list no tracking domains.
- **Data Linked to You:** Identifiers, Purchases, Usage Data, plus Contact Info if you disclose the web-checkout email.
- **Data Not Linked to You:** Health & Fitness, User Content.

**Implementer checklist — confirm all of this in App Store Connect before submitting**
1. Archive the app in Xcode and generate the Privacy Report from the SDKs' privacy manifests. Compare it with this table.
2. In PostHog, check four settings: "Discard client IP data" on, GeoIP enrichment off, autocapture and session replay off, and only allowlisted events sent.
3. In the Worker, check three things: request bodies are never logged, the user ID is removed before the request goes to Anthropic, and Workers Logs retention matches section 6.
4. Answer App Store Connect > App Privacy using this table, and set the Privacy Policy URL to https://[domain]/privacy.
5. Re-check whenever an SDK, analytics event, AI context field or backend flow changes, and update the policies at the same time.
6. If you later get a zero-data-retention agreement with Anthropic, photos, messages and coach context may no longer count as "collected". Revisit this table if that happens.
