"""Round 18 spreadsheet products into products/. Run: python3 make_batch13.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
today = dt.date.today(); y = today.year
random.seed(18)
def kpis(ws, rows, start=4, wa=28, wb_=14):
    for r, (a, f, nf_) in enumerate(rows, start):
        ws[f"A{r}"] = a; ws[f"B{r}"] = f; ws[f"B{r}"].number_format = nf_; ws[f"A{r}"].font = Font(bold=True); ws[f"B{r}"].fill = SOFT
    ws.column_dimensions["A"].width = wa; ws.column_dimensions["B"].width = wb_
def inputs(ws, rows, start=4, color="DBE4FF"):
    for r, (n, v, f) in enumerate(rows, start):
        ws[f"A{r}"] = n; ws[f"A{r}"].font = Font(bold=True)
        if v is not None: ws[f"B{r}"] = v; ws[f"B{r}"].fill = PatternFill("solid", fgColor=color)
        if f: ws[f"B{r}"].number_format = f

# 1. Petty cash log
C = "5C940D"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Log"
title(lg, "Petty Cash Log", "Every top-up and every spend. The running balance and receipt check fill in.")
header(lg, ["Date", "Voucher no.", "Description", "Category", "Paid to / by", "Cash in", "Cash out", "Balance", "Receipt?", "Approved by"], [11, 10, 30, 14, 18, 10, 10, 11, 9, 13])
cats = ["Office supplies", "Postage", "Refreshments", "Travel", "Cleaning", "Repairs", "Staff welfare", "Other"]
lg["A4"] = today - dt.timedelta(days=58); lg["C4"] = "Opening float"; lg["F4"] = 200; lg["B4"] = "F001"
spends = [("Stamps & envelopes", "Postage", 14.2), ("Milk, tea & coffee", "Refreshments", 9.8), ("Printer paper", "Office supplies", 22.5), ("Taxi to client", "Travel", 18), ("Cleaning spray & cloths", "Cleaning", 7.6),
          ("Birthday cake for Sam", "Staff welfare", 16), ("Parcel to supplier", "Postage", 8.4), ("Biscuits", "Refreshments", 4.5), ("Light bulbs", "Repairs", 11.9), ("Train ticket", "Travel", 23.4), ("Pens & sticky notes", "Office supplies", 9.3),
          ("Milk & sugar", "Refreshments", 5.2), ("Key cutting", "Repairs", 6.5), ("Recorded delivery", "Postage", 3.85)]
r = 5; d = today - dt.timedelta(days=55)
for k, (n, c, a) in enumerate(spends):
    if k == 8: lg[f"A{r}"] = d; lg[f"B{r}"] = "T002"; lg[f"C{r}"] = "Top-up from bank"; lg[f"F{r}"] = 150; r += 1
    d += dt.timedelta(days=random.randint(1, 5)); lg[f"A{r}"] = min(d, today); lg[f"B{r}"] = f"V{k + 1:03d}"; lg[f"C{r}"] = n; lg[f"D{r}"] = c; lg[f"E{r}"] = random.choice(["Post Office", "Corner shop", "Staples", "Taxi", "Hardware shop", ""]) or None
    lg[f"G{r}"] = a; lg[f"I{r}"] = "Yes" if k != 9 else "No"; lg[f"J{r}"] = "Manager"; r += 1
dv(lg, '"' + ",".join(cats) + '"', "D4:D2000"); dv(lg, '"Yes,No"', "I4:I2000")
for r in range(4, 2001):
    lg[f"A{r}"].number_format = "dd mmm yy"; lg[f"H{r}"] = f'=IF(AND(F{r}="",G{r}=""),"",SUM($F$4:F{r})-SUM($G$4:G{r}))'
    for c in "FGH": lg[f"{c}{r}"].number_format = M
lg.conditional_formatting.add("I4:I2000", FormulaRule(formula=['AND(G4<>"",I4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
lg.conditional_formatting.add("H4:H2000", CellIsRule(operator="lessThan", formula=["Summary!$B$5"], font=Font(bold=True, color="C0392B")))
rc = wb.create_sheet("Cash count", 1); title(rc, "Cash count", "Count the tin and compare it with the log.")
inputs(rc, [("Count date", today, "dd mmm yyyy"), ("Counted by", "Office manager", None)], color="E9FAC8")
header(rc, ["Note / coin", "Value", "How many", "Total"], [16, 10, 11, 12], row=7, freeze=False)
for i, v in enumerate([50, 20, 10, 5, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01]):
    r = 8 + i; rc[f"A{r}"] = f"{v:g}"; rc[f"B{r}"] = v; rc[f"D{r}"] = f"=B{r}*N(C{r})"; rc[f"D{r}"].number_format = M; rc[f"B{r}"].number_format = "0.00"
for r, n in zip(range(8, 20), [0, 6, 4, 3, 4, 3, 3, 5, 3, 1, 0, 0]): rc[f"C{r}"] = n
for r, (a, f) in enumerate([("Cash in tin", "=SUM(D8:D19)"), ("Balance per log", "=Summary!B9"), ("Difference", "=B21-B22")], 21):
    rc[f"A{r}"] = a; rc[f"A{r}"].font = Font(bold=True); rc[f"B{r}"] = f; rc[f"B{r}"].number_format = M; rc[f"B{r}"].fill = SOFT
rc["A24"] = '=IF(ABS(B23)<0.005,"Balanced ✓",IF(B23<0,"Cash short by "&TEXT(-B23,"0.00"),"Cash over by "&TEXT(B23,"0.00")))'; rc["A24"].font = Font(bold=True, size=12, color=C)
sm = wb.create_sheet("Summary", 0); title(sm, "Petty Cash Summary", "Set the float and the top-up warning level.")
inputs(sm, [("Float amount", 200, M), ("Warn when balance below", 50, M)], color="E9FAC8")
kpis(sm, [("Total cash in", "=SUM(Log!F4:F2000)", M), ("Total spent", "=SUM(Log!G4:G2000)", M), ("Current balance", "=B7-B8", M), ("Top-up needed to restore float", "=MAX(0,B4-B9)", M),
          ("Spends missing a receipt", '=COUNTIFS(Log!G4:G2000,">0",Log!I4:I2000,"<>Yes")', "0"), ("Spent this month", '=SUMIFS(Log!G4:G2000,Log!A4:A2000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))', M),
          ("Status", '=IF(B9<B5,"Top up now","OK")', "@")], start=7, wa=32)
sm["B9"].font = Font(bold=True, size=13, color=C)
sm.conditional_formatting.add("B13", CellIsRule(operator="equal", formula=['"Top up now"'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True)))
header(sm, ["Category", "Spent", "Count"], [32, 14, 10], row=16, freeze=False)
for i, c in enumerate(cats):
    r = 17 + i; sm[f"A{r}"] = c; sm[f"B{r}"] = f"=SUMIFS(Log!$G$4:$G$2000,Log!$D$4:$D$2000,A{r})"; sm[f"C{r}"] = f'=COUNTIFS(Log!$D$4:$D$2000,A{r},Log!$G$4:$G$2000,">0")'; sm[f"B{r}"].number_format = M
pc = PieChart(); pc.title = "Spending by category"; pc.height = 8; pc.width = 12
pc.add_data(Reference(sm, min_col=2, min_row=16, max_row=24), titles_from_data=True); pc.set_categories(Reference(sm, min_col=1, min_row=17, max_row=24)); sm.add_chart(pc, "E3")
howto(wb, C, ["1. Summary: set the float amount (how much the tin should hold) and the balance at which you want a top-up warning.",
              "2. Log: record every top-up in 'Cash in' and every purchase in 'Cash out', with a voucher number, category and whether there's a receipt. The running balance updates and spends with no receipt turn red.",
              "3. Cash count: count the notes and coins in the tin. It compares the cash with the log and tells you if you're balanced, short or over.",
              "4. Summary shows the current balance, how much to top up to restore the float, missing receipts and spending by category.",
              "5. Change the note and coin values on the Cash count tab to match your currency. Delete the sample rows first."])
wb.save(OUT / "Petty-Cash-Log.xlsx")

# 2. Fuel economy tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); fl = wb.active; fl.title = "Fill-ups"
title(fl, "Fuel Log", "Fill the tank to full each time and enter the odometer reading. Economy is worked out between full fills.")
header(fl, ["Date", "Vehicle", "Odometer", "Litres", "Price per litre", "Total cost", "Full tank?", "Station", "Distance", "L/100 km", "MPG (UK)", "MPG (US)", "Cost per km"], [11, 14, 11, 9, 12, 11, 10, 14, 10, 10, 10, 10, 11])
r = 4; od = {"Family car": 48210, "Van": 102300}; d = today - dt.timedelta(days=170)
while d < today:
    for v, base in [("Family car", 6.2), ("Van", 9.1)]:
        if v == "Van" and random.random() < 0.4: continue
        dist = random.randint(380, 620) if v == "Family car" else random.randint(450, 700); od[v] += dist
        lit = round(dist * random.uniform(base * 0.92, base * 1.1) / 100, 1); pr = round(random.uniform(1.62, 1.85), 3)
        fl[f"A{r}"] = d; fl[f"B{r}"] = v; fl[f"C{r}"] = od[v]; fl[f"D{r}"] = lit; fl[f"E{r}"] = pr; fl[f"G{r}"] = "Yes"; fl[f"H{r}"] = random.choice(["Shell", "BP", "Esso", "Supermarket"]); r += 1
    d += dt.timedelta(days=random.randint(10, 16))
fl["A4"].value = fl["A4"].value
dv(fl, "=Vehicles!$A$4:$A$13", "B4:B3000"); dv(fl, '"Yes,No"', "G4:G3000")
for r in range(4, 3001):
    p = f'$B$4:B{r - 1}' if r > 4 else None
    fl[f"F{r}"] = f'=IF(OR(D{r}="",E{r}=""),"",D{r}*E{r})'
    if r == 4: fl[f"I{r}"] = '=""'
    else: fl[f"I{r}"] = f'=IF(OR(C{r}="",G{r}<>"Yes",COUNTIFS($B$4:B{r - 1},B{r},$G$4:G{r - 1},"Yes")=0),"",C{r}-_xlfn.MAXIFS($C$4:C{r - 1},$B$4:B{r - 1},B{r},$G$4:G{r - 1},"Yes"))'
    # litres since last full tank (include partial fills in between)
    if r == 4: fl[f"J{r}"] = '=""'
    else: fl[f"J{r}"] = f'=IF(OR(I{r}="",N(I{r})<=0),"",(SUMIFS($D$4:D{r},$B$4:B{r},B{r},$C$4:C{r},">"&(C{r}-I{r})))/I{r}*100)'
    fl[f"K{r}"] = f'=IF(J{r}="","",282.481/J{r})'; fl[f"L{r}"] = f'=IF(J{r}="","",235.215/J{r})'
    fl[f"M{r}"] = f'=IF(OR(I{r}="",N(I{r})<=0),"",SUMIFS($F$4:F{r},$B$4:B{r},B{r},$C$4:C{r},">"&(C{r}-I{r}))/I{r})'
    fl[f"A{r}"].number_format = "dd mmm yy"; fl[f"C{r}"].number_format = "#,##0"; fl[f"E{r}"].number_format = "0.000"; fl[f"F{r}"].number_format = M
    for c in "JKL": fl[f"{c}{r}"].number_format = "0.0"
    fl[f"M{r}"].number_format = "0.000"; fl[f"I{r}"].number_format = "#,##0"
fl.freeze_panes = "C4"
vh = wb.create_sheet("Vehicles", 1); title(vh, "Vehicles", "List each vehicle once.")
header(vh, ["Vehicle", "Make & model", "Fuel", "Tank size (L)", "Fill-ups", "Distance logged", "Avg L/100 km", "Avg MPG (UK)", "Fuel spend", "Cost per km", "Best L/100 km"], [14, 20, 10, 12, 10, 14, 12, 12, 12, 11, 12])
for r, (a, b, c, t) in enumerate([("Family car", "Ford Focus 1.0", "Petrol", 52), ("Van", "VW Transporter", "Diesel", 80)], 4): vh[f"A{r}"], vh[f"B{r}"], vh[f"C{r}"], vh[f"D{r}"] = a, b, c, t
dv(vh, '"Petrol,Diesel,LPG,Hybrid,Other"', "C4:C13")
for r in range(4, 14):
    vh[f"E{r}"] = f'=IF(A{r}="","",COUNTIF(\'Fill-ups\'!$B$4:$B$3000,A{r}))'
    vh[f"F{r}"] = f'=IF(A{r}="","",SUMIFS(\'Fill-ups\'!$I$4:$I$3000,\'Fill-ups\'!$B$4:$B$3000,A{r}))'
    vh[f"G{r}"] = f'=IF(OR(A{r}="",N(F{r})=0),"",SUMIFS(\'Fill-ups\'!$D$4:$D$3000,\'Fill-ups\'!$B$4:$B$3000,A{r},\'Fill-ups\'!$I$4:$I$3000,">0")/F{r}*100)'
    vh[f"H{r}"] = f'=IF(G{r}="","",282.481/G{r})'
    vh[f"I{r}"] = f'=IF(A{r}="","",SUMIFS(\'Fill-ups\'!$F$4:$F$3000,\'Fill-ups\'!$B$4:$B$3000,A{r}))'
    vh[f"J{r}"] = f'=IF(OR(A{r}="",N(F{r})=0),"",SUMIFS(\'Fill-ups\'!$F$4:$F$3000,\'Fill-ups\'!$B$4:$B$3000,A{r},\'Fill-ups\'!$I$4:$I$3000,">0")/F{r})'
    vh[f"K{r}"] = f'=IF(OR(A{r}="",N(F{r})=0),"",_xlfn.MINIFS(\'Fill-ups\'!$J$4:$J$3000,\'Fill-ups\'!$B$4:$B$3000,A{r}))'
    vh[f"F{r}"].number_format = "#,##0"; vh[f"I{r}"].number_format = M; vh[f"J{r}"].number_format = "0.000"
    for c in "GHK": vh[f"{c}{r}"].number_format = "0.0"
db = wb.create_sheet("Dashboard", 0); title(db, "Fuel Dashboard", "Pick a vehicle and year.")
db["A3"] = "Vehicle"; db["B3"] = "Family car"; db["A4"] = "Year"; db["B4"] = y
for c in ("B3", "B4"): db[c].fill = PatternFill("solid", fgColor="D0EBFF")
db["A3"].font = db["A4"].font = Font(bold=True); dv(db, "=Vehicles!$A$4:$A$13", "B3")
V = "'Fill-ups'!$B$4:$B$3000,$B$3,'Fill-ups'!$A$4:$A$3000,\">=\"&DATE($B$4,1,1),'Fill-ups'!$A$4:$A$3000,\"<\"&DATE($B$4+1,1,1)"
kpis(db, [("Fill-ups", f"=COUNTIFS({V})", "0"), ("Litres", f"=SUMIFS('Fill-ups'!$D$4:$D$3000,{V})", "#,##0.0"), ("Fuel spend", f"=SUMIFS('Fill-ups'!$F$4:$F$3000,{V})", M),
          ("Distance", f"=SUMIFS('Fill-ups'!$I$4:$I$3000,{V})", "#,##0"), ("Average L/100 km", f"=IFERROR(SUMIFS('Fill-ups'!$D$4:$D$3000,{V},'Fill-ups'!$I$4:$I$3000,\">0\")/B9*100,\"\")", "0.0"),
          ("Average MPG (UK)", '=IFERROR(282.481/B10,"")', "0.0"), ("Average MPG (US)", '=IFERROR(235.215/B10,"")', "0.0"), ("Cost per km", f"=IFERROR(SUMIFS('Fill-ups'!$F$4:$F$3000,{V},'Fill-ups'!$I$4:$I$3000,\">0\")/B9,\"\")", "0.000"),
          ("Average price per litre", "=IFERROR(B8/B7,\"\")", "0.000"), ("Projected yearly fuel cost", f'=IFERROR(B8/MAX(1,MIN(TODAY(),DATE($B$4,12,31))-DATE($B$4,1,1)+1)*365,"")', M)], start=6, wa=30)
db["B10"].font = Font(bold=True, size=13, color=C)
header(db, ["Month", "Spend", "Distance", "L/100 km"], [30, 12, 11, 11], row=18, freeze=False)
for i, m in enumerate(MONTHS):
    r = 19 + i; cond = f"'Fill-ups'!$B$4:$B$3000,$B$3,'Fill-ups'!$A$4:$A$3000,\">=\"&DATE($B$4,{i + 1},1),'Fill-ups'!$A$4:$A$3000,\"<\"&DATE($B$4,{i + 2},1)"
    db[f"A{r}"] = m; db[f"B{r}"] = f"=SUMIFS('Fill-ups'!$F$4:$F$3000,{cond})"; db[f"C{r}"] = f"=SUMIFS('Fill-ups'!$I$4:$I$3000,{cond})"
    db[f"D{r}"] = f"=IFERROR(SUMIFS('Fill-ups'!$D$4:$D$3000,{cond},'Fill-ups'!$I$4:$I$3000,\">0\")/C{r}*100,NA())"
    db[f"B{r}"].number_format = M; db[f"C{r}"].number_format = "#,##0"; db[f"D{r}"].number_format = "0.0"
db.conditional_formatting.add("D19:D30", FormulaRule(formula=["ISNA(D19)"], font=Font(color="FFFFFF")))
bc = BarChart(); bc.title = "Fuel spend by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "F3")
lc = LineChart(); lc.title = "Economy (L/100 km)"; lc.height = 7; lc.width = 16; lc.legend = None
lc.add_data(Reference(db, min_col=4, min_row=18, max_row=30), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(lc, "F18")
howto(wb, C, ["1. Vehicles: list each car, van or motorbike once.",
              "2. Fill-ups: each time you buy fuel, enter the date, vehicle, odometer reading, litres and price per litre. Say whether you filled the tank to full.",
              "3. Economy is calculated between full fills: litres used divided by distance driven, shown as L/100 km, UK MPG and US MPG, with cost per km. Partial fills are counted at the next full fill.",
              "4. Dashboard: pick a vehicle and year for spend, distance, average economy, cost per km, projected yearly fuel cost and monthly charts. Vehicles compares all your vehicles.",
              "5. Using miles and gallons? Enter miles in the odometer column; the cost-per-km figures then become cost per mile. Delete the sample rows first."])
wb.save(OUT / "Fuel-Economy-Tracker.xlsx")

# 3. Volunteer hours tracker
C = "D9480F"; title, header = kit(C); wb = Workbook(); hl = wb.active; hl.title = "Hours"
title(hl, "Volunteer Hours Log", "One row per session. Hours are worked out from start and end times.")
header(hl, ["Date", "Volunteer", "Organisation / project", "Activity", "Start", "End", "Break (min)", "Hours", "Miles / km", "Verified by", "Notes"], [11, 16, 22, 18, 8, 8, 10, 8, 10, 14, 22])
vols = ["Amira", "Ben", "Chloe", "Dan", "Eve", "Femi"]; orgs = [("Food bank", "Sorting donations"), ("Food bank", "Delivery driver"), ("Animal shelter", "Dog walking"), ("Park friends", "Litter pick"), ("Library", "Reading buddy"), ("Charity shop", "Till & sorting")]
r = 4
for k in range(60):
    d = today - dt.timedelta(days=random.randint(0, 300)); o, a = random.choice(orgs); s = random.choice([9, 10, 13, 14, 17])
    hl[f"A{r}"] = d; hl[f"B{r}"] = random.choice(vols); hl[f"C{r}"] = o; hl[f"D{r}"] = a; hl[f"E{r}"] = dt.time(s, 0); hl[f"F{r}"] = dt.time(s + random.choice([2, 3, 4]), random.choice([0, 30])); hl[f"G{r}"] = random.choice([0, 0, 15])
    hl[f"I{r}"] = random.choice([0, 3, 5, 8]) if "Delivery" not in a else random.randint(15, 40); hl[f"J{r}"] = random.choice(["Coordinator", "", "Team lead"]) or None; r += 1
dv(hl, "=Volunteers!$A$4:$A$203", "B4:B5000")
for r in range(4, 5001):
    hl[f"A{r}"].number_format = "dd mmm yy"; hl[f"E{r}"].number_format = hl[f"F{r}"].number_format = "hh:mm"
    hl[f"H{r}"] = f'=IF(OR(E{r}="",F{r}=""),"",MAX(0,MOD(F{r}-E{r},1)*24-N(G{r})/60))'; hl[f"H{r}"].number_format = "0.00"
hl.conditional_formatting.add("J4:J5000", FormulaRule(formula=['AND(B4<>"",J4="")'], fill=PatternFill("solid", fgColor="FFF3BF")))
vl = wb.create_sheet("Volunteers", 1); title(vl, "Volunteers", "Contact details, start date and totals. Set each person's yearly goal.")
header(vl, ["Name", "Phone / email", "Started", "Yearly goal (h)", "Hours this year", "Goal progress", "All-time hours", "Sessions", "Last session", "DBS / checks expire", "Status"], [16, 24, 11, 12, 12, 12, 12, 10, 12, 14, 14])
for r, n in enumerate(vols, 4):
    vl[f"A{r}"] = n; vl[f"B{r}"] = f"{n.lower()}@example.com"; vl[f"C{r}"] = today - dt.timedelta(days=random.randint(200, 900)); vl[f"D{r}"] = random.choice([50, 75, 100]); vl[f"J{r}"] = today + dt.timedelta(days=random.choice([20, 200, 400, -10]))
YR = 'Hours!$A$4:$A$5000,">="&DATE(Summary!$B$4,1,1),Hours!$A$4:$A$5000,"<"&DATE(Summary!$B$4+1,1,1)'
for r in range(4, 204):
    vl[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Hours!$H$4:$H$5000,Hours!$B$4:$B$5000,A{r},{YR}))'; vl[f"F{r}"] = f'=IF(OR(A{r}="",N(D{r})=0),"",E{r}/D{r})'
    vl[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Hours!$H$4:$H$5000,Hours!$B$4:$B$5000,A{r}))'; vl[f"H{r}"] = f'=IF(A{r}="","",COUNTIF(Hours!$B$4:$B$5000,A{r}))'
    vl[f"I{r}"] = f'=IF(OR(A{r}="",H{r}=0),"",_xlfn.MAXIFS(Hours!$A$4:$A$5000,Hours!$B$4:$B$5000,A{r}))'
    vl[f"K{r}"] = f'=IF(A{r}="","",IF(AND(J{r}<>"",J{r}<TODAY()),"Checks expired",IF(OR(I{r}="",TODAY()-N(I{r})>60),"Inactive","Active")))'
    vl[f"C{r}"].number_format = vl[f"I{r}"].number_format = vl[f"J{r}"].number_format = "dd mmm yy"; vl[f"F{r}"].number_format = "0%"
    for c in "EG": vl[f"{c}{r}"].number_format = "0.0"
vl.conditional_formatting.add("F4:F203", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FF922B"))
vl.conditional_formatting.add("K4:K203", CellIsRule(operator="equal", formula=['"Checks expired"'], fill=PatternFill("solid", fgColor="FFC9C9")))
vl.conditional_formatting.add("K4:K203", CellIsRule(operator="equal", formula=['"Inactive"'], fill=PatternFill("solid", fgColor="FFF3BF")))
vl.conditional_formatting.add("J4:J203", FormulaRule(formula=['AND(J4<>"",J4-TODAY()<=30)'], font=Font(bold=True, color="C0392B")))
sm = wb.create_sheet("Summary", 0); title(sm, "Volunteer Hours Summary", "Pick a year. Set an hourly value to show the worth of volunteer time.")
sm["A3"] = "Year"; sm["B3"] = None; sm["A4"] = "Year"; sm["B4"] = y; sm["A3"] = None
inputs(sm, [("Value of one volunteer hour", 15, M)], start=5, color="FFE8CC")
kpis(sm, [("Total hours", f"=SUMIFS(Hours!$H$4:$H$5000,{YR})", "#,##0.0"), ("Sessions", f"=COUNTIFS({YR})", "0"), ("Volunteers active", '=COUNTIF(Volunteers!K4:K203,"Active")', "0"),
          ("Value of volunteer time", "=B7*B5", M), ("Miles / km travelled", f"=SUMIFS(Hours!$I$4:$I$5000,{YR})", "#,##0"), ("Average session length (h)", "=IFERROR(B7/B8,0)", "0.0"),
          ("Top volunteer", '=IFERROR(INDEX(Volunteers!A4:A203,MATCH(MAX(Volunteers!E4:E203),Volunteers!E4:E203,0)),"")', "@"), ("Sessions not yet verified", '=COUNTIFS(Hours!B4:B5000,"<>",Hours!J4:J5000,"")', "0"),
          ("Checks expiring in 30 days", '=COUNTIFS(Volunteers!J4:J203,">="&TODAY(),Volunteers!J4:J203,"<="&TODAY()+30)', "0")], start=7, wa=32)
sm["A4"].font = Font(bold=True); sm["B4"].fill = PatternFill("solid", fgColor="FFE8CC"); sm["B7"].font = Font(bold=True, size=13, color=C)
header(sm, ["Organisation / project", "Hours", "Sessions"], [32, 12, 10], row=18, freeze=False)
for i, o in enumerate(["Food bank", "Animal shelter", "Park friends", "Library", "Charity shop", "", "", ""]):
    r = 19 + i; sm[f"A{r}"] = o or None; sm[f"B{r}"] = f'=IF(A{r}="","",SUMIFS(Hours!$H$4:$H$5000,Hours!$C$4:$C$5000,A{r},{YR}))'; sm[f"C{r}"] = f'=IF(A{r}="","",COUNTIFS(Hours!$C$4:$C$5000,A{r},{YR}))'; sm[f"B{r}"].number_format = "0.0"
header(sm, ["Month", "Hours"], [32, 12], row=28, freeze=False)
for i, m in enumerate(MONTHS):
    r = 29 + i; sm[f"A{r}"] = m; sm[f"B{r}"] = f'=SUMIFS(Hours!$H$4:$H$5000,Hours!$A$4:$A$5000,">="&DATE($B$4,{i + 1},1),Hours!$A$4:$A$5000,"<"&DATE($B$4,{i + 2},1))'; sm[f"B{r}"].number_format = "0.0"
bc = BarChart(); bc.title = "Hours by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(sm, min_col=2, min_row=28, max_row=40), titles_from_data=True); bc.set_categories(Reference(sm, min_col=1, min_row=29, max_row=40)); sm.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Hours by volunteer (this year)"; bc2.height = 7; bc2.width = 16; bc2.legend = None
bc2.add_data(Reference(vl, min_col=5, min_row=3, max_row=9), titles_from_data=True); bc2.set_categories(Reference(vl, min_col=1, min_row=4, max_row=9)); sm.add_chart(bc2, "E18")
howto(wb, C, ["1. Volunteers: add each person with contact details, start date, an optional yearly hours goal and when their background checks expire.",
              "2. Hours: one row per session with date, volunteer, project, activity, start and end time and any break. Hours calculate automatically. Sessions without a 'verified by' name are highlighted.",
              "3. Volunteers tab shows hours this year, progress to goal, all-time hours, last session and a status: Active, Inactive (no session in 60 days) or Checks expired.",
              "4. Summary: pick a year to see total hours, the value of volunteer time, top volunteer and hours by project and month. Great for grant reports and thank-you awards.",
              "5. Students logging service hours: put your own name as the volunteer and use it as your personal record. Delete the sample rows first."])
wb.save(OUT / "Volunteer-Hours-Tracker.xlsx")

# 4. Job offer comparison
C = "0B7285"; title, header = kit(C); wb = Workbook(); jo = wb.active; jo.title = "Compare"
title(jo, "Job Offer Comparison", "Enter up to four offers. See the real yearly value, the value per hour and a weighted score.")
offers = [("Current job", 52000, 0.03, 0, 0.05, 25, 400, 0, 220, 5, 0, 45), ("Offer A: Startup", 60000, 0.10, 5000, 0.03, 25, 0, 8000, 220, 2, 0, 60), ("Offer B: Corporate", 58000, 0.08, 3000, 0.08, 28, 600, 0, 220, 3, 1200, 70), ("Offer C: Remote", 55000, 0.0, 0, 0.04, 30, 0, 0, 220, 0, 0, 0)]
rows = [("PAY", None, None), ("Base salary", 0, M), ("Expected bonus (% of salary)", 1, "0%"), ("Signing bonus (spread over 2 years)", 2, M), ("Employer pension match (%)", 3, "0%"), ("Holiday days", 4, "0"),
        ("Yearly benefits value (health, gym, etc.)", 5, M), ("Equity / shares per year (your estimate)", 6, M), ("COSTS & TIME", None, None), ("Working days per year", 7, "0"), ("Office days per week", 8, "0"),
        ("Yearly costs (equipment, relocation ÷ years)", 9, M), ("Commute minutes each way", 10, "0")]
jo["A3"] = ""; jo.column_dimensions["A"].width = 44
for j, o in enumerate(offers):
    c = L(2 + j); jo[f"{c}3"] = o[0]; jo[f"{c}3"].font = Font(bold=True, color="FFFFFF"); jo[f"{c}3"].fill = PatternFill("solid", fgColor=C); jo[f"{c}3"].alignment = Alignment(horizontal="center", wrap_text=True); jo.column_dimensions[c].width = 17
jo.row_dimensions[3].height = 32
for i, (n, k, f) in enumerate(rows):
    r = 4 + i; jo[f"A{r}"] = n; jo[f"A{r}"].font = Font(bold=True, color=C if k is None else "000000")
    if k is None: continue
    for j, o in enumerate(offers):
        c = L(2 + j); v = o[k + 1]
        if k == 9: v = o[10]
        if k == 10: v = o[11] // 1
        jo[f"{c}{r}"] = v; jo[f"{c}{r}"].number_format = f; jo[f"{c}{r}"].fill = PatternFill("solid", fgColor="E3FAFC")
# fix commute values
for j, o in enumerate(offers): jo[f"{L(2 + j)}16"] = [40, 35, 50, 0][j]; jo[f"{L(2 + j)}14"] = o[9]; jo[f"{L(2 + j)}15"] = o[10]
jo["A13"] = "Working days per year"; jo["A14"] = "Office days per week"; jo["A15"] = "Yearly costs (equipment, relocation ÷ years)"; jo["A16"] = "Commute minutes each way"
for j in range(4): jo[f"{L(2 + j)}13"] = 225; jo[f"{L(2 + j)}13"].number_format = "0"; jo[f"{L(2 + j)}15"].number_format = M
jo["A18"] = "Commute cost per office day"; jo["A19"] = "Hours per week (contract)"
for j, (cc, hh) in enumerate([(12, 40), (0, 45), (15, 40), (0, 37.5)]):
    c = L(2 + j); jo[f"{c}18"] = cc; jo[f"{c}19"] = hh; jo[f"{c}18"].number_format = M
    for rr in (18, 19): jo[f"{c}{rr}"].fill = PatternFill("solid", fgColor="E3FAFC")
jo["A18"].font = jo["A19"].font = Font(bold=True)
jo["A21"] = "RESULTS"; jo["A21"].font = Font(bold=True, color=C)
res = [("Total yearly pay & benefits", "={c}5+{c}5*{c}6+{c}7/2+{c}5*{c}8+{c}9+{c}10", M), ("Commute hours per year", "={c}16*2/60*{c}14*({c}13/5)", "#,##0"),
       ("Commute cost per year", "={c}18*{c}14*({c}13/5)", M), ("Net yearly value (after costs)", "={c}22-{c}24-{c}15", M), ("Hours per year incl. commute", "={c}19*({c}13/5)+{c}23", "#,##0"),
       ("Real value per hour", "=IFERROR({c}25/{c}26,0)", M), ("Change vs current job", "={c}25-$B$25", M), ("Change vs current job (%)", "=IFERROR({c}25/$B$25-1,0)", "0%")]
for i, (n, f, nf_) in enumerate(res):
    r = 22 + i; jo[f"A{r}"] = n; jo[f"A{r}"].font = Font(bold=True)
    for j in range(4):
        c = L(2 + j); jo[f"{c}{r}"] = f.format(c=c); jo[f"{c}{r}"].number_format = nf_; jo[f"{c}{r}"].fill = SOFT
for j in range(4): jo[f"{L(2 + j)}25"].font = Font(bold=True, color=C); jo[f"{L(2 + j)}27"].font = Font(bold=True, color=C)
jo.conditional_formatting.add("B28:E29", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="2B8A3E")))
jo.conditional_formatting.add("B28:E29", CellIsRule(operator="lessThan", formula=["0"], font=Font(bold=True, color="C0392B")))
jo.conditional_formatting.add("B25:E25", FormulaRule(formula=["B25=MAX($B$25:$E$25)"], fill=PatternFill("solid", fgColor="C3FAE8")))
sc = wb.create_sheet("Score", 1); title(sc, "What matters to you", "Weight each factor 0-5, then rate each offer 1-10. Money comes from the Compare tab.")
sc["A3"] = "Factor"; sc["B3"] = "Weight (0-5)"
for j in range(4): sc[f"{L(3 + j)}3"] = f"=Compare!{L(2 + j)}3"
for c in "ABCDEF": sc[f"{c}3"].font = Font(bold=True, color="FFFFFF"); sc[f"{c}3"].fill = PatternFill("solid", fgColor=C); sc[f"{c}3"].alignment = Alignment(horizontal="center", wrap_text=True)
sc.column_dimensions["A"].width = 30; sc.column_dimensions["B"].width = 12
for c in "CDEF": sc.column_dimensions[c].width = 17
facts = [("Money (auto from Compare)", 5, None), ("Career growth", 4, [5, 9, 7, 6]), ("The work itself", 4, [6, 8, 6, 7]), ("Manager & team", 3, [7, 6, 7, 6]), ("Work-life balance", 4, [6, 4, 6, 9]),
         ("Flexibility / remote", 3, [5, 6, 5, 10]), ("Job security", 3, [8, 4, 9, 6]), ("Company values", 2, [6, 7, 5, 7]), ("Location", 2, [6, 7, 5, 10])]
for i, (f, w, rs) in enumerate(facts):
    r = 4 + i; sc[f"A{r}"] = f; sc[f"B{r}"] = w; sc[f"B{r}"].fill = PatternFill("solid", fgColor="E3FAFC")
    for j in range(4):
        c = L(3 + j)
        if rs is None: sc[f"{c}{r}"] = f"=ROUND(1+9*(Compare!{L(2 + j)}25-MIN(Compare!$B$25:$E$25))/MAX(1,MAX(Compare!$B$25:$E$25)-MIN(Compare!$B$25:$E$25)),1)"; sc[f"{c}{r}"].fill = SOFT
        else: sc[f"{c}{r}"] = rs[j]
for i in range(3): sc[f"A{13 + i}"] = None
sc["A15"] = "Weighted score (out of 10)"; sc["A16"] = "Rank"; sc["A15"].font = sc["A16"].font = Font(bold=True)
for j in range(4):
    c = L(3 + j); sc[f"{c}15"] = f"=IFERROR(SUMPRODUCT($B$4:$B$14,{c}4:{c}14)/SUM($B$4:$B$14),0)"; sc[f"{c}15"].number_format = "0.0"; sc[f"{c}15"].font = Font(bold=True, size=13, color=C)
    sc[f"{c}16"] = f"=RANK({c}15,$C$15:$F$15)"
sc["A18"] = '="Best overall: "&INDEX(C3:F3,MATCH(MAX(C15:F15),C15:F15,0))'; sc["A18"].font = Font(bold=True, size=13, color=C)
sc.conditional_formatting.add("C15:F15", FormulaRule(formula=["C15=MAX($C$15:$F$15)"], fill=PatternFill("solid", fgColor="C3FAE8")))
bc = BarChart(); bc.title = "Weighted score"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(sc, min_col=3, max_col=6, min_row=15), from_rows=True, titles_from_data=False); bc.set_categories(Reference(sc, min_col=3, max_col=6, min_row=3)); sc.add_chart(bc, "H3")
bc2 = BarChart(); bc2.title = "Net yearly value"; bc2.height = 7; bc2.width = 16; bc2.legend = None
bc2.add_data(Reference(jo, min_col=2, max_col=5, min_row=25), from_rows=True, titles_from_data=False); bc2.set_categories(Reference(jo, min_col=2, max_col=5, min_row=3)); jo.add_chart(bc2, "G3")
howto(wb, C, ["1. Compare: type your current job and up to three offers across the top, then fill in the blue cells: salary, bonus, pension match, holiday, benefits, equity, working days, office days, yearly costs, commute time and cost, and contract hours.",
              "2. Results show the total yearly package, commute hours and cost, the net yearly value, the real value per hour (including commute time) and the change against your current job. The best value is highlighted.",
              "3. Score: weight what matters to you (0 = doesn't matter, 5 = very important) and rate each offer 1-10. Money is scored automatically. The weighted score and rank show the best overall choice.",
              "4. Figures are before tax and estimates only; equity in particular is uncertain, so be cautious with it."])
wb.save(OUT / "Job-Offer-Comparison-Calculator.xlsx")

# 5. Dog walking & pet sitting business tracker
C = "AE3EC9"; title, header = kit(C); wb = Workbook(); sv = wb.active; sv.title = "Services"
title(sv, "Services & prices", "Your price list. Bookings look up these prices.")
header(sv, ["Service", "Price", "Unit", "Duration (min)"], [22, 10, 12, 14], freeze=False)
svcs = [("Solo walk 60 min", 18, "per walk", 60), ("Group walk 60 min", 13, "per walk", 60), ("Puppy visit 30 min", 12, "per visit", 30), ("Cat visit", 12, "per visit", 30), ("Overnight sitting", 45, "per night", 0), ("Day care", 28, "per day", 0), ("Extra dog", 6, "per walk", 0)]
for r, s in enumerate(svcs, 4):
    for c, v in zip("ABCD", s): sv[f"{c}{r}"] = v
    sv[f"B{r}"].number_format = M
cl = wb.create_sheet("Clients", 0); title(cl, "Clients & pets", "Owner details, pets, vet and key info in one place.")
header(cl, ["Owner", "Phone", "Address", "Pet name(s)", "Type / breed", "Vet & phone", "Key / access", "Notes (allergies, behaviour)", "Bookings", "Revenue", "Unpaid"], [16, 13, 22, 14, 18, 20, 14, 26, 10, 11, 10])
clients = [("Sarah K.", "Bella", "Labrador"), ("Mike T.", "Rocky & Max", "Border collies"), ("Jen P.", "Luna", "Cat, indoor"), ("Ola W.", "Teddy", "Cockapoo puppy"), ("Raj S.", "Biscuit", "Beagle"), ("Hannah L.", "Milo", "Spaniel")]
for r, (o, p, b) in enumerate(clients, 4):
    cl[f"A{r}"], cl[f"B{r}"], cl[f"D{r}"], cl[f"E{r}"] = o, "07700 900" + str(100 + r), p, b; cl[f"C{r}"] = f"{random.randint(2, 90)} Oak Road"; cl[f"G{r}"] = random.choice(["Key safe", "Spare key held", "Owner home"])
for r in range(4, 204):
    cl[f"I{r}"] = f'=IF(A{r}="","",COUNTIF(Bookings!$B$4:$B$5000,A{r}))'; cl[f"J{r}"] = f'=IF(A{r}="","",SUMIFS(Bookings!$H$4:$H$5000,Bookings!$B$4:$B$5000,A{r}))'
    cl[f"K{r}"] = f'=IF(A{r}="","",SUMIFS(Bookings!$H$4:$H$5000,Bookings!$B$4:$B$5000,A{r},Bookings!$I$4:$I$5000,"<>Yes"))'
    cl[f"J{r}"].number_format = cl[f"K{r}"].number_format = M
cl.conditional_formatting.add("K4:K203", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="C0392B")))
bk = wb.create_sheet("Bookings", 1); title(bk, "Bookings", "One row per booking. Price is looked up from Services.")
header(bk, ["Date", "Client", "Pet(s)", "Service", "Time", "Qty (walks / nights)", "Price each", "Total", "Paid?", "Payment method", "Notes"], [11, 14, 14, 20, 8, 11, 10, 10, 8, 13, 22])
r = 4
for k in range(110):
    d = today - dt.timedelta(days=random.randint(-10, 120)); c = random.choice(clients); s = random.choice(svcs[:6] + [svcs[0], svcs[1], svcs[1]])
    bk[f"A{r}"] = d; bk[f"B{r}"] = c[0]; bk[f"C{r}"] = c[1]; bk[f"D{r}"] = s[0]; bk[f"E{r}"] = dt.time(random.choice([8, 10, 12, 15]), 0); bk[f"F{r}"] = random.choice([1, 1, 1, 2, 3]) if "night" in s[2] or "day" in s[2] else 1
    if d <= today - dt.timedelta(days=7) or random.random() < 0.4: bk[f"I{r}"] = "Yes"; bk[f"J{r}"] = random.choice(["Bank transfer", "Cash", "Card"])
    r += 1
dv(bk, "=Clients!$A$4:$A$203", "B4:B5000"); dv(bk, "=Services!$A$4:$A$23", "D4:D5000"); dv(bk, '"Yes,No"', "I4:I5000"); dv(bk, '"Bank transfer,Cash,Card,Other"', "J4:J5000")
for r in range(4, 5001):
    bk[f"A{r}"].number_format = "ddd dd mmm yy"; bk[f"E{r}"].number_format = "hh:mm"
    bk[f"G{r}"] = f'=IF(D{r}="","",IFERROR(VLOOKUP(D{r},Services!$A$4:$B$23,2,FALSE),0))'; bk[f"H{r}"] = f'=IF(D{r}="","",G{r}*MAX(1,N(F{r})))'
    bk[f"G{r}"].number_format = bk[f"H{r}"].number_format = M
bk.conditional_formatting.add("A4:K5000", FormulaRule(formula=['AND($A4<>"",$A4>=TODAY(),$A4<=TODAY()+7)'], fill=PatternFill("solid", fgColor="F3D9FA")))
bk.conditional_formatting.add("I4:I5000", FormulaRule(formula=['AND($A4<>"",$A4<TODAY(),$I4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
bk.freeze_panes = "C4"
ex = wb.create_sheet("Expenses", 2); title(ex, "Business expenses", "Treats, poo bags, insurance, fuel and so on.")
header(ex, ["Date", "Item", "Category", "Amount", "Notes"], [11, 26, 14, 10, 24])
for r, (a, b, c) in enumerate([("Poo bags (bulk)", "Supplies", 18), ("Treats", "Supplies", 12), ("Public liability insurance", "Insurance", 140), ("Fuel", "Travel", 45), ("Fuel", "Travel", 52), ("Spare leads & harness", "Equipment", 30), ("Business cards", "Marketing", 25), ("First aid course", "Training", 60), ("Fuel", "Travel", 48), ("Treats", "Supplies", 14)], 4):
    ex[f"A{r}"] = today - dt.timedelta(days=random.randint(0, 120)); ex[f"B{r}"] = a; ex[f"C{r}"] = b; ex[f"D{r}"] = c
dv(ex, '"Supplies,Insurance,Travel,Equipment,Marketing,Training,Phone,Other"', "C4:C2000")
for r in range(4, 2001): ex[f"A{r}"].number_format = "dd mmm yy"; ex[f"D{r}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Pet Business Dashboard", "Pick a year. Income counts on the booking date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="F3D9FA"); db["A3"].font = Font(bold=True)
YB = 'Bookings!$A$4:$A$5000,">="&DATE($B$3,1,1),Bookings!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'; YE = 'Expenses!$A$4:$A$2000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$2000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Bookings", f"=COUNTIFS({YB})", "0"), ("Income", f"=SUMIFS(Bookings!$H$4:$H$5000,{YB})", M), ("Expenses", f"=SUMIFS(Expenses!$D$4:$D$2000,{YE})", M), ("Profit", "=B6-B7", M),
          ("Unpaid (past bookings)", '=SUMIFS(Bookings!H4:H5000,Bookings!I4:I5000,"<>Yes",Bookings!A4:A5000,"<"&TODAY())', M), ("Bookings in the next 7 days", '=COUNTIFS(Bookings!A4:A5000,">="&TODAY(),Bookings!A4:A5000,"<="&TODAY()+7)', "0"),
          ("Income this month", '=SUMIFS(Bookings!H4:H5000,Bookings!A4:A5000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Bookings!A4:A5000,"<"&DATE(YEAR(TODAY()),MONTH(TODAY())+1,1))', M),
          ("Best client", '=IFERROR(INDEX(Clients!A4:A203,MATCH(MAX(Clients!J4:J203),Clients!J4:J203,0)),"")', "@"), ("Busiest day", f'=INDEX({{"Mon","Tue","Wed","Thu","Fri","Sat","Sun"}},MATCH(MAX(B43:B49),B43:B49,0))', "@")], start=5, wa=30)
db["B8"].font = Font(bold=True, size=13, color=C)
header(db, ["Month", "Income", "Expenses", "Profit"], [30, 12, 12, 12], row=16, freeze=False)
for i, m in enumerate(MONTHS):
    r = 17 + i; cb = f'Bookings!$A$4:$A$5000,">="&DATE($B$3,{i + 1},1),Bookings!$A$4:$A$5000,"<"&DATE($B$3,{i + 2},1)'; ce = f'Expenses!$A$4:$A$2000,">="&DATE($B$3,{i + 1},1),Expenses!$A$4:$A$2000,"<"&DATE($B$3,{i + 2},1)'
    db[f"A{r}"] = m; db[f"B{r}"] = f"=SUMIFS(Bookings!$H$4:$H$5000,{cb})"; db[f"C{r}"] = f"=SUMIFS(Expenses!$D$4:$D$2000,{ce})"; db[f"D{r}"] = f"=B{r}-C{r}"
    for c in "BCD": db[f"{c}{r}"].number_format = M
header(db, ["Service", "Bookings", "Income"], [30, 12, 12], row=31, freeze=False)
for i in range(7):
    r = 32 + i; db[f"A{r}"] = f'=IF(Services!A{4 + i}="","",Services!A{4 + i})'; db[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS(Bookings!$D$4:$D$5000,A{r},{YB}))'
    db[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Bookings!$H$4:$H$5000,Bookings!$D$4:$D$5000,A{r},{YB}))'; db[f"C{r}"].number_format = M
for i, dname in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
    r = 43 + i; db[f"A{r}"] = dname; db[f"B{r}"] = f'=SUMPRODUCT((Bookings!$A$4:$A$5000<>"")*(WEEKDAY(Bookings!$A$4:$A$5000+0,2)={i + 1}))'
header(db, ["Day of week", "Bookings"], [30, 12], row=42, freeze=False)
bc = BarChart(); bc.title = "Income and profit by month"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=16, max_row=28), titles_from_data=True)
bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "F3")
howto(wb, C, ["1. Services: your price list (walks, visits, overnight sitting, day care, extra dog).",
              "2. Clients: owner and pet details, vet, key or access info and notes such as allergies or behaviour. Booking count, revenue and unpaid amount fill in.",
              "3. Bookings: one row per booking. Pick the client and service; the price is looked up and multiplied by the number of walks, nights or days. Bookings in the next 7 days are purple and unpaid past bookings turn red.",
              "4. Expenses: supplies, insurance, fuel, equipment and so on.",
              "5. Dashboard: bookings, income, expenses, profit, unpaid money, upcoming bookings, best client, busiest day, and income by month and service. Delete the sample data first."])
wb.save(OUT / "Dog-Walking-Pet-Sitting-Tracker.xlsx")
print("built 5")
