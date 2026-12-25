"""Round 40 spreadsheet products into products/. Run: python3 make_batch35.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(40); import math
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

# 1. Insurance policy tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); po = wb.active; po.title = "Policies"
title(po, "Insurance policies", "One row per policy. Annual cost, days to renewal and status work themselves out.")
header(po, ["Type", "Insurer", "Policy number", "What's covered", "Start date", "Renewal date", "Premium", "Paid", "Cost per year", "Excess / deductible", "Cover amount", "Auto-renews?", "Days to renewal", "Status", "Phone / claims line", "Notes"], [11, 16, 13, 26, 11, 11, 9, 10, 10, 10, 11, 9, 9, 13, 16, 22])
POL = [("Home", "Northgate Insurance", "HM-482139", "Buildings", 412, "Yearly", 250, 350000, "Yes"), ("Contents", "Northgate Insurance", "CT-482140", "Contents + accidental damage", 18.5, "Monthly", 100, 40000, "Yes"),
       ("Car", "Roadwise", "MTR-77310-A", "Comprehensive, 2 drivers", 61.2, "Monthly", 400, None, "Yes"), ("Health", "CareFirst", "HLT-9921-04", "Family plan", 389, "Monthly", 1500, None, "Yes"),
       ("Life", "Evergreen Life", "LF-0061872", "Term life, 25 years", 24.8, "Monthly", None, 250000, "Yes"), ("Travel", "GlobeCover", "TRV-552018", "Annual multi-trip, Europe", 96, "Yearly", 75, None, "No"),
       ("Pet", "Paws & Claws", "PET-31877", "Bella (dog), lifetime cover", 32.4, "Monthly", 120, 7000, "Yes"), ("Phone", "GadgetSafe", "GS-1188273", "Two phones", 11.99, "Monthly", 50, None, "Yes")]
for i, (t, ins, pn, wc, pr, fr, ex, cv, ar) in enumerate(POL):
    r_ = 4 + i; st_ = today - dt.timedelta(days=random.randint(30, 340)); rn = dt.date(st_.year + 1, st_.month, min(st_.day, 28))
    for c_, v in zip("ABCDEFGHJKL", [t, ins, pn, wc, st_, rn, pr, fr, ex, cv, ar]): po[f"{c_}{r_}"] = v
    po[f"O{r_}"] = f"0800 {random.randint(100, 999)} {random.randint(1000, 9999)}"
for r_ in range(4, 104):
    for x in "EF": po[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "GIJK": po[f"{x}{r_}"].number_format = M
    for x in "ABCDEFGHJKLOP": po[f"{x}{r_}"].fill = BLUE
    po[f"I{r_}"] = f'=IF(G{r_}="","",G{r_}*IF(H{r_}="Monthly",12,IF(H{r_}="Quarterly",4,IF(H{r_}="Twice a year",2,1))))'
    po[f"M{r_}"] = f'=IF(F{r_}="","",F{r_}-TODAY())'
    po[f"N{r_}"] = f'=IF(A{r_}="","",IF(F{r_}="","No date",IF(M{r_}<0,IF(L{r_}="Yes","Check renewal","Expired"),IF(M{r_}<=Settings!$B$4,"Renew soon","OK"))))'
dv(po, '"Home,Contents,Car,Health,Life,Travel,Pet,Phone,Dental,Income protection,Landlord,Business,Other"', "A4:A103"); dv(po, '"Monthly,Quarterly,Twice a year,Yearly"', "H4:H103"); dv(po, '"Yes,No"', "L4:L103")
po.conditional_formatting.add("N4:N103", CellIsRule(operator="equal", formula=['"Renew soon"'], fill=PatternFill("solid", fgColor="FFE066")))
po.conditional_formatting.add("N4:N103", CellIsRule(operator="equal", formula=['"Expired"'], fill=PatternFill("solid", fgColor="FFC9C9")))
po.freeze_panes = "C4"
st = wb.create_sheet("Settings"); title(st, "Settings", "When to start warning you about a renewal.")
inputs(st, [("Warn me this many days before renewal", 45, "0")], start=4); st.column_dimensions["A"].width = 40
cl = wb.create_sheet("Claims"); title(cl, "Claims", "Log every claim so you can see what's been paid and how long it took.")
header(cl, ["Date", "Policy type", "Insurer", "What happened", "Amount claimed", "Status", "Amount paid", "Date paid", "Days to settle", "Reference"], [11, 12, 16, 28, 11, 12, 11, 11, 9, 14])
CLM = [(-200, "Pet", "Paws & Claws", "Vet: ear infection", 340, "Paid", 220, -185), (-120, "Phone", "GadgetSafe", "Cracked screen", 189, "Paid", 139, -112), (-30, "Car", "Roadwise", "Windscreen chip", 95, "Submitted", None, None)]
for i, (d, t, ins, w, a, s_, p, dp) in enumerate(CLM):
    r_ = 4 + i
    for c_, v in zip("ABCDEFGH", [today + dt.timedelta(days=d), t, ins, w, a, s_, p, today + dt.timedelta(days=dp) if dp else None]): cl[f"{c_}{r_}"] = v
    cl[f"J{r_}"] = f"CLM-{random.randint(10000, 99999)}"
for r_ in range(4, 204):
    for x in "AH": cl[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "EG": cl[f"{x}{r_}"].number_format = M
    for x in "ABCDEFGHJ": cl[f"{x}{r_}"].fill = BLUE
    cl[f"I{r_}"] = f'=IF(OR(A{r_}="",H{r_}=""),"",H{r_}-A{r_})'
dv(cl, '"Draft,Submitted,In progress,Paid,Part paid,Rejected"', "F4:F203")
qt = wb.create_sheet("Renewal quotes"); title(qt, "Renewal quotes", "When a renewal is coming up, collect a few quotes and compare them like for like.")
header(qt, ["Policy type", "Insurer", "Price per year", "Excess", "Cover amount", "Extras included", "Cheapest for this type?", "Saving vs current"], [12, 18, 12, 10, 12, 28, 12, 13])
for i, (t, ins, p_, ex) in enumerate([("Car", "Roadwise (renewal)", 776, 400), ("Car", "Motorline", 699, 350), ("Car", "SafeDrive", 742, 300)]):
    for c_, v in zip("ABCD", [t, ins, p_, ex]): qt[f"{c_}{4 + i}"] = v
for r_ in range(4, 54):
    for x in "CDE": qt[f"{x}{r_}"].number_format = M
    for x in "ABCDEF": qt[f"{x}{r_}"].fill = BLUE
    qt[f"G{r_}"] = f'=IF(OR(A{r_}="",C{r_}=""),"",IF(C{r_}=_xlfn.MINIFS($C$4:$C$53,$A$4:$A$53,A{r_}),"Cheapest",""))'
    qt[f"H{r_}"] = f'=IF(OR(A{r_}="",C{r_}=""),"",IFERROR(SUMIFS(Policies!$I$4:$I$103,Policies!$A$4:$A$103,A{r_})-C{r_},""))'; qt[f"H{r_}"].number_format = M
qt.conditional_formatting.add("G4:G53", CellIsRule(operator="equal", formula=['"Cheapest"'], fill=PatternFill("solid", fgColor="D3F9D8")))
P_ = "Policies!"; db = wb.create_sheet("Dashboard", 0); title(db, "Insurance Dashboard", "What you pay, what's renewing soon and what's been claimed.")
kpis(db, [("Policies", f"=COUNTA({P_}A4:A103)", "0"), ("Total cost per year", f"=SUM({P_}I4:I103)", M), ("Per month on average", "=B5/12", M), ("Renewing soon", f'=COUNTIF({P_}N4:N103,"Renew soon")', "0"),
          ("Expired or to check", f'=COUNTIF({P_}N4:N103,"Expired")+COUNTIF({P_}N4:N103,"Check renewal")', "0"), ("Next renewal", f'=IFERROR(_xlfn.MINIFS({P_}F4:F103,{P_}F4:F103,">="&TODAY()),"")', "dd mmm yyyy"),
          ("Next renewal is", f'=IFERROR(INDEX({P_}A4:A103,MATCH(B9,{P_}F4:F103,0))&" ("&INDEX({P_}B4:B103,MATCH(B9,{P_}F4:F103,0))&")","")', "@"),
          ("Claims in last 12 months", f'=COUNTIFS(Claims!A4:A203,">"&EDATE(TODAY(),-12))', "0"), ("Paid out to you (all time)", "=SUM(Claims!G4:G203)", M), ("Claims still open", '=COUNTIF(Claims!F4:F203,"Submitted")+COUNTIF(Claims!F4:F203,"In progress")', "0")], start=4, wa=28, wb_=16)
db.conditional_formatting.add("B7", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFE066")))
db.conditional_formatting.add("B8", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Type", "Policies", "Cost per year", "Share"], [28, 9, 13, 8], row=16, freeze=False)
TY = ["Home", "Contents", "Car", "Health", "Life", "Travel", "Pet", "Phone", "Dental", "Income protection", "Landlord", "Business", "Other"]
for i, t in enumerate(TY):
    r_ = 17 + i; db[f"A{r_}"] = t; db[f"B{r_}"] = f"=COUNTIF({P_}$A$4:$A$103,A{r_})"; db[f"C{r_}"] = f"=SUMIFS({P_}$I$4:$I$103,{P_}$A$4:$A$103,A{r_})"; db[f"C{r_}"].number_format = M
    db[f"D{r_}"] = f"=IFERROR(C{r_}/$B$5,0)"; db[f"D{r_}"].number_format = "0%"
pc = PieChart(); pc.title = "Cost per year by type"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=3, min_row=16, max_row=24), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=17, max_row=24)); db.add_chart(pc, "F4")
howto(wb, C, ["1. Policies: add every policy you have: the type, insurer, policy number, what's covered, start and renewal dates, the premium and how often you pay it, the excess, the cover amount, whether it renews automatically and the claims phone number.",
              "2. Cost per year converts monthly, quarterly and twice-yearly premiums to a yearly figure. Days to renewal and status update every day: Renew soon (yellow) within the warning period you set in Settings, Expired (red) once the date has passed.",
              "3. Claims: log each claim with the amount, status and what was paid, and see how long it took to settle.",
              "4. Renewal quotes: before a renewal, add a few quotes for the same type of cover. The cheapest is highlighted and the saving against what you pay now is shown. Check the cover and excess match, not just the price.",
              "5. Dashboard: number of policies, total cost per year and per month, renewals coming up and the next one, claims in the last year, money paid out, open claims and a breakdown by type with a chart.",
              "6. Keep this file somewhere safe and private. The sample is a typical household; overwrite it with your own."])
wb.save(OUT / "Insurance-Policy-Tracker.xlsx")

# 2. Houseplant watering schedule
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); pl = wb.active; pl.title = "Plants"
title(pl, "My plants", "One row per plant. Last watered and fed come from the care log; due dates update every day.")
header(pl, ["Plant", "Room", "Light", "Water every (days)", "Last watered", "Next water", "Water status", "Feed every (days)", "Last fed", "Next feed", "Feed status", "Last repotted", "Bought / acquired", "Notes"], [20, 12, 12, 9, 11, 11, 11, 9, 11, 11, 10, 11, 11, 24])
PLN = [("Monstera", "Living room", "Bright indirect", 7, 30), ("Snake plant", "Bedroom", "Low", 14, 60), ("Peace lily", "Bathroom", "Medium", 5, 30), ("Pothos", "Kitchen", "Medium", 7, 30), ("Fiddle leaf fig", "Living room", "Bright indirect", 8, 30),
       ("ZZ plant", "Hallway", "Low", 16, 60), ("Spider plant", "Office", "Bright indirect", 6, 30), ("Calathea", "Bedroom", "Medium", 4, 30), ("Aloe vera", "Kitchen", "Bright", 18, 90), ("String of pearls", "Office", "Bright", 12, 60),
       ("Basil", "Kitchen", "Bright", 2, 14), ("Orchid", "Living room", "Bright indirect", 7, 30)]
lg = wb.create_sheet("Care log"); title(lg, "Care log", "Add a row whenever you water, feed, repot, prune or spot a problem.")
header(lg, ["Date", "Plant", "Action", "Notes"], [11, 20, 11, 30])
rows = []
for nm, room, li, w, f in PLN:
    d = today - dt.timedelta(days=60)
    while d <= today:
        rows.append((d, nm, "Watered")); d += dt.timedelta(days=max(1, round(w * 1.3) + random.randint(-1, 1)))
    d = today - dt.timedelta(days=random.randint(5, f + 10)); rows.append((d, nm, "Fed"))
rows.append((today - dt.timedelta(days=40), "Monstera", "Repotted")); rows.append((today - dt.timedelta(days=12), "Calathea", "Problem")); rows.sort()
for i, (d, n_, a) in enumerate(rows): lg[f"A{4 + i}"], lg[f"B{4 + i}"], lg[f"C{4 + i}"] = d, n_, a
lg[f"D{4 + [r[1:] for r in rows].index(('Calathea', 'Problem'))}"] = "Crispy leaf edges: moved away from radiator"
for r_ in range(4, 3004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCD": lg[f"{x}{r_}"].fill = BLUE
dv(lg, '"Watered,Fed,Repotted,Pruned,Misted,Rotated,Problem,Other"', "C4:C3003")
st = wb.create_sheet("Settings"); title(st, "Settings", "Plants drink less in the cold, dark months. The season factor stretches the gaps between watering.")
inputs(st, [("Season factor (1 = summer, 1.5 = winter)", 1.3, "0.0"), ("Warn me this many days ahead", 1, "0")], start=4); st.column_dimensions["A"].width = 42
L_ = "'Care log'!"
for i in range(80):
    r_ = 4 + i
    if i < len(PLN):
        nm, room, li, w, f = PLN[i]
        for c_, v in zip("ABCDH", [nm, room, li, w, f]): pl[f"{c_}{r_}"] = v
        pl[f"M{r_}"] = today - dt.timedelta(days=random.randint(100, 900))
    for x in "ABCDHLMN": pl[f"{x}{r_}"].fill = BLUE
    for x in "EFIJLM": pl[f"{x}{r_}"].number_format = "dd mmm yyyy"
    pl[f"E{r_}"] = f'=IF(A{r_}="","",IF(COUNTIFS({L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Watered")=0,"",_xlfn.MAXIFS({L_}$A$4:$A$3003,{L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Watered")))'
    pl[f"F{r_}"] = f'=IF(OR(A{r_}="",N(D{r_})=0),"",IF(E{r_}="",TODAY(),E{r_}+ROUND(D{r_}*Settings!$B$4,0)))'
    pl[f"G{r_}"] = f'=IF(F{r_}="","",IF(F{r_}<TODAY(),"Overdue",IF(F{r_}<=TODAY()+Settings!$B$5,"Water today","OK")))'
    pl[f"I{r_}"] = f'=IF(A{r_}="","",IF(COUNTIFS({L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Fed")=0,"",_xlfn.MAXIFS({L_}$A$4:$A$3003,{L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Fed")))'
    pl[f"J{r_}"] = f'=IF(OR(A{r_}="",N(H{r_})=0),"",IF(I{r_}="",TODAY(),I{r_}+H{r_}))'
    pl[f"K{r_}"] = f'=IF(J{r_}="","",IF(J{r_}<=TODAY(),"Feed","OK"))'
    pl[f"L{r_}"] = f'=IF(A{r_}="","",IF(COUNTIFS({L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Repotted")=0,"",_xlfn.MAXIFS({L_}$A$4:$A$3003,{L_}$B$4:$B$3003,A{r_},{L_}$C$4:$C$3003,"Repotted")))'
    pl[f"P{r_}"] = f'=IF(OR(G{r_}="Overdue",G{r_}="Water today"),COUNTIF($G$4:G{r_},"Overdue")+COUNTIF($G$4:G{r_},"Water today"),"")'
pl["P3"] = "Due # (helper)"; pl["P3"].font = Font(bold=True, color="999999")
dv(lg, "=Plants!$A$4:$A$83", "B4:B3003"); dv(pl, '"Low,Medium,Bright indirect,Bright,Direct sun"', "C4:C83")
pl.conditional_formatting.add("G4:G83", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pl.conditional_formatting.add("G4:G83", CellIsRule(operator="equal", formula=['"Water today"'], fill=PatternFill("solid", fgColor="A5D8FF")))
pl.conditional_formatting.add("K4:K83", CellIsRule(operator="equal", formula=['"Feed"'], fill=PatternFill("solid", fgColor="FFE066")))
pl.freeze_panes = "B4"
td = wb.create_sheet("Water today", 1); title(td, "To water today", "Every plant that needs water today or is overdue. Updates by itself.")
header(td, ["#", "Plant", "Room", "Last watered", "Status", "Feed too?"], [5, 20, 14, 12, 11, 9])
for i in range(40):
    r_ = 4 + i; m_ = f"MATCH({i + 1},Plants!$P$4:$P$83,0)"; td[f"A{r_}"] = f'=IF(ISNUMBER({m_}),{i + 1},"")'
    for c_, src in zip("BCDEF", "ABEGK"): td[f"{c_}{r_}"] = f'=IFERROR(INDEX(Plants!${src}$4:${src}$83,{m_}),"")'
    td[f"D{r_}"].number_format = "dd mmm yyyy"
td.conditional_formatting.add("E4:E43", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
db = wb.create_sheet("Dashboard", 0); title(db, "Plant Care Dashboard", "Who's thirsty, who's hungry, and how your watering is going.")
kpis(db, [("Plants", "=COUNTA(Plants!A4:A83)", "0"), ("Water today", '=COUNTIF(Plants!G4:G83,"Water today")', "0"), ("Overdue", '=COUNTIF(Plants!G4:G83,"Overdue")', "0"), ("Due a feed", '=COUNTIF(Plants!K4:K83,"Feed")', "0"),
          ("Waterings in last 30 days", f'=COUNTIFS({L_}C4:C3003,"Watered",{L_}A4:A3003,">"&TODAY()-30)', "0"), ("Problems noted (last 30 days)", f'=COUNTIFS({L_}C4:C3003,"Problem",{L_}A4:A3003,">"&TODAY()-30)', "0"), ("Season factor in use", "=Settings!B4", "0.0")], start=4, wa=28, wb_=10)
db.conditional_formatting.add("B6", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B5", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="A5D8FF")))
ROOMS = ["Living room", "Bedroom", "Bathroom", "Kitchen", "Hallway", "Office", "Balcony", "Other"]
header(db, ["Room", "Plants", "Need water"], [28, 9, 11], row=13, freeze=False)
for i, rm in enumerate(ROOMS):
    r_ = 14 + i; db[f"A{r_}"] = rm; db[f"B{r_}"] = f"=COUNTIF(Plants!$B$4:$B$83,A{r_})"; db[f"C{r_}"] = f'=COUNTIFS(Plants!$B$4:$B$83,A{r_},Plants!$G$4:$G$83,"<>OK",Plants!$A$4:$A$83,"<>")'
dv(pl, '"' + ",".join(ROOMS) + '"', "B4:B83")
bc = BarChart(); bc.title = "Plants by room"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=13, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=14, max_row=21)); db.add_chart(bc, "E4")
howto(wb, C, ["1. Plants: list each plant with its room and light, how often to water it in summer and how often to feed it (check its care label; the sample gives typical gaps).",
              "2. Care log: whenever you water, feed, repot, prune or notice a problem, add a row with the date, plant and action. Last watered, last fed and last repotted fill in on the Plants tab.",
              "3. Next water and next feed are worked out for you. Status shows Water today (blue), Overdue (red) or OK, and Feed (yellow) when food is due.",
              "4. Water today: an automatic list of every plant to water now. Open it each morning, water, and log it.",
              "5. Settings: plants need less water in winter. The season factor stretches the gaps (1.0 in summer, about 1.3 to 1.5 in winter).",
              "6. Dashboard: plants, how many to water today and overdue, due a feed, waterings and problems in the last 30 days and plants by room. Always check the soil with a finger first: if it's still damp, wait a day or two. The sample is 12 common houseplants."])
wb.save(OUT / "Houseplant-Watering-Schedule.xlsx")

# 3. Client retainer hours tracker
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); cl = wb.active; cl.title = "Clients"
title(cl, "Retainer clients", "One row per client: the hours and fee included each month, and your rate for extra hours.")
header(cl, ["Client", "Hours included per month", "Monthly fee", "Rate for extra hours", "Started", "Contact", "Notes"], [22, 12, 11, 11, 11, 22, 26])
CLI = [("Brightside Bakery", 10, 600, 70), ("Kessler Legal", 20, 1500, 85), ("Atlas Fitness", 8, 520, 75), ("Nova Studio", 15, 1050, 80)]
for i, (n_, h, f, r) in enumerate(CLI):
    for c_, v in zip("ABCDE", [n_, h, f, r, today - dt.timedelta(days=random.randint(200, 500))]): cl[f"{c_}{4 + i}"] = v
for r_ in range(4, 44):
    for x in "ABCDEFG": cl[f"{x}{r_}"].fill = BLUE
    for x in "CD": cl[f"{x}{r_}"].number_format = M
    cl[f"E{r_}"].number_format = "dd mmm yyyy"
lg = wb.create_sheet("Time log"); title(lg, "Time log", "Add every piece of work with the client, a short description and the hours (0.25 = 15 minutes).")
header(lg, ["Date", "Client", "Task", "Hours", "Counts toward retainer?", "Month"], [11, 22, 34, 8, 11, 10])
TASKS = ["Website updates", "Monthly report", "Social media posts", "Strategy call", "Bug fixes", "Newsletter", "Design tweaks", "Content writing", "Ad campaign setup", "Email support"]
rr = 4; d = dt.date(today.year, today.month, 1) - dt.timedelta(days=150)
d = d.replace(day=1)
while d <= today:
    for n_, h, f, r in CLI:
        if random.random() < h / 60:
            lg[f"A{rr}"], lg[f"B{rr}"], lg[f"C{rr}"], lg[f"D{rr}"] = d, n_, random.choice(TASKS), random.choice([.5, .75, 1, 1, 1.5, 2, 2.5, 3]); lg[f"E{rr}"] = "No" if random.random() < .05 else "Yes"; rr += 1
    d += dt.timedelta(days=1)
for r_ in range(4, 5004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDE": lg[f"{x}{r_}"].fill = BLUE
    lg[f"F{r_}"] = f'=IF(A{r_}="","",DATE(YEAR(A{r_}),MONTH(A{r_}),1))'; lg[f"F{r_}"].number_format = "mmm yyyy"
dv(lg, "=Clients!$A$4:$A$43", "B4:B5003"); dv(lg, '"Yes,No"', "E4:E5003")
T_ = "'Time log'!"
mo = wb.create_sheet("This month"); title(mo, "Retainer usage", "Pick a month in B3 (any date in the month). Hours used, what's left and extra hours to bill for each client.")
mo["A3"] = "Month"; mo["A3"].font = Font(bold=True); mo["B3"] = "=DATE(YEAR(TODAY()),MONTH(TODAY()),1)"; mo["B3"].fill = BLUE; mo["B3"].number_format = "mmmm yyyy"
mo["C3"] = "← this month by default; type any date to look at another month"; mo["C3"].font = Font(italic=True, color="777777")
header(mo, ["Client", "Included", "Used", "Left", "% used", "Extra hours", "Extra to bill", "Fee + extra", "Earned per hour", "Status"], [22, 9, 8, 8, 8, 9, 11, 11, 11, 13], row=5, freeze=False)
mstart = "DATE(YEAR($B$3),MONTH($B$3),1)"; mend = "DATE(YEAR($B$3),MONTH($B$3)+1,1)"
for i in range(40):
    r_ = 6 + i; mo[f"A{r_}"] = f'=IF(Clients!A{4 + i}="","",Clients!A{4 + i})'; mo[f"B{r_}"] = f'=IF(A{r_}="","",Clients!B{4 + i})'
    mo[f"C{r_}"] = f'=IF(A{r_}="","",SUMIFS({T_}$D$4:$D$5003,{T_}$B$4:$B$5003,A{r_},{T_}$E$4:$E$5003,"Yes",{T_}$A$4:$A$5003,">="&{mstart},{T_}$A$4:$A$5003,"<"&{mend}))'
    mo[f"D{r_}"] = f'=IF(A{r_}="","",MAX(0,B{r_}-C{r_}))'; mo[f"E{r_}"] = f'=IF(N(B{r_})=0,"",C{r_}/B{r_})'; mo[f"F{r_}"] = f'=IF(A{r_}="","",MAX(0,C{r_}-B{r_}))'
    mo[f"G{r_}"] = f'=IF(A{r_}="","",F{r_}*Clients!D{4 + i})'; mo[f"H{r_}"] = f'=IF(A{r_}="","",Clients!C{4 + i}+G{r_})'; mo[f"I{r_}"] = f'=IF(N(C{r_})=0,"",H{r_}/C{r_})'
    mo[f"J{r_}"] = f'=IF(A{r_}="","",IF(E{r_}="","",IF(E{r_}>1,"Over: bill extra",IF(E{r_}>=0.8,"Nearly used","On track"))))'
    mo[f"E{r_}"].number_format = "0%"
    for x in "GHI": mo[f"{x}{r_}"].number_format = M
    for x in "BCDF": mo[f"{x}{r_}"].number_format = "0.00"
mo.conditional_formatting.add("E6:E45", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1.2, color=C))
mo.conditional_formatting.add("J6:J45", CellIsRule(operator="equal", formula=['"Over: bill extra"'], fill=PatternFill("solid", fgColor="FFC9C9")))
mo.conditional_formatting.add("J6:J45", CellIsRule(operator="equal", formula=['"Nearly used"'], fill=PatternFill("solid", fgColor="FFE066")))
mo["A47"] = "Totals"; mo["A47"].font = Font(bold=True)
for x in "BCFGH": mo[f"{x}47"] = f"=SUM({x}6:{x}45)"; mo[f"{x}47"].font = Font(bold=True); mo[f"{x}47"].number_format = M if x in "GH" else "0.00"
db = wb.create_sheet("Dashboard", 0); title(db, "Retainer Dashboard", "This month at a glance, plus hours and income for every month of the year in B3.")
year_cell(db)
kpis(db, [("Retainer clients", "=COUNTA(Clients!A4:A43)", "0"), ("Hours included this month", "='This month'!B47", "0.0"), ("Hours used this month", "='This month'!C47", "0.0"), ("Used", "=IFERROR(B6/B5,0)", "0%"),
          ("Clients over their hours", '=COUNTIF(\'This month\'!J6:J45,"Over: bill extra")', "0"), ("Extra to bill this month", "='This month'!G47", M), ("Retainer income per month", "=SUM(Clients!C4:C43)", M),
          ("Earned per hour this month", "=IFERROR('This month'!H47/'This month'!C47,0)", M)], start=4, wa=28, wb_=13)
db.conditional_formatting.add("B8", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
months_table(db, 14, [("Hours logged", "0.0", f'SUMIFS({T_}$D$4:$D$5003,{T_}$A$4:$A$5003,">="&{{m1}},{T_}$A$4:$A$5003,"<"&{{m2}})'), ("Non-retainer hours", "0.0", f'SUMIFS({T_}$D$4:$D$5003,{T_}$E$4:$E$5003,"No",{T_}$A$4:$A$5003,">="&{{m1}},{T_}$A$4:$A$5003,"<"&{{m2}})')])
bc = BarChart(); bc.title = "This month: hours used vs included"; bc.height = 8; bc.width = 15
bc.add_data(Reference(mo, min_col=2, max_col=3, min_row=5, max_row=5 + len(CLI)), titles_from_data=True); bc.set_categories(Reference(mo, min_col=1, min_row=6, max_row=5 + len(CLI))); db.add_chart(bc, "E4")
lc = BarChart(); lc.title = "Hours logged by month"; lc.height = 7; lc.width = 15; lc.legend = None
lc.add_data(Reference(db, min_col=2, min_row=14, max_row=26), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=15, max_row=26)); db.add_chart(lc, "E21")
howto(wb, C, ["1. Clients: for each retainer client, enter the hours included each month, the monthly fee and your rate for any extra hours.",
              "2. Time log: add every piece of work with the date, client, a short description and the hours (0.5 = 30 minutes). Mark work that is billed separately (outside the retainer) as No.",
              "3. This month: hours used, hours left and % used for each client, any extra hours and what to bill for them, the total to invoice and what you really earned per hour. Status turns yellow at 80% and red when a client goes over. Type any date in B3 to look at another month.",
              "4. Dashboard: clients, hours included and used this month, clients over their hours, extra to bill, monthly retainer income, earnings per hour and a monthly table with charts.",
              "5. Great for freelancers and agencies on monthly retainers: spot clients who regularly go over (time to raise their hours) or under. The sample is four clients over five months; overwrite it with your own."])
wb.save(OUT / "Client-Retainer-Hours-Tracker.xlsx")

# 4. Writing word count tracker
C = "C2255C"; title, header = kit(C); wb = Workbook(); pj = wb.active; pj.title = "Projects"
title(pj, "Writing projects", "One row per project with a word goal and a deadline. Progress comes from the writing log.")
header(pj, ["Project", "Type", "Word goal", "Start date", "Deadline", "Words written", "% done", "Words left", "Days left", "Words per day needed", "Average per writing day", "Projected finish", "Status"], [24, 12, 10, 11, 11, 10, 8, 10, 8, 11, 11, 12, 12])
PJ = [("The Lighthouse Keeper", "Novel", 80000, -75, 120), ("Short story: Salt", "Short story", 6000, -20, 10), ("Blog: 12 posts", "Blog", 18000, -60, 60)]
for i, (n_, t, g, s_, dl) in enumerate(PJ):
    for c_, v in zip("ABCDE", [n_, t, g, today + dt.timedelta(days=s_), today + dt.timedelta(days=dl)]): pj[f"{c_}{4 + i}"] = v
lg = wb.create_sheet("Writing log"); title(lg, "Writing log", "Each time you write, add the date, project and words written in that session.")
header(lg, ["Date", "Project", "Words", "Minutes", "Where / notes"], [11, 24, 9, 9, 30])
rr = 4
for k in range(75, -1, -1):
    d = today - dt.timedelta(days=k)
    for i, (n_, t, g, s_, dl) in enumerate(PJ):
        if -k >= s_ and random.random() < [.7, .45, .25][i]:
            w = int(random.gauss([1100, 450, 900][i], 300)); lg[f"A{rr}"], lg[f"B{rr}"], lg[f"C{rr}"], lg[f"D{rr}"] = d, n_, max(150, round(w, -1)), random.choice([30, 45, 60, 60, 90]); rr += 1
for r_ in range(4, 5004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDE": lg[f"{x}{r_}"].fill = BLUE
dv(lg, "=Projects!$A$4:$A$33", "B4:B5003")
W_ = "'Writing log'!"
for r_ in range(4, 34):
    for x in "DEL": pj[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDE": pj[f"{x}{r_}"].fill = BLUE
    for x in "CFHJK": pj[f"{x}{r_}"].number_format = "#,##0"
    pj[f"F{r_}"] = f'=IF(A{r_}="","",SUMIFS({W_}$C$4:$C$5003,{W_}$B$4:$B$5003,A{r_}))'; pj[f"G{r_}"] = f'=IF(N(C{r_})=0,"",F{r_}/C{r_})'; pj[f"G{r_}"].number_format = "0%"
    pj[f"H{r_}"] = f'=IF(A{r_}="","",MAX(0,N(C{r_})-F{r_}))'; pj[f"I{r_}"] = f'=IF(E{r_}="","",E{r_}-TODAY())'
    pj[f"J{r_}"] = f'=IF(OR(A{r_}="",I{r_}="",N(H{r_})=0),"",IF(I{r_}<=0,"past deadline",H{r_}/I{r_}))'
    pj[f"K{r_}"] = f'=IF(COUNTIF({W_}$B$4:$B$5003,A{r_})=0,"",F{r_}/COUNTIF({W_}$B$4:$B$5003,A{r_}))'
    pj[f"L{r_}"] = f'=IF(OR(A{r_}="",N(F{r_})=0,D{r_}=""),"",IF(N(H{r_})=0,_xlfn.MAXIFS({W_}$A$4:$A$5003,{W_}$B$4:$B$5003,A{r_}),TODAY()+ROUNDUP(H{r_}/(F{r_}/MAX(1,TODAY()-D{r_}+1)),0)))'
    pj[f"M{r_}"] = f'=IF(A{r_}="","",IF(N(H{r_})=0,"Finished!",IF(N(F{r_})=0,"Not started",IF(AND(E{r_}<>"",L{r_}>E{r_}),"Behind","On track"))))'
dv(pj, '"Novel,Short story,Non-fiction,Thesis,Blog,Script,Poetry,Other"', "B4:B33")
pj.conditional_formatting.add("G4:G33", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
pj.conditional_formatting.add("M4:M33", CellIsRule(operator="equal", formula=['"Behind"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pj.conditional_formatting.add("M4:M33", CellIsRule(operator="equal", formula=['"Finished!"'], fill=PatternFill("solid", fgColor="D3F9D8")))
cal = wb.create_sheet("Calendar"); title(cal, "Daily totals", "Every day, with your total words across all projects and your writing streak. Fills in by itself.")
header(cal, ["Date", "Day", "Words", "Daily goal met?", "Streak"], [15, 6, 9, 10, 8])
st = wb.create_sheet("Settings"); title(st, "Settings", "Your personal daily target across all projects.")
inputs(st, [("Daily word goal", 750, "#,##0")], start=4); st.column_dimensions["A"].width = 30
c0 = today - dt.timedelta(days=80)
for i in range(500):
    r_ = 4 + i; cal[f"A{r_}"] = c0 + dt.timedelta(days=i); cal[f"A{r_}"].number_format = "ddd dd mmm yyyy"; cal[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    cal[f"C{r_}"] = f'=IF(A{r_}>TODAY(),"",SUMIFS({W_}$C$4:$C$5003,{W_}$A$4:$A$5003,A{r_}))'; cal[f"C{r_}"].number_format = "#,##0"
    cal[f"D{r_}"] = f'=IF(C{r_}="","",IF(C{r_}>=Settings!$B$4,"Yes",IF(C{r_}>0,"Some","No")))'
    cal[f"E{r_}"] = f'=IF(N(C{r_})>0,' + ("1" if i == 0 else f"N(E{r_ - 1})+1") + ',0)'
cal.conditional_formatting.add("D4:D503", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
cal.conditional_formatting.add("C4:C503", DataBarRule(start_type="num", start_value=0, end_type="max", color=C))
cal.conditional_formatting.add("A4:A503", FormulaRule(formula=["A4=TODAY()"], fill=PatternFill("solid", fgColor="FFE066"), font=Font(bold=True)))
K_ = "Calendar!"; db = wb.create_sheet("Dashboard", 0); title(db, "Writing Dashboard", "Words written, streaks and progress. Change the year in B3 for the monthly table.")
year_cell(db)
kpis(db, [("Words today", f'=IFERROR(INDEX({K_}C4:C503,MATCH(TODAY(),{K_}A4:A503,0)),0)', "#,##0"), ("Daily goal", "=Settings!B4", "#,##0"), ("Words last 7 days", f'=SUMIFS({W_}C4:C5003,{W_}A4:A5003,">"&TODAY()-7,{W_}A4:A5003,"<="&TODAY())', "#,##0"),
          ("Words this month", f'=SUMIFS({W_}C4:C5003,{W_}A4:A5003,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),{W_}A4:A5003,"<="&TODAY())', "#,##0"), ("Words this year", f'=SUMIFS({W_}C4:C5003,{W_}A4:A5003,">="&DATE(B3,1,1),{W_}A4:A5003,"<"&DATE(B3+1,1,1))', "#,##0"),
          ("Current streak (days)", f'=IFERROR(MAX(INDEX({K_}E4:E503,MATCH(TODAY(),{K_}A4:A503,0)),INDEX({K_}E4:E503,MATCH(TODAY()-1,{K_}A4:A503,0))),0)', "0"), ("Best streak", f"=MAX({K_}E4:E503)", "0"),
          ("Best day", f"=MAX({K_}C4:C503)", "#,##0"), ("Days goal met, last 30", f'=COUNTIFS({K_}D4:D503,"Yes",{K_}A4:A503,">"&TODAY()-30,{K_}A4:A503,"<="&TODAY())', "0"), ("Words per hour (all time)", f"=IFERROR(SUM({W_}C4:C5003)/SUM({W_}D4:D5003)*60,0)", "#,##0")], start=5, wa=26, wb_=12)
db["A4"] = None
months_table(db, 17, [("Words", "#,##0", f'SUMIFS({W_}$C$4:$C$5003,{W_}$A$4:$A$5003,">="&{{m1}},{W_}$A$4:$A$5003,"<"&{{m2}})'), ("Writing days", "0", f'COUNTIFS({K_}$C$4:$C$503,">0",{K_}$A$4:$A$503,">="&{{m1}},{K_}$A$4:$A$503,"<"&{{m2}})')])
db["G17"] = "Date"; db["H17"] = "Words"
for k in range(30):
    r_ = 18 + k; db[f"G{r_}"] = f"=TODAY()-{29 - k}"; db[f"G{r_}"].number_format = "dd mmm"; db[f"H{r_}"] = f'=IFERROR(N(INDEX({K_}$C$4:$C$503,MATCH(G{r_},{K_}$A$4:$A$503,0))),0)'
bc = BarChart(); bc.title = "Words per day, last 30 days"; bc.height = 8; bc.width = 18; bc.legend = None
bc.add_data(Reference(db, min_col=8, min_row=17, max_row=47), titles_from_data=True); bc.set_categories(Reference(db, min_col=7, min_row=18, max_row=47)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Projects: add each project (novel, thesis, blog series...) with a word goal, a start date and a deadline.",
              "2. Writing log: after each session, add the date, project, the words you wrote in that session and how long you wrote for.",
              "3. Projects then shows words written, % done, words left, days left, words a day needed to finish on time, your average per writing day, a projected finish date at your current pace, and On track, Behind or Finished.",
              "4. Calendar: every day with your total words and your writing streak (days in a row with at least some words). Set a daily goal in Settings.",
              "5. Dashboard: words today, this week, this month and this year, current and best streak, best day, how often you hit your goal, words per hour, a monthly table and a chart of the last 30 days.",
              "6. Great for NaNoWriMo-style challenges, theses and anyone building a writing habit. The sample is three projects; overwrite it with your own."])
wb.save(OUT / "Writing-Word-Count-Tracker.xlsx")

# 5. Cost-per-wear wardrobe tracker
C = "E64980"; title, header = kit(C); wb = Workbook(); it = wb.active; it.title = "Wardrobe"
title(it, "Wardrobe", "One row per item. Times worn and cost per wear come from the wear log (plus any wears before you started logging).")
header(it, ["Item", "Category", "Brand", "Colour", "Season", "Price", "Bought", "Wears before log", "Times worn", "Cost per wear", "Last worn", "Days since worn", "Status", "Notes"], [22, 11, 12, 9, 9, 9, 11, 9, 8, 9, 11, 8, 14, 20])
WR = [("Navy wool coat", "Coats", "Harlow", "Navy", "Winter", 220, 600, 40), ("White trainers", "Shoes", "Stride", "White", "All year", 95, 300, 60), ("Black jeans", "Bottoms", "Denimco", "Black", "All year", 70, 500, 50),
      ("Grey jumper", "Knitwear", "Loom", "Grey", "Winter", 55, 400, 25), ("Floral summer dress", "Dresses", "Petal", "Multi", "Summer", 65, 380, 6), ("Linen shirt", "Tops", "Harlow", "White", "Summer", 45, 380, 12),
      ("Leather boots", "Shoes", "Brogue & Co", "Brown", "Winter", 160, 700, 70), ("Party sequin top", "Tops", "Glow", "Gold", "All year", 48, 420, 2), ("Rain jacket", "Coats", "Peak", "Yellow", "All year", 80, 650, 30),
      ("Striped t-shirt", "Tops", "Basics", "Navy", "All year", 18, 200, 15), ("Chinos", "Bottoms", "Basics", "Beige", "All year", 40, 250, 10), ("Silk scarf", "Accessories", "Petal", "Red", "All year", 35, 500, 3),
      ("Running leggings", "Sportswear", "Stride", "Black", "All year", 38, 150, 8), ("Wedding guest suit", "Suits", "Tailor & Son", "Grey", "All year", 260, 560, 2)]
lgw = wb.create_sheet("Wear log"); title(lgw, "Wear log", "Each day, add a row for each item you wore. (Quickest: copy yesterday's rows and change the date.)")
header(lgw, ["Date", "Item", "Occasion"], [11, 24, 14])
rr = 4; wt = {n_: {"Winter": 1.0 if today.month in (11, 12, 1, 2, 3) else .1, "Summer": .1 if today.month in (11, 12, 1, 2, 3) else 1.0, "All year": .6}[s_] for n_, _, _, _, s_, *_ in WR}
freq = {"Navy wool coat": .7, "White trainers": .5, "Black jeans": .45, "Grey jumper": .4, "Leather boots": .35, "Rain jacket": .15, "Striped t-shirt": .3, "Chinos": .2, "Running leggings": .25, "Linen shirt": .1, "Floral summer dress": .05, "Party sequin top": .02, "Silk scarf": .05, "Wedding guest suit": .01}
for k in range(60, -1, -1):
    d = today - dt.timedelta(days=k)
    for n_ in freq:
        if random.random() < freq[n_] * wt[n_]: lgw[f"A{rr}"], lgw[f"B{rr}"], lgw[f"C{rr}"] = d, n_, random.choice(["Work", "Work", "Casual", "Casual", "Weekend", "Sport" if "leggings" in n_ else "Casual"]); rr += 1
for r_ in range(4, 10004):
    lgw[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABC": lgw[f"{x}{r_}"].fill = BLUE
dv(lgw, '"Work,Casual,Weekend,Evening,Sport,Special occasion,Travel"', "C4:C10003")
st = wb.create_sheet("Settings"); title(st, "Settings", "When an item counts as forgotten, and your clothing budget.")
inputs(st, [("Not worn for this many days = forgotten", 180, "0"), ("Clothing budget per year", 1200, M)], start=4); st.column_dimensions["A"].width = 40
G_ = "'Wear log'!"
for i in range(300):
    r_ = 4 + i
    if i < len(WR):
        n_, c_, b_, co, se, pr, ago, before = WR[i]
        for cc, v in zip("ABCDEFGH", [n_, c_, b_, co, se, pr, today - dt.timedelta(days=ago), before]): it[f"{cc}{r_}"] = v
    for x in "ABCDEFGHN": it[f"{x}{r_}"].fill = BLUE
    it[f"F{r_}"].number_format = M; it[f"G{r_}"].number_format = "dd mmm yyyy"; it[f"K{r_}"].number_format = "dd mmm yyyy"; it[f"J{r_}"].number_format = M
    it[f"I{r_}"] = f'=IF(A{r_}="","",N(H{r_})+COUNTIF({G_}$B$4:$B$10003,A{r_}))'
    it[f"J{r_}"] = f'=IF(OR(A{r_}="",F{r_}=""),"",IF(N(I{r_})=0,F{r_},F{r_}/I{r_}))'
    it[f"K{r_}"] = f'=IF(A{r_}="","",IF(COUNTIF({G_}$B$4:$B$10003,A{r_})=0,"",_xlfn.MAXIFS({G_}$A$4:$A$10003,{G_}$B$4:$B$10003,A{r_})))'
    it[f"L{r_}"] = f'=IF(A{r_}="","",IF(K{r_}="",TODAY()-G{r_},TODAY()-K{r_}))'
    it[f"M{r_}"] = f'=IF(A{r_}="","",IF(AND(N(L{r_})>Settings!$B$4,E{r_}<>"Summer",E{r_}<>"Winter"),"Forgotten?",IF(AND(N(L{r_})>365),"Forgotten?",IF(N(J{r_})<=2,"Great value","OK"))))'
dv(it, '"Tops,Bottoms,Dresses,Knitwear,Coats,Suits,Shoes,Sportswear,Accessories,Bags,Nightwear,Other"', "B4:B303"); dv(it, '"All year,Summer,Winter,Spring/Autumn"', "E4:E303"); dv(lgw, "=Wardrobe!$A$4:$A$303", "B4:B10003")
it.conditional_formatting.add("J4:J303", ColorScaleRule(start_type="min", start_color="B2F2BB", mid_type="percentile", mid_value=50, mid_color="FFF3BF", end_type="max", end_color="FFC9C9"))
it.conditional_formatting.add("M4:M303", CellIsRule(operator="equal", formula=['"Forgotten?"'], fill=PatternFill("solid", fgColor="FFE3E3")))
it.freeze_panes = "B4"
W_ = "Wardrobe!"; db = wb.create_sheet("Dashboard", 0); title(db, "Wardrobe Dashboard", "What your clothes really cost per wear, and what you never reach for.")
year_cell(db)
kpis(db, [("Items", f"=COUNTA({W_}A4:A303)", "0"), ("Wardrobe value (what you paid)", f"=SUM({W_}F4:F303)", M), ("Total wears", f"=SUM({W_}I4:I303)", "#,##0"), ("Average cost per wear", "=IFERROR(B6/B7,0)", M),
          ("Best value item", f'=IFERROR(INDEX({W_}A4:A303,MATCH(MIN({W_}J4:J303),{W_}J4:J303,0)),"")', "@"), ("Its cost per wear", f"=MIN({W_}J4:J303)", M), ("Most expensive per wear", f'=IFERROR(INDEX({W_}A4:A303,MATCH(MAX({W_}J4:J303),{W_}J4:J303,0)),"")', "@"), ("Its cost per wear", f"=MAX({W_}J4:J303)", M),
          ("Forgotten items", f'=COUNTIF({W_}M4:M303,"Forgotten?")', "0"), ("Spent this year", f'=SUMIFS({W_}F4:F303,{W_}G4:G303,">="&DATE(B3,1,1),{W_}G4:G303,"<"&DATE(B3+1,1,1))', M), ("Budget left this year", "=Settings!B5-B14", M)], start=5, wa=30, wb_=16)
db["A4"] = None
CAT = ["Tops", "Bottoms", "Dresses", "Knitwear", "Coats", "Suits", "Shoes", "Sportswear", "Accessories", "Bags", "Nightwear", "Other"]
header(db, ["Category", "Items", "Spent", "Wears", "Cost per wear"], [30, 8, 11, 8, 11], row=18, freeze=False)
for i, c_ in enumerate(CAT):
    r_ = 19 + i; db[f"A{r_}"] = c_; db[f"B{r_}"] = f"=COUNTIF({W_}$B$4:$B$303,A{r_})"; db[f"C{r_}"] = f"=SUMIFS({W_}$F$4:$F$303,{W_}$B$4:$B$303,A{r_})"; db[f"D{r_}"] = f"=SUMIFS({W_}$I$4:$I$303,{W_}$B$4:$B$303,A{r_})"
    db[f"E{r_}"] = f'=IF(N(D{r_})=0,"",C{r_}/D{r_})'; db[f"C{r_}"].number_format = M; db[f"E{r_}"].number_format = M
bc = BarChart(); bc.title = "Wears by category"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=4, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "G4")
howto(wb, C, ["Cost per wear = what you paid ÷ times you've worn it. A 200 coat worn 100 times costs 2 a wear; a 40 top worn twice costs 20. It's the best way to see which clothes are really worth it.",
              "1. Wardrobe: add each item with its category, brand, colour, season, price and when you bought it. If you've already worn it a lot, enter a rough number in 'Wears before log'.",
              "2. Wear log: each day add a row for each item you wore (copying yesterday's rows and changing the date is quickest). Times worn, cost per wear, last worn and days since worn fill in.",
              "3. Status: 'Great value' for 2 or less per wear; 'Forgotten?' if you haven't worn it for the number of days in Settings (seasonal items get a year). Cost per wear is coloured from green (great) to red.",
              "4. Dashboard: items, what your wardrobe cost, total wears, average cost per wear, your best and worst value items, forgotten items, spending this year against your budget and a table and chart by category.",
              "5. Use it to shop smarter, plan a capsule wardrobe and decide what to sell or donate. The sample is 14 items over two months; overwrite it with your own."])
wb.save(OUT / "Cost-Per-Wear-Wardrobe-Tracker.xlsx")
