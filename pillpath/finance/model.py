"""PillPath 12-month financial model — reference implementation.

Mirrors the formulas in PillPath_Financial_Model.xlsx so the two can be checked against each other.
Run:  python3 pillpath/finance/model.py            -> prints plan tables for the Base scenario
      python3 pillpath/finance/model.py --all      -> Bear / Base / Bull summary + AI-tier sensitivity
Months are calendar months: M1 = Oct 2026 (launch 20 Oct) ... M12 = Sep 2027.
"""
from __future__ import annotations

import datetime as dt
import sys
from dataclasses import dataclass, field

M = 12
MONTHS = ["Oct-26", "Nov-26", "Dec-26", "Jan-27", "Feb-27", "Mar-27",
          "Apr-27", "May-27", "Jun-27", "Jul-27", "Aug-27", "Sep-27"]
DAYS = [31, 30, 31, 31, 28, 31, 30, 31, 30, 31, 31, 30]
CAL_YEAR = [2026, 2026, 2026] + [2027] * 9

# ---------------------------------------------------------------- scenario inputs (Bear, Base, Bull)
SCEN = {
    "conv":               (0.06, 0.09, 0.11),   # install -> payer (hard paywall; RevenueCat 2026 median 10.7%)
    "refund":             (0.07, 0.05, 0.04),
    "web_share":          (0.10, 0.20, 0.25),   # share of app revenue through US web checkout
    "retention_mult":     (0.85, 1.00, 1.10),   # applied to monthly/weekly curves after month 0
    "installs_per_1k_creator": (1.2, 2.0, 2.8),
    "reach_mult":         (0.70, 1.00, 1.30),   # views per creator video and per brand post
    "installs_per_1k_brand": (0.6, 1.0, 1.4),
    "community_mult":     (0.60, 1.00, 1.30),   # community + organic installs
    "paid_budget_mult":   (0.50, 1.00, 1.30),
    "paid_cpi":           (2.60, 2.00, 1.70),
    "clinic_mult":        (0.50, 1.00, 1.40),
    "clinic_churn":       (0.03, 0.03, 0.02),
}

# ---------------------------------------------------------------- constant inputs
PRICE_ANNUAL, PRICE_MONTHLY, PRICE_WEEKLY = 49.99, 12.99, 5.99
MIX = (0.50, 0.35, 0.15)                       # annual, monthly, weekly share of new payers
TRIAL_CONV = 0.35                              # trial -> paid (annual plan), used for trial-user AI cost
TRIAL_DAYS = 7
APPLE_SBP, APPLE_STD, SBP_THRESHOLD = 0.15, 0.30, 1_000_000
STRIPE_FEE = 0.035
RC_FEE, RC_FREE_MTR = 0.01, 2_500
MON_SURV = (1, .52, .37, .29, .24, .20, .17, .15, .13, .11, .10, .09)
WEEKLY_CHARGES = (2.6, 1.1, 0.65, 0.45, 0.32, 0.25, 0.20, 0.16, 0.13, 0.11, 0.10, 0.08)

# promos: share of annual purchases at the promo price, promo price, conversion uplift (relative)
PROMO_SHARE = (0, 0.25, 0.20, 0.35, 0, 0, 0, 0, 0, 0, 0, 0)
PROMO_PRICE = (49.99, 29.99, 39.99, 39.99, 49.99, 49.99, 49.99, 49.99, 49.99, 49.99, 49.99, 49.99)
PROMO_UPLIFT = (0, 0.05, 0.03, 0.08, 0, 0, 0, 0, 0, 0, 0, 0)

