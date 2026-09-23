# 05 — Monetization: products, paywall, experiments, web checkout

Canonical products/prices/offerings: [00-decisions.md §5](00-decisions.md). Product behaviour of the paywall: [01 §3](01-product-spec.md). Implementation hooks: [03 §8.8](03-architecture.md).

---

## 1. App Store Connect setup (human + Claude, in this order)

1. **Agreements, Tax, and Banking:** sign the Paid Apps agreement, add bank and tax forms. IAP does not work until this is "Active".
2. **Small Business Program:** enroll (App Store Connect → Business → Small Business Program). It takes effect for the next fiscal period after approval; it cuts Apple's commission from 30% to 15%. If total proceeds pass **$1M in a calendar year**, the standard rate applies for the rest of that year — the finance model tracks it (15 §2.3; in Base the switch comes in October 2027, 15 §9).
3. **App record:** name, bundle ID `com.<org>.pillpath`, SKU `pillpath-ios-001`, primary language English (US).
4. **Subscription group** "PillPath Premium" and the five products in 00 §5, all at the same level. **Attach only the three standard products (annual, monthly, weekly) to v1.0.** Submit `annual.p29` and `annual.p39` on their own once v1.0 is approved, by Fri 6 Nov 2026, so they're approved before Black Friday (10 §3). Each product needs:
   - Reference name (e.g. "Premium Annual 49.99"), product ID, duration, US price tier matching the price; let Apple auto-equalize other storefronts (you'll only enable the US at launch).
   - Localized display name + description (from 10-app-store-listing.md).
   - Review screenshot of the paywall (required for first IAP review).
   - **Introductory offer:** 7-day free trial, new subscribers, on `annual`, `annual.p39`, `annual.p29`.
5. **Offer codes:** Apple allows at most 10 active offers per subscription, so create **one** offer on `annual`, reference name `CR-TRIAL14` ("14-day free trial, new subscribers"), and add **one custom code per creator** inside it (e.g. `SARAH`). App Store Connect reports redemptions per custom code. Custom codes expire after at most 6 months: diary the renewal. Keep a sheet mapping code → creator. The same offer also holds `WAITLIST`, used once in the launch email (11 §4).
6. **Win-back offers** (Apple, iOS 18+): on `annual`, first year $39.99 for subscribers lapsed ≥ 30 days. Keep the `winback` offering for iOS 17 users.
7. **App Store Server Notifications V2:** set the production and sandbox URLs to RevenueCat's (from the RevenueCat dashboard).
8. **In-App Purchase key (.p8):** create in Users and Access → Integrations → In-App Purchase; upload to RevenueCat.
9. **Sandbox testers:** create 3 (for trial, monthly, lapsed tests).
10. **Billing Grace Period:** turn it on for the subscription group (App Store Connect → Subscriptions → Billing Grace Period) at the longest duration offered. Subscribers keep access while Apple retries a failed payment, which recovers involuntary churn (16 §4.4).

## 2. RevenueCat setup

- Project "PillPath"; iOS app with the bundle ID; upload the IAP key; App Store Connect API key for price import (optional).
- Entitlement `premium` attached to all five products (and the web products).
- Offerings: `default`, `promo_bf`, `promo_ny`, `winback`, `web_default` exactly as in 00 §5, plus **`welcome`** in v1.1 (the `annual.p39` package, used only by the welcome-offer experiment, 16 §4.3). Package identifiers: `$rc_annual`, `$rc_monthly`, `$rc_weekly` (custom packages for promo annuals: `annual_p39`, `annual_p29`).
- **Web Billing** (Stripe): connect Stripe, create web products (annual $49.99 with 7-day trial, monthly $12.99), create a **Web Purchase Link** for `web_default`; put its URL in remote config `paywall.web_purchase_url`. Enable the customer portal link.
- Integrations: none that send data to ad platforms. (RevenueCat → PostHog integration **off**; the app sends its own purchase events to PostHog only for opted-in users.)
- Webhooks: none needed at launch.

## 3. Paywall variants

Both variants render from the same `PaywallModel` (offering, packages, eligibility, variant, storefront). All strings are in the String Catalog.

### Variant A — multi-page (default)
**Page 1 — "Your plan is ready"** (personalized, 16 §3.1)
- Header illustration (sunrise over a path).
- `Copy [pw.a.p1.title]` **Your {Wegovy® pill} plan for week {n} is ready**. Use the chosen medication, with ® / ™ on first use; for "Other", say "GLP-1".
- Chips from onboarding answers: the top concern · "{95–125} g protein" · "Pill {6:30} → eat {7:00}" (or "Shot day {Sunday}").
- Benefit rows (02 §5.12), with the top concern's row first: "Pill timer and 'you can eat now' alerts" · "Protein from a photo in seconds" · "Side-effect help, day or night" · "Progress reel and doctor-ready report"
- Creator line, only when `attr_creator` is set: `Copy [pw.creator]` "{Creator name} sent you: use code {CODE} for 14 days free →". It opens the offer-code sheet (§7).
- Primary: **Continue**

**Page 2 — "How your free week works"** (only if eligible for the intro offer; otherwise skip to page 3)
- `TrialTimeline`: Today — "Full access to everything" · Day 5 — "We'll remind you that your trial ends in 2 days" · Day 7 — "{$49.99}/year starts on {date}. Cancel anytime before then."
- `Copy [pw.due_today]` **Due today: $0.00** (trial-eligible only).
- If notifications aren't authorized: a plain button `Copy [pw.reminder.enable]` "Turn on the trial reminder" that asks for notification permission. It must be a button, never a toggle (16 §7).
- Caption: "Cancel anytime in Settings → [your name] → Subscriptions."
- Primary: **Continue**

**Page 3 — Plans**
- `PlanOptionCard` × 3, annual preselected:
  - Annual — **"{$49.99}/year"** · sub "7 days free · just {$4.17}/month" (experiment 3 tests "{$0.96}/week", 16 §6) · badge "Best value · Save {68}%". The savings figure is computed from the StoreKit prices (1 − annual ÷ (12 × monthly)) and must be exact. **The billed amount ($49.99/year) is always the most prominent price**; the per-period equivalent is smaller and secondary (Guideline 3.1.2; legal/in-app-disclosures)
  - Monthly — "{$12.99}/month"
  - Weekly — "{$5.99}/week"
- Primary CTA text depends on selection: annual & eligible → **Start my free week**; otherwise **Subscribe**.
- Under the CTA (caption): "Due today: $0.00" when trial-eligible, then the exact disclosure (§5).
- Social proof only as 16 §3.5 allows: the live App Store rating once it's ≥ 4.6 with ≥ 50 ratings, and the RD review line once true. Never a user count.
- Link row: Restore · Terms · Privacy · Have a code?
- US storefront only: text button **Subscribe on the web** (§6).

### Variant B — single page
Header + 4 benefit rows + plan cards + CTA + disclosure + links on one scrolling screen. Trial timeline shown as a single line under the annual card: "Free for 7 days, reminder on day 5, then {$49.99}/year."

### Promo offerings
When `promo_bf` or `promo_ny` is active, the annual card shows the promo product with a strikethrough of the regular price: "~~$49.99~~ **$29.99**/year · 7 days free" and a neutral line "Black Friday price, ends Mon Nov 30" (real end date only — no fake countdown timers). **Promo annuals renew at their own price** ($29.99 or $39.99 every year for as long as the subscription continues). That price lock is intentional and is the offer: the card adds `Copy [pw.promo.lock]` "Your price stays {$29.99}/year while you're subscribed." The disclosure text (§5) uses the promo price.

## 4. Trial eligibility and copy rules

- Before rendering, check intro-offer eligibility for the annual product(s). If ineligible (they've had a trial in this subscription group), hide the trial page and all "free" wording; CTA becomes **Subscribe**; annual line becomes "{$49.99}/year ({$0.96}/week)".
- Prices always come from StoreKit's localized price strings (never hard-coded), so tax-inclusive storefronts display correctly.

## 5. Required disclosure text (paywall, verbatim with values filled in)

Eligible annual selected:
> 7 days free, then {$49.99} per year. Your subscription renews automatically each year until you cancel. Cancel anytime in Settings at least 24 hours before the trial or current period ends to avoid being charged. Payment is charged to your Apple Account.

Monthly / weekly selected:
> {$12.99} per month. Renews automatically each month until you cancel. Cancel anytime in Settings at least 24 hours before the end of the current period. Payment is charged to your Apple Account.

Always followed by links: Terms of Service · Privacy Policy. (Apple's standard EULA can be used instead of custom Terms — decide per legal/terms-of-service.md.)

## 6. Web checkout (US only)

- Visible only when `Storefront.current?.countryCode == "USA"` **and** remote config `paywall.show_web_link == true`.
- Label: `Copy [pw.web.link]` "Subscribe on the web" · sub-caption "Pay with card or Apple Pay in your browser."
- Tap → build `web_purchase_url?app_user_id=<RevenueCat app user ID>` → open in the **system browser** (not an in-app web view; RevenueCat and Apple's guidelines require the purchase to finish in a browser).
- **Apple Pay is the default payment method** on the web checkout page. It's the single biggest lever for web conversion (Adapty 2026; 16 §3.4). Keep in-app purchase as the primary button, because it converts about 45% better.
- On return to the app: refresh customer info; if `premium` is active → success sheet.
- Prices on web equal App Store prices (no discount claims about the web). Rationale for us: Apple currently takes 0% on US link-outs and Stripe pays out in days (cash flow, 15 §6.2). Treat the 0% as temporary.
- Web subscribers manage/cancel via the RevenueCat customer portal link (Settings → Subscription → "Manage on the web").

## 7. Offer codes and creator links

- In-app "Have a code?" (welcome screen, paywall, Settings) → Apple's offer-code redemption sheet (`AppStore.presentOfferCodeRedeemSheet`). If the sheet rejects a valid custom code (a reported iOS 26 issue), fall back to opening `https://apps.apple.com/redeem?ctx=offercodes&id=<APP_ID>&code=<CODE>`. When `features.clinic_enabled` is true, the link first asks "Clinic code or offer code?" (14 §1.2).
- Creator content links to `https://<domain>/r/<CODE>` (03 §7) which redirects to the App Store campaign link. The creator also shares the direct redemption URL `https://apps.apple.com/redeem?ctx=offercodes&id=<APP_ID>&code=<CODE>` for people who already installed.
- After redemption, set subscriber attribute `attr_creator = <CODE>` if it was empty.

## 8. Experiments

**Assignment:** on device, deterministic hash of `experiment_id + RevenueCat app user ID` → bucket 0–99 → variant by `allocation` (03 §6). Stored locally; set as RevenueCat subscriber attribute `pw_variant = "<experiment_id>:<variant>"`.

**Measurement (works without analytics consent):**
- Denominator: installs per variant ≈ equal by construction; confirm with the opted-in `paywall_viewed` events.
- Numerator: trial starts and paid conversions per `pw_variant`, pulled from RevenueCat (customer lists export / API filtered by subscriber attribute).
- Primary metric: **paid conversions per install at day 14** (trial converts on day 7). Guardrail: refund rate, day-30 retention.

**Experiment queue:** the ordered roadmap, with arms, start dates and the sample each arm needs, is in **16 §6**. Summary:
1. layout A vs B (launch);
2. trial length 7 vs 3 days;
3. per-period display, monthly vs weekly equivalent;
4. annual price $49.99 vs $59.99 (`annual.p59`);
5. plan set with a weekly plan that has a 3-day trial;
6. a commitment step;
7. the value demo (a sample plate);
8. the welcome offer (v1.1, 50% holdout);
9. onboarding length.

**Sample size:** at a ~10% baseline, detecting a 20% relative lift needs about **3,800 paywall views per arm**; a 10% lift needs about **15,000 per arm**. Run big-swing tests first, while traffic is low.

**Decision rule:** ship the winner only if it beats control on the primary metric by at least the effect size the test was designed for, with 95% confidence, and the guardrails are no worse by more than 10%. Otherwise keep control. Log every result in `docs/experiments-log.md` (create on first test).

## 9. RevenueCat subscriber attributes (no health data)

| Attribute | Value |
|---|---|
| `attr_source` | onboarding "how did you find us" key (`tiktok`, `instagram`, `reddit`, …) |
| `attr_creator` | creator code/name (from onboarding or offer code) |
| `pw_variant` | `pw_layout_v1:A` etc. |
| `onboarding_completed_at` | ISO date |
| `app_version` | e.g. `1.0.0 (12)` |
Never set medication, symptoms, weights or any health value as an attribute.

## 10. Lifecycle messaging tied to billing (all local notifications, 01 §7)

- Trial reminder **48 hours before the trial ends** (day 5), with the date and price (01 §7). It matches the paywall timeline.
- "Your first week" recap card on trial day 5–6, with real counts only (01 §4.12).
- v1.1: a monthly → annual upgrade prompt, shown once after a monthly subscriber's 2nd renewal (16 §4.4). The welcome-offer experiment for non-converters is shown once per install, never at the moment of decline (16 §4.3).
- Billing-issue banner on Today when RevenueCat reports a billing problem in grace period.
- Lapsed ≥ 14 days: next launch shows the `winback` offering.
- No manipulative patterns: no fake urgency, no pre-checked upsells, no hidden cancel paths (FTC and state auto-renewal laws; Apple Guideline 3.1.2).

## 11. Reporting (weekly)

From RevenueCat: new trials, trial→paid %, new paid by plan, MRR, active subscribers, churn by plan, refunds, revenue by `attr_source` and `attr_creator`, revenue by `pw_variant`. These feed the Actuals sheet of the financial model (15 §10).
