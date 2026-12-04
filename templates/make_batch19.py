"""Round 24 spreadsheet products into products/. Run: python3 make_batch19.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(24)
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


# 1. Mobile car detailing business tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); pk = wb.active; pk.title = "Packages"
title(pk, "Packages & prices", "Price by vehicle size. Jobs look up the right price.")
header(pk, ["Package", "Small car", "Saloon / estate", "SUV / van", "Usual minutes", "Products cost per job", "Jobs this year", "Income this year"], [24, 10, 13, 11, 13, 16, 12, 15], freeze=False)
pks = [("Maintenance wash", 25, 30, 38, 60, 3), ("Interior valet", 50, 60, 75, 120, 6), ("Full valet", 85, 100, 125, 210, 10), ("Paint correction (1 stage)", 180, 220, 280, 360, 22), ("Ceramic coating", 350, 420, 520, 480, 60), ("Headlight restore", 40, 40, 45, 45, 5)]
for r, it in enumerate(pks, 4):
    for x, v in zip("ABCDEF", it): pk[f"{x}{r}"] = v
for r in range(4, 31):
    for x in "BCDF": pk[f"{x}{r}"].number_format = M
    pk[f"G{r}"] = f'=IF(A{r}="","",COUNTIFS(Jobs!$E$4:$E$6000,A{r},Jobs!$L$4:$L$6000,"Done",Jobs!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'
    pk[f"H{r}"] = f'=IF(A{r}="","",SUMIFS(Jobs!$I$4:$I$6000,Jobs!$E$4:$E$6000,A{r},Jobs!$L$4:$L$6000,"Done",Jobs!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'; pk[f"H{r}"].number_format = M
jb = wb.create_sheet("Jobs", 0); title(jb, "Jobs", "One row per car. Price comes from the package and vehicle size; product cost is taken off for profit.")
header(jb, ["Date", "Customer", "Vehicle", "Size", "Package", "Price", "Extras", "Travel (km)", "Total", "Profit", "Paid by", "Status", "Area", "Notes", "Minutes"], [12, 16, 18, 15, 22, 9, 8, 10, 10, 10, 11, 10, 13, 22, 9])
cust = [("Liam Hart", "VW Golf", "Small car"), ("Sophie Wade", "Audi A4 Avant", "Saloon / estate"), ("Raj Mehta", "Range Rover Sport", "SUV / van"), ("Emma Cole", "Tesla Model 3", "Saloon / estate"), ("Nina Ross", "Mini Cooper", "Small car"), ("Oscar Lee", "Ford Transit", "SUV / van"),
        ("Hannah Kerr", "BMW X5", "SUV / van"), ("Dev Shah", "Toyota Yaris", "Small car"), ("Kate Moss", "Volvo XC60", "SUV / van"), ("Joe Price", "Skoda Octavia", "Saloon / estate"), ("Amira Said", "Mercedes C-Class", "Saloon / estate"), ("Ben Hall", "Porsche Macan", "SUV / van")]
areas = ["North", "Centre", "East", "West"]
r = 4
for d0 in range(330, -15, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() == 6: continue
    for _ in range(random.choices([0, 1, 2, 3], [2, 4, 3, 1 if d.month in (4, 5, 6, 7, 8) else 0.2])[0]):
        c = random.choice(cust); p = random.choices(pks, [6, 3, 4, 0.6, 0.3, 0.8])[0]
        jb[f"A{r}"] = d; jb[f"B{r}"], jb[f"C{r}"], jb[f"D{r}"], jb[f"E{r}"] = c[0], c[1], c[2], p[0]; jb[f"G{r}"] = random.choice([0, 0, 0, 10, 15]); jb[f"H{r}"] = random.randint(2, 25); jb[f"M{r}"] = random.choice(areas)
        if d > today: jb[f"L{r}"] = "Booked"
        else:
            jb[f"L{r}"] = random.choices(["Done", "Cancelled"], [40, 1])[0]
            if jb[f"L{r}"].value == "Done": jb[f"K{r}"] = random.choice(["Card", "Card", "Cash", "Bank transfer"]) if d0 > 3 or random.random() < 0.5 else None
        r += 1
dv(jb, '"Small car,Saloon / estate,SUV / van"', "D4:D6000"); dv(jb, "=Packages!$A$4:$A$30", "E4:E6000"); dv(jb, '"Card,Cash,Bank transfer"', "K4:K6000"); dv(jb, '"Booked,Done,Cancelled"', "L4:L6000")
for rr in range(4, 6001):
    jb[f"A{rr}"].number_format = "ddd dd mmm yy"
    jb[f"F{rr}"] = f'=IF(OR(E{rr}="",D{rr}=""),"",IFERROR(INDEX(Packages!$B$4:$D$30,MATCH(E{rr},Packages!$A$4:$A$30,0),MATCH(D{rr},Packages!$B$3:$D$3,0)),0))'
    jb[f"I{rr}"] = f'=IF(OR(F{rr}="",L{rr}="Cancelled"),"",F{rr}+N(G{rr}))'
    jb[f"J{rr}"] = f'=IF(I{rr}="","",I{rr}-IFERROR(VLOOKUP(E{rr},Packages!$A$4:$F$30,6,FALSE),0)-N(H{rr})*Settings!$B$4)'
    jb[f"O{rr}"] = f'=IF(OR(E{rr}="",L{rr}<>"Done"),"",IFERROR(VLOOKUP(E{rr},Packages!$A$4:$E$30,5,FALSE),0))'
    for x in "FGIJ": jb[f"{x}{rr}"].number_format = M
for s_, col in [("Done", "D3F9D8"), ("Booked", "D0EBFF"), ("Cancelled", "E9ECEF")]:
    jb.conditional_formatting.add("L4:L6000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
jb.conditional_formatting.add("K4:K6000", FormulaRule(formula=['AND($L4="Done",$K4="")'], fill=PatternFill("solid", fgColor="FFC9C9")))
jb.freeze_panes = "C4"
st = wb.create_sheet("Settings", 3); title(st, "Settings", "Travel cost is taken off each job's profit.")
inputs(st, [("Travel cost per km", 0.35, M), ("Monthly income goal", 3000, M)], start=4, color="D0EBFF")
cu = wb.create_sheet("Customers", 2); title(cu, "Customers", "Type a name to see their history. Regulars due back in 6+ weeks stand out.")
header(cu, ["Customer", "Vehicle", "Jobs", "Spent", "Last job", "Days since", "Notes"], [16, 18, 8, 11, 11, 10, 28], freeze=False)
for i, c in enumerate(cust): cu[f"A{4 + i}"], cu[f"B{4 + i}"] = c[0], c[1]
for rr in range(4, 301):
    cu[f"C{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Jobs!$B$4:$B$6000,A{rr},Jobs!$L$4:$L$6000,"Done"))'; cu[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Jobs!$I$4:$I$6000,Jobs!$B$4:$B$6000,A{rr},Jobs!$L$4:$L$6000,"Done"))'
    cu[f"E{rr}"] = f'=IF(OR(A{rr}="",N(C{rr})=0),"",_xlfn.MAXIFS(Jobs!$A$4:$A$6000,Jobs!$B$4:$B$6000,A{rr},Jobs!$L$4:$L$6000,"Done"))'; cu[f"F{rr}"] = f'=IF(E{rr}="","",TODAY()-E{rr})'
    cu[f"D{rr}"].number_format = M; cu[f"E{rr}"].number_format = "dd mmm yy"
cu.conditional_formatting.add("F4:F300", FormulaRule(formula=['AND(F4<>"",F4>=42)'], font=Font(bold=True, color="C0392B")))
ex = wb.create_sheet("Expenses", 3); title(ex, "Expenses", "Equipment, water tank, insurance, van, marketing. (Per-job products are on Packages.)")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr, (a, b, c, dd) in enumerate([("Pressure washer & hose reel", "Equipment", 420, 320), ("Insurance (public & keys)", "Insurance", 260, 310), ("Snow foam lance", "Equipment", 45, 290), ("Van fuel", "Fuel", 90, 250), ("Microfibre towels (bulk)", "Supplies", 60, 220),
                                    ("Flyers", "Marketing", 55, 200), ("Van fuel", "Fuel", 95, 150), ("Dual-action polisher", "Equipment", 230, 120), ("Van fuel", "Fuel", 92, 60), ("Booking app", "Software", 18, 30)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=dd); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Equipment,Supplies,Fuel,Insurance,Van,Marketing,Software,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Detailing Dashboard", "Pick a year. Only Done jobs count.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="D0EBFF"); db["A3"].font = Font(bold=True)
YJ = 'Jobs!$A$4:$A$6000,">="&DATE($B$3,1,1),Jobs!$A$4:$A$6000,"<"&DATE($B$3+1,1,1),Jobs!$L$4:$L$6000,"Done"'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Cars done", f"=COUNTIFS({YJ})", "0"), ("Income", f"=SUMIFS(Jobs!$I$4:$I$6000,{YJ})", M), ("Profit after products & travel", f"=SUMIFS(Jobs!$J$4:$J$6000,{YJ})", M), ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M),
          ("Net profit", "=B7-B8", M), ("Average job", "=IFERROR(B6/B5,0)", M), ("Hours on cars", f"=SUMIFS(Jobs!$O$4:$O$6000,{YJ})/60", "#,##0"),
          ("Net profit per hour", "=IFERROR(B9/B11,0)", M), ("Unpaid jobs", '=COUNTIFS(Jobs!L4:L6000,"Done",Jobs!K4:K6000,"")', "0"), ("Upcoming bookings", '=COUNTIFS(Jobs!A4:A6000,">="&TODAY(),Jobs!L4:L6000,"Booked")', "0"),
          ("This month vs goal", '=IFERROR(SUMIFS(Jobs!I4:I6000,Jobs!A4:A6000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Jobs!L4:L6000,"Done")/Settings!B5,0)', "0%"),
          ("Top package this year", '=IFERROR(INDEX(Packages!A4:A30,MATCH(MAX(Packages!H4:H30),Packages!H4:H30,0)),"")', "@")], start=5, wa=32, wb_=22)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 19, [("Cars", "0", "COUNTIFS(Jobs!$A$4:$A$6000,\">=\"&{m1},Jobs!$A$4:$A$6000,\"<\"&{m2},Jobs!$L$4:$L$6000,\"Done\")"), ("Income", M, "SUMIFS(Jobs!$I$4:$I$6000,Jobs!$A$4:$A$6000,\">=\"&{m1},Jobs!$A$4:$A$6000,\"<\"&{m2},Jobs!$L$4:$L$6000,\"Done\")"), ("Goal", M, "Settings!$B$5")])
bc = BarChart(); bc.title = "Income by month vs goal"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=3, min_row=19, max_row=31), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=20, max_row=31))
lc = LineChart(); lc.add_data(Reference(db, min_col=4, min_row=19, max_row=31), titles_from_data=True); bc += lc; db.add_chart(bc, "E3")
pc = PieChart(); pc.title = "Income by package this year"; pc.height = 8; pc.width = 13
pc.add_data(Reference(pk, min_col=8, min_row=3, max_row=9), titles_from_data=True); pc.set_categories(Reference(pk, min_col=1, min_row=4, max_row=9)); db.add_chart(pc, "E18")
howto(wb, C, ["1. Packages: prices for small cars, saloons/estates and SUVs/vans, usual minutes and the product cost per job.",
              "2. Jobs: date, customer, vehicle, size, package, extras, distance travelled, how they paid and status. Price, total and profit fill in. Done jobs with no payment turn red.",
              "3. Customers: type a name to see jobs, spend and how long since their last valet (red after 6 weeks, a good time to get in touch).",
              "4. Settings: travel cost per km and your monthly income goal. Expenses: equipment, supplies, fuel, insurance and marketing.",
              "5. Dashboard: cars done, income, profit, average job, hours, profit per hour, unpaid jobs, bookings, progress to goal and top package. Delete the sample data first."])
wb.save(OUT / "Car-Detailing-Business-Tracker.xlsx")

# 2. Print-on-demand profit tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); ds = wb.active; ds.title = "Designs"
title(ds, "Designs", "Each design once. Sales, royalties and best platform fill in from the Sales tab.")
header(ds, ["Design", "Niche", "Created", "Platforms listed", "Units sold", "Royalties", "Royalty per unit", "Last sale", "Days live", "Royalties per month live"], [24, 14, 11, 16, 10, 11, 13, 14, 9, 16], freeze=False)
designs = [("Retro Sunset Cat", "Cats"), ("Coffee First", "Coffee"), ("Plant Mom Club", "Plants"), ("Nope Not Today", "Funny"), ("Mountain Lines", "Outdoors"), ("Book Dragon", "Books"), ("Dad Joke Loading", "Dads"), ("Minimal Wave", "Surf"),
           ("Gamer Fuel", "Gaming"), ("Teacher Mode On", "Teachers"), ("Vintage Camper", "Outdoors"), ("Sloth Running Club", "Funny"), ("Moon Phases", "Boho"), ("Nurse Life", "Nurses")]
plats = [("Redbubble", 1.0), ("Teepublic", 0.8), ("Etsy (POD)", 1.6), ("Amazon Merch", 1.3), ("Spreadshirt", 0.6)]
for i, (a, b) in enumerate(designs): ds[f"A{4 + i}"], ds[f"B{4 + i}"] = a, b; ds[f"C{4 + i}"] = today - dt.timedelta(days=random.randint(40, 340)); ds[f"D{4 + i}"] = random.choice(["All", "RB, TP, Etsy", "RB, Amazon", "All"])
pl = wb.create_sheet("Platforms", 1); title(pl, "Platforms", "Your shops. Fees here are the monthly costs of being on each (subscriptions, ads).")
header(pl, ["Platform", "Monthly fees", "Units sold", "Royalties", "Royalty per unit", "Share of royalties"], [16, 13, 11, 12, 14, 15], freeze=False)
for i, (a, _) in enumerate(plats): pl[f"A{4 + i}"] = a; pl[f"B{4 + i}"] = [0, 0, 12, 0, 0][i]
sl = wb.create_sheet("Sales", 2); title(sl, "Sales", "One row per sale (or per monthly payout line). Copy from each platform's sales report.")
header(sl, ["Date", "Platform", "Design", "Product", "Units", "Royalty", "Notes"], [11, 14, 22, 16, 7, 10, 22])
prods = [("T-shirt", 3.2), ("Sticker", 0.6), ("Hoodie", 6.5), ("Mug", 2.4), ("Tote bag", 2.0), ("Phone case", 2.8)]
weights = [8, 6, 4, 5, 3, 4, 3, 2, 3, 3, 2, 4, 2, 3]
r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0); boost = 2.3 if d.month in (11, 12) else 1
    for _ in range(int(random.random() * 2.2 * boost)):
        i = random.choices(range(len(designs)), weights)[0]
        if d < ds[f"C{4 + i}"].value: continue
        p = random.choices(plats, [6, 3, 3, 4, 1])[0]; pr = random.choices(prods, [8, 6, 2, 3, 1, 2])[0]
        sl[f"A{r}"] = d; sl[f"B{r}"] = p[0]; sl[f"C{r}"] = designs[i][0]; sl[f"D{r}"] = pr[0]; sl[f"E{r}"] = 1 if random.random() < 0.9 else 2; sl[f"F{r}"] = round(pr[1] * p[1] * sl[f"E{r}"].value * random.uniform(0.9, 1.1), 2); r += 1
dv(sl, "=Platforms!$A$4:$A$30", "B4:B10000"); dv(sl, "=Designs!$A$4:$A$1000", "C4:C10000"); dv(sl, '"T-shirt,Sticker,Hoodie,Mug,Tote bag,Phone case,Poster,Other"', "D4:D10000")
for rr in range(4, 10001): sl[f"A{rr}"].number_format = "dd mmm yy"; sl[f"F{rr}"].number_format = M
sl.freeze_panes = "A4"
for rr in range(4, 1001):
    ds[f"C{rr}"].number_format = "dd mmm yy"
    ds[f"E{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$E$4:$E$10000,Sales!$C$4:$C$10000,A{rr}))'; ds[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$F$4:$F$10000,Sales!$C$4:$C$10000,A{rr}))'
    ds[f"G{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",F{rr}/E{rr})'
    ds[f"H{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",_xlfn.MAXIFS(Sales!$A$4:$A$10000,Sales!$C$4:$C$10000,A{rr}))'; ds[f"H{rr}"].number_format = "dd mmm yy"
    ds[f"I{rr}"] = f'=IF(OR(A{rr}="",C{rr}=""),"",TODAY()-C{rr})'; ds[f"J{rr}"] = f'=IF(OR(I{rr}="",N(I{rr})=0),"",F{rr}/(I{rr}/30.4))'
    for x in "FGJ": ds[f"{x}{rr}"].number_format = M
ds.conditional_formatting.add("J4:J1000", DataBarRule(start_type="num", start_value=0, end_type="max", color="FFA94D"))
ds.conditional_formatting.add("E4:E1000", FormulaRule(formula=['AND(A4<>"",N(E4)=0,N(I4)>60)'], fill=PatternFill("solid", fgColor="FFE3E3")))
for rr in range(4, 31):
    pl[f"C{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$E$4:$E$10000,Sales!$B$4:$B$10000,A{rr}))'; pl[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$F$4:$F$10000,Sales!$B$4:$B$10000,A{rr}))'
    pl[f"E{rr}"] = f'=IF(OR(A{rr}="",N(C{rr})=0),"",D{rr}/C{rr})'; pl[f"F{rr}"] = f'=IF(A{rr}="","",IFERROR(D{rr}/SUM($D$4:$D$30),0))'
    for x in "BDE": pl[f"{x}{rr}"].number_format = M
    pl[f"F{rr}"].number_format = "0%"
db = wb.create_sheet("Dashboard", 0); title(db, "Print-on-Demand Dashboard", "Pick a year. Profit takes off monthly platform fees.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFE8CC"); db["A3"].font = Font(bold=True)
YS = 'Sales!$A$4:$A$10000,">="&DATE($B$3,1,1),Sales!$A$4:$A$10000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Units sold", f"=SUMIFS(Sales!$E$4:$E$10000,{YS})", "0"), ("Royalties", f"=SUMIFS(Sales!$F$4:$F$10000,{YS})", M), ("Platform fees (12 months)", "=SUM(Platforms!B4:B30)*12", M), ("Profit", "=B6-B7", M),
          ("Royalty per unit", "=IFERROR(B6/B5,0)", M), ("Designs listed", "=COUNTA(Designs!A4:A1000)", "0"), ("Designs with no sales after 60 days", '=COUNTIFS(Designs!E4:E1000,0,Designs!I4:I1000,">60")', "0"),
          ("Royalties per design", "=IFERROR(B6/B10,0)", M), ("Best design (all time)", '=IFERROR(INDEX(Designs!A4:A1000,MATCH(MAX(Designs!F4:F1000),Designs!F4:F1000,0)),"")', "@"),
          ("Best platform (all time)", '=IFERROR(INDEX(Platforms!A4:A30,MATCH(MAX(Platforms!D4:D30),Platforms!D4:D30,0)),"")', "@"), ("Last 30 days royalties", '=SUMIFS(Sales!F4:F10000,Sales!A4:A10000,">"&TODAY()-30)', M)], start=5, wa=36, wb_=22)
db["B8"].font = Font(bold=True, size=13, color=C)
months_table(db, 18, [("Units", "0", "SUMIFS(Sales!$E$4:$E$10000,Sales!$A$4:$A$10000,\">=\"&{m1},Sales!$A$4:$A$10000,\"<\"&{m2})"), ("Royalties", M, "SUMIFS(Sales!$F$4:$F$10000,Sales!$A$4:$A$10000,\">=\"&{m1},Sales!$A$4:$A$10000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Royalties by month"; bc.height = 7; bc.width = 17; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "E3")
pc = PieChart(); pc.title = "Royalties by platform"; pc.height = 8; pc.width = 13
pc.add_data(Reference(pl, min_col=4, min_row=3, max_row=8), titles_from_data=True); pc.set_categories(Reference(pl, min_col=1, min_row=4, max_row=8)); db.add_chart(pc, "E18")
howto(wb, C, ["1. Platforms: the shops you sell on (Redbubble, Teepublic, Etsy, Amazon Merch, Spreadshirt or others) and any monthly fees.",
              "2. Designs: name, niche, date created and where it's listed. Units, royalties, royalty per unit, last sale, days live and royalties per month live fill in. Designs with no sales after 60 days are shaded.",
              "3. Sales: one row per sale or payout line from each platform's report: date, platform, design, product, units and your royalty.",
              "4. Dashboard: units, royalties, fees, profit, royalty per unit, dead designs, best design and platform, last 30 days and monthly charts.",
              "5. Use it to see which niches and platforms to double down on. Delete the sample data first."])
wb.save(OUT / "Print-on-Demand-Profit-Tracker.xlsx")

# 3. Apartment / rental search tracker
C = "0B7285"; title, header = kit(C); wb = Workbook(); wt = wb.active; wt.title = "What matters"
title(wt, "What matters to you", "Set your budget and how important each thing is (0 = don't care, 5 = essential).")
inputs(wt, [("Max monthly rent", 1500, M), ("Ideal move-in date", today + dt.timedelta(days=45), "dd mmm yyyy"), ("Max commute (minutes)", 40, "0"), ("Bedrooms wanted", 2, "0")], start=4, color="C5F6FA")
wt.column_dimensions["B"].width = 16
header(wt, ["Factor", "Weight (0–5)"], [30, 14], row=10, freeze=False)
factors = [("Price vs budget", 5), ("Commute", 4), ("Size", 3), ("Light & condition", 3), ("Neighbourhood", 4), ("Outdoor space", 2), ("Landlord / agent feel", 2)]
for i, (a, b) in enumerate(factors): wt[f"A{11 + i}"] = a; wt[f"B{11 + i}"] = b; wt[f"B{11 + i}"].fill = PatternFill("solid", fgColor="C5F6FA")
ls_ = wb.create_sheet("Listings", 0); title(ls_, "Listings", "Every place you look at. Score each factor 1–5 after a viewing; the weighted score and monthly cost work themselves out.")
heads = ["Address / name", "Link", "Area", "Rent", "Bills & fees / month", "Total monthly", "Bedrooms", "Size (m²)", "Cost per m²", "Commute (min)", "Available", "Status", "Viewing", "Agent / contact"] + [f[0] for f in factors] + ["Weighted score", "Rank", "Pros / cons"]
header(ls_, heads, [22, 12, 12, 9, 12, 12, 9, 9, 10, 11, 11, 12, 12, 16] + [10] * 7 + [11, 7, 28])
lst = [("12 Park View, Flat 3", "Riverside", 1250, 140, 2, 64, 25, 0, "Viewed", [4, 4, 3, 4, 4, 2, 4]), ("The Old Mill, Apt 14", "Centre", 1390, 120, 2, 58, 12, 10, "Viewed", [3, 5, 2, 5, 5, 1, 3]), ("44 Oak Street", "Northside", 1100, 160, 2, 70, 38, 20, "Viewed", [5, 3, 4, 3, 3, 4, 4]),
       ("Harbour Lofts 7B", "Docks", 1480, 110, 2, 75, 18, -5, "Applied", [2, 4, 4, 5, 4, 3, 5]), ("9 Elm Close", "Westfield", 1050, 180, 3, 82, 48, 30, "Viewing booked", [None] * 7), ("Station Rd, Flat 2", "Centre", 1320, 130, 1, 45, 10, 0, "Rejected", [3, 5, 1, 2, 3, 1, 2]),
       ("27 Garden Terrace", "Riverside", 1290, 150, 2, 68, 28, 14, "To view", [None] * 7)]
for i, (a, ar, rent, bills, beds, size, com, avail, stt, sc) in enumerate(lst):
    r = 4 + i; ls_[f"A{r}"], ls_[f"B{r}"], ls_[f"C{r}"], ls_[f"D{r}"], ls_[f"E{r}"], ls_[f"G{r}"], ls_[f"H{r}"], ls_[f"J{r}"], ls_[f"L{r}"] = a, "link", ar, rent, bills, beds, size, com, stt
    ls_[f"K{r}"] = today + dt.timedelta(days=avail); ls_[f"N{r}"] = random.choice(["Homes & Co", "Private landlord", "CityLets", "Key Estates"])
    if stt in ("Viewed", "Applied", "Rejected"): ls_[f"M{r}"] = today - dt.timedelta(days=random.randint(2, 12))
    elif stt == "Viewing booked": ls_[f"M{r}"] = today + dt.timedelta(days=3)
    for j, v in enumerate(sc):
        if v: ls_.cell(r, 15 + j, v)
    ls_[f"X{r}"] = random.choice(["Great light, small kitchen", "Noisy road", "Lovely balcony", "Short-term lease only", "Pets allowed", "Needs a deposit of 6 weeks", ""])
dv(ls_, '"To view,Viewing booked,Viewed,Applied,Offered,Accepted,Rejected,Withdrawn"', "L4:L300"); dv(ls_, '"1,2,3,4,5"', "O4:U300")
sc_cols = [L(15 + j) for j in range(7)]
for r in range(4, 301):
    ls_[f"F{r}"] = f'=IF(D{r}="","",N(D{r})+N(E{r}))'; ls_[f"I{r}"] = f'=IF(OR(F{r}="",N(H{r})=0),"",F{r}/H{r})'
    num = "+".join(f"N({c}{r})*'What matters'!$B${11 + j}" for j, c in enumerate(sc_cols)); den = "+".join(f"IF({c}{r}=\"\",0,'What matters'!$B${11 + j})" for j, c in enumerate(sc_cols))
    ls_[f"V{r}"] = f'=IF(COUNT(O{r}:U{r})=0,"",({num})/({den})*IF(F{r}>\'What matters\'!$B$4,0.85,1))'
    ls_[f"W{r}"] = f'=IF(V{r}="","",RANK(V{r},$V$4:$V$300))'
    for x in "DEFI": ls_[f"{x}{r}"].number_format = M
    ls_[f"K{r}"].number_format = ls_[f"M{r}"].number_format = "dd mmm yy"; ls_[f"V{r}"].number_format = "0.00"
ls_.conditional_formatting.add("F4:F300", FormulaRule(formula=["AND(F4<>\"\",F4>'What matters'!$B$4)"], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
ls_.conditional_formatting.add("J4:J300", FormulaRule(formula=["AND(J4<>\"\",J4>'What matters'!$B$6)"], font=Font(bold=True, color="C0392B")))
ls_.conditional_formatting.add("V4:V300", ColorScaleRule(start_type="num", start_value=2, start_color="FFC9C9", mid_type="num", mid_value=3.5, mid_color="FFF3BF", end_type="num", end_value=5, end_color="8CE99A"))
ls_.conditional_formatting.add("A4:A300", FormulaRule(formula=["$W4=1"], font=Font(bold=True, color="087F5B")))
ls_.freeze_panes = "B4"
mv = wb.create_sheet("Move costs", 1); title(mv, "Move-in costs", "Up-front money for your top choice: deposit, first month, fees, van, new bits.")
header(mv, ["Item", "Estimate", "Actual", "Paid?"], [28, 11, 11, 8], freeze=False)
for i, (a, b) in enumerate([("Deposit", 1600), ("First month's rent", 1250), ("Holding deposit (comes off rent)", 0), ("Removal van", 380), ("Packing boxes", 45), ("Cleaning old place", 150), ("Broadband setup", 30), ("Furniture & basics", 400), ("Contents insurance", 12)]):
    mv[f"A{4 + i}"] = a; mv[f"B{4 + i}"] = b
dv(mv, '"Yes,No"', "D4:D40")
for r in range(4, 41): mv[f"B{r}"].number_format = mv[f"C{r}"].number_format = M
mv["A42"] = "Total"; mv["B42"] = "=SUM(B4:B41)"; mv["C42"] = "=SUM(C4:C41)"; mv["A42"].font = Font(bold=True); mv["B42"].number_format = mv["C42"].number_format = M
vc = wb.create_sheet("Viewing checklist", 2); title(vc, "Viewing checklist", "Questions to ask and things to check at every viewing.")
for i, t in enumerate(["Water pressure and hot water", "Signs of damp or mould (corners, behind furniture)", "Phone signal and broadband speed", "Heating type and energy rating", "Noise from road, neighbours, bars", "Storage and wardrobe space", "Windows: locks, draughts, double glazing", "Parking and bike storage",
                       "What's included (furniture, white goods)", "Bills: average costs, council tax band", "Lease length and break clause", "Pets, guests, decorating rules", "Why are the current tenants leaving?", "How are repairs handled and how fast?", "Deposit protection scheme", "Walk the commute at rush hour"], 4):
    vc[f"A{i}"] = "☐  " + t
vc.column_dimensions["A"].width = 60
db = wb.create_sheet("Dashboard", 0); title(db, "Flat Hunt Dashboard", "Where your search stands.")
kpis(db, [("Places tracked", '=COUNTA(Listings!A4:A300)', "0"), ("Viewed", '=COUNTIF(Listings!L4:L300,"Viewed")+COUNTIF(Listings!L4:L300,"Applied")+COUNTIF(Listings!L4:L300,"Offered")+COUNTIF(Listings!L4:L300,"Accepted")+COUNTIF(Listings!L4:L300,"Rejected")', "0"),
          ("Viewings coming up", '=COUNTIFS(Listings!M4:M300,">="&TODAY())', "0"), ("Applications in", '=COUNTIF(Listings!L4:L300,"Applied")+COUNTIF(Listings!L4:L300,"Offered")', "0"),
          ("Top pick", '=IFERROR(INDEX(Listings!A4:A300,MATCH(1,Listings!W4:W300,0)),"")', "@"), ("Top pick score (out of 5)", '=IFERROR(MAX(Listings!V4:V300),0)', "0.00"), ("Top pick monthly cost", '=IFERROR(INDEX(Listings!F4:F300,MATCH(1,Listings!W4:W300,0)),0)', M),
          ("Cheapest total monthly", '=IFERROR(MIN(Listings!F4:F300),0)', M), ("Average total monthly", '=IFERROR(AVERAGE(Listings!F4:F300),0)', M), ("Over budget", "=COUNTIF(Listings!F4:F300,\">\"&'What matters'!B4)", "0"),
          ("Move-in costs (estimate)", "='Move costs'!B42", M), ("Days to ideal move-in", "=MAX(0,'What matters'!B5-TODAY())", "0")], start=4, wa=30, wb_=26)
db["B8"].font = Font(bold=True, size=13, color=C)
bc = BarChart(); bc.type = "bar"; bc.title = "Weighted score by place"; bc.height = 8; bc.width = 17; bc.legend = None
bc.add_data(Reference(ls_, min_col=22, min_row=3, max_row=10), titles_from_data=True); bc.set_categories(Reference(ls_, min_col=1, min_row=4, max_row=10)); db.add_chart(bc, "D3")
bc2 = BarChart(); bc2.title = "Total monthly cost"; bc2.height = 7; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(ls_, min_col=6, min_row=3, max_row=10), titles_from_data=True); bc2.set_categories(Reference(ls_, min_col=1, min_row=4, max_row=10)); db.add_chart(bc2, "D20")
howto(wb, C, ["1. What matters: your max rent, ideal move-in date, max commute and bedrooms, then how important each factor is from 0 to 5.",
              "2. Listings: every place with rent, bills, size, commute, availability, status and viewing date. After a viewing, score each factor 1–5. The weighted score (out of 5) and rank fill in; places over budget lose 15% and turn red, long commutes are flagged.",
              "3. Move costs: deposit, first month, van and the rest, so you know the up-front cash you need.",
              "4. Viewing checklist: what to check and ask at every viewing. Dashboard: places tracked, viewings, applications, your top pick, costs and charts.",
              "5. Works for renting or buying (use asking price ÷ months, or swap Rent for mortgage cost). Delete the sample listings first."])
wb.save(OUT / "Apartment-Search-Tracker.xlsx")

# 4. Medical expenses & insurance claims tracker
C = "C92A2A"; title, header = kit(C); wb = Workbook(); pol = wb.active; pol.title = "Policy"
title(pol, "Your cover", "Change the pink cells to match your plan.")
inputs(pol, [("Plan / insurer", "HealthFirst Gold", None), ("Plan year starts", dt.date(y, 1, 1), "dd mmm yyyy"), ("Annual deductible / excess", 500, M), ("Co-insurance you pay after deductible", 0.2, "0%"), ("Out-of-pocket maximum", 3000, M), ("Monthly premium", 185, M), ("Health savings / FSA balance at start", 1200, M)], start=4, color="FFE3E3")
pol.column_dimensions["B"].width = 18
ex = wb.create_sheet("Expenses", 0); title(ex, "Medical expenses", "One row per bill. Add what insurance paid when the claim settles; what you owe works itself out.")
header(ex, ["Date", "Person", "Provider", "Type", "Description", "Billed", "Insurance paid", "Adjustment / discount", "You owe", "Paid by you", "Still to pay", "Claim #", "Claim status", "Paid from HSA/FSA?", "Receipt saved?"],
       [11, 11, 18, 14, 22, 10, 12, 13, 10, 11, 11, 11, 12, 13, 11])
people = ["Me", "Partner", "Kid 1"]; types = [("GP / doctor", 90, 220), ("Specialist", 180, 450), ("Dental", 60, 400), ("Optical", 80, 300), ("Prescription", 10, 60), ("Physio / therapy", 60, 120), ("Lab tests", 40, 250), ("Hospital / urgent care", 300, 1800)]
provs = {"GP / doctor": "Riverside Clinic", "Specialist": "City Ortho", "Dental": "Bright Smiles", "Optical": "VisionPlus", "Prescription": "Main St Pharmacy", "Physio / therapy": "MoveWell Physio", "Lab tests": "QuickLab", "Hospital / urgent care": "St Mary's Urgent Care"}
r = 4; spent = 0
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    if random.random() > 0.11: continue
    t = random.choices(types, [5, 2, 3, 1, 6, 3, 2, 0.6])[0]; billed = round(random.uniform(t[1], t[2]), 2)
    ex[f"A{r}"] = d; ex[f"B{r}"] = random.choice(people); ex[f"C{r}"] = provs[t[0]]; ex[f"D{r}"] = t[0]; ex[f"E{r}"] = random.choice(["Check-up", "Follow-up", "Consultation", "Treatment", "Refill", "Scan", "Cleaning"]); ex[f"F{r}"] = billed
    ex[f"L{r}"] = f"CLM-{random.randint(10000, 99999)}"
    if d0 > 30:
        adj = round(billed * random.uniform(0.05, 0.25), 2); allowed = billed - adj
        ded_left = max(0, 500 - spent); you = min(allowed, ded_left) + max(0, allowed - ded_left) * 0.2; spent += min(allowed, ded_left)
        ex[f"H{r}"] = adj; ex[f"G{r}"] = round(allowed - you, 2); ex[f"M{r}"] = "Paid"; ex[f"J{r}"] = f"=I{r}" if random.random() < 0.88 else round(you * 0.5, 2); ex[f"N{r}"] = random.choice(["Yes", "No"]); ex[f"O{r}"] = "Yes"
    else: ex[f"M{r}"] = random.choice(["Submitted", "Submitted", "Not submitted", "Denied" if random.random() < 0.15 else "Submitted"]); ex[f"O{r}"] = random.choice(["Yes", "No"])
    r += 1
dv(ex, '"Me,Partner,Kid 1,Kid 2,Other"', "B4:B5000"); dv(ex, '"GP / doctor,Specialist,Dental,Optical,Prescription,Physio / therapy,Lab tests,Hospital / urgent care,Mental health,Other"', "D4:D5000")
dv(ex, '"Not submitted,Submitted,Paid,Denied,Appealed"', "M4:M5000"); dv(ex, '"Yes,No"', "N4:O5000")
for rr in range(4, 5001):
    ex[f"A{rr}"].number_format = "dd mmm yy"
    ex[f"I{rr}"] = f'=IF(F{rr}="","",IF(M{rr}="Paid",MAX(0,F{rr}-N(G{rr})-N(H{rr})),""))'; ex[f"K{rr}"] = f'=IF(I{rr}="","",MAX(0,I{rr}-N(J{rr})))'
    for x in "FGHIJK": ex[f"{x}{rr}"].number_format = M
for s_, col in [("Paid", "D3F9D8"), ("Submitted", "D0EBFF"), ("Not submitted", "FFF3BF"), ("Denied", "FFC9C9"), ("Appealed", "FFE8CC")]:
    ex.conditional_formatting.add("M4:M5000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
ex.conditional_formatting.add("K4:K5000", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="C0392B")))
ex.conditional_formatting.add("O4:O5000", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFE3E3")))
ex.freeze_panes = "C4"
pp = wb.create_sheet("By person", 1); title(pp, "By person", "Totals for each member of the household this plan year.")
header(pp, ["Person", "Bills", "Billed", "Insurance paid", "You owe", "Still to pay"], [14, 8, 12, 14, 12, 12], freeze=False)
for i, n in enumerate(people + ["Kid 2"]): pp[f"A{4 + i}"] = n
PY = "Expenses!$A$4:$A$5000,\">=\"&Policy!$B$5"
for rr in range(4, 12):
    pp[f"B{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Expenses!$B$4:$B$5000,A{rr},{PY}))'
    for col, src in zip("CDEF", "FGIK"): pp[f"{col}{rr}"] = f'=IF(A{rr}="","",SUMIFS(Expenses!${src}$4:${src}$5000,Expenses!$B$4:$B$5000,A{rr},{PY}))'; pp[f"{col}{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Medical Costs Dashboard", "This plan year, from the start date on the Policy tab.")
db["A3"] = "=Policy!B4"; db["A3"].font = Font(bold=True, size=12, color=C)
kpis(db, [("Total billed", f"=SUMIFS(Expenses!F4:F5000,{PY})", M), ("Insurance paid", f"=SUMIFS(Expenses!G4:G5000,{PY})", M), ("You owe (settled claims)", f"=SUMIFS(Expenses!I4:I5000,{PY})", M), ("Still to pay providers", f"=SUMIFS(Expenses!K4:K5000,{PY})", M),
          ("Waiting on insurance (billed)", f'=SUMIFS(Expenses!F4:F5000,Expenses!M4:M5000,"Submitted",{PY})', M), ("Not yet submitted", '=COUNTIF(Expenses!M4:M5000,"Not submitted")', "0"), ("Denied claims", '=COUNTIF(Expenses!M4:M5000,"Denied")', "0"),
          ("Premiums so far", "=Policy!B9*MAX(0,(YEAR(TODAY())-YEAR(Policy!B5))*12+MONTH(TODAY())-MONTH(Policy!B5)+1)", M), ("Total cost of care (premiums + you owe)", "=B7+B12", M),
          ("Out-of-pocket max progress", "=IFERROR(MIN(1,B7/Policy!B8),0)", "0%"), ("Left before out-of-pocket max", "=MAX(0,Policy!B8-B7)", M), ("HSA/FSA left (approx.)", f'=Policy!B10-SUMIFS(Expenses!J4:J5000,Expenses!N4:N5000,"Yes",{PY})', M),
          ("Receipts missing", '=COUNTIF(Expenses!O4:O5000,"No")', "0")], start=5, wa=38, wb_=16)
db["B7"].font = Font(bold=True, size=13, color=C)
db.conditional_formatting.add("B14", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FA5252"))
months_table(db, 20, [("Billed", M, "SUMIFS(Expenses!$F$4:$F$5000,Expenses!$A$4:$A$5000,\">=\"&{m1},Expenses!$A$4:$A$5000,\"<\"&{m2})"), ("Insurance paid", M, "SUMIFS(Expenses!$G$4:$G$5000,Expenses!$A$4:$A$5000,\">=\"&{m1},Expenses!$A$4:$A$5000,\"<\"&{m2})"), ("You owe", M, "SUMIFS(Expenses!$I$4:$I$5000,Expenses!$A$4:$A$5000,\">=\"&{m1},Expenses!$A$4:$A$5000,\"<\"&{m2})")], year_ref="YEAR(Policy!$B$5)")
bc = BarChart(); bc.title = "Who paid, by month"; bc.height = 7; bc.width = 17; bc.grouping = "stacked"; bc.overlap = 100
bc.add_data(Reference(db, min_col=3, min_row=20, max_row=32), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "D3")
pc = PieChart(); pc.title = "Billed by person"; pc.height = 8; pc.width = 12
pc.add_data(Reference(pp, min_col=3, min_row=3, max_row=6), titles_from_data=True); pc.set_categories(Reference(pp, min_col=1, min_row=4, max_row=6)); db.add_chart(pc, "D19")
howto(wb, C, ["1. Policy: your plan name, when the plan year starts, deductible, co-insurance, out-of-pocket maximum, monthly premium and any HSA/FSA balance.",
              "2. Expenses: one row per bill with person, provider, type, amount billed, claim number and claim status. When the claim settles add what insurance paid and any discount; what you owe and what's still to pay fill in. Mark whether you paid from your HSA/FSA and saved the receipt.",
              "3. By person: totals for each family member.",
              "4. Dashboard: billed, insurance paid, what you owe, money still due to providers, claims waiting or denied, premiums, total cost of care, progress to your out-of-pocket max, HSA/FSA left and missing receipts.",
              "5. Works with any insurer or none (leave insurance blank). Handy at tax time too. Delete the sample bills first. Not financial or medical advice."])
wb.save(OUT / "Medical-Expense-Claims-Tracker.xlsx")

# 5. Cycling training log
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); rd = wb.active; rd.title = "Rides"
title(rd, "Rides", "One row per ride. Speed, climbing rate and weekly totals work themselves out.")
header(rd, ["Date", "Ride / route", "Bike", "Type", "Distance (km)", "Moving time (h:mm)", "Elevation (m)", "Avg speed (km/h)", "Avg heart rate", "Avg power (W)", "Effort (1–10)", "m climbed per km", "Week starting", "Notes"],
       [11, 22, 12, 11, 12, 14, 12, 14, 12, 12, 11, 14, 12, 24])
routes = [("Commute", "Commute", 14, 90, 23), ("Lunch loop", "Endurance", 28, 260, 26), ("Hill repeats", "Intervals", 32, 720, 22), ("Sunday long ride", "Endurance", 85, 950, 25), ("Club chaingang", "Tempo", 48, 380, 31), ("Recovery spin", "Recovery", 20, 80, 21), ("Gravel adventure", "Gravel", 45, 640, 19)]
bikes = ["Road bike", "Gravel bike", "Commuter"]
r = 4
for d0 in range(300, -1, -1):
    d = today - dt.timedelta(days=d0); wk = d.weekday(); fit = 1 + (300 - d0) / 300 * 0.08
    opts = {0: [0], 1: [4], 2: [0, 2], 3: [1, 5], 4: [0], 5: [6, 3], 6: [3]}[wk]
    if d.month in (12, 1, 2) and random.random() < 0.35: continue
    if random.random() < 0.3: continue
    rt = routes[random.choice(opts)]; dist = round(rt[2] * random.uniform(0.9, 1.15), 1); spd = rt[4] * fit * random.uniform(0.94, 1.05) * (0.93 if d.month in (12, 1, 2) else 1)
    hrs = dist / spd
    rd[f"A{r}"] = d; rd[f"B{r}"] = rt[0]; rd[f"C{r}"] = "Gravel bike" if rt[1] == "Gravel" else ("Commuter" if rt[1] == "Commute" else "Road bike"); rd[f"D{r}"] = rt[1]; rd[f"E{r}"] = dist
    rd[f"F{r}"] = dt.time(int(hrs), int((hrs % 1) * 60)); rd[f"G{r}"] = int(rt[3] * random.uniform(0.85, 1.15)); rd[f"I{r}"] = random.randint(118, 128) if rt[1] in ("Recovery", "Commute") else random.randint(135, 158)
    rd[f"J{r}"] = random.randint(150, 175) if rt[1] in ("Recovery", "Commute") else random.randint(185, 240); rd[f"K{r}"] = {"Recovery": 3, "Commute": 4, "Endurance": 6, "Gravel": 6, "Tempo": 8, "Intervals": 9}[rt[1]]
    r += 1
dv(rd, '"Road bike,Gravel bike,Commuter,MTB,Indoor trainer"', "C4:C5000"); dv(rd, '"Endurance,Tempo,Intervals,Recovery,Commute,Gravel,Race,Indoor"', "D4:D5000")
for rr in range(4, 5001):
    rd[f"A{rr}"].number_format = "ddd dd mmm yy"; rd[f"F{rr}"].number_format = "[h]:mm"; rd[f"E{rr}"].number_format = "0.0"
    rd[f"H{rr}"] = f'=IF(OR(E{rr}="",N(F{rr})=0),"",E{rr}/(F{rr}*24))'; rd[f"L{rr}"] = f'=IF(OR(E{rr}="",N(E{rr})=0),"",N(G{rr})/E{rr})'; rd[f"M{rr}"] = f'=IF(A{rr}="","",A{rr}-WEEKDAY(A{rr},3))'
    rd[f"H{rr}"].number_format = "0.0"; rd[f"L{rr}"].number_format = "0.0"; rd[f"M{rr}"].number_format = "dd mmm"
rd.conditional_formatting.add("K4:K5000", ColorScaleRule(start_type="num", start_value=1, start_color="D3F9D8", end_type="num", end_value=10, end_color="FFA8A8"))
rd.freeze_panes = "C4"
gl = wb.create_sheet("Goals", 2); title(gl, "Goals", "Your targets. Progress is for the year picked on the Dashboard.")
inputs(gl, [("Distance goal this year (km)", 9000, "#,##0"), ("Climbing goal this year (m)", 100000, "#,##0"), ("Rides per week target", 4, "0"), ("Target event", "Gran Fondo (160 km)", None), ("Event date", dt.date(y + 1, 6, 14), "dd mmm yyyy"), ("FTP (watts, for reference)", 245, "0")], start=4, color="D3F9D8")
gl.column_dimensions["B"].width = 20
bk = wb.create_sheet("Bike care", 3); title(bk, "Bike care", "Distance since each part was replaced. Red means it's due.")
header(bk, ["Bike", "Part", "Replaced on", "Replace every (km)", "km since", "km left", "Notes"], [14, 18, 12, 16, 10, 10, 24], freeze=False)
for i, (b, p, dd, every) in enumerate([("Road bike", "Chain", 150, 3000), ("Road bike", "Tyres", 220, 4000), ("Road bike", "Brake pads", 90, 2500), ("Road bike", "Cassette", 300, 9000), ("Gravel bike", "Chain", 200, 2500), ("Gravel bike", "Tyres", 120, 3000), ("Commuter", "Chain", 260, 3000), ("Commuter", "Brake pads", 100, 1500)]):
    rr = 4 + i; bk[f"A{rr}"], bk[f"B{rr}"], bk[f"D{rr}"] = b, p, every; bk[f"C{rr}"] = today - dt.timedelta(days=dd)
for rr in range(4, 61):
    bk[f"C{rr}"].number_format = "dd mmm yy"
    bk[f"E{rr}"] = f'=IF(OR(A{rr}="",C{rr}=""),"",SUMIFS(Rides!$E$4:$E$5000,Rides!$C$4:$C$5000,A{rr},Rides!$A$4:$A$5000,">="&C{rr}))'; bk[f"F{rr}"] = f'=IF(E{rr}="","",D{rr}-E{rr})'
    bk[f"E{rr}"].number_format = bk[f"F{rr}"].number_format = "#,##0"
bk.conditional_formatting.add("F4:F60", FormulaRule(formula=['AND(F4<>"",F4<=200)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
dv(bk, '"Road bike,Gravel bike,Commuter,MTB,Indoor trainer"', "A4:A60")
wkly = wb.create_sheet("Weekly", 1); title(wkly, "Weekly totals", "The last 16 weeks, newest at the bottom.")
header(wkly, ["Week starting", "Rides", "Distance (km)", "Hours", "Elevation (m)", "Avg effort"], [14, 8, 13, 9, 13, 11], freeze=False)
for i in range(16):
    rr = 4 + i; wkly[f"A{rr}"] = f"=TODAY()-WEEKDAY(TODAY(),3)-{(15 - i) * 7}"; wkly[f"A{rr}"].number_format = "dd mmm"
    wkly[f"B{rr}"] = f"=COUNTIF(Rides!$M$4:$M$5000,A{rr})"; wkly[f"C{rr}"] = f"=SUMIFS(Rides!$E$4:$E$5000,Rides!$M$4:$M$5000,A{rr})"; wkly[f"D{rr}"] = f"=SUMIFS(Rides!$F$4:$F$5000,Rides!$M$4:$M$5000,A{rr})*24"
    wkly[f"E{rr}"] = f"=SUMIFS(Rides!$G$4:$G$5000,Rides!$M$4:$M$5000,A{rr})"; wkly[f"F{rr}"] = f'=IFERROR(AVERAGEIFS(Rides!$K$4:$K$5000,Rides!$M$4:$M$5000,A{rr}),0)'
    wkly[f"C{rr}"].number_format = "#,##0"; wkly[f"D{rr}"].number_format = "0.0"; wkly[f"E{rr}"].number_format = "#,##0"; wkly[f"F{rr}"].number_format = "0.0"
wkly.conditional_formatting.add("B4:B19", FormulaRule(formula=["B4>=Goals!$B$6"], fill=PatternFill("solid", fgColor="D3F9D8")))
db = wb.create_sheet("Dashboard", 0); title(db, "Cycling Dashboard", "Pick a year. Goals are on the Goals tab.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="D3F9D8"); db["A3"].font = Font(bold=True)
YR = 'Rides!$A$4:$A$5000,">="&DATE($B$3,1,1),Rides!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Rides", f"=COUNTIFS({YR})", "0"), ("Distance (km)", f"=SUMIFS(Rides!$E$4:$E$5000,{YR})", "#,##0"), ("Distance goal progress", "=IFERROR(B6/Goals!B4,0)", "0%"), ("Climbing (m)", f"=SUMIFS(Rides!$G$4:$G$5000,{YR})", "#,##0"),
          ("Climbing goal progress", "=IFERROR(B8/Goals!B5,0)", "0%"), ("Hours in the saddle", f"=SUMIFS(Rides!$F$4:$F$5000,{YR})*24", "#,##0"), ("Average speed (km/h)", "=IFERROR(B6/B10,0)", "0.0"),
          ("Longest ride (km)", f"=_xlfn.MAXIFS(Rides!$E$4:$E$5000,{YR})", "0.0"), ("Biggest climb (m)", f"=_xlfn.MAXIFS(Rides!$G$4:$G$5000,{YR})", "#,##0"), ("This week's distance (km)", "=Weekly!C19", "#,##0"),
          ("Average weekly km (last 8 weeks)", "=AVERAGE(Weekly!C12:C19)", "#,##0"), ("On pace for distance goal?", '=IF(B6>=Goals!B4*(TODAY()-DATE($B$3,1,1)+1)/365,"Yes, ahead","Behind by "&TEXT(Goals!B4*(TODAY()-DATE($B$3,1,1)+1)/365-B6,"#,##0")&" km")', "@"),
          ("Days to target event", "=MAX(0,Goals!B8-TODAY())", "0"), ("Parts due for replacement", '=COUNTIFS(\'Bike care\'!F4:F60,"<=200")', "0")], start=5, wa=34, wb_=22)
db["B6"].font = Font(bold=True, size=13, color=C)
for c_ in ("B7", "B9"): db.conditional_formatting.add(c_, DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="51CF66"))
months_table(db, 21, [("Distance", "#,##0", "SUMIFS(Rides!$E$4:$E$5000,Rides!$A$4:$A$5000,\">=\"&{m1},Rides!$A$4:$A$5000,\"<\"&{m2})"), ("Elevation", "#,##0", "SUMIFS(Rides!$G$4:$G$5000,Rides!$A$4:$A$5000,\">=\"&{m1},Rides!$A$4:$A$5000,\"<\"&{m2})"), ("Rides", "0", "COUNTIFS(Rides!$A$4:$A$5000,\">=\"&{m1},Rides!$A$4:$A$5000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Distance by month (km)"; bc.height = 7; bc.width = 17; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=21, max_row=33), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=22, max_row=33)); db.add_chart(bc, "E3")
lc = LineChart(); lc.title = "Weekly distance, last 16 weeks"; lc.height = 7; lc.width = 17; lc.legend = None
lc.add_data(Reference(wkly, min_col=3, min_row=3, max_row=19), titles_from_data=True); lc.set_categories(Reference(wkly, min_col=1, min_row=4, max_row=19)); db.add_chart(lc, "E18")
howto(wb, C, ["1. Rides: date, route, bike, type, distance, moving time (as h:mm, e.g. 1:45), elevation, heart rate, power and how hard it felt. Average speed, climbing per km and the week fill in.",
              "2. Weekly: rides, distance, hours, climbing and average effort for the last 16 weeks. Weeks that hit your rides-per-week target turn green.",
              "3. Goals: yearly distance and climbing targets, rides per week, your target event and date.",
              "4. Bike care: when each part was replaced and how often it should be. Kilometres since and left fill in from your rides; red means it's due.",
              "5. Dashboard: rides, distance and climbing with goal progress, hours, speed, longest ride, weekly averages, whether you're on pace, days to your event and parts due. Delete the sample rides first."])
wb.save(OUT / "Cycling-Training-Log.xlsx")
print("built 5")
