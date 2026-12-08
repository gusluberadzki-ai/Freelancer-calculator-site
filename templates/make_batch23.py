"""Round 28 spreadsheet products into products/. Run: python3 make_batch23.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(28)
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



# 1. Window cleaning round tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); cu = wb.active; cu.title = "Customers"
title(cu, "Customers", "One row per customer. Next due fills in from the last clean and the frequency. Overdue turns red, due this week turns orange.")
header(cu, ["Customer", "Address", "Round / area", "Every (weeks)", "Price", "Pays by", "Last clean", "Next due", "Due status", "Cleans this year", "Paid this year", "Owed", "Monthly value", "Notes"],
       [18, 22, 13, 9, 9, 11, 11, 11, 12, 10, 11, 10, 10, 20])
areas = ["North Estate", "Old Town", "Riverside", "Hill Road"]
first = ["Smith", "Patel", "Jones", "Brown", "Taylor", "Wilson", "Evans", "Khan", "Walker", "Wright", "Green", "Hall", "Wood", "Clarke", "Hughes", "Moore", "Lewis", "Ward", "King", "Baker", "Hill", "Cook", "Bell", "Murphy", "Bailey", "Cooper", "Price", "Reed", "Kelly", "Shaw", "Fox", "Lloyd", "Mason", "Webb", "Rose", "Dixon", "Mills", "Grant", "Hunt", "Lane"]
streets = {"North Estate": "Oak Close", "Old Town": "Church St", "Riverside": "Mill Lane", "Hill Road": "Hill Rd"}
custs = []
for i, n in enumerate(first):
    a = areas[i % 4]; fq = random.choice([4, 4, 4, 6, 8]); pr = random.choice([12, 14, 15, 16, 18, 20, 22, 25, 30])
    custs.append((f"{n} ({random.randint(1, 80)})", f"{random.randint(1, 80)} {streets[a]}", a, fq, pr, random.choice(["Cash", "Bank transfer", "Bank transfer", "Card", "Direct debit"])))
for i, c in enumerate(custs):
    rr = 4 + i
    for j, v in enumerate(c): cu.cell(rr, 1 + j, v)
for rr in range(4, 504):
    cu[f"G{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Cleans!$A$4:$A$20000,Cleans!$B$4:$B$20000,A{rr},Cleans!$D$4:$D$20000,"Cleaned")),"None"))'
    cu[f"H{rr}"] = f'=IF(OR(A{rr}="",G{rr}="None"),"",G{rr}+7*N(D{rr}))'
    cu[f"I{rr}"] = f'=IF(H{rr}="","",IF(H{rr}<TODAY()-Settings!$B$5,"Overdue",IF(H{rr}<=TODAY()+7,"Due this week","OK")))'
    cu[f"J{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Cleans!$B$4:$B$20000,A{rr},Cleans!$D$4:$D$20000,"Cleaned",Cleans!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    cu[f"K{rr}"] = f'=IF(A{rr}="","",SUMIFS(Cleans!$G$4:$G$20000,Cleans!$B$4:$B$20000,A{rr},Cleans!$H$4:$H$20000,">="&DATE(YEAR(TODAY()),1,1)))'
    cu[f"L{rr}"] = f'=IF(A{rr}="","",SUMIFS(Cleans!$I$4:$I$20000,Cleans!$B$4:$B$20000,A{rr}))'
    cu[f"M{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",N(E{rr})*52/12/D{rr})'
    for x in "GH": cu[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "EKLM": cu[f"{x}{rr}"].number_format = M
dv(cu, "=Settings!$D$4:$D$20", "C4:C503"); dv(cu, '"Cash,Bank transfer,Card,Direct debit,Cheque"', "F4:F503")
cu.conditional_formatting.add("I4:I503", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
cu.conditional_formatting.add("I4:I503", CellIsRule(operator="equal", formula=['"Due this week"'], fill=PatternFill("solid", fgColor="FFD8A8")))
cu.conditional_formatting.add("L4:L503", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFF3BF")))
cu.freeze_panes = "B4"
cl = wb.create_sheet("Cleans", 1); title(cl, "Cleans", "One row per visit. Price fills in from Customers (type over it for extras). Unpaid cleans show what's owed.")
header(cl, ["Date", "Customer", "Area", "Result", "Price", "Extras (frames, conservatory)", "Paid", "Paid on", "Owed", "Notes"], [12, 18, 13, 12, 9, 12, 9, 11, 9, 22])
r = 4; rows = []
for c in custs:
    d = today - dt.timedelta(days=random.randint(0, c[3] * 7 - 1))
    while d > today - dt.timedelta(days=330):
        rows.append((d, c)); d -= dt.timedelta(days=c[3] * 7 + random.choice([-3, 0, 0, 2, 5]))
rows.sort(key=lambda x: x[0])
for d, c in rows:
    res = "Cleaned" if random.random() > 0.05 else random.choice(["Not in / locked", "Rained off"])
    cl[f"A{r}"] = d; cl[f"B{r}"] = c[0]; cl[f"D{r}"] = res
    if res == "Cleaned":
        cl[f"E{r}"] = c[4]
        if random.random() < 0.08: cl[f"F{r}"] = random.choice([5, 10, 15])
        late = (today - d).days
        if late > 21 or random.random() < 0.8 or c[5] == "Direct debit":
            pdte = d + dt.timedelta(days=random.choice([0, 0, 1, 3, 7, 14]))
            if pdte <= today: cl[f"G{r}"] = c[4] + (cl[f"F{r}"].value or 0); cl[f"H{r}"] = pdte
    r += 1
for rr in range(4, 20001):
    cl[f"A{rr}"].number_format = "ddd dd mmm yy"; cl[f"H{rr}"].number_format = "dd mmm yy"
    cl[f"C{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},Customers!$A$4:$C$503,3,FALSE),""))'
    cl[f"I{rr}"] = f'=IF(OR(B{rr}="",D{rr}<>"Cleaned"),"",MAX(N(E{rr})+N(F{rr})-N(G{rr}),0))'
    for x in "EFGI": cl[f"{x}{rr}"].number_format = M
dv(cl, "=Customers!$A$4:$A$503", "B4:B20000"); dv(cl, '"Cleaned,Not in / locked,Rained off,Cancelled"', "D4:D20000")
cl.conditional_formatting.add("I4:I20000", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFF3BF")))
cl.freeze_panes = "C4"
co = wb.create_sheet("Costs", 2); title(co, "Costs", "Fuel, water-fed pole parts, resin, insurance, van and anything else the business pays for.")
header(co, ["Date", "Category", "What", "Amount"], [12, 18, 26, 11])
cats = [("Fuel", 45, 7), ("Resin & filters", 60, 45), ("Equipment", 90, 70), ("Insurance", 220, 365), ("Van costs", 140, 60), ("Phone & software", 15, 30), ("Advertising", 40, 90)]
r = 4
for cat, amt, every in cats:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=330):
        co[f"A{r}"] = d; co[f"B{r}"] = cat; co[f"D{r}"] = round(amt * random.uniform(0.7, 1.3), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3001): co[f"A{rr}"].number_format = "dd mmm yy"; co[f"D{rr}"].number_format = M
dv(co, '"Fuel,Resin & filters,Equipment,Insurance,Van costs,Phone & software,Advertising,Other"', "B4:B3000")
se = wb.create_sheet("Settings"); title(se, "Settings", "Your goals and the names of your rounds.")
inputs(se, [("Monthly income goal", 2500, M), ("Grace days before overdue", 5, "0"), ("Tax to set aside", 0.2, "0%")], start=4)
se.column_dimensions["A"].width = 30; se["D3"] = "Rounds / areas"; se["D3"].font = Font(bold=True); se.column_dimensions["D"].width = 18
for i, a in enumerate(areas): se[f"D{4 + i}"] = a
db = wb.create_sheet("Dashboard", 0); title(db, "Window Cleaning Dashboard", "Pick a year. Income counts money received; work done counts cleans at their price.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YC = 'Cleans!$A$4:$A$20000,">="&DATE($B$3,1,1),Cleans!$A$4:$A$20000,"<"&DATE($B$3+1,1,1)'; YP = 'Cleans!$H$4:$H$20000,">="&DATE($B$3,1,1),Cleans!$H$4:$H$20000,"<"&DATE($B$3+1,1,1)'
YK = 'Costs!$A$4:$A$3000,">="&DATE($B$3,1,1),Costs!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Active customers", '=COUNTA(Customers!A4:A503)', "0"), ("Cleans done", f'=COUNTIFS({YC},Cleans!$D$4:$D$20000,"Cleaned")', "0"), ("Money received", f"=SUMIFS(Cleans!$G$4:$G$20000,{YP})", M),
          ("Costs", f"=SUMIFS(Costs!$D$4:$D$3000,{YK})", M), ("Profit", "=B7-B8", M), ("Tax to set aside", "=MAX(B9,0)*Settings!B6", M), ("Average price per clean", f'=IFERROR(SUMIFS(Cleans!$E$4:$E$20000,{YC},Cleans!$D$4:$D$20000,"Cleaned")/B6,0)', M),
          ("Owed by customers", "=SUM(Cleans!I4:I20000)", M), ("Customers owing", '=COUNTIF(Customers!L4:L503,">0")', "0"), ("Due this week", '=COUNTIF(Customers!I4:I503,"Due this week")', "0"),
          ("Overdue", '=COUNTIF(Customers!I4:I503,"Overdue")', "0"), ("Round value per month", "=SUM(Customers!M4:M503)", M), ("Missed visits (not in / rain)", f'=COUNTIFS({YC},Cleans!$D$4:$D$20000,"<>Cleaned",Cleans!$B$4:$B$20000,"<>")', "0")], start=5, wa=28, wb_=16)
db["B9"].font = Font(bold=True, size=13, color=C)
db["F20"] = "Round / area"; db["G20"] = "Customers"; db["H20"] = "Received"; db["I20"] = "Monthly value"
for c in "FGHI": db[f"{c}20"].font = Font(bold=True)
for i in range(6):
    rr = 21 + i; db[f"F{rr}"] = f'=IF(Settings!D{4 + i}="","",Settings!D{4 + i})'
    db[f"G{rr}"] = f'=IF(F{rr}="","",COUNTIF(Customers!$C$4:$C$503,F{rr}))'; db[f"H{rr}"] = f'=IF(F{rr}="","",SUMIFS(Cleans!$G$4:$G$20000,Cleans!$C$4:$C$20000,F{rr},{YP}))'
    db[f"I{rr}"] = f'=IF(F{rr}="","",SUMIFS(Customers!$M$4:$M$503,Customers!$C$4:$C$503,F{rr}))'; db[f"H{rr}"].number_format = M; db[f"I{rr}"].number_format = M
months_table(db, 20, [("Received", M, "SUMIFS(Cleans!$G$4:$G$20000,Cleans!$H$4:$H$20000,\">=\"&{m1},Cleans!$H$4:$H$20000,\"<\"&{m2})"), ("Costs", M, "SUMIFS(Costs!$D$4:$D$3000,Costs!$A$4:$A$3000,\">=\"&{m1},Costs!$A$4:$A$3000,\"<\"&{m2})"), ("Goal", M, "Settings!$B$4")])
db.column_dimensions["F"].width = 16; db.column_dimensions["I"].width = 14
bc = BarChart(); bc.title = "Money received by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "K3")
pc = PieChart(); pc.title = "Round value by area"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=9, min_row=20, max_row=24), titles_from_data=True); pc.set_categories(Reference(db, min_col=6, min_row=21, max_row=24)); db.add_chart(pc, "K18")
howto(wb, C, ["1. Settings: name your rounds or areas, set a monthly goal, how many days late counts as overdue, and how much tax to put aside.",
              "2. Customers: name, address, area, how often (weeks) and price. Last clean, next due, status, cleans and money this year, what they owe and what they're worth per month fill in.",
              "3. Cleans: one row per visit with the result (cleaned, not in, rained off). Price fills in from the customer; add extras. Enter the amount paid and date when they pay; anything unpaid shows as owed.",
              "4. Costs: fuel, resin, equipment, insurance, van and advertising.",
              "5. Dashboard: customers, cleans, money received, costs, profit, tax, average price, money owed, who's due this week, overdue, round value and missed visits, plus area and monthly breakdowns with charts. Sort Customers by Next due to plan your week. Delete the sample data first."])
wb.save(OUT / "Window-Cleaning-Round-Tracker.xlsx")

# 2. Smallholding livestock tracker
C = "5C940D"; title, header = kit(C); wb = Workbook(); an = wb.active; an.title = "Animals"
title(an, "Animals", "One row per animal. Latest weight, last treatment and next treatment due fill in. Red = treatment overdue, yellow = still in a meat withdrawal period.")
header(an, ["Tag / ID", "Name", "Species", "Breed", "Sex", "Born", "Age (months)", "Dam (mother)", "Status", "Latest weight (kg)", "Weighed on", "Last treatment", "Next treatment due", "Withdrawal ends", "Notes"],
       [10, 12, 9, 14, 8, 11, 9, 11, 9, 10, 11, 12, 12, 12, 20])
GEST = [("Goat", 150), ("Sheep", 147), ("Pig", 115), ("Cattle", 283), ("Alpaca", 345)]
herd = [("G01", "Daisy", "Goat", "Anglo-Nubian", "F", 1400), ("G02", "Bramble", "Goat", "Anglo-Nubian", "F", 1100), ("G03", "Hazel", "Goat", "Toggenburg", "F", 900), ("G04", "Pepper", "Goat", "Toggenburg", "F", 700),
        ("G05", "Jasper", "Goat", "Anglo-Nubian", "M", 1000), ("S01", "Mabel", "Sheep", "Jacob", "F", 1500), ("S02", "Clover", "Sheep", "Jacob", "F", 1200), ("S03", "Willow", "Sheep", "Shetland", "F", 1000),
        ("S04", "Fern", "Sheep", "Shetland", "F", 800), ("S05", "Bluebell", "Sheep", "Jacob", "F", 650), ("S06", "Rufus", "Sheep", "Jacob", "M", 900), ("P01", "Truffle", "Pig", "Oxford Sandy & Black", "F", 800)]
r = 4
for t, n, sp, br, sx, age in herd:
    an[f"A{r}"], an[f"B{r}"], an[f"C{r}"], an[f"D{r}"], an[f"E{r}"], an[f"F{r}"], an[f"I{r}"] = t, n, sp, br, sx, today - dt.timedelta(days=age), "Active"; r += 1
br_rows = [("G01", "Jasper", 260, 2, 2), ("G02", "Jasper", 255, 2, 1), ("G03", "Jasper", 250, 1, 1), ("S01", "Rufus", 300, 2, 2), ("S02", "Rufus", 296, 2, 2), ("S03", "Hired ram", 292, 1, 1),
          ("S04", "Hired ram", 290, 2, 1), ("P01", "AI", 210, 9, 8), ("G04", "Jasper", 60, None, None), ("S05", "Rufus", 120, None, None)]
kids = []
for dam, sire, ago, born, live in br_rows:
    if born:
        sp = [h for h in herd if h[0] == dam][0][2]; g = dict(GEST)[sp]; bd = today - dt.timedelta(days=ago) + dt.timedelta(days=g)
        for k in range(live):
            tag = f"{dam[0]}{len(kids) + 20:02d}"; kids.append(tag); sold = sp == "Pig" or (k == 1 and sp == "Sheep")
            an[f"A{r}"], an[f"C{r}"], an[f"D{r}"], an[f"E{r}"], an[f"F{r}"], an[f"H{r}"], an[f"I{r}"] = tag, sp, [h for h in herd if h[0] == dam][0][3], random.choice(["F", "M"]), bd, dam, "Sold" if sold and (today - bd).days > 120 else "Active"
            r += 1
for rr in range(4, 504):
    an[f"F{rr}"].number_format = "dd mmm yy"
    an[f"G{rr}"] = f'=IF(OR(A{rr}="",F{rr}=""),"",DATEDIF(F{rr},TODAY(),"m"))'
    an[f"K{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Weights!$A$4:$A$10000,Weights!$B$4:$B$10000,A{rr})),"None"))'
    an[f"J{rr}"] = f'=IF(OR(A{rr}="",K{rr}="None"),"",IFERROR(AVERAGEIFS(Weights!$C$4:$C$10000,Weights!$B$4:$B$10000,A{rr},Weights!$A$4:$A$10000,K{rr}),""))'
    an[f"L{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Health!$A$4:$A$10000,Health!$B$4:$B$10000,A{rr})),"None"))'
    an[f"M{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MINIFS(Health!$J$4:$J$10000,Health!$B$4:$B$10000,A{rr},Health!$M$4:$M$10000,"Yes")),"None"))'
    an[f"N{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Health!$H$4:$H$10000,Health!$B$4:$B$10000,A{rr},Health!$H$4:$H$10000,">="&TODAY())),"Clear"))'
    for x in "KLMN": an[f"{x}{rr}"].number_format = "dd mmm yy"
    an[f"J{rr}"].number_format = "0.0"
dv(an, "=Settings!$D$4:$D$12", "C4:C503"); dv(an, '"F,M,Castrated"', "E4:E503"); dv(an, '"Active,Sold,Died,Slaughtered"', "I4:I503")
an.conditional_formatting.add("M4:M503", FormulaRule(formula=['AND(ISNUMBER($M4),$M4<TODAY(),$I4="Active")'], fill=PatternFill("solid", fgColor="FFC9C9")))
an.conditional_formatting.add("N4:N503", FormulaRule(formula=['ISNUMBER($N4)'], fill=PatternFill("solid", fgColor="FFF3BF")))
an.freeze_panes = "C4"
he = wb.create_sheet("Health", 1); title(he, "Health & treatments", "Worming, vaccines, foot trims, vet visits. Withdrawal end and next due date fill in.")
header(he, ["Date", "Tag / ID", "Treatment", "Product", "Dose", "Given by", "Meat withdrawal (days)", "Withdrawal ends", "Repeat every (days)", "Next due", "Cost", "Notes", "Latest of its kind"], [11, 10, 14, 16, 8, 10, 11, 12, 10, 11, 9, 20, 10])
tr = [("Worming", "Drench (white)", "8 ml", 28, 120, 3.5), ("Vaccination", "Clostridial vaccine", "2 ml", 0, 365, 2.8), ("Foot trim", "", "", 0, 60, 0), ("Vet visit", "Check-up", "", 0, 0, 45)]
r = 4
for h in herd:
    for t, prod, dose, wd, rep, cost in tr:
        if t == "Vet visit" and random.random() < 0.7: continue
        sp = h[2]; d = today - dt.timedelta(days=random.randint(5, rep or 200) + (25 if h[0] in ("G02", "S03") and t == "Foot trim" else 0))
        if t == "Foot trim" and sp == "Pig": continue
        he[f"A{r}"], he[f"B{r}"], he[f"C{r}"], he[f"D{r}"], he[f"E{r}"], he[f"F{r}"], he[f"G{r}"], he[f"I{r}"], he[f"K{r}"] = d, h[0], t, prod, dose, "Me" if t != "Vet visit" else "Vet", wd, rep or None, cost or None
        r += 1
        if rep and rep < 200:
            he[f"A{r}"], he[f"B{r}"], he[f"C{r}"], he[f"D{r}"], he[f"E{r}"], he[f"F{r}"], he[f"G{r}"], he[f"I{r}"], he[f"K{r}"] = d - dt.timedelta(days=rep), h[0], t, prod, dose, "Me", wd, rep, cost or None; r += 1
for rr in range(4, 10001):
    for x in "AHJ": he[f"{x}{rr}"].number_format = "dd mmm yy"
    he[f"H{rr}"] = f'=IF(OR(A{rr}="",N(G{rr})=0),"",A{rr}+G{rr})'; he[f"J{rr}"] = f'=IF(OR(A{rr}="",N(I{rr})=0),"",A{rr}+I{rr})'; he[f"K{rr}"].number_format = M
    he[f"M{rr}"] = f'=IF(B{rr}="","",IF(COUNTIFS($B$4:$B$10000,B{rr},$C$4:$C$10000,C{rr},$A$4:$A$10000,">"&A{rr})=0,"Yes","No"))'
dv(he, "=Animals!$A$4:$A$503", "B4:B10000"); dv(he, '"Worming,Vaccination,Foot trim,Vet visit,Fly treatment,Mineral bolus,Hoof care,Castration,Disbudding,Other"', "C4:C10000")
he.freeze_panes = "C4"
bd_ = wb.create_sheet("Breeding", 2); title(bd_, "Breeding", "Due date fills in from the species gestation on Settings. Due in the next 21 days turns orange.")
header(bd_, ["Dam", "Species", "Sire", "Served / tupped", "Due date", "Days to go", "Born on", "Born", "Born alive", "Survival", "Notes"], [10, 9, 12, 12, 11, 9, 11, 8, 9, 9, 20])
for i, (dam, sire, ago, born, live) in enumerate(br_rows):
    rr = 4 + i; sp = [h for h in herd if h[0] == dam][0][2]; bd_[f"A{rr}"] = dam; bd_[f"C{rr}"] = sire; bd_[f"D{rr}"] = today - dt.timedelta(days=ago)
    if born: bd_[f"G{rr}"] = today - dt.timedelta(days=ago) + dt.timedelta(days=dict(GEST)[sp] + random.choice([-2, 0, 1, 3])); bd_[f"H{rr}"] = born; bd_[f"I{rr}"] = live
for rr in range(4, 1004):
    for x in "DEG": bd_[f"{x}{rr}"].number_format = "dd mmm yy"
    bd_[f"B{rr}"] = f'=IF(A{rr}="","",IFERROR(VLOOKUP(A{rr},Animals!$A$4:$C$503,3,FALSE),""))'
    bd_[f"E{rr}"] = f'=IF(OR(D{rr}="",B{rr}=""),"",D{rr}+IFERROR(VLOOKUP(B{rr},Settings!$D$4:$E$12,2,FALSE),150))'
    bd_[f"F{rr}"] = f'=IF(OR(E{rr}="",G{rr}<>""),"",E{rr}-TODAY())'
    bd_[f"J{rr}"] = f'=IF(N(H{rr})=0,"",N(I{rr})/H{rr})'; bd_[f"J{rr}"].number_format = "0%"
dv(bd_, "=Animals!$A$4:$A$503", "A4:A1003")
bd_.conditional_formatting.add("F4:F1003", FormulaRule(formula=['AND(ISNUMBER($F4),$F4<=21)'], fill=PatternFill("solid", fgColor="FFD8A8")))
we = wb.create_sheet("Weights", 3); title(we, "Weights", "Weigh or weigh-tape regularly. Gain per day shows growth.")
header(we, ["Date", "Tag / ID", "Weight (kg)", "Previous", "Gain per day (kg)"], [11, 10, 11, 10, 13])
r = 4
rows = []
for tag in [h[0] for h in herd] + kids:
    born_ = None
    for x in range(4, 504):
        if an[f"A{x}"].value == tag: born_ = an[f"F{x}"].value; sp = an[f"C{x}"].value; st_ = an[f"I{x}"].value
    adult = {"Goat": 60, "Sheep": 50, "Pig": 180}[sp]
    for k in range(6):
        d = today - dt.timedelta(days=30 * k + random.randint(0, 5)); ad = (d - born_).days
        if ad < 2 or (st_ == "Sold" and ad > 120): continue
        wt = adult * min(1, 0.06 + ad / ({"Goat": 540, "Sheep": 420, "Pig": 600}[sp])) * random.uniform(0.93, 1.07)
        rows.append((d, tag, round(wt, 1)))
rows.sort()
for d, t, w in rows: we[f"A{r}"], we[f"B{r}"], we[f"C{r}"] = d, t, w; r += 1
for rr in range(4, 10001):
    we[f"A{rr}"].number_format = "dd mmm yy"
    we[f"D{rr}"] = f'=IF(B{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS($A$4:$A$10000,$B$4:$B$10000,B{rr},$A$4:$A$10000,"<"&A{rr})),""))'; we[f"D{rr}"].number_format = "dd mmm yy"
    we[f"E{rr}"] = f'=IF(D{rr}="","",(C{rr}-AVERAGEIFS($C$4:$C$10000,$B$4:$B$10000,B{rr},$A$4:$A$10000,D{rr}))/(A{rr}-D{rr}))'; we[f"E{rr}"].number_format = "0.000"
dv(we, "=Animals!$A$4:$A$503", "B4:B10000")
mo = wb.create_sheet("Money", 4); title(mo, "Money", "Feed, bedding, vet bills and sales of animals, meat, milk, wool or eggs.")
header(mo, ["Date", "In / Out", "Category", "Species", "What", "Amount"], [11, 9, 16, 10, 26, 11])
r = 4
for cat, sp, amt, every in [("Feed", "Goat", 38, 21), ("Feed", "Sheep", 30, 30), ("Feed", "Pig", 25, 21), ("Hay & bedding", "", 120, 45), ("Vet & medicine", "", 60, 75), ("Fencing & equipment", "", 85, 80)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=330):
        mo[f"A{r}"], mo[f"B{r}"], mo[f"C{r}"], mo[f"D{r}"], mo[f"F{r}"] = d, "Out", cat, sp or None, round(amt * random.uniform(0.8, 1.2), 2); r += 1; d -= dt.timedelta(days=every)
for cat, sp, amt, every in [("Milk & dairy", "Goat", 35, 14), ("Wool & fleece", "Sheep", 18, 365), ("Sale of animal", "Sheep", 140, 120), ("Meat", "Pig", 420, 160), ("Sale of animal", "Goat", 180, 200)]:
    d = today - dt.timedelta(days=random.randint(0, min(every, 100)))
    while d > today - dt.timedelta(days=330):
        mo[f"A{r}"], mo[f"B{r}"], mo[f"C{r}"], mo[f"D{r}"], mo[f"F{r}"] = d, "In", cat, sp, round(amt * random.uniform(0.8, 1.2), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 5001): mo[f"A{rr}"].number_format = "dd mmm yy"; mo[f"F{rr}"].number_format = M
dv(mo, '"In,Out"', "B4:B5000"); dv(mo, '"Feed,Hay & bedding,Vet & medicine,Fencing & equipment,Slaughter & butchery,Sale of animal,Meat,Milk & dairy,Wool & fleece,Eggs,Other"', "C4:C5000"); dv(mo, "=Settings!$D$4:$D$12", "D4:D5000")
se = wb.create_sheet("Settings"); title(se, "Settings", "Gestation days by species (add your own).")
se["D3"] = "Species"; se["E3"] = "Gestation (days)"
for c in ("D3", "E3"): se[c].font = Font(bold=True)
for i, (a, b) in enumerate(GEST): se[f"D{4 + i}"] = a; se[f"E{4 + i}"] = b; se[f"E{4 + i}"].fill = PatternFill("solid", fgColor="DBE4FF")
se.column_dimensions["D"].width = 14; se.column_dimensions["E"].width = 16
inputs(se, [("Treatments due within (days)", 14, "0")], start=4); se.column_dimensions["A"].width = 30
db = wb.create_sheet("Dashboard", 0); title(db, "Smallholding Dashboard", "Pick a year for money and births. Today's alerts use today's date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YM = 'Money!$A$4:$A$5000,">="&DATE($B$3,1,1),Money!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Active animals", '=COUNTIF(Animals!I4:I503,"Active")', "0"), ("Born this year", '=SUMIFS(Breeding!H4:H1003,Breeding!G4:G1003,">="&DATE($B$3,1,1),Breeding!G4:G1003,"<"&DATE($B$3+1,1,1))', "0"),
          ("Survival at birth", '=IFERROR(SUMIFS(Breeding!I4:I1003,Breeding!G4:G1003,">="&DATE($B$3,1,1),Breeding!G4:G1003,"<"&DATE($B$3+1,1,1))/B6,0)', "0%"),
          ("Due to give birth (next 30 days)", '=COUNTIFS(Breeding!F4:F1003,">=0",Breeding!F4:F1003,"<=30")', "0"), ("Next birth due", '=IFERROR(1/(1/_xlfn.MINIFS(Breeding!E4:E1003,Breeding!G4:G1003,"",Breeding!E4:E1003,">="&TODAY()-7)),"None")', "dd mmm yyyy"),
          ("Treatments overdue", '=COUNTIFS(Animals!M4:M503,"<"&TODAY(),Animals!I4:I503,"Active")', "0"), ("Treatments due soon", '=COUNTIFS(Animals!M4:M503,">="&TODAY(),Animals!M4:M503,"<="&TODAY()+Settings!B4,Animals!I4:I503,"Active")', "0"),
          ("Animals in meat withdrawal", '=COUNT(Animals!N4:N503)', "0"), ("Money in", f'=SUMIFS(Money!$F$4:$F$5000,{YM},Money!$B$4:$B$5000,"In")', M), ("Money out", f'=SUMIFS(Money!$F$4:$F$5000,{YM},Money!$B$4:$B$5000,"Out")', M),
          ("Profit / loss", "=B13-B14", M), ("Cost per active animal", "=IFERROR(B14/B5,0)", M)], start=5, wa=30, wb_=16)
db["B15"].font = Font(bold=True, size=13, color=C)
db["D19"] = "Species"; db["E19"] = "Active"; db["F19"] = "Money in"; db["G19"] = "Money out"
for c in "DEFG": db[f"{c}19"].font = Font(bold=True)
for i in range(5):
    rr = 20 + i; db[f"D{rr}"] = f'=IF(Settings!D{4 + i}="","",Settings!D{4 + i})'; db[f"E{rr}"] = f'=IF(D{rr}="","",COUNTIFS(Animals!$C$4:$C$503,D{rr},Animals!$I$4:$I$503,"Active"))'
    db[f"F{rr}"] = f'=IF(D{rr}="","",SUMIFS(Money!$F$4:$F$5000,Money!$D$4:$D$5000,D{rr},Money!$B$4:$B$5000,"In",{YM}))'; db[f"G{rr}"] = f'=IF(D{rr}="","",SUMIFS(Money!$F$4:$F$5000,Money!$D$4:$D$5000,D{rr},Money!$B$4:$B$5000,"Out",{YM}))'
    db[f"F{rr}"].number_format = M; db[f"G{rr}"].number_format = M
months_table(db, 19, [("Money in", M, "SUMIFS(Money!$F$4:$F$5000,Money!$A$4:$A$5000,\">=\"&{m1},Money!$A$4:$A$5000,\"<\"&{m2},Money!$B$4:$B$5000,\"In\")"), ("Money out", M, "SUMIFS(Money!$F$4:$F$5000,Money!$A$4:$A$5000,\">=\"&{m1},Money!$A$4:$A$5000,\"<\"&{m2},Money!$B$4:$B$5000,\"Out\")")])
db.column_dimensions["D"].width = 14
bc = BarChart(); bc.title = "Money in and out by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=19, max_row=31), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(bc, "I3")
pc = PieChart(); pc.title = "Active animals by species"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=19, max_row=24), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=20, max_row=24)); db.add_chart(pc, "I18")
howto(wb, C, ["1. Animals: tag, name, species, breed, sex, birth date, mother and status. Age, latest weight, last and next treatment and any meat withdrawal end date fill in.",
              "2. Health: every worming, vaccine, foot trim and vet visit with product, dose, withdrawal days and how often to repeat. Withdrawal end and next due fill in. Always follow the product label and your vet's advice.",
              "3. Breeding: dam, sire and service date. The due date fills in from the species gestation on Settings; add the birth date, number born and born alive.",
              "4. Weights: weigh or weigh-tape regularly; gain per day fills in. Money: feed, bedding, vet bills and income from animals, meat, milk, wool and eggs.",
              "5. Dashboard: active animals, births, survival, upcoming births, treatments overdue or due soon, animals in withdrawal, money in and out, profit and cost per animal, by species and month with charts. Delete the sample data first."])
wb.save(OUT / "Smallholding-Livestock-Tracker.xlsx")

# 3. Phone repair shop tracker
C = "0B7285"; title, header = kit(C); wb = Workbook(); rp = wb.active; rp.title = "Repairs"
title(rp, "Repairs", "One row per job ticket. Parts cost fills in from Parts. Orange = ready but not collected for 7+ days; red = waiting for parts 5+ days.")
header(rp, ["Ticket", "Booked in", "Customer", "Phone no.", "Brand", "Model", "Fault", "Part used", "Parts cost", "Quote", "Status", "Ready on", "Collected", "Paid", "Payment", "Profit", "Days in shop", "Warranty until", "Notes"],
       [8, 11, 15, 12, 9, 14, 13, 18, 9, 9, 12, 11, 11, 9, 10, 9, 9, 11, 18])
parts = [("iPhone 13 screen", "Apple", "iPhone 13", "Screen", 48, 129), ("iPhone 12 screen", "Apple", "iPhone 12", "Screen", 42, 119), ("iPhone 11 battery", "Apple", "iPhone 11", "Battery", 14, 59), ("iPhone 13 battery", "Apple", "iPhone 13", "Battery", 18, 69),
         ("iPhone 12 charging port", "Apple", "iPhone 12", "Charging port", 11, 59), ("iPhone 14 back glass", "Apple", "iPhone 14", "Back glass", 22, 89), ("Galaxy S22 screen", "Samsung", "Galaxy S22", "Screen", 95, 179),
         ("Galaxy A53 screen", "Samsung", "Galaxy A53", "Screen", 38, 99), ("Galaxy A53 battery", "Samsung", "Galaxy A53", "Battery", 15, 55), ("Galaxy S21 charging port", "Samsung", "Galaxy S21", "Charging port", 12, 59),
         ("Pixel 7 screen", "Google", "Pixel 7", "Screen", 70, 149), ("Pixel 6a battery", "Google", "Pixel 6a", "Battery", 16, 59), ("Rear camera module (generic)", "Other", "Various", "Camera", 25, 79)]
r = 4; t = 1001
names = ["A. Novak", "B. Ali", "C. Duarte", "D. Fischer", "E. Rossi", "F. Okafor", "G. Byrne", "H. Larsen", "I. Haddad", "J. Kim", "K. Silva", "L. Moreau", "M. Popescu", "N. Ortiz", "O. Weber", "P. Costa"]
for d0 in range(300, -1, -1):
    for _ in range(random.choice([0, 1, 1, 2, 2, 3])):
        d = today - dt.timedelta(days=d0)
        if random.random() < 0.08:
            pt = None; fault = random.choice(["Water damage", "Software"]); brand, model = random.choice([("Apple", "iPhone 12"), ("Samsung", "Galaxy A53"), ("Apple", "iPhone 11")]); q = 49 if fault == "Software" else 69
        else:
            pt = random.choices(parts, [6, 5, 4, 3, 3, 2, 2, 3, 2, 2, 2, 2, 1])[0]; fault = pt[3]; brand, model = pt[1], pt[2] if pt[2] != "Various" else "Galaxy S21"; q = pt[5]
        rp[f"A{r}"], rp[f"B{r}"], rp[f"C{r}"], rp[f"D{r}"], rp[f"E{r}"], rp[f"F{r}"], rp[f"G{r}"], rp[f"J{r}"] = t, d, random.choice(names), f"07{random.randint(100, 999)} {random.randint(100000, 999999)}", brand, model, fault, q
        if pt: rp[f"H{r}"] = pt[0]
        turn = random.choice([0, 0, 1, 1, 2, 3, 6]); ready = d + dt.timedelta(days=turn)
        if ready > today: rp[f"K{r}"] = random.choice(["In repair", "Waiting parts"])
        elif fault == "Water damage" and random.random() < 0.4:
            rp[f"K{r}"] = "Unrepairable"; rp[f"L{r}"] = ready; rp[f"H{r}"] = None
            if (today - ready).days > 3: rp[f"M{r}"] = ready + dt.timedelta(days=1); rp[f"N{r}"] = 15
        else:
            rp[f"L{r}"] = ready; coll = ready + dt.timedelta(days=random.choice([0, 0, 1, 2, 4, 12]))
            if coll <= today: rp[f"K{r}"] = "Collected"; rp[f"M{r}"] = coll; rp[f"N{r}"] = q; rp[f"O{r}"] = random.choice(["Card", "Card", "Cash", "Bank transfer"])
            else: rp[f"K{r}"] = "Ready"
        r += 1; t += 1
for rr in range(4, 10001):
    for x in "BLMR": rp[f"{x}{rr}"].number_format = "dd mmm yy"
    rp[f"I{rr}"] = f'=IF(H{rr}="","",IFERROR(VLOOKUP(H{rr},Parts!$A$4:$E$500,5,FALSE),0))'
    rp[f"P{rr}"] = f'=IF(N{rr}="","",N(N{rr})-N(I{rr}))'
    rp[f"Q{rr}"] = f'=IF(B{rr}="","",IF(M{rr}<>"",M{rr},TODAY())-B{rr})'
    rp[f"R{rr}"] = f'=IF(OR(M{rr}="",K{rr}<>"Collected"),"",M{rr}+Settings!$B$4)'
    for x in "IJNP": rp[f"{x}{rr}"].number_format = M
dv(rp, '"Apple,Samsung,Google,Motorola,Xiaomi,OnePlus,Huawei,Other"', "E4:E10000"); dv(rp, "=Settings!$D$4:$D$20", "G4:G10000"); dv(rp, "=Parts!$A$4:$A$500", "H4:H10000")
dv(rp, '"Booked in,Waiting parts,In repair,Ready,Collected,Unrepairable,Cancelled,Warranty return"', "K4:K10000"); dv(rp, '"Card,Cash,Bank transfer,Other"', "O4:O10000")
rp.conditional_formatting.add("K4:K10000", FormulaRule(formula=['AND($K4="Ready",$L4<>"",TODAY()-$L4>=7)'], fill=PatternFill("solid", fgColor="FFD8A8")))
rp.conditional_formatting.add("K4:K10000", FormulaRule(formula=['AND($K4="Waiting parts",TODAY()-$B4>=5)'], fill=PatternFill("solid", fgColor="FFC9C9")))
rp.conditional_formatting.add("K4:K10000", CellIsRule(operator="equal", formula=['"Ready"'], fill=PatternFill("solid", fgColor="D3F9D8")))
rp.freeze_panes = "C4"
pa = wb.create_sheet("Parts", 1); title(pa, "Parts stock", "Parts you buy in. Used and in stock fill in from Repairs. Red = at or below the reorder level.")
header(pa, ["Part", "Brand", "Fits model", "Fault it fixes", "Cost each", "Usual price to customer", "Bought (qty)", "Used", "In stock", "Reorder at", "Margin", "Supplier", "Reorder?"], [26, 9, 12, 13, 9, 11, 9, 8, 9, 9, 9, 14, 10])
for i, p in enumerate(parts):
    rr = 4 + i
    for j, v in enumerate(p): pa.cell(rr, 1 + j, v)
    pa[f"G{rr}"] = random.choice([20, 25, 30, 40]) if p[3] in ("Screen", "Battery") else random.choice([10, 15]); pa[f"J{rr}"] = 3; pa[f"L{rr}"] = random.choice(["PartsHub", "MobileSpares", "Direct import"])
for rr in range(4, 501):
    pa[f"H{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Repairs!$H$4:$H$10000,A{rr},Repairs!$K$4:$K$10000,"<>Cancelled"))'
    pa[f"I{rr}"] = f'=IF(A{rr}="","",N(G{rr})-N(H{rr}))'
    pa[f"K{rr}"] = f'=IF(OR(A{rr}="",N(F{rr})=0),"",(F{rr}-E{rr})/F{rr})'; pa[f"K{rr}"].number_format = "0%"
    pa[f"M{rr}"] = f'=IF(A{rr}="","",IF(N(I{rr})<=N(J{rr}),"Reorder",""))'
    for x in "EF": pa[f"{x}{rr}"].number_format = M
pa.conditional_formatting.add("I4:I500", FormulaRule(formula=['AND($A4<>"",$I4<=$J4)'], fill=PatternFill("solid", fgColor="FFC9C9")))
# make sure sample stock covers usage: bump bought to used + some spare
for rr in range(4, 4 + len(parts)):
    used = sum(1 for x in range(4, r) if rp[f"H{x}"].value == pa[f"A{rr}"].value)
    pa[f"G{rr}"] = used + random.choice([1, 2, 4, 6, 8])
ex = wb.create_sheet("Expenses", 2); title(ex, "Shop expenses", "Rent, tools, software, card fees and anything else (parts go on the Parts tab).")
header(ex, ["Date", "Category", "What", "Amount"], [11, 18, 26, 11]); r2 = 4
for cat, amt, every in [("Rent", 850, 30), ("Utilities", 120, 30), ("Card fees", 60, 30), ("Tools & equipment", 75, 60), ("Software & phone", 35, 30), ("Advertising", 80, 45)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=300):
        ex[f"A{r2}"], ex[f"B{r2}"], ex[f"D{r2}"] = d, cat, round(amt * random.uniform(0.85, 1.15), 2); r2 += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
dv(ex, '"Rent,Utilities,Card fees,Tools & equipment,Software & phone,Advertising,Insurance,Other"', "B4:B3000")
se = wb.create_sheet("Settings"); title(se, "Settings", "Warranty length and the list of fault types.")
inputs(se, [("Warranty on repairs (days)", 90, "0"), ("Monthly profit goal", 3000, M)], start=4); se.column_dimensions["A"].width = 28
se["D3"] = "Fault types"; se["D3"].font = Font(bold=True); se.column_dimensions["D"].width = 16
FAULTS = ["Screen", "Battery", "Charging port", "Back glass", "Camera", "Water damage", "Software", "Speaker / mic", "Other"]
for i, f_ in enumerate(FAULTS): se[f"D{4 + i}"] = f_
db = wb.create_sheet("Dashboard", 0); title(db, "Repair Shop Dashboard", "Pick a year. Revenue counts collected jobs by collection date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YR = 'Repairs!$M$4:$M$10000,">="&DATE($B$3,1,1),Repairs!$M$4:$M$10000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Repairs collected", f'=COUNTIFS({YR},Repairs!$K$4:$K$10000,"Collected")', "0"), ("Revenue", f'=SUMIFS(Repairs!$N$4:$N$10000,{YR})', M), ("Parts cost", f'=SUMIFS(Repairs!$I$4:$I$10000,{YR},Repairs!$K$4:$K$10000,"Collected")', M),
          ("Gross profit", "=B6-B7", M), ("Shop expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Net profit", "=B8-B9", M), ("Average ticket", "=IFERROR(B6/B5,0)", M),
          ("Average days in shop", f'=IFERROR(AVERAGEIFS(Repairs!$Q$4:$Q$10000,{YR},Repairs!$K$4:$K$10000,"Collected"),0)', "0.0"),
          ("Ready, waiting for collection", '=COUNTIF(Repairs!K4:K10000,"Ready")', "0"), ("Value waiting for collection", '=SUMIFS(Repairs!J4:J10000,Repairs!K4:K10000,"Ready")', M),
          ("In repair / waiting parts", '=COUNTIF(Repairs!K4:K10000,"In repair")+COUNTIF(Repairs!K4:K10000,"Waiting parts")', "0"), ("Parts to reorder", '=COUNTIF(Parts!M4:M500,"Reorder")', "0"),
          ("Most common fault", '=IFERROR(INDEX(D21:D29,MATCH(MAX(E21:E29),E21:E29,0)),"")', "@"), ("Unrepairable rate", f'=IFERROR(COUNTIFS(Repairs!$K$4:$K$10000,"Unrepairable",{YR})/(B5+COUNTIFS(Repairs!$K$4:$K$10000,"Unrepairable",{YR})),0)', "0.0%")], start=5, wa=30, wb_=16)
db["B10"].font = Font(bold=True, size=13, color=C)
db["D20"] = "Fault"; db["E20"] = "Repairs"; db["F20"] = "Revenue"; db["G20"] = "Profit"
for c in "DEFG": db[f"{c}20"].font = Font(bold=True)
for i, f_ in enumerate(FAULTS):
    rr = 21 + i; db[f"D{rr}"] = f'=Settings!D{4 + i}'
    db[f"E{rr}"] = f'=COUNTIFS(Repairs!$G$4:$G$10000,D{rr},{YR},Repairs!$K$4:$K$10000,"Collected")'; db[f"F{rr}"] = f'=SUMIFS(Repairs!$N$4:$N$10000,Repairs!$G$4:$G$10000,D{rr},{YR})'
    db[f"G{rr}"] = f'=SUMIFS(Repairs!$P$4:$P$10000,Repairs!$G$4:$G$10000,D{rr},{YR})'; db[f"F{rr}"].number_format = M; db[f"G{rr}"].number_format = M
months_table(db, 20, [("Revenue", M, "SUMIFS(Repairs!$N$4:$N$10000,Repairs!$M$4:$M$10000,\">=\"&{m1},Repairs!$M$4:$M$10000,\"<\"&{m2})"), ("Gross profit", M, "SUMIFS(Repairs!$P$4:$P$10000,Repairs!$M$4:$M$10000,\">=\"&{m1},Repairs!$M$4:$M$10000,\"<\"&{m2})")])
db.column_dimensions["D"].width = 15
bc = BarChart(); bc.title = "Revenue and gross profit by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "I3")
pc = PieChart(); pc.title = "Repairs by fault"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=20, max_row=29), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=21, max_row=29)); db.add_chart(pc, "I18")
howto(wb, C, ["1. Parts: each part you stock with what it fits, cost, usual price, how many you've bought and when to reorder. Used, in stock and margin fill in.",
              "2. Repairs: one row per ticket. Pick the brand, fault and part used; parts cost fills in. Update the status as the job moves (booked in, waiting parts, in repair, ready, collected). Profit, days in shop and warranty end date fill in.",
              "3. Colours: green = ready; orange = ready but not collected for a week; red = waiting for parts 5+ days. Red stock = reorder.",
              "4. Expenses: rent, utilities, card fees, tools and advertising. Settings: warranty days, monthly goal and your fault types.",
              "5. Dashboard: repairs, revenue, parts cost, gross and net profit, average ticket and turnaround, phones waiting for collection, jobs in progress, parts to reorder, most common fault and unrepairable rate, with charts. Delete the sample data first."])
wb.save(OUT / "Phone-Repair-Shop-Tracker.xlsx")

# 4. Martial arts club tracker
C = "C92A2A"; title, header = kit(C); wb = Workbook(); stu = wb.active; stu.title = "Students"
title(stu, "Students", "One row per student. Current belt, classes since last grading and 'Ready to grade' fill in from Attendance, Gradings and the Belts tab.")
header(stu, ["Student", "Born", "Age", "Group", "Parent / guardian", "Phone", "Joined", "Status", "Monthly fee", "Current belt", "Last graded", "Classes since grading", "Next belt", "Classes needed", "Ready to grade?",
             "Licence expires", "Last attended", "Paid this year", "Fees due this year", "Balance", "Medical notes"],
       [16, 11, 6, 9, 15, 12, 11, 9, 9, 12, 11, 10, 12, 9, 10, 11, 11, 10, 10, 9, 18])
BELTS = [("White", 1, 0, 0), ("Yellow", 2, 24, 3), ("Orange", 3, 30, 3), ("Green", 4, 36, 4), ("Blue", 5, 40, 4), ("Purple", 6, 48, 5), ("Brown", 7, 60, 6), ("Black", 8, 100, 12)]
kids_n = ["Leo", "Amira", "Noah", "Zoe", "Ethan", "Maya", "Kai", "Isla", "Arjun", "Lily", "Finn", "Ava", "Omar", "Ruby", "Theo", "Hana"]
adults_n = ["Sam Turner", "Jess Clarke", "Raj Mehta", "Tom Reilly", "Nina Kowal", "Ben Hart", "Chloe Ng", "Dan Price", "Ella Ford", "Marco Ricci", "Aisha Bello", "Owen Lee", "Grace Doyle", "Luis Vega"]
studs = []
for n in kids_n: studs.append((n + " " + random.choice(["Green", "Shah", "Brown", "Ali", "Smith", "Wong", "Evans", "Park"]), "Kids", random.randint(6, 12)))
for n in adults_n: studs.append((n, "Adults", random.randint(17, 48)))
for i, (n, g, age) in enumerate(studs):
    rr = 4 + i; joined = today - dt.timedelta(days=random.randint(60, 1100))
    stu[f"A{rr}"], stu[f"B{rr}"], stu[f"D{rr}"], stu[f"G{rr}"], stu[f"H{rr}"], stu[f"I{rr}"] = n, today - dt.timedelta(days=age * 365 + random.randint(0, 300)), g, joined, "Active" if random.random() > 0.1 else "Paused", 35 if g == "Kids" else 45
    if g == "Kids": stu[f"E{rr}"] = random.choice(["Mum", "Dad"]) + " " + n.split()[-1]
    stu[f"F{rr}"] = f"07{random.randint(100, 999)} {random.randint(100000, 999999)}"; stu[f"P{rr}"] = joined + dt.timedelta(days=365 * ((today - joined).days // 365 + 1) - random.choice([0, 0, 20, 330]))
    if random.random() < 0.15: stu[f"U{rr}"] = random.choice(["Asthma: inhaler in bag", "Glasses", "Previous knee injury"])
for rr in range(4, 304):
    stu[f"C{rr}"] = f'=IF(B{rr}="","",DATEDIF(B{rr},TODAY(),"y"))'
    stu[f"K{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Gradings!$A$4:$A$5000,Gradings!$B$4:$B$5000,A{rr},Gradings!$E$4:$E$5000,"Pass")),G{rr}))'
    stu[f"J{rr}"] = f'=IF(A{rr}="","",INDEX(Belts!$A$4:$A$20,MATCH(MAX(1,_xlfn.MAXIFS(Gradings!$D$4:$D$5000,Gradings!$B$4:$B$5000,A{rr},Gradings!$E$4:$E$5000,"Pass")),Belts!$B$4:$B$20,0)))'
    stu[f"L{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Attendance!$C$4:$C$30000,A{rr},Attendance!$A$4:$A$30000,">"&K{rr}))'
    stu[f"M{rr}"] = f'=IF(A{rr}="","",IFERROR(INDEX(Belts!$A$4:$A$20,MATCH(VLOOKUP(J{rr},Belts!$A$4:$B$20,2,FALSE)+1,Belts!$B$4:$B$20,0)),"Top belt"))'
    stu[f"N{rr}"] = f'=IF(OR(A{rr}="",M{rr}="Top belt"),"",VLOOKUP(M{rr},Belts!$A$4:$D$20,3,FALSE))'
    stu[f"O{rr}"] = f'=IF(OR(A{rr}="",N{rr}=""),"",IF(AND(L{rr}>=N{rr},DATEDIF(K{rr},TODAY(),"m")>=VLOOKUP(M{rr},Belts!$A$4:$D$20,4,FALSE)),"Ready","Not yet"))'
    stu[f"Q{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Attendance!$A$4:$A$30000,Attendance!$C$4:$C$30000,A{rr})),"Never"))'
    stu[f"R{rr}"] = f'=IF(A{rr}="","",SUMIFS(Payments!$D$4:$D$10000,Payments!$B$4:$B$10000,A{rr},Payments!$C$4:$C$10000,"Membership",Payments!$A$4:$A$10000,">="&DATE(YEAR(TODAY()),1,1)))'
    stu[f"S{rr}"] = f'=IF(OR(A{rr}="",H{rr}<>"Active"),"",N(I{rr})*(MONTH(TODAY())-MONTH(MAX(G{rr},DATE(YEAR(TODAY()),1,1)))+1))'
    stu[f"T{rr}"] = f'=IF(S{rr}="","",S{rr}-R{rr})'
    for x in "BGKPQ": stu[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "IRST": stu[f"{x}{rr}"].number_format = M
dv(stu, '"Kids,Juniors,Adults"', "D4:D303"); dv(stu, '"Active,Paused,Left"', "H4:H303")
stu.conditional_formatting.add("O4:O303", CellIsRule(operator="equal", formula=['"Ready"'], fill=PatternFill("solid", fgColor="D3F9D8")))
stu.conditional_formatting.add("P4:P303", FormulaRule(formula=['AND(ISNUMBER($P4),$P4-TODAY()<=30)'], fill=PatternFill("solid", fgColor="FFD8A8")))
stu.conditional_formatting.add("T4:T303", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
stu.conditional_formatting.add("Q4:Q303", FormulaRule(formula=['AND(ISNUMBER($Q4),TODAY()-$Q4>21,$H4="Active")'], fill=PatternFill("solid", fgColor="FFF3BF")))
stu.freeze_panes = "B4"
at = wb.create_sheet("Attendance", 1); title(at, "Attendance", "One row per student per class. Use the register on the class day, or paste names in.")
header(at, ["Date", "Class", "Student", "Group", "New session"], [12, 14, 18, 9, 9])
classes = {1: ("Kids", "Kids beginners"), 3: ("Kids", "Kids all grades"), 2: ("Adults", "Adults technique"), 4: ("Adults", "Adults sparring"), 5: ("Kids", "Kids all grades")}
grad_rows = []; r = 4
for i, (n, g, age) in enumerate(studs):
    stu_joined = stu[f"G{4 + i}"].value; level = random.randint(0, 6) if (today - stu_joined).days > 300 else random.randint(0, 2); ranks = list(range(2, 2 + level))
    gd = stu_joined + dt.timedelta(days=random.randint(90, 150))
    for rk in ranks:
        if gd >= today - dt.timedelta(days=10): break
        grad_rows.append((gd, n, rk)); gd += dt.timedelta(days=random.randint(110, 200))
rate = {n: random.uniform(0.45, 0.95) for n, _, _ in studs}
for d0 in range(400, -1, -1):
    d = today - dt.timedelta(days=d0); wd = d.weekday() + 1
    if wd not in classes: continue
    grp, cname = classes[wd]
    for i, (n, g, age) in enumerate(studs):
        if g == grp and d >= stu[f"G{4 + i}"].value and random.random() < rate[n] * (0.4 if stu[f"H{4 + i}"].value == "Paused" and d0 < 60 else 1):
            at[f"A{r}"], at[f"B{r}"], at[f"C{r}"] = d, cname, n; r += 1
for rr in range(4, 30001):
    at[f"A{rr}"].number_format = "ddd dd mmm yy"; at[f"D{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Students!$A$4:$D$303,4,FALSE),""))'
    at[f"E{rr}"] = f'=IF(C{rr}="","",IF(COUNTIFS($A$4:A{rr},A{rr},$B$4:B{rr},B{rr})=1,1,0))'
dv(at, "=Students!$A$4:$A$303", "C4:C30000"); dv(at, '"Kids beginners,Kids all grades,Juniors,Adults technique,Adults sparring,Open mat,Competition squad"', "B4:B30000")
gr = wb.create_sheet("Gradings", 2); title(gr, "Gradings", "Every grading attempt. Only passes move a student up.")
header(gr, ["Date", "Student", "Belt", "Rank", "Result", "Fee", "Examiner / notes"], [12, 18, 12, 7, 9, 9, 22])
for i, (d, n, rk) in enumerate(sorted(grad_rows)):
    rr = 4 + i; gr[f"A{rr}"], gr[f"B{rr}"], gr[f"C{rr}"], gr[f"E{rr}"], gr[f"F{rr}"] = d, n, BELTS[rk - 1][0], "Pass", 25
for rr in range(4, 5001):
    gr[f"A{rr}"].number_format = "dd mmm yy"; gr[f"D{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Belts!$A$4:$B$20,2,FALSE),""))'; gr[f"F{rr}"].number_format = M
dv(gr, "=Students!$A$4:$A$303", "B4:B5000"); dv(gr, "=Belts!$A$4:$A$20", "C4:C5000"); dv(gr, '"Pass,Not yet,Postponed"', "E4:E5000")
py = wb.create_sheet("Payments", 3); title(py, "Payments", "Membership, grading fees, kit and licences.")
header(py, ["Date", "Student", "For", "Amount", "Method"], [12, 18, 13, 10, 12]); r = 4
for i, (n, g, age) in enumerate(studs):
    j = stu[f"G{4 + i}"].value; fee = stu[f"I{4 + i}"].value; active = stu[f"H{4 + i}"].value == "Active"; m0 = max(j, dt.date(y - 1, 1, 1))
    d = dt.date(m0.year, m0.month, 1)
    while d <= today:
        skip = active and d.year == y and d.month == today.month and random.random() < 0.25
        if (active or d < today - dt.timedelta(days=60)) and not skip: py[f"A{r}"], py[f"B{r}"], py[f"C{r}"], py[f"D{r}"], py[f"E{r}"] = d + dt.timedelta(days=random.randint(0, 4)) if d + dt.timedelta(days=4) <= today else d, n, "Membership", fee, random.choice(["Card", "Bank transfer", "Cash"]); r += 1
        d = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1)
for d, n, rk in grad_rows: py[f"A{r}"], py[f"B{r}"], py[f"C{r}"], py[f"D{r}"], py[f"E{r}"] = d, n, "Grading", 25, "Cash"; r += 1
for rr in range(4, 10001): py[f"A{rr}"].number_format = "dd mmm yy"; py[f"D{rr}"].number_format = M
dv(py, "=Students!$A$4:$A$303", "B4:B10000"); dv(py, '"Membership,Grading,Uniform / kit,Licence,Competition,Private lesson,Other"', "C4:C10000"); dv(py, '"Card,Bank transfer,Cash,Direct debit"', "E4:E10000")
bl = wb.create_sheet("Belts"); title(bl, "Belts & grading rules", "Your style's belts in order, with the classes and months needed before grading.")
header(bl, ["Belt", "Rank", "Classes since last grading", "Months since last grading", "Students now"], [14, 7, 14, 14, 11], freeze=False)
for i, (a, b, c, d) in enumerate(BELTS):
    rr = 4 + i; bl[f"A{rr}"], bl[f"B{rr}"], bl[f"C{rr}"], bl[f"D{rr}"] = a, b, c, d
    for x in "ACD": bl[f"{x}{rr}"].fill = PatternFill("solid", fgColor="DBE4FF")
for rr in range(4, 21): bl[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Students!$J$4:$J$303,A{rr},Students!$H$4:$H$303,"Active"))'
db = wb.create_sheet("Dashboard", 0); title(db, "Club Dashboard", "Pick a year for money and attendance. Alerts use today's date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YA = 'Attendance!$A$4:$A$30000,">="&DATE($B$3,1,1),Attendance!$A$4:$A$30000,"<"&DATE($B$3+1,1,1)'; YP = 'Payments!$A$4:$A$10000,">="&DATE($B$3,1,1),Payments!$A$4:$A$10000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Active students", '=COUNTIF(Students!H4:H303,"Active")', "0"), ("Attendances this year", f"=COUNTIFS({YA},Attendance!$C$4:$C$30000,\"<>\")", "#,##0"),
          ("Attendances this month", '=COUNTIFS(Attendance!A4:A30000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Attendance!C4:C30000,"<>")', "0"),
          ("Average per class", f'=IFERROR(B6/SUMIFS(Attendance!$E$4:$E$30000,{YA}),0)', "0.0"),
          ("Ready to grade", '=COUNTIFS(Students!O4:O303,"Ready",Students!H4:H303,"Active")', "0"), ("Not seen in 3 weeks", '=COUNTIFS(Students!Q4:Q303,"<"&TODAY()-21,Students!H4:H303,"Active")', "0"),
          ("Licences expiring in 30 days", '=COUNTIFS(Students!P4:P303,"<="&TODAY()+30,Students!H4:H303,"Active")', "0"), ("Income this year", f"=SUMIFS(Payments!$D$4:$D$10000,{YP})", M),
          ("Membership income", f'=SUMIFS(Payments!$D$4:$D$10000,{YP},Payments!$C$4:$C$10000,"Membership")', M), ("Grading income", f'=SUMIFS(Payments!$D$4:$D$10000,{YP},Payments!$C$4:$C$10000,"Grading")', M),
          ("Fees owed now", '=SUMIF(Students!T4:T303,">0")', M), ("Students owing", '=COUNTIF(Students!T4:T303,">0")', "0"), ("Monthly fee roll", '=SUMIFS(Students!I4:I303,Students!H4:H303,"Active")', M)], start=5, wa=30, wb_=16)
db["B12"].font = Font(bold=True, size=13, color=C)
db["D20"] = "Belt"; db["E20"] = "Students"
for c in "DE": db[f"{c}20"].font = Font(bold=True)
for i in range(8): rr = 21 + i; db[f"D{rr}"] = f"=Belts!A{4 + i}"; db[f"E{rr}"] = f"=Belts!E{4 + i}"
months_table(db, 20, [("Attendances", "0", "COUNTIFS(Attendance!$A$4:$A$30000,\">=\"&{m1},Attendance!$A$4:$A$30000,\"<\"&{m2},Attendance!$C$4:$C$30000,\"<>\")"), ("Income", M, "SUMIFS(Payments!$D$4:$D$10000,Payments!$A$4:$A$10000,\">=\"&{m1},Payments!$A$4:$A$10000,\"<\"&{m2})")])
db.column_dimensions["D"].width = 12
lc = BarChart(); lc.title = "Attendances by month"; lc.height = 7; lc.width = 15
lc.add_data(Reference(db, min_col=2, min_row=20, max_row=32), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(lc, "H3")
pc = PieChart(); pc.title = "Students by belt"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=20, max_row=28), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=21, max_row=28)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Belts: your style's belts in order with the classes and months a student needs before their next grading.",
              "2. Students: name, birth date, group, guardian, phone, join date, status, monthly fee, licence expiry and medical notes. Current belt, last grading, classes since, next belt, ready to grade, last attended, fees paid, due and balance fill in.",
              "3. Attendance: one row per student per class. Gradings: every attempt with the belt and result. Payments: membership, grading, kit and licences.",
              "4. Colours: green = ready to grade; orange = licence expires within 30 days; yellow = active but not seen for 3 weeks; red = fees owed.",
              "5. Dashboard: active students, attendance, average class size, who's ready to grade, who's drifting away, licences due, income, fees owed and monthly fee roll, with belt and monthly charts. Delete the sample data first."])
wb.save(OUT / "Martial-Arts-Club-Tracker.xlsx")

# 5. EV charging cost tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); ch = wb.active; ch.title = "Charging"
title(ch, "Charging sessions", "One row per charge. Price per kWh fills in from Settings for that location type (type your own in 'Price override' if different).")
header(ch, ["Date", "Where", "Network / place", "kWh added", "Price override", "Price per kWh", "Session / parking fee", "Cost", "Odometer", "Battery % before", "Battery % after", "Distance since last", "Cost per 100 (distance)", "Notes"],
       [12, 14, 16, 9, 9, 9, 10, 9, 10, 9, 9, 10, 11, 18])
r = 4; odo = 18200; d = today - dt.timedelta(days=360)
places = [("Home off-peak", "Home", 0.62), ("Home (peak)", "Home", 0.06), ("Public AC", "Supermarket", 0.1), ("Rapid DC", "Motorway services", 0.1), ("Work", "Office car park", 0.08), ("Free", "Hotel / retail", 0.04)]
while d <= today:
    pl = random.choices(places, [p[2] for p in places])[0]
    kwh = round(random.uniform(18, 42) if pl[0] != "Rapid DC" else random.uniform(30, 55), 1)
    winter = d.month in (12, 1, 2)
    dist = round(kwh * (5.4 if winter else 6.6) * random.uniform(0.9, 1.08) * 1.0)
    odo += dist; bb = random.randint(15, 45); ba = min(100, bb + round(kwh / 64 * 100))
    ch[f"A{r}"], ch[f"B{r}"], ch[f"C{r}"], ch[f"D{r}"], ch[f"I{r}"], ch[f"J{r}"], ch[f"K{r}"] = d, pl[0], pl[1], kwh, odo, bb / 100, ba / 100
    if pl[0] == "Public AC" and random.random() < 0.3: ch[f"G{r}"] = 2.5
    if pl[0] == "Rapid DC" and random.random() < 0.3: ch[f"E{r}"] = 0.69
    r += 1; d += dt.timedelta(days=random.choice([2, 3, 3, 4, 5]))
for rr in range(4, 5001):
    ch[f"A{rr}"].number_format = "ddd dd mmm yy"
    ch[f"F{rr}"] = f'=IF(B{rr}="","",IF(N(E{rr})>0,E{rr},IFERROR(VLOOKUP(B{rr},Settings!$D$4:$E$20,2,FALSE),0)))'
    ch[f"H{rr}"] = f'=IF(B{rr}="","",ROUND(N(D{rr})*N(F{rr})+N(G{rr}),2))'
    ch[f"L{rr}"] = f'=IF(N(I{rr})=0,"",IFERROR(I{rr}-1/(1/_xlfn.MAXIFS($I$4:$I$5000,$I$4:$I$5000,"<"&I{rr})),""))'
    ch[f"M{rr}"] = f'=IF(OR(L{rr}="",N(L{rr})=0),"",H{rr}/L{rr}*100)'
    for x in "EFGHM": ch[f"{x}{rr}"].number_format = M
    ch[f"E{rr}"].number_format = "0.000"; ch[f"F{rr}"].number_format = "0.000"; ch[f"I{rr}"].number_format = "#,##0"; ch[f"L{rr}"].number_format = "#,##0"
    ch[f"J{rr}"].number_format = "0%"; ch[f"K{rr}"].number_format = "0%"
dv(ch, "=Settings!$D$4:$D$20", "B4:B5000")
ch.conditional_formatting.add("F4:F5000", FormulaRule(formula=['AND(ISNUMBER($F4),$F4>Settings!$B$8)'], fill=PatternFill("solid", fgColor="FFC9C9")))
ch.freeze_panes = "C4"
se = wb.create_sheet("Settings"); title(se, "Settings", "Your tariffs and the petrol / diesel car you'd otherwise drive. Use km or miles, just be consistent.")
inputs(se, [("Distance unit (km or miles)", "km", None), ("Battery size (kWh)", 64, "0"), ("Fuel price per litre", 1.75, "0.000"), ("Comparable fuel car: litres per 100 (distance)", 6.5, "0.0"),
            ("Flag sessions above this price per kWh", 0.6, "0.000"), ("Home charger cost (one-off)", 900, M)], start=4)
se.column_dimensions["A"].width = 40; se.column_dimensions["B"].width = 12
se["D3"] = "Where"; se["E3"] = "Price per kWh"
for c in ("D3", "E3"): se[c].font = Font(bold=True)
for i, (a, b) in enumerate([("Home off-peak", 0.075), ("Home (peak)", 0.28), ("Public AC", 0.45), ("Rapid DC", 0.75), ("Work", 0.10), ("Free", 0)]):
    se[f"D{4 + i}"] = a; se[f"E{4 + i}"] = b; se[f"E{4 + i}"].fill = PatternFill("solid", fgColor="DBE4FF"); se[f"E{4 + i}"].number_format = "0.000"
se.column_dimensions["D"].width = 16; se.column_dimensions["E"].width = 13
db = wb.create_sheet("Dashboard", 0); title(db, "EV Charging Dashboard", "Pick a year. Savings compare your charging cost with the fuel the same distance would have needed.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YC = 'Charging!$A$4:$A$5000,">="&DATE($B$3,1,1),Charging!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Charging sessions", f'=COUNTIFS({YC},Charging!$B$4:$B$5000,"<>")', "0"), ("Energy added (kWh)", f"=SUMIFS(Charging!$D$4:$D$5000,{YC})", "#,##0"), ("Total charging cost", f"=SUMIFS(Charging!$H$4:$H$5000,{YC})", M),
          ('="Distance driven ("&Settings!B4&")"', f"=SUMIFS(Charging!$L$4:$L$5000,{YC})", "#,##0"), ("Average price per kWh", "=IFERROR(B7/B6,0)", "0.000"),
          ('="Cost per 100 "&Settings!B4', "=IFERROR(B7/B8*100,0)", M), ('="kWh per 100 "&Settings!B4', "=IFERROR(B6/B8*100,0)", "0.0"), ('=Settings!B4&" per kWh"', "=IFERROR(B8/B6,0)", "0.00"),
          ("Share charged at home", f'=IFERROR((SUMIFS(Charging!$D$4:$D$5000,{YC},Charging!$B$4:$B$5000,"Home off-peak")+SUMIFS(Charging!$D$4:$D$5000,{YC},Charging!$B$4:$B$5000,"Home (peak)"))/B6,0)', "0%"),
          ("Fuel car would have cost", "=B8/100*Settings!B7*Settings!B6", M), ("Saved vs fuel", "=B14-B7", M), ("Home charger paid back", '=IFERROR(MIN(1,((SUM(Charging!L4:L5000)/100*Settings!B7*Settings!B6)-SUM(Charging!H4:H5000))/Settings!B9),0)', "0%"),
          ("Pricey sessions (above flag)", f'=COUNTIFS({YC},Charging!$F$4:$F$5000,">"&Settings!B8)', "0")], start=5, wa=30, wb_=16)
db["B15"].font = Font(bold=True, size=13, color=C)
db["F20"] = "Where"; db["G20"] = "kWh"; db["H20"] = "Cost"; db["I20"] = "Per kWh"
for c in "FGHI": db[f"{c}20"].font = Font(bold=True)
for i in range(6):
    rr = 21 + i; db[f"F{rr}"] = f"=Settings!D{4 + i}"; db[f"G{rr}"] = f"=SUMIFS(Charging!$D$4:$D$5000,Charging!$B$4:$B$5000,F{rr},{YC})"; db[f"H{rr}"] = f"=SUMIFS(Charging!$H$4:$H$5000,Charging!$B$4:$B$5000,F{rr},{YC})"
    db[f"I{rr}"] = f'=IFERROR(H{rr}/G{rr},0)'; db[f"G{rr}"].number_format = "#,##0"; db[f"H{rr}"].number_format = M; db[f"I{rr}"].number_format = "0.000"
months_table(db, 20, [("Charging cost", M, "SUMIFS(Charging!$H$4:$H$5000,Charging!$A$4:$A$5000,\">=\"&{m1},Charging!$A$4:$A$5000,\"<\"&{m2})"),
                      ("Fuel equivalent", M, "SUMIFS(Charging!$L$4:$L$5000,Charging!$A$4:$A$5000,\">=\"&{m1},Charging!$A$4:$A$5000,\"<\"&{m2})/100*Settings!$B$7*Settings!$B$6"),
                      ("kWh per 100", "0.0", "IFERROR(SUMIFS(Charging!$D$4:$D$5000,Charging!$A$4:$A$5000,\">=\"&{m1},Charging!$A$4:$A$5000,\"<\"&{m2})/SUMIFS(Charging!$L$4:$L$5000,Charging!$A$4:$A$5000,\">=\"&{m1},Charging!$A$4:$A$5000,\"<\"&{m2})*100,0)")])
db.column_dimensions["F"].width = 15
bc = BarChart(); bc.title = "Charging cost vs fuel equivalent"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "K3")
pc = PieChart(); pc.title = "Energy by where you charge"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=7, min_row=20, max_row=26), titles_from_data=True); pc.set_categories(Reference(db, min_col=6, min_row=21, max_row=26)); db.add_chart(pc, "K18")
howto(wb, C, ["1. Settings: your distance unit, battery size, the price per kWh for each place you charge, fuel price, how thirsty a comparable fuel car is (litres per 100 km or miles), a 'too expensive' flag and your home charger cost.",
              "2. Charging: one row per session with where, kWh added and odometer. Price, cost, distance since the last charge and cost per 100 fill in. Type a price override for one-off tariffs, and add any session or parking fee.",
              "3. Red price = above your flag price, so you can spot expensive chargers.",
              "4. Dashboard: sessions, energy, cost, distance, average price, cost and energy per 100, share charged at home, what a fuel car would have cost, money saved, how much of the home charger has paid for itself and pricey sessions, with monthly and location charts.",
              "5. Enter sessions in date order so distance works out correctly. Delete the sample data first."])
wb.save(OUT / "EV-Charging-Cost-Tracker.xlsx")
print("built 5")
