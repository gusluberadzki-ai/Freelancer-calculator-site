"""Round 48 spreadsheet products into products/. Run: python3 make_batch43.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(48); import math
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

# 1. Whisky tasting & collection
C = "8B5A2B"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "My bottles", "Every bottle: what you paid, how much is left and your tasting score.")
header(co, ["Whisky", "Distillery / brand", "Region / country", "Style", "Age (years)", "ABV %", "Size (cl)", "Price paid", "Bought", "Opened", "% left", "Est. value", "Status", "Tastings", "Avg score /100", "Cost per cl", "Value of what's left"], [20, 16, 14, 12, 8, 7, 8, 9, 11, 11, 7, 9, 10, 8, 10, 9, 11])
STY = ["Single malt", "Blended", "Blended malt", "Single grain", "Bourbon", "Rye", "Irish pot still", "Japanese", "Other"]; STS = ["Open", "Sealed", "Finished", "Wishlist"]
WK = [("Glen Arrow 12", "Glen Arrow", "Speyside", "Single malt", 12, 40, 70, 45), ("Islay Smoke 10", "Port Ashen", "Islay", "Single malt", 10, 46, 70, 52), ("Highland Reserve 15", "Ben Cairn", "Highlands", "Single malt", 15, 43, 70, 78),
      ("Old Crossing", "Crossing Co", "Kentucky", "Bourbon", "", 45, 70, 35), ("Copper Still Rye", "Copper Still", "Indiana", "Rye", "", 50, 70, 48), ("Harbour Blend", "Harbour", "Scotland", "Blended", "", 40, 70, 24),
      ("Mizu 12", "Mizu", "Japan", "Japanese", 12, 43, 70, 95), ("Fourleaf Pot Still", "Fourleaf", "Ireland", "Irish pot still", "", 40, 70, 55), ("Cask Strength 8", "Ben Cairn", "Highlands", "Single malt", 8, 58.4, 70, 68)]
for i, row in enumerate(WK):
    r = 4 + i
    for c_, x in zip("ABCDEFGH", row): co[f"{c_}{r}"] = x
    co[f"I{r}"] = today - dt.timedelta(days=random.randint(90, 900))
    st_ = "Sealed" if i in (2, 8) else ("Finished" if i == 5 else "Open")
    co[f"M{r}"] = st_
    if st_ != "Sealed": co[f"J{r}"] = co[f"I{r}"].value + dt.timedelta(days=random.randint(5, 60))
    co[f"K{r}"] = {"Open": random.choice([0.2, 0.4, 0.6, 0.75]), "Sealed": 1, "Finished": 0}[st_]
    co[f"L{r}"] = round(row[7] * random.choice([0.9, 1, 1.1, 1.3]))
TL = "Tastings!"; NT = 1000
for r in range(4, 204):
    for x in "ABCDEFGHIJKLM": co[f"{x}{r}"].fill = BLUE
    for x in "IJ": co[f"{x}{r}"].number_format = "dd mmm yyyy"
    for x in "HLPQ": co[f"{x}{r}"].number_format = M
    co[f"K{r}"].number_format = "0%"
    co[f"N{r}"] = f'=IF(A{r}="","",COUNTIF({TL}$B$4:$B${NT + 3},A{r}))'
    co[f"O{r}"] = f'=IF(N(N{r})=0,"",AVERAGEIFS({TL}$I$4:$I${NT + 3},{TL}$B$4:$B${NT + 3},A{r}))'; co[f"O{r}"].number_format = "0"
    co[f"P{r}"] = f'=IF(OR(N(H{r})=0,N(G{r})=0),"",H{r}/G{r})'
    co[f"Q{r}"] = f'=IF(OR(N(L{r})=0,K{r}=""),"",L{r}*K{r})'
dv(co, '"' + ",".join(STY) + '"', "D4:D203"); dv(co, '"' + ",".join(STS) + '"', "M4:M203")
co.conditional_formatting.add("K4:K203", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="D9A066"))
co.conditional_formatting.add("A4:Q203", FR(formula=['$M4="Finished"'], font=Font(color="ADB5BD")))
co.conditional_formatting.add("O4:O203", ColorScaleRule(start_type="num", start_value=70, start_color="FFF4E6", end_type="num", end_value=95, end_color="F59F00"))
ts = wb.create_sheet("Tastings"); title(ts, "Tasting notes", "One row per dram. Score each part out of 25; the total is out of 100.")
header(ts, ["Date", "Whisky", "Neat / water / ice", "Nose (aroma)", "Palate (taste)", "Finish", "Nose /25", "Palate + Finish + Balance (/75)", "Score /100", "Would buy again?"], [12, 20, 12, 22, 22, 16, 9, 12, 10, 10])
NOSE = ["honey, vanilla, pear", "peat smoke, iodine, lemon", "sherry, dried fruit, oak", "caramel, cherry, spice", "rye spice, mint, pepper", "malt, apple, toffee", "sandalwood, citrus, honey", "green apple, cream, spice"]
PAL = ["sweet, creamy, malty", "smoky, salty, oily", "rich, nutty, raisin", "vanilla, cinnamon, corn", "spicy, dry, herbal", "light, fruity", "silky, floral, oak", "spicy, creamy, fruity"]
opened = [w for k, w in enumerate(WK) if k not in (2, 8)]
for i in range(26):
    w = random.choice(opened); r = 4 + i; k = WK.index(w) % 8
    ts[f"A{r}"] = today - dt.timedelta(days=random.randint(1, 200)); ts[f"B{r}"] = w[0]; ts[f"C{r}"] = random.choice(["Neat", "Neat", "Drop of water", "Ice"])
    ts[f"D{r}"] = NOSE[k]; ts[f"E{r}"] = PAL[k]; ts[f"F{r}"] = random.choice(["short", "medium", "long", "long, warming"])
    base = {0: 84, 1: 90, 3: 80, 4: 83, 5: 74, 6: 91, 7: 86}.get(WK.index(w), 82); tot = base + random.randint(-3, 3)
    n_ = min(25, round(tot / 4) + random.choice([-1, 0, 1])); ts[f"G{r}"] = n_; ts[f"H{r}"] = tot - n_; ts[f"J{r}"] = random.choice(["Yes", "Yes", "Maybe", "No"])
for r in range(4, NT + 4):
    for x in "ABCDEFGHJ": ts[f"{x}{r}"].fill = BLUE
    ts[f"A{r}"].number_format = "dd mmm yyyy"
    ts[f"I{r}"] = f'=IF(OR(G{r}="",H{r}=""),"",MIN(100,G{r}+H{r}))'
dv(ts, "=Collection!$A$4:$A$203", f"B4:B{NT + 3}"); dv(ts, '"Neat,Drop of water,Ice,In a cocktail"', f"C4:C{NT + 3}"); dv(ts, '"Yes,Maybe,No"', f"J4:J{NT + 3}")
ts.conditional_formatting.add(f"I4:I{NT + 3}", ColorScaleRule(start_type="num", start_value=70, start_color="FFF4E6", end_type="num", end_value=95, end_color="F59F00"))
bs = wb.create_sheet("By style"); title(bs, "By style", "Bottles, spend and average score by style.")
header(bs, ["Style", "Bottles", "Spent", "Avg score"], [16, 8, 10, 10], row=3, freeze=False)
for i, s_ in enumerate(STY):
    r = 4 + i; bs[f"A{r}"] = s_; bs[f"B{r}"] = f'=COUNTIFS(Collection!$D$4:$D$203,A{r},Collection!$M$4:$M$203,"<>Wishlist")'
    bs[f"C{r}"] = f'=SUMIFS(Collection!$H$4:$H$203,Collection!$D$4:$D$203,A{r},Collection!$M$4:$M$203,"<>Wishlist")'; bs[f"C{r}"].number_format = M
    bs[f"D{r}"] = f'=IFERROR(AVERAGEIFS(Collection!$O$4:$O$203,Collection!$D$4:$D$203,A{r}),"")'; bs[f"D{r}"].number_format = "0"
db = wb.create_sheet("Dashboard", 0); title(db, "Whisky Dashboard", "Your shelf, your spend and your favourites.")
NW_ = 'Collection!$M$4:$M$203,"<>Wishlist"'
kpis(db, [("Bottles (not wishlist)", f'=COUNTIFS(Collection!$A$4:$A$203,"<>",{NW_})', "0"), ("Open bottles", '=COUNTIF(Collection!M4:M203,"Open")', "0"), ("Sealed bottles", '=COUNTIF(Collection!M4:M203,"Sealed")', "0"),
          ("Total spent", f"=SUMIFS(Collection!$H$4:$H$203,{NW_})", M), ("Value of what's left", "=SUM(Collection!Q4:Q203)", M), ("Tastings logged", f"=COUNT({TL}A4:A{NT + 3})", "0"),
          ("Top rated", '=IFERROR(INDEX(Collection!A4:A203,MATCH(MAX(Collection!O4:O203),Collection!O4:O203,0)),"")', "@"), ("Average score", f'=IFERROR(AVERAGE({TL}I4:I{NT + 3}),"")', "0"),
          ("Running low (under 25%)", '=COUNTIFS(Collection!M4:M203,"Open",Collection!K4:K203,"<0.25")', "0"), ("Favourite style", '=IFERROR(INDEX(\'By style\'!A4:A12,MATCH(MAX(\'By style\'!D4:D12),\'By style\'!D4:D12,0)),"")', "@")], start=4, wa=28, wb_=22)
bc = BarChart(); bc.title = "Average score per bottle"; bc.type = "bar"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(co, min_col=15, min_row=3, max_row=12), titles_from_data=True); bc.set_categories(Reference(co, min_col=1, min_row=4, max_row=12)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Spend by style"; pc.height = 8; pc.width = 12
pc.add_data(Reference(bs, min_col=3, min_row=3, max_row=12), titles_from_data=True); pc.set_categories(Reference(bs, min_col=1, min_row=4, max_row=12)); db.add_chart(pc, "D21")
howto(wb, C, ["1. Collection: add each bottle with brand, region, style, age, ABV, size, price, dates bought and opened, roughly how much is left, your estimate of value and status (open, sealed, finished, wishlist).",
              "2. Tastings: each time you try a dram, note how you drank it, nose, palate and finish, then score the nose out of 25 and palate + finish + balance out of 75. The score out of 100 works out.",
              "3. The collection shows how many times you've tasted each bottle, its average score, cost per cl and the value of what's left.",
              "4. By style and Dashboard: bottles, spend, value left, top rated bottle, favourite style and bottles running low.",
              "5. Works for any spirit you collect: whisky, whiskey, rum or gin. Please drink responsibly.",
              "6. The sample bottles and brands are made up; replace them with your own."])
wb.save(OUT / "Whisky-Tasting-Collection-Log.xlsx")

# 2. Comic & manga collection
C = "1971C2"; title, header = kit(C); wb = Workbook(); co = wb.active; co.title = "Collection"
title(co, "My comics & manga", "One row per issue or volume. Series totals and gaps work out on the Series tab.")
header(co, ["Series", "Issue / volume", "Title", "Publisher", "Format", "Year", "Condition", "Graded?", "Grade", "Price paid", "Est. value", "Read?", "Storage", "Gain / loss"], [20, 9, 20, 13, 11, 7, 10, 8, 7, 9, 9, 7, 11, 10])
FM = ["Single issue", "Manga volume", "Trade paperback", "Hardcover", "Omnibus", "Graphic novel", "Digital"]; CD = ["Mint", "Near mint", "Very fine", "Fine", "Good", "Fair", "Poor"]
SR = [("Star Voyager", "Nova Comics", "Single issue", 12, 4.5, 2019), ("Blade of Dawn", "Kumo Press", "Manga volume", 14, 9.5, 2017), ("Night Watch", "Nova Comics", "Trade paperback", 5, 18, 2015), ("Ocean Academy", "Kumo Press", "Manga volume", 9, 9.5, 2021), ("The Iron Fox", "Redline", "Single issue", 8, 4, 2022)]
rows = []
for s_, pub, fm, n, pr, yr in SR:
    have = sorted(random.sample(range(1, n + 3), n - random.choice([0, 1, 2])))
    for k in have: rows.append((s_, k, f"{s_} #{k}" if fm == "Single issue" else f"{s_} Vol. {k}", pub, fm, yr + (k - 1) // (12 if fm == "Single issue" else 3), random.choice(CD[:4]), "Yes" if (s_ == "Star Voyager" and k == 1) else "No", 9.4 if (s_ == "Star Voyager" and k == 1) else "", pr, round(pr * random.choice([0.8, 1, 1, 1.2, 1.5]) + (60 if (s_ == "Star Voyager" and k == 1) else 0), 2), random.choice(["Yes", "Yes", "No"]), random.choice(["Box A", "Box B", "Shelf 1", "Shelf 2"])))
for i, row in enumerate(rows):
    for c_, x in zip("ABCDEFGHIJKLM", row): co[f"{c_}{4 + i}"] = x
NR = 2000
for r in range(4, NR + 4):
    for x in "ABCDEFGHIJKLM": co[f"{x}{r}"].fill = BLUE
    for x in "JKN": co[f"{x}{r}"].number_format = M
    co[f"N{r}"] = f'=IF(OR(N(J{r})=0,N(K{r})=0),"",K{r}-J{r})'
dv(co, '"' + ",".join(FM) + '"', f"E4:E{NR + 3}"); dv(co, '"' + ",".join(CD) + '"', f"G4:G{NR + 3}"); dv(co, '"Yes,No"', f"H4:H{NR + 3}"); dv(co, '"Yes,No"', f"L4:L{NR + 3}")
co.conditional_formatting.add(f"A4:N{NR + 3}", FR(formula=['$L4="No"'], fill=PatternFill("solid", fgColor="FFF9DB")))
se = wb.create_sheet("Series"); title(se, "Series", "Type each series and how many issues or volumes it has so far. Owned, missing and unread work out.")
header(se, ["Series", "Total issues / volumes out", "Owned", "Missing", "Complete %", "Unread", "Spent", "Est. value", "Next to buy (first missing)"], [20, 14, 8, 8, 10, 8, 10, 10, 14], row=3, freeze=False)
CL = "Collection!"
for i in range(40):
    r = 4 + i
    if i < len(SR): se[f"A{r}"] = SR[i][0]; se[f"B{r}"] = SR[i][3] + 2
    for x in "AB": se[f"{x}{r}"].fill = BLUE
    se[f"C{r}"] = f'=IF(A{r}="","",COUNTIF({CL}$A$4:$A${NR + 3},A{r}))'
    se[f"D{r}"] = f'=IF(OR(A{r}="",B{r}=""),"",MAX(0,B{r}-C{r}))'
    se[f"E{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",MIN(1,C{r}/B{r}))'; se[f"E{r}"].number_format = "0%"
    se[f"F{r}"] = f'=IF(A{r}="","",COUNTIFS({CL}$A$4:$A${NR + 3},A{r},{CL}$L$4:$L${NR + 3},"No"))'
    se[f"G{r}"] = f'=IF(A{r}="","",SUMIFS({CL}$J$4:$J${NR + 3},{CL}$A$4:$A${NR + 3},A{r}))'; se[f"G{r}"].number_format = M
    se[f"H{r}"] = f'=IF(A{r}="","",SUMIFS({CL}$K$4:$K${NR + 3},{CL}$A$4:$A${NR + 3},A{r}))'; se[f"H{r}"].number_format = M
    se[f"I{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",IFERROR(INDEX(Gaps!$A$4:$A$203,MATCH(0,INDEX(Gaps!{L(2 + i)}$4:{L(2 + i)}$203,0),0)),"complete"))' if i < 25 else ""
se.conditional_formatting.add("E4:E43", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="74C0FC"))
ga = wb.create_sheet("Gaps"); title(ga, "Gap finder", "1 = owned, 0 = missing, for issue numbers 1 to 200 of the first 25 series on the Series tab.")
ga["A3"] = "Issue"; hdr(ga, ["A3"], C)
for i in range(25):
    col = L(2 + i); ga[f"{col}3"] = f'=IF(Series!A{4 + i}="","",Series!A{4 + i})'; hdr(ga, [f"{col}3"], C); ga.column_dimensions[col].width = 10
for k in range(1, 201):
    r = 3 + k; ga[f"A{r}"] = k
    for i in range(25):
        col = L(2 + i)
        ga[f"{col}{r}"] = f'=IF(OR(Series!$A${4 + i}="",A{r}>N(Series!$B${4 + i})),"",IF(COUNTIFS({CL}$A$4:$A${NR + 3},Series!$A${4 + i},{CL}$B$4:$B${NR + 3},A{r})>0,1,0))'
ga.conditional_formatting.add("B4:Z203", CellIsRule(operator="equal", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
ga.conditional_formatting.add("B4:Z203", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", fgColor="B2F2BB")))
wl = wb.create_sheet("Wishlist"); title(wl, "Wishlist & pull list", "Issues to buy, pre-orders and release dates.")
header(wl, ["Series", "Issue / volume", "Release date", "Price", "Where", "Pre-ordered?", "Got it?"], [20, 9, 12, 9, 14, 10, 8])
for i, (s_, k, dd, p) in enumerate([("Blade of Dawn", 15, 20, 9.5), ("Ocean Academy", 10, 45, 9.5), ("The Iron Fox", 9, 10, 4)]):
    r = 4 + i; wl[f"A{r}"] = s_; wl[f"B{r}"] = k; wl[f"C{r}"] = today + dt.timedelta(days=dd); wl[f"D{r}"] = p; wl[f"E{r}"] = "Local shop"; wl[f"F{r}"] = "Yes"
for r in range(4, 204):
    for x in "ABCDEFG": wl[f"{x}{r}"].fill = BLUE
    wl[f"C{r}"].number_format = "dd mmm yyyy"; wl[f"D{r}"].number_format = M
dv(wl, '"Yes,No"', "F4:G203")
wl.conditional_formatting.add("A4:G203", FR(formula=['AND($C4<>"",$C4-TODAY()<=14,$C4>=TODAY(),$G4<>"Yes")'], fill=PatternFill("solid", fgColor="FFE066")))
db = wb.create_sheet("Dashboard", 0); title(db, "Comic & Manga Dashboard", "Your collection, series progress and reading backlog.")
kpis(db, [("Issues / volumes owned", f'=COUNTA({CL}A4:A{NR + 3})', "0"), ("Series tracked", '=COUNTA(Series!A4:A43)', "0"), ("Complete series", '=COUNTIF(Series!E4:E43,1)', "0"), ("Missing issues (all series)", "=SUM(Series!D4:D43)", "0"),
          ("Unread (backlog)", f'=COUNTIF({CL}L4:L{NR + 3},"No")', "0"), ("Total spent", f"=SUM({CL}J4:J{NR + 3})", M), ("Estimated value", f"=SUM({CL}K4:K{NR + 3})", M), ("Gain / loss", "=B10-B9", M),
          ("Graded copies", f'=COUNTIF({CL}H4:H{NR + 3},"Yes")', "0"), ("Releases in the next 14 days", '=COUNTIFS(Wishlist!C4:C203,">="&TODAY(),Wishlist!C4:C203,"<="&TODAY()+14,Wishlist!G4:G203,"<>Yes")', "0")], start=4, wa=30, wb_=16)
bc = BarChart(); bc.title = "Owned vs missing by series"; bc.type = "bar"; bc.grouping = "stacked"; bc.overlap = 100; bc.height = 8; bc.width = 15
bc.add_data(Reference(se, min_col=3, max_col=4, min_row=3, max_row=8), titles_from_data=True); bc.set_categories(Reference(se, min_col=1, min_row=4, max_row=8)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Collection: add each issue or volume with its series, number, title, publisher, format, year, condition, grade (if slabbed), price paid, estimated value, whether you've read it and where it's stored. Unread rows are yellow.",
              "2. Series: type each series name and how many issues or volumes are out so far. Owned, missing, % complete, unread, spend, value and the next issue to buy fill in.",
              "3. Gaps: a grid for the first 25 series showing which issue numbers you own (green) and which are missing (red).",
              "4. Wishlist & pull list: upcoming releases and pre-orders; anything out in the next 14 days turns yellow.",
              "5. Dashboard: collection size, complete series, missing issues, reading backlog, spend vs value and upcoming releases.",
              "6. Works for comics, manga, graphic novels or any numbered series. The sample series are made up."])
wb.save(OUT / "Comic-Manga-Collection-Tracker.xlsx")

# 3. Camera gear inventory
C = "212529"; title, header = kit(C); wb = Workbook(); gi = wb.active; gi.title = "Gear"
title(gi, "Camera gear", "Bodies, lenses and accessories: serial numbers for insurance, value and use.")
header(gi, ["Item", "Type", "Brand", "Model", "Serial number", "Bought", "Price paid", "Est. value now", "Condition", "Insured?", "Shutter count", "Last cleaned / serviced", "Days used", "Cost per use", "Notes"], [22, 12, 10, 14, 14, 11, 10, 10, 10, 8, 10, 13, 9, 10, 20])
TYP = ["Camera body", "Lens", "Flash", "Tripod", "Bag", "Memory card", "Battery", "Filter", "Drone", "Microphone", "Lighting", "Other"]
GR = [("Main body", "Camera body", "Brand A", "X-200", "SN48213", 1450, 1050, "Very good", "Yes", 38200, 300), ("Backup body", "Camera body", "Brand A", "A-50", "SN11873", 650, 380, "Good", "Yes", 61500, 700), ("24-70mm f/2.8", "Lens", "Brand A", "24-70 2.8", "L99321", 1100, 850, "Very good", "Yes", "", 300),
      ("50mm f/1.8", "Lens", "Brand A", "50 1.8", "L40112", 180, 140, "Good", "Yes", "", 700), ("70-200mm f/4", "Lens", "Brand B", "70-200 4", "L77210", 900, 720, "Very good", "Yes", "", 300), ("Speedlight", "Flash", "Brand C", "SL-60", "F3321", 160, 90, "Good", "No", "", ""),
      ("Carbon tripod", "Tripod", "Brand D", "CT-3", "T0091", 240, 170, "Very good", "No", "", ""), ("64GB card x3", "Memory card", "Brand E", "V60", "", 90, 60, "Good", "No", "", ""), ("ND filter set", "Filter", "Brand F", "ND 3-10", "", 120, 80, "Very good", "No", "", "")]
for i, row in enumerate(GR):
    r = 4 + i
    for c_, x in zip("ABCDEGHIJK", row[:10]): gi[f"{c_}{r}"] = x
    gi[f"F{r}"] = today - dt.timedelta(days=random.randint(200, 1500))
    if row[10]: gi[f"L{r}"] = today - dt.timedelta(days=row[10])
SH = "Shoots!"; NS = 1000
for r in range(4, 204):
    for x in "ABCDEFGHIJKLO": gi[f"{x}{r}"].fill = BLUE
    for x in "FL": gi[f"{x}{r}"].number_format = "dd mmm yyyy"
    for x in "GHN": gi[f"{x}{r}"].number_format = M
    gi[f"K{r}"].number_format = "#,##0"
    gi[f"M{r}"] = f'=IF(A{r}="","",COUNTIF({SH}$C$4:$C${NS + 3},"*"&A{r}&"*"))'
    gi[f"N{r}"] = f'=IF(OR(N(G{r})=0,N(M{r})=0),"",G{r}/M{r})'
dv(gi, '"' + ",".join(TYP) + '"', "B4:B203"); dv(gi, '"New,Very good,Good,Worn,Needs repair"', "I4:I203"); dv(gi, '"Yes,No"', "J4:J203")
gi.conditional_formatting.add("L4:L203", FR(formula=['AND(L4<>"",TODAY()-L4>Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFE066")))
gi.conditional_formatting.add("J4:J203", CellIsRule(operator="equal", formula=['"No"'], font=Font(color="C92A2A")))
sh = wb.create_sheet("Shoots"); title(sh, "Shoot log", "Each shoot or outing: what you took. List items separated by commas, using the names on the Gear tab.")
header(sh, ["Date", "Shoot / place", "Gear used (comma separated)", "Shots taken", "Keepers", "Keeper rate", "Notes"], [12, 20, 42, 10, 9, 10, 22])
SHT = [("Wedding", "Main body, Backup body, 24-70mm f/2.8, 70-200mm f/4, Speedlight"), ("Landscape hike", "Main body, 24-70mm f/2.8, Carbon tripod, ND filter set"), ("Street walk", "Backup body, 50mm f/1.8"), ("Portrait session", "Main body, 50mm f/1.8, Speedlight"), ("Kids football", "Main body, 70-200mm f/4"), ("Family event", "Main body, 24-70mm f/2.8, Speedlight")]
for i in range(22):
    nme, g = random.choice(SHT); r = 4 + i; shots = random.randint(80, 1800) if nme == "Wedding" else random.randint(40, 400)
    for c_, x in zip("ABCDE", [today - dt.timedelta(days=random.randint(1, 300)), nme, g, shots, int(shots * random.uniform(0.05, 0.25))]): sh[f"{c_}{r}"] = x
for r in range(4, NS + 4):
    for x in "ABCDEG": sh[f"{x}{r}"].fill = BLUE
    sh[f"A{r}"].number_format = "dd mmm yyyy"
    sh[f"F{r}"] = f'=IF(OR(N(D{r})=0,E{r}=""),"",E{r}/D{r})'; sh[f"F{r}"].number_format = "0%"
st = wb.create_sheet("Settings"); title(st, "Settings", "Reminders.")
inputs(st, [("Clean / service reminder after (days)", 365, "0"), ("Rated shutter life of main body", 200000, "#,##0")], start=4); st.column_dimensions["A"].width = 36
ty = wb.create_sheet("By type"); title(ty, "By type", "Value of your kit by type.")
header(ty, ["Type", "Items", "Paid", "Value now", "Insured value"], [14, 7, 10, 10, 12], row=3, freeze=False)
for i, t in enumerate(TYP):
    r = 4 + i; ty[f"A{r}"] = t; ty[f"B{r}"] = f"=COUNTIF(Gear!$B$4:$B$203,A{r})"
    for c_, src in (("C", "G"), ("D", "H")): ty[f"{c_}{r}"] = f"=SUMIFS(Gear!${src}$4:${src}$203,Gear!$B$4:$B$203,A{r})"; ty[f"{c_}{r}"].number_format = M
    ty[f"E{r}"] = f'=SUMIFS(Gear!$H$4:$H$203,Gear!$B$4:$B$203,A{r},Gear!$J$4:$J$203,"Yes")'; ty[f"E{r}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Camera Gear Dashboard", "What you own, what it's worth and what you actually use.")
kpis(db, [("Items", "=COUNTA(Gear!A4:A203)", "0"), ("Total paid", "=SUM(Gear!G4:G203)", M), ("Value now", "=SUM(Gear!H4:H203)", M), ("Insured value", '=SUMIFS(Gear!H4:H203,Gear!J4:J203,"Yes")', M), ("Uninsured value", '=SUMIFS(Gear!H4:H203,Gear!J4:J203,"<>Yes")', M),
          ("Shoots logged", f"=COUNT({SH}A4:A{NS + 3})", "0"), ("Most used item", '=IFERROR(INDEX(Gear!A4:A203,MATCH(MAX(Gear!M4:M203),Gear!M4:M203,0)),"")', "@"), ("Items never used", '=COUNTIFS(Gear!A4:A203,"<>",Gear!M4:M203,0)', "0"),
          ("Main body shutter life used", '=IFERROR(Gear!K4/Settings!B5,"")', "0%"), ("Items due a clean / service", '=COUNTIFS(Gear!L4:L203,"<"&TODAY()-Settings!B4)', "0")], start=4, wa=30, wb_=18)
bc = BarChart(); bc.title = "Days used per item"; bc.type = "bar"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(gi, min_col=13, min_row=3, max_row=12), titles_from_data=True); bc.set_categories(Reference(gi, min_col=1, min_row=4, max_row=12)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Value by type"; pc.height = 8; pc.width = 12
pc.add_data(Reference(ty, min_col=4, min_row=3, max_row=15), titles_from_data=True); pc.set_categories(Reference(ty, min_col=1, min_row=4, max_row=15)); db.add_chart(pc, "D21")
howto(wb, C, ["1. Gear: list every camera, lens and accessory with brand, model, serial number, purchase date, price, value now, condition, whether it's insured, shutter count (for bodies) and when it was last cleaned or serviced. Keep this list for insurance claims.",
              "2. Shoots: log each shoot with the gear you took (use the item names from the Gear tab, separated by commas), shots taken and keepers. Days used and cost per use fill in on the Gear tab.",
              "3. Settings: how often to clean or service gear (yellow when due) and your main body's rated shutter life.",
              "4. By type and Dashboard: total and insured value, uninsured value, most used item, items you never use, shutter life used and servicing due.",
              "5. Tip: also keep photos of receipts and serial numbers in the cloud.",
              "6. The sample gear and brands are made up; replace them with your own."])
wb.save(OUT / "Camera-Gear-Inventory.xlsx")

# 4. Flatmate chore rota
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Setup"
title(st, "Setup", "Type the flatmates and the chores. The rota rotates automatically every week so everyone gets a fair turn.")
st["A4"] = "Rota starts (a Monday)"; st["A4"].font = Font(bold=True); st["B4"] = today - dt.timedelta(days=today.weekday() + 21); st["B4"].fill = BLUE; st["B4"].number_format = "dd mmm yyyy"
header(st, ["Flatmates"], [30], row=6, freeze=False)
for i, n in enumerate(["Alex", "Sam", "Priya", "Jonas"]): st[f"A{7 + i}"] = n
for r in range(7, 15): st[f"A{r}"].fill = BLUE
st["D6"] = "Chore"; st["E6"] = "How it's done"; hdr(st, ["D6", "E6"], C); st.column_dimensions["D"].width = 22; st.column_dimensions["E"].width = 46
CH = [("Kitchen surfaces & hob", "Wipe counters, hob and sink; clean the microwave"), ("Bathroom", "Toilet, sink, shower, mirror; swap towels"), ("Hoover & mop", "Hallway, living room and kitchen floor"),
      ("Bins & recycling", "Take out on bin day, rinse the caddy"), ("Living room tidy", "Clear surfaces, dust, plump cushions"), ("Fridge check", "Throw out old food, wipe shelves")]
for i, (a, b) in enumerate(CH): st[f"D{7 + i}"] = a; st[f"E{7 + i}"] = b
for r in range(7, 17):
    for x in "DE": st[f"{x}{r}"].fill = BLUE
st["A16"] = "Flatmates (count)"; st["B16"] = "=COUNTA(A7:A14)"; st["A16"].font = Font(bold=True)
NW = 52; ro = wb.create_sheet("Rota"); title(ro, "Rota", "Each chore moves to the next person every week. This week is highlighted.")
header(ro, ["Week", "Week starting"] + [f"=IF(Setup!D{7 + j}=\"\",\"\",Setup!D{7 + j})" for j in range(10)], [7, 13] + [16] * 10)
for w in range(1, NW + 1):
    r = 3 + w; ro[f"A{r}"] = w; ro[f"B{r}"] = f"=Setup!$B$4+7*(A{r}-1)"; ro[f"B{r}"].number_format = "dd mmm yyyy"
    for j in range(10):
        c_ = L(3 + j); ro[f"{c_}{r}"] = f'=IF(OR(Setup!$D${7 + j}="",Setup!$B$16=0),"",INDEX(Setup!$A$7:$A$14,MOD(A{r}-1+{j},Setup!$B$16)+1))'
ro.conditional_formatting.add(f"A4:L{NW + 3}", FR(formula=["AND(TODAY()>=$B4,TODAY()<$B4+7)"], fill=PatternFill("solid", fgColor="D3F9D8"), font=Font(bold=True)))
dn = wb.create_sheet("Done"); title(dn, "Done?", "Type Y when the chore is done that week (or N if it was skipped). The name in each cell is who it was assigned to.")
header(dn, ["Week", "Week starting"] + [f"=Rota!{L(3 + j)}3" for j in range(10)], [7, 13] + [16] * 10)
hp = wb.create_sheet("Helper"); title(hp, "Helper", "Working cells: 1 = this chore was due (its week has ended). No need to edit.")
cur = today - dt.timedelta(days=today.weekday())
for w in range(1, NW + 1):
    r = 3 + w; dn[f"A{r}"] = w; dn[f"B{r}"] = f"=Rota!B{r}"; dn[f"B{r}"].number_format = "dd mmm yyyy"; hp[f"A{r}"] = w
    wstart = st["B4"].value + dt.timedelta(days=7 * (w - 1))
    for j in range(10):
        c_ = L(3 + j); dn[f"{c_}{r}"].fill = BLUE
        if j < len(CH) and wstart < cur: dn[f"{c_}{r}"] = "N" if random.random() < 0.15 else "Y"
        hp[f"{c_}{r}"] = f'=IF(AND(Rota!{c_}{r}<>"",Rota!$B{r}+7<=TODAY()),1,0)'
dv(dn, '"Y,N"', f"C4:L{NW + 3}")
dn.conditional_formatting.add(f"C4:L{NW + 3}", CellIsRule(operator="equal", formula=['"Y"'], fill=PatternFill("solid", fgColor="B2F2BB")))
dn.conditional_formatting.add(f"C4:L{NW + 3}", CellIsRule(operator="equal", formula=['"N"'], fill=PatternFill("solid", fgColor="FFC9C9")))
dn.conditional_formatting.add(f"C4:L{NW + 3}", FR(formula=[f'AND(C4="",Helper!C4=1)'], fill=PatternFill("solid", fgColor="FFE066")))
RG = f"Rota!$C$4:$L${NW + 3}"; DG = f"Done!$C$4:$L${NW + 3}"; HG = f"Helper!$C$4:$L${NW + 3}"
sc = wb.create_sheet("Scores"); title(sc, "Fairness scores", "Chores that were due so far, how many each person did and their completion rate.")
header(sc, ["Flatmate", "Due so far", "Done", "Skipped", "Not ticked", "Completion %"], [16, 11, 8, 9, 11, 12], row=3, freeze=False)
for i in range(8):
    r = 4 + i; sc[f"A{r}"] = f'=IF(Setup!A{7 + i}="","",Setup!A{7 + i})'
    sc[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS({RG},A{r},{HG},1))'
    sc[f"C{r}"] = f'=IF(A{r}="","",COUNTIFS({RG},A{r},{HG},1,{DG},"Y"))'
    sc[f"D{r}"] = f'=IF(A{r}="","",COUNTIFS({RG},A{r},{HG},1,{DG},"N"))'
    sc[f"E{r}"] = f'=IF(A{r}="","",B{r}-C{r}-D{r})'
    sc[f"F{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",C{r}/B{r})'; sc[f"F{r}"].number_format = "0%"
sc.conditional_formatting.add("F4:F11", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="69DB7C"))
db = wb.create_sheet("Dashboard", 0); title(db, "Chore Rota Dashboard", "Who does what this week, and how fair it's been.")
CW = f"IFERROR(MATCH(TODAY(),Rota!$B$4:$B${NW + 3},1),0)"
kpis(db, [("This week (week no.)", f'=IF({CW}=0,"not started",{CW})', "0"), ("Week starting", f'=IF({CW}=0,"",INDEX(Rota!$B$4:$B${NW + 3},{CW}))', "dd mmm yyyy"), ("Flatmates", "=Setup!B16", "0"), ("Chores", "=COUNTA(Setup!D7:D16)", "0"),
          ("Chores due so far", f"=SUM({HG})", "0"), ("Done", f'=COUNTIFS({HG},1,{DG},"Y")', "0"), ("House completion rate", '=IFERROR(B9/B8,"")', "0%"), ("Most reliable", '=IFERROR(INDEX(Scores!A4:A11,MATCH(MAX(Scores!F4:F11),Scores!F4:F11,0)),"")', "@")], start=4, wa=26, wb_=16)
db["A14"] = "This week's chores"; db["A14"].font = Font(bold=True, size=12)
header(db, ["Chore", "Who"], [26, 16], row=15, freeze=False)
for j in range(10):
    r = 16 + j; db[f"A{r}"] = f'=IF(Setup!D{7 + j}="","",Setup!D{7 + j})'
    db[f"B{r}"] = f'=IF(OR(A{r}="",{CW}=0),"",INDEX(Rota!{L(3 + j)}$4:{L(3 + j)}${NW + 3},{CW}))'
bc = BarChart(); bc.title = "Completion % by flatmate"; bc.height = 8; bc.width = 14; bc.legend = None
bc.add_data(Reference(sc, min_col=6, min_row=3, max_row=7), titles_from_data=True); bc.set_categories(Reference(sc, min_col=1, min_row=4, max_row=7)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Setup: pick the Monday the rota starts, type up to 8 flatmates and up to 10 chores (with a note on what each involves, so nobody can claim they didn't know).",
              "2. Rota: 52 weeks fill in automatically. Each chore moves to the next person every week, so the work is shared out evenly. This week is highlighted green.",
              "3. Done?: each week, type Y when a chore is done or N if it was skipped. Chores from past weeks that nobody ticked turn yellow.",
              "4. Scores: how many chores each person was due, did, skipped or didn't tick, and their completion rate.",
              "5. Dashboard: this week's chores and who's doing them, plus the house completion rate. Print it and stick it on the fridge, or share the file in your group chat.",
              "6. Swapping a week? Just tick the chore as done; to change the order permanently, reorder the names on Setup."])
wb.save(OUT / "Flatmate-Chore-Rota.xlsx")

# 5. Emergency fund calculator
C = "C92A2A"; title, header = kit(C); wb = Workbook(); ca = wb.active; ca.title = "Calculator"
title(ca, "Emergency fund calculator", "How much you need, how long it will take and how to get there faster.")
header(ca, ["Essential monthly cost", "Amount"], [34, 12], row=4, freeze=False)
ESS = [("Rent / mortgage", 1350), ("Utilities & energy", 160), ("Food & groceries", 420), ("Insurance (health, home, car)", 380), ("Transport", 140), ("Phone & internet", 60), ("Minimum debt payments", 150), ("Childcare / school", 0), ("Medicines & other must-pays", 40), ("", None), ("", None), ("", None)]
for i, (a, v) in enumerate(ESS):
    r = 5 + i; ca[f"A{r}"] = a; ca[f"A{r}"].fill = BLUE; ca[f"B{r}"].fill = BLUE; ca[f"B{r}"].number_format = M
    if v is not None: ca[f"B{r}"] = v
ca["A17"] = "Essential costs per month"; ca["B17"] = "=SUM(B5:B16)"; ca["B17"].number_format = M; ca["A17"].font = Font(bold=True)
SIT = [("Two stable incomes, no dependants", 3), ("Two incomes with children", 4), ("One stable income", 6), ("Single parent / sole earner with dependants", 6), ("Self-employed or freelance", 9), ("Commission / seasonal / irregular income", 9), ("Nearing retirement or health concerns", 12)]
ca["D4"] = "Situation"; ca["E4"] = "Suggested months"; hdr(ca, ["D4", "E4"], C); ca.column_dimensions["D"].width = 42; ca.column_dimensions["E"].width = 16
for i, (a, m) in enumerate(SIT): ca[f"D{5 + i}"] = a; ca[f"E{5 + i}"] = m
inputs(ca, [("Your situation", "One stable income", None), ("Months of cover (leave blank to use suggestion)", None, "0"), ("Current emergency savings", "=Log!D4", M), ("Monthly amount you can save", 250, M), ("Savings interest rate (yearly)", 0.02, "0.0%")], start=19)
ca["B21"].fill = SOFT
dv(ca, "=$D$5:$D$11", "B19")
res = [("Months of cover used", '=IF(N(B20)>0,B20,IFERROR(INDEX(E5:E11,MATCH(B19,D5:D11,0)),6))', "0"), ("Target emergency fund", "=B17*B25", M), ("Still to save", "=MAX(0,B26-B21)", M), ("Funded so far", '=IF(B26=0,"",MIN(1,B21/B26))', "0%"),
       ("Months you're covered today", '=IF(B17=0,"",B21/B17)', "0.0"), ("Months to reach target", '=IF(B27=0,0,IF(N(B22)<=0,"never",IF(N(B23)=0,ROUNDUP(B27/B22,0),ROUNDUP(NPER(B23/12,-B22,-B21,B26),0))))', "0"), ("Target reached around", '=IF(ISNUMBER(B30),EDATE(TODAY(),B30),"")', "mmm yyyy")]
kpis(ca, res, start=25, wa=44, wb_=14)
ca.conditional_formatting.add("B28", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FF8787"))
ca["D14"] = "Save more each month?"; ca["D14"].font = Font(bold=True, size=12)
header(ca, ["Monthly saving", "Months to target", "Reached around"], [42, 16, 14], row=15, freeze=False)
for i, mult in enumerate([0.5, 0.75, 1, 1.5, 2, 3]):
    r = 16 + i; ca[f"D{r}"] = f"=ROUND(B22*{mult},0)"; ca[f"D{r}"].number_format = M
    ca[f"E{r}"] = f'=IF(B27=0,0,IF(D{r}<=0,"never",IF(N(B23)=0,ROUNDUP(B27/D{r},0),ROUNDUP(NPER(B23/12,-D{r},-B21,B26),0))))'
    ca[f"F{r}"] = f'=IF(ISNUMBER(E{r}),EDATE(TODAY(),E{r}),"")'; ca[f"F{r}"].number_format = "mmm yyyy"
ca.column_dimensions["F"].width = 14
pr = wb.create_sheet("Projection"); title(pr, "Month-by-month projection", "Your balance each month at the saving amount and interest rate on the Calculator.")
header(pr, ["Month", "Date", "Saved this month", "Interest", "Balance", "Target", "Reached?"], [7, 11, 12, 10, 12, 12, 10], row=3)
for m in range(0, 61):
    r = 4 + m; pr[f"A{r}"] = m; pr[f"B{r}"] = f"=EDATE(TODAY(),A{r})"; pr[f"B{r}"].number_format = "mmm yyyy"; pr[f"F{r}"] = "=Calculator!$B$26"
    if m == 0: pr[f"C{r}"] = 0; pr[f"D{r}"] = 0; pr[f"E{r}"] = "=Calculator!$B$21"
    else: pr[f"C{r}"] = "=N(Calculator!$B$22)"; pr[f"D{r}"] = f"=E{r - 1}*N(Calculator!$B$23)/12"; pr[f"E{r}"] = f"=E{r - 1}+C{r}+D{r}"
    for x in "CDEF": pr[f"{x}{r}"].number_format = M
    pr[f"G{r}"] = f'=IF(E{r}>=F{r},"Yes","")'
pr.conditional_formatting.add("A4:G64", FR(formula=["$G4=\"Yes\""], fill=PatternFill("solid", fgColor="D3F9D8")))
lc = LineChart(); lc.title = "Balance vs target"; lc.height = 8; lc.width = 16
lc.add_data(Reference(pr, min_col=5, max_col=6, min_row=3, max_row=40), titles_from_data=True); lc.set_categories(Reference(pr, min_col=2, min_row=4, max_row=40)); pr.add_chart(lc, "I4")
lg = wb.create_sheet("Log"); title(lg, "Fund log", "Every deposit (+) and withdrawal (-) from the fund. The balance feeds the Calculator.")
lg["C4"] = "Current balance"; lg["C4"].font = Font(bold=True); lg["D4"] = "=IFERROR(INDEX(D6:D1005,COUNT(C6:C1005)),0)"; lg["D4"].number_format = M; lg["D4"].fill = SOFT
header(lg, ["Date", "Reason", "Amount (+/-)", "Balance", "Was it a real emergency?"], [12, 28, 12, 12, 16], row=5)
LG = [(400, "Opening balance", 1800, ""), (330, "Monthly saving", 250, ""), (300, "Monthly saving", 250, ""), (280, "Car repair", -620, "Yes"), (270, "Monthly saving", 250, ""), (240, "Monthly saving", 250, ""), (210, "Monthly saving", 250, ""),
      (190, "Concert tickets", -150, "No"), (180, "Monthly saving", 250, ""), (150, "Monthly saving", 250, ""), (130, "Vet bill", -380, "Yes"), (120, "Monthly saving", 250, ""), (90, "Monthly saving", 250, ""), (60, "Monthly saving", 250, ""), (30, "Monthly saving", 250, "")]
for i, (d, rs, a, e) in enumerate(LG):
    r = 6 + i; lg[f"A{r}"] = today - dt.timedelta(days=d); lg[f"B{r}"] = rs; lg[f"C{r}"] = a
    if e: lg[f"E{r}"] = e
for r in range(6, 1006):
    for x in "ABCE": lg[f"{x}{r}"].fill = BLUE
    lg[f"A{r}"].number_format = "dd mmm yyyy"; lg[f"C{r}"].number_format = M; lg[f"D{r}"].number_format = M
    lg[f"D{r}"] = f'=IF(C{r}="","",SUM(C$6:C{r}))'
dv(lg, '"Yes,No"', "E6:E1005")
lg.conditional_formatting.add("C6:C1005", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A", bold=True)))
db = wb.create_sheet("Dashboard", 0); title(db, "Emergency Fund Dashboard", "Your safety net at a glance.")
kpis(db, [("Target", "=Calculator!B26", M), ("Balance now", "=Calculator!B21", M), ("Funded", "=Calculator!B28", "0%"), ("Still to save", "=Calculator!B27", M), ("Months covered today", "=Calculator!B29", "0.0"),
          ("Months to target", "=Calculator!B30", "0"), ("Target reached around", "=Calculator!B31", "mmm yyyy"), ("Withdrawals so far", '=-SUMIF(Log!C6:C1005,"<0")', M), ("Non-emergency withdrawals", '=-SUMIFS(Log!C6:C1005,Log!E6:E1005,"No")', M)], start=4, wa=28, wb_=14)
db.conditional_formatting.add("B6", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FF8787"))
lc2 = LineChart(); lc2.title = "Projected balance"; lc2.height = 8; lc2.width = 15
lc2.add_data(Reference(pr, min_col=5, max_col=6, min_row=3, max_row=40), titles_from_data=True); lc2.set_categories(Reference(pr, min_col=2, min_row=4, max_row=40)); db.add_chart(lc2, "D4")
howto(wb, C, ["1. Calculator: list only your essential monthly costs (what you'd still have to pay if your income stopped). Pick your situation for a suggested number of months, or type your own.",
              "2. Enter how much you can save each month and the interest rate on your savings account. You'll see your target, how far along you are and when you'll get there.",
              "3. 'Save more each month?' shows how much sooner you'd reach the target at different saving amounts.",
              "4. Log: record your opening balance, every deposit and every withdrawal. The balance feeds the calculator automatically, and you can mark whether each withdrawal was a real emergency.",
              "5. Projection: month-by-month balance for the next 5 years, with the month you reach the target in green.",
              "6. This is a planning tool, not financial advice. The months suggested are common rules of thumb."])
wb.save(OUT / "Emergency-Fund-Calculator.xlsx")
print("done")
