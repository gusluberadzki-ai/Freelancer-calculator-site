"""Round 33 spreadsheet products into products/. Run: python3 make_batch28.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(33)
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

# 1. Bar inventory & pour cost
C = "862E9C"; title, header = kit(C); wb = Workbook(); pr = wb.active; pr.title = "Products"
title(pr, "Products & pour costs", "One row per product. Pour cost % = cost of one pour ÷ menu price. On hand comes from the latest count; order up to the par level.")
header(pr, ["Item", "Category", "Size (ml)", "Cost per bottle / unit", "Pour size (ml)", "Menu price per pour", "Pours per bottle", "Cost per pour", "Pour cost %", "Flag", "Price for target %", "Par level", "On hand (last count)", "To order", "Stock value"],
       [22, 13, 8, 11, 8, 10, 9, 9, 9, 13, 11, 8, 10, 8, 11])
cats = ["Spirits", "Liqueurs", "Wine", "Beer (bottle)", "Beer (keg)", "Mixers", "Other"]
prods = [("House vodka", "Spirits", 700, 14.5, 25, 4.5, 6), ("Premium vodka", "Spirits", 700, 28, 25, 6.5, 3), ("House gin", "Spirits", 700, 15, 25, 4.5, 6), ("Craft gin", "Spirits", 700, 32, 25, 7.0, 4), ("White rum", "Spirits", 700, 16, 25, 4.5, 4),
         ("Spiced rum", "Spirits", 700, 19, 25, 5.0, 4), ("Blended whisky", "Spirits", 700, 17, 25, 4.8, 4), ("Single malt", "Spirits", 700, 42, 25, 8.5, 2), ("Bourbon", "Spirits", 700, 24, 25, 5.5, 3), ("Tequila blanco", "Spirits", 700, 26, 25, 5.5, 3),
         ("Coffee liqueur", "Liqueurs", 700, 18, 25, 4.0, 2), ("Orange liqueur", "Liqueurs", 700, 21, 15, 3.0, 2), ("Aperitivo bitter", "Liqueurs", 700, 19, 50, 6.0, 3), ("House white", "Wine", 750, 6.5, 175, 6.5, 12), ("House red", "Wine", 750, 6.8, 175, 6.5, 12),
         ("Prosecco", "Wine", 750, 8.5, 125, 7.5, 12), ("Rosé", "Wine", 750, 7.2, 175, 7.0, 6), ("Lager (bottle)", "Beer (bottle)", 330, 1.1, 330, 5.0, 48), ("Pale ale (bottle)", "Beer (bottle)", 330, 1.4, 330, 5.5, 24), ("Cider (bottle)", "Beer (bottle)", 500, 1.6, 500, 5.5, 24),
         ("Lager keg", "Beer (keg)", 50000, 120, 568, 5.8, 2), ("IPA keg", "Beer (keg)", 30000, 105, 568, 6.5, 1), ("Tonic", "Mixers", 200, 0.55, 200, 2.0, 48), ("Cola", "Mixers", 330, 0.45, 330, 2.5, 48), ("Ginger beer", "Mixers", 200, 0.6, 200, 2.0, 24), ("Lime juice", "Other", 1000, 4.5, 15, 0.5, 2)]
for i, (n, c, sz, cost, pour, price, par) in enumerate(prods):
    rr = 4 + i; pr[f"A{rr}"], pr[f"B{rr}"], pr[f"C{rr}"], pr[f"D{rr}"], pr[f"E{rr}"], pr[f"F{rr}"], pr[f"L{rr}"] = n, c, sz, cost, pour, price, par
NC, NP, NS = 6003, 2003, 6003
CI, CD, CT = f"Counts!$B$4:$B${NC}", f"Counts!$A$4:$A${NC}", f"Counts!$E$4:$E${NC}"
for rr in range(4, 204):
    pr[f"G{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",C{rr}/E{rr})'
    pr[f"H{rr}"] = f'=IF(OR(G{rr}="",N(G{rr})=0),"",D{rr}/G{rr})'
    pr[f"I{rr}"] = f'=IF(OR(H{rr}="",N(F{rr})=0),"",H{rr}/F{rr})'
    pr[f"J{rr}"] = f'=IF(I{rr}="","",IF(I{rr}>Settings!$B$4+0.02,"Above target",IF(I{rr}<Settings!$B$4-0.08,"Very low","")))'
    pr[f"K{rr}"] = f'=IF(H{rr}="","",ROUND(H{rr}/Settings!$B$4/Settings!$B$5,0)*Settings!$B$5)'
    pr[f"M{rr}"] = f'=IF(A{rr}="","",SUMIFS({CT},{CI},A{rr},{CD},_xlfn.MAXIFS({CD},{CI},A{rr})))'
    pr[f"N{rr}"] = f'=IF(OR(A{rr}="",L{rr}=""),"",MAX(0,ROUNDUP(L{rr}-M{rr},0)))'
    pr[f"O{rr}"] = f'=IF(A{rr}="","",M{rr}*D{rr})'
    for x in "DFHKO": pr[f"{x}{rr}"].number_format = M
    pr[f"G{rr}"].number_format = "0.0"; pr[f"I{rr}"].number_format = "0.0%"; pr[f"M{rr}"].number_format = "0.0"
dv(pr, '"' + ",".join(cats) + '"', "B4:B203")
pr.conditional_formatting.add("J4:J203", CellIsRule(operator="equal", formula=['"Above target"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pr.conditional_formatting.add("N4:N203", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFEC99")))
pr.freeze_panes = "B4"
co = wb.create_sheet("Counts"); title(co, "Stock counts", "Count every product on the same day (weekly is ideal). Partial bottles in tenths: 0.4 = 40% left. On hand uses each product's latest count.")
header(co, ["Count date", "Item", "Full bottles / units", "Partial (tenths)", "Total"], [11, 22, 12, 12, 9])
pu = wb.create_sheet("Purchases"); title(pu, "Purchases", "Deliveries and receipts, one row per product.")
header(pu, ["Date", "Item", "Bottles / units", "Cost each", "Total", "Supplier"], [11, 22, 10, 10, 11, 16])
sa = wb.create_sheet("Sales"); title(sa, "Pours sold", "From your till / POS report: pours sold per product per week (a bottle of beer = 1 pour). Used to work out expected usage.")
header(sa, ["Week ending", "Item", "Pours sold"], [11, 22, 10])
weeks = [today - dt.timedelta(days=7 * k) for k in range(8, -1, -1)]
stock = {n: par * 1.0 for n, c, sz, cost, pour, price, par in prods}; cr = pr_ = sr = 4
for wi, wd in enumerate(weeks):
    if wi > 0:
        for n, c, sz, cost, pour, price, par in prods:
            ppb = sz / pour; rate = par * random.uniform(0.35, 0.6)
            sold = int(rate * ppb); shrink = random.choice([1, 1, 1, 1.03, 1.08]) if c in ("Spirits", "Liqueurs") else random.choice([1, 1, 1.02])
            used = sold / ppb * shrink
            sa[f"A{sr}"], sa[f"B{sr}"], sa[f"C{sr}"] = wd, n, sold; sr += 1
            stock[n] -= used
            if stock[n] < par * 0.5:
                buy = int(par - stock[n] + 0.5) or 1; stock[n] += buy
                pu[f"A{pr_}"], pu[f"B{pr_}"], pu[f"C{pr_}"], pu[f"D{pr_}"], pu[f"F{pr_}"] = wd - dt.timedelta(days=random.randint(1, 5)), n, buy, cost, random.choice(["Drinks Wholesale", "Cash & Carry", "Brewery direct"]); pr_ += 1
            stock[n] = max(stock[n], 0)
    for n, *_ in prods:
        full = int(stock[n]); part = round(stock[n] - full, 1)
        co[f"A{cr}"], co[f"B{cr}"], co[f"C{cr}"], co[f"D{cr}"] = wd, n, full, part; cr += 1
for rr in range(4, NC + 1): co[f"A{rr}"].number_format = "dd mmm yy"; co[f"E{rr}"] = f'=IF(B{rr}="","",N(C{rr})+N(D{rr}))'; co[f"E{rr}"].number_format = "0.0"
for rr in range(4, NP + 1): pu[f"A{rr}"].number_format = "dd mmm yy"; pu[f"E{rr}"] = f'=IF(C{rr}="","",C{rr}*N(D{rr}))'; pu[f"D{rr}"].number_format = pu[f"E{rr}"].number_format = M
for rr in range(4, NS + 1): sa[f"A{rr}"].number_format = "dd mmm yy"
for s_, n_ in ((co, NC), (pu, NP), (sa, NS)): dv(s_, "=Products!$A$4:$A$203", f"B4:B{n_}")
va = wb.create_sheet("Variance"); title(va, "Variance check", "Pick two count dates in Settings. Actual usage = opening count + purchases − closing count. Expected usage = pours sold ÷ pours per bottle. A big gap means over-pouring, waste, comps not rung in, or theft.")
header(va, ["Item", "Opening count", "Purchases", "Closing count", "Actual used", "Pours sold", "Expected used", "Variance (bottles)", "Variance cost", "Variance %"], [22, 10, 10, 10, 10, 10, 10, 11, 11, 10])
S1, S2 = "Settings!$B$7", "Settings!$B$8"
for k in range(200):
    rr = 4 + k; p_ = 4 + k
    va[f"A{rr}"] = f'=IF(Products!A{p_}="","",Products!A{p_})'
    va[f"B{rr}"] = f'=IF(A{rr}="","",SUMIFS({CT},{CI},A{rr},{CD},{S1}))'
    va[f"C{rr}"] = f'=IF(A{rr}="","",SUMIFS(Purchases!$C$4:$C${NP},Purchases!$B$4:$B${NP},A{rr},Purchases!$A$4:$A${NP},">"&{S1},Purchases!$A$4:$A${NP},"<="&{S2}))'
    va[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS({CT},{CI},A{rr},{CD},{S2}))'
    va[f"E{rr}"] = f'=IF(A{rr}="","",B{rr}+C{rr}-D{rr})'
    va[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$C$4:$C${NS},Sales!$B$4:$B${NS},A{rr},Sales!$A$4:$A${NS},">"&{S1},Sales!$A$4:$A${NS},"<="&{S2}))'
    va[f"G{rr}"] = f'=IF(OR(A{rr}="",N(Products!G{p_})=0),"",F{rr}/Products!G{p_})'
    va[f"H{rr}"] = f'=IF(G{rr}="","",E{rr}-G{rr})'
    va[f"I{rr}"] = f'=IF(H{rr}="","",H{rr}*Products!D{p_})'
    va[f"J{rr}"] = f'=IF(OR(H{rr}="",N(G{rr})=0),"",H{rr}/G{rr})'
    for x in "BCDEGH": va[f"{x}{rr}"].number_format = "0.0"
    va[f"I{rr}"].number_format = M; va[f"J{rr}"].number_format = "0%"; va[f"F{rr}"].number_format = "0"
va.conditional_formatting.add("J4:J203", CellIsRule(operator="greaterThan", formula=[f"Settings!$B$6"], fill=PatternFill("solid", fgColor="FFC9C9")))
se = wb.create_sheet("Settings"); title(se, "Settings", "Targets and the two count dates used for the variance check.")
inputs(se, [("Target pour cost %", 0.2, "0%"), ("Round prices to", 0.1, M), ("Flag variance above", 0.05, "0%"), ("Variance: opening count date", weeks[-5], "dd mmm yyyy"), ("Variance: closing count date", weeks[-1], "dd mmm yyyy")], start=4)
se.column_dimensions["A"].width = 32; se.column_dimensions["B"].width = 14
db = wb.create_sheet("Dashboard", 0); title(db, "Bar Dashboard", "Pour costs, stock and variance at a glance. Pick a year for the monthly purchases table."); year_cell(db)
kpis(db, [("Products", "=COUNTA(Products!A4:A203)", "0"), ("Stock value (last count)", "=SUM(Products!O4:O203)", M), ("Average pour cost %", "=IFERROR(AVERAGE(Products!I4:I203),0)", "0.0%"),
          ("Products above target", '=COUNTIF(Products!J4:J203,"Above target")', "0"), ("Products to order", '=COUNTIF(Products!N4:N203,">0")', "0"),
          ("Purchases in the last 30 days", f'=SUMIFS(Purchases!$E$4:$E${NP},Purchases!$A$4:$A${NP},">"&TODAY()-30)', M),
          ("Variance cost (between count dates)", "=SUM(Variance!I4:I203)", M), ("Biggest variance item", '=IFERROR(INDEX(Variance!A4:A203,MATCH(MAX(Variance!I4:I203),Variance!I4:I203,0)),"")', "@"),
          ("Last count date", f"=IFERROR(MAX({CD}),\"\")", "dd mmm yyyy")], start=5, wa=34, wb_=14)
for c, t in zip("DEFG", ["Category", "Products", "Avg pour cost %", "Stock value"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for i, c_ in enumerate(cats):
    rr = 5 + i; db[f"D{rr}"] = c_; db[f"E{rr}"] = f'=COUNTIF(Products!$B$4:$B$203,D{rr})'
    db[f"F{rr}"] = f'=IFERROR(AVERAGEIF(Products!$B$4:$B$203,D{rr},Products!$I$4:$I$203),"")'; db[f"F{rr}"].number_format = "0.0%"
    db[f"G{rr}"] = f'=SUMIFS(Products!$O$4:$O$203,Products!$B$4:$B$203,D{rr})'; db[f"G{rr}"].number_format = M
db.column_dimensions["D"].width = 14; db.column_dimensions["F"].width = 13; db.column_dimensions["G"].width = 12
months_table(db, 16, [("Purchases", M, f'SUMIFS(Purchases!$E$4:$E${NP},Purchases!$A$4:$A${NP},">="&{{m1}},Purchases!$A$4:$A${NP},"<"&{{m2}})')])
db.column_dimensions["A"].width = 34
bc = BarChart(); bc.title = "Stock value by category"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=7, min_row=4, max_row=11), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=5, max_row=11)); db.add_chart(bc, "I3")
b2 = BarChart(); b2.title = "Purchases by month"; b2.height = 7; b2.width = 13; b2.legend = None
b2.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(b2, "I18")
howto(wb, C, ["1. Settings: your target pour cost %, how to round suggested prices, the variance alert level and two count dates to compare.",
              "2. Products: each product's size, cost, pour size and menu price. Pours per bottle, cost per pour, pour cost %, a price that hits your target, what's on hand, what to order up to par and stock value fill in.",
              "3. Counts: count every product on the same day each week (partial bottles in tenths). Purchases: log deliveries. Sales: pours sold per product from your till report.",
              "4. Variance: compares what you actually used between the two count dates with what your sales say you should have used, in bottles, money and %. Red rows need a look.",
              "5. Dashboard: stock value, average pour cost, products above target or to order, recent purchases, the variance cost and the biggest problem item, with charts. Delete the sample data first."])
wb.save(OUT / "Bar-Inventory-Pour-Cost.xlsx")

# 2. New hire onboarding tracker
C = "0B7285"; title, header = kit(C); wb = Workbook(); hi = wb.active; hi.title = "New hires"
title(hi, "New hires", "One row per new starter. Progress comes from their rows on the Tasks sheet.")
header(hi, ["Name", "Role", "Department", "Manager", "Start date", "Days to start (−) / in (+)", "Tasks", "Done", "Progress", "Overdue", "Status", "Probation ends", "Days to probation end"], [16, 18, 13, 13, 11, 11, 7, 7, 9, 8, 12, 12, 11])
hires = [("Amira Khan", "Account manager", "Sales", "Tom", -75), ("Ben Wright", "Support specialist", "Customer care", "Lisa", -32), ("Chen Li", "Data analyst", "Finance", "Raj", -12), ("Dana Silva", "Marketing executive", "Marketing", "Ola", -3), ("Eli Novak", "Developer", "Product", "Raj", 6), ("Fay Murphy", "Office coordinator", "Operations", "Lisa", 20)]
for i, (n, r_, d_, m_, off) in enumerate(hires):
    rr = 4 + i; hi[f"A{rr}"], hi[f"B{rr}"], hi[f"C{rr}"], hi[f"D{rr}"], hi[f"E{rr}"] = n, r_, d_, m_, today + dt.timedelta(days=-off) if False else today - dt.timedelta(days=-off)
tp = wb.create_sheet("Checklist template"); title(tp, "Checklist template", "Your standard onboarding steps. Copy rows A to D into Tasks for each new hire (put their name in column A there). Days from start: negative = before day 1.")
header(tp, ["Task", "Stage", "Owner", "Days from start"], [44, 14, 10, 10])
TPL = [("Send offer letter and contract", "Before day 1", "HR", -21), ("Collect signed contract and documents", "Before day 1", "HR", -14), ("Order laptop, phone and access card", "Before day 1", "IT", -10), ("Set up email and system accounts", "Before day 1", "IT", -3),
       ("Send welcome email with first-day info", "Before day 1", "Manager", -3), ("Assign a buddy", "Before day 1", "Manager", -5), ("Prepare desk / workspace", "Before day 1", "Operations", -1),
       ("Welcome and office tour", "Day 1", "Buddy", 0), ("Health & safety induction", "Day 1", "HR", 0), ("Set up payroll and bank details", "Day 1", "HR", 0), ("Team introductions", "Day 1", "Manager", 0),
       ("Agree first-week goals", "Week 1", "Manager", 2), ("Systems and tools training", "Week 1", "IT", 3), ("Read handbook and policies", "Week 1", "New hire", 5), ("Lunch with the team", "Week 1", "Buddy", 4),
       ("Meet key people in other teams", "Month 1", "Manager", 14), ("30-day check-in", "Month 1", "Manager", 30), ("Complete required training courses", "Month 1", "New hire", 30),
       ("60-day check-in", "Month 2-3", "Manager", 60), ("Agree objectives for the year", "Month 2-3", "Manager", 75), ("90-day review", "Month 2-3", "Manager", 90), ("Onboarding feedback survey", "Month 2-3", "HR", 90)]
for i, (t, s, o, dd) in enumerate(TPL): tp[f"A{4 + i}"], tp[f"B{4 + i}"], tp[f"C{4 + i}"], tp[f"D{4 + i}"] = t, s, o, dd
STAGES = ["Before day 1", "Day 1", "Week 1", "Month 1", "Month 2-3"]; OWN = ["HR", "Manager", "IT", "Buddy", "Operations", "New hire"]
dv(tp, '"' + ",".join(STAGES) + '"', "B4:B103"); dv(tp, '"' + ",".join(OWN) + '"', "C4:C103")
tk = wb.create_sheet("Tasks", 1); NT = 3003
title(tk, "Tasks", "One row per task per person. Due dates work out from their start date + days from start. Mark Done = Yes when finished.")
header(tk, ["New hire", "Task", "Stage", "Owner", "Days from start", "Due date", "Done?", "Date done", "Flag", "Notes"], [16, 40, 13, 10, 9, 11, 7, 11, 9, 22])
r = 4
for n, r_, d_, m_, off in hires:
    for t, s, o, dd in TPL:
        tk[f"A{r}"], tk[f"B{r}"], tk[f"C{r}"], tk[f"D{r}"], tk[f"E{r}"] = n, t, s, o, dd
        due_rel = dd + off
        if due_rel < -1 and random.random() < 0.9: tk[f"G{r}"] = "Yes"; tk[f"H{r}"] = today + dt.timedelta(days=due_rel + random.randint(-2, 1))
        elif due_rel < 3 and random.random() < 0.4: tk[f"G{r}"] = "Yes"; tk[f"H{r}"] = today + dt.timedelta(days=min(0, due_rel))
        r += 1
for rr in range(4, NT + 1):
    tk[f"F{rr}"] = f'=IF(OR(A{rr}="",E{rr}=""),"",IFERROR(INDEX(\'New hires\'!$E$4:$E$203,MATCH(A{rr},\'New hires\'!$A$4:$A$203,0))+E{rr},""))'
    tk[f"I{rr}"] = f'=IF(OR(F{rr}="",G{rr}="Yes"),"",IF(F{rr}<TODAY(),"Overdue",IF(F{rr}<=TODAY()+3,"Due soon","")))'
    tk[f"F{rr}"].number_format = tk[f"H{rr}"].number_format = "dd mmm yy"
dv(tk, "='New hires'!$A$4:$A$203", f"A4:A{NT}"); dv(tk, '"Yes,No"', f"G4:G{NT}"); dv(tk, '"' + ",".join(STAGES) + '"', f"C4:C{NT}"); dv(tk, '"' + ",".join(OWN) + '"', f"D4:D{NT}")
tk.conditional_formatting.add(f"I4:I{NT}", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
tk.conditional_formatting.add(f"I4:I{NT}", CellIsRule(operator="equal", formula=['"Due soon"'], fill=PatternFill("solid", fgColor="FFEC99")))
tk.conditional_formatting.add(f"B4:B{NT}", FormulaRule(formula=['$G4="Yes"'], font=Font(color="999999", strike=True)))
TA, TG, TI = f"Tasks!$A$4:$A${NT}", f"Tasks!$G$4:$G${NT}", f"Tasks!$I$4:$I${NT}"
for rr in range(4, 204):
    hi[f"E{rr}"].number_format = hi[f"L{rr}"].number_format = "dd mmm yy"
    hi[f"F{rr}"] = f'=IF(E{rr}="","",TODAY()-E{rr})'
    hi[f"G{rr}"] = f'=IF(A{rr}="","",COUNTIF({TA},A{rr}))'
    hi[f"H{rr}"] = f'=IF(A{rr}="","",COUNTIFS({TA},A{rr},{TG},"Yes"))'
    hi[f"I{rr}"] = f'=IF(OR(A{rr}="",N(G{rr})=0),"",H{rr}/G{rr})'
    hi[f"J{rr}"] = f'=IF(A{rr}="","",COUNTIFS({TA},A{rr},{TI},"Overdue"))'
    hi[f"K{rr}"] = f'=IF(A{rr}="","",IF(AND(N(G{rr})>0,H{rr}=G{rr}),"Complete",IF(F{rr}<0,"Not started yet","In progress")))'
    hi[f"L{rr}"] = f'=IF(E{rr}="","",EDATE(E{rr},Settings!$B$4))'
    hi[f"M{rr}"] = f'=IF(L{rr}="","",L{rr}-TODAY())'
    hi[f"I{rr}"].number_format = "0%"
hi.conditional_formatting.add("I4:I203", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="66D9E8"))
hi.conditional_formatting.add("J4:J203", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
se = wb.create_sheet("Settings"); title(se, "Settings", "")
inputs(se, [("Probation period (months)", 6, "0")], start=4); se.column_dimensions["A"].width = 30
db = wb.create_sheet("Dashboard", 0); title(db, "Onboarding Dashboard", "Who's starting, who's on track and what's overdue.")
kpis(db, [("New hires in the tracker", "=COUNTA('New hires'!A4:A203)", "0"), ("Onboarding in progress", "=COUNTIF('New hires'!K4:K203,\"In progress\")", "0"),
          ("Starting in the next 30 days", "=COUNTIFS('New hires'!E4:E203,\">\"&TODAY(),'New hires'!E4:E203,\"<=\"&TODAY()+30)", "0"),
          ("Tasks done (all)", f'=IFERROR(COUNTIF({TG},"Yes")/COUNTA({TA}),0)', "0%"), ("Tasks overdue", f'=COUNTIF({TI},"Overdue")', "0"), ("Tasks due in the next 3 days", f'=COUNTIF({TI},"Due soon")', "0"),
          ("Probation ending in the next 30 days", "=COUNTIFS('New hires'!M4:M203,\">=0\",'New hires'!M4:M203,\"<=30\")", "0")], start=4, wa=36, wb_=12)
for c, t in zip("DEF", ["Owner", "Open tasks", "Overdue"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for i, o in enumerate(OWN):
    rr = 5 + i; db[f"D{rr}"] = o; db[f"E{rr}"] = f'=COUNTIFS(Tasks!$D$4:$D${NT},D{rr},{TG},"<>Yes")'; db[f"F{rr}"] = f'=COUNTIFS(Tasks!$D$4:$D${NT},D{rr},{TI},"Overdue")'
for c, t in zip("DEF", ["Stage", "Tasks", "Done %"]): db[f"{c}13"] = t; db[f"{c}13"].font = Font(bold=True)
for i, s in enumerate(STAGES):
    rr = 14 + i; db[f"D{rr}"] = s; db[f"E{rr}"] = f'=COUNTIF(Tasks!$C$4:$C${NT},D{rr})'; db[f"F{rr}"] = f'=IFERROR(COUNTIFS(Tasks!$C$4:$C${NT},D{rr},{TG},"Yes")/E{rr},0)'; db[f"F{rr}"].number_format = "0%"
for c, t in zip("ABC", ["New hire", "Progress", "Overdue"]): db[f"{c}13"] = t; db[f"{c}13"].font = Font(bold=True)
for k in range(12):
    rr = 14 + k; db[f"A{rr}"] = f"=IF('New hires'!A{4 + k}=\"\",\"\",'New hires'!A{4 + k})"; db[f"B{rr}"] = f"=IF(A{rr}=\"\",\"\",'New hires'!I{4 + k})"; db[f"C{rr}"] = f"=IF(A{rr}=\"\",\"\",'New hires'!J{4 + k})"; db[f"B{rr}"].number_format = "0%"
db.column_dimensions["C"].width = 9; db.column_dimensions["D"].width = 13; db.column_dimensions["E"].width = 10; db.column_dimensions["F"].width = 9
bc = BarChart(); bc.type = "bar"; bc.title = "Onboarding progress"; bc.height = 8; bc.width = 13; bc.legend = None; bc.y_axis.scaling.max = 1; bc.y_axis.number_format = "0%"
bc.add_data(Reference(db, min_col=2, min_row=13, max_row=19), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=14, max_row=19)); db.add_chart(bc, "H3")
howto(wb, C, ["1. Checklist template: your standard onboarding steps with stage, owner and days from the start date (negative = before day 1). Edit it once to match your company.",
              "2. New hires: name, role, department, manager and start date. Tasks, progress, overdue count, status and probation end fill in (probation length is in Settings).",
              "3. Tasks: for each new hire, copy the template rows (task, stage, owner, days) into Tasks and put their name in column A. Due dates work themselves out. Mark Done = Yes when finished.",
              "4. Flags show Overdue and Due soon (3 days). Finished tasks are struck through.",
              "5. Dashboard: hires in progress, starting soon, tasks done and overdue, open and overdue tasks by owner, completion by stage, probation endings and a progress chart. Delete the sample hires first."])
wb.save(OUT / "New-Hire-Onboarding-Tracker.xlsx")

# 3. Equipment maintenance schedule
C = "5C940D"; title, header = kit(C); wb = Workbook(); eq = wb.active; eq.title = "Equipment"; NL = 5003
title(eq, "Equipment", "One row per machine, tool or vehicle. Last service comes from the Log; next due = last service + interval.")
header(eq, ["Asset", "Location", "Make / model", "Serial no.", "Bought", "Cost", "Warranty until", "Warranty", "Service every (days)", "Last service", "Next due", "Days left", "Status", "Spend to date", "Downtime (hours)", "Repairs"],
       [22, 12, 16, 12, 10, 10, 11, 10, 9, 11, 11, 8, 10, 11, 9, 8])
assets = [("Espresso machine", "Kitchen", "Barista Pro 2", 1450, 90, 700), ("Commercial dishwasher", "Kitchen", "WashMax 500", 2900, 120, 900), ("Walk-in fridge", "Store room", "CoolRoom 3x2", 6200, 180, 1200), ("Combi oven", "Kitchen", "SteamChef 10", 8400, 90, 500),
          ("Ice machine", "Bar", "IceFlow 60", 1800, 60, 400), ("Delivery van", "Car park", "Transit 2.0", 26000, 180, 300), ("Fire extinguishers", "All areas", "Mixed", 420, 365, 1000), ("Air conditioning", "Dining room", "Split 9kW", 5200, 180, 650),
          ("Grease trap", "Kitchen", "GT-50", 900, 30, 1500), ("Floor scrubber", "Store room", "CleanRide 20", 2100, 120, 250), ("POS terminals (x3)", "Front", "TillPoint", 1500, 365, 600), ("Extraction hood", "Kitchen", "Canopy 3m", 4800, 180, 800)]
TYPES = ["Service", "Inspection", "Cleaning", "Repair", "Part replaced", "Calibration", "Safety test"]
lg = wb.create_sheet("Log", 1); title(lg, "Maintenance log", "Every service, inspection, clean and repair. Repairs and parts count as unplanned work.")
header(lg, ["Date", "Asset", "Type", "Done by", "Cost", "Downtime (hours)", "Notes"], [11, 22, 13, 16, 10, 9, 30])
r = 4
for i, (a, loc, mm, cost, every, age) in enumerate(assets):
    rr = 4 + i; eq[f"A{rr}"], eq[f"B{rr}"], eq[f"C{rr}"], eq[f"D{rr}"], eq[f"F{rr}"], eq[f"I{rr}"] = a, loc, mm, f"SN{random.randint(10000, 99999)}", cost, every
    bought = today - dt.timedelta(days=age); eq[f"E{rr}"] = bought; eq[f"G{rr}"] = bought + dt.timedelta(days=random.choice([365, 730, 1095]))
    d = bought + dt.timedelta(days=every + random.randint(-5, 10)); late = random.choice([0, 0, 0, 20, 45])
    while d <= today - dt.timedelta(days=late):
        lg[f"A{r}"], lg[f"B{r}"], lg[f"C{r}"], lg[f"D{r}"], lg[f"E{r}"], lg[f"F{r}"] = d, a, "Service" if every < 365 else "Safety test", random.choice(["In-house", "ServiceCo", "Manufacturer"]), round(cost * random.uniform(0.02, 0.05), 2), random.choice([0, 0.5, 1, 2]); r += 1
        d += dt.timedelta(days=every + random.randint(-7, 14))
    for _ in range(random.choice([0, 1, 1, 2, 3])):
        dd = bought + dt.timedelta(days=random.randint(20, age - 1))
        lg[f"A{r}"], lg[f"B{r}"], lg[f"C{r}"], lg[f"D{r}"], lg[f"E{r}"], lg[f"F{r}"], lg[f"G{r}"] = dd, a, random.choice(["Repair", "Part replaced"]), random.choice(["ServiceCo", "Manufacturer", "Local engineer"]), round(cost * random.uniform(0.04, 0.15), 2), random.choice([2, 4, 8, 24]), random.choice(["Seal replaced", "Pump fault", "Thermostat", "Belt worn", "Leak fixed"]); r += 1
for rr in range(4, NL + 1): lg[f"A{rr}"].number_format = "dd mmm yy"; lg[f"E{rr}"].number_format = M
dv(lg, "=Equipment!$A$4:$A$203", f"B4:B{NL}"); dv(lg, '"' + ",".join(TYPES) + '"', f"C4:C{NL}")
LA, LB, LC, LE, LF = (f"Log!${x}$4:${x}${NL}" for x in "ABCEF")
for rr in range(4, 204):
    for x in "EGJK": eq[f"{x}{rr}"].number_format = "dd mmm yy"
    eq[f"H{rr}"] = f'=IF(G{rr}="","",IF(G{rr}<TODAY(),"Expired",IF(G{rr}<=TODAY()+60,"Ends soon","Covered")))'
    eq[f"J{rr}"] = f'=IF(A{rr}="","",IF(COUNTIF({LB},A{rr})=0,"",_xlfn.MAXIFS({LA},{LB},A{rr},{LC},"<>Repair",{LC},"<>Part replaced")))'
    eq[f"K{rr}"] = f'=IF(OR(A{rr}="",N(I{rr})=0),"",IF(N(J{rr})>0,J{rr},E{rr})+I{rr})'
    eq[f"L{rr}"] = f'=IF(K{rr}="","",K{rr}-TODAY())'
    eq[f"M{rr}"] = f'=IF(L{rr}="","",IF(L{rr}<0,"Overdue",IF(L{rr}<=14,"Due soon","OK")))'
    eq[f"N{rr}"] = f'=IF(A{rr}="","",SUMIFS({LE},{LB},A{rr}))'
    eq[f"O{rr}"] = f'=IF(A{rr}="","",SUMIFS({LF},{LB},A{rr}))'
    eq[f"P{rr}"] = f'=IF(A{rr}="","",COUNTIFS({LB},A{rr},{LC},"Repair")+COUNTIFS({LB},A{rr},{LC},"Part replaced"))'
    for x in "FN": eq[f"{x}{rr}"].number_format = M
for rng, v, col in [("M4:M203", '"Overdue"', "FFC9C9"), ("M4:M203", '"Due soon"', "FFEC99"), ("H4:H203", '"Ends soon"', "FFEC99")]:
    eq.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[v], fill=PatternFill("solid", fgColor=col)))
eq.freeze_panes = "B4"
db = wb.create_sheet("Dashboard", 0); title(db, "Maintenance Dashboard", "What's due, what it costs and what keeps breaking. Change the year in B3."); year_cell(db)
Y1, Y2 = "DATE($B$3,1,1)", "DATE($B$3+1,1,1)"
kpis(db, [("Assets", "=COUNTA(Equipment!A4:A203)", "0"), ("Overdue", '=COUNTIF(Equipment!M4:M203,"Overdue")', "0"), ("Due in the next 14 days", '=COUNTIF(Equipment!M4:M203,"Due soon")', "0"),
          ("Warranties ending in 60 days", '=COUNTIF(Equipment!H4:H203,"Ends soon")', "0"), ("Maintenance spend this year", f'=SUMIFS({LE},{LA},">="&{Y1},{LA},"<"&{Y2})', M),
          ("Of which repairs & parts", f'=SUMIFS({LE},{LA},">="&{Y1},{LA},"<"&{Y2},{LC},"Repair")+SUMIFS({LE},{LA},">="&{Y1},{LA},"<"&{Y2},{LC},"Part replaced")', M),
          ("Downtime this year (hours)", f'=SUMIFS({LF},{LA},">="&{Y1},{LA},"<"&{Y2})', "0.0"), ("Most expensive to maintain", '=IFERROR(INDEX(Equipment!A4:A203,MATCH(MAX(Equipment!N4:N203),Equipment!N4:N203,0)),"")', "@"),
          ("Most repairs", '=IFERROR(INDEX(Equipment!A4:A203,MATCH(MAX(Equipment!P4:P203),Equipment!P4:P203,0)),"")', "@")], start=5, wa=34, wb_=16)
for c, t in zip("DEF", ["Type", "Jobs this year", "Cost this year"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for i, t in enumerate(TYPES):
    rr = 5 + i; db[f"D{rr}"] = t; db[f"E{rr}"] = f'=COUNTIFS({LC},D{rr},{LA},">="&{Y1},{LA},"<"&{Y2})'; db[f"F{rr}"] = f'=SUMIFS({LE},{LC},D{rr},{LA},">="&{Y1},{LA},"<"&{Y2})'; db[f"F{rr}"].number_format = M
db.column_dimensions["D"].width = 14; db.column_dimensions["E"].width = 12; db.column_dimensions["F"].width = 13
months_table(db, 16, [("Jobs", "0", f'COUNTIFS({LA},">="&{{m1}},{LA},"<"&{{m2}})'), ("Cost", M, f'SUMIFS({LE},{LA},">="&{{m1}},{LA},"<"&{{m2}})')])
db.column_dimensions["A"].width = 34
pc = PieChart(); pc.title = "Cost by type (this year)"; pc.height = 7; pc.width = 13
pc.add_data(Reference(db, min_col=6, min_row=4, max_row=11), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=5, max_row=11)); db.add_chart(pc, "H3")
b2 = BarChart(); b2.title = "Maintenance cost by month"; b2.height = 7; b2.width = 13; b2.legend = None
b2.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(b2, "H18")
howto(wb, C, ["1. Equipment: every machine, tool or vehicle, where it is, make and serial, purchase date and cost, warranty end and how often it needs servicing (days).",
              "2. Log: every service, inspection, clean, safety test, repair or part replaced, with cost and downtime. The last planned job sets the next due date (repairs don't reset it).",
              "3. Status shows Overdue or Due soon (14 days); warranty status shows Ends soon (60 days). Spend, downtime and repair counts per asset fill in.",
              "4. Sort or filter Equipment by Days left to plan the week. Works for cafés, workshops, offices, farms, gyms and home.",
              "5. Dashboard: overdue and upcoming jobs, warranties ending, spend this year and how much was repairs, downtime, the costliest asset and the one that breaks most, with charts. Delete the sample data first."])
wb.save(OUT / "Equipment-Maintenance-Schedule.xlsx")

# 4. Paint & flooring calculator
C = "E67700"; title, header = kit(C); wb = Workbook(); rm = wb.active; rm.title = "Rooms"
title(rm, "Rooms", "Measure each room in metres (blue cells). Paint, flooring, skirting and cost work themselves out using Materials.")
header(rm, ["Room", "Length", "Width", "Height", "Doors", "Windows", "Wall area", "Ceiling area", "Floor area", "Paint walls?", "Paint ceiling?", "Coats", "Wall paint (L)", "Ceiling paint (L)", "Flooring", "Flooring m² (with waste)", "Packs", "Skirting (m)", "Paint cost", "Flooring cost", "Room total"],
       [16, 7, 7, 7, 6, 7, 8, 8, 8, 8, 8, 6, 8, 8, 14, 10, 7, 8, 9, 10, 10])
rooms = [("Living room", 5.2, 4.1, 2.5, 1, 2, "Yes", "Yes", 2, "Oak laminate"), ("Kitchen", 3.8, 3.0, 2.5, 2, 1, "Yes", "Yes", 2, "Vinyl tile"), ("Main bedroom", 4.2, 3.6, 2.5, 1, 1, "Yes", "Yes", 2, "Carpet"),
         ("Bedroom 2", 3.4, 3.0, 2.5, 1, 1, "Yes", "No", 2, "Carpet"), ("Hallway", 4.5, 1.2, 2.5, 4, 0, "Yes", "Yes", 2, "Oak laminate"), ("Bathroom", 2.4, 2.0, 2.4, 1, 1, "No", "Yes", 2, "Ceramic tile")]
for i, row_ in enumerate(rooms):
    rr = 4 + i
    for j, v in enumerate(row_[:6]): c = rm.cell(rr, 1 + j, v); c.fill = PatternFill("solid", fgColor="DBE4FF") if j else PatternFill()
    rm[f"J{rr}"], rm[f"K{rr}"], rm[f"L{rr}"], rm[f"O{rr}"] = row_[6], row_[7], row_[8], row_[9]
MAT = "Materials"
for rr in range(4, 24):
    rm[f"G{rr}"] = f'=IF(A{rr}="","",MAX(0,2*(N(B{rr})+N(C{rr}))*N(D{rr})-N(E{rr})*{MAT}!$B$4-N(F{rr})*{MAT}!$B$5))'
    rm[f"H{rr}"] = f'=IF(A{rr}="","",N(B{rr})*N(C{rr}))'; rm[f"I{rr}"] = f'=IF(A{rr}="","",N(B{rr})*N(C{rr}))'
    rm[f"M{rr}"] = f'=IF(OR(A{rr}="",J{rr}<>"Yes"),0,G{rr}*N(L{rr})/{MAT}!$B$7)'
    rm[f"N{rr}"] = f'=IF(OR(A{rr}="",K{rr}<>"Yes"),0,H{rr}*N(L{rr})/{MAT}!$B$7)'
    rm[f"P{rr}"] = f'=IF(OR(A{rr}="",O{rr}=""),0,I{rr}*(1+IFERROR(INDEX({MAT}!$D$16:$D$35,MATCH(O{rr},{MAT}!$A$16:$A$35,0)),{MAT}!$B$11)))'
    rm[f"Q{rr}"] = f'=IF(OR(A{rr}="",O{rr}=""),0,IFERROR(ROUNDUP(P{rr}/INDEX({MAT}!$C$16:$C$35,MATCH(O{rr},{MAT}!$A$16:$A$35,0)),0),0))'
    rm[f"R{rr}"] = f'=IF(A{rr}="","",MAX(0,2*(N(B{rr})+N(C{rr}))-N(E{rr})*{MAT}!$B$6))'
    rm[f"S{rr}"] = f'=IF(A{rr}="","",M{rr}*{MAT}!$B$8+N{rr}*{MAT}!$B$9)'
    rm[f"T{rr}"] = f'=IF(OR(A{rr}="",O{rr}=""),0,IFERROR(Q{rr}*INDEX({MAT}!$C$16:$C$35,MATCH(O{rr},{MAT}!$A$16:$A$35,0))*INDEX({MAT}!$B$16:$B$35,MATCH(O{rr},{MAT}!$A$16:$A$35,0))+I{rr}*INDEX({MAT}!$E$16:$E$35,MATCH(O{rr},{MAT}!$A$16:$A$35,0)),0))'
    rm[f"U{rr}"] = f'=IF(A{rr}="","",N(S{rr})+N(T{rr})+N(R{rr})*{MAT}!$B$10)'
    for x in "GHIPR": rm[f"{x}{rr}"].number_format = "0.0"
    for x in "MN": rm[f"{x}{rr}"].number_format = "0.0"
    for x in "STU": rm[f"{x}{rr}"].number_format = M
    for x in "BCDEF": rm[f"{x}{rr}"].fill = PatternFill("solid", fgColor="DBE4FF")
dv(rm, '"Yes,No"', "J4:K23"); dv(rm, f"={MAT}!$A$16:$A$35", "O4:O23")
mt = wb.create_sheet(MAT); title(mt, "Materials & prices", "Typical values, change them to match your products. Check the coverage on your paint tin.")
inputs(mt, [("Door area (m²)", 1.9, "0.00"), ("Window area (m²)", 1.5, "0.00"), ("Door width (m, for skirting)", 0.85, "0.00"), ("Paint coverage (m² per litre per coat)", 12, "0.0"),
            ("Wall paint price per litre", 6.5, M), ("Ceiling paint price per litre", 5.0, M), ("Skirting price per metre", 4.2, M), ("Default flooring waste %", 0.1, "0%"), ("Paint tin size (litres)", 2.5, "0.0")], start=4)
mt.column_dimensions["A"].width = 38; mt.column_dimensions["B"].width = 12
header(mt, ["Flooring type", "Price per m²", "m² per pack", "Waste %", "Underlay per m²"], [38, 12, 11, 9, 12], row=15, freeze=False)
for i, (n, p_, pk, w, u) in enumerate([("Oak laminate", 18.5, 2.22, 0.1, 3.0), ("Vinyl tile", 22, 2.6, 0.1, 0), ("Carpet", 16, 4.0, 0.12, 4.5), ("Ceramic tile", 24, 1.44, 0.15, 0), ("Engineered wood", 42, 1.98, 0.1, 3.5), ("Sheet vinyl", 12, 4.0, 0.12, 0)]):
    rr = 16 + i; mt[f"A{rr}"], mt[f"B{rr}"], mt[f"C{rr}"], mt[f"D{rr}"], mt[f"E{rr}"] = n, p_, pk, w, u
for rr in range(16, 36):
    for x in "BE": mt[f"{x}{rr}"].number_format = M
    mt[f"D{rr}"].number_format = "0%"
db = wb.create_sheet("Dashboard", 0); title(db, "Shopping List", "Everything to buy for all rooms, rounded up to whole tins and packs.")
kpis(db, [("Rooms", "=COUNTA(Rooms!A4:A23)", "0"), ("Wall area to paint (m²)", '=SUMIFS(Rooms!G4:G23,Rooms!J4:J23,"Yes")', "0.0"), ("Wall paint (litres)", "=SUM(Rooms!M4:M23)", "0.0"),
          ("Wall paint tins", f"=ROUNDUP(B7/{MAT}!B12,0)", "0"), ("Ceiling paint (litres)", "=SUM(Rooms!N4:N23)", "0.0"), ("Ceiling paint tins", f"=ROUNDUP(B9/{MAT}!B12,0)", "0"),
          ("Floor area (m²)", '=SUMIFS(Rooms!I4:I23,Rooms!O4:O23,"<>")', "0.0"), ("Skirting (m, +10%)", "=ROUNDUP(SUM(Rooms!R4:R23)*1.1,0)", "0"),
          ("Paint cost (whole tins)", f"=B8*{MAT}!B12*{MAT}!B8+B10*{MAT}!B12*{MAT}!B9", M), ("Flooring cost", "=SUM(Rooms!T4:T23)", M), ("Skirting cost", f"=B12*{MAT}!B10", M),
          ("Total materials", "=B13+B14+B15", M)], start=5, wa=30, wb_=14)
for c, t in zip("DEF", ["Flooring", "m² needed", "Packs"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(8):
    rr = 5 + k; db[f"D{rr}"] = f'=IF({MAT}!A{16 + k}="","",{MAT}!A{16 + k})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",SUMIFS(Rooms!$P$4:$P$23,Rooms!$O$4:$O$23,D{rr}))'; db[f"E{rr}"].number_format = "0.0"
    db[f"F{rr}"] = f'=IF(D{rr}="","",SUMIFS(Rooms!$Q$4:$Q$23,Rooms!$O$4:$O$23,D{rr}))'
for c, t in zip("DE", ["Room", "Total"]): db[f"{c}15"] = t; db[f"{c}15"].font = Font(bold=True)
for k in range(10):
    rr = 16 + k; db[f"D{rr}"] = f'=IF(Rooms!A{4 + k}="","",Rooms!A{4 + k})'; db[f"E{rr}"] = f'=IF(D{rr}="","",Rooms!U{4 + k})'; db[f"E{rr}"].number_format = M
db.column_dimensions["D"].width = 16; db.column_dimensions["E"].width = 11
db["A18"] = "Room totals use exact paint amounts; the shopping list rounds up to whole tins. Using feet? Enter feet everywhere and change coverage to sq ft per litre/gallon."; db["A18"].font = Font(italic=True, color="777777")
bc = BarChart(); bc.title = "Cost by room"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=15, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=16, max_row=21)); db.add_chart(bc, "H3")
howto(wb, C, ["1. Rooms: name each room and enter length, width and height in metres, plus the number of doors and windows. Choose whether to paint walls and ceiling, how many coats, and a flooring type.",
              "2. Wall area takes off doors and windows. Paint litres use the coverage on Materials. Flooring includes a waste allowance and rounds up to whole packs. Skirting leaves out door openings.",
              "3. Materials: door and window sizes, paint coverage and prices, skirting price, tin size, and your flooring types with price per m², pack size, waste % and underlay.",
              "4. Dashboard: a shopping list of wall and ceiling paint (litres and tins), floor area and packs per flooring type, skirting length and the total cost, with cost per room.",
              "5. Tip: buy one extra tin or pack for touch-ups and batch differences. The sample rooms show how it works; overwrite them with your own."])
wb.save(OUT / "Paint-Flooring-Calculator.xlsx")

# 5. Price increase impact calculator
C = "C92A2A"; title, header = kit(C); wb = Workbook(); pp = wb.active; pp.title = "Products"
title(pp, "Products & prices", "Blue cells are yours. See how much volume you could lose before a price rise costs you profit, and what your expected change does.")
header(pp, ["Product / service", "Current price", "Unit cost", "Units per month", "Price increase %", "New price", "Margin now", "Margin after", "Profit now / month", "Units needed for same profit", "Sales you can lose", "Expected volume change %", "Units after", "Profit after / month", "Profit change", "Revenue now", "Revenue after", "Risk", "Revenue at new price (same volume)"],
       [22, 9, 9, 9, 9, 9, 9, 9, 11, 11, 9, 10, 9, 11, 10, 11, 11, 10, 12])
items = [("Haircut", 32, 4, 180, 0.08, -0.03), ("Colour", 75, 18, 60, 0.1, -0.05), ("Blow-dry", 25, 2, 90, 0.06, -0.02), ("Kids cut", 18, 2, 70, 0.05, -0.08), ("Hair treatment", 35, 9, 30, 0.12, -0.15), ("Retail shampoo", 16, 8, 50, 0.05, 0), ("Gift voucher (avg)", 50, 0, 12, 0, 0), ("Wedding styling", 120, 15, 6, 0.15, -0.1)]
for i, (n, p_, c_, u, inc, vol) in enumerate(items):
    rr = 4 + i; pp[f"A{rr}"], pp[f"B{rr}"], pp[f"C{rr}"], pp[f"D{rr}"], pp[f"E{rr}"], pp[f"L{rr}"] = n, p_, c_, u, inc, vol
for rr in range(4, 104):
    for x in "BCDEL": pp[f"{x}{rr}"].fill = PatternFill("solid", fgColor="DBE4FF")
    pp[f"F{rr}"] = f'=IF(OR(A{rr}="",B{rr}=""),"",IF(N(Settings!$B$4)>0,ROUND(B{rr}*(1+N(E{rr}))/Settings!$B$4,0)*Settings!$B$4,B{rr}*(1+N(E{rr}))))'
    pp[f"G{rr}"] = f'=IF(F{rr}="","",B{rr}-N(C{rr}))'; pp[f"H{rr}"] = f'=IF(F{rr}="","",F{rr}-N(C{rr}))'
    pp[f"I{rr}"] = f'=IF(F{rr}="","",G{rr}*N(D{rr}))'
    pp[f"J{rr}"] = f'=IF(OR(F{rr}="",N(H{rr})<=0),"",I{rr}/H{rr})'
    pp[f"K{rr}"] = f'=IF(OR(J{rr}="",N(D{rr})=0),"",1-J{rr}/D{rr})'
    pp[f"M{rr}"] = f'=IF(F{rr}="","",N(D{rr})*(1+N(L{rr})))'
    pp[f"N{rr}"] = f'=IF(F{rr}="","",H{rr}*M{rr})'; pp[f"O{rr}"] = f'=IF(F{rr}="","",N{rr}-I{rr})'
    pp[f"P{rr}"] = f'=IF(F{rr}="","",B{rr}*N(D{rr}))'; pp[f"Q{rr}"] = f'=IF(F{rr}="","",F{rr}*M{rr})'
    pp[f"R{rr}"] = f'=IF(OR(K{rr}="",F{rr}=""),"",IF(-N(L{rr})>K{rr},"Loses profit",IF(-N(L{rr})>K{rr}*0.7,"Close call","Safe")))'
    pp[f"S{rr}"] = f'=IF(F{rr}="","",F{rr}*N(D{rr}))'
    for x in "BCFGHINOPQS": pp[f"{x}{rr}"].number_format = M
    for x in "EKL": pp[f"{x}{rr}"].number_format = "0.0%"
    for x in "JM": pp[f"{x}{rr}"].number_format = "0.0"
pp.conditional_formatting.add("R4:R103", CellIsRule(operator="equal", formula=['"Loses profit"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pp.conditional_formatting.add("R4:R103", CellIsRule(operator="equal", formula=['"Close call"'], fill=PatternFill("solid", fgColor="FFEC99")))
pp.conditional_formatting.add("R4:R103", CellIsRule(operator="equal", formula=['"Safe"'], fill=PatternFill("solid", fgColor="D3F9D8")))
pp.conditional_formatting.add("O4:O103", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A", bold=True)))
pp.freeze_panes = "B4"
se = wb.create_sheet("Settings"); title(se, "Settings", "")
inputs(se, [("Round new prices to (0 = no rounding)", 0.5, M), ("Monthly fixed costs (rent, wages, software...)", 6500, M)], start=4); se.column_dimensions["A"].width = 42
sc = wb.create_sheet("Scenarios"); title(sc, "What-if grid", "Monthly profit after fixed costs for an across-the-board price rise (columns) and a drop in sales (rows), using your current prices, costs and volumes.")
incs = [0, 0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.2]; losses = [0, 0.025, 0.05, 0.075, 0.1, 0.15, 0.2, 0.25]
sc["A4"] = "Sales drop ↓ / Price rise →"; sc["A4"].font = Font(bold=True)
for j, v in enumerate(incs): c = sc.cell(4, 2 + j, v); c.number_format = "0.0%"; c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor=C)
for i, v in enumerate(losses):
    rr = 5 + i; c = sc.cell(rr, 1, v); c.number_format = "0.0%"; c.font = Font(bold=True)
    for j in range(len(incs)):
        col = L(2 + j); sc[f"{col}{rr}"] = f"=(1-$A{rr})*((1+{col}$4)*SUM(Products!$P$4:$P$103)-Dashboard!$B$17)-Settings!$B$5"
        sc[f"{col}{rr}"].number_format = "#,##0"
sc.column_dimensions["A"].width = 26
for j in range(len(incs)): sc.column_dimensions[L(2 + j)].width = 11
sc.conditional_formatting.add("B5:I12", ColorScaleRule(start_type="min", start_color="FFC9C9", mid_type="percentile", mid_value=50, mid_color="FFF9DB", end_type="max", end_color="B2F2BB"))
sc["A14"] = "Green = more profit. Find your current profit in the top-left cell, then see which combinations beat it."; sc["A14"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Price Rise Dashboard", "Before and after, per month, with your expected change in sales.")
kpis(db, [("Revenue now", "=SUM(Products!P4:P103)", M), ("Revenue after", "=SUM(Products!Q4:Q103)", M), ("Gross profit now", "=SUM(Products!I4:I103)", M), ("Gross profit after", "=SUM(Products!N4:N103)", M),
          ("Profit change per month", "=B8-B7", M), ("Profit change per year", "=B9*12", M), ("Profit after fixed costs now", "=B7-Settings!B5", M), ("Profit after fixed costs after", "=B8-Settings!B5", M),
          ("Average price rise (weighted by revenue)", "=IFERROR(SUM(Products!S4:S103)/B5-1,0)", "0.0%"),
          ("Sales you could lose overall before profit falls", "=IFERROR(1-B7/(B7+SUM(Products!P4:P103)*B13),0)", "0.0%"),
          ("Products that lose profit", '=COUNTIF(Products!R4:R103,"Loses profit")', "0"), ("Products that are a close call", '=COUNTIF(Products!R4:R103,"Close call")', "0"),
          ("Unit costs per month (current volumes)", "=SUM(Products!P4:P103)-SUM(Products!I4:I103)", M)], start=5, wa=42, wb_=14)
for c, t in zip("DEF", ["Product", "Profit now", "Profit after"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(10):
    rr = 5 + k; db[f"D{rr}"] = f'=IF(Products!A{4 + k}="","",Products!A{4 + k})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",Products!I{4 + k})'; db[f"F{rr}"] = f'=IF(D{rr}="","",Products!N{4 + k})'
    for x in "EF": db[f"{x}{rr}"].number_format = M
db.column_dimensions["D"].width = 18; db.column_dimensions["E"].width = 11; db.column_dimensions["F"].width = 11
bc = BarChart(); bc.title = "Monthly profit by product"; bc.height = 8; bc.width = 14
bc.add_data(Reference(db, min_col=5, max_col=6, min_row=4, max_row=12), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=5, max_row=12)); db.add_chart(bc, "H3")
howto(wb, C, ["1. Products: each product or service with its current price, unit cost (materials, product, card fees) and units sold per month. Enter the price rise % for each and the change in sales you expect (e.g. −5%).",
              "2. The sheet shows the new price (rounded, see Settings), margins, how many units you need to keep the same profit, how much of your sales you could lose, and profit and revenue after.",
              "3. Risk: Loses profit (your expected drop is bigger than you can afford), Close call (within 30% of the limit) or Safe.",
              "4. Scenarios: a what-if grid of monthly profit after fixed costs for price rises from 0 to 20% and sales drops from 0 to 25%.",
              "5. Dashboard: revenue and profit before and after, change per month and per year, the average rise, the overall sales you could lose, risky products and a chart. The sample is a small salon; overwrite it with your own."])
wb.save(OUT / "Price-Increase-Calculator.xlsx")
print("built 5")
