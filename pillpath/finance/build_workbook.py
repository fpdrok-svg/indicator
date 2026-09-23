"""Build PillPath_Financial_Model.xlsx with live formulas, recalculate it, snapshot scenarios,
and cross-check the Base case against model.py.

Usage:  python3 pillpath/finance/build_workbook.py [--recalc-script PATH]
Requires openpyxl and LibreOffice (for recalculation via the xlsx skill's recalc.py).
"""
from __future__ import annotations

import argparse
import copy
import datetime
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import model as ref  # noqa: E402

OUT = HERE / "PillPath_Financial_Model.xlsx"
M = 12
MC = [get_column_letter(3 + t) for t in range(M)]      # month columns C..N
FIRST, LAST = MC[0], MC[-1]

# ------------------------------------------------------------------ styles
FONT = "Arial"
F_BASE = Font(name=FONT, size=10)
F_BOLD = Font(name=FONT, size=10, bold=True)
F_TITLE = Font(name=FONT, size=14, bold=True)
F_SUB = Font(name=FONT, size=10, italic=True, color="595959")
F_INPUT = Font(name=FONT, size=10, color="0000FF")
F_LINK = Font(name=FONT, size=10, color="008000")
F_HDR = Font(name=FONT, size=10, bold=True, color="FFFFFF")
FILL_HDR = PatternFill("solid", fgColor="1E7F6E")
FILL_KEY = PatternFill("solid", fgColor="FFFF00")
FILL_SECTION = PatternFill("solid", fgColor="E3F2EE")
FILL_TOTAL = PatternFill("solid", fgColor="F2F2F2")
THIN = Side(style="thin", color="BFBFBF")
B_TOP = Border(top=THIN)
USD = '$#,##0;($#,##0);"-"'
USD2 = '$#,##0.00;($#,##0.00);"-"'
USD4 = '$#,##0.0000;($#,##0.0000);"-"'
NUM = '#,##0;(#,##0);"-"'
NUM1 = '#,##0.0;(#,##0.0);"-"'
NUM2 = '#,##0.00;(#,##0.00);"-"'
PCT = '0.0%;(0.0%);"-"'
MULT = '0.00"x"'


def style_cell(c, font=F_BASE, fmt=None, fill=None, bold=False, align=None):
    c.font = copy.copy(font)
    if bold:
        c.font = Font(name=FONT, size=font.size, bold=True, color=font.color)
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if align:
        c.alignment = align


def header_row(ws, row, labels, start_col=1):
    for i, lab in enumerate(labels):
        c = ws.cell(row=row, column=start_col + i, value=lab)
        style_cell(c, F_HDR, fill=FILL_HDR, align=Alignment(horizontal="center", vertical="center", wrap_text=True))


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = F_TITLE
    if sub:
        ws["A2"] = sub
        ws["A2"].font = F_SUB


def month_header(ws, row=3, label="Line", unit="Unit"):
    header_row(ws, row, [label, unit] + ["" for _ in range(M)])
    for t, col in enumerate(MC):
        c = ws[f"{col}{row}"]
        c.value = f"=Monthly_Inputs!{col}$3"
        style_cell(c, F_HDR, fill=FILL_HDR, align=Alignment(horizontal="center"))


def set_widths(ws, first=46, second=16, month=12, extra=None):
    ws.column_dimensions["A"].width = first
    ws.column_dimensions["B"].width = second
    for col in MC:
        ws.column_dimensions[col].width = month
    for k, v in (extra or {}).items():
        ws.column_dimensions[k].width = v


def month_row(ws, row, label, unit, formula_fn, fmt=NUM, bold=False, fill=None, font=F_BASE, note=None):
    """formula_fn(t, col) -> formula string for month t (0-based)."""
    a = ws.cell(row=row, column=1, value=label)
    style_cell(a, F_BOLD if bold else F_BASE, fill=fill)
    b = ws.cell(row=row, column=2, value=unit)
    style_cell(b, F_SUB, fill=fill)
    for t, col in enumerate(MC):
        c = ws[f"{col}{row}"]
        c.value = formula_fn(t, col)
        style_cell(c, font, fmt, fill=fill, bold=bold)
    if note:
        a.comment = Comment(note, "PillPath model")


def prev(col, n=1):
    idx = MC.index(col)
    return MC[idx - n] if idx - n >= 0 else None


