"""Round 38 spreadsheet products into products/. Run: python3 make_batch33.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(38); import math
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

# 1. Poker home game ledger
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Sessions"
title(lg, "Session log", "One row per player per game night. Net is cash-out minus everything they bought in for.")
header(lg, ["Date", "Game / venue", "Player", "Buy-ins (total)", "Cash-out", "Net", "First row of night", "Notes"], [11, 18, 16, 12, 11, 11, 9, 24])
PL = ["Alex", "Sam", "Jordan", "Priya", "Marco", "Lena", "Tom", "Ines"]; rr = 4
for k in range(12):
    d = today - dt.timedelta(days=(12 - k) * 14 + random.randint(0, 2)); who = random.sample(PL, random.randint(5, 7)); bi = [20 * random.choice([1, 1, 2, 2, 3]) for _ in who]
    pot = sum(bi); w = [random.random() ** 2 for _ in who]; co = [round(pot * x / sum(w) / 5) * 5 for x in w]; co[-1] += pot - sum(co)
    if co[-1] < 0: co[co.index(max(co))] += co[-1]; co[-1] = 0
    for p, b, c in zip(who, bi, co):
        lg[f"A{rr}"], lg[f"B{rr}"], lg[f"C{rr}"], lg[f"D{rr}"], lg[f"E{rr}"] = d, random.choice(["Hold'em at Sam's", "Hold'em at Priya's", "Club night"]) if p == who[0] else None, p, b, c; rr += 1
    for r2 in range(rr - len(who), rr): lg[f"B{r2}"] = lg[f"B{rr - len(who)}"].value
for r_ in range(4, 1004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "DEF": lg[f"{x}{r_}"].number_format = M
    for x in "ABCDEH": lg[f"{x}{r_}"].fill = BLUE
    lg[f"F{r_}"] = f'=IF(C{r_}="","",N(E{r_})-N(D{r_}))'; lg[f"G{r_}"] = f'=IF(A{r_}="","",IF(COUNTIF($A$4:A{r_},A{r_})=1,1,0))'
lg.conditional_formatting.add("F4:F1003", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A")))
lg.conditional_formatting.add("F4:F1003", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="2B8A3E")))
pl = wb.create_sheet("Players"); title(pl, "Players", "Add everyone who plays. The leaderboard and the session dropdown use this list.")
header(pl, ["Player", "Nights played", "Total bought in", "Total cashed out", "Net result", "Average per night", "Winning nights", "Best night", "Return on buy-ins", "Rank"], [16, 10, 12, 12, 12, 12, 10, 11, 11, 7])
for i in range(30):
    r_ = 4 + i
    if i < len(PL): pl[f"A{r_}"] = PL[i]
    pl[f"A{r_}"].fill = BLUE; S = "Sessions!"
    pl[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIF({S}$C$4:$C$1003,A{r_}))'; pl[f"C{r_}"] = f'=IF(A{r_}="","",SUMIFS({S}$D$4:$D$1003,{S}$C$4:$C$1003,A{r_}))'; pl[f"D{r_}"] = f'=IF(A{r_}="","",SUMIFS({S}$E$4:$E$1003,{S}$C$4:$C$1003,A{r_}))'
    pl[f"E{r_}"] = f'=IF(A{r_}="","",D{r_}-C{r_})'; pl[f"F{r_}"] = f'=IF(OR(A{r_}="",N(B{r_})=0),"",E{r_}/B{r_})'; pl[f"G{r_}"] = f'=IF(A{r_}="","",COUNTIFS({S}$C$4:$C$1003,A{r_},{S}$F$4:$F$1003,">0"))'
    pl[f"H{r_}"] = f'=IF(OR(A{r_}="",N(B{r_})=0),"",_xlfn.MAXIFS({S}$F$4:$F$1003,{S}$C$4:$C$1003,A{r_}))'; pl[f"I{r_}"] = f'=IF(OR(A{r_}="",N(C{r_})=0),"",E{r_}/C{r_})'; pl[f"J{r_}"] = f'=IF(OR(A{r_}="",N(B{r_})=0),"",RANK(E{r_},$E$4:$E$33))'
    for x in "CDEFH": pl[f"{x}{r_}"].number_format = M
    pl[f"I{r_}"].number_format = "0%"
pl.conditional_formatting.add("E4:E33", DataBarRule(start_type="min", end_type="max", color=C))
dv(lg, "=Players!$A$4:$A$33", "C4:C1003")
st = wb.create_sheet("Settle up"); title(st, "Settle up a night", "Pick a date. Everyone who is down pays the banker; everyone who is up collects from the banker.")
inputs(st, [("Game night date", None, "dd mmm yyyy")], start=4); st["B4"] = "=MAX(Sessions!A4:A1003)"; st["B4"].fill = BLUE; st["C4"] = "← latest night by default; type any date to change it"; st["C4"].font = Font(italic=True, color="777777")
header(st, ["Player", "Bought in", "Cashed out", "Net", "Pays the bank", "Collects from the bank"], [16, 11, 11, 11, 13, 15], row=6, freeze=False)
for i in range(30):
    r_ = 7 + i
    st[f"A{r_}"] = f'=IF(Players!A{4 + i}="","",IF(COUNTIFS(Sessions!$C$4:$C$1003,Players!A{4 + i},Sessions!$A$4:$A$1003,$B$4)=0,"",Players!A{4 + i}))'
    st[f"B{r_}"] = f'=IF(A{r_}="","",SUMIFS(Sessions!$D$4:$D$1003,Sessions!$C$4:$C$1003,A{r_},Sessions!$A$4:$A$1003,$B$4))'; st[f"C{r_}"] = f'=IF(A{r_}="","",SUMIFS(Sessions!$E$4:$E$1003,Sessions!$C$4:$C$1003,A{r_},Sessions!$A$4:$A$1003,$B$4))'
    st[f"D{r_}"] = f'=IF(A{r_}="","",C{r_}-B{r_})'; st[f"E{r_}"] = f'=IF(A{r_}="","",IF(D{r_}<0,-D{r_},""))'; st[f"F{r_}"] = f'=IF(A{r_}="","",IF(D{r_}>0,D{r_},""))'
    for x in "BCDEF": st[f"{x}{r_}"].number_format = M
st["A38"] = "Totals"; st["A38"].font = Font(bold=True)
for x in "BCEF": st[f"{x}38"] = f"=SUM({x}7:{x}36)"; st[f"{x}38"].number_format = M; st[f"{x}38"].font = Font(bold=True)
st["A39"] = "Check (should be 0)"; st["B39"] = "=ROUND(C38-B38,2)"; st["B39"].number_format = M
st.conditional_formatting.add("B39", CellIsRule(operator="notEqual", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db = wb.create_sheet("Dashboard", 0); title(db, "Poker Night Dashboard", "All-time results from the session log.")
S = "Sessions!"
kpis(db, [("Game nights", f"=SUM({S}G4:G1003)", "0"), ("Players", "=COUNTA(Players!A4:A33)", "0"), ("Total bought in", f"=SUM({S}D4:D1003)", M), ("Average pot per night", "=IFERROR(B6/B4,0)", M),
          ("Balance check (should be 0)", f"=ROUND(SUM({S}E4:E1003)-SUM({S}D4:D1003),2)", M), ("Biggest winner overall", '=IFERROR(INDEX(Players!A4:A33,MATCH(MAX(Players!E4:E33),Players!E4:E33,0)),"")', "@"),
          ("Their net result", "=MAX(Players!E4:E33)", M), ("Best single night", f"=MAX({S}F4:F1003)", M), ("Best night by", f'=IFERROR(INDEX({S}C4:C1003,MATCH(B11,{S}F4:F1003,0)),"")', "@"),
          ("Most nights played", '=IFERROR(INDEX(Players!A4:A33,MATCH(MAX(Players!B4:B33),Players!B4:B33,0)),"")', "@"), ("Last game night", f"=MAX({S}A4:A1003)", "dd mmm yyyy")], start=4, wa=28, wb_=16)
db.conditional_formatting.add("B8", CellIsRule(operator="notEqual", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
bc = BarChart(); bc.title = "Net result by player"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(pl, min_col=5, min_row=3, max_row=3 + len(PL)), titles_from_data=True); bc.set_categories(Reference(pl, min_col=1, min_row=4, max_row=3 + len(PL))); db.add_chart(bc, "D4")
howto(wb, C, ["1. Players: list everyone who plays (up to 30).",
              "2. Sessions: after each game night add one row per player with the date, the game, everything they bought in for (including rebuys) and what they cashed out. Net works itself out.",
              "3. Settle up: pick a date (it starts on the latest night). Everyone who lost pays the banker and everyone who won collects. The check cell should be 0; if not, a buy-in or cash-out was mistyped.",
              "4. Players: the leaderboard shows nights played, totals, net result, average per night, winning nights, best night, return on buy-ins and rank.",
              "5. Dashboard: game nights, average pot, biggest winner, best single night, most nights played and a chart of everyone's results.",
              "6. For friendly home games and keeping track of who owes what. Check the rules where you live before playing for money. The sample is 12 nights among 8 friends; overwrite it with your own."])
wb.save(OUT / "Poker-Home-Game-Ledger.xlsx")

# 2. Bowling score tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); gm = wb.active; gm.title = "Games"
title(gm, "Games", "Type the pins knocked down for each ball. A strike is 10 on the first ball (leave the second empty). Scores add up like a real scoresheet.")
heads = ["Date", "Bowler", "Lane / centre"]
for f in range(1, 10): heads += [f"F{f} b1", f"F{f} b2"]
heads += ["F10 b1", "F10 b2", "F10 b3"] + [f"After F{f}" for f in range(1, 11)] + ["Score", "Strikes", "Spares", "Open frames"]
header(gm, heads, [11, 12, 14] + [5] * 21 + [7] * 10 + [7, 7, 7, 7])
A_ = lambda f: L(4 + 2 * (f - 1)); B_ = lambda f: L(5 + 2 * (f - 1)); T = [L(22), L(23), L(24)]; CU = lambda f: L(24 + f)
def fscore(f, r):
    a, b = f"{A_(f)}{r}", f"{B_(f)}{r}"
    n1 = f"{A_(f + 1)}{r}" if f <= 8 else f"{T[0]}{r}"
    if f <= 7: n2 = f"IF({A_(f + 1)}{r}=10,N({A_(f + 2)}{r}),N({B_(f + 1)}{r}))"
    elif f == 8: n2 = f"IF({A_(9)}{r}=10,N({T[0]}{r}),N({B_(9)}{r}))"
    else: n2 = f"N({T[1]}{r})"
    return f"IF({a}=10,10+N({n1})+{n2},IF(N({a})+N({b})=10,10+N({n1}),N({a})+N({b})))"
def sim(skill):
    rolls = []
    for f in range(10):
        p1 = 10 if random.random() < skill else min(9, int(random.triangular(5, 10, 8.5)))
        if f < 9:
            if p1 == 10: rolls.append([10, None])
            else: rolls.append([p1, (10 - p1) if random.random() < skill + .2 else random.randint(0, 10 - p1 - 1)])
        else:
            if p1 == 10:
                q = 10 if random.random() < skill else random.randint(5, 9); r3 = (10 if random.random() < skill else random.randint(4, 9)) if q == 10 else (10 - q if random.random() < .5 else random.randint(0, 9 - q))
                rolls.append([10, q, r3])
            else:
                q = (10 - p1) if random.random() < skill + .2 else random.randint(0, 9 - p1)
                rolls.append([p1, q, random.randint(5, 10) if p1 + q == 10 else None])
    return rolls
def true_score(rolls):
    flat = [];
    for fr in rolls[:9]: flat += [x for x in fr if x is not None]
    s = 0; i = 0
    for f in range(9):
        if flat[i] == 10: s += 10 + (flat[i + 1] if i + 1 < len(flat) else 0) + (flat[i + 2] if i + 2 < len(flat) else 0); i += 1
        elif flat[i] + flat[i + 1] == 10: s += 10 + (flat[i + 2] if i + 2 < len(flat) else 0); i += 2
        else: s += flat[i] + flat[i + 1]; i += 2
    return s
EXP = []; rr = 4; BW = [("Dana", .38), ("Chris", .22), ("Mia", .30)]
for k in range(36):
    nm, sk = BW[k % 3]; rolls = sim(sk); d = today - dt.timedelta(days=(36 - k) // 3 * 7)
    gm[f"A{rr}"], gm[f"B{rr}"], gm[f"C{rr}"] = d, nm, "Strike Lanes"
    for f in range(9):
        gm[f"{A_(f + 1)}{rr}"] = rolls[f][0]
        if rolls[f][1] is not None: gm[f"{B_(f + 1)}{rr}"] = rolls[f][1]
    for j in range(3):
        if rolls[9][j] is not None: gm[f"{T[j]}{rr}"] = rolls[9][j]
    # expected score: frames 1-9 using flattened rolls incl frame 10
    flat = []
    for fr in rolls[:9]: flat += [x for x in fr if x is not None]
    flat += [x for x in rolls[9] if x is not None]
    s = 0; i = 0
    for f in range(9):
        if flat[i] == 10: s += 10 + flat[i + 1] + flat[i + 2]; i += 1
        elif flat[i] + flat[i + 1] == 10: s += 10 + flat[i + 2]; i += 2
        else: s += flat[i] + flat[i + 1]; i += 2
    s += sum(x for x in rolls[9] if x is not None); EXP.append(s); rr += 1
for r_ in range(4, 504):
    gm[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in ["A", "B", "C"] + [L(4 + j) for j in range(21)]: gm[f"{x}{r_}"].fill = BLUE
    for f in range(1, 10): gm[f"{CU(f)}{r_}"] = f'=IF(OR($B{r_}="",{A_(f)}{r_}=""),"",' + (f"{CU(f - 1)}{r_}+" if f > 1 else "") + fscore(f, r_) + ")"
    gm[f"{CU(10)}{r_}"] = f'=IF(OR($B{r_}="",{T[0]}{r_}=""),"",{CU(9)}{r_}+N({T[0]}{r_})+N({T[1]}{r_})+N({T[2]}{r_}))'
    gm[f"{L(35)}{r_}"] = f'=IF({CU(10)}{r_}="","",{CU(10)}{r_})'
    gm[f"{L(36)}{r_}"] = f'=IF({L(35)}{r_}="","",' + "+".join(f"({A_(f)}{r_}=10)" for f in range(1, 10)) + f"+({T[0]}{r_}=10))"
    gm[f"{L(37)}{r_}"] = f'=IF({L(35)}{r_}="","",' + "+".join(f"AND(N({A_(f)}{r_})<10,N({A_(f)}{r_})+N({B_(f)}{r_})=10)" for f in range(1, 10)) + f"+AND(N({T[0]}{r_})<10,N({T[0]}{r_})+N({T[1]}{r_})=10))"
    gm[f"{L(38)}{r_}"] = f'=IF({L(35)}{r_}="","",10-{L(36)}{r_}-{L(37)}{r_})'
    gm[f"{L(35)}{r_}"].font = Font(bold=True)
dv(gm, '"0,1,2,3,4,5,6,7,8,9,10"', f"D4:{L(24)}503")
gm.conditional_formatting.add(f"D4:{L(24)}503", CellIsRule(operator="equal", formula=["10"], fill=PatternFill("solid", fgColor="FFE066")))
G = "Games!"; SC = f"{G}${L(35)}$4:${L(35)}$503"; BWR = f"{G}$B$4:$B$503"
db = wb.create_sheet("Dashboard", 0); title(db, "Bowling Dashboard", "Averages, best games and strike and spare rates for every bowler.")
kpis(db, [("Games bowled", f"=COUNT({SC})", "0"), ("Overall average", f"=IFERROR(AVERAGE({SC}),0)", "0.0"), ("High game", f"=MAX({SC})", "0"), ("High game by", f'=IFERROR(INDEX({BWR},MATCH(B6,{SC},0)),"")', "@"),
          ("Games of 200 or more", f'=COUNTIF({SC},">=200")', "0"), ("Strikes", f"=SUM({G}{L(36)}4:{L(36)}503)", "0"), ("Spares", f"=SUM({G}{L(37)}4:{L(37)}503)", "0"), ("Strike rate (per frame)", "=IFERROR(B9/(B4*10),0)", "0%"),
          ("Spare rate (per frame)", "=IFERROR(B10/(B4*10),0)", "0%")], start=4, wa=26, wb_=14)
for c_, h, w in zip("DEFGHIJK", ["Bowler", "Games", "Average", "High game", "Low game", "Strikes / game", "Spares / game", "Last 5 games"], [12, 8, 9, 10, 9, 13, 13, 12]):
    db[f"{c_}3"] = h; db[f"{c_}3"].font = Font(bold=True, color="FFFFFF"); db[f"{c_}3"].fill = PatternFill("solid", fgColor=C); db.column_dimensions[c_].width = w
for i in range(8):
    r_ = 4 + i
    if i < 3: db[f"D{r_}"] = BW[i][0]
    db[f"D{r_}"].fill = BLUE
    db[f"E{r_}"] = f'=IF(D{r_}="","",COUNTIFS({BWR},D{r_},{SC},">=0"))'; db[f"F{r_}"] = f'=IF(N(E{r_})=0,"",AVERAGEIFS({SC},{BWR},D{r_}))'; db[f"G{r_}"] = f'=IF(N(E{r_})=0,"",_xlfn.MAXIFS({SC},{BWR},D{r_}))'
    db[f"H{r_}"] = f'=IF(N(E{r_})=0,"",_xlfn.MINIFS({SC},{BWR},D{r_}))'; db[f"I{r_}"] = f'=IF(N(E{r_})=0,"",SUMIFS({G}${L(36)}$4:${L(36)}$503,{BWR},D{r_})/E{r_})'; db[f"J{r_}"] = f'=IF(N(E{r_})=0,"",SUMIFS({G}${L(37)}$4:${L(37)}$503,{BWR},D{r_})/E{r_})'
    db[f"K{r_}"] = f'=IF(N(E{r_})=0,"",AVERAGEIFS({SC},{BWR},D{r_},{G}$AN$4:$AN$503,"<=5"))'
    for x in "FIJK": db[f"{x}{r_}"].number_format = "0.0"
for r_ in range(4, 504): gm[f"AN{r_}"] = f'=IF(OR(B{r_}="",{L(35)}{r_}=""),"",COUNTIFS(B{r_}:$B$503,B{r_},{L(35)}{r_}:${L(35)}$503,">=0"))'
gm["AN3"] = "Recent # (helper)"; gm["AN3"].font = Font(bold=True, color="999999")
db.column_dimensions["A"].width = 26
lc = LineChart(); lc.title = "Scores, game by game"; lc.height = 8; lc.width = 18
lc.add_data(Reference(gm, min_col=35, min_row=3, max_row=3 + len(EXP)), titles_from_data=True); lc.legend = None; db.add_chart(lc, "D14")
howto(wb, C, ["1. Games: one row per game. Enter the date, bowler and centre, then the pins for each ball. A strike is 10 on the first ball: leave the second ball of that frame empty. In the 10th frame you get a third ball after a strike or spare.",
              "2. The running score after each frame, the final score, strikes, spares and open frames are worked out with the standard ten-pin rules (a strike scores 10 plus the next two balls, a spare 10 plus the next ball). Strikes are highlighted in yellow.",
              "3. Dashboard: games, overall average, high game and who bowled it, 200+ games, strike and spare rates, a table for each bowler (average, high, low, strikes and spares per game, average of their last 5 games) and a chart of every score.",
              "4. Add bowlers by typing their names in the Bowler column on the Dashboard table (up to 8).",
              "5. The sample is three friends' league nights; overwrite it with your own."])
wb.save(OUT / "Bowling-Score-Tracker.xlsx")
_json_exp = EXP

# 3. Birthday & anniversary tracker
C = "D6336C"; title, header = kit(C); wb = Workbook(); pp = wb.active; pp.title = "Dates"
title(pp, "Birthdays & anniversaries", "Add each date once. Next date, days to go, age and weekday work themselves out every year.")
header(pp, ["Name", "Relationship", "Occasion", "Date", "Year known?", "Next date", "Days to go", "Turning / years", "Day of week", "Gift idea", "Budget", "Spent", "Card / gift sent?", "Sort key"], [18, 13, 12, 11, 9, 11, 9, 10, 9, 22, 9, 9, 10, 8])
PEOPLE = [("Mum", "Family", "Birthday", 1964), ("Dad", "Family", "Birthday", 1961), ("Mum & Dad", "Family", "Anniversary", 1988), ("Grandma", "Family", "Birthday", 1940), ("Ella", "Sister", "Birthday", 1995), ("Leo", "Nephew", "Birthday", 2019),
          ("Ava", "Niece", "Birthday", 2016), ("Sophie", "Friend", "Birthday", 1993), ("James", "Friend", "Birthday", None), ("Nadia & Tom", "Friends", "Anniversary", 2018), ("Raj", "Colleague", "Birthday", None), ("Hannah", "Friend", "Birthday", 1992),
          ("Us", "Partner", "Anniversary", 2017), ("Max", "Partner", "Birthday", 1991), ("Uncle Ben", "Family", "Birthday", 1958), ("Zoe", "Godchild", "Birthday", 2021)]
GIFT = ["Flowers", "Book", "Concert tickets", "Spa voucher", "LEGO set", "Board game", "Dinner out", "Photo album", "Scarf", "Wine", "Plant", ""]
for i, (n, rel, oc, yr) in enumerate(PEOPLE):
    r_ = 4 + i; md = dt.date(2000, random.randint(1, 12), random.randint(1, 28))
    pp[f"A{r_}"], pp[f"B{r_}"], pp[f"C{r_}"] = n, rel, oc; pp[f"D{r_}"] = dt.date(yr or 1900, md.month, md.day); pp[f"E{r_}"] = "Yes" if yr else "No"
    pp[f"J{r_}"] = random.choice(GIFT); pp[f"K{r_}"] = random.choice([20, 25, 30, 40, 50, 80]); 
    if random.random() < .4: pp[f"L{r_}"] = pp[f"K{r_}"].value - random.choice([0, 5, -5])
for r_ in range(4, 204):
    for x in "ABCDEJKLM": pp[f"{x}{r_}"].fill = BLUE
    pp[f"D{r_}"].number_format = "dd mmm yyyy"; pp[f"F{r_}"].number_format = "ddd dd mmm yyyy"; pp[f"K{r_}"].number_format = M; pp[f"L{r_}"].number_format = M
    pp[f"F{r_}"] = f'=IF(D{r_}="","",IF(DATE(YEAR(TODAY()),MONTH(D{r_}),DAY(D{r_}))>=TODAY(),DATE(YEAR(TODAY()),MONTH(D{r_}),DAY(D{r_})),DATE(YEAR(TODAY())+1,MONTH(D{r_}),DAY(D{r_}))))'
    pp[f"G{r_}"] = f'=IF(F{r_}="","",F{r_}-TODAY())'; pp[f"H{r_}"] = f'=IF(OR(F{r_}="",E{r_}<>"Yes"),"",YEAR(F{r_})-YEAR(D{r_}))'; pp[f"I{r_}"] = f'=IF(F{r_}="","",{wkday(f"F{r_}")})'
    pp[f"N{r_}"] = f'=IF(G{r_}="","",G{r_}+ROW()/100000)'
dv(pp, '"Birthday,Anniversary,Name day,Memorial,Other"', "C4:C203"); dv(pp, '"Yes,No"', "E4:E203"); dv(pp, '"Yes,No"', "M4:M203")
pp.conditional_formatting.add("G4:G203", FormulaRule(formula=['AND(G4<>"",G4<=7)'], fill=PatternFill("solid", fgColor="FFC9C9")))
pp.conditional_formatting.add("G4:G203", FormulaRule(formula=['AND(G4<>"",G4>7,G4<=30)'], fill=PatternFill("solid", fgColor="FFF3BF")))
pp.conditional_formatting.add("H4:H203", FormulaRule(formula=['AND(H4<>"",MOD(H4,10)=0)'], font=Font(bold=True, color=C)))
pp["A2"].value = "Year unknown? Type any year (for example 1900) and choose No under Year known?, so no age is shown. 29 February dates show as 1 March in other years."
up = wb.create_sheet("Coming up"); title(up, "Coming up", "The next 20 dates in order. Bold numbers are milestone ages and anniversaries.")
header(up, ["#", "Name", "Occasion", "Date", "Days to go", "Turning / years", "Gift idea", "Budget", "Sent?"], [5, 18, 12, 15, 9, 10, 22, 9, 8])
for k in range(20):
    r_ = 4 + k; P_ = "Dates!"; m_ = f"MATCH(SMALL({P_}$N$4:$N$203,{k + 1}),{P_}$N$4:$N$203,0)"
    up[f"A{r_}"] = k + 1
    for c_, src in zip("BCDEFGHI", "ACFGHJKM"): up[f"{c_}{r_}"] = f'=IFERROR(IF(INDEX({P_}${src}$4:${src}$203,{m_})="","",INDEX({P_}${src}$4:${src}$203,{m_})),"")'
    up[f"D{r_}"].number_format = "ddd dd mmm"; up[f"H{r_}"].number_format = M
up.conditional_formatting.add("F4:F23", FormulaRule(formula=['AND(F4<>"",MOD(F4,10)=0)'], font=Font(bold=True, color=C)))
up.conditional_formatting.add("E4:E23", FormulaRule(formula=['AND(E4<>"",E4<=7)'], fill=PatternFill("solid", fgColor="FFC9C9")))
db = wb.create_sheet("Dashboard", 0); title(db, "Birthday Dashboard", "Never miss a date. Everything updates from the Dates sheet each day.")
P_ = "Dates!"
kpis(db, [("Dates saved", f"=COUNTA({P_}A4:A203)", "0"), ("Next up", "='Coming up'!B4&\" (\"&'Coming up'!C4&\")\"", "@"), ("Next date", "='Coming up'!D4", "ddd dd mmm"), ("Days to go", "='Coming up'!E4", "0"),
          ("In the next 7 days", f'=COUNTIFS({P_}G4:G203,"<=7")', "0"), ("In the next 30 days", f'=COUNTIFS({P_}G4:G203,"<=30")', "0"), ("Milestones in the next year (ages/years ending in 0)", f'=SUMPRODUCT(({P_}H4:H203<>"")*(MOD(N(+{P_}H4:H203),10)=0)*({P_}H4:H203<>0))', "0"),
          ("Gift budget (all)", f"=SUM({P_}K4:K203)", M), ("Spent so far", f"=SUM({P_}L4:L203)", M), ("Cards / gifts sent", f'=COUNTIF({P_}M4:M203,"Yes")', "0")], start=4, wa=40, wb_=22)
for r_ in range(4, 204): pp[f"O{r_}"] = f'=IF(H{r_}="",0,IF(AND(H{r_}>0,MOD(H{r_},10)=0),1,0))'
pp["O3"] = "Milestone (helper)"; pp["O3"].font = Font(bold=True, color="999999")
db["B10"] = f"=SUM({P_}O4:O203)"
db["D3"], db["E3"], db["F3"] = "Month", "Dates", "Budget"
for i, m in enumerate(MONTHS):
    r_ = 4 + i; db[f"D{r_}"] = m
    for r2 in range(4, 204): pass
    db[f"E{r_}"] = f'=COUNTIFS({P_}$P$4:$P$203,{i + 1})'; db[f"F{r_}"] = f'=SUMIFS({P_}$K$4:$K$203,{P_}$P$4:$P$203,{i + 1})'; db[f"F{r_}"].number_format = M
for r_ in range(4, 204): pp[f"P{r_}"] = f'=IF(D{r_}="","",MONTH(D{r_}))'
pp["P3"] = "Month (helper)"; pp["P3"].font = Font(bold=True, color="999999")
for c, w in zip("DEF", [8, 8, 10]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
bc = BarChart(); bc.title = "Dates by month"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=15)); db.add_chart(bc, "H3")
howto(wb, C, ["1. Dates: add each birthday, anniversary or other date once, with the original date. If you don't know the year, type any year and choose No under Year known?.",
              "2. Next date, days to go, the age they are turning (or years married), and the weekday it falls on update by themselves every day and roll over to next year after each date.",
              "3. Dates within a week turn red and within a month yellow. Milestone ages and anniversaries (ending in 0) are shown in bold.",
              "4. Note a gift idea, budget and what you spent, and tick when the card or gift is sent.",
              "5. Coming up: the next 20 dates in order. Dashboard: what's next, how many dates in the next 7 and 30 days, milestones, gift budget and spending, and dates by month with a chart.",
              "6. The sample is a typical family and friends list; overwrite it with your own."])
wb.save(OUT / "Birthday-Anniversary-Tracker.xlsx")

# 4. Family screen time tracker
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); stg = wb.active; stg.title = "Settings"
title(stg, "Children & daily limits", "Set a daily limit in minutes for school days and for weekends. Limits are yours to choose.")
header(stg, ["Child", "Age", "School-day limit (min)", "Weekend limit (min)"], [16, 7, 16, 16], freeze=False)
KIDS = [("Maya", 11, 90, 150), ("Oscar", 8, 60, 120), ("Lily", 5, 30, 60)]
for i in range(6):
    r_ = 4 + i
    if i < len(KIDS): stg[f"A{r_}"], stg[f"B{r_}"], stg[f"C{r_}"], stg[f"D{r_}"] = KIDS[i]
    for x in "ABCD": stg[f"{x}{r_}"].fill = BLUE
stg["A12"] = "Count as screen time against the limit"; stg["A12"].font = Font(bold=True)
header(stg, ["Activity", "Counts toward limit?"], [16, 16], row=13, freeze=False)
ACT = [("Video / TV", "Yes"), ("Games", "Yes"), ("Social / chat", "Yes"), ("Educational", "No"), ("Homework", "No"), ("Creative", "Yes"), ("Video call family", "No")]
for i, (a, yn) in enumerate(ACT): stg[f"A{14 + i}"], stg[f"B{14 + i}"] = a, yn; stg[f"A{14 + i}"].fill = BLUE; stg[f"B{14 + i}"].fill = BLUE
dv(stg, '"Yes,No"', "B14:B23")
lgs = wb.create_sheet("Log"); title(lgs, "Screen time log", "One row per session (or one per child per day if you prefer). Counted minutes follow your Settings.")
header(lgs, ["Date", "Child", "Device", "Activity", "Minutes", "Day", "Counts?", "Counted minutes", "Notes"], [11, 12, 12, 16, 8, 7, 8, 10, 24])
DEV = ["TV", "Tablet", "Phone", "Console", "Computer"]; rr = 4
for dd in range(28, -1, -1):
    d = today - dt.timedelta(days=dd); we = d.weekday() >= 5
    for (n, age, lim1, lim2) in KIDS:
        for _ in range(random.randint(1, 3)):
            a = random.choices([x for x, _ in ACT], [30, 25, 14 if age > 9 else 0, 15, 10 if age > 6 else 0, 8, 4])[0]
            dev = random.choice(["Phone", "Tablet"]) if a == "Social / chat" else random.choice(DEV if age > 7 else ["TV", "Tablet"])
            mins = random.choice([15, 20, 30, 30, 45, 60]) * (1.4 if we else 1)
            lgs[f"A{rr}"], lgs[f"B{rr}"], lgs[f"C{rr}"], lgs[f"D{rr}"], lgs[f"E{rr}"] = d, n, dev, a, int(mins); rr += 1
for r_ in range(4, 3004):
    lgs[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEI": lgs[f"{x}{r_}"].fill = BLUE
    lgs[f"F{r_}"] = f'=IF(A{r_}="","",{wkday(f"A{r_}")})'; lgs[f"G{r_}"] = f'=IF(D{r_}="","",IFERROR(INDEX(Settings!$B$14:$B$23,MATCH(D{r_},Settings!$A$14:$A$23,0)),"Yes"))'
    lgs[f"H{r_}"] = f'=IF(OR(A{r_}="",G{r_}<>"Yes"),0,N(E{r_}))'
dv(lgs, "=Settings!$A$4:$A$9", "B4:B3003"); dv(lgs, '"' + ",".join(DEV) + ',Other"', "C4:C3003"); dv(lgs, "=Settings!$A$14:$A$23", "D4:D3003")
wk = wb.create_sheet("Last 14 days"); title(wk, "Last 14 days", "Counted minutes per child per day. Red means over that day's limit.")
wk["A3"] = "Date"; wk["B3"] = "Day"; wk["A3"].font = wk["B3"].font = Font(bold=True)
for j in range(6):
    c_ = L(3 + j); wk[f"{c_}3"] = f'=IF(Settings!A{4 + j}="","",Settings!A{4 + j})'; wk[f"{c_}3"].font = Font(bold=True); wk.column_dimensions[c_].width = 11
    lc_ = L(10 + j); wk[f"{lc_}3"] = f'=IF({c_}3="","","Limit "&{c_}3)'; wk[f"{lc_}3"].font = Font(bold=True, color="999999"); wk.column_dimensions[lc_].width = 11
for k in range(14):
    r_ = 4 + k; wk[f"A{r_}"] = f"=TODAY()-{13 - k}"; wk[f"A{r_}"].number_format = "dd mmm"; wk[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    for j in range(6):
        c_ = L(3 + j); lc_ = L(10 + j)
        wk[f"{c_}{r_}"] = f'=IF({c_}$3="","",SUMIFS(Log!$H$4:$H$3003,Log!$B$4:$B$3003,{c_}$3,Log!$A$4:$A$3003,$A{r_}))'
        wk[f"{lc_}{r_}"] = f'=IF({c_}$3="","",IF(WEEKDAY($A{r_},2)>5,Settings!$D${4 + j},Settings!$C${4 + j}))'
        wk.conditional_formatting.add(f"{c_}{r_}", FormulaRule(formula=[f'AND({c_}{r_}<>"",N({c_}{r_})>N({lc_}{r_}))'], fill=PatternFill("solid", fgColor="FFC9C9")))
wk.column_dimensions["A"].width = 10
db = wb.create_sheet("Dashboard", 0); title(db, "Screen Time Dashboard", "How each child's screen time compares with the limits you set.")
header(db, ["Child", "Avg counted min/day (7 days)", "Avg limit", "Days over limit (14)", "Total minutes (7 days)", "Educational / homework share", "Most-used device"], [14, 16, 10, 14, 14, 16, 14], row=3, freeze=False)
for j in range(6):
    r_ = 4 + j; nm = f"Settings!A{4 + j}"; cc = L(3 + j); lcc = L(10 + j)
    db[f"A{r_}"] = f'=IF({nm}="","",{nm})'
    db[f"B{r_}"] = f"=IF(A{r_}=\"\",\"\",SUMIFS(Log!$H$4:$H$3003,Log!$B$4:$B$3003,A{r_},Log!$A$4:$A$3003,\">\"&TODAY()-7)/7)"
    db[f"C{r_}"] = f'=IF(A{r_}="","",(5*Settings!C{4 + j}+2*Settings!D{4 + j})/7)'
    db[f"D{r_}"] = f'=IF(A{r_}="","",SUMPRODUCT(--(\'Last 14 days\'!{cc}4:{cc}17>\'Last 14 days\'!{lcc}4:{lcc}17)))'
    db[f"E{r_}"] = f'=IF(A{r_}="","",SUMIFS(Log!$E$4:$E$3003,Log!$B$4:$B$3003,A{r_},Log!$A$4:$A$3003,">"&TODAY()-7))'
    db[f"F{r_}"] = f'=IF(OR(A{r_}="",N(E{r_})=0),"",(SUMIFS(Log!$E$4:$E$3003,Log!$B$4:$B$3003,A{r_},Log!$A$4:$A$3003,">"&TODAY()-7,Log!$D$4:$D$3003,"Educational")+SUMIFS(Log!$E$4:$E$3003,Log!$B$4:$B$3003,A{r_},Log!$A$4:$A$3003,">"&TODAY()-7,Log!$D$4:$D$3003,"Homework"))/E{r_})'
    dvs = ",".join(f'SUMIFS(Log!$E$4:$E$3003,Log!$B$4:$B$3003,A{r_},Log!$C$4:$C$3003,"{d_}")' for d_ in DEV)
    db[f"G{r_}"] = f'=IF(A{r_}="","",IF(MAX({dvs})=0,"",CHOOSE(MATCH(MAX({dvs}),CHOOSE({{1,2,3,4,5}},{dvs}),0),' + ",".join(f'"{d_}"' for d_ in DEV) + ')))'
    for x in "BC": db[f"{x}{r_}"].number_format = "0"
    db[f"E{r_}"].number_format = "#,##0"; db[f"F{r_}"].number_format = "0%"
db.conditional_formatting.add("B4:B9", FormulaRule(formula=['AND(B4<>"",B4>C4)'], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B4:B9", FormulaRule(formula=['AND(B4<>"",B4<=C4)'], fill=PatternFill("solid", fgColor="D3F9D8")))
db["A12"], db["B12"] = "Activity", "Minutes (30 days)"; db["A12"].font = db["B12"].font = Font(bold=True)
for i, (a, _) in enumerate(ACT):
    db[f"A{13 + i}"] = a; db[f"B{13 + i}"] = f'=SUMIFS(Log!$E$4:$E$3003,Log!$D$4:$D$3003,A{13 + i},Log!$A$4:$A$3003,">"&TODAY()-30)'
bc = BarChart(); bc.title = "Minutes by activity, last 30 days"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=12, max_row=12 + len(ACT)), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=13, max_row=12 + len(ACT))); db.add_chart(bc, "D12")
howto(wb, C, ["1. Settings: add up to 6 children with a daily limit for school days and weekends, and choose which activities count toward the limit (for example homework might not).",
              "2. Log: add screen sessions with the date, child, device, activity and minutes. The day and counted minutes work themselves out.",
              "3. Last 14 days: counted minutes per child per day; red means over that day's limit.",
              "4. Dashboard: each child's average per day over the last week against their limit, days over the limit in the last fortnight, total minutes, how much was educational or homework, their most-used device, and minutes by activity with a chart.",
              "5. Limits are a family choice; health organisations publish guidance you may want to read. The sample is four weeks for three children; overwrite it with your own."])
wb.save(OUT / "Family-Screen-Time-Tracker.xlsx")

# 5. Home energy & water meter readings
C = "E8590C"; title, header = kit(C); wb = Workbook(); pr = wb.active; pr.title = "Prices"
title(pr, "Prices", "Copy your tariff from your latest bill. Standing charges are the fixed daily amount.")
header(pr, ["Utility", "Unit", "Price per unit", "Standing charge per day"], [14, 9, 13, 18], freeze=False)
UT = [("Electricity", "kWh", .28, .55), ("Gas", "kWh", .08, .32), ("Water", "m³", 2.1, .25)]
for i, u in enumerate(UT):
    for j, v in enumerate(u): pr.cell(4 + i, 1 + j, v).fill = BLUE if j else PatternFill()
    pr[f"C{4 + i}"].number_format = "0.0000"; pr[f"D{4 + i}"].number_format = "0.0000"
pr["A8"] = "Gas meters often read in m³ or cubic feet; your bill shows the conversion to kWh. Use whatever unit you read and price it to match."; pr["A8"].font = Font(italic=True, color="777777")
rd = wb.create_sheet("Readings"); title(rd, "Meter readings", "Add a row every time you read a meter (weekly or monthly is ideal). Usage and cost since the last reading fill in.")
header(rd, ["Date", "Utility", "Meter reading", "Previous date", "Previous reading", "Days", "Used", "Used per day", "Cost since last reading", "Cost per day", "Notes"], [11, 12, 12, 11, 12, 6, 10, 11, 14, 10, 20])
base = {"Electricity": 41230, "Gas": 18200, "Water": 610}; rr = 4; d0 = dt.date(today.year - 2, today.month, 1)
rows = []
d = d0
while d <= today:
    for u, unit, _, _ in UT:
        m = d.month; season = 1 + .5 * math.cos((m - 1) / 12 * 2 * math.pi)
        per = {"Electricity": 9 * season, "Gas": 28 * season ** 2.2, "Water": .32}[u]
        rows.append((d, u, round(base[u], 1 if u == "Water" else 0))); base[u] += per * random.uniform(.85, 1.15) * 30.4
    d = (d.replace(day=1) + dt.timedelta(days=32)).replace(day=1) + dt.timedelta(days=random.randint(0, 3))
for d, u, v in rows: rd[f"A{rr}"], rd[f"B{rr}"], rd[f"C{rr}"] = d, u, v; rr += 1
for r_ in range(4, 2004):
    rd[f"A{r_}"].number_format = "dd mmm yyyy"; rd[f"D{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCK": rd[f"{x}{r_}"].fill = BLUE
    rd[f"D{r_}"] = f'=IF(OR(A{r_}="",B{r_}=""),"",IF(COUNTIFS($B$4:$B$2003,B{r_},$A$4:$A$2003,"<"&A{r_})=0,"",_xlfn.MAXIFS($A$4:$A$2003,$B$4:$B$2003,B{r_},$A$4:$A$2003,"<"&A{r_})))'
    rd[f"E{r_}"] = f'=IF(D{r_}="","",SUMIFS($C$4:$C$2003,$B$4:$B$2003,B{r_},$A$4:$A$2003,D{r_}))'
    rd[f"F{r_}"] = f'=IF(D{r_}="","",A{r_}-D{r_})'; rd[f"G{r_}"] = f'=IF(D{r_}="","",C{r_}-E{r_})'; rd[f"H{r_}"] = f'=IF(OR(D{r_}="",N(F{r_})=0),"",G{r_}/F{r_})'
    rd[f"I{r_}"] = f'=IF(D{r_}="","",G{r_}*INDEX(Prices!$C$4:$C$6,MATCH(B{r_},Prices!$A$4:$A$6,0))+F{r_}*INDEX(Prices!$D$4:$D$6,MATCH(B{r_},Prices!$A$4:$A$6,0)))'
    rd[f"J{r_}"] = f'=IF(OR(I{r_}="",N(F{r_})=0),"",I{r_}/F{r_})'
    rd[f"G{r_}"].number_format = "#,##0.0"; rd[f"H{r_}"].number_format = "0.00"; rd[f"I{r_}"].number_format = M; rd[f"J{r_}"].number_format = M; rd[f"C{r_}"].number_format = "#,##0.0"; rd[f"E{r_}"].number_format = "#,##0.0"
dv(rd, "=Prices!$A$4:$A$6", "B4:B2003")
rd.conditional_formatting.add("G4:G2003", FormulaRule(formula=['AND(G4<>"",G4<0)'], fill=PatternFill("solid", fgColor="FFC9C9")))
R = "Readings!"; db = wb.create_sheet("Dashboard", 0); title(db, "Energy & Water Dashboard", "Usage and cost from your meter readings. Change the year in B3 for the monthly table.")
year_cell(db)
header(db, ["Utility", "Latest reading", "Read on", "Use per day (last 90 days)", "Same period last year", "Change", "Est. cost per month", "Cost this year"], [30, 12, 11, 16, 16, 9, 14, 12], row=5, freeze=False)
for i, (u, unit, _, _) in enumerate(UT):
    r_ = 6 + i; db[f"A{r_}"] = u
    db[f"C{r_}"] = f'=IFERROR(_xlfn.MAXIFS({R}$A$4:$A$2003,{R}$B$4:$B$2003,A{r_}),"")'; db[f"B{r_}"] = f'=IFERROR(SUMIFS({R}$C$4:$C$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,C{r_}),"")'
    db[f"D{r_}"] = f'=IFERROR(SUMIFS({R}$G$4:$G$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,">"&TODAY()-90)/SUMIFS({R}$F$4:$F$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,">"&TODAY()-90),"")'
    db[f"E{r_}"] = f'=IFERROR(SUMIFS({R}$G$4:$G$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,">"&EDATE(TODAY(),-12)-90,{R}$A$4:$A$2003,"<="&EDATE(TODAY(),-12))/SUMIFS({R}$F$4:$F$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,">"&EDATE(TODAY(),-12)-90,{R}$A$4:$A$2003,"<="&EDATE(TODAY(),-12)),"")'
    db[f"F{r_}"] = f'=IFERROR(D{r_}/E{r_}-1,"")'; db[f"G{r_}"] = f'=IFERROR((D{r_}*INDEX(Prices!$C$4:$C$6,{i + 1})+INDEX(Prices!$D$4:$D$6,{i + 1}))*30.4,"")'
    db[f"H{r_}"] = f'=SUMIFS({R}$I$4:$I$2003,{R}$B$4:$B$2003,A{r_},{R}$A$4:$A$2003,">="&DATE($B$3,1,1),{R}$A$4:$A$2003,"<"&DATE($B$3+1,1,1))'
    db[f"B{r_}"].number_format = "#,##0.0"; db[f"C{r_}"].number_format = "dd mmm yyyy"; db[f"D{r_}"].number_format = "0.00"; db[f"E{r_}"].number_format = "0.00"; db[f"F{r_}"].number_format = "+0%;-0%;0%"; db[f"G{r_}"].number_format = M; db[f"H{r_}"].number_format = M
db.conditional_formatting.add("F6:F8", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="C92A2A")))
db.conditional_formatting.add("F6:F8", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="2B8A3E")))
db["A10"] = "Total estimated cost per month"; db["A10"].font = Font(bold=True); db["G10"] = "=SUM(G6:G8)"; db["G10"].number_format = M; db["H10"] = "=SUM(H6:H8)"; db["H10"].number_format = M
months_table(db, 12, [(f"{u} used", "#,##0", f'SUMIFS({R}$G$4:$G$2003,{R}$B$4:$B$2003,"{u}",{R}$A$4:$A$2003,">="&{{m1}},{R}$A$4:$A$2003,"<"&{{m2}})') for u, *_ in UT] + [("Cost", M, f'SUMIFS({R}$I$4:$I$2003,{R}$A$4:$A$2003,">="&{{m1}},{R}$A$4:$A$2003,"<"&{{m2}})')])
db["A26"] = "Monthly usage counts each reading in the month it was taken, so read at about the same time each month for a fair comparison."; db["A26"].font = Font(italic=True, color="777777")
lc = BarChart(); lc.title = "Electricity and gas used by month"; lc.height = 8; lc.width = 16
lc.add_data(Reference(db, min_col=2, max_col=3, min_row=12, max_row=24), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=13, max_row=24)); db.add_chart(lc, "G12")
howto(wb, C, ["1. Prices: enter the unit price and the daily standing charge for electricity, gas and water from your latest bill.",
              "2. Readings: every time you read a meter, add the date, the utility and the reading. The previous reading, days between, amount used, use per day and cost since the last reading are worked out for you. A negative amount used is highlighted (usually a typo or a new meter).",
              "3. Dashboard: latest reading for each meter, use per day over the last 90 days compared with the same time last year, estimated cost per month, cost so far this year, and a monthly table and chart.",
              "4. Regular readings help you check your bills are right, spot leaks or appliances using a lot, and see whether changes (like a new boiler or LED bulbs) are working.",
              "5. The sample is two years of monthly readings for a typical home; overwrite it with your own."])
wb.save(OUT / "Home-Energy-Meter-Tracker.xlsx")
import json as _j; _j.dump(_json_exp, open("/tmp/claude-0/bowl_exp.json", "w"))
