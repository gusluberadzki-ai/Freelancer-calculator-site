"""Round 42 spreadsheet products into products/. Run: python3 make_batch37.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(42); import math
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

# 1. Sales lead & pipeline tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); ld = wb.active; ld.title = "Leads"
title(ld, "Leads & deals", "One row per lead. Weighted value, days open and follow-up warnings work themselves out.")
header(ld, ["Date added", "Company / person", "Contact", "Source", "What they need", "Deal value", "Stage", "Chance of winning", "Weighted value", "Next follow-up", "Follow-up status", "Date closed", "Days open", "Lost reason", "Notes"], [11, 20, 16, 12, 24, 10, 13, 9, 10, 11, 12, 11, 8, 14, 22])
STAGES = [("New lead", 0.1), ("Contacted", 0.2), ("Meeting booked", 0.4), ("Proposal sent", 0.6), ("Negotiating", 0.8), ("Won", 1), ("Lost", 0)]
SRC = ["Website", "Referral", "LinkedIn", "Email campaign", "Event", "Cold outreach", "Repeat client"]
CO = ["Harbor Dental", "Peak Fitness", "Lumen Studio", "Greenleaf Café", "Atlas Logistics", "Nova Interiors", "Brightway School", "Kessler & Co", "Bloom Florists", "Orbit Apps", "Maple Vets", "Summit Legal", "Riverside Hotel", "Blue Fin Sushi", "Crafty Kids Club", "Northwind Builders", "Pixel Print", "Sunrise Yoga", "Oak & Iron Gym", "Willow Spa", "Fresh Basket", "Tidewater Marine"]
NM = ["Ana", "Ben", "Chloé", "Dev", "Elif", "Finn", "Grace", "Hugo", "Isla", "Jonas", "Kai", "Lena"]
for i, co in enumerate(CO):
    r_ = 4 + i; d0 = today - dt.timedelta(days=random.randint(2, 200)); st_ = random.choice([s for s, _ in STAGES] + ["Won", "Won", "Lost", "Proposal sent"])
    for c_, x in zip("ABCDEFG", [d0, co, f"{random.choice(NM)} ({co.split()[0].lower()}@example.com)", random.choice(SRC), random.choice(["Website redesign", "Monthly retainer", "Logo and branding", "Social media package", "SEO audit", "Online booking system", "Photo shoot"]), random.choice([800, 1200, 1500, 2400, 3500, 5000, 900, 6000]), st_]): ld[f"{c_}{r_}"] = x
    if st_ in ("Won", "Lost"): ld[f"L{r_}"] = min(today, d0 + dt.timedelta(days=random.randint(7, 60)))
    else: ld[f"J{r_}"] = today + dt.timedelta(days=random.randint(-6, 14))
    if st_ == "Lost": ld[f"N{r_}"] = random.choice(["Price", "Went with competitor", "No budget", "No reply"])
stg = wb.create_sheet("Stages"); title(stg, "Stages", "Change the chance of winning for each stage to match your own experience.")
header(stg, ["Stage", "Chance of winning"], [20, 14])
for i, (s, p) in enumerate(STAGES):
    stg[f"A{4 + i}"] = s; stg[f"B{4 + i}"] = p; stg[f"B{4 + i}"].number_format = "0%"; stg[f"B{4 + i}"].fill = BLUE
for r_ in range(4, 504):
    for x in "AJL": ld[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "FI": ld[f"{x}{r_}"].number_format = M
    for x in "ABCDEFGJLNO": ld[f"{x}{r_}"].fill = BLUE
    ld[f"H{r_}"] = f'=IF(G{r_}="","",IFERROR(VLOOKUP(G{r_},Stages!$A$4:$B$10,2,FALSE),""))'; ld[f"H{r_}"].number_format = "0%"
    ld[f"I{r_}"] = f'=IF(OR(F{r_}="",H{r_}=""),"",F{r_}*H{r_})'
    ld[f"K{r_}"] = f'=IF(OR(A{r_}="",G{r_}="Won",G{r_}="Lost"),"",IF(J{r_}="","No follow-up set",IF(J{r_}<TODAY(),"Overdue",IF(J{r_}=TODAY(),"Today",IF(J{r_}-TODAY()<=3,"This week","Planned")))))'
    ld[f"M{r_}"] = f'=IF(A{r_}="","",IF(L{r_}="",TODAY(),L{r_})-A{r_})'
dv(ld, "=Stages!$A$4:$A$10", "G4:G503"); dv(ld, '"' + ",".join(SRC + ["Other"]) + '"', "D4:D503"); dv(ld, '"Price,Went with competitor,No budget,No reply,Timing,Not a fit,Other"', "N4:N503")
ld.conditional_formatting.add("K4:K503", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
ld.conditional_formatting.add("K4:K503", CellIsRule(operator="equal", formula=['"Today"'], fill=PatternFill("solid", fgColor="FFE066")))
ld.conditional_formatting.add("G4:G503", CellIsRule(operator="equal", formula=['"Won"'], fill=PatternFill("solid", fgColor="D3F9D8")))
ld.freeze_panes = "C4"
L_ = "Leads!"; LG = f"{L_}$G$4:$G$503"; LF = f"{L_}$F$4:$F$503"; LL = f"{L_}$L$4:$L$503"; LA = f"{L_}$A$4:$A$503"
db = wb.create_sheet("Dashboard", 0); title(db, "Sales Pipeline Dashboard", "What's in the pipeline, what's won and who to chase today.")
OPEN = f'{LG},"<>Won",{LG},"<>Lost",{LG},"<>"'
kpis(db, [("Open deals", f"=COUNTIFS({OPEN})", "0"), ("Open pipeline value", f"=SUMIFS({LF},{OPEN})", M), ("Weighted pipeline (likely value)", f"=SUM({L_}I4:I503)-SUMIFS({L_}I4:I503,{LG},\"Won\")", M),
          ("Follow-ups overdue", f'=COUNTIF({L_}K4:K503,"Overdue")', "0"), ("Follow-ups today", f'=COUNTIF({L_}K4:K503,"Today")', "0"), ("Won this year", f'=SUMIFS({LF},{LG},"Won",{LL},">="&DATE(YEAR(TODAY()),1,1))', M),
          ("Deals won (all time)", f'=COUNTIF({LG},"Won")', "0"), ("Deals lost (all time)", f'=COUNTIF({LG},"Lost")', "0"), ("Win rate", "=IFERROR(B10/(B10+B11),0)", "0%"),
          ("Average won deal", f'=IFERROR(AVERAGEIFS({LF},{LG},"Won"),0)', M), ("Average days to close (won)", f'=IFERROR(AVERAGEIFS({L_}M4:M503,{LG},"Won"),"")', "0")], start=4, wa=32, wb_=16)
db.conditional_formatting.add("B7", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Stage", "Deals", "Value"], [32, 9, 13], row=17, freeze=False)
for i, (s, _) in enumerate(STAGES):
    r_ = 18 + i; db[f"A{r_}"] = s; db[f"B{r_}"] = f"=COUNTIF({LG},A{r_})"; db[f"C{r_}"] = f"=SUMIFS({LF},{LG},A{r_})"; db[f"C{r_}"].number_format = M
db["E17"] = "Source"; db["F17"] = "Leads"; db["G17"] = "Won"; db["H17"] = "Won value"
for x in "EFGH": db[f"{x}17"].font = Font(bold=True)
for i, s in enumerate(SRC + ["Other"]):
    r_ = 18 + i; db[f"E{r_}"] = s; db[f"F{r_}"] = f"=COUNTIF({L_}$D$4:$D$503,E{r_})"; db[f"G{r_}"] = f'=COUNTIFS({L_}$D$4:$D$503,E{r_},{LG},"Won")'; db[f"H{r_}"] = f'=SUMIFS({LF},{L_}$D$4:$D$503,E{r_},{LG},"Won")'; db[f"H{r_}"].number_format = M
db.column_dimensions["E"].width = 16; db.column_dimensions["H"].width = 12
months_table(db, 28, [("New leads", "0", f'COUNTIFS({LA},">="&{{m1}},{LA},"<"&{{m2}})'), ("Won value", M, f'SUMIFS({LF},{LG},"Won",{LL},">="&{{m1}},{LL},"<"&{{m2}})')], year_ref="YEAR(TODAY())")
bc = BarChart(); bc.title = "Pipeline by stage"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=17, max_row=22), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=18, max_row=22)); db.add_chart(bc, "J4")
mc = BarChart(); mc.title = "Won value by month"; mc.height = 7; mc.width = 15; mc.legend = None
mc.add_data(Reference(db, min_col=3, min_row=28, max_row=40), titles_from_data=True); mc.set_categories(Reference(db, min_col=1, min_row=29, max_row=40)); db.add_chart(mc, "J19")
howto(wb, C, ["1. Leads: add every enquiry or prospect with the date, who it is, how they found you, what they need and roughly what the deal is worth.",
              "2. Move each lead through the stages as things happen: New lead, Contacted, Meeting booked, Proposal sent, Negotiating, then Won or Lost. Add the date closed when it's won or lost, and a reason if lost.",
              "3. Set a next follow-up date on every open lead. Follow-up status turns red when it's overdue and yellow on the day, so nobody slips through the cracks. Sort by Next follow-up to plan your day.",
              "4. Stages: the chance of winning at each stage gives the weighted value, a realistic view of what your pipeline is likely to bring in. Adjust the percentages to your own history.",
              "5. Dashboard: open deals and value, weighted pipeline, follow-ups overdue and due today, won this year, win rate, average deal and days to close, tables by stage and by source, a monthly table and charts.",
              "6. The sample companies and emails are made up; delete them to start."])
wb.save(OUT / "Sales-Lead-Pipeline-Tracker.xlsx")

# 2. Caffeine intake tracker
C = "7F4F24"; title, header = kit(C); wb = Workbook(); dk = wb.active; dk.title = "Drinks"
title(dk, "My drinks", "Typical caffeine per serving. These are rough guides: check labels and change them to match what you drink.")
header(dk, ["Drink", "Serving", "Caffeine (mg)"], [24, 14, 12])
DR = [("Espresso", "single shot", 63), ("Double espresso", "double shot", 126), ("Filter coffee", "mug 300 ml", 140), ("Latte / cappuccino", "medium", 130), ("Instant coffee", "mug", 70), ("Decaf coffee", "mug", 4),
      ("Black tea", "mug", 47), ("Green tea", "mug", 28), ("Matcha latte", "medium", 70), ("Cola", "330 ml can", 34), ("Energy drink", "250 ml can", 80), ("Large energy drink", "500 ml can", 160), ("Dark chocolate", "50 g", 40), ("Pre-workout", "1 scoop", 200)]
for i, (n, s, mg) in enumerate(DR):
    for c_, x in zip("ABC", [n, s, mg]): dk[f"{c_}{4 + i}"] = x
for r_ in range(4, 54):
    for x in "ABC": dk[f"{x}{r_}"].fill = BLUE
lg = wb.create_sheet("Log"); title(lg, "Caffeine log", "Add a row for every caffeinated drink. Caffeine and the late-drink flag fill in.")
header(lg, ["Date", "Time", "Drink", "Servings", "Caffeine (mg)", "After cut-off?", "Notes"], [11, 8, 24, 8, 11, 10, 24])
rows = []
for d in range(45, -1, -1):
    dd = today - dt.timedelta(days=d)
    rows.append((dd, dt.time(7, random.choice([0, 15, 30, 45])), random.choice(["Filter coffee", "Latte / cappuccino", "Double espresso"]), 1))
    if random.random() < 0.7: rows.append((dd, dt.time(random.choice([10, 11]), random.choice([0, 30])), random.choice(["Black tea", "Espresso", "Latte / cappuccino", "Green tea"]), 1))
    if random.random() < 0.45: rows.append((dd, dt.time(random.choice([14, 15, 16, 17]), random.choice([0, 30])), random.choice(["Cola", "Espresso", "Energy drink", "Black tea", "Dark chocolate"]), 1))
    if dd.weekday() < 5 and random.random() < 0.15: rows.append((dd, dt.time(13, 0), "Large energy drink", 1))
    if random.random() < 0.08: rows.append((dd, dt.time(17, 30), "Pre-workout", 1))
for i, row in enumerate(rows):
    for c_, x in zip("ABCD", row): lg[f"{c_}{4 + i}"] = x
for r_ in range(4, 2004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"; lg[f"B{r_}"].number_format = "hh:mm"
    for x in "ABCDG": lg[f"{x}{r_}"].fill = BLUE
    lg[f"E{r_}"] = f'=IF(C{r_}="","",IFERROR(VLOOKUP(C{r_},Drinks!$A$4:$C$53,3,FALSE)*IF(D{r_}="",1,D{r_}),0))'
    lg[f"F{r_}"] = f'=IF(OR(C{r_}="",B{r_}=""),"",IF(B{r_}>=Settings!$B$5,"Late",""))'
dv(lg, "=Drinks!$A$4:$A$53", "C4:C2003")
lg.conditional_formatting.add("F4:F2003", CellIsRule(operator="equal", formula=['"Late"'], fill=PatternFill("solid", fgColor="FFE066")))
st = wb.create_sheet("Settings"); title(st, "Settings", "Your own daily limit and the time after which caffeine may affect your sleep.")
inputs(st, [("Daily limit (mg)", 400, "0"), ("Cut-off time", dt.time(14, 0), "hh:mm")], start=4); st.column_dimensions["A"].width = 30
st["A8"] = "400 mg a day is a commonly quoted upper limit for most healthy adults; less if you're pregnant, sensitive or advised by a doctor."; st["A8"].font = Font(italic=True, color="777777")
dy = wb.create_sheet("Daily totals"); title(dy, "Daily totals", "The last 60 days, one row per day.")
header(dy, ["Date", "Day", "Drinks", "Caffeine (mg)", "vs limit", "Late drinks", "Over limit?"], [12, 7, 8, 12, 9, 9, 10])
LA = "Log!$A$4:$A$2003"; LE = "Log!$E$4:$E$2003"
for i in range(60):
    r_ = 4 + i; dy[f"A{r_}"] = f"=TODAY()-{59 - i}"; dy[f"A{r_}"].number_format = "dd mmm yyyy"; dy[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    dy[f"C{r_}"] = f"=COUNTIF({LA},A{r_})"; dy[f"D{r_}"] = f"=SUMIFS({LE},{LA},A{r_})"; dy[f"E{r_}"] = f"=IFERROR(D{r_}/Settings!$B$4,0)"; dy[f"E{r_}"].number_format = "0%"
    dy[f"F{r_}"] = f'=COUNTIFS({LA},A{r_},Log!$F$4:$F$2003,"Late")'; dy[f"G{r_}"] = f'=IF(D{r_}>Settings!$B$4,"Over","")'
dy.conditional_formatting.add("G4:G63", CellIsRule(operator="equal", formula=['"Over"'], fill=PatternFill("solid", fgColor="FFC9C9")))
dy.conditional_formatting.add("E4:E63", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1.5, color="B08968"))
db = wb.create_sheet("Dashboard", 0); title(db, "Caffeine Dashboard", "How much, how late and how often over your limit.")
D_ = "'Daily totals'!"
kpis(db, [("Caffeine today (mg)", f"={D_}D63", "0"), ("Left today before your limit", f"=MAX(0,Settings!B4-B4)", "0"), ("Average per day, last 7 days", f"=AVERAGE({D_}D57:D63)", "0"), ("Average per day, last 30 days", f"=AVERAGE({D_}D34:D63)", "0"),
          ("Days over limit (last 30)", f'=COUNTIF({D_}G34:G63,"Over")', "0"), ("Late drinks (last 30 days)", f"=SUM({D_}F34:F63)", "0"), ("Highest day (last 30)", f"=MAX({D_}D34:D63)", "0"),
          ("Caffeine-free days (last 30)", f"=COUNTIF({D_}D34:D63,0)", "0"), ("Most common drink", '=IFERROR(INDEX(A19:A32,MATCH(MAX(B19:B32),B19:B32,0)),"")', "@")], start=4, wa=32, wb_=14)
db.conditional_formatting.add("B4", CellIsRule(operator="greaterThan", formula=["Settings!$B$4"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Drink (last 30 days)", "Times", "Caffeine (mg)"], [32, 9, 12], row=18, freeze=False)
for i in range(14):
    r_ = 19 + i; db[f"A{r_}"] = f"=Drinks!A{4 + i}"
    db[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIFS(Log!$C$4:$C$2003,A{r_},{LA},">"&TODAY()-30))'; db[f"C{r_}"] = f'=IF(A{r_}="","",SUMIFS({LE},Log!$C$4:$C$2003,A{r_},{LA},">"&TODAY()-30))'
lc = BarChart(); lc.title = "Caffeine per day, last 30 days (mg)"; lc.height = 8; lc.width = 18; lc.legend = None
lc.add_data(Reference(dy, min_col=4, min_row=33, max_row=63), titles_from_data=True); lc.set_categories(Reference(dy, min_col=1, min_row=34, max_row=63)); db.add_chart(lc, "E4")
howto(wb, C, ["1. Drinks: the list has typical caffeine amounts per serving. Check your labels or café menus and change the numbers to match what you actually drink. Add your own drinks at the bottom.",
              "2. Log: add a row each time you have something with caffeine: the date, the time, the drink (from the list) and the number of servings. The caffeine fills in.",
              "3. Settings: your daily limit and your cut-off time. Drinks after the cut-off are flagged Late, because caffeine can affect sleep for many hours.",
              "4. Daily totals: the last 60 days, with how close you came to your limit and any days over it.",
              "5. Dashboard: caffeine today and how much is left, 7 and 30 day averages, days over the limit, late drinks, your highest day, caffeine-free days and a chart of the last 30 days.",
              "6. This is a habit tracker, not medical advice. The sample is six weeks of a typical coffee drinker; delete the Log rows to start."])
wb.save(OUT / "Caffeine-Intake-Tracker.xlsx")

# 3. Commute cost & time tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Commute log"
title(lg, "Commute log", "One row per trip. Cost for car and bike trips is worked out from the distance and your settings.")
header(lg, ["Date", "Day", "Direction", "Mode", "Minutes", "Distance (km)", "Ticket / parking / tolls", "Running cost", "Total cost", "Notes"], [11, 7, 10, 12, 8, 10, 11, 10, 10, 24])
MODES = ["Car", "Train", "Bus", "Bike", "Walk", "E-scooter", "Car share", "Work from home"]
rows = []
for d in range(70, -1, -1):
    dd = today - dt.timedelta(days=d)
    if dd.weekday() >= 5: continue
    m = random.choice(["Car", "Car", "Train", "Train", "Train", "Bike", "Work from home"])
    if m == "Work from home": rows.append((dd, "Both", m, 0, 0, None)); continue
    for dirn in ("To work", "Home"):
        if m == "Car": rows.append((dd, dirn, m, random.randint(32, 55), 24, 4 if dirn == "To work" else None))
        elif m == "Train": rows.append((dd, dirn, m, random.randint(38, 48), 26, 6.4))
        else: rows.append((dd, dirn, m, random.randint(52, 62), 18, None))
for i, row in enumerate(rows):
    for c_, x in zip("ACDEFG", row): lg[f"{c_}{4 + i}"] = x
N = 1500
for r_ in range(4, N + 4):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "GHI": lg[f"{x}{r_}"].number_format = M
    for x in "ACDEFGJ": lg[f"{x}{r_}"].fill = BLUE
    lg[f"B{r_}"] = f'=IF(A{r_}="","",{wkday(f"A{r_}")})'
    lg[f"H{r_}"] = f'=IF(D{r_}="","",N(F{r_})*IFERROR(VLOOKUP(D{r_},Settings!$A$4:$B$11,2,FALSE),0))'
    lg[f"I{r_}"] = f'=IF(D{r_}="","",N(G{r_})+N(H{r_}))'
dv(lg, '"To work,Home,Both"', f"C4:C{N + 3}"); dv(lg, '"' + ",".join(MODES) + '"', f"D4:D{N + 3}")
st = wb.create_sheet("Settings"); title(st, "Settings", "Running cost per km for each way of travelling (fuel, wear and tear, charging...). Tickets go in the log instead.")
header(st, ["Mode", "Running cost per km"], [22, 14])
for i, (m, c) in enumerate(zip(MODES, [0.28, 0, 0, 0.03, 0, 0.12, 0.35, 0])):
    st[f"A{4 + i}"] = m; st[f"B{4 + i}"] = c; st[f"B{4 + i}"].number_format = "0.00"; st[f"B{4 + i}"].fill = BLUE
st["A14"] = "Value of an hour of your time"; st["B14"] = 20; st["B14"].fill = BLUE; st["B14"].number_format = M; st["A14"].font = Font(bold=True)
st["A15"] = "Used to show the 'real cost' of time spent commuting. Set it to 0 to ignore."; st["A15"].font = Font(italic=True, color="777777")
LA = f"'Commute log'!$A$4:$A${N + 3}"; LD = f"'Commute log'!$D$4:$D${N + 3}"; LE = f"'Commute log'!$E$4:$E${N + 3}"; LF = f"'Commute log'!$F$4:$F${N + 3}"; LI = f"'Commute log'!$I$4:$I${N + 3}"
db = wb.create_sheet("Dashboard", 0); title(db, "Commute Dashboard", "What getting to work really costs you in money and time. Change the year in B3.")
year_cell(db); YR = f'{LA},">="&DATE($B$3,1,1),{LA},"<"&DATE($B$3+1,1,1)'
kpis(db, [("Trips this year", f'=COUNTIFS({YR},{LD},"<>Work from home")', "0"), ("Days worked from home", f'=COUNTIFS({YR},{LD},"Work from home")', "0"), ("Money spent commuting", f"=SUMIFS({LI},{YR})", M),
          ("Hours spent commuting", f"=SUMIFS({LE},{YR})/60", "0.0"), ("Distance travelled (km)", f"=SUMIFS({LF},{YR})", "#,##0"), ("Average cost per trip", "=IFERROR(B6/B4,0)", M), ("Average minutes per trip", "=IFERROR(B7*60/B4,0)", "0"),
          ("Real cost incl. your time", "=B6+B7*Settings!$B$14", M), ("Cheapest way (per trip)", '=IFERROR(INDEX(A19:A26,MATCH(MIN(F19:F26),F19:F26,0)),"")', "@"), ("Fastest way (minutes)", '=IFERROR(INDEX(A19:A26,MATCH(MIN(E19:E26),E19:E26,0)),"")', "@")], start=4, wa=30, wb_=16)
header(db, ["Mode", "Trips", "Total cost", "Hours", "Avg minutes", "Avg cost per trip"], [30, 8, 11, 8, 10, 12], row=18, freeze=False)
for i, m in enumerate(MODES[:-1]):
    r_ = 19 + i; db[f"A{r_}"] = m; db[f"B{r_}"] = f"=COUNTIFS({YR},{LD},A{r_})"; db[f"C{r_}"] = f"=SUMIFS({LI},{YR},{LD},A{r_})"; db[f"D{r_}"] = f"=SUMIFS({LE},{YR},{LD},A{r_})/60"
    db[f"E{r_}"] = f'=IF(B{r_}=0,"",D{r_}*60/B{r_})'; db[f"F{r_}"] = f'=IF(B{r_}=0,"",C{r_}/B{r_})'
    for x, f in zip("CDEF", [M, "0.0", "0", M]): db[f"{x}{r_}"].number_format = f
months_table(db, 28, [("Trips", "0", f'COUNTIFS({LA},">="&{{m1}},{LA},"<"&{{m2}},{LD},"<>Work from home")'), ("Cost", M, f'SUMIFS({LI},{LA},">="&{{m1}},{LA},"<"&{{m2}})'), ("Hours", "0.0", f'SUMIFS({LE},{LA},">="&{{m1}},{LA},"<"&{{m2}})/60')])
bc = BarChart(); bc.title = "Cost by month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=28, max_row=40), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=29, max_row=40)); db.add_chart(bc, "H4")
pc = BarChart(); pc.title = "Average cost per trip by mode"; pc.height = 7; pc.width = 15; pc.legend = None
pc.add_data(Reference(db, min_col=6, min_row=18, max_row=25), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=19, max_row=25)); db.add_chart(pc, "H19")
howto(wb, C, ["1. Settings: the running cost per kilometre for each way you travel (for a car: fuel plus a share of servicing, tyres and wear). Tickets, parking and tolls go in the log. Set the value of an hour of your time if you'd like to see the 'real cost'.",
              "2. Commute log: add each trip with the date, direction, mode, minutes and distance, plus any ticket, parking or toll. Running cost and total cost fill in. Log working-from-home days with the mode Work from home.",
              "3. Dashboard: trips, home-working days, money, hours and distance this year, average cost and minutes per trip, the real cost including your time, and the cheapest and fastest ways to travel.",
              "4. The mode table and charts compare car, train, bus, bike and more side by side, which is handy when deciding on a season ticket, a bike or a new car.",
              "5. Change the year in B3 to look back. Miles work too: just use miles everywhere and set the cost per mile.",
              "6. The sample is ten weeks of mixed car, train, bike and home-working days; delete the Log rows to start."])
wb.save(OUT / "Commute-Cost-Time-Tracker.xlsx")

# 4. Makeup & skincare expiry tracker
C = "D6336C"; title, header = kit(C); wb = Workbook(); pr = wb.active; pr.title = "Products"
title(pr, "My products", "Most products have a 'period after opening' symbol (an open jar with 6M, 12M...). Add it and the expiry works itself out.")
header(pr, ["Product", "Brand", "Category", "Shade / type", "Price", "Bought", "Opened", "Use within (months)", "Expires", "Days left", "Status", "Where it is", "Repurchase?", "Notes"], [22, 14, 12, 12, 9, 11, 11, 9, 11, 8, 12, 12, 10, 22])
PR = [("Mascara", "Lumière", "Eyes", "Black", 24, 3), ("Liquid eyeliner", "Lumière", "Eyes", "Black", 16, 6), ("Foundation", "Velvet Skin", "Face", "Light 02", 38, 12), ("Concealer", "Velvet Skin", "Face", "Light", 22, 12),
      ("Powder blush", "Petal & Co", "Face", "Rose", 18, 24), ("Lipstick", "Petal & Co", "Lips", "Brick red", 20, 18), ("Lip gloss", "Gloss Lab", "Lips", "Clear", 12, 12), ("Eyeshadow palette", "Hue Studio", "Eyes", "Warm neutrals", 45, 24),
      ("Moisturiser", "Pure Leaf", "Skincare", "Day cream", 29, 12), ("Vitamin C serum", "Pure Leaf", "Skincare", "15%", 34, 6), ("Sunscreen SPF 50", "SunSafe", "Skincare", "Face", 19, 12), ("Cleanser", "Pure Leaf", "Skincare", "Gel", 15, 12),
      ("Perfume", "Maison Ora", "Fragrance", "Eau de parfum", 85, 36), ("Nail polish", "Gloss Lab", "Nails", "Coral", 9, 24), ("Makeup sponge", "Blend It", "Tools", "Pink", 7, 3), ("Brow gel", "Hue Studio", "Eyes", "Clear", 14, 6)]
for i, (n, b, ca, sh, p, pao) in enumerate(PR):
    r_ = 4 + i; bt = today - dt.timedelta(days=random.randint(20, 500)); op = bt + dt.timedelta(days=random.randint(0, 30)) if random.random() < 0.9 else None
    if op and op > today: op = today - dt.timedelta(days=3)
    for c_, x in zip("ABCDEFGH", [n, b, ca, sh, p, bt, op, pao]): pr[f"{c_}{r_}"] = x
    pr[f"L{r_}"] = random.choice(["Bathroom", "Makeup bag", "Dressing table", "Gym bag"]); pr[f"M{r_}"] = random.choice(["Yes", "Yes", "No", "Maybe"])
for r_ in range(4, 304):
    for x in "FGI": pr[f"{x}{r_}"].number_format = "dd mmm yyyy"
    pr[f"E{r_}"].number_format = M
    for x in "ABCDEFGHLMN": pr[f"{x}{r_}"].fill = BLUE
    pr[f"I{r_}"] = f'=IF(OR(G{r_}="",H{r_}=""),"",EDATE(G{r_},H{r_}))'
    pr[f"J{r_}"] = f'=IF(I{r_}="","",I{r_}-TODAY())'
    pr[f"K{r_}"] = f'=IF(A{r_}="","",IF(G{r_}="","Unopened",IF(H{r_}="","Add months",IF(J{r_}<0,"Expired",IF(J{r_}<=Settings!$B$4,"Replace soon","OK")))))'
dv(pr, '"Face,Eyes,Lips,Skincare,Hair,Body,Fragrance,Nails,Tools,Other"', "C4:C303"); dv(pr, '"Yes,No,Maybe"', "M4:M303"); dv(pr, '"3,6,9,12,18,24,36"', "H4:H303")
pr.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"Expired"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pr.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"Replace soon"'], fill=PatternFill("solid", fgColor="FFE066")))
pr.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"OK"'], fill=PatternFill("solid", fgColor="D3F9D8")))
pr.freeze_panes = "B4"
st = wb.create_sheet("Settings"); title(st, "Settings", "How early to warn you that something needs replacing.")
inputs(st, [("Warn me this many days before expiry", 30, "0"), ("Yearly beauty budget", 600, M)], start=4); st.column_dimensions["A"].width = 38
gd = wb.create_sheet("Guide"); title(gd, "Typical 'use within' times", "A rough guide when there's no symbol on the pack. Throw anything out that smells, separates or changes colour.")
header(gd, ["Product", "Typical months after opening"], [30, 16])
for i, (n, m) in enumerate([("Mascara, liquid eyeliner", "3–6"), ("Liquid foundation, concealer", "6–12"), ("Cream blush, cream eyeshadow", "6–12"), ("Powder blush, bronzer, eyeshadow", "18–24"), ("Lipstick", "12–18"), ("Lip gloss", "12"),
                            ("Moisturiser, cleanser", "6–12"), ("Serums (vitamin C, retinol)", "3–6"), ("Sunscreen", "12, or the date on the pack"), ("Perfume", "36+"), ("Nail polish", "12–24"), ("Sponges", "replace every 3 months")]):
    gd[f"A{4 + i}"] = n; gd[f"B{4 + i}"] = m
P_ = "Products!"
db = wb.create_sheet("Dashboard", 0); title(db, "Beauty Shelf Dashboard", "What to use up, what to throw out and what you've spent.")
kpis(db, [("Products", f"=COUNTA({P_}A4:A303)", "0"), ("Expired (throw out)", f'=COUNTIF({P_}K4:K303,"Expired")', "0"), ("Replace soon", f'=COUNTIF({P_}K4:K303,"Replace soon")', "0"), ("Unopened (backups)", f'=COUNTIF({P_}K4:K303,"Unopened")', "0"),
          ("Next to expire", f'=IFERROR(INDEX({P_}A4:A303,MATCH(_xlfn.MINIFS({P_}I4:I303,{P_}I4:I303,">="&TODAY()),{P_}I4:I303,0)),"")', "@"), ("Value of my collection", f"=SUM({P_}E4:E303)", M),
          ("Value of expired products", f'=SUMIFS({P_}E4:E303,{P_}K4:K303,"Expired")', M), ("Spent this year", f'=SUMIFS({P_}E4:E303,{P_}F4:F303,">="&DATE(YEAR(TODAY()),1,1))', M), ("Budget left this year", "=Settings!B5-B11", M)], start=4, wa=30, wb_=18)
db.conditional_formatting.add("B5", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B12", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Category", "Products", "Expired", "Value"], [30, 9, 9, 12], row=15, freeze=False)
for i, ca in enumerate(["Face", "Eyes", "Lips", "Skincare", "Hair", "Body", "Fragrance", "Nails", "Tools", "Other"]):
    r_ = 16 + i; db[f"A{r_}"] = ca; db[f"B{r_}"] = f"=COUNTIF({P_}$C$4:$C$303,A{r_})"; db[f"C{r_}"] = f'=COUNTIFS({P_}$C$4:$C$303,A{r_},{P_}$K$4:$K$303,"Expired")'; db[f"D{r_}"] = f"=SUMIFS({P_}$E$4:$E$303,{P_}$C$4:$C$303,A{r_})"; db[f"D{r_}"].number_format = M
bc = BarChart(); bc.title = "Products by category"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=15, max_row=25), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=16, max_row=25)); db.add_chart(bc, "F4")
howto(wb, C, ["1. Products: add each makeup, skincare, hair or fragrance product with the brand, category, price and the date you bought it.",
              "2. When you open something, add the date opened and the 'use within' months from the open-jar symbol on the pack (6M = 6 months). If there's no symbol, see the Guide tab.",
              "3. Expires, days left and status fill in: Replace soon (yellow, within the warning period in Settings), Expired (red) or Unopened for backups.",
              "4. Dashboard: how many products you have, what's expired or nearly expired, backups, the next thing to expire, the value of your collection and of expired products, spending this year against your budget, and a category table and chart.",
              "5. Sort by Days left before you shop, and use up the oldest first. Old mascara and eye products are the most important to replace on time.",
              "6. The sample brands are made up; delete them and add your own."])
wb.save(OUT / "Makeup-Skincare-Expiry-Tracker.xlsx")

# 5. Study hours tracker
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Study log"
title(lg, "Study log", "One row per study session. Hours and the week fill in.")
header(lg, ["Date", "Day", "Subject", "Start", "End", "Hours", "Type", "Focus (1-5)", "What I covered", "Week starting"], [11, 7, 16, 8, 8, 7, 13, 8, 30, 11])
SUB = [("Maths", 5), ("Biology", 4), ("Chemistry", 4), ("English", 3), ("History", 3), ("Spanish", 2.5)]
TY = ["Reading", "Practice questions", "Past paper", "Flashcards", "Notes", "Video lesson", "Group study"]
rows = []
for d in range(63, -1, -1):
    dd = today - dt.timedelta(days=d)
    for _ in range(random.choice([0, 1, 2, 2, 3] if dd.weekday() < 5 else [0, 1, 2])):
        s_ = random.choices([s for s, _ in SUB], weights=[5, 4, 4, 3, 3, 2])[0]; sh = random.choice([16, 17, 18, 19, 20]); dur = random.choice([30, 45, 60, 60, 90])
        rows.append((dd, s_, dt.time(sh, 0), dt.time(sh + dur // 60, dur % 60), random.choice(TY), random.randint(2, 5)))
rows.sort(key=lambda r: (r[0], r[2]))
for i, row in enumerate(rows):
    for c_, x in zip("ACDEGH", row): lg[f"{c_}{4 + i}"] = x
N = 2000
for r_ in range(4, N + 4):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"; lg[f"J{r_}"].number_format = "dd mmm"
    for x in "DE": lg[f"{x}{r_}"].number_format = "hh:mm"
    for x in "ACDEGHI": lg[f"{x}{r_}"].fill = BLUE
    lg[f"B{r_}"] = f'=IF(A{r_}="","",{wkday(f"A{r_}")})'
    lg[f"F{r_}"] = f'=IF(OR(D{r_}="",E{r_}=""),"",ROUND(MOD(E{r_}-D{r_},1)*24,2))'; lg[f"F{r_}"].number_format = "0.00"
    lg[f"J{r_}"] = f'=IF(A{r_}="","",A{r_}-WEEKDAY(A{r_},2)+1)'
sb = wb.create_sheet("Subjects"); title(sb, "Subjects", "Set a weekly goal for each subject. This week's progress fills in.")
header(sb, ["Subject", "Weekly goal (hours)", "This week", "% of goal", "Last week", "Total hours", "Avg focus", "Exam date", "Days to exam", "Last studied"], [16, 10, 9, 9, 9, 9, 8, 11, 9, 11])
LA = f"'Study log'!$A$4:$A${N + 3}"; LC = f"'Study log'!$C$4:$C${N + 3}"; LF = f"'Study log'!$F$4:$F${N + 3}"; LH = f"'Study log'!$H$4:$H${N + 3}"; LJ = f"'Study log'!$J$4:$J${N + 3}"
WK = "(TODAY()-WEEKDAY(TODAY(),2)+1)"
for i, (s_, g) in enumerate(SUB):
    sb[f"A{4 + i}"] = s_; sb[f"B{4 + i}"] = g; sb[f"H{4 + i}"] = today + dt.timedelta(days=random.randint(40, 160))
for r_ in range(4, 24):
    for x in "ABH": sb[f"{x}{r_}"].fill = BLUE
    sb[f"H{r_}"].number_format = "dd mmm yyyy"; sb[f"J{r_}"].number_format = "dd mmm yyyy"
    sb[f"C{r_}"] = f'=IF(A{r_}="","",SUMIFS({LF},{LC},A{r_},{LJ},{WK}))'; sb[f"D{r_}"] = f'=IF(OR(A{r_}="",N(B{r_})=0),"",C{r_}/B{r_})'; sb[f"D{r_}"].number_format = "0%"
    sb[f"E{r_}"] = f'=IF(A{r_}="","",SUMIFS({LF},{LC},A{r_},{LJ},{WK}-7))'; sb[f"F{r_}"] = f'=IF(A{r_}="","",SUMIFS({LF},{LC},A{r_}))'
    sb[f"G{r_}"] = f'=IF(A{r_}="","",IFERROR(AVERAGEIFS({LH},{LC},A{r_}),""))'; sb[f"G{r_}"].number_format = "0.0"
    sb[f"I{r_}"] = f'=IF(H{r_}="","",H{r_}-TODAY())'; sb[f"J{r_}"] = f'=IF(A{r_}="","",IFERROR(_xlfn.MAXIFS({LA},{LC},A{r_}),""))'
    for x in "CEF": sb[f"{x}{r_}"].number_format = "0.0"
sb.conditional_formatting.add("D4:D23", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="9775FA"))
dv(lg, "=Subjects!$A$4:$A$23", f"C4:C{N + 3}"); dv(lg, '"' + ",".join(TY + ["Other"]) + '"', f"G4:G{N + 3}")
cal = wb.create_sheet("Days"); title(cal, "Last 60 days", "Hours each day, for streaks and the chart.")
header(cal, ["Date", "Day", "Hours", "Studied?", "Streak"], [12, 7, 8, 9, 8])
for i in range(60):
    r_ = 4 + i; cal[f"A{r_}"] = f"=TODAY()-{59 - i}"; cal[f"A{r_}"].number_format = "dd mmm"; cal[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    cal[f"C{r_}"] = f"=SUMIFS({LF},{LA},A{r_})"; cal[f"C{r_}"].number_format = "0.0"; cal[f"D{r_}"] = f'=IF(C{r_}>0,"Yes","")'
    cal[f"E{r_}"] = f'=IF(C{r_}>0,{"1" if i == 0 else f"E{r_ - 1}+1"},0)'
db = wb.create_sheet("Dashboard", 0); title(db, "Study Dashboard", "Hours, streaks and how you're doing against your weekly goals.")
kpis(db, [("Hours today", "=Days!C63", "0.0"), ("Hours this week", "=SUM(Subjects!C4:C23)", "0.0"), ("Weekly goal", "=SUM(Subjects!B4:B23)", "0.0"), ("Goal reached this week", "=IFERROR(B5/B6,0)", "0%"), ("Hours last week", "=SUM(Subjects!E4:E23)", "0.0"),
          ("Current streak (days)", "=IF(Days!C63>0,Days!E63,Days!E62)", "0"), ("Best streak (last 60 days)", "=MAX(Days!E4:E63)", "0"), ("Hours in the last 30 days", "=SUM(Days!C34:C63)", "0.0"),
          ("Average focus (last 30 days)", f'=IFERROR(AVERAGEIFS({LH},{LA},">"&TODAY()-30),"")', "0.0"), ("Least studied this week", '=IFERROR(INDEX(Subjects!A4:A23,MATCH(MIN(Subjects!D4:D23),Subjects!D4:D23,0)),"")', "@"),
          ("Next exam", '=IFERROR(INDEX(Subjects!A4:A23,MATCH(_xlfn.MINIFS(Subjects!H4:H23,Subjects!H4:H23,">="&TODAY()),Subjects!H4:H23,0))&" in "&(_xlfn.MINIFS(Subjects!H4:H23,Subjects!H4:H23,">="&TODAY())-TODAY())&" days","")', "@")], start=4, wa=30, wb_=20)
db.conditional_formatting.add("B7", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="9775FA"))
bc = BarChart(); bc.title = "This week vs goal"; bc.height = 7; bc.width = 15
bc.add_data(Reference(sb, min_col=2, min_row=3, max_row=9), titles_from_data=True); bc.add_data(Reference(sb, min_col=3, min_row=3, max_row=9), titles_from_data=True); bc.set_categories(Reference(sb, min_col=1, min_row=4, max_row=9)); db.add_chart(bc, "D4")
lc = BarChart(); lc.title = "Hours per day, last 30 days"; lc.height = 7; lc.width = 15; lc.legend = None
lc.add_data(Reference(cal, min_col=3, min_row=33, max_row=63), titles_from_data=True); lc.set_categories(Reference(cal, min_col=1, min_row=34, max_row=63)); db.add_chart(lc, "D19")
howto(wb, C, ["1. Subjects: list your subjects or modules with a weekly goal in hours and the exam date if you have one.",
              "2. Study log: add a row for each session with the date, subject, start and end time, the type of study, a focus score from 1 to 5 and what you covered. Hours and the week fill in.",
              "3. Subjects tab: this week's hours against the goal for each subject, last week, total hours, average focus, days to the exam and when you last studied it.",
              "4. Days: the last 60 days with your hours and streak.",
              "5. Dashboard: hours today and this week, goal progress, current and best streak, hours in the last 30 days, average focus, the subject you've neglected this week and your next exam, with charts.",
              "6. The sample is nine weeks of a student's revision; delete the Study log rows and change the subjects to start."])
wb.save(OUT / "Study-Hours-Tracker.xlsx")
