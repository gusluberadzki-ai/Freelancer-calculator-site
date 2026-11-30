"""Round 20 spreadsheet products into products/. Run: python3 make_batch15.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(20)
def kpis(ws, rows, start=4, wa=28, wb_=14):
    for r, (a, f, nf_) in enumerate(rows, start):
        ws[f"A{r}"] = a; ws[f"B{r}"] = f; ws[f"B{r}"].number_format = nf_; ws[f"A{r}"].font = Font(bold=True); ws[f"B{r}"].fill = SOFT
    ws.column_dimensions["A"].width = wa; ws.column_dimensions["B"].width = wb_
def inputs(ws, rows, start=4, color="DBE4FF"):
    for r, (n, v, f) in enumerate(rows, start):
        ws[f"A{r}"] = n; ws[f"A{r}"].font = Font(bold=True)
        if v is not None: ws[f"B{r}"] = v; ws[f"B{r}"].fill = PatternFill("solid", fgColor=color)
        if f: ws[f"B{r}"].number_format = f

# 1. Kids activities tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); ac = wb.active; ac.title = "Activities"
title(ac, "Activities", "Each club, class or sport with its day, time, cost and who's driving.")
header(ac, ["Child", "Activity", "Day", "Start", "End", "Where", "Cost", "Billed", "Monthly cost", "Kit / extras this year", "Term ends", "Drop-off", "Pick-up", "Contact"], [11, 18, 7, 8, 8, 16, 9, 12, 12, 14, 11, 11, 11, 18])
acts = [("Mia", "Swimming", "Mon", 17, 17.75, "Leisure centre", 9, "Per session", 45, "Parent 1", "Parent 1"), ("Mia", "Piano", "Wed", 16.5, 17, "Mrs Hall's house", 22, "Per session", 0, "Parent 2", "Parent 2"),
        ("Leo", "Football", "Tue", 18, 19, "Park pitches", 35, "Monthly", 60, "Parent 1", "Car share"), ("Leo", "Football match", "Sat", 10, 11.5, "Away", 0, "Monthly", 0, "Car share", "Parent 2"),
        ("Leo", "Coding club", "Thu", 15.5, 16.5, "School", 90, "Per term", 0, "School", "Parent 2"), ("Mia", "Brownies", "Thu", 18, 19.5, "Church hall", 120, "Per year", 25, "Parent 1", "Parent 1"), ("Mia", "Dance", "Sat", 9, 10, "Studio 5", 8, "Per session", 70, "Parent 2", "Parent 2")]
for r, (c, a, d, s, e, w, co, b, k, dr, pu) in enumerate(acts, 4):
    ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"F{r}"], ac[f"G{r}"], ac[f"H{r}"], ac[f"J{r}"], ac[f"L{r}"], ac[f"M{r}"] = c, a, d, w, co, b, k, dr, pu
    ac[f"D{r}"] = dt.time(int(s), int(s % 1 * 60)); ac[f"E{r}"] = dt.time(int(e), int(e % 1 * 60)); ac[f"K{r}"] = dt.date(y, 12, 18) if today.month >= 9 else dt.date(y, 7, 20)
dv(ac, '"Mon,Tue,Wed,Thu,Fri,Sat,Sun"', "C4:C100"); dv(ac, '"Per session,Weekly,Monthly,Per term,Per year,Free"', "H4:H100"); dv(ac, "=Kids!$A$4:$A$9", "A4:A100")
for r in range(4, 101):
    ac[f"D{r}"].number_format = ac[f"E{r}"].number_format = "hh:mm"; ac[f"K{r}"].number_format = "dd mmm yy"
    ac[f"I{r}"] = f'=IF(B{r}="","",N(G{r})*IFERROR(INDEX({{4.33,4.33,1,0.25,0.0833,0}},MATCH(H{r},{{"Per session","Weekly","Monthly","Per term","Per year","Free"}},0)),0))'
    for c in "GIJ": ac[f"{c}{r}"].number_format = M
ac.conditional_formatting.add("K4:K100", FormulaRule(formula=['AND(K4<>"",K4-TODAY()<=21,K4>=TODAY())'], font=Font(bold=True, color="C0392B")))
kd = wb.create_sheet("Kids", 1); title(kd, "Kids", "Totals per child.")
header(kd, ["Child", "Age", "Activities", "Hours per week", "Monthly cost", "Yearly cost (incl. kit)"], [12, 7, 11, 14, 13, 20], freeze=False)
for r, (n, a) in enumerate([("Mia", 9), ("Leo", 11)], 4): kd[f"A{r}"], kd[f"B{r}"] = n, a
for r in range(4, 10):
    kd[f"C{r}"] = f'=IF(A{r}="","",COUNTIF(Activities!$A$4:$A$100,A{r}))'
    kd[f"D{r}"] = f'=IF(A{r}="","",SUMPRODUCT((Activities!$A$4:$A$100=A{r})*(Activities!$E$4:$E$100<>"")*MOD(Activities!$E$4:$E$100-Activities!$D$4:$D$100,1))*24)'
    kd[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Activities!$I$4:$I$100,Activities!$A$4:$A$100,A{r}))'; kd[f"F{r}"] = f'=IF(A{r}="","",E{r}*12+SUMIFS(Activities!$J$4:$J$100,Activities!$A$4:$A$100,A{r}))'
    kd[f"D{r}"].number_format = "0.0"; kd[f"E{r}"].number_format = kd[f"F{r}"].number_format = M
wk = wb.create_sheet("Week", 0); title(wk, "The Week at a Glance", "Built from the Activities tab. Who needs to be where, and who's driving.")
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for j, d in enumerate(days):
    c = L(1 + j); wk[f"{c}3"] = d; wk[f"{c}3"].font = Font(bold=True, color="FFFFFF"); wk[f"{c}3"].fill = PatternFill("solid", fgColor=C); wk[f"{c}3"].alignment = Alignment(horizontal="center"); wk.column_dimensions[c].width = 24
    for k in range(5):
        r = 4 + k
        wk[f"{c}{r}"] = (f'=IFERROR(INDEX(Activities!$A$4:$A$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1}))&": "&INDEX(Activities!$B$4:$B$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1}))'
                         f'&CHAR(10)&TEXT(INDEX(Activities!$D$4:$D$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1})),"hh:mm")&" · "&INDEX(Activities!$F$4:$F$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1}))'
                         f'&CHAR(10)&"Drop: "&INDEX(Activities!$L$4:$L$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1}))&" · Pick: "&INDEX(Activities!$M$4:$M$100,_xlfn.AGGREGATE(15,6,(ROW(Activities!$A$4:$A$100)-3)/(Activities!$C$4:$C$100="{d}"),{k + 1})),"")')
        wk[f"{c}{r}"].alignment = Alignment(wrap_text=True, vertical="top"); wk.row_dimensions[r].height = 48
        wk.conditional_formatting.add(f"{c}{r}", FormulaRule(formula=[f'{c}{r}<>""'], fill=PatternFill("solid", fgColor="FFF4E6")))
wk["A10"] = "Monthly cost of all activities"; wk["A10"].font = Font(bold=True); wk["C10"] = "=SUM(Activities!I4:I100)"; wk["C10"].number_format = M; wk["C10"].font = Font(bold=True, size=13, color=C)
wk["A11"] = "Yearly cost incl. kit"; wk["A11"].font = Font(bold=True); wk["C11"] = "=SUM(Kids!F4:F9)"; wk["C11"].number_format = M
wk["A12"] = "Lifts per week: Parent 1"; wk["C12"] = '=COUNTIF(Activities!L4:M100,"Parent 1")'; wk["A13"] = "Lifts per week: Parent 2"; wk["C13"] = '=COUNTIF(Activities!L4:M100,"Parent 2")'
wk["A14"] = "Lifts per week: car share / other"; wk["C14"] = '=COUNTA(Activities!L4:M100)-C12-C13'
bc = BarChart(); bc.title = "Monthly cost per child"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(kd, min_col=5, min_row=3, max_row=5), titles_from_data=True); bc.set_categories(Reference(kd, min_col=1, min_row=4, max_row=5)); wk.add_chart(bc, "E10")
howto(wb, C, ["1. Kids: add each child's name and age.",
              "2. Activities: one row per club, class, sport or lesson with the day, start and end time, place, cost and how it's billed (per session, weekly, monthly, per term or per year), kit costs, term end date, who drops off and who picks up.",
              "3. Week: a calendar of the whole week built automatically, showing each child's activity, time, place and who's driving, plus total monthly and yearly cost and how lifts are shared.",
              "4. Kids tab shows each child's number of activities, hours per week and cost. Up to 5 activities per day are shown on the Week tab."])
wb.save(OUT / "Kids-Activities-Tracker.xlsx")

# 2. Cleaning business tracker
C = "0C8599"; title, header = kit(C); wb = Workbook(); cl = wb.active; cl.title = "Clients"
title(cl, "Clients", "Address, access, frequency and price. Next clean date updates from the job log.")
header(cl, ["Client", "Address", "Phone", "Frequency", "Price per clean", "Hours", "Key / access", "Pets", "Special instructions", "Last clean", "Next due", "Revenue (all time)", "Unpaid"], [16, 22, 13, 12, 12, 7, 14, 10, 26, 11, 11, 14, 10])
freq = {"Weekly": 7, "Fortnightly": 14, "Monthly": 28, "One-off": 0}
clients = [("Mrs Patel", "Weekly", 60, 3), ("The Joneses", "Fortnightly", 75, 3.5), ("Oak St Office", "Weekly", 90, 4), ("Mr Novak", "Monthly", 70, 3), ("Sophie R.", "Fortnightly", 55, 2.5), ("Holiday flat 4B", "Weekly", 45, 2), ("End-of-tenancy: 12 Elm Rd", "One-off", 220, 8)]
for r, (n, f, p, h) in enumerate(clients, 4):
    cl[f"A{r}"], cl[f"D{r}"], cl[f"E{r}"], cl[f"F{r}"] = n, f, p, h; cl[f"B{r}"] = f"{random.randint(2, 80)} {random.choice(['High St', 'Park Rd', 'Mill Lane', 'Church Rd'])}"; cl[f"G{r}"] = random.choice(["Key safe", "Own key", "Client home", "Concierge"]); cl[f"H{r}"] = random.choice(["Dog", "Cat", "None", "None"])
dv(cl, '"Weekly,Fortnightly,Monthly,One-off"', "D4:D300")
for r in range(4, 301):
    cl[f"J{r}"] = f'=IF(OR(A{r}="",COUNTIF(Jobs!$B$4:$B$5000,A{r})=0),"",_xlfn.MAXIFS(Jobs!$A$4:$A$5000,Jobs!$B$4:$B$5000,A{r},Jobs!$A$4:$A$5000,"<="&TODAY()))'
    cl[f"K{r}"] = f'=IF(OR(J{r}="",D{r}="One-off",D{r}=""),"",J{r}+IFERROR(INDEX({{7,14,28}},MATCH(D{r},{{"Weekly","Fortnightly","Monthly"}},0)),0))'
    cl[f"L{r}"] = f'=IF(A{r}="","",SUMIFS(Jobs!$G$4:$G$5000,Jobs!$B$4:$B$5000,A{r}))'; cl[f"M{r}"] = f'=IF(A{r}="","",SUMIFS(Jobs!$G$4:$G$5000,Jobs!$B$4:$B$5000,A{r},Jobs!$H$4:$H$5000,"<>Yes"))'
    cl[f"J{r}"].number_format = cl[f"K{r}"].number_format = "ddd dd mmm"
    for c in "ELM": cl[f"{c}{r}"].number_format = M
cl.conditional_formatting.add("K4:K300", FormulaRule(formula=['AND(K4<>"",K4<TODAY())'], fill=PatternFill("solid", fgColor="FFC9C9")))
cl.conditional_formatting.add("K4:K300", FormulaRule(formula=['AND(K4<>"",K4>=TODAY(),K4<=TODAY()+6)'], fill=PatternFill("solid", fgColor="C5F6FA")))
cl.conditional_formatting.add("M4:M300", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="C0392B")))
jb = wb.create_sheet("Jobs", 1); title(jb, "Job log", "One row per clean. Price comes from the client list unless you type over it.")
header(jb, ["Date", "Client", "Cleaner", "Start", "Hours", "Extras", "Total", "Paid?", "Method", "Notes"], [12, 22, 12, 8, 7, 9, 10, 8, 13, 24])
r = 4
for n, f, p, h in clients:
    step = freq[f]
    if step == 0:
        jb[f"A{r}"] = today - dt.timedelta(days=12); jb[f"B{r}"] = n; jb[f"C{r}"] = "Me + Ana"; jb[f"D{r}"] = dt.time(8, 0); jb[f"E{r}"] = h; jb[f"F{r}"] = 30; jb[f"H{r}"] = "Yes"; jb[f"I{r}"] = "Bank transfer"; r += 1; continue
    d = today - dt.timedelta(days=random.randint(84, 100))
    while d <= today + dt.timedelta(days=7):
        jb[f"A{r}"] = d; jb[f"B{r}"] = n; jb[f"C{r}"] = random.choice(["Me", "Me", "Ana"]); jb[f"D{r}"] = dt.time(random.choice([8, 9, 11, 13]), 0); jb[f"E{r}"] = h
        if random.random() < 0.15: jb[f"F{r}"] = random.choice([10, 15, 20]); jb[f"J{r}"] = random.choice(["Oven", "Inside fridge", "Windows"])
        if d <= today - dt.timedelta(days=5) or random.random() < 0.5: jb[f"H{r}"] = "Yes"; jb[f"I{r}"] = random.choice(["Bank transfer", "Cash", "Card"])
        r += 1; d += dt.timedelta(days=step)
dv(jb, "=Clients!$A$4:$A$300", "B4:B5000"); dv(jb, '"Yes,No"', "H4:H5000"); dv(jb, '"Bank transfer,Cash,Card,Other"', "I4:I5000")
for r in range(4, 5001):
    jb[f"A{r}"].number_format = "ddd dd mmm yy"; jb[f"D{r}"].number_format = "hh:mm"
    jb[f"G{r}"] = f'=IF(B{r}="","",IFERROR(VLOOKUP(B{r},Clients!$A$4:$E$300,5,FALSE),0)+N(F{r}))'
    for c in "FG": jb[f"{c}{r}"].number_format = M
jb.conditional_formatting.add("A4:J5000", FormulaRule(formula=['AND($A4<>"",$A4>TODAY())'], font=Font(color="1098AD", italic=True)))
jb.conditional_formatting.add("H4:H5000", FormulaRule(formula=['AND($A4<>"",$A4<=TODAY(),$H4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
jb.freeze_panes = "C4"
ex = wb.create_sheet("Expenses", 2); title(ex, "Expenses", "Products, equipment, travel, insurance.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 26, 14, 10])
for r, (a, b, c) in enumerate([("Microfibre cloths", "Supplies", 18), ("Eco cleaning products", "Supplies", 46), ("Vacuum (Henry)", "Equipment", 160), ("Public liability insurance", "Insurance", 95), ("Fuel", "Travel", 60), ("Fuel", "Travel", 58), ("Mop & bucket", "Equipment", 30), ("Eco cleaning products", "Supplies", 44), ("Fuel", "Travel", 61), ("Flyers", "Marketing", 35)], 4):
    ex[f"A{r}"] = today - dt.timedelta(days=random.randint(0, 100)); ex[f"B{r}"] = a; ex[f"C{r}"] = b; ex[f"D{r}"] = c
dv(ex, '"Supplies,Equipment,Travel,Insurance,Marketing,Staff,Phone,Other"', "C4:C2000")
for r in range(4, 2001): ex[f"A{r}"].number_format = "dd mmm yy"; ex[f"D{r}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Cleaning Business Dashboard", "Pick a year. Jobs dated in the future count as booked, not done.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="C5F6FA"); db["A3"].font = Font(bold=True)
YJ = 'Jobs!$A$4:$A$5000,">="&DATE($B$3,1,1),Jobs!$A$4:$A$5000,"<="&MIN(TODAY(),DATE($B$3,12,31))'; YE = 'Expenses!$A$4:$A$2000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$2000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Cleans done", f"=COUNTIFS({YJ})", "0"), ("Income", f"=SUMIFS(Jobs!$G$4:$G$5000,{YJ})", M), ("Expenses", f"=SUMIFS(Expenses!$D$4:$D$2000,{YE})", M), ("Profit", "=B6-B7", M),
          ("Hours worked", f"=SUMIFS(Jobs!$E$4:$E$5000,{YJ})", "#,##0.0"), ("Income per hour", "=IFERROR(B6/B9,0)", M), ("Unpaid (done jobs)", '=SUMIFS(Jobs!G4:G5000,Jobs!H4:H5000,"<>Yes",Jobs!A4:A5000,"<="&TODAY())', M),
          ("Booked next 7 days", '=COUNTIFS(Jobs!A4:A5000,">"&TODAY(),Jobs!A4:A5000,"<="&TODAY()+7)', "0"), ("Clients overdue a clean", '=COUNTIFS(Clients!K4:K300,"<"&TODAY())', "0"),
          ("Regular weekly income (recurring clients)", '=SUMPRODUCT((Clients!D4:D300="Weekly")*N(+Clients!E4:E300))+SUMPRODUCT((Clients!D4:D300="Fortnightly")*N(+Clients!E4:E300))/2+SUMPRODUCT((Clients!D4:D300="Monthly")*N(+Clients!E4:E300))/4', M)], start=5, wa=38)
db["B8"].font = Font(bold=True, size=13, color=C)
header(db, ["Month", "Income", "Expenses", "Profit"], [38, 12, 12, 12], row=17, freeze=False)
for i, m in enumerate(MONTHS):
    r = 18 + i; cj = f'Jobs!$A$4:$A$5000,">="&DATE($B$3,{i + 1},1),Jobs!$A$4:$A$5000,"<"&DATE($B$3,{i + 2},1),Jobs!$A$4:$A$5000,"<="&TODAY()'; ce = f'Expenses!$A$4:$A$2000,">="&DATE($B$3,{i + 1},1),Expenses!$A$4:$A$2000,"<"&DATE($B$3,{i + 2},1)'
    db[f"A{r}"] = m; db[f"B{r}"] = f"=SUMIFS(Jobs!$G$4:$G$5000,{cj})"; db[f"C{r}"] = f"=SUMIFS(Expenses!$D$4:$D$2000,{ce})"; db[f"D{r}"] = f"=B{r}-C{r}"
    for c in "BCD": db[f"{c}{r}"].number_format = M
bc = BarChart(); bc.title = "Income and profit by month"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=2, min_row=17, max_row=29), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=17, max_row=29), titles_from_data=True)
bc.set_categories(Reference(db, min_col=1, min_row=18, max_row=29)); db.add_chart(bc, "F3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Revenue by client"; bc2.height = 8; bc2.width = 16; bc2.legend = None
bc2.add_data(Reference(cl, min_col=12, min_row=3, max_row=10), titles_from_data=True); bc2.set_categories(Reference(cl, min_col=1, min_row=4, max_row=10)); db.add_chart(bc2, "F18")
howto(wb, C, ["1. Clients: name, address, phone, how often you clean (weekly, fortnightly, monthly or one-off), price per clean, usual hours, key or access info, pets and special instructions.",
              "2. Jobs: one row per clean, past or booked. Price is looked up from the client; add extras like ovens or windows. Future jobs show in blue and unpaid past jobs turn red.",
              "3. Clients tab shows each client's last clean, next due date (red when overdue, blue when due this week), total revenue and unpaid amount.",
              "4. Expenses: supplies, equipment, fuel, insurance and marketing.",
              "5. Dashboard: cleans done, income, expenses, profit, hours, income per hour, unpaid money, bookings this week, overdue clients and regular weekly income. Delete the sample data first."])
wb.save(OUT / "Cleaning-Business-Tracker.xlsx")

# 3. Photography client & session tracker
C = "343A40"; title, header = kit(C); wb = Workbook(); pk = wb.active; pk.title = "Packages"
title(pk, "Packages", "Your session packages. Bookings look up the price.")
header(pk, ["Package", "Price", "Hours", "Edited images", "Turnaround (days)", "Deposit %"], [20, 10, 8, 13, 15, 10], freeze=False)
pkgs = [("Mini session", 150, 0.5, 10, 7, 0.5), ("Family portrait", 300, 1.5, 30, 14, 0.3), ("Newborn", 380, 3, 25, 21, 0.3), ("Headshots", 180, 1, 5, 5, 0.5), ("Wedding half day", 1200, 5, 250, 42, 0.25), ("Wedding full day", 2200, 10, 500, 56, 0.25), ("Event (per hour)", 140, 1, 40, 10, 0.25)]
for r, row in enumerate(pkgs, 4):
    for c, v in zip("ABCDEF", row): pk[f"{c}{r}"] = v
    pk[f"B{r}"].number_format = M; pk[f"F{r}"].number_format = "0%"
bk = wb.create_sheet("Bookings", 0); title(bk, "Bookings", "Track each shoot from enquiry to delivery. Money and gallery due dates are worked out.")
header(bk, ["Client", "Email / phone", "Package", "Session date", "Location", "Extras", "Total", "Deposit due", "Deposit paid", "Balance paid", "Owed", "Gallery due", "Gallery sent", "Stage", "Source", "Notes"],
       [16, 22, 18, 12, 16, 9, 10, 11, 11, 11, 10, 11, 11, 15, 12, 20])
names = [("Ava & Sam", 5), ("The Okafors", 1), ("Lily (newborn)", 2), ("J. Moreau", 3), ("Tara & Ken", 4), ("Brightside Ltd", 6), ("The Lees", 1), ("Nora P.", 0), ("Hugo B.", 3), ("Rae & Jo", 5), ("The Garcias", 0), ("Kim (headshots)", 3), ("Priya & Dev", 4), ("Scout troop 4", 6)]
emails = ["ava.sam", "okafor.family", "lily.mum", "j.moreau", "tara.ken", "events", "lee.family", "nora.p", "hugo.b", "rae.jo", "garcia.home", "kim.h", "priya.dev", "scouts4"]
srcs = ["Instagram", "Referral", "Google", "Wedding fair", "Website"]
for r, (n, pi) in enumerate(names, 4):
    p = pkgs[pi]; sd = today + dt.timedelta(days=random.randint(-120, 150))
    bk[f"A{r}"] = n; bk[f"B{r}"] = emails[r - 4] + "@example.com"; bk[f"C{r}"] = p[0]; bk[f"D{r}"] = sd; bk[f"E{r}"] = random.choice(["Studio", "Botanic gardens", "Client home", "Beach", "Barn venue"]); bk[f"O{r}"] = random.choice(srcs)
    if random.random() < 0.3: bk[f"F{r}"] = random.choice([50, 80, 150])
    bk[f"I{r}"] = round(p[1] * p[5]) if random.random() < 0.9 else None
    if sd < today - dt.timedelta(days=10): bk[f"J{r}"] = p[1] - round(p[1] * p[5]) + (bk[f"F{r}"].value or 0) if random.random() < 0.8 else None
    if sd < today - dt.timedelta(days=p[4]): bk[f"M{r}"] = sd + dt.timedelta(days=p[4] - random.randint(0, 3))
dv(bk, "=Packages!$A$4:$A$30", "C4:C2000"); dv(bk, '"' + ",".join(srcs) + ',Other"', "O4:O2000")
for r in range(4, 2001):
    bk[f"G{r}"] = f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Packages!$A$4:$B$30,2,FALSE),0)+N(F{r}))'
    bk[f"H{r}"] = f'=IF(C{r}="","",ROUND(IFERROR(VLOOKUP(C{r},Packages!$A$4:$B$30,2,FALSE)*VLOOKUP(C{r},Packages!$A$4:$F$30,6,FALSE),0),0))'
    bk[f"K{r}"] = f'=IF(C{r}="","",G{r}-N(I{r})-N(J{r}))'
    bk[f"L{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",D{r}+IFERROR(VLOOKUP(C{r},Packages!$A$4:$E$30,5,FALSE),14))'
    bk[f"N{r}"] = f'=IF(A{r}="","",IF(M{r}<>"",IF(K{r}>0,"Delivered, owes","Complete"),IF(D{r}>TODAY(),IF(N(I{r})>0,"Booked","Awaiting deposit"),IF(TODAY()>L{r},"Editing: overdue","Editing"))))'
    for c in "DLM": bk[f"{c}{r}"].number_format = "dd mmm yy"
    for c in "FGHIJK": bk[f"{c}{r}"].number_format = M
for s, col in [("Awaiting deposit", "FFF3BF"), ("Booked", "D0EBFF"), ("Editing", "E5DBFF"), ("Editing: overdue", "FFC9C9"), ("Delivered, owes", "FFE8CC"), ("Complete", "D3F9D8")]:
    bk.conditional_formatting.add("N4:N2000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
bk.freeze_panes = "B4"
db = wb.create_sheet("Dashboard", 0); title(db, "Photography Dashboard", "Pick a year. Income counts by session date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YB = 'Bookings!$D$4:$D$2000,">="&DATE($B$3,1,1),Bookings!$D$4:$D$2000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Sessions", f"=COUNTIFS({YB})", "0"), ("Booked value", f"=SUMIFS(Bookings!$G$4:$G$2000,{YB})", M), ("Paid so far", f"=SUMIFS(Bookings!$I$4:$I$2000,{YB})+SUMIFS(Bookings!$J$4:$J$2000,{YB})", M),
          ("Still owed (all bookings)", "=SUM(Bookings!K4:K2000)", M), ("Average booking", "=IFERROR(B6/B5,0)", M), ("Upcoming sessions", '=COUNTIFS(Bookings!D4:D2000,">"&TODAY())', "0"),
          ("Awaiting deposit", '=COUNTIF(Bookings!N4:N2000,"Awaiting deposit")', "0"), ("Galleries overdue", '=COUNTIF(Bookings!N4:N2000,"Editing: overdue")', "0"),
          ("Top lead source", '=INDEX(A33:A37,MATCH(MAX(B33:B37),B33:B37,0))', "@")], start=5, wa=30)
db["B6"].font = Font(bold=True, size=13, color=C)
header(db, ["Month", "Sessions", "Value"], [30, 10, 12], row=16, freeze=False)
for i, m in enumerate(MONTHS):
    r = 17 + i; cond = f'Bookings!$D$4:$D$2000,">="&DATE($B$3,{i + 1},1),Bookings!$D$4:$D$2000,"<"&DATE($B$3,{i + 2},1)'
    db[f"A{r}"] = m; db[f"B{r}"] = f"=COUNTIFS({cond})"; db[f"C{r}"] = f"=SUMIFS(Bookings!$G$4:$G$2000,{cond})"; db[f"C{r}"].number_format = M
header(db, ["Lead source", "Bookings", "Value"], [30, 10, 12], row=32, freeze=False)
for i, s in enumerate(srcs):
    r = 33 + i; db[f"A{r}"] = s; db[f"B{r}"] = f"=COUNTIF(Bookings!$O$4:$O$2000,A{r})"; db[f"C{r}"] = f"=SUMIFS(Bookings!$G$4:$G$2000,Bookings!$O$4:$O$2000,A{r})"; db[f"C{r}"].number_format = M
bc = BarChart(); bc.title = "Booked value by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E3")
pc = PieChart(); pc.title = "Bookings by lead source"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=32, max_row=37), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=33, max_row=37)); db.add_chart(pc, "E18")
howto(wb, C, ["1. Packages: your session types with price, hours, number of edited images, gallery turnaround in days and deposit percentage.",
              "2. Bookings: client, package, session date, location, extras and how they found you. Total, deposit due, amount owed and gallery due date are worked out. Enter what's been paid and the date you sent the gallery.",
              "3. Stage updates by itself: Awaiting deposit, Booked, Editing, Editing: overdue, Delivered (still owes) or Complete, each in its own colour.",
              "4. Dashboard: sessions, booked value, paid, owed, average booking, upcoming sessions, overdue galleries, value by month and which lead sources bring the most work.",
              "5. Delete the sample bookings first."])
wb.save(OUT / "Photography-Client-Tracker.xlsx")

# 4. IOU / money lent tracker
C = "862E9C"; title, header = kit(C); wb = Workbook(); lo = wb.active; lo.title = "Loans"
title(lo, "Money lent & borrowed", "Every IOU in one place. Repayments come from the Repayments tab.")
header(lo, ["Ref", "Person", "Direction", "Date", "Amount", "What for", "Due back by", "Repaid", "Still owed", "Days overdue", "Status", "Notes"], [7, 16, 14, 11, 10, 22, 12, 10, 11, 12, 13, 22])
loans = [("Jamie", "I lent", 120, "Concert tickets", 30), ("Mum", "I borrowed", 400, "Car repair", 120), ("Priya", "I lent", 45, "Dinner", 14), ("Alex", "I lent", 250, "Rent shortfall", 60), ("Sam", "I borrowed", 30, "Taxi", 7), ("Jamie", "I lent", 60, "Festival camping", 30), ("Chris", "I lent", 500, "Moving van & deposit", 90)]
for r, (p, d, a, w, dd) in enumerate(loans, 4):
    dt0 = today - dt.timedelta(days=random.randint(10, 160)); lo[f"A{r}"] = f"L{r - 3:02d}"; lo[f"B{r}"], lo[f"C{r}"], lo[f"D{r}"], lo[f"E{r}"], lo[f"F{r}"] = p, d, dt0, a, w; lo[f"G{r}"] = dt0 + dt.timedelta(days=dd)
dv(lo, '"I lent,I borrowed"', "C4:C1000")
for r in range(4, 1001):
    lo[f"H{r}"] = f'=IF(A{r}="","",SUMIFS(Repayments!$C$4:$C$5000,Repayments!$B$4:$B$5000,A{r}))'; lo[f"I{r}"] = f'=IF(A{r}="","",MAX(0,N(E{r})-H{r}))'
    lo[f"J{r}"] = f'=IF(OR(A{r}="",G{r}="",N(I{r})=0),"",MAX(0,TODAY()-G{r}))'
    lo[f"K{r}"] = f'=IF(A{r}="","",IF(I{r}=0,"Settled",IF(N(J{r})>0,"Overdue",IF(H{r}>0,"Part repaid","Open"))))'
    lo[f"D{r}"].number_format = lo[f"G{r}"].number_format = "dd mmm yy"
    for c in "EHI": lo[f"{c}{r}"].number_format = M
for s, col in [("Settled", "D3F9D8"), ("Overdue", "FFC9C9"), ("Part repaid", "FFF3BF"), ("Open", "E5DBFF")]:
    lo.conditional_formatting.add("K4:K1000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
rp = wb.create_sheet("Repayments", 1); title(rp, "Repayments", "Each repayment against a loan reference.")
header(rp, ["Date", "Loan ref", "Amount", "Method", "Person (auto)", "Notes"], [11, 10, 10, 13, 16, 24])
for r, (ref, a, ago) in enumerate([("L01", 60, 40), ("L01", 60, 10), ("L02", 100, 60), ("L02", 100, 30), ("L03", 45, 5), ("L04", 50, 20), ("L05", 30, 3), ("L07", 100, 15)], 4):
    rp[f"A{r}"] = today - dt.timedelta(days=ago); rp[f"B{r}"] = ref; rp[f"C{r}"] = a; rp[f"D{r}"] = random.choice(["Bank transfer", "Cash", "PayPal"])
dv(rp, "=Loans!$A$4:$A$1000", "B4:B5000")
for r in range(4, 5001):
    rp[f"A{r}"].number_format = "dd mmm yy"; rp[f"C{r}"].number_format = M; rp[f"E{r}"] = f'=IF(B{r}="","",IFERROR(INDEX(Loans!$B$4:$B$1000,MATCH(B{r},Loans!$A$4:$A$1000,0)),"?"))'
pp = wb.create_sheet("People", 1); title(pp, "By person", "Net position with each person. Positive = they owe you.")
header(pp, ["Person", "They owe me", "I owe them", "Net", "Open loans"], [18, 13, 13, 12, 11], freeze=False)
for i, p in enumerate(["Jamie", "Mum", "Priya", "Alex", "Sam", "Chris", "", "", "", ""]):
    r = 4 + i; pp[f"A{r}"] = p or None
    pp[f"B{r}"] = f'=IF(A{r}="","",SUMIFS(Loans!$I$4:$I$1000,Loans!$B$4:$B$1000,A{r},Loans!$C$4:$C$1000,"I lent"))'; pp[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Loans!$I$4:$I$1000,Loans!$B$4:$B$1000,A{r},Loans!$C$4:$C$1000,"I borrowed"))'
    pp[f"D{r}"] = f'=IF(A{r}="","",B{r}-C{r})'; pp[f"E{r}"] = f'=IF(A{r}="","",COUNTIFS(Loans!$B$4:$B$1000,A{r},Loans!$I$4:$I$1000,">0"))'
    for c in "BCD": pp[f"{c}{r}"].number_format = M
pp.conditional_formatting.add("D4:D13", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="2B8A3E")))
pp.conditional_formatting.add("D4:D13", CellIsRule(operator="lessThan", formula=["0"], font=Font(bold=True, color="C0392B")))
sm = wb.create_sheet("Summary", 0); title(sm, "IOU Summary", "Who owes what, at a glance.")
kpis(sm, [("Owed to me", '=SUMIFS(Loans!I4:I1000,Loans!C4:C1000,"I lent")', M), ("I owe", '=SUMIFS(Loans!I4:I1000,Loans!C4:C1000,"I borrowed")', M), ("Net (positive = in my favour)", "=B4-B5", M),
          ("Overdue loans", '=COUNTIF(Loans!K4:K1000,"Overdue")', "0"), ("Overdue amount owed to me", '=SUMIFS(Loans!I4:I1000,Loans!K4:K1000,"Overdue",Loans!C4:C1000,"I lent")', M),
          ("Settled loans", '=COUNTIF(Loans!K4:K1000,"Settled")', "0"), ("Lent in total (all time)", '=SUMIFS(Loans!E4:E1000,Loans!C4:C1000,"I lent")', M),
          ("Who owes me most", '=IFERROR(INDEX(People!A4:A13,MATCH(MAX(People!D4:D13),People!D4:D13,0)),"")', "@")], start=4, wa=32)
sm["B6"].font = Font(bold=True, size=13, color=C)
bc = BarChart(); bc.title = "Net by person"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(pp, min_col=4, min_row=3, max_row=9), titles_from_data=True); bc.set_categories(Reference(pp, min_col=1, min_row=4, max_row=9)); sm.add_chart(bc, "D3")
sm["A14"] = "Tip: a friendly reminder works best a few days before the due date."; sm["A14"].font = Font(italic=True, color="777777")
howto(wb, C, ["1. Loans: one row per IOU. Give it a reference, the person, whether you lent or borrowed, the date, amount, what it was for and when it's due back.",
              "2. Repayments: log each repayment against the loan reference. Repaid, still owed, days overdue and status (Open, Part repaid, Overdue, Settled) update automatically.",
              "3. People: your net position with each person (add names in column A). Positive means they owe you.",
              "4. Summary: total owed to you, what you owe, overdue loans and who owes you most.",
              "5. Great for friends, family, flatmates and small personal loans. Delete the sample rows first."])
wb.save(OUT / "IOU-Money-Lent-Tracker.xlsx")

# 5. Sales commission tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Plan"
title(st, "Commission plan", "Tiered rates on monthly sales. Change the blue cells to match your plan.")
header(st, ["Monthly sales from", "Up to", "Rate on this band"], [18, 14, 18], freeze=False)
tiers = [(0, 20000, 0.03), (20000, 40000, 0.05), (40000, 70000, 0.07), (70000, None, 0.10)]
for r, (a, b, c) in enumerate(tiers, 4):
    st[f"A{r}"] = a; st[f"B{r}"] = b if b else "and above"; st[f"C{r}"] = c
    for x in "ABC": st[f"{x}{r}"].fill = PatternFill("solid", fgColor="D3F9D8")
    st[f"A{r}"].number_format = st[f"B{r}"].number_format = M; st[f"C{r}"].number_format = "0.0%"
inputs(st, [("Monthly sales target", 45000, M), ("Bonus for hitting target", 500, M), ("Monthly base salary", 2500, M), ("Pay commission on", "Closed date", None)], start=10, color="D3F9D8")
st["A15"] = "Each band's rate applies only to the sales inside that band (marginal tiers)."; st["A15"].font = Font(italic=True, color="777777")
dl = wb.create_sheet("Deals", 0); title(dl, "Deals", "One row per deal. Only Won deals count towards commission.")
header(dl, ["Closed date", "Client", "Product / service", "Deal value", "Stage", "Expected close", "Probability", "Weighted value", "Paid by client?", "Notes"], [12, 18, 20, 12, 11, 13, 11, 13, 13, 20])
prods = ["Annual licence", "Consulting", "Hardware bundle", "Support plan", "Training"]
for r in range(4, 4 + 46):
    d = today - dt.timedelta(days=random.randint(0, 200)); stg = random.choice(["Won", "Won", "Won", "Lost", "Won"]) if d < today - dt.timedelta(days=10) else random.choice(["Proposal", "Negotiation", "Won"])
    dl[f"B{r}"] = random.choice(["Acme Ltd", "Brightwave", "Corelli & Co", "Delta Foods", "Evergreen", "Fusion Labs", "Granite Group", "Harbour Hotels"]); dl[f"C{r}"] = random.choice(prods); dl[f"D{r}"] = random.choice([2500, 4000, 6000, 8500, 12000, 15000, 3200])
    dl[f"E{r}"] = stg
    if stg in ("Won", "Lost"): dl[f"A{r}"] = d
    else: dl[f"F{r}"] = today + dt.timedelta(days=random.randint(5, 60)); dl[f"G{r}"] = {"Proposal": 0.4, "Negotiation": 0.7}.get(stg, 0.9)
    if stg == "Won": dl[f"I{r}"] = "Yes" if random.random() < 0.85 else "No"
dv(dl, '"Lead,Proposal,Negotiation,Won,Lost"', "E4:E3000"); dv(dl, '"Yes,No"', "I4:I3000")
for r in range(4, 3001):
    dl[f"A{r}"].number_format = dl[f"F{r}"].number_format = "dd mmm yy"; dl[f"D{r}"].number_format = M; dl[f"G{r}"].number_format = "0%"
    dl[f"H{r}"] = f'=IF(OR(D{r}="",E{r}="Won",E{r}="Lost"),"",D{r}*N(G{r}))'; dl[f"H{r}"].number_format = M
for s, col in [("Won", "D3F9D8"), ("Lost", "E9ECEF"), ("Negotiation", "FFF3BF"), ("Proposal", "D0EBFF")]:
    dl.conditional_formatting.add("E4:E3000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
mo = wb.create_sheet("Monthly", 1); title(mo, "Commission by month", "Pick a year on the Summary tab.")
header(mo, ["Month", "Won sales", "Commission", "Target hit?", "Bonus", "Base", "Total pay", "Effective rate"], [10, 13, 13, 11, 10, 11, 12, 13])
for i, m in enumerate(MONTHS):
    r = 4 + i; mo[f"A{r}"] = m
    mo[f"B{r}"] = f'=SUMIFS(Deals!$D$4:$D$3000,Deals!$E$4:$E$3000,"Won",Deals!$A$4:$A$3000,">="&DATE(Summary!$B$3,{i + 1},1),Deals!$A$4:$A$3000,"<"&DATE(Summary!$B$3,{i + 2},1))'
    mo[f"C{r}"] = (f"=MAX(0,MIN(B{r},Plan!$B$4)-Plan!$A$4)*Plan!$C$4+MAX(0,MIN(B{r},Plan!$B$5)-Plan!$A$5)*Plan!$C$5+MAX(0,MIN(B{r},Plan!$B$6)-Plan!$A$6)*Plan!$C$6+MAX(0,B{r}-Plan!$A$7)*Plan!$C$7")
    mo[f"D{r}"] = f'=IF(B{r}>=Plan!$B$10,"Yes","No")'; mo[f"E{r}"] = f'=IF(D{r}="Yes",Plan!$B$11,0)'; mo[f"F{r}"] = "=Plan!$B$12"; mo[f"G{r}"] = f"=C{r}+E{r}+F{r}"; mo[f"H{r}"] = f"=IFERROR(C{r}/B{r},0)"
    for c in "BCEFG": mo[f"{c}{r}"].number_format = M
    mo[f"H{r}"].number_format = "0.0%"
mo["A16"] = "Total"; mo["A16"].font = Font(bold=True)
for c in "BCEFG": mo[f"{c}16"] = f"=SUM({c}4:{c}15)"; mo[f"{c}16"].number_format = M; mo[f"{c}16"].font = Font(bold=True)
mo.conditional_formatting.add("D4:D15", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8"), font=Font(bold=True)))
bc = BarChart(); bc.title = "Won sales vs target"; bc.height = 8; bc.width = 18
bc.add_data(Reference(mo, min_col=2, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(mo, min_col=1, min_row=4, max_row=15)); mo.add_chart(bc, "J3")
sm = wb.create_sheet("Summary", 0); title(sm, "Commission Summary", "This month, this year and your pipeline.")
sm["A3"] = "Year"; sm["B3"] = y; sm["B3"].fill = PatternFill("solid", fgColor="D3F9D8"); sm["A3"].font = Font(bold=True)
TM = f'INDEX(Monthly!B4:B15,MONTH(TODAY()))'
kpis(sm, [("Won sales this month", f"=IF(YEAR(TODAY())=B3,{TM},0)", M), ("Commission this month", "=IF(YEAR(TODAY())=B3,INDEX(Monthly!C4:C15,MONTH(TODAY())),0)", M),
          ("Still needed to hit this month's target", "=MAX(0,Plan!B10-B5)", M), ("Won sales this year", "=Monthly!B16", M), ("Commission + bonus this year", "=Monthly!C16+Monthly!E16", M),
          ("Months target hit", '=COUNTIF(Monthly!D4:D15,"Yes")', "0"), ("Win rate", '=IFERROR(COUNTIF(Deals!E4:E3000,"Won")/(COUNTIF(Deals!E4:E3000,"Won")+COUNTIF(Deals!E4:E3000,"Lost")),0)', "0%"),
          ("Average deal (won)", '=IFERROR(AVERAGEIF(Deals!E4:E3000,"Won",Deals!D4:D3000),0)', M), ("Open pipeline", '=SUMIFS(Deals!D4:D3000,Deals!E4:E3000,"<>Won",Deals!E4:E3000,"<>Lost")', M),
          ("Weighted pipeline", "=SUM(Deals!H4:H3000)", M), ("Won but client hasn't paid", '=SUMIFS(Deals!D4:D3000,Deals!E4:E3000,"Won",Deals!I4:I3000,"No")', M)], start=5, wa=38)
sm["B6"].font = Font(bold=True, size=13, color=C)
sm.conditional_formatting.add("B7", CellIsRule(operator="equal", formula=["0"], fill=PatternFill("solid", fgColor="D3F9D8")))
howto(wb, C, ["1. Plan: set your commission bands (each rate applies to sales inside that band), monthly target, target bonus and base salary.",
              "2. Deals: one row per deal with the client, product, value and stage. Won and lost deals need a closed date; open deals take an expected close date and probability for the weighted pipeline.",
              "3. Monthly: won sales, commission, target hit, bonus and total pay for each month of the year chosen on Summary, with a chart.",
              "4. Summary: this month's sales and commission, how much more you need to hit target, year totals, win rate, average deal and open and weighted pipeline.",
              "5. Delete the sample deals first."])
wb.save(OUT / "Sales-Commission-Tracker.xlsx")
print("built 5")
