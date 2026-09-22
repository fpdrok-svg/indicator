"""Final 12-month model for the GLP-1 pill-companion app + Clinic Edition.

Assumptions (sources in the report):
- Hard paywall install->paid 9% (RevenueCat 2026 hard-paywall median 10.7%).
- Plan mix 50% annual $49.99 (7-day trial) / 35% monthly $12.99 / 15% weekly $5.99.
- First-year revenue per payer ~$43.5 (RevenueCat NA top quartile "$44+").
- Refunds 5%. Apple Small Business Program 15%; 20% of revenue via US web checkout (Stripe ~3.5%).
- Creator-driven installs cost $0.625 each (2 installs per 1,000 views at $1.25 per 1,000 views).
- Paid installs (Apple Search Ads / Meta) cost $2.00 each, bought only while payback < 60 days.
- Clinic Edition $399/month per clinic, 3% monthly churn.
"""

M = 12
MONTH_LABEL = ["M1 Sep23-Oct22", "M2 Oct23-Nov22", "M3 Nov23-Dec22", "M4 Dec23-Jan22", "M5 Jan23-Feb22",
               "M6 Feb23-Mar22", "M7 Mar23-Apr22", "M8 Apr23-May22", "M9 May23-Jun22", "M10 Jun23-Jul22",
               "M11 Jul23-Aug22", "M12 Aug23-Sep22"]

# install sources per month
FOUNDER = [800, 2000, 3000, 5000, 5000, 5000, 5000, 5500, 5500, 6000, 6000, 6000]
COMMUNITY = [500, 1500, 2000, 3000, 3000, 3000, 3000, 3000, 3000, 3000, 3000, 3000]
ORGANIC = [200, 500, 1000, 2000, 3000, 4000, 4500, 5000, 6000, 6500, 7000, 8000]
PAID = [0, 0, 0, 3000, 5000, 6000, 7000, 8000, 9000, 10000, 11000, 12000]
CLINIC_PATIENTS = [0, 0, 0, 0, 300, 600, 900, 1200, 1500, 1700, 1900, 2000]
TARGET = [1500, 7000, 16000, 34000, 38000, 40000, 42000, 44000, 46000, 48000, 50000, 52000]
CREATORS_INSTALLS = [max(0, t - f - c - o - p - k) for t, f, c, o, p, k in
                     zip(TARGET, FOUNDER, COMMUNITY, ORGANIC, PAID, CLINIC_PATIENTS)]
CLINICS_NEW = [0, 0, 0, 3, 5, 7, 9, 10, 12, 12, 14, 14]

PAY = 0.09
MIX = (0.50, 0.35, 0.15)
PRICES = (49.99, 12.99, 5.99)
MON_SURV = (1, .52, .37, .29, .24, .20, .17, .15, .13, .11, .10, .09)
WEEKLY_CHARGES = (2.6, 1.1, 0.65, 0.45, 0.32, 0.25, 0.2, 0.16, 0.13, 0.11, 0.1, 0.08)
REFUND, WEB, APPLE, STRIPE = 0.05, 0.20, 0.15, 0.035
CPI_CREATOR, CPI_PAID = 0.625, 2.00
VIEWS_PER_INSTALL = 500          # 2 installs per 1,000 views
VIEWS_PER_CREATOR = [150_000, 200_000, 250_000] + [300_000] * 9
# people + tools (Claude plan, infra, VA editors, creator manager, dietitian reviewer, support, B2B setter)
FIXED = [30, 450, 1600, 3500, 5200, 6500, 7500, 8500, 9500, 10500, 11500, 12500]


