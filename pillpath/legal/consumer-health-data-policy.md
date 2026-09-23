DRAFT — not legal advice. Have a qualified lawyer review before publishing.

# PillPath Consumer Health Data Privacy Policy

**Effective date:** [Effective Date]
**Last updated:** [Effective Date]

> **Drafting note (delete before publishing).**
> - **Placeholders:** [Company Name], [Company Address], [domain], [Effective Date], [Email Provider]. `[confirm: …]` marks statements that depend on how the app is built.
> - **Its own page and link.** Washington's My Health My Data Act (MHMDA, RCW 19.373) requires this policy to be published and linked separately from the general Privacy Policy. Publish it at https://[domain]/health-data-privacy.
> - **Where the link must appear.** Under the Act, the "homepage" that must carry a prominent link includes:
>   - the website's home page;
>   - every web page that collects personal information: waitlist, creator application, clinic form and web checkout;
>   - the app's download page (the App Store listing);
>   - a link inside the app, in Settings > Privacy & Data.
>
>   Use the link text "Consumer Health Data Privacy Policy" everywhere.
> - **App Store listing.** App Store Connect has only one Privacy Policy URL field. Put this link at the top of https://[domain]/privacy, and add "Consumer Health Data Privacy Policy: [domain]/health-data-privacy" to the app description. [counsel to confirm this satisfies the "download page" requirement]
> - **Scope of this page.** The Washington Attorney General's FAQ says this policy should not contain information MHMDA doesn't require.
>   - Sections 1–8 and 10–11 follow MHMDA.
>   - Section 9 holds the extra items required by Nevada (SB 370, NRS 603A.400 et seq.) and Connecticut (CTDPA, Conn. Gen. Stat. § 42-515 et seq.). Move section 9 to its own page if counsel prefers.
> - **Consent wording.** The consent wording in section 5 must stay identical to `pillpath/legal/in-app-disclosures.md` §6.1–6.2.
> - **Source of truth.** Data flows follow `pillpath/docs/00-decisions.md` §3 and §8.

This policy explains how [Company Name] ("we", "us") collects, uses and shares consumer health data through the PillPath iPhone app, our website at [domain], and PillPath web checkout.

"Consumer health data" means personal information that is linked or reasonably linkable to you and that identifies your past, present or future physical or mental health. Washington's My Health My Data Act, Nevada's consumer health data law and Connecticut's Data Privacy Act all protect it. We apply this policy to every PillPath user, wherever you live.

Our general [Privacy Policy](https://[domain]/privacy) covers everything else.

**How PillPath is built.** Most consumer health data in PillPath is stored only on your iPhone, where we can't see it. A small amount leaves your phone for specific features you choose to use. This policy covers both, and we ask for your consent for both.

## 1. Consumer health data we collect

| Category | What it includes | Where it's kept |
|---|---|---|
| Medication information | The medication you take (for example the Wegovy® pill, Foundayo™ or a weekly shot), the dose you enter, your schedule and start date, weeks on medication, and dose and injection-site logs | On your iPhone. Medication type and week number are also sent with coach messages. |
| Symptoms and side effects | Side-effect logs (such as nausea or constipation), daily food-noise scores, and symptoms you mention to the coach | On your iPhone. Recently logged side effects are also sent with coach messages. |
| Body measurements | Weight, goal weight and body measurements. If you choose to give them: height, age range and sex. | On your iPhone, and in Apple Health if you allow it |
| Nutrition and hydration | Meals, meal-photo results, protein, fiber and water | On your iPhone. A meal photo you choose to analyze, and its result, are processed by our AI provider. |
| Photos | Progress photos, Transformation Reels and meal photos | Progress photos and reels stay on your iPhone only. Meal photos you analyze are sent for analysis. |
| Coach conversations | Your messages to the AI coach and its replies | On your iPhone. Your message and recent turns are sent to create each reply. |
| Health goals and concerns | Setup answers, such as what worries you most (for example muscle loss, nausea or regaining weight) and whether you strength-train | On your iPhone only |
| Apple Health data (optional) | The data types you approve, such as weight | On your iPhone only |
| Information derived from the above | Your protein range, calculated on your iPhone. AI meal estimates, plate scores and coach replies. | On your iPhone. AI estimates and replies are created by our AI provider. |
| App and subscription data that may show you use a GLP-1 app | A random ID with app usage events (never health values), and your subscription record | Our analytics provider and our subscription provider |
| Information you send us | Support emails that mention your health or medication. Creator applications that describe your own GLP-1 experience. Signing up for our waitlist. | Our email inbox and our database on Cloudflare |

We don't collect precise location, genetic data or biometric data. [confirm: the reel renderer doesn't create or keep face geometry]