# acquisition vectors (Base; scenario multipliers applied)
LIVE_FRACTION = (12 / 31, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)   # app live from 20 Oct (brand/community/organic only)
# creators post only after launch (docs/13 §1.2), so creator installs are not scaled by LIVE_FRACTION
ACTIVE_CREATORS = (3, 10, 22, 36, 40, 40, 40, 40, 40, 40, 40, 40)
VIDEOS_PER_CREATOR = (3, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6)
VIEWS_PER_VIDEO = (10000, 25000, 38000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000)
CREATOR_BASE_FEE, CREATOR_BONUS_PER_1K, CREATOR_BONUS_FLOOR, CREATOR_BONUS_CAP = 20.0, 1.0, 5000, 250.0
RETAINER_UPLIFT = (0, 0, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10)  # top creators on retainers from Dec (docs/13 §5)
CREATOR_WEB_COMMISSION = 0.25     # 25% of web payments from creator-attributed subscribers (docs/13 §5.1)
G2_FLOOR_PER_1K = 3.0             # Gate 2 (Wed 11 Nov): first-year revenue per 1,000 creator views must reach $3
CREATORS_IF_G2_FAILS = 10         # if it doesn't, creators are held at the November level from December (docs/11 §3)
BRAND_POSTS_PER_DAY = 9
BRAND_VIEWS_PER_POST = (2000, 6000, 10000, 16000, 17000, 18000, 18000, 18000, 18000, 18000, 18000, 18000)
COMMUNITY = (300, 1500, 2000, 3000, 3000, 3000, 3000, 3000, 3000, 3000, 3000, 3000)
ORGANIC = (150, 500, 1000, 2000, 3000, 4000, 4500, 5000, 6000, 6500, 7000, 8000)
PAID_BUDGET = (0, 0, 0, 6000, 10000, 12000, 14000, 16000, 18000, 20000, 22000, 24000)

# clinic edition
NEW_CLINICS = (0, 0, 0, 0, 3, 5, 7, 9, 10, 12, 12, 14)   # paying clinics; pilots start in Jan (free 30 days)
CLINIC_PRICE = 399.0
PATIENTS_PER_CLINIC = 60          # linked patients (for AI usage)
NEW_PATIENT_INSTALLS_PER_CLINIC = 25
DEMOS_PER_CLINIC = 3
SETTER_FEE_PER_DEMO = 75.0

# AI usage and cost (tier: 1 smallest, 2 mid, 3 largest)
AI_TIER = 3
COST_PER_PHOTO = (0.0036, 0.0072, 0.018)
COST_PER_MESSAGE = (0.004, 0.008, 0.02)
PHOTOS_PER_USER_DAY, MESSAGES_PER_USER_DAY = 1.2, 0.5

# analytics
EVENTS_PER_USER_MONTH, ANALYTICS_OPT_IN, POSTHOG_FREE_EVENTS, POSTHOG_PER_EVENT = 300, 0.6, 1_000_000, 0.00005