def run(installs=TARGET, pay=PAY, clinics_new=CLINICS_NEW):
    scale = [i / t if t else 0 for i, t in zip(installs, TARGET)]
    gross = [0.0] * M
    payers_active = [0.0] * M
    for c in range(M):
        n = installs[c] * pay
        a, mo, wk = (n * s for s in MIX)
        for k in range(M - c):
            t = c + k
            gross[t] += (a * PRICES[0] if k == 0 else 0) + mo * MON_SURV[k] * PRICES[1] + wk * WEEKLY_CHARGES[k] * PRICES[2]
            payers_active[t] += a + mo * MON_SURV[k] + wk * min(1, WEEKLY_CHARGES[k] / 4.33)
    rows, clinics, cum, cum_profit = [], 0.0, 0.0, 0.0
    for t in range(M):
        clinics = clinics * 0.97 + clinics_new[t]
        b2b = clinics * 399
        app = gross[t] * (1 - REFUND)
        fees = app * ((1 - WEB) * APPLE + WEB * STRIPE) + b2b * STRIPE
        acq = CREATORS_INSTALLS[t] * scale[t] * CPI_CREATOR + PAID[t] * scale[t] * CPI_PAID
        ai = payers_active[t] * 0.40
        costs = fees + acq + ai + FIXED[t]
        total = app + b2b
        cum += total
        cum_profit += total - costs
        rows.append(dict(label=MONTH_LABEL[t], installs=installs[t], creators_inst=CREATORS_INSTALLS[t] * scale[t],
                         views=CREATORS_INSTALLS[t] * scale[t] * VIEWS_PER_INSTALL,
                         creators=CREATORS_INSTALLS[t] * scale[t] * VIEWS_PER_INSTALL / VIEWS_PER_CREATOR[t],
                         payers=payers_active[t], app=app, clinics=clinics, b2b=b2b, total=total, cum=cum,
                         acq=acq, costs=costs, profit=cum_profit))
    return rows


def plan_table(rows):
    out = ["| Month | Installs | of which creator-driven | Creator views needed | Active creators | Active paying users | App revenue | Clinics | Clinic revenue | Month revenue | Cumulative revenue |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        out.append(f"| {r['label']} | {r['installs']:,.0f} | {r['creators_inst']:,.0f} | {r['views']/1e6:,.1f}M | {r['creators']:,.0f} | "
                   f"{r['payers']:,.0f} | ${r['app']:,.0f} | {r['clinics']:,.0f} | ${r['b2b']:,.0f} | ${r['total']:,.0f} | **${r['cum']:,.0f}** |")
    return "\n".join(out)


def pnl_table(rows):
    out = ["| Month | Revenue | Platform + payment fees | Creators + ads | People + tools | AI/infra | Cumulative profit |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    for t, r in enumerate(rows):
        fees = r['app'] * ((1 - WEB) * APPLE + WEB * STRIPE) + r['b2b'] * STRIPE
        ai = r['payers'] * 0.40
        out.append(f"| {r['label']} | ${r['total']:,.0f} | ${fees:,.0f} | ${r['acq']:,.0f} | ${FIXED[t]:,.0f} | ${ai:,.0f} | ${r['profit']:,.0f} |")
    return "\n".join(out)


if __name__ == "__main__":
    rows = run()
    print(plan_table(rows))
    print()
    print(pnl_table(rows))
    print(f"\nTotal installs {sum(TARGET):,}; creator-driven {sum(CREATORS_INSTALLS):,}; creator views {sum(CREATORS_INSTALLS)*VIEWS_PER_INSTALL/1e6:,.0f}M")
    first_cross = next(r['label'] for r in rows if r['cum'] >= 1_000_000)
    print("Crosses $1M in", first_cross)
    for name, inst, pay in [("Installs 35% below plan", [x * 0.65 for x in TARGET], PAY),
                            ("Half the installs", [x * 0.5 for x in TARGET], PAY),
                            ("Conversion 6% instead of 9%", TARGET, 0.06),
                            ("Both: installs -25% and conversion 7%", [x * 0.75 for x in TARGET], 0.07),
                            ("Upside: installs +40%, conversion 11%", [x * 1.4 for x in TARGET], 0.11)]:
        r = run(inst, pay)
        print(f"{name}: 12-month revenue ${r[-1]['cum']:,.0f}; month-12 revenue ${r[-1]['total']:,.0f}; cumulative profit ${r[-1]['profit']:,.0f}")
