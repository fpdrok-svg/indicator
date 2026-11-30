# Verify round (1 Sonnet agent, independent re-check from scratch)

Method limit: WebSearch only, no page was opened (WebFetch blocked). "CONFIRMED" means a primary source or a source
independent of an accessibility vendor's marketing supports the claim at snippet level.

| # | Claim | Result | Correction / caveat | Source |
|---|---|---|---|---|
| 1 | 3,117 federal website-accessibility suits in 2025, +27% from 2,452 | CONFIRMED | Federal only; from keyword searches of Courthouse News data (Seyfarth) | https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/ |
| 2 | UsableNet counted 5,114 federal + state suits in 2025 | PARTLY | UsableNet says "more than 5,000"; 5,114 is a third-party sum of 3,195 federal + 1,919 state; 4,928 also quoted | https://info.usablenet.com/2025-year-end-report-on-web-accessibility-lawsuits |
| 3 | Shopify sites were 32.4% of H1-2025 suits (UsableNet) | PARTLY | Misattributed. Looks like EcomBack data: Shopify 653 of 2,014 | https://www.bestlawyers.com/article/the-rising-tide-of-ada-website-accessibility/8355 |
| 4 | 46% of 2025 federal cases hit repeat defendants | PARTLY | UsableNet says 45% (1,427 cases) across federal + state, not 46% federal | https://info.usablenet.com/2025-year-end-report-on-web-accessibility-lawsuits |
| 5 | Small-business settlements run $5k-$20k | UNCONFIRMED | Vendor blogs only; ranges go up to $30k | https://accessible.org/ada-website-compliance-lawsuit-settlement-amounts/ |
| 6 | Settlements require WCAG 2.1 AA in 12-18 months and reject overlays | PARTLY | WCAG 2.1 AA is standard; deadlines vary (90-180 days in one source, 12-18 months in another); no source says settlements bar overlays | https://accessible.org/ada-website-lawsuit-settlement-requirements/ |
| 7 | Accessible.org audit $1,250-$2,750, remediation $750-$4,500; Adashield $1,495 + $499/mo | PARTLY | Audit range confirmed (vendor page). Remediation is listed as $1,500-$3,500 (small site) and $3,500-$7,500 (medium), not $750-$4,500. Adashield not found | https://accessible.org/pricing/ |
| 8 | FTC final order, April 2025, accessiBe pays $1M | CONFIRMED | Final order 21-22 Apr 2025, 3-0 vote | https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million |
| 9 | PACER $0.10/page, waived at $30 or less per quarter | CONFIRMED | Also a $3 cap per document | https://pacer.uscourts.gov/help/faqs/pricing |
| 10 | CourtListener/RECAP alerts are free | PARTLY | Free users get 5 daily search alerts and 5 docket alerts; real-time needs a membership | https://free.law/2025/06/18/recap-search-alerts-for-pacer/ |
| 11 | Shopify collaborator access is free; non-Plus merchants cannot modify checkout | PARTLY | Partner Program and collaborator accounts are free; advanced checkout customization is Plus-only; details murky | https://help.shopify.com/en/partners/about |
| 12 | Cold-email benchmarks: Instantly 3.4% replies; Belkins 0.45%; median email-to-meeting 0.34%, top quartile 0.87% | PARTLY | Instantly 3.43% is a vendor platform average. Belkins 0.45% is real: replies per email sent on 7.5M net-new emails in 2025. No source found for 0.34% or 0.87% | https://belkins.io/blog/cold-email-response-rates |
| 13 | Title II dates moved to 26 Apr 2027 (50k+) and 26 Apr 2028 (smaller) | CONFIRMED | The analyst who said 2028 for large entities was wrong | https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web |
| 14 | California SB 690 signed 30 Sep 2026, ends private CIPA §638.51 suits from 1 Jan 2027 | PARTLY | Signing and the end of private §638.51 claims confirmed; covers website/app conduct, AG enforcement remains; effective date and retroactivity come from law-firm summaries, not the chaptered text | https://www.morganlewis.com/pubs/2026/10/california-eliminates-private-right-of-action-under-cipas-pen-register-and-trap-and-trace-provision |

**Trust least:** claim 12 (the 0.34% / 0.87% meeting rates have no source; Instantly's figure is a vendor average) and
claim 3 (the Shopify share is misattributed and rests on one first-half dataset).

## What the corrections change
- **Price case improves slightly.** At Accessible.org's published prices, an audit plus small-site remediation is
  $2,750-$6,250 ($1,250-$2,750 + $1,500-$3,500). A $3,500 bundle sits inside that range rather than above it.
- **Pool size is shakier.** The ~84 Shopify defendants a month rests on one first-half dataset (653 of 2,014) applied to
  the federal count. The first job of the validation is to count the real number.
- **Urgency is uncertain.** Remediation deadlines range from 90 days to 18 months depending on the source.
- **Funnel rates remain guesses.** The only independent cold-email figure is 0.45% replies per email sent.
- **The two kill decisions that rested on legal facts hold up:** Title II dates and SB 690.