# people and tools
# (a) scheduled monthly costs
SCHEDULED = {
    "Claude plan (Pro)": (20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20),
    "Apple Developer Program": (99, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 99),
    "Domain": (10.46, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    "Cloudflare Workers paid plan": (0, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5),
    "Transactional email (Resend)": (0, 0, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20),
    "Bookkeeping software": (0, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30),
    "Accountant / tax filing": (0, 0, 0, 0, 0, 0, 1500, 0, 0, 0, 0, 0),
}
# (b) recurring costs that switch on (and stay on) once the best prior month's revenue reaches the trigger
TRIGGERED = {  # name: (monthly cost, revenue trigger)
    "Claude plan upgrade to Max 5x (+$80)": (80, 2_000),
    "Claude plan upgrade to Max 20x (+$100 more)": (100, 10_000),
    "Content assistant #1": (400, 5_000),
    "Registered dietitian reviewer": (300, 10_000),
    "Creator manager (base)": (1_000, 20_000),
    "Content assistant #2": (400, 40_000),
    "Support assistant": (600, 50_000),
    "Creator platform (SideShift)": (299, 50_000),
    "Business insurance (cyber/E&O)": (150, 50_000),
    "Clinic Edition HIPAA-ready stack": (700, 50_000),
    "Cold-email stack (clinics)": (105, 50_000),
    "Growth marketer (part-time)": (3_000, 120_000),
}
# (c) one-time costs paid in the first month the trigger is reached
ONE_TIME = {  # name: (amount, revenue trigger)
    "LLC formation + registered agent": (150, 1_000),
    "Legal review (health-tech lawyer)": (750, 5_000),
    "Trademark application": (350, 20_000),
    "Designer (icon/illustration refresh)": (300, 20_000),
}
PAID_TRIGGER = 40_000              # paid ads start once a prior month's revenue reaches this...
                                   # ...and only if a paid install's net first-year revenue exceeds its CPI
PAID_CASH_SHARE = 0.5              # ...and never more than half of last month's closing cash (Apple pays in arrears)
CREATOR_MANAGER_BONUS_PER_INSTALL = 0.03
CONTINGENCY_OF_REVENUE = 0.02

# cash timing
START_CASH = 200.0
# Apple pays ~33 days after each Apple fiscal month ends. Fiscal months run Sunday-Saturday in a 5-4-4 week
# pattern; FY2027 runs Sun 27 Sep 2026 - Sat 25 Sep 2027 (52 weeks). Confirm in App Store Connect > Payments.
APPLE_FISCAL_MONTH_ENDS = [dt.date(2026, 10, 31), dt.date(2026, 11, 28), dt.date(2026, 12, 26),
                           dt.date(2027, 1, 30), dt.date(2027, 2, 27), dt.date(2027, 3, 27),
                           dt.date(2027, 5, 1), dt.date(2027, 5, 29), dt.date(2027, 6, 26),
                           dt.date(2027, 7, 31), dt.date(2027, 8, 28), dt.date(2027, 9, 25),
                           dt.date(2027, 10, 30)]
APPLE_PAY_LAG_DAYS = 33
CREATOR_UPFRONT = (60 / 225, 0.0, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20)  # M1: the 3 seeds' first videos prepaid ($60); M2 fully deferred; from M3 20% upfront; rest two months later
TAX_RESERVE_RATE = 0.25


def month_start(t: int) -> dt.date:
    return dt.date(CAL_YEAR[t], (10 + t - 1) % 12 + 1, 1)


def apple_payout_matrix(lag_days: int = APPLE_PAY_LAG_DAYS) -> list[list[float]]:
    """P[u][t] = share of calendar month t's Apple proceeds paid in calendar month u (u = 12: after Sep 2027).

    Sales are spread evenly over the days of each month; each day is paid lag_days after the end
    of the Apple fiscal month that contains it."""
    P = [[0.0] * M for _ in range(M + 1)]
    for t in range(M):
        d0 = month_start(t)
        days = DAYS[t]
        for i in range(days):
            day = d0 + dt.timedelta(days=i)
            fm_end = next(e for e in APPLE_FISCAL_MONTH_ENDS if e >= day)
            pay = fm_end + dt.timedelta(days=lag_days)
            u = (pay.year - 2026) * 12 + pay.month - 10
            P[min(u, M)][t] += 1 / days
    return P


APPLE_PAYOUT = apple_payout_matrix()
# creator balances for videos posted in an Apple fiscal month are paid the day after Apple pays that month
# (docs/13 §6.2; the Nov 2026 period is paid Mon 4 Jan 2027), so they follow the same calendar one day later
CREATOR_PAYOUT = apple_payout_matrix(APPLE_PAY_LAG_DAYS + 1)


@dataclass
class Result:
    rows: dict = field(default_factory=dict)

    def __getitem__(self, k):
        return self.rows[k]


def gate2_passes(s: dict) -> bool:
    """Scale the creator program past November only if revenue per 1,000 creator views clears the Gate 2 floor."""
    return first_year_revenue_per_payer_s(s) * s["conv"] * s["installs_per_1k_creator"] >= G2_FLOOR_PER_1K


def paid_is_profitable(s: dict) -> bool:
    """Paid ads run only if a paid install's net first-year revenue beats its CPI."""
    net_rpi = first_year_revenue_per_payer_s(s) * s["conv"] * (1 - blended_fee_rate(s))
    return net_rpi > s["paid_cpi"]


def blended_fee_rate(s: dict) -> float:
    return (1 - s["web_share"]) * APPLE_SBP + s["web_share"] * STRIPE_FEE + RC_FEE


def first_year_revenue_per_payer_s(s: dict) -> float:
    surv = [1.0] + [min(1.0, x * s["retention_mult"]) for x in MON_SURV[1:]]
    wch = [WEEKLY_CHARGES[0]] + [x * s["retention_mult"] for x in WEEKLY_CHARGES[1:]]
    return (MIX[0] * PRICE_ANNUAL + MIX[1] * PRICE_MONTHLY * sum(surv) + MIX[2] * PRICE_WEEKLY * sum(wch)) * (1 - s["refund"])


def run(scenario: int = 2, ai_tier: int = AI_TIER, install_mult: float = 1.0, conv_override: float | None = None) -> Result:
    s = {k: v[scenario - 1] for k, v in SCEN.items()}
    if conv_override is not None:
        s["conv"] = conv_override
    r = Result()
    R = r.rows
    paid_ok = paid_is_profitable(s)
    g2_ok = gate2_passes(s)
    surv = [1.0] + [min(1.0, x * s["retention_mult"]) for x in MON_SURV[1:]]
    wch = [WEEKLY_CHARGES[0]] + [x * s["retention_mult"] for x in WEEKLY_CHARGES[1:]]

    keys = ("videos creator_views creator_installs creator_cost brand_installs community organic paid_spend paid_installs "
            "consumer_installs new_clinics active_clinics clinic_patient_installs total_installs new_payers ann mon wk "
            "active_payers rev_ann rev_mon rev_wk app_gross refunds app_net web_rev iap_rev clinic_rev revenue apple_rate "
            "apple_fee proceeds stripe_fee rc_fee net_revenue ai_cost posthog cogs gross_profit creator_mgr_bonus setter "
            "acquisition scheduled triggered one_time contingency opex ebitda cum_rev cum_ebitda cash_in cash_out "
            "closing_cash tax_reserve cum_cash_in creators_paid apple_payout creator_share creator_commission "
            "apple_receivable creator_payable").split()
    for k in keys:
        R[k] = [0.0] * M
    cum_cy = {2026: 0.0, 2027: 0.0}
    cash, cum_eb, reserved, cum_in = START_CASH, 0.0, 0.0, 0.0
    started = {name: False for name in TRIGGERED}
    paid_once = {name: False for name in ONE_TIME}
    for t in range(M):
        best_prior = max(R["revenue"][:t]) if t else 0.0
        # acquisition
        vpv = VIEWS_PER_VIDEO[t] * s["reach_mult"]
        creators = ACTIVE_CREATORS[t] if (g2_ok or t < 2) else min(ACTIVE_CREATORS[t], CREATORS_IF_G2_FAILS)
        R["videos"][t] = creators * VIDEOS_PER_CREATOR[t]
        R["creator_views"][t] = R["videos"][t] * vpv
        R["creator_installs"][t] = R["creator_views"][t] / 1000 * s["installs_per_1k_creator"] * install_mult
        bonus = min(CREATOR_BONUS_CAP, max(0.0, vpv - CREATOR_BONUS_FLOOR) / 1000 * CREATOR_BONUS_PER_1K)
        R["creator_cost"][t] = R["videos"][t] * (CREATOR_BASE_FEE + bonus) * (1 + RETAINER_UPLIFT[t])
        brand_views = BRAND_POSTS_PER_DAY * DAYS[t] * BRAND_VIEWS_PER_POST[t] * s["reach_mult"]
        R["brand_installs"][t] = brand_views / 1000 * s["installs_per_1k_brand"] * LIVE_FRACTION[t] * install_mult
        R["community"][t] = COMMUNITY[t] * s["community_mult"] * install_mult
        R["organic"][t] = ORGANIC[t] * s["community_mult"] * install_mult
        paid_on = paid_ok and best_prior >= PAID_TRIGGER
        R["paid_spend"][t] = min(PAID_BUDGET[t] * s["paid_budget_mult"] * (1 if paid_on else 0), PAID_CASH_SHARE * cash)
        R["paid_installs"][t] = R["paid_spend"][t] / s["paid_cpi"] * install_mult
        R["consumer_installs"][t] = (R["creator_installs"][t] + R["brand_installs"][t] + R["community"][t]
                                     + R["organic"][t] + R["paid_installs"][t])
        # clinics (only once the HIPAA-ready stack is on)
        stack_on = best_prior >= TRIGGERED["Clinic Edition HIPAA-ready stack"][1]
        R["new_clinics"][t] = NEW_CLINICS[t] * s["clinic_mult"] * (1 if stack_on else 0)
        prev_clin = R["active_clinics"][t - 1] if t else 0.0
        R["active_clinics"][t] = prev_clin * (1 - s["clinic_churn"]) + R["new_clinics"][t]
        R["clinic_patient_installs"][t] = prev_clin * NEW_PATIENT_INSTALLS_PER_CLINIC
        R["total_installs"][t] = R["consumer_installs"][t] + R["clinic_patient_installs"][t]
        # cohorts
        conv = s["conv"] * (1 + PROMO_UPLIFT[t])
        R["new_payers"][t] = R["consumer_installs"][t] * conv
        R["ann"][t], R["mon"][t], R["wk"][t] = (R["new_payers"][t] * m for m in MIX)
        ann_price = PRICE_ANNUAL * (1 - PROMO_SHARE[t]) + PROMO_PRICE[t] * PROMO_SHARE[t]
        R["rev_ann"][t] = R["ann"][t] * ann_price
        R["rev_mon"][t] = sum(R["mon"][c] * surv[t - c] * PRICE_MONTHLY for c in range(t + 1))
        R["rev_wk"][t] = sum(R["wk"][c] * wch[t - c] * PRICE_WEEKLY for c in range(t + 1))
        R["active_payers"][t] = (sum(R["ann"][:t + 1]) + sum(R["mon"][c] * surv[t - c] for c in range(t + 1))
                                 + sum(R["wk"][c] * min(1.0, wch[t - c] / 4.33) for c in range(t + 1)))
        trial_user_months = R["ann"][t] / TRIAL_CONV * TRIAL_DAYS / DAYS[t]
        # revenue
        R["app_gross"][t] = R["rev_ann"][t] + R["rev_mon"][t] + R["rev_wk"][t]
        R["refunds"][t] = R["app_gross"][t] * s["refund"]
        R["app_net"][t] = R["app_gross"][t] - R["refunds"][t]
        R["web_rev"][t] = R["app_net"][t] * s["web_share"]
        R["iap_rev"][t] = R["app_net"][t] - R["web_rev"][t]
        R["creator_share"][t] = R["creator_installs"][t] / R["consumer_installs"][t] if R["consumer_installs"][t] else 0.0
        R["creator_commission"][t] = R["web_rev"][t] * R["creator_share"][t] * CREATOR_WEB_COMMISSION
        R["clinic_rev"][t] = R["active_clinics"][t] * CLINIC_PRICE
        R["revenue"][t] = R["app_net"][t] + R["clinic_rev"][t]
        y = CAL_YEAR[t]
        rate = APPLE_STD if cum_cy[y] >= SBP_THRESHOLD else APPLE_SBP
        R["apple_rate"][t] = rate
        R["apple_fee"][t] = R["iap_rev"][t] * rate
        R["proceeds"][t] = R["iap_rev"][t] - R["apple_fee"][t]
        cum_cy[y] += R["proceeds"][t]
        R["stripe_fee"][t] = (R["web_rev"][t] + R["clinic_rev"][t]) * STRIPE_FEE
        R["rc_fee"][t] = R["app_gross"][t] * RC_FEE if R["app_gross"][t] >= RC_FREE_MTR else 0.0
        R["net_revenue"][t] = R["revenue"][t] - R["apple_fee"][t] - R["stripe_fee"][t] - R["rc_fee"][t]
        # cost of revenue
        users = R["active_payers"][t] + trial_user_months + R["active_clinics"][t] * PATIENTS_PER_CLINIC
        R["ai_cost"][t] = users * DAYS[t] * (PHOTOS_PER_USER_DAY * COST_PER_PHOTO[ai_tier - 1]
                                             + MESSAGES_PER_USER_DAY * COST_PER_MESSAGE[ai_tier - 1])
        events = (R["active_payers"][t] + R["active_clinics"][t] * PATIENTS_PER_CLINIC) * EVENTS_PER_USER_MONTH * ANALYTICS_OPT_IN
        R["posthog"][t] = max(0.0, events - POSTHOG_FREE_EVENTS) * POSTHOG_PER_EVENT
        R["cogs"][t] = R["ai_cost"][t] + R["posthog"][t]
        R["gross_profit"][t] = R["net_revenue"][t] - R["cogs"][t]
        # operating costs
        R["scheduled"][t] = sum(v[t] for v in SCHEDULED.values())
        trig = 0.0
        for name, (cost, thr) in TRIGGERED.items():
            if best_prior >= thr:
                started[name] = True
            if started[name]:
                trig += cost
        R["triggered"][t] = trig
        once = 0.0
        for name, (amt, thr) in ONE_TIME.items():
            if not paid_once[name] and best_prior >= thr:
                paid_once[name] = True
                once += amt
        R["one_time"][t] = once
        mgr_on = started["Creator manager (base)"]
        R["creator_mgr_bonus"][t] = R["creator_installs"][t] * CREATOR_MANAGER_BONUS_PER_INSTALL if mgr_on else 0.0
        R["setter"][t] = R["new_clinics"][t] * DEMOS_PER_CLINIC * SETTER_FEE_PER_DEMO
        R["acquisition"][t] = (R["creator_cost"][t] + R["creator_commission"][t] + R["paid_spend"][t]
                               + R["creator_mgr_bonus"][t] + R["setter"][t])
        R["contingency"][t] = R["revenue"][t] * CONTINGENCY_OF_REVENUE
        R["opex"][t] = R["acquisition"][t] + R["scheduled"][t] + R["triggered"][t] + R["one_time"][t] + R["contingency"][t]
        R["ebitda"][t] = R["gross_profit"][t] - R["opex"][t]
        # cash
        R["apple_payout"][t] = sum(R["proceeds"][x] * APPLE_PAYOUT[t][x] for x in range(t + 1))
        web_in = R["web_rev"][t] + R["clinic_rev"][t] - R["stripe_fee"][t]
        R["creators_paid"][t] = (R["creator_cost"][t] * CREATOR_UPFRONT[t]
                                 + sum(R["creator_cost"][x] * (1 - CREATOR_UPFRONT[x]) * CREATOR_PAYOUT[t][x] for x in range(t + 1))
                                 + R["creator_commission"][t])   # commission is paid weekly from web cash
        out = (R["creators_paid"][t] + R["paid_spend"][t] + R["creator_mgr_bonus"][t] + R["setter"][t]
               + R["scheduled"][t] + R["triggered"][t] + R["one_time"][t] + R["contingency"][t] + R["cogs"][t] + R["rc_fee"][t])
        cin = R["apple_payout"][t] + web_in
        cash += cin - out
        cum_eb += R["ebitda"][t]
        cum_in += cin
        reserved = max(reserved, TAX_RESERVE_RATE * max(0.0, cum_eb))
        R["cash_in"][t], R["cash_out"][t], R["closing_cash"][t] = cin, out, cash
        R["tax_reserve"][t], R["cum_ebitda"][t], R["cum_cash_in"][t] = reserved, cum_eb, cum_in
        R["cum_rev"][t] = (R["cum_rev"][t - 1] if t else 0.0) + R["revenue"][t]
        R["apple_receivable"][t] = sum(R["proceeds"][:t + 1]) - sum(R["apple_payout"][:t + 1])
        R["creator_payable"][t] = (sum(R["creator_cost"][:t + 1]) + sum(R["creator_commission"][:t + 1])
                                   - sum(R["creators_paid"][:t + 1]))
    return r


def first_year_revenue_per_payer(scenario: int = 2) -> float:
    return first_year_revenue_per_payer_s({k: v[scenario - 1] for k, v in SCEN.items()})


def money(x):
    return f"${x:,.0f}"


def summary(r: Result) -> str:
    cross = next((MONTHS[t] for t in range(M) if r["cum_rev"][t] >= 1_000_000), "not in 12 months")
    return (f"installs {sum(r['total_installs']):,.0f} | 12-mo revenue {money(r['cum_rev'][-1])} | month-12 revenue {money(r['revenue'][-1])} | "
            f"12-mo EBITDA {money(r['cum_ebitda'][-1])} | min cash {money(min(r['closing_cash']))} | end cash {money(r['closing_cash'][-1])} | "
            f"$1M crossed: {cross}")


if __name__ == "__main__":
    base = run(2)
    print("Base:", summary(base))
    print(f"First-year revenue per payer (base, net of refunds): ${first_year_revenue_per_payer(2):.2f}; RPI ${first_year_revenue_per_payer(2) * SCEN['conv'][1]:.2f}")
    if "--all" in sys.argv:
        for i, name in ((1, "Bear"), (3, "Bull")):
            print(f"{name}:", summary(run(i)))
        for tier, name in ((1, "smallest"), (2, "mid"), (3, "largest")):
            print(f"AI tier {name}:", summary(run(2, ai_tier=tier)))
    print()
    hdr = "| Row | " + " | ".join(MONTHS) + " | Total |"
    print(hdr)
    print("|" + "---|" * (M + 2))
    for key in ("total_installs", "new_payers", "active_payers", "revenue", "net_revenue", "ebitda", "cum_rev", "closing_cash"):
        vals = base[key]
        tot = "" if key in ("active_payers", "cum_rev", "closing_cash") else f"{sum(vals):,.0f}"
        print(f"| {key} | " + " | ".join(f"{v:,.0f}" for v in vals) + f" | {tot} |")