## 2. Why we collect it and how we use it

We use consumer health data only for these purposes:

- **To provide the features you ask for:** your pill timer and reminders, logs, charts, protein range, Transformation Reels and doctor-ready PDF. All of this runs on your iPhone.
- **To answer AI requests you make:** a meal photo becomes a nutrition estimate, and a coach message becomes a reply. The data is used only to create that result, which is saved on your iPhone.
- **To keep you safe:** a fixed safety screen with emergency and crisis numbers appears if you log or type a serious symptom.
- **To run subscriptions and AI limits:** your subscription record unlocks Premium, and a daily count per random ID enforces AI limits.
- **To improve PillPath:** app usage events, without health values, show which features are used and let us test changes. You can turn this off.
- **To respond to you:** we answer support emails, review creator applications and send waitlist launch news.
- **To protect PillPath and meet legal duties:** security, fraud prevention and complying with the law.

We don't use consumer health data for advertising, we don't sell it, and we don't use it to train AI models. We never use Apple Health data for marketing or data mining.

## 3. Where we get it (sources)

- **You:** what you type, select or photograph, and what you tell the coach.
- **Your iPhone:** Apple Health, if you allow access.
- **PillPath itself:** calculations the app makes on your iPhone, such as your protein range, and app usage events.
- **Our AI provider:** meal estimates and coach replies created from what you send.
- **Apple and RevenueCat:** your subscription status.
- **Our website:** forms you fill in.

## 4. Consumer health data we share, and with whom

We don't share consumer health data with third parties, and we have no affiliates [confirm]. We disclose it only to **processors**: service providers that handle it on our behalf, under contract, to provide PillPath to you.

| Category of processor | Company | Consumer health data it receives | Why |
|---|---|---|---|
| AI provider | Anthropic, PBC (Claude API) | The meal photo you analyze. Your coach message, recent chat turns, medication type, week number and recently logged side effects. No name, email or ID. | To create your meal estimate or coach reply |
| Cloud hosting | Cloudflare, Inc. | The AI requests above, in transit only and never stored. Website form entries, which are stored. | To run our API and website, and to store sign-ups |
| Product analytics | PostHog, Inc. | A random ID and app usage events, with no health values | To understand which features are used and to test improvements |
| Subscription management | RevenueCat, Inc., with Stripe, Inc. for web card payments | A random ID and your subscription record. Your email, for web purchases. | To provide and bill subscriptions |
| Email | [Email Provider] | Emails you send us | To answer you |

Anthropic deletes API inputs and outputs within 30 days by default. If its automated safety systems flag content under its Usage Policy, Anthropic may keep it longer (it says up to 2 years) for safety review. That's one reason we ask for your separate consent before AI features send anything (section 5).

We may also disclose consumer health data when the law requires it. Most of it is on your iPhone, not with us.

## 5. How we ask for your consent

We ask for two separate consents. Neither is pre-selected, and you can say no to either.

