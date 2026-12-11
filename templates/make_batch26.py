"""Round 31 spreadsheet products into products/. Run: python3 make_batch26.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(31)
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

# 1. Barber & hair stylist income tracker
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); sv = wb.active; sv.title = "Services"
title(sv, "Services & prices", "Your menu. Price and time fill into appointments; product cost is what each service uses (colour, toner, wax).")
header(sv, ["Service", "Minutes", "Price", "Product cost", "Booked (year)", "Revenue (year)"], [24, 9, 10, 11, 11, 12])
svcs = [("Men's cut", 30, 28, 0.5), ("Skin fade", 40, 32, 0.5), ("Beard trim", 20, 15, 0.8), ("Cut & beard", 50, 40, 1.0), ("Women's cut & blow-dry", 60, 52, 1.5),
        ("Kids' cut", 25, 18, 0.3), ("Root colour", 90, 75, 12.0), ("Full highlights", 150, 140, 22.0), ("Blow-dry", 40, 32, 1.0), ("Hot towel shave", 35, 30, 1.5)]
for i, s in enumerate(svcs):
    for j, v in enumerate(s): sv.cell(4 + i, 1 + j, v)
YA = 'Appointments!$A$4:$A$20003,">="&DATE(YEAR(TODAY()),1,1)'
for rr in range(4, 104):
    sv[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Appointments!$D$4:$D$20003,A{rr},Appointments!$I$4:$I$20003,"Completed",{YA}))'
    sv[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Appointments!$E$4:$E$20003,Appointments!$D$4:$D$20003,A{rr},Appointments!$I$4:$I$20003,"Completed",{YA}))'
    for x in "CDF": sv[f"{x}{rr}"].number_format = M
ap = wb.create_sheet("Appointments", 1); title(ap, "Appointments", "One row per appointment. Price fills in from Services (overwrite it for a discount). Only Completed ones count as income.")
header(ap, ["Date", "Time", "Client", "Service", "Price", "Tip", "Retail sales", "Paid by", "Status", "Rebooked?", "Total taken", "Card fee", "Product cost", "Minutes", "Day"], [11, 7, 16, 22, 9, 8, 9, 9, 11, 9, 10, 9, 9, 8, 6])
fn = ["Aaron", "Bilal", "Chris", "Dmitri", "Ellie", "Femi", "Gabe", "Hannah", "Imran", "Jess", "Kofi", "Leo", "Maya", "Noah", "Olu", "Priya", "Rory", "Sian", "Theo", "Usha", "Vince", "Will", "Zoe", "Arjun", "Beth", "Cal", "Dev", "Eva", "Finn", "Grace"]
clients = sorted({f"{random.choice(fn)} {random.choice('ABCDGHJKLMPRSTW')}." for _ in range(160)})[:110]
pref = {c: random.choice(svcs[:6] if random.random() < 0.7 else svcs) for c in clients}; wts = [random.uniform(0.3, 2.0) for _ in clients]
r = 4; d = today - dt.timedelta(days=300)
while d <= today + dt.timedelta(days=10):
    if d.weekday() < 6:
        slots = sorted(random.sample(range(9 * 4, 18 * 4), random.randint(5, 10) if d.weekday() >= 4 else random.randint(3, 8)))
        for sl in slots:
            c = random.choices(clients, wts)[0]; s = pref[c] if random.random() < 0.8 else random.choice(svcs)
            ap[f"A{r}"], ap[f"B{r}"], ap[f"C{r}"], ap[f"D{r}"] = d, dt.time(sl // 4, (sl % 4) * 15), c, s[0]
            if d > today: ap[f"I{r}"] = "Booked"
            else:
                st = random.choices(["Completed", "No-show", "Cancelled"], [92, 4, 4])[0]; ap[f"I{r}"] = st
                if st == "Completed":
                    ap[f"F{r}"] = random.choice([0, 0, 2, 3, 5, 5, 8]); ap[f"H{r}"] = random.choice(["Card", "Card", "Card", "Cash"])
                    if random.random() < 0.12: ap[f"G{r}"] = random.choice([12, 15, 18, 22])
                    ap[f"J{r}"] = "Yes" if random.random() < 0.55 else "No"
            r += 1
    d += dt.timedelta(days=1)
for rr in range(4, 20004):
    ap[f"A{rr}"].number_format = "dd mmm yy"; ap[f"B{rr}"].number_format = "hh:mm"
    ap[f"E{rr}"] = f'=IF(D{rr}="","",IFERROR(VLOOKUP(D{rr},Services!$A$4:$C$103,3,FALSE),0))'
    ap[f"K{rr}"] = f'=IF(I{rr}="Completed",N(E{rr})+N(F{rr})+N(G{rr}),"")'
    ap[f"L{rr}"] = f'=IF(AND(I{rr}="Completed",H{rr}="Card"),K{rr}*Settings!$B$6,"")'
    ap[f"M{rr}"] = f'=IF(I{rr}="Completed",IFERROR(VLOOKUP(D{rr},Services!$A$4:$D$103,4,FALSE),0),"")'
    ap[f"N{rr}"] = f'=IF(I{rr}="Completed",IFERROR(VLOOKUP(D{rr},Services!$A$4:$B$103,2,FALSE),0),"")'
    ap[f"O{rr}"] = f'=IF(A{rr}="","",{wkday(f"A{rr}")})'
    for x in "EFGKLM": ap[f"{x}{rr}"].number_format = M
dv(ap, "=Clients!$A$4:$A$1003", "C4:C20003"); dv(ap, "=Services!$A$4:$A$103", "D4:D20003"); dv(ap, '"Card,Cash,Transfer,Voucher"', "H4:H20003")
dv(ap, '"Booked,Completed,No-show,Cancelled"', "I4:I20003"); dv(ap, '"Yes,No"', "J4:J20003")
ap.conditional_formatting.add("I4:I20003", CellIsRule(operator="equal", formula=['"No-show"'], fill=PatternFill("solid", fgColor="FFC9C9")))
ap.conditional_formatting.add("I4:I20003", CellIsRule(operator="equal", formula=['"Booked"'], fill=PatternFill("solid", fgColor="E7F5FF")))
ap.freeze_panes = "C4"
cl = wb.create_sheet("Clients", 2); title(cl, "Clients", "Visits, spend, tips and when they're due back. Orange = not seen for longer than your usual gap (Settings).")
header(cl, ["Client", "Phone", "Notes (style, clipper guard, allergies)", "Visits (all time)", "Spend (all time)", "Average tip", "No-shows", "Last visit", "Days since", "Next booking"], [16, 13, 28, 9, 11, 9, 8, 11, 8, 11])
for i, c in enumerate(clients):
    cl[f"A{4 + i}"] = c; cl[f"C{4 + i}"] = random.choice(["", "", "No. 2 sides, scissor top", "Low fade, keep length on top", "Sensitive scalp", "Likes it short", ""])
for rr in range(4, 1004):
    cl[f"D{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Appointments!$C$4:$C$20003,A{rr},Appointments!$I$4:$I$20003,"Completed"))'
    cl[f"E{rr}"] = f'=IF(A{rr}="","",SUMIFS(Appointments!$K$4:$K$20003,Appointments!$C$4:$C$20003,A{rr}))'
    cl[f"F{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",SUMIFS(Appointments!$F$4:$F$20003,Appointments!$C$4:$C$20003,A{rr})/D{rr})'
    cl[f"G{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Appointments!$C$4:$C$20003,A{rr},Appointments!$I$4:$I$20003,"No-show"))'
    cl[f"H{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MAXIFS(Appointments!$A$4:$A$20003,Appointments!$C$4:$C$20003,A{rr},Appointments!$I$4:$I$20003,"Completed")),"None"))'
    cl[f"I{rr}"] = f'=IF(OR(A{rr}="",H{rr}="None"),"",TODAY()-H{rr})'
    cl[f"J{rr}"] = f'=IF(A{rr}="","",IFERROR(1/(1/_xlfn.MINIFS(Appointments!$A$4:$A$20003,Appointments!$C$4:$C$20003,A{rr},Appointments!$I$4:$I$20003,"Booked",Appointments!$A$4:$A$20003,">="&TODAY())),"None"))'
    for x in "HJ": cl[f"{x}{rr}"].number_format = "dd mmm yy"
    for x in "EF": cl[f"{x}{rr}"].number_format = M
cl.conditional_formatting.add("I4:I1003", FormulaRule(formula=['AND(ISNUMBER($I4),$I4>Settings!$B$7,$J4="None")'], fill=PatternFill("solid", fgColor="FFD8A8")))
cl.conditional_formatting.add("G4:G1003", CellIsRule(operator="greaterThanOrEqual", formula=["2"], fill=PatternFill("solid", fgColor="FFC9C9")))
ex = wb.create_sheet("Expenses", 3); title(ex, "Expenses", "Chair or booth rent, products, tools, licence, insurance, marketing and software.")
header(ex, ["Date", "Category", "What", "Amount"], [11, 18, 26, 11]); r = 4
for cat, amt, every in [("Chair / booth rent", 180, 7), ("Products & colour", 85, 21), ("Tools & clippers", 60, 75), ("Laundry & towels", 15, 14), ("Booking app", 30, 30), ("Insurance & licence", 220, 365), ("Marketing", 25, 45)]:
    d = today - dt.timedelta(days=random.randint(0, every))
    while d > today - dt.timedelta(days=300): ex[f"A{r}"], ex[f"B{r}"], ex[f"D{r}"] = d, cat, round(amt * random.uniform(0.9, 1.1), 2); r += 1; d -= dt.timedelta(days=every)
for rr in range(4, 3004): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
dv(ex, '"Chair / booth rent,Products & colour,Tools & clippers,Laundry & towels,Booking app,Insurance & licence,Marketing,Training,Other"', "B4:B3003")
se = wb.create_sheet("Settings"); title(se, "Settings", "Goals, card fees and the usual gap between visits.")
inputs(se, [("Monthly take-home goal", 3500, M), ("Tax to set aside", 0.2, "0%"), ("Card fee", 0.0175, "0.00%"), ("Usual gap between visits (days)", 42, "0")], start=4); se.column_dimensions["A"].width = 32
db = wb.create_sheet("Dashboard", 0); title(db, "Chair Dashboard", "Pick a year. Only completed appointments count as income."); year_cell(db)
YA = 'Appointments!$A$4:$A$20003,">="&DATE($B$3,1,1),Appointments!$A$4:$A$20003,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$3003,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3003,"<"&DATE($B$3+1,1,1)'
CP = 'Appointments!$I$4:$I$20003,"Completed"'
kpis(db, [("Appointments completed", f"=COUNTIFS({YA},{CP})", "#,##0"), ("Service income", f"=SUMIFS(Appointments!$E$4:$E$20003,{YA},{CP})", M), ("Tips", f"=SUMIFS(Appointments!$F$4:$F$20003,{YA})", M),
          ("Retail sales", f"=SUMIFS(Appointments!$G$4:$G$20003,{YA})", M), ("Card fees", f"=SUMIFS(Appointments!$L$4:$L$20003,{YA})", M), ("Product cost", f"=SUMIFS(Appointments!$M$4:$M$20003,{YA})", M),
          ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3003,{YE})", M), ("Take-home (before tax)", "=B6+B7+B8-B9-B10-B11", M), ("Tax to set aside", "=MAX(B12,0)*Settings!B5", M),
          ("Average ticket", "=IFERROR((B6+B8)/B5,0)", M), ("Average tip", "=IFERROR(B7/B5,0)", M), ("Earned per hour in the chair", f"=IFERROR((B6+B7)/(SUMIFS(Appointments!$N$4:$N$20003,{YA})/60),0)", M),
          ("Rebooking rate", f'=IFERROR(COUNTIFS({YA},Appointments!$J$4:$J$20003,"Yes")/B5,0)', "0%"), ("No-show rate", f'=IFERROR(COUNTIFS({YA},Appointments!$I$4:$I$20003,"No-show")/(B5+COUNTIFS({YA},Appointments!$I$4:$I$20003,"No-show")),0)', "0.0%"),
          ("Booked from today", '=COUNTIFS(Appointments!$I$4:$I$20003,"Booked",Appointments!$A$4:$A$20003,">="&TODAY())', "0"), ("Clients overdue a visit", '=COUNTIFS(Clients!I4:I1003,">"&Settings!B7,Clients!J4:J1003,"None")', "0"),
          ("Top service", '=IFERROR(INDEX(Services!A4:A103,MATCH(MAX(Services!F4:F103),Services!F4:F103,0)),"")', "@"), ("Busiest day", '=IFERROR(INDEX(D25:D30,MATCH(MAX(E25:E30),E25:E30,0)),"")', "@")], start=5, wa=32, wb_=16)
db["B12"].font = Font(bold=True, size=13, color=C)
for c, t in zip("DEF", ["Day", "Appointments", "Income"]): db[f"{c}24"] = t; db[f"{c}24"].font = Font(bold=True)
for i, dn in enumerate(WD7[:6]):
    rr = 25 + i; db[f"D{rr}"] = dn; db[f"E{rr}"] = f'=COUNTIFS(Appointments!$O$4:$O$20003,D{rr},{YA},{CP})'
    db[f"F{rr}"] = f'=SUMIFS(Appointments!$K$4:$K$20003,Appointments!$O$4:$O$20003,D{rr},{YA})'; db[f"F{rr}"].number_format = M
db.column_dimensions["D"].width = 9; db.column_dimensions["E"].width = 13
months_table(db, 34, [("Income", M, "SUMIFS(Appointments!$K$4:$K$20003,Appointments!$A$4:$A$20003,\">=\"&{m1},Appointments!$A$4:$A$20003,\"<\"&{m2})"), ("Appointments", "0", "COUNTIFS(Appointments!$A$4:$A$20003,\">=\"&{m1},Appointments!$A$4:$A$20003,\"<\"&{m2},Appointments!$I$4:$I$20003,\"Completed\")")])
db.column_dimensions["A"].width = 32
bc = BarChart(); bc.title = "Income by month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=34, max_row=46), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=35, max_row=46)); db.add_chart(bc, "H3")
bc2 = BarChart(); bc2.title = "Appointments by day"; bc2.height = 7; bc2.width = 12; bc2.legend = None
bc2.add_data(Reference(db, min_col=5, min_row=24, max_row=30), titles_from_data=True); bc2.set_categories(Reference(db, min_col=4, min_row=25, max_row=30)); db.add_chart(bc2, "H18")
howto(wb, C, ["1. Services: your menu with minutes, price and the product each one uses. Bookings and revenue for this year fill in.",
              "2. Appointments: date, time, client, service and status (Booked, Completed, No-show, Cancelled). Price fills in (overwrite it for a discount). Add tips, retail sales, how they paid and whether they rebooked. Total, card fee, product cost and minutes fill in.",
              "3. Clients: phone and notes (clipper guard, style, allergies). Visits, spend, average tip, no-shows, last visit, days since and next booking fill in. Orange = overdue a visit with nothing booked: a good list to message.",
              "4. Expenses: chair or booth rent, products, tools, laundry, booking app, insurance and marketing. Settings: goal, tax set-aside, card fee and your usual gap between visits.",
              "5. Dashboard: appointments, service income, tips, retail, fees, costs, take-home, tax, average ticket and tip, earnings per hour, rebooking and no-show rates, upcoming bookings, overdue clients, top service and busiest day, with charts. Delete the sample data first."])
wb.save(OUT / "Barber-Stylist-Income-Tracker.xlsx")

# 2. Fantasy football league tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); tm = wb.active; tm.title = "Teams"
title(tm, "Teams & standings", "One row per team. Record, points, rank and projected payout fill in from Scores. Enter the final place after the playoffs.")
header(tm, ["Team", "Manager", "Buy-in paid?", "Wins", "Losses", "Ties", "Win %", "Points for", "Points against", "Avg per week", "Rank", "Weekly high scores", "Final place", "Payout", "Sort key"], [20, 14, 9, 7, 7, 6, 7, 10, 10, 9, 6, 9, 8, 10, 10])
teams = ["Gridiron Gang", "Blitz Brigade", "End Zone Elite", "Hail Mary Heroes", "Fourth & Long", "Red Zone Raiders", "Pigskin Prophets", "Touchdown Town", "The Audibles", "Sack Masters"]
mgrs = ["Sam", "Jordan", "Alex", "Casey", "Riley", "Taylor", "Morgan", "Jamie", "Drew", "Robin"]
for i, (t, m) in enumerate(zip(teams, mgrs)): tm[f"A{4 + i}"], tm[f"B{4 + i}"], tm[f"C{4 + i}"] = t, m, "Yes" if i != 7 else "No"
for rr in range(4, 24):
    tm[f"D{rr}"] = f'=IF(A{rr}="","",COUNTIF(Scores!$F$4:$F$1003,A{rr}))'; tm[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIF(Scores!$G$4:$G$1003,A{rr}))'
    tm[f"F{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Scores!$B$4:$B$1003,A{rr},Scores!$H$4:$H$1003,"Tie")+COUNTIFS(Scores!$D$4:$D$1003,A{rr},Scores!$H$4:$H$1003,"Tie"))'
    tm[f"G{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})+N(E{rr})+N(F{rr})=0),"",(D{rr}+F{rr}/2)/(D{rr}+E{rr}+F{rr}))'; tm[f"G{rr}"].number_format = "0%"
    tm[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Scores!$C$4:$C$1003,Scores!$B$4:$B$1003,A{rr})+SUMIFS(Scores!$E$4:$E$1003,Scores!$D$4:$D$1003,A{rr}))'
    tm[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Scores!$E$4:$E$1003,Scores!$B$4:$B$1003,A{rr})+SUMIFS(Scores!$C$4:$C$1003,Scores!$D$4:$D$1003,A{rr}))'
    tm[f"J{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})+N(E{rr})+N(F{rr})=0),"",H{rr}/(D{rr}+E{rr}+F{rr}))'
    tm[f"O{rr}"] = f'=IF(A{rr}="","",(D{rr}+F{rr}/2)*100000+H{rr})'
    tm[f"K{rr}"] = f'=IF(A{rr}="","",COUNTIF($O$4:$O$23,">"&O{rr})+1)'
    tm[f"L{rr}"] = f'=IF(A{rr}="","",COUNTIF(Dashboard!$K$5:$K$22,A{rr}))'
    tm[f"N{rr}"] = (f'=IF(A{rr}="","",N(L{rr})*Settings!$B$5+IFERROR(Settings!$B$11*CHOOSE(IF(M{rr}="",K{rr},M{rr}),Settings!$B$7,Settings!$B$8,Settings!$B$9),0))')
    for x in "HIJ": tm[f"{x}{rr}"].number_format = "0.0"
    tm[f"N{rr}"].number_format = M
dv(tm, '"Yes,No"', "C4:C23")
tm.conditional_formatting.add("C4:C23", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
tm.conditional_formatting.add("K4:K23", CellIsRule(operator="lessThanOrEqual", formula=["4"], fill=PatternFill("solid", fgColor="D3F9D8")))
sc = wb.create_sheet("Scores", 1); title(sc, "Weekly scores", "One row per matchup. Winner, loser and the week's high score fill in.")
header(sc, ["Week", "Home team", "Home points", "Away team", "Away points", "Winner", "Loser", "Tie?", "Week high", "High scorer here", "Helper"], [7, 20, 10, 20, 10, 20, 20, 6, 9, 20, 7])
strength = {t: random.uniform(95, 125) for t in teams}; r = 4; WEEKS = 13
order = teams[:]
for wk in range(1, WEEKS + 1):
    fixed, rest = order[0], order[1:]; rest = rest[-(wk - 1) % 9:] + rest[:-(wk - 1) % 9] if wk > 1 else rest
    lineup = [fixed] + rest
    for k in range(5):
        h, a = lineup[k], lineup[9 - k]
        if wk % 2: h, a = a, h
        sc[f"A{r}"], sc[f"B{r}"], sc[f"C{r}"], sc[f"D{r}"], sc[f"E{r}"] = wk, h, round(random.gauss(strength[h], 18), 1), a, round(random.gauss(strength[a], 18), 1); r += 1
for rr in range(4, 1004):
    sc[f"F{rr}"] = f'=IF(OR(B{rr}="",C{rr}="",E{rr}=""),"",IF(C{rr}>E{rr},B{rr},IF(E{rr}>C{rr},D{rr},"")))'
    sc[f"G{rr}"] = f'=IF(OR(B{rr}="",C{rr}="",E{rr}=""),"",IF(C{rr}>E{rr},D{rr},IF(E{rr}>C{rr},B{rr},"")))'
    sc[f"H{rr}"] = f'=IF(OR(B{rr}="",C{rr}="",E{rr}=""),"",IF(C{rr}=E{rr},"Tie",""))'
    sc[f"I{rr}"] = f'=IF(OR(A{rr}="",C{rr}=""),"",MAX(_xlfn.MAXIFS($C$4:$C$1003,$A$4:$A$1003,A{rr}),_xlfn.MAXIFS($E$4:$E$1003,$A$4:$A$1003,A{rr})))'
    sc[f"J{rr}"] = f'=IF(I{rr}="","",IF(C{rr}=I{rr},B{rr},IF(E{rr}=I{rr},D{rr},"")))'
    sc[f"K{rr}"] = f'=IF(OR(J{rr}="",J{rr}=0),"",A{rr})'
    for x in "CEI": sc[f"{x}{rr}"].number_format = "0.0"
for x in "BD": dv(sc, "=Teams!$A$4:$A$23", f"{x}4:{x}1003")
sc.freeze_panes = "B4"
se = wb.create_sheet("Settings"); title(se, "League settings", "Buy-in, weekly high score prize and how the rest of the pot is split.")
inputs(se, [("Buy-in per team", 50, M), ("Weekly high score prize", 10, M), ("Regular season weeks", 14, "0"), ("1st place share", 0.6, "0%"), ("2nd place share", 0.3, "0%"), ("3rd place share", 0.1, "0%")], start=4)
se["A11"] = "Pot left for places"; se["A11"].font = Font(bold=True); se["B11"] = "=MAX(0,B4*COUNTA(Teams!A4:A23)-B5*B6)"; se["B11"].number_format = M
se["A12"] = "Total pot"; se["A12"].font = Font(bold=True); se["B12"] = "=B4*COUNTA(Teams!A4:A23)"; se["B12"].number_format = M
se["A13"] = "Buy-ins collected"; se["A13"].font = Font(bold=True); se["B13"] = '=B4*COUNTIF(Teams!C4:C23,"Yes")'; se["B13"].number_format = M
se["A15"] = "Shares should add up to 100%. Payout = weekly high scores won + place share (current rank until you enter the final place)."; se["A15"].font = Font(italic=True, color="777777")
se.column_dimensions["A"].width = 26
db = wb.create_sheet("Dashboard", 0); title(db, "League Dashboard", "Standings, weekly winners and money.")
kpis(db, [("Weeks played", "=IFERROR(MAX(Scores!A4:A1003),0)", "0"), ("Leader", '=IFERROR(INDEX(Teams!A4:A23,MATCH(1,Teams!K4:K23,0)),"")', "@"), ("Most points", '=IFERROR(INDEX(Teams!A4:A23,MATCH(MAX(Teams!H4:H23),Teams!H4:H23,0)),"")', "@"),
          ("Highest single score", "=MAX(Scores!C4:C1003,Scores!E4:E1003)", "0.0"), ("Lowest single score", "=MIN(Scores!C4:C1003,Scores!E4:E1003)", "0.0"), ("League average per team per week", "=IFERROR(AVERAGE(Scores!C4:C1003,Scores!E4:E1003),0)", "0.0"),
          ("Closest game margin", "=IFERROR(MIN(Scores!L4:L1003),0)", "0.0"), ("Unluckiest (most points against)", '=IFERROR(INDEX(Teams!A4:A23,MATCH(MAX(Teams!I4:I23),Teams!I4:I23,0)),"")', "@"),
          ("Total pot", "=Settings!B12", M), ("Buy-ins still owed", '=Settings!B4*COUNTIF(Teams!C4:C23,"No")', M), ("Weekly prizes paid so far", "=COUNTIF(K5:K22,\"?*\")*Settings!B5", M)], start=4, wa=34, wb_=20)
for rr in range(4, 1004): sc[f"L{rr}"] = f'=IF(OR(C{rr}="",E{rr}=""),"",ABS(C{rr}-E{rr}))'; sc[f"L{rr}"].number_format = "0.0"
sc["L3"] = "Margin"; sc["L3"].font = Font(bold=True, color="FFFFFF"); sc["L3"].fill = PatternFill("solid", fgColor=C)
db["B5"].font = Font(bold=True, size=13, color=C)
for c, t in zip("IJK", ["Week", "High score", "Team"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(18):
    rr = 5 + k; db[f"I{rr}"] = k + 1
    db[f"J{rr}"] = f'=IFERROR(1/(1/MAX(_xlfn.MAXIFS(Scores!$C$4:$C$1003,Scores!$A$4:$A$1003,I{rr}),_xlfn.MAXIFS(Scores!$E$4:$E$1003,Scores!$A$4:$A$1003,I{rr}))),"")'; db[f"J{rr}"].number_format = "0.0"
    db[f"K{rr}"] = f'=IF(J{rr}="","",IFERROR(INDEX(Scores!$J$4:$J$1003,MATCH(I{rr},Scores!$K$4:$K$1003,0)),""))'
db.column_dimensions["K"].width = 20; db.column_dimensions["J"].width = 10
for c, t in zip("ABCDE", ["Standings", "Team", "W-L-T", "Points for", "Payout so far"]): db[f"{c}17"] = t; db[f"{c}17"].font = Font(bold=True)
for k in range(10):
    rr = 18 + k; db[f"A{rr}"] = k + 1
    db[f"B{rr}"] = f'=IFERROR(INDEX(Teams!$A$4:$A$23,MATCH(A{rr},Teams!$K$4:$K$23,0)),"")'
    db[f"C{rr}"] = f'=IF(B{rr}="","",INDEX(Teams!$D$4:$D$23,MATCH(B{rr},Teams!$A$4:$A$23,0))&"-"&INDEX(Teams!$E$4:$E$23,MATCH(B{rr},Teams!$A$4:$A$23,0))&"-"&INDEX(Teams!$F$4:$F$23,MATCH(B{rr},Teams!$A$4:$A$23,0)))'
    db[f"D{rr}"] = f'=IF(B{rr}="","",INDEX(Teams!$H$4:$H$23,MATCH(B{rr},Teams!$A$4:$A$23,0)))'; db[f"D{rr}"].number_format = "0.0"
    db[f"E{rr}"] = f'=IF(B{rr}="","",INDEX(Teams!$L$4:$L$23,MATCH(B{rr},Teams!$A$4:$A$23,0))*Settings!$B$5)'; db[f"E{rr}"].number_format = M
db.column_dimensions["B"].width = 20; db.column_dimensions["C"].width = 9; db.column_dimensions["D"].width = 11; db.column_dimensions["E"].width = 13
bc = BarChart(); bc.title = "Points for"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(tm, min_col=8, min_row=3, max_row=13), titles_from_data=True); bc.set_categories(Reference(tm, min_col=1, min_row=4, max_row=13)); db.add_chart(bc, "M3")
lc = LineChart(); lc.title = "Weekly high score"; lc.height = 7; lc.width = 15; lc.legend = None
lc.add_data(Reference(db, min_col=10, min_row=4, max_row=4 + WEEKS), titles_from_data=True); lc.set_categories(Reference(db, min_col=9, min_row=5, max_row=4 + WEEKS)); db.add_chart(lc, "M18")
howto(wb, C, ["1. Teams: each team, its manager and whether the buy-in is paid (red = not yet). Wins, losses, ties, win %, points for and against, average, rank, weekly high scores and projected payout fill in.",
              "2. Scores: one row per matchup each week with both teams and their points. Winner, loser, ties, the week's high score and margin fill in. Works for any league that plays head-to-head.",
              "3. Settings: buy-in, weekly high score prize, number of regular season weeks and how the rest of the pot is split between 1st, 2nd and 3rd.",
              "4. Final place: after the playoffs, type each team's final place on Teams so the payouts use it instead of the regular season rank.",
              "5. Dashboard: weeks played, leader, most points, highest and lowest scores, league average, closest game, unluckiest team, pot and money owed, the standings table and every week's high scorer, with charts. Replace the sample teams with yours."])
wb.save(OUT / "Fantasy-Football-League-Tracker.xlsx")

# 3. Homeschool hours & attendance log
C = "E67700"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Log"
title(lg, "Daily log", "One row per subject per child per day. School days count once per child per date. Field trips count too.")
header(lg, ["Date", "Student", "Subject", "Minutes", "What we did / resources", "Location", "Hours", "New day", "Day", "Core?"], [11, 12, 16, 8, 32, 11, 7, 7, 6, 7])
sy = dt.date(today.year if today.month >= 8 else today.year - 1, 8, 18)
studs = [("Ella", 4), ("Sam", 7)]
subj = [("Maths", 120, "Core"), ("English / Reading", 120, "Core"), ("Science", 90, "Core"), ("History & Geography", 80, "Core"), ("Art & Music", 50, "Other"), ("PE / Movement", 60, "Other"), ("Languages", 50, "Other"), ("Life skills", 30, "Other")]
acts = {"Maths": ["Fractions workbook p.", "Times tables game", "Long division", "Geometry with blocks", "Word problems"], "English / Reading": ["Read-aloud: chapter ", "Spelling list", "Journal writing", "Library visit", "Grammar lesson"],
        "Science": ["Plant experiment", "Nature walk notes", "Volcano model", "Documentary + quiz", "Magnets"], "History & Geography": ["Ancient Egypt", "Map work", "Timeline project", "Museum trip", "Explorers"],
        "Art & Music": ["Watercolour", "Piano practice", "Clay", "Drawing animals"], "PE / Movement": ["Swimming", "Bike ride", "Yoga", "Park games"], "Languages": ["Spanish app + song", "French words"], "Life skills": ["Baking (measuring)", "Budget game", "Laundry"]}
r = 4; d = sy
while d <= today:
    if d.weekday() < 5 and random.random() < 0.88:
        for st, gr in studs:
            for sb, _, _ in random.sample(subj, random.randint(4, 6)):
                mins = random.choice([45, 60, 60, 75]) if sb in ("Maths", "English / Reading", "Science") else random.choice([30, 45, 60])
                lg[f"A{r}"], lg[f"B{r}"], lg[f"C{r}"], lg[f"D{r}"] = d, st, sb, mins; lg[f"E{r}"] = random.choice(acts[sb]); lg[f"F{r}"] = "Home" if random.random() < 0.85 else random.choice(["Library", "Museum", "Park", "Co-op"]); r += 1
    d += dt.timedelta(days=1)
for rr in range(4, 20004):
    lg[f"A{rr}"].number_format = "dd mmm yy"
    lg[f"G{rr}"] = f'=IF(D{rr}="","",D{rr}/60)'; lg[f"G{rr}"].number_format = "0.00"
    lg[f"H{rr}"] = f'=IF(OR(A{rr}="",B{rr}=""),"",IF(COUNTIFS($A$4:A{rr},A{rr},$B$4:B{rr},B{rr})=1,1,0))'
    lg[f"I{rr}"] = f'=IF(A{rr}="","",{wkday(f"A{rr}")})'; lg[f"J{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Subjects!$A$4:$C$33,3,FALSE),""))'
dv(lg, "=Students!$A$4:$A$9", "B4:B20003"); dv(lg, "=Subjects!$A$4:$A$33", "C4:C20003"); dv(lg, '"Home,Library,Museum,Park,Co-op,Field trip,Online,Other"', "F4:F20003")
lg.freeze_panes = "B4"
st_ = wb.create_sheet("Students", 1); title(st_, "Students", "Up to 6 children. Days and hours this school year fill in (dates on Settings).")
header(st_, ["Student", "Grade / year", "Birthday", "School days", "Total hours", "Core hours", "Days target met?", "Hours target met?"], [14, 11, 11, 10, 10, 10, 12, 12])
for i, (n, g) in enumerate(studs): st_[f"A{4 + i}"], st_[f"B{4 + i}"] = n, g
SYR = 'Log!$A$4:$A$20003,">="&Settings!$B$4,Log!$A$4:$A$20003,"<="&Settings!$B$5'
for rr in range(4, 10):
    st_[f"C{rr}"].number_format = "dd mmm yy"
    st_[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$H$4:$H$20003,Log!$B$4:$B$20003,A{rr},{SYR}))'
    st_[f"E{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$G$4:$G$20003,Log!$B$4:$B$20003,A{rr},{SYR}))'
    st_[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$G$4:$G$20003,Log!$B$4:$B$20003,A{rr},Log!$J$4:$J$20003,"Core",{SYR}))'
    st_[f"G{rr}"] = f'=IF(A{rr}="","",IF(D{rr}>=Settings!$B$6,"Yes","Not yet"))'; st_[f"H{rr}"] = f'=IF(A{rr}="","",IF(E{rr}>=Settings!$B$7,"Yes","Not yet"))'
    for x in "EF": st_[f"{x}{rr}"].number_format = "0.0"
su = wb.create_sheet("Subjects", 2); title(su, "Subjects", "Your subjects, a yearly hour goal for each (optional) and whether it counts as core.")
header(su, ["Subject", "Yearly goal (hours, per child)", "Core / Other"] + [f"Student {k + 1} hours" for k in range(6)], [20, 14, 10] + [10] * 6)
for i, s in enumerate(subj):
    for j, v in enumerate(s): su.cell(4 + i, 1 + j, v)
for k in range(6):
    su.cell(3, 4 + k).value = f'=IF(Students!A{4 + k}="","Student {k + 1}",Students!A{4 + k})'
    for rr in range(4, 34):
        cc = su.cell(rr, 4 + k); cc.value = f'=IF(OR($A{rr}="",Students!$A${4 + k}=""),"",SUMIFS(Log!$G$4:$G$20003,Log!$C$4:$C$20003,$A{rr},Log!$B$4:$B$20003,Students!$A${4 + k},{SYR}))'; cc.number_format = "0.0"
dv(su, '"Core,Other"', "C4:C33")
for k in range(6):
    col = L(4 + k)
    su.conditional_formatting.add(f"{col}4:{col}33", FormulaRule(formula=[f'AND(ISNUMBER({col}4),N($B4)>0,{col}4>=$B4)'], fill=PatternFill("solid", fgColor="D3F9D8")))
se = wb.create_sheet("Settings"); title(se, "Settings", "Your school year and the targets you need to meet (check your local rules).")
inputs(se, [("School year starts", sy, "dd mmm yyyy"), ("School year ends", dt.date(sy.year + 1, 6, 12), "dd mmm yyyy"), ("Required school days", 180, "0"), ("Required hours", 900, "0"), ("Required core hours", 540, "0")], start=4)
se.column_dimensions["A"].width = 24; se.column_dimensions["B"].width = 14
db = wb.create_sheet("Dashboard", 0); title(db, "Homeschool Dashboard", "This school year (dates on Settings). Student 1 and 2 progress, plus the whole family.")
kpis(db, [("School year", '=TEXT(Settings!B4,"mmm yyyy")&" to "&TEXT(Settings!B5,"mmm yyyy")', "@"), ("Weeks into the year", "=MAX(0,ROUNDDOWN((MIN(TODAY(),Settings!B5)-Settings!B4)/7,0))", "0"),
          ("Year complete (by calendar)", "=MIN(1,MAX(0,(TODAY()-Settings!B4)/(Settings!B5-Settings!B4)))", "0%"),
          ("Student 1", "=Students!A4", "@"), ("  School days", "=Students!D4", "0"), ("  Days target progress", "=IFERROR(Students!D4/Settings!B6,0)", "0%"), ("  Hours", "=Students!E4", "0.0"), ("  Hours target progress", "=IFERROR(Students!E4/Settings!B7,0)", "0%"), ("  Core hours progress", "=IFERROR(Students!F4/Settings!B8,0)", "0%"),
          ("Student 2", '=IF(Students!A5="","",Students!A5)', "@"), ("  School days", "=N(Students!D5)", "0"), ("  Days target progress", "=IFERROR(N(Students!D5)/Settings!B6,0)", "0%"), ("  Hours", "=N(Students!E5)", "0.0"), ("  Hours target progress", "=IFERROR(N(Students!E5)/Settings!B7,0)", "0%"), ("  Core hours progress", "=IFERROR(N(Students!F5)/Settings!B8,0)", "0%"),
          ("Hours this week (everyone)", '=SUMIFS(Log!G4:G20003,Log!A4:A20003,">="&TODAY()-WEEKDAY(TODAY(),2)+1)', "0.0"), ("Days away from home (field trips etc.)", f'=COUNTIFS({SYR},Log!$F$4:$F$20003,"<>Home",Log!$H$4:$H$20003,1)', "0")], start=4, wa=36, wb_=16)
for rr in (7, 13):
    db[f"A{rr}"].font = Font(bold=True, color=C); db[f"B{rr}"].font = Font(bold=True, color=C)
db.conditional_formatting.add("B9:B12", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFA94D"))
db.conditional_formatting.add("B15:B18", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFA94D"))
for c, t in zip("DEF", ["Subject", "Hours (all)", "Goal (all)"]): db[f"{c}23"] = t; db[f"{c}23"].font = Font(bold=True)
for i in range(8):
    rr = 24 + i; db[f"D{rr}"] = f'=IF(Subjects!A{4 + i}="","",Subjects!A{4 + i})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",SUMIFS(Log!$G$4:$G$20003,Log!$C$4:$C$20003,D{rr},{SYR}))'; db[f"E{rr}"].number_format = "0.0"
    db[f"F{rr}"] = f'=IF(D{rr}="","",N(Subjects!B{4 + i})*COUNTA(Students!$A$4:$A$9))'
db.column_dimensions["D"].width = 20; db.column_dimensions["E"].width = 11; db.column_dimensions["F"].width = 11
db["A34"] = "Month"; db["B34"] = "Hours"; db["C34"] = "Days (all children)"
for c in "ABC": db[f"{c}34"].font = Font(bold=True)
for i in range(11):
    rr = 35 + i; db[f"A{rr}"] = f'=TEXT(EDATE(DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4),1),{i}),"mmm yy")'
    m1 = f"EDATE(DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4),1),{i})"; m2 = f"EDATE(DATE(YEAR(Settings!$B$4),MONTH(Settings!$B$4),1),{i + 1})"
    db[f"B{rr}"] = f'=SUMIFS(Log!$G$4:$G$20003,Log!$A$4:$A$20003,">="&{m1},Log!$A$4:$A$20003,"<"&{m2})'; db[f"B{rr}"].number_format = "0.0"
    db[f"C{rr}"] = f'=SUMIFS(Log!$H$4:$H$20003,Log!$A$4:$A$20003,">="&{m1},Log!$A$4:$A$20003,"<"&{m2})'
bc = BarChart(); bc.title = "Hours by month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=34, max_row=45), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=35, max_row=45)); db.add_chart(bc, "H3")
pc = PieChart(); pc.title = "Hours by subject"; pc.height = 7; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=23, max_row=31), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=24, max_row=31)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Settings: the first and last day of your school year and the days and hours you need (rules differ by state and country, so check yours; you can leave a target at 0).",
              "2. Students: up to six children. School days, total and core hours and whether targets are met fill in for the current school year.",
              "3. Subjects: your subjects, an optional yearly hour goal and whether each counts as core. Hours per child fill in; green = goal reached.",
              "4. Log: one row per subject per child per day with minutes, what you did and where. A school day counts once per child per date, so field trips and library days count too.",
              "5. Dashboard: weeks in, progress towards day, hour and core-hour targets for two children, hours this week, days out, hours by subject and by month. Print the Log or Students sheet as your attendance record. Delete the sample data first."])
wb.save(OUT / "Homeschool-Hours-Log.xlsx")

# 4. Step counter & walking challenge
C = "0CA678"; title, header = kit(C); wb = Workbook(); stp = wb.active; stp.title = "Steps"
title(stp, "Daily steps", "One row per day, oldest first. Distance is worked out from your stride (Settings) unless you type it. Green = goal met.")
header(stp, ["Date", "Steps", "Distance (if known)", "Distance", "Active minutes", "Goal met?", "Streak", "Day", "Notes"], [11, 9, 10, 9, 9, 8, 7, 6, 24])
d = today - dt.timedelta(days=240); r = 4; base = 6200
while d <= today:
    base = min(11000, base + random.uniform(-40, 70)); wkend = d.weekday() >= 5
    s = int(max(1500, random.gauss(base * (1.25 if wkend else 1.0), 2200)))
    stp[f"A{r}"], stp[f"B{r}"], stp[f"E{r}"] = d, s, int(s / 110 + random.randint(-5, 10))
    if random.random() < 0.04: stp[f"I{r}"] = random.choice(["Hike!", "Rainy, stayed in", "Long walk with friends", "Sick day", "Parkrun"])
    if d == today: stp[f"B{r}"] = 8412
    r += 1; d += dt.timedelta(days=1)
for rr in range(4, 4004):
    stp[f"A{rr}"].number_format = "dd mmm yy"; stp[f"B{rr}"].number_format = "#,##0"
    stp[f"D{rr}"] = f'=IF(B{rr}="","",IF(N(C{rr})>0,C{rr},B{rr}*Settings!$B$5/100000))'; stp[f"D{rr}"].number_format = "0.00"
    stp[f"F{rr}"] = f'=IF(B{rr}="","",IF(B{rr}>=Settings!$B$4,"Yes","No"))'
    stp[f"G{rr}"] = f'=IF(B{rr}="","",IF(F{rr}="Yes",1,0))' if rr == 4 else f'=IF(B{rr}="","",IF(F{rr}="Yes",N(G{rr - 1})+1,0))'
    stp[f"H{rr}"] = f'=IF(A{rr}="","",{wkday(f"A{rr}")})'
stp.conditional_formatting.add("F4:F4003", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
stp.conditional_formatting.add("B4:B4003", DataBarRule(start_type="num", start_value=0, end_type="max", color="63E6BE"))
stp.freeze_panes = "A4"
ch = wb.create_sheet("Challenges", 1); title(ch, "Walking challenges", "Set a virtual distance challenge with a start date. Progress and an estimated finish date (at your 30-day pace) fill in.")
header(ch, ["Challenge", "Distance", "Start date", "Walked so far", "Done", "Left", "Estimated finish", "Status"], [30, 9, 11, 11, 7, 9, 13, 11])
for i, (n, km, st) in enumerate([("Walk 2,000 km this year", 2000, dt.date(today.year, 1, 1)), ("Virtual Camino (about 780 km)", 780, today - dt.timedelta(days=100)), ("100 km this month", 100, today.replace(day=1)), ("Length of the country (about 1,400 km)", 1400, today - dt.timedelta(days=200)), ("42 km in a week", 42, today - dt.timedelta(days=6))]):
    ch[f"A{4 + i}"], ch[f"B{4 + i}"], ch[f"C{4 + i}"] = n, km, st
for rr in range(4, 54):
    ch[f"C{rr}"].number_format = "dd mmm yy"
    ch[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Steps!$D$4:$D$4003,Steps!$A$4:$A$4003,">="&C{rr}))'; ch[f"D{rr}"].number_format = "#,##0.0"
    ch[f"E{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",MIN(1,D{rr}/B{rr}))'; ch[f"E{rr}"].number_format = "0%"
    ch[f"F{rr}"] = f'=IF(A{rr}="","",MAX(0,B{rr}-D{rr}))'; ch[f"F{rr}"].number_format = "#,##0.0"
    ch[f"G{rr}"] = f'=IF(OR(A{rr}="",F{rr}=0),"",IFERROR(TODAY()+ROUNDUP(F{rr}/Dashboard!$B$15,0),""))'; ch[f"G{rr}"].number_format = "dd mmm yy"
    ch[f"H{rr}"] = f'=IF(A{rr}="","",IF(F{rr}=0,"Finished!","On the way"))'
ch.conditional_formatting.add("E4:E53", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="63E6BE"))
se = wb.create_sheet("Settings"); title(se, "Settings", "Your goal and stride length. To measure stride: walk 10 steps, measure the distance in cm and divide by 10.")
inputs(se, [("Daily step goal", 8000, "#,##0"), ("Stride length (cm)", 74, "0"), ("Distance unit label", "km", "@")], start=4); se.column_dimensions["A"].width = 24
se["A8"] = "For miles, enter your stride in cm and change the label: distance is shown in km unless you divide stride by 1.609 (e.g. 74 / 1.609 = 46)."; se["A8"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Steps Dashboard", "Your last 7 and 30 days, streaks and totals. Pick a year for the monthly table."); year_cell(db)
L30 = 'Steps!$A$4:$A$4003,">"&TODAY()-30'; L7 = 'Steps!$A$4:$A$4003,">"&TODAY()-7'
kpis(db, [("Steps today", '=SUMIFS(Steps!B4:B4003,Steps!A4:A4003,TODAY())', "#,##0"), ("Steps in the last 7 days", f"=SUMIFS(Steps!$B$4:$B$4003,{L7})", "#,##0"),
          ("Daily average (7 days)", f"=IFERROR(AVERAGEIFS(Steps!$B$4:$B$4003,{L7}),0)", "#,##0"), ("Daily average (30 days)", f"=IFERROR(AVERAGEIFS(Steps!$B$4:$B$4003,{L30}),0)", "#,##0"),
          ("Goal hit rate (30 days)", f'=IFERROR(COUNTIFS({L30},Steps!$F$4:$F$4003,"Yes")/COUNTIFS({L30},Steps!$B$4:$B$4003,">0"),0)', "0%"), ("Current streak (days at goal)", '=IFERROR(INDEX(Steps!G4:G4003,COUNT(Steps!B4:B4003)),0)', "0"),
          ("Best streak", "=MAX(Steps!G4:G4003)", "0"), ("Best day ever", "=MAX(Steps!B4:B4003)", "#,##0"), ("Date of best day", '=IFERROR(INDEX(Steps!A4:A4003,MATCH(B12,Steps!B4:B4003,0)),"")', "dd mmm yyyy"),
          ("Total distance (all time)", "=SUM(Steps!D4:D4003)", "#,##0.0"), ("Distance per day (30 days)", f"=IFERROR(SUMIFS(Steps!$D$4:$D$4003,{L30})/30,0)", "0.00"),
          ("Active minutes per day (30 days)", f"=IFERROR(AVERAGEIFS(Steps!$E$4:$E$4003,{L30}),0)", "0"), ("Your strongest day of the week", '=IFERROR(INDEX(D25:D31,MATCH(MAX(E25:E31),E25:E31,0)),"")', "@")], start=5, wa=34, wb_=14)
db["B8"].font = Font(bold=True, size=13, color=C)
for c, t in zip("DE", ["Day", "Average steps"]): db[f"{c}24"] = t; db[f"{c}24"].font = Font(bold=True)
for i, dn in enumerate(WD7):
    rr = 25 + i; db[f"D{rr}"] = dn; db[f"E{rr}"] = f'=IFERROR(AVERAGEIFS(Steps!$B$4:$B$4003,Steps!$H$4:$H$4003,D{rr}),0)'; db[f"E{rr}"].number_format = "#,##0"
db.column_dimensions["D"].width = 8; db.column_dimensions["E"].width = 13
months_table(db, 34, [("Steps", "#,##0", "SUMIFS(Steps!$B$4:$B$4003,Steps!$A$4:$A$4003,\">=\"&{m1},Steps!$A$4:$A$4003,\"<\"&{m2})"), ("Days at goal", "0", "COUNTIFS(Steps!$A$4:$A$4003,\">=\"&{m1},Steps!$A$4:$A$4003,\"<\"&{m2},Steps!$F$4:$F$4003,\"Yes\")")])
db.column_dimensions["A"].width = 34
db["G24"] = "Day"; db["H24"] = "Steps"
for c in "GH": db[f"{c}24"].font = Font(bold=True)
for k in range(30):
    rr = 25 + k; db[f"G{rr}"] = f"=TODAY()-{29 - k}"; db[f"G{rr}"].number_format = "dd mmm"
    db[f"H{rr}"] = f'=SUMIFS(Steps!$B$4:$B$4003,Steps!$A$4:$A$4003,G{rr})'
lc = LineChart(); lc.title = "Last 30 days"; lc.height = 7; lc.width = 16; lc.legend = None
lc.add_data(Reference(db, min_col=8, min_row=24, max_row=54), titles_from_data=True); lc.set_categories(Reference(db, min_col=7, min_row=25, max_row=54)); db.add_chart(lc, "J3")
bc = BarChart(); bc.title = "Steps by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=34, max_row=46), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=35, max_row=46)); db.add_chart(bc, "J18")
howto(wb, C, ["1. Steps: one row per day, oldest first, with the steps from your phone or watch. Distance is worked out from your stride length (or type it if your device gives it). Add active minutes and notes if you like. Goal met and streak fill in.",
              "2. Settings: your daily step goal and stride length (walk 10 steps, measure the distance in cm and divide by 10).",
              "3. Challenges: pick a virtual distance (a famous walk, a total for the year, a month goal) and a start date. Walked so far, % done, distance left and an estimated finish date at your current pace fill in.",
              "4. Dashboard: steps today and this week, 7 and 30-day averages, goal hit rate, current and best streak, best day, total distance, distance and active minutes per day and your strongest weekday, with a 30-day chart and monthly totals.",
              "5. Delete the sample data first. Tip: fill in a few days at a time from your phone's health app."])
wb.save(OUT / "Step-Walking-Challenge-Tracker.xlsx")

# 5. Carpool & shared car cost splitter
C = "364FC7"; title, header = kit(C); wb = Workbook(); pe = wb.active; pe.title = "People"
title(pe, "People & balances", "Up to 6 people. Positive balance = the group owes them; negative = they owe. Settle-up payments are counted.")
header(pe, ["Name", "Phone", "Trips driven", "Distance driven", "Trips ridden", "Paid out (trips driven + shared costs)", "Their share of costs", "Settle-ups paid", "Settle-ups received", "Balance"], [14, 13, 9, 10, 9, 14, 12, 11, 11, 11])
people = ["Anna", "Ben", "Chloe", "Dev"]
for i, p in enumerate(people): pe[f"A{4 + i}"] = p
tr = wb.create_sheet("Trips", 1); title(tr, "Trips", "One row per trip. Put 1 under everyone who rode, the driver included. Cost = distance × rate per km (Settings) + tolls and parking, split equally.")
header(tr, ["Date", "Driver", "Route / notes", "Distance", "Tolls & parking", "Trip cost"] + ["P1", "P2", "P3", "P4", "P5", "P6"] + ["People", "Cost each"], [11, 12, 22, 9, 10, 10] + [7] * 6 + [8, 10])
for k in range(6): tr.cell(3, 7 + k).value = f'=IF(People!A{4 + k}="","P{k + 1}",People!A{4 + k})'
r = 4; d = today - dt.timedelta(days=150)
while d <= today:
    if d.weekday() < 5:
        drv = people[d.weekday() % 4] if random.random() < 0.85 else random.choice(people)
        tr[f"A{r}"], tr[f"B{r}"], tr[f"C{r}"], tr[f"D{r}"] = d, drv, "Home to office (return)", round(random.uniform(36, 40), 1)
        for k, p in enumerate(people):
            if p == drv or random.random() < 0.85: tr.cell(r, 7 + k, 1)
        if random.random() < 0.15: tr[f"E{r}"] = random.choice([6, 8, 12])
        r += 1
    elif random.random() < 0.08:
        drv = random.choice(people); tr[f"A{r}"], tr[f"B{r}"], tr[f"C{r}"], tr[f"D{r}"], tr[f"E{r}"] = d, drv, random.choice(["Football away game", "Day trip to the coast", "Concert"]), random.randint(80, 220), random.choice([10, 15, 20])
        for k, p in enumerate(people):
            if p == drv or random.random() < 0.6: tr.cell(r, 7 + k, 1)
        r += 1
    d += dt.timedelta(days=1)
for rr in range(4, 5004):
    tr[f"A{rr}"].number_format = "dd mmm yy"
    tr[f"F{rr}"] = f'=IF(OR(A{rr}="",B{rr}=""),"",N(D{rr})*Settings!$B$4+N(E{rr}))'
    tr[f"M{rr}"] = f'=IF(F{rr}="","",SUM(G{rr}:L{rr}))'
    tr[f"N{rr}"] = f'=IF(OR(F{rr}="",N(M{rr})=0),"",F{rr}/M{rr})'
    for x in "EFN": tr[f"{x}{rr}"].number_format = M
dv(tr, "=People!$A$4:$A$9", "B4:B5003")
tr.conditional_formatting.add("G4:L5003", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", fgColor="DBE4FF")))
tr.freeze_panes = "D4"
sx = wb.create_sheet("Shared costs", 2); title(sx, "Shared costs", "Costs for a shared car (insurance, servicing, tax) or anything else split between everyone. Put 1 under who shares it.")
header(sx, ["Date", "Paid by", "What", "Amount"] + ["P1", "P2", "P3", "P4", "P5", "P6"] + ["People", "Cost each"], [11, 12, 22, 10] + [7] * 6 + [8, 10])
for k in range(6): sx.cell(3, 5 + k).value = f'=IF(People!A{4 + k}="","P{k + 1}",People!A{4 + k})'
for i, (w, a, p) in enumerate([("Car wash & vacuum", 24, "Chloe"), ("Parking permit (office)", 180, "Ben"), ("Snacks for road trip", 32, "Dev")]):
    rr = 4 + i; sx[f"A{rr}"], sx[f"B{rr}"], sx[f"C{rr}"], sx[f"D{rr}"] = today - dt.timedelta(days=100 - 30 * i), p, w, a
    for k in range(4): sx.cell(rr, 5 + k, 1)
for rr in range(4, 1004):
    sx[f"A{rr}"].number_format = "dd mmm yy"; sx[f"D{rr}"].number_format = M
    sx[f"K{rr}"] = f'=IF(D{rr}="","",SUM(E{rr}:J{rr}))'; sx[f"L{rr}"] = f'=IF(OR(D{rr}="",N(K{rr})=0),"",D{rr}/K{rr})'; sx[f"L{rr}"].number_format = M
dv(sx, "=People!$A$4:$A$9", "B4:B1003")
pa = wb.create_sheet("Settle-ups", 3); title(pa, "Settle-up payments", "When someone pays someone back, log it here so the balances update.")
header(pa, ["Date", "From", "To", "Amount", "How"], [11, 12, 12, 10, 14])
pa["A4"], pa["B4"], pa["C4"], pa["D4"], pa["E4"] = today - dt.timedelta(days=60), "Dev", "Anna", 40, "Bank transfer"
for rr in range(4, 1004): pa[f"A{rr}"].number_format = "dd mmm yy"; pa[f"D{rr}"].number_format = M
dv(pa, "=People!$A$4:$A$9", "B4:C1003")
for k in range(6):
    rr = 4 + k; tc = L(7 + k); scc = L(5 + k)
    pe[f"C{rr}"] = f'=IF(A{rr}="","",COUNTIF(Trips!$B$4:$B$5003,A{rr}))'
    pe[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Trips!$D$4:$D$5003,Trips!$B$4:$B$5003,A{rr}))'
    pe[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Trips!${tc}$4:${tc}$5003,1,Trips!$B$4:$B$5003,"<>"&A{rr}))'
    pe[f"F{rr}"] = f"=IF(A{rr}=\"\",\"\",SUMIFS(Trips!$F$4:$F$5003,Trips!$B$4:$B$5003,A{rr})+SUMIFS('Shared costs'!$D$4:$D$1003,'Shared costs'!$B$4:$B$1003,A{rr}))"
    pe[f"G{rr}"] = f"=IF(A{rr}=\"\",\"\",SUMIFS(Trips!$N$4:$N$5003,Trips!${tc}$4:${tc}$5003,1)+SUMIFS('Shared costs'!$L$4:$L$1003,'Shared costs'!${scc}$4:${scc}$1003,1))"
    pe[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(\'Settle-ups\'!$D$4:$D$1003,\'Settle-ups\'!$B$4:$B$1003,A{rr}))'
    pe[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(\'Settle-ups\'!$D$4:$D$1003,\'Settle-ups\'!$C$4:$C$1003,A{rr}))'
    pe[f"J{rr}"] = f'=IF(A{rr}="","",F{rr}-G{rr}+H{rr}-I{rr})'
    for x in "FGHIJ": pe[f"{x}{rr}"].number_format = M
    pe[f"D{rr}"].number_format = "#,##0"
pe.conditional_formatting.add("J4:J9", CellIsRule(operator="lessThan", formula=["-0.005"], fill=PatternFill("solid", fgColor="FFC9C9")))
pe.conditional_formatting.add("J4:J9", CellIsRule(operator="greaterThan", formula=["0.005"], fill=PatternFill("solid", fgColor="D3F9D8")))
pe["A12"] = "Check: balances add up to"; pe["A12"].font = Font(bold=True); pe["B12"] = "=ROUND(SUM(J4:J9),2)"; pe["B12"].number_format = M
pe["A13"] = "Should be 0. If not, check every trip has a driver and at least one person ticked."; pe["A13"].font = Font(italic=True, color="777777")
se = wb.create_sheet("Settings"); title(se, "Settings", "The rate per km covers fuel and wear. Work it out below or type your own.")
inputs(se, [("Cost per km", "=ROUND(B8/100*B9+B10,3)", "0.000"), ("", None, None), ("", None, None), ("", None, None), ("Fuel use (litres per 100 km)", 6.5, "0.0"), ("Fuel price per litre", 1.85, M), ("Wear & tear per km", 0.05, "0.00")], start=4)
se["A6"] = "Calculator"; se["A6"].font = Font(bold=True, color=C); se.column_dimensions["A"].width = 30
se["A12"] = "Electric car? Use kWh per 100 km and price per kWh instead. Or overwrite B4 with an agreed rate."; se["A12"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Carpool Dashboard", "Who owes what, right now. Pick a year for the monthly table."); year_cell(db)
kpis(db, [("Trips", "=COUNT(Trips!A4:A5003)", "0"), ("Distance", "=SUM(Trips!D4:D5003)", "#,##0"), ("Trip costs", "=SUM(Trips!F4:F5003)", M), ("Shared costs", "=SUM('Shared costs'!D4:D1003)", M),
          ("Average people per trip", "=IFERROR(AVERAGE(Trips!M4:M5003),0)", "0.0"), ("Cost per person per trip (average)", "=IFERROR(AVERAGE(Trips!N4:N5003),0)", M),
          ("Saved vs. everyone driving alone", "=SUM(Trips!O4:O5003)", M),
          ("Owes the most", '=IFERROR(INDEX(People!A4:A9,MATCH(MIN(People!J4:J9),People!J4:J9,0)),"")', "@"), ("Is owed the most", '=IFERROR(INDEX(People!A4:A9,MATCH(MAX(People!J4:J9),People!J4:J9,0)),"")', "@")], start=5, wa=34, wb_=14)
for rr in range(4, 5004): tr[f"O{rr}"] = f'=IF(OR(F{rr}="",N(M{rr})=0),"",F{rr}*(M{rr}-1))'; tr[f"O{rr}"].number_format = M
tr["O3"] = "Saved"; tr["O3"].font = Font(bold=True, color="FFFFFF"); tr["O3"].fill = PatternFill("solid", fgColor=C)
for c, t in zip("DEF", ["Person", "Balance", "What to do"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(6):
    rr = 5 + k; db[f"D{rr}"] = f'=IF(People!A{4 + k}="","",People!A{4 + k})'; db[f"E{rr}"] = f'=IF(D{rr}="","",People!J{4 + k})'; db[f"E{rr}"].number_format = M
    db[f"F{rr}"] = f'=IF(D{rr}="","",IF(E{rr}<-0.005,"Pays in "&TEXT(-E{rr},"0.00"),IF(E{rr}>0.005,"Gets back "&TEXT(E{rr},"0.00"),"All square")))'
db.column_dimensions["D"].width = 12; db.column_dimensions["E"].width = 11; db.column_dimensions["F"].width = 20
db.conditional_formatting.add("E5:E10", CellIsRule(operator="lessThan", formula=["-0.005"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("E5:E10", CellIsRule(operator="greaterThan", formula=["0.005"], fill=PatternFill("solid", fgColor="D3F9D8")))
db["D12"] = "Easiest way to settle: everyone who 'pays in' sends it to the person who 'gets back' the most, then log it on Settle-ups."; db["D12"].font = Font(italic=True, color="777777")
months_table(db, 16, [("Trips", "0", "COUNTIFS(Trips!$A$4:$A$5003,\">=\"&{m1},Trips!$A$4:$A$5003,\"<\"&{m2})"), ("Cost", M, "SUMIFS(Trips!$F$4:$F$5003,Trips!$A$4:$A$5003,\">=\"&{m1},Trips!$A$4:$A$5003,\"<\"&{m2})")])
db.column_dimensions["A"].width = 34
bc = BarChart(); bc.title = "Balances"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=4, max_row=8), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=5, max_row=8)); db.add_chart(bc, "H3")
b2 = BarChart(); b2.title = "Trip costs by month"; b2.height = 7; b2.width = 13; b2.legend = None
b2.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(b2, "H18")
howto(wb, C, ["1. People: up to six names. Trips driven and ridden, distance, money paid out, their share and the balance fill in. Green = is owed; red = owes.",
              "2. Settings: the cost per km, worked out from fuel use, fuel price and wear (or type an agreed rate).",
              "3. Trips: date, driver, distance and any tolls or parking. Put 1 under everyone who rode, the driver included. The trip cost is split equally and the driver is credited with the whole cost.",
              "4. Shared costs: anything else split between people (a shared car's insurance, a parking permit, a car wash). Settle-ups: log paybacks so balances stay right.",
              "5. Dashboard: trips, distance, costs, people per trip, cost each, money saved by sharing, and a who-pays-who table, with charts. Balances always add up to zero. Delete the sample data first."])
wb.save(OUT / "Carpool-Cost-Splitter.xlsx")
print("built 5")
