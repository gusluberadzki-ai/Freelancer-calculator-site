"""Round 25 spreadsheet products into products/. Run: python3 make_batch20.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(25)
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

# 1. Pressure washing business tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); sv = wb.active; sv.title = "Services"
title(sv, "Services & rates", "Price = area x rate per square metre, never below the minimum charge.")
header(sv, ["Service", "Rate per m²", "Minimum charge", "Chemicals per m²", "m² per hour", "Jobs this year", "Income this year"], [24, 11, 14, 15, 11, 12, 15], freeze=False)
svs = [("Driveway (block paving)", 3.5, 120, 0.25, 40), ("Patio", 4.0, 90, 0.30, 30), ("Decking", 4.5, 90, 0.35, 25), ("Roof soft wash", 6.0, 300, 0.60, 20), ("Render / walls", 5.0, 200, 0.50, 25), ("Gutters & fascias (per m)", 3.0, 70, 0.05, 30), ("Commercial forecourt", 2.2, 250, 0.20, 60)]
for r, it in enumerate(svs, 4):
    for x, v in zip("ABCDE", it): sv[f"{x}{r}"] = v
YR = 'Jobs!$A$4:$A$6000,">="&DATE(YEAR(TODAY()),1,1),Jobs!$K$4:$K$6000,"Done"'
for r in range(4, 31):
    for x in "BCD": sv[f"{x}{r}"].number_format = M
    sv[f"F{r}"] = f'=IF(A{r}="","",COUNTIFS(Jobs!$D$4:$D$6000,A{r},{YR}))'
    sv[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Jobs!$H$4:$H$6000,Jobs!$D$4:$D$6000,A{r},{YR}))'; sv[f"G{r}"].number_format = M
jb = wb.create_sheet("Jobs", 0); title(jb, "Jobs", "One row per job. Price, chemicals, hours and profit fill in from Services.")
header(jb, ["Date", "Customer", "Address / area", "Service", "Area (m²)", "Price", "Discount", "Total", "Chemicals", "Profit", "Status", "Paid by", "Hours", "Notes"], [12, 16, 16, 22, 9, 10, 9, 10, 10, 10, 10, 12, 8, 22])
cust = [("Mr & Mrs Patel", "Oak Lane"), ("Fiona Grant", "Hill View"), ("Corner Garage Ltd", "High St"), ("Tom Baker", "Mill Road"), ("Green Leaf Cafe", "Market Sq"), ("Alice Wong", "Elm Close"), ("Peter Doyle", "Park Ave"), ("Sunrise Care Home", "Station Rd"), ("Grace Miller", "Brook St"), ("Dan Hughes", "Church Ln")]
r = 4
for d0 in range(330, -15, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() == 6: continue
    summer = d.month in (4, 5, 6, 7, 8, 9)
    for _ in range(random.choices([0, 1, 2], [5 if summer else 9, 4, 1.5 if summer else 0.2])[0]):
        c = random.choice(cust); s = random.choices(svs, [5, 6, 3, 1, 1.5, 2, 0.6])[0]
        jb[f"A{r}"] = d; jb[f"B{r}"], jb[f"C{r}"], jb[f"D{r}"] = c[0], c[1], s[0]; jb[f"E{r}"] = random.choice([20, 30, 35, 45, 60, 80, 120]) if "Commercial" not in s[0] else random.choice([200, 300, 400])
        jb[f"G{r}"] = random.choice([0, 0, 0, 0, 10, 20])
        if d > today: jb[f"K{r}"] = "Quoted" if random.random() < 0.3 else "Booked"
        else:
            jb[f"K{r}"] = random.choices(["Done", "Cancelled"], [30, 1])[0]
            if jb[f"K{r}"].value == "Done" and (d0 > 5 or random.random() < 0.4): jb[f"L{r}"] = random.choice(["Bank transfer", "Card", "Cash"])
        r += 1
dv(jb, "=Services!$A$4:$A$30", "D4:D6000"); dv(jb, '"Quoted,Booked,Done,Cancelled"', "K4:K6000"); dv(jb, '"Bank transfer,Card,Cash"', "L4:L6000")
for rr in range(4, 6001):
    jb[f"A{rr}"].number_format = "ddd dd mmm yy"
    jb[f"F{rr}"] = f'=IF(OR(D{rr}="",E{rr}=""),"",MAX(E{rr}*IFERROR(VLOOKUP(D{rr},Services!$A$4:$C$30,2,FALSE),0),IFERROR(VLOOKUP(D{rr},Services!$A$4:$C$30,3,FALSE),0)))'
    jb[f"H{rr}"] = f'=IF(OR(F{rr}="",K{rr}="Cancelled"),"",F{rr}-N(G{rr}))'
    jb[f"I{rr}"] = f'=IF(H{rr}="","",E{rr}*IFERROR(VLOOKUP(D{rr},Services!$A$4:$D$30,4,FALSE),0))'
    jb[f"J{rr}"] = f'=IF(H{rr}="","",H{rr}-I{rr}-Settings!$B$4)'
    jb[f"M{rr}"] = f'=IF(OR(D{rr}="",K{rr}<>"Done"),"",ROUND(E{rr}/IFERROR(VLOOKUP(D{rr},Services!$A$4:$E$30,5,FALSE),30)+Settings!$B$5,1))'
    for x in "FGHIJ": jb[f"{x}{rr}"].number_format = M
for s_, col in [("Done", "D3F9D8"), ("Booked", "D0EBFF"), ("Quoted", "FFF3BF"), ("Cancelled", "E9ECEF")]:
    jb.conditional_formatting.add("K4:K6000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
jb.conditional_formatting.add("L4:L6000", FormulaRule(formula=['AND($K4="Done",$L4="")'], fill=PatternFill("solid", fgColor="FFC9C9")))
jb.freeze_panes = "C4"
st = wb.create_sheet("Settings"); title(st, "Settings", "Fuel per job is taken off profit; set-up time is added to each job's hours.")
inputs(st, [("Fuel & water per job", 6, M), ("Set-up & pack-away hours per job", 0.5, "0.0"), ("Monthly income goal", 3500, M)], start=4)
ex = wb.create_sheet("Expenses"); title(ex, "Expenses", "Machines, surface cleaner, insurance, van, adverts.")
header(ex, ["Date", "Item", "Category", "Amount"], [11, 28, 16, 10])
for rr, (a, b, c, dd) in enumerate([("Petrol pressure washer", "Equipment", 890, 320), ("Rotary surface cleaner", "Equipment", 210, 300), ("Public liability insurance", "Insurance", 240, 290), ("Biocide (25 L)", "Chemicals", 85, 200), ("Leaflet drop", "Marketing", 70, 180),
                                    ("Van fuel", "Fuel", 110, 120), ("Hose & fittings", "Equipment", 65, 90), ("Van fuel", "Fuel", 105, 40), ("Facebook ads", "Marketing", 40, 20)], 4):
    ex[f"A{rr}"] = today - dt.timedelta(days=dd); ex[f"B{rr}"], ex[f"C{rr}"], ex[f"D{rr}"] = a, b, c
dv(ex, '"Equipment,Chemicals,Fuel,Insurance,Van,Marketing,Other"', "C4:C3000")
for rr in range(4, 3001): ex[f"A{rr}"].number_format = "dd mmm yy"; ex[f"D{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Pressure Washing Dashboard", "Pick a year. Only Done jobs count.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="DBE4FF"); db["A3"].font = Font(bold=True)
YJ = 'Jobs!$A$4:$A$6000,">="&DATE($B$3,1,1),Jobs!$A$4:$A$6000,"<"&DATE($B$3+1,1,1),Jobs!$K$4:$K$6000,"Done"'; YE = 'Expenses!$A$4:$A$3000,">="&DATE($B$3,1,1),Expenses!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Jobs done", f"=COUNTIFS({YJ})", "0"), ("Income", f"=SUMIFS(Jobs!$H$4:$H$6000,{YJ})", M), ("Profit after chemicals & fuel", f"=SUMIFS(Jobs!$J$4:$J$6000,{YJ})", M), ("Other expenses", f"=SUMIFS(Expenses!$D$4:$D$3000,{YE})", M),
          ("Net profit", "=B7-B8", M), ("Average job", "=IFERROR(B6/B5,0)", M), ("Square metres cleaned", f"=SUMIFS(Jobs!$E$4:$E$6000,{YJ})", "#,##0"), ("Hours worked", f"=SUMIFS(Jobs!$M$4:$M$6000,{YJ})", "#,##0"),
          ("Net profit per hour", "=IFERROR(B9/B12,0)", M), ("Unpaid jobs", '=COUNTIFS(Jobs!K4:K6000,"Done",Jobs!L4:L6000,"")', "0"), ("Open quotes", '=COUNTIFS(Jobs!K4:K6000,"Quoted")', "0"),
          ("Upcoming bookings", '=COUNTIFS(Jobs!A4:A6000,">="&TODAY(),Jobs!K4:K6000,"Booked")', "0"), ("This month vs goal", '=IFERROR(SUMIFS(Jobs!H4:H6000,Jobs!A4:A6000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Jobs!K4:K6000,"Done")/Settings!B6,0)', "0%"),
          ("Top service this year", '=IFERROR(INDEX(Services!A4:A30,MATCH(MAX(Services!G4:G30),Services!G4:G30,0)),"")', "@")], start=5, wa=32, wb_=22)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 21, [("Jobs", "0", "COUNTIFS(Jobs!$A$4:$A$6000,\">=\"&{m1},Jobs!$A$4:$A$6000,\"<\"&{m2},Jobs!$K$4:$K$6000,\"Done\")"), ("Income", M, "SUMIFS(Jobs!$H$4:$H$6000,Jobs!$A$4:$A$6000,\">=\"&{m1},Jobs!$A$4:$A$6000,\"<\"&{m2},Jobs!$K$4:$K$6000,\"Done\")"), ("Goal", M, "Settings!$B$6")])
bc = BarChart(); bc.title = "Income by month vs goal"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=3, min_row=21, max_row=33), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=22, max_row=33))
lc = LineChart(); lc.add_data(Reference(db, min_col=4, min_row=21, max_row=33), titles_from_data=True); bc += lc; db.add_chart(bc, "E3")
pc = PieChart(); pc.title = "Income by service this year"; pc.height = 8; pc.width = 13
pc.add_data(Reference(sv, min_col=7, min_row=3, max_row=10), titles_from_data=True); pc.set_categories(Reference(sv, min_col=1, min_row=4, max_row=10)); db.add_chart(pc, "E18")
howto(wb, C, ["1. Services: rate per square metre, minimum charge, chemical cost per m² and how many m² you clean an hour.",
              "2. Jobs: date, customer, area, service, size in m², any discount, status and how they paid. Price (never below the minimum), chemicals, hours and profit fill in. Done jobs with no payment turn red.",
              "3. Settings: fuel and water per job, set-up time per job and your monthly income goal.",
              "4. Expenses: machines, chemicals in bulk, insurance, van and marketing.",
              "5. Dashboard: jobs, income, profit, m² cleaned, hours, profit per hour, unpaid jobs, open quotes, bookings, goal progress and top service, with a monthly chart. Delete the sample data first."])
wb.save(OUT / "Pressure-Washing-Business-Tracker.xlsx")

# 2. Freelance writer pitch tracker
C = "7048E8"; title, header = kit(C); wb = Workbook(); ol = wb.active; ol.title = "Outlets"
title(ol, "Outlets", "Publications you pitch. Acceptance rate and earnings fill in from Pitches.")
header(ol, ["Outlet", "Editor", "Email / contact", "Pays per word", "Usual reply (days)", "Pitches", "Accepted", "Acceptance rate", "Earned", "Notes"], [20, 16, 22, 12, 13, 9, 10, 13, 11, 22], freeze=False)
outs = [("The Weekend Mag", "Clara Jensen", 0.40, 14), ("Tech Today", "Omar Fielding", 0.30, 7), ("Healthy Living", "Priya Nair", 0.25, 21), ("City Guide", "Mark Reeve", 0.20, 10), ("Money Matters", "Sara Holt", 0.50, 14), ("Parenting Hub", "Lucy Dean", 0.15, 30), ("Travel Notes", "Felix Grau", 0.35, 21), ("Small Biz Daily", "Jon Park", 0.25, 7)]
for i, (a, b, c, d) in enumerate(outs): ol[f"A{4 + i}"], ol[f"B{4 + i}"], ol[f"D{4 + i}"], ol[f"E{4 + i}"] = a, b, c, d; ol[f"C{4 + i}"] = b.split()[0].lower() + "@" + a.lower().replace(" ", "") + ".example"
for rr in range(4, 201):
    ol[f"D{rr}"].number_format = M
    ol[f"F{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Pitches!$B$4:$B$5000,A{rr}))'; ol[f"G{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Pitches!$B$4:$B$5000,A{rr},Pitches!$F$4:$F$5000,"Accepted")+COUNTIFS(Pitches!$B$4:$B$5000,A{rr},Pitches!$F$4:$F$5000,"Published"))'
    ol[f"H{rr}"] = f'=IF(OR(A{rr}="",N(F{rr})=0),"",G{rr}/F{rr})'; ol[f"H{rr}"].number_format = "0%"
    ol[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Pitches!$J$4:$J$5000,Pitches!$B$4:$B$5000,A{rr}))'; ol[f"I{rr}"].number_format = M
ol.conditional_formatting.add("H4:H200", ColorScaleRule(start_type="num", start_value=0, start_color="FFE3E3", end_type="num", end_value=0.6, end_color="D3F9D8"))
pt = wb.create_sheet("Pitches", 0); title(pt, "Pitches", "One row per pitch. Follow-up date fills in from the outlet's usual reply time; overdue ones turn orange.")
header(pt, ["Sent", "Outlet", "Headline / angle", "Topic", "Words", "Status", "Follow up on", "Due date", "Rate per word", "Fee", "Invoiced", "Paid", "Notes"], [11, 17, 34, 12, 8, 11, 12, 11, 11, 10, 11, 11, 20])
heads = ["Why Gen Z is quitting group chats", "The 4-day week: one year on", "Cheap eats under a tenner", "How I paid off 20k in debt", "Inside the repair cafe movement", "Kids, screens and sleep", "A slow train across the Alps", "What AI means for bookkeepers",
         "Hidden walks on the city edge", "The real cost of a puppy", "Pension mistakes in your 30s", "Night markets worth the trip", "Side hustles that actually pay", "Growing veg on a balcony", "Is cold water swimming worth it?", "The comeback of film cameras",
         "Running a shop from your kitchen", "Burnout and the open office", "Six weeks without a car", "Saving on the weekly shop"]
topics = ["Culture", "Work", "Food", "Money", "Tech", "Health", "Travel", "Family", "Business"]
r = 4
for k in range(48):
    d = today - dt.timedelta(days=int(330 - k * 6.9 + random.randint(-2, 2))); o = random.choice(outs)
    pt[f"A{r}"] = d; pt[f"B{r}"] = o[0]; pt[f"C{r}"] = heads[k % len(heads)] + ("" if k < len(heads) else " (new angle)" if k < 40 else " (follow-up idea)"); pt[f"D{r}"] = random.choice(topics)
    age = (today - d).days
    if age < o[3]: st_ = "Sent"
    else: st_ = random.choices(["Rejected", "No reply", "Accepted", "Published"], [4, 3, 1, 3 if age > 45 else 0.2])[0]
    pt[f"F{r}"] = st_
    if st_ in ("Accepted", "Published"):
        pt[f"E{r}"] = random.choice([800, 1000, 1200, 1500]); pt[f"H{r}"] = d + dt.timedelta(days=random.randint(14, 30))
        if st_ == "Published": pt[f"K{r}"] = pt[f"H{r}"].value + dt.timedelta(days=2); pt[f"L{r}"] = pt[f"K{r}"].value + dt.timedelta(days=random.randint(10, 40)) if pt[f"K{r}"].value + dt.timedelta(days=30) < today else None
    r += 1
for k, (dd, o, h, stt) in enumerate([(3, outs[2], "Saying no to the side hustle", "Sent"), (16, outs[1], "Phones in the classroom: a year on", "Sent"), (25, outs[4], "Cash stuffing, explained", "Accepted"), (40, outs[0], "The new allotment boom", "Published")]):
    rr = r + k; pt[f"A{rr}"] = today - dt.timedelta(days=dd); pt[f"B{rr}"] = o[0]; pt[f"C{rr}"] = h; pt[f"D{rr}"] = "Money" if k != 1 else "Tech"; pt[f"F{rr}"] = stt
    if stt == "Accepted": pt[f"E{rr}"] = 1200; pt[f"H{rr}"] = today + dt.timedelta(days=9)
    if stt == "Published": pt[f"E{rr}"] = 1000; pt[f"H{rr}"] = today - dt.timedelta(days=14); pt[f"K{rr}"] = today - dt.timedelta(days=12)
dv(pt, "=Outlets!$A$4:$A$200", "B4:B5000"); dv(pt, '"Sent,Followed up,No reply,Rejected,Accepted,Published"', "F4:F5000")
for rr in range(4, 5001):
    for x in "AGHKL": pt[f"{x}{rr}"].number_format = "dd mmm yy"
    pt[f"G{rr}"] = f'=IF(OR(A{rr}="",B{rr}=""),"",IF(OR(F{rr}="Sent",F{rr}="Followed up"),A{rr}+IFERROR(VLOOKUP(B{rr},Outlets!$A$4:$E$200,5,FALSE),14),""))'
    pt[f"I{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},Outlets!$A$4:$D$200,4,FALSE),0))'; pt[f"I{rr}"].number_format = M
    pt[f"J{rr}"] = f'=IF(OR(F{rr}="Accepted",F{rr}="Published"),N(E{rr})*N(I{rr}),"")'; pt[f"J{rr}"].number_format = M
for s_, col in [("Published", "D3F9D8"), ("Accepted", "B2F2BB"), ("Rejected", "FFE3E3"), ("No reply", "E9ECEF"), ("Sent", "D0EBFF"), ("Followed up", "E5DBFF")]:
    pt.conditional_formatting.add("F4:F5000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
pt.conditional_formatting.add("G4:G5000", FormulaRule(formula=['AND($G4<>"",$G4<=TODAY())'], fill=PatternFill("solid", fgColor="FFD8A8")))
pt.conditional_formatting.add("L4:L5000", FormulaRule(formula=['AND($K4<>"",$L4="",TODAY()-$K4>30)'], fill=PatternFill("solid", fgColor="FFC9C9")))
pt.freeze_panes = "C4"
id_ = wb.create_sheet("Ideas", 2); title(id_, "Ideas bank", "Story ideas before they become pitches. Tick 'Pitched' once you send one.")
header(id_, ["Idea", "Topic", "Best outlet", "Why now", "Pitched"], [36, 12, 18, 30, 9], freeze=False)
for i, (a, b, c, d) in enumerate([("Libraries as warm spaces in winter", "Culture", "City Guide", "Energy prices"), ("Freelancers and late payment", "Business", "Small Biz Daily", "New payment law"), ("Allotment waiting lists", "Food", "Healthy Living", "Spring"), ("Second-hand school uniform swaps", "Family", "Parenting Hub", "September")]):
    for x, v in zip("ABCD", (a, b, c, d)): id_[f"{x}{4 + i}"] = v
dv(id_, '"Yes"', "E4:E500")
st = wb.create_sheet("Settings"); title(st, "Settings", "Your yearly targets.")
inputs(st, [("Pitches per month goal", 6, "0"), ("Yearly writing income goal", 12000, M)], start=4)
db = wb.create_sheet("Dashboard", 0); title(db, "Pitch Dashboard", "Pick a year. Earnings count accepted and published pieces by the date you pitched.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E5DBFF"); db["A3"].font = Font(bold=True)
YP = 'Pitches!$A$4:$A$5000,">="&DATE($B$3,1,1),Pitches!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Pitches sent", f"=COUNTIFS({YP})", "0"), ("Accepted or published", f'=COUNTIFS({YP},Pitches!$F$4:$F$5000,"Accepted")+COUNTIFS({YP},Pitches!$F$4:$F$5000,"Published")', "0"), ("Acceptance rate", "=IFERROR(B6/B5,0)", "0%"),
          ("Earned (commissioned)", f"=SUMIFS(Pitches!$J$4:$J$5000,{YP})", M), ("Paid so far", f'=SUMIFS(Pitches!$J$4:$J$5000,{YP},Pitches!$L$4:$L$5000,"<>")', M), ("Waiting to be paid", f'=SUMIFS(Pitches!$J$4:$J$5000,{YP},Pitches!$K$4:$K$5000,"<>",Pitches!$L$4:$L$5000,"")', M),
          ("Progress to income goal", "=IFERROR(B8/Settings!B5,0)", "0%"), ("Average fee", "=IFERROR(B8/B6,0)", M), ("Waiting for a reply", '=COUNTIFS(Pitches!F4:F5000,"Sent")+COUNTIFS(Pitches!F4:F5000,"Followed up")', "0"),
          ("Follow-ups due now", '=COUNTIFS(Pitches!G4:G5000,"<="&TODAY())', "0"), ("Pieces due in next 14 days", '=COUNTIFS(Pitches!H4:H5000,">="&TODAY(),Pitches!H4:H5000,"<="&TODAY()+14,Pitches!F4:F5000,"Accepted")', "0"),
          ("Pitches this month vs goal", '=IFERROR(COUNTIFS(Pitches!A4:A5000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))/Settings!B4,0)', "0%"),
          ("Best outlet (acceptance)", '=IFERROR(INDEX(Outlets!A4:A200,MATCH(MAX(Outlets!H4:H200),Outlets!H4:H200,0)),"")', "@")], start=5, wa=30, wb_=20)
db["B7"].font = Font(bold=True, size=13, color=C)
months_table(db, 20, [("Pitches", "0", "COUNTIFS(Pitches!$A$4:$A$5000,\">=\"&{m1},Pitches!$A$4:$A$5000,\"<\"&{m2})"), ("Accepted", "0", "COUNTIFS(Pitches!$A$4:$A$5000,\">=\"&{m1},Pitches!$A$4:$A$5000,\"<\"&{m2},Pitches!$J$4:$J$5000,\">0\")"), ("Earned", M, "SUMIFS(Pitches!$J$4:$J$5000,Pitches!$A$4:$A$5000,\">=\"&{m1},Pitches!$A$4:$A$5000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Pitches and acceptances by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "E3")
howto(wb, C, ["1. Outlets: each publication, the editor, what they pay per word and how long they usually take to reply.",
              "2. Pitches: date sent, outlet, headline, topic and status. The follow-up date fills in (orange when it's time to nudge). When accepted, add word count and due date; the fee fills in. Add invoiced and paid dates; unpaid after 30 days turns red.",
              "3. Ideas: park story ideas with the best outlet and why they're timely.",
              "4. Settings: pitches per month and yearly income goal.",
              "5. Dashboard: pitches, acceptance rate, earnings, money owed, goal progress, follow-ups due, deadlines and your best outlet. Delete the sample data first."])
wb.save(OUT / "Freelance-Writer-Pitch-Tracker.xlsx")

# 3. Beekeeping hive log
C = "E67700"; title, header = kit(C); wb = Workbook(); hv = wb.active; hv.title = "Hives"
title(hv, "Hives", "Each colony once. Last inspection, mite level and honey fill in from the other tabs.")
header(hv, ["Hive", "Apiary", "Type", "Queen marked", "Queen year", "Source", "Last inspection", "Days since", "Last mite count", "Honey this year (kg)", "Status"], [12, 14, 12, 12, 10, 14, 14, 10, 13, 16, 12], freeze=False)
hives = [("Hive 1", "Home garden", "National", "Blue", y - 1, "Swarm"), ("Hive 2", "Home garden", "National", "White", y - 2 if y % 5 else y - 1, "Nuc"), ("Hive 3", "Allotment", "Langstroth", "Yellow", y - 3, "Split"), ("Hive 4", "Allotment", "WBC", "Unmarked", y, "Swarm")]
for i, h in enumerate(hives):
    for x, v in zip("ABCDEF", h): hv[f"{x}{4 + i}"] = v
    hv[f"K{4 + i}"] = "Active"
for rr in range(4, 61):
    hv[f"G{rr}"] = f'=IF(OR(A{rr}="",COUNTIFS(Inspections!$B$4:$B$5000,A{rr})=0),"",_xlfn.MAXIFS(Inspections!$A$4:$A$5000,Inspections!$B$4:$B$5000,A{rr}))'; hv[f"G{rr}"].number_format = "dd mmm yy"
    hv[f"H{rr}"] = f'=IF(G{rr}="","",TODAY()-G{rr})'
    hv[f"I{rr}"] = f'=IF(A{rr}="","",IFERROR(AVERAGEIFS(Mites!$D$4:$D$2000,Mites!$B$4:$B$2000,A{rr},Mites!$A$4:$A$2000,_xlfn.MAXIFS(Mites!$A$4:$A$2000,Mites!$B$4:$B$2000,A{rr})),""))'
    hv[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Harvest!$C$4:$C$2000,Harvest!$B$4:$B$2000,A{rr},Harvest!$A$4:$A$2000,">="&DATE(YEAR(TODAY()),1,1)))'; hv[f"J{rr}"].number_format = "0.0"
dv(hv, '"Active,Weak,Queenless,Combined,Lost,Sold"', "K4:K60")
hv.conditional_formatting.add("I4:I60", FormulaRule(formula=['AND(ISNUMBER(I4),I4>=Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFC9C9")))
hv.conditional_formatting.add("H4:H60", FormulaRule(formula=['AND(ISNUMBER(H4),H4>14,MONTH(TODAY())>=4,MONTH(TODAY())<=9)'], font=Font(bold=True, color="C0392B")))
ins = wb.create_sheet("Inspections", 0); title(ins, "Inspections", "One row per hive per visit. Quick ticks keep it fast in a veil and gloves.")
header(ins, ["Date", "Hive", "Queen seen", "Eggs", "Brood frames", "Stores frames", "Queen cells", "Temper", "Space needed", "Fed", "Weather", "Notes"], [12, 10, 10, 8, 11, 11, 11, 10, 12, 10, 12, 30])
r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    active = d.month in (4, 5, 6, 7, 8, 9)
    if not ((active and d.weekday() == 5 and (d0 // 7) % 1 == 0) or (not active and d.day == 15 and d.month in (3, 10))): continue
    for h in hives:
        if h[0] == "Hive 4" and d.month < 5: continue
        ins[f"A{r}"] = d; ins[f"B{r}"] = h[0]; ins[f"C{r}"] = random.choices(["Yes", "No"], [2, 3])[0]; ins[f"D{r}"] = "Yes" if active and random.random() < 0.9 else "No"
        peak = d.month in (5, 6, 7)
        ins[f"E{r}"] = random.randint(5, 9) if peak else random.randint(2, 5); ins[f"F{r}"] = random.randint(2, 6); ins[f"G{r}"] = random.choices([0, 0, 0, 0, 2, 5], k=1)[0] if peak else 0
        ins[f"H{r}"] = random.choices(["Calm", "Calm", "Busy", "Defensive"])[0]; ins[f"I{r}"] = "Add super" if peak and random.random() < 0.25 else ""
        ins[f"J{r}"] = "Syrup 2:1" if d.month in (9, 10) else ""; ins[f"K{r}"] = random.choice(["Sunny 20°C", "Warm, light wind", "Cloudy 17°C", "Sunny 24°C"])
        ins[f"L{r}"] = "Swarm cells removed" if ins[f"G{r}"].value else ""
        r += 1
dv(ins, "=Hives!$A$4:$A$60", "B4:B5000"); dv(ins, '"Yes,No"', "C4:D5000"); dv(ins, '"Calm,Busy,Defensive,Aggressive"', "H4:H5000"); dv(ins, '"Add super,Add brood box,Remove super,None"', "I4:I5000")
for rr in range(4, 5001): ins[f"A{rr}"].number_format = "ddd dd mmm yy"
ins.conditional_formatting.add("G4:G5000", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFD8A8")))
ins.conditional_formatting.add("H4:H5000", FormulaRule(formula=['OR($H4="Defensive",$H4="Aggressive")'], font=Font(bold=True, color="C0392B")))
ins.freeze_panes = "C4"
mt = wb.create_sheet("Mites", 2); title(mt, "Varroa counts", "Sugar roll or alcohol wash on ~300 bees, or a board count. Over your threshold turns red.")
header(mt, ["Date", "Hive", "Method", "Mites per 100 bees", "Treatment", "Treatment end", "Notes"], [12, 10, 14, 16, 18, 13, 26], freeze=False)
r = 4
for mo in (4, 6, 8, 10):
    d = dt.date(y if dt.date(y, mo, 10) <= today else y - 1, mo, 10)
    for h in hives:
        if h[0] == "Hive 4" and mo < 6: continue
        v = round(random.uniform(0.3, 1.5) * (1 + (mo - 4) / 4), 1); mt[f"A{r}"] = d; mt[f"B{r}"] = h[0]; mt[f"C{r}"] = "Sugar roll"; mt[f"D{r}"] = v
        if v >= 3: mt[f"E{r}"] = "Oxalic / formic"; mt[f"F{r}"] = d + dt.timedelta(days=21)
        r += 1
dv(mt, "=Hives!$A$4:$A$60", "B4:B2000"); dv(mt, '"Sugar roll,Alcohol wash,Board count"', "C4:C2000")
for rr in range(4, 2001): mt[f"A{rr}"].number_format = "dd mmm yy"; mt[f"F{rr}"].number_format = "dd mmm yy"; mt[f"D{rr}"].number_format = "0.0"
mt.conditional_formatting.add("D4:D2000", FormulaRule(formula=['AND(ISNUMBER(D4),D4>=Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFC9C9")))
hs = wb.create_sheet("Harvest", 3); title(hs, "Honey harvest", "Weigh what you extract. Jars and value fill in from Settings.")
header(hs, ["Date", "Hive", "Honey (kg)", "Type", "Jars", "Value", "Notes"], [12, 10, 11, 14, 8, 10, 24], freeze=False)
r = 4
for mo, typ in ((6, "Spring"), (8, "Summer")):
    d = dt.date(y if dt.date(y, mo, 20) <= today else y - 1, mo, 20)
    for h in hives[:3] + ([hives[3]] if mo == 8 else []):
        hs[f"A{r}"] = d; hs[f"B{r}"] = h[0]; hs[f"C{r}"] = round(random.uniform(6, 18) if h[0] != "Hive 4" else random.uniform(2, 6), 1); hs[f"D{r}"] = typ; r += 1
dv(hs, "=Hives!$A$4:$A$60", "B4:B2000"); dv(hs, '"Spring,Summer,Heather,Comb,Other"', "D4:D2000")
for rr in range(4, 2001):
    hs[f"A{rr}"].number_format = "dd mmm yy"; hs[f"C{rr}"].number_format = "0.0"
    hs[f"E{rr}"] = f'=IF(C{rr}="","",ROUNDDOWN(C{rr}/Settings!$B$5,0))'; hs[f"F{rr}"] = f'=IF(E{rr}="","",E{rr}*Settings!$B$6)'; hs[f"F{rr}"].number_format = M
st = wb.create_sheet("Settings"); title(st, "Settings", "Your thresholds and jar prices.")
inputs(st, [("Mite threshold (per 100 bees)", 3, "0.0"), ("Jar size (kg)", 0.34, "0.00"), ("Price per jar", 7, M)], start=4)
db = wb.create_sheet("Dashboard", 0); title(db, "Apiary Dashboard", "Pick a year.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFF3BF"); db["A3"].font = Font(bold=True)
YH = 'Harvest!$A$4:$A$2000,">="&DATE($B$3,1,1),Harvest!$A$4:$A$2000,"<"&DATE($B$3+1,1,1)'; YI = 'Inspections!$A$4:$A$5000,">="&DATE($B$3,1,1),Inspections!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Active colonies", '=COUNTIFS(Hives!K4:K60,"Active")+COUNTIFS(Hives!K4:K60,"Weak")', "0"), ("Honey harvested (kg)", f"=SUMIFS(Harvest!$C$4:$C$2000,{YH})", "0.0"), ("Jars", f"=SUMIFS(Harvest!$E$4:$E$2000,{YH})", "0"),
          ("Honey value", f"=SUMIFS(Harvest!$F$4:$F$2000,{YH})", M), ("Kg per colony", "=IFERROR(B6/B5,0)", "0.0"), ("Inspections", f"=COUNTIFS({YI})", "0"),
          ("Visits with queen cells", f'=COUNTIFS({YI},Inspections!$G$4:$G$5000,">0")', "0"), ("Hives over mite threshold", '=COUNTIFS(Hives!I4:I60,">="&Settings!B4)', "0"),
          ("Not checked in 14+ days (Apr-Sep)", '=IF(AND(MONTH(TODAY())>=4,MONTH(TODAY())<=9),COUNTIFS(Hives!H4:H60,">14"),0)', "0"), ("Highest mite count this year", f'=_xlfn.MAXIFS(Mites!$D$4:$D$2000,Mites!$A$4:$A$2000,">="&DATE($B$3,1,1),Mites!$A$4:$A$2000,"<"&DATE($B$3+1,1,1))', "0.0"),
          ("Best hive (honey)", '=IFERROR(INDEX(Hives!A4:A60,MATCH(MAX(Hives!J4:J60),Hives!J4:J60,0)),"")', "@")], start=5, wa=30, wb_=16)
db["B6"].font = Font(bold=True, size=13, color=C)
months_table(db, 18, [("Inspections", "0", "COUNTIFS(Inspections!$A$4:$A$5000,\">=\"&{m1},Inspections!$A$4:$A$5000,\"<\"&{m2})"), ("Honey (kg)", "0.0", "SUMIFS(Harvest!$C$4:$C$2000,Harvest!$A$4:$A$2000,\">=\"&{m1},Harvest!$A$4:$A$2000,\"<\"&{m2})"),
                      ("Avg brood frames", "0.0", "IFERROR(AVERAGEIFS(Inspections!$E$4:$E$5000,Inspections!$A$4:$A$5000,\">=\"&{m1},Inspections!$A$4:$A$5000,\"<\"&{m2}),\"\")")])
bc = BarChart(); bc.title = "Honey by hive this year (kg)"; bc.height = 7; bc.width = 14
bc.add_data(Reference(hv, min_col=10, min_row=3, max_row=7), titles_from_data=True); bc.set_categories(Reference(hv, min_col=1, min_row=4, max_row=7)); db.add_chart(bc, "E3")
lc = LineChart(); lc.title = "Average brood frames by month"; lc.height = 7; lc.width = 14
lc.add_data(Reference(db, min_col=4, min_row=18, max_row=30), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(lc, "E18")
howto(wb, C, ["1. Hives: each colony, apiary, hive type, queen marking colour and year, and status. Last inspection, days since (red after 14), latest mite count and honey fill in.",
              "2. Inspections: one row per hive per visit: queen seen, eggs, brood and stores frames, queen cells (orange), temper, space needed, feeding and weather.",
              "3. Mites: sugar roll, alcohol wash or board counts. Anything at or over your threshold turns red; note the treatment and its end date.",
              "4. Harvest: kilos extracted per hive. Jars and value fill in from Settings (jar size and price).",
              "5. Dashboard: colonies, honey, jars and value, kg per colony, inspections, swarm signs, mite alerts, overdue checks and best hive, with charts. Delete the sample data first."])
wb.save(OUT / "Beekeeping-Hive-Log.xlsx")

# 4. Solar panel savings tracker
C = "F08C00"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "System & prices", "Your system and tariff. Change prices when your tariff changes; past months keep the price you typed on them.")
inputs(st, [("System size (kWp)", 4.2, "0.0"), ("Installed on", dt.date(y - 2, 4, 1), "dd mmm yyyy"), ("Total cost (panels, battery, fitting)", 7800, M), ("Grid import price per kWh", 0.28, "0.000"),
            ("Export payment per kWh", 0.12, "0.000"), ("Expected yield (kWh per kWp per year)", 950, "#,##0"), ("CO2 saved per kWh (kg)", 0.2, "0.00")], start=4, color="FFF3BF")
st.column_dimensions["A"].width = 38; st.column_dimensions["B"].width = 14
st["D3"] = "Month"; st["E3"] = "Share of yearly yield"
for c in ("D3", "E3"): st[c].font = Font(bold=True)
shares = [0.03, 0.05, 0.08, 0.11, 0.13, 0.13, 0.13, 0.11, 0.09, 0.06, 0.04, 0.04]
for i, (m, s_) in enumerate(zip(MONTHS, shares)): st[f"D{4 + i}"] = m; st[f"E{4 + i}"] = s_; st[f"E{4 + i}"].number_format = "0%"; st[f"E{4 + i}"].fill = PatternFill("solid", fgColor="FFF3BF")
st["D16"] = "Total"; st["E16"] = "=SUM(E4:E15)"; st["E16"].number_format = "0%"; st.column_dimensions["D"].width = 8; st.column_dimensions["E"].width = 20
mo = wb.create_sheet("Monthly", 0); title(mo, "Monthly readings", "Read your generation meter and smart meter on the 1st. Savings and payback fill in.")
header(mo, ["Month", "Generated (kWh)", "Exported (kWh)", "Imported (kWh)", "Import price", "Export price", "Used from panels", "Self-use %", "Bill saving", "Export income", "Total benefit", "Running total", "Expected (kWh)", "vs expected"], [11, 13, 12, 12, 10, 10, 13, 10, 11, 12, 12, 13, 12, 11])
inst = dt.date(y - 2, 4, 1); d = inst; r = 4
last = dt.date(today.year, today.month, 1)
while d < last:
    sh = shares[d.month - 1]; gen = round(4.2 * 950 * sh * random.uniform(0.82, 1.15)); exp_ = round(gen * random.uniform(0.35, 0.55)); imp = round(random.uniform(180, 260) * (1.5 if d.month in (11, 12, 1, 2) else 1) - gen * 0.25)
    mo[f"A{r}"] = d; mo[f"B{r}"] = gen; mo[f"C{r}"] = exp_; mo[f"D{r}"] = max(imp, 40); mo[f"E{r}"] = 0.24 if d.year < y - 1 else (0.26 if d.year == y - 1 else 0.28); mo[f"F{r}"] = 0.12 if d.year >= y - 1 else 0.15
    d = dt.date(d.year + (d.month == 12), d.month % 12 + 1, 1); r += 1
for rr in range(4, 244):
    mo[f"A{rr}"].number_format = "mmm yyyy"
    for x in "EF": mo[f"{x}{rr}"].number_format = "0.000"
    mo[f"G{rr}"] = f'=IF(B{rr}="","",MAX(B{rr}-N(C{rr}),0))'; mo[f"H{rr}"] = f'=IF(OR(B{rr}="",N(B{rr})=0),"",G{rr}/B{rr})'; mo[f"H{rr}"].number_format = "0%"
    mo[f"I{rr}"] = f'=IF(B{rr}="","",G{rr}*IF(E{rr}="",Settings!$B$7,E{rr}))'; mo[f"J{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IF(F{rr}="",Settings!$B$8,F{rr}))'
    mo[f"K{rr}"] = f'=IF(B{rr}="","",I{rr}+J{rr})'; mo[f"L{rr}"] = f'=IF(B{rr}="","",SUM($K$4:K{rr}))'
    mo[f"M{rr}"] = f'=IF(A{rr}="","",ROUND(Settings!$B$4*Settings!$B$9*INDEX(Settings!$E$4:$E$15,MONTH(A{rr})),0))'; mo[f"N{rr}"] = f'=IF(OR(B{rr}="",N(M{rr})=0),"",B{rr}/M{rr}-1)'; mo[f"N{rr}"].number_format = "+0%;-0%;0%"
    for x in "IJKL": mo[f"{x}{rr}"].number_format = M
    for x in "BCDGM": mo[f"{x}{rr}"].number_format = "#,##0"
mo.conditional_formatting.add("N4:N243", CellIsRule(operator="lessThan", formula=["-0.15"], fill=PatternFill("solid", fgColor="FFC9C9")))
mo.conditional_formatting.add("N4:N243", CellIsRule(operator="greaterThan", formula=["0.05"], fill=PatternFill("solid", fgColor="D3F9D8")))
mo.conditional_formatting.add("H4:H243", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFC078"))
mo.freeze_panes = "B4"
mn = wb.create_sheet("Maintenance", 2); title(mn, "Maintenance & costs", "Cleaning, inverter swaps, repairs. These come off your savings in the payback figure.")
header(mn, ["Date", "What", "Cost", "Notes"], [12, 28, 10, 30], freeze=False)
for i, (a, b, dd) in enumerate([("Panel clean", 80, 400), ("Bird guard mesh", 150, 300), ("Panel clean", 80, 40)]): mn[f"A{4 + i}"] = today - dt.timedelta(days=dd); mn[f"B{4 + i}"] = a; mn[f"C{4 + i}"] = b
for rr in range(4, 501): mn[f"A{rr}"].number_format = "dd mmm yy"; mn[f"C{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Solar Dashboard", "Pick a year for the yearly figures. Payback uses everything since installation.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFF3BF"); db["A3"].font = Font(bold=True)
YM = 'Monthly!$A$4:$A$243,">="&DATE($B$3,1,1),Monthly!$A$4:$A$243,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Generated this year (kWh)", f"=SUMIFS(Monthly!$B$4:$B$243,{YM})", "#,##0"), ("Expected so far (kWh)", f'=SUMIFS(Monthly!$M$4:$M$243,{YM},Monthly!$B$4:$B$243,"<>")', "#,##0"), ("vs expected", "=IFERROR(B5/B6-1,0)", "+0%;-0%;0%"),
          ("Self-use this year", f"=IFERROR(SUMIFS(Monthly!$G$4:$G$243,{YM})/B5,0)", "0%"), ("Benefit this year", f"=SUMIFS(Monthly!$K$4:$K$243,{YM})", M),
          ("Total benefit since install", "=SUM(Monthly!K4:K243)", M), ("Maintenance costs", "=SUM(Maintenance!C4:C500)", M), ("Net benefit", "=B10-B11", M),
          ("Payback progress", "=IFERROR(B12/Settings!B6,0)", "0%"), ("Months recorded", '=COUNT(Monthly!B4:B243)', "0"),
          ("Average benefit per month (last 12)", '=IFERROR(SUMIFS(Monthly!K4:K243,Monthly!A4:A243,">="&EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),-12))/MIN(12,B14),0)', M),
          ("Estimated payback date", '=IFERROR(EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),ROUNDUP((Settings!B6-B12)/B15,0)),"")', "mmm yyyy"),
          ("Years to pay back (from install)", '=IFERROR(DATEDIF(Settings!B5,B16,"m")/12,"")', "0.0"), ("CO2 saved since install (kg)", "=SUM(Monthly!B4:B243)*Settings!B10", "#,##0")], start=5, wa=34, wb_=16)
db["B13"].font = Font(bold=True, size=13, color=C)
db.conditional_formatting.add("B13", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFA94D"))
months_table(db, 21, [("Generated", "#,##0", "SUMIFS(Monthly!$B$4:$B$243,Monthly!$A$4:$A$243,\">=\"&{m1},Monthly!$A$4:$A$243,\"<\"&{m2})"), ("Expected", "#,##0", "0"), ("Benefit", M, "SUMIFS(Monthly!$K$4:$K$243,Monthly!$A$4:$A$243,\">=\"&{m1},Monthly!$A$4:$A$243,\"<\"&{m2})")])
for i in range(12): db[f"C{22 + i}"] = f"=ROUND(Settings!$B$4*Settings!$B$9*Settings!$E${4 + i},0)"
bc = BarChart(); bc.title = "Generated vs expected (kWh)"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=21, max_row=33), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=22, max_row=33)); db.add_chart(bc, "E3")
lc = LineChart(); lc.title = "Running total benefit"; lc.height = 7; lc.width = 17
lc.add_data(Reference(mo, min_col=12, min_row=3, max_row=r - 1), titles_from_data=True); lc.set_categories(Reference(mo, min_col=1, min_row=4, max_row=r - 1)); db.add_chart(lc, "E18")
howto(wb, C, ["1. Settings: system size, install date, total cost, import and export prices, expected yield per kWp and the CO2 factor. The monthly shares spread the yearly yield across the seasons.",
              "2. Monthly: on the 1st, type last month's generated, exported and imported kWh. Type that month's prices (or leave blank to use Settings). Self-use, bill saving, export income and running total fill in. Red means 15%+ under expected, so check for shading, dirt or an inverter fault.",
              "3. Maintenance: cleaning and repairs, which come off your net benefit.",
              "4. Dashboard: this year's generation vs expected, self-use, benefit, payback progress, an estimated payback date and CO2 saved, with charts.",
              "5. Delete the sample months first and start from your install month."])
wb.save(OUT / "Solar-Panel-Savings-Tracker.xlsx")

# 5. Swimming training log
C = "0C8599"; title, header = kit(C); wb = Workbook(); ss = wb.active; ss.title = "Swims"
title(ss, "Swims", "One row per session. Pace per 100 m fills in. Type time as minutes (e.g. 42).")
header(ss, ["Date", "Where", "Distance (m)", "Time (min)", "Main stroke", "Main set", "Effort (1-10)", "Pace /100m", "Week starting", "Notes"], [12, 14, 12, 10, 13, 30, 11, 11, 13, 24])
sets = ["10 x 100 free on 2:00", "Easy technique: drills + pull", "5 x 200 build", "Pyramid 50-100-200-100-50", "Kick set + 400 steady", "20 x 50 sprint", "Continuous swim", "IM set 4 x 100", "Open water loop"]
r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() not in (0, 2, 5) or random.random() < 0.15: continue
    ow = d.month in (6, 7, 8) and d.weekday() == 5
    dist = (random.choice([1500, 2000, 2500, 3000]) if ow else random.choice([1600, 2000, 2200, 2500, 2800])) + (330 - d0) * 2
    pace = random.uniform(1.85, 2.15) - (330 - d0) * 0.0006 + (0.15 if ow else 0)
    ss[f"A{r}"] = d; ss[f"B{r}"] = "Open water" if ow else random.choice(["Pool 25 m", "Pool 25 m", "Pool 50 m"]); ss[f"C{r}"] = int(round(dist, -2)); ss[f"D{r}"] = round(dist / 100 * pace)
    ss[f"E{r}"] = "Freestyle" if ow or random.random() < 0.75 else random.choice(["Breaststroke", "Backstroke", "Mixed / IM"]); ss[f"F{r}"] = "Open water loop" if ow else random.choice(sets[:-1]); ss[f"G{r}"] = random.randint(4, 8); r += 1
dv(ss, '"Pool 25 m,Pool 50 m,Open water,Endless pool"', "B4:B5000"); dv(ss, '"Freestyle,Breaststroke,Backstroke,Butterfly,Mixed / IM,Kick only"', "E4:E5000")
for rr in range(4, 5001):
    ss[f"A{rr}"].number_format = "ddd dd mmm yy"; ss[f"C{rr}"].number_format = "#,##0"
    ss[f"H{rr}"] = f'=IF(OR(N(C{rr})=0,N(D{rr})=0),"",D{rr}/(C{rr}/100)/1440)'; ss[f"H{rr}"].number_format = "m:ss"
    ss[f"I{rr}"] = f'=IF(A{rr}="","",A{rr}-WEEKDAY(A{rr},2)+1)'; ss[f"I{rr}"].number_format = "dd mmm yy"
ss.conditional_formatting.add("C4:C5000", DataBarRule(start_type="num", start_value=0, end_type="max", color="66D9E8"))
ss.conditional_formatting.add("G4:G5000", ColorScaleRule(start_type="num", start_value=1, start_color="D3F9D8", end_type="num", end_value=10, end_color="FFC9C9"))
ss.freeze_panes = "B4"
gl = wb.create_sheet("Goals", 1); title(gl, "Goals", "Your targets for the year.")
inputs(gl, [("Yearly distance goal (km)", 320, "#,##0"), ("Swims per week goal", 3, "0"), ("Target event", "Lake 3 km swim", None), ("Event date", dt.date(y + 1, 7, 12), "dd mmm yyyy"), ("Target event pace /100m", 2.0 / 1440 * 60 / 60, "m:ss")], start=4, color="C5F6FA")
gl["B8"] = "=TIME(0,1,55)"; gl["B8"].number_format = "m:ss"; gl.column_dimensions["A"].width = 30; gl.column_dimensions["B"].width = 18
pb = wb.create_sheet("PBs", 2); title(pb, "Personal bests", "Type times as m:ss (e.g. 1:32). Best of all tries shows; the date of the best fills in.")
header(pb, ["Event", "Best time", "Date of best", "Try 1", "Date 1", "Try 2", "Date 2", "Try 3", "Date 3", "Try 4", "Date 4"], [18, 11, 12, 9, 11, 9, 11, 9, 11, 9, 11], freeze=False)
evs = [("50 m freestyle", (0, 41), (0, 39)), ("100 m freestyle", (1, 35), (1, 31)), ("200 m freestyle", (3, 28), (3, 19)), ("400 m freestyle", (7, 20), (7, 2)), ("1500 m freestyle", (29, 50), (28, 40)), ("100 m breaststroke", (2, 2), (1, 58)), ("100 m backstroke", (1, 55), (1, 51)), ("100 m IM", (1, 58), None)]
for i, (e, a, b) in enumerate(evs):
    rr = 4 + i; pb[f"A{rr}"] = e; pb[f"D{rr}"] = dt.time(0, a[0], a[1]); pb[f"E{rr}"] = today - dt.timedelta(days=250 - i * 5)
    if b: pb[f"F{rr}"] = dt.time(0, b[0], b[1]); pb[f"G{rr}"] = today - dt.timedelta(days=60 - i * 3)
for rr in range(4, 41):
    for x in "DFHJ": pb[f"{x}{rr}"].number_format = "m:ss"
    for x in "CEGIK": pb[f"{x}{rr}"].number_format = "dd mmm yy"
    pb[f"B{rr}"] = f'=IF(COUNT(D{rr},F{rr},H{rr},J{rr})=0,"",MIN(D{rr},F{rr},H{rr},J{rr}))'; pb[f"B{rr}"].number_format = "m:ss"; pb[f"B{rr}"].font = Font(bold=True, color=C)
    pb[f"C{rr}"] = f'=IF(B{rr}="","",IF(D{rr}=B{rr},E{rr},IF(F{rr}=B{rr},G{rr},IF(H{rr}=B{rr},I{rr},K{rr}))))'
db = wb.create_sheet("Dashboard", 0); title(db, "Swim Dashboard", "Pick a year.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="C5F6FA"); db["A3"].font = Font(bold=True)
YS = 'Swims!$A$4:$A$5000,">="&DATE($B$3,1,1),Swims!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Swims", f"=COUNTIFS({YS})", "0"), ("Distance (km)", f"=SUMIFS(Swims!$C$4:$C$5000,{YS})/1000", "#,##0.0"), ("Goal progress", "=IFERROR(B6/Goals!B4,0)", "0%"),
          ("On pace for goal?", '=IF($B$3<>YEAR(TODAY()),"",IF(B6>=Goals!B4*(TODAY()-DATE($B$3,1,1)+1)/365,"Yes, ahead","Behind by "&TEXT(Goals!B4*(TODAY()-DATE($B$3,1,1)+1)/365-B6,"0.0")&" km"))', "@"),
          ("Hours in the water", f"=SUMIFS(Swims!$D$4:$D$5000,{YS})/60", "#,##0.0"), ("Average pace /100m", f"=IFERROR(SUMIFS(Swims!$D$4:$D$5000,{YS})/(B6*10)/1440,0)", "m:ss"),
          ("Longest swim (m)", f"=_xlfn.MAXIFS(Swims!$C$4:$C$5000,{YS})", "#,##0"), ("Open water (km)", f'=SUMIFS(Swims!$C$4:$C$5000,{YS},Swims!$B$4:$B$5000,"Open water")/1000', "#,##0.0"),
          ("Swims per week (avg)", '=IFERROR(B5/((MIN(TODAY(),DATE($B$3,12,31))-DATE($B$3,1,1)+1)/7),0)', "0.0"), ("Swims in last 7 days", '=COUNTIFS(Swims!A4:A5000,">"&TODAY()-7,Swims!A4:A5000,"<="&TODAY())', "0"),
          ("Pace last 30 days /100m", '=IFERROR(SUMIFS(Swims!D4:D5000,Swims!A4:A5000,">"&TODAY()-30)/(SUMIFS(Swims!C4:C5000,Swims!A4:A5000,">"&TODAY()-30)/100)/1440,"")', "m:ss"),
          ("Target event pace", "=Goals!B8", "m:ss"), ("Days to event", '=IFERROR(MAX(Goals!B7-TODAY(),0),"")', "0")], start=5, wa=30, wb_=20)
db["B6"].font = Font(bold=True, size=13, color=C)
months_table(db, 20, [("Km", "#,##0.0", "SUMIFS(Swims!$C$4:$C$5000,Swims!$A$4:$A$5000,\">=\"&{m1},Swims!$A$4:$A$5000,\"<\"&{m2})/1000"), ("Swims", "0", "COUNTIFS(Swims!$A$4:$A$5000,\">=\"&{m1},Swims!$A$4:$A$5000,\"<\"&{m2})"),
                      ("Pace /100m", "m:ss", "IFERROR(SUMIFS(Swims!$D$4:$D$5000,Swims!$A$4:$A$5000,\">=\"&{m1},Swims!$A$4:$A$5000,\"<\"&{m2})/(B{r}*10)/1440,\"\")")])
bc = BarChart(); bc.title = "Kilometres by month"; bc.height = 7; bc.width = 17
bc.add_data(Reference(db, min_col=2, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32)); db.add_chart(bc, "E3")
howto(wb, C, ["1. Swims: date, pool or open water, distance in metres, time in minutes, main stroke, the main set and how hard it felt. Pace per 100 m and the week fill in.",
              "2. Goals: yearly kilometres, swims per week, your target event, its date and the pace you're aiming for.",
              "3. PBs: type up to four tries per event as m:ss. The best time and its date fill in.",
              "4. Dashboard: swims, kilometres, goal progress and whether you're on pace, hours, average pace, longest swim, open water, weekly average, recent pace vs target and days to your event, with a monthly chart.",
              "5. Delete the sample swims first."])
wb.save(OUT / "Swimming-Training-Log.xlsx")
print("built 5")
