"""Round 23 spreadsheet products into products/. Run: python3 make_batch18.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(23)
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


# 1. Dog grooming business tracker
C = "AE3EC9"; title, header = kit(C); wb = Workbook(); sv = wb.active; sv.title = "Services"
title(sv, "Services & prices", "Price by dog size. Appointments look up the right price.")
header(sv, ["Service", "Small", "Medium", "Large", "Usual minutes", "Done this year", "Income this year"], [24, 9, 9, 9, 13, 13, 15], freeze=False)
svcs = [("Full groom", 40, 50, 65, 120), ("Bath & brush", 25, 32, 40, 60), ("Puppy intro", 20, 25, 30, 45), ("Nail trim", 8, 8, 10, 15), ("De-shedding treatment", 35, 45, 55, 90), ("Hand strip", 50, 65, 80, 150)]
for r, (a, b, c, d, e) in enumerate(svcs, 4):
    sv[f"A{r}"], sv[f"B{r}"], sv[f"C{r}"], sv[f"D{r}"], sv[f"E{r}"] = a, b, c, d, e
for r in range(4, 31):
    for x in "BCD": sv[f"{x}{r}"].number_format = M
    sv[f"F{r}"] = f'=IF(A{r}="","",COUNTIFS(Appointments!$D$4:$D$6000,A{r},Appointments!$K$4:$K$6000,"Done",Appointments!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'
    sv[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Appointments!$I$4:$I$6000,Appointments!$D$4:$D$6000,A{r},Appointments!$K$4:$K$6000,"Done",Appointments!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'; sv[f"G{r}"].number_format = M
cl = wb.create_sheet("Dogs", 0); title(cl, "Dogs & owners", "One row per dog. Next groom is worked out from the last one and how often they come.")
header(cl, ["Dog", "Owner", "Phone", "Breed", "Size", "Rebook every (weeks)", "Coat / temperament notes", "Vaccinations checked", "Last groom", "Next due", "Grooms this year", "Spent this year", "No-shows"], [12, 16, 14, 16, 8, 12, 26, 12, 11, 11, 11, 12, 9])
dogs = [("Bella", "Sarah K", "Cockapoo", "Medium", 6), ("Max", "Tom R", "Labrador", "Large", 10), ("Luna", "Priya S", "Shih Tzu", "Small", 5), ("Teddy", "Mark & Jen", "Cavapoo", "Small", 6), ("Bruno", "Ana M", "Springer Spaniel", "Medium", 8),
        ("Daisy", "Helen W", "Westie", "Small", 8), ("Rocky", "Dev P", "Golden Retriever", "Large", 8), ("Milo", "Chloe B", "Bichon Frise", "Small", 4), ("Poppy", "Liam O", "Border Terrier", "Small", 12), ("Archie", "Grace T", "Standard Poodle", "Large", 6)]
notes = ["Nervous of dryer", "Matting behind ears", "Lovely, easy", "Wriggly with nails", "Sensitive skin: oatmeal shampoo", "Teddy bear trim", "Sheds a lot", "Muzzle for nails"]
ap = wb.create_sheet("Appointments", 1); title(ap, "Appointments", "Price comes from Services and the dog's size. Mark each one Done, No-show or Cancelled.")
header(ap, ["Date", "Time", "Dog", "Service", "Size", "Price", "Extras", "Tip", "Total", "Paid by", "Status", "Notes"], [12, 7, 12, 22, 8, 9, 9, 8, 10, 10, 11, 22])
r = 4
for i, (dname, owner, breed, size, wk) in enumerate(dogs):
    cr = 4 + i; cl[f"A{cr}"], cl[f"B{cr}"], cl[f"D{cr}"], cl[f"E{cr}"], cl[f"F{cr}"] = dname, owner, breed, size, wk
    cl[f"C{cr}"] = f"07700 9{random.randint(10000, 99999)}"; cl[f"G{cr}"] = random.choice(notes); cl[f"H{cr}"] = "Yes"
    d = dt.date(y, 1, 3) + dt.timedelta(days=random.randint(0, 30))
    while d <= today + dt.timedelta(days=21):
        while d.weekday() == 6: d += dt.timedelta(days=1)
        svc = "Puppy intro" if dname == "Milo" and d.month < 3 else ("Hand strip" if breed in ("Border Terrier", "Westie") else ("Bath & brush" if random.random() < 0.3 else "Full groom"))
        ap[f"A{r}"] = d; ap[f"B{r}"] = random.choice(["09:00", "10:30", "12:00", "13:30", "15:00"]); ap[f"C{r}"] = dname; ap[f"D{r}"] = svc
        if d > today: ap[f"K{r}"] = "Booked"
        else:
            st = random.choices(["Done", "No-show", "Cancelled"], [30, 1, 1])[0]; ap[f"K{r}"] = st
            if st == "Done":
                ap[f"G{r}"] = random.choice([0, 0, 0, 5, 8]); ap[f"H{r}"] = random.choice([0, 0, 5, 5, 10]); ap[f"J{r}"] = random.choice(["Card", "Card", "Cash", "Bank transfer"])
        r += 1; d += dt.timedelta(weeks=wk)
dv(ap, "=Dogs!$A$4:$A$500", "C4:C6000"); dv(ap, "=Services!$A$4:$A$30", "D4:D6000"); dv(ap, '"Card,Cash,Bank transfer,Voucher"', "J4:J6000"); dv(ap, '"Booked,Done,No-show,Cancelled"', "K4:K6000")
dv(cl, '"Small,Medium,Large"', "E4:E500"); dv(cl, '"Yes,No"', "H4:H500")
for rr in range(4, 6001):
    ap[f"A{rr}"].number_format = "ddd dd mmm yy"
    ap[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Dogs!$A$4:$E$500,5,FALSE),"Medium"))'
    ap[f"F{rr}"] = f'=IF(OR(D{rr}="",E{rr}=""),"",IFERROR(INDEX(Services!$B$4:$D$30,MATCH(D{rr},Services!$A$4:$A$30,0),MATCH(E{rr},Services!$B$3:$D$3,0)),0))'
    ap[f"I{rr}"] = f'=IF(OR(F{rr}="",K{rr}="Cancelled",K{rr}="No-show"),"",F{rr}+N(G{rr})+N(H{rr}))'
    for x in "FGHI": ap[f"{x}{rr}"].number_format = M
for s_, col in [("Done", "D3F9D8"), ("Booked", "D0EBFF"), ("No-show", "FFC9C9"), ("Cancelled", "E9ECEF")]:
    ap.conditional_formatting.add("K4:K6000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
ap.freeze_panes = "D4"
for rr in range(4, 501):
    cl[f"I{rr}"] = f'=IF(OR(A{rr}="",COUNTIFS(Appointments!$C$4:$C$6000,A{rr},Appointments!$K$4:$K$6000,"Done")=0),"",_xlfn.MAXIFS(Appointments!$A$4:$A$6000,Appointments!$C$4:$C$6000,A{rr},Appointments!$K$4:$K$6000,"Done"))'
    cl[f"J{rr}"] = f'=IF(OR(I{rr}="",F{rr}=""),"",I{rr}+F{rr}*7)'
    cl[f"K{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Appointments!$C$4:$C$6000,A{rr},Appointments!$K$4:$K$6000,"Done",Appointments!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'
    cl[f"L{rr}"] = f'=IF(A{rr}="","",SUMIFS(Appointments!$I$4:$I$6000,Appointments!$C$4:$C$6000,A{rr},Appointments!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1)))'
    cl[f"M{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Appointments!$C$4:$C$6000,A{rr},Appointments!$K$4:$K$6000,"No-show"))'
    cl[f"I{rr}"].number_format = cl[f"J{rr}"].number_format = "dd mmm yy"; cl[f"L{rr}"].number_format = M
cl.conditional_formatting.add("J4:J500", FormulaRule(formula=['AND(J4<>"",J4<TODAY(),COUNTIFS(Appointments!$C$4:$C$6000,A4,Appointments!$K$4:$K$6000,"Booked")=0)'], font=Font(bold=True, color="C0392B")))
cl.conditional_formatting.add("H4:H500", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
ex = wb.create_sheet("Expenses", 3); title(ex, "Expenses", "Shampoo, blades, towels, rent, insurance, van.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr, (a, b, c, mth) in enumerate([("Shampoo & conditioner (bulk)", "Products", 85, 1), ("Clipper blades sharpened", "Equipment", 30, 2), ("Salon rent", "Rent", 350, 1), ("Salon rent", "Rent", 350, 4), ("Salon rent", "Rent", 350, 7), ("Salon rent", "Rent", 350, 10),
                                     ("Insurance", "Insurance", 180, 3), ("Towels", "Supplies", 40, 5), ("Dryer repair", "Equipment", 95, 6), ("Bandanas & bows", "Supplies", 25, 9), ("Shampoo & conditioner (bulk)", "Products", 90, 8), ("Booking app", "Software", 15, 11)], 4):
    if dt.date(y, mth, 1) <= today: ex[f"A{rr}"] = dt.date(y, mth, random.randint(2, 26)); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Products,Equipment,Supplies,Rent,Insurance,Software,Marketing,Van,Training,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Grooming Dashboard", "Pick a year. Only Done appointments count as income.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="F3D9FA"); db["A3"].font = Font(bold=True)
YA = 'Appointments!$A$4:$A$6000,">="&DATE($B$3,1,1),Appointments!$A$4:$A$6000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Grooms done", f'=COUNTIFS({YA},Appointments!$K$4:$K$6000,"Done")', "0"), ("Income (incl. tips)", f'=SUMIFS(Appointments!$I$4:$I$6000,{YA},Appointments!$K$4:$K$6000,"Done")', M), ("of which tips", f'=SUMIFS(Appointments!$H$4:$H$6000,{YA},Appointments!$K$4:$K$6000,"Done")', M),
          ("Expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Profit", "=B6-B8", M), ("Average per groom", "=IFERROR(B6/B5,0)", M), ("No-show rate", f'=IFERROR(COUNTIFS({YA},Appointments!$K$4:$K$6000,"No-show")/COUNTIFS({YA},Appointments!$K$4:$K$6000,"<>Booked",Appointments!$C$4:$C$6000,"<>"),0)', "0.0%"),
          ("Upcoming bookings", '=COUNTIFS(Appointments!A4:A6000,">="&TODAY(),Appointments!K4:K6000,"Booked")', "0"), ("Booked income ahead", '=SUMIFS(Appointments!F4:F6000,Appointments!A4:A6000,">="&TODAY(),Appointments!K4:K6000,"Booked")', M),
          ("Dogs overdue and not rebooked", '=SUMPRODUCT((Dogs!J4:J500<>"")*(Dogs!J4:J500<TODAY())*(COUNTIFS(Appointments!C4:C6000,Dogs!A4:A500,Appointments!K4:K6000,"Booked")=0))', "0"), ("Dogs on your books", "=COUNTA(Dogs!A4:A500)", "0")], start=5, wa=32)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 18, [("Grooms", "0", "COUNTIFS(Appointments!$A$4:$A$6000,\">=\"&{m1},Appointments!$A$4:$A$6000,\"<\"&{m2},Appointments!$K$4:$K$6000,\"Done\")"), ("Income", M, "SUMIFS(Appointments!$I$4:$I$6000,Appointments!$A$4:$A$6000,\">=\"&{m1},Appointments!$A$4:$A$6000,\"<\"&{m2},Appointments!$K$4:$K$6000,\"Done\")"), ("Expenses", M, "SUMIFS(Expenses!$D$4:$D$3000,Expenses!$A$4:$A$3000,\">=\"&{m1},Expenses!$A$4:$A$3000,\"<\"&{m2})"), ("Profit", M, "C{r}-D{r}")])
bc = BarChart(); bc.title = "Income and profit by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=3, min_row=18, max_row=30), titles_from_data=True); bc.add_data(Reference(db, min_col=5, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "G3")
pc = PieChart(); pc.title = "Income by service this year"; pc.height = 8; pc.width = 13
pc.add_data(Reference(sv, min_col=7, min_row=3, max_row=9), titles_from_data=True); pc.set_categories(Reference(sv, min_col=1, min_row=4, max_row=9)); db.add_chart(pc, "G18")
howto(wb, C, ["1. Services: your prices for small, medium and large dogs and usual minutes.",
              "2. Dogs: one row per dog with owner, phone, breed, size, how often they should come back, coat and temperament notes and whether vaccinations are checked. Last groom, next due (red when overdue and not rebooked), grooms, spend and no-shows fill in.",
              "3. Appointments: date, time, dog and service. Size and price fill in from the other tabs. Add extras and tips, how they paid, and mark each one Booked, Done, No-show or Cancelled.",
              "4. Expenses: products, equipment, rent, insurance, software and so on.",
              "5. Dashboard: grooms, income, tips, expenses, profit, average per groom, no-show rate, bookings ahead and dogs due a rebook. Delete the sample data first."])
wb.save(OUT / "Dog-Grooming-Business-Tracker.xlsx")

# 2. Vending machine route tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); mc = wb.active; mc.title = "Machines"
title(mc, "Machines & locations", "One row per machine. Commission is the share of sales you give the site host.")
header(mc, ["Machine ID", "Location", "Type", "Host commission %", "Machine cost", "Installed", "Last collection", "Days since", "Sales (all time)", "Profit (all time)", "Paid back?", "Sales per week"], [11, 22, 9, 13, 12, 11, 12, 10, 13, 13, 10, 12])
machines = [("VM-01", "Riverside Gym", "Snack", 0.15, 1800, 180), ("VM-02", "Riverside Gym", "Drink", 0.15, 2200, 150), ("VM-03", "Oak Tree Garage", "Combo", 0.10, 2600, 105), ("VM-04", "City College (Block B)", "Snack", 0.20, 1800, 230), ("VM-05", "Northgate Offices", "Combo", 0.10, 2600, 125), ("VM-06", "Sunnyside Car Wash", "Drink", 0.10, 2200, 80)]
for i, (a, b, c, d, e, _) in enumerate(machines):
    rr = 4 + i; mc[f"A{rr}"], mc[f"B{rr}"], mc[f"C{rr}"], mc[f"D{rr}"], mc[f"E{rr}"] = a, b, c, d, e; mc[f"F{rr}"] = today - dt.timedelta(days=random.randint(200, 420))
co = wb.create_sheet("Collections", 1); title(co, "Collections & restocks", "One row per visit: what you took out and what stock you put in.")
header(co, ["Date", "Machine", "Cash", "Card sales", "Total sales", "Stock restocked (cost)", "Commission", "Profit", "Notes"], [12, 11, 10, 11, 12, 15, 12, 11, 24])
r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    for i, (a, b, c, comm, cost, wk) in enumerate(machines):
        inst = mc[f"F{4 + i}"].value
        if d < inst + dt.timedelta(days=7) or (d - inst).days % (7 if wk > 140 else 14) != 0: continue
        if a == "VM-06" and d0 < 20: continue
        k = (1 if wk > 140 else 2); season = 0.8 if (a == "VM-04" and d.month in (7, 8)) else (1.2 if c == "Drink" and d.month in (6, 7, 8) else 1)
        tot = wk * k * season * random.uniform(0.8, 1.2); cardshare = random.uniform(0.45, 0.65)
        co[f"A{r}"] = d; co[f"B{r}"] = a; co[f"C{r}"] = round(tot * (1 - cardshare), 2); co[f"D{r}"] = round(tot * cardshare, 2); co[f"F{r}"] = round(tot * random.uniform(0.42, 0.5), 2)
        if random.random() < 0.06: co[f"I{r}"] = random.choice(["Coin mech jammed, cleared", "Swapped slow sellers", "Host asked for more water"])
        r += 1
dv(co, "=Machines!$A$4:$A$200", "B4:B10000")
for rr in range(4, 10001):
    co[f"A{rr}"].number_format = "dd mmm yy"
    co[f"E{rr}"] = f'=IF(B{rr}="","",N(C{rr})+N(D{rr}))'; co[f"G{rr}"] = f'=IF(B{rr}="","",E{rr}*IFERROR(VLOOKUP(B{rr},Machines!$A$4:$D$200,4,FALSE),0))'; co[f"H{rr}"] = f'=IF(B{rr}="","",E{rr}-N(F{rr})-G{rr})'
    for x in "CDEFGH": co[f"{x}{rr}"].number_format = M
co.freeze_panes = "C4"
for rr in range(4, 201):
    mc[f"G{rr}"] = f'=IF(OR(A{rr}="",COUNTIF(Collections!$B$4:$B$10000,A{rr})=0),"",_xlfn.MAXIFS(Collections!$A$4:$A$10000,Collections!$B$4:$B$10000,A{rr}))'
    mc[f"H{rr}"] = f'=IF(G{rr}="","",TODAY()-G{rr})'; mc[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Collections!$E$4:$E$10000,Collections!$B$4:$B$10000,A{rr}))'
    mc[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Collections!$H$4:$H$10000,Collections!$B$4:$B$10000,A{rr}))'; mc[f"K{rr}"] = f'=IF(A{rr}="","",IF(J{rr}>=N(E{rr}),"Yes",TEXT(J{rr}/MAX(1,N(E{rr})),"0%")))'
    mc[f"L{rr}"] = f'=IF(OR(A{rr}="",G{rr}=""),"",I{rr}/MAX(1,(G{rr}-F{rr})/7))'
    mc[f"D{rr}"].number_format = "0%"; mc[f"F{rr}"].number_format = mc[f"G{rr}"].number_format = "dd mmm yy"
    for x in "EIJL": mc[f"{x}{rr}"].number_format = M
mc.conditional_formatting.add("H4:H200", FormulaRule(formula=['AND(H4<>"",H4>14)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
mc.conditional_formatting.add("K4:K200", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
dv(mc, '"Snack,Drink,Combo,Coffee,Other"', "C4:C200")
pr = wb.create_sheet("Products", 2); title(pr, "Products & margins", "What you stock, what it costs and what it sells for.")
header(pr, ["Product", "Type", "Cost per unit", "Sell price", "Margin", "Margin %", "Units per case", "Case price"], [22, 9, 12, 10, 9, 10, 13, 11], freeze=False)
for rr, (a, b, c, d, u) in enumerate([("Crisps (35g)", "Snack", 0.38, 1.20, 32), ("Chocolate bar", "Snack", 0.55, 1.50, 24), ("Protein bar", "Snack", 1.10, 2.50, 12), ("Cereal bar", "Snack", 0.35, 1.00, 24), ("Cola (500ml)", "Drink", 0.62, 1.80, 24),
                                     ("Still water (500ml)", "Drink", 0.18, 1.00, 24), ("Energy drink", "Drink", 0.75, 2.00, 24), ("Sports drink", "Drink", 0.70, 1.90, 12), ("Biscuits", "Snack", 0.40, 1.20, 30)], 4):
    pr[f"A{rr}"], pr[f"B{rr}"], pr[f"C{rr}"], pr[f"D{rr}"], pr[f"G{rr}"] = a, b, c, d, u
for rr in range(4, 101):
    pr[f"E{rr}"] = f'=IF(A{rr}="","",D{rr}-C{rr})'; pr[f"F{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",E{rr}/D{rr})'; pr[f"H{rr}"] = f'=IF(A{rr}="","",C{rr}*G{rr})'
    for x in "CDEH": pr[f"{x}{rr}"].number_format = M
    pr[f"F{rr}"].number_format = "0%"
pr.conditional_formatting.add("F4:F100", ColorScaleRule(start_type="num", start_value=0.4, start_color="FFC9C9", end_type="num", end_value=0.8, end_color="B2F2BB"))
ex = wb.create_sheet("Expenses", 3); title(ex, "Other expenses", "Fuel, repairs, card reader fees, insurance. (Stock and commission are on Collections.)")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr, (a, b, c, dd) in enumerate([("Card reader fees", "Card fees", 22, 300), ("Van fuel", "Fuel", 70, 280), ("Public liability insurance", "Insurance", 150, 260), ("Van fuel", "Fuel", 72, 200), ("Coin mech repair", "Repairs", 85, 170), ("Card reader fees", "Card fees", 31, 150),
                                      ("Van fuel", "Fuel", 75, 120), ("Card reader fees", "Card fees", 35, 60), ("Van fuel", "Fuel", 74, 40), ("Spiral replacement", "Repairs", 28, 25)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=dd); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Fuel,Repairs,Card fees,Insurance,Machine purchase,Software,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Vending Dashboard", "Pick a year. Profit is after stock, commission and other expenses.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFE8CC"); db["A3"].font = Font(bold=True)
YC = 'Collections!$A$4:$A$10000,">="&DATE($B$3,1,1),Collections!$A$4:$A$10000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Total sales", f"=SUMIFS(Collections!$E$4:$E$10000,{YC})", M), ("Stock cost", f"=SUMIFS(Collections!$F$4:$F$10000,{YC})", M), ("Commission to hosts", f"=SUMIFS(Collections!$G$4:$G$10000,{YC})", M),
          ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Profit", "=B5-B6-B7-B8", M), ("Profit margin", "=IFERROR(B9/B5,0)", "0%"), ("Card share of sales", f"=IFERROR(SUMIFS(Collections!$D$4:$D$10000,{YC})/B5,0)", "0%"),
          ("Machines", "=COUNTA(Machines!A4:A200)", "0"), ("Best machine (all time profit)", '=IFERROR(INDEX(Machines!A4:A200,MATCH(MAX(Machines!J4:J200),Machines!J4:J200,0))&" · "&INDEX(Machines!B4:B200,MATCH(MAX(Machines!J4:J200),Machines!J4:J200,0)),"")', "@"),
          ("Machines not visited in 14+ days", '=COUNTIFS(Machines!H4:H200,">14")', "0"), ("Machines paid back", '=COUNTIF(Machines!K4:K200,"Yes")', "0"), ("Total invested in machines", "=SUM(Machines!E4:E200)", M)], start=5, wa=34, wb_=24)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 19, [("Sales", M, "SUMIFS(Collections!$E$4:$E$10000,Collections!$A$4:$A$10000,\">=\"&{m1},Collections!$A$4:$A$10000,\"<\"&{m2})"), ("Profit", M, "SUMIFS(Collections!$H$4:$H$10000,Collections!$A$4:$A$10000,\">=\"&{m1},Collections!$A$4:$A$10000,\"<\"&{m2})-SUMIFS(Expenses!$D$4:$D$3000,Expenses!$A$4:$A$3000,\">=\"&{m1},Expenses!$A$4:$A$3000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Sales and profit by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, min_row=19, max_row=31), titles_from_data=True); bc.add_data(Reference(db, min_col=3, min_row=19, max_row=31), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Profit by machine (all time)"; bc2.height = 7; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(mc, min_col=10, min_row=3, max_row=9), titles_from_data=True); bc2.set_categories(Reference(mc, min_col=1, min_row=4, max_row=9)); db.add_chart(bc2, "E18")
howto(wb, C, ["1. Machines: ID, location, type, the host's commission %, what the machine cost and when it went in. Last collection, days since (red after 14), sales, profit, payback and sales per week fill in.",
              "2. Collections: one row per visit with cash and card taken and the cost of the stock you put back in. Commission and profit are worked out.",
              "3. Products: cost and sell price for everything you stock, with margin % coloured from low (red) to high (green).",
              "4. Expenses: fuel, repairs, card reader fees and insurance.",
              "5. Dashboard: sales, stock cost, commission, profit, margin, card share, best machine, machines that need a visit and how many have paid for themselves. Delete the sample data first."])
wb.save(OUT / "Vending-Machine-Route-Tracker.xlsx")

# 3. Home bakery order tracker
C = "D6336C"; title, header = kit(C); wb = Workbook(); mn = wb.active; mn.title = "Menu"
title(mn, "Menu & costs", "Your bakes, prices and ingredient cost. Orders look up the price.")
header(mn, ["Item", "Price", "Ingredient cost", "Packaging", "Hours to make", "Profit", "Margin %", "Profit per hour", "Orders this year", "Revenue this year"], [26, 9, 13, 10, 12, 9, 10, 13, 13, 15], freeze=False)
menu = [("Celebration cake (6\")", 45, 9.5, 2.5, 3), ("Celebration cake (8\")", 65, 14, 3, 4), ("Tiered wedding cake", 280, 55, 12, 14), ("Cupcakes (box of 12)", 28, 6, 2.5, 1.5), ("Brownies (box of 9)", 18, 4.5, 1.5, 1),
        ("Cookie box (12)", 16, 3.5, 1.5, 1), ("Sourdough loaf", 6, 1.2, 0.3, 0.5), ("Cinnamon buns (6)", 14, 3, 1, 1.2), ("Custom biscuits (dozen)", 30, 4, 3, 2.5)]
for r, (a, b, c, d, e) in enumerate(menu, 4): mn[f"A{r}"], mn[f"B{r}"], mn[f"C{r}"], mn[f"D{r}"], mn[f"E{r}"] = a, b, c, d, e
for r in range(4, 61):
    mn[f"F{r}"] = f'=IF(A{r}="","",B{r}-C{r}-D{r})'; mn[f"G{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",F{r}/B{r})'; mn[f"H{r}"] = f'=IF(OR(A{r}="",N(E{r})=0),"",F{r}/E{r})'
    mn[f"I{r}"] = f'=IF(A{r}="","",SUMIFS(Orders!$F$4:$F$5000,Orders!$E$4:$E$5000,A{r},Orders!$L$4:$L$5000,"<>Cancelled",Orders!$B$4:$B$5000,">="&DATE(YEAR(TODAY()),1,1)))'
    mn[f"J{r}"] = f'=IF(A{r}="","",SUMIFS(Orders!$I$4:$I$5000,Orders!$E$4:$E$5000,A{r},Orders!$B$4:$B$5000,">="&DATE(YEAR(TODAY()),1,1)))'
    for x in "BCDFHJ": mn[f"{x}{r}"].number_format = M
    mn[f"G{r}"].number_format = "0%"
mn.conditional_formatting.add("H4:H60", ColorScaleRule(start_type="num", start_value=5, start_color="FFC9C9", end_type="num", end_value=20, end_color="B2F2BB"))
od = wb.create_sheet("Orders", 0); title(od, "Orders", "One row per order. Due within 3 days turns yellow; balance owing on collected orders turns red.")
header(od, ["Ordered", "Due", "Customer", "Phone", "Item", "Qty", "Price", "Extras", "Total", "Paid so far", "Balance", "Status", "Collect / deliver", "Flavour, design & allergies", "Days to go", "Ingredient cost", "Profit"],
       [11, 12, 16, 13, 24, 6, 9, 8, 10, 9, 9, 11, 12, 30, 9, 12, 10])
names = ["Amy Lee", "Ben Ford", "Cara Diaz", "Dan Moss", "Ella Shah", "Finn Hart", "Gina Rossi", "Harry Cole", "Isla Ng", "Jack Bell", "Kim Park", "Laura Price", "Mia Stone", "Noah Reid", "Olivia Tan", "Pete Ward"]
details = ["Vanilla sponge, pink buttercream, 'Happy 30th'", "Chocolate fudge, gold drip", "Lemon drizzle, nut free", "Red velvet, unicorn theme", "Vegan, dairy free", "Football theme, name 'Leo'", "Carrot cake, no walnuts", "Salted caramel", "Gluten free please", "Mixed flavours", "Number 5 toppers", "Corporate logo biscuits"]
r = 4
for d0 in range(330, -45, -1):
    due = today - dt.timedelta(days=d0)
    if due.weekday() not in (4, 5, 6) or random.random() < 0.35: continue
    for _ in range(random.choice([1, 1, 2, 3]) + (2 if due.month == 12 and due.day > 15 else 0)):
        it = random.choices(menu, [6, 4, 0.4, 5, 4, 3, 3, 3, 1.5])[0]
        od[f"A{r}"] = due - dt.timedelta(days=random.randint(5, 30) if "wedding" not in it[0] else 120); od[f"B{r}"] = due; od[f"C{r}"] = random.choice(names); od[f"D{r}"] = f"07700 9{random.randint(10000, 99999)}"; od[f"E{r}"] = it[0]
        od[f"F{r}"] = random.choice([1, 1, 1, 2]) if it[1] < 30 else 1; od[f"H{r}"] = random.choice([0, 0, 0, 5, 10]) if "cake" in it[0] else 0
        od[f"J{r}"] = round(it[1] * 0.3) if it[1] >= 28 else 0; od[f"M{r}"] = random.choice(["Collect", "Collect", "Deliver"]); od[f"N{r}"] = random.choice(details) if it[1] >= 28 else ""
        if d0 > 0: od[f"L{r}"] = random.choices(["Collected", "Cancelled"], [25, 1])[0]
        elif d0 > -3: od[f"L{r}"] = "Baking"
        else: od[f"L{r}"] = random.choice(["Confirmed", "Confirmed", "Enquiry"])
        if od[f"L{r}"].value == "Collected": od[f"J{r}"] = "=I{0}".format(r) if random.random() < 0.96 else od[f"J{r}"].value
        r += 1
dv(od, "=Menu!$A$4:$A$60", "E4:E5000"); dv(od, '"Enquiry,Confirmed,Baking,Collected,Cancelled"', "L4:L5000"); dv(od, '"Collect,Deliver"', "M4:M5000")
for rr in range(4, 5001):
    od[f"A{rr}"].number_format = "dd mmm yy"; od[f"B{rr}"].number_format = "ddd dd mmm yy"
    od[f"G{rr}"] = f'=IF(E{rr}="","",IFERROR(VLOOKUP(E{rr},Menu!$A$4:$B$60,2,FALSE),0))'; od[f"I{rr}"] = f'=IF(OR(E{rr}="",L{rr}="Cancelled"),"",G{rr}*IF(F{rr}="",1,F{rr})+N(H{rr}))'
    od[f"K{rr}"] = f'=IF(I{rr}="","",I{rr}-N(J{rr}))'; od[f"O{rr}"] = f'=IF(OR(B{rr}="",L{rr}="Collected",L{rr}="Cancelled"),"",B{rr}-TODAY())'
    od[f"P{rr}"] = f'=IF(I{rr}="","",IF(F{rr}="",1,F{rr})*IFERROR(VLOOKUP(E{rr},Menu!$A$4:$D$60,3,FALSE)+VLOOKUP(E{rr},Menu!$A$4:$D$60,4,FALSE),0))'; od[f"Q{rr}"] = f'=IF(I{rr}="","",I{rr}-P{rr})'
    for x in "GHIJKPQ": od[f"{x}{rr}"].number_format = M
od.conditional_formatting.add("A4:Q5000", FormulaRule(formula=['AND($O4<>"",$O4>=0,$O4<=3)'], fill=PatternFill("solid", fgColor="FFF3BF")))
od.conditional_formatting.add("K4:K5000", FormulaRule(formula=['AND($L4="Collected",N($K4)>0)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
for s_, col in [("Collected", "D3F9D8"), ("Confirmed", "D0EBFF"), ("Baking", "FFE8CC"), ("Enquiry", "F1F3F5"), ("Cancelled", "E9ECEF")]:
    od.conditional_formatting.add("L4:L5000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
od.freeze_panes = "D4"
cu = wb.create_sheet("Customers", 2); title(cu, "Regular customers", "Type a name in column A to see their history.")
header(cu, ["Customer", "Orders", "Spent", "Last order due", "Notes / allergies"], [18, 9, 11, 14, 30], freeze=False)
for i, n in enumerate(names): cu[f"A{4 + i}"] = n
for rr in range(4, 301):
    cu[f"B{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Orders!$C$4:$C$5000,A{rr},Orders!$L$4:$L$5000,"<>Cancelled"))'; cu[f"C{rr}"] = f'=IF(A{rr}="","",SUMIFS(Orders!$I$4:$I$5000,Orders!$C$4:$C$5000,A{rr}))'
    cu[f"D{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",_xlfn.MAXIFS(Orders!$B$4:$B$5000,Orders!$C$4:$C$5000,A{rr},Orders!$L$4:$L$5000,"<>Cancelled"))'; cu[f"C{rr}"].number_format = M; cu[f"D{rr}"].number_format = "dd mmm yy"
ex = wb.create_sheet("Expenses", 3); title(ex, "Other expenses", "Equipment, boards, boxes in bulk, hygiene course, market stalls. Ingredients are costed per order.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr, (a, b, c, dd) in enumerate([("Stand mixer", "Equipment", 320, 300), ("Food hygiene certificate", "Training", 25, 290), ("Cake boards & boxes (bulk)", "Packaging", 60, 250), ("Instagram ads", "Marketing", 30, 200), ("Cake tins set", "Equipment", 45, 150),
                                      ("Christmas market stall", "Market fees", 40, 20), ("Product insurance", "Insurance", 110, 280), ("Instagram ads", "Marketing", 30, 60)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=dd); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Equipment,Packaging,Marketing,Training,Insurance,Market fees,Delivery,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Bakery Dashboard", "Pick a year. Orders count by their due date; cancelled orders are left out.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFDEEB"); db["A3"].font = Font(bold=True)
YO = 'Orders!$B$4:$B$5000,">="&DATE($B$3,1,1),Orders!$B$4:$B$5000,"<"&DATE($B$3+1,1,1),Orders!$L$4:$L$5000,"<>Cancelled",Orders!$L$4:$L$5000,"<>Enquiry"'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Orders", f'=COUNTIFS({YO},Orders!$E$4:$E$5000,"<>")', "0"), ("Revenue", f"=SUMIFS(Orders!$I$4:$I$5000,{YO})", M), ("Ingredients & packaging", f"=SUMIFS(Orders!$P$4:$P$5000,{YO})", M), ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M),
          ("Profit", "=B6-B7-B8", M), ("Average order", "=IFERROR(B6/B5,0)", M), ("Orders due in the next 7 days", '=COUNTIFS(Orders!B4:B5000,">="&TODAY(),Orders!B4:B5000,"<="&TODAY()+7,Orders!L4:L5000,"<>Cancelled")', "0"),
          ("Paid upfront for upcoming orders", '=SUMIFS(Orders!J4:J5000,Orders!B4:B5000,">="&TODAY(),Orders!L4:L5000,"<>Cancelled")', M), ("Balances to collect on upcoming orders", '=SUMIFS(Orders!K4:K5000,Orders!B4:B5000,">="&TODAY(),Orders!L4:L5000,"<>Cancelled")', M),
          ("Owed on collected orders", '=SUMIFS(Orders!K4:K5000,Orders!L4:L5000,"Collected")', M), ("Open enquiries", '=COUNTIF(Orders!L4:L5000,"Enquiry")', "0"),
          ("Best seller this year", '=IFERROR(INDEX(Menu!A4:A60,MATCH(MAX(Menu!J4:J60),Menu!J4:J60,0)),"")', "@")], start=5, wa=36, wb_=22)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 19, [("Orders", "0", "COUNTIFS(Orders!$B$4:$B$5000,\">=\"&{m1},Orders!$B$4:$B$5000,\"<\"&{m2},Orders!$L$4:$L$5000,\"<>Cancelled\",Orders!$L$4:$L$5000,\"<>Enquiry\",Orders!$E$4:$E$5000,\"<>\")"), ("Revenue", M, "SUMIFS(Orders!$I$4:$I$5000,Orders!$B$4:$B$5000,\">=\"&{m1},Orders!$B$4:$B$5000,\"<\"&{m2},Orders!$L$4:$L$5000,\"<>Enquiry\")"), ("Profit", M, "SUMIFS(Orders!$Q$4:$Q$5000,Orders!$B$4:$B$5000,\">=\"&{m1},Orders!$B$4:$B$5000,\"<\"&{m2},Orders!$L$4:$L$5000,\"<>Enquiry\")-SUMIFS(Expenses!$D$4:$D$3000,Expenses!$A$4:$A$3000,\">=\"&{m1},Expenses!$A$4:$A$3000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Revenue and profit by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=3, min_row=19, max_row=31), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=19, max_row=31), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Revenue by bake this year"; bc2.height = 8; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(mn, min_col=10, min_row=3, max_row=12), titles_from_data=True); bc2.set_categories(Reference(mn, min_col=1, min_row=4, max_row=12)); db.add_chart(bc2, "E18")
howto(wb, C, ["1. Menu: each bake with price, ingredient and packaging cost and hours to make. Profit, margin and profit per hour show which bakes are worth it.",
              "2. Orders: date ordered, due date, customer, item, quantity, extras, amount paid so far (deposit), status, collect or deliver, and flavour, design and allergy notes. Total, balance, days to go and profit fill in. Orders due within 3 days turn yellow; money still owed on collected orders turns red.",
              "3. Customers: type a name to see how often they order and what they've spent.",
              "4. Expenses: equipment, packaging in bulk, marketing, training, insurance, market stalls.",
              "5. Dashboard: orders, revenue, costs, profit, average order, what's due this week, money paid upfront, balances to collect and your best seller. Delete the sample orders first."])
wb.save(OUT / "Home-Bakery-Order-Tracker.xlsx")

# 4. Equipment rental tracker
C = "0C8599"; title, header = kit(C); wb = Workbook(); inv = wb.active; inv.title = "Inventory"
title(inv, "Inventory", "Everything you hire out. Out now and available update from Bookings.")
header(inv, ["Item", "Category", "Qty owned", "Day rate", "Week rate", "Deposit", "Purchase cost", "Hires", "Hire income", "Paid back", "Out now", "Available now", "Maintenance cost"], [24, 13, 10, 9, 10, 9, 13, 8, 12, 10, 9, 12, 14], freeze=False)
items = [("Carpet cleaner", "Cleaning", 2, 25, 90, 50, 450), ("Pressure washer", "Cleaning", 2, 30, 110, 75, 380), ("Tile cutter", "Tools", 1, 20, 70, 50, 220), ("SDS hammer drill", "Tools", 2, 18, 60, 50, 190), ("Mini digger (1.5t)", "Plant", 1, 140, 520, 300, 14500),
         ("Garden rotavator", "Garden", 1, 35, 120, 75, 600), ("Scaffold tower", "Access", 2, 40, 140, 100, 900), ("Party gazebo (6x3m)", "Events", 3, 45, 150, 50, 280), ("Projector & screen", "Events", 1, 35, 110, 100, 650)]
for r, it in enumerate(items, 4):
    for x, v in zip("ABCDEFG", it): inv[f"{x}{r}"] = v
bk = wb.create_sheet("Bookings", 0); title(bk, "Bookings", "Hire charge uses the week rate when it works out cheaper. Overdue returns turn red.")
header(bk, ["Booked", "Customer", "Phone", "Item", "Qty", "Start", "End", "Days", "Hire charge", "Deposit taken", "Status", "Deposit returned?", "Damage / extra charge", "Total income", "Paid?", "Notes"],
       [11, 16, 13, 22, 6, 11, 11, 7, 11, 11, 11, 12, 13, 12, 8, 22])
custs = ["J. Patel", "Hill Builders", "S. Green", "M. Novak", "Bright Events", "T. Owens", "K. Adeyemi", "R. Murphy", "L. Fischer", "Home Fix Ltd", "A. Costa", "P. Byrne"]
r = 4
for d0 in range(330, -21, -1):
    st = today - dt.timedelta(days=d0)
    for _ in range(random.choice([0, 0, 0, 1, 1]) + (1 if st.month in (4, 5, 6, 7, 8) and random.random() < 0.3 else 0)):
        it = random.choices(items, [4, 5, 2, 3, 1, 2, 2, 3, 1])[0]
        if it[1] == "Events" and st.weekday() not in (4, 5): continue
        days = random.choice([1, 1, 2, 2, 3, 7]) if it[1] != "Plant" else random.choice([2, 3, 5, 7, 14])
        bk[f"A{r}"] = st - dt.timedelta(days=random.randint(1, 14)); bk[f"B{r}"] = random.choice(custs); bk[f"C{r}"] = f"07700 9{random.randint(10000, 99999)}"; bk[f"D{r}"] = it[0]; bk[f"E{r}"] = 1 if it[2] == 1 else random.choice([1, 1, 2])
        bk[f"F{r}"] = st; bk[f"G{r}"] = st + dt.timedelta(days=days - 1); bk[f"J{r}"] = it[5] * bk[f"E{r}"].value
        end = bk[f"G{r}"].value
        if st > today: bk[f"K{r}"] = "Reserved"
        elif end >= today or (end >= today - dt.timedelta(days=3) and random.random() < 0.3): bk[f"K{r}"] = "Out"
        else:
            bk[f"K{r}"] = random.choices(["Returned", "Cancelled"], [30, 1])[0]
            if bk[f"K{r}"].value == "Returned":
                dmg = random.random() < 0.06; bk[f"M{r}"] = random.choice([15, 25, 40]) if dmg else None; bk[f"L{r}"] = "Part" if dmg else "Yes"; bk[f"O{r}"] = "Yes"
                if dmg: bk[f"P{r}"] = random.choice(["Returned dirty: cleaning fee", "Blade damaged", "Late return: extra day"])
        if bk[f"K{r}"].value in ("Out", "Reserved"): bk[f"O{r}"] = random.choice(["Yes", "No"])
        r += 1
dv(bk, "=Inventory!$A$4:$A$200", "D4:D8000"); dv(bk, '"Reserved,Out,Returned,Cancelled"', "K4:K8000"); dv(bk, '"Yes,Part,No,Kept"', "L4:L8000"); dv(bk, '"Yes,No"', "O4:O8000")
for rr in range(4, 8001):
    for x in "AFG": bk[f"{x}{rr}"].number_format = "dd mmm yy"
    bk[f"H{rr}"] = f'=IF(OR(F{rr}="",G{rr}=""),"",G{rr}-F{rr}+1)'
    bk[f"I{rr}"] = f'=IF(OR(D{rr}="",H{rr}="",K{rr}="Cancelled"),"",IF(E{rr}="",1,E{rr})*MIN(H{rr}*IFERROR(VLOOKUP(D{rr},Inventory!$A$4:$E$200,4,FALSE),0),ROUNDUP(H{rr}/7,0)*IFERROR(VLOOKUP(D{rr},Inventory!$A$4:$E$200,5,FALSE),0)))'
    bk[f"N{rr}"] = f'=IF(I{rr}="","",I{rr}+N(M{rr}))'
    for x in "IJMN": bk[f"{x}{rr}"].number_format = M
bk.conditional_formatting.add("A4:P8000", FormulaRule(formula=['AND($K4="Out",$G4<TODAY())'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
for s_, col in [("Returned", "D3F9D8"), ("Out", "FFE8CC"), ("Reserved", "D0EBFF"), ("Cancelled", "E9ECEF")]:
    bk.conditional_formatting.add("K4:K8000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
bk.freeze_panes = "E4"
mt = wb.create_sheet("Maintenance", 2); title(mt, "Maintenance & repairs", "Servicing, PAT tests, repairs and replacement parts.")
header(mt, ["Date", "Item", "Work done", "Cost", "Next due"], [11, 22, 30, 10, 11])
for rr, (dd, it, w, c, nxt) in enumerate([(300, "Mini digger (1.5t)", "Annual service", 380, 365), (280, "Carpet cleaner", "PAT test (all electrics)", 60, 365), (200, "Pressure washer", "New hose & lance", 45, None), (150, "Mini digger (1.5t)", "Replaced track", 420, None),
                                          (120, "Garden rotavator", "Service & new tines", 70, 365), (90, "Scaffold tower", "Safety inspection", 50, 180), (40, "Tile cutter", "New cutting wheel", 22, None)], 4):
    mt[f"A{rr}"] = today - dt.timedelta(days=dd); mt[f"B{rr}"], mt[f"C{rr}"], mt[f"D{rr}"] = it, w, c
    if nxt: mt[f"E{rr}"] = mt[f"A{rr}"].value + dt.timedelta(days=nxt)
dv(mt, "=Inventory!$A$4:$A$200", "B4:B3000")
for rr in range(4, 3001): mt[f"A{rr}"].number_format = mt[f"E{rr}"].number_format = "dd mmm yy"; mt[f"D{rr}"].number_format = M
mt.conditional_formatting.add("E4:E3000", FormulaRule(formula=['AND(E4<>"",E4<=TODAY()+14)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
for r in range(4, 201):
    inv[f"H{r}"] = f'=IF(A{r}="","",COUNTIFS(Bookings!$D$4:$D$8000,A{r},Bookings!$K$4:$K$8000,"<>Cancelled"))'; inv[f"I{r}"] = f'=IF(A{r}="","",SUMIFS(Bookings!$N$4:$N$8000,Bookings!$D$4:$D$8000,A{r}))'
    inv[f"J{r}"] = f'=IF(OR(A{r}="",N(G{r})=0),"",I{r}/G{r})'; inv[f"K{r}"] = f'=IF(A{r}="","",SUMIFS(Bookings!$E$4:$E$8000,Bookings!$D$4:$D$8000,A{r},Bookings!$K$4:$K$8000,"Out"))'
    inv[f"L{r}"] = f'=IF(A{r}="","",C{r}-K{r})'; inv[f"M{r}"] = f'=IF(A{r}="","",SUMIFS(Maintenance!$D$4:$D$3000,Maintenance!$B$4:$B$3000,A{r}))'
    for x in "DEFGIM": inv[f"{x}{r}"].number_format = M
    inv[f"J{r}"].number_format = "0%"
inv.conditional_formatting.add("J4:J200", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="3BC9DB"))
inv.conditional_formatting.add("L4:L200", FormulaRule(formula=['AND(L4<>"",L4<=0)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
dv(inv, '"Tools,Cleaning,Garden,Plant,Access,Events,Party,Camping,Other"', "B4:B200")
db = wb.create_sheet("Dashboard", 0); title(db, "Rental Dashboard", "Pick a year. Hires count by their start date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="C5F6FA"); db["A3"].font = Font(bold=True)
YB = 'Bookings!$F$4:$F$8000,">="&DATE($B$3,1,1),Bookings!$F$4:$F$8000,"<"&DATE($B$3+1,1,1),Bookings!$K$4:$K$8000,"<>Cancelled"'; YM = 'Maintenance!$A$4:$A$3000,">="&DATE($B$3,1,1),Maintenance!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Hires", f'=COUNTIFS({YB},Bookings!$D$4:$D$8000,"<>")', "0"), ("Hire income", f"=SUMIFS(Bookings!$I$4:$I$8000,{YB})", M), ("Damage & extra charges", f"=SUMIFS(Bookings!$M$4:$M$8000,{YB})", M), ("Maintenance & repairs", f"=SUMIFS(Maintenance!$D$4:$D$3000,{YM})", M),
          ("Profit (before buying kit)", "=B6+B7-B8", M), ("Average hire", "=IFERROR((B6+B7)/B5,0)", M), ("Items out now", '=COUNTIF(Bookings!K4:K8000,"Out")', "0"), ("Overdue returns", '=COUNTIFS(Bookings!K4:K8000,"Out",Bookings!G4:G8000,"<"&TODAY())', "0"),
          ("Deposits held", '=SUMIFS(Bookings!J4:J8000,Bookings!K4:K8000,"Out")+SUMIFS(Bookings!J4:J8000,Bookings!K4:K8000,"Reserved")', M), ("Unpaid hires", '=SUMIFS(Bookings!N4:N8000,Bookings!O4:O8000,"<>Yes")', M),
          ("Upcoming reservations", '=COUNTIF(Bookings!K4:K8000,"Reserved")', "0"), ("Kit paid back overall", "=IFERROR(SUM(Inventory!I4:I200)/SUM(Inventory!G4:G200),0)", "0%"),
          ("Top earner (all time)", '=IFERROR(INDEX(Inventory!A4:A200,MATCH(MAX(Inventory!I4:I200),Inventory!I4:I200,0)),"")', "@")], start=5, wa=30, wb_=20)
db["B9"].font = Font(bold=True, size=13, color=C); db.conditional_formatting.add("B12", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="C0392B")))
months_table(db, 20, [("Hires", "0", "COUNTIFS(Bookings!$F$4:$F$8000,\">=\"&{m1},Bookings!$F$4:$F$8000,\"<\"&{m2},Bookings!$K$4:$K$8000,\"<>Cancelled\",Bookings!$D$4:$D$8000,\"<>\")"), ("Income", M, "SUMIFS(Bookings!$N$4:$N$8000,Bookings!$F$4:$F$8000,\">=\"&{m1},Bookings!$F$4:$F$8000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Hire income by month"; bc.height = 7; bc.width = 17; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Income by item (all time)"; bc2.height = 8; bc2.width = 17; bc2.legend = None
bc2.add_data(Reference(inv, min_col=9, min_row=3, max_row=12), titles_from_data=True); bc2.set_categories(Reference(inv, min_col=1, min_row=4, max_row=12)); db.add_chart(bc2, "E18")
howto(wb, C, ["1. Inventory: each item with category, how many you own, day and week rates, deposit and what it cost. Hires, income, % paid back, out now, available now (red when none left) and maintenance cost fill in.",
              "2. Bookings: customer, item, quantity, start and end dates, deposit and status (Reserved, Out, Returned, Cancelled). Days and hire charge are worked out, using the week rate when cheaper. Add damage or extra charges. Overdue returns turn red.",
              "3. Maintenance: servicing, safety checks and repairs with the next due date (red within 2 weeks).",
              "4. Dashboard: hires, income, charges, maintenance, profit, items out, overdue returns, deposits held, unpaid hires and how much of your kit has paid for itself.",
              "5. Works for tool hire, party and event hire, camera gear, camping kit and more. Delete the sample data first."])
wb.save(OUT / "Equipment-Rental-Tracker.xlsx")

# 5. Podcast episode & sponsor tracker
C = "7048E8"; title, header = kit(C); wb = Workbook(); ep = wb.active; ep.title = "Episodes"
title(ep, "Episodes", "Every episode from idea to published, with downloads and sponsor income.")
header(ep, ["#", "Title", "Guest", "Status", "Record date", "Publish date", "Length (min)", "Downloads (7 days)", "Downloads (30 days)", "Sponsor", "Ad slots", "Sponsor income", "Show notes / links"], [6, 30, 16, 11, 11, 12, 10, 12, 12, 16, 8, 13, 24])
topics = ["Why we started", "Morning routines that stick", "Saying no without guilt", "Money myths", "Burnout and coming back", "Building a side project", "Habits that compound", "Learning in public", "Hard conversations at work", "Focus in a noisy world",
          "What I got wrong this year", "Listener Q&A", "Creative blocks", "Travel on a budget", "Sleep, honestly", "Starting over at 40", "Friendship as an adult", "Decluttering your mind", "The art of asking", "Small wins", "Rest is productive", "Reading more books",
          "Career pivots", "Mentors and peers", "Year in review", "Planning next year", "Live episode: ask us anything", "Getting unstuck", "Writing every day", "The comparison trap"]
guests = ["", "", "Dr. Maya Okafor", "Sam Rivera", "", "Lena Brooks", "", "Chris Tan", "Priya Nair", "", "", "", "Jonah Weiss", "Ava Morales", "", "Tom Becker", "", "Nadia Ali", "Ruth Kim", "", "", "Ben Carter", "Olu Adebayo", "", "", "", "", "Iris Chen", "", ""]
sponsors = [("Brewly Coffee", "Per episode", 150, None), ("FocusApp", "CPM", None, 25), ("Paper & Pen Co", "Per episode", 90, None), ("StretchMat", "CPM", None, 20)]
pub0 = today - dt.timedelta(weeks=24); n_pub = 0
for i, t in enumerate(topics):
    r = 4 + i; ep[f"A{r}"] = i + 1; ep[f"B{r}"] = t; ep[f"C{r}"] = guests[i]; ep[f"G{r}"] = random.randint(28, 62)
    pdate = pub0 + dt.timedelta(weeks=i)
    if pdate <= today:
        ep[f"D{r}"] = "Published"; ep[f"E{r}"] = pdate - dt.timedelta(days=random.randint(5, 12)); ep[f"F{r}"] = pdate
        base = int(380 + i * 22 * random.uniform(0.8, 1.25) + (250 if guests[i] else 0)); age = (today - pdate).days
        ep[f"H{r}"] = base if age >= 7 else int(base * age / 7); ep[f"I{r}"] = int(base * random.uniform(1.6, 1.9)) if age >= 30 else None
        if i >= 4: s = sponsors[i % 4] if random.random() < 0.75 else None
        else: s = None
        if s: ep[f"J{r}"] = s[0]; ep[f"K{r}"] = random.choice([1, 1, 2])
    elif pdate <= today + dt.timedelta(weeks=1): ep[f"D{r}"] = "Scheduled"; ep[f"E{r}"] = pdate - dt.timedelta(days=8); ep[f"F{r}"] = pdate; ep[f"J{r}"] = sponsors[0][0]; ep[f"K{r}"] = 1
    elif pdate <= today + dt.timedelta(weeks=2): ep[f"D{r}"] = "Editing"; ep[f"E{r}"] = today - dt.timedelta(days=2); ep[f"F{r}"] = pdate
    elif pdate <= today + dt.timedelta(weeks=3): ep[f"D{r}"] = "Recording"; ep[f"E{r}"] = today + dt.timedelta(days=4)
    else: ep[f"D{r}"] = "Idea"; ep[f"G{r}"] = None
sp = wb.create_sheet("Sponsors", 1); title(sp, "Sponsors", "Per-episode deals pay a flat rate per ad slot. CPM deals pay per 1,000 downloads (30-day) per slot.")
header(sp, ["Sponsor", "Contact", "Deal type", "Rate per slot", "CPM", "Contract start", "Contract end", "Episodes", "Slots run", "Earned", "Invoiced", "Paid", "Outstanding"], [16, 16, 12, 12, 8, 13, 13, 10, 10, 11, 11, 11, 12], freeze=False)
for i, (a, b, c, d) in enumerate(sponsors):
    rr = 4 + i; sp[f"A{rr}"], sp[f"C{rr}"], sp[f"D{rr}"], sp[f"E{rr}"] = a, b, c, d; sp[f"B{rr}"] = random.choice(["partnerships@", "ads@", "marketing@"]) + a.split()[0].lower() + ".com"
    sp[f"F{rr}"] = pub0 + dt.timedelta(weeks=4); sp[f"G{rr}"] = pub0 + dt.timedelta(weeks=40)
for rr in range(4, 54):
    sp[f"H{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Episodes!$J$4:$J$1000,A{rr},Episodes!$D$4:$D$1000,"Published"))'; sp[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Episodes!$K$4:$K$1000,Episodes!$J$4:$J$1000,A{rr},Episodes!$D$4:$D$1000,"Published"))'
    sp[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Episodes!$L$4:$L$1000,Episodes!$J$4:$J$1000,A{rr},Episodes!$D$4:$D$1000,"Published"))'; sp[f"M{rr}"] = f'=IF(A{rr}="","",N(K{rr})-N(L{rr}))'
    for x in "DEJKLM": sp[f"{x}{rr}"].number_format = M
    sp[f"F{rr}"].number_format = sp[f"G{rr}"].number_format = "dd mmm yy"
dv(sp, '"Per episode,CPM"', "C4:C53"); dv(ep, "=Sponsors!$A$4:$A$53", "J4:J1000"); dv(ep, '"Idea,Booked guest,Recording,Editing,Scheduled,Published,Dropped"', "D4:D1000")
for rr in range(4, 1001):
    ep[f"E{rr}"].number_format = ep[f"F{rr}"].number_format = "dd mmm yy"
    ep[f"L{rr}"] = (f'=IF(OR(J{rr}="",D{rr}<>"Published"),"",N(K{rr})*IF(IFERROR(VLOOKUP(J{rr},Sponsors!$A$4:$C$53,3,FALSE),"")="CPM",'
                    f'IF(I{rr}="",N(H{rr}),I{rr})/1000*IFERROR(VLOOKUP(J{rr},Sponsors!$A$4:$E$53,5,FALSE),0),IFERROR(VLOOKUP(J{rr},Sponsors!$A$4:$E$53,4,FALSE),0)))')
    ep[f"L{rr}"].number_format = M
for s_, col in [("Published", "D3F9D8"), ("Scheduled", "D0EBFF"), ("Editing", "FFE8CC"), ("Recording", "FFF3BF"), ("Idea", "F1F3F5"), ("Dropped", "E9ECEF")]:
    ep.conditional_formatting.add("D4:D1000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
ep.conditional_formatting.add("I4:I1000", DataBarRule(start_type="min", end_type="max", color="9775FA"))
ep.freeze_panes = "C4"
# invoices: mark most earned as invoiced/paid
for i in range(len(sponsors)):
    rr = 4 + i; sp[f"K{rr}"] = f"=J{rr}"; sp[f"L{rr}"] = f"=ROUND(J{rr}*{0.7 if i % 2 else 1},0)" if i != 3 else f"=ROUND(J{rr}*0.5,0)"
co = wb.create_sheet("Costs", 2); title(co, "Costs", "Hosting, editing, gear, software, artwork, ads.")
header(co, ["Date", "Item", "Category", "Amount"], [11, 26, 16, 10])
for rr in range(6): co[f"A{4 + rr}"] = today - dt.timedelta(days=30 * rr + 5); co[f"B{4 + rr}"], co[f"C{4 + rr}"], co[f"D{4 + rr}"] = "Podcast hosting", "Hosting", 19
for rr, (a, b, c, dd) in enumerate([("USB microphone (guest)", "Gear", 120, 160), ("Freelance editor (batch)", "Editing", 200, 120), ("Cover art refresh", "Design", 60, 100), ("Freelance editor (batch)", "Editing", 200, 60), ("Transcription credits", "Software", 25, 45), ("Freelance editor (batch)", "Editing", 200, 10)], 10):
    co[f"A{rr}"] = today - dt.timedelta(days=dd); co[f"B{rr}"], co[f"C{rr}"], co[f"D{rr}"] = a, b, c
dv(co, '"Hosting,Editing,Gear,Software,Design,Ads,Guests,Other"', "C4:C3000")
for rr in range(4, 3001): co[f"A{rr}"].number_format = "dd mmm yy"; co[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Podcast Dashboard", "Pick a year. Only published episodes count.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E5DBFF"); db["A3"].font = Font(bold=True)
YP = 'Episodes!$F$4:$F$1000,">="&DATE($B$3,1,1),Episodes!$F$4:$F$1000,"<"&DATE($B$3+1,1,1),Episodes!$D$4:$D$1000,"Published"'; YC = 'Costs!$A$4:$A$3000,">="&DATE($B$3,1,1),Costs!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Episodes published", f"=COUNTIFS({YP})", "0"), ("Downloads (7-day total)", f"=SUMIFS(Episodes!$H$4:$H$1000,{YP})", "#,##0"), ("Average 7-day downloads", "=IFERROR(B6/B5,0)", "#,##0"),
          ("Average 30-day downloads", f'=IFERROR(AVERAGEIFS(Episodes!$I$4:$I$1000,{YP},Episodes!$I$4:$I$1000,"<>"),0)', "#,##0"), ("Sponsor income", f"=SUMIFS(Episodes!$L$4:$L$1000,{YP})", M), ("Costs", f"=SUMIFS(Costs!$D$4:$D$3000,{YC})", M),
          ("Profit", "=B9-B10", M), ("Sponsor payments outstanding", "=SUM(Sponsors!M4:M53)", M), ("Earned but not invoiced", "=SUM(Sponsors!J4:J53)-SUM(Sponsors!K4:K53)", M),
          ("Top episode (7-day)", '=IFERROR(INDEX(Episodes!B4:B1000,MATCH(MAX(Episodes!H4:H1000),Episodes!H4:H1000,0)),"")', "@"), ("In production", '=COUNTIF(Episodes!D4:D1000,"Recording")+COUNTIF(Episodes!D4:D1000,"Editing")+COUNTIF(Episodes!D4:D1000,"Scheduled")', "0"),
          ("Next release", '=IFERROR(_xlfn.MINIFS(Episodes!F4:F1000,Episodes!F4:F1000,">="&TODAY(),Episodes!D4:D1000,"<>Published"),"")', "ddd dd mmm"), ("Episode ideas banked", '=COUNTIF(Episodes!D4:D1000,"Idea")', "0")], start=5, wa=32, wb_=26)
db["B11"].font = Font(bold=True, size=13, color=C)
db.conditional_formatting.add("B16", CellIsRule(operator="equal", formula=["0"], font=Font(color="FFFFFF")))
months_table(db, 20, [("Episodes", "0", "COUNTIFS(Episodes!$F$4:$F$1000,\">=\"&{m1},Episodes!$F$4:$F$1000,\"<\"&{m2},Episodes!$D$4:$D$1000,\"Published\")"), ("Downloads (7d)", "#,##0", "SUMIFS(Episodes!$H$4:$H$1000,Episodes!$F$4:$F$1000,\">=\"&{m1},Episodes!$F$4:$F$1000,\"<\"&{m2},Episodes!$D$4:$D$1000,\"Published\")"),
                      ("Sponsor income", M, "SUMIFS(Episodes!$L$4:$L$1000,Episodes!$F$4:$F$1000,\">=\"&{m1},Episodes!$F$4:$F$1000,\"<\"&{m2},Episodes!$D$4:$D$1000,\"Published\")")])
lc = LineChart(); lc.title = "7-day downloads by episode"; lc.height = 7; lc.width = 18; lc.legend = None
lc.add_data(Reference(ep, min_col=8, min_row=3, max_row=28), titles_from_data=True); lc.set_categories(Reference(ep, min_col=1, min_row=4, max_row=28)); db.add_chart(lc, "E3")
bc = BarChart(); bc.title = "Sponsor income by month"; bc.height = 7; bc.width = 18; bc.legend = None
bc.add_data(Reference(db, min_col=4, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "E18")
howto(wb, C, ["1. Episodes: number, title, guest, status (Idea to Published), record and publish dates, length, 7-day and 30-day downloads, sponsor and number of ad slots. Sponsor income is worked out from the deal.",
              "2. Sponsors: deal type (a flat rate per ad slot, or CPM per 1,000 downloads), contract dates, and what you've invoiced and been paid. Episodes, slots, earnings and money outstanding fill in. CPM uses 30-day downloads, or 7-day until those are in.",
              "3. Costs: hosting, editing, gear, software, artwork and ads.",
              "4. Dashboard: episodes, downloads, averages, sponsor income, costs, profit, money owed, top episode, what's in production, the next release date and ideas banked, plus charts.",
              "5. Delete the sample episodes and sponsors to start. Works for any show, solo or with guests."])
wb.save(OUT / "Podcast-Episode-Sponsor-Tracker.xlsx")
print("built 5")
