"""Round 22 spreadsheet products into products/. Run: python3 make_batch17.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(22)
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

# 1. Lawn care & landscaping business tracker
C = "2F9E44"; title, header = kit(C); wb = Workbook(); sv = wb.active; sv.title = "Services"
title(sv, "Services & prices", "Your price list. Visits look up the price; type over it for one-offs.")
header(sv, ["Service", "Price", "Usual minutes"], [26, 10, 14], freeze=False)
svcs = [("Mow & edge (small)", 30, 40), ("Mow & edge (medium)", 40, 55), ("Mow & edge (large)", 55, 80), ("Hedge trimming", 60, 90), ("Leaf clearance", 45, 70), ("Weed & feed", 35, 30), ("Garden tidy (per hour)", 28, 60), ("Scarify & overseed", 90, 120)]
for r, (a, b, c) in enumerate(svcs, 4): sv[f"A{r}"], sv[f"B{r}"], sv[f"C{r}"] = a, b, c; sv[f"B{r}"].number_format = M
cl = wb.create_sheet("Customers", 0); title(cl, "Customers", "Next visit is worked out from the last visit and how often you go.")
header(cl, ["Customer", "Address", "Phone", "Usual service", "Every (days)", "Gate / access", "Last visit", "Next due", "Visits this year", "Revenue this year", "Unpaid"], [16, 20, 13, 20, 11, 14, 11, 11, 13, 14, 10])
custs = [("Mrs Ellis", "Mow & edge (medium)", 14), ("The Parkers", "Mow & edge (large)", 7), ("Mr Singh", "Mow & edge (small)", 14), ("Oakwood Surgery", "Mow & edge (large)", 7), ("Jo & Sam", "Mow & edge (medium)", 14), ("Mr Doyle", "Garden tidy (per hour)", 28), ("Willow Court", "Mow & edge (large)", 10)]
vs = wb.create_sheet("Visits", 1); title(vs, "Visit log", "One row per job. Mowing season and one-offs alike.")
header(vs, ["Date", "Customer", "Service", "Qty", "Price", "Total", "Minutes", "Paid?", "Notes"], [12, 16, 22, 6, 9, 10, 9, 8, 22])
r = 4; start = dt.date(y, 3, 20)
for n, s, every in custs:
    cl_r = 4 + custs.index((n, s, every)); cl[f"A{cl_r}"], cl[f"D{cl_r}"], cl[f"E{cl_r}"] = n, s, every; cl[f"B{cl_r}"] = f"{random.randint(2, 90)} {random.choice(['Elm Grove', 'Station Rd', 'Mill Lane', 'Park Ave'])}"; cl[f"C{cl_r}"] = f"07700 9{random.randint(10000, 99999)}"; cl[f"F{cl_r}"] = random.choice(["Side gate", "Key under pot", "Ring first", "Code 4471"])
    d = start + dt.timedelta(days=random.randint(0, 10))
    while d <= today:
        vs[f"A{r}"] = d; vs[f"B{r}"] = n; vs[f"C{r}"] = s; vs[f"D{r}"] = 3 if "hour" in s else 1; vs[f"G{r}"] = random.randint(35, 90)
        if d.month in (5, 8) and random.random() < 0.25: r += 1; vs[f"A{r}"] = d; vs[f"B{r}"] = n; vs[f"C{r}"] = "Hedge trimming"; vs[f"D{r}"] = 1; vs[f"G{r}"] = 90
        if d.month == 10 and random.random() < 0.4: r += 1; vs[f"A{r}"] = d; vs[f"B{r}"] = n; vs[f"C{r}"] = "Leaf clearance"; vs[f"D{r}"] = 1; vs[f"G{r}"] = 70
        r += 1; d += dt.timedelta(days=every if d.month not in (11, 12, 1, 2) else every * 2)
for rr in range(4, r): vs[f"H{rr}"] = "Yes" if vs[f"A{rr}"].value < today - dt.timedelta(days=20) or random.random() < 0.6 else "No"
dv(vs, "=Customers!$A$4:$A$300", "B4:B8000"); dv(vs, "=Services!$A$4:$A$50", "C4:C8000"); dv(vs, '"Yes,No"', "H4:H8000"); dv(cl, "=Services!$A$4:$A$50", "D4:D300")
for rr in range(4, 8001):
    vs[f"A{rr}"].number_format = "ddd dd mmm yy"; vs[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Services!$A$4:$B$50,2,FALSE),0))'; vs[f"F{rr}"] = f'=IF(C{rr}="","",E{rr}*IF(D{rr}="",1,D{rr}))'
    vs[f"E{rr}"].number_format = vs[f"F{rr}"].number_format = M
vs.conditional_formatting.add("H4:H8000", FormulaRule(formula=['AND($A4<>"",$H4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9"))); vs.freeze_panes = "C4"
for rr in range(4, 301):
    cl[f"G{rr}"] = f'=IF(OR(A{rr}="",COUNTIF(Visits!$B$4:$B$8000,A{rr})=0),"",_xlfn.MAXIFS(Visits!$A$4:$A$8000,Visits!$B$4:$B$8000,A{rr}))'; cl[f"H{rr}"] = f'=IF(OR(G{rr}="",E{rr}=""),"",G{rr}+E{rr})'
    cl[f"I{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Visits!$B$4:$B$8000,A{rr},Visits!$A$4:$A$8000,">="&DATE(YEAR(TODAY()),1,1)))'
    cl[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Visits!$F$4:$F$8000,Visits!$B$4:$B$8000,A{rr},Visits!$A$4:$A$8000,">="&DATE(YEAR(TODAY()),1,1)))'; cl[f"K{rr}"] = f'=IF(A{rr}="","",SUMIFS(Visits!$F$4:$F$8000,Visits!$B$4:$B$8000,A{rr},Visits!$H$4:$H$8000,"<>Yes"))'
    cl[f"G{rr}"].number_format = cl[f"H{rr}"].number_format = "dd mmm yy"; cl[f"J{rr}"].number_format = cl[f"K{rr}"].number_format = M
cl.conditional_formatting.add("H4:H300", FormulaRule(formula=['AND(H4<>"",H4<TODAY())'], font=Font(bold=True, color="C0392B")))
cl.conditional_formatting.add("K4:K300", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFE3E3")))
ex = wb.create_sheet("Expenses", 2); title(ex, "Expenses", "Fuel, equipment, repairs, green waste, insurance.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr, (a, b, c, mth) in enumerate([("Petrol for mowers", "Fuel", 35, 4), ("Van diesel", "Fuel", 80, 4), ("Van diesel", "Fuel", 85, 6), ("Van diesel", "Fuel", 82, 8), ("Strimmer line", "Supplies", 18, 5), ("Mower blade sharpen", "Repairs", 25, 6), ("Green waste tip", "Waste", 40, 7), ("Public liability insurance", "Insurance", 120, 3), ("Hedge trimmer", "Equipment", 210, 5), ("Lawn feed (bulk)", "Supplies", 95, 4), ("Green waste tip", "Waste", 40, 10), ("Van diesel", "Fuel", 79, 10)], 4):
    ex[f"A{rr}"] = dt.date(y, mth, random.randint(2, 27)); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Fuel,Equipment,Repairs,Supplies,Waste,Insurance,Marketing,Van,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
eq = wb.create_sheet("Equipment", 3); title(eq, "Equipment & servicing", "Log each machine's hours. Service due turns red.")
header(eq, ["Machine", "Bought", "Cost", "Hours used", "Service every (hours)", "Last service at (hours)", "Hours to service", "Notes"], [20, 11, 10, 11, 16, 18, 14, 22], freeze=False)
for rr, (a, c, h, every, last) in enumerate([("Ride-on mower", 2400, 212, 50, 150), ("Push mower 1", 450, 188, 25, 175), ("Push mower 2", 450, 96, 25, 75), ("Strimmer", 280, 140, 40, 120), ("Hedge trimmer", 210, 38, 50, 0), ("Leaf blower", 190, 61, 50, 50)], 4):
    eq[f"A{rr}"], eq[f"C{rr}"], eq[f"D{rr}"], eq[f"E{rr}"], eq[f"F{rr}"] = a, c, h, every, last; eq[f"B{rr}"] = dt.date(y - random.randint(0, 3), random.randint(1, 12), 1)
for rr in range(4, 31):
    eq[f"G{rr}"] = f'=IF(A{rr}="","",F{rr}+E{rr}-D{rr})'; eq[f"B{rr}"].number_format = "mmm yyyy"; eq[f"C{rr}"].number_format = M
eq.conditional_formatting.add("G4:G30", FormulaRule(formula=['AND(G4<>"",G4<=5)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True, color="C0392B")))
db = wb.create_sheet("Dashboard", 0); title(db, "Lawn Care Dashboard", "Pick a year. Visits and expenses by date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="D3F9D8"); db["A3"].font = Font(bold=True)
YV = 'Visits!$A$4:$A$8000,">="&DATE($B$3,1,1),Visits!$A$4:$A$8000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Jobs done", f"=COUNTIFS({YV})", "0"), ("Income", f"=SUMIFS(Visits!$F$4:$F$8000,{YV})", M), ("Expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Profit", "=B6-B7", M),
          ("Hours on site", f"=SUMIFS(Visits!$G$4:$G$8000,{YV})/60", "#,##0.0"), ("Income per hour on site", "=IFERROR(B6/B9,0)", M), ("Unpaid", '=SUMIFS(Visits!F4:F8000,Visits!H4:H8000,"<>Yes")', M),
          ("Customers overdue a visit", '=COUNTIFS(Customers!H4:H300,"<"&TODAY())', "0"), ("Machines due a service", '=COUNTIFS(Equipment!G4:G30,"<=5",Equipment!A4:A30,"<>")', "0")], start=5, wa=30)
db["B8"].font = Font(bold=True, size=13, color=C)
months_table(db, 16, [("Income", M, "SUMIFS(Visits!$F$4:$F$8000,Visits!$A$4:$A$8000,\">=\"&{m1},Visits!$A$4:$A$8000,\"<\"&{m2})"), ("Expenses", M, "SUMIFS(Expenses!$D$4:$D$3000,Expenses!$A$4:$A$3000,\">=\"&{m1},Expenses!$A$4:$A$3000,\"<\"&{m2})"), ("Profit", M, "B{r}-C{r}")])
bc = BarChart(); bc.title = "Income and profit by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "F3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Revenue by customer this year"; bc2.height = 8; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(cl, min_col=10, min_row=3, max_row=10), titles_from_data=True); bc2.set_categories(Reference(cl, min_col=1, min_row=4, max_row=10)); db.add_chart(bc2, "F18")
howto(wb, C, ["1. Services: your price list with usual minutes per job.",
              "2. Customers: address, phone, usual service, how often you visit (in days) and access notes. Last visit, next due (red when overdue), visits and revenue this year and anything unpaid fill in.",
              "3. Visits: one row per job. Price comes from Services; add a quantity for hourly work. Unpaid jobs turn red.",
              "4. Expenses: fuel, equipment, repairs, supplies, green waste, insurance. Equipment: machine hours and service intervals, so you know when a mower needs servicing.",
              "5. Dashboard: jobs, income, expenses, profit, hours, income per hour, unpaid, overdue customers and machines due a service. Delete the sample data first."])
wb.save(OUT / "Lawn-Care-Business-Tracker.xlsx")

# 2. Event ticket sales tracker
C = "C2255C"; title, header = kit(C); wb = Workbook(); se = wb.active; se.title = "Event"
title(se, "Event details", "Change the pink cells. Everything else works it out.")
evd = today + dt.timedelta(days=24)
inputs(se, [("Event name", "Winter Fundraiser Gala", None), ("Event date", evd, "ddd dd mmm yyyy"), ("Venue capacity", 250, "0"), ("Sales opened", today - dt.timedelta(days=40), "dd mmm yyyy")], start=4, color="FFDEEB")
se.column_dimensions["B"].width = 24
header(se, ["Ticket type", "Price", "Allocation", "Booking fee %", "Sold", "Left", "Gross", "Fees", "Net"], [22, 10, 11, 13, 9, 9, 12, 10, 12], row=10, freeze=False)
types = [("Early bird", 25, 60, 0.04), ("Standard", 35, 140, 0.04), ("VIP table seat", 75, 40, 0.04), ("Student / concession", 15, 30, 0.04), ("Comp / guest list", 0, 20, 0)]
for i, (a, b, c, d) in enumerate(types):
    r = 11 + i; se[f"A{r}"], se[f"B{r}"], se[f"C{r}"], se[f"D{r}"] = a, b, c, d
    for x in "ABCD": se[f"{x}{r}"].fill = PatternFill("solid", fgColor="FFDEEB")
for r in range(11, 19):
    se[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Sales!$D$4:$D$5000,Sales!$C$4:$C$5000,A{r}))'; se[f"F{r}"] = f'=IF(A{r}="","",C{r}-E{r})'
    se[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Sales!$F$4:$F$5000,Sales!$C$4:$C$5000,A{r}))'; se[f"H{r}"] = f'=IF(A{r}="","",SUMIFS(Sales!$G$4:$G$5000,Sales!$C$4:$C$5000,A{r}))'; se[f"I{r}"] = f'=IF(A{r}="","",G{r}-H{r})'
    se[f"B{r}"].number_format = M; se[f"D{r}"].number_format = "0.0%"
    for x in "GHI": se[f"{x}{r}"].number_format = M
se.conditional_formatting.add("F11:F18", FormulaRule(formula=['AND(F11<>"",F11<=0)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
sl = wb.create_sheet("Sales", 1); title(sl, "Ticket sales", "One row per order. Price and fees come from the Event tab.")
header(sl, ["Date", "Buyer", "Ticket type", "Qty", "Price", "Gross", "Fees", "Net", "Channel", "Checked in", "Email / notes"], [11, 18, 20, 6, 9, 10, 9, 10, 13, 11, 22])
first = ["Alex", "Bea", "Chris", "Dana", "Eli", "Fay", "Gus", "Hana", "Ivan", "Jo", "Kai", "Lena", "Mo", "Nia", "Omar", "Pia"]
last = ["Brown", "Clark", "Diaz", "Evans", "Foster", "Grant", "Hughes", "Ito", "Jones", "Khan"]
r = 4; sold = {t[0]: 0 for t in types}
for day in range(40, -1, -1):
    for _ in range(random.choice([0, 1, 2, 2, 3, 4]) + (6 if day in (40, 39, 7, 2) else 0)):
        tt = random.choices(types, [5 if day > 25 else 0, 8, 2, 2, 1])[0]
        q = random.choice([1, 2, 2, 4]) if tt[0] != "VIP table seat" else random.choice([2, 4, 8])
        if sold[tt[0]] + q > tt[2] * 0.95: continue
        sold[tt[0]] += q; sl[f"A{r}"] = today - dt.timedelta(days=day); sl[f"B{r}"] = f"{random.choice(first)} {random.choice(last)}"; sl[f"C{r}"] = tt[0]; sl[f"D{r}"] = q
        sl[f"I{r}"] = "Guest list" if tt[1] == 0 else random.choice(["Online", "Online", "Online", "Door / cash", "Social media", "Committee"]); r += 1
dv(sl, "=Event!$A$11:$A$18", "C4:C5000"); dv(sl, '"Online,Door / cash,Social media,Committee,Guest list,Other"', "I4:I5000")
for rr in range(4, 5001):
    sl[f"A{rr}"].number_format = "dd mmm yy"
    sl[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Event!$A$11:$B$18,2,FALSE),0))'; sl[f"F{rr}"] = f'=IF(C{rr}="","",E{rr}*D{rr})'
    sl[f"G{rr}"] = f'=IF(C{rr}="","",IF(I{rr}="Door / cash",0,F{rr}*IFERROR(VLOOKUP(C{rr},Event!$A$11:$D$18,4,FALSE),0)))'; sl[f"H{rr}"] = f'=IF(C{rr}="","",F{rr}-G{rr})'
    for x in "EFGH": sl[f"{x}{rr}"].number_format = M
sl.freeze_panes = "C4"
co = wb.create_sheet("Costs", 2); title(co, "Event costs", "Everything you're paying for. Mark what's been paid.")
header(co, ["Item", "Category", "Supplier", "Budget", "Actual", "Paid?"], [24, 14, 18, 10, 10, 8])
for rr, (a, b, c, d, e, p) in enumerate([("Venue hire", "Venue", "Grand Hall", 1500, 1500, "Yes"), ("Catering (canapés)", "Food & drink", "Bite Size Co", 1800, None, "No"), ("DJ & sound", "Entertainment", "SoundWave", 450, 450, "Yes"), ("Decorations", "Decor", "Party Plus", 300, 265, "Yes"),
                                       ("Printing (posters, tickets)", "Marketing", "PrintHub", 150, 138, "Yes"), ("Social media ads", "Marketing", "Facebook", 200, 120, "Yes"), ("Security", "Staff", "SafeGuard", 400, None, "No"), ("Event insurance", "Admin", "InsureMe", 90, 90, "Yes"), ("Raffle prizes", "Other", "Donated", 0, 0, "Yes")], 4):
    co[f"A{rr}"], co[f"B{rr}"], co[f"C{rr}"], co[f"D{rr}"], co[f"E{rr}"], co[f"F{rr}"] = a, b, c, d, e, p
dv(co, '"Venue,Food & drink,Entertainment,Decor,Marketing,Staff,Admin,Other"', "B4:B300"); dv(co, '"Yes,No"', "F4:F300")
for rr in range(4, 301): co[f"D{rr}"].number_format = co[f"E{rr}"].number_format = M
co["A40"] = "Total"; co["D40"] = "=SUM(D4:D39)"; co["E40"] = "=SUM(E4:E39)"; co["A40"].font = Font(bold=True)
db = wb.create_sheet("Dashboard", 0); title(db, "Ticket Sales Dashboard", "Live picture of sales, capacity and profit.")
db["A3"] = "=Event!B4&\" · \"&TEXT(Event!B5,\"ddd dd mmm yyyy\")"; db["A3"].font = Font(bold=True, size=12, color=C)
kpis(db, [("Days to go", "=MAX(0,Event!B5-TODAY())", "0"), ("Tickets sold (incl. comps)", "=SUM(Sales!D4:D5000)", "0"), ("Capacity left", "=Event!B6-B5", "0"), ("% of capacity sold", "=IFERROR(B5/Event!B6,0)", "0%"),
          ("Gross ticket sales", "=SUM(Sales!F4:F5000)", M), ("Booking fees", "=SUM(Sales!G4:G5000)", M), ("Net ticket income", "=B8-B9", M), ("Costs (actual, or budget where not known)", '=SUMPRODUCT((Costs!E4:E39="")*Costs!D4:D39)+SUM(Costs!E4:E39)', M),
          ("Profit so far", "=B10-B11", M), ("Paid tickets still needed to break even", '=IF(B12>=0,0,ROUNDUP(-B12/IFERROR(AVERAGEIF(Sales!E4:E5000,">0")*(1-AVERAGE(Event!D11:D14)),1),0))', "0"),
          ("Average sold per day", "=IFERROR(B5/MAX(1,TODAY()-Event!B7+1),0)", "0.0"), ("Projected total at this pace", "=MIN(Event!B6,ROUND(B5+B14*B4,0))", "0"), ("Checked in on the night", "=SUM(Sales!J4:J5000)", "0")], start=4, wa=40)
db["B12"].font = Font(bold=True, size=13, color=C); db.conditional_formatting.add("B12", CellIsRule(operator="lessThan", formula=["0"], font=Font(bold=True, size=13, color="C0392B")))
header(db, ["Days before event", "Sold that day", "Total sold"], [38, 13, 12], row=19, freeze=False)
for i in range(41):
    r = 20 + i; dd = 40 - i
    db[f"A{r}"] = f"=Event!$B$7+{i}"; db[f"A{r}"].number_format = "dd mmm"
    db[f"B{r}"] = f'=IF(A{r}>TODAY(),NA(),SUMIFS(Sales!$D$4:$D$5000,Sales!$A$4:$A$5000,A{r}))'; db[f"C{r}"] = f'=IF(A{r}>TODAY(),NA(),SUMIFS(Sales!$D$4:$D$5000,Sales!$A$4:$A$5000,"<="&A{r}))'
    db[f"B{r}"].font = db[f"C{r}"].font = Font(color="000000")
db.conditional_formatting.add("B20:C60", FormulaRule(formula=["ISNA(B20)"], font=Font(color="FFFFFF")))
lc = LineChart(); lc.title = "Tickets sold over time"; lc.height = 8; lc.width = 18; lc.legend = None
lc.add_data(Reference(db, min_col=3, min_row=19, max_row=60), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=20, max_row=60)); db.add_chart(lc, "D3")
pc = PieChart(); pc.title = "Tickets by type"; pc.height = 7; pc.width = 12
pc.add_data(Reference(se, min_col=5, min_row=10, max_row=15), titles_from_data=True); pc.set_categories(Reference(se, min_col=1, min_row=11, max_row=15)); db.add_chart(pc, "D20")
howto(wb, C, ["1. Event: name, date, capacity and the day sales opened. Then each ticket type with price, allocation and booking fee %. Sold, left (red when sold out), gross, fees and net update by themselves.",
              "2. Sales: one row per order with date, buyer, ticket type, quantity and channel. Price and fees fill in; door sales have no booking fee. Tick off people as they arrive in Checked in.",
              "3. Costs: everything you're paying for with budget and actual. Profit uses actual where known, otherwise budget.",
              "4. Dashboard: days to go, sold, capacity left, income, costs, profit, tickets needed to break even, sales pace and a chart of sales over time.",
              "5. Great for fundraisers, gigs, school events, workshops and club nights. Delete the sample sales first."])
wb.save(OUT / "Event-Ticket-Sales-Tracker.xlsx")

# 3. Food truck sales & profit tracker
C = "F08C00"; title, header = kit(C); wb = Workbook(); mn = wb.active; mn.title = "Menu"
title(mn, "Menu & margins", "Price and ingredient cost per item. Aim for food cost under ~30%.")
header(mn, ["Item", "Price", "Ingredient cost", "Packaging", "Margin", "Food cost %"], [24, 9, 14, 11, 10, 12], freeze=False)
menu = [("Classic burger", 9, 2.6, 0.25), ("Cheese burger", 10, 2.95, 0.25), ("Veggie burger", 9, 2.4, 0.25), ("Loaded fries", 6, 1.2, 0.2), ("Fries", 3.5, 0.55, 0.15), ("Chicken wrap", 8.5, 2.3, 0.2), ("Soft drink", 2.5, 0.6, 0), ("Brownie", 3, 0.7, 0.1)]
for r, (a, b, c, d) in enumerate(menu, 4):
    mn[f"A{r}"], mn[f"B{r}"], mn[f"C{r}"], mn[f"D{r}"] = a, b, c, d; mn[f"E{r}"] = f"=B{r}-C{r}-D{r}"; mn[f"F{r}"] = f"=IFERROR((C{r}+D{r})/B{r},0)"
    for x in "BCDE": mn[f"{x}{r}"].number_format = M
    mn[f"F{r}"].number_format = "0%"
mn.conditional_formatting.add("F4:F40", CellIsRule(operator="greaterThan", formula=["0.35"], font=Font(bold=True, color="C0392B")))
mn["A14"] = "Settings"; mn["A14"].font = Font(bold=True, size=12, color=C)
inputs(mn, [("Card fee %", 0.0175, "0.00%"), ("Average food cost % (for daily profit)", 0.3, "0%")], start=15, color="FFE8CC"); mn.column_dimensions["A"].width = 36
dy = wb.create_sheet("Days", 0); title(dy, "Trading days", "One row per day you trade. Profit uses the average food cost % from the Menu tab.")
header(dy, ["Date", "Location / event", "Weather", "Hours", "Cash", "Card", "Total sales", "Card fees", "Pitch fee", "Staff", "Food cost (est.)", "Profit", "Sales per hour", "Notes"], [12, 20, 10, 7, 9, 9, 11, 10, 10, 9, 13, 10, 13, 18])
locs = [("Tuesday market", 0.6, 25), ("Business park lunch", 0.8, 0), ("Saturday food festival", 2.2, 120), ("Football ground", 1.5, 60), ("Brewery night", 1.2, 0), ("Private party", 1.8, 0)]
r = 4; d = today - dt.timedelta(days=150)
while d <= today:
    if d.weekday() in (1, 2, 4, 5):
        loc = {1: locs[0], 2: locs[1], 4: random.choice([locs[1], locs[4]]), 5: random.choice([locs[2], locs[3], locs[5]])}[d.weekday()]
        w = random.choice(["Sunny", "Sunny", "Cloudy", "Rain"]); base = 520 * loc[1] * (0.6 if w == "Rain" else 1) * random.uniform(0.8, 1.2)
        dy[f"A{r}"] = d; dy[f"B{r}"] = loc[0]; dy[f"C{r}"] = w; dy[f"D{r}"] = 4 if loc[1] < 1 else 6; dy[f"E{r}"] = round(base * 0.25); dy[f"F{r}"] = round(base * 0.75); dy[f"I{r}"] = loc[2]; dy[f"J{r}"] = 0 if loc[1] < 1 else 72; r += 1
    d += dt.timedelta(days=1)
dv(dy, '"Sunny,Cloudy,Rain,Hot,Cold,Windy"', "C4:C3000")
for rr in range(4, 3001):
    dy[f"A{rr}"].number_format = "ddd dd mmm yy"; dy[f"G{rr}"] = f'=IF(A{rr}="","",N(E{rr})+N(F{rr}))'; dy[f"H{rr}"] = f'=IF(A{rr}="","",N(F{rr})*Menu!$B$15)'
    dy[f"K{rr}"] = f'=IF(A{rr}="","",G{rr}*Menu!$B$16)'; dy[f"L{rr}"] = f'=IF(A{rr}="","",G{rr}-H{rr}-N(I{rr})-N(J{rr})-K{rr})'; dy[f"M{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",G{rr}/D{rr})'
    for x in "EFGHIJKLM": dy[f"{x}{rr}"].number_format = M
dy.conditional_formatting.add("L4:L3000", FormulaRule(formula=['AND(L4<>"",L4<0)'], font=Font(bold=True, color="C0392B"))); dy.freeze_panes = "C4"
lo = wb.create_sheet("Locations", 1); title(lo, "Locations", "Which pitches are worth it? Add your locations in column A.")
header(lo, ["Location / event", "Days", "Total sales", "Average sales per day", "Average profit per day", "Sales per hour", "Rainy-day average"], [24, 7, 12, 18, 18, 13, 16], freeze=False)
for i, (a, _, _) in enumerate(locs):
    r = 4 + i; lo[f"A{r}"] = a
for r in range(4, 24):
    lo[f"B{r}"] = f'=IF(A{r}="","",COUNTIF(Days!$B$4:$B$3000,A{r}))'; lo[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Days!$G$4:$G$3000,Days!$B$4:$B$3000,A{r}))'
    lo[f"D{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",C{r}/B{r})'; lo[f"E{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",SUMIFS(Days!$L$4:$L$3000,Days!$B$4:$B$3000,A{r})/B{r})'
    lo[f"F{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",C{r}/SUMIFS(Days!$D$4:$D$3000,Days!$B$4:$B$3000,A{r}))'; lo[f"G{r}"] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS(Days!$G$4:$G$3000,Days!$B$4:$B$3000,A{r},Days!$C$4:$C$3000,"Rain"),""))'
    for x in "CDEFG": lo[f"{x}{r}"].number_format = M
lo.conditional_formatting.add("E4:E23", ColorScaleRule(start_type="min", start_color="FFE8CC", end_type="max", end_color="69DB7C"))
st = wb.create_sheet("Stock", 2); title(st, "Stock & reorder", "Count stock before each trading day. Items below par turn red.")
header(st, ["Ingredient / supply", "Unit", "On hand", "Par level", "Order qty", "Supplier", "Unit cost", "Order cost"], [22, 10, 9, 9, 10, 16, 10, 11], freeze=False)
for rr, (a, b, c, d, s, u) in enumerate([("Burger patties", "box of 40", 2, 4, "Meat Co", 38), ("Brioche buns", "pack of 12", 6, 10, "Bakery", 4.5), ("Frozen fries", "2.5 kg bag", 3, 8, "Cash & Carry", 6.2), ("Cheese slices", "pack of 50", 3, 2, "Cash & Carry", 7), ("Wraps", "pack of 10", 5, 4, "Cash & Carry", 3.2),
                                     ("Chicken strips", "1 kg", 2, 4, "Meat Co", 9.5), ("Soft drinks", "case of 24", 4, 3, "Cash & Carry", 12), ("Burger boxes", "pack of 100", 1, 2, "PackIt", 14), ("Napkins", "pack of 500", 2, 1, "PackIt", 6), ("Gas bottle", "bottle", 1, 2, "Calor", 38)], 4):
    st[f"A{rr}"], st[f"B{rr}"], st[f"C{rr}"], st[f"D{rr}"], st[f"F{rr}"], st[f"G{rr}"] = a, b, c, d, s, u
for rr in range(4, 61):
    st[f"E{rr}"] = f'=IF(A{rr}="","",MAX(0,D{rr}-C{rr}))'; st[f"H{rr}"] = f'=IF(A{rr}="","",E{rr}*N(G{rr}))'; st[f"G{rr}"].number_format = st[f"H{rr}"].number_format = M
st.conditional_formatting.add("C4:C60", FormulaRule(formula=['AND($A4<>"",C4<D4)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
st["A63"] = "Order total"; st["A63"].font = Font(bold=True); st["H63"] = "=SUM(H4:H60)"; st["H63"].number_format = M; st["H63"].font = Font(bold=True, color=C)
db = wb.create_sheet("Dashboard", 0); title(db, "Food Truck Dashboard", "Pick a year for the monthly table.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFE8CC"); db["A3"].font = Font(bold=True)
YD = 'Days!$A$4:$A$3000,">="&DATE($B$3,1,1),Days!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Trading days", f"=COUNTIFS({YD})", "0"), ("Total sales", f"=SUMIFS(Days!$G$4:$G$3000,{YD})", M), ("Profit (estimated)", f"=SUMIFS(Days!$L$4:$L$3000,{YD})", M), ("Average sales per day", "=IFERROR(B6/B5,0)", M),
          ("Sales per hour", f"=IFERROR(B6/SUMIFS(Days!$D$4:$D$3000,{YD}),0)", M), ("Best location (profit per day)", '=IFERROR(INDEX(Locations!A4:A23,MATCH(MAX(Locations!E4:E23),Locations!E4:E23,0)),"")', "@"),
          ("Last 30 days sales", '=SUMIFS(Days!G4:G3000,Days!A4:A3000,">"&TODAY()-30)', M), ("Card share of sales", f"=IFERROR(SUMIFS(Days!$F$4:$F$3000,{YD})/B6,0)", "0%"), ("Stock to order now", "=Stock!H63", M)], start=5, wa=32)
db["B7"].font = Font(bold=True, size=13, color=C); db.column_dimensions["B"].width = 22
months_table(db, 16, [("Sales", M, "SUMIFS(Days!$G$4:$G$3000,Days!$A$4:$A$3000,\">=\"&{m1},Days!$A$4:$A$3000,\"<\"&{m2})"), ("Profit", M, "SUMIFS(Days!$L$4:$L$3000,Days!$A$4:$A$3000,\">=\"&{m1},Days!$A$4:$A$3000,\"<\"&{m2})"), ("Days", "0", "COUNTIFS(Days!$A$4:$A$3000,\">=\"&{m1},Days!$A$4:$A$3000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Sales and profit by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Average profit per day by location"; bc2.height = 7; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(lo, min_col=5, min_row=3, max_row=9), titles_from_data=True); bc2.set_categories(Reference(lo, min_col=1, min_row=4, max_row=9)); db.add_chart(bc2, "E18")
howto(wb, C, ["1. Menu: each item's price, ingredient and packaging cost. Margin and food cost % are worked out (red over 35%). Set your card fee % and average food cost % below.",
              "2. Days: one row per trading day with location, weather, hours, cash and card takings, pitch fee and staff cost. Card fees, estimated food cost, profit and sales per hour fill in.",
              "3. Locations: compare pitches by days traded, average sales and profit per day, sales per hour and rainy-day sales.",
              "4. Stock: count stock before trading; anything below par turns red and the order list and cost are worked out.",
              "5. Dashboard: trading days, sales, profit, averages, best location, last 30 days and monthly chart. Delete the sample data first."])
wb.save(OUT / "Food-Truck-Sales-Tracker.xlsx")

# 4. Book royalty tracker for self-published authors
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); bk = wb.active; bk.title = "Books"
title(bk, "Books", "Your catalogue. Totals come from the Royalties and Ads tabs.")
header(bk, ["Title", "Series", "Launch date", "Formats", "Units (all time)", "Royalties", "Ad spend", "Other costs", "Profit", "Royalty per unit", "Return on ads"], [24, 16, 11, 18, 13, 12, 11, 11, 11, 13, 12])
books = [("The Lighthouse Keeper", "Harbour Mysteries #1", y - 1, "Ebook, Paperback", 600), ("Salt and Shadows", "Harbour Mysteries #2", y - 1, "Ebook, Paperback", 350), ("Tidewater", "Harbour Mysteries #3", y, "Ebook, Paperback, Audio", 450), ("Write Your First Novel", "", y - 2, "Ebook, Paperback", 900), ("Christmas at Bramble Cottage", "", y, "Ebook", 300)]
for r, (t, s_, yr, f, oc) in enumerate(books, 4): bk[f"A{r}"], bk[f"B{r}"], bk[f"D{r}"], bk[f"H{r}"] = t, s_, f, oc; bk[f"C{r}"] = dt.date(yr, random.randint(1, 9), 1)
for r in range(4, 104):
    bk[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Royalties!$E$4:$E$8000,Royalties!$B$4:$B$8000,A{r}))'; bk[f"F{r}"] = f'=IF(A{r}="","",SUMIFS(Royalties!$G$4:$G$8000,Royalties!$B$4:$B$8000,A{r}))'
    bk[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Ads!$E$4:$E$5000,Ads!$B$4:$B$5000,A{r}))'; bk[f"I{r}"] = f'=IF(A{r}="","",F{r}-G{r}-N(H{r}))'
    bk[f"J{r}"] = f'=IF(OR(A{r}="",N(E{r})=0),"",F{r}/E{r})'; bk[f"K{r}"] = f'=IF(OR(A{r}="",N(G{r})=0),"",F{r}/G{r})'
    bk[f"C{r}"].number_format = "mmm yyyy"
    for x in "FGHIJ": bk[f"{x}{r}"].number_format = M
    bk[f"K{r}"].number_format = '0.00"x"'
bk.conditional_formatting.add("I4:I103", FormulaRule(formula=['AND(I4<>"",I4<0)'], font=Font(bold=True, color="C0392B")))
bk["A106"] = "Other costs = cover, editing, ISBNs, formatting. Return on ads = royalties ÷ ad spend (above 1x means ads pay for themselves on royalties alone)."; bk["A106"].font = Font(italic=True, color="777777")
ry = wb.create_sheet("Royalties", 1); title(ry, "Royalties", "One row per book, store and format each month (copy figures from your sales dashboards).")
header(ry, ["Month", "Book", "Store", "Format", "Units", "Pages read", "Royalty", "Currency note"], [11, 26, 14, 11, 8, 11, 11, 16])
stores = [("Amazon", "Ebook", 2.6), ("Amazon", "Paperback", 2.1), ("Apple Books", "Ebook", 2.8), ("Kobo", "Ebook", 2.7), ("Audible", "Audio", 4.2)]
r = 4; ms = dt.date(y - 1, today.month, 1)
mlist = []; d = ms
while d <= today: mlist.append(d); d = (d + dt.timedelta(days=32)).replace(day=1)
pop = {"The Lighthouse Keeper": 1.6, "Salt and Shadows": 1.0, "Tidewater": 1.3, "Write Your First Novel": 0.7, "Christmas at Bramble Cottage": 0.5}
for m in mlist:
    for t, s_, yr, f, oc in books:
        launch = bk[f"C{4 + [b[0] for b in books].index(t)}"].value
        if m < launch: continue
        for st, fmt, rate in stores:
            if fmt not in f: continue
            if st != "Amazon" and random.random() < 0.4: continue
            boost = 2.5 if (m.year, m.month) == (launch.year, launch.month) else (3 if "Christmas" in t and m.month in (11, 12) else (0.3 if "Christmas" in t else 1))
            u = max(0, int(random.gauss(18, 6) * pop[t] * boost * (1 if st == "Amazon" else 0.25)))
            if u == 0: continue
            ry[f"A{r}"] = m; ry[f"B{r}"] = t; ry[f"C{r}"] = st; ry[f"D{r}"] = fmt; ry[f"E{r}"] = u
            pages = int(u * random.uniform(80, 160)) if st == "Amazon" and fmt == "Ebook" else 0
            if pages: ry[f"F{r}"] = pages
            ry[f"G{r}"] = round(u * rate + pages * 0.0045, 2); r += 1
dv(ry, "=Books!$A$4:$A$103", "B4:B8000"); dv(ry, '"Amazon,Apple Books,Kobo,Google Play,Barnes & Noble,Audible,Direct,Other"', "C4:C8000"); dv(ry, '"Ebook,Paperback,Hardback,Audio,Large print"', "D4:D8000")
for rr in range(4, 8001): ry[f"A{rr}"].number_format = "mmm yyyy"; ry[f"G{rr}"].number_format = M; ry[f"F{rr}"].number_format = "#,##0"
ry.freeze_panes = "C4"
ad = wb.create_sheet("Ads", 2); title(ad, "Ad spend", "Monthly ad spend per book and platform.")
header(ad, ["Month", "Book", "Platform", "Clicks", "Spend", "Notes"], [11, 26, 16, 9, 10, 24])
r = 4
for m in mlist:
    for t, sp in [("The Lighthouse Keeper", 60), ("Tidewater", 45), ("Christmas at Bramble Cottage", 40)]:
        launch = bk[f"C{4 + [b[0] for b in books].index(t)}"].value
        if m < launch or ("Christmas" in t and m.month not in (10, 11, 12)): continue
        ad[f"A{r}"] = m; ad[f"B{r}"] = t; ad[f"C{r}"] = random.choice(["Amazon Ads", "Amazon Ads", "Facebook Ads", "BookBub Ads"]); ad[f"E{r}"] = round(sp * random.uniform(0.7, 1.3), 2); ad[f"D{r}"] = int(ad[f"E{r}"].value / random.uniform(0.35, 0.6)); r += 1
dv(ad, "=Books!$A$4:$A$103", "B4:B5000")
for rr in range(4, 5001): ad[f"A{rr}"].number_format = "mmm yyyy"; ad[f"E{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Author Dashboard", "Pick a year. Royalties are counted in the month earned.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E5DBFF"); db["A3"].font = Font(bold=True)
YR = 'Royalties!$A$4:$A$8000,">="&DATE($B$3,1,1),Royalties!$A$4:$A$8000,"<"&DATE($B$3+1,1,1)'; YA = 'Ads!$A$4:$A$5000,">="&DATE($B$3,1,1),Ads!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Royalties this year", f"=SUMIFS(Royalties!$G$4:$G$8000,{YR})", M), ("Units sold", f"=SUMIFS(Royalties!$E$4:$E$8000,{YR})", "#,##0"), ("Pages read (KU)", f"=SUMIFS(Royalties!$F$4:$F$8000,{YR})", "#,##0"),
          ("Ad spend", f"=SUMIFS(Ads!$E$4:$E$5000,{YA})", M), ("Royalties after ads", "=B5-B8", M), ("Return on ads", "=IFERROR(B5/B8,0)", '0.00"x"'),
          ("Best month", f'=IFERROR(INDEX(A19:A30,MATCH(MAX(B19:B30),B19:B30,0)),"")', "@"), ("Top book (all-time royalties)", '=IFERROR(INDEX(Books!A4:A103,MATCH(MAX(Books!F4:F103),Books!F4:F103,0)),"")', "@"),
          ("Books published", "=COUNTA(Books!A4:A103)", "0"), ("Lifetime profit (all books)", "=SUM(Books!I4:I103)", M)], start=5, wa=32)
db["B9"].font = Font(bold=True, size=13, color=C); db.column_dimensions["B"].width = 26
months_table(db, 18, [("Royalties", M, "SUMIFS(Royalties!$G$4:$G$8000,Royalties!$A$4:$A$8000,\">=\"&{m1},Royalties!$A$4:$A$8000,\"<\"&{m2})"), ("Ad spend", M, "SUMIFS(Ads!$E$4:$E$5000,Ads!$A$4:$A$5000,\">=\"&{m1},Ads!$A$4:$A$5000,\"<\"&{m2})"), ("Units", "#,##0", "SUMIFS(Royalties!$E$4:$E$8000,Royalties!$A$4:$A$8000,\">=\"&{m1},Royalties!$A$4:$A$8000,\"<\"&{m2})")])
header(db, ["Store", "Royalties this year"], [32, 26], row=33, freeze=False)
for i, s_ in enumerate(["Amazon", "Apple Books", "Kobo", "Audible", "Other"]):
    r = 34 + i; db[f"A{r}"] = s_
    db[f"B{r}"] = (f"=SUMIFS(Royalties!$G$4:$G$8000,Royalties!$C$4:$C$8000,A{r},{YR})" if s_ != "Other" else f"=SUMIFS(Royalties!$G$4:$G$8000,{YR})-SUM(B34:B37)"); db[f"B{r}"].number_format = M
bc = BarChart(); bc.title = "Royalties and ad spend by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, min_row=18, max_row=30), titles_from_data=True); bc.add_data(Reference(db, min_col=3, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "E3")
pc = PieChart(); pc.title = "Royalties by store"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=33, max_row=38), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=34, max_row=38)); db.add_chart(pc, "E18")
howto(wb, C, ["1. Books: title, series, launch date, formats and one-off costs (cover, editing, ISBNs). Units, royalties, ad spend, profit, royalty per unit and return on ads fill in.",
              "2. Royalties: each month, add a row per book, store and format with units, Kindle Unlimited pages read and royalty earned. Copy the numbers from your store dashboards.",
              "3. Ads: monthly spend per book and platform.",
              "4. Dashboard: royalties, units, pages read, ad spend, royalties after ads, return on ads, best month, top book, monthly chart and royalties by store.",
              "5. Works for Amazon KDP, Apple, Kobo, Google Play, Audible and direct sales. Delete the sample data first."])
wb.save(OUT / "Book-Royalty-Tracker.xlsx")

# 5. Musician gig tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); gg = wb.active; gg.title = "Gigs"
title(gg, "Gigs", "Every booking. Pay per member is worked out after travel and costs.")
header(gg, ["Date", "Venue", "Town", "Type", "Status", "Fee", "Merch sales", "Travel (km)", "Travel cost", "Other costs", "Net", "Members", "Pay each", "Paid?", "Contact / notes"],
       [11, 18, 12, 12, 11, 9, 11, 10, 10, 10, 10, 9, 10, 8, 22])
venues = [("The Crown", "Leeds", "Pub", 250, 30), ("Riverside Hall", "York", "Wedding", 1200, 60), ("Blue Note Bar", "Leeds", "Bar", 180, 10), ("Hilltop Festival", "Harrogate", "Festival", 800, 45), ("Corporate: Acme Ltd", "Manchester", "Corporate", 1500, 100), ("The Engine Rooms", "Sheffield", "Venue", 300, 55), ("Private party", "Wakefield", "Private", 600, 25)]
r = 4; d = today - dt.timedelta(days=200)
while d <= today + dt.timedelta(days=90):
    if d.weekday() in (4, 5) and random.random() < 0.55:
        v = random.choices(venues, [5, 2, 4, 1, 1, 3, 2])[0]
        gg[f"A{r}"] = d; gg[f"B{r}"], gg[f"C{r}"], gg[f"D{r}"] = v[0], v[1], v[2]; gg[f"F{r}"] = v[3]; gg[f"H{r}"] = v[4] * 2; gg[f"L{r}"] = 4
        gg[f"E{r}"] = "Confirmed" if d > today else ("Played" if random.random() > 0.04 else "Cancelled")
        if gg[f"E{r}"].value == "Played":
            gg[f"G{r}"] = random.choice([0, 0, 40, 65, 120]) if v[2] in ("Venue", "Pub", "Festival", "Bar") else 0
            gg[f"N{r}"] = "Yes" if d < today - dt.timedelta(days=14) or random.random() < 0.5 else "No"
            if v[2] in ("Wedding", "Festival"): gg[f"J{r}"] = random.choice([40, 60])
        r += 1
    d += dt.timedelta(days=1)
dv(gg, '"Pub,Bar,Venue,Wedding,Corporate,Festival,Private,Busking,Other"', "D4:D2000"); dv(gg, '"Enquiry,Confirmed,Played,Cancelled"', "E4:E2000"); dv(gg, '"Yes,No"', "N4:N2000")
for rr in range(4, 2001):
    gg[f"A{rr}"].number_format = "ddd dd mmm yy"
    gg[f"I{rr}"] = f'=IF(A{rr}="","",N(H{rr})*Settings!$B$4)'; gg[f"K{rr}"] = f'=IF(OR(A{rr}="",E{rr}="Cancelled"),"",N(F{rr})+N(G{rr})-I{rr}-N(J{rr}))'
    gg[f"M{rr}"] = f'=IF(OR(K{rr}="",N(L{rr})=0),"",(K{rr}*(1-Settings!$B$5))/L{rr})'
    for x in "FGIJKM": gg[f"{x}{rr}"].number_format = M
for s_, col in [("Played", "D3F9D8"), ("Confirmed", "D0EBFF"), ("Enquiry", "FFF3BF"), ("Cancelled", "E9ECEF")]:
    gg.conditional_formatting.add("E4:E2000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
gg.conditional_formatting.add("N4:N2000", FormulaRule(formula=['AND($E4="Played",$N4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
gg.freeze_panes = "C4"
se = wb.create_sheet("Settings", 3); title(se, "Settings", "Travel cost per km and the share kept back for the band fund (gear, recordings).")
inputs(se, [("Travel cost per km", 0.3, M), ("Band fund share", 0.1, "0%"), ("Band name", "The Midnight Owls", None)], start=4, color="D0EBFF")
ex = wb.create_sheet("Band costs", 1); title(ex, "Band costs", "Gear, rehearsal space, recording, promo. Paid from the band fund.")
header(ex, ["Date", "Item", "Category", "Amount", "Paid by"], [11, 26, 14, 10, 12])
for rr, (a, b, c) in enumerate([("Rehearsal room (monthly)", "Rehearsal", 120), ("New PA speaker", "Gear", 450), ("Band photos", "Promo", 150), ("Rehearsal room (monthly)", "Rehearsal", 120), ("Strings & sticks", "Gear", 45), ("Rehearsal room (monthly)", "Rehearsal", 120), ("EP mixing", "Recording", 300)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=200 - rr * 25); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c; ex[f"E{rr}"] = "Band fund"
dv(ex, '"Gear,Rehearsal,Recording,Promo,Van,Insurance,Other"', "C4:C2000")
for rr in range(4, 2001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
vn = wb.create_sheet("Venues", 2); title(vn, "Venues", "How each venue has worked out. Add venues in column A.")
header(vn, ["Venue", "Gigs played", "Average fee", "Average merch", "Average pay each", "Last played", "Next booked", "Rebook?"], [20, 11, 12, 13, 16, 12, 12, 10], freeze=False)
for i, v in enumerate(venues): vn[f"A{4 + i}"] = v[0]
for rr in range(4, 54):
    vn[f"B{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Played"))'
    vn[f"C{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",AVERAGEIFS(Gigs!$F$4:$F$2000,Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Played"))'
    vn[f"D{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",SUMIFS(Gigs!$G$4:$G$2000,Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Played")/B{rr})'
    vn[f"E{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",AVERAGEIFS(Gigs!$M$4:$M$2000,Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Played"))'
    vn[f"F{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",_xlfn.MAXIFS(Gigs!$A$4:$A$2000,Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Played"))'
    vn[f"G{rr}"] = f'=IF(A{rr}="","",IF(COUNTIFS(Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Confirmed")=0,"",_xlfn.MINIFS(Gigs!$A$4:$A$2000,Gigs!$B$4:$B$2000,A{rr},Gigs!$E$4:$E$2000,"Confirmed")))'
    for x in "CDE": vn[f"{x}{rr}"].number_format = M
    vn[f"F{rr}"].number_format = vn[f"G{rr}"].number_format = "dd mmm yy"
dv(vn, '"Yes,Maybe,No"', "H4:H53")
db = wb.create_sheet("Dashboard", 0); title(db, "Gig Dashboard", "Pick a year. Only played gigs count towards income.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="D0EBFF"); db["A3"].font = Font(bold=True)
YG = 'Gigs!$A$4:$A$2000,">="&DATE($B$3,1,1),Gigs!$A$4:$A$2000,"<"&DATE($B$3+1,1,1),Gigs!$E$4:$E$2000,"Played"'
kpis(db, [("Gigs played", f"=COUNTIFS({YG})", "0"), ("Fees", f"=SUMIFS(Gigs!$F$4:$F$2000,{YG})", M), ("Merch sales", f"=SUMIFS(Gigs!$G$4:$G$2000,{YG})", M), ("Net after travel & costs", f"=SUMIFS(Gigs!$K$4:$K$2000,{YG})", M),
          ("Pay per member", f"=SUMIFS(Gigs!$M$4:$M$2000,{YG})", M), ("Band fund added", "=B8*Settings!B5", M), ("Band costs this year", '=SUMIFS(\'Band costs\'!D4:D2000,\'Band costs\'!A4:A2000,">="&DATE($B$3,1,1),\'Band costs\'!A4:A2000,"<"&DATE($B$3+1,1,1))', M),
          ("Band fund balance (this year)", "=B10-B11", M), ("Average fee", "=IFERROR(B6/B5,0)", M), ("Upcoming confirmed gigs", '=COUNTIFS(Gigs!A4:A2000,">="&TODAY(),Gigs!E4:E2000,"Confirmed")', "0"),
          ("Fees still to be paid", '=SUMIFS(Gigs!F4:F2000,Gigs!E4:E2000,"Played",Gigs!N4:N2000,"<>Yes")', M)], start=5, wa=30)
db["B9"].font = Font(bold=True, size=13, color=C); db.conditional_formatting.add("B12", CellIsRule(operator="lessThan", formula=["0"], font=Font(bold=True, color="C0392B")))
months_table(db, 18, [("Gigs", "0", "COUNTIFS(Gigs!$A$4:$A$2000,\">=\"&{m1},Gigs!$A$4:$A$2000,\"<\"&{m2},Gigs!$E$4:$E$2000,\"Played\")"), ("Net", M, "SUMIFS(Gigs!$K$4:$K$2000,Gigs!$A$4:$A$2000,\">=\"&{m1},Gigs!$A$4:$A$2000,\"<\"&{m2},Gigs!$E$4:$E$2000,\"Played\")"), ("Booked ahead", "0", "COUNTIFS(Gigs!$A$4:$A$2000,\">=\"&{m1},Gigs!$A$4:$A$2000,\"<\"&{m2},Gigs!$E$4:$E$2000,\"Confirmed\")")])
bc = BarChart(); bc.title = "Net income by month"; bc.height = 7; bc.width = 17; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "F3")
bc2 = BarChart(); bc2.title = "Gigs played and booked"; bc2.height = 7; bc2.width = 17; bc2.grouping = "stacked"; bc2.overlap = 100
bc2.add_data(Reference(db, min_col=2, min_row=18, max_row=30), titles_from_data=True); bc2.add_data(Reference(db, min_col=4, min_row=18, max_row=30), titles_from_data=True); bc2.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc2, "F18")
howto(wb, C, ["1. Settings: travel cost per km, the share of each gig kept for the band fund, and your band name.",
              "2. Gigs: date, venue, town, type, status, fee, merch sales, travel distance, other costs, number of members and whether you've been paid. Net and pay each are worked out; unpaid played gigs turn red.",
              "3. Band costs: gear, rehearsal space, recording and promo paid from the band fund.",
              "4. Venues: gigs, average fee, merch and pay at each venue, when you last played and when you're next booked.",
              "5. Dashboard: gigs, fees, merch, net, pay per member, band fund, average fee, upcoming gigs, money owed and monthly charts. Works for bands, solo artists and DJs. Delete the sample data first."])
wb.save(OUT / "Musician-Gig-Tracker.xlsx")
print("built 5")