1. **Consent to collect.** We ask during setup, before the first health question and before PillPath stores any health information. [confirm: if you say no, PillPath can't save your logs, but you can still read the guides]
2. **Consent to send data to our AI provider.** We ask the first time you use meal analysis or the coach. If you say no, AI features stay off and everything else works.

**Withdrawing consent.** You can withdraw either consent anytime in PillPath under Settings > Privacy & Data > Health data consent or AI features. Analytics is off unless you turned it on; you can change it there, under Share usage analytics. Withdrawing stops future collection or sending. To erase what's already stored, use Delete all my data or ask us (section 6).

Here is exactly what the consent screens say.

### Consent 1 — Health data (consent to collect)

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

### Consent 2 — AI features (consent to share with our AI provider)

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

## 6. Your rights and how to use them

You have the right to:
- **Confirm and access.** Find out whether we collect, share or sell your consumer health data, and get a copy of it. You also have the right to a list of every third party and affiliate we've shared or sold it to, with a way to contact each one. We have none, but on request we'll list our processors (section 4) and how to reach them.
- **Delete.** Have your consumer health data deleted. We'll also tell our processors to delete it.
- **Withdraw consent.** Stop future collection and sharing of your consumer health data.

**How to use these rights**

- **For data on your iPhone** (most of your health data), use the app. It works instantly and without asking us:
  - Settings > Privacy & Data > Export my data gives you a copy.
  - Delete all my data erases it.
  - Health data consent and AI features let you withdraw consent.

  We can't access or delete this data for you, because we don't have it.
- **For data our processors hold** (subscription record, analytics events, website forms and emails), email privacy@[domain] with "Health data request" in the subject line. Say what you'd like us to do, and include your PillPath ID from Settings > Privacy & Data > Your PillPath ID, or the email address you used with us.

**What happens next**

- **Verifying it's you.** We'll check that the request is yours using your PillPath ID or email address. We won't ask for health information to verify you.
- **Timing.** We'll respond within 45 days of verifying your request. If we need more time, we'll tell you why within that period and take up to 45 more days.
- **Deletion.** We delete data within 30 days of verifying your request, and tell our processors to do the same. If any of it sits in a backup system, deleting it from the backup may take longer, but never more than 6 months.
- **Cost.** Requests are free.
- **No discrimination.** Using these rights won't change your price or your service.

## 7. Appeals

If we decline your request, in whole or in part, you can appeal. Email privacy@[domain] with "Appeal" in the subject line, or reply to our decision email, and tell us why you disagree.

We'll respond in writing within 45 days of receiving your appeal, telling you what we did or didn't do and why. If we deny your appeal, you can file a complaint with your state attorney general:

- **Washington:** https://www.atg.wa.gov/file-complaint [confirm link]
- **Nevada:** https://ag.nv.gov/Complaints/File_Complaint/ [confirm link]
- **Connecticut:** https://portal.ct.gov/ag [confirm link to the complaint form]

## 8. Things we never do

- **We don't sell consumer health data.** Under Washington law we would need your signed authorization first, and under Nevada and Connecticut law your consent. We don't ask for either, because we don't sell.
- **We don't use geofences.** PillPath doesn't collect your location, and we never draw virtual boundaries around health care facilities to identify you, track you, collect data from you or send you messages or ads.
- **We don't use consumer health data for targeted advertising.** PillPath has no advertising or attribution SDKs.

## 9. Additional information for Nevada and Connecticut residents

**Nevada**
- **No third-party tracking.** No third party can collect consumer health data about you over time and across different websites or online services through PillPath or our website.
- **Reviewing and changing your data.** Edit or delete any entry in the app, anytime. For data our processors hold, email privacy@[domain] to review it or ask for changes.
- **Your Nevada rights** are covered in sections 6 and 7:
  - confirm whether we collect, share or sell your consumer health data;
  - get a list of third parties we've shared it with or sold it to (none);
  - ask us to stop collecting or sharing it;
  - have it deleted.
- **Changes and effective date.** How we tell you about material changes is in section 10. The effective date is at the top of this policy.

**Connecticut**
- **Consent first.** We process consumer health data only with your consent, as described in section 5.
- **No sale.** We don't sell consumer health data.
- **No geofences.** We don't use geofences around mental health, reproductive or sexual health facilities, or any other location.
- **Controlled access.** Only people bound by a duty of confidentiality can access consumer health data we hold. Our processors are bound by contracts.
- **Your wider Connecticut rights** (access, correction, deletion, portability, opt-outs and appeals) are described in section 8 of our [Privacy Policy](https://[domain]/privacy).

## 10. Changes to this policy

If we make material changes, we'll tell you in the app, and by email if we have your address, before they take effect. We'll also update the date at the top of this page.

We won't collect new categories of consumer health data, or use or share it for new purposes, without first telling you and getting your consent.

## 11. Contact us

[Company Name]
[Company Address]
privacy@[domain]
