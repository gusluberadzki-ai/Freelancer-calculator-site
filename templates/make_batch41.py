"""Round 46 spreadsheet products into products/. Run: python3 make_batch41.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(46); import math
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
WD7 = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
BLUE = PatternFill("solid", fgColor="DBE4FF")
FR = __import__("openpyxl").formatting.rule.FormulaRule
# 1. Personal inflation calculator
C = "C92A2A"; title, header = kit(C); wb = Workbook(); bs = wb.active; bs.title = "My basket"
title(bs, "My spending basket", "Your monthly spending by category, and what the same things cost a year ago. Your personal inflation rate works out.")
header(bs, ["Category", "Monthly spend now", "Same things a year ago", "Price change", "Weight (share of spending)", "Contribution to my inflation", "Yearly extra cost"], [22, 14, 15, 10, 14, 15, 13])
CT = [("Rent / mortgage", 1600, 1560), ("Groceries", 620, 575), ("Energy (electricity, heating)", 160, 175), ("Transport & fuel", 210, 200), ("Insurance (health, home, car)", 420, 395), ("Eating out", 180, 165),
      ("Phone & internet", 75, 75), ("Clothes", 90, 88), ("Childcare & school", 300, 285), ("Subscriptions", 45, 40), ("Hobbies & leisure", 120, 118), ("Other", 100, 97)]
for i, (n, a, b) in enumerate(CT): bs[f"A{4 + i}"] = n; bs[f"B{4 + i}"] = a; bs[f"C{4 + i}"] = b
for r in range(4, 29):
    for x in "ABC": bs[f"{x}{r}"].fill = BLUE
    for x in "BCG": bs[f"{x}{r}"].number_format = M
    bs[f"D{r}"] = f'=IF(OR(N(B{r})=0,N(C{r})=0),"",B{r}/C{r}-1)'; bs[f"D{r}"].number_format = "0.0%"
    bs[f"E{r}"] = f'=IF(N(B{r})=0,"",B{r}/SUM($B$4:$B$28))'; bs[f"E{r}"].number_format = "0.0%"
    bs[f"F{r}"] = f'=IF(OR(D{r}="",E{r}=""),"",N(C{r})/SUM($C$4:$C$28)*D{r})'; bs[f"F{r}"].number_format = "0.00%"
    bs[f"G{r}"] = f'=IF(OR(N(B{r})=0,N(C{r})=0),"",(B{r}-C{r})*12)'
bs["A29"] = "Total"; bs["A29"].font = Font(bold=True)
for x in "BCG": bs[f"{x}29"] = f"=SUM({x}4:{x}28)"; bs[f"{x}29"].number_format = M; bs[f"{x}29"].font = Font(bold=True)
bs["D29"] = '=IFERROR(B29/C29-1,"")'; bs["D29"].number_format = "0.0%"; bs["D29"].font = Font(bold=True)
bs.conditional_formatting.add("D4:D28", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="C92A2A")))
bs.conditional_formatting.add("D4:D28", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="2B8A3E")))
bs.conditional_formatting.add("F4:F28", DataBarRule(start_type="num", start_value=0, end_type="max", color="FF8787"))
ip = wb.create_sheet("Income"); title(ip, "Income check", "Has your income kept up with your own inflation?")
inputs(ip, [("Take-home pay per month now", 4800, M), ("Take-home pay a year ago", 4650, M), ("Official inflation rate (optional, from news)", 0.02, "0.0%"), ("Savings you hold", 15000, M), ("Interest rate on savings", 0.012, "0.0%")], start=4)
ip.column_dimensions["A"].width = 40; ip.column_dimensions["B"].width = 16
for i, (a, f, nf_) in enumerate([("Pay rise", "=IFERROR(B4/B5-1,\"\")", "0.0%"), ("My inflation rate", "='My basket'!D29", "0.0%"), ("Real pay change (after my inflation)", '=IFERROR((1+B10)/(1+B11)-1,"")', "0.0%"),
                                   ("Left over each month now", "=B4-'My basket'!B29", M), ("Left over each month a year ago", "=B5-'My basket'!C29", M), ("Real return on savings", '=IFERROR((1+B8)/(1+B11)-1,"")', "0.0%"), ("Savings lost to inflation this year (in real terms)", '=IFERROR(-B7*B15,"")', M),
                                   ("My inflation vs official", '=IF(B6="","",B11-B6)', "0.0%")]):
    r = 10 + i; ip[f"A{r}"] = a; ip[f"A{r}"].font = Font(bold=True); ip[f"B{r}"] = f; ip[f"B{r}"].number_format = nf_; ip[f"B{r}"].fill = SOFT
ip.conditional_formatting.add("B12", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
pt = wb.create_sheet("Price tracker"); title(pt, "Price tracker", "Track the price of everyday items over time (e.g. once a month) to see what's rising fastest.")
header(pt, ["Item", "Size", "Shop", "Price then", "Date then", "Price now", "Date now", "Change", "Per year"], [20, 9, 12, 10, 11, 10, 11, 9, 9])
IT = [("Milk", "1 l", 1.55, 1.69), ("Bread", "500 g", 2.80, 3.10), ("Butter", "250 g", 2.95, 3.40), ("Coffee", "500 g", 7.90, 9.20), ("Eggs", "6", 3.60, 3.95), ("Pasta", "500 g", 1.70, 1.80), ("Bananas", "1 kg", 2.40, 2.35), ("Olive oil", "1 l", 9.50, 12.90), ("Cheese", "200 g", 3.90, 4.20), ("Petrol", "1 l", 1.88, 1.79)]
for i, (n, s_, a, b) in enumerate(IT):
    r = 4 + i
    for c_, x in zip("ABCDEFG", [n, s_, "Supermarket" if n != "Petrol" else "Station", a, today - dt.timedelta(days=365), b, today - dt.timedelta(days=3)]): pt[f"{c_}{r}"] = x
for r in range(4, 104):
    for x in "ABCDEFG": pt[f"{x}{r}"].fill = BLUE
    for x in "DF": pt[f"{x}{r}"].number_format = M
    for x in "EG": pt[f"{x}{r}"].number_format = "dd mmm yyyy"
    pt[f"H{r}"] = f'=IF(OR(N(D{r})=0,F{r}=""),"",F{r}/D{r}-1)'; pt[f"H{r}"].number_format = "0.0%"
    pt[f"I{r}"] = f'=IF(OR(H{r}="",G{r}="",E{r}="",G{r}<=E{r}),"",(1+H{r})^(365/(G{r}-E{r}))-1)'; pt[f"I{r}"].number_format = "0.0%"
pt.conditional_formatting.add("H4:H103", ColorScaleRule(start_type="num", start_value=-0.1, start_color="B2F2BB", mid_type="num", mid_value=0, mid_color="FFFFFF", end_type="num", end_value=0.2, end_color="FFA8A8"))
db = wb.create_sheet("Dashboard", 0); title(db, "Personal Inflation Dashboard", "Your own inflation rate, based on what you actually spend.")
kpis(db, [("My personal inflation rate", "='My basket'!D29", "0.0%"), ("Official rate (for comparison)", "=Income!B6", "0.0%"), ("Monthly spending now", "='My basket'!B29", M), ("Extra cost per year vs last year", "='My basket'!G29", M),
          ("Biggest driver", '=IFERROR(INDEX(\'My basket\'!A4:A28,MATCH(MAX(\'My basket\'!F4:F28),\'My basket\'!F4:F28,0)),"")', "@"), ("Fastest rising category", '=IFERROR(INDEX(\'My basket\'!A4:A28,MATCH(MAX(\'My basket\'!D4:D28),\'My basket\'!D4:D28,0)),"")', "@"),
          ("Pay rise", "=Income!B10", "0.0%"), ("Real pay change", "=Income!B12", "0.0%"), ("Real return on savings", "=Income!B15", "0.0%"), ("Fastest rising item (price tracker)", '=IFERROR(INDEX(\'Price tracker\'!A4:A103,MATCH(MAX(\'Price tracker\'!H4:H103),\'Price tracker\'!H4:H103,0)),"")', "@")], start=4, wa=34, wb_=22)
db.conditional_formatting.add("B11", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
bc = BarChart(); bc.title = "Price change by category"; bc.type = "bar"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(bs, min_col=4, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(bs, min_col=1, min_row=4, max_row=15)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Where my money goes"; pc.height = 8; pc.width = 12
pc.add_data(Reference(bs, min_col=2, min_row=3, max_row=15), titles_from_data=True); pc.set_categories(Reference(bs, min_col=1, min_row=4, max_row=15)); db.add_chart(pc, "D21")
howto(wb, C, ["1. My basket: for each category, type what you spend in a typical month now and what the same things cost a year ago (from old bank statements, receipts or bills). Add or rename categories.",
              "2. The price change, each category's weight, its contribution to your inflation and the extra cost per year fill in. The total row gives your personal inflation rate.",
              "3. Income: add your take-home pay now and a year ago, your savings and their interest rate, and the official inflation rate if you want to compare. You'll see your real pay change and the real return on savings.",
              "4. Price tracker: note the price of everyday items now and then; the change and a yearly rate fill in.",
              "5. Dashboard: your inflation rate, extra cost per year, the biggest driver, the fastest rising category and item, real pay and savings changes, with charts.",
              "6. Official inflation uses an average basket; yours depends on what you buy. The sample numbers are made up; replace them with your own."])
wb.save(OUT / "Personal-Inflation-Calculator.xlsx")

# 2. Kids growth tracker
C = "1098AD"; title, header = kit(C); wb = Workbook(); kd = wb.active; kd.title = "Children"
title(kd, "Children", "Names and birthdays. Up to 6 children.")
header(kd, ["Name", "Date of birth", "Age now (years)", "Latest height (cm)", "Latest weight (kg)", "Latest BMI", "Grown in last 12 months (cm)", "Last measured"], [14, 12, 10, 12, 12, 9, 16, 12])
KS = [("Mia", dt.date(today.year - 9, 4, 12), 50, 3.3), ("Leo", dt.date(today.year - 5, 9, 3), 49, 3.5)]
for i, (n, b, _, _) in enumerate(KS): kd[f"A{4 + i}"] = n; kd[f"B{4 + i}"] = b
ME = "Measurements!"; N = 1000
for r in range(4, 10):
    kd[f"A{r}"].fill = BLUE; kd[f"B{r}"].fill = BLUE; kd[f"B{r}"].number_format = "dd mmm yyyy"
    kd[f"C{r}"] = f'=IF(B{r}="","",ROUND((TODAY()-B{r})/365.25,1))'; kd[f"C{r}"].number_format = "0.0"
    kd[f"H{r}"] = f'=IF(A{r}="","",IFERROR(1/(1/_xlfn.MAXIFS({ME}$A$4:$A${N + 3},{ME}$B$4:$B${N + 3},A{r})),""))'; kd[f"H{r}"].number_format = "dd mmm yyyy"
    kd[f"D{r}"] = f'=IF(H{r}="","",SUMIFS({ME}$D$4:$D${N + 3},{ME}$B$4:$B${N + 3},A{r},{ME}$A$4:$A${N + 3},H{r}))'; kd[f"D{r}"].number_format = "0.0"
    kd[f"E{r}"] = f'=IF(H{r}="","",SUMIFS({ME}$E$4:$E${N + 3},{ME}$B$4:$B${N + 3},A{r},{ME}$A$4:$A${N + 3},H{r}))'; kd[f"E{r}"].number_format = "0.0"
    kd[f"F{r}"] = f'=IF(OR(D{r}="",N(D{r})=0,N(E{r})=0),"",ROUND(E{r}/(D{r}/100)^2,1))'
    kd[f"G{r}"] = f'=IF(H{r}="","",IFERROR(D{r}-INDEX({ME}$D$4:$D${N + 3},MATCH(_xlfn.MAXIFS({ME}$A$4:$A${N + 3},{ME}$B$4:$B${N + 3},A{r},{ME}$A$4:$A${N + 3},"<="&H{r}-330),{ME}$A$4:$A${N + 3},0)),""))'; kd[f"G{r}"].number_format = "0.0"
ms = wb.create_sheet("Measurements"); title(ms, "Measurements", "Measure every few months, at the same time of day, without shoes.")
header(ms, ["Date", "Child", "Age (years)", "Height (cm)", "Weight (kg)", "Shoe size", "Clothes size", "Notes"], [12, 12, 9, 10, 10, 9, 11, 26])
rows = []
for n, b, h0, w0 in KS:
    age0 = (today - b).days / 365.25
    for k in range(int(age0 * 2) + 1):
        d = b + dt.timedelta(days=int(k * 182.6))
        if d > today or (today - d).days > 365 * 4: continue
        a = k / 2; h = 50 + 25 * min(a, 1) + 10 * max(0, min(a, 2) - 1) + 6.2 * max(0, a - 2) + random.uniform(-.6, .6); w = 3.4 + 6.6 * min(a, 1) + 2.4 * max(0, min(a, 2) - 1) + 2.3 * max(0, a - 2) + random.uniform(-.3, .3)
        rows.append((d, n, round(h, 1), round(w, 1), "EU " + str(int(17 + a * 1.6)), f"{int(a) + 1} yrs"))
rows.sort()
for i, (d, n, h, w, s_, cl) in enumerate(rows):
    r = 4 + i
    for c_, x in zip("ABDEFG", [d, n, h, w, s_, cl]): ms[f"{c_}{r}"] = x
for r in range(4, N + 4):
    ms[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABDEFGH": ms[f"{x}{r}"].fill = BLUE
    ms[f"C{r}"] = f'=IF(OR(A{r}="",B{r}=""),"",IFERROR(ROUND((A{r}-INDEX(Children!$B$4:$B$9,MATCH(B{r},Children!$A$4:$A$9,0)))/365.25,1),""))'; ms[f"C{r}"].number_format = "0.0"
    for x in "DE": ms[f"{x}{r}"].number_format = "0.0"
dv(ms, "=Children!$A$4:$A$9", f"B4:B{N + 3}")
ch = wb.create_sheet("Chart data"); title(ch, "Chart data", "Pick a child in B3 to chart their height and weight by age.")
ch["A3"] = "Child"; ch["B3"] = "Mia"; ch["B3"].fill = BLUE; ch["A3"].font = Font(bold=True); dv(ch, "=Children!$A$4:$A$9", "B3")
header(ch, ["Age (years)", "Height (cm)", "Weight (kg)"], [12, 12, 12], row=5, freeze=False)
for i in range(19):
    r = 6 + i; ch[f"A{r}"] = i
    ch[f"B{r}"] = f'=IFERROR(AVERAGEIFS(Measurements!$D$4:$D${N + 3},Measurements!$B$4:$B${N + 3},$B$3,Measurements!$C$4:$C${N + 3},">="&A{r}-0.25,Measurements!$C$4:$C${N + 3},"<"&A{r}+0.25),NA())'
    ch[f"C{r}"] = f'=IFERROR(AVERAGEIFS(Measurements!$E$4:$E${N + 3},Measurements!$B$4:$B${N + 3},$B$3,Measurements!$C$4:$C${N + 3},">="&A{r}-0.25,Measurements!$C$4:$C${N + 3},"<"&A{r}+0.25),NA())'
    for x in "BC": ch[f"{x}{r}"].number_format = "0.0"
ch.conditional_formatting.add("B6:C24", FR(formula=["ISNA(B6)"], font=Font(color="FFFFFF")))
db = wb.create_sheet("Dashboard", 0); title(db, "Growth Dashboard", "Each child's latest height and weight, and how much they've grown. A family record, not medical advice.")
header(db, ["Child", "Age", "Height (cm)", "Weight (kg)", "Grown in 12 months (cm)", "Last measured", "Next measure due"], [14, 7, 11, 11, 15, 13, 14], row=4, freeze=False)
for i in range(6):
    r = 5 + i; s_ = 4 + i
    db[f"A{r}"] = f'=IF(Children!A{s_}="","",Children!A{s_})'
    for c_, src, nf_ in [("B", "C", "0.0"), ("C", "D", "0.0"), ("D", "E", "0.0"), ("E", "G", "0.0"), ("F", "H", "dd mmm yyyy")]:
        db[f"{c_}{r}"] = f'=IF(A{r}="","",Children!{src}{s_})'; db[f"{c_}{r}"].number_format = nf_
    db[f"G{r}"] = f'=IF(OR(A{r}="",F{r}=""),"",F{r}+Settings!$B$4)'; db[f"G{r}"].number_format = "dd mmm yyyy"
db.conditional_formatting.add("G5:G10", FR(formula=['AND(G5<>"",G5<=TODAY())'], fill=PatternFill("solid", fgColor="FFE066")))
st = wb.create_sheet("Settings"); title(st, "Settings", "How often you want to measure.")
inputs(st, [("Measure every (days)", 90, "0")], start=4); st.column_dimensions["A"].width = 28
lc = LineChart(); lc.title = "Height by age (child in Chart data!B3)"; lc.height = 7.5; lc.width = 16; lc.y_axis.title = "cm"; lc.x_axis.title = "age"
lc.add_data(Reference(ch, min_col=2, min_row=5, max_row=24), titles_from_data=True); lc.set_categories(Reference(ch, min_col=1, min_row=6, max_row=24)); db.add_chart(lc, "A13")
l2 = LineChart(); l2.title = "Weight by age"; l2.height = 7.5; l2.width = 14; l2.y_axis.title = "kg"
l2.add_data(Reference(ch, min_col=3, min_row=5, max_row=24), titles_from_data=True); l2.set_categories(Reference(ch, min_col=1, min_row=6, max_row=24)); db.add_chart(l2, "E13")
howto(wb, C, ["1. Children: add each child's name and date of birth (up to 6).",
              "2. Measurements: every few months, add the date, child, height and weight (plus shoe and clothes size if you like). Age at the time works out.",
              "3. Children tab and Dashboard: latest height, weight and BMI, how much each child grew in the last 12 months, when they were last measured and when the next measurement is due (yellow when due).",
              "4. Chart data: pick a child in B3 to chart their height and weight by age on the dashboard.",
              "5. Tip: measure at the same time of day, without shoes, standing against a wall. Great for pencil-mark-on-the-door-frame moments too.",
              "6. A family record, not medical advice: if you're worried about growth, ask your doctor, who uses proper growth charts. The sample children are made up."])
wb.save(OUT / "Kids-Growth-Tracker.xlsx")

# 3. Fragrance collection & wear log
C = "862E9C"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "My fragrances", "Every bottle you own: what it smells like, what you paid and how much is left.")
header(co, ["Fragrance", "Brand", "Type", "Scent family", "Bottle (ml)", "Price paid", "Bought", "% left", "Price per ml", "Value left", "Times worn", "Last worn", "Cost per wear", "Rating /5", "Season"], [20, 14, 9, 12, 9, 10, 11, 7, 9, 9, 9, 11, 9, 8, 10])
TY = ["EDP", "EDT", "Parfum", "Cologne", "Body mist", "Oil"]; FAM = ["Citrus", "Floral", "Woody", "Oriental / amber", "Fresh / aquatic", "Gourmand", "Green", "Fruity", "Spicy", "Musky", "Leather", "Chypre"]; SEA = ["Spring", "Summer", "Autumn", "Winter", "All year", "Evening"]
FS = [("Morning Neroli", "Maison Ora", "EDT", "Citrus", 100, 85, "Summer", 4), ("Velvet Iris", "Atelier Nine", "EDP", "Floral", 50, 120, "Spring", 5), ("Cedar Smoke", "North & Pine", "EDP", "Woody", 100, 140, "Autumn", 4),
      ("Amber Night", "Maison Ora", "Parfum", "Oriental / amber", 30, 160, "Evening", 5), ("Sea Salt Air", "Coastline", "Cologne", "Fresh / aquatic", 100, 45, "Summer", 3), ("Vanilla Bean", "Sweet Shop", "EDP", "Gourmand", 50, 65, "Winter", 4),
      ("Fig Leaf", "Green Room", "EDT", "Green", 75, 90, "Spring", 4), ("Pink Pepper Rose", "Atelier Nine", "EDP", "Spicy", 50, 110, "All year", 3)]
for i, (n, b, t, f, ml, p, s_, rt) in enumerate(FS):
    r = 4 + i
    for c_, x in zip("ABCDEFGHNO", [n, b, t, f, ml, p, today - dt.timedelta(days=random.randint(60, 900)), random.choice([0.35, 0.5, 0.6, 0.75, 0.9]), rt, s_]): co[f"{c_}{r}"] = x
WL = "'Wear log'!"; NW = 1500
for r in range(4, 104):
    for x in "ABCDEFGHNO": co[f"{x}{r}"].fill = BLUE
    co[f"F{r}"].number_format = M; co[f"G{r}"].number_format = "dd mmm yyyy"; co[f"H{r}"].number_format = "0%"
    co[f"I{r}"] = f'=IF(OR(N(E{r})=0,N(F{r})=0),"",F{r}/E{r})'; co[f"I{r}"].number_format = M
    co[f"J{r}"] = f'=IF(OR(I{r}="",H{r}=""),"",F{r}*H{r})'; co[f"J{r}"].number_format = M
    co[f"K{r}"] = f'=IF(A{r}="","",COUNTIF({WL}$B$4:$B${NW + 3},A{r}))'
    co[f"L{r}"] = f'=IF(OR(A{r}="",N(K{r})=0),"",_xlfn.MAXIFS({WL}$A$4:$A${NW + 3},{WL}$B$4:$B${NW + 3},A{r}))'; co[f"L{r}"].number_format = "dd mmm yyyy"
    co[f"M{r}"] = f'=IF(OR(N(F{r})=0,N(K{r})=0),"",F{r}/K{r})'; co[f"M{r}"].number_format = M
dv(co, '"' + ",".join(TY) + '"', "C4:C103"); dv(co, '"' + ",".join(FAM) + '"', "D4:D103"); dv(co, '"' + ",".join(SEA) + '"', "O4:O103"); dv(co, '"1,2,3,4,5"', "N4:N103")
co.conditional_formatting.add("H4:H103", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="CC5DE8"))
co.conditional_formatting.add("H4:H103", CellIsRule(operator="lessThan", formula=["0.15"], fill=PatternFill("solid", fgColor="FFE066")))
wl = wb.create_sheet("Wear log"); title(wl, "Wear log", "One row each time you wear a fragrance.")
header(wl, ["Date", "Fragrance", "Occasion", "Weather", "Sprays", "Lasted (hours)", "Compliments", "Notes", "Day"], [12, 20, 12, 10, 8, 11, 11, 26, 7])
OC = ["Work", "Weekend", "Date night", "Party", "Gym", "Travel", "At home", "Wedding"]; WE = ["Hot", "Warm", "Mild", "Cold", "Rainy"]
d = today - dt.timedelta(days=90); i = 0
while d <= today:
    if random.random() < 0.75:
        f = random.choice(FS); r = 4 + i; i += 1
        for c_, x in zip("ABCDEFG", [d, f[0], random.choice(OC), random.choice(WE), random.randint(2, 5), random.choice([3, 4, 5, 6, 7, 8, 10]), random.choice([0, 0, 0, 1, 1, 2])]): wl[f"{c_}{r}"] = x
    d += dt.timedelta(days=1)
for r in range(4, NW + 4):
    wl[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGH": wl[f"{x}{r}"].fill = BLUE
    wl[f"I{r}"] = f'=IF(A{r}="","",CHOOSE(WEEKDAY(A{r},2),"Mon","Tue","Wed","Thu","Fri","Sat","Sun"))'
dv(wl, "=Collection!$A$4:$A$103", f"B4:B{NW + 3}"); dv(wl, '"' + ",".join(OC) + '"', f"C4:C{NW + 3}"); dv(wl, '"' + ",".join(WE) + '"', f"D4:D{NW + 3}")
wi = wb.create_sheet("Wishlist"); title(wi, "Wishlist & samples", "Fragrances to try, samples you've tested and what you'd buy next.")
header(wi, ["Fragrance", "Brand", "Scent family", "Tried as sample?", "First impression", "Rating /5", "Price", "Size (ml)", "Price per ml", "Where to buy", "Buy next?"], [20, 14, 12, 10, 24, 8, 9, 9, 9, 14, 9])
for i, row in enumerate([("Tobacco Honey", "North & Pine", "Oriental / amber", "Yes", "Warm, sweet, long lasting", 5, 135, 50, "Yes"), ("Lime Basil", "Coastline", "Citrus", "Yes", "Lovely but fades fast", 3, 55, 100, "Maybe"), ("White Musk", "Sweet Shop", "Musky", "No", "", "", 40, 50, "")]):
    for c_, x in zip("ABCDEFGHK", row): wi[f"{c_}{4 + i}"] = x
for r in range(4, 54):
    for x in "ABCDEFGHJK": wi[f"{x}{r}"].fill = BLUE
    wi[f"G{r}"].number_format = M
    wi[f"I{r}"] = f'=IF(OR(N(G{r})=0,N(H{r})=0),"",G{r}/H{r})'; wi[f"I{r}"].number_format = M
dv(wi, '"Yes,No"', "D4:D53"); dv(wi, '"Yes,Maybe,No"', "K4:K53"); dv(wi, '"' + ",".join(FAM) + '"', "C4:C53")
cs = wb.create_sheet("Stats"); title(cs, "Stats", "Wears by scent family and occasion.")
header(cs, ["Scent family", "Bottles", "Wears", "Value left"], [18, 9, 9, 11], row=3, freeze=False)
for i, f in enumerate(FAM):
    r = 4 + i; cs[f"A{r}"] = f; cs[f"B{r}"] = f"=COUNTIF(Collection!$D$4:$D$103,A{r})"; cs[f"C{r}"] = f"=SUMIFS(Collection!$K$4:$K$103,Collection!$D$4:$D$103,A{r})"
    cs[f"D{r}"] = f"=SUMIFS(Collection!$J$4:$J$103,Collection!$D$4:$D$103,A{r})"; cs[f"D{r}"].number_format = M
cs["F3"] = "Occasion"; cs["G3"] = "Wears"; cs["H3"] = "Avg hours lasted"
for x in "FGH": cs[f"{x}3"].font = Font(bold=True, color="FFFFFF"); cs[f"{x}3"].fill = PatternFill("solid", fgColor=C)
cs.column_dimensions["F"].width = 14; cs.column_dimensions["H"].width = 15
for i, o in enumerate(OC):
    r = 4 + i; cs[f"F{r}"] = o; cs[f"G{r}"] = f"=COUNTIF('Wear log'!$C$4:$C${NW + 3},F{r})"
    cs[f"H{r}"] = f"=IFERROR(AVERAGEIFS('Wear log'!$F$4:$F${NW + 3},'Wear log'!$C$4:$C${NW + 3},F{r}),\"\")"; cs[f"H{r}"].number_format = "0.0"
db = wb.create_sheet("Dashboard", 0); title(db, "Fragrance Dashboard", "Your collection at a glance.")
kpis(db, [("Bottles", "=COUNTA(Collection!A4:A103)", "0"), ("Collection cost", "=SUM(Collection!F4:F103)", M), ("Value of what's left", "=SUM(Collection!J4:J103)", M), ("Wears logged", f"=COUNTA('Wear log'!A4:A{NW + 3})", "0"),
          ("Most worn", '=IFERROR(INDEX(Collection!A4:A103,MATCH(MAX(Collection!K4:K103),Collection!K4:K103,0)),"")', "@"), ("Longest lasting (avg hours)", f'=IFERROR(INDEX(Collection!A4:A103,MATCH(MAX(Collection!P4:P103),Collection!P4:P103,0)),"")', "@"),
          ("Best value (lowest cost per wear)", '=IFERROR(INDEX(Collection!A4:A103,MATCH(MIN(Collection!M4:M103),Collection!M4:M103,0)),"")', "@"), ("Running low (under 15% left)", '=COUNTIFS(Collection!H4:H103,"<0.15",Collection!A4:A103,"<>")', "0"),
          ("Not worn in 60+ days", '=COUNTIFS(Collection!L4:L103,"<"&TODAY()-60)+COUNTIFS(Collection!A4:A103,"<>",Collection!K4:K103,0)', "0"), ("Compliments received", f"=SUM('Wear log'!G4:G{NW + 3})", "0")], start=4, wa=32, wb_=20)
co["P3"] = "Avg hours"; co["P3"].font = Font(bold=True, color="FFFFFF"); co["P3"].fill = PatternFill("solid", fgColor=C); co.column_dimensions["P"].width = 9
for r in range(4, 104):
    co[f"P{r}"] = f'=IF(N(K{r})=0,"",AVERAGEIFS({WL}$F$4:$F${NW + 3},{WL}$B$4:$B${NW + 3},A{r}))'; co[f"P{r}"].number_format = "0.0"
bc = BarChart(); bc.title = "Wears per fragrance"; bc.type = "bar"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(co, min_col=11, min_row=3, max_row=11), titles_from_data=True); bc.set_categories(Reference(co, min_col=1, min_row=4, max_row=11)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Wears by occasion"; pc.height = 8; pc.width = 12
pc.add_data(Reference(cs, min_col=7, min_row=3, max_row=11), titles_from_data=True); pc.set_categories(Reference(cs, min_col=6, min_row=4, max_row=11)); db.add_chart(pc, "D21")
howto(wb, C, ["1. Collection: add each bottle with its type, scent family, size, price, date bought, roughly how much is left and your rating. Price per ml and value left fill in.",
              "2. Wear log: add a row each time you wear one, with the occasion, weather, sprays, how long it lasted and any compliments.",
              "3. The collection then shows times worn, last worn, cost per wear and average hours lasted for each bottle.",
              "4. Wishlist: note samples you've tried and what you'd like to buy next, with price per ml to compare sizes.",
              "5. Stats and Dashboard: bottles, cost, value left, most worn, longest lasting, best value, bottles running low and ones you've neglected.",
              "6. The sample fragrances and brands are made up; replace them with your own."])
wb.save(OUT / "Fragrance-Collection-Tracker.xlsx")

# 4. Building brick set collection
C = "E67700"; title, header = kit(C); wb = Workbook(); se = wb.active; se.title = "Sets"
title(se, "My brick sets", "Every building brick set you own or want: pieces, price, condition and status.")
header(se, ["Set number", "Set name", "Theme", "Year", "Pieces", "Minifigures", "Status", "Price paid", "Retail price", "Est. value now", "Box?", "Instructions?", "Complete?", "Built on", "Price per piece", "Gain / loss"], [10, 22, 12, 7, 8, 9, 11, 10, 10, 10, 6, 10, 9, 11, 9, 10])
ST = ["Built", "Displayed", "Boxed (sealed)", "In pieces", "Wishlist", "Sold"]; TH = ["City", "Space", "Castle", "Technic", "Creator", "Architecture", "Train", "Pirates", "Botanical", "Ideas", "Other"]
SS = [("10001", "Harbour Lighthouse", "City", 2021, 742, 4, "Displayed", 69.99, 79.99, 95, "Yes", "Yes", "Yes"), ("10002", "Lunar Rover Base", "Space", 2019, 1105, 6, "Built", 99.99, 99.99, 140, "Yes", "Yes", "Yes"),
      ("10003", "Mountain Fortress", "Castle", 2016, 1979, 9, "In pieces", 120, 149.99, 210, "No", "Yes", "No"), ("10004", "Off-Road Crane", "Technic", 2022, 2883, 0, "Built", 185, 229.99, 200, "Yes", "Yes", "Yes"),
      ("10005", "Corner Bakery", "Creator", 2023, 2516, 7, "Displayed", 179.99, 179.99, 190, "Yes", "Yes", "Yes"), ("10006", "Steam Express", "Train", 2018, 1342, 5, "Boxed (sealed)", 110, 129.99, 230, "Yes", "Yes", "Yes"),
      ("10007", "Bonsai Tree", "Botanical", 2024, 878, 0, "Displayed", 44.99, 49.99, 50, "Yes", "Yes", "Yes"), ("10008", "Skull Island Ship", "Pirates", 2020, 2545, 8, "Wishlist", "", 199.99, 240, "", "", "")]
for i, row in enumerate(SS):
    for c_, x in zip("ABCDEFGHIJKLM", row): se[f"{c_}{4 + i}"] = x
    if row[6] in ("Built", "Displayed"): se[f"N{4 + i}"] = today - dt.timedelta(days=random.randint(30, 1200))
for r in range(4, 304):
    for x in "ABCDEFGHIJKLMN": se[f"{x}{r}"].fill = BLUE
    for x in "HIJ": se[f"{x}{r}"].number_format = M
    se[f"N{r}"].number_format = "dd mmm yyyy"
    se[f"O{r}"] = f'=IF(OR(N(E{r})=0,N(H{r})=0),"",H{r}/E{r})'; se[f"O{r}"].number_format = "0.000"
    se[f"P{r}"] = f'=IF(OR(N(H{r})=0,N(J{r})=0,G{r}="Wishlist"),"",J{r}-H{r})'; se[f"P{r}"].number_format = M
dv(se, '"' + ",".join(ST) + '"', "G4:G303"); dv(se, '"' + ",".join(TH) + '"', "C4:C303")
for x in "KLM": dv(se, '"Yes,No"', f"{x}4:{x}303")
se.conditional_formatting.add("P4:P303", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="2B8A3E", bold=True)))
se.conditional_formatting.add("P4:P303", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A")))
se.conditional_formatting.add("A4:P303", FR(formula=['$G4="Wishlist"'], fill=PatternFill("solid", fgColor="FFF3BF")))
mp = wb.create_sheet("Missing pieces"); title(mp, "Missing pieces", "Parts you need to complete a set.")
header(mp, ["Set number", "Set name", "Part / element", "Colour", "Qty needed", "Price each", "Total", "Ordered?", "Received?"], [10, 20, 22, 11, 9, 9, 9, 9, 9])
for i, row in enumerate([("10003", "1x2 hinge plate", "Dark grey", 2, 0.25, "Yes", "No"), ("10003", "Knight's shield", "Blue", 1, 1.20, "No", "No"), ("10003", "2x4 brick", "Light grey", 6, 0.12, "Yes", "Yes")]):
    for c_, x in zip("ACDEFHI", row): mp[f"{c_}{4 + i}"] = x
for r in range(4, 204):
    for x in "ACDEFHI": mp[f"{x}{r}"].fill = BLUE
    mp[f"B{r}"] = f'=IF(A{r}="","",IFERROR(INDEX(Sets!$B$4:$B$303,MATCH(A{r},Sets!$A$4:$A$303,0)),"?"))'
    mp[f"F{r}"].number_format = M; mp[f"G{r}"] = f'=IF(OR(N(E{r})=0,N(F{r})=0),"",E{r}*F{r})'; mp[f"G{r}"].number_format = M
    dv(mp, '"Yes,No"', f"H{r}:I{r}")
mp.conditional_formatting.add("A4:I203", FR(formula=['$I4="Yes"'], font=Font(color="868E96", strike=True)))
tt = wb.create_sheet("By theme"); title(tt, "By theme", "Owned sets (not wishlist or sold) per theme.")
header(tt, ["Theme", "Sets", "Pieces", "Paid", "Value now"], [14, 7, 10, 11, 11], row=3, freeze=False)
for i, t in enumerate(TH):
    r = 4 + i; tt[f"A{r}"] = t
    tt[f"B{r}"] = f'=COUNTIFS(Sets!$C$4:$C$303,A{r},Sets!$G$4:$G$303,"<>Wishlist",Sets!$G$4:$G$303,"<>Sold")'
    for c_, src in (("C", "E"), ("D", "H"), ("E", "J")):
        tt[f"{c_}{r}"] = f'=SUMIFS(Sets!${src}$4:${src}$303,Sets!$C$4:$C$303,A{r},Sets!$G$4:$G$303,"<>Wishlist",Sets!$G$4:$G$303,"<>Sold")'
    for x in "DE": tt[f"{x}{r}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Brick Collection Dashboard", "Your sets, pieces and what the collection is worth.")
OW = 'Sets!$G$4:$G$303,"<>Wishlist",Sets!$G$4:$G$303,"<>Sold"'
kpis(db, [("Sets owned", f'=COUNTIFS(Sets!$A$4:$A$303,"<>",{OW})', "0"), ("Total pieces", f"=SUMIFS(Sets!$E$4:$E$303,{OW})", "#,##0"), ("Minifigures", f"=SUMIFS(Sets!$F$4:$F$303,{OW})", "0"),
          ("Total paid", f"=SUMIFS(Sets!$H$4:$H$303,{OW})", M), ("Estimated value now", f"=SUMIFS(Sets!$J$4:$J$303,{OW})", M), ("Gain / loss", "=B8-B7", M),
          ("Sealed sets", '=COUNTIF(Sets!G4:G303,"Boxed (sealed)")', "0"), ("Incomplete sets", f'=COUNTIFS(Sets!$M$4:$M$303,"No",{OW})', "0"), ("Wishlist sets", '=COUNTIF(Sets!G4:G303,"Wishlist")', "0"),
          ("Wishlist cost (retail)", '=SUMIFS(Sets!I4:I303,Sets!G4:G303,"Wishlist")', M), ("Missing parts still to get", '=SUMIFS(\'Missing pieces\'!E4:E203,\'Missing pieces\'!I4:I203,"<>Yes")', "0")], start=4, wa=28, wb_=16)
db.conditional_formatting.add("B9", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A", bold=True)))
bc = BarChart(); bc.title = "Pieces by theme"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(tt, min_col=3, min_row=3, max_row=14), titles_from_data=True); bc.set_categories(Reference(tt, min_col=1, min_row=4, max_row=14)); db.add_chart(bc, "D4")
b2 = BarChart(); b2.title = "Paid vs value by theme"; b2.height = 8; b2.width = 15
b2.add_data(Reference(tt, min_col=4, max_col=5, min_row=3, max_row=14), titles_from_data=True); b2.set_categories(Reference(tt, min_col=1, min_row=4, max_row=14)); db.add_chart(b2, "D21")
howto(wb, C, ["1. Sets: add each set with its number, name, theme, year, pieces, minifigures, status, price paid, retail price and your estimate of today's value. Wishlist rows turn yellow.",
              "2. Tick whether you still have the box and instructions and whether it's complete. Price per piece and gain or loss fill in.",
              "3. Missing pieces: list parts you need for incomplete sets; the set name fills in from the set number. Received parts are struck through.",
              "4. By theme and Dashboard: sets owned, pieces, minifigures, paid vs estimated value, sealed and incomplete sets, wishlist and parts still to find.",
              "5. Values are your own estimates (e.g. from recent sold listings); update them now and then.",
              "6. Works with any brand of building bricks. The sample sets and numbers are made up; replace them with your own."])
wb.save(OUT / "Brick-Set-Collection-Tracker.xlsx")

# 5. Typing speed practice tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); tl = wb.active; tl.title = "Practice log"
title(tl, "Typing practice log", "One row per typing test or practice session. Net WPM and accuracy work out.")
header(tl, ["Date", "Minutes", "Test / site", "Mode", "Gross WPM", "Errors", "Accuracy %", "Net WPM", "Week", "Notes"], [12, 8, 14, 12, 9, 7, 10, 9, 9, 26])
MO = ["Words test", "Quotes", "Numbers", "Code", "Drills", "Real writing"]; NL = 2000
d = today - dt.timedelta(days=108); i = 0; base = 38.0
while d <= today:
    if random.random() < 0.7 or (today - d).days < 4:
        r = 4 + i; i += 1; base += random.uniform(0.03, 0.22); mins = random.choice([1, 1, 2, 3, 5, 10, 15])
        g = round(base + random.uniform(-4, 5)); e = random.randint(0, max(1, int(g * mins * 0.03)))
        for c_, x in zip("ABCDEF", [d, mins, random.choice(["Online test", "Practice app", "Typing book"]), random.choice(MO), g, e]): tl[f"{c_}{r}"] = x
    d += dt.timedelta(days=1)
for r in range(4, NL + 4):
    tl[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFJ": tl[f"{x}{r}"].fill = BLUE
    tl[f"G{r}"] = f'=IF(OR(N(E{r})=0,N(B{r})=0),"",MAX(0,1-F{r}/(E{r}*B{r})))'; tl[f"G{r}"].number_format = "0.0%"
    tl[f"H{r}"] = f'=IF(OR(N(E{r})=0,N(B{r})=0),"",MAX(0,ROUND(E{r}-F{r}/B{r},1)))'; tl[f"H{r}"].number_format = "0.0"
    tl[f"I{r}"] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'; tl[f"I{r}"].number_format = "dd mmm"
dv(tl, '"' + ",".join(MO) + '"', f"D4:D{NL + 3}")
tl.conditional_formatting.add(f"H4:H{NL + 3}", ColorScaleRule(start_type="min", start_color="FFF5F5", end_type="max", end_color="74C0FC"))
tl.conditional_formatting.add(f"G4:G{NL + 3}", CellIsRule(operator="lessThan", formula=["0.95"], font=Font(color="C92A2A")))
gs = wb.create_sheet("Goals"); title(gs, "Goals", "Your target speed and accuracy.")
inputs(gs, [("Target net WPM", 60, "0"), ("Target accuracy", 0.97, "0%"), ("Target date", today + dt.timedelta(days=90), "dd mmm yyyy"), ("Practice minutes per week goal", 30, "0")], start=4)
gs.column_dimensions["A"].width = 32; gs.column_dimensions["B"].width = 14
wk = wb.create_sheet("Weekly"); title(wk, "Weekly progress", "Average net WPM, accuracy and practice time per week.")
header(wk, ["Week starting", "Sessions", "Minutes", "Avg net WPM", "Best net WPM", "Avg accuracy", "Minutes goal met?"], [13, 9, 9, 11, 11, 11, 14], row=3, freeze=False)
w0 = today - dt.timedelta(days=today.weekday()) - dt.timedelta(weeks=15)
for k in range(16):
    r = 4 + k; wk[f"A{r}"] = w0 + dt.timedelta(weeks=k); wk[f"A{r}"].number_format = "dd mmm yyyy"
    LG = f"'Practice log'!"
    wk[f"B{r}"] = f"=COUNTIF({LG}$I$4:$I${NL + 3},A{r})"
    wk[f"C{r}"] = f"=SUMIFS({LG}$B$4:$B${NL + 3},{LG}$I$4:$I${NL + 3},A{r})"
    wk[f"D{r}"] = f'=IFERROR(AVERAGEIFS({LG}$H$4:$H${NL + 3},{LG}$I$4:$I${NL + 3},A{r}),NA())'; wk[f"D{r}"].number_format = "0.0"
    wk[f"E{r}"] = f'=IF(B{r}=0,"",_xlfn.MAXIFS({LG}$H$4:$H${NL + 3},{LG}$I$4:$I${NL + 3},A{r}))'; wk[f"E{r}"].number_format = "0.0"
    wk[f"F{r}"] = f'=IFERROR(AVERAGEIFS({LG}$G$4:$G${NL + 3},{LG}$I$4:$I${NL + 3},A{r}),"")'; wk[f"F{r}"].number_format = "0.0%"
    wk[f"G{r}"] = f'=IF(A{r}>TODAY(),"",IF(C{r}>=Goals!$B$7,"Yes","No"))'
wk["H3"] = "Weeks from today"; wk["H3"].font = Font(bold=True)
wk.conditional_formatting.add("D4:D19", FR(formula=["ISNA(D4)"], font=Font(color="FFFFFF")))
wk.conditional_formatting.add("G4:G19", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="B2F2BB")))
db = wb.create_sheet("Dashboard", 0); title(db, "Typing Speed Dashboard", "How fast and how accurately you type, and how it's improving.")
LG = "'Practice log'!"; RG = f"{LG}$H$4:$H${NL + 3}"
kpis(db, [("Sessions logged", f"=COUNT({LG}A4:A{NL + 3})", "0"), ("Total practice (hours)", f"=SUM({LG}B4:B{NL + 3})/60", "0.0"), ("Best net WPM", f"=MAX({RG})", "0.0"),
          ("Average net WPM (last 10 sessions)", f'=IFERROR(AVERAGEIFS({RG},{LG}$A$4:$A${NL + 3},">="&LARGE({LG}$A$4:$A${NL + 3},MIN(10,COUNT({LG}$A$4:$A${NL + 3})))),"")', "0.0"),
          ("Average net WPM (first 10 sessions)", f'=IFERROR(AVERAGEIFS({RG},{LG}$A$4:$A${NL + 3},"<="&SMALL({LG}$A$4:$A${NL + 3},MIN(10,COUNT({LG}$A$4:$A${NL + 3})))),"")', "0.0"),
          ("Improvement", '=IFERROR(B7-B8,"")', "+0.0;-0.0"), ("Average accuracy (last 10)", f'=IFERROR(AVERAGEIFS({LG}$G$4:$G${NL + 3},{LG}$A$4:$A${NL + 3},">="&LARGE({LG}$A$4:$A${NL + 3},MIN(10,COUNT({LG}$A$4:$A${NL + 3})))),"")', "0.0%"),
          ("Target net WPM", "=Goals!B4", "0"), ("Still to gain", '=IFERROR(MAX(0,B11-B7),"")', "0.0"), ("Days to target date", "=Goals!B6-TODAY()", "0"),
          ("Practice streak (days up to today)", f'=IF(COUNTIF({LG}$A$4:$A${NL + 3},TODAY())+COUNTIF({LG}$A$4:$A${NL + 3},TODAY()-1)=0,0,Settings!B4)', "0")], start=4, wa=36, wb_=14)
stt = wb.create_sheet("Settings"); title(stt, "Streak helper", "Counts consecutive practice days ending today (or yesterday).")
stt["A3"] = "Day back"; stt["B3"] = "Practised?"; stt["C3"] = "Still in streak?"
for k in range(0, 121):
    r = 6 + k; stt[f"A{r}"] = k
    stt[f"B{r}"] = f'=IF(COUNTIF({LG}$A$4:$A${NL + 3},TODAY()-A{r})>0,1,0)'
    stt[f"C{r}"] = (f'=IF(B{r}=1,1,IF(A{r}=0,1,0))' if k == 0 else f'=IF(AND(C{r - 1}=1,B{r}=1),1,0)')
stt["A4"] = "Streak (days)"; stt["B4"] = "=COUNTIF(C7:C126,1)+B6"
stt["A4"].font = Font(bold=True)
lc = LineChart(); lc.title = "Average net WPM per week"; lc.height = 8; lc.width = 16; lc.legend = None
lc.add_data(Reference(wk, min_col=4, min_row=3, max_row=19), titles_from_data=True); lc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=19)); db.add_chart(lc, "D4")
bc = BarChart(); bc.title = "Practice minutes per week"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(wk, min_col=3, min_row=3, max_row=19), titles_from_data=True); bc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=19)); db.add_chart(bc, "D21")
howto(wb, C, ["1. Practice log: after each typing test or practice session, add the date, length in minutes, gross WPM and number of uncorrected errors.",
              "2. Accuracy and net WPM work out (net WPM = gross WPM minus errors per minute). Week groups sessions for the weekly table.",
              "3. Goals: set a target net WPM, accuracy, target date and weekly practice minutes.",
              "4. Weekly: sessions, minutes, average and best net WPM and accuracy each week, and whether you met your minutes goal. Change the first week date in A4 to move the window.",
              "5. Dashboard: best and recent speed, improvement since your first 10 sessions, accuracy, how much is left to your target and your current practice streak.",
              "6. Tip: accuracy first, speed second. Short daily sessions beat one long one. The sample log is made up; delete it and add your own."])
wb.save(OUT / "Typing-Speed-Tracker.xlsx")
