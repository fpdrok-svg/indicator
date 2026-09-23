# CLAUDE.md — rules for every Claude Code session on PillPath

PillPath is a native iPhone app (Swift 6 / SwiftUI, iOS 17+) for people on GLP-1 medications, with a Cloudflare Worker API and an Astro website. Start with [`HANDOFF.md`](HANDOFF.md). Build from the tickets in [`docs/08-build-plan.md`](docs/08-build-plan.md).

## Source of truth

- **[`docs/00-decisions.md`](docs/00-decisions.md) wins every conflict.** If two documents disagree, follow 00-decisions. If 00 is silent, follow the more specific document and tell the founder about the gap.
- **To change a decision:** edit 00-decisions first, then search `pillpath/` for the old value and update every mention in the same commit.
- **Scope:** v1.0 is exactly what `docs/01-product-spec.md` describes. Ideas go in `docs/backlog.md`, not into the build.

## Non-negotiable rules (00-decisions §11)

1. No dose calculation, suggestion, titration or missed-dose logic. Ever. Doses are free text the user types.
2. No diagnosis or treatment claims. PillPath is a general-wellness tracker plus education.
3. No health values in analytics events, logs, crash reports, URLs or RevenueCat attributes.
4. No ad or attribution SDKs, and no App Tracking Transparency prompt. The iOS app has exactly two packages: RevenueCat and PostHog.
5. No invented social proof: no fake reviews, testimonials, user counts or AI "customers".
6. Drug brand names never appear in App Store metadata. In content, use them nominatively only, with ®/™ on first use per screen.
7. The Anthropic API key lives only in the Worker's secrets. The app never calls Anthropic directly.
8. Red-flag symptoms always get the fixed escalation card (`prompts/redflag-rules.md`), never model-written text.
9. Every health claim cites its source and has dietitian sign-off (`docs/medical-review-log.md`) before it ships.
10. Photos never leave the device, except the single meal photo sent for analysis, which the Worker doesn't store.
11. No PHI outside the Clinic Edition lane (00 §13).
12. Marketing never sells weight loss (00 §12).
13. No dark patterns in onboarding or the paywall: no free-trial toggles, no decline-time discounts, no fake loaders, countdowns or user counts, no weight predictions (16 §7). Every number shown to a user is real.

## Privacy and consent in code

- **Consent order:**
  - Onboarding screen 2 comes before any health question (01 §2).
  - No analytics request happens before it is answered, and none at all unless the user chose "Share analytics".
  - No meal photo or coach message is sent before "Allow AI features" (01 §5.1, §8.3).
- **Analytics:** events go only through the typed `AnalyticsEvent` enum with allowlisted properties (07). There is no free-form `capture`, no autocapture and no session replay.
- **The Worker:**
  - never logs request bodies, photos, messages or user IDs (03 §10.2);
  - stores nothing except the opt-in feedback transcripts, which have no ID and are deleted after 90 days.
- **Secrets:**
  - `ios/Config/*.xcconfig` and the Worker's `.dev.vars` are git-ignored;
  - commit `Example.xcconfig` only;
  - public keys (RevenueCat public SDK key, PostHog project key) are fine in xcconfig.
- **Deletion:** "Delete all my data" must leave nothing on the device, and must call `/v1/privacy/delete` (03 §8.11).

## AI and models

- **Model IDs are never hard-coded** anywhere in the repo: not in code, docs, comments or commit messages. They live only in the Worker vars `PLATE_MODEL` and `COACH_MODEL`.
- **Load the `claude-api` skill** before writing any Anthropic API code. Use it for current model IDs and prices, structured outputs with image input, streaming, prompt caching and stop reasons.
- **Tiers:** start every feature on the largest (most capable) tier. Moving to a cheaper tier needs the eval to pass (04 §6) and the founder's decision, recorded in `prompts/evals/decisions.md`.
- **Prompts:** they live in `pillpath/prompts/` and are copied into `api/src/prompts/` at build time. To change a prompt or the red-flag rules:
  1. edit it and bump its version;
  2. run every eval;
  3. write `prompts/evals/results-<date>-<version>.md`;
  4. only then deploy.
- **Red-flag vectors:** `prompts/evals/redflag_vectors.json` must pass **70/70** in Swift, in TypeScript and in `python3 prompts/evals/redflag_reference.py`.

## Code conventions

**iOS**
- **Language and architecture:**
  - Swift 6 language mode with strict concurrency complete; warnings are errors in Release.
  - SwiftUI with `@Observable @MainActor` feature models.
  - One `AppEnvironment` of protocol-typed services, each with a live and a mock implementation (03 §2.6).
- **Domain logic:** pure functions in `Core/Domain`, with at least 95% coverage. Time is injected through `Clock`.
- **Strings:** every user-facing string goes in `Localizable.xcstrings` under the key given in 01. Legal and consent strings are copied word for word from `legal/in-app-disclosures.md`.
- **Prices:** always StoreKit's localized strings, never hard-coded.
- **Accessibility:** Dynamic Type up to AX5, VoiceOver labels, 44 pt targets, Reduce Motion (09 §5).
- **Mock mode:** `MockAIClient` plus `StoreKit/PillPath.storekit` let the app run without the Worker or any keys.

**Worker:** TypeScript strict, vitest with the Workers pool, and the routes and error codes exactly as in 03 §10.

**Website:** Astro on Cloudflare Pages; no trackers except cookieless Cloudflare Web Analytics; Turnstile on forms; WCAG 2.2 AA.

## Workflow

- **One ticket at a time,** in the order given in 08.
- **Before you tick a ticket:** demonstrate every acceptance criterion, with test output, a screenshot or a short note. Then tick the box in 08 and add the date and commit.
- **Commits:** small, one ticket each, with the ticket ID and spec section in the message, e.g. `A5: onboarding flow (01 §2)`.
- **Branches:** `main` is always releasable. Use one branch per ticket or milestone. Tag App Store builds `ios-v1.0.0-b<N>` (09 §10).
- **Before TestFlight or submission:** run the regression script (09 §4), the accessibility checklist (09 §5), the privacy proxy check (06 §7) and the submission checklist (09 §7).

## Ask the founder first

- Adding any dependency, SDK, service, data flow or network call.
- Anything that changes what data leaves the device, or where it goes.
- Prices, products, offerings, trial terms, offer codes or paywall copy.
- Medical content, red-flag rules, nutrition defaults or anything dose-adjacent.
- Changing an AI model tier or effort level.
- Spending money, creating accounts, or accepting terms on the founder's behalf.
- Anything App Review-sensitive you're unsure about (06 §2, 09 §8).

## Useful commands (once the projects exist)

```bash
python3 prompts/evals/redflag_reference.py                                    # must print 70/70 passed
xcodebuild test -project ios/PillPath.xcodeproj -scheme PillPath \
  -destination 'platform=iOS Simulator,name=iPhone 16'                         # unit + UI tests
(cd api && npm test && npx wrangler deploy --env staging)                      # Worker tests, staging deploy
(cd web && npm run build)                                                      # website build
python3 finance/model.py --all                                                 # financial model, all scenarios
```
