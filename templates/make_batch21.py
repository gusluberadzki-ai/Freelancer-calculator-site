"""Round 26 spreadsheet products into products/. Run: python3 make_batch21.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(26)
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


# 1. Delivery driver earnings tracker
C = "2F9E44"; title, header = kit(C); wb = Workbook(); sh = wb.active; sh.title = "Shifts"
title(sh, "Shifts", "One row per shift. Hours, fuel cost, net and pay per hour fill in.")
header(sh, ["Date", "Platform", "Start", "End", "Hours", "Deliveries", "Km driven", "Earnings", "Tips", "Bonus", "Gross", "Fuel & wear", "Net", "Net per hour", "Per delivery", "Notes"], [12, 13, 8, 8, 7, 10, 9, 10, 8, 8, 10, 11, 10, 11, 11, 20])
plats = ["Uber Eats", "Deliveroo", "Just Eat", "DoorDash", "Amazon Flex"]
r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    if random.random() < (0.35 if d.weekday() < 4 else 0.75): 
        p = random.choices(plats, [5, 4, 2, 2, 1])[0]; st_h = random.choice([11, 12, 17, 17, 18]); hrs = random.choice([2.5, 3, 3.5, 4, 4.5, 5]) if p != "Amazon Flex" else 4
        dels = round(hrs * random.uniform(2.3, 3.2)) if p != "Amazon Flex" else random.randint(30, 45)
        sh[f"A{r}"] = d; sh[f"B{r}"] = p; sh[f"C{r}"] = dt.time(st_h, random.choice([0, 30])); _e = dt.datetime.combine(d, sh[f"C{r}"].value) + dt.timedelta(hours=hrs); sh[f"D{r}"] = _e.time()
        sh[f"F{r}"] = dels; sh[f"G{r}"] = round(dels * random.uniform(3.5, 5.5)) if p != "Amazon Flex" else random.randint(60, 90)
        sh[f"H{r}"] = round(dels * random.uniform(4.0, 5.0), 2) if p != "Amazon Flex" else 64.0; sh[f"I{r}"] = round(dels * random.uniform(0, 1.2), 2) if p != "Amazon Flex" else 0
        sh[f"J{r}"] = random.choice([0, 0, 0, 0, 5, 10]); r += 1
dv(sh, "=Settings!$D$4:$D$15", "B4:B6000")
for rr in range(4, 6001):
    sh[f"A{rr}"].number_format = "ddd dd mmm yy"; sh[f"C{rr}"].number_format = "hh:mm"; sh[f"D{rr}"].number_format = "hh:mm"
    sh[f"E{rr}"] = f'=IF(OR(C{rr}="",D{rr}=""),"",ROUND(MOD(D{rr}-C{rr},1)*24,2))'; sh[f"E{rr}"].number_format = "0.0"
    sh[f"K{rr}"] = f'=IF(A{rr}="","",N(H{rr})+N(I{rr})+N(J{rr}))'; sh[f"L{rr}"] = f'=IF(A{rr}="","",N(G{rr})*Settings!$B$4)'; sh[f"M{rr}"] = f'=IF(A{rr}="","",K{rr}-L{rr})'
    sh[f"N{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",M{rr}/E{rr})'; sh[f"O{rr}"] = f'=IF(OR(A{rr}="",N(F{rr})=0),"",K{rr}/F{rr})'
    for x in "HIJKLMNO": sh[f"{x}{rr}"].number_format = M
sh.conditional_formatting.add("N4:N6000", FormulaRule(formula=['AND(ISNUMBER(N4),N4<Settings!$B$6)'], fill=PatternFill("solid", fgColor="FFC9C9")))
sh.conditional_formatting.add("N4:N6000", FormulaRule(formula=['AND(ISNUMBER(N4),N4>=Settings!$B$6*1.3)'], fill=PatternFill("solid", fgColor="D3F9D8")))
sh.freeze_panes = "C4"
st = wb.create_sheet("Settings"); title(st, "Settings", "Running cost per km covers fuel, tyres, servicing and depreciation.")
inputs(st, [("Running cost per km", 0.18, M), ("Tax set-aside %", 0.2, "0%"), ("Minimum acceptable net per hour", 12, M), ("Weekly net goal", 400, M)], start=4)
st["D3"] = "Platforms"; st["D3"].font = Font(bold=True); st.column_dimensions["D"].width = 16
for i, p in enumerate(plats): st[f"D{4 + i}"] = p
ex = wb.create_sheet("Expenses"); title(ex, "Expenses", "Costs not covered by the per-km rate: phone, insulated bag, insurance, parking, tolls.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 28, 16, 10])
for rr, (a, b, c, dd) in enumerate([("Insulated delivery bag", "Equipment", 35, 320), ("Hire & reward insurance", "Insurance", 420, 300), ("Phone mount & charger", "Equipment", 22, 280), ("Phone plan", "Phone", 15, 200), ("Parking fines", "Parking", 35, 140), ("Phone plan", "Phone", 15, 100), ("Car wash", "Car", 12, 30)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=dd); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Equipment,Insurance,Phone,Parking,Car,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
pl = wb.create_sheet("Platforms", 1); title(pl, "Platform comparison", "Which app pays best once fuel is counted? Uses the year on the Dashboard.")
header(pl, ["Platform", "Shifts", "Hours", "Deliveries", "Gross", "Net", "Net per hour", "Per delivery", "Tips share"], [16, 8, 9, 11, 12, 12, 12, 12, 11], freeze=False)
YS = 'Shifts!$A$4:$A$6000,">="&DATE(Dashboard!$B$3,1,1),Shifts!$A$4:$A$6000,"<"&DATE(Dashboard!$B$3+1,1,1)'
for i in range(12):
    rr = 4 + i; pl[f"A{rr}"] = f'=IF(Settings!D{4 + i}="","",Settings!D{4 + i})'
    pl[f"B{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Shifts!$B$4:$B$6000,A{rr},{YS}))'
    for x, col in zip("CDEF", "EFKM"): pl[f"{x}{rr}"] = f'=IF(A{rr}="","",SUMIFS(Shifts!${col}$4:${col}$6000,Shifts!$B$4:$B$6000,A{rr},{YS}))'
    pl[f"G{rr}"] = f'=IF(OR(A{rr}="",N(C{rr})=0),"",F{rr}/C{rr})'; pl[f"H{rr}"] = f'=IF(OR(A{rr}="",N(D{rr})=0),"",E{rr}/D{rr})'
    pl[f"I{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",SUMIFS(Shifts!$I$4:$I$6000,Shifts!$B$4:$B$6000,A{rr},{YS})/E{rr})'
    for x in "EFGH": pl[f"{x}{rr}"].number_format = M
    pl[f"C{rr}"].number_format = "0.0"; pl[f"I{rr}"].number_format = "0%"
pl.conditional_formatting.add("G4:G15", ColorScaleRule(start_type="min", start_color="FFE3E3", end_type="max", end_color="D3F9D8"))
db = wb.create_sheet("Dashboard", 0); title(db, "Driver Dashboard", "Pick a year. Net = gross minus running cost per km.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="DBE4FF"); db["A3"].font = Font(bold=True)
YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Shifts", f"=COUNTIFS({YS.replace('Dashboard!', '')})", "0"), ("Hours", f"=SUMIFS(Shifts!$E$4:$E$6000,{YS.replace('Dashboard!', '')})", "#,##0.0"), ("Gross earnings", f"=SUMIFS(Shifts!$K$4:$K$6000,{YS.replace('Dashboard!', '')})", M),
          ("Fuel & wear", f"=SUMIFS(Shifts!$L$4:$L$6000,{YS.replace('Dashboard!', '')})", M), ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M), ("Net profit", "=B7-B8-B9", M),
          ("Set aside for tax", "=MAX(B10,0)*Settings!B5", M), ("Take-home after tax", "=B10-B11", M), ("True hourly rate", "=IFERROR(B12/B6,0)", M), ("Km driven", f"=SUMIFS(Shifts!$G$4:$G$6000,{YS.replace('Dashboard!', '')})", "#,##0"),
          ("Net this week", '=SUMIFS(Shifts!M4:M6000,Shifts!A4:A6000,">="&(TODAY()-WEEKDAY(TODAY(),2)+1))', M), ("Week goal progress", "=IFERROR(B15/Settings!B7,0)", "0%"),
          ("Best platform (net per hour)", '=IFERROR(INDEX(Platforms!A4:A15,MATCH(MAX(Platforms!G4:G15),Platforms!G4:G15,0)),"")', "@"),
          ("Best day of week", '=INDEX({"Mon","Tue","Wed","Thu","Fri","Sat","Sun"},MATCH(MAX(H23:H29),H23:H29,0))', "@")], start=5, wa=30, wb_=18)
db["B13"].font = Font(bold=True, size=13, color=C)
db["G22"] = "Day"; db["H22"] = "Net per hour"
for c in ("G22", "H22"): db[c].font = Font(bold=True)
for i in range(7):
    rr = 23 + i; db[f"G{rr}"] = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][i]; db[f"I{rr}"] = i + 1
    db[f"H{rr}"] = f'=IFERROR(SUMIFS(Shifts!$M$4:$M$6000,Shifts!$Q$4:$Q$6000,{i + 1},{YS.replace("Dashboard!", "")})/SUMIFS(Shifts!$E$4:$E$6000,Shifts!$Q$4:$Q$6000,{i + 1},{YS.replace("Dashboard!", "")}),0)'; db[f"H{rr}"].number_format = M
db["I22"] = "Day no."; db.column_dimensions["I"].hidden = True
sh["Q3"] = "Weekday"
for rr in range(4, 6001): sh[f"Q{rr}"] = f'=IF(A{rr}="","",WEEKDAY(A{rr},2))'
sh.column_dimensions["Q"].hidden = True
months_table(db, 22, [("Hours", "#,##0.0", "SUMIFS(Shifts!$E$4:$E$6000,Shifts!$A$4:$A$6000,\">=\"&{m1},Shifts!$A$4:$A$6000,\"<\"&{m2})"), ("Net", M, "SUMIFS(Shifts!$M$4:$M$6000,Shifts!$A$4:$A$6000,\">=\"&{m1},Shifts!$A$4:$A$6000,\"<\"&{m2})"),
                      ("Per hour", M, "IFERROR(C{r}/B{r},0)")])
bc = BarChart(); bc.title = "Net earnings by month"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=3, min_row=22, max_row=34), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=23, max_row=34)); db.add_chart(bc, "D3")
bc2 = BarChart(); bc2.title = "Net per hour by weekday"; bc2.height = 6; bc2.width = 12
bc2.add_data(Reference(db, min_col=8, min_row=22, max_row=29), titles_from_data=True); bc2.set_categories(Reference(db, min_col=7, min_row=23, max_row=29)); db.add_chart(bc2, "K18")
howto(wb, C, ["1. Shifts: date, app, start and end time, deliveries, km driven, earnings, tips and bonuses. Hours, fuel and wear, net, net per hour and pay per delivery fill in. Red = under your minimum hourly rate; green = 30%+ above it.",
              "2. Platforms: compare apps by net per hour, per delivery and tips share, for the year on the Dashboard.",
              "3. Settings: running cost per km, tax set-aside %, minimum hourly rate, weekly goal and your list of apps.",
              "4. Expenses: insurance, phone, bags, parking and anything else not covered by the per-km cost.",
              "5. Dashboard: gross, costs, net, tax to put aside, true hourly rate, this week vs goal, best app and best weekday, with charts. Delete the sample shifts first."])
wb.save(OUT / "Delivery-Driver-Earnings-Tracker.xlsx")

# 2. Classroom behaviour tracker
C = "AE3EC9"; title, header = kit(C); wb = Workbook(); stu = wb.active; stu.title = "Students"
title(stu, "Students", "Your class list. Points, positives, concerns and last entry fill in from the Log.")
header(stu, ["Student", "Group / table", "Points (all time)", "Points this week", "Positives", "Concerns", "Last concern", "Parent contacts", "Support notes", "Points this term"], [18, 12, 13, 13, 10, 10, 13, 13, 26, 13], freeze=False)
names = ["Ava Brooks", "Ben Carter", "Chloe Dunn", "Daniel Evans", "Ella Foster", "Finn Green", "Grace Hill", "Harry Irwin", "Isla James", "Jack King", "Lily Lewis", "Max Morgan", "Mia Novak", "Noah Owen", "Olivia Price", "Oscar Quinn", "Poppy Reid", "Ruby Shaw", "Sam Turner", "Zara Usman", "Leo Vaughan", "Amelia Webb", "Theo Young", "Freya Zhou"]
groups = ["Red", "Blue", "Green", "Yellow"]
for i, n in enumerate(names): stu[f"A{4 + i}"] = n; stu[f"B{4 + i}"] = groups[i % 4]
for rr in range(4, 64):
    stu[f"C{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$F$4:$F$8000,Log!$B$4:$B$8000,A{rr}))'
    stu[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$F$4:$F$8000,Log!$B$4:$B$8000,A{rr},Log!$A$4:$A$8000,">="&(TODAY()-WEEKDAY(TODAY(),2)+1)))'
    stu[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Log!$B$4:$B$8000,A{rr},Log!$C$4:$C$8000,"Positive"))'; stu[f"F{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Log!$B$4:$B$8000,A{rr},Log!$C$4:$C$8000,"Concern"))'
    stu[f"G{rr}"] = f'=IF(OR(A{rr}="",N(F{rr})=0),"",_xlfn.MAXIFS(Log!$A$4:$A$8000,Log!$B$4:$B$8000,A{rr},Log!$C$4:$C$8000,"Concern"))'; stu[f"G{rr}"].number_format = "dd mmm"
    stu[f"H{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Log!$B$4:$B$8000,A{rr},Log!$H$4:$H$8000,"Yes"))'
    stu[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Log!$F$4:$F$8000,Log!$B$4:$B$8000,A{rr},Log!$A$4:$A$8000,">="&Settings!$B$5))'
stu.conditional_formatting.add("C4:C63", DataBarRule(start_type="num", start_value=0, end_type="max", color="DA77F2"))
stu.conditional_formatting.add("F4:F63", FormulaRule(formula=['AND(ISNUMBER(F4),F4>=Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFC9C9")))
bh = wb.create_sheet("Behaviours", 1); title(bh, "Behaviours & points", "Edit the list to match your school's system. Points can be negative.")
header(bh, ["Behaviour", "Type", "Points", "Times this term"], [28, 11, 9, 14], freeze=False)
behs = [("Great effort", "Positive", 2), ("Helping others", "Positive", 2), ("Excellent work", "Positive", 3), ("Kindness", "Positive", 2), ("Good listening", "Positive", 1), ("Homework on time", "Positive", 1), ("Leadership", "Positive", 3),
        ("Off task", "Concern", -1), ("Calling out", "Concern", -1), ("Unkind words", "Concern", -2), ("No homework", "Concern", -1), ("Disrupting others", "Concern", -2), ("Not following instructions", "Concern", -1)]
for i, (a, b, c) in enumerate(behs): bh[f"A{4 + i}"], bh[f"B{4 + i}"], bh[f"C{4 + i}"] = a, b, c
for rr in range(4, 41): bh[f"D{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Log!$D$4:$D$8000,A{rr},Log!$A$4:$A$8000,">="&Settings!$B$5))'
dv(bh, '"Positive,Concern"', "B4:B40")
lg = wb.create_sheet("Log", 0); title(lg, "Behaviour log", "One row per moment. Pick the student and behaviour; type and points fill in.")
header(lg, ["Date", "Student", "Type", "Behaviour", "Lesson / time", "Points", "What happened / action taken", "Parent contacted"], [12, 18, 10, 24, 14, 8, 36, 13])
lessons = ["Maths", "English", "Science", "Break", "PE", "Art", "Reading", "History"]
r = 4; heavy = {"Ben Carter": 3, "Jack King": 2.5, "Oscar Quinn": 2}
for d0 in range(95, -1, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() > 4: continue
    for _ in range(random.randint(3, 8)):
        n = random.choice(names); conc = random.random() < 0.18 * heavy.get(n, 1)
        b = random.choice([x for x in behs if (x[1] == "Concern") == conc])
        lg[f"A{r}"] = d; lg[f"B{r}"] = n; lg[f"D{r}"] = b[0]; lg[f"E{r}"] = random.choice(lessons)
        if conc: lg[f"G{r}"] = random.choice(["Reminder given", "Moved seat", "Talked at break", "Lost 5 min golden time", ""]); lg[f"H{r}"] = "Yes" if b[2] == -2 and random.random() < 0.5 else ""
        r += 1
dv(lg, "=Students!$A$4:$A$63", "B4:B8000"); dv(lg, "=Behaviours!$A$4:$A$40", "D4:D8000"); dv(lg, '"Yes"', "H4:H8000")
for rr in range(4, 8001):
    lg[f"A{rr}"].number_format = "ddd dd mmm"
    lg[f"C{rr}"] = f'=IF(D{rr}="","",IFERROR(VLOOKUP(D{rr},Behaviours!$A$4:$C$40,2,FALSE),""))'; lg[f"F{rr}"] = f'=IF(D{rr}="","",IFERROR(VLOOKUP(D{rr},Behaviours!$A$4:$C$40,3,FALSE),0))'
lg.conditional_formatting.add("C4:C8000", CellIsRule(operator="equal", formula=['"Positive"'], fill=PatternFill("solid", fgColor="D3F9D8")))
lg.conditional_formatting.add("C4:C8000", CellIsRule(operator="equal", formula=['"Concern"'], fill=PatternFill("solid", fgColor="FFE3E3")))
lg.freeze_panes = "C4"
st = wb.create_sheet("Settings"); title(st, "Settings", "")
inputs(st, [("Flag students with this many concerns", 6, "0"), ("Term started", today - dt.timedelta(days=95), "dd mmm yyyy"), ("Class reward target (points this week)", 120, "0")], start=4)
st.column_dimensions["A"].width = 38
gp = wb.create_sheet("Groups", 2); title(gp, "Table / house points", "Points by group, for team rewards.")
header(gp, ["Group", "This week", "This term"], [14, 12, 12], freeze=False)
for i, g in enumerate(groups):
    rr = 4 + i; gp[f"A{rr}"] = g
    gp[f"B{rr}"] = f'=SUMIFS(Students!$D$4:$D$63,Students!$B$4:$B$63,A{rr})'
    gp[f"C{rr}"] = f'=SUMIFS(Students!$J$4:$J$63,Students!$B$4:$B$63,A{rr})'
db = wb.create_sheet("Dashboard", 0); title(db, "Class Dashboard", "Behaviour at a glance, for this week and this term.")
kpis(db, [("Class points this week", '=SUM(Students!D4:D63)', "0"), ("Weekly reward target", "=IFERROR(B4/Settings!B6,0)", "0%"), ("Positives this week", '=COUNTIFS(Log!C4:C8000,"Positive",Log!A4:A8000,">="&(TODAY()-WEEKDAY(TODAY(),2)+1))', "0"),
          ("Concerns this week", '=COUNTIFS(Log!C4:C8000,"Concern",Log!A4:A8000,">="&(TODAY()-WEEKDAY(TODAY(),2)+1))', "0"), ("Positive ratio this term", '=IFERROR(COUNTIFS(Log!C4:C8000,"Positive",Log!A4:A8000,">="&Settings!B5)/COUNTIFS(Log!C4:C8000,"<>",Log!A4:A8000,">="&Settings!B5),0)', "0%"),
          ("Star of the week", '=IFERROR(INDEX(Students!A4:A63,MATCH(MAX(Students!D4:D63),Students!D4:D63,0)),"")', "@"), ("Students flagged", '=COUNTIFS(Students!F4:F63,">="&Settings!B4)', "0"),
          ("Parent contacts this term", '=COUNTIFS(Log!H4:H8000,"Yes",Log!A4:A8000,">="&Settings!B5)', "0"), ("Most common concern", '=IFERROR(INDEX(Behaviours!A4:A40,MATCH(_xlfn.MAXIFS(Behaviours!D4:D40,Behaviours!B4:B40,"Concern"),Behaviours!D4:D40,0)),"")', "@"),
          ("Leading group this week", '=IFERROR(INDEX(Groups!A4:A7,MATCH(MAX(Groups!B4:B7),Groups!B4:B7,0)),"")', "@")], start=4, wa=30, wb_=18)
db["B9"].font = Font(bold=True, size=13, color=C)
db["A16"] = "Week starting"; db["B16"] = "Positives"; db["C16"] = "Concerns"
for c in ("A16", "B16", "C16"): db[c].font = Font(bold=True)
for i in range(12):
    rr = 17 + i; db[f"A{rr}"] = f"=TODAY()-WEEKDAY(TODAY(),2)+1-{(11 - i) * 7}"; db[f"A{rr}"].number_format = "dd mmm"
    db[f"B{rr}"] = f'=COUNTIFS(Log!$C$4:$C$8000,"Positive",Log!$A$4:$A$8000,">="&A{rr},Log!$A$4:$A$8000,"<"&A{rr}+7)'; db[f"C{rr}"] = f'=COUNTIFS(Log!$C$4:$C$8000,"Concern",Log!$A$4:$A$8000,">="&A{rr},Log!$A$4:$A$8000,"<"&A{rr}+7)'
lc = LineChart(); lc.title = "Positives vs concerns by week"; lc.height = 7; lc.width = 16
lc.add_data(Reference(db, min_col=2, max_col=3, min_row=16, max_row=28), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(lc, "D3")
bc = BarChart(); bc.title = "Behaviours this term"; bc.type = "bar"; bc.height = 8; bc.width = 16
bc.add_data(Reference(bh, min_col=4, min_row=3, max_row=16), titles_from_data=True); bc.set_categories(Reference(bh, min_col=1, min_row=4, max_row=16)); db.add_chart(bc, "D18")
howto(wb, C, ["1. Students: type your class list and groups/tables. Points, positives, concerns, last concern and parent contacts fill in. Red = at or over your concern flag.",
              "2. Behaviours: edit the list of positive behaviours and concerns and the points for each (concerns can be negative or zero).",
              "3. Log: date, student, behaviour, lesson and any action. Type and points fill in. Mark parent contacted with Yes.",
              "4. Groups: team points this week and term. Settings: concern flag level, term start date and weekly class reward target.",
              "5. Dashboard: class points vs target, positives and concerns this week, positive ratio, star of the week, flagged students, most common concern and leading group, with weekly trend and behaviour charts. Delete the sample data first."])
wb.save(OUT / "Classroom-Behaviour-Tracker.xlsx")

# 3. Blood sugar log
C = "D6336C"; title, header = kit(C); wb = Workbook(); rd = wb.active; rd.title = "Readings"
title(rd, "Readings", "One row per reading. In range / high / low fills in from your targets on Settings.")
header(rd, ["Date", "Time", "When", "Reading", "Status", "Carbs (g)", "Insulin (units)", "Medication", "Activity", "Notes"], [12, 8, 15, 10, 10, 10, 13, 14, 16, 26])
whens = [("Fasting", 7, 0), ("After breakfast", 9, 30), ("Before lunch", 12, 15), ("After lunch", 14, 30), ("Before dinner", 18, 0), ("After dinner", 20, 30), ("Bedtime", 22, 30)]
base = {"Fasting": 6.4, "After breakfast": 8.8, "Before lunch": 6.0, "After lunch": 8.5, "Before dinner": 6.2, "After dinner": 9.2, "Bedtime": 7.2}
r = 4
for d0 in range(89, -1, -1):
    d = today - dt.timedelta(days=d0); trend = -0.006 * (89 - d0)
    for w, hh, mm in whens:
        if w in ("After lunch", "Before lunch", "After breakfast") and random.random() < 0.6: continue
        v = round(max(3.3, base[w] + trend + random.gauss(0, 1.1)), 1)
        rd[f"A{r}"] = d; rd[f"B{r}"] = dt.time(hh, mm); rd[f"C{r}"] = w; rd[f"D{r}"] = v
        if w.startswith("After"): rd[f"F{r}"] = random.choice([35, 45, 60, 75])
        if w == "Fasting": rd[f"H{r}"] = "Metformin 500mg"
        if w == "After dinner" and random.random() < 0.3: rd[f"I{r}"] = "30 min walk"
        r += 1
dv(rd, '"' + ",".join(w for w, *_ in whens) + ',Other"', "C4:C10000")
for rr in range(4, 10001):
    rd[f"A{rr}"].number_format = "ddd dd mmm yy"; rd[f"B{rr}"].number_format = "hh:mm"; rd[f"D{rr}"].number_format = "0.0"
    rd[f"E{rr}"] = (f'=IF(D{rr}="","",IF(D{rr}<Settings!$B$7,"Low",IF(D{rr}>IF(LEFT(C{rr},5)="After",Settings!$B$6,IF(C{rr}="Fasting",Settings!$B$5,Settings!$B$8)),"High",'
                    f'IF(D{rr}<IF(C{rr}="Fasting",Settings!$B$4,Settings!$B$7),"Low","In range"))))')
for s_, col in [("In range", "D3F9D8"), ("High", "FFE8CC"), ("Low", "FFC9C9")]:
    rd.conditional_formatting.add("E4:E10000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
rd.freeze_panes = "C4"
st = wb.create_sheet("Settings", 1); title(st, "My targets", "Use the targets your doctor or diabetes team gave you. Defaults are common adult targets in mmol/L.")
inputs(st, [("Fasting: lowest target", 4.0, "0.0"), ("Fasting: highest target", 7.0, "0.0"), ("After meals (2 h): highest target", 8.5, "0.0"), ("Low below (any time)", 4.0, "0.0"), ("Other times: highest target", 8.0, "0.0"),
            ("Units (mmol/L or mg/dL)", "mmol/L", None)], start=4, color="FFDEEB")
st.column_dimensions["A"].width = 36; st.column_dimensions["B"].width = 12
dv(st, '"mmol/L,mg/dL"', "B9")
st["A11"] = "Using mg/dL? Change the unit above and type your targets in mg/dL (for example 70 / 130 / 180 / 70 / 160)."; st["A11"].font = Font(italic=True, color="777777")
st["A13"] = "This log is for keeping records to share with your healthcare team. It is not medical advice."; st["A13"].font = Font(italic=True, color="C92A2A")
lab_ = wb.create_sheet("Lab results", 2); title(lab_, "Lab results & check-ups", "HbA1c, blood pressure, weight and other checks from appointments.")
header(lab_, ["Date", "HbA1c (%)", "HbA1c (mmol/mol)", "Weight", "Blood pressure", "Cholesterol", "Eye check", "Foot check", "Notes"], [12, 10, 15, 9, 13, 11, 10, 10, 28], freeze=False)
for i, (dd, a1) in enumerate([(270, 7.6), (180, 7.2), (90, 6.9)]):
    lab_[f"A{4 + i}"] = today - dt.timedelta(days=dd); lab_[f"B{4 + i}"] = a1; lab_[f"D{4 + i}"] = 88 - i * 1.5; lab_[f"E{4 + i}"] = ["138/86", "132/84", "128/82"][i]
for rr in range(4, 201): lab_[f"A{rr}"].number_format = "dd mmm yy"; lab_[f"C{rr}"] = f'=IF(B{rr}="","",ROUND((B{rr}-2.15)*10.929,0))'
dv(lab_, '"Done,Due,n/a"', "G4:H200")
db = wb.create_sheet("Dashboard", 0); title(db, "Blood Sugar Dashboard", "Averages for the last 7, 14, 30 and 90 days.")
U = 'IF(Settings!$B$9="mg/dL",1,18)'
db["A4"] = "When"; db["B4"] = "7 days"; db["C4"] = "14 days"; db["D4"] = "30 days"; db["E4"] = "90 days"; db["F4"] = "Readings (30 d)"
for c in "ABCDEF": db[f"{c}4"].font = Font(bold=True); db[f"{c}4"].fill = PatternFill("solid", fgColor="FFDEEB")
for i, w in enumerate([w for w, *_ in whens] + ["All readings"]):
    rr = 5 + i; db[f"A{rr}"] = w
    crit = "" if w == "All readings" else f',Readings!$C$4:$C$10000,$A{rr}'
    for c, n in zip("BCDE", (7, 14, 30, 90)):
        db[f"{c}{rr}"] = f'=IFERROR(AVERAGEIFS(Readings!$D$4:$D$10000,Readings!$A$4:$A$10000,">"&TODAY()-{n}{crit}),"")'; db[f"{c}{rr}"].number_format = "0.0"
    db[f"F{rr}"] = f'=COUNTIFS(Readings!$A$4:$A$10000,">"&TODAY()-30{crit})'
db.column_dimensions["A"].width = 30
for c in "BCDE": db.column_dimensions[c].width = 10
db.column_dimensions["F"].width = 15
db.conditional_formatting.add("B5:E11", FormulaRule(formula=['AND(ISNUMBER(B5),B5>IF(LEFT($A5,5)="After",Settings!$B$6,IF($A5="Fasting",Settings!$B$5,Settings!$B$8)))'], fill=PatternFill("solid", fgColor="FFE8CC")))
kpis(db, [("Time in range (30 days)", '=IFERROR(COUNTIFS(Readings!A4:A10000,">"&TODAY()-30,Readings!E4:E10000,"In range")/F12,0)', "0%"), ("Highs (30 days)", '=COUNTIFS(Readings!A4:A10000,">"&TODAY()-30,Readings!E4:E10000,"High")', "0"),
          ("Lows (30 days)", '=COUNTIFS(Readings!A4:A10000,">"&TODAY()-30,Readings!E4:E10000,"Low")', "0"), ("Lowest reading (30 days)", '=_xlfn.MINIFS(Readings!D4:D10000,Readings!A4:A10000,">"&TODAY()-30)', "0.0"),
          ("Highest reading (30 days)", '=_xlfn.MAXIFS(Readings!D4:D10000,Readings!A4:A10000,">"&TODAY()-30)', "0.0"), ("Estimated HbA1c from 90-day average (%)", f'=IFERROR(ROUND(3.31+0.02392*E12*{U},1),"")', "0.0"),
          ("Latest lab HbA1c (%)", '=IFERROR(INDEX(\'Lab results\'!B4:B200,MATCH(MAX(\'Lab results\'!A4:A200),\'Lab results\'!A4:A200,0)),"")', "0.0"), ("Days logged (30 days)", '=COUNT(I5:I34)', "0")], start=14, wa=30, wb_=12)
db["A22"] = "The estimate uses the GMI formula on your average and is only a rough guide; your lab test is what counts."; db["A22"].font = Font(italic=True, color="777777")
db["B14"].font = Font(bold=True, size=13, color=C)
db["H4"] = "Day"; db["I4"] = "Daily average"
for c in ("H4", "I4"): db[c].font = Font(bold=True)
for i in range(30):
    rr = 5 + i; db[f"H{rr}"] = f"=TODAY()-{29 - i}"; db[f"H{rr}"].number_format = "dd mmm"
    db[f"I{rr}"] = f'=IFERROR(AVERAGEIFS(Readings!$D$4:$D$10000,Readings!$A$4:$A$10000,H{rr}),NA())'; db[f"I{rr}"].number_format = "0.0"
db.conditional_formatting.add("I5:I34", FormulaRule(formula=['ISNA(I5)'], font=Font(color="FFFFFF")))
lc = LineChart(); lc.title = "Daily average, last 30 days"; lc.height = 7; lc.width = 17
lc.add_data(Reference(db, min_col=9, min_row=4, max_row=34), titles_from_data=True); lc.set_categories(Reference(db, min_col=8, min_row=5, max_row=34)); db.add_chart(lc, "K3")
bc = BarChart(); bc.title = "30-day average by time of day"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=4, min_row=4, max_row=11), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=5, max_row=11)); db.add_chart(bc, "K18")
howto(wb, C, ["1. Settings: type the targets your doctor or diabetes team gave you (defaults are common adult targets in mmol/L). Using mg/dL? Switch the unit and type targets in mg/dL.",
              "2. Readings: date, time, when (fasting, before/after meals, bedtime), the reading, carbs, insulin, medication and activity. Status shows In range, High or Low.",
              "3. Lab results: HbA1c (the mmol/mol value fills in), weight, blood pressure and annual checks.",
              "4. Dashboard: averages by time of day for 7 / 14 / 30 / 90 days (orange = above target), time in range, highs, lows, lowest and highest reading and a rough HbA1c estimate, with charts. Print it for appointments.",
              "5. This is a record-keeping tool, not medical advice. Delete the sample readings first."])
wb.save(OUT / "Blood-Sugar-Log.xlsx")

# 4. Wine cellar inventory
C = "862E9C"; title, header = kit(C); wb = Workbook(); wn = wb.active; wn.title = "Cellar"
title(wn, "Cellar", "One row per wine. Bottles left and drinking window status fill in from the Drunk log.")
header(wn, ["Wine", "Producer", "Vintage", "Colour", "Region", "Grape", "Bought", "Price per bottle", "Where", "Drink from", "Drink by", "Bottles left", "Value left", "Status", "My rating", "Notes"], [22, 16, 8, 9, 14, 14, 8, 12, 9, 10, 10, 10, 11, 12, 10, 22])
wines = [("Château Lafleur-Gazin", "Lafleur", 2016, "Red", "Pomerol", "Merlot", 6, 48, "A1", 2022, 2032), ("Barolo Bussia", "Prunotto", 2017, "Red", "Piedmont", "Nebbiolo", 6, 42, "A2", 2024, 2035), ("Chablis 1er Cru Montmains", "Brocard", 2021, "White", "Burgundy", "Chardonnay", 6, 28, "B1", 2023, 2028),
         ("Rioja Reserva", "La Rioja Alta", 2015, "Red", "Rioja", "Tempranillo", 12, 24, "A3", 2020, 2030), ("Sancerre", "Vacheron", 2023, "White", "Loire", "Sauvignon Blanc", 6, 26, "B2", 2024, 2027), ("Côte-Rôtie", "Guigal", 2018, "Red", "Rhône", "Syrah", 3, 65, "A4", 2025, 2036),
         ("Riesling Kabinett", "Dr. Loosen", 2020, "White", "Mosel", "Riesling", 6, 19, "B3", 2022, 2030), ("Champagne Brut", "Billecart-Salmon", None, "Sparkling", "Champagne", "Blend", 6, 45, "C1", 2024, 2027), ("Malbec Reserva", "Catena", 2021, "Red", "Mendoza", "Malbec", 6, 18, "A5", 2023, 2026),
         ("Brunello di Montalcino", "Biondi-Santi", 2016, "Red", "Tuscany", "Sangiovese", 2, 120, "A6", 2026, 2040), ("Provence Rosé", "Miraval", 2024, "Rosé", "Provence", "Grenache blend", 6, 20, "C2", 2025, 2026), ("Vintage Port", "Taylor's", 2011, "Fortified", "Douro", "Touriga Nacional", 2, 80, "D1", 2030, 2060)]
for i, w in enumerate(wines):
    for x, v in zip("ABCDEFGHIJK", w): wn[f"{x}{4 + i}"] = v
for rr in range(4, 1001):
    wn[f"H{rr}"].number_format = M; wn[f"M{rr}"].number_format = M
    wn[f"L{rr}"] = f'=IF(A{rr}="","",N(G{rr})-SUMIFS(Drunk!$C$4:$C$5000,Drunk!$B$4:$B$5000,A{rr}))'; wn[f"M{rr}"] = f'=IF(A{rr}="","",L{rr}*N(H{rr}))'
    wn[f"N{rr}"] = f'=IF(OR(A{rr}="",N(L{rr})<=0),IF(A{rr}="","","Finished"),IF(AND(K{rr}<>"",YEAR(TODAY())>K{rr}),"Past best",IF(AND(K{rr}<>"",YEAR(TODAY())>=K{rr}-1),"Drink soon",IF(AND(J{rr}<>"",YEAR(TODAY())<J{rr}),"Too young","Ready"))))'
    wn[f"O{rr}"] = f'=IF(A{rr}="","",IFERROR(AVERAGEIFS(Drunk!$E$4:$E$5000,Drunk!$B$4:$B$5000,A{rr}),""))'; wn[f"O{rr}"].number_format = "0.0"
for s_, col in [("Ready", "D3F9D8"), ("Drink soon", "FFE8CC"), ("Past best", "FFC9C9"), ("Too young", "D0EBFF"), ("Finished", "E9ECEF")]:
    wn.conditional_formatting.add("N4:N1000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
dv(wn, '"Red,White,Rosé,Sparkling,Fortified,Dessert,Orange"', "D4:D1000")
wn.freeze_panes = "B4"
dk = wb.create_sheet("Drunk", 1); title(dk, "Drunk log", "Every bottle you open, with who you shared it with and what you ate.")
header(dk, ["Date", "Wine", "Bottles", "Occasion / food", "Rating (1-5)", "Tasting notes"], [12, 24, 8, 26, 11, 36])
r = 4
for d0 in range(330, -1, -1):
    if random.random() < 0.07:
        w = random.choice([x for x in wines if x[6] >= 6]); dk[f"A{r}"] = today - dt.timedelta(days=d0); dk[f"B{r}"] = w[0]; dk[f"C{r}"] = 1
        dk[f"D{r}"] = random.choice(["Sunday roast", "Friends over", "Pasta night", "Birthday", "BBQ", "Cheese board", "Date night"]); dk[f"E{r}"] = random.choice([3, 4, 4, 4, 5]); r += 1
dv(dk, "=Cellar!$A$4:$A$1000", "B4:B5000")
for rr in range(4, 5001): dk[f"A{rr}"].number_format = "dd mmm yy"
wl = wb.create_sheet("Wishlist", 2); title(wl, "Wishlist", "Wines to buy or try again.")
header(wl, ["Wine", "Where to buy", "Price", "Why", "Bought?"], [26, 18, 9, 30, 9], freeze=False)
for i, (a, b, c, d) in enumerate([("Meursault", "Local merchant", 55, "Loved it at a dinner"), ("Etna Rosso", "Online", 22, "Recommended by a friend"), ("Grüner Veltliner", "Supermarket", 12, "Summer white")]):
    for x, v in zip("ABCD", (a, b, c, d)): wl[f"{x}{4 + i}"] = v
dv(wl, '"Yes"', "E4:E300")
db = wb.create_sheet("Dashboard", 0); title(db, "Cellar Dashboard", "What's in the cellar and what to open next.")
kpis(db, [("Bottles in cellar", '=SUMIF(Cellar!L4:L1000,">0")', "0"), ("Cellar value", '=SUMIF(Cellar!M4:M1000,">0")', M), ("Different wines", '=COUNTIF(Cellar!L4:L1000,">0")', "0"),
          ("Ready to drink (bottles)", '=SUMIFS(Cellar!L4:L1000,Cellar!N4:N1000,"Ready")', "0"), ("Drink soon (bottles)", '=SUMIFS(Cellar!L4:L1000,Cellar!N4:N1000,"Drink soon")', "0"), ("Past best (bottles)", '=SUMIFS(Cellar!L4:L1000,Cellar!N4:N1000,"Past best")', "0"),
          ("Too young (bottles)", '=SUMIFS(Cellar!L4:L1000,Cellar!N4:N1000,"Too young")', "0"), ("Bottles drunk this year", '=SUMIFS(Drunk!C4:C5000,Drunk!A4:A5000,">="&DATE(YEAR(TODAY()),1,1))', "0"),
          ("Average bottle price", '=IFERROR(B5/B4,0)', M), ("Oldest vintage", '=_xlfn.MINIFS(Cellar!C4:C1000,Cellar!L4:L1000,">0")', "0"), ("Open next (drink soon, oldest)", '=IFERROR(INDEX(Cellar!A4:A1000,MATCH(_xlfn.MINIFS(Cellar!K4:K1000,Cellar!N4:N1000,"Drink soon"),Cellar!K4:K1000,0)),"")', "@"),
          ("Favourite (highest rated)", '=IFERROR(INDEX(Cellar!A4:A1000,MATCH(MAX(Cellar!O4:O1000),Cellar!O4:O1000,0)),"")', "@")], start=4, wa=30, wb_=26)
db["B4"].font = Font(bold=True, size=13, color=C)
db["A18"] = "Colour"; db["B18"] = "Bottles"
for c in ("A18", "B18"): db[c].font = Font(bold=True)
for i, c in enumerate(["Red", "White", "Rosé", "Sparkling", "Fortified", "Dessert", "Orange"]):
    db[f"A{19 + i}"] = c; db[f"B{19 + i}"] = f'=SUMIFS(Cellar!$L$4:$L$1000,Cellar!$D$4:$D$1000,A{19 + i},Cellar!$L$4:$L$1000,">0")'
pc = PieChart(); pc.title = "Bottles by colour"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=18, max_row=25), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=19, max_row=25)); db.add_chart(pc, "D3")
db["A28"] = "Drinking window"; db["B28"] = "Bottles"
for c in ("A28", "B28"): db[c].font = Font(bold=True)
for i, c in enumerate(["Too young", "Ready", "Drink soon", "Past best"]): db[f"A{29 + i}"] = c; db[f"B{29 + i}"] = f"=B{[10, 7, 8, 9][i]}"
bc = BarChart(); bc.title = "Bottles by drinking window"; bc.height = 7; bc.width = 12
bc.add_data(Reference(db, min_col=2, min_row=28, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=29, max_row=32)); db.add_chart(bc, "D20")
howto(wb, C, ["1. Cellar: each wine with producer, vintage, colour, region, grape, bottles bought, price, rack/bin and its drinking window (years). Bottles left, value and status fill in.",
              "2. Status: Too young (blue), Ready (green), Drink soon (orange, final year of the window) or Past best (red).",
              "3. Drunk: log each bottle you open with the occasion, a 1-5 rating and notes. Your average rating shows on the Cellar tab.",
              "4. Wishlist: wines to buy or try again.",
              "5. Dashboard: bottles, value, what's ready, what to drink soon, what's past its best, bottles drunk this year, the wine to open next and your favourite, with charts. Delete the sample wines first."])
wb.save(OUT / "Wine-Cellar-Inventory.xlsx")

# 5. Charitable giving tracker
C = "E8590C"; title, header = kit(C); wb = Workbook(); dn = wb.active; dn.title = "Donations"
title(dn, "Donations", "Every gift: money, goods or volunteering. Receipts and tax-deductible gifts are tracked for tax time.")
header(dn, ["Date", "Charity", "Cause", "Type", "Amount / value", "Monthly gift?", "Tax deductible?", "Receipt?", "Gift Aid / match", "Total impact", "Notes"], [12, 22, 14, 13, 13, 12, 13, 10, 13, 12, 24])
chars = [("Local Food Bank", "Hunger"), ("Red Cross", "Disaster relief"), ("Cancer Research", "Health"), ("WWF", "Environment"), ("Animal Shelter", "Animals"), ("Children's Hospital", "Children"), ("Water Aid", "International"), ("Church / place of worship", "Faith"), ("School PTA", "Education")]
r = 4
for k in range(12):
    d = dt.date(today.year if today.month > k else today.year - 1, (today.month - 1 - k) % 12 + 1, 3)
    for c, amt in ((chars[2], 15), (chars[7], 40)):
        dn[f"A{r}"] = d; dn[f"B{r}"], dn[f"C{r}"] = c; dn[f"D{r}"] = "Money"; dn[f"E{r}"] = amt; dn[f"F{r}"] = "Yes"; dn[f"G{r}"] = "Yes"; dn[f"H{r}"] = "Yes"; dn[f"I{r}"] = 0.25 if c[0] != chars[7][0] else 0; r += 1
for d0, ci, typ, amt in [(300, 1, "Money", 100), (260, 0, "Goods", 45), (220, 4, "Money", 30), (200, 6, "Money", 50), (150, 8, "Money", 25), (120, 0, "Volunteering", 0), (90, 3, "Money", 60), (40, 5, "Money", 75), (20, 0, "Goods", 35), (12, 1, "Money", 50), (5, 4, "Money", 20)]:
    dn[f"A{r}"] = today - dt.timedelta(days=d0); dn[f"B{r}"], dn[f"C{r}"] = chars[ci]; dn[f"D{r}"] = typ; dn[f"E{r}"] = amt
    dn[f"G{r}"] = "No" if typ != "Money" or ci == 8 else "Yes"; dn[f"H{r}"] = "Yes" if d0 > 30 or random.random() < 0.3 else ""; dn[f"I{r}"] = 1.0 if ci == 6 else 0
    if typ == "Volunteering": dn[f"K{r}"] = "6 hours sorting donations"
    r += 1
dv(dn, "=Charities!$A$4:$A$200", "B4:B5000"); dv(dn, '"Money,Goods,Volunteering"', "D4:D5000"); dv(dn, '"Yes"', "F4:F5000"); dv(dn, '"Yes,No"', "G4:H5000")
for rr in range(4, 5001):
    dn[f"A{rr}"].number_format = "dd mmm yy"; dn[f"E{rr}"].number_format = M; dn[f"I{rr}"].number_format = "0%"
    dn[f"J{rr}"] = f'=IF(E{rr}="","",E{rr}*(1+N(I{rr})))'; dn[f"J{rr}"].number_format = M
dn.conditional_formatting.add("H4:H5000", FormulaRule(formula=['AND($G4="Yes",$H4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
dn.freeze_panes = "C4"
ch = wb.create_sheet("Charities", 1); title(ch, "Charities", "Who you give to. Totals fill in for the year on the Dashboard.")
header(ch, ["Charity", "Cause", "Registered no.", "Website / contact", "Given this year", "Impact this year", "Gifts", "Last gift"], [24, 15, 14, 22, 14, 14, 8, 12], freeze=False)
YD = 'Donations!$A$4:$A$5000,">="&DATE(Dashboard!$B$3,1,1),Donations!$A$4:$A$5000,"<"&DATE(Dashboard!$B$3+1,1,1)'
for i, (a, b) in enumerate(chars): ch[f"A{4 + i}"], ch[f"B{4 + i}"] = a, b
for rr in range(4, 201):
    ch[f"E{rr}"] = f'=IF(A{rr}="","",SUMIFS(Donations!$E$4:$E$5000,Donations!$B$4:$B$5000,A{rr},{YD}))'; ch[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Donations!$J$4:$J$5000,Donations!$B$4:$B$5000,A{rr},{YD}))'
    ch[f"G{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Donations!$B$4:$B$5000,A{rr},{YD}))'
    ch[f"H{rr}"] = f'=IF(OR(A{rr}="",COUNTIFS(Donations!$B$4:$B$5000,A{rr})=0),"",_xlfn.MAXIFS(Donations!$A$4:$A$5000,Donations!$B$4:$B$5000,A{rr}))'; ch[f"H{rr}"].number_format = "dd mmm yy"
    for x in "EF": ch[f"{x}{rr}"].number_format = M
st = wb.create_sheet("Settings"); title(st, "Settings", "Your giving goal. Many people aim for a set % of income.")
inputs(st, [("Yearly income (after tax)", 42000, M), ("Giving goal (% of income)", 0.03, "0.0%"), ("Volunteering value per hour (optional)", 0, M)], start=4)
st.column_dimensions["A"].width = 38
vol = wb.create_sheet("Volunteering", 2); title(vol, "Volunteer hours", "Time counts too.")
header(vol, ["Date", "Organisation", "What I did", "Hours", "Value"], [12, 22, 30, 8, 10], freeze=False)
for i, (dd, o, w, h) in enumerate([(120, "Local Food Bank", "Sorting donations", 6), (60, "School PTA", "Christmas fair stall", 4), (25, "Animal Shelter", "Dog walking", 3)]):
    vol[f"A{4 + i}"] = today - dt.timedelta(days=dd); vol[f"B{4 + i}"] = o; vol[f"C{4 + i}"] = w; vol[f"D{4 + i}"] = h
for rr in range(4, 1001): vol[f"A{rr}"].number_format = "dd mmm yy"; vol[f"E{rr}"] = f'=IF(D{rr}="","",D{rr}*Settings!$B$6)'; vol[f"E{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Giving Dashboard", "Pick a year.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="DBE4FF"); db["A3"].font = Font(bold=True)
YL = YD.replace("Dashboard!", "")
kpis(db, [("Given this year", f"=SUMIFS(Donations!$E$4:$E$5000,{YL})", M), ("Including Gift Aid / matching", f"=SUMIFS(Donations!$J$4:$J$5000,{YL})", M), ("Giving goal", "=Settings!B4*Settings!B5", M),
          ("Goal progress", "=IFERROR(B5/B7,0)", "0%"), ("% of income given", "=IFERROR(B5/Settings!B4,0)", "0.0%"), ("Tax-deductible total", f'=SUMIFS(Donations!$E$4:$E$5000,{YL},Donations!$G$4:$G$5000,"Yes")', M),
          ("Deductible gifts missing a receipt", f'=COUNTIFS({YL},Donations!$G$4:$G$5000,"Yes",Donations!$H$4:$H$5000,"<>Yes")', "0"), ("Monthly gifts (per month)", '=SUMIFS(Donations!E4:E5000,Donations!F4:F5000,"Yes",Donations!A4:A5000,">="&EDATE(TODAY(),-1))', M),
          ("Volunteer hours", '=SUMIFS(Volunteering!D4:D1000,Volunteering!A4:A1000,">="&DATE($B$3,1,1),Volunteering!A4:A1000,"<"&DATE($B$3+1,1,1))', "0.0"), ("Charities supported", '=COUNTIF(Charities!G4:G200,">0")', "0"),
          ("Top cause", '=IFERROR(INDEX(D24:D33,MATCH(MAX(E24:E33),E24:E33,0)),"")', "@")], start=5, wa=34, wb_=16)
db["B8"].font = Font(bold=True, size=13, color=C)
db.conditional_formatting.add("B8", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFA94D"))
db["D23"] = "Cause"; db["E23"] = "Given"
for c in ("D23", "E23"): db[c].font = Font(bold=True)
causes = sorted(set(b for _, b in chars))
for i, c in enumerate(causes): db[f"D{24 + i}"] = c; db[f"E{24 + i}"] = f'=SUMIFS(Donations!$E$4:$E$5000,Donations!$C$4:$C$5000,D{24 + i},{YL})'; db[f"E{24 + i}"].number_format = M
months_table(db, 18, [("Given", M, "SUMIFS(Donations!$E$4:$E$5000,Donations!$A$4:$A$5000,\">=\"&{m1},Donations!$A$4:$A$5000,\"<\"&{m2})")])
pc = PieChart(); pc.title = "Giving by cause"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=5, min_row=23, max_row=23 + len(causes)), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=24, max_row=23 + len(causes))); db.add_chart(pc, "G18")
bc = BarChart(); bc.title = "Giving by month"; bc.height = 7; bc.width = 14
bc.add_data(Reference(db, min_col=2, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "D3")
howto(wb, C, ["1. Donations: date, charity, cause, type (money, goods, volunteering), amount, whether it's a monthly gift, tax deductible and receipted, and any Gift Aid or employer match %. Total impact fills in. Red = deductible gift with no receipt yet.",
              "2. Charities: who you support, with registration numbers. Yearly totals, number of gifts and last gift fill in.",
              "3. Volunteering: hours given; set a value per hour in Settings if you want to count it.",
              "4. Settings: yearly income and your giving goal as a % of income.",
              "5. Dashboard: total given, impact with Gift Aid/matching, goal progress, % of income, tax-deductible total, missing receipts, monthly gifts, volunteer hours and top cause, with charts. Check local tax rules for what is deductible. Delete the sample data first."])
wb.save(OUT / "Charitable-Giving-Tracker.xlsx")
print("built 5")
