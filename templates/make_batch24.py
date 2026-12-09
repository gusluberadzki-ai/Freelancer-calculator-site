"""Round 29 spreadsheet products into products/. Run: python3 make_batch24.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(29)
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

# 1. Meal prep business tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); me = wb.active; me.title = "Menu"
title(me, "Menu & costing", "Cost a batch of each dish once. Cost per portion and margin fill in; red margin = below your target on Settings.")
header(me, ["Dish", "Category", "Portions per batch", "Ingredient cost per batch", "Packaging per portion", "Cost per portion", "Price per portion", "Margin", "Portions sold (year)", "Revenue (year)", "Allergens / diet"],
       [24, 12, 10, 12, 11, 11, 11, 9, 11, 12, 18])
dishes = [("Chicken tikka & rice", "Main", 10, 24.0, 0.35, 8.5, "Dairy"), ("Beef chilli & rice", "Main", 10, 28.0, 0.35, 8.5, ""), ("Veggie lasagne", "Main", 8, 15.0, 0.35, 7.5, "Gluten, dairy, V"),
          ("Salmon, quinoa & greens", "Main", 6, 27.0, 0.35, 9.5, "Fish"), ("Thai green curry (tofu)", "Main", 8, 14.0, 0.35, 7.5, "VG"), ("Turkey meatballs & pasta", "Main", 10, 22.0, 0.35, 8.0, "Gluten"),
          ("Overnight oats", "Breakfast", 12, 9.0, 0.3, 3.5, "Dairy, V"), ("Protein balls (pack of 4)", "Snack", 15, 12.0, 0.2, 3.0, "Nuts"), ("Lentil soup", "Soup", 12, 8.0, 0.3, 4.5, "VG")]
for i, d in enumerate(dishes):
    rr = 4 + i
    for j, v in enumerate(d[:6]): me.cell(rr, 1 + j if j < 5 else 7, v)
    me[f"K{rr}"] = d[6]
for rr in range(4, 204):
    me[f"F{rr}"] = f'=IF(OR(A{rr}="",N(C{rr})=0),"",N(D{rr})/C{rr}+N(E{rr}))'
    me[f"H{rr}"] = f'=IF(OR(F{rr}="",N(G{rr})=0),"",(G{rr}-F{rr})/G{rr})'; me[f"H{rr}"].number_format = "0%"
    me[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$D$4:$D$20000,Orders!$C$4:$C$20000,A{rr},Orders!$K$4:$K$20000,"<>Cancelled",Orders!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    me[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$F$4:$F$20000,Orders!$C$4:$C$20000,A{rr},Orders!$K$4:$K$20000,"<>Cancelled",Orders!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    for x in "DEFGJ": me[f"{x}{rr}"].number_format = M
dv(me, '"Main,Breakfast,Snack,Soup,Dessert,Drink,Other"', "B4:B203")
me.conditional_formatting.add("H4:H203", FormulaRule(formula=['AND(ISNUMBER($H4),$H4<Settings!$B$5)'], fill=PatternFill("solid", fgColor="FFC9C9")))
od = wb.create_sheet("Orders", 1); title(od, "Orders", "One row per dish per order. Price and cost fill in from the Menu. Unpaid delivered orders turn yellow.")
header(od, ["Order date", "Customer", "Dish", "Portions", "Price each", "Total", "Delivery fee", "Food cost", "Profit", "Deliver on", "Status", "Paid"], [11, 16, 24, 8, 9, 10, 9, 10, 10, 11, 11, 7])
custs = ["Amy R.", "Ben T.", "Carla M.", "Dev P.", "Erin S.", "Felix W.", "Gina L.", "Hugo B.", "Iris K.", "Jon D.", "Kemi O.", "Liam F.", "Mia C.", "Nico A."]
loyal = {c: random.uniform(0.15, 0.9) for c in custs}; r = 4
for wk in range(46, -1, -1):
    mon = today - dt.timedelta(days=today.weekday() + 7 * wk)
    for c in custs:
        if random.random() < loyal[c] * (0.5 if wk > 40 else 1):
            od_d = mon - dt.timedelta(days=random.randint(1, 3)); deliver = mon
            for dsh in random.sample(dishes, random.randint(2, 4)):
                od[f"A{r}"], od[f"B{r}"], od[f"C{r}"], od[f"D{r}"], od[f"J{r}"] = od_d, c, dsh[0], random.choice([2, 3, 4, 5]), deliver
                od[f"K{r}"] = "Delivered" if deliver <= today else "Ordered"
                if random.random() < 0.02: od[f"K{r}"] = "Cancelled"
                od[f"L{r}"] = "Yes" if (deliver < today - dt.timedelta(days=7) or random.random() < 0.7) else "No"
                od[f"G{r}"] = 3 if dsh == dishes[0] or random.random() < 0.1 else None; r += 1
for rr in range(4, 20001):
    for x in "AJ": od[f"{x}{rr}"].number_format = "dd mmm yy"
    od[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Menu!$A$4:$G$203,7,FALSE),0))'
    od[f"F{rr}"] = f'=IF(OR(C{rr}="",K{rr}="Cancelled"),"",N(D{rr})*N(E{rr}))'
    od[f"H{rr}"] = f'=IF(OR(C{rr}="",K{rr}="Cancelled"),"",N(D{rr})*IFERROR(VLOOKUP(C{rr},Menu!$A$4:$F$203,6,FALSE),0))'
    od[f"I{rr}"] = f'=IF(F{rr}="","",F{rr}+N(G{rr})-H{rr})'
    for x in "EFGHI": od[f"{x}{rr}"].number_format = M
dv(od, "=Customers!$A$4:$A$503", "B4:B20000"); dv(od, "=Menu!$A$4:$A$203", "C4:C20000"); dv(od, '"Ordered,Prepped,Delivered,Cancelled"', "K4:K20000"); dv(od, '"Yes,No"', "L4:L20000")
od.conditional_formatting.add("L4:L20000", FormulaRule(formula=['AND($L4="No",$K4="Delivered")'], fill=PatternFill("solid", fgColor="FFF3BF")))
od.freeze_panes = "C4"
cu = wb.create_sheet("Customers", 2); title(cu, "Customers", "Contact and diet notes. Orange = hasn't ordered for 30+ days.")
header(cu, ["Customer", "Phone", "Address / area", "Dietary needs", "Portions (year)", "Spend (year)", "Unpaid", "Last order", "Days since"], [16, 13, 20, 18, 11, 11, 10, 11, 9])
for i, c in enumerate(custs): cu[f"A{4 + i}"] = c; cu[f"D{4 + i}"] = random.choice(["", "", "No pork", "Gluten-free", "Vegetarian", "No nuts", ""])
for rr in range(4, 504):
    cu[f"E{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$D$4:$D$20000,Orders!$B$4:$B$20000,A{rr},Orders!$K$4:$K$20000,"<>Cancelled",Orders!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    cu[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$F$4:$F$20000,Orders!$B$4:$B$20000,A{rr},Orders!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1))+SUMIFS(Orders!$G$4:$G$20000,Orders!$B$4:$B$20000,A{rr},Orders!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    cu[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$F$4:$F$20000,Orders!$B$4:$B$20000,A{rr},Orders!$L$4:$L$20000,"No")+SUMIFS(Orders!$G$4:$G$20000,Orders!$B$4:$B$20000,A{rr},Orders!$L$4:$L$20000,"No"))'
    cu[f"H{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Orders!$A$4:$A$20000,Orders!$B$4:$B$20000,A{rr})),"None"))'; cu[f"H{rr}"].number_format = "dd mmm yy"
    cu[f"I{rr}"] = f'=IF(OR(A{rr}="",H{rr}="None"),"",TODAY()-H{rr})'
    for x in "FG": cu[f"{x}{rr}"].number_format = M
cu.conditional_formatting.add("I4:I503", CellIsRule(operator="greaterThanOrEqual", formula=["30"], fill=PatternFill("solid", fgColor="FFD8A8")))
cu.conditional_formatting.add("G4:G503", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFF3BF")))
ex = wb.create_sheet("Expenses", 3); title(ex, "Expenses", "Packaging, kitchen hire, delivery fuel, equipment, marketing (ingredients are costed on the Menu).")
header(ex, ["Date", "Category", "What", "Amount"], [11, 18, 26, 11]); r = 4
for cat, amt, every in [("Kitchen hire", 160, 14), ("Delivery fuel", 35, 7), ("Equipment", 70, 60), ("Marketing", 40, 30), ("Insurance & licences", 180, 180), ("Phone & software", 20, 30)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=330): ex[f"A{r}"], ex[f"B{r}"], ex[f"D{r}"] = d, cat, round(amt * random.uniform(0.85, 1.15), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
dv(ex, '"Kitchen hire,Delivery fuel,Packaging,Equipment,Marketing,Insurance & licences,Phone & software,Other"', "B4:B3000")
se = wb.create_sheet("Settings"); title(se, "Settings", "Goals and targets.")
inputs(se, [("Monthly profit goal", 2000, M), ("Target margin per portion", 0.55, "0%"), ("Tax to set aside", 0.2, "0%")], start=4); se.column_dimensions["A"].width = 28
db = wb.create_sheet("Dashboard", 0); title(db, "Meal Prep Dashboard", "Pick a year. Cancelled orders are left out."); year_cell(db)
YO = 'Orders!$A$4:$A$20000,">="&DATE($B$3,1,1),Orders!$A$4:$A$20000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Portions sold", f'=SUMIFS(Orders!$D$4:$D$20000,{YO},Orders!$K$4:$K$20000,"<>Cancelled")', "#,##0"), ("Food revenue", f"=SUMIFS(Orders!$F$4:$F$20000,{YO})", M), ("Delivery fees", f"=SUMIFS(Orders!$G$4:$G$20000,{YO})", M),
          ("Food cost", f"=SUMIFS(Orders!$H$4:$H$20000,{YO})", M), ("Gross profit", "=B6+B7-B8", M), ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Net profit", "=B9-B10", M),
          ("Tax to set aside", "=MAX(B11,0)*Settings!B6", M), ("Average price per portion", "=IFERROR(B6/B5,0)", M), ("Unpaid (all time)", '=SUM(Customers!G4:G503)', M),
          ("Customers ordered in last 30 days", '=COUNTIFS(Customers!I4:I503,"<30")', "0"), ("Lapsed customers (30+ days)", '=COUNTIFS(Customers!I4:I503,">=30")', "0"),
          ("Best-selling dish", '=IFERROR(INDEX(Menu!A4:A203,MATCH(MAX(Menu!I4:I203),Menu!I4:I203,0)),"")', "@"), ("Dishes below target margin", '=COUNTIFS(Menu!H4:H203,"<"&Settings!B5)', "0")], start=5, wa=32, wb_=18)
db["B11"].font = Font(bold=True, size=13, color=C)
db["D20"] = "Dish"; db["E20"] = "Portions"; db["F20"] = "Revenue"
for c in "DEF": db[f"{c}20"].font = Font(bold=True)
for i in range(9):
    rr = 21 + i; db[f"D{rr}"] = f'=IF(Menu!A{4 + i}="","",Menu!A{4 + i})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",SUMIFS(Orders!$D$4:$D$20000,Orders!$C$4:$C$20000,D{rr},Orders!$K$4:$K$20000,"<>Cancelled",{YO}))'; db[f"F{rr}"] = f'=IF(D{rr}="","",SUMIFS(Orders!$F$4:$F$20000,Orders!$C$4:$C$20000,D{rr},{YO}))'; db[f"F{rr}"].number_format = M
months_table(db, 20, [("Revenue", M, "SUMIFS(Orders!$F$4:$F$20000,Orders!$A$4:$A$20000,\">=\"&{m1},Orders!$A$4:$A$20000,\"<\"&{m2})"), ("Gross profit", M, "SUMIFS(Orders!$I$4:$I$20000,Orders!$A$4:$A$20000,\">=\"&{m1},Orders!$A$4:$A$20000,\"<\"&{m2})")])
db.column_dimensions["D"].width = 24
bc = BarChart(); bc.title = "Revenue and gross profit by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "H3")
pc = PieChart(); pc.title = "Portions by dish"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=20, max_row=29), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=21, max_row=29)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Menu: each dish with portions per batch, ingredient cost per batch, packaging per portion and your price. Cost per portion, margin, portions sold and revenue fill in. Red margin = below your target.",
              "2. Orders: one row per dish per order with the customer, portions, delivery date, status and whether it's paid. Price, total, food cost and profit fill in; add a delivery fee if you charge one.",
              "3. Customers: phone, area and dietary needs. Portions, spend, unpaid, last order and days since fill in; orange = lapsed 30+ days, a good reminder to get in touch.",
              "4. Expenses: kitchen hire, delivery fuel, packaging, equipment, marketing and insurance. Settings: profit goal, target margin and tax set-aside.",
              "5. Dashboard: portions, revenue, delivery fees, food cost, gross and net profit, tax, average price, unpaid money, active and lapsed customers, best seller and dishes below target, with charts. Delete the sample data first."])
wb.save(OUT / "Meal-Prep-Business-Tracker.xlsx")

# 2. Driving instructor tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); pu = wb.active; pu.title = "Pupils"
title(pu, "Pupils", "One row per pupil. Hours, paid, balance, last lesson and test info fill in. Red balance = owes you; green = credit left on a block booking.")
header(pu, ["Pupil", "Phone", "Started", "Gearbox", "Hourly rate (if different)", "Rate used", "Status", "Theory passed", "Lessons", "Hours", "Value of lessons", "Paid", "Balance (credit + / owes -)", "Last lesson", "Next test", "Tests taken", "Result", "Notes"],
       [16, 12, 11, 9, 11, 9, 11, 11, 8, 8, 11, 10, 12, 11, 11, 8, 9, 18])
fn = ["Ava", "Ben", "Cara", "Dan", "Eli", "Fay", "Gus", "Hana", "Ivan", "Jade", "Kian", "Lola", "Max", "Nina", "Owen", "Pia", "Raj", "Suki", "Tom", "Uma", "Vic", "Will", "Xena", "Yusuf", "Zara", "Alfie", "Bea", "Cole", "Dina", "Ezra"]
pupils = []
for i, n in enumerate(fn):
    st = today - dt.timedelta(days=random.randint(20, 330)); hrs = random.randint(28, 48); auto = random.random() < 0.3
    pupils.append((n + " " + random.choice(["A.", "B.", "C.", "D.", "K.", "M.", "P.", "S."]), st, "Automatic" if auto else "Manual", hrs))
LS = []
for i, (n, st, gb, need) in enumerate(pupils):
    rr = 4 + i; pu[f"A{rr}"], pu[f"B{rr}"], pu[f"C{rr}"], pu[f"D{rr}"] = n, f"07{random.randint(100, 999)} {random.randint(100000, 999999)}", st, gb
    if random.random() < 0.15: pu[f"E{rr}"] = 38
    d = st + dt.timedelta(days=random.randint(0, 4)); total = 0
    while d <= today and total < need:
        h = random.choice([1, 1.5, 2, 2]); LS.append((d, n, h, "Standard")); total += h; d += dt.timedelta(days=random.choice([3, 4, 7, 7, 10]))
    passed = total >= need
    if total > 15: pu[f"H{rr}"] = st + dt.timedelta(days=random.randint(20, 60))
    if passed:
        LS.append((d - dt.timedelta(days=1), n, 2, "Test day"))
        pu[f"G{rr}"] = "Passed"
    elif total > 25 and random.random() < 0.5: pu[f"G{rr}"] = "Test booked"; pu[f"O{rr}"] = today + dt.timedelta(days=random.randint(5, 50))
    else: pu[f"G{rr}"] = "Learning" if (today - d).days < 30 else "Paused"
LS.sort()
TESTS = []
for i, (n, st, gb, need) in enumerate(pupils):
    if pu[f"G{4 + i}"].value == "Passed":
        td = max(x[0] for x in LS if x[1] == n)
        if random.random() < 0.35: TESTS.append((td - dt.timedelta(days=random.randint(30, 60)), n, "Fail", random.randint(6, 18)))
        TESTS.append((td, n, "Pass", random.randint(1, 12)))
for rr in range(4, 504):
    pu[f"C{rr}"].number_format = "dd mmm yy"
    pu[f"F{rr}"] = f'=IF(A{rr}="","",IF(N(E{rr})>0,E{rr},Settings!$B$4))'
    pu[f"I{rr}"] = f'=IF(A{rr}="","",COUNTIF(Lessons!$B$4:$B$20000,A{rr}))'
    pu[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Lessons!$D$4:$D$20000,Lessons!$B$4:$B$20000,A{rr}))'
    pu[f"K{rr}"] = f'=IF(A{rr}="","",SUMIFS(Lessons!$G$4:$G$20000,Lessons!$B$4:$B$20000,A{rr}))'
    pu[f"L{rr}"] = f'=IF(A{rr}="","",SUMIFS(Payments!$C$4:$C$10000,Payments!$B$4:$B$10000,A{rr}))'
    pu[f"M{rr}"] = f'=IF(A{rr}="","",L{rr}-K{rr})'
    pu[f"N{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Lessons!$A$4:$A$20000,Lessons!$B$4:$B$20000,A{rr})),"None"))'
    pu[f"P{rr}"] = f'=IF(A{rr}="","",COUNTIF(Tests!$B$4:$B$2000,A{rr}))'
    pu[f"Q{rr}"] = f'=IF(OR(A{rr}="",P{rr}=0),"",IF(COUNTIFS(Tests!$B$4:$B$2000,A{rr},Tests!$C$4:$C$2000,"Pass")>0,"Passed","Not yet"))'
    for x in "HNO": pu[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "EFKLM": pu[f"{x}{rr}"].number_format = M
    pu[f"J{rr}"].number_format = "0.0"
dv(pu, '"Manual,Automatic"', "D4:D503"); dv(pu, '"Learning,Test booked,Passed,Paused,Left"', "G4:G503")
pu.conditional_formatting.add("M4:M503", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
pu.conditional_formatting.add("M4:M503", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="D3F9D8")))
pu.conditional_formatting.add("O4:O503", FormulaRule(formula=['AND(ISNUMBER($O4),$O4-TODAY()<=14,$O4>=TODAY())'], fill=PatternFill("solid", fgColor="FFD8A8")))
pu.freeze_panes = "B4"
le = wb.create_sheet("Lessons", 1); title(le, "Lessons", "One row per lesson. Rate fills in from the pupil (or Settings). Note what you covered.")
header(le, ["Date", "Pupil", "Start time", "Hours", "Type", "Rate", "Charge", "Miles", "Covered / to work on"], [12, 16, 9, 7, 11, 9, 10, 8, 30])
topics = ["Roundabouts", "Junctions", "Parallel park", "Bay park", "Dual carriageway", "Hill starts", "Emergency stop", "Independent driving", "Mock test", "Country roads"]
for i, (d, n, h, t) in enumerate(LS):
    rr = 4 + i; le[f"A{rr}"], le[f"B{rr}"], le[f"C{rr}"], le[f"D{rr}"], le[f"E{rr}"], le[f"H{rr}"], le[f"I{rr}"] = d, n, dt.time(random.choice([8, 10, 12, 14, 16, 18])), h, t, round(h * random.uniform(12, 20)), random.choice(topics)
for rr in range(4, 20001):
    le[f"A{rr}"].number_format = "ddd dd mmm yy"; le[f"C{rr}"].number_format = "hh:mm"
    le[f"F{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},Pupils!$A$4:$F$503,6,FALSE),Settings!$B$4))'
    le[f"G{rr}"] = f'=IF(B{rr}="","",N(D{rr})*N(F{rr})+IF(E{rr}="Test day",Settings!$B$5,0))'
    for x in "FG": le[f"{x}{rr}"].number_format = M
dv(le, "=Pupils!$A$4:$A$503", "B4:B20000"); dv(le, '"Standard,Motorway,Mock test,Test day,Refresher,Pass Plus"', "E4:E20000")
le.freeze_panes = "C4"
pa = wb.create_sheet("Payments", 2); title(pa, "Payments", "Block bookings and pay-as-you-go. Balances update on the Pupils tab.")
header(pa, ["Date", "Pupil", "Amount", "Method", "Note"], [12, 16, 10, 12, 20]); r = 4
for n, st, gb, need in pupils:
    taken = [x for x in LS if x[1] == n]; owed = 0
    for d, nn, h, t in taken:
        owed += h * 35 + (60 if t == "Test day" else 0)
        if owed >= 350 or (random.random() < 0.3 and owed > 0):
            if owed >= 350 and random.random() < 0.5:
                pa[f"A{r}"], pa[f"B{r}"], pa[f"C{r}"], pa[f"D{r}"], pa[f"E{r}"] = d, n, 350, "Bank transfer", "Block of 10 hours"; owed -= 350
            else:
                pa[f"A{r}"], pa[f"B{r}"], pa[f"C{r}"], pa[f"D{r}"] = d, n, owed, random.choice(["Cash", "Bank transfer", "Card"]); owed = 0
            r += 1
    rate = 38 if pu[[f"E{4 + k}" for k in range(len(pupils)) if pupils[k][0] == n][0]].value else 35
    value = sum(h * rate + (60 if t == "Test day" else 0) for d, nn, h, t in taken); paid = sum(pa[f"C{x}"].value for x in range(4, r) if pa[f"B{x}"].value == n)
    passed_ = pu[[f"G{4 + k}" for k in range(len(pupils)) if pupils[k][0] == n][0]].value == "Passed"
    if value > paid and taken and (passed_ or random.random() < 0.6):
        pa[f"A{r}"], pa[f"B{r}"], pa[f"C{r}"], pa[f"D{r}"] = taken[-1][0], n, value - paid, random.choice(["Cash", "Bank transfer", "Card"]); r += 1
    if random.random() < 0.3 and pu[[f"G{4 + k}" for k in range(len(pupils)) if pupils[k][0] == n][0]].value != "Passed":
        pa[f"A{r}"], pa[f"B{r}"], pa[f"C{r}"], pa[f"D{r}"], pa[f"E{r}"] = today - dt.timedelta(days=random.randint(1, 10)), n, 350, "Bank transfer", "Block of 10 hours"; r += 1
for rr in range(4, 10001): pa[f"A{rr}"].number_format = "dd mmm yy"; pa[f"C{rr}"].number_format = M
dv(pa, "=Pupils!$A$4:$A$503", "B4:B10000"); dv(pa, '"Cash,Bank transfer,Card,Other"', "D4:D10000")
te = wb.create_sheet("Tests", 3); title(te, "Driving tests", "Every test your pupils take.")
header(te, ["Date", "Pupil", "Result", "Driving faults", "Test centre", "Hours before test", "Notes"], [12, 16, 9, 9, 16, 11, 22])
for i, (d, n, res, f_) in enumerate(sorted(TESTS)):
    rr = 4 + i; te[f"A{rr}"], te[f"B{rr}"], te[f"C{rr}"], te[f"D{rr}"], te[f"E{rr}"] = d, n, res, f_, random.choice(["North Road", "Riverside", "Hillview"])
for rr in range(4, 2001):
    te[f"A{rr}"].number_format = "dd mmm yy"
    te[f"F{rr}"] = f'=IF(B{rr}="","",SUMIFS(Lessons!$D$4:$D$20000,Lessons!$B$4:$B$20000,B{rr},Lessons!$A$4:$A$20000,"<"&A{rr}))'; te[f"F{rr}"].number_format = "0.0"
dv(te, "=Pupils!$A$4:$A$503", "B4:B2000"); dv(te, '"Pass,Fail,Cancelled"', "C4:C2000")
cc = wb.create_sheet("Car costs", 4); title(cc, "Car & business costs", "Fuel, franchise fee, insurance, servicing, tyres, advertising.")
header(cc, ["Date", "Category", "What", "Amount"], [12, 18, 24, 11]); r = 4
for cat, amt, every in [("Fuel", 65, 6), ("Franchise / car lease", 180, 7), ("Insurance", 900, 365), ("Servicing & tyres", 220, 90), ("Phone & app", 25, 30), ("Advertising", 50, 45)]:
    d = today - dt.timedelta(days=random.randint(0, min(every, 60)))
    while d > today - dt.timedelta(days=330): cc[f"A{r}"], cc[f"B{r}"], cc[f"D{r}"] = d, cat, round(amt * random.uniform(0.85, 1.15), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3001): cc[f"A{rr}"].number_format = "dd mmm yy"; cc[f"D{rr}"].number_format = M
dv(cc, '"Fuel,Franchise / car lease,Insurance,Servicing & tyres,Phone & app,Advertising,Training & licence,Other"', "B4:B3000")
se = wb.create_sheet("Settings"); title(se, "Settings", "Your standard hourly rate and the extra you charge for using your car on test day.")
inputs(se, [("Standard hourly rate", 35, M), ("Test day car hire charge", 60, M), ("Tax to set aside", 0.2, "0%"), ("Weekly teaching hours goal", 30, "0")], start=4); se.column_dimensions["A"].width = 28
db = wb.create_sheet("Dashboard", 0); title(db, "Driving Instructor Dashboard", "Pick a year. Income counts lessons taught; cash in counts payments."); year_cell(db)
YL = 'Lessons!$A$4:$A$20000,">="&DATE($B$3,1,1),Lessons!$A$4:$A$20000,"<"&DATE($B$3+1,1,1)'; YC = '\'Car costs\'!$A$4:$A$3000,">="&DATE($B$3,1,1),\'Car costs\'!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
YT = 'Tests!$A$4:$A$2000,">="&DATE($B$3,1,1),Tests!$A$4:$A$2000,"<"&DATE($B$3+1,1,1)'; YP = 'Payments!$A$4:$A$10000,">="&DATE($B$3,1,1),Payments!$A$4:$A$10000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Active pupils", '=COUNTIF(Pupils!G4:G503,"Learning")+COUNTIF(Pupils!G4:G503,"Test booked")', "0"), ("Lessons taught", f'=COUNTIFS({YL},Lessons!$B$4:$B$20000,"<>")', "#,##0"), ("Hours taught", f"=SUMIFS(Lessons!$D$4:$D$20000,{YL})", "#,##0.0"),
          ("Lesson income", f"=SUMIFS(Lessons!$G$4:$G$20000,{YL})", M), ("Cash received", f"=SUMIFS(Payments!$C$4:$C$10000,{YP})", M), ("Car & business costs", f"=SUMIFS('Car costs'!$D$4:$D$3000,{YC})", M),
          ("Profit", "=B8-B10", M), ("Profit per hour taught", "=IFERROR(B11/B7,0)", M), ("Tax to set aside", "=MAX(B11,0)*Settings!B6", M), ("Credit held for pupils", '=SUMIF(Pupils!M4:M503,">0")', M),
          ("Owed by pupils", '=-SUMIF(Pupils!M4:M503,"<0")', M), ("Tests taken", f'=COUNTIFS({YT},Tests!$C$4:$C$2000,"<>Cancelled",Tests!$B$4:$B$2000,"<>")', "0"),
          ("First-time-and-later pass rate", f'=IFERROR(COUNTIFS({YT},Tests!$C$4:$C$2000,"Pass")/B16,0)', "0%"), ("Average hours before a pass", f'=IFERROR(AVERAGEIFS(Tests!$F$4:$F$2000,{YT},Tests!$C$4:$C$2000,"Pass"),0)', "0.0"),
          ("Tests in next 14 days", '=COUNTIFS(Pupils!O4:O503,">="&TODAY(),Pupils!O4:O503,"<="&TODAY()+14)', "0"), ("Hours this week vs goal", '=TEXT(SUMIFS(Lessons!D4:D20000,Lessons!A4:A20000,">="&TODAY()-WEEKDAY(TODAY(),2)+1,Lessons!A4:A20000,"<"&TODAY()-WEEKDAY(TODAY(),2)+8),"0.0")&" / "&Settings!B7', "@")], start=5, wa=32, wb_=16)
db["A17"] = "Pass rate"; db["B11"].font = Font(bold=True, size=13, color=C)
db["D22"] = "Status"; db["E22"] = "Pupils"
for c in "DE": db[f"{c}22"].font = Font(bold=True)
for i, s_ in enumerate(["Learning", "Test booked", "Passed", "Paused", "Left"]): rr = 23 + i; db[f"D{rr}"] = s_; db[f"E{rr}"] = f'=COUNTIF(Pupils!$G$4:$G$503,D{rr})'
months_table(db, 22, [("Hours", "0.0", "SUMIFS(Lessons!$D$4:$D$20000,Lessons!$A$4:$A$20000,\">=\"&{m1},Lessons!$A$4:$A$20000,\"<\"&{m2})"), ("Income", M, "SUMIFS(Lessons!$G$4:$G$20000,Lessons!$A$4:$A$20000,\">=\"&{m1},Lessons!$A$4:$A$20000,\"<\"&{m2})")])
db.column_dimensions["D"].width = 13
bc = BarChart(); bc.title = "Hours taught by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, min_row=22, max_row=34), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=23, max_row=34)); db.add_chart(bc, "H3")
pc = PieChart(); pc.title = "Pupils by status"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=22, max_row=27), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=23, max_row=27)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Settings: your hourly rate, test-day car charge, tax set-aside and weekly hours goal.",
              "2. Pupils: name, phone, start date, gearbox, status, theory pass date and next test. Add a different hourly rate for anyone on an old price. Lessons, hours, value, paid, balance, last lesson, tests and result fill in.",
              "3. Lessons: date, pupil, start time, hours, type and what you covered. Rate and charge fill in. Payments: block bookings and pay-as-you-go.",
              "4. Tests: every test with result and faults; hours before the test fill in. Car costs: fuel, franchise or lease, insurance, servicing and advertising.",
              "5. Colours: red balance = owes you, green = credit on a block booking, orange test date = within 14 days. Dashboard: pupils, lessons, hours, income, cash, costs, profit, profit per hour, credit held, money owed, tests, pass rate, average hours to pass and this week's hours, with charts. Delete the sample data first."])
wb.save(OUT / "Driving-Instructor-Tracker.xlsx")

# 3. Freezer & pantry inventory
C = "0C8599"; title, header = kit(C); wb = Workbook(); inv = wb.active; inv.title = "Inventory"
title(inv, "Inventory", "Everything in the freezer, fridge and cupboards. Red = past its date, orange = use soon. 'Buy' = below your minimum.")
header(inv, ["Item", "Where", "Category", "Quantity", "Unit", "Minimum to keep", "Price per unit", "Added / frozen on", "Use by", "Days left", "Status", "To buy", "Value", "Notes", "Use-first key", "Buy no."],
       [22, 14, 13, 8, 8, 9, 9, 11, 11, 8, 10, 8, 9, 18, 8, 7])
stock = [("Chicken breasts", "Freezer", "Meat & fish", 6, "pieces", 4, 1.6, 90, 270), ("Beef mince", "Freezer", "Meat & fish", 2, "packs", 2, 4.5, 40, 120), ("Salmon fillets", "Freezer", "Meat & fish", 3, "pieces", 2, 2.8, 150, 180),
         ("Frozen peas", "Freezer", "Veg & fruit", 1, "bags", 1, 1.2, 60, 365), ("Mixed berries", "Freezer", "Veg & fruit", 0, "bags", 1, 3.0, 100, 300), ("Homemade chilli", "Freezer", "Leftovers & meals", 3, "portions", 0, 1.5, 85, 90),
         ("Bolognese sauce", "Freezer", "Leftovers & meals", 2, "portions", 0, 1.4, 20, 90), ("Bread", "Freezer", "Bakery", 1, "loaves", 1, 1.3, 25, 90), ("Ice cream", "Freezer", "Desserts", 1, "tubs", 0, 3.5, 30, 180),
         ("Milk", "Fridge", "Dairy & eggs", 2, "litres", 2, 1.1, 3, 7), ("Eggs", "Fridge", "Dairy & eggs", 4, "eggs", 6, 0.3, 10, 28), ("Cheddar", "Fridge", "Dairy & eggs", 1, "blocks", 1, 3.2, 15, 30),
         ("Greek yoghurt", "Fridge", "Dairy & eggs", 1, "tubs", 1, 2.1, 6, 10), ("Spinach", "Fridge", "Veg & fruit", 1, "bags", 0, 1.5, 4, 5), ("Pasta", "Pantry", "Dry goods", 3, "packs", 2, 1.0, 60, 540),
         ("Rice", "Pantry", "Dry goods", 1, "kg", 2, 2.0, 90, 600), ("Chopped tomatoes", "Pantry", "Tins & jars", 5, "tins", 4, 0.6, 50, 700), ("Chickpeas", "Pantry", "Tins & jars", 2, "tins", 3, 0.7, 120, 720),
         ("Peanut butter", "Pantry", "Tins & jars", 1, "jars", 1, 2.5, 200, 270), ("Porridge oats", "Pantry", "Breakfast", 1, "bags", 1, 1.6, 40, 300), ("Olive oil", "Pantry", "Oils & sauces", 1, "bottles", 1, 6.0, 80, 540),
         ("Soy sauce", "Pantry", "Oils & sauces", 1, "bottles", 0, 2.0, 300, 330), ("Flour", "Pantry", "Baking", 1, "kg", 1, 1.0, 150, 360), ("Coffee", "Pantry", "Drinks", 0, "bags", 1, 5.5, 60, 300)]
for i, (it, wh, cat, q, u, mn, pr, ago, life) in enumerate(stock):
    rr = 4 + i; added = today - dt.timedelta(days=ago)
    for j, v in enumerate([it, wh, cat, q, u, mn, pr, added, added + dt.timedelta(days=life)]): inv.cell(rr, 1 + j, v)
for rr in range(4, 1004):
    for x in "HI": inv[f"{x}{rr}"].number_format = "dd mmm yy"
    inv[f"J{rr}"] = f'=IF(OR(A{rr}="",I{rr}=""),"",I{rr}-TODAY())'
    inv[f"K{rr}"] = f'=IF(A{rr}="","",IF(N(D{rr})=0,"Used up",IF(J{rr}="","OK",IF(J{rr}<0,"Past date",IF(J{rr}<=Settings!$B$4,"Use soon","OK")))))'
    inv[f"L{rr}"] = f'=IF(A{rr}="","",IF(N(D{rr})<N(F{rr}),"Buy",""))'
    inv[f"M{rr}"] = f'=IF(A{rr}="","",N(D{rr})*N(G{rr}))'; inv[f"M{rr}"].number_format = M; inv[f"G{rr}"].number_format = M
    inv[f"O{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0,J{rr}=""),"",J{rr}+ROW()/100000)'
    inv[f"P{rr}"] = f'=IF(L{rr}="Buy",COUNTIF($L$4:L{rr},"Buy"),"")'
dv(inv, '"Freezer,Fridge,Pantry,Garage freezer,Other"', "B4:B1003"); dv(inv, "=Settings!$D$4:$D$30", "C4:C1003")
inv.conditional_formatting.add("K4:K1003", CellIsRule(operator="equal", formula=['"Past date"'], fill=PatternFill("solid", fgColor="FFC9C9")))
inv.conditional_formatting.add("K4:K1003", CellIsRule(operator="equal", formula=['"Use soon"'], fill=PatternFill("solid", fgColor="FFD8A8")))
inv.conditional_formatting.add("L4:L1003", CellIsRule(operator="equal", formula=['"Buy"'], fill=PatternFill("solid", fgColor="D0EBFF")))
inv.freeze_panes = "B4"
uf = wb.create_sheet("Use first", 1); title(uf, "Use first", "Your 30 items with the nearest dates, soonest first. Plan meals around the top of this list.")
header(uf, ["#", "Item", "Where", "Quantity", "Use by", "Days left"], [5, 22, 12, 9, 11, 9], freeze=False)
for k in range(1, 31):
    rr = 3 + k; uf[f"A{rr}"] = k
    uf[f"B{rr}"] = f'=IFERROR(INDEX(Inventory!$A$4:$A$1003,MATCH(SMALL(Inventory!$O$4:$O$1003,A{rr}),Inventory!$O$4:$O$1003,0)),"")'
    for col, src in (("C", "B"), ("D", "D"), ("E", "I"), ("F", "J")):
        uf[f"{col}{rr}"] = f'=IFERROR(INDEX(Inventory!${src}$4:${src}$1003,MATCH(SMALL(Inventory!$O$4:$O$1003,A{rr}),Inventory!$O$4:$O$1003,0)),"")'
    uf[f"E{rr}"].number_format = "dd mmm yy"
uf.conditional_formatting.add("F4:F33", FormulaRule(formula=['AND(ISNUMBER($F4),$F4<0)'], fill=PatternFill("solid", fgColor="FFC9C9")))
uf.conditional_formatting.add("F4:F33", FormulaRule(formula=['AND(ISNUMBER($F4),$F4>=0,$F4<=Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFD8A8")))
sl = wb.create_sheet("Shopping list", 2); title(sl, "Shopping list", "Fills in from anything below its minimum. Tick items off in the shop.")
header(sl, ["Item", "Where it goes", "Have", "Minimum", "Buy", "Unit", "Est. cost", "Got ✓"], [22, 13, 7, 9, 7, 9, 10, 8], freeze=False)
for k in range(1, 61):
    rr = 3 + k
    for col, src in (("A", "A"), ("B", "B"), ("C", "D"), ("D", "F"), ("F", "E")):
        sl[f"{col}{rr}"] = f'=IFERROR(INDEX(Inventory!${src}$4:${src}$1003,MATCH({k},Inventory!$P$4:$P$1003,0)),"")'
    sl[f"E{rr}"] = f'=IF(A{rr}="","",N(D{rr})-N(C{rr}))'; sl[f"G{rr}"] = f'=IF(A{rr}="","",E{rr}*IFERROR(INDEX(Inventory!$G$4:$G$1003,MATCH({k},Inventory!$P$4:$P$1003,0)),0))'; sl[f"G{rr}"].number_format = M
sl["F65"] = "Total"; sl["F65"].font = Font(bold=True); sl["G65"] = "=SUM(G4:G63)"; sl["G65"].number_format = M
wl = wb.create_sheet("Waste log", 3); title(wl, "Waste log", "Anything thrown away. Seeing the cost is the best motivation to waste less.")
header(wl, ["Date", "Item", "Where", "Quantity", "Value", "Reason"], [12, 22, 12, 9, 10, 18]); r = 4
for d0 in range(330, 0, -1):
    if random.random() < 0.09:
        it = random.choice(stock); wl[f"A{r}"], wl[f"B{r}"], wl[f"C{r}"], wl[f"D{r}"], wl[f"E{r}"], wl[f"F{r}"] = today - dt.timedelta(days=d0), it[0], it[1], 1, it[6], random.choice(["Past date", "Forgot about it", "Freezer burn", "Cooked too much", "Went mouldy"]); r += 1
for rr in range(4, 5001): wl[f"A{rr}"].number_format = "dd mmm yy"; wl[f"E{rr}"].number_format = M
dv(wl, '"Past date,Forgot about it,Freezer burn,Cooked too much,Went mouldy,Didn\'t like it,Other"', "F4:F5000")
se = wb.create_sheet("Settings"); title(se, "Settings", "How many days counts as 'use soon', and your categories.")
inputs(se, [("Use soon = within (days)", 3, "0")], start=4); se.column_dimensions["A"].width = 26
se["D3"] = "Categories"; se["D3"].font = Font(bold=True); se.column_dimensions["D"].width = 18
CATS = ["Meat & fish", "Veg & fruit", "Leftovers & meals", "Dairy & eggs", "Bakery", "Desserts", "Dry goods", "Tins & jars", "Breakfast", "Oils & sauces", "Baking", "Drinks", "Snacks", "Other"]
for i, c_ in enumerate(CATS): se[f"D{4 + i}"] = c_
db = wb.create_sheet("Dashboard", 0); title(db, "Kitchen Stock Dashboard", "What you have, what to use first, what to buy and what you're wasting."); year_cell(db)
YW = '\'Waste log\'!$A$4:$A$5000,">="&DATE($B$3,1,1),\'Waste log\'!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Items in stock", '=COUNTIFS(Inventory!A4:A1003,"<>",Inventory!D4:D1003,">0")', "0"), ("Value of stock", "=SUM(Inventory!M4:M1003)", M), ("Past their date", '=COUNTIF(Inventory!K4:K1003,"Past date")', "0"),
          ("Use soon", '=COUNTIF(Inventory!K4:K1003,"Use soon")', "0"), ("Use this first", "='Use first'!B4", "@"), ("Items to buy", '=COUNTIF(Inventory!L4:L1003,"Buy")', "0"), ("Shopping list cost", "='Shopping list'!G65", M),
          ("Items in the freezer", '=COUNTIFS(Inventory!B4:B1003,"Freezer",Inventory!D4:D1003,">0")', "0"), ("Thrown away this year", f"=SUMIFS('Waste log'!$E$4:$E$5000,{YW})", M), ("Times something was wasted", f"=COUNTIFS({YW})", "0"),
          ("Top waste reason", '=IFERROR(INDEX(D22:D28,MATCH(MAX(E22:E28),E22:E28,0)),"")', "@")], start=5, wa=28, wb_=20)
db["B5"].font = Font(bold=True, size=13, color=C)
db["D21"] = "Waste reason"; db["E21"] = "Times"; db["F21"] = "Value"
for c in "DEF": db[f"{c}21"].font = Font(bold=True)
for i, s_ in enumerate(["Past date", "Forgot about it", "Freezer burn", "Cooked too much", "Went mouldy", "Didn't like it", "Other"]):
    rr = 22 + i; db[f"D{rr}"] = s_; db[f"E{rr}"] = f"=COUNTIFS('Waste log'!$F$4:$F$5000,D{rr},{YW})"; db[f"F{rr}"] = f"=SUMIFS('Waste log'!$E$4:$E$5000,'Waste log'!$F$4:$F$5000,D{rr},{YW})"; db[f"F{rr}"].number_format = M
months_table(db, 21, [("Wasted", M, "SUMIFS('Waste log'!$E$4:$E$5000,'Waste log'!$A$4:$A$5000,\">=\"&{m1},'Waste log'!$A$4:$A$5000,\"<\"&{m2})")])
db.column_dimensions["D"].width = 16
db["H3"] = "Where"; db["I3"] = "Value"
for c in "HI": db[f"{c}3"].font = Font(bold=True)
for i, w_ in enumerate(["Freezer", "Fridge", "Pantry", "Garage freezer", "Other"]): rr = 4 + i; db[f"H{rr}"] = w_; db[f"I{rr}"] = f'=SUMIFS(Inventory!$M$4:$M$1003,Inventory!$B$4:$B$1003,H{rr})'; db[f"I{rr}"].number_format = M
db.column_dimensions["H"].width = 15
bc = BarChart(); bc.title = "Food wasted by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, min_row=21, max_row=33), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=22, max_row=33)); db.add_chart(bc, "K3")
pc = PieChart(); pc.title = "Stock value by place"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=9, min_row=3, max_row=8), titles_from_data=True); pc.set_categories(Reference(db, min_col=8, min_row=4, max_row=8)); db.add_chart(pc, "K18")
howto(wb, C, ["1. Inventory: every item with where it lives, category, quantity, unit, the minimum you like to keep, price, date added or frozen and use-by date. Days left, status, to-buy and value fill in.",
              "2. When you use something, lower its quantity. At 0 it shows 'Used up' and, if you keep a minimum, it goes on the shopping list.",
              "3. Use first: your 30 nearest dates, soonest first, for planning meals. Shopping list: fills in automatically with how many to buy and the estimated cost.",
              "4. Waste log: anything thrown away, with value and reason. Settings: how many days counts as 'use soon' and your categories.",
              "5. Dashboard: items, stock value, past date, use soon, what to use first, items to buy, list cost, freezer count and food wasted with the top reason, plus charts. Freezer tip: label and date everything. Delete the sample data first."])
wb.save(OUT / "Freezer-Pantry-Inventory.xlsx")

# 4. Board game collection & plays
C = "6741D9"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "Collection", "Your games. Plays, last played and cost per play fill in from the Plays tab. Yellow = owned but never played.")
header(co, ["Game", "Type", "Min players", "Max players", "Play time (min)", "Bought on", "Price paid", "Status", "My rating (1-10)", "Plays", "Plays this year", "Last played", "Cost per play", "Hours played", "Notes"],
       [22, 13, 8, 8, 9, 11, 9, 10, 9, 7, 9, 11, 9, 9, 18])
games = [("Forest Kingdoms", "Strategy", 2, 4, 75, 45, 8), ("Tile Lagoon", "Family", 2, 4, 40, 35, 8), ("Star Traders", "Strategy", 1, 5, 120, 70, 9), ("Quick Quips", "Party", 3, 8, 20, 18, 7),
         ("Dungeon Duo", "Co-op", 1, 4, 60, 50, 8), ("Railway Barons", "Strategy", 2, 5, 90, 55, 7), ("Card Garden", "Card", 2, 5, 25, 15, 6), ("Mystery Manor", "Deduction", 3, 6, 45, 32, 8),
         ("Word Sprint", "Party", 2, 6, 15, 12, 6), ("Harbor Lights", "Euro", 1, 4, 100, 60, 9), ("Dice Rush", "Dice", 2, 6, 20, 14, 5), ("Sky Islands", "Family", 2, 4, 50, 40, 7),
         ("Ancient Empires", "Strategy", 3, 6, 180, 85, 8), ("Cat Café", "Family", 1, 5, 30, 25, 7), ("Shadow Heist", "Co-op", 2, 4, 60, 38, 0)]
for i, (g, t, mn, mx, pt, pr, rt) in enumerate(games):
    rr = 4 + i; co[f"A{rr}"], co[f"B{rr}"], co[f"C{rr}"], co[f"D{rr}"], co[f"E{rr}"], co[f"F{rr}"], co[f"G{rr}"], co[f"H{rr}"] = g, t, mn, mx, pt, today - dt.timedelta(days=random.randint(30, 900)), pr, "Owned"
    if rt: co[f"I{rr}"] = rt
co[f"A{4 + len(games)}"], co[f"B{4 + len(games)}"], co[f"H{4 + len(games)}"], co[f"G{4 + len(games)}"] = "Ocean Odyssey", "Euro", "Wishlist", 65
for rr in range(4, 1004):
    co[f"F{rr}"].number_format = "dd mmm yy"; co[f"G{rr}"].number_format = M
    co[f"J{rr}"] = f'=IF(A{rr}="","",COUNTIF(Plays!$B$4:$B$20000,A{rr}))'
    co[f"K{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Plays!$B$4:$B$20000,A{rr},Plays!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    co[f"L{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Plays!$A$4:$A$20000,Plays!$B$4:$B$20000,A{rr})),"Never"))'; co[f"L{rr}"].number_format = "dd mmm yy"
    co[f"M{rr}"] = f'=IF(OR(A{rr}="",N(J{rr})=0),"",N(G{rr})/J{rr})'; co[f"M{rr}"].number_format = M
    co[f"N{rr}"] = f'=IF(A{rr}="","",SUMIFS(Plays!$F$4:$F$20000,Plays!$B$4:$B$20000,A{rr})/60)'; co[f"N{rr}"].number_format = "0.0"
dv(co, '"Strategy,Euro,Family,Party,Co-op,Card,Dice,Deduction,Word,Kids,Wargame,Other"', "B4:B1003"); dv(co, '"Owned,Wishlist,Pre-ordered,Sold,Lent out"', "H4:H1003")
co.conditional_formatting.add("J4:J1003", FormulaRule(formula=['AND($H4="Owned",$J4=0)'], fill=PatternFill("solid", fgColor="FFF3BF")))
co.conditional_formatting.add("I4:I1003", ColorScaleRule(start_type="num", start_value=1, start_color="FFC9C9", mid_type="num", mid_value=6, mid_color="FFF3BF", end_type="num", end_value=10, end_color="B2F2BB"))
co.freeze_panes = "B4"
pl = wb.create_sheet("Plays", 1); title(pl, "Plays", "One row per game played. List players separated by commas; pick the winner from the Players list.")
header(pl, ["Date", "Game", "Players (names, comma separated)", "No. of players", "Winner", "Minutes", "Winning score", "Where", "Notes"], [12, 20, 30, 9, 12, 8, 9, 12, 20])
people = ["Anna", "Ben", "Chloe", "Dev", "Ella", "Finn"]
skill = {"Anna": 1.3, "Ben": 1.0, "Chloe": 1.1, "Dev": 0.8, "Ella": 1.2, "Finn": 0.9}; r = 4
owned = [g for g in games if g[6]]
for d0 in range(400, -1, -1):
    d = today - dt.timedelta(days=d0)
    p_ = 0.35 if d.weekday() in (4, 5) else 0.08
    if random.random() < p_:
        for _ in range(random.choice([1, 1, 2, 3])):
            g = random.choices(owned, [w[6] ** 2 for w in owned])[0]; n = random.randint(max(g[2], 2), min(g[3], 6)); ps = random.sample(people, n)
            win = random.choices(ps, [skill[x] for x in ps])[0] if g[1] != "Co-op" else random.choice(["Team win", "Team loss"])
            pl[f"A{r}"], pl[f"B{r}"], pl[f"C{r}"], pl[f"E{r}"], pl[f"F{r}"], pl[f"H{r}"] = d, g[0], ", ".join(ps), win, round(g[4] * random.uniform(0.8, 1.3)), random.choice(["Home", "Home", "Ben's", "Game café"])
            if g[1] in ("Strategy", "Euro", "Family"): pl[f"G{r}"] = random.randint(40, 140)
            r += 1
for rr in range(4, 20001):
    pl[f"A{rr}"].number_format = "ddd dd mmm yy"
    pl[f"D{rr}"] = f'=IF(C{rr}="","",LEN(C{rr})-LEN(SUBSTITUTE(C{rr},",",""))+1)'
dv(pl, "=Collection!$A$4:$A$1003", "B4:B20000"); dv(pl, "=Players!$A$4:$A$100", "E4:E20000")
pl.freeze_panes = "C4"
py = wb.create_sheet("Players", 2); title(py, "Players", "Everyone you play with. Add 'Team win' and 'Team loss' for co-op games.")
header(py, ["Player", "Games played", "Wins", "Win rate", "Plays this year", "Wins this year", "Last played", "Favourite game (most played)"], [14, 10, 8, 9, 10, 10, 11, 24])
for i, p in enumerate(people + ["Team win", "Team loss"]): py[f"A{4 + i}"] = p
for rr in range(4, 101):
    py[f"B{rr}"] = f'=IF(OR(A{rr}="",LEFT(A{rr},5)="Team "),"",COUNTIF(Plays!$C$4:$C$20000,"*"&A{rr}&"*"))'
    py[f"C{rr}"] = f'=IF(A{rr}="","",COUNTIF(Plays!$E$4:$E$20000,A{rr}))'
    py[f"D{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",C{rr}/B{rr})'; py[f"D{rr}"].number_format = "0%"
    py[f"E{rr}"] = f'=IF(OR(A{rr}="",LEFT(A{rr},5)="Team "),"",COUNTIFS(Plays!$C$4:$C$20000,"*"&A{rr}&"*",Plays!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    py[f"F{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Plays!$E$4:$E$20000,A{rr},Plays!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    py[f"G{rr}"] = f'=IF(OR(A{rr}="",LEFT(A{rr},5)="Team "),"",IFERROR(1/(1/_xlfn.MAXIFS(Plays!$A$4:$A$20000,Plays!$C$4:$C$20000,"*"&A{rr}&"*")),""))'; py[f"G{rr}"].number_format = "dd mmm yy"
py.conditional_formatting.add("D4:D100", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="B197FC"))
# favourite game: helper grid on a hidden-ish sheet
hp = wb.create_sheet("Helper"); hp["A1"] = "Plays per player per game (used for 'favourite game')"; hp["A1"].font = Font(italic=True, color="777777")
for j in range(len(people) + 2):
    hp.cell(2, 2 + j, f"=Players!A{4 + j}")
for i in range(60):
    rr = 3 + i; hp[f"A{rr}"] = f'=IF(Collection!A{4 + i}="","",Collection!A{4 + i})'
    for j in range(len(people) + 2):
        c = L(2 + j); hp[f"{c}{rr}"] = f'=IF(OR($A{rr}="",{c}$2=""),0,COUNTIFS(Plays!$B$4:$B$20000,$A{rr},Plays!$C$4:$C$20000,"*"&{c}$2&"*"))'
for j in range(len(people)):
    c = L(2 + j); py[f"H{4 + j}"] = f'=IFERROR(IF(MAX(Helper!{c}3:{c}62)=0,"",INDEX(Helper!$A$3:$A$62,MATCH(MAX(Helper!{c}3:{c}62),Helper!{c}3:{c}62,0))),"")'
db = wb.create_sheet("Dashboard", 0); title(db, "Game Night Dashboard", "Pick a year for plays. Collection totals are for everything you own."); year_cell(db)
YP = 'Plays!$A$4:$A$20000,">="&DATE($B$3,1,1),Plays!$A$4:$A$20000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Games owned", '=COUNTIF(Collection!H4:H1003,"Owned")', "0"), ("Collection value", '=SUMIFS(Collection!G4:G1003,Collection!H4:H1003,"Owned")', M), ("Plays", f'=COUNTIFS({YP},Plays!$B$4:$B$20000,"<>")', "0"),
          ("Hours played", f"=SUMIFS(Plays!$F$4:$F$20000,{YP})/60", "0.0"), ("Game nights", f'=SUMIFS(Helper!$L$3:$L$2000,Helper!$K$3:$K$2000,">="&DATE($B$3,1,1),Helper!$K$3:$K$2000,"<"&DATE($B$3+1,1,1))', "0"),
          ("Most played game (all time)", '=IFERROR(INDEX(Collection!A4:A1003,MATCH(MAX(Collection!J4:J1003),Collection!J4:J1003,0)),"")', "@"),
          ("Best value (lowest cost per play)", '=IFERROR(INDEX(Collection!A4:A1003,MATCH(MIN(Collection!M4:M1003),Collection!M4:M1003,0)),"")', "@"),
          ("Never played (shelf of shame)", '=COUNTIFS(Collection!H4:H1003,"Owned",Collection!J4:J1003,0)', "0"), ("Average rating", '=IFERROR(AVERAGE(Collection!I4:I1003),0)', "0.0"),
          ("Top winner this year", '=IFERROR(INDEX(Players!A4:A11,MATCH(MAX(Players!F4:F11),Players!F4:F11,0)),"")', "@"), ("Wishlist", '=COUNTIF(Collection!H4:H1003,"Wishlist")', "0")], start=5, wa=32, wb_=20)
db["B7"].font = Font(bold=True, size=13, color=C)
# game nights helper: distinct play dates
hp["K2"] = "Play date"; hp["L2"] = "First of day"
for i in range(1998):
    rr = 3 + i; hp[f"K{rr}"] = f'=IF(Plays!A{4 + i}="","",Plays!A{4 + i})'; hp[f"L{rr}"] = f'=IF(K{rr}="",0,IF(COUNTIF($K$3:K{rr},K{rr})=1,1,0))'
db["D20"] = "Player"; db["E20"] = "Wins"; db["F20"] = "Win rate"
for c in "DEF": db[f"{c}20"].font = Font(bold=True)
for i in range(len(people)): rr = 21 + i; db[f"D{rr}"] = f"=Players!A{4 + i}"; db[f"E{rr}"] = f"=Players!C{4 + i}"; db[f"F{rr}"] = f"=Players!D{4 + i}"; db[f"F{rr}"].number_format = "0%"
months_table(db, 20, [("Plays", "0", "COUNTIFS(Plays!$A$4:$A$20000,\">=\"&{m1},Plays!$A$4:$A$20000,\"<\"&{m2})"), ("Hours", "0.0", "SUMIFS(Plays!$F$4:$F$20000,Plays!$A$4:$A$20000,\">=\"&{m1},Plays!$A$4:$A$20000,\"<\"&{m2})/60")])
db.column_dimensions["D"].width = 13
bc = BarChart(); bc.title = "Plays by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "H3")
pc = PieChart(); pc.title = "Wins by player (all time)"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=20, max_row=26), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=21, max_row=26)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Collection: each game with type, player count, play time, purchase date, price, status and your rating. Plays, plays this year, last played, cost per play and hours played fill in. Yellow = owned but never played.",
              "2. Plays: date, game, players (names separated by commas, spelled the same as on Players), winner, minutes, winning score and where. Number of players fills in.",
              "3. Players: everyone you play with. Games played, wins, win rate, this year's numbers, last played and favourite game fill in. Use 'Team win' / 'Team loss' as the winner for co-op games.",
              "4. Helper: working columns for game nights and favourite games. Leave it as it is.",
              "5. Dashboard: games owned, collection value, plays, hours, game nights, most played, best value, shelf of shame, average rating, top winner and wishlist, with monthly and win charts. Delete the sample data first."])
wb.save(OUT / "Board-Game-Tracker.xlsx")

# 5. College application tracker
C = "364FC7"; title, header = kit(C); wb = Workbook(); cl = wb.active; cl.title = "Colleges"
title(cl, "Colleges & universities", "One row per application. Days left, essays done, references and readiness fill in. Orange = deadline within 14 days and not submitted.")
header(cl, ["College / university", "Location", "Course / major", "Fit", "Application route", "Deadline", "Days left", "Fee", "Fee paid", "Essays needed", "Essays final", "References needed", "References in",
            "Tests / grades sent", "Submitted on", "Status", "Decision on", "Ready", "Net cost per year", "Visit / notes"],
       [22, 13, 16, 8, 12, 11, 8, 8, 7, 8, 8, 9, 9, 9, 11, 12, 11, 7, 11, 18])
cols = [("Northfield University", "Boston", "Computer Science", "Reach", "Early", 25, 85, 3, 2, "Yes", "Submitted", None), ("Lakeside College", "Chicago", "Computer Science", "Match", "Regular", 40, 70, 2, 2, "Yes", "Submitted", None),
        ("State University", "Madison", "Data Science", "Safety", "Rolling", -30, 50, 1, 1, "Yes", "Accepted", 10), ("Pacific Tech", "San Diego", "Engineering", "Reach", "Regular", 23, 90, 3, 2, "No", "In progress", None),
        ("Hillcrest College", "Denver", "Mathematics", "Match", "Regular", 9, 60, 2, 2, "No", "In progress", None), ("Riverside University", "Austin", "Computer Science", "Match", "Early", -20, 75, 2, 2, "Yes", "Deferred", None),
        ("Coastal State", "Miami", "Information Systems", "Safety", "Rolling", -45, 40, 1, 1, "Yes", "Accepted", 25), ("Ivy Ridge", "New Haven", "Computer Science", "Reach", "Regular", 23, 95, 4, 2, "No", "Researching", None)]
for i, (n, loc, crs, fit, rt, dl, fee, ess, refs, sent, status, dec) in enumerate(cols):
    rr = 4 + i
    for c_, v in zip("ABCDEFHJLNP", [n, loc, crs, fit, rt, today + dt.timedelta(days=dl), fee, ess, refs, sent, status]): cl[f"{c_}{rr}"] = v
    if status not in ("Researching", "In progress"): cl[f"O{rr}"] = today + dt.timedelta(days=dl - random.randint(1, 6)); cl[f"I{rr}"] = "Yes"
    if dec: cl[f"Q{rr}"] = today - dt.timedelta(days=dec)
for rr in range(4, 204):
    for x in "FOQ": cl[f"{x}{rr}"].number_format = "dd mmm yy"
    cl[f"G{rr}"] = f'=IF(OR(A{rr}="",F{rr}=""),"",IF(O{rr}<>"","Sent",F{rr}-TODAY()))'
    cl[f"K{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Essays!$A$4:$A$2000,A{rr},Essays!$F$4:$F$2000,"Final"))'
    cl[f"M{rr}"] = f'=IF(A{rr}="","",COUNTIFS(References!$C$4:$C$500,"*"&A{rr}&"*",References!$F$4:$F$500,"Yes"))'
    cl[f"R{rr}"] = f'=IF(A{rr}="","",IF(O{rr}<>"",1,(MIN(1,IFERROR(K{rr}/J{rr},1))+MIN(1,IFERROR(M{rr}/L{rr},1))+IF(I{rr}="Yes",1,0)+IF(N{rr}="Yes",1,0))/4))'; cl[f"R{rr}"].number_format = "0%"
    cl[f"S{rr}"] = f'=IF(A{rr}="","",IFERROR(VLOOKUP(A{rr},\'Aid offers\'!$A$4:$H$200,8,FALSE),""))'
    for x in "HS": cl[f"{x}{rr}"].number_format = M
dv(cl, '"Reach,Match,Safety"', "D4:D203"); dv(cl, '"Early,Early decision,Regular,Rolling,UCAS,Other"', "E4:E203"); dv(cl, '"Yes,No"', "I4:I203"); dv(cl, '"Yes,No,Not needed"', "N4:N203")
dv(cl, '"Researching,In progress,Submitted,Interview,Accepted,Deferred,Waitlisted,Rejected,Declined,Enrolled"', "P4:P203")
cl.conditional_formatting.add("G4:G203", FormulaRule(formula=['AND(ISNUMBER($G4),$G4<=14)'], fill=PatternFill("solid", fgColor="FFD8A8")))
cl.conditional_formatting.add("G4:G203", FormulaRule(formula=['AND(ISNUMBER($G4),$G4<0)'], fill=PatternFill("solid", fgColor="FFC9C9")))
cl.conditional_formatting.add("P4:P203", CellIsRule(operator="equal", formula=['"Accepted"'], fill=PatternFill("solid", fgColor="D3F9D8")))
cl.conditional_formatting.add("R4:R203", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="91A7FF"))
cl.freeze_panes = "B4"
es = wb.create_sheet("Essays", 1); title(es, "Essays & personal statements", "Each essay with its prompt, word limit and progress. Over the limit turns red.")
header(es, ["College / university", "Prompt / question", "Word limit", "Current words", "Due", "Status", "Over / under", "Reviewed by", "Notes"], [22, 34, 9, 9, 11, 10, 10, 13, 18]); r = 4
prompts = ["Personal statement", "Why this college?", "Describe a challenge you overcame", "Community you belong to", "Intellectual curiosity", "Short answer: activities"]
for n, loc, crs, fit, rt, dl, fee, ess, refs, sent, status, dec in cols:
    for k in range(ess):
        lim = random.choice([650, 250, 300, 150]) if k else 650; done = status not in ("Researching", "In progress") or random.random() < 0.4
        es[f"A{r}"], es[f"B{r}"], es[f"C{r}"], es[f"E{r}"] = n, prompts[k] if k else "Personal statement", lim, today + dt.timedelta(days=dl - 5)
        es[f"D{r}"] = lim - random.randint(0, 20) if done else (random.randint(0, lim + 60) if status == "In progress" else 0); es[f"F{r}"] = "Final" if done else random.choice(["Not started", "Drafting", "With reviewer"]) if status == "In progress" else "Not started"
        if es[f"D{r}"].value == 0: es[f"F{r}"] = "Not started"
        r += 1
for rr in range(4, 2001):
    es[f"E{rr}"].number_format = "dd mmm yy"; es[f"G{rr}"] = f'=IF(OR(A{rr}="",N(C{rr})=0),"",N(D{rr})-C{rr})'
dv(es, "=Colleges!$A$4:$A$203", "A4:A2000"); dv(es, '"Not started,Drafting,With reviewer,Final"', "F4:F2000")
es.conditional_formatting.add("G4:G2000", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
es.conditional_formatting.add("F4:F2000", CellIsRule(operator="equal", formula=['"Final"'], fill=PatternFill("solid", fgColor="D3F9D8")))
rf = wb.create_sheet("References", 2); title(rf, "References & recommendations", "Who's writing for you, for which colleges, and whether you've said thank you.")
header(rf, ["Name", "Role / subject", "Colleges (comma separated)", "Asked on", "Info sheet sent", "Submitted", "Thank-you sent", "Notes"], [16, 18, 40, 11, 10, 10, 11, 18])
refs_ = [("Ms. Alvarez", "Maths teacher", ", ".join(c[0] for c in cols), today - dt.timedelta(days=70), "Yes", "Yes", "Yes"), ("Mr. Okafor", "Computer science teacher", ", ".join(c[0] for c in cols if c[7] >= 2 and c[10] != "Researching"), today - dt.timedelta(days=60), "Yes", "Yes", "No"),
         ("Mrs. Chen", "School counsellor", ", ".join(c[0] for c in cols[:3]), today - dt.timedelta(days=50), "Yes", "No", "No")]
for i, rw in enumerate(refs_):
    for j, v in enumerate(rw): rf.cell(4 + i, 1 + j, v)
for rr in range(4, 501): rf[f"D{rr}"].number_format = "dd mmm yy"
dv(rf, '"Yes,No"', "E4:G500")
rf.conditional_formatting.add("F4:F500", FormulaRule(formula=['AND($A4<>"",$F4<>"Yes",TODAY()-$D4>21)'], fill=PatternFill("solid", fgColor="FFD8A8")))
ao = wb.create_sheet("Aid offers", 3); title(ao, "Cost & aid offers", "Compare what each offer really costs per year after grants and scholarships (loans still have to be paid back).")
header(ao, ["College / university", "Tuition", "Housing & food", "Books & other", "Travel", "Grants & scholarships", "Loans offered", "Net cost per year", "Net cost whole course", "Years", "Deadline to accept"], [22, 11, 11, 10, 9, 12, 11, 12, 13, 7, 12])
for i, (n, tu, ho, gr, ln) in enumerate([("State University", 11200, 12400, 6000, 5500), ("Coastal State", 9800, 11800, 3500, 5500)]):
    rr = 4 + i; ao[f"A{rr}"], ao[f"B{rr}"], ao[f"C{rr}"], ao[f"D{rr}"], ao[f"E{rr}"], ao[f"F{rr}"], ao[f"G{rr}"], ao[f"J{rr}"], ao[f"K{rr}"] = n, tu, ho, 1300, 800, gr, ln, 4, dt.date(y + 1, 5, 1)
for rr in range(4, 201):
    ao[f"H{rr}"] = f'=IF(A{rr}="","",N(B{rr})+N(C{rr})+N(D{rr})+N(E{rr})-N(F{rr}))'; ao[f"I{rr}"] = f'=IF(A{rr}="","",H{rr}*MAX(1,N(J{rr})))'
    for x in "BCDEFGHI": ao[f"{x}{rr}"].number_format = M
    ao[f"K{rr}"].number_format = "dd mmm yy"
dv(ao, "=Colleges!$A$4:$A$203", "A4:A200")
db = wb.create_sheet("Dashboard", 0); title(db, "Application Dashboard", "Where every application stands, what's due next and what each offer costs.")
kpis(db, [("Applications", '=COUNTA(Colleges!A4:A203)', "0"), ("Submitted", '=COUNT(Colleges!O4:O203)', "0"), ("Next deadline", '=IFERROR(INDEX(Colleges!A4:A203,MATCH(_xlfn.MINIFS(Colleges!F4:F203,Colleges!O4:O203,"",Colleges!F4:F203,">="&TODAY()),Colleges!F4:F203,0)),"None")', "@"),
          ("Next deadline date", '=IFERROR(1/(1/_xlfn.MINIFS(Colleges!F4:F203,Colleges!O4:O203,"",Colleges!F4:F203,">="&TODAY())),"None")', "dd mmm yyyy"), ("Days until it", '=IF(ISNUMBER(B7),B7-TODAY(),"")', "0"),
          ("Deadlines in next 14 days", '=COUNTIFS(Colleges!G4:G203,">=0",Colleges!G4:G203,"<=14")', "0"), ("Essays final", '=COUNTIF(Essays!F4:F2000,"Final")&" of "&COUNTA(Essays!A4:A2000)', "@"),
          ("References still to come", '=COUNTIFS(References!A4:A500,"<>",References!F4:F500,"<>Yes")', "0"), ("Application fees", "=SUM(Colleges!H4:H203)", M), ("Fees still to pay", '=SUMIFS(Colleges!H4:H203,Colleges!I4:I203,"<>Yes")', M),
          ("Accepted", '=COUNTIF(Colleges!P4:P203,"Accepted")', "0"), ("Cheapest offer per year", '=IFERROR(INDEX(\'Aid offers\'!A4:A200,MATCH(MIN(\'Aid offers\'!H4:H200),\'Aid offers\'!H4:H200,0))&" ("&TEXT(MIN(\'Aid offers\'!H4:H200),"#,##0")&")","")', "@")], start=4, wa=30, wb_=26)
db["B6"].font = Font(bold=True, size=13, color=C)
db["D18"] = "Status"; db["E18"] = "Applications"
for c in "DE": db[f"{c}18"].font = Font(bold=True)
for i, s_ in enumerate(["Researching", "In progress", "Submitted", "Interview", "Accepted", "Deferred", "Waitlisted", "Rejected", "Enrolled"]): rr = 19 + i; db[f"D{rr}"] = s_; db[f"E{rr}"] = f'=COUNTIF(Colleges!$P$4:$P$203,D{rr})'
db["A18"] = "Fit"; db["B18"] = "Applications"; db["C18"] = "Accepted"
for c in "ABC": db[f"{c}18"].font = Font(bold=True)
for i, f_ in enumerate(["Reach", "Match", "Safety"]): rr = 19 + i; db[f"A{rr}"] = f_; db[f"B{rr}"] = f'=COUNTIF(Colleges!$D$4:$D$203,A{rr})'; db[f"C{rr}"] = f'=COUNTIFS(Colleges!$D$4:$D$203,A{rr},Colleges!$P$4:$P$203,"Accepted")'
db.column_dimensions["D"].width = 13; db.column_dimensions["C"].width = 10
bc = BarChart(); bc.title = "Applications by fit"; bc.height = 7; bc.width = 13
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=18, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=21)); db.add_chart(bc, "G3")
pc = PieChart(); pc.title = "Applications by status"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=18, max_row=27), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=19, max_row=27)); db.add_chart(pc, "G18")
howto(wb, C, ["1. Colleges: each college or university with course, fit (reach, match, safety), route, deadline, fee, essays and references needed, and status. Days left, essays final, references in, readiness and net cost fill in.",
              "2. Essays: every essay or personal statement with its prompt, word limit, current word count, due date and status. Over the limit turns red.",
              "3. References: who's writing for you and for which colleges (use the exact names, separated by commas). Orange = asked 3+ weeks ago and not yet submitted. Remember to say thank you.",
              "4. Aid offers: tuition, housing, other costs, grants and loans for each offer; net cost per year and for the whole course fill in.",
              "5. Dashboard: applications, submitted, next deadline and days left, deadlines in the next 14 days, essays, references, fees, acceptances and cheapest offer, with charts. Works for US colleges, UCAS and other systems. Delete the sample data first."])
wb.save(OUT / "College-Application-Tracker.xlsx")
print("built 5")
