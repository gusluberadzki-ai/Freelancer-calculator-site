"""Round 41 spreadsheet products into products/. Run: python3 make_batch36.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(41); import math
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

# 1. Gift card & voucher balance tracker
C = "C2255C"; title, header = kit(C); wb = Workbook(); cd = wb.active; cd.title = "Cards"
title(cd, "Gift cards, vouchers & store credit", "One row per card. Spent and balance come from the Spending log; expiry warnings update every day.")
header(cd, ["Card name", "Type", "Store / where to use", "From (who gave it)", "Date received", "Starting value", "Spent", "Balance", "Expiry date", "Days left", "Status", "Card no. (last 4)", "Online / physical", "Notes"], [22, 12, 18, 14, 11, 10, 10, 10, 11, 8, 13, 9, 10, 22])
CARDS = [("Bookshop gift card", "Gift card", "Page & Spine", "Aunt Rosa", -200, 50, 400), ("Cinema voucher", "Voucher", "Grand Cinema", "Work raffle", -95, 30, 40), ("Spa day voucher", "Voucher", "Willow Spa", "Sam", -330, 120, 30),
         ("Supermarket card", "Gift card", "FreshMart", "Christmas", -20, 75, 700), ("Shoe shop credit", "Store credit", "StepRight", "Return", -60, 64.99, 120), ("Restaurant voucher", "Voucher", "Olive Tree", "Birthday", -150, 80, -10),
         ("Online store card", "Gift card", "ShopAll", "Jamie", -10, 100, 3600), ("Coffee shop card", "Gift card", "Bean There", "Secret Santa", -25, 20, 900), ("DIY store credit", "Store credit", "BuildIt", "Refund", -400, 18.5, None)]
for i, (nm, t, s_, fr, d, v, ex) in enumerate(CARDS):
    r_ = 4 + i
    for c_, x in zip("ABCDEF", [nm, t, s_, fr, today + dt.timedelta(days=d), v]): cd[f"{c_}{r_}"] = x
    if ex is not None: cd[f"I{r_}"] = today + dt.timedelta(days=ex)
    cd[f"L{r_}"] = f"{random.randint(1000, 9999)}"; cd[f"M{r_}"] = random.choice(["Physical", "Online", "Physical"])
for r_ in range(4, 104):
    for x in "EI": cd[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "FGH": cd[f"{x}{r_}"].number_format = M
    for x in "ABCDEFILMN": cd[f"{x}{r_}"].fill = BLUE
    cd[f"G{r_}"] = f'=IF(A{r_}="","",SUMIFS(\'Spending log\'!$C$4:$C$503,\'Spending log\'!$B$4:$B$503,A{r_}))'
    cd[f"H{r_}"] = f'=IF(A{r_}="","",F{r_}-G{r_})'
    cd[f"J{r_}"] = f'=IF(OR(A{r_}="",I{r_}=""),"",I{r_}-TODAY())'
    cd[f"K{r_}"] = f'=IF(A{r_}="","",IF(H{r_}<=0.005,"Used up",IF(I{r_}="","Active",IF(J{r_}<0,"Expired",IF(J{r_}<=Settings!$B$4,"Use soon","Active")))))'
dv(cd, '"Gift card,Voucher,Store credit,Experience,Prepaid card,Other"', "B4:B103"); dv(cd, '"Physical,Online,In app"', "M4:M103")
cd.conditional_formatting.add("K4:K103", CellIsRule(operator="equal", formula=['"Use soon"'], fill=PatternFill("solid", fgColor="FFE066")))
cd.conditional_formatting.add("K4:K103", CellIsRule(operator="equal", formula=['"Expired"'], fill=PatternFill("solid", fgColor="FFC9C9")))
cd.conditional_formatting.add("K4:K103", CellIsRule(operator="equal", formula=['"Used up"'], fill=PatternFill("solid", fgColor="E9ECEF")))
cd.freeze_panes = "B4"
lg = wb.create_sheet("Spending log"); title(lg, "Spending log", "Each time you use a card, add a row. Pick the card name from the list.")
header(lg, ["Date", "Card name", "Amount spent", "What you bought"], [11, 22, 11, 30])
SP = [(-180, "Bookshop gift card", 18.99, "Paperback x2"), (-90, "Bookshop gift card", 12.5, "Cookbook"), (-80, "Cinema voucher", 30, "Two tickets"), (-15, "Supermarket card", 42.3, "Weekly shop"),
      (-50, "Shoe shop credit", 39.99, "Running socks and insoles"), (-5, "Coffee shop card", 7.4, "Two lattes"), (-3, "Online store card", 24.99, "Phone case"), (-140, "Restaurant voucher", 0, "Booked, not used yet")]
for i, (d, nm, a, w) in enumerate(SP):
    for c_, x in zip("ABCD", [today + dt.timedelta(days=d), nm, a, w]): lg[f"{c_}{4 + i}"] = x
lg.delete_rows(11)  # remove the zero-value example row
for r_ in range(4, 504):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"; lg[f"C{r_}"].number_format = M
    for x in "ABCD": lg[f"{x}{r_}"].fill = BLUE
dv(lg, "=Cards!$A$4:$A$103", "B4:B503")
st = wb.create_sheet("Settings"); title(st, "Settings", "How early to warn you before a card expires.")
inputs(st, [("Warn me this many days before expiry", 60, "0")], start=4); st.column_dimensions["A"].width = 40
K_ = "Cards!"; db = wb.create_sheet("Dashboard", 0); title(db, "Gift Card Dashboard", "Money you can still spend, and what to use before it expires.")
kpis(db, [("Cards with money left", f'=COUNTIFS({K_}H4:H103,">0.005",{K_}K4:K103,"<>Expired")', "0"), ("Total you can still spend", f'=SUMIFS({K_}H4:H103,{K_}K4:K103,"Active")+SUMIFS({K_}H4:H103,{K_}K4:K103,"Use soon")', M),
          ("Use soon (cards)", f'=COUNTIF({K_}K4:K103,"Use soon")', "0"), ("Use soon (value)", f'=SUMIFS({K_}H4:H103,{K_}K4:K103,"Use soon")', M),
          ("Next to expire", f'=IFERROR(_xlfn.MINIFS({K_}I4:I103,{K_}I4:I103,">="&TODAY(),{K_}H4:H103,">0.005"),"")', "dd mmm yyyy"),
          ("Next to expire is", f'=IFERROR(INDEX({K_}A4:A103,MATCH(B8,{K_}I4:I103,0)),"")', "@"),
          ("Value lost to expiry", f'=SUMIFS({K_}H4:H103,{K_}K4:K103,"Expired")', M), ("Spent with cards this year", f'=SUMIFS(\'Spending log\'!C4:C503,\'Spending log\'!A4:A503,">="&DATE(YEAR(TODAY()),1,1))', M),
          ("Total received (all cards)", f"=SUM({K_}F4:F103)", M), ("Share used so far", f"=IFERROR(SUM({K_}G4:G103)/B12,0)", "0%")], start=4, wa=28, wb_=18)
db.conditional_formatting.add("B6", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFE066")))
db.conditional_formatting.add("B10", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Type", "Cards", "Balance left"], [28, 9, 13], row=16, freeze=False)
for i, t in enumerate(["Gift card", "Voucher", "Store credit", "Experience", "Prepaid card", "Other"]):
    r_ = 17 + i; db[f"A{r_}"] = t; db[f"B{r_}"] = f"=COUNTIF({K_}$B$4:$B$103,A{r_})"
    db[f"C{r_}"] = f'=SUMIFS({K_}$H$4:$H$103,{K_}$B$4:$B$103,A{r_},{K_}$K$4:$K$103,"<>Expired")'; db[f"C{r_}"].number_format = M
bc = BarChart(); bc.title = "Balance left by type"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=16, max_row=22), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=22)); db.add_chart(bc, "E4")
howto(wb, C, ["1. Cards: add each gift card, voucher or store credit: a short name you'll recognise, the type, the store, who it's from, the date you got it, the starting value and the expiry date (leave it blank if it never expires).",
              "2. Spending log: each time you use one, add the date, pick the card name from the list and enter the amount. Spent and balance on the Cards tab update by themselves.",
              "3. Status: Active, Use soon (yellow, within the warning period set in Settings), Expired (red) or Used up (grey).",
              "4. Dashboard: how many cards still have money on them, the total you can spend, what to use soon, the next card to expire, value lost to expiry and spending this year, with a breakdown by type.",
              "5. Tip: sort the Cards tab by Days left before you go shopping, and keep the last 4 digits only, never full card numbers or PINs.",
              "6. The sample shows a typical mix of cards; overwrite it with your own."])
wb.save(OUT / "Gift-Card-Voucher-Tracker.xlsx")

# 2. Side hustle income tracker
C = "E67700"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Log"
title(lg, "Income & expenses", "Every payment in and every cost out, for every side hustle. Add hours to see what you really earn per hour.")
header(lg, ["Date", "Side hustle", "Income or expense", "Category", "Description", "Amount", "Hours spent", "Month"], [11, 18, 11, 16, 30, 10, 8, 8])
HU = [("Etsy shop", "Selling online", 15), ("Dog walking", "Service", 18), ("Tutoring", "Service", 30), ("Reselling", "Selling online", 12), ("Photography", "Creative", 35)]
hs = wb.create_sheet("Side hustles"); title(hs, "Side hustles", "List each one. The summary columns fill in from the log.")
header(hs, ["Side hustle", "Kind", "Target per hour", "Income this year", "Expenses this year", "Profit this year", "Hours this year", "Profit per hour", "vs target", "Started", "Notes"], [18, 14, 10, 12, 12, 12, 9, 10, 10, 11, 24])
rows = []
for d in range(1, 330, 1):
    dd = dt.date(y, 1, 1) + dt.timedelta(days=d)
    if dd > today: break
    if random.random() < 0.10: rows.append((dd, "Etsy shop", "Income", "Sales", "Order", round(random.uniform(12, 48), 2), None))
    if dd.weekday() < 5 and random.random() < 0.18: rows.append((dd, "Dog walking", "Income", "Client payment", random.choice(["Bella", "Max and Coco", "Rex"]), random.choice([15, 15, 30]), random.choice([1, 1, 2])))
    if dd.weekday() in (1, 3) and random.random() < 0.6: rows.append((dd, "Tutoring", "Income", "Client payment", "Maths lesson", 40, 1.25))
    if random.random() < 0.05: rows.append((dd, "Reselling", "Income", "Sales", "Sold item", round(random.uniform(8, 60), 2), 0.5))
    if random.random() < 0.04: rows.append((dd, "Reselling", "Expense", "Stock", "Charity shop finds", round(random.uniform(5, 25), 2), 1.5))
    if random.random() < 0.025: rows.append((dd, "Photography", "Income", "Client payment", "Portrait session", random.choice([150, 180, 220]), 4))
    if dd.day == 3: rows.append((dd, "Etsy shop", "Expense", "Fees", "Listing and transaction fees", round(random.uniform(6, 14), 2), None)); rows.append((dd, "Etsy shop", "Expense", "Materials", "Packaging and supplies", round(random.uniform(10, 30), 2), 3))
    if dd.month in (3, 9) and dd.day == 10: rows.append((dd, "Photography", "Expense", "Equipment", "Lens / memory cards", 129, None))
for i, row in enumerate(rows):
    for c_, x in zip("ABCDEFG", row): lg[f"{c_}{4 + i}"] = x
N = 1500
for r_ in range(4, N + 4):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"; lg[f"F{r_}"].number_format = M
    for x in "ABCDEFG": lg[f"{x}{r_}"].fill = BLUE
    lg[f"H{r_}"] = f'=IF(A{r_}="","",MONTH(A{r_}))'
dv(lg, "='Side hustles'!$A$4:$A$33", f"B4:B{N + 3}"); dv(lg, '"Income,Expense"', f"C4:C{N + 3}")
dv(lg, '"Sales,Client payment,Tips,Other income,Materials,Stock,Fees,Equipment,Advertising,Travel,Software,Other expense"', f"D4:D{N + 3}")
LR = f"Log!$A$4:$A${N + 3}"; LB = f"Log!$B$4:$B${N + 3}"; LC = f"Log!$C$4:$C${N + 3}"; LF = f"Log!$F$4:$F${N + 3}"; LG = f"Log!$G$4:$G${N + 3}"
Y0 = "DATE(Dashboard!$B$3,1,1)"; Y1 = "DATE(Dashboard!$B$3+1,1,1)"
for i, (n, k, t) in enumerate(HU):
    r_ = 4 + i; hs[f"A{r_}"] = n; hs[f"B{r_}"] = k; hs[f"C{r_}"] = t; hs[f"J{r_}"] = dt.date(y - random.randint(0, 2), random.randint(1, 12), 1)
for r_ in range(4, 34):
    for x in "ABCJK": hs[f"{x}{r_}"].fill = BLUE
    hs[f"J{r_}"].number_format = "mmm yyyy"
    for x in "CDEFH": hs[f"{x}{r_}"].number_format = M
    hs[f"D{r_}"] = f'=IF(A{r_}="","",SUMIFS({LF},{LB},A{r_},{LC},"Income",{LR},">="&{Y0},{LR},"<"&{Y1}))'
    hs[f"E{r_}"] = f'=IF(A{r_}="","",SUMIFS({LF},{LB},A{r_},{LC},"Expense",{LR},">="&{Y0},{LR},"<"&{Y1}))'
    hs[f"F{r_}"] = f'=IF(A{r_}="","",D{r_}-E{r_})'
    hs[f"G{r_}"] = f'=IF(A{r_}="","",SUMIFS({LG},{LB},A{r_},{LR},">="&{Y0},{LR},"<"&{Y1}))'
    hs[f"H{r_}"] = f'=IF(OR(A{r_}="",N(G{r_})=0),"",F{r_}/G{r_})'
    hs[f"I{r_}"] = f'=IF(OR(H{r_}="",C{r_}=""),"",IF(H{r_}>=C{r_},"Above target","Below target"))'
dv(hs, '"Selling online,Service,Creative,Gig work,Rental,Content,Other"', "B4:B33")
hs.conditional_formatting.add("I4:I33", CellIsRule(operator="equal", formula=['"Above target"'], fill=PatternFill("solid", fgColor="D3F9D8")))
hs.conditional_formatting.add("I4:I33", CellIsRule(operator="equal", formula=['"Below target"'], fill=PatternFill("solid", fgColor="FFE3E3")))
st = wb.create_sheet("Settings"); title(st, "Settings", "Set aside part of your profit for tax so it's never a surprise.")
inputs(st, [("Set aside for tax (% of profit)", 0.2, "0%"), ("Yearly profit goal", 6000, M)], start=4); st.column_dimensions["A"].width = 36
db = wb.create_sheet("Dashboard", 0); title(db, "Side Hustle Dashboard", "Change the year in B3 to look back.")
year_cell(db)
YR = f'{LR},">="&DATE($B$3,1,1),{LR},"<"&DATE($B$3+1,1,1)'
kpis(db, [("Income this year", f'=SUMIFS({LF},{LC},"Income",{YR})', M), ("Expenses this year", f'=SUMIFS({LF},{LC},"Expense",{YR})', M), ("Profit this year", "=B4-B5", M),
          ("Set aside for tax", "=MAX(0,B6)*Settings!$B$4", M), ("Profit after tax set-aside", "=B6-B7", M), ("Hours this year", f"=SUMIFS({LG},{YR})", "0.0"),
          ("Profit per hour", "=IFERROR(B6/B9,0)", M), ("Best side hustle (profit)", "=IFERROR(INDEX('Side hustles'!A4:A33,MATCH(MAX('Side hustles'!F4:F33),'Side hustles'!F4:F33,0)),\"\")", "@"),
          ("Profit goal for the year", "=Settings!$B$5", M), ("Goal reached", "=IFERROR(B6/B12,0)", "0%")], start=4, wa=28, wb_=16)
db.conditional_formatting.add("B13", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="E67700"))
months_table(db, 16, [("Income", M, f'SUMIFS({LF},{LC},"Income",{LR},">="&{{m1}},{LR},"<"&{{m2}})'), ("Expenses", M, f'SUMIFS({LF},{LC},"Expense",{LR},">="&{{m1}},{LR},"<"&{{m2}})'), ("Profit", M, "B{r}-C{r}"), ("Hours", "0.0", f'SUMIFS({LG},{LR},">="&{{m1}},{LR},"<"&{{m2}})')])
lc = BarChart(); lc.title = "Profit by month"; lc.height = 7; lc.width = 16; lc.legend = None
lc.add_data(Reference(db, min_col=4, min_row=16, max_row=28), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(lc, "G4")
bc = BarChart(); bc.title = "Profit by side hustle"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(hs, min_col=6, min_row=3, max_row=8), titles_from_data=True); bc.set_categories(Reference(hs, min_col=1, min_row=4, max_row=8)); db.add_chart(bc, "G19")
howto(wb, C, ["1. Side hustles: list each one (Etsy shop, dog walking, tutoring...) with what you'd like to earn per hour.",
              "2. Log: add every payment you receive and every cost you pay, pick the side hustle and whether it's income or an expense, and add the hours you spent if you want an hourly rate.",
              "3. Side hustles tab: income, expenses, profit and hours this year for each, the profit per hour and whether it beats your target. Some hustles look good until you count the hours.",
              "4. Settings: the share of profit to set aside for tax and your yearly profit goal. Check the real tax rules where you live; this is a savings guide, not tax advice.",
              "5. Dashboard: income, expenses, profit, tax set-aside, hours, profit per hour, your best hustle and goal progress, plus a month-by-month table and charts. Change the year in B3 to look back.",
              "6. The sample is a year of five side hustles; delete the Log rows and the hustles to start your own."])
wb.save(OUT / "Side-Hustle-Income-Tracker.xlsx")

# 3. Movie & TV watchlist
C = "343A40"; title, header = kit(C); wb = Workbook(); wl = wb.active; wl.title = "Watchlist"
title(wl, "Watchlist", "Everything you want to watch, are watching or have watched. Ratings and dates feed the dashboard.")
header(wl, ["Title", "Movie or series", "Genre", "Year", "Where to watch", "Status", "Seasons / episodes total", "Watched so far", "Progress", "Date finished", "My rating (1-10)", "Recommended by", "Notes"], [26, 10, 13, 7, 13, 13, 10, 10, 9, 11, 9, 14, 24])
G_ = ["Drama", "Comedy", "Thriller", "Sci-fi", "Documentary", "Animation", "Horror", "Romance", "Crime", "Fantasy", "Action"]
TT = [("The Last Lighthouse", "Movie", "Drama"), ("Orbit Nine", "Series", "Sci-fi"), ("Burnt Toast Club", "Series", "Comedy"), ("Silent Harbour", "Movie", "Thriller"), ("Tidelines", "Series", "Documentary"),
      ("Paper Moons", "Movie", "Animation"), ("Graveyard Hours", "Series", "Crime"), ("The Long Summer", "Movie", "Romance"), ("Hollow Pines", "Movie", "Horror"), ("Kingdom of Ash", "Series", "Fantasy"),
      ("Fast Lane", "Movie", "Action"), ("The Quiet Detective", "Series", "Crime"), ("Mars Diaries", "Movie", "Sci-fi"), ("Our Noisy House", "Series", "Comedy"), ("Wild Coasts", "Series", "Documentary"),
      ("Blue Hour", "Movie", "Drama"), ("Laugh Track", "Movie", "Comedy"), ("Signal from Vega", "Series", "Sci-fi"), ("The Heist Club", "Movie", "Crime"), ("Dragon Valley", "Movie", "Fantasy"),
      ("Small Town Secrets", "Series", "Thriller"), ("Under the Ice", "Movie", "Documentary"), ("Love in Lisbon", "Movie", "Romance"), ("Robot Pals", "Series", "Animation")]
PLAT = ["StreamFlix", "PrimeView", "Cinema", "PlusTV", "Library DVD", "Free TV"]
for i, (t, k, g) in enumerate(TT):
    r_ = 4 + i; s_ = random.choice(["Watched"] * 6 + ["Watching", "Want to watch", "Want to watch", "Dropped"])
    for c_, x in zip("ABCDEF", [t, k, g, random.randint(1995, y), random.choice(PLAT), s_]): wl[f"{c_}{r_}"] = x
    if k == "Series":
        tot = random.choice([8, 10, 16, 24, 30]); wl[f"G{r_}"] = tot; wl[f"H{r_}"] = tot if s_ == "Watched" else (random.randint(1, tot - 1) if s_ in ("Watching", "Dropped") else 0)
    if s_ == "Watched":
        wl[f"J{r_}"] = today - dt.timedelta(days=random.randint(3, 320)); wl[f"K{r_}"] = random.choice([6, 7, 7, 8, 8, 8, 9, 9, 10])
    elif s_ == "Dropped": wl[f"K{r_}"] = random.choice([3, 4, 5])
    if random.random() < 0.3: wl[f"L{r_}"] = random.choice(["Sam", "Mum", "Podcast", "Work friend"])
for r_ in range(4, 504):
    wl[f"J{r_}"].number_format = "dd mmm yyyy"; wl[f"D{r_}"].number_format = "0"
    for x in "ABCDEFGHJKLM": wl[f"{x}{r_}"].fill = BLUE
    wl[f"I{r_}"] = f'=IF(A{r_}="","",IF(F{r_}="Watched",1,IF(N(G{r_})=0,0,MIN(1,N(H{r_})/G{r_}))))'; wl[f"I{r_}"].number_format = "0%"
wl.conditional_formatting.add("I4:I503", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="74C0FC"))
wl.conditional_formatting.add("K4:K503", ColorScaleRule(start_type="num", start_value=1, start_color="FFC9C9", mid_type="num", mid_value=6, mid_color="FFF3BF", end_type="num", end_value=10, end_color="B2F2BB"))
dv(wl, '"Movie,Series"', "B4:B503"); dv(wl, '"' + ",".join(G_ + ["Other"]) + '"', "C4:C503"); dv(wl, '"Want to watch,Watching,Watched,Dropped"', "F4:F503")
wl.freeze_panes = "B4"
W_ = "Watchlist!"; WA = f"{W_}$A$4:$A$503"; WB = f"{W_}$B$4:$B$503"; WC = f"{W_}$C$4:$C$503"; WF = f"{W_}$F$4:$F$503"; WJ = f"{W_}$J$4:$J$503"; WK = f"{W_}$K$4:$K$503"; WE = f"{W_}$E$4:$E$503"
db = wb.create_sheet("Dashboard", 0); title(db, "Watchlist Dashboard", "Change the year in B3 to look back.")
year_cell(db)
YR = f'{WJ},">="&DATE($B$3,1,1),{WJ},"<"&DATE($B$3+1,1,1)'
kpis(db, [("Finished this year", f'=COUNTIFS({WF},"Watched",{YR})', "0"), ("Movies finished", f'=COUNTIFS({WF},"Watched",{WB},"Movie",{YR})', "0"), ("Series finished", f'=COUNTIFS({WF},"Watched",{WB},"Series",{YR})', "0"),
          ("Watching now", f'=COUNTIF({WF},"Watching")', "0"), ("Still on the list", f'=COUNTIF({WF},"Want to watch")', "0"), ("Average rating this year", f'=IFERROR(AVERAGEIFS({WK},{WF},"Watched",{YR}),"")', "0.0"),
          ("Top rated this year", f'=IFERROR(INDEX({WA},MATCH(_xlfn.MAXIFS({WK},{WF},"Watched",{YR}),{WK},0)),"")', "@"), ("Dropped", f'=COUNTIF({WF},"Dropped")', "0"),
          ("Favourite genre (most watched)", '=IFERROR(INDEX(A31:A42,MATCH(MAX(B31:B42),B31:B42,0)),"")', "@")], start=4, wa=30, wb_=20)
months_table(db, 15, [("Finished", "0", f'COUNTIFS({WF},"Watched",{WJ},">="&{{m1}},{WJ},"<"&{{m2}})')])
header(db, ["Genre", "Watched", "Avg rating", "On the list"], [30, 10, 10, 10], row=30, freeze=False)
for i, g in enumerate(G_ + ["Other"]):
    r_ = 31 + i; db[f"A{r_}"] = g; db[f"B{r_}"] = f'=COUNTIFS({WC},A{r_},{WF},"Watched")'
    db[f"C{r_}"] = f'=IFERROR(AVERAGEIFS({WK},{WC},A{r_},{WF},"Watched"),"")'; db[f"C{r_}"].number_format = "0.0"; db[f"D{r_}"] = f'=COUNTIFS({WC},A{r_},{WF},"Want to watch")'
db["F30"] = "Where to watch"; db["G30"] = "Titles"; db["F30"].font = Font(bold=True); db["G30"].font = Font(bold=True)
for i, p in enumerate(PLAT):
    db[f"F{31 + i}"] = p; db[f"G{31 + i}"] = f'=COUNTIF({WE},F{31 + i})'
db.column_dimensions["F"].width = 16
bc = BarChart(); bc.title = "Finished per month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=15, max_row=27), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=16, max_row=27)); db.add_chart(bc, "E4")
howto(wb, C, ["1. Watchlist: add anything you want to watch: the title, movie or series, genre, year and where it's available. Set the status to Want to watch.",
              "2. For series, add the total number of episodes (or seasons) and update Watched so far as you go; Progress fills in.",
              "3. When you finish something, set the status to Watched, add the date and give it a rating out of 10. Dropped is for things you gave up on.",
              "4. Dashboard: how much you finished this year (movies and series), what you're watching, how long the list is, your average rating and top title, a month-by-month count and a genre table.",
              "5. Sort or filter the Watchlist by Where to watch to pick something for tonight on the service you already pay for.",
              "6. The titles in the sample are made up; delete them and add your own."])
wb.save(OUT / "Movie-TV-Watchlist-Tracker.xlsx")

# 4. Migraine & headache tracker
C = "7048E8"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Headache log"
title(lg, "Headache log", "One row per headache. Duration and weekday fill in. Share the dashboard with your doctor.")
header(lg, ["Date", "Weekday", "Start time", "End time", "Hours", "Type", "Pain (1-10)", "Where", "Aura?", "Trigger 1", "Trigger 2", "Medicine taken", "Time taken", "Relief", "Missed work / school?", "Notes"], [11, 8, 8, 8, 7, 11, 8, 12, 7, 14, 14, 16, 8, 10, 10, 24])
TR = ["Stress", "Poor sleep", "Skipped meal", "Dehydration", "Screen time", "Alcohol", "Caffeine", "Weather change", "Hormonal", "Bright light", "Strong smell", "Exercise", "Other"]
rows = []
d = today - dt.timedelta(days=200)
while d <= today:
    if random.random() < 0.11:
        t = random.choice(["Migraine", "Migraine", "Tension", "Tension", "Tension", "Other"]); sh = random.randint(7, 20); sm = random.choice([0, 15, 30, 45]); dur = random.choice([2, 3, 4, 5, 8, 12]) if t == "Migraine" else random.choice([1, 2, 3])
        p = random.randint(6, 9) if t == "Migraine" else random.randint(3, 6)
        tr1 = random.choice(TR[:9]); tr2 = random.choice(["", "", random.choice(TR[:11])])
        if tr2 == tr1: tr2 = ""
        med = random.choice(["Ibuprofen 400mg", "Paracetamol 1g", "Triptan", ""]) if t == "Migraine" else random.choice(["Paracetamol 1g", "Ibuprofen 400mg", ""])
        rows.append((d, dt.time(sh, sm), dt.time((sh + dur) % 24, sm), t, p, random.choice(["One side", "Forehead", "Behind eyes", "Whole head", "Neck"]),
                     "Yes" if t == "Migraine" and random.random() < 0.3 else "No", tr1, tr2, med, dt.time(min(23, sh + 1), 0) if med else None, random.choice(["Full", "Some", "Some", "None"]) if med else "", "Yes" if p >= 8 and random.random() < 0.5 else "No"))
    d += dt.timedelta(days=1)
for i, row in enumerate(rows):
    r_ = 4 + i
    for c_, x in zip("ACDFGHIJKLMNO", row): lg[f"{c_}{r_}"] = x
for r_ in range(4, 1004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "CDM": lg[f"{x}{r_}"].number_format = "hh:mm"
    for x in "ACDFGHIJKLMNOP": lg[f"{x}{r_}"].fill = BLUE
    lg[f"B{r_}"] = f'=IF(A{r_}="","",{wkday(f"A{r_}")})'
    lg[f"E{r_}"] = f'=IF(OR(C{r_}="",D{r_}=""),"",ROUND(MOD(D{r_}-C{r_},1)*24,1))'; lg[f"E{r_}"].number_format = "0.0"
dv(lg, '"Migraine,Tension,Cluster,Sinus,Other"', "F4:F1003"); dv(lg, '"' + ",".join(TR) + '"', "J4:K1003"); dv(lg, '"Yes,No"', "I4:I1003"); dv(lg, '"Yes,No"', "O4:O1003"); dv(lg, '"Full,Some,None"', "N4:N1003")
lg.conditional_formatting.add("G4:G1003", ColorScaleRule(start_type="num", start_value=1, start_color="FFF3BF", end_type="num", end_value=10, end_color="FA5252"))
H_ = "'Headache log'!"; HA = f"{H_}$A$4:$A$1003"; HF = f"{H_}$F$4:$F$1003"; HG = f"{H_}$G$4:$G$1003"; HE = f"{H_}$E$4:$E$1003"; HL = f"{H_}$L$4:$L$1003"
# helper: one row per calendar day of the last 30 days, to count headache days and medicine days properly
hp = wb.create_sheet("Last 30 days"); title(hp, "Last 30 days", "Day by day, so headache days and medicine days are counted once each.")
header(hp, ["Date", "Headaches", "Worst pain", "Medicine taken?"], [12, 10, 10, 12])
for i in range(30):
    r_ = 4 + i; hp[f"A{r_}"] = f"=TODAY()-{29 - i}"; hp[f"A{r_}"].number_format = "ddd dd mmm"
    hp[f"B{r_}"] = f"=COUNTIF({HA},A{r_})"; hp[f"C{r_}"] = f'=IF(B{r_}=0,"",_xlfn.MAXIFS({HG},{HA},A{r_}))'
    hp[f"D{r_}"] = f'=IF(COUNTIFS({HA},A{r_},{HL},"?*")>0,"Yes","")'
hp.conditional_formatting.add("C4:C33", ColorScaleRule(start_type="num", start_value=1, start_color="FFF3BF", end_type="num", end_value=10, end_color="FA5252"))
db = wb.create_sheet("Dashboard", 0); title(db, "Headache Dashboard", "A summary to spot patterns and show your doctor. Not medical advice.")
L30 = f'{HA},">"&TODAY()-30'
kpis(db, [("Headaches in the last 30 days", f"=COUNTIFS({L30})", "0"), ("Headache days in the last 30", "=COUNTIF('Last 30 days'!B4:B33,\">0\")", "0"), ("Migraines in the last 30 days", f'=COUNTIFS({L30},{HF},"Migraine")', "0"),
          ("Days with medicine (last 30)", "=COUNTIF('Last 30 days'!D4:D33,\"Yes\")", "0"), ("Average pain (last 30)", f'=IFERROR(AVERAGEIFS({HG},{L30}),"")', "0.0"), ("Average length in hours (last 30)", f'=IFERROR(AVERAGEIFS({HE},{L30}),"")', "0.0"),
          ("Headaches this year", f'=COUNTIFS({HA},">="&DATE(YEAR(TODAY()),1,1))', "0"), ("Days missed (this year)", f'=COUNTIFS({HA},">="&DATE(YEAR(TODAY()),1,1),{H_}$O$4:$O$1003,"Yes")', "0"),
          ("Most common trigger", '=IFERROR(INDEX(A31:A43,MATCH(MAX(B31:B43),B31:B43,0)),"")', "@"), ("Days since last headache", f'=IFERROR(TODAY()-MAX({HA}),"")', "0")], start=4, wa=34, wb_=16)
db["A15"] = "Many doctors want to know if you take painkillers on 10 or more days a month. Bring this sheet to your appointment."; db["A15"].font = Font(italic=True, color="777777")
db.conditional_formatting.add("B7", CellIsRule(operator="greaterThanOrEqual", formula=["10"], fill=PatternFill("solid", fgColor="FFC9C9")))
months_table(db, 16, [("Headaches", "0", f'COUNTIFS({HA},">="&{{m1}},{HA},"<"&{{m2}})'), ("Migraines", "0", f'COUNTIFS({HA},">="&{{m1}},{HA},"<"&{{m2}},{HF},"Migraine")'), ("Avg pain", "0.0", f'IFERROR(AVERAGEIFS({HG},{HA},">="&{{m1}},{HA},"<"&{{m2}}),"")')], year_ref="YEAR(TODAY())")
header(db, ["Trigger", "Times", "Share"], [34, 9, 8], row=30, freeze=False)
for i, t in enumerate(TR):
    r_ = 31 + i; db[f"A{r_}"] = t; db[f"B{r_}"] = f"=COUNTIF({H_}$J$4:$J$1003,A{r_})+COUNTIF({H_}$K$4:$K$1003,A{r_})"; db[f"C{r_}"] = f"=IFERROR(B{r_}/SUM($B$31:$B$43),0)"; db[f"C{r_}"].number_format = "0%"
db["F30"] = "Weekday"; db["G30"] = "Headaches"; db["F30"].font = Font(bold=True); db["G30"].font = Font(bold=True); db.column_dimensions["F"].width = 10
for i, w in enumerate(WD7):
    db[f"F{31 + i}"] = w; db[f"G{31 + i}"] = f"=COUNTIF({H_}$B$4:$B$1003,F{31 + i})"
bc = BarChart(); bc.title = "Headaches by month (this year)"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E4")
tc = BarChart(); tc.type = "bar"; tc.title = "Triggers"; tc.height = 8; tc.width = 12; tc.legend = None
tc.add_data(Reference(db, min_col=2, min_row=30, max_row=43), titles_from_data=True); tc.set_categories(Reference(db, min_col=1, min_row=31, max_row=43)); db.add_chart(tc, "I30")
howto(wb, C, ["1. Headache log: add a row for each headache with the date, start and end time (hours fill in, even overnight), type, pain score, where it hurts, aura, up to two possible triggers, any medicine and when you took it, how much it helped and whether you missed work or school.",
              "2. Last 30 days: counts each day once, so you can see headache days and medicine days, which is what doctors usually ask about.",
              "3. Dashboard: headaches, headache days, migraines and medicine days in the last 30 days, average pain and length, this year's totals, days missed, your most common trigger and days since the last one, plus month, trigger and weekday tables.",
              "4. Patterns take time: try to log every headache for at least two or three months before drawing conclusions.",
              "5. This is a record to help you and your doctor. It is not medical advice. Get urgent help for a sudden, severe or unusual headache.",
              "6. The sample is about six months of made-up entries; delete the rows in the Headache log to start your own."])
wb.save(OUT / "Migraine-Headache-Tracker.xlsx")

# 5. Payslip & salary tracker
C = "0B7285"; title, header = kit(C); wb = Workbook(); ps = wb.active; ps.title = "Payslips"
title(ps, "Payslips", "Copy the numbers from each payslip. Net pay, year to date and a check against your bank fill in.")
header(ps, ["Pay date", "Hours worked", "Basic pay", "Overtime", "Bonus / commission", "Other pay", "Gross pay", "Income tax", "Social security / NI", "Pension", "Other deductions", "Total deductions", "Net pay", "Paid into bank", "Difference", "Check", "Gross year to date", "Tax year to date", "Notes"], [11, 8, 10, 9, 10, 9, 10, 10, 10, 9, 10, 10, 10, 10, 9, 10, 11, 11, 22])
BAS = 3250
for i in range(12):
    pd_ = dt.date(y, i + 1, 25)
    if pd_ > today: break
    r_ = 4 + i; ot = random.choice([0, 0, 0, 120.5, 240.75, 80]); bo = 1500 if i == 2 else (650 if i == 11 else 0)
    gross = BAS + ot + bo; tax = round(gross * 0.17, 2); ss = round(gross * 0.064, 2); pen = round(BAS * 0.05, 2); oth = 12.5
    for c_, x in zip("ABCDEFHIJK", [pd_, random.choice([163, 168, 171, 160]), BAS, ot, bo, 0, tax, ss, pen, oth]): ps[f"{c_}{r_}"] = x
    net = gross - tax - ss - pen - oth; ps[f"N{r_}"] = round(net - (25 if i == 5 else 0), 2)
for r_ in range(4, 64):
    ps[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "CDEFGHIJKLMNOQR": ps[f"{x}{r_}"].number_format = M
    for x in "ABCDEFHIJKNS": ps[f"{x}{r_}"].fill = BLUE
    ps[f"G{r_}"] = f'=IF(A{r_}="","",N(C{r_})+N(D{r_})+N(E{r_})+N(F{r_}))'
    ps[f"L{r_}"] = f'=IF(A{r_}="","",N(H{r_})+N(I{r_})+N(J{r_})+N(K{r_}))'
    ps[f"M{r_}"] = f'=IF(A{r_}="","",G{r_}-L{r_})'
    ps[f"O{r_}"] = f'=IF(OR(A{r_}="",N{r_}=""),"",N{r_}-M{r_})'
    ps[f"P{r_}"] = f'=IF(O{r_}="","",IF(ABS(O{r_})<0.01,"OK","Check"))'
    ps[f"Q{r_}"] = f'=IF(A{r_}="","",SUMIFS($G$4:$G$63,$A$4:$A$63,">="&Settings!$B$6,$A$4:$A$63,"<="&A{r_}))'
    ps[f"R{r_}"] = f'=IF(A{r_}="","",SUMIFS($H$4:$H$63,$A$4:$A$63,">="&Settings!$B$6,$A$4:$A$63,"<="&A{r_}))'
ps.conditional_formatting.add("P4:P63", CellIsRule(operator="equal", formula=['"Check"'], fill=PatternFill("solid", fgColor="FFC9C9")))
ps.conditional_formatting.add("P4:P63", CellIsRule(operator="equal", formula=['"OK"'], fill=PatternFill("solid", fgColor="D3F9D8")))
ps.freeze_panes = "B4"
st = wb.create_sheet("Settings"); title(st, "Settings", "Your contract details and when your tax year starts.")
inputs(st, [("Yearly salary in your contract", 39000, M), ("Expected hours per pay period", 168, "0"), ("Tax year starts on", dt.date(y, 1, 1), "dd mmm yyyy")], start=4); st.column_dimensions["A"].width = 36
P_ = "Payslips!"; PG = f"{P_}$G$4:$G$63"; PA = f"{P_}$A$4:$A$63"
db = wb.create_sheet("Dashboard", 0); title(db, "Pay Dashboard", "Where your money goes before it reaches your bank, for the tax year in Settings.")
TY = f'{PA},">="&Settings!$B$6,{PA},"<"&EDATE(Settings!$B$6,12)'
def tys(col): return f"=SUMIFS({P_}${col}$4:${col}$63,{TY})"
kpis(db, [("Payslips this tax year", f"=COUNTIFS({TY})", "0"), ("Gross pay", tys("G"), M), ("Income tax", tys("H"), M), ("Social security / NI", tys("I"), M), ("Pension", tys("J"), M), ("Other deductions", tys("K"), M),
          ("Net pay", tys("M"), M), ("Share of gross you keep", "=IFERROR(B10/B5,0)", "0%"), ("Average net per payslip", "=IFERROR(B10/B4,0)", M), ("Overtime + bonus", f'=SUMIFS({P_}$D$4:$D$63,{TY})+SUMIFS({P_}$E$4:$E$63,{TY})', M),
          ("Basic pay vs contract so far", f'=IFERROR(SUMIFS({P_}$C$4:$C$63,{TY})-Settings!$B$4/12*B4,"")', M), ("Payslips to check", f'=COUNTIF({P_}P4:P63,"Check")', "0")], start=4, wa=30, wb_=16)
db.conditional_formatting.add("B15", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db["A16"] = "Basic pay vs contract assumes monthly pay; a negative number means you've been paid less basic pay than your contract says."; db["A16"].font = Font(italic=True, color="777777")
header(db, ["Month", "Gross", "Deductions", "Net", "Hours"], [30, 11, 11, 11, 8], row=18, freeze=False)
for i, m in enumerate(MONTHS):
    r_ = 19 + i; db[f"A{r_}"] = f'=TEXT(EDATE(Settings!$B$6,{i}),"mmm yyyy")'
    rng = f'{PA},">="&EDATE(Settings!$B$6,{i}),{PA},"<"&EDATE(Settings!$B$6,{i + 1})'
    for c_, col in zip("BCDE", "GLMB"): db[f"{c_}{r_}"] = f"=SUMIFS({P_}${col}$4:${col}$63,{rng})"; db[f"{c_}{r_}"].number_format = M if c_ != "E" else "0"
db["G18"] = "Where gross pay goes"; db["G18"].font = Font(bold=True)
for i, (lab, ref) in enumerate([("Take-home", "B10"), ("Income tax", "B6"), ("Social security / NI", "B7"), ("Pension", "B8"), ("Other", "B9")]):
    db[f"G{19 + i}"] = lab; db[f"H{19 + i}"] = f"={ref}"; db[f"H{19 + i}"].number_format = M
db.column_dimensions["G"].width = 20
pc = PieChart(); pc.title = "Where gross pay goes"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=8, min_row=19, max_row=23)); pc.set_categories(Reference(db, min_col=7, min_row=19, max_row=23)); db.add_chart(pc, "J4")
bc = BarChart(); bc.title = "Gross and net by month"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=2, min_row=18, max_row=30), titles_from_data=True); bc.add_data(Reference(db, min_col=4, min_row=18, max_row=30), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(bc, "J21")
howto(wb, C, ["1. Settings: your yearly salary from your contract, the hours you expect per pay period and the date your tax year starts (1 January in many countries, 6 April in the UK, 1 July in Australia).",
              "2. Payslips: for each payslip, copy the pay date, hours, basic pay, overtime, bonus and any other pay, then the deductions: income tax, social security or National Insurance, pension and anything else.",
              "3. Gross, total deductions and net pay are added up for you. Type what actually arrived in your bank in Paid into bank: if it doesn't match the net pay, Check turns red so you can ask payroll.",
              "4. Year-to-date gross and tax are worked out from the start of your tax year, so you can compare them with the year-to-date figures on your payslip.",
              "5. Dashboard: gross, tax, social security, pension and net for the tax year, the share you keep, overtime and bonus, basic pay against your contract, payslips to check, a monthly table and charts.",
              "6. The sample is a made-up monthly salary with overtime and two bonuses. Delete it and add your own payslips."])
wb.save(OUT / "Payslip-Salary-Tracker.xlsx")
