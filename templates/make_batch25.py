"""Round 30 spreadsheet products into products/. Run: python3 make_batch25.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(30)
def kpis(ws, rows, start=4, wa=28, wb_=14):
    for r, (a, f, nf_) in enumerate(rows, start):
        ws[f"A{r}"] = a; ws[f"B{r}"] = f; ws[f"B{r}"].number_format = nf_; ws[f"A{r}"].font = Font(bold=True); ws[f"B{r}"].fill = SOFT
    ws.column_dimensions["A"].width = wa; ws.column_dimensions["B"].width = wb_
def inputs(ws, rows, start=4, color="DBE4FF"):
    for r, (n, v, f) in enumerate(rows, start):
        ws[f"A{r}"] = n; ws[f"A{r}"].font = Font(bold=True)
        if v is not None: ws[f"B{r}"] = v; ws[f"B{r}"].fill = PatternFill("solid", fgColor=color)
        if f: ws[f"B{r}"].number_format = f

from openpyxl.chart import LineChart
def months_table(ws, row, specs, year_ref="$B$3"):
    """specs: list of (header, fmt, formula-template with {m1},{m2} date expressions)."""
    header(ws, ["Month"] + [h for h, _, _ in specs], [ws.column_dimensions["A"].width or 30] + [13] * len(specs), row=row, freeze=False)
    for i, m in enumerate(MONTHS):
        r = row + 1 + i; ws[f"A{r}"] = m
        for j, (_, nf_, f) in enumerate(specs):
            c = L(2 + j); ws[f"{c}{r}"] = "=" + f.format(m1=f"DATE({year_ref},{i + 1},1)", m2=f"DATE({year_ref},{i + 2},1)", r=r); ws[f"{c}{r}"].number_format = nf_



def year_cell(db):
    db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
DAYS = '"Mon","Tue","Wed","Thu","Fri","Sat","Sun"'
def wkday(ref): return f'CHOOSE(WEEKDAY({ref},2),{DAYS})'

# 1. Intermittent fasting tracker
C = "7048E8"; title, header = kit(C); wb = Workbook(); fa = wb.active; fa.title = "Fasts"
title(fa, "Fasting log", "One row per fast, oldest first. Hours, target hit and streak fill in. Green = target reached.")
header(fa, ["Start date", "Start time", "End date", "End time", "Plan", "Target hours", "Hours fasted", "Hit target?", "Energy (1-5)", "Hunger (1-5)", "Notes", "Streak", "Day"], [11, 9, 11, 9, 9, 9, 9, 9, 9, 9, 26, 8, 7])
r = 4; d = today - dt.timedelta(days=200)
while d < today:
    if random.random() < 0.82:
        plan = random.choices(["16:8", "18:6", "20:4", "24h", "14:10"], [60, 20, 6, 3, 8])[0]
        tgt = {"16:8": 16, "18:6": 18, "20:4": 20, "24h": 24, "14:10": 14}[plan]
        st = dt.time(random.choice([19, 20, 20, 21]), random.choice([0, 15, 30, 45]))
        hrs = tgt + random.uniform(-2.2, 1.5) if random.random() < 0.2 else tgt + random.uniform(0, 1.2)
        start = dt.datetime.combine(d, st); end = start + dt.timedelta(hours=hrs); end = end.replace(minute=(end.minute // 5) * 5, second=0, microsecond=0)
        fa[f"A{r}"], fa[f"B{r}"], fa[f"C{r}"], fa[f"D{r}"], fa[f"E{r}"] = start.date(), start.time(), end.date(), end.time(), plan
        fa[f"I{r}"] = random.choice([3, 3, 4, 4, 4, 5, 2]); fa[f"J{r}"] = random.choice([1, 2, 2, 3, 3, 4])
        if random.random() < 0.06: fa[f"K{r}"] = random.choice(["Busy day, easy", "Late dinner out", "Workout fasted", "Felt great", "Headache late on"])
        r += 1
    d += dt.timedelta(days=1)
for rr in range(4, 5004):
    for x in "AC": fa[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "BD": fa[f"{x}{rr}"].number_format = "hh:mm"
    fa[f"F{rr}"] = f'=IF(E{rr}="","",IFERROR(VLOOKUP(E{rr},Settings!$A$10:$B$20,2,FALSE),""))'
    fa[f"G{rr}"] = f'=IF(OR(A{rr}="",C{rr}=""),"",ROUND(((C{rr}+D{rr})-(A{rr}+B{rr}))*24,1))'; fa[f"G{rr}"].number_format = "0.0"
    fa[f"H{rr}"] = f'=IF(OR(G{rr}="",F{rr}=""),"",IF(G{rr}>=F{rr},"Yes","No"))'
    fa[f"L{rr}"] = f'=IF(A{rr}="","",IF(H{rr}="Yes",1,0))' if rr == 4 else f'=IF(A{rr}="","",IF(H{rr}="Yes",N(L{rr - 1})+1,0))'
    fa[f"M{rr}"] = f'=IF(A{rr}="","",{wkday(f"A{rr}")})'
dv(fa, "=Settings!$A$10:$A$20", "E4:E5003"); dv(fa, '"1,2,3,4,5"', "I4:J5003")
fa.conditional_formatting.add("H4:H5003", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
fa.conditional_formatting.add("H4:H5003", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFE3E3")))
fa.freeze_panes = "A4"
we = wb.create_sheet("Weight", 1); title(we, "Weight & measurements", "Weigh in once a week, same time of day. Change since your first entry fills in.")
header(we, ["Date", "Weight", "Waist", "Change since start", "Notes"], [11, 9, 9, 12, 26]); w = 84.0; d = today - dt.timedelta(days=196); r = 4
while d <= today:
    we[f"A{r}"], we[f"B{r}"], we[f"C{r}"] = d, round(w, 1), round(w * 1.08 - 2, 1); w -= random.uniform(-0.2, 0.55); d += dt.timedelta(days=7); r += 1
for rr in range(4, 1004):
    we[f"A{rr}"].number_format = "dd mmm yy"
    we[f"D{rr}"] = f'=IF(OR(B{rr}="",$B$4=""),"",B{rr}-$B$4)'; we[f"D{rr}"].number_format = '+0.0;-0.0;0.0'
se = wb.create_sheet("Settings"); title(se, "Settings", "Your goals, and the plans you use (add your own plan names and target hours).")
inputs(se, [("Goal weight", 76, "0.0"), ("Fasts per week goal", 6, "0"), ("Weight unit", "kg", "@")], start=4); se.column_dimensions["A"].width = 26
se["A9"] = "Plan"; se["B9"] = "Target hours"
for c in "AB": se[f"{c}9"].font = Font(bold=True)
for i, (p, h) in enumerate([("14:10", 14), ("16:8", 16), ("18:6", 18), ("20:4", 20), ("OMAD", 23), ("24h", 24), ("36h", 36)]): se[f"A{10 + i}"], se[f"B{10 + i}"] = p, h
db = wb.create_sheet("Dashboard", 0); title(db, "Fasting Dashboard", "Your last 7 and 30 days, streaks and weight. Pick a year for the monthly table."); year_cell(db)
L30 = 'Fasts!$A$4:$A$5003,">"&TODAY()-30'
kpis(db, [("Fasts logged (all time)", "=COUNT(Fasts!A4:A5003)", "0"), ("Fasts in the last 7 days", '=COUNTIFS(Fasts!$A$4:$A$5003,">"&TODAY()-7)', "0"),
          ("Weekly goal", "=Settings!B5", "0"), ("Fasts in the last 30 days", f"=COUNTIFS({L30})", "0"),
          ("Target hit rate (30 days)", f'=IFERROR(COUNTIFS({L30},Fasts!$H$4:$H$5003,"Yes")/B8,0)', "0%"), ("Average hours (30 days)", f'=IFERROR(AVERAGEIFS(Fasts!$G$4:$G$5003,{L30}),0)', "0.0"),
          ("Longest fast (hours)", "=MAX(Fasts!G4:G5003)", "0.0"), ("Total hours fasted", "=SUM(Fasts!G4:G5003)", "#,##0"),
          ("Current streak (targets hit in a row)", '=IFERROR(INDEX(Fasts!L4:L5003,COUNT(Fasts!A4:A5003)),0)', "0"), ("Best streak", "=MAX(Fasts!L4:L5003)", "0"),
          ("Average energy (30 days)", f'=IFERROR(AVERAGEIFS(Fasts!$I$4:$I$5003,{L30}),0)', "0.0"), ("Average hunger (30 days)", f'=IFERROR(AVERAGEIFS(Fasts!$J$4:$J$5003,{L30}),0)', "0.0"),
          ("Starting weight", '=IF(Weight!B4="","",Weight!B4)', "0.0"), ("Latest weight", '=IFERROR(INDEX(Weight!B4:B1003,COUNT(Weight!B4:B1003)),"")', "0.0"),
          ("Change so far", '=IFERROR(B18-B17,"")', '+0.0;-0.0;0.0'), ("Still to go to goal", '=IFERROR(MAX(B18-Settings!B4,0),"")', "0.0"),
          ("Your best day (longest average)", '=IFERROR(INDEX(D24:D30,MATCH(MAX(F24:F30),F24:F30,0)),"")', "@")], start=5, wa=34, wb_=12)
db["B18"].font = Font(bold=True, size=13, color=C)
for c, t in zip("DEF", ["Day", "Fasts", "Average hours"]): db[f"{c}23"] = t; db[f"{c}23"].font = Font(bold=True)
for i, dn in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
    rr = 24 + i; db[f"D{rr}"] = dn; db[f"E{rr}"] = f'=COUNTIF(Fasts!$M$4:$M$5003,D{rr})'; db[f"F{rr}"] = f'=IFERROR(AVERAGEIFS(Fasts!$G$4:$G$5003,Fasts!$M$4:$M$5003,D{rr}),0)'; db[f"F{rr}"].number_format = "0.0"
db.column_dimensions["D"].width = 10; db.column_dimensions["F"].width = 13
months_table(db, 34, [("Fasts", "0", "COUNTIFS(Fasts!$A$4:$A$5003,\">=\"&{m1},Fasts!$A$4:$A$5003,\"<\"&{m2})"), ("Avg hours", "0.0", "IFERROR(AVERAGEIFS(Fasts!$G$4:$G$5003,Fasts!$A$4:$A$5003,\">=\"&{m1},Fasts!$A$4:$A$5003,\"<\"&{m2}),0)")])
db.column_dimensions["A"].width = 34
lc = LineChart(); lc.title = "Weight"; lc.height = 7; lc.width = 15; lc.legend = None
lc.add_data(Reference(we, min_col=2, min_row=3, max_row=3 + 29), titles_from_data=True); lc.set_categories(Reference(we, min_col=1, min_row=4, max_row=3 + 29)); db.add_chart(lc, "H3")
bc = BarChart(); bc.title = "Fasts per month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=34, max_row=46), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=35, max_row=46)); db.add_chart(bc, "H18")
howto(wb, C, ["1. Fasts: one row per fast, oldest first: start date and time, end date and time, and the plan (16:8, 18:6, OMAD and so on). Hours fasted, target hit and your streak fill in. Rate energy and hunger 1-5 if you like.",
              "2. Times: type them as 20:00 or 8:30 PM. A fast that ends the next morning just has the next day's date as its end date.",
              "3. Weight: weigh in once a week; change since your first entry fills in. Settings: goal weight, fasts per week goal and your plans (add any plan with its target hours).",
              "4. Dashboard: fasts in the last 7 and 30 days, target hit rate, average and longest fast, total hours, current and best streak, energy and hunger, weight progress and your best day, with charts.",
              "5. This is a log, not medical advice. Check with your doctor before fasting if you're pregnant, diabetic, on medication or have a history of eating disorders. Delete the sample data first."])
wb.save(OUT / "Intermittent-Fasting-Tracker.xlsx")

# 2. Student loan payoff calculator
C = "0B7285"; title, header = kit(C); wb = Workbook(); lo = wb.active; lo.title = "Loans"
title(lo, "Your loans", "Up to 5 loans. Enter today's balance, interest rate and minimum monthly payment. Minimum-only payoff time and interest fill in.")
header(lo, ["Loan", "Balance now", "Interest rate (yearly)", "Minimum payment", "Monthly interest now", "Payoff order", "Months on minimums", "Interest on minimums (about)", "Paid off (with your plan)"], [20, 12, 11, 11, 11, 9, 11, 13, 14])
for i, (n, b, rt, mn) in enumerate([("Undergrad loan A", 18500, 0.055, 210), ("Undergrad loan B", 9200, 0.045, 105), ("Grad school loan", 24000, 0.07, 280), ("Private loan", 6500, 0.0925, 120)]):
    lo[f"A{4 + i}"], lo[f"B{4 + i}"], lo[f"C{4 + i}"], lo[f"D{4 + i}"] = n, b, rt, mn
for rr in range(4, 9):
    lo[f"C{rr}"].number_format = "0.00%"
    for x in "BDEH": lo[f"{x}{rr}"].number_format = M
    lo[f"E{rr}"] = f'=IF(A{rr}="","",N(B{rr})*N(C{rr})/12)'; lo[f"J{rr}"] = f"=N(B{rr})*N(C{rr})"
    lo[f"F{rr}"] = (f'=IF(N(B{rr})<=0,"",IF(LEFT(Plan!$B$6,3)="Ava",COUNTIF($C$4:$C$8,">"&C{rr})+COUNTIFS($C$4:C{rr},C{rr},$B$4:B{rr},">0"),'
                    f'COUNTIFS($B$4:$B$8,"<"&B{rr},$B$4:$B$8,">0")+COUNTIF($B$4:B{rr},B{rr})))')
    lo[f"G{rr}"] = f'=IF(N(B{rr})<=0,"",IF(N(D{rr})<=E{rr},"Payment too low",IFERROR(ROUNDUP(NPER(N(C{rr})/12,-D{rr},B{rr}),0),"")))'
    lo[f"H{rr}"] = f'=IF(OR(N(B{rr})<=0,NOT(ISNUMBER(G{rr}))),"",G{rr}*D{rr}-B{rr})'
    lo[f"I{rr}"] = f'=IF(N(B{rr})<=0,"",IFERROR(EDATE(Plan!$B$4,COUNTIF(Schedule!{L(2 + rr - 3)}$8:{L(2 + rr - 3)}$607,">0.005")),""))'; lo[f"I{rr}"].number_format = "mmm yyyy"
lo["A10"] = "Total"; lo["A10"].font = Font(bold=True); lo["B10"] = "=SUM(B4:B8)"; lo["D10"] = "=SUM(D4:D8)"; lo["E10"] = "=SUM(E4:E8)"; lo["H10"] = "=SUM(H4:H8)"
for x in "BDEH": lo[f"{x}10"].number_format = M; lo[f"{x}10"].font = Font(bold=True)
pl = wb.create_sheet("Plan", 1); title(pl, "Your plan", "Blue cells are yours. Extra goes to one loan at a time; when a loan is paid off, its minimum rolls into the next.")
inputs(pl, [("First payment month", dt.date(today.year, today.month, 1), "mmm yyyy"), ("Extra paid each month", 150, M), ("Strategy", "Avalanche (highest rate first)", "@")], start=4); pl.column_dimensions["A"].width = 26; pl.column_dimensions["B"].width = 30
dv(pl, '"Avalanche (highest rate first),Snowball (smallest balance first)"', "B6")
pl["A8"] = "Avalanche saves the most interest. Snowball clears small loans sooner, which some people find more motivating."; pl["A8"].font = Font(italic=True, color="777777")
sc = wb.create_sheet("Schedule", 2); title(sc, "Month-by-month schedule", "Worked out from your Loans and Plan. Don't type here.")
for j in range(5):
    lr = 4 + j
    sc.cell(4, 3 + j, f"=N(Loans!D{lr})"); sc.cell(5, 3 + j, f'=IF(Loans!F{lr}="",99,Loans!F{lr})'); sc.cell(7, 3 + j, f"=N(Loans!B{lr})")
sc["B4"] = "Minimums"; sc["B5"] = "Order"
header(sc, ["Month #", "Month"] + [f"Balance {j + 1}" for j in range(5)] + [f"Paid {j + 1}" for j in range(5)] + [f"Interest {j + 1}" for j in range(5)] + ["Total balance", "Paid this month", "Target", "Freed minimums", "Minimums-only balance"],
       [8, 10] + [11] * 15 + [12, 11, 7, 10, 13], row=6, freeze=False)
sc.freeze_panes = "C7"; sc["A7"] = 0; sc["B7"] = "Start"; sc["R7"] = "=SUM(C7:G7)"; sc["V7"] = "=R7"
for rr in range(8, 608):
    t = rr - 7; sc[f"A{rr}"] = t; sc[f"B{rr}"] = f"=EDATE(Plan!$B$4,{t - 1})"; sc[f"B{rr}"].number_format = "mmm yy"
    sc[f"T{rr}"] = f'=IFERROR(_xlfn.MINIFS($C$5:$G$5,C{rr - 1}:G{rr - 1},">0.005"),0)'
    sc[f"U{rr}"] = f'=SUMIFS($C$4:$G$4,C{rr - 1}:G{rr - 1},"<=0.005")'
    for j in range(5):
        bal, pay, it = L(3 + j), L(8 + j), L(13 + j); lr = 4 + j
        sc[f"{it}{rr}"] = f'=IF({bal}{rr - 1}<=0.005,0,{bal}{rr - 1}*N(Loans!$C${lr})/12)'
        sc[f"{pay}{rr}"] = f'=IF({bal}{rr - 1}<=0.005,0,MIN({bal}{rr - 1}+{it}{rr},{bal}$4+IF({bal}$5=$T{rr},Plan!$B$5+$U{rr},0)))'
        sc[f"{bal}{rr}"] = f'=MAX(0,{bal}{rr - 1}+{it}{rr}-{pay}{rr})'
    sc[f"R{rr}"] = f"=SUM(C{rr}:G{rr})"; sc[f"S{rr}"] = f"=SUM(H{rr}:L{rr})"
    sc[f"V{rr}"] = "=" + "+".join(f'IF(OR(N(Loans!$B${4 + j})<=0,N(Loans!$D${4 + j})<=N(Loans!$E${4 + j})),N(Loans!$B${4 + j}),MAX(0,-FV(N(Loans!$C${4 + j})/12,{t},-Loans!$D${4 + j},Loans!$B${4 + j})))' for j in range(5))
    for c in range(3, 23):
        if c != 20: sc.cell(rr, c).number_format = M
for c in range(3, 23):
    if c != 20: sc.cell(7, c).number_format = M
py = wb.create_sheet("Payments", 3); title(py, "Payments made", "Log what you actually pay, to see your progress against the plan.")
header(py, ["Date", "Loan", "Amount", "Note"], [11, 20, 11, 26]); r = 4
for k in range(6, 0, -1):
    d = dt.date(today.year, today.month, 1) - dt.timedelta(days=30 * k)
    for i, (n, mn) in enumerate([("Undergrad loan A", 210), ("Undergrad loan B", 105), ("Grad school loan", 280), ("Private loan", 270)]):
        py[f"A{r}"], py[f"B{r}"], py[f"C{r}"] = d.replace(day=15), n, mn; r += 1
for rr in range(4, 3004): py[f"A{rr}"].number_format = "dd mmm yy"; py[f"C{rr}"].number_format = M
dv(py, "=Loans!$A$4:$A$8", "B4:B3003")
db = wb.create_sheet("Dashboard", 0); title(db, "Student Loan Dashboard", "Your plan against paying only the minimums. Change the extra payment or strategy on Plan and watch the dates move.")
kpis(db, [("Total owed now", "=Loans!B10", M), ("Average interest rate", "=IFERROR(SUM(Loans!J4:J8)/Loans!B10,0)", "0.00%"), ("Interest per month right now", "=Loans!E10", M),
          ("Minimum payments", "=Loans!D10", M), ("Extra each month", "=Plan!B5", M), ("Total monthly payment", "=B7+B8", M),
          ("Months on minimums only", '=IF(COUNTIF(Loans!G4:G8,"Payment too low")>0,"Never (a payment is too low)",MAX(Loans!G4:G8))', "0"),
          ("Debt-free on minimums only", '=IF(ISNUMBER(B10),EDATE(Plan!B4,B10-1),"Never")', "mmm yyyy"), ("Interest on minimums only (about)", "=Loans!H10", M),
          ("Months with your plan", '=COUNTIF(Schedule!R8:R607,">0.005")+1', "0"), ("Debt-free with your plan", "=EDATE(Plan!B4,B13-1)", "mmm yyyy"),
          ("Interest with your plan", "=SUM(Schedule!M8:Q607)", M), ("Interest saved", '=IF(ISNUMBER(B10),B12-B15,"")', M), ("Time saved (months)", '=IF(ISNUMBER(B10),B10-B13,"")', "0"),
          ("First loan you'll clear", '=IFERROR(INDEX(Loans!A4:A8,MATCH(MIN(Loans!I4:I8),Loans!I4:I8,0)),"")', "@"), ("Paid so far (Payments log)", "=SUM(Payments!C4:C3003)", M)], start=4, wa=34, wb_=20)
db["B14"].font = Font(bold=True, size=13, color=C); db["B16"].font = Font(bold=True, size=13, color=C)
db["A22"] = "Year"; db["B22"] = "Plan balance"; db["C22"] = "Minimums only"
for c in "ABC": db[f"{c}22"].font = Font(bold=True)
for k in range(26):
    rr = 23 + k; db[f"A{rr}"] = k; db[f"B{rr}"] = f"=Schedule!R{7 + 12 * k}"; db[f"C{rr}"] = f"=Schedule!V{7 + 12 * k}"
    for c in "BC": db[f"{c}{rr}"].number_format = "#,##0"
db.column_dimensions["C"].width = 14
lc = LineChart(); lc.title = "What you owe, year by year"; lc.height = 8; lc.width = 16; lc.y_axis.title = "Balance"; lc.x_axis.title = "Years from now"
lc.add_data(Reference(db, min_col=2, max_col=3, min_row=22, max_row=48), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=23, max_row=48)); db.add_chart(lc, "E3")
pc = PieChart(); pc.title = "Balance by loan"; pc.height = 7; pc.width = 12
pc.add_data(Reference(lo, min_col=2, min_row=3, max_row=8), titles_from_data=True); pc.set_categories(Reference(lo, min_col=1, min_row=4, max_row=8)); db.add_chart(pc, "E20")
howto(wb, C, ["1. Loans: up to five loans with today's balance, yearly interest rate (e.g. 5.5%) and minimum monthly payment. Monthly interest, payoff order, months and interest on minimums fill in.",
              "2. Plan: the month of your first payment, how much extra you can pay each month, and the strategy. Avalanche (highest rate first) saves the most interest; Snowball (smallest balance first) gives quicker wins.",
              "3. Schedule: the month-by-month payoff, worked out for you. When a loan is paid off, its minimum rolls into the next loan in the order.",
              "4. Dashboard: total owed, average rate, debt-free date and total interest on minimums only and with your plan, interest and time saved, and a year-by-year chart. Payments: log what you pay to track progress.",
              "5. It's an estimate: it assumes fixed rates and doesn't model income-driven plans, forgiveness or deferment. Works for any currency. Replace the sample loans with your own."])
wb.save(OUT / "Student-Loan-Payoff-Calculator.xlsx")

# 3. Candle making business tracker
C = "C2255C"; title, header = kit(C); wb = Workbook(); ma = wb.active; ma.title = "Materials"
title(ma, "Materials", "Wax, fragrance oils, wicks, vessels and labels. Cost per unit, used, left and reorder status fill in. Wax and oils in grams; the rest in pieces.")
header(ma, ["Item", "Type", "Unit", "Pack size", "Pack price", "Cost per unit", "Bought (units)", "Used in batches", "Left", "Reorder at", "Status", "Supplier"], [24, 11, 6, 9, 10, 10, 11, 11, 10, 9, 9, 16])
mats = [("Soy wax", "Wax", "g", 10000, 52.0, 2000), ("Coconut-soy wax", "Wax", "g", 5000, 41.0, 1500),
        ("FO Fig & cedar", "Fragrance", "g", 500, 24.0, 150), ("FO Sea salt & sage", "Fragrance", "g", 500, 22.0, 150), ("FO Vanilla bean", "Fragrance", "g", 500, 19.0, 150),
        ("FO Fresh linen", "Fragrance", "g", 500, 20.0, 150), ("FO Orange & clove", "Fragrance", "g", 500, 21.0, 150),
        ("Amber jar 200ml", "Vessel", "pcs", 24, 38.0, 24), ("Tin 100ml", "Vessel", "pcs", 48, 33.0, 24), ("Concrete pot 300ml", "Vessel", "pcs", 12, 54.0, 12),
        ("Cotton wick CD10", "Wick", "pcs", 100, 9.0, 40), ("Cotton wick CD14", "Wick", "pcs", 100, 10.0, 40), ("Label + box", "Packaging", "pcs", 100, 28.0, 40)]
for i, m in enumerate(mats):
    rr = 4 + i; ma[f"A{rr}"], ma[f"B{rr}"], ma[f"C{rr}"], ma[f"D{rr}"], ma[f"E{rr}"], ma[f"J{rr}"] = m
    ma[f"L{rr}"] = random.choice(["CandleSupplyCo", "WaxWorks", "Online"])
cost = {m[0]: m[4] / m[3] for m in mats}
for rr in range(4, 304):
    ma[f"F{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",E{rr}/D{rr})'; ma[f"F{rr}"].number_format = "#,##0.0000"
    ma[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Batches!$H$4:$H$5003,Batches!$G$4:$G$5003,A{rr})+SUMIFS(Batches!$J$4:$J$5003,Batches!$I$4:$I$5003,A{rr})+SUMIFS(Batches!$C$4:$C$5003,Batches!$K$4:$K$5003,A{rr})+SUMIFS(Batches!$M$4:$M$5003,Batches!$L$4:$L$5003,A{rr})+SUMIFS(Batches!$C$4:$C$5003,Batches!$N$4:$N$5003,A{rr}))'
    ma[f"I{rr}"] = f'=IF(A{rr}="","",N(G{rr})-H{rr})'
    ma[f"K{rr}"] = f'=IF(A{rr}="","",IF(I{rr}<=N(J{rr}),"Reorder","OK"))'
    for x in "GHIJ": ma[f"{x}{rr}"].number_format = "#,##0"
    ma[f"E{rr}"].number_format = M
dv(ma, '"Wax,Fragrance,Vessel,Wick,Packaging,Dye,Other"', "B4:B303"); dv(ma, '"g,ml,pcs"', "C4:C303")
ma.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"Reorder"'], fill=PatternFill("solid", fgColor="FFC9C9")))
rc = wb.create_sheet("Candles", 1); title(rc, "Candles & costing", "One row per candle you sell. Fragrance grams and cost per candle fill in from Materials. Red margin = below your target.")
header(rc, ["Candle", "Vessel", "Wax", "Wax (g)", "Fragrance oil", "Fragrance load", "Fragrance (g)", "Wick", "Wicks per candle", "Label / box", "Cost per candle", "Retail price", "Wholesale price", "Retail margin", "Made", "Ready to sell", "Sold", "In stock", "Stock value"],
       [22, 18, 16, 8, 18, 9, 9, 15, 8, 12, 10, 9, 10, 9, 7, 8, 7, 8, 10])
cands = [("Fig & Cedar Jar", "Amber jar 200ml", "Soy wax", 170, "FO Fig & cedar", 0.08, "Cotton wick CD14", 1, 24, 13), ("Sea Salt Tin", "Tin 100ml", "Coconut-soy wax", 85, "FO Sea salt & sage", 0.08, "Cotton wick CD10", 1, 12, 6.5),
         ("Vanilla Bean Jar", "Amber jar 200ml", "Soy wax", 170, "FO Vanilla bean", 0.07, "Cotton wick CD14", 1, 22, 12), ("Fresh Linen Tin", "Tin 100ml", "Coconut-soy wax", 85, "FO Fresh linen", 0.08, "Cotton wick CD10", 1, 12, 6.5),
         ("Orange & Clove Pot", "Concrete pot 300ml", "Soy wax", 260, "FO Orange & clove", 0.09, "Cotton wick CD10", 2, 34, 19), ("Fig & Cedar Pot", "Concrete pot 300ml", "Soy wax", 260, "FO Fig & cedar", 0.09, "Cotton wick CD10", 2, 34, 19),
         ("Vanilla Tin", "Tin 100ml", "Coconut-soy wax", 85, "FO Vanilla bean", 0.07, "Cotton wick CD10", 1, 11, 6)]
for i, c in enumerate(cands):
    rr = 4 + i; rc[f"A{rr}"], rc[f"B{rr}"], rc[f"C{rr}"], rc[f"D{rr}"], rc[f"E{rr}"], rc[f"F{rr}"], rc[f"H{rr}"], rc[f"I{rr}"], rc[f"L{rr}"], rc[f"M{rr}"] = c; rc[f"J{rr}"] = "Label + box"
CM = "Materials!$A$4:$F$303"
for rr in range(4, 204):
    rc[f"F{rr}"].number_format = "0%"
    rc[f"G{rr}"] = f'=IF(A{rr}="","",N(D{rr})*N(F{rr}))'; rc[f"G{rr}"].number_format = "0"
    rc[f"K{rr}"] = (f'=IF(A{rr}="","",N(D{rr})*IFERROR(VLOOKUP(C{rr},{CM},6,FALSE),0)+G{rr}*IFERROR(VLOOKUP(E{rr},{CM},6,FALSE),0)+IFERROR(VLOOKUP(B{rr},{CM},6,FALSE),0)'
                    f'+N(I{rr})*IFERROR(VLOOKUP(H{rr},{CM},6,FALSE),0)+IFERROR(VLOOKUP(J{rr},{CM},6,FALSE),0))')
    rc[f"N{rr}"] = f'=IF(OR(A{rr}="",N(L{rr})=0),"",(L{rr}-K{rr})/L{rr})'; rc[f"N{rr}"].number_format = "0%"
    rc[f"O{rr}"] = f'=IF(A{rr}="","",SUMIFS(Batches!$C$4:$C$5003,Batches!$B$4:$B$5003,A{rr}))'
    rc[f"P{rr}"] = f'=IF(A{rr}="","",SUMIFS(Batches!$C$4:$C$5003,Batches!$B$4:$B$5003,A{rr},Batches!$F$4:$F$5003,"Ready"))'
    rc[f"Q{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$D$4:$D$20003,Sales!$C$4:$C$20003,A{rr}))'
    rc[f"R{rr}"] = f'=IF(A{rr}="","",P{rr}-Q{rr})'; rc[f"S{rr}"] = f'=IF(A{rr}="","",R{rr}*K{rr})'; rc[f"S{rr}"].number_format = M
    for x in "KLM": rc[f"{x}{rr}"].number_format = M
for col, f in [("B", '"Vessel"'), ("C", '"Wax"'), ("E", '"Fragrance"'), ("H", '"Wick"')]: dv(rc, "=Materials!$A$4:$A$303", f"{col}4:{col}203")
dv(rc, "=Materials!$A$4:$A$303", "J4:J203")
rc.conditional_formatting.add("N4:N203", FormulaRule(formula=['AND(ISNUMBER($N4),$N4<Settings!$B$5)'], fill=PatternFill("solid", fgColor="FFC9C9")))
rc.conditional_formatting.add("R4:R203", FormulaRule(formula=['AND(ISNUMBER($R4),$R4<=2)'], fill=PatternFill("solid", fgColor="FFF3BF")))
ba = wb.create_sheet("Batches", 2); title(ba, "Pours", "One row per batch you pour. Ready date (after curing), materials used and batch cost fill in.")
header(ba, ["Poured", "Candle", "Qty", "Cure days", "Ready on", "Status", "Wax", "Wax (g)", "Fragrance", "Fragrance (g)", "Vessel", "Wick", "Wicks", "Label / box", "Batch cost", "Notes"],
       [11, 22, 6, 7, 11, 8, 15, 9, 17, 9, 17, 15, 7, 11, 10, 18])
sa = wb.create_sheet("Sales", 3); title(sa, "Sales", "One row per sale. Price fills in (wholesale price for the Wholesale channel; overwrite it for discounts). Fees, cost and profit fill in.")
header(sa, ["Date", "Channel", "Candle", "Qty", "Price each", "Total", "Fee %", "Fees", "Cost", "Profit", "Customer / order"], [11, 12, 22, 6, 9, 10, 7, 9, 9, 10, 18])
stock = {c[0]: 0 for c in cands}; pending = []; r = rs = 4; d = today - dt.timedelta(days=320)
pop = {c[0]: w for c, w in zip(cands, [5, 4, 4, 3, 2, 2, 3])}
while d <= today:
    for p in [p for p in pending if p[0] <= d]: stock[p[1]] += p[2]; pending.remove(p)
    if d.weekday() == 6 or (d.weekday() == 2 and random.random() < 0.5):
        cn = min(cands, key=lambda c: stock[c[0]] + sum(p[2] for p in pending if p[1] == c[0]) - pop[c[0]] * 4)
        q = random.choice([6, 8, 10, 12]); ba[f"A{r}"], ba[f"B{r}"], ba[f"C{r}"] = d, cn[0], q; pending.append((d + dt.timedelta(days=14), cn[0], q)); r += 1
    for _ in range(random.choice([0, 0, 1, 1, 2]) + (4 if d.weekday() == 5 and random.random() < 0.5 else 0) + (3 if d.month in (11, 12) else 0)):
        c = random.choices(cands, [pop[x[0]] for x in cands])[0]
        if stock[c[0]] <= 0: continue
        ch = "Market stall" if d.weekday() == 5 else random.choice(["Etsy", "Etsy", "Website", "Instagram"]); q = 1 if random.random() < 0.75 else 2
        q = min(q, stock[c[0]]); stock[c[0]] -= q; sa[f"A{rs}"], sa[f"B{rs}"], sa[f"C{rs}"], sa[f"D{rs}"] = d, ch, c[0], q; rs += 1
    if d.day == 3 and d.month % 2 == 0:
        c = cands[random.randint(0, 3)]
        if stock[c[0]] >= 6: q = 6; stock[c[0]] -= q; sa[f"A{rs}"], sa[f"B{rs}"], sa[f"C{rs}"], sa[f"D{rs}"], sa[f"K{rs}"] = d, "Wholesale", c[0], q, "Gift shop order"; rs += 1
    d += dt.timedelta(days=1)
used = {m[0]: 0 for m in mats}
for rr in range(4, r):
    c = next(x for x in cands if x[0] == ba[f"B{rr}"].value); q = ba[f"C{rr}"].value
    used[c[2]] += c[3] * q; used[c[4]] += c[3] * c[5] * q; used[c[1]] += q; used[c[6]] += c[7] * q; used["Label + box"] += q
for i, m in enumerate(mats):
    pk = m[3]; need = used[m[0]] + m[5] * random.uniform(0.6, 2.2); ma[f"G{4 + i}"] = int(-(-need // pk) * pk)
ma["G6"] = int((used["FO Fig & cedar"] // 500 + 1) * 500)  # one oil running low, to show the reorder flag
CV = "Candles!$A$4:$M$203"
for rr in range(4, 5004):
    for x in "AE": ba[f"{x}{rr}"].number_format = "dd mmm yy"
    ba[f"D{rr}"] = f'=IF(A{rr}="","",Settings!$B$4)'
    ba[f"E{rr}"] = f'=IF(A{rr}="","",A{rr}+D{rr})'
    ba[f"F{rr}"] = f'=IF(A{rr}="","",IF(E{rr}<=TODAY(),"Ready","Curing"))'
    for col, k in [("G", 3), ("I", 5), ("K", 2), ("L", 8), ("N", 10)]: ba[f"{col}{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},{CV},{k},FALSE),""))'
    ba[f"H{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IFERROR(VLOOKUP(B{rr},{CV},4,FALSE),0))'
    ba[f"J{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IFERROR(VLOOKUP(B{rr},Candles!$A$4:$G$203,7,FALSE),0))'
    ba[f"M{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IFERROR(VLOOKUP(B{rr},{CV},9,FALSE),0))'
    ba[f"O{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IFERROR(VLOOKUP(B{rr},{CV},11,FALSE),0))'; ba[f"O{rr}"].number_format = M
    for x in "HJ": ba[f"{x}{rr}"].number_format = "#,##0"
dv(ba, "=Candles!$A$4:$A$203", "B4:B5003")
ba.conditional_formatting.add("F4:F5003", CellIsRule(operator="equal", formula=['"Curing"'], fill=PatternFill("solid", fgColor="FFF3BF")))
for rr in range(4, 20004):
    sa[f"A{rr}"].number_format = "dd mmm yy"
    sa[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},{CV},IF(B{rr}="Wholesale",13,12),FALSE),0))'
    sa[f"F{rr}"] = f'=IF(C{rr}="","",N(D{rr})*N(E{rr}))'
    sa[f"G{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(B{rr},Settings!$A$10:$B$20,2,FALSE),0))'; sa[f"G{rr}"].number_format = "0.0%"
    sa[f"H{rr}"] = f'=IF(C{rr}="","",F{rr}*G{rr})'
    sa[f"I{rr}"] = f'=IF(C{rr}="","",N(D{rr})*IFERROR(VLOOKUP(C{rr},{CV},11,FALSE),0))'
    sa[f"J{rr}"] = f'=IF(C{rr}="","",F{rr}-H{rr}-I{rr})'
    for x in "EFHIJ": sa[f"{x}{rr}"].number_format = M
dv(sa, "=Settings!$A$10:$A$20", "B4:B20003"); dv(sa, "=Candles!$A$4:$A$203", "C4:C20003")
ex = wb.create_sheet("Expenses", 4); title(ex, "Other expenses", "Market pitch fees, postage supplies, equipment, insurance, photos and ads (materials are costed per candle).")
header(ex, ["Date", "Category", "What", "Amount"], [11, 18, 26, 11]); r = 4
for cat, amt, every in [("Market pitch fees", 25, 14), ("Postage & packing", 18, 10), ("Equipment", 45, 75), ("Ads & marketing", 20, 30), ("Insurance", 140, 365), ("Website & software", 14, 30)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=320): ex[f"A{r}"], ex[f"B{r}"], ex[f"D{r}"] = d, cat, round(amt * random.uniform(0.85, 1.15), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3004): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
dv(ex, '"Market pitch fees,Postage & packing,Equipment,Ads & marketing,Insurance,Website & software,Other"', "B4:B3003")
se = wb.create_sheet("Settings"); title(se, "Settings", "Cure time, targets and the fee each sales channel takes.")
inputs(se, [("Cure days", 14, "0"), ("Target retail margin", 0.6, "0%"), ("Tax to set aside", 0.2, "0%")], start=4); se.column_dimensions["A"].width = 26
se["A9"] = "Channel"; se["B9"] = "Fee %"
for c in "AB": se[f"{c}9"].font = Font(bold=True)
for i, (ch, f) in enumerate([("Etsy", 0.095), ("Website", 0.03), ("Instagram", 0.03), ("Market stall", 0.0), ("Wholesale", 0.0), ("Craft fair", 0.0)]): se[f"A{10 + i}"], se[f"B{10 + i}"] = ch, f; se[f"B{10 + i}"].number_format = "0.0%"
db = wb.create_sheet("Dashboard", 0); title(db, "Candle Business Dashboard", "Pick a year. Stock and reorder counts are for right now."); year_cell(db)
YS = 'Sales!$A$4:$A$20003,">="&DATE($B$3,1,1),Sales!$A$4:$A$20003,"<"&DATE($B$3+1,1,1)'; YB = 'Batches!$A$4:$A$5003,">="&DATE($B$3,1,1),Batches!$A$4:$A$5003,"<"&DATE($B$3+1,1,1)'
YE = 'Expenses!$A$4:$A$3003,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3003,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Candles poured", f"=SUMIFS(Batches!$C$4:$C$5003,{YB})", "#,##0"), ("Candles sold", f"=SUMIFS(Sales!$D$4:$D$20003,{YS})", "#,##0"), ("Revenue", f"=SUMIFS(Sales!$F$4:$F$20003,{YS})", M),
          ("Channel fees", f"=SUMIFS(Sales!$H$4:$H$20003,{YS})", M), ("Cost of candles sold", f"=SUMIFS(Sales!$I$4:$I$20003,{YS})", M), ("Gross profit", "=B7-B8-B9", M),
          ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3003,{YE})", M), ("Net profit", "=B10-B11", M), ("Tax to set aside", "=MAX(B12,0)*Settings!B6", M),
          ("Average profit per candle sold", "=IFERROR(B10/B6,0)", M), ("Candles curing now", '=SUMIFS(Batches!C4:C5003,Batches!F4:F5003,"Curing")', "0"),
          ("Ready-to-sell stock", "=SUM(Candles!R4:R203)", "0"), ("Stock value at cost", "=SUM(Candles!S4:S203)", M),
          ("Materials to reorder", '=COUNTIF(Materials!K4:K303,"Reorder")', "0"), ("Best seller", '=IFERROR(INDEX(Candles!A4:A203,MATCH(MAX(Candles!Q4:Q203),Candles!Q4:Q203,0)),"")', "@")], start=5, wa=32, wb_=18)
db["B12"].font = Font(bold=True, size=13, color=C)
for c, t in zip("FGH", ["Channel", "Revenue", "Candles"]): db[f"{c}22"] = t; db[f"{c}22"].font = Font(bold=True)
for i in range(6):
    rr = 23 + i; db[f"F{rr}"] = f'=IF(Settings!A{10 + i}="","",Settings!A{10 + i})'
    db[f"G{rr}"] = f'=IF(F{rr}="","",SUMIFS(Sales!$F$4:$F$20003,Sales!$B$4:$B$20003,F{rr},{YS}))'; db[f"G{rr}"].number_format = M
    db[f"H{rr}"] = f'=IF(F{rr}="","",SUMIFS(Sales!$D$4:$D$20003,Sales!$B$4:$B$20003,F{rr},{YS}))'
db.column_dimensions["F"].width = 14; db.column_dimensions["G"].width = 12
months_table(db, 22, [("Revenue", M, "SUMIFS(Sales!$F$4:$F$20003,Sales!$A$4:$A$20003,\">=\"&{m1},Sales!$A$4:$A$20003,\"<\"&{m2})"), ("Profit", M, "SUMIFS(Sales!$J$4:$J$20003,Sales!$A$4:$A$20003,\">=\"&{m1},Sales!$A$4:$A$20003,\"<\"&{m2})")])
db.column_dimensions["A"].width = 32
bc = BarChart(); bc.title = "Revenue and profit by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=22, max_row=34), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=23, max_row=34)); db.add_chart(bc, "J3")
pc = PieChart(); pc.title = "Revenue by channel"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=7, min_row=22, max_row=28), titles_from_data=True); pc.set_categories(Reference(db, min_col=6, min_row=23, max_row=28)); db.add_chart(pc, "J18")
howto(wb, C, ["1. Materials: each wax, fragrance oil, vessel, wick and label with pack size and price. Cost per unit fills in. Enter what you've bought in total; used, left and reorder status fill in from your pours.",
              "2. Candles: each candle you sell with its vessel, wax and grams, fragrance oil and load (e.g. 8%), wick and number of wicks, and label. Fragrance grams and cost per candle fill in, plus margin, made, ready, sold and in stock.",
              "3. Batches: each pour with the date, candle and quantity. The ready date (after curing, set on Settings), status, materials used and batch cost fill in. Candles count as stock once they've cured.",
              "4. Sales: date, channel, candle and quantity. Price fills in (wholesale price for Wholesale); overwrite it for a discount. Channel fees from Settings, cost and profit fill in. Expenses: market fees, postage, equipment and the rest.",
              "5. Dashboard: candles poured and sold, revenue, fees, cost, gross and net profit, tax, profit per candle, curing and ready stock, stock value, materials to reorder and best seller, with charts. Delete the sample data first."])
wb.save(OUT / "Candle-Making-Business-Tracker.xlsx")

# 4. Real estate agent tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); le = wb.active; le.title = "Leads"
title(le, "Leads", "Every buyer and seller lead. Days since contact fills in. Red follow-up = overdue; orange = no contact for 14+ days.")
header(le, ["Name", "Phone / email", "Source", "Type", "Area / property", "Budget or value", "Stage", "Added", "Last contact", "Next follow-up", "Days since contact", "Notes"], [18, 18, 13, 8, 18, 12, 14, 11, 11, 11, 9, 22])
srcs = ["Referral", "Website", "Open house", "Zillow / portal", "Social media", "Past client", "Sign call", "Farming"]
stages = ["New", "Contacted", "Showing / appraisal", "Offer", "Under contract", "Closed", "Lost"]
first = ["Alex", "Bri", "Carlos", "Dana", "Evan", "Faith", "Grant", "Holly", "Isaac", "Jen", "Kyle", "Laura", "Marco", "Nadia", "Oscar", "Paige", "Quinn", "Rosa", "Sam", "Tara", "Umar", "Val", "Wes", "Yara"]
last = ["Brooks", "Chen", "Diaz", "Evans", "Foster", "Garcia", "Hill", "Ito", "James", "Khan", "Lopez", "Moore", "Nguyen", "Owens", "Patel", "Reed", "Shaw", "Turner"]
areas = ["Oak Park", "Riverside", "Downtown condo", "Maple Heights", "Lakeview", "West End", "Cedar Grove", "Hillcrest"]
lead_rows = []
for i in range(70):
    added = today - dt.timedelta(days=random.randint(0, 330)); age = (today - added).days
    st = random.choices(stages, [8, 14, 12, 5, 4, 14, 20])[0] if age > 45 else random.choices(stages[:5], [30, 30, 20, 10, 10])[0]
    lc = min(today, added + dt.timedelta(days=random.randint(0, max(1, age)))) if st not in ("Closed", "Lost") else added + dt.timedelta(days=random.randint(10, max(11, min(age, 120))))
    if st not in ("Closed", "Lost") and random.random() < 0.7: lc = today - dt.timedelta(days=random.randint(0, 25))
    lc = min(lc, today); typ = random.choice(["Buyer", "Buyer", "Seller"])
    rr = 4 + i; nm = f"{random.choice(first)} {random.choice(last)}"
    le[f"A{rr}"], le[f"C{rr}"], le[f"D{rr}"], le[f"E{rr}"], le[f"F{rr}"], le[f"G{rr}"], le[f"H{rr}"], le[f"I{rr}"] = nm, random.choice(srcs), typ, random.choice(areas), random.randrange(280, 900, 10) * 1000, st, added, lc
    if st not in ("Closed", "Lost"): le[f"J{rr}"] = max(lc + dt.timedelta(days=1), today + dt.timedelta(days=random.choice([-4, -1, 1, 2, 3, 5, 7, 7, 10, 14, 21, 30])))
    lead_rows.append((nm, st, typ))
for rr in range(4, 2004):
    for x in "HIJ": le[f"{x}{rr}"].number_format = "dd mmm yy"
    le[f"F{rr}"].number_format = "#,##0"
    le[f"K{rr}"] = f'=IF(OR(A{rr}="",I{rr}=""),"",TODAY()-I{rr})'
dv(le, '"' + ",".join(srcs + ["Other"]) + '"', "C4:C2003"); dv(le, '"Buyer,Seller,Both,Renter,Investor"', "D4:D2003"); dv(le, '"' + ",".join(stages) + '"', "G4:G2003")
le.conditional_formatting.add("J4:J2003", FormulaRule(formula=['AND(ISNUMBER($J4),$J4<TODAY(),$G4<>"Closed",$G4<>"Lost")'], fill=PatternFill("solid", fgColor="FFC9C9")))
le.conditional_formatting.add("K4:K2003", FormulaRule(formula=['AND(ISNUMBER($K4),$K4>=14,$G4<>"Closed",$G4<>"Lost")'], fill=PatternFill("solid", fgColor="FFD8A8")))
le.freeze_panes = "B4"
li = wb.create_sheet("Listings", 1); title(li, "Listings", "Your seller listings. Days on market and sale-to-list ratio fill in.")
header(li, ["Address", "Seller", "List price", "Listed", "Status", "Price reduced to", "Sold price", "Sold / closed", "Days on market", "Sale-to-list", "Showings", "Notes"], [22, 16, 12, 11, 13, 12, 12, 11, 9, 9, 9, 20])
streets = ["Elm St", "Birch Ave", "Harbor Rd", "Willow Ln", "Park Pl", "Summit Dr", "Mill Rd", "Ash Ct", "Bay View", "King St", "Grove Way", "Pine St"]
deals = []
for i in range(14):
    lp = random.randrange(320, 880, 5) * 1000; ld = today - dt.timedelta(days=random.randint(5, 320)); rr = 4 + i
    li[f"A{rr}"], li[f"B{rr}"], li[f"C{rr}"], li[f"D{rr}"] = f"{random.randint(10, 990)} {random.choice(streets)}", f"{random.choice(first)} {random.choice(last)}", lp, ld
    age = (today - ld).days; dom = random.randint(8, 70)
    if age > dom + 35: st = random.choice(["Sold", "Sold", "Sold", "Withdrawn"])
    elif age > dom: st = "Under contract"
    else: st = "Active"
    li[f"E{rr}"] = st; li[f"K{rr}"] = random.randint(3, 30)
    if random.random() < 0.3: li[f"F{rr}"] = round(lp * 0.96, -3)
    if st == "Sold":
        sp = round((li[f"F{rr}"].value or lp) * random.uniform(0.96, 1.04), -3); sd = ld + dt.timedelta(days=dom + random.randint(25, 35))
        li[f"G{rr}"], li[f"H{rr}"] = sp, sd; deals.append((li[f"B{rr}"].value, li[f"A{rr}"].value, "Seller", sp, ld + dt.timedelta(days=dom), sd, "Closed", "Listing"))
    elif st == "Under contract":
        sp = round(lp * random.uniform(0.97, 1.02), -3); deals.append((li[f"B{rr}"].value, li[f"A{rr}"].value, "Seller", sp, ld + dt.timedelta(days=dom), ld + dt.timedelta(days=dom + 32), "Under contract", "Listing"))
for rr in range(4, 1004):
    for x in "DH": li[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "CFG": li[f"{x}{rr}"].number_format = "#,##0"
    li[f"I{rr}"] = f'=IF(OR(A{rr}="",D{rr}=""),"",IF(H{rr}="",TODAY(),H{rr})-D{rr})'
    li[f"J{rr}"] = f'=IF(OR(N(G{rr})=0,N(C{rr})=0),"",G{rr}/C{rr})'; li[f"J{rr}"].number_format = "0.0%"
dv(li, '"Coming soon,Active,Under contract,Sold,Withdrawn,Expired"', "E4:E1003")
li.conditional_formatting.add("I4:I1003", FormulaRule(formula=['AND(ISNUMBER($I4),$I4>=60,$E4="Active")'], fill=PatternFill("solid", fgColor="FFD8A8")))
dl = wb.create_sheet("Deals", 2); title(dl, "Deals & commission", "Every deal under contract or closed. Gross commission and your take-home after the brokerage split and referral fee fill in.")
header(dl, ["Client", "Property", "Side", "Sale price", "Contract date", "Closing date", "Status", "Lead source", "Commission rate", "Gross commission (GCI)", "Your split", "Referral fee", "Your net", "Days to close"],
       [16, 20, 8, 12, 11, 11, 13, 13, 9, 12, 8, 9, 12, 8])
for nm, st, typ in lead_rows:
    if st in ("Closed", "Under contract") and typ == "Buyer":
        cd = today - dt.timedelta(days=random.randint(3, 300)) if st == "Closed" else today - dt.timedelta(days=random.randint(2, 25))
        deals.append((nm, f"{random.randint(10, 990)} {random.choice(streets)}", "Buyer", random.randrange(300, 820, 5) * 1000, cd, cd + dt.timedelta(days=random.randint(28, 45)), st, random.choice(srcs)))
for k in range(9):
    cd = today - dt.timedelta(days=random.randint(40, 330))
    deals.append((f"{random.choice(first)} {random.choice(last)}", f"{random.randint(10, 990)} {random.choice(streets)}", random.choice(["Buyer", "Buyer", "Seller"]), random.randrange(300, 820, 5) * 1000, cd, cd + dt.timedelta(days=random.randint(28, 40)), "Closed", random.choice(["Past client", "Referral", "Referral", "Sphere"])))
deals.append(("Kim Ortega", "71 Bay View", "Buyer", 455000, today - dt.timedelta(days=50), today - dt.timedelta(days=12), "Fell through", "Website"))
deals.sort(key=lambda x: x[4])
for i, dd in enumerate(deals):
    rr = 4 + i
    for j, v in enumerate(dd): dl.cell(rr, 1 + j, v)
    if dd[6] == "Closed" and dd[5] > today: dl.cell(rr, 7, "Under contract")
    if dd[6] == "Under contract" and dd[5] <= today: dl.cell(rr, 6, today + dt.timedelta(days=random.randint(3, 20)))
    dl[f"I{rr}"] = 0.025 if random.random() < 0.85 else 0.03
    if random.random() < 0.15: dl[f"L{rr}"] = 0.25
for rr in range(4, 2004):
    for x in "EF": dl[f"{x}{rr}"].number_format = "dd mmm yy"
    dl[f"D{rr}"].number_format = "#,##0"; dl[f"I{rr}"].number_format = "0.00%"; dl[f"L{rr}"].number_format = "0%"
    dl[f"J{rr}"] = f'=IF(OR(A{rr}="",G{rr}="Fell through"),"",N(D{rr})*N(I{rr}))'
    dl[f"K{rr}"] = f'=IF(A{rr}="","",Settings!$B$5)'; dl[f"K{rr}"].number_format = "0%"
    dl[f"M{rr}"] = f'=IF(J{rr}="","",J{rr}*N(K{rr})*(1-N(L{rr})))'
    dl[f"N{rr}"] = f'=IF(OR(E{rr}="",F{rr}=""),"",F{rr}-E{rr})'
    for x in "JM": dl[f"{x}{rr}"].number_format = M
dv(dl, '"Buyer,Seller,Both"', "C4:C2003"); dv(dl, '"Under contract,Closed,Fell through"', "G4:G2003"); dv(dl, '"' + ",".join(srcs + ["Listing", "Sphere", "Other"]) + '"', "H4:H2003")
dl.conditional_formatting.add("G4:G2003", CellIsRule(operator="equal", formula=['"Under contract"'], fill=PatternFill("solid", fgColor="FFF3BF")))
ex = wb.create_sheet("Expenses", 3); title(ex, "Expenses", "Brokerage desk fees, MLS and board dues, marketing, mileage, licence and education.")
header(ex, ["Date", "Category", "What", "Amount"], [11, 20, 26, 11]); r = 4
for cat, amt, every in [("Desk / brokerage fees", 150, 30), ("MLS & board dues", 420, 182), ("Marketing & signs", 120, 21), ("Photos & staging", 180, 40), ("Car & mileage", 110, 14), ("Licence & education", 260, 365), ("Phone & software", 65, 30), ("Client gifts", 60, 45)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=330): ex[f"A{r}"], ex[f"B{r}"], ex[f"D{r}"] = d, cat, round(amt * random.uniform(0.85, 1.15), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3004): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
dv(ex, '"Desk / brokerage fees,MLS & board dues,Marketing & signs,Photos & staging,Car & mileage,Licence & education,Phone & software,Client gifts,Other"', "B4:B3003")
se = wb.create_sheet("Settings"); title(se, "Settings", "Your goal, brokerage split and tax set-aside.")
inputs(se, [("Yearly net commission goal", 220000, M), ("Your split (share you keep)", 0.7, "0%"), ("Tax to set aside", 0.25, "0%")], start=4); se.column_dimensions["A"].width = 30
db = wb.create_sheet("Dashboard", 0); title(db, "Real Estate Dashboard", "Pick a year. Closed deals count by closing date; pipeline and follow-ups are for right now."); year_cell(db)
YD = 'Deals!$F$4:$F$2003,">="&DATE($B$3,1,1),Deals!$F$4:$F$2003,"<"&DATE($B$3+1,1,1),Deals!$G$4:$G$2003,"Closed"'
YE = 'Expenses!$A$4:$A$3003,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3003,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Deals closed", f"=COUNTIFS({YD})", "0"), ("Sales volume", f"=SUMIFS(Deals!$D$4:$D$2003,{YD})", "#,##0"), ("Gross commission (GCI)", f"=SUMIFS(Deals!$J$4:$J$2003,{YD})", M),
          ("Your net commission", f"=SUMIFS(Deals!$M$4:$M$2003,{YD})", M), ("Expenses", f"=SUMIFS(Expenses!$D$4:$D$3003,{YE})", M), ("Profit", "=B8-B9", M), ("Tax to set aside", "=MAX(B10,0)*Settings!B6", M),
          ("Goal progress", "=IFERROR(B8/Settings!B4,0)", "0%"), ("Pending deals (under contract)", '=COUNTIF(Deals!G4:G2003,"Under contract")', "0"),
          ("Pending net commission", '=SUMIFS(Deals!M4:M2003,Deals!G4:G2003,"Under contract")', M), ("Average sale price", "=IFERROR(B6/B5,0)", "#,##0"),
          ("Active listings", '=COUNTIF(Listings!E4:E1003,"Active")', "0"), ("Average days on market (sold)", '=IFERROR(AVERAGEIFS(Listings!I4:I1003,Listings!E4:E1003,"Sold"),0)', "0"),
          ("Average sale-to-list ratio", '=IFERROR(AVERAGEIFS(Listings!J4:J1003,Listings!E4:E1003,"Sold"),0)', "0.0%"), ("Open leads", '=COUNTA(Leads!A4:A2003)-COUNTIF(Leads!G4:G2003,"Closed")-COUNTIF(Leads!G4:G2003,"Lost")', "0"),
          ("Follow-ups overdue", '=COUNTIFS(Leads!J4:J2003,"<"&TODAY(),Leads!G4:G2003,"<>Closed",Leads!G4:G2003,"<>Lost")', "0"), ("Follow-ups due in next 7 days", '=COUNTIFS(Leads!J4:J2003,">="&TODAY(),Leads!J4:J2003,"<="&TODAY()+7)', "0"),
          ("Lead conversion (closed / all)", '=IFERROR(COUNTIF(Leads!G4:G2003,"Closed")/COUNTA(Leads!A4:A2003),0)', "0%")], start=5, wa=32, wb_=16)
db["B8"].font = Font(bold=True, size=13, color=C)
for c, t in zip("FGHI", ["Lead source", "Leads", "Closed", "Conversion"]): db[f"{c}25"] = t; db[f"{c}25"].font = Font(bold=True)
for i, s in enumerate(srcs):
    rr = 26 + i; db[f"F{rr}"] = s; db[f"G{rr}"] = f"=COUNTIF(Leads!$C$4:$C$2003,F{rr})"; db[f"H{rr}"] = f'=COUNTIFS(Leads!$C$4:$C$2003,F{rr},Leads!$G$4:$G$2003,"Closed")'
    db[f"I{rr}"] = f"=IFERROR(H{rr}/G{rr},0)"; db[f"I{rr}"].number_format = "0%"
db.column_dimensions["F"].width = 16
months_table(db, 25, [("Deals", "0", "COUNTIFS(Deals!$F$4:$F$2003,\">=\"&{m1},Deals!$F$4:$F$2003,\"<\"&{m2},Deals!$G$4:$G$2003,\"Closed\")"), ("Net commission", M, "SUMIFS(Deals!$M$4:$M$2003,Deals!$F$4:$F$2003,\">=\"&{m1},Deals!$F$4:$F$2003,\"<\"&{m2},Deals!$G$4:$G$2003,\"Closed\")")])
db.column_dimensions["A"].width = 32; db.column_dimensions["C"].width = 15
bc = BarChart(); bc.title = "Net commission by month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=25, max_row=37), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=26, max_row=37)); db.add_chart(bc, "K3")
pc = PieChart(); pc.title = "Leads by source"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=7, min_row=25, max_row=33), titles_from_data=True); pc.set_categories(Reference(db, min_col=6, min_row=26, max_row=33)); db.add_chart(pc, "K18")
howto(wb, C, ["1. Leads: every buyer and seller lead with source, type, area, budget, stage, last contact and next follow-up. Days since contact fills in; red = follow-up overdue, orange = no contact for 14+ days.",
              "2. Listings: your seller listings with list price, date, status, any reduction, sold price and date. Days on market and sale-to-list ratio fill in; orange = active for 60+ days.",
              "3. Deals: every deal under contract or closed with side, price, dates, status, lead source and commission rate. GCI and your net after your split (Settings) and any referral fee fill in.",
              "4. Expenses: desk fees, MLS dues, marketing, photos, mileage, licence and the rest. Settings: yearly goal, your split and tax set-aside.",
              "5. Dashboard: deals closed, volume, GCI, net, expenses, profit, tax, goal progress, pipeline, active listings, days on market, sale-to-list, open leads, follow-ups and conversion by lead source, with charts. Delete the sample data first."])
wb.save(OUT / "Real-Estate-Agent-Tracker.xlsx")

# 5. Vinyl record collection
C = "343A40"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "Collection", "One row per record. The key (artist - title), gain, plays and last played fill in.")
header(co, ["Key", "Artist", "Title", "Year", "Genre", "Format", "Label", "Catalogue no.", "Media grade", "Sleeve grade", "Bought", "Paid", "Est. value", "Gain", "Plays", "Last played", "Shelf", "Notes"],
       [28, 18, 22, 6, 11, 8, 14, 11, 7, 7, 11, 9, 9, 9, 6, 11, 7, 18])
w1 = ["Velvet", "Midnight", "Paper", "Golden", "Neon", "Silver", "Hollow", "Electric", "Quiet", "Wild", "Northern", "Crimson", "Lunar", "Brass", "Static", "Copper"]
w2 = ["Harbour", "Foxes", "Engines", "Orchard", "Parade", "Satellites", "Tides", "Lanterns", "Rivals", "Gardens", "Machines", "Echoes", "Ghosts", "Saints"]
t1 = ["Songs for", "Notes from", "Live at", "Return to", "Letters to", "Dancing in", "Night at", "Summer in", "Lost in", "Waiting for"]
t2 = ["the Lighthouse", "Blue Street", "the Old Pier", "Paris", "Nowhere", "the Basement", "Station Road", "the Valley", "Small Hours", "the Coast", "Glass City", "Winter"]
genres = ["Rock", "Jazz", "Soul", "Electronic", "Folk", "Hip-hop", "Classical", "Indie", "Funk", "Reggae"]
labels = ["Northside Records", "Blue Owl", "Tin Can", "Sundial", "Low Tide", "Deep Groove", "Paperhouse"]
recs = []; seen = set()
while len(recs) < 110:
    a = f"The {random.choice(w1)} {random.choice(w2)}" if random.random() < 0.6 else f"{random.choice(first)} {random.choice(last)}"
    t = f"{random.choice(t1)} {random.choice(t2)}"
    if (a, t) in seen: continue
    seen.add((a, t)); recs.append((a, t))
for i, (a, t) in enumerate(recs):
    rr = 4 + i; yr = random.randint(1958, y); paid = round(random.choice([8, 12, 15, 18, 22, 25, 30, 35, 45, 60]) * random.uniform(0.9, 1.1), 2)
    co[f"B{rr}"], co[f"C{rr}"], co[f"D{rr}"], co[f"E{rr}"] = a, t, yr, random.choices(genres, [20, 12, 10, 9, 8, 6, 4, 14, 6, 5])[0]
    co[f"F{rr}"] = random.choices(["LP", "2xLP", "EP", "7-inch", "12-inch", "Box set"], [60, 12, 8, 10, 7, 3])[0]; co[f"G{rr}"] = random.choice(labels); co[f"H{rr}"] = f"{random.choice('ABNPLS')}{random.choice('LRK')}-{random.randint(100, 9999)}"
    co[f"I{rr}"] = random.choices(["M", "NM", "VG+", "VG", "G+"], [8, 30, 35, 20, 7])[0]; co[f"J{rr}"] = random.choices(["M", "NM", "VG+", "VG", "G+"], [5, 25, 35, 25, 10])[0]
    co[f"K{rr}"] = today - dt.timedelta(days=random.randint(0, 1400)); co[f"L{rr}"] = paid
    co[f"M{rr}"] = round(paid * (random.uniform(0.7, 1.6) if yr > 1990 else random.uniform(0.9, 3.0)), 0); co[f"Q{rr}"] = f"{random.choice('ABCDE')}{random.randint(1, 6)}"
for rr in range(4, 3004):
    co[f"A{rr}"] = f'=IF(OR(B{rr}="",C{rr}=""),"",B{rr}&" - "&C{rr})'
    co[f"K{rr}"].number_format = "dd mmm yy"; co[f"P{rr}"].number_format = "dd mmm yy"
    co[f"N{rr}"] = f'=IF(OR(A{rr}="",M{rr}=""),"",N(M{rr})-N(L{rr}))'
    co[f"O{rr}"] = f'=IF(A{rr}="","",COUNTIF(Plays!$B$4:$B$50003,A{rr}))'
    co[f"P{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Plays!$A$4:$A$50003,Plays!$B$4:$B$50003,A{rr})),"Never"))'
    for x in "LMN": co[f"{x}{rr}"].number_format = M
dv(co, '"' + ",".join(genres + ["Pop", "Metal", "Country", "Blues", "Soundtrack", "World", "Other"]) + '"', "E4:E3003"); dv(co, '"LP,2xLP,EP,7-inch,12-inch,Box set,Picture disc"', "F4:F3003")
dv(co, '"M,NM,VG+,VG,G+,G,F,P"', "I4:J3003")
co.conditional_formatting.add("N4:N3003", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="D3F9D8")))
co.conditional_formatting.add("P4:P3003", CellIsRule(operator="equal", formula=['"Never"'], fill=PatternFill("solid", fgColor="FFF3BF")))
co.freeze_panes = "B4"
pl = wb.create_sheet("Plays", 1); title(pl, "Listening log", "One row each time you spin a record. Pick it from the list.")
header(pl, ["Date", "Record", "Side(s)", "Notes"], [11, 34, 9, 24]); r = 4
fav = random.sample(range(len(recs)), 15); d = today - dt.timedelta(days=330)
while d <= today:
    for _ in range(random.choice([0, 0, 1, 1, 2, 3]) + (2 if d.weekday() >= 5 else 0)):
        k = random.choice(fav) if random.random() < 0.5 else random.randrange(0, 85)
        a, t = recs[k]
        if co[f"K{4 + k}"].value <= d: pl[f"A{r}"], pl[f"B{r}"], pl[f"C{r}"] = d, f"{a} - {t}", random.choice(["A+B", "A+B", "A", "B"]); r += 1
    d += dt.timedelta(days=1)
for rr in range(4, 50004): pl[f"A{rr}"].number_format = "dd mmm yy"
dv(pl, "=Collection!$A$4:$A$3003", "B4:B50003"); dv(pl, '"A,B,A+B,C,D,All"', "C4:C50003")
wl = wb.create_sheet("Wishlist", 2); title(wl, "Wishlist", "Records you're hunting for. Green = seen at or under your max price.")
header(wl, ["Artist", "Title", "Pressing wanted", "Max price", "Priority", "Where seen", "Price seen", "Got it?"], [18, 22, 16, 9, 8, 16, 9, 7])
for i in range(10):
    a, t = f"The {random.choice(w1)} {random.choice(w2)}", f"{random.choice(t1)} {random.choice(t2)}"
    wl[f"A{4 + i}"], wl[f"B{4 + i}"], wl[f"D{4 + i}"], wl[f"E{4 + i}"] = a, t, random.choice([20, 30, 40, 60]), random.choice(["High", "Medium", "Low"])
    if random.random() < 0.5: wl[f"F{4 + i}"], wl[f"G{4 + i}"] = random.choice(["Record fair", "Online", "Charity shop", "Local shop"]), random.choice([15, 25, 35, 50, 70])
    wl[f"C{4 + i}"] = random.choice(["Original", "Any", "Reissue OK", "First press"])
for rr in range(4, 504):
    for x in "DG": wl[f"{x}{rr}"].number_format = M
dv(wl, '"High,Medium,Low"', "E4:E503"); dv(wl, '"Yes,No"', "H4:H503")
wl.conditional_formatting.add("G4:G503", FormulaRule(formula=['AND(ISNUMBER($G4),ISNUMBER($D4),$G4<=$D4,$H4<>"Yes")'], fill=PatternFill("solid", fgColor="D3F9D8")))
db = wb.create_sheet("Dashboard", 0); title(db, "Record Collection Dashboard", "Collection totals are all time. Pick a year for the monthly table."); year_cell(db)
kpis(db, [("Records", "=COUNTIF(Collection!A4:A3003,\"?*\")", "0"), ("Total paid", "=SUM(Collection!L4:L3003)", M), ("Estimated value", "=SUM(Collection!M4:M3003)", M), ("Gain", "=B7-B6", M),
          ("Average paid per record", "=IFERROR(B6/B5,0)", M), ("Most valuable", '=IFERROR(INDEX(Collection!A4:A3003,MATCH(MAX(Collection!M4:M3003),Collection!M4:M3003,0)),"")', "@"),
          ("Plays logged", "=COUNTA(Plays!B4:B50003)", "0"), ("Most played", '=IFERROR(INDEX(Collection!A4:A3003,MATCH(MAX(Collection!O4:O3003),Collection!O4:O3003,0)),"")', "@"),
          ("Never played", '=COUNTIF(Collection!P4:P3003,"Never")', "0"), ("Played in the last 30 days", '=COUNTIFS(Collection!P4:P3003,">"&TODAY()-30)', "0"),
          ("Top genre", '=IFERROR(INDEX(D24:D33,MATCH(MAX(E24:E33),E24:E33,0)),"")', "@"), ("Wishlist items", '=COUNTA(Wishlist!A4:A503)-COUNTIF(Wishlist!H4:H503,"Yes")', "0")], start=5, wa=30, wb_=36)
db["B7"].font = Font(bold=True, size=13, color=C)
for c, t in zip("DEF", ["Genre", "Records", "Value"]): db[f"{c}23"] = t; db[f"{c}23"].font = Font(bold=True)
for i, g in enumerate(genres):
    rr = 24 + i; db[f"D{rr}"] = g; db[f"E{rr}"] = f"=COUNTIF(Collection!$E$4:$E$3003,D{rr})"; db[f"F{rr}"] = f"=SUMIFS(Collection!$M$4:$M$3003,Collection!$E$4:$E$3003,D{rr})"; db[f"F{rr}"].number_format = M
db.column_dimensions["D"].width = 12; db.column_dimensions["F"].width = 11
months_table(db, 36, [("Plays", "0", "COUNTIFS(Plays!$A$4:$A$50003,\">=\"&{m1},Plays!$A$4:$A$50003,\"<\"&{m2})"), ("Records added", "0", "COUNTIFS(Collection!$K$4:$K$3003,\">=\"&{m1},Collection!$K$4:$K$3003,\"<\"&{m2})"),
                      ("Spent", M, "SUMIFS(Collection!$L$4:$L$3003,Collection!$K$4:$K$3003,\">=\"&{m1},Collection!$K$4:$K$3003,\"<\"&{m2})")])
db.column_dimensions["A"].width = 30; db.column_dimensions["B"].width = 36
pc = PieChart(); pc.title = "Records by genre"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=23, max_row=33), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=24, max_row=33)); db.add_chart(pc, "H3")
bc = BarChart(); bc.title = "Plays by month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=36, max_row=48), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=37, max_row=48)); db.add_chart(bc, "H18")
howto(wb, C, ["1. Collection: one row per record with artist, title, year, genre, format, label, catalogue number, media and sleeve grade, date bought, price paid, estimated value and shelf. The key, gain, plays and last played fill in.",
              "2. Plays: each time you spin a record, add the date and pick it from the list (it uses the key: artist - title). Yellow 'Never' on Collection = still waiting for its first spin.",
              "3. Wishlist: records you're hunting for with the pressing you want and your max price. Green = you've seen it at or under your max.",
              "4. Dashboard: records, total paid, estimated value and gain, most valuable and most played, never played, top genre and wishlist count, with genre and monthly plays charts, plus records added and money spent by month.",
              "5. Grades: M mint, NM near mint, VG+ very good plus, VG very good, G good. Delete the sample data first."])
wb.save(OUT / "Vinyl-Record-Collection.xlsx")
print("built 5")
