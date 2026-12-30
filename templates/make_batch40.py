"""Round 45 spreadsheet products into products/. Run: python3 make_batch40.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(45); import math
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
# 1. Restaurant & cafe ratings log
C = "E8590C"; title, header = kit(C); wb = Workbook(); vs = wb.active; vs.title = "Visits"
title(vs, "Visits", "One row per meal out. Score the food, service, atmosphere and value from 1 to 5.")
header(vs, ["Date", "Place", "Type", "Cuisine", "City / area", "People", "Total bill", "Per person", "Food", "Service", "Atmosphere", "Value", "Score", "Go again?", "Best dish", "Notes"], [11, 20, 10, 11, 12, 7, 10, 10, 6, 7, 9, 6, 7, 9, 20, 20])
PL = [("Trattoria Verde", "Restaurant", "Italian", "Old Town"), ("Bean There", "Café", "Café", "Riverside"), ("Golden Lotus", "Restaurant", "Chinese", "Centre"), ("The Crown", "Pub", "British", "North"), ("Spice Route", "Restaurant", "Indian", "Centre"),
      ("Sakura Bar", "Restaurant", "Japanese", "Harbour"), ("Le Petit Coin", "Bistro", "French", "Old Town"), ("Taco Loco", "Takeaway", "Mexican", "Market"), ("Morning Glory", "Café", "Brunch", "Riverside"), ("Olive & Thyme", "Restaurant", "Greek", "Harbour")]
DSH = {"Italian": "Truffle tagliatelle", "Café": "Cinnamon bun", "Chinese": "Crispy duck", "British": "Fish and chips", "Indian": "Lamb rogan josh", "Japanese": "Salmon nigiri", "French": "Duck confit", "Mexican": "Al pastor tacos", "Brunch": "Shakshuka", "Greek": "Grilled octopus"}
qual = {p[0]: random.uniform(2.6, 4.8) for p in PL}; rows = []
for d in sorted(random.sample(range(1, 300), 34), reverse=True):
    p = random.choice(PL); q_ = qual[p[0]]; ppl = random.choice([1, 2, 2, 2, 3, 4]); pp = {"Café": 14, "Takeaway": 13, "Pub": 24, "Bistro": 38, "Restaurant": 35}[p[1]] * random.uniform(.8, 1.3)
    sc = [max(1, min(5, round(q_ + random.uniform(-1, 1)))) for _ in range(4)]
    rows.append((today - dt.timedelta(days=d), *p, ppl, round(pp * ppl, 2), *sc, "Yes" if q_ > 3.6 else ("Maybe" if q_ > 3 else "No"), DSH[p[2]]))
for i, row in enumerate(rows):
    r = 4 + i
    for c_, x in zip("ABCDEFGIJKLNO", row): vs[f"{c_}{r}"] = x
N = 1000
for r in range(4, N + 4):
    vs[f"A{r}"].number_format = "dd mmm yyyy"; vs[f"G{r}"].number_format = M; vs[f"H{r}"].number_format = M
    for x in "ABCDEFGIJKLNOP": vs[f"{x}{r}"].fill = BLUE
    vs[f"H{r}"] = f'=IF(OR(G{r}="",N(F{r})=0),"",G{r}/F{r})'
    vs[f"M{r}"] = f'=IF(COUNT(I{r}:L{r})=0,"",ROUND(AVERAGE(I{r}:L{r}),1))'; vs[f"M{r}"].number_format = "0.0"
v = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True); vs.add_data_validation(v); v.add(f"I4:L{N + 3}")
dv(vs, '"Restaurant,Café,Pub,Bistro,Takeaway,Bar,Street food,Bakery,Other"', f"C4:C{N + 3}"); dv(vs, '"Yes,Maybe,No"', f"N4:N{N + 3}")
vs.conditional_formatting.add(f"M4:M{N + 3}", ColorScaleRule(start_type="num", start_value=1, start_color="FFC9C9", mid_type="num", mid_value=3, mid_color="FFF3BF", end_type="num", end_value=5, end_color="B2F2BB"))
pl = wb.create_sheet("Places"); title(pl, "Places", "Each place you've been, with visits, average score and spend. Type the place names once.")
header(pl, ["Place", "Visits", "Average score", "Average per person", "Total spent", "Last visit", "Go again?"], [20, 7, 12, 13, 12, 12, 10])
VB = f"Visits!$B$4:$B${N + 3}"
for i, p in enumerate(PL): pl[f"A{4 + i}"] = p[0]
for r in range(4, 104):
    pl[f"A{r}"].fill = BLUE
    pl[f"B{r}"] = f'=IF(A{r}="","",COUNTIF({VB},A{r}))'
    pl[f"C{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",ROUND(AVERAGEIFS(Visits!$M$4:$M${N + 3},{VB},A{r}),1))'; pl[f"C{r}"].number_format = "0.0"
    pl[f"D{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",AVERAGEIFS(Visits!$H$4:$H${N + 3},{VB},A{r}))'; pl[f"D{r}"].number_format = M
    pl[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Visits!$G$4:$G${N + 3},{VB},A{r}))'; pl[f"E{r}"].number_format = M
    pl[f"F{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",_xlfn.MAXIFS(Visits!$A$4:$A${N + 3},{VB},A{r}))'; pl[f"F{r}"].number_format = "dd mmm yyyy"
    pl[f"G{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",INDEX(Visits!$N$4:$N${N + 3},MATCH(F{r},Visits!$A$4:$A${N + 3},0)))'
pl.conditional_formatting.add("C4:C103", ColorScaleRule(start_type="num", start_value=1, start_color="FFC9C9", mid_type="num", mid_value=3, mid_color="FFF3BF", end_type="num", end_value=5, end_color="B2F2BB"))
dv(vs, "=Places!$A$4:$A$103", f"B4:B{N + 3}")
db = wb.create_sheet("Dashboard", 0); title(db, "Eating Out Dashboard", "Where you've eaten, what it cost and your favourites."); year_cell(db)
Y1 = "DATE($B$3,1,1)"; Y2 = "DATE($B$3+1,1,1)"; VA = f"Visits!$A$4:$A${N + 3}"
kpis(db, [("Meals out this year", f'=COUNTIFS({VA},">="&{Y1},{VA},"<"&{Y2})', "0"), ("Spent this year", f'=SUMIFS(Visits!$G$4:$G${N + 3},{VA},">="&{Y1},{VA},"<"&{Y2})', M), ("Average per person", f'=IFERROR(AVERAGEIFS(Visits!$H$4:$H${N + 3},{VA},">="&{Y1},{VA},"<"&{Y2}),"")', M),
          ("Average score", f'=IFERROR(AVERAGEIFS(Visits!$M$4:$M${N + 3},{VA},">="&{Y1},{VA},"<"&{Y2}),"")', "0.0"), ("Places tried", "=COUNTIF(Places!B4:B103,\">0\")", "0"), ("Top-rated place", '=IFERROR(INDEX(Places!A4:A103,MATCH(MAX(Places!C4:C103),Places!C4:C103,0)),"")', "@"),
          ("Most visited", '=IFERROR(INDEX(Places!A4:A103,MATCH(MAX(Places!B4:B103),Places!B4:B103,0)),"")', "@"), ("Best value (score per 10 spent)", '=IFERROR(INDEX(Places!A4:A103,MATCH(MAX(Places!H4:H103),Places!H4:H103,0)),"")', "@")], start=4, wa=30, wb_=20)
for r in range(4, 104): pl[f"H{r}"] = f'=IF(OR(C{r}="",N(D{r})=0),"",C{r}/D{r}*10)'; pl[f"H{r}"].number_format = "0.00"
pl["H3"] = "Score per 10 spent"; pl["H3"].font = Font(bold=True, color="FFFFFF"); pl["H3"].fill = PatternFill("solid", fgColor=C); pl.column_dimensions["H"].width = 14
months_table(db, 14, [("Meals", "0", 'COUNTIFS(' + VA + ',">="&{m1},' + VA + ',"<"&{m2})'), ("Spent", M, 'SUMIFS(Visits!$G$4:$G$1003,' + VA + ',">="&{m1},' + VA + ',"<"&{m2})')])
bc = BarChart(); bc.title = "Spent per month"; bc.height = 7.5; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=14, max_row=26), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=15, max_row=26)); db.add_chart(bc, "E4")
b2 = BarChart(); b2.title = "Average score per place"; b2.type = "bar"; b2.height = 7.5; b2.width = 15; b2.legend = None
b2.add_data(Reference(pl, min_col=3, min_row=3, max_row=13), titles_from_data=True); b2.set_categories(Reference(pl, min_col=1, min_row=4, max_row=13)); db.add_chart(b2, "E20")
howto(wb, C, ["1. Places: type each restaurant, café or pub once. They appear in a drop-down on the Visits tab.",
              "2. Visits: add a row for every meal out with the date, place, type, cuisine, area, number of people and the total bill. The cost per person works out.",
              "3. Score food, service, atmosphere and value from 1 to 5; the overall score is the average and turns red, yellow or green. Note the best dish and whether you'd go again.",
              "4. Places tab: visits, average score, average cost per person, total spent, last visit and a score-per-money value rating for each place.",
              "5. Dashboard: meals out and spending this year, average cost and score, your top-rated, most visited and best-value places, plus monthly spending and per-place charts. Change the year in B3.",
              "6. The sample visits are made up; delete them to start."])
wb.save(OUT / "Restaurant-Cafe-Ratings-Log.xlsx")

# 2. Video game backlog
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); gm = wb.active; gm.title = "Games"
title(gm, "My games", "Your whole library and backlog: what you own, what you're playing and what you've finished.")
header(gm, ["Game", "Platform", "Genre", "Status", "Priority", "Price paid", "Est. hours", "Hours played", "% of est.", "Started", "Finished", "Days to finish", "Rating (1-10)", "Notes"], [24, 11, 12, 11, 8, 9, 8, 9, 8, 11, 11, 8, 8, 20])
GS = [("Starfall Odyssey", "PC", "RPG", 80), ("Kart Rally 9", "Switch", "Racing", 15), ("Hollow Depths", "PS5", "Metroidvania", 25), ("Farm Days", "Switch", "Simulation", 50), ("Neon Strike", "PC", "Shooter", 12), ("Puzzle Tower", "Mobile", "Puzzle", 8),
      ("Kingdoms of Ash", "PS5", "Strategy", 60), ("Pixel Quest", "Switch", "Platformer", 10), ("Deep Sea Diver", "PC", "Adventure", 14), ("Legends Arena", "Xbox", "Fighting", 20), ("Moonlit Manor", "PC", "Horror", 9), ("Sky Builders", "PC", "City builder", 40),
      ("Racing Legends", "Xbox", "Racing", 30), ("Mystery Island", "Switch", "Adventure", 18), ("Dragon Tactics", "PS5", "Strategy", 45), ("Ocean Explorer", "Mobile", "Casual", 6)]
ST = ["Finished", "Finished", "Playing", "Playing", "Finished", "Finished", "Backlog", "Finished", "Backlog", "Dropped", "Backlog", "Playing", "Wishlist", "Finished", "Backlog", "Finished"]
for i, ((n, p, g, h), s) in enumerate(zip(GS, ST)):
    r = 4 + i
    for c_, x in zip("ABCDEFG", [n, p, g, s, random.choice(["High", "Medium", "Low"]) if s in ("Backlog", "Wishlist") else "", round(random.choice([0, 9.99, 19.99, 29.99, 39.99, 59.99]), 2) if s != "Wishlist" else None, h]): gm[f"{c_}{r}"] = x
    if s in ("Finished", "Playing", "Dropped"):
        st_ = today - dt.timedelta(days=random.randint(20, 300)); gm[f"J{r}"] = st_
        gm[f"H{r}"] = round(h * (random.uniform(.9, 1.4) if s == "Finished" else random.uniform(.15, .6)), 1)
        if s == "Finished": gm[f"K{r}"] = min(today - dt.timedelta(days=2), st_ + dt.timedelta(days=random.randint(5, 60))); gm[f"M{r}"] = random.randint(6, 10)
N = 500
for r in range(4, N + 4):
    for x in "ABCDEFGHJKMN": gm[f"{x}{r}"].fill = BLUE
    for x in "JK": gm[f"{x}{r}"].number_format = "dd mmm yyyy"
    gm[f"F{r}"].number_format = M; gm[f"I{r}"].number_format = "0%"
    gm[f"I{r}"] = f'=IF(OR(N(G{r})=0,H{r}=""),"",H{r}/G{r})'
    gm[f"L{r}"] = f'=IF(OR(J{r}="",K{r}=""),"",K{r}-J{r})'
gm.conditional_formatting.add(f"I4:I{N + 3}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="9775FA"))
for t, col in [("Finished", "D3F9D8"), ("Playing", "D0EBFF"), ("Dropped", "F1F3F5"), ("Wishlist", "FFF3BF")]: gm.conditional_formatting.add(f"D4:D{N + 3}", CellIsRule(operator="equal", formula=[f'"{t}"'], fill=PatternFill("solid", fgColor=col)))
dv(gm, '"Backlog,Playing,Finished,Dropped,On hold,Wishlist"', f"D4:D{N + 3}"); dv(gm, '"High,Medium,Low"', f"E4:E{N + 3}"); dv(gm, '"PC,PS5,PS4,Xbox,Switch,Mobile,Retro,VR,Other"', f"B4:B{N + 3}")
ss = wb.create_sheet("Sessions"); title(ss, "Play sessions (optional)", "Log sessions to add up hours by month. If you use it, put =SUMIFS(...) in Hours played or just type totals there.")
header(ss, ["Date", "Game", "Hours", "Notes"], [11, 24, 8, 30])
k = 0
for i, s in enumerate(ST):
    if s == "Playing":
        for _ in range(6): ss[f"A{4 + k}"] = today - dt.timedelta(days=random.randint(0, 120)); ss[f"B{4 + k}"] = GS[i][0]; ss[f"C{4 + k}"] = round(random.uniform(.5, 3), 1); k += 1
for r in range(4, 2004):
    ss[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCD": ss[f"{x}{r}"].fill = BLUE
dv(ss, "=Games!$A$4:$A$503", "B4:B2003")
db = wb.create_sheet("Dashboard", 0); title(db, "Game Library Dashboard", "Your backlog, playtime and spending at a glance."); year_cell(db)
GD = f"Games!$D$4:$D${N + 3}"; GK = f"Games!$K$4:$K${N + 3}"
kpis(db, [("Games in library", f'=COUNTA(Games!A4:A{N + 3})-COUNTIF({GD},"Wishlist")', "0"), ("Backlog", f'=COUNTIF({GD},"Backlog")', "0"), ("Playing now", f'=COUNTIF({GD},"Playing")', "0"), ("Finished (all time)", f'=COUNTIF({GD},"Finished")', "0"),
          ("Finished this year", f'=COUNTIFS({GK},">="&DATE($B$3,1,1),{GK},"<"&DATE($B$3+1,1,1))', "0"), ("Hours to clear the backlog", f'=SUMIFS(Games!G4:G{N + 3},{GD},"Backlog")', "0"), ("Total hours played", f"=SUM(Games!H4:H{N + 3})", "0"),
          ("Total spent", f'=SUMIFS(Games!F4:F{N + 3},{GD},"<>Wishlist")', M), ("Cost per hour played", '=IFERROR(B11/B10,"")', M), ("Average rating of finished", f'=IFERROR(AVERAGEIFS(Games!M4:M{N + 3},{GD},"Finished"),"")', "0.0"),
          ("Top backlog pick (High priority, shortest)", f'=IFERROR(INDEX(Games!A4:A{N + 3},MATCH(_xlfn.MINIFS(Games!G4:G{N + 3},{GD},"Backlog",Games!E4:E{N + 3},"High"),IF(1,Games!G4:G{N + 3}),0)),"")', "@"),
          ("Session hours this month", '=SUMIFS(Sessions!C4:C2003,Sessions!A4:A2003,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))', "0.0")], start=4, wa=36, wb_=20)
db["B14"] = f'=IFERROR(INDEX(Games!A4:A{N + 3},MATCH(1,INDEX((Games!D4:D{N + 3}="Backlog")*(Games!E4:E{N + 3}="High")*(Games!G4:G{N + 3}=_xlfn.MINIFS(Games!G4:G{N + 3},{GD},"Backlog",Games!E4:E{N + 3},"High")),0),0)),"")'
header(db, ["Status", "Games"], [36, 10], row=18, freeze=False)
for i, s in enumerate(["Backlog", "Playing", "Finished", "Dropped", "On hold", "Wishlist"]): db[f"A{19 + i}"] = s; db[f"B{19 + i}"] = f'=COUNTIF({GD},A{19 + i})'
pc = PieChart(); pc.title = "Library by status"; pc.height = 7.5; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=18, max_row=24), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=19, max_row=24)); db.add_chart(pc, "D4")
header(db, ["Platform", "Games"], [36, 10], row=27, freeze=False)
for i, p in enumerate(["PC", "PS5", "Xbox", "Switch", "Mobile"]): db[f"A{28 + i}"] = p; db[f"B{28 + i}"] = f'=COUNTIFS(Games!B4:B{N + 3},A{28 + i},{GD},"<>Wishlist")'
bc = BarChart(); bc.title = "Games per platform"; bc.height = 7.5; bc.width = 12; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=27, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=28, max_row=32)); db.add_chart(bc, "D20")
howto(wb, C, ["1. Games: list every game you own or want, with platform, genre and status (Backlog, Playing, Finished, Dropped, On hold, Wishlist). Give backlog games a priority.",
              "2. Add the price you paid, an estimate of how long it takes to beat (from a guide or review) and your hours played. % of estimate fills in with a bar.",
              "3. Add start and finish dates and a rating out of 10 when you finish; days to finish works out.",
              "4. Sessions (optional): log play sessions to see hours this month.",
              "5. Dashboard: library size, backlog, playing and finished counts, games finished this year, hours needed to clear the backlog, total hours, total spent, cost per hour, your average rating, the shortest high-priority backlog game to play next, plus charts by status and platform.",
              "6. The sample games are made up; delete them to start."])
wb.save(OUT / "Video-Game-Backlog-Tracker.xlsx")

# 3. Trading card collection
C = "1971C2"; title, header = kit(C); wb = Workbook(); cd = wb.active; cd.title = "Cards"
title(cd, "Card collection", "Every card you own: what you paid, what it's worth now and your gain or loss.")
header(cd, ["Card name", "Game / sport", "Set", "Number", "Rarity", "Condition", "Graded?", "Grade", "Qty", "Paid each", "Value each", "Total paid", "Total value", "Gain / loss", "Gain %", "Value checked", "Where kept", "For trade?"], [22, 12, 16, 7, 10, 11, 8, 6, 5, 9, 9, 10, 10, 10, 8, 11, 12, 9])
CS = [("Ember Drake", "Fantasy TCG", "Dragon Age", "001", "Ultra rare"), ("Forest Sprite", "Fantasy TCG", "Dragon Age", "045", "Common"), ("Storm Titan", "Fantasy TCG", "Sky Realms", "012", "Secret rare"), ("Lava Golem", "Fantasy TCG", "Sky Realms", "078", "Rare"),
      ("Rookie Striker 2019", "Football", "Premier Stars", "R7", "Rookie"), ("Captain's Legacy", "Football", "Premier Stars", "C1", "Insert"), ("Home Run King", "Baseball", "Diamond Series", "HR3", "Autograph"), ("Slam Dunk Ace", "Basketball", "Court Kings", "23", "Parallel"),
      ("Moon Witch", "Fantasy TCG", "Night Market", "033", "Holo"), ("Iron Knight", "Fantasy TCG", "Night Market", "101", "Uncommon"), ("Goalkeeper Wall", "Football", "Premier Stars", "G4", "Common"), ("Crystal Phoenix", "Fantasy TCG", "Dragon Age", "150", "Ultra rare")]
for i, (n, g, s, no, ra) in enumerate(CS):
    r = 4 + i; paid = {"Common": .5, "Uncommon": 1, "Rare": 4, "Holo": 8, "Ultra rare": 25, "Secret rare": 60, "Rookie": 15, "Insert": 12, "Autograph": 90, "Parallel": 20}[ra] * random.uniform(.7, 1.4)
    gr = ra in ("Secret rare", "Autograph", "Ultra rare") and random.random() < .6
    for c_, x in zip("ABCDEFGHIJKPQR", [n, g, s, no, ra, random.choice(["Mint", "Near mint", "Near mint", "Excellent", "Good"]), "Yes" if gr else "No", random.choice([8, 9, 9.5, 10]) if gr else None, random.choice([1, 1, 1, 2, 3]) if ra in ("Common", "Uncommon") else 1,
                                           round(paid, 2), round(paid * random.uniform(.6, 2.6), 2), today - dt.timedelta(days=random.randint(1, 60)), random.choice(["Binder 1", "Binder 2", "Top loader box", "Display case"]), random.choice(["", "", "Yes"])]): cd[f"{c_}{r}"] = x
N = 1000
for r in range(4, N + 4):
    for x in "ABCDEFGHIJKPQR": cd[f"{x}{r}"].fill = BLUE
    for x in "JKLMN": cd[f"{x}{r}"].number_format = M
    cd[f"P{r}"].number_format = "dd mmm yyyy"; cd[f"O{r}"].number_format = "0%"
    cd[f"L{r}"] = f'=IF(A{r}="","",N(I{r})*N(J{r}))'; cd[f"M{r}"] = f'=IF(A{r}="","",N(I{r})*N(K{r}))'
    cd[f"N{r}"] = f'=IF(A{r}="","",M{r}-L{r})'; cd[f"O{r}"] = f'=IF(OR(A{r}="",N(L{r})=0),"",N{r}/L{r})'
cd.conditional_formatting.add(f"N4:N{N + 3}", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A")))
cd.conditional_formatting.add(f"N4:N{N + 3}", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="2B8A3E")))
cd.conditional_formatting.add(f"P4:P{N + 3}", FR(formula=[f'AND(P4<>"",TODAY()-P4>Settings!$B$4)'], fill=PatternFill("solid", fgColor="FFE066")))
dv(cd, '"Mint,Near mint,Excellent,Good,Played,Poor"', f"F4:F{N + 3}"); dv(cd, '"Yes,No"', f"G4:G{N + 3}"); dv(cd, '"Yes"', f"R4:R{N + 3}")
st = wb.create_sheet("Settings"); title(st, "Settings", "When a value check counts as out of date.")
inputs(st, [("Recheck values after this many days", 90, "0")], start=4); st.column_dimensions["A"].width = 40
sv = wb.create_sheet("Sets"); title(sv, "Sets", "Track how complete each set is. Type the set name and how many cards it has.")
header(sv, ["Set", "Game / sport", "Cards in set", "Different cards owned", "Complete", "Value of my cards"], [18, 13, 11, 14, 10, 14])
for i, (s, g, n) in enumerate([("Dragon Age", "Fantasy TCG", 165), ("Sky Realms", "Fantasy TCG", 120), ("Night Market", "Fantasy TCG", 140), ("Premier Stars", "Football", 220), ("Diamond Series", "Baseball", 200), ("Court Kings", "Basketball", 180)]):
    sv[f"A{4 + i}"] = s; sv[f"B{4 + i}"] = g; sv[f"C{4 + i}"] = n
for r in range(4, 54):
    for x in "ABC": sv[f"{x}{r}"].fill = BLUE
    sv[f"D{r}"] = f'=IF(A{r}="","",COUNTIF(Cards!$C$4:$C${N + 3},A{r}))'
    sv[f"E{r}"] = f'=IF(OR(A{r}="",N(C{r})=0),"",D{r}/C{r})'; sv[f"E{r}"].number_format = "0%"
    sv[f"F{r}"] = f'=IF(A{r}="","",SUMIFS(Cards!$M$4:$M${N + 3},Cards!$C$4:$C${N + 3},A{r}))'; sv[f"F{r}"].number_format = M
sv.conditional_formatting.add("E4:E53", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="4DABF7"))
dv(cd, "=Sets!$A$4:$A$53", f"C4:C{N + 3}")
db = wb.create_sheet("Dashboard", 0); title(db, "Collection Dashboard", "What your collection is worth and how it's doing.")
kpis(db, [("Cards (total quantity)", f"=SUM(Cards!I4:I{N + 3})", "0"), ("Different cards", f"=COUNTA(Cards!A4:A{N + 3})", "0"), ("Total paid", f"=SUM(Cards!L4:L{N + 3})", M), ("Current value", f"=SUM(Cards!M4:M{N + 3})", M),
          ("Gain / loss", "=B7-B6", M), ("Gain %", '=IFERROR(B8/B6,"")', "0%"), ("Most valuable card", f'=IFERROR(INDEX(Cards!A4:A{N + 3},MATCH(MAX(Cards!K4:K{N + 3}),Cards!K4:K{N + 3},0)),"")', "@"),
          ("Biggest gain", f'=IFERROR(INDEX(Cards!A4:A{N + 3},MATCH(MAX(Cards!N4:N{N + 3}),Cards!N4:N{N + 3},0)),"")', "@"), ("Graded cards", f'=COUNTIF(Cards!G4:G{N + 3},"Yes")', "0"), ("Cards for trade", f'=COUNTIF(Cards!R4:R{N + 3},"Yes")', "0"),
          ("Values to recheck", f'=COUNTIFS(Cards!P4:P{N + 3},"<"&TODAY()-Settings!B4,Cards!A4:A{N + 3},"<>")', "0")], start=4, wa=26, wb_=20)
db.conditional_formatting.add("B8", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A", bold=True)))
header(db, ["Game / sport", "Value"], [26, 14], row=17, freeze=False)
for i, g in enumerate(["Fantasy TCG", "Football", "Baseball", "Basketball"]): db[f"A{18 + i}"] = g; db[f"B{18 + i}"] = f'=SUMIFS(Cards!$M$4:$M${N + 3},Cards!$B$4:$B${N + 3},A{18 + i})'; db[f"B{18 + i}"].number_format = M
pc = PieChart(); pc.title = "Value by game / sport"; pc.height = 7.5; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=17, max_row=21), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=18, max_row=21)); db.add_chart(pc, "D4")
bc = BarChart(); bc.title = "Set completion"; bc.type = "bar"; bc.height = 7.5; bc.width = 12; bc.legend = None
bc.add_data(Reference(sv, min_col=5, min_row=3, max_row=9), titles_from_data=True); bc.set_categories(Reference(sv, min_col=1, min_row=4, max_row=9)); db.add_chart(bc, "D20")
howto(wb, C, ["1. Sets: add the sets you collect and how many cards are in each. Completion and value per set work out.",
              "2. Cards: one row per card with the game or sport, set, number, rarity, condition, grade if graded and how many copies you have.",
              "3. Type what you paid for each and its current value (from a price guide or recent sales) and the date you checked. Totals, gain or loss and gain % fill in, green for up and red for down.",
              "4. Value checks older than the days in Settings turn yellow so you know which prices to update.",
              "5. Dashboard: card count, total paid, current value, gain or loss, most valuable card, biggest gain, graded cards, cards for trade, values to recheck, value by game and set completion charts.",
              "6. Works for any trading card game or sports cards. The sample cards are made up; delete them to start."])
wb.save(OUT / "Trading-Card-Collection-Tracker.xlsx")

# 4. Concert & live shows log
C = "C2255C"; title, header = kit(C); wb = Workbook(); sh = wb.active; sh.title = "Shows"
title(sh, "Shows", "Every concert, festival, gig and show you've been to (and the ones coming up).")
header(sh, ["Date", "Artist / show", "Type", "Genre", "Venue", "City", "With", "Ticket price", "Extras (travel, food, merch)", "Total cost", "Rating (1-10)", "Highlight / setlist notes", "Status"], [11, 22, 10, 10, 18, 11, 14, 10, 13, 10, 8, 26, 10])
AR = [("The Midnight Owls", "Indie"), ("Silver Harbour", "Rock"), ("DJ Solstice", "Electronic"), ("Laura Vance", "Pop"), ("City Symphony", "Classical"), ("The Brass Section", "Jazz"), ("Echo Valley", "Folk"), ("Red Lantern", "Rock")]
VN = [("The Arena", "Zurich"), ("Old Mill Club", "Basel"), ("Concert Hall", "Zurich"), ("Lakeside Stage", "Lucerne"), ("Warehouse 9", "Bern")]
rows = []
for d in sorted(random.sample(range(-60, 700), 22), reverse=True):
    a = random.choice(AR); v = random.choice(VN); tp = random.choice(["Concert", "Concert", "Concert", "Festival", "Gig", "Theatre"]); price = {"Concert": random.randint(45, 120), "Festival": random.randint(150, 280), "Gig": random.randint(15, 35), "Theatre": random.randint(40, 90)}[tp]
    rows.append((today - dt.timedelta(days=d), a[0] if tp != "Festival" else random.choice(["Summer Sound Festival", "Lake Beats Festival"]), tp, a[1], v[0], v[1], random.choice(["Anna", "Tom", "Friends", "Alone", "Family"]), price, random.randint(0, 80), None if d < 0 else random.randint(6, 10)))
for i, row in enumerate(rows):
    r = 4 + i
    for c_, x in zip("ABCDEFGHIK", row): sh[f"{c_}{r}"] = x
N = 1000; SA = f"Shows!$A$4:$A${N + 3}"
for r in range(4, N + 4):
    sh[f"A{r}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGHIKL": sh[f"{x}{r}"].fill = BLUE
    for x in "HIJ": sh[f"{x}{r}"].number_format = M
    sh[f"J{r}"] = f'=IF(B{r}="","",N(H{r})+N(I{r}))'
    sh[f"M{r}"] = f'=IF(A{r}="","",IF(A{r}>TODAY(),"Upcoming","Been"))'
sh.conditional_formatting.add(f"M4:M{N + 3}", CellIsRule(operator="equal", formula=['"Upcoming"'], fill=PatternFill("solid", fgColor="FFE066")))
dv(sh, '"Concert,Festival,Gig,Theatre,Comedy,Opera,Musical,Other"', f"C4:C{N + 3}")
v = DataValidation(type="whole", operator="between", formula1="1", formula2="10", allow_blank=True); sh.add_data_validation(v); v.add(f"K4:K{N + 3}")
at = wb.create_sheet("Artists"); title(at, "Artists", "How many times you've seen each artist, and your average rating.")
header(at, ["Artist / show", "Times seen", "Average rating", "Total spent", "First time", "Last time"], [24, 10, 12, 12, 12, 12])
for i, a in enumerate([x[0] for x in AR] + ["Summer Sound Festival", "Lake Beats Festival"]): at[f"A{4 + i}"] = a
SB = f"Shows!$B$4:$B${N + 3}"; SM = f"Shows!$M$4:$M${N + 3}"
for r in range(4, 104):
    at[f"A{r}"].fill = BLUE
    at[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS({SB},A{r},{SM},"Been"))'
    at[f"C{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",IFERROR(AVERAGEIFS(Shows!$K$4:$K${N + 3},{SB},A{r}),""))'; at[f"C{r}"].number_format = "0.0"
    at[f"D{r}"] = f'=IF(A{r}="","",SUMIFS(Shows!$J$4:$J${N + 3},{SB},A{r},{SM},"Been"))'; at[f"D{r}"].number_format = M
    at[f"E{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",_xlfn.MINIFS({SA},{SB},A{r}))'; at[f"F{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),"",_xlfn.MAXIFS({SA},{SB},A{r},{SM},"Been"))'
    for x in "EF": at[f"{x}{r}"].number_format = "dd mmm yyyy"
db = wb.create_sheet("Dashboard", 0); title(db, "Live Shows Dashboard", "Shows seen, money spent and what's coming up."); year_cell(db)
Y = f'{SA},">="&DATE($B$3,1,1),{SA},"<"&DATE($B$3+1,1,1)'
kpis(db, [("Shows this year", f'=COUNTIFS({Y},{SM},"Been")', "0"), ("Spent this year", f'=SUMIFS(Shows!$J$4:$J${N + 3},{Y},{SM},"Been")', M), ("Average cost per show", '=IFERROR(B5/B4,"")', M), ("Shows all time", f'=COUNTIF({SM},"Been")', "0"),
          ("Different artists seen", '=COUNTIF(Artists!B4:B103,">0")', "0"), ("Most seen", '=IFERROR(INDEX(Artists!A4:A103,MATCH(MAX(Artists!B4:B103),Artists!B4:B103,0)),"")', "@"), ("Best rated show", f'=IFERROR(INDEX(Shows!B4:B{N + 3},MATCH(MAX(Shows!K4:K{N + 3}),Shows!K4:K{N + 3},0)),"")', "@"),
          ("Upcoming shows", f'=COUNTIF({SM},"Upcoming")', "0"), ("Next show", f'=IFERROR(INDEX(Shows!B4:B{N + 3},MATCH(_xlfn.MINIFS({SA},{SA},">"&TODAY()),{SA},0))&" on "&TEXT(_xlfn.MINIFS({SA},{SA},">"&TODAY()),"dd mmm yyyy"),"None booked")', "@"),
          ("Cities visited for shows", '=SUM(Cities!B4:B53)', "0")], start=4, wa=28, wb_=26)
ci = wb.create_sheet("Cities"); title(ci, "Cities", "Helper: type each city once to count where you've been to shows.")
header(ci, ["City", "Been (1/0)", "Shows"], [18, 10, 8])
for i, c_ in enumerate(sorted({x[1] for x in VN})): ci[f"A{4 + i}"] = c_
for r in range(4, 54):
    ci[f"A{r}"].fill = BLUE; ci[f"C{r}"] = f'=IF(A{r}="","",COUNTIFS(Shows!$F$4:$F${N + 3},A{r},{SM},"Been"))'; ci[f"B{r}"] = f'=IF(N(C{r})>0,1,0)'
db["A14"] = "Favourite venue"; db["A14"].font = Font(bold=True); db["B14"].fill = SOFT; db["B14"] = f'=IFERROR(INDEX(Shows!E4:E{N + 3},MATCH(MAX(Shows!K4:K{N + 3}),Shows!K4:K{N + 3},0)),"")'
months_table(db, 16, [("Shows", "0", 'COUNTIFS(' + SA + ',">="&{m1},' + SA + ',"<"&{m2})'), ("Spent", M, 'SUMIFS(Shows!$J$4:$J$1003,' + SA + ',">="&{m1},' + SA + ',"<"&{m2})')])
bc = BarChart(); bc.title = "Shows per month"; bc.height = 7.5; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E4")
header(db, ["Genre", "Shows"], [28, 10], row=31, freeze=False)
for i, g in enumerate(["Rock", "Pop", "Indie", "Electronic", "Jazz", "Classical", "Folk"]): db[f"A{32 + i}"] = g; db[f"B{32 + i}"] = f'=COUNTIFS(Shows!$D$4:$D${N + 3},A{32 + i},{SM},"Been")'
pc = PieChart(); pc.title = "Shows by genre"; pc.height = 7.5; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=31, max_row=38), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=32, max_row=38)); db.add_chart(pc, "E20")
howto(wb, C, ["1. Shows: add every concert, festival, gig or show with the date, artist, type, genre, venue, city, who you went with, ticket price and extras like travel, food and merch.",
              "2. Shows in the future are marked Upcoming (yellow); after the date they count as Been. Add a rating out of 10 and your highlights or setlist notes.",
              "3. Artists: type each artist or festival once to see how many times you've seen them, your average rating, total spent and first and last time.",
              "4. Dashboard: shows and spending this year, average cost, all-time count, artists seen, most seen, best rated show and favourite venue, upcoming shows and the next one, plus shows per month and by genre. Change the year in B3.",
              "5. Works for theatre, comedy, opera and sports events too.",
              "6. The sample shows are made up; delete them to start."])
wb.save(OUT / "Concert-Live-Shows-Log.xlsx")

# 5. No-spend challenge
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Challenge settings", "Set the length of your challenge, what counts as essential and your usual daily spending.")
inputs(st, [("Challenge start date", today - dt.timedelta(days=20), "dd mmm yyyy"), ("Length (days)", 31, "0"), ("Usual non-essential spend per day", 18, M), ("Goal: no-spend days", 22, "0"), ("Challenge end date", "=B4+B5-1", "dd mmm yyyy")], start=4)
st["B8"].fill = SOFT; st.column_dimensions["A"].width = 36; st.column_dimensions["B"].width = 16
st["A11"] = "Allowed essentials (don't break a no-spend day)"; st["A11"].font = Font(bold=True)
for i, e in enumerate(["Rent / mortgage", "Bills", "Groceries", "Petrol / transport", "Medicine", "Planned gift"]): st[f"A{12 + i}"] = e; st[f"A{12 + i}"].fill = BLUE
for r in range(18, 22): st[f"A{r}"].fill = BLUE
st["D11"] = "Non-essential categories"; st["D11"].font = Font(bold=True); st.column_dimensions["D"].width = 22
for i, e in enumerate(["Takeaway / eating out", "Coffee & snacks", "Clothes", "Online shopping", "Entertainment", "Hobbies", "Beauty", "Other"]): st[f"D{12 + i}"] = e; st[f"D{12 + i}"].fill = BLUE
sp = wb.create_sheet("Spending"); title(sp, "Spending log", "Log every purchase during the challenge. Essentials don't break your streak; anything else does.")
header(sp, ["Date", "What", "Category", "Amount", "Essential?", "How I felt / was it worth it?"], [11, 22, 20, 10, 10, 30])
CAT = ["Groceries", "Bills", "Petrol / transport", "Coffee & snacks", "Takeaway / eating out", "Online shopping", "Clothes", "Entertainment"]
s0 = st["B4"].value; days_in = max(0, min(31, (today - s0).days + 1)); rows = []
demo0 = s0 if days_in >= 10 else today - dt.timedelta(days=20)
for d in range(0, 21):
    dd = demo0 + dt.timedelta(days=d)
    if d % 3 == 0: rows.append((dd, "Weekly shop", "Groceries", round(random.uniform(45, 90), 2)))
    if random.random() < .22: c_ = random.choice(CAT[3:]); rows.append((dd, {"Coffee & snacks": "Latte", "Takeaway / eating out": "Pizza night", "Online shopping": "Phone case", "Clothes": "T-shirt", "Entertainment": "Cinema"}[c_], c_, round(random.uniform(4, 30), 2)))
    if d == 5: rows.append((dd, "Electricity", "Bills", 64.0))
for i, (dd, w, c_, a) in enumerate(rows):
    for col, x in zip("ABCD", [dd, w, c_, a]): sp[f"{col}{4 + i}"] = x
for r in range(4, 1004):
    sp[f"A{r}"].number_format = "dd mmm yyyy"; sp[f"D{r}"].number_format = M
    for x in "ABCDF": sp[f"{x}{r}"].fill = BLUE
    sp[f"E{r}"] = f'=IF(C{r}="","",IF(COUNTIF(Settings!$A$12:$A$21,C{r})>0,"Yes","No"))'
sp.conditional_formatting.add("E4:E1003", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
dv(sp, "=Categories!$A$4:$A$21", "C4:C1003")
ca = wb.create_sheet("Categories"); title(ca, "Categories", "Helper list for the drop-down: essentials, then non-essentials (from Settings).")
for i in range(10): ca[f"A{4 + i}"] = f'=IF(Settings!A{12 + i}="","",Settings!A{12 + i})'
for i in range(8): ca[f"A{14 + i}"] = f'=IF(Settings!D{12 + i}="","",Settings!D{12 + i})'
dy = wb.create_sheet("Calendar"); title(dy, "Challenge calendar", "One row per day. A day with no non-essential spending is a no-spend day (green).")
header(dy, ["Day", "Date", "Weekday", "Non-essential spent", "Essentials spent", "No-spend day?", "Streak", "Saved vs usual"], [6, 12, 9, 14, 13, 12, 8, 13])
for i in range(62):
    r = 4 + i; dy[f"A{r}"] = i + 1
    dy[f"B{r}"] = f'=IF(A{r}>Settings!$B$5,"",Settings!$B$4+A{r}-1)'; dy[f"B{r}"].number_format = "dd mmm yyyy"
    dy[f"C{r}"] = f'=IF(B{r}="","",{wkday(f"B{r}")})'
    dy[f"D{r}"] = f'=IF(B{r}="","",SUMIFS(Spending!$D$4:$D$1003,Spending!$A$4:$A$1003,B{r},Spending!$E$4:$E$1003,"No"))'
    dy[f"E{r}"] = f'=IF(B{r}="","",SUMIFS(Spending!$D$4:$D$1003,Spending!$A$4:$A$1003,B{r},Spending!$E$4:$E$1003,"Yes"))'
    dy[f"F{r}"] = f'=IF(OR(B{r}="",B{r}>TODAY()),"",IF(D{r}=0,"Yes","No"))'
    dy[f"G{r}"] = f'=IF(F{r}="","",IF(F{r}="Yes",{"1" if i == 0 else f"N(G{r - 1})+1"},0))'
    dy[f"H{r}"] = f'=IF(F{r}="","",Settings!$B$6-D{r})'
    for x in "DEH": dy[f"{x}{r}"].number_format = M
dy.conditional_formatting.add("F4:F65", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="B2F2BB")))
dy.conditional_formatting.add("F4:F65", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFC9C9")))
db = wb.create_sheet("Dashboard", 0); title(db, "No-Spend Challenge Dashboard", "How your challenge is going.")
kpis(db, [("Days so far", '=COUNTIF(Calendar!F4:F65,"Yes")+COUNTIF(Calendar!F4:F65,"No")', "0"), ("Days left", '=MAX(0,Settings!B8-MAX(TODAY(),Settings!B4-1))', "0"), ("No-spend days", '=COUNTIF(Calendar!F4:F65,"Yes")', "0"), ("Goal", "=Settings!B7", "0"),
          ("Goal progress", '=IFERROR(B6/B7,"")', "0%"), ("Current streak", '=IFERROR(LOOKUP(2,1/(Calendar!G4:G65<>""),Calendar!G4:G65),0)', "0"), ("Longest streak", "=MAX(Calendar!G4:G65)", "0"),
          ("Non-essential spent", "=SUM(Calendar!D4:D65)", M), ("Essentials spent", "=SUM(Calendar!E4:E65)", M), ("Saved vs usual spending", "=SUM(Calendar!H4:H65)", M), ("Biggest temptation (category)", '=IFERROR(INDEX(Categories!A14:A21,MATCH(MAX(Dashboard!B20:B27),Dashboard!B20:B27,0)),"")', "@")], start=4, wa=30, wb_=16)
db.conditional_formatting.add("B8", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="51CF66"))
header(db, ["Non-essential category", "Spent"], [30, 16], row=19, freeze=False)
for i in range(8): r = 20 + i; db[f"A{r}"] = f"=Categories!A{14 + i}"; db[f"B{r}"] = f'=SUMIFS(Spending!$D$4:$D$1003,Spending!$C$4:$C$1003,A{r})'; db[f"B{r}"].number_format = M
bc = BarChart(); bc.title = "Non-essential spending per day"; bc.height = 7.5; bc.width = 16; bc.legend = None
bc.add_data(Reference(dy, min_col=4, min_row=3, max_row=34), titles_from_data=True); bc.set_categories(Reference(dy, min_col=1, min_row=4, max_row=34)); db.add_chart(bc, "D4")
pc = PieChart(); pc.title = "Where the slips went"; pc.height = 7.5; pc.width = 12
pc.add_data(Reference(db, min_col=2, min_row=19, max_row=27), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=20, max_row=27)); db.add_chart(pc, "D20")
howto(wb, C, ["1. Settings: choose a start date and length (31 days for a month, 7 for a week, 365 for a year), your usual non-essential spending per day and a goal for no-spend days. List the essentials that are allowed and your non-essential categories.",
              "2. Spending: log every purchase with the date, what it was, the category and the amount. Essentials (from your Settings list) don't break a no-spend day; anything else turns red.",
              "3. Calendar: one row per challenge day, with non-essential and essential spending, a green Yes for no-spend days, your streak and how much you saved compared with a usual day.",
              "4. Dashboard: days so far and left, no-spend days against your goal, current and longest streak, spending, money saved, your biggest temptation and charts.",
              "5. Tip: write how you felt about each slip in the last column; it shows which purchases were really worth it.",
              "6. The sample purchases are made up; delete them to start."])
wb.save(OUT / "No-Spend-Challenge-Tracker.xlsx")
