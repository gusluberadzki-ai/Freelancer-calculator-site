"""Round 36 spreadsheet products into products/. Run: python3 make_batch31.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(36)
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

# 1. Raffle & prize draw tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Raffle settings", "Blue cells are yours. Ticket numbers are handed out in order as you log sales.")
inputs(st, [("Raffle / event name", "Spring School Fair Raffle", None), ("Ticket price", 2, M), ("First ticket number", 1, "0"), ("Draw date", today + dt.timedelta(days=12), "dd mmm yyyy"), ("Fundraising target", 1500, M)])
st.column_dimensions["A"].width = 28; st.column_dimensions["B"].width = 28
sl = wb.create_sheet("Sales"); title(sl, "Ticket sales", "One row per sale. Enter the seller, buyer and number of tickets; the ticket numbers and amount fill in.")
header(sl, ["Date", "Seller", "Buyer", "Tickets", "From no.", "To no.", "Amount", "Paid?", "Method", "Contact / notes"], [11, 13, 20, 8, 9, 9, 10, 7, 11, 26])
SELL = ["Mrs Patel", "Tom", "Class 3", "Fair stall", "Online"]
BUY = ["J. Smith", "A. Brown", "K. Jones", "L. Taylor", "R. Wilson", "S. Evans", "P. Moore", "D. Clarke", "H. Hughes", "M. Walker", "C. Wright", "E. Green", "F. Hall", "G. King", "N. Lee"]
rr = 4
for k in range(85):
    d = today - dt.timedelta(days=random.randint(0, 30)); t = random.choice([1, 2, 5, 5, 5, 10, 3, 1, 20])
    sl[f"A{rr}"], sl[f"B{rr}"], sl[f"C{rr}"], sl[f"D{rr}"], sl[f"H{rr}"], sl[f"I{rr}"] = d, random.choices(SELL, [20, 15, 20, 30, 15])[0], random.choice(BUY), t, random.choices(["Yes", "No"], [92, 8])[0], random.choice(["Cash", "Cash", "Card", "Bank transfer"])
    rr += 1
for r_ in range(4, 1004):
    sl[f"A{r_}"].number_format = "dd mmm yyyy"; sl[f"G{r_}"].number_format = M
    for x in "ABCDHIJ": sl[f"{x}{r_}"].fill = BLUE
    sl[f"E{r_}"] = f'=IF(N(D{r_})=0,"",Settings!$B$6)' if r_ == 4 else f'=IF(N(D{r_})=0,"",MAX(Settings!$B$6-1,MAX(F$4:F{r_ - 1}))+1)'
    sl[f"F{r_}"] = f'=IF(N(D{r_})=0,"",E{r_}+D{r_}-1)'; sl[f"G{r_}"] = f'=IF(N(D{r_})=0,"",D{r_}*Settings!$B$5)'
dv(sl, '"Yes,No"', "H4:H1003"); dv(sl, '"Cash,Card,Bank transfer,Online,Other"', "I4:I1003")
sl.conditional_formatting.add("H4:H1003", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
S = "Sales!"
pz = wb.create_sheet("Prizes"); title(pz, "Prizes & winners", "List the prizes in draw order. Type the winning ticket number and the winner's name and seller fill in.")
header(pz, ["Prize", "Donated by", "Value", "Thank-you sent?", "Winning ticket", "Winner", "Sold by", "Collected?"], [26, 20, 10, 12, 11, 18, 13, 11])
PR = [("Hamper of local produce", "Green's Deli", 80), ("Family day pass", "Riverside Farm Park", 60), ("Haircut & blow-dry", "Studio Nine", 45), ("Meal for two", "The Old Mill", 70), ("Bottle of fizz", "Corner Shop", 25), ("Garden voucher", "Bloom Nursery", 30), ("Kids' craft kit", "Class 2 parents", 20), ("Car valet", "Shine Car Care", 35), ("Book bundle", "Library friends", 25), ("Cake of your choice", "Mrs Okafor", 20)]
for i, (p, dn, v) in enumerate(PR):
    r_ = 4 + i; pz[f"A{r_}"], pz[f"B{r_}"], pz[f"C{r_}"], pz[f"D{r_}"] = p, dn, v, random.choice(["Yes", "No"])
    if i < 3: pz[f"E{r_}"] = [37, 112, 254][i]; pz[f"H{r_}"] = "Yes" if i == 0 else "No"
for r_ in range(4, 54):
    pz[f"C{r_}"].number_format = M
    for x in "ABCDEH": pz[f"{x}{r_}"].fill = BLUE
    k = f'COUNTIF({S}$E$4:$E$1003,"<="&E{r_})'
    pz[f"F{r_}"] = f'=IF(E{r_}="","",IF({k}=0,"Not sold",IF(E{r_}>INDEX({S}$F$4:$F$1003,{k}),"Not sold",INDEX({S}$C$4:$C$1003,{k}))))'
    pz[f"G{r_}"] = f'=IF(OR(F{r_}="",F{r_}="Not sold"),"",INDEX({S}$B$4:$B$1003,{k}))'
dv(pz, '"Yes,No"', "D4:D53"); dv(pz, '"Yes,No"', "H4:H53")
pz["J3"] = "Random ticket (press F9 to draw again)"; pz["J3"].font = Font(bold=True); pz.column_dimensions["J"].width = 36
pz["J4"] = f"=IF(MAX({S}F4:F1003)=0,\"\",RANDBETWEEN(Settings!B6,MAX({S}F4:F1003)))"; pz["J4"].font = Font(bold=True, size=20, color=C)
pz["J5"] = "Draw from a hat on the day if you prefer; this is a quick fair pick."; pz["J5"].font = Font(italic=True, color="777777")
cs = wb.create_sheet("Costs"); title(cs, "Costs", "Printing tickets, bought prizes, card fees: anything that comes out of the money raised.")
header(cs, ["Date", "Item", "Amount", "Notes"], [11, 26, 10, 26])
for i, (it, a) in enumerate([("Ticket books (printing)", 18.5), ("Bought prize: chocolates", 12), ("Card reader fees", 4.2)]):
    cs[f"A{4 + i}"], cs[f"B{4 + i}"], cs[f"C{4 + i}"] = today - dt.timedelta(days=28 - i * 9), it, a
for r_ in range(4, 54):
    cs[f"A{r_}"].number_format = "dd mmm yyyy"; cs[f"C{r_}"].number_format = M
    for x in "ABCD": cs[f"{x}{r_}"].fill = BLUE
db = wb.create_sheet("Dashboard", 0); title(db, "Raffle Dashboard", "Money raised, tickets sold and prizes, from the other sheets.")
db["A3"] = "=Settings!B4"; db["A3"].font = Font(bold=True, size=13)
kpis(db, [("Tickets sold", f"=SUM({S}D4:D1003)", "0"), ("Money from tickets", f"=SUM({S}G4:G1003)", M), ("Still to collect (unpaid)", f'=SUMIFS({S}G4:G1003,{S}H4:H1003,"No")', M),
          ("Costs", "=SUM(Costs!C4:C53)", M), ("Raised after costs", "=B5-B7", M), ("Target", "=Settings!B8", M), ("Progress to target", "=IFERROR(B8/B9,0)", "0%"),
          ("Number of buyers (sales)", f"=COUNT({S}D4:D1003)", "0"), ("Average sale", "=IFERROR(B5/B11,0)", M), ("Prizes", "=COUNTA(Prizes!A4:A53)", "0"),
          ("Prize value donated", "=SUM(Prizes!C4:C53)", M), ("Thank-yous still to send", '=COUNTIF(Prizes!D4:D53,"No")', "0"), ("Days to the draw", "=MAX(0,Settings!B7-TODAY())", "0")], start=4, wa=26)
db.conditional_formatting.add("B10", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
db["D3"], db["E3"], db["F3"], db["G3"] = "Seller", "Tickets", "Amount", "Unpaid"
for k in range(10):
    r_ = 4 + k; db[f"D{r_}"] = SELL[k] if k < len(SELL) else None; db[f"D{r_}"].fill = BLUE
    db[f"E{r_}"] = f'=IF(D{r_}="","",SUMIFS({S}$D$4:$D$1003,{S}$B$4:$B$1003,D{r_}))'; db[f"F{r_}"] = f'=IF(D{r_}="","",SUMIFS({S}$G$4:$G$1003,{S}$B$4:$B$1003,D{r_}))'
    db[f"G{r_}"] = f'=IF(D{r_}="","",SUMIFS({S}$G$4:$G$1003,{S}$B$4:$B$1003,D{r_},{S}$H$4:$H$1003,"No"))'
    for x in "FG": db[f"{x}{r_}"].number_format = M
for c, w in zip("DEFG", [14, 9, 11, 10]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
bc = BarChart(); bc.title = "Tickets sold by seller"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=3, max_row=8), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=8)); db.add_chart(bc, "D18")
howto(wb, C, ["1. Settings: the raffle name, ticket price, the first ticket number, the draw date and your target.",
              "2. Sales: one row per sale with the seller, buyer and number of tickets. Ticket numbers are given out in order (From no. to To no.) and the amount is worked out. Mark unpaid sales No so you can chase them.",
              "3. Prizes: list prizes in draw order with who donated them and their value. On the day, type each winning ticket number: the winner's name and who sold the ticket appear. The random ticket cell picks a sold number (press F9 or edit any cell to pick again).",
              "4. Costs: anything paid out of the takings. The dashboard shows tickets sold, money raised, unpaid amounts, costs, progress to target, prize value, thank-yous still to send and sales per seller.",
              "5. Keep ticket stubs too, and check local rules for running a raffle or lottery where you live. The sample is a school fair raffle; overwrite it with your own."])
wb.save(OUT / "Raffle-Prize-Draw-Tracker.xlsx")

# 2. Bike maintenance & ride log
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); bk = wb.active; bk.title = "Bikes"
title(bk, "Your bikes", "One row per bike. Total distance adds the starting odometer to every ride you log.")
header(bk, ["Bike", "Type", "Bought", "Cost", "Odometer when you started logging", "Total distance", "Rides", "Spent on maintenance", "Cost per km / mile"], [18, 12, 11, 10, 16, 12, 8, 14, 12], freeze=False)
BIKES = [("Road bike", "Road", 1850, 4200), ("Commuter", "Hybrid", 640, 2150), ("Gravel", "Gravel", 1300, 0)]
for i, (n, t, c_, o) in enumerate(BIKES):
    r_ = 4 + i; bk[f"A{r_}"], bk[f"B{r_}"], bk[f"C{r_}"], bk[f"D{r_}"], bk[f"E{r_}"] = n, t, today - dt.timedelta(days=random.randint(300, 1200)), c_, o
for r_ in range(4, 14):
    bk[f"C{r_}"].number_format = "dd mmm yyyy"; bk[f"D{r_}"].number_format = M; bk[f"H{r_}"].number_format = M; bk[f"I{r_}"].number_format = "0.00"; bk[f"F{r_}"].number_format = "#,##0"
    for x in "ABCDE": bk[f"{x}{r_}"].fill = BLUE
    bk[f"F{r_}"] = f'=IF(A{r_}="","",N(E{r_})+SUMIFS(Rides!$D$4:$D$2003,Rides!$B$4:$B$2003,A{r_}))'
    bk[f"G{r_}"] = f'=IF(A{r_}="","",COUNTIF(Rides!$B$4:$B$2003,A{r_}))'
    bk[f"H{r_}"] = f'=IF(A{r_}="","",SUMIFS(Service!$E$4:$E$503,Service!$B$4:$B$503,A{r_}))'
    bk[f"I{r_}"] = f'=IF(OR(A{r_}="",N(F{r_})-N(E{r_})<=0),"",H{r_}/(F{r_}-E{r_}))'
dv(bk, '"Road,Hybrid,Gravel,Mountain,E-bike,Folding,Cargo,Kids,Other"', "B4:B13")
rd = wb.create_sheet("Rides"); title(rd, "Ride log", "One row per ride. Use km or miles throughout. Time as h:mm (1:45 is 1 hour 45 minutes).")
header(rd, ["Date", "Bike", "Route / purpose", "Distance", "Time (h:mm)", "Elevation gain", "Avg speed", "Type", "Notes"], [11, 13, 22, 9, 10, 11, 9, 11, 24])
ROUTES = [("Commute", "Commuter", 11, 0.6, 80, "Commute"), ("Hill loop", "Road bike", 48, 2.0, 720, "Training"), ("River trail", "Gravel", 32, 1.7, 260, "Leisure"), ("Club ride", "Road bike", 72, 2.9, 900, "Group"), ("Shops", "Commuter", 6, 0.35, 30, "Errand")]
rr = 4; added = {b[0]: 0 for b in BIKES}
for k in range(160):
    d = today - dt.timedelta(days=int(k * 2.2) + random.randint(0, 1)); nm, b, km, h, el, ty = random.choices(ROUTES, [40, 15, 15, 10, 20])[0]
    dist = round(km * random.uniform(.9, 1.15), 1); tm = h * random.uniform(.9, 1.12) / 24
    rd[f"A{rr}"], rd[f"B{rr}"], rd[f"C{rr}"], rd[f"D{rr}"], rd[f"E{rr}"], rd[f"F{rr}"], rd[f"H{rr}"] = d, b, nm, dist, round(tm * 1440) / 1440, int(el * random.uniform(.85, 1.2)), ty
    added[b] += dist; rr += 1
for r_ in range(4, 2004):
    rd[f"A{r_}"].number_format = "dd mmm yyyy"; rd[f"E{r_}"].number_format = "[h]:mm"; rd[f"G{r_}"].number_format = "0.0"; rd[f"D{r_}"].number_format = "0.0"
    for x in "ABCDEFHI": rd[f"{x}{r_}"].fill = BLUE
    rd[f"G{r_}"] = f'=IF(OR(N(D{r_})=0,N(E{r_})=0),"",D{r_}/(E{r_}*24))'
dv(rd, "=Bikes!$A$4:$A$13", "B4:B2003"); dv(rd, '"Commute,Training,Leisure,Group,Errand,Race,Indoor,Tour"', "H4:H2003")
cp = wb.create_sheet("Parts"); title(cp, "Parts & service intervals", "Log when you fit a part and the bike's odometer at that moment. Distance on the part and what's due work themselves out.")
header(cp, ["Bike", "Part", "Fitted on", "Odometer when fitted", "Check / service every", "Replace every", "Distance on part", "To next service", "Status", "Notes"], [13, 18, 11, 12, 12, 11, 11, 11, 12, 22])
PARTS = [("Road bike", "Chain", 3000, 3500), ("Road bike", "Tyres", 1000, 4500), ("Road bike", "Brake pads", 800, 2500), ("Road bike", "Cassette", 3000, 9000), ("Commuter", "Chain", 1500, 3000), ("Commuter", "Brake pads", 600, 1800), ("Commuter", "Tyres", 1000, 5000), ("Gravel", "Chain", 1500, 3000), ("Gravel", "Tyres", 800, 3500), ("Road bike", "Bar tape", 0, 6000)]
start = {b[0]: b[3] for b in BIKES}
for i, (b, p, s_, rp) in enumerate(PARTS):
    r_ = 4 + i; cp[f"A{r_}"], cp[f"B{r_}"], cp[f"C{r_}"], cp[f"D{r_}"], cp[f"E{r_}"], cp[f"F{r_}"] = b, p, today - dt.timedelta(days=random.randint(60, 330)), round(start[b] + added[b] * random.choice([0, 0.2, 0.5, 0.75])), s_ or None, rp
for r_ in range(4, 104):
    cp[f"C{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFJ": cp[f"{x}{r_}"].fill = BLUE
    cp[f"G{r_}"] = f'=IF(A{r_}="","",IFERROR(INDEX(Bikes!$F$4:$F$13,MATCH(A{r_},Bikes!$A$4:$A$13,0))-N(D{r_}),""))'
    cp[f"H{r_}"] = f'=IF(OR(G{r_}="",N(E{r_})=0),"",E{r_}-MOD(G{r_},E{r_}))'
    cp[f"I{r_}"] = f'=IF(G{r_}="","",IF(AND(N(F{r_})>0,G{r_}>=F{r_}),"Replace",IF(AND(N(F{r_})>0,G{r_}>=0.9*F{r_}),"Replace soon",IF(AND(H{r_}<>"",H{r_}<=0.1*N(E{r_})),"Service soon","OK"))))'
    for x in "GH": cp[f"{x}{r_}"].number_format = "#,##0"
dv(cp, "=Bikes!$A$4:$A$13", "A4:A103")
cp.conditional_formatting.add("I4:I103", CellIsRule(operator="equal", formula=['"Replace"'], fill=PatternFill("solid", fgColor="FFC9C9")))
cp.conditional_formatting.add("I4:I103", FormulaRule(formula=['OR(I4="Replace soon",I4="Service soon")'], fill=PatternFill("solid", fgColor="FFF3BF")))
sv = wb.create_sheet("Service"); title(sv, "Service & repair log", "Every repair, part and service, DIY or at a shop.")
header(sv, ["Date", "Bike", "Work done", "Shop / DIY", "Cost", "Notes"], [11, 13, 28, 14, 10, 24])
for i, (b, w, s_, c_) in enumerate([("Road bike", "New chain + cassette", "DIY", 86), ("Commuter", "Puncture repair", "DIY", 6), ("Road bike", "Annual service", "Spokes & Co", 95), ("Commuter", "Brake pads front & rear", "DIY", 24), ("Gravel", "Tubeless sealant top-up", "DIY", 12), ("Road bike", "New tyres (pair)", "Spokes & Co", 110), ("Commuter", "Lights", "DIY", 38)]):
    r_ = 4 + i; sv[f"A{r_}"], sv[f"B{r_}"], sv[f"C{r_}"], sv[f"D{r_}"], sv[f"E{r_}"] = today - dt.timedelta(days=300 - i * 40), b, w, s_, c_
for r_ in range(4, 504):
    sv[f"A{r_}"].number_format = "dd mmm yyyy"; sv[f"E{r_}"].number_format = M
    for x in "ABCDEF": sv[f"{x}{r_}"].fill = BLUE
dv(sv, "=Bikes!$A$4:$A$13", "B4:B503")
R = "Rides!"; db = wb.create_sheet("Dashboard", 0); title(db, "Cycling Dashboard", "Totals for the year in B3; parts due and spending across all your bikes.")
year_cell(db); yr = f'{R}$A$4:$A$2003,">="&DATE($B$3,1,1),{R}$A$4:$A$2003,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Distance this year", f"=SUMIFS({R}$D$4:$D$2003,{yr})", "#,##0"), ("Rides this year", f"=COUNTIFS({yr})", "0"), ("Time in the saddle (h:mm)", f"=SUMIFS({R}$E$4:$E$2003,{yr})", "[h]:mm"),
          ("Average ride", "=IFERROR(B4/B5,0)", "0.0"), ("Longest ride (all time)", f"=MAX({R}D4:D2003)", "0.0"), ("Elevation this year", f"=SUMIFS({R}$F$4:$F$2003,{yr})", "#,##0"),
          ("Average speed", "=IFERROR(B4/(B6*24),0)", "0.0"), ("Spent on bikes this year", '=SUMIFS(Service!$E$4:$E$503,Service!$A$4:$A$503,">="&DATE($B$3,1,1),Service!$A$4:$A$503,"<"&DATE($B$3+1,1,1))', M),
          ("Parts to replace now", '=COUNTIF(Parts!I4:I103,"Replace")', "0"), ("Parts due soon", '=COUNTIF(Parts!I4:I103,"Replace soon")+COUNTIF(Parts!I4:I103,"Service soon")', "0"),
          ("Commute rides this year", f'=COUNTIFS({yr},{R}$H$4:$H$2003,"Commute")', "0")], start=4, wa=26)
db["D3"], db["E3"], db["F3"] = "Bike", "Distance this year", "Rides"
for k in range(6):
    r_ = 4 + k; db[f"D{r_}"] = f'=IF(Bikes!A{4 + k}="","",Bikes!A{4 + k})'
    db[f"E{r_}"] = f'=IF(D{r_}="","",SUMIFS({R}$D$4:$D$2003,{R}$B$4:$B$2003,D{r_},{yr}))'; db[f"F{r_}"] = f'=IF(D{r_}="","",COUNTIFS({R}$B$4:$B$2003,D{r_},{yr}))'; db[f"E{r_}"].number_format = "#,##0"
for c, w in zip("DEF", [14, 14, 8]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
months_table(db, 17, [("Distance", "#,##0", f'SUMIFS({R}$D$4:$D$2003,{R}$A$4:$A$2003,">="&{{m1}},{R}$A$4:$A$2003,"<"&{{m2}})'), ("Rides", "0", f'COUNTIFS({R}$A$4:$A$2003,">="&{{m1}},{R}$A$4:$A$2003,"<"&{{m2}})'), ("Elevation", "#,##0", f'SUMIFS({R}$F$4:$F$2003,{R}$A$4:$A$2003,">="&{{m1}},{R}$A$4:$A$2003,"<"&{{m2}})')])
db.column_dimensions["A"].width = 26
bc = BarChart(); bc.title = "Distance by month"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=17, max_row=29), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=18, max_row=29)); db.add_chart(bc, "F17")
howto(wb, C, ["1. Bikes: one row per bike with its odometer reading when you start logging. Total distance, rides, maintenance spend and cost per km or mile fill in.",
              "2. Rides: date, bike, route, distance, time (h:mm) and elevation. Average speed is worked out. Use km or miles everywhere, not a mix.",
              "3. Parts: when you fit a chain, tyres, pads or a cassette, note the bike's odometer then. Set how often to check or service it and when to replace it (the sample uses typical distances; follow your maker's advice). Status turns yellow when service or replacement is close and red when it's due.",
              "4. Service: every repair or part with its cost. The dashboard shows this year's distance, rides, time, average and longest ride, elevation, speed, spending, parts due and a monthly table and chart.",
              "5. The sample is a rider with three bikes; overwrite it with your own."])
wb.save(OUT / "Bike-Maintenance-Ride-Log.xlsx")

# 3. Race pace calculator & training plan
C = "7048E8"; title, header = kit(C); wb = Workbook(); pc = wb.active; pc.title = "Pace"
title(pc, "Race pace calculator", "Pick a race (or type a distance) and a goal time. Blue cells are yours.")
inputs(pc, [("Race", "Half marathon", None), ("Custom distance in km (if Race = Custom)", 15, "0.00"), ("Goal time: hours", 1, "0"), ("Goal time: minutes", 55, "0"), ("Goal time: seconds", 0, "0"), ("Race date", today + dt.timedelta(days=13 * 7 + 3), "dd mmm yyyy")])
dv(pc, '"5K,10K,Half marathon,Marathon,Custom"', "B4")
pc["D3"], pc["E3"] = "Race", "km"; pc["D3"].font = Font(bold=True); pc["E3"].font = Font(bold=True)
for i, (n, k) in enumerate([("5K", 5), ("10K", 10), ("Half marathon", 21.0975), ("Marathon", 42.195)]): pc[f"D{4 + i}"], pc[f"E{4 + i}"] = n, k
pc["D9"] = "1 mile = 1.609344 km"; pc["D9"].font = Font(italic=True, color="777777")
kpis(pc, [("Distance (km)", '=IF(B4="Custom",N(B5),IFERROR(INDEX(E4:E7,MATCH(B4,D4:D7,0)),0))', "0.000"), ("Distance (miles)", "=B11/1.609344", "0.00"), ("Goal time", "=TIME(0,0,0)+(N(B6)*3600+N(B7)*60+N(B8))/86400", "[h]:mm:ss"),
          ("Pace per km", "=IFERROR(B13/B11,0)", "[m]:ss"), ("Pace per mile", "=IFERROR(B13/B12,0)", "[m]:ss"), ("Speed (km/h)", "=IFERROR(B11/(B13*24),0)", "0.00"), ("Speed (mph)", "=IFERROR(B12/(B13*24),0)", "0.00")], start=11, wa=40)
pc["A19"] = "Training paces (rough guide from your goal pace)"; pc["A19"].font = Font(bold=True, color=C)
for i, (n, f_) in enumerate([("Easy / long runs", 1.25), ("Steady", 1.12), ("Tempo", 0.97), ("Intervals", 0.9)]):
    r_ = 20 + i; pc[f"A{r_}"] = n; pc[f"B{r_}"] = f"=$B$14*{f_}"; pc[f"B{r_}"].number_format = "[m]:ss"; pc[f"C{r_}"] = "per km"
pc["A25"] = "Predict your time from a recent race"; pc["A25"].font = Font(bold=True, color=C)
inputs(pc, [("Recent race distance (km)", 10, "0.00"), ("Recent race time (h:mm:ss)", dt.time(0, 52, 30), "[h]:mm:ss")], start=26)
for i, (n, k) in enumerate([("5K", 5), ("10K", 10), ("Half marathon", 21.0975), ("Marathon", 42.195)]):
    r_ = 29 + i; pc[f"A{r_}"] = f"Predicted {n}"; pc[f"B{r_}"] = f"=IFERROR(B27*({k}/B26)^1.06,0)"; pc[f"B{r_}"].number_format = "[h]:mm:ss"
pc["A33"] = "Uses Riegel's formula (time x distance ratio to the power 1.06). It assumes you have trained for the longer distance."; pc["A33"].font = Font(italic=True, color="777777")
pc.column_dimensions["D"].width = 15
sp = wb.create_sheet("Splits"); title(sp, "Even-pace splits", "Time on the clock at each km and mile for your goal on the Pace sheet. Print it or write the key ones on your arm.")
header(sp, ["km", "Clock time", "", "Mile", "Clock time"], [7, 12, 3, 7, 12], freeze=False)
for i in range(1, 44):
    r_ = 3 + i; sp[f"A{r_}"] = f'=IF({i}<=Pace!$B$11,{i},IF(AND({i}-1<Pace!$B$11,{i}>Pace!$B$11),ROUND(Pace!$B$11,3),""))'
    sp[f"B{r_}"] = f'=IF(A{r_}="","",A{r_}*Pace!$B$14)'; sp[f"B{r_}"].number_format = "[h]:mm:ss"
for i in range(1, 28):
    r_ = 3 + i; sp[f"D{r_}"] = f'=IF({i}<=Pace!$B$12,{i},IF(AND({i}-1<Pace!$B$12,{i}>Pace!$B$12),ROUND(Pace!$B$12,2),""))'
    sp[f"E{r_}"] = f'=IF(D{r_}="","",D{r_}*Pace!$B$15)'; sp[f"E{r_}"].number_format = "[h]:mm:ss"
tp = wb.create_sheet("Plan"); title(tp, "16-week training plan", "Week starts count back from race day. Planned km are a starting point: change them to suit you and log what you actually ran.")
header(tp, ["Week", "Starts", "Focus", "Easy runs (km)", "Quality session", "Quality (km)", "Long run (km)", "Planned total", "Actual km", "Done?", "Notes"], [6, 11, 12, 10, 26, 10, 10, 10, 10, 7, 24])
PLAN = [("Base", 12, "Strides 6 x 20 s", 4, 10), ("Base", 14, "Hills 6 x 45 s", 5, 11), ("Base", 15, "Tempo 15 min", 6, 12), ("Cut back", 12, "Strides", 4, 9),
        ("Build", 16, "Intervals 5 x 3 min", 7, 13), ("Build", 17, "Tempo 20 min", 7, 14), ("Build", 18, "Intervals 6 x 3 min", 8, 15), ("Cut back", 13, "Fartlek 25 min", 6, 11),
        ("Build", 18, "Tempo 25 min", 8, 16), ("Build", 19, "Intervals 4 x 6 min", 9, 17), ("Peak", 20, "Race-pace 3 x 3 km", 10, 18), ("Cut back", 15, "Fartlek 30 min", 7, 13),
        ("Peak", 20, "Tempo 30 min", 9, 19), ("Peak", 20, "Race-pace 2 x 5 km", 11, 16), ("Taper", 14, "Race-pace 3 km", 6, 11), ("Race week", 8, "Strides + race", 3, 21.1)]
for i, (f_, e, q_, qk, l) in enumerate(PLAN):
    r_ = 4 + i; tp[f"A{r_}"] = i + 1; tp[f"B{r_}"] = f"=Pace!$B$9-{(16 - i) * 7}+1"; tp[f"B{r_}"].number_format = "dd mmm"
    tp[f"C{r_}"], tp[f"D{r_}"], tp[f"E{r_}"], tp[f"F{r_}"], tp[f"G{r_}"] = f_, e, q_, qk, l; tp[f"H{r_}"] = f"=N(D{r_})+N(F{r_})+N(G{r_})"
    if i < 3: tp[f"I{r_}"] = round((e + qk + l) * random.uniform(.85, 1.05), 1); tp[f"J{r_}"] = "Yes"
    for x in "CDEFGIJK": tp[f"{x}{r_}"].fill = BLUE
tp["A21"] = "Total"; tp["H21"] = "=SUM(H4:H19)"; tp["I21"] = "=SUM(I4:I19)"; tp["A21"].font = Font(bold=True)
tp["A22"] = "Weeks done"; tp["I22"] = '=COUNTIF(J4:J19,"Yes")'; tp["A22"].font = Font(bold=True)
dv(tp, '"Yes,No,Part"', "J4:J19")
lc = BarChart(); lc.title = "Planned vs actual km"; lc.height = 7; lc.width = 16
lc.add_data(Reference(tp, min_col=8, min_row=3, max_row=19), titles_from_data=True); lc.add_data(Reference(tp, min_col=9, min_row=3, max_row=19), titles_from_data=True)
lc.set_categories(Reference(tp, min_col=1, min_row=4, max_row=19)); tp.add_chart(lc, "A24")
howto(wb, C, ["1. Pace: choose 5K, 10K, half marathon, marathon or Custom (then type the km), and enter your goal time. You get the pace per km and per mile, speed, and rough training paces.",
              "2. Predict: enter a recent race distance and time to see what that suggests for other distances (Riegel's formula; longer races need the training to match).",
              "3. Splits: the clock time at every km and mile at an even pace, ending with the exact race distance.",
              "4. Plan: a 16-week plan with week start dates counted back from your race date. The sample is set for a half marathon; scale the km up or down for your race and experience, and log what you actually ran.",
              "5. This is a general guide, not medical or coaching advice. Build up gradually and rest when something hurts."])
wb.save(OUT / "Race-Pace-Training-Plan.xlsx")

# 4. Charitable donations tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); ch = wb.active; ch.title = "Charities"
title(ch, "Charities & causes", "The charities you support. Totals for the year on the Dashboard fill in from the Donations sheet.")
header(ch, ["Charity", "Cause", "Registration no.", "Regular gift per month", "Given this year", "Given all time", "Website / contact"], [26, 16, 14, 12, 12, 12, 26], freeze=False)
CH = [("Local food bank", "Poverty", 15), ("Children's hospital fund", "Health", 10), ("Wildlife trust", "Environment", 5), ("Animal rescue centre", "Animals", 8), ("Cancer research charity", "Health", 0), ("Disaster relief appeal", "International", 0), ("School PTA", "Education", 0), ("Church / community hall", "Community", 0)]
for i, (n, c_, m) in enumerate(CH): ch[f"A{4 + i}"], ch[f"B{4 + i}"], ch[f"D{4 + i}"] = n, c_, m or None
for r_ in range(4, 34):
    for x in "ABCDG": ch[f"{x}{r_}"].fill = BLUE
    for x in "DEF": ch[f"{x}{r_}"].number_format = M
    ch[f"E{r_}"] = f'=IF(A{r_}="","",SUMIFS(Donations!$D$4:$D$1003,Donations!$B$4:$B$1003,A{r_},Donations!$A$4:$A$1003,">="&DATE(Dashboard!$B$3,1,1),Donations!$A$4:$A$1003,"<"&DATE(Dashboard!$B$3+1,1,1)))'
    ch[f"F{r_}"] = f'=IF(A{r_}="","",SUMIFS(Donations!$D$4:$D$1003,Donations!$B$4:$B$1003,A{r_}))'
dv(ch, '"Poverty,Health,Environment,Animals,Education,Community,International,Faith,Arts,Other"', "B4:B33")
dn = wb.create_sheet("Donations"); title(dn, "Donations", "One row per gift. Tax relief? Yes means the gift qualifies where you live (Gift Aid, a deductible donation and so on).")
header(dn, ["Date", "Charity", "Type", "Amount", "Method", "Tax relief?", "Receipt?", "Reference / notes", "Cause"], [11, 26, 13, 10, 12, 10, 9, 26, 14])
rr = 4
for mth in range(12):
    for (n, c_, m) in CH:
        if m:
            d = dt.date(y, mth + 1, 3)
            if d <= today: dn[f"A{rr}"], dn[f"B{rr}"], dn[f"C{rr}"], dn[f"D{rr}"], dn[f"E{rr}"], dn[f"F{rr}"], dn[f"G{rr}"] = d, n, "Monthly", m, "Direct debit", "Yes", "Yes"; rr += 1
for (n, t, a, d) in [("Cancer research charity", "Sponsorship", 50, dt.date(y, 5, 12)), ("Disaster relief appeal", "One-off", 100, dt.date(y, 3, 2)), ("School PTA", "One-off", 20, dt.date(y, 9, 20)), ("Church / community hall", "In kind", 35, dt.date(y, 11, 8)), ("Local food bank", "One-off", 40, dt.date(y, 12, 1)), ("Wildlife trust", "Membership", 36, dt.date(y, 1, 15)), ("Animal rescue centre", "One-off", 25, dt.date(y, 7, 4))]:
    if d <= today: dn[f"A{rr}"], dn[f"B{rr}"], dn[f"C{rr}"], dn[f"D{rr}"], dn[f"E{rr}"], dn[f"F{rr}"], dn[f"G{rr}"] = d, n, t, a, random.choice(["Card", "Online", "Cash"]), "No" if t in ("In kind", "Sponsorship") else "Yes", random.choice(["Yes", "No"]); rr += 1
for r_ in range(4, 1004):
    dn[f"A{r_}"].number_format = "dd mmm yyyy"; dn[f"D{r_}"].number_format = M
    for x in "ABCDEFGH": dn[f"{x}{r_}"].fill = BLUE
    dn[f"I{r_}"] = f'=IF(B{r_}="","",IFERROR(INDEX(Charities!$B$4:$B$33,MATCH(B{r_},Charities!$A$4:$A$33,0)),"Other"))'
dv(dn, "=Charities!$A$4:$A$33", "B4:B1003"); dv(dn, '"One-off,Monthly,Membership,Sponsorship,In kind,Fundraising,Legacy pledge"', "C4:C1003")
dv(dn, '"Direct debit,Card,Online,Cash,Cheque,Payroll giving"', "E4:E1003"); dv(dn, '"Yes,No"', "F4:G1003")
D_ = "Donations!"; db = wb.create_sheet("Dashboard", 0); title(db, "Giving Dashboard", "Your giving for the year in B3, against the goal you set.")
year_cell(db); yr = f'{D_}$A$4:$A$1003,">="&DATE($B$3,1,1),{D_}$A$4:$A$1003,"<"&DATE($B$3+1,1,1)'
inputs(db, [("Your yearly income (optional)", 42000, M), ("Giving goal (% of income)", 0.02, "0.0%"), ("Tax relief top-up rate (e.g. 25% Gift Aid; 0 if none)", 0.25, "0%")], start=4)
kpis(db, [("Given this year", f"=SUMIFS({D_}$D$4:$D$1003,{yr})", M), ("Goal for the year", "=B4*B5", M), ("Progress to goal", "=IFERROR(B8/B9,0)", "0%"), ("Number of gifts", f"=COUNTIFS({yr})", "0"),
          ("Charities supported", '=COUNTIF(Charities!E4:E33,">0")', "0"), ("Regular giving per month", "=SUM(Charities!D4:D33)", M), ("Tax relief eligible", f'=SUMIFS({D_}$D$4:$D$1003,{yr},{D_}$F$4:$F$1003,"Yes")', M),
          ("Extra the charities can claim", "=B14*B6", M), ("Receipts missing", f'=COUNTIFS({yr},{D_}$G$4:$G$1003,"No")', "0"), ("Share of income given", "=IFERROR(B8/B4,0)", "0.0%")], start=8, wa=44)
db.conditional_formatting.add("B10", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
CAUSES = ["Poverty", "Health", "Environment", "Animals", "Education", "Community", "International", "Faith", "Arts", "Other"]
db["D3"], db["E3"] = "Cause", "Given this year"
for k, c_ in enumerate(CAUSES):
    r_ = 4 + k; db[f"D{r_}"] = c_; db[f"E{r_}"] = f'=SUMIFS({D_}$D$4:$D$1003,{D_}$I$4:$I$1003,D{r_},{yr})'; db[f"E{r_}"].number_format = M
for c in "DE": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 15
months_table(db, 20, [("Given", M, f'SUMIFS({D_}$D$4:$D$1003,{D_}$A$4:$A$1003,">="&{{m1}},{D_}$A$4:$A$1003,"<"&{{m2}})'), ("Tax relief eligible", M, f'SUMIFS({D_}$D$4:$D$1003,{D_}$A$4:$A$1003,">="&{{m1}},{D_}$A$4:$A$1003,"<"&{{m2}},{D_}$F$4:$F$1003,"Yes")')])
db.column_dimensions["A"].width = 44
pi = PieChart(); pi.title = "Giving by cause"; pi.height = 8; pi.width = 11
pi.add_data(Reference(db, min_col=5, min_row=3, max_row=13), titles_from_data=True); pi.set_categories(Reference(db, min_col=4, min_row=4, max_row=13)); db.add_chart(pi, "G3")
howto(wb, C, ["1. Charities: list the charities you give to, their cause and any regular monthly gift. This year's and all-time totals fill in.",
              "2. Donations: one row per gift with the type, amount and method. Mark Tax relief? Yes when the gift qualifies where you live, and Receipt? Yes when you have the receipt.",
              "3. Dashboard: set your income and a giving goal (for example 1-10% of income). See this year's total, progress, regular giving, gifts eligible for tax relief and how much extra the charities can claim at the top-up rate you enter (25% is UK Gift Aid; use 0 if none applies).",
              "4. Giving by cause and month helps when you plan next year or fill in a tax return. Check your own country's rules; this is a record, not tax advice.",
              "5. The sample is one household's year; overwrite it with your own."])
wb.save(OUT / "Charitable-Donations-Tracker.xlsx")

# 5. Yard sale / garage sale tracker
C = "E67700"; title, header = kit(C); wb = Workbook(); sp = wb.active; sp.title = "Sellers"
title(sp, "Sellers & payout", "Selling with family or neighbours? Each item is tagged with its seller, and costs are shared by the share you set.")
header(sp, ["Seller", "Tag colour / code", "Share of costs", "Items listed", "Items sold", "Takings", "Costs share", "Payout"], [16, 14, 11, 10, 10, 11, 11, 11], freeze=False)
SEL = [("Sam", "Red", 0.4), ("Jo", "Blue", 0.3), ("Nan", "Green", 0.3)]
for i, (n, t, s_) in enumerate(SEL): sp[f"A{4 + i}"], sp[f"B{4 + i}"], sp[f"C{4 + i}"] = n, t, s_
for r_ in range(4, 12):
    for x in "ABC": sp[f"{x}{r_}"].fill = BLUE
    sp[f"C{r_}"].number_format = "0%"
    for x in "FGH": sp[f"{x}{r_}"].number_format = M
    sp[f"D{r_}"] = f'=IF(A{r_}="","",COUNTIF(Items!$C$4:$C$1003,A{r_}))'; sp[f"E{r_}"] = f'=IF(A{r_}="","",COUNTIFS(Items!$C$4:$C$1003,A{r_},Items!$F$4:$F$1003,"Yes"))'
    sp[f"F{r_}"] = f'=IF(A{r_}="","",SUMIFS(Items!$G$4:$G$1003,Items!$C$4:$C$1003,A{r_}))'; sp[f"G{r_}"] = f'=IF(A{r_}="","",N(C{r_})*SUM(Costs!$C$4:$C$53))'; sp[f"H{r_}"] = f'=IF(A{r_}="","",F{r_}-G{r_})'
sp["A13"] = "Shares of costs should add up to 100%:"; sp["C13"] = "=SUM(C4:C11)"; sp["C13"].number_format = "0%"; sp["A13"].font = Font(italic=True)
it = wb.create_sheet("Items"); title(it, "Items", "Price everything before the day. On the day, mark Sold? Yes and type what it went for.")
header(it, ["Item", "Category", "Seller", "Asking price", "Bundle / note", "Sold?", "Sold for", "Discount", "If unsold"], [26, 13, 11, 10, 18, 7, 10, 9, 14])
CAT = {"Clothes": [("Winter coat", 12), ("Jeans", 4), ("Kids' wellies", 3), ("Party dress", 8), ("Trainers", 6)], "Toys": [("Lego set", 15), ("Board game", 5), ("Soft toys (bag)", 3), ("Scooter", 12), ("Puzzle", 2)],
       "Books & media": [("Paperbacks (each)", 0.5), ("DVD box set", 4), ("Cookbook", 3), ("Vinyl record", 6)], "Household": [("Table lamp", 8), ("Mirror", 10), ("Dinner set", 15), ("Vase", 3), ("Curtains", 7)],
       "Furniture": [("Bedside table", 20), ("Bookcase", 25), ("Garden chair", 8)], "Electronics": [("Bluetooth speaker", 12), ("Old phone", 20), ("Hair dryer", 6)], "Garden & tools": [("Hedge trimmer", 18), ("Plant pots", 1), ("Toolbox", 10)]}
rr = 4
for cat, lst in CAT.items():
    for n, a in lst:
        for k in range(random.choice([1, 1, 2])):
            sold = random.random() < .68; it[f"A{rr}"], it[f"B{rr}"], it[f"C{rr}"], it[f"D{rr}"] = n, cat, random.choice(SEL)[0], a
            if sold: it[f"F{rr}"] = "Yes"; it[f"G{rr}"] = round(a * random.choice([1, 1, .8, .5, .75]) * 2) / 2 or 0.5
            else: it[f"F{rr}"] = "No"; it[f"I{rr}"] = random.choice(["Charity shop", "Keep", "Sell online", "Recycle"])
            rr += 1
for r_ in range(4, 1004):
    for x in "ABCDEFGI": it[f"{x}{r_}"].fill = BLUE
    for x in "DG": it[f"{x}{r_}"].number_format = M
    it[f"H{r_}"] = f'=IF(OR(F{r_}<>"Yes",N(D{r_})=0,G{r_}=""),"",1-G{r_}/D{r_})'; it[f"H{r_}"].number_format = "0%"
dv(it, "=Sellers!$A$4:$A$11", "C4:C1003"); dv(it, '"Yes,No"', "F4:F1003"); dv(it, '"Charity shop,Keep,Sell online,Recycle,Bin,Give away"', "I4:I1003")
dv(it, '"' + ",".join(list(CAT) + ["Other"]) + '"', "B4:B1003")
it.conditional_formatting.add("A4:I1003", FormulaRule(formula=['$F4="Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
co = wb.create_sheet("Costs"); title(co, "Costs", "Signs, adverts, a pitch fee, change float paid back, snacks for helpers.")
header(co, ["Date", "Item", "Amount", "Paid by", "Notes"], [11, 24, 10, 12, 24])
for i, (n, a, w) in enumerate([("Poster printing", 6.5, "Sam"), ("Local ad / group post boost", 5, "Jo"), ("Price stickers", 2.4, "Nan"), ("Coffee & cake for helpers", 9, "Sam")]):
    co[f"A{4 + i}"], co[f"B{4 + i}"], co[f"C{4 + i}"], co[f"D{4 + i}"] = today - dt.timedelta(days=6 - i), n, a, w
for r_ in range(4, 54):
    co[f"A{r_}"].number_format = "dd mmm yyyy"; co[f"C{r_}"].number_format = M
    for x in "ABCDE": co[f"{x}{r_}"].fill = BLUE
I = "Items!"; db = wb.create_sheet("Dashboard", 0); title(db, "Sale Dashboard", "How the sale went: takings, what sold and what's left.")
kpis(db, [("Items listed", f"=COUNTA({I}A4:A1003)", "0"), ("Items sold", f'=COUNTIF({I}F4:F1003,"Yes")', "0"), ("Sell-through", "=IFERROR(B5/B4,0)", "0%"), ("Takings", f"=SUM({I}G4:G1003)", M),
          ("Asking price of sold items", f'=SUMIFS({I}D4:D1003,{I}F4:F1003,"Yes")', M), ("Average discount given", "=IFERROR(1-B7/B8,0)", "0%"), ("Average sale", "=IFERROR(B7/B5,0)", M),
          ("Costs", "=SUM(Costs!C4:C53)", M), ("Profit after costs", "=B7-B11", M), ("Unsold value (asking)", f'=SUMIFS({I}D4:D1003,{I}F4:F1003,"<>Yes",{I}A4:A1003,"<>")', M),
          ("Unsold going to charity", f'=COUNTIF({I}I4:I1003,"Charity shop")', "0")], start=4, wa=28)
db["D3"], db["E3"], db["F3"], db["G3"] = "Category", "Listed", "Sold", "Takings"
for k, cat in enumerate(list(CAT) + ["Other"]):
    r_ = 4 + k; db[f"D{r_}"] = cat; db[f"E{r_}"] = f'=COUNTIF({I}$B$4:$B$1003,D{r_})'; db[f"F{r_}"] = f'=COUNTIFS({I}$B$4:$B$1003,D{r_},{I}$F$4:$F$1003,"Yes")'
    db[f"G{r_}"] = f'=SUMIFS({I}$G$4:$G$1003,{I}$B$4:$B$1003,D{r_})'; db[f"G{r_}"].number_format = M
for c, w in zip("DEFG", [16, 8, 8, 10]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
bc = BarChart(); bc.title = "Takings by category"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=7, min_row=3, max_row=10), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=10)); db.add_chart(bc, "D14")
howto(wb, C, ["1. Sellers: if several people are selling, list each with their price-tag colour or code and their share of the costs (shares should add up to 100%). Their takings, cost share and payout fill in.",
              "2. Items: list and price everything before the day, with the seller's name. On the day, mark Sold? Yes and type the price it went for. Sold rows turn green, and the discount from the asking price is shown.",
              "3. If unsold: decide what happens to leftovers (charity shop, keep, sell online, recycle).",
              "4. Costs: posters, ads, stickers and so on, with who paid. The dashboard shows items listed and sold, sell-through, takings, average discount, profit after costs, unsold value and takings by category.",
              "5. Pricing tip: most yard sale items sell at 10-30% of their price new; bundle small things. The sample is a three-family sale; overwrite it with your own."])
wb.save(OUT / "Yard-Sale-Tracker.xlsx")
