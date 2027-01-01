"""Round 47 spreadsheet products into products/. Run: python3 make_batch42.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(47); import math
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
FR = __import__("openpyxl").formatting.rule.FormulaRule
def hdr(ws, cells, C):
    for x in cells: ws[x].font = Font(bold=True, color="FFFFFF"); ws[x].fill = PatternFill("solid", fgColor=C)

# 1. Sneaker collection
C = "343A40"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "My sneakers", "Every pair: what you paid, what it's worth, how often you wear it and its condition.")
header(co, ["Model", "Brand", "Colourway", "Size", "Bought", "Price paid", "Retail", "Est. resale value", "Condition", "Box?", "Status", "Times worn", "Last worn", "Cost per wear", "Gain / loss"], [20, 11, 14, 6, 11, 10, 9, 11, 11, 6, 10, 9, 11, 10, 10])
CONDS = ["Deadstock", "Like new", "Good", "Worn", "Beaters"]; STS = ["Rotation", "On ice", "For sale", "Sold", "Wishlist"]
SN = [("Court Classic Low", "Stride", "White / green", 42, 110, 110, 160, "Like new", "Yes", "Rotation"), ("Runner 90", "Apex", "Grey / volt", 42, 140, 140, 120, "Good", "Yes", "Rotation"), ("Retro High OG", "Stride", "Chicago red", 42.5, 180, 170, 420, "Deadstock", "Yes", "On ice"),
      ("Trail Pro GTX", "Northline", "Black", 42, 150, 150, 90, "Worn", "No", "Rotation"), ("Canvas Hi", "Lowtop Co", "Cream", 42, 65, 65, 40, "Worn", "No", "Rotation"), ("Foam Runner", "Apex", "Sand", 42, 95, 80, 140, "Like new", "Yes", "For sale"),
      ("Skate Pro", "Kickflip", "Navy / gum", 42, 85, 85, 70, "Good", "Yes", "Rotation"), ("Retro Low SE", "Stride", "University blue", 42, "", 150, 260, "", "", "Wishlist")]
for i, row in enumerate(SN):
    r = 4 + i
    for c_, x in zip("ABCDFGHIJK", row): co[f"{c_}{r}"] = x
    if row[9] != "Wishlist": co[f"E{r}"] = today - dt.timedelta(days=random.randint(60, 1000))
WL = "'Wear log'!"; NW = 1500
for r in range(4, 204):
    for x in "ABCDEFGHIJK": co[f"{x}{r}"].fill = BLUE
    co[f"E{r}"].number_format = "dd mmm yyyy"
    for x in "FGHNO": co[f"{x}{r}"].number_format = M
    co[f"L{r}"] = f'=IF(A{r}="","",COUNTIF({WL}$B$4:$B${NW + 3},A{r}&" ("&C{r}&")"))'
    co[f"M{r}"] = f'=IF(OR(A{r}="",N(L{r})=0),"",_xlfn.MAXIFS({WL}$A$4:$A${NW + 3},{WL}$B$4:$B${NW + 3},A{r}&" ("&C{r}&")"))'; co[f"M{r}"].number_format = "dd mmm yyyy"
    co[f"N{r}"] = f'=IF(OR(N(F{r})=0,N(L{r})=0),"",F{r}/L{r})'
    co[f"O{r}"] = f'=IF(OR(N(F{r})=0,N(H{r})=0,K{r}="Wishlist"),"",H{r}-F{r})'
    co[f"P{r}"] = f'=IF(A{r}="","",A{r}&" ("&C{r}&")")'
co["P3"] = "Pair label (for the wear log)"; hdr(co, ["P3"], C); co.column_dimensions["P"].width = 30
dv(co, '"' + ",".join(CONDS) + '"', "I4:I203"); dv(co, '"' + ",".join(STS) + '"', "K4:K203"); dv(co, '"Yes,No"', "J4:J203")
co.conditional_formatting.add("O4:O203", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="2B8A3E", bold=True)))
co.conditional_formatting.add("O4:O203", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A")))
co.conditional_formatting.add("A4:O203", FR(formula=['$K4="Wishlist"'], fill=PatternFill("solid", fgColor="FFF3BF")))
wl = wb.create_sheet("Wear log"); title(wl, "Wear log", "One row each time you wear a pair. Pick the pair from the list.")
header(wl, ["Date", "Pair", "Occasion", "Weather", "Notes"], [12, 32, 12, 10, 28])
OC = ["Everyday", "Work", "Gym", "Night out", "Travel", "Event"]; WE = ["Dry", "Wet", "Snow", "Hot"]
wearable = [s for s in SN if s[9] in ("Rotation", "For sale")]
d = today - dt.timedelta(days=60); i = 0
while d <= today:
    if random.random() < 0.85:
        s = random.choice(wearable); r = 4 + i; i += 1
        wl[f"A{r}"] = d; wl[f"B{r}"] = f"{s[0]} ({s[2]})"; wl[f"C{r}"] = random.choice(OC); wl[f"D{r}"] = random.choice(WE)
    d += dt.timedelta(days=1)
for r in range(4, NW + 4):
    wl[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCDE": wl[f"{x}{r}"].fill = BLUE
dv(wl, "=Collection!$P$4:$P$203", f"B4:B{NW + 3}"); dv(wl, '"' + ",".join(OC) + '"', f"C4:C{NW + 3}"); dv(wl, '"' + ",".join(WE) + '"', f"D4:D{NW + 3}")
sl = wb.create_sheet("Sales"); title(sl, "Sales", "Pairs you've sold: profit after fees and shipping.")
header(sl, ["Model", "Sold on", "Where", "Sale price", "Fees", "Shipping", "Net", "Paid", "Profit"], [20, 11, 12, 10, 9, 9, 10, 10, 10])
sl["A4"] = "Boost Knit"; sl["B4"] = today - dt.timedelta(days=40); sl["C4"] = "Marketplace"; sl["D4"] = 210; sl["E4"] = 21; sl["F4"] = 12; sl["H4"] = 160
for r in range(4, 104):
    for x in "ABCDEFH": sl[f"{x}{r}"].fill = BLUE
    sl[f"B{r}"].number_format = "dd mmm yyyy"
    for x in "DEFGHI": sl[f"{x}{r}"].number_format = M
    sl[f"G{r}"] = f'=IF(N(D{r})=0,"",D{r}-N(E{r})-N(F{r}))'; sl[f"I{r}"] = f'=IF(OR(G{r}="",N(H{r})=0),"",G{r}-H{r})'
br = wb.create_sheet("By brand"); title(br, "By brand", "Type your brands in column A. Pairs owned (not wishlist or sold) per brand.")
header(br, ["Brand", "Pairs", "Paid", "Est. value"], [14, 7, 11, 11], row=3, freeze=False)
OW = 'Collection!$K$4:$K$203,"<>Wishlist",Collection!$K$4:$K$203,"<>Sold"'
for i in range(12):
    r = 4 + i
    br[f"A{r}"].fill = BLUE
    if i < 5: br[f"A{r}"] = ["Stride", "Apex", "Northline", "Lowtop Co", "Kickflip"][i]
    br[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS(Collection!$B$4:$B$203,A{r},{OW}))'
    br[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Collection!$F$4:$F$203,Collection!$B$4:$B$203,A{r},{OW}))'
    br[f"D{r}"] = f'=IF(A{r}="","",SUMIFS(Collection!$H$4:$H$203,Collection!$B$4:$B$203,A{r},{OW}))'
    for x in "CD": br[f"{x}{r}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Sneaker Dashboard", "Your collection, its value and your rotation.")
kpis(db, [("Pairs owned", f'=COUNTIFS(Collection!$A$4:$A$203,"<>",{OW})', "0"), ("Total paid", f"=SUMIFS(Collection!$F$4:$F$203,{OW})", M), ("Estimated resale value", f"=SUMIFS(Collection!$H$4:$H$203,{OW})", M), ("Gain / loss", "=B6-B5", M),
          ("Deadstock pairs", f'=COUNTIFS(Collection!$I$4:$I$203,"Deadstock",{OW})', "0"), ("Most worn", '=IFERROR(INDEX(Collection!A4:A203,MATCH(MAX(Collection!L4:L203),Collection!L4:L203,0)),"")', "@"),
          ("Lowest cost per wear", '=IFERROR(INDEX(Collection!A4:A203,MATCH(MIN(Collection!N4:N203),Collection!N4:N203,0)),"")', "@"), ("Not worn in 30+ days", f'=COUNTIFS(Collection!$K$4:$K$203,"Rotation",Collection!$M$4:$M$203,"<"&TODAY()-30)+COUNTIFS(Collection!$K$4:$K$203,"Rotation",Collection!$L$4:$L$203,0)', "0"),
          ("Wishlist (retail)", '=SUMIFS(Collection!G4:G203,Collection!K4:K203,"Wishlist")', M), ("Sales profit", "=SUM(Sales!I4:I103)", M)], start=4, wa=28, wb_=18)
db.conditional_formatting.add("B7", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A", bold=True)))
bc = BarChart(); bc.title = "Wears per pair"; bc.type = "bar"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(co, min_col=12, min_row=3, max_row=10), titles_from_data=True); bc.set_categories(Reference(co, min_col=1, min_row=4, max_row=10)); db.add_chart(bc, "D4")
b2 = BarChart(); b2.title = "Paid vs value by brand"; b2.height = 8; b2.width = 15
b2.add_data(Reference(br, min_col=3, max_col=4, min_row=3, max_row=9), titles_from_data=True); b2.set_categories(Reference(br, min_col=1, min_row=4, max_row=9)); db.add_chart(b2, "D21")
howto(wb, C, ["1. Collection: add each pair with model, brand, colourway, size, date bought, price paid, retail price, your estimate of resale value, condition, box and status (rotation, on ice, for sale, sold, wishlist). Wishlist rows turn yellow.",
              "2. Wear log: each time you wear a pair, add the date and pick the pair from the list (it shows model and colourway). Times worn, last worn and cost per wear fill in.",
              "3. Sales: record pairs you sell with fees and shipping to see your real profit.",
              "4. By brand and Dashboard: pairs owned, paid vs estimated value, gain or loss, deadstock pairs, most worn, best cost per wear, neglected pairs and your wishlist.",
              "5. Resale values are your own estimates (e.g. from recent sold listings); update them now and then.",
              "6. The sample pairs and brands are made up; replace them with your own."])
wb.save(OUT / "Sneaker-Collection-Tracker.xlsx")

# 2. Watch collection & service log
C = "5C3D2E"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "My watches", "Every watch: movement, price, value, service dates and accuracy.")
header(co, ["Watch", "Brand", "Reference", "Movement", "Case (mm)", "Bought", "Price paid", "Est. value", "Box & papers?", "Last service", "Service every (years)", "Next service due", "Days worn", "Avg accuracy (s/day)", "Gain / loss"], [18, 11, 11, 11, 8, 11, 10, 10, 10, 11, 10, 12, 9, 11, 10])
MV = ["Automatic", "Manual wind", "Quartz", "Solar", "Kinetic", "Smartwatch"]
WS = [("Diver 300", "Oceanic", "OD-300", "Automatic", 42, 650, 700, "Yes", 900, 5), ("Field Watch", "Trailmark", "FW-38", "Manual wind", 38, 220, 200, "Yes", 400, 5), ("Dress Classic", "Aurelle", "DC-36", "Automatic", 36, 1200, 1350, "Yes", 1500, 5),
      ("Chrono Racer", "Pitlane", "CR-40", "Automatic", 40, 1800, 1650, "No", 2600, 4), ("Everyday Digital", "Pulse", "ED-1", "Quartz", 35, 60, 45, "No", None, 0), ("GMT Traveller", "Oceanic", "GT-40", "Automatic", 40, 900, 980, "Yes", 200, 5)]
for i, (n, b, ref, mv, cs_, p, v, bp, svc, ev) in enumerate(WS):
    r = 4 + i
    for c_, x in zip("ABCDEGHIK", [n, b, ref, mv, cs_, p, v, bp, ev]): co[f"{c_}{r}"] = x
    co[f"F{r}"] = today - dt.timedelta(days=(svc or 0) + random.randint(150, 900))
    if svc: co[f"J{r}"] = today - dt.timedelta(days=svc)
WR = "'Wrist log'!"; AC = "'Accuracy'!"; NL = 1500
for r in range(4, 104):
    for x in "ABCDEFGHIJK": co[f"{x}{r}"].fill = BLUE
    for x in "FJL": co[f"{x}{r}"].number_format = "dd mmm yyyy"
    for x in "GHO": co[f"{x}{r}"].number_format = M
    co[f"L{r}"] = f'=IF(OR(N(K{r})=0,AND(J{r}="",F{r}="")),"",DATE(YEAR(IF(J{r}="",F{r},J{r}))+K{r},MONTH(IF(J{r}="",F{r},J{r})),DAY(IF(J{r}="",F{r},J{r}))))'
    co[f"M{r}"] = f'=IF(A{r}="","",COUNTIF({WR}$B$4:$B${NL + 3},A{r}))'
    co[f"N{r}"] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS({AC}$F$4:$F$503,{AC}$B$4:$B$503,A{r}),""))'; co[f"N{r}"].number_format = "+0.0;-0.0;0.0"
    co[f"O{r}"] = f'=IF(OR(N(G{r})=0,N(H{r})=0),"",H{r}-G{r})'
dv(co, '"' + ",".join(MV) + '"', "D4:D103"); dv(co, '"Yes,No,Box only,Papers only"', "I4:I103")
co.conditional_formatting.add("L4:L103", FR(formula=['AND(L4<>"",L4<TODAY())'], fill=PatternFill("solid", fgColor="FFC9C9")))
co.conditional_formatting.add("L4:L103", FR(formula=['AND(L4<>"",L4>=TODAY(),L4<TODAY()+180)'], fill=PatternFill("solid", fgColor="FFE066")))
wr = wb.create_sheet("Wrist log"); title(wr, "Wrist log", "What you wore each day.")
header(wr, ["Date", "Watch", "Occasion", "Notes"], [12, 18, 12, 30])
d = today - dt.timedelta(days=90); i = 0
while d <= today:
    wr[f"A{4 + i}"] = d; wr[f"B{4 + i}"] = random.choice([w[0] for w in WS] + ["Diver 300", "Everyday Digital", "Diver 300"]); wr[f"C{4 + i}"] = random.choice(["Work", "Weekend", "Sport", "Evening", "Travel"]); i += 1
    d += dt.timedelta(days=1)
for r in range(4, NL + 4):
    wr[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCD": wr[f"{x}{r}"].fill = BLUE
dv(wr, "=Collection!$A$4:$A$103", f"B4:B{NL + 3}")
ac = wb.create_sheet("Accuracy"); title(ac, "Accuracy checks", "Set the watch to an exact time source, then check it a few days later. Seconds per day works out.")
header(ac, ["Set on", "Watch", "Check date", "Seconds ahead (+) / behind (-)", "Days", "Seconds per day", "Within spec?"], [12, 18, 12, 18, 7, 12, 11])
for i, (w, off, days_) in enumerate([("Diver 300", 14, 3), ("Field Watch", -22, 4), ("Dress Classic", 9, 3), ("Chrono Racer", 31, 2), ("GMT Traveller", 5, 5), ("Diver 300", 12, 2)]):
    r = 4 + i; d0 = today - dt.timedelta(days=60 - i * 9); ac[f"A{r}"] = d0; ac[f"B{r}"] = w; ac[f"C{r}"] = d0 + dt.timedelta(days=days_); ac[f"D{r}"] = off
for r in range(4, 504):
    for x in "ABCD": ac[f"{x}{r}"].fill = BLUE
    for x in "AC": ac[f"{x}{r}"].number_format = "dd mmm yyyy"
    ac[f"E{r}"] = f'=IF(OR(A{r}="",C{r}=""),"",C{r}-A{r})'
    ac[f"F{r}"] = f'=IF(OR(E{r}="",N(E{r})=0,D{r}=""),"",ROUND(D{r}/E{r},1))'; ac[f"F{r}"].number_format = "+0.0;-0.0;0.0"
    ac[f"G{r}"] = f'=IF(F{r}="","",IF(ABS(F{r})<=Settings!$B$4,"Yes","No"))'
dv(ac, "=Collection!$A$4:$A$103", "B4:B503")
ac.conditional_formatting.add("G4:G503", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
sv = wb.create_sheet("Service history"); title(sv, "Service history", "Services, repairs, straps and batteries.")
header(sv, ["Date", "Watch", "Work done", "Who", "Cost", "Notes"], [12, 18, 24, 16, 10, 24])
for i, (dd, w, wk, who, cost) in enumerate([(900, "Diver 300", "Full service", "Local watchmaker", 280), (400, "Field Watch", "Service + new crystal", "Local watchmaker", 160), (200, "GMT Traveller", "Bracelet adjusted", "Jeweller", 20), (120, "Everyday Digital", "Battery", "Jeweller", 12)]):
    r = 4 + i; sv[f"A{r}"] = today - dt.timedelta(days=dd); sv[f"B{r}"] = w; sv[f"C{r}"] = wk; sv[f"D{r}"] = who; sv[f"E{r}"] = cost
for r in range(4, 204):
    for x in "ABCDEF": sv[f"{x}{r}"].fill = BLUE
    sv[f"A{r}"].number_format = "dd mmm yyyy"; sv[f"E{r}"].number_format = M
dv(sv, "=Collection!$A$4:$A$103", "B4:B203")
st = wb.create_sheet("Settings"); title(st, "Settings", "Your accuracy target.")
inputs(st, [("Accuracy target (± seconds per day)", 10, "0")], start=4); st.column_dimensions["A"].width = 36
db = wb.create_sheet("Dashboard", 0); title(db, "Watch Collection Dashboard", "Value, wear and what needs servicing.")
kpis(db, [("Watches", "=COUNTA(Collection!A4:A103)", "0"), ("Total paid", "=SUM(Collection!G4:G103)", M), ("Estimated value", "=SUM(Collection!H4:H103)", M), ("Gain / loss", "=B6-B5", M),
          ("Service overdue", '=COUNTIFS(Collection!L4:L103,"<"&TODAY())', "0"), ("Service due in 6 months", '=COUNTIFS(Collection!L4:L103,">="&TODAY(),Collection!L4:L103,"<"&TODAY()+180)', "0"),
          ("Most worn", '=IFERROR(INDEX(Collection!A4:A103,MATCH(MAX(Collection!M4:M103),Collection!M4:M103,0)),"")', "@"), ("Days logged", f"=COUNT({WR}A4:A{NL + 3})", "0"),
          ("Spent on servicing", "=SUM('Service history'!E4:E203)", M), ("Last accuracy check out of spec", '=IFERROR(INDEX(Accuracy!B4:B503,MATCH("No",Accuracy!G4:G503,0)),"none")', "@")], start=4, wa=32, wb_=18)
pc = PieChart(); pc.title = "Days worn per watch"; pc.height = 8; pc.width = 13
pc.add_data(Reference(co, min_col=13, min_row=3, max_row=9), titles_from_data=True); pc.set_categories(Reference(co, min_col=1, min_row=4, max_row=9)); db.add_chart(pc, "D4")
bc = BarChart(); bc.title = "Accuracy (seconds per day)"; bc.type = "bar"; bc.height = 8; bc.width = 13; bc.legend = None
bc.add_data(Reference(co, min_col=14, min_row=3, max_row=9), titles_from_data=True); bc.set_categories(Reference(co, min_col=1, min_row=4, max_row=9)); db.add_chart(bc, "D21")
howto(wb, C, ["1. Collection: add each watch with its brand, reference, movement, case size, date bought, price, estimated value, box and papers, last service date and how often it should be serviced (0 for none). The next service date fills in: red when overdue, yellow within 6 months.",
              "2. Wrist log: note which watch you wore each day. Days worn fill in on the collection.",
              "3. Accuracy: set a watch to an exact time source, note how many seconds it's ahead or behind a few days later. Seconds per day and whether it's within your target (Settings) work out.",
              "4. Service history: record services, repairs, batteries and straps with cost.",
              "5. Dashboard: value, gain or loss, services due, most worn, servicing spend and accuracy by watch.",
              "6. The sample watches and brands are made up; replace them with your own."])
wb.save(OUT / "Watch-Collection-Service-Log.xlsx")

# 3. Baby name shortlist & voting
C = "D6336C"; title, header = kit(C); wb = Workbook(); nm = wb.active; nm.title = "Names"
title(nm, "Name shortlist", "Both parents score each name from 1 to 10. Vetoes knock a name out.")
header(nm, ["Name", "For", "Middle name idea", "Meaning / origin", "Parent 1 score", "Parent 2 score", "Veto?", "Nicknames", "Initials check", "Syllables", "Average", "Gap between you", "Rank", "Notes"], [14, 8, 14, 20, 10, 10, 7, 14, 10, 9, 9, 10, 7, 22])
NS = [("Olivia", "Girl", "Rose", "olive tree (Latin)", 8, 9, "", "Liv, Livvy", 3), ("Theo", "Boy", "James", "gift of God (Greek)", 9, 7, "", "", 2), ("Isla", "Girl", "Mae", "island (Scottish)", 7, 8, "", "", 2), ("Arthur", "Boy", "Lewis", "bear / noble (Celtic)", 6, 9, "", "Art, Artie", 2),
      ("Mila", "Girl", "Grace", "gracious, dear (Slavic)", 9, 6, "", "", 2), ("Leo", "Boy", "Francis", "lion (Latin)", 8, 8, "", "", 2), ("Ava", "Girl", "Louise", "life / bird (Latin)", 5, 7, "", "", 2), ("Finn", "Boy", "Oliver", "fair (Irish)", 7, 4, "Yes", "", 1),
      ("Rosa", "Girl", "Jane", "rose (Latin)", 7, 7, "", "Rosie", 2), ("Elias", "Boy", "Noah", "the Lord is my God (Hebrew)", 8, 6, "", "Eli", 3), ("Sage", "Either", "Alex", "wise (Latin)", 6, 8, "", "", 1)]
st = wb.create_sheet("Settings")
for i, (n, g, mid, mean, a, b, v, nick, syl) in enumerate(NS):
    r = 4 + i
    for c_, x in zip("ABCDEFGHJ", [n, g, mid, mean, a, b, v, nick, syl]): nm[f"{c_}{r}"] = x
for r in range(4, 204):
    for x in "ABCDEFGHJN": nm[f"{x}{r}"].fill = BLUE
    nm[f"I{r}"] = f'=IF(A{r}="","",UPPER(LEFT(A{r},1))&IF(C{r}="","",UPPER(LEFT(C{r},1)))&UPPER(LEFT(Settings!$B$4,1)))'
    nm[f"K{r}"] = f'=IF(OR(A{r}="",G{r}="Yes",E{r}="",F{r}=""),"",(E{r}+F{r})/2)'; nm[f"K{r}"].number_format = "0.0"
    nm[f"L{r}"] = f'=IF(OR(E{r}="",F{r}=""),"",ABS(E{r}-F{r}))'
    nm[f"O{r}"] = f'=IF(M{r}="","",B{r}&"-"&M{r})'
    nm[f"M{r}"] = f'=IF(K{r}="","",COUNTIFS(K$4:K$203,">"&K{r},B$4:B$203,B{r})+COUNTIFS(K$4:K$203,K{r},L$4:L$203,"<"&L{r},B$4:B$203,B{r})+1)'
dv(nm, '"Girl,Boy,Either"', "B4:B203"); dv(nm, '"Yes"', "G4:G203"); dv(nm, '"1,2,3,4,5,6,7,8,9,10"', "E4:F203")
nm.conditional_formatting.add("A4:N203", FR(formula=['$G4="Yes"'], font=Font(color="ADB5BD", strike=True)))
nm.conditional_formatting.add("K4:K203", ColorScaleRule(start_type="num", start_value=4, start_color="FFF0F6", end_type="num", end_value=10, end_color="F783AC"))
nm.conditional_formatting.add("M4:M203", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", fgColor="FFE066"), font=Font(bold=True)))
nm.conditional_formatting.add("I4:I203", FR(formula=['OR(I4="PIG",I4="BAD",I4="SAD",I4="ASS",I4="FAT",I4="RAT",I4="WEE",I4="POO",I4="DIE",I4="MAD",I4="BUM",I4="COW",I4="HAG",I4="OAF",I4="ZIT",I4="GAS",I4="FIB")'], fill=PatternFill("solid", fgColor="FFC9C9")))
title(st, "Settings", "Your surname, for the initials check and the full-name preview.")
inputs(st, [("Surname", "Sanders", "@"), ("Parent 1 name", "Parent 1", "@"), ("Parent 2 name", "Parent 2", "@"), ("Due date", today + dt.timedelta(days=120), "dd mmm yyyy")], start=4); st.column_dimensions["A"].width = 22; st.column_dimensions["B"].width = 16
nm["O3"] = "Lookup key"; hdr(nm, ["O3"], C); nm["E3"] = "=Settings!B5&\" score\""; nm["F3"] = "=Settings!B6&\" score\""
fl = wb.create_sheet("Say it out loud"); title(fl, "Say it out loud", "Full names of your top picks. Say them out loud, shout them across a park, write them on a card.")
header(fl, ["Rank", "Girl names", "Average", "Boy names", "Average", "Either", "Average"], [7, 30, 9, 30, 9, 30, 9], row=3, freeze=False)
for k in range(1, 11):
    r = 3 + k; fl[f"A{r}"] = k
    for col, avg, g in (("B", "C", "Girl"), ("D", "E", "Boy"), ("F", "G", "Either")):
        fl[f"{col}{r}"] = f'=IFERROR(INDEX(Names!$A$4:$A$203,MATCH("{g}-"&A{r},Names!$O$4:$O$203,0))&IFERROR(" "&INDEX(Names!$C$4:$C$203,MATCH("{g}-"&A{r},Names!$O$4:$O$203,0)),"")&" "&Settings!$B$4,"")'
        fl[f"{avg}{r}"] = f'=IFERROR(INDEX(Names!$K$4:$K$203,MATCH("{g}-"&A{r},Names!$O$4:$O$203,0)),"")'; fl[f"{avg}{r}"].number_format = "0.0"
ch = wb.create_sheet("Checklist"); title(ch, "Name checklist", "Questions to ask about each finalist.")
header(ch, ["Question", "Finalist 1", "Finalist 2", "Finalist 3"], [46, 14, 14, 14], row=3, freeze=False)
for i, q_ in enumerate(["Easy to spell?", "Easy to say (in both families' languages)?", "Works with our surname (no awkward rhyme or run-together sounds)?", "Initials don't spell anything embarrassing?", "Nice nickname options (and no bad ones)?", "Not too popular in our area / class?", "Sounds good shouted across a playground?", "Works for a baby, a child and an adult?", "Both of us love it (not just like it)?", "Fits with siblings' names?"]):
    ch[f"A{4 + i}"] = q_
    for x in "BCD": ch[f"{x}{4 + i}"].fill = BLUE
    dv(ch, '"Yes,No,Maybe"', f"B{4 + i}:D{4 + i}")
ch["A15"] = "Yes count"; ch["A15"].font = Font(bold=True)
for x in "BCD": ch[f"{x}15"] = f'=COUNTIF({x}4:{x}13,"Yes")'
ch["B3"].value = "Finalist 1 (type name)"
db = wb.create_sheet("Dashboard", 0); title(db, "Baby Name Dashboard", "Your shortlist at a glance.")
kpis(db, [("Names on the list", "=COUNTA(Names!A4:A203)", "0"), ("Vetoed", '=COUNTIF(Names!G4:G203,"Yes")', "0"), ("Top girl name", "='Say it out loud'!B4", "@"), ("Top boy name", "='Say it out loud'!D4", "@"),
          ("Top either name", "='Say it out loud'!F4", "@"), ("Names you agree on most (gap 0-1)", '=COUNTIFS(Names!L4:L203,"<=1",Names!G4:G203,"<>Yes")', "0"), ("Days to due date", "=Settings!B7-TODAY()", "0")], start=4, wa=34, wb_=28)
bc = BarChart(); bc.title = "Average score by name"; bc.type = "bar"; bc.height = 9; bc.width = 15; bc.legend = None
bc.add_data(Reference(nm, min_col=11, min_row=3, max_row=14), titles_from_data=True); bc.set_categories(Reference(nm, min_col=1, min_row=4, max_row=14)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Settings: type your surname, your names (for the score columns) and the due date.",
              "2. Names: add every name you're considering, whether it's for a girl, boy or either, a middle name idea and its meaning. Each parent scores it from 1 to 10, separately if you can. Type Yes under Veto to rule a name out (it's struck through).",
              "3. The average, the gap between your scores and a rank within girl, boy or either fill in; number 1 is highlighted. Ties go to the name you agree on most. The initials check turns red if the initials spell a rude word.",
              "4. Say it out loud: your top 10 full names in each group, with middle name and surname, to read aloud together.",
              "5. Checklist: run your three finalists through the questions.",
              "6. Dashboard: your top names and how many you agree on. The sample names are just examples; replace them with your own."])
wb.save(OUT / "Baby-Name-Shortlist-Planner.xlsx")

# 4. Sauna & cold plunge log
C = "0B7285"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Sessions"
title(lg, "Sauna & cold sessions", "One row per session: sauna, cold plunge, ice bath or cold shower.")
header(lg, ["Date", "Type", "Place", "Temperature (°C)", "Minutes", "Rounds", "Mood before (1-5)", "Mood after (1-5)", "Sleep that night (1-5)", "Notes", "Week", "Mood lift", "Heat minutes", "Cold minutes"], [12, 14, 12, 11, 8, 7, 10, 10, 11, 22, 9, 9, 9, 9])
TY = ["Sauna", "Steam room", "Infrared sauna", "Cold plunge", "Ice bath", "Cold shower", "Cold water swim"]; HEAT = TY[:3]; NL = 1500
d = today - dt.timedelta(days=84); i = 0
while d <= today:
    if random.random() < 0.55:
        for t in random.choice([["Sauna", "Cold plunge"], ["Sauna", "Cold plunge"], ["Cold shower"], ["Sauna", "Cold plunge", "Sauna", "Cold plunge"], ["Ice bath"], ["Infrared sauna", "Cold shower"]]):
            r = 4 + i; i += 1; hot = t in HEAT
            mb = random.randint(2, 4)
            for c_, x in zip("ABCDEFGHI", [d, t, random.choice(["Gym", "Home", "Spa", "Lake"]) if not hot else random.choice(["Gym", "Spa", "Home"]), random.choice([80, 85, 90, 95]) if t == "Sauna" else (random.choice([45, 50, 60]) if t != "Cold shower" and not hot else (random.choice([5, 8, 10, 12]) if not hot else 45)),
                                          random.choice([10, 12, 15, 20]) if hot else random.choice([2, 3, 3, 4, 5]), random.choice([1, 2, 3]) if hot else 1, mb, min(5, mb + random.choice([0, 1, 1, 2])), random.choice([3, 4, 4, 5])]): lg[f"{c_}{r}"] = x
    d += dt.timedelta(days=1)
for r in range(4, NL + 4):
    lg[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGHIJ": lg[f"{x}{r}"].fill = BLUE
    lg[f"K{r}"] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'; lg[f"K{r}"].number_format = "dd mmm"
    lg[f"L{r}"] = f'=IF(OR(G{r}="",H{r}=""),"",H{r}-G{r})'; lg[f"L{r}"].number_format = "+0;-0;0"
    lg[f"M{r}"] = f'=IF(OR(B{r}="Sauna",B{r}="Steam room",B{r}="Infrared sauna"),N(E{r})*MAX(1,N(F{r})),0)'
    lg[f"N{r}"] = f'=IF(OR(B{r}="",M{r}>0),0,N(E{r})*MAX(1,N(F{r})))'
dv(lg, '"' + ",".join(TY) + '"', f"B4:B{NL + 3}"); dv(lg, '"1,2,3,4,5"', f"G4:I{NL + 3}")
lg.conditional_formatting.add(f"A4:N{NL + 3}", FR(formula=['OR($B4="Cold plunge",$B4="Ice bath",$B4="Cold shower",$B4="Cold water swim")'], fill=PatternFill("solid", fgColor="E7F5FF")))
lg.conditional_formatting.add(f"A4:N{NL + 3}", FR(formula=['OR($B4="Sauna",$B4="Steam room",$B4="Infrared sauna")'], fill=PatternFill("solid", fgColor="FFF4E6")))
S = "Sessions!"
wk = wb.create_sheet("Weekly"); title(wk, "Weekly totals", "Heat and cold minutes each week, against the goals in Settings.")
header(wk, ["Week starting", "Sessions", "Heat minutes", "Cold minutes", "Avg mood lift", "Heat goal met?", "Cold goal met?"], [13, 9, 11, 11, 11, 12, 12], row=3, freeze=False)
w0 = today - dt.timedelta(days=today.weekday()) - dt.timedelta(weeks=11)
for k in range(12):
    r = 4 + k; wk[f"A{r}"] = w0 + dt.timedelta(weeks=k); wk[f"A{r}"].number_format = "dd mmm yyyy"
    wk[f"B{r}"] = f"=COUNTIF({S}$K$4:$K${NL + 3},A{r})"
    wk[f"C{r}"] = f"=SUMIFS({S}$M$4:$M${NL + 3},{S}$K$4:$K${NL + 3},A{r})"; wk[f"D{r}"] = f"=SUMIFS({S}$N$4:$N${NL + 3},{S}$K$4:$K${NL + 3},A{r})"
    wk[f"E{r}"] = f'=IFERROR(AVERAGEIFS({S}$L$4:$L${NL + 3},{S}$K$4:$K${NL + 3},A{r}),"")'; wk[f"E{r}"].number_format = "+0.0;-0.0;0.0"
    wk[f"F{r}"] = f'=IF(A{r}>TODAY(),"",IF(C{r}>=Settings!$B$4,"Yes","No"))'; wk[f"G{r}"] = f'=IF(A{r}>TODAY(),"",IF(D{r}>=Settings!$B$5,"Yes","No"))'
for x in "FG": wk.conditional_formatting.add(f"{x}4:{x}15", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="B2F2BB")))
ty = wb.create_sheet("By type"); title(ty, "By type", "Sessions, minutes and average mood lift for each type.")
header(ty, ["Type", "Sessions", "Total minutes", "Avg minutes", "Avg temp (°C)", "Avg mood lift", "Avg sleep"], [16, 9, 11, 10, 11, 11, 9], row=3, freeze=False)
for i, t in enumerate(TY):
    r = 4 + i; ty[f"A{r}"] = t; R = f"{S}$B$4:$B${NL + 3},A{r}"
    ty[f"B{r}"] = f"=COUNTIF({S}$B$4:$B${NL + 3},A{r})"; ty[f"C{r}"] = f"=SUMIFS({S}$E$4:$E${NL + 3},{R})"
    for c_, src, nf_ in (("D", "E", "0.0"), ("E", "D", "0"), ("F", "L", "+0.0;-0.0;0.0"), ("G", "I", "0.0")):
        ty[f"{c_}{r}"] = f'=IFERROR(AVERAGEIFS({S}${src}$4:${src}${NL + 3},{R}),"")'; ty[f"{c_}{r}"].number_format = nf_
se = wb.create_sheet("Settings"); title(se, "Settings", "Weekly goals. A common target is about 57 minutes of sauna and 11 minutes of cold a week, spread over a few sessions; choose what suits you.")
inputs(se, [("Heat minutes per week goal", 57, "0"), ("Cold minutes per week goal", 11, "0")], start=4); se.column_dimensions["A"].width = 30
db = wb.create_sheet("Dashboard", 0); title(db, "Sauna & Cold Dashboard", "How often, how long and how you feel afterwards.")
kpis(db, [("Sessions logged", f"=COUNT({S}A4:A{NL + 3})", "0"), ("Heat minutes (total)", f"=SUM({S}M4:M{NL + 3})", "0"), ("Cold minutes (total)", f"=SUM({S}N4:N{NL + 3})", "0"),
          ("Heat minutes this week", f'=SUMIFS({S}M4:M{NL + 3},{S}A4:A{NL + 3},">="&TODAY()-WEEKDAY(TODAY(),2)+1)', "0"), ("Cold minutes this week", f'=SUMIFS({S}N4:N{NL + 3},{S}A4:A{NL + 3},">="&TODAY()-WEEKDAY(TODAY(),2)+1)', "0"),
          ("Average mood lift", f'=IFERROR(AVERAGE({S}L4:L{NL + 3}),"")', "+0.0;-0.0;0.0"), ("Best type for mood", '=IFERROR(INDEX(\'By type\'!A4:A10,MATCH(MAX(\'By type\'!F4:F10),\'By type\'!F4:F10,0)),"")', "@"),
          ("Avg sleep after a session", f'=IFERROR(AVERAGE({S}I4:I{NL + 3}),"")', "0.0"), ("Weeks heat goal met (of 12)", '=COUNTIF(Weekly!F4:F15,"Yes")', "0"), ("Weeks cold goal met (of 12)", '=COUNTIF(Weekly!G4:G15,"Yes")', "0")], start=4, wa=30, wb_=16)
bc = BarChart(); bc.title = "Heat and cold minutes per week"; bc.height = 8; bc.width = 16
bc.add_data(Reference(wk, min_col=3, max_col=4, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=15)); db.add_chart(bc, "D4")
b2 = BarChart(); b2.title = "Average mood lift by type"; b2.type = "bar"; b2.height = 7; b2.width = 16; b2.legend = None
b2.add_data(Reference(ty, min_col=6, min_row=3, max_row=10), titles_from_data=True); b2.set_categories(Reference(ty, min_col=1, min_row=4, max_row=10)); db.add_chart(b2, "D21")
howto(wb, C, ["1. Sessions: add a row for every sauna, steam, cold plunge, ice bath, cold shower or cold swim, with temperature, minutes, rounds and your mood before and after (1 to 5). Rate your sleep that night if you like. Hot rows are orange, cold rows blue.",
              "2. Heat and cold minutes (minutes × rounds), the week and your mood lift fill in.",
              "3. Weekly: heat and cold minutes per week against your goals (Settings). Change the first week date in A4 to move the window.",
              "4. By type: which sessions you do most and which lift your mood the most.",
              "5. Dashboard: totals, this week's minutes, average mood lift, best type and weeks you hit your goals.",
              "6. Safety first: stay hydrated, start short, never plunge alone, and check with a doctor if you have heart or blood pressure problems. The sample log is made up."])
wb.save(OUT / "Sauna-Cold-Plunge-Log.xlsx")

# 5. Pomodoro focus tracker
C = "E03131"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Focus log"
title(lg, "Focus log", "One row per focus block. Pomodoros and focus hours work out.")
header(lg, ["Date", "Start time", "Project", "Task", "Minutes focused", "Interruptions", "Focus quality (1-5)", "Done?", "Pomodoros", "Week", "Hour", "Day"], [12, 9, 14, 24, 10, 11, 11, 7, 10, 9, 7, 7])
PR = ["Study", "Work project", "Writing", "Side project", "Admin", "Reading"]; TK = {"Study": ["Revise chapter", "Practice questions", "Flashcards"], "Work project": ["Report draft", "Slides", "Data analysis"], "Writing": ["Blog post", "Chapter draft", "Edit"], "Side project": ["Build feature", "Design", "Bug fixing"], "Admin": ["Emails", "Invoices", "Planning"], "Reading": ["Non-fiction", "Articles"]}
NL = 3000; d = today - dt.timedelta(days=42); i = 0
while d <= today:
    if d.weekday() < 5 or random.random() < 0.3:
        t0 = random.choice([8, 9, 9, 10, 14, 19, 20])
        for b in range(random.randint(2, 7)):
            p = random.choice(PR); r = 4 + i; i += 1; mins = random.choice([25, 25, 25, 50, 20, 45])
            hh = min(21, t0 + b * (mins + 5) // 60); q_ = max(1, min(5, round(4.6 - 0.15 * abs(hh - 9.5) + random.uniform(-1, 0.8))))
            for c_, x in zip("ABCDEFGH", [d, dt.time(hh, (b * 30) % 60), p, random.choice(TK[p]), mins, random.choice([0, 0, 0, 1, 1, 2, 3]), q_, random.choice(["Yes", "Yes", "No"])]): lg[f"{c_}{r}"] = x
    d += dt.timedelta(days=1)
for r in range(4, NL + 4):
    lg[f"A{r}"].number_format = "dd mmm yyyy"; lg[f"B{r}"].number_format = "hh:mm"
    for x in "ABCDEFGH": lg[f"{x}{r}"].fill = BLUE
    lg[f"I{r}"] = f'=IF(N(E{r})=0,"",ROUND(E{r}/Settings!$B$4,1))'
    lg[f"J{r}"] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'; lg[f"J{r}"].number_format = "dd mmm"
    lg[f"K{r}"] = f'=IF(B{r}="","",HOUR(B{r}))'; lg[f"L{r}"] = f'=IF(A{r}="","",{wkday(f"A{r}")})'
dv(lg, "=Settings!$D$4:$D$23", f"C4:C{NL + 3}"); dv(lg, '"1,2,3,4,5"', f"G4:G{NL + 3}"); dv(lg, '"Yes,No"', f"H4:H{NL + 3}")
lg.conditional_formatting.add(f"G4:G{NL + 3}", ColorScaleRule(start_type="num", start_value=1, start_color="FFF5F5", end_type="num", end_value=5, end_color="FF8787"))
se = wb.create_sheet("Settings"); title(se, "Settings", "Your focus block length, goals and projects.")
inputs(se, [("Minutes per pomodoro", 25, "0"), ("Daily focus goal (hours)", 3, "0.0"), ("Weekly focus goal (hours)", 15, "0.0")], start=4); se.column_dimensions["A"].width = 28
se["D3"] = "Projects"; se["D3"].font = Font(bold=True); se.column_dimensions["D"].width = 18
for i in range(20):
    se[f"D{4 + i}"].fill = BLUE
    if i < len(PR): se[f"D{4 + i}"] = PR[i]
F_ = "'Focus log'!"
dy = wb.create_sheet("Daily"); title(dy, "Daily focus", "Last 28 days.")
header(dy, ["Date", "Day", "Blocks", "Focus hours", "Pomodoros", "Avg quality", "Goal met?"], [12, 7, 8, 11, 10, 10, 10], row=3, freeze=False)
for k in range(28):
    r = 4 + k; dy[f"A{r}"] = f"=TODAY()-{27 - k}"; dy[f"A{r}"].number_format = "dd mmm"
    dy[f"B{r}"] = f"={wkday(f'A{r}')}"
    dy[f"C{r}"] = f"=COUNTIF({F_}$A$4:$A${NL + 3},A{r})"
    dy[f"D{r}"] = f"=SUMIFS({F_}$E$4:$E${NL + 3},{F_}$A$4:$A${NL + 3},A{r})/60"; dy[f"D{r}"].number_format = "0.0"
    dy[f"E{r}"] = f"=SUMIFS({F_}$I$4:$I${NL + 3},{F_}$A$4:$A${NL + 3},A{r})"; dy[f"E{r}"].number_format = "0.0"
    dy[f"F{r}"] = f'=IFERROR(AVERAGEIFS({F_}$G$4:$G${NL + 3},{F_}$A$4:$A${NL + 3},A{r}),"")'; dy[f"F{r}"].number_format = "0.0"
    dy[f"G{r}"] = f'=IF(D{r}>=Settings!$B$5,"Yes",IF(C{r}=0,"","No"))'
dy.conditional_formatting.add("G4:G31", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="B2F2BB")))
dy.conditional_formatting.add("D4:D31", DataBarRule(start_type="num", start_value=0, end_type="max", color="FF8787"))
pj = wb.create_sheet("By project"); title(pj, "By project", "Where your focus time goes.")
header(pj, ["Project", "Blocks", "Hours", "Avg quality", "Avg interruptions", "Tasks done"], [16, 8, 9, 10, 13, 10], row=3, freeze=False)
for i in range(20):
    r = 4 + i; pj[f"A{r}"] = f'=IF(Settings!D{4 + i}="","",Settings!D{4 + i})'; R = f"{F_}$C$4:$C${NL + 3},A{r}"
    pj[f"B{r}"] = f'=IF(A{r}="","",COUNTIF({F_}$C$4:$C${NL + 3},A{r}))'; pj[f"C{r}"] = f'=IF(A{r}="","",SUMIFS({F_}$E$4:$E${NL + 3},{R})/60)'; pj[f"C{r}"].number_format = "0.0"
    pj[f"D{r}"] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS({F_}$G$4:$G${NL + 3},{R}),""))'; pj[f"D{r}"].number_format = "0.0"
    pj[f"E{r}"] = f'=IF(A{r}="","",IFERROR(AVERAGEIFS({F_}$F$4:$F${NL + 3},{R}),""))'; pj[f"E{r}"].number_format = "0.0"
    pj[f"F{r}"] = f'=IF(A{r}="","",COUNTIFS({R},{F_}$H$4:$H${NL + 3},"Yes"))'
hr = wb.create_sheet("Best hours"); title(hr, "Best hours", "When you focus best: average quality and total hours by start hour and weekday.")
header(hr, ["Start hour", "Blocks", "Hours", "Avg quality", "Counted (5+ blocks)"], [10, 8, 9, 10, 12], row=3, freeze=False)
for k in range(6, 24):
    r = 4 + k - 6; hr[f"A{r}"] = k
    hr[f"B{r}"] = f"=COUNTIF({F_}$K$4:$K${NL + 3},A{r})"; hr[f"C{r}"] = f"=SUMIFS({F_}$E$4:$E${NL + 3},{F_}$K$4:$K${NL + 3},A{r})/60"; hr[f"C{r}"].number_format = "0.0"
    hr[f"D{r}"] = f'=IFERROR(AVERAGEIFS({F_}$G$4:$G${NL + 3},{F_}$K$4:$K${NL + 3},A{r}),"")'; hr[f"D{r}"].number_format = "0.0"
    hr[f"E{r}"] = f'=IF(B{r}<5,"",D{r})'
hr["G3"] = "Weekday"; hr["H3"] = "Hours"; hr["I3"] = "Avg quality"; hdr(hr, ["G3", "H3", "I3"], C)
for i, w in enumerate(WD7):
    r = 4 + i; hr[f"G{r}"] = w; hr[f"H{r}"] = f"=SUMIFS({F_}$E$4:$E${NL + 3},{F_}$L$4:$L${NL + 3},G{r})/60"; hr[f"H{r}"].number_format = "0.0"
    hr[f"I{r}"] = f'=IFERROR(AVERAGEIFS({F_}$G$4:$G${NL + 3},{F_}$L$4:$L${NL + 3},G{r}),"")'; hr[f"I{r}"].number_format = "0.0"
hr.conditional_formatting.add("D4:D21", ColorScaleRule(start_type="min", start_color="FFFFFF", end_type="max", end_color="FF8787"))
db = wb.create_sheet("Dashboard", 0); title(db, "Focus Dashboard", "Pomodoros, focus hours and when you work best.")
TW = f'{F_}$A$4:$A${NL + 3},">="&TODAY()-WEEKDAY(TODAY(),2)+1'
kpis(db, [("Focus hours today", f"=SUMIFS({F_}$E$4:$E${NL + 3},{F_}$A$4:$A${NL + 3},TODAY())/60", "0.0"), ("Daily goal (hours)", "=Settings!B5", "0.0"), ("Focus hours this week", f"=SUMIFS({F_}$E$4:$E${NL + 3},{TW})/60", "0.0"), ("Weekly goal (hours)", "=Settings!B6", "0.0"),
          ("Pomodoros this week", f"=SUMIFS({F_}$I$4:$I${NL + 3},{TW})", "0"), ("Total focus hours", f"=SUM({F_}E4:E{NL + 3})/60", "0.0"), ("Days goal met (last 28)", '=COUNTIF(Daily!G4:G31,"Yes")', "0"),
          ("Top project", '=IFERROR(INDEX(\'By project\'!A4:A23,MATCH(MAX(\'By project\'!C4:C23),\'By project\'!C4:C23,0)),"")', "@"), ("Best start hour (quality)", '=IFERROR(INDEX(\'Best hours\'!A4:A21,MATCH(MAX(\'Best hours\'!E4:E21),\'Best hours\'!E4:E21,0))&":00","")', "@"),
          ("Avg interruptions per block", f'=IFERROR(AVERAGE({F_}F4:F{NL + 3}),"")', "0.0")], start=4, wa=30, wb_=16)
db.conditional_formatting.add("B6", FR(formula=["B6>=B7"], fill=PatternFill("solid", fgColor="B2F2BB")))
db.conditional_formatting.add("B4", FR(formula=["B4>=B5"], fill=PatternFill("solid", fgColor="B2F2BB")))
bc = BarChart(); bc.title = "Focus hours, last 28 days"; bc.height = 8; bc.width = 16; bc.legend = None
bc.add_data(Reference(dy, min_col=4, min_row=3, max_row=31), titles_from_data=True); bc.set_categories(Reference(dy, min_col=1, min_row=4, max_row=31)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Hours by project"; pc.height = 8; pc.width = 12
pc.add_data(Reference(pj, min_col=3, min_row=3, max_row=9), titles_from_data=True); pc.set_categories(Reference(pj, min_col=1, min_row=4, max_row=9)); db.add_chart(pc, "D21")
howto(wb, C, ["1. Settings: set your pomodoro length (25 minutes is classic), daily and weekly focus goals, and list your projects.",
              "2. Focus log: after each focus block, add the date, start time, project, task, minutes focused, interruptions, how focused you felt (1-5) and whether the task got done. Pomodoros work out.",
              "3. Daily: focus hours for the last 28 days against your daily goal.",
              "4. By project: where your time goes. Best hours: the start hours and weekdays when your focus quality is highest, so you can plan deep work then.",
              "5. Dashboard: today's and this week's focus hours against your goals (green when met), pomodoros, top project, best hour and interruptions.",
              "6. Tip: 25 minutes on, 5 off; after four pomodoros take a longer break. The sample log is made up; delete it and add your own."])
wb.save(OUT / "Pomodoro-Focus-Tracker.xlsx")