# ------------------------------------------------------------------ build
def build(path: pathlib.Path):
    wb = Workbook()
    wb.remove(wb.active)
    names = ["README", "Summary", "Assumptions", "Monthly_Inputs", "Acquisition", "Cohorts", "PnL",
             "Costs", "CashFlow", "UnitEconomics", "Gates", "Actuals", "Scenarios", "Sensitivity"]
    ws = {n: wb.create_sheet(n) for n in names}
    for s in ws.values():
        s.sheet_view.showGridLines = False

    A = {}   # assumption name -> absolute cell ref "Assumptions!$X$n"

    # ============================ Assumptions
    sa = ws["Assumptions"]
    title(sa, "PillPath — assumptions",
          "Blue = input you can change · Yellow = key lever · Black = formula · Green = link to another sheet. Change the scenario in B4.")
    levers = [
        (4, "Scenario (1 = Bear, 2 = Base, 3 = Bull)", 2, "0", "Switches every scenario row below."),
        (6, "AI model tier (1 = smallest, 2 = mid, 3 = largest)", 3, "0",
         "Start on the largest tier (docs/04-ai-spec.md §1); move a feature to a cheaper tier only after it passes the eval — the founder's decision."),
        (7, "Install volume multiplier (sensitivity)", 1, MULT, "Scales every consumer install channel. 1 = plan."),
        (8, "Conversion override (blank = use scenario)", None, PCT, "Type e.g. 7% to test a conversion rate across all scenarios."),
        (9, "Creator installs per 1,000 views override (blank = scenario)", None, NUM2, "Type e.g. 1.5 to test a creator funnel."),
    ]
    for row, label, val, fmt, note in levers:
        sa.cell(row=row, column=1, value=label).font = F_BOLD
        c = sa.cell(row=row, column=2, value=val)
        style_cell(c, F_INPUT, fmt, fill=FILL_KEY)
        c.comment = Comment(note, "PillPath model")
    sa["A5"] = "Scenario in use"
    sa["A5"].font = F_BOLD
    sa["B5"] = '=CHOOSE($B$4,"Bear","Base","Bull")'
    sa["B5"].font = F_BOLD
    A.update(scenario="Assumptions!$B$4", ai_tier="Assumptions!$B$6", install_mult="Assumptions!$B$7",
             conv_override="Assumptions!$B$8", creator_override="Assumptions!$B$9")

    header_row(sa, 11, ["Scenario input", "Unit", "Bear", "Base", "Bull", "Live (used)", "Source / note"])
    scen_rows = [
        ("conv", "Install → paying user", "%", PCT, "Hard-paywall median is 10.7% of downloads paying by day 35 (RevenueCat State of Subscription Apps 2026); Base sits below it."),
        ("refund", "Refunds and chargebacks", "% of gross", PCT, "Assumption."),
        ("web_share", "Share of app revenue via US web checkout", "%", PCT, "Web checkout is 3.2% of subscription revenue globally (RevenueCat 2026); US-only link-out with 0% Apple fee today; assumption."),
        ("retention_mult", "Retention multiplier (monthly/weekly curves)", "x", MULT, "Scales the retention curves on Monthly_Inputs rows 21–22 after month 0."),
        ("installs_per_1k_creator", "Creator installs per 1,000 views", "installs", NUM2, "THE key driver (docs/15 §2). High-intent niches convert far better than entertainment apps; Quittr ≈ $10 revenue per 1,000 views."),
        ("reach_mult", "Reach multiplier (views per video/post)", "x", MULT, "Scales creator and brand views."),
        ("installs_per_1k_brand", "Brand-account installs per 1,000 views", "installs", NUM2, "Assumption; brand accounts convert below creators."),
        ("community_mult", "Community + organic install multiplier", "x", MULT, "Reddit/Facebook/ASO/SEO/word of mouth."),
        ("paid_budget_mult", "Paid ads budget multiplier", "x", MULT, "Paid runs only if profitable (UnitEconomics!C25) and after revenue passes the paid trigger."),
        ("paid_cpi", "Paid cost per install", "$", USD2, "Apple Ads / Meta blended; assumption."),
        ("clinic_mult", "Clinic Edition sales multiplier", "x", MULT, "Scales new paying clinics."),
        ("clinic_churn", "Clinic monthly churn", "%", PCT, "Assumption."),
    ]
    for i, (key, label, unit, fmt, note) in enumerate(scen_rows):
        r = 12 + i
        sa.cell(row=r, column=1, value=label).font = F_BASE
        sa.cell(row=r, column=2, value=unit).font = F_SUB
        for j, v in enumerate(ref.SCEN[key]):
            c = sa.cell(row=r, column=3 + j, value=v)
            style_cell(c, F_INPUT, fmt)
        if key == "conv":
            f = f"=IF(ISNUMBER($B$8),$B$8,CHOOSE($B$4,C{r},D{r},E{r}))"
        elif key == "installs_per_1k_creator":
            f = f"=IF(ISNUMBER($B$9),$B$9,CHOOSE($B$4,C{r},D{r},E{r}))"
        else:
            f = f"=CHOOSE($B$4,C{r},D{r},E{r})"
        c = sa.cell(row=r, column=6, value=f)
        style_cell(c, F_BOLD, fmt, fill=FILL_KEY if key in ("conv", "installs_per_1k_creator") else None)
        sa.cell(row=r, column=7, value=note).font = F_SUB
        A[key] = f"Assumptions!$F${r}"

    header_row(sa, 26, ["Constant", "Unit", "Value", "", "", "", "Source / note"])
    constants = [
        ("price_annual", "Annual plan price", "$", ref.PRICE_ANNUAL, USD2, "docs/00-decisions.md §5 (7-day free trial)."),
        ("price_monthly", "Monthly plan price", "$", ref.PRICE_MONTHLY, USD2, "docs/00-decisions.md §5."),
        ("price_weekly", "Weekly plan price", "$", ref.PRICE_WEEKLY, USD2, "docs/00-decisions.md §5."),
        ("mix_annual", "Plan mix — annual", "% of new payers", ref.MIX[0], PCT, "Assumption (North America plan mix ~40% yearly, RevenueCat 2026; trial pushes annual)."),
        ("mix_monthly", "Plan mix — monthly", "% of new payers", ref.MIX[1], PCT, "Assumption."),
        ("mix_weekly", "Plan mix — weekly", "% of new payers", ref.MIX[2], PCT, "Assumption."),
        ("trial_conv", "Trial → paid (annual)", "%", ref.TRIAL_CONV, PCT, "NA median 34.2% (RevenueCat 2026); used only to size trial-user AI cost."),
        ("trial_days", "Trial length", "days", ref.TRIAL_DAYS, NUM, "docs/00 §5."),
        ("apple_sbp", "Apple commission — Small Business Program", "%", ref.APPLE_SBP, PCT, "Apple Small Business Program (15%)."),
        ("apple_std", "Apple commission — standard", "%", ref.APPLE_STD, PCT, "Applies for the rest of a calendar year once proceeds pass $1M (Apple)."),
        ("sbp_threshold", "Small Business Program threshold (calendar-year proceeds)", "$", ref.SBP_THRESHOLD, USD, "Apple Small Business Program terms."),
        ("stripe_fee", "Card processing (web + clinics), blended", "%", ref.STRIPE_FEE, PCT, "Stripe 2.9% + 30¢ ≈ 3.5% on a $49.99 plan."),
        ("rc_fee", "RevenueCat fee", "% of tracked revenue", ref.RC_FEE, PCT, "Free up to $2.5k monthly tracked revenue, then 1% of all of it."),
        ("rc_free", "RevenueCat free tier (monthly tracked revenue)", "$", ref.RC_FREE_MTR, USD, "RevenueCat pricing."),
        ("creator_base", "Creator base fee per video", "$", ref.CREATOR_BASE_FEE, USD2, "docs/13-creator-program.md launch offer."),
        ("creator_bonus", "Creator bonus per 1,000 views above the floor", "$", ref.CREATOR_BONUS_PER_1K, USD2, "docs/13."),
        ("creator_floor", "Creator bonus floor", "views", ref.CREATOR_BONUS_FLOOR, NUM, "docs/13."),
        ("creator_cap", "Creator bonus cap per video", "$", ref.CREATOR_BONUS_CAP, USD2, "docs/13."),
        ("brand_posts", "Brand posts per day (3 brand accounts)", "posts", ref.BRAND_POSTS_PER_DAY, NUM, "docs/12-content-playbook.md; each post is cross-posted, and views per post (Monthly_Inputs row 10) are the total across platforms."),
        ("clinic_price", "Clinic Edition price per location", "$/month", ref.CLINIC_PRICE, USD2, "docs/14-clinic-edition.md."),
        ("patients_per_clinic", "Linked patients per active clinic", "people", ref.PATIENTS_PER_CLINIC, NUM, "Assumption (for AI usage and analytics)."),
        ("new_patients_per_clinic", "New patient installs per active clinic per month", "installs", ref.NEW_PATIENT_INSTALLS_PER_CLINIC, NUM, "Assumption; these users are covered by the clinic fee."),
        ("demos_per_clinic", "Held demos per new paying clinic", "demos", ref.DEMOS_PER_CLINIC, NUM, "Assumption."),
        ("setter_fee", "Appointment setter fee per held demo", "$", ref.SETTER_FEE_PER_DEMO, USD2, "docs/14."),
        ("photos_per_day", "Meal photos analyzed per active user per day", "photos", ref.PHOTOS_PER_USER_DAY, NUM2, "Assumption."),
        ("msgs_per_day", "Coach messages per active user per day", "messages", ref.MESSAGES_PER_USER_DAY, NUM2, "Assumption."),
        ("cost_photo_1", "Cost per photo analysis — smallest tier", "$", ref.COST_PER_PHOTO[0], USD4, "~2,100 input + 300 output tokens at current API prices (docs/04 §1); verify prices."),
        ("cost_photo_2", "Cost per photo analysis — mid tier", "$", ref.COST_PER_PHOTO[1], USD4, "Same basis."),
        ("cost_photo_3", "Cost per photo analysis — largest tier", "$", ref.COST_PER_PHOTO[2], USD4, "Same basis."),
        ("cost_msg_1", "Cost per coach reply — smallest tier", "$", ref.COST_PER_MESSAGE[0], USD4, "~2,000 input (system prompt cached) + 400 output tokens."),
        ("cost_msg_2", "Cost per coach reply — mid tier", "$", ref.COST_PER_MESSAGE[1], USD4, "Same basis."),
        ("cost_msg_3", "Cost per coach reply — largest tier", "$", ref.COST_PER_MESSAGE[2], USD4, "Same basis."),
        ("events_per_user", "Analytics events per active user per month", "events", ref.EVENTS_PER_USER_MONTH, NUM, "Assumption."),
        ("optin", "Analytics opt-in share", "%", ref.ANALYTICS_OPT_IN, PCT, "Assumption (opt-in is not preselected)."),
        ("posthog_free", "PostHog free events per month", "events", ref.POSTHOG_FREE_EVENTS, NUM, "PostHog pricing."),
        ("posthog_price", "PostHog price per extra event", "$", ref.POSTHOG_PER_EVENT, '$0.00000', "PostHog pricing (approximate)."),
        ("mgr_bonus", "Creator manager bonus per creator install", "$", ref.CREATOR_MANAGER_BONUS_PER_INSTALL, USD2, "docs/13."),
        ("creator_commission", "Creator commission on web payments from their subscribers", "%", ref.CREATOR_WEB_COMMISSION, PCT, "docs/13 §5.1: 25% of each web payment in the subscriber's first 12 months, paid weekly from web cash."),
        ("g2_floor", "Gate 2 floor: first-year revenue per 1,000 creator views", "$", ref.G2_FLOOR_PER_1K, USD2, "docs/11 §3. Below it the creator program is not scaled past November."),
        ("g2_creators", "Active creators held from December if Gate 2 fails", "creators", ref.CREATORS_IF_G2_FAILS, NUM, "docs/11 §3 (the backup-niche response replaces scaling)."),
        ("contingency", "Contingency", "% of revenue", ref.CONTINGENCY_OF_REVENUE, PCT, "Buffer for unplanned costs."),
        ("paid_trigger", "Paid ads start when a prior month's revenue reaches", "$", ref.PAID_TRIGGER, USD, "Plan rule: paid only after organic/creator proof (docs/11 §6)."),
        ("paid_cash_share", "Paid ads never exceed this share of last month's closing cash", "%", ref.PAID_CASH_SHARE, PCT, "Plan rule: Apple pays in arrears, so paid spend is funded from cash already received (docs/11 §6)."),
        ("start_cash", "Starting cash", "$", ref.START_CASH, USD, "The $200 (docs/00; research/1m-plan/PLAN.md §6)."),
        ("tax_rate", "Tax reserve rate (memo)", "% of cumulative profit", ref.TAX_RESERVE_RATE, PCT, "Set aside for income tax; ask an accountant."),
        ("weeks_per_month", "Weeks per month", "weeks", 4.33, NUM2, "For weekly-plan activity."),
    ]
    for i, (key, label, unit, val, fmt, note) in enumerate(constants):
        r = 27 + i
        sa.cell(row=r, column=1, value=label).font = F_BASE
        sa.cell(row=r, column=2, value=unit).font = F_SUB
        c = sa.cell(row=r, column=3, value=val)
        style_cell(c, F_INPUT, fmt)
        sa.cell(row=r, column=7, value=note).font = F_SUB
        A[key] = f"Assumptions!$C${r}"
    sa.column_dimensions["A"].width = 58
    sa.column_dimensions["B"].width = 20
    for col in "CDEF":
        sa.column_dimensions[col].width = 13
    sa.column_dimensions["G"].width = 110
    sa.freeze_panes = "A12"

    # ============================ Monthly_Inputs
    mi = ws["Monthly_Inputs"]
    title(mi, "PillPath — monthly inputs (Base values; scenario multipliers on Assumptions apply)",
          "Blue = input. Month 1 = October 2026 (app live from 20 Oct). Edit any cell to change the plan.")
    header_row(mi, 3, ["Input", "Unit / note"] + ref.MONTHS)
    rows_mi = [
        (4, "Days in month", "days", ref.DAYS, NUM),
        (5, "Calendar year", "year", [str(y) for y in ref.CAL_YEAR], "@"),
        (6, "Share of the month the app is live", "%", list(ref.LIVE_FRACTION), PCT),
        (7, "Active creators", "creators", list(ref.ACTIVE_CREATORS), NUM),
        (8, "Videos per creator per month", "videos", list(ref.VIDEOS_PER_CREATOR), NUM),
        (9, "Average views per creator video (Base)", "views", list(ref.VIEWS_PER_VIDEO), NUM),
        (10, "Average views per brand post (Base)", "views", list(ref.BRAND_VIEWS_PER_POST), NUM),
        (11, "Community installs — Reddit, Facebook (Base)", "installs", list(ref.COMMUNITY), NUM),
        (12, "Organic installs — App Store search, SEO, word of mouth (Base)", "installs", list(ref.ORGANIC), NUM),
        (13, "Paid ads budget if switched on (Base)", "$", list(ref.PAID_BUDGET), USD),
        (14, "New paying clinics if Clinic Edition is on (Base)", "clinics", list(ref.NEW_CLINICS), NUM),
        (15, "Promo: share of annual purchases at the promo price", "%", list(ref.PROMO_SHARE), PCT),
        (16, "Promo annual price", "$", list(ref.PROMO_PRICE), USD2),
        (17, "Promo: conversion uplift", "% relative", list(ref.PROMO_UPLIFT), PCT),
        (18, "Creator pay: share paid in the month of the video", "%", list(ref.CREATOR_UPFRONT), PCT),
        (19, "Creator pay uplift from retainers (above the per-video formula)", "%", list(ref.RETAINER_UPLIFT), PCT),
    ]
    notes_mi = {
        6: "Launch Tue 20 Oct 2026 → 12 of 31 October days live. Applies to brand-account installs only: creators post from launch day, and the community/organic inputs are already for the live period.",
        7: "docs/13-creator-program.md §1.2: 3 seed, 10, 22, 36, then 40. Held at the Gate 2 level if Gate 2 fails (Acquisition row 24).",
        9: "docs/13 §1.2: 10k (seed) → 25k → 38k → 50k average views per video.",
        19: "docs/13 §5.3: top creators move to retainers from December; the program is capped at $1.50 per 1,000 views.",
        15: "Black Friday 27–30 Nov (annual $29.99); New Year 26 Dec–10 Jan (annual $39.99).",
        18: "M1: the 3 seed creators' first videos are prepaid ($60 of $225). From M3, retainers pay 20% upfront. Everything else follows the creator payout calendar below (docs/13 §6.2).",
    }
    for r, label, unit, vals, fmt in rows_mi:
        mi.cell(row=r, column=1, value=label).font = F_BASE
        mi.cell(row=r, column=2, value=unit).font = F_SUB
        for t, v in enumerate(vals):
            c = mi.cell(row=r, column=3 + t, value=v)
            style_cell(c, F_INPUT, fmt)
        if r in notes_mi:
            mi.cell(row=r, column=1).comment = Comment(notes_mi[r], "PillPath model")
    header_row(mi, 20, ["Retention curves", "by months since purchase →"] + [f"k={k}" for k in range(M)])
    for r, label, unit, vals, fmt in [
        (21, "Monthly plan: share still paying (Base)", "share", list(ref.MON_SURV), PCT),
        (22, "Weekly plan: expected charges in the month (Base)", "charges", list(ref.WEEKLY_CHARGES), NUM2),
    ]:
        mi.cell(row=r, column=1, value=label).font = F_BASE
        mi.cell(row=r, column=2, value=unit).font = F_SUB
        for t, v in enumerate(vals):
            style_cell(mi.cell(row=r, column=3 + t, value=v), F_INPUT, fmt)
    mi.cell(row=21, column=1).comment = Comment("Monthly plans keep 6–14% after 12 months (RevenueCat 2026). This curve ends at 9%.", "PillPath model")
    header_row(mi, 24, ["Scheduled costs", "$ per month"] + ref.MONTHS)
    sched_rows = {}
    for i, (name, vals) in enumerate(ref.SCHEDULED.items()):
        r = 25 + i
        mi.cell(row=r, column=1, value=name).font = F_BASE
        mi.cell(row=r, column=2, value="$").font = F_SUB
        for t, v in enumerate(vals):
            style_cell(mi.cell(row=r, column=3 + t, value=v), F_INPUT, USD)
        sched_rows[name] = r
    trig_hdr = 25 + len(ref.SCHEDULED) + 1
    header_row(mi, trig_hdr, ["Recurring costs switched on by revenue", "Monthly cost", "Starts once a prior month's revenue ≥"])
    trig_rows = {}
    for i, (name, (cost, thr)) in enumerate(ref.TRIGGERED.items()):
        r = trig_hdr + 1 + i
        mi.cell(row=r, column=1, value=name).font = F_BASE
        style_cell(mi.cell(row=r, column=2, value=cost), F_INPUT, USD)
        style_cell(mi.cell(row=r, column=3, value=thr), F_INPUT, USD)
        trig_rows[name] = r
    once_hdr = trig_hdr + len(ref.TRIGGERED) + 2
    header_row(mi, once_hdr, ["One-time costs", "Amount", "Paid when a prior month's revenue first reaches"])
    once_rows = {}
    for i, (name, (amt, thr)) in enumerate(ref.ONE_TIME.items()):
        r = once_hdr + 1 + i
        mi.cell(row=r, column=1, value=name).font = F_BASE
        style_cell(mi.cell(row=r, column=2, value=amt), F_INPUT, USD)
        style_cell(mi.cell(row=r, column=3, value=thr), F_INPUT, USD)
        once_rows[name] = r
    pay_rows = {}
    top = once_hdr + len(ref.ONE_TIME) + 2
    for kind, matrix, label, note in (
        ("apple", ref.APPLE_PAYOUT, "Apple payout calendar: share of each sales month's proceeds (columns) paid in each cash month (rows)",
         "Apple pays ~33 days after each Apple fiscal month ends (5-4-4-week months; FY2027 = 27 Sep 2026 – 25 Sep 2027). "
         "Derived by pillpath/finance/model.py apple_payout_matrix(); confirm dates in App Store Connect > Payments and edit if they differ."),
        ("creator", ref.CREATOR_PAYOUT, "Creator payout calendar: share of each month's deferred creator pay (columns) paid in each cash month (rows)",
         "Creators are paid the day after Apple pays for the fiscal month the video was posted in (docs/13 §6.2)."),
    ):
        header_row(mi, top, [label, "Cash month ↓"] + ref.MONTHS)
        mi.cell(row=top, column=1).comment = Comment(note, "PillPath model")
        rows = []
        for u in range(M + 1):
            r = top + 1 + u
            mi.cell(row=r, column=1, value=(f"Paid in {ref.MONTHS[u]}" if u < M else "Paid after Sep-27 (still owed at month 12)")).font = F_BASE
            mi.cell(row=r, column=2, value="share").font = F_SUB
            for t in range(M):
                style_cell(mi.cell(row=r, column=3 + t, value=round(matrix[u][t], 6)), F_INPUT, PCT)
            rows.append(r)
        chk = top + M + 2
        month_row(mi, chk, "Check: each column sums to 100%", "total", lambda t, c, a=rows[0], b=rows[-1]: f"=SUM({c}{a}:{c}{b})", PCT, bold=True)
        pay_rows[kind] = (rows, chk)
        top = chk + 2
    set_widths(mi, first=58, second=22, month=11)
    mi.freeze_panes = "C4"

    # ============================ Costs (flags and cost lines)
    co = ws["Costs"]
    title(co, "PillPath — operating costs and switches", "Recurring costs switch on once revenue can carry them (the reinvestment ladder).")
    month_header(co)
    month_row(co, 4, "Best prior month's revenue (drives switches)", "$",
              lambda t, c: "=0" if t == 0 else f"=MAX(PnL!${FIRST}$14:{prev(c)}14)", USD, bold=True)
    r = 6
    co.cell(row=5, column=1, value="Scheduled").font = F_BOLD
    sched_line = {}
    for name, mr in sched_rows.items():
        month_row(co, r, name, "$", lambda t, c, mr=mr: f"=Monthly_Inputs!{c}{mr}", USD, font=F_LINK)
        sched_line[name] = r
        r += 1
    SCHED_TOTAL = r
    month_row(co, r, "Scheduled total", "$", lambda t, c: f"=SUM({c}6:{c}{SCHED_TOTAL - 1})", USD, bold=True, fill=FILL_TOTAL)
    r += 2
    co.cell(row=r - 1, column=1, value="Switched on by revenue").font = F_BOLD
    trig_start = r
    trig_line = {}
    for name, mr in trig_rows.items():
        month_row(co, r, name, "$",
                  lambda t, c, mr=mr: f"=IF({c}$4>=Monthly_Inputs!$C${mr},Monthly_Inputs!$B${mr},0)", USD)
        trig_line[name] = r
        r += 1
    TRIG_TOTAL = r
    month_row(co, r, "Switched-on total", "$", lambda t, c: f"=SUM({c}{trig_start}:{c}{TRIG_TOTAL - 1})", USD, bold=True, fill=FILL_TOTAL)
    r += 2
    co.cell(row=r - 1, column=1, value="One-time").font = F_BOLD
    once_start = r
    for name, mr in once_rows.items():
        month_row(co, r, name, "$",
                  lambda t, c, mr=mr: (f"=IF({c}$4>=Monthly_Inputs!$C${mr},Monthly_Inputs!$B${mr},0)" if t == 0 else
                                       f"=IF(AND({c}$4>=Monthly_Inputs!$C${mr},{prev(c)}$4<Monthly_Inputs!$C${mr}),Monthly_Inputs!$B${mr},0)"), USD)
        r += 1
    ONCE_TOTAL = r
    month_row(co, r, "One-time total", "$", lambda t, c: f"=SUM({c}{once_start}:{c}{ONCE_TOTAL - 1})", USD, bold=True, fill=FILL_TOTAL)
    r += 2
    co.cell(row=r - 1, column=1, value="Switches (1 = on)").font = F_BOLD
    FLAG_MGR = r
    month_row(co, r, "Creator manager on", "flag",
              lambda t, c: f"=IF({c}$4>=Monthly_Inputs!$C${trig_rows['Creator manager (base)']},1,0)", NUM)
    FLAG_CLINIC = r + 1
    month_row(co, r + 1, "Clinic Edition stack on (clinic sales allowed)", "flag",
              lambda t, c: f"=IF({c}$4>=Monthly_Inputs!$C${trig_rows['Clinic Edition HIPAA-ready stack']},1,0)", NUM)
    FLAG_PAID = r + 2
    month_row(co, r + 2, "Paid ads on (profitable and past the trigger)", "flag",
              lambda t, c: f"=IF(AND(UnitEconomics!$C$25=1,{c}$4>={A['paid_trigger']}),1,0)", NUM)
    set_widths(co)
    co.freeze_panes = "C4"

    # ============================ Acquisition
    aq = ws["Acquisition"]
    title(aq, "PillPath — acquisition by channel", "Installs are driven by creators, brand accounts, community, organic and (when profitable) paid ads.")
    month_header(aq)
    month_row(aq, 4, "Average views per creator video", "views", lambda t, c: f"=Monthly_Inputs!{c}9*{A['reach_mult']}", NUM)
    month_row(aq, 5, "Creator videos", "videos", lambda t, c: f"={c}24*Monthly_Inputs!{c}8", NUM)
    month_row(aq, 6, "Creator views", "views", lambda t, c: f"={c}5*{c}4", NUM)
    month_row(aq, 7, "Creator-driven installs", "installs",
              lambda t, c: f"={c}6/1000*{A['installs_per_1k_creator']}*{A['install_mult']}", NUM, bold=True)
    month_row(aq, 8, "Creator view bonus per video", "$",
              lambda t, c: f"=MIN({A['creator_cap']},MAX(0,{c}4-{A['creator_floor']})/1000*{A['creator_bonus']})", USD2)
    month_row(aq, 9, "Creator pay earned this month (per-video formula + retainer uplift)", "$",
              lambda t, c: f"={c}5*({A['creator_base']}+{c}8)*(1+Monthly_Inputs!{c}19)", USD)
    month_row(aq, 10, "Brand-account views", "views",
              lambda t, c: f"={A['brand_posts']}*Monthly_Inputs!{c}4*Monthly_Inputs!{c}10*{A['reach_mult']}", NUM)
    month_row(aq, 11, "Brand-account installs", "installs",
              lambda t, c: f"={c}10/1000*{A['installs_per_1k_brand']}*Monthly_Inputs!{c}6*{A['install_mult']}", NUM)
    month_row(aq, 12, "Community installs", "installs",
              lambda t, c: f"=Monthly_Inputs!{c}11*{A['community_mult']}*{A['install_mult']}", NUM)
    month_row(aq, 13, "Organic installs", "installs",
              lambda t, c: f"=Monthly_Inputs!{c}12*{A['community_mult']}*{A['install_mult']}", NUM)
    month_row(aq, 14, "Paid ads on?", "flag", lambda t, c: f"=Costs!{c}{FLAG_PAID}", NUM, font=F_LINK)
    month_row(aq, 15, "Paid ads spend", "$",
              lambda t, c: (f"=MIN(Monthly_Inputs!{c}13*{A['paid_budget_mult']}*{c}14,{A['paid_cash_share']}*{A['start_cash']})" if t == 0 else
                            f"=MIN(Monthly_Inputs!{c}13*{A['paid_budget_mult']}*{c}14,{A['paid_cash_share']}*MAX(0,CashFlow!{prev(c)}20))"), USD,
              note="Budget × on/off switch, capped at half of last month's closing cash.")
    month_row(aq, 16, "Paid installs", "installs", lambda t, c: f"={c}15/{A['paid_cpi']}*{A['install_mult']}", NUM)
    month_row(aq, 17, "Consumer installs (pay the subscription)", "installs",
              lambda t, c: f"={c}7+{c}11+{c}12+{c}13+{c}16", NUM, bold=True, fill=FILL_TOTAL)
    month_row(aq, 18, "Clinic Edition on?", "flag", lambda t, c: f"=Costs!{c}{FLAG_CLINIC}", NUM, font=F_LINK)
    month_row(aq, 19, "New paying clinics", "clinics",
              lambda t, c: f"=Monthly_Inputs!{c}14*{A['clinic_mult']}*{c}18", NUM1)
    month_row(aq, 20, "Active clinics", "clinics",
              lambda t, c: f"={c}19" if t == 0 else f"={prev(c)}20*(1-{A['clinic_churn']})+{c}19", NUM1)
    month_row(aq, 21, "Clinic patient installs (covered by the clinic fee)", "installs",
              lambda t, c: "=0" if t == 0 else f"={prev(c)}20*{A['new_patients_per_clinic']}", NUM)
    month_row(aq, 22, "Total installs", "installs", lambda t, c: f"={c}17+{c}21", NUM, bold=True, fill=FILL_TOTAL)
    month_row(aq, 24, "Active creators (after the Gate 2 rule)", "creators",
              lambda t, c: (f"=Monthly_Inputs!{c}7" if t < 2 else
                            f"=IF(UnitEconomics!$C$26=1,Monthly_Inputs!{c}7,MIN(Monthly_Inputs!{c}7,{A['g2_creators']}))"), NUM,
              note="Gate 2 (Wed 11 Nov): if first-year revenue per 1,000 creator views is below the floor, creators stay at the November level.")
    month_row(aq, 25, "Creator share of consumer installs", "%", lambda t, c: f"=IF({c}17=0,0,{c}7/{c}17)", PCT)
    month_row(aq, 26, "Creator commission on web payments", "$", lambda t, c: f"=PnL!{c}11*{c}25*{A['creator_commission']}", USD,
              note="Approximation: this month's web revenue × this month's creator share of installs × 25%.")
    set_widths(aq)
    aq.freeze_panes = "C4"

    # ============================ Cohorts
    ch = ws["Cohorts"]
    title(ch, "PillPath — payer cohorts and subscription revenue",
          "Each month's new payers split into annual / monthly / weekly plans; monthly and weekly plans renew along the retention curves.")
    month_header(ch)
    month_row(ch, 4, "Conversion this month (incl. promo uplift)", "%", lambda t, c: f"={A['conv']}*(1+Monthly_Inputs!{c}17)", PCT)
    month_row(ch, 5, "New payers", "people", lambda t, c: f"=Acquisition!{c}17*{c}4", NUM, bold=True)
    month_row(ch, 6, "  of which annual", "people", lambda t, c: f"={c}5*{A['mix_annual']}", NUM)
    month_row(ch, 7, "  of which monthly", "people", lambda t, c: f"={c}5*{A['mix_monthly']}", NUM)
    month_row(ch, 8, "  of which weekly", "people", lambda t, c: f"={c}5*{A['mix_weekly']}", NUM)
    month_row(ch, 9, "Effective annual price (promo-weighted)", "$",
              lambda t, c: f"={A['price_annual']}*(1-Monthly_Inputs!{c}15)+Monthly_Inputs!{c}16*Monthly_Inputs!{c}15", USD2)
    month_row(ch, 10, "Annual-plan revenue (gross)", "$", lambda t, c: f"={c}6*{c}9", USD)
    month_row(ch, 11, "Monthly plan: share still paying (live), by months since purchase k = column − 1", "share",
              lambda t, c: "=1" if t == 0 else f"=MIN(1,Monthly_Inputs!{c}21*{A['retention_mult']})", PCT)
    month_row(ch, 12, "Weekly plan: charges in the month (live), by k", "charges",
              lambda t, c: f"=Monthly_Inputs!{c}22" if t == 0 else f"=Monthly_Inputs!{c}22*{A['retention_mult']}", NUM2)
    month_row(ch, 13, "Calendar month number", "#", lambda t, c: f"={t + 1}", NUM)
    blocks = [
        (15, "Monthly-plan revenue matrix (rows = purchase month, columns = billing month)", 7, "rev_mon"),
        (30, "Weekly-plan revenue matrix", 8, "rev_wk"),
        (45, "Monthly-plan active payers matrix", 7, "act_mon"),
        (60, "Weekly-plan active payers matrix", 8, "act_wk"),
    ]
    totals = {}
    for top, label, payer_row, kind in blocks:
        ch.cell(row=top, column=1, value=label).font = F_BOLD
        ch.cell(row=top, column=1).fill = FILL_SECTION
        for i in range(M):
            rr = top + 1 + i
            ch.cell(row=rr, column=1, value=f"Purchased in {ref.MONTHS[i]}").font = F_BASE
            style_cell(ch.cell(row=rr, column=2, value=i + 1), F_SUB, NUM)
            for t, c in enumerate(MC):
                k_expr = f"{c}$13-$B{rr}+1"
                payers = f"INDEX(${FIRST}${payer_row}:${LAST}${payer_row},1,$B{rr})"
                if kind == "rev_mon":
                    body = f"{payers}*INDEX(${FIRST}$11:${LAST}$11,1,{k_expr})*{A['price_monthly']}"
                elif kind == "rev_wk":
                    body = f"{payers}*INDEX(${FIRST}$12:${LAST}$12,1,{k_expr})*{A['price_weekly']}"
                elif kind == "act_mon":
                    body = f"{payers}*INDEX(${FIRST}$11:${LAST}$11,1,{k_expr})"
                else:
                    body = f"{payers}*MIN(1,INDEX(${FIRST}$12:${LAST}$12,1,{k_expr})/{A['weeks_per_month']})"
                cell = ch[f"{c}{rr}"]
                cell.value = f"=IF({c}$13>=$B{rr},{body},0)"
                style_cell(cell, F_BASE, USD if kind.startswith("rev") else NUM)
        tr = top + 1 + M
        month_row(ch, tr, "Total", "$" if kind.startswith("rev") else "people",
                  lambda t, c, top=top: f"=SUM({c}{top + 1}:{c}{top + M})", USD if kind.startswith("rev") else NUM,
                  bold=True, fill=FILL_TOTAL)
        totals[kind] = tr
    month_row(ch, 75, "Annual subscribers active (cumulative)", "people", lambda t, c: f"=SUM(${FIRST}$6:{c}6)", NUM)
    month_row(ch, 76, "Active paying users", "people",
              lambda t, c: f"={c}75+{c}{totals['act_mon']}+{c}{totals['act_wk']}", NUM, bold=True, fill=FILL_TOTAL)
    month_row(ch, 77, "Trial user-months (annual trials, for AI cost)", "user-months",
              lambda t, c: f"={c}6/{A['trial_conv']}*{A['trial_days']}/Monthly_Inputs!{c}4", NUM1)
    set_widths(ch, first=70)
    ch.freeze_panes = "C4"

    # ============================ PnL
    pl = ws["PnL"]
    title(pl, "PillPath — profit and loss (monthly)", "Revenue = what customers paid (net of refunds) + Clinic Edition. Costs shown as negatives.")
    month_header(pl)
    month_row(pl, 5, "Annual-plan revenue (gross)", "$", lambda t, c: f"=Cohorts!{c}10", USD, font=F_LINK)
    month_row(pl, 6, "Monthly-plan revenue (gross)", "$", lambda t, c: f"=Cohorts!{c}{totals['rev_mon']}", USD, font=F_LINK)
    month_row(pl, 7, "Weekly-plan revenue (gross)", "$", lambda t, c: f"=Cohorts!{c}{totals['rev_wk']}", USD, font=F_LINK)
    month_row(pl, 8, "App revenue (gross)", "$", lambda t, c: f"=SUM({c}5:{c}7)", USD, bold=True)
    month_row(pl, 9, "Refunds and chargebacks", "$", lambda t, c: f"=-{c}8*{A['refund']}", USD)
    month_row(pl, 10, "App revenue net of refunds", "$", lambda t, c: f"={c}8+{c}9", USD, bold=True)
    month_row(pl, 11, "  of which web checkout (Stripe)", "$", lambda t, c: f"={c}10*{A['web_share']}", USD)
    month_row(pl, 12, "  of which in-app purchase (Apple)", "$", lambda t, c: f"={c}10-{c}11", USD)
    month_row(pl, 13, "Clinic Edition revenue", "$", lambda t, c: f"=Acquisition!{c}20*{A['clinic_price']}", USD)
    month_row(pl, 14, "TOTAL REVENUE", "$", lambda t, c: f"={c}10+{c}13", USD, bold=True, fill=FILL_KEY)
    month_row(pl, 15, "Cumulative revenue", "$", lambda t, c: f"=SUM(${FIRST}$14:{c}14)", USD, bold=True)
    month_row(pl, 16, "Apple commission rate", "%",
              lambda t, c: (f"={A['apple_sbp']}" if t == 0 else
                            f"=IF(AND(Monthly_Inputs!{c}$5=Monthly_Inputs!{prev(c)}$5,{prev(c)}19>={A['sbp_threshold']}),{A['apple_std']},{A['apple_sbp']})"), PCT)
    month_row(pl, 17, "Apple commission", "$", lambda t, c: f"=-{c}12*{c}16", USD)
    month_row(pl, 18, "Apple proceeds (paid to you later)", "$", lambda t, c: f"={c}12+{c}17", USD)
    month_row(pl, 19, "Calendar-year Apple proceeds to date", "$",
              lambda t, c: (f"={c}18" if t == 0 else f"=IF(Monthly_Inputs!{c}$5=Monthly_Inputs!{prev(c)}$5,{prev(c)}19+{c}18,{c}18)"), USD)
    month_row(pl, 20, "Card processing (web + clinics)", "$", lambda t, c: f"=-({c}11+{c}13)*{A['stripe_fee']}", USD)
    month_row(pl, 21, "RevenueCat fee", "$", lambda t, c: f"=-IF({c}8>={A['rc_free']},{c}8*{A['rc_fee']},0)", USD)
    month_row(pl, 22, "NET REVENUE (after platform and payment fees)", "$", lambda t, c: f"={c}14+{c}17+{c}20+{c}21", USD, bold=True, fill=FILL_TOTAL)
    ai = (f"({A['photos_per_day']}*CHOOSE({A['ai_tier']},{A['cost_photo_1']},{A['cost_photo_2']},{A['cost_photo_3']})"
          f"+{A['msgs_per_day']}*CHOOSE({A['ai_tier']},{A['cost_msg_1']},{A['cost_msg_2']},{A['cost_msg_3']}))")
    month_row(pl, 23, "AI (meal photos + coach)", "$",
              lambda t, c: f"=-(Cohorts!{c}76+Cohorts!{c}77+Acquisition!{c}20*{A['patients_per_clinic']})*Monthly_Inputs!{c}4*{ai}", USD)
    month_row(pl, 24, "Analytics (PostHog)", "$",
              lambda t, c: f"=-MAX(0,(Cohorts!{c}76+Acquisition!{c}20*{A['patients_per_clinic']})*{A['events_per_user']}*{A['optin']}-{A['posthog_free']})*{A['posthog_price']}", USD)
    month_row(pl, 25, "GROSS PROFIT", "$", lambda t, c: f"={c}22+{c}23+{c}24", USD, bold=True, fill=FILL_TOTAL)
    month_row(pl, 26, "Creator pay (per-video fees, retainers, web commission)", "$", lambda t, c: f"=-(Acquisition!{c}9+Acquisition!{c}26)", USD)
    month_row(pl, 27, "Creator manager install bonus", "$",
              lambda t, c: f"=-IF(Costs!{c}{FLAG_MGR}=1,Acquisition!{c}7*{A['mgr_bonus']},0)", USD)
    month_row(pl, 28, "Paid ads", "$", lambda t, c: f"=-Acquisition!{c}15", USD)
    month_row(pl, 29, "Clinic appointment setter", "$", lambda t, c: f"=-Acquisition!{c}19*{A['demos_per_clinic']}*{A['setter_fee']}", USD)
    month_row(pl, 30, "Scheduled tools and services", "$", lambda t, c: f"=-Costs!{c}{SCHED_TOTAL}", USD)
    month_row(pl, 31, "Team and tools switched on by revenue", "$", lambda t, c: f"=-Costs!{c}{TRIG_TOTAL}", USD)
    month_row(pl, 32, "One-time costs", "$", lambda t, c: f"=-Costs!{c}{ONCE_TOTAL}", USD)
    month_row(pl, 33, "Contingency", "$", lambda t, c: f"=-{c}14*{A['contingency']}", USD)
    month_row(pl, 34, "Total operating costs", "$", lambda t, c: f"=SUM({c}26:{c}33)", USD, bold=True)
    month_row(pl, 35, "OPERATING PROFIT (EBITDA)", "$", lambda t, c: f"={c}25+{c}34", USD, bold=True, fill=FILL_KEY)
    month_row(pl, 36, "Cumulative operating profit", "$", lambda t, c: f"=SUM(${FIRST}$35:{c}35)", USD, bold=True)
    month_row(pl, 37, "Operating margin", "%", lambda t, c: f"=IF({c}14=0,0,{c}35/{c}14)", PCT)
    month_row(pl, 38, "Tax reserve to set aside (cumulative, memo)", "$",
              lambda t, c: (f"=MAX(0,{A['tax_rate']}*{c}36)" if t == 0 else f"=MAX({prev(c)}38,{A['tax_rate']}*MAX(0,{c}36))"), USD)
    pl.cell(row=40, column=1, value="Key operating numbers").font = F_BOLD
    month_row(pl, 41, "Total installs", "installs", lambda t, c: f"=Acquisition!{c}22", NUM, font=F_LINK)
    month_row(pl, 42, "New payers", "people", lambda t, c: f"=Cohorts!{c}5", NUM, font=F_LINK)
    month_row(pl, 43, "Active paying users", "people", lambda t, c: f"=Cohorts!{c}76", NUM, font=F_LINK)
    month_row(pl, 44, "Active clinics", "clinics", lambda t, c: f"=Acquisition!{c}20", NUM1, font=F_LINK)
    month_row(pl, 45, "Revenue this month per consumer install this month", "$",
              lambda t, c: f"=IF(Acquisition!{c}17=0,0,{c}10/Acquisition!{c}17)", USD2)
    month_row(pl, 46, "Creator views", "views", lambda t, c: f"=Acquisition!{c}6", NUM, font=F_LINK)
    month_row(pl, 47, "Crossed $1M cumulative revenue?", "", lambda t, c: f'=IF({c}15>=1000000,"YES","")', None)
    set_widths(pl, first=50)
    pl.freeze_panes = "C4"

    # ============================ CashFlow
    cf = ws["CashFlow"]
    title(cf, "PillPath — cash flow", "Apple pays ~33 days after each Apple fiscal month; creators are paid the day after. This is where the $200 constraint bites.")
    month_header(cf)
    apple_rows, _ = pay_rows["apple"]
    creator_rows, _ = pay_rows["creator"]
    month_row(cf, 5, "Apple payouts received", "$",
              lambda t, c: f"=SUMPRODUCT(PnL!${FIRST}$18:{c}$18,Monthly_Inputs!${FIRST}${apple_rows[t]}:{c}${apple_rows[t]})", USD,
              note="Apple payout calendar on Monthly_Inputs. No Apple money arrives in Nov 2026, Feb 2027, May 2027 or Aug 2027.")
    month_row(cf, 6, "Web checkout + clinic receipts (net of card fees)", "$", lambda t, c: f"=PnL!{c}11+PnL!{c}13+PnL!{c}20", USD)
    month_row(cf, 7, "Total cash in", "$", lambda t, c: f"={c}5+{c}6", USD, bold=True, fill=FILL_TOTAL)
    month_row(cf, 9, "Creator payouts", "$",
              lambda t, c: (f"=Acquisition!{c}9*Monthly_Inputs!{c}18"
                            f"+SUMPRODUCT(${FIRST}$26:{c}$26,Monthly_Inputs!${FIRST}${creator_rows[t]}:{c}${creator_rows[t]})"
                            f"+Acquisition!{c}26"), USD,
              note="Upfront share + deferred balances on the creator payout calendar + weekly web commission.")
    month_row(cf, 10, "Paid ads", "$", lambda t, c: f"=Acquisition!{c}15", USD)
    month_row(cf, 11, "Creator manager install bonus", "$", lambda t, c: f"=-PnL!{c}27", USD)
    month_row(cf, 12, "Clinic appointment setter", "$", lambda t, c: f"=-PnL!{c}29", USD)
    month_row(cf, 13, "Tools, team and one-time costs", "$", lambda t, c: f"=Costs!{c}{SCHED_TOTAL}+Costs!{c}{TRIG_TOTAL}+Costs!{c}{ONCE_TOTAL}", USD)
    month_row(cf, 14, "Contingency", "$", lambda t, c: f"=-PnL!{c}33", USD)
    month_row(cf, 15, "AI and analytics", "$", lambda t, c: f"=-(PnL!{c}23+PnL!{c}24)", USD)
    month_row(cf, 16, "RevenueCat fee", "$", lambda t, c: f"=-PnL!{c}21", USD)
    month_row(cf, 17, "Total cash out", "$", lambda t, c: f"=SUM({c}9:{c}16)", USD, bold=True, fill=FILL_TOTAL)
    month_row(cf, 18, "Net cash flow", "$", lambda t, c: f"={c}7-{c}17", USD, bold=True)
    month_row(cf, 19, "Opening cash", "$", lambda t, c: f"={A['start_cash']}" if t == 0 else f"={prev(c)}20", USD)
    month_row(cf, 20, "CLOSING CASH", "$", lambda t, c: f"={c}19+{c}18", USD, bold=True, fill=FILL_KEY)
    month_row(cf, 21, "Cash check", "", lambda t, c: f'=IF({c}20<0,"NEGATIVE — cut or defer spend","OK")', None)
    month_row(cf, 22, "Tax reserve (memo, cumulative)", "$", lambda t, c: f"=PnL!{c}38", USD, font=F_LINK)
    month_row(cf, 23, "Cash after tax reserve", "$", lambda t, c: f"={c}20-{c}22", USD)
    month_row(cf, 24, "Cumulative cash collected", "$", lambda t, c: f"=SUM(${FIRST}$7:{c}7)", USD)
    month_row(cf, 25, "Apple proceeds earned, not yet received", "$", lambda t, c: f"=SUM(PnL!${FIRST}$18:{c}18)-SUM(${FIRST}$5:{c}5)", USD)
    month_row(cf, 26, "Creator pay earned this month that is deferred", "$", lambda t, c: f"=Acquisition!{c}9*(1-Monthly_Inputs!{c}18)", USD)
    month_row(cf, 27, "Creator pay owed, not yet paid", "$",
              lambda t, c: f"=SUM(Acquisition!${FIRST}$9:{c}9)+SUM(Acquisition!${FIRST}$26:{c}26)-SUM(${FIRST}$9:{c}9)", USD)
    cf.conditional_formatting.add(f"{FIRST}20:{LAST}20", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, color="FF0000", bold=True)))
    set_widths(cf, first=50)
    cf.freeze_panes = "C4"

    # ============================ UnitEconomics
    ue = ws["UnitEconomics"]
    title(ue, "PillPath — unit economics (first-year, per install and per payer)", "Live values for the scenario selected on Assumptions!B4.")
    header_row(ue, 3, ["Metric", "Unit", "Value", "How it's calculated"])
    ue_rows = [
        (4, "First-year revenue per annual payer", "$", f"={A['price_annual']}", USD2, "Annual price (regular)."),
        (5, "First-year revenue per monthly payer", "$", f"={A['price_monthly']}*SUM(Cohorts!{FIRST}11:{LAST}11)", USD2, "Monthly price × sum of the 12-month survival curve."),
        (6, "First-year revenue per weekly payer", "$", f"={A['price_weekly']}*SUM(Cohorts!{FIRST}12:{LAST}12)", USD2, "Weekly price × expected charges over 12 months."),
        (7, "Blended first-year revenue per payer (net of refunds)", "$",
         f"=({A['mix_annual']}*C4+{A['mix_monthly']}*C5+{A['mix_weekly']}*C6)*(1-{A['refund']})", USD2, "Plan-mix weighted; RevenueCat 2026 NA top quartile is $44+."),
        (8, "Install → payer", "%", f"={A['conv']}", PCT, "Assumptions."),
        (9, "Revenue per install (RPI), first year", "$", "=C7*C8", USD2, "Payer revenue × conversion."),
        (10, "Blended platform + payment fee rate", "%", f"=(1-{A['web_share']})*{A['apple_sbp']}+{A['web_share']}*{A['stripe_fee']}+{A['rc_fee']}", PCT, "Apple SBP on in-app, card fees on web, RevenueCat."),
        (11, "Net revenue per install", "$", "=C9*(1-C10)", USD2, "RPI after fees."),
        (12, "AI cost per active user per month", "$",
         f"=30*({A['photos_per_day']}*CHOOSE({A['ai_tier']},{A['cost_photo_1']},{A['cost_photo_2']},{A['cost_photo_3']})+{A['msgs_per_day']}*CHOOSE({A['ai_tier']},{A['cost_msg_1']},{A['cost_msg_2']},{A['cost_msg_3']}))", USD2, "Depends on the AI tier selected."),
        (14, "Views per creator video (steady state, Mar 2027)", "views", f"=Monthly_Inputs!H9*{A['reach_mult']}", NUM, "Monthly_Inputs row 9 × reach."),
        (15, "Cost per creator video (incl. retainer uplift)", "$", f"=({A['creator_base']}+MIN({A['creator_cap']},MAX(0,C14-{A['creator_floor']})/1000*{A['creator_bonus']}))*(1+Monthly_Inputs!H19)", USD2, "($20 + $1 per 1,000 views above 5,000, cap $250) × (1 + retainer uplift)."),
        (16, "Creator cost per 1,000 views", "$", "=C15/(C14/1000)", USD2, "Target ≈ $1.25–1.50."),
        (17, "Creator installs per 1,000 views", "installs", f"={A['installs_per_1k_creator']}", NUM2, "Assumptions (key driver)."),
        (18, "Creator cost per install", "$", "=C16/C17", USD2, "Target ≤ $1.00."),
        (19, "Revenue per 1,000 creator views (first year)", "$", "=C17*C9", USD2, "Gate 2 floor $3, target $4+."),
        (20, "Contribution per creator install (first year)", "$", "=C11-C18", USD2, "Net RPI − creator cost per install (before AI)."),
        (21, "Break-even creator installs per 1,000 views", "installs", "=C16/C11", NUM2, "Below this, creators lose money."),
        (23, "Paid cost per install", "$", f"={A['paid_cpi']}", USD2, "Assumptions."),
        (24, "Contribution per paid install (first year)", "$", "=C11-C23", USD2, "Net RPI − CPI."),
        (25, "Paid ads profitable? (1 = yes)", "flag", "=IF(C11>C23,1,0)", NUM, "Switches paid ads on/off in Costs."),
        (26, "Gate 2 passes? (1 = yes)", "flag", f"=IF(C19>={A['g2_floor']},1,0)", NUM, "Revenue per 1,000 creator views ≥ the Gate 2 floor; otherwise creators are held (Acquisition row 24)."),
        (27, "First-year net revenue ÷ creator cost per install", "x", "=IF(C18=0,0,C11/C18)", MULT, "LTV/CAC (first year only)."),
        (28, "First-year net revenue ÷ paid CPI", "x", "=IF(C23=0,0,C11/C23)", MULT, "LTV/CAC (first year only)."),
    ]
    for r, label, unit, f, fmt, how in ue_rows:
        ue.cell(row=r, column=1, value=label).font = F_BASE
        ue.cell(row=r, column=2, value=unit).font = F_SUB
        style_cell(ue.cell(row=r, column=3, value=f), F_BOLD if r in (9, 19, 25, 26) else F_BASE, fmt, fill=FILL_KEY if r in (9, 19) else None)
        ue.cell(row=r, column=4, value=how).font = F_SUB
    ue.column_dimensions["A"].width = 52
    ue.column_dimensions["B"].width = 12
    ue.column_dimensions["C"].width = 14
    ue.column_dimensions["D"].width = 70

    # ============================ Summary
    su = ws["Summary"]
    title(su, "PillPath — $200 → $1M plan: summary", "All values are live formulas for the scenario selected on Assumptions!B4.")
    header_row(su, 3, ["Output", "Value", "Note"])
    s_rows = [
        (4, "Scenario", "=Assumptions!B5", None, ""),
        (5, "AI model tier", f'=CHOOSE({A["ai_tier"]},"Smallest","Mid","Largest")', None, "Assumptions!B6"),
        (6, "12-month revenue", f"=PnL!{LAST}15", USD, "Oct 2026 – Sep 2027"),
        (7, "Month cumulative revenue passes $1M", f'=IF(COUNTIF(PnL!{FIRST}15:{LAST}15,"<1000000")=12,"Not within 12 months",INDEX(PnL!{FIRST}3:{LAST}3,1,COUNTIF(PnL!{FIRST}15:{LAST}15,"<1000000")+1))', None, ""),
        (8, "Month-12 revenue (Sep 2027)", f"=PnL!{LAST}14", USD, "Run-rate going into year two"),
        (9, "12-month net revenue (after Apple, card and RevenueCat fees)", f"=SUM(PnL!{FIRST}22:{LAST}22)", USD, ""),
        (10, "12-month operating profit", f"=PnL!{LAST}36", USD, ""),
        (11, "Operating margin (12 months)", f"=IF(PnL!{LAST}15=0,0,PnL!{LAST}36/PnL!{LAST}15)", PCT, ""),
        (12, "Lowest month-end cash", f"=MIN(CashFlow!{FIRST}20:{LAST}20)", USD, "Must stay ≥ 0; tightest in Oct–Nov and in months with no Apple payout (Feb, May, Aug)"),
        (13, "Cash at end of month 12", f"=CashFlow!{LAST}20", USD, "Before the tax reserve"),
        (14, "Cash collected in 12 months", f"=CashFlow!{LAST}24", USD, "Apple pays in arrears"),
        (15, "Total installs", f"=SUM(Acquisition!{FIRST}22:{LAST}22)", NUM, ""),
        (16, "New payers", f"=SUM(Cohorts!{FIRST}5:{LAST}5)", NUM, ""),
        (17, "Active paying users at month 12", f"=Cohorts!{LAST}76", NUM, ""),
        (18, "Active clinics at month 12", f"=Acquisition!{LAST}20", NUM1, ""),
        (19, "Revenue per install (first year)", "=UnitEconomics!C9", USD2, ""),
        (20, "Revenue per 1,000 creator views", "=UnitEconomics!C19", USD2, "Gate 2: floor $3, target $4+"),
        (21, "Creator cost per install", "=UnitEconomics!C18", USD2, "Target ≤ $1.00"),
        (22, "Paid ads profitable in this scenario?", '=IF(UnitEconomics!C25=1,"Yes","No — paid ads stay off")', None, ""),
        (23, "Apple proceeds earned but not yet paid at month 12", f"=CashFlow!{LAST}25", USD, "Arrives Oct–Dec 2027"),
        (24, "Creator pay owed at month 12", f"=CashFlow!{LAST}27", USD, "Paid on the creator calendar"),
    ]
    for r, label, f, fmt, note in s_rows:
        su.cell(row=r, column=1, value=label).font = F_BASE
        c = su.cell(row=r, column=2, value=f)
        style_cell(c, F_BOLD, fmt, fill=FILL_KEY if r in (6, 7) else None)
        su.cell(row=r, column=3, value=note).font = F_SUB
    header_row(su, 25, ["Month", "Installs", "New payers", "Active payers", "Revenue", "Cumulative revenue", "Operating profit", "Closing cash"])
    for t, c in enumerate(MC):
        r = 26 + t
        vals = [f"=PnL!{c}3", f"=Acquisition!{c}22", f"=Cohorts!{c}5", f"=Cohorts!{c}76", f"=PnL!{c}14", f"=PnL!{c}15", f"=PnL!{c}35", f"=CashFlow!{c}20"]
        fmts = [None, NUM, NUM, NUM, USD, USD, USD, USD]
        for j, (v, fm) in enumerate(zip(vals, fmts)):
            style_cell(su.cell(row=r, column=1 + j, value=v), F_LINK if j else F_BOLD, fm)
    r = 38
    style_cell(su.cell(row=r, column=1, value="Total"), F_BOLD, fill=FILL_TOTAL)
    for j, col in enumerate("BCDEFGH"):
        if col in ("B", "C", "E", "G"):
            f = f"=SUM({col}26:{col}37)"
        elif col in ("D", "F", "H"):
            f = f"={col}37"
        style_cell(su.cell(row=r, column=2 + j, value=f), F_BOLD, NUM if col in "BCD" else USD, fill=FILL_TOTAL)
    su.cell(row=40, column=1, value="Checks (should all read OK)").font = F_BOLD
    checks = [
        (41, "Plan mix sums to 100%", f'=IF(ABS({A["mix_annual"]}+{A["mix_monthly"]}+{A["mix_weekly"]}-1)<0.0001,"OK","CHECK")'),
        (42, "Apple and creator payout calendars each sum to 100%",
         f'=IF(AND(SUMPRODUCT(ABS(Monthly_Inputs!{FIRST}{pay_rows["apple"][1]}:{LAST}{pay_rows["apple"][1]}-1))<0.0001,'
         f'SUMPRODUCT(ABS(Monthly_Inputs!{FIRST}{pay_rows["creator"][1]}:{LAST}{pay_rows["creator"][1]}-1))<0.0001),"OK","CHECK")'),
        (43, "Revenue ties to Summary table", f'=IF(ABS(E38-B6)<1,"OK","CHECK")'),
        (44, "Cash never negative", f'=IF(B12>=0,"OK","CHECK — see CashFlow row 21")'),
    ]
    for r, label, f in checks:
        su.cell(row=r, column=1, value=label).font = F_BASE
        style_cell(su.cell(row=r, column=2, value=f), F_BOLD)
    su.column_dimensions["A"].width = 58
    for col in "BCDEFGH":
        su.column_dimensions[col].width = 18
    su.column_dimensions["C"].width = 34

    # ============================ Gates
    ga = ws["Gates"]
    title(ga, "PillPath — gates (docs/11-launch-plan.md §3)", "Type actual results in the yellow column; status updates automatically.")
    header_row(ga, 3, ["Gate", "Date", "Metric", "Pass line", "Plan value", "Actual (type here)", "Status", "If missed"])
    gates = [
        ("G1 content signal", "Sun 18 Oct 2026", "Posts above 100k views (count)", 1, None, "10 more days on hooks; still missing by day 31 → backup niche"),
        ("G1 content signal", "Sun 18 Oct 2026", "Median views per post, best account", 1500, None, ""),
        ("G1 content signal", "Sun 18 Oct 2026", "Waitlist signups", 300, None, ""),
        ("G2 views → money", "Wed 11 Nov 2026", "Install → payer", 0.06, "=UnitEconomics!C8", "10-day paywall sprint; <$2/1k views after → reposition or switch niche"),
        ("G2 views → money", "Wed 11 Nov 2026", "Trial → paid", 0.30, f"={A['trial_conv']}", ""),
        ("G2 views → money", "Wed 11 Nov 2026", "Revenue per 1,000 creator views", 3, "=UnitEconomics!C19", ""),
        ("G3 run-rate", "Sat 26 Dec 2026", "December revenue", 30000, f"=PnL!E14", "<$20k: start app #2 with the same machine; $20–30k: fix the weakest funnel step"),
        ("G3 run-rate", "Sat 26 Dec 2026", "Active creators", 15, "=Acquisition!E24", ""),
        ("G3 run-rate", "Sat 26 Dec 2026", "Creator cost per install", 1.00, "=UnitEconomics!C18", "Lower is better"),
        ("G4 New Year", "Fri 22 Jan 2027", "January revenue", 70000, f"=PnL!F14", "$35–70k: double creators, pause paid; <$35k: launch backup niche"),
    ]
    for i, (g, d, m, pl_, plan, miss) in enumerate(gates):
        r = 4 + i
        ga.cell(row=r, column=1, value=g).font = F_BOLD
        ga.cell(row=r, column=2, value=d).font = F_BASE
        ga.cell(row=r, column=3, value=m).font = F_BASE
        fmt = PCT if isinstance(pl_, float) and pl_ < 1 else (USD2 if "per" in m and "$" not in m and "Revenue per" in m else (USD if "revenue" in m.lower() else NUM))
        if m == "Creator cost per install":
            fmt = USD2
        if m == "Revenue per 1,000 creator views":
            fmt = USD2
        style_cell(ga.cell(row=r, column=4, value=pl_), F_INPUT, fmt)
        style_cell(ga.cell(row=r, column=5, value=plan), F_LINK, fmt)
        style_cell(ga.cell(row=r, column=6, value=None), F_INPUT, fmt, fill=FILL_KEY)
        lower_is_better = m == "Creator cost per install"
        cond = f"F{r}<=D{r}" if lower_is_better else f"F{r}>=D{r}"
        ga.cell(row=r, column=7, value=f'=IF(F{r}="","—",IF({cond},"PASS","MISS"))').font = F_BOLD
        ga.cell(row=r, column=8, value=miss).font = F_SUB
    for col, w in zip("ABCDEFGH", (20, 18, 36, 12, 12, 16, 10, 80)):
        ga.column_dimensions[col].width = w

    # ============================ Actuals
    ac = ws["Actuals"]
    title(ac, "PillPath — weekly actuals", "Enter one row per week (yellow cells). Row 5 is an example of the format — overwrite it with your first real week.")
    cols = ["Week starting", "Installs (App Store Connect)", "Trials started", "New paying users", "Revenue (RevenueCat, net of refunds)",
            "Creator views", "Creator-attributed installs", "Creator spend", "Paid ads spend", "AI spend",
            "Install → payer", "Revenue per install", "Revenue per 1,000 creator views", "Creator cost per install", "Notes"]
    header_row(ac, 4, cols)
    example = [datetime.datetime(2026, 10, 19), 850, 210, 64, 2400, 380000, 610, 520, 0, 21]
    for r in range(5, 5 + 52):
        for j in range(10):
            c = ac.cell(row=r, column=1 + j, value=(example[j] if r == 5 else None))
            fmt = ["yyyy-mm-dd", NUM, NUM, NUM, USD, NUM, NUM, USD, USD, USD][j]
            style_cell(c, F_INPUT, fmt, fill=FILL_KEY)
        ac.cell(row=r, column=11, value=f'=IF(OR(B{r}="",B{r}=0),"",D{r}/B{r})').number_format = PCT
        ac.cell(row=r, column=12, value=f'=IF(OR(B{r}="",B{r}=0),"",E{r}/B{r})').number_format = USD2
        ac.cell(row=r, column=13, value=f'=IF(OR(F{r}="",F{r}=0,B{r}=0),"",G{r}*(E{r}/B{r})/(F{r}/1000))').number_format = USD2
        ac.cell(row=r, column=14, value=f'=IF(OR(G{r}="",G{r}=0),"",H{r}/G{r})').number_format = USD2
        for j in range(11, 15):
            ac.cell(row=r, column=j).font = F_BASE
    ac.cell(row=5, column=15, value="Example row — replace with week 1 actuals").font = F_SUB
    ac.cell(row=58, column=1, value="Plan vs actual by month. A week counts in the month its start date falls in; variance stays blank until that month has actuals.").font = F_SUB
    header_row(ac, 59, ["Month", "Month start", "Plan revenue", "Actual revenue", "Variance", "Plan installs", "Actual installs", "Variance"])
    for t, c in enumerate(MC):
        r = 60 + t
        ac.cell(row=r, column=1, value=f"=PnL!{c}3").font = F_LINK
        style_cell(ac.cell(row=r, column=2, value=f"=DATE({2026 if t < 3 else 2027},{(10 + t - 1) % 12 + 1},1)"), F_BASE, "yyyy-mm-dd")
        in_month = f'$A$5:$A$56,">="&B{r},$A$5:$A$56,"<="&EOMONTH(B{r},0)'
        style_cell(ac.cell(row=r, column=3, value=f"=PnL!{c}14"), F_LINK, USD)
        style_cell(ac.cell(row=r, column=4, value=f"=SUMIFS($E$5:$E$56,{in_month})"), F_BASE, USD)
        style_cell(ac.cell(row=r, column=5, value=f'=IF(OR(C{r}=0,D{r}=0),"",D{r}/C{r}-1)'), F_BASE, PCT)
        style_cell(ac.cell(row=r, column=6, value=f"=Acquisition!{c}22"), F_LINK, NUM)
        style_cell(ac.cell(row=r, column=7, value=f"=SUMIFS($B$5:$B$56,{in_month})"), F_BASE, NUM)
        style_cell(ac.cell(row=r, column=8, value=f'=IF(OR(F{r}=0,G{r}=0),"",G{r}/F{r}-1)'), F_BASE, PCT)
    for j, w in enumerate((14, 14, 12, 12, 16, 12, 14, 12, 12, 10, 12, 12, 14, 12, 40)):
        ac.column_dimensions[get_column_letter(1 + j)].width = w
    ac.freeze_panes = "B5"

    # ============================ README
    rd = ws["README"]
    title(rd, "PillPath — 12-month financial model", "Driver-based model for the $200 → $1M plan. Companion doc: pillpath/docs/15-financial-model.md")
    lines = [
        ("How to use", True),
        ("1. Pick a scenario on Assumptions!B4 (1 Bear, 2 Base, 3 Bull) and the AI model tier on B6. Everything recalculates.", False),
        ("2. Change any blue input on Assumptions or Monthly_Inputs. Yellow cells are the levers that matter most.", False),
        ("3. Read the answer on Summary. Check that every row under 'Checks' says OK and that cash never goes negative.", False),
        ("4. Each week, type real numbers into Actuals (yellow) and gate results into Gates. Compare plan vs actual.", False),
        ("", False),
        ("Colour code", True),
        ("Blue text = hard-coded input · Black = formula · Green = link to another sheet · Yellow fill = key lever or cell to fill in.", False),
        ("", False),
        ("Sheet map", True),
        ("Summary — headline outputs and the month-by-month table.", False),
        ("Assumptions — scenario levers (Bear/Base/Bull) and constants, each with its source.", False),
        ("Monthly_Inputs — month-by-month drivers (creators, views, budgets, promos), retention curves and cost schedules.", False),
        ("Acquisition — installs by channel (creators, brand accounts, community, organic, paid, clinic patients).", False),
        ("Cohorts — new payers by plan and the renewal matrices that turn them into monthly revenue.", False),
        ("PnL — revenue, platform fees, cost of revenue, operating costs, operating profit, tax reserve (memo).", False),
        ("Costs — scheduled costs, costs that switch on as revenue grows, one-time costs, and the on/off switches.", False),
        ("CashFlow — Apple pays ~33 days after each Apple fiscal month (calendar on Monthly_Inputs); creators are paid the day after; closing cash each month.", False),
        ("UnitEconomics — revenue per install, creator and paid unit economics, break-even funnel rates.", False),
        ("Gates — the four decision gates with pass lines, plan values and your actuals.", False),
        ("Actuals — weekly tracker and plan-vs-actual by month.", False),
        ("Scenarios / Sensitivity — snapshot tables produced by recalculating this workbook with different inputs (values, dated).", False),
        ("", False),
        ("Definitions", True),
        ("Revenue = what customers paid for subscriptions, net of refunds, plus Clinic Edition fees. It is the number the $1M target refers to.", False),
        ("Net revenue = revenue after Apple's commission, card processing and RevenueCat. Operating profit = net revenue − cost of revenue − operating costs.", False),
        ("Months are calendar months: M1 = Oct 2026 (launch 20 Oct) … M12 = Sep 2027.", False),
        ("", False),
        ("Not financial or tax advice. Every assumption is an estimate; replace them with your actuals as soon as you have them.", False),
    ]
    for i, (text, bold) in enumerate(lines):
        c = rd.cell(row=4 + i, column=1, value=text)
        c.font = F_BOLD if bold else F_BASE
    rd.column_dimensions["A"].width = 140

    # Scenarios / Sensitivity placeholders (filled after recalculation)
    for n in ("Scenarios", "Sensitivity"):
        title(ws[n], f"PillPath — {n.lower()} (snapshot)", "Values produced by recalculating this workbook; regenerate with pillpath/finance/build_workbook.py.")
        ws[n].column_dimensions["A"].width = 44
        for col in "BCDEFGHIJ":
            ws[n].column_dimensions[col].width = 16

    # default font everywhere
    for s in wb.worksheets:
        for row in s.iter_rows():
            for c in row:
                if c.font is None or c.font.name != FONT:
                    c.font = Font(name=FONT, size=c.font.size if c.font and c.font.size else 10,
                                  bold=c.font.bold if c.font else False, italic=c.font.italic if c.font else False,
                                  color=c.font.color if c.font else None)
    wb.save(path)


# ------------------------------------------------------------------ recalc + snapshots
def recalc(path: pathlib.Path, script: pathlib.Path) -> dict:
    out = subprocess.run([sys.executable, str(script), str(path), "300"], capture_output=True, text=True)
    start = out.stdout.find("{")
    if start < 0:
        return {"error": (out.stdout + out.stderr).strip()}
    return json.loads(out.stdout[start:])


def read_summary(path: pathlib.Path) -> dict:
    wb = load_workbook(path, data_only=True)
    su = wb["Summary"]
    keys = {6: "revenue_12m", 7: "month_1m", 8: "revenue_m12", 9: "net_revenue_12m", 10: "op_profit_12m", 11: "op_margin",
            12: "min_cash", 13: "end_cash", 14: "cash_collected", 15: "installs", 16: "new_payers", 17: "active_payers_m12",
            18: "clinics_m12", 19: "rpi", 20: "rev_per_1k_views", 21: "creator_cpi", 22: "paid_ok",
            23: "apple_receivable_m12", 24: "creator_payable_m12"}
    return {v: su.cell(row=k, column=2).value for k, v in keys.items()}


def variant(path_in: pathlib.Path, path_out: pathlib.Path, script: pathlib.Path, **cells) -> dict:
    wb = load_workbook(path_in)
    sa = wb["Assumptions"]
    for addr, val in cells.items():
        sa[addr] = val
    wb.save(path_out)
    res = recalc(path_out, script)
    if res.get("status") != "success":
        raise SystemExit(f"recalc failed for {cells}: {res}")
    return read_summary(path_out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--recalc-script", default=None)
    args = ap.parse_args()
    script = pathlib.Path(args.recalc_script) if args.recalc_script else None
    if script is None:
        cands = list(pathlib.Path("/root/.claude/skills").rglob("xlsx/scripts/recalc.py"))
        if not cands:
            raise SystemExit("recalc.py not found; pass --recalc-script")
        script = cands[0]
    build(OUT)
    res = recalc(OUT, script)
    print("recalc:", json.dumps(res))
    if res.get("status") != "success":
        raise SystemExit(1)

    tmp = pathlib.Path(tempfile.mkdtemp())
    scen = {}
    for s_idx, name in ((1, "Bear"), (2, "Base"), (3, "Bull")):
        scen[name] = variant(OUT, tmp / f"s{s_idx}.xlsx", script, B4=s_idx)
    tiers = {}
    for tier, name in ((1, "Smallest"), (2, "Mid"), (3, "Largest")):
        tiers[name] = variant(OUT, tmp / f"t{tier}.xlsx", script, B4=2, B6=tier)
    grid_i = [1.0, 1.5, 2.0, 2.5, 3.0]
    grid_c = [0.06, 0.075, 0.09, 0.105, 0.12]
    sens = {}
    for ci in grid_c:
        for ii in grid_i:
            sens[(ci, ii)] = variant(OUT, tmp / f"g{ci}_{ii}.xlsx", script, B4=2, B8=ci, B9=ii)
    shock_levels = [0.5, 0.75, 1.0, 1.25]
    shocks = {m: variant(OUT, tmp / f"m{m}.xlsx", script, B4=2, B7=m) for m in shock_levels}
    py_half = ref.run(2, install_mult=0.5)
    if abs(shocks[0.5]["revenue_12m"] - py_half["cum_rev"][-1]) > 1:
        raise SystemExit(f"MISMATCH install shock: {shocks[0.5]['revenue_12m']} vs {py_half['cum_rev'][-1]}")

    # cross-check Base vs reference python model
    base_py = ref.run(2)
    checks = {
        "revenue_12m": (scen["Base"]["revenue_12m"], base_py["cum_rev"][-1]),
        "op_profit_12m": (scen["Base"]["op_profit_12m"], base_py["cum_ebitda"][-1]),
        "min_cash": (scen["Base"]["min_cash"], min(base_py["closing_cash"])),
        "end_cash": (scen["Base"]["end_cash"], base_py["closing_cash"][-1]),
        "installs": (scen["Base"]["installs"], sum(base_py["total_installs"])),
        "apple_receivable_m12": (scen["Base"]["apple_receivable_m12"], base_py["apple_receivable"][-1]),
        "creator_payable_m12": (scen["Base"]["creator_payable_m12"], base_py["creator_payable"][-1]),
    }
    bad = {k: v for k, v in checks.items() if abs(v[0] - v[1]) > max(1.0, 1e-6 * abs(v[1]))}
    print("cross-check (workbook, python):", json.dumps(checks, default=float))
    if bad:
        raise SystemExit(f"MISMATCH: {bad}")
    for name in ("Bear", "Bull"):
        py = ref.run(1 if name == "Bear" else 3)
        for key, pyv in (("revenue_12m", py["cum_rev"][-1]), ("min_cash", min(py["closing_cash"])),
                         ("op_profit_12m", py["cum_ebitda"][-1])):
            if abs(scen[name][key] - pyv) > 1:
                raise SystemExit(f"MISMATCH {name} {key}: {scen[name][key]} vs {pyv}")

    # write snapshots into the final workbook
    wb = load_workbook(OUT)
    sc = wb["Scenarios"]
    metrics = [("revenue_12m", "12-month revenue", USD), ("month_1m", "Month revenue passes $1M", None),
               ("revenue_m12", "Month-12 revenue", USD), ("op_profit_12m", "12-month operating profit", USD),
               ("op_margin", "Operating margin", PCT), ("min_cash", "Lowest month-end cash", USD),
               ("end_cash", "Cash at month 12", USD), ("installs", "Total installs", NUM), ("new_payers", "New payers", NUM),
               ("active_payers_m12", "Active payers at month 12", NUM), ("rpi", "Revenue per install", USD2),
               ("rev_per_1k_views", "Revenue per 1,000 creator views", USD2), ("paid_ok", "Paid ads profitable?", None),
               ("apple_receivable_m12", "Apple proceeds earned but unpaid at month 12", USD),
               ("creator_payable_m12", "Creator pay owed at month 12", USD)]
    sc["A3"] = "Snapshot date: 2026-09-23. Change Assumptions!B4 to see any scenario live."
    sc["A3"].font = F_SUB
    header_row(sc, 5, ["Metric", "Bear", "Base", "Bull"])
    for i, (key, label, fmt) in enumerate(metrics):
        r = 6 + i
        sc.cell(row=r, column=1, value=label).font = F_BASE
        for j, name in enumerate(("Bear", "Base", "Bull")):
            style_cell(sc.cell(row=r, column=2 + j, value=scen[name][key]), F_BASE, fmt)
    r0 = 6 + len(metrics) + 2
    sc.cell(row=r0, column=1, value="Base scenario by AI model tier").font = F_BOLD
    header_row(sc, r0 + 1, ["Metric", "Smallest tier", "Mid tier", "Largest tier"])
    for i, (key, label, fmt) in enumerate([("op_profit_12m", "12-month operating profit", USD), ("op_margin", "Operating margin", PCT),
                                            ("end_cash", "Cash at month 12", USD)]):
        r = r0 + 2 + i
        sc.cell(row=r, column=1, value=label).font = F_BASE
        for j, name in enumerate(("Smallest", "Mid", "Largest")):
            style_cell(sc.cell(row=r, column=2 + j, value=tiers[name][key]), F_BASE, fmt)
    se = wb["Sensitivity"]
    se["A3"] = "12-month revenue (Base scenario) by creator installs per 1,000 views (columns) and install → payer conversion (rows). Snapshot 2026-09-23."
    se["A3"].font = F_SUB
    header_row(se, 5, ["Install → payer  \\  creator installs per 1k views"] + [f"{x:.1f}" for x in grid_i])
    for i, ci in enumerate(grid_c):
        r = 6 + i
        style_cell(se.cell(row=r, column=1, value=ci), F_BOLD, PCT)
        for j, ii in enumerate(grid_i):
            v = sens[(ci, ii)]["revenue_12m"]
            c = se.cell(row=r, column=2 + j, value=v)
            style_cell(c, F_BOLD if v >= 1_000_000 else F_BASE, USD, fill=FILL_SECTION if v >= 1_000_000 else None)
    se.cell(row=12, column=1, value="Shaded = at least $1M of revenue within 12 months.").font = F_SUB
    header_row(se, 14, ["Install → payer  \\  creator installs per 1k views"] + [f"{x:.1f}" for x in grid_i])
    se.cell(row=13, column=1, value="Lowest month-end cash in the same grid").font = F_BOLD
    for i, ci in enumerate(grid_c):
        r = 15 + i
        style_cell(se.cell(row=r, column=1, value=ci), F_BOLD, PCT)
        for j, ii in enumerate(grid_i):
            style_cell(se.cell(row=r, column=2 + j, value=sens[(ci, ii)]["min_cash"]), F_BASE, USD)
    se.cell(row=21, column=1, value="Install volume shock (Base): every consumer install channel × the multiplier (Assumptions!B7)").font = F_BOLD
    se.cell(row=22, column=1, value="Use it for a platform shock, e.g. TikTok limiting reach for GLP-1 content (docs/11 §7).").font = F_SUB
    header_row(se, 23, ["Install multiplier", "12-month revenue", "Month passing $1M", "Lowest month-end cash", "Cash at month 12", "Total installs"])
    for i, m in enumerate(shock_levels):
        r = 24 + i
        d = shocks[m]
        style_cell(se.cell(row=r, column=1, value=m), F_BOLD, MULT)
        style_cell(se.cell(row=r, column=2, value=d["revenue_12m"]), F_BOLD if d["revenue_12m"] >= 1_000_000 else F_BASE, USD,
                   fill=FILL_SECTION if d["revenue_12m"] >= 1_000_000 else None)
        style_cell(se.cell(row=r, column=3, value=d["month_1m"]), F_BASE)
        style_cell(se.cell(row=r, column=4, value=d["min_cash"]), F_BASE, USD)
        style_cell(se.cell(row=r, column=5, value=d["end_cash"]), F_BASE, USD)
        style_cell(se.cell(row=r, column=6, value=d["installs"]), F_BASE, NUM)
    wb.save(OUT)
    res = recalc(OUT, script)
    print("final recalc:", json.dumps(res))
    summary = {"Bear": scen["Bear"], "Base": scen["Base"], "Bull": scen["Bull"], "tiers": tiers,
               "sensitivity": {f"{k[0]}|{k[1]}": v["revenue_12m"] for k, v in sens.items()},
               "sensitivity_min_cash": {f"{k[0]}|{k[1]}": v["min_cash"] for k, v in sens.items()},
               "install_shock": {str(m): shocks[m] for m in shock_levels}}
    (HERE / "snapshot.json").write_text(json.dumps(summary, indent=1, default=float))
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
