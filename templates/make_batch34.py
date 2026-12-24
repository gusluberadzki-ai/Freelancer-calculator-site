"""Round 39 spreadsheet products into products/. Run: python3 make_batch34.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(39); import math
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

# 1. Darts score tracker
C = "C92A2A"; title, header = kit(C); wb = Workbook()
# checkout table
SEG = [(f"S{i}", i, False) for i in range(1, 21)] + [("25", 25, False)] + [(f"T{i}", 3 * i, False) for i in range(1, 21)] + [(f"D{i}", 2 * i, True) for i in range(1, 21)] + [("Bull", 50, True)]
DPREF = {d: k for k, d in enumerate(["D20", "D16", "D8", "D18", "D12", "D10", "D4", "Bull", "D19", "D17", "D15", "D14", "D13", "D11", "D9", "D7", "D6", "D5", "D3", "D2", "D1"])}
FIRST = {n: k for k, n in enumerate(["T20", "T19", "T18", "T17", "T16", "T15", "T14", "T13", "T12", "T11", "T10", "25", "Bull"] + [f"S{i}" for i in range(20, 0, -1)] + [f"T{i}" for i in range(9, 0, -1)] + [f"D{i}" for i in range(20, 0, -1)])}
def checkout(s):
    best = None
    fin = [x for x in SEG if x[2]]
    for nd in (1, 2, 3):
        for f in fin:
            if nd == 1:
                if f[1] == s: cand = ((DPREF[f[0]],), [f[0]])
                else: continue
            elif nd == 2:
                a = [x for x in SEG if x[1] == s - f[1]]
                if not a: continue
                a = min(a, key=lambda x: FIRST.get(x[0], 99)); cand = ((DPREF[f[0]], FIRST.get(a[0], 99)), [a[0], f[0]])
            else:
                cand = None
                for a in SEG:
                    for b in SEG:
                        if a[1] + b[1] + f[1] == s:
                            sc = (FIRST.get(a[0], 99), DPREF[f[0]], FIRST.get(b[0], 99))
                            if cand is None or sc < cand[0]: cand = (sc, [a[0], b[0], f[0]])
                if cand is None: continue
            if best is None or cand[0] < best[0]: best = cand
        if best: return " ".join(best[1])
    return None
CO = [(s, checkout(s)) for s in range(170, 1, -1)]
assert [s for s, c in CO if c is None] == [169, 168, 166, 165, 163, 162, 159], [s for s, c in CO if c is None]
ck = wb.active; ck.title = "Checkouts"; title(ck, "Checkout chart", "A three-dart (or fewer) finish for every score from 170 down to 2, always ending on a double or the bull.")
header(ck, ["Score", "Suggested checkout", "Darts"], [8, 20, 7])
for i, (s, c) in enumerate(CO):
    ck[f"A{4 + i}"] = s; ck[f"B{4 + i}"] = c if c else "No checkout: set up a finish"; ck[f"C{4 + i}"] = len(c.split()) if c else None
ck["E4"] = "S = single, T = treble, D = double, 25 = outer bull, Bull = 50 (counts as a double)."; ck["E4"].font = Font(italic=True, color="777777")
lg = wb.create_sheet("Legs"); title(lg, "Leg log", "One row per player per leg. Remaining is 0 for the player who won the leg.")
header(lg, ["Date", "Player", "Opponent", "Game", "Darts thrown", "Left at end", "Checkout", "180s", "140+", "100+", "Result", "Points scored", "3-dart average"], [11, 13, 13, 7, 9, 9, 9, 6, 6, 6, 8, 10, 10])
PLY = [("Ben", 64), ("Sara", 55), ("Kai", 47), ("Ruth", 59)]; rr = 4; d = today - dt.timedelta(days=84)
for night in range(12):
    for _ in range(4):
        (p1, a1), (p2, a2) = random.sample(PLY, 2)
        w = random.random() < a1 ** 3 / (a1 ** 3 + a2 ** 3)
        (wn, wa), (ln, la) = ((p1, a1), (p2, a2)) if w else ((p2, a2), (p1, a1))
        wd = max(12, round(501 / (wa * random.uniform(.85, 1.15)) * 3 + random.randint(1, 5)))
        co = random.choice([c for c in [32, 40, 36, 20, 16, 24, 8, 50, 2 * random.randint(1, 20)] + ([random.randint(41, 121)] if random.random() < wa / 140 else [])])
        while checkout(co) is None: co -= 1
        ld = wd - random.choice([0, 3]); left = max(2, round(501 - la * random.uniform(.85, 1.1) * ld / 3))
        if left == 1: left = 2
        for n_, o_, dd, lf, cc, av in [(wn, ln, wd, 0, co, wa), (ln, wn, ld, left, None, la)]:
            v = dd / 3; f180 = sum(random.random() < (av - 35) / 900 for _ in range(int(v))); f140 = sum(random.random() < (av - 30) / 250 for _ in range(int(v))); f100 = sum(random.random() < (av - 20) / 90 for _ in range(int(v)))
            for c_, val in zip("ABCDEFGHIJ", [d, n_, o_, 501, dd, lf, cc, f180, f140, f100]): lg[f"{c_}{rr}"] = val
            rr += 1
    d += dt.timedelta(days=7)
for r_ in range(4, 2004):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGHIJ": lg[f"{x}{r_}"].fill = BLUE
    lg[f"K{r_}"] = f'=IF(B{r_}="","",IF(N(F{r_})=0,"Won","Lost"))'; lg[f"L{r_}"] = f'=IF(OR(B{r_}="",D{r_}=""),"",D{r_}-N(F{r_}))'; lg[f"M{r_}"] = f'=IF(OR(L{r_}="",N(E{r_})=0),"",L{r_}/E{r_}*3)'; lg[f"M{r_}"].number_format = "0.00"
dv(lg, '"501,301,701"', "D4:D2003")
for r_ in range(4, 2004): lg[f"N{r_}"] = f'=IF(A{r_}="","",IF(COUNTIF($A$4:A{r_},A{r_})=1,1,0))'
lg["N3"] = "New night (helper)"; lg["N3"].font = Font(bold=True, color="999999")
lg.conditional_formatting.add("K4:K2003", CellIsRule(operator="equal", formula=['"Won"'], fill=PatternFill("solid", fgColor="D3F9D8")))
pl = wb.create_sheet("Players"); title(pl, "Players", "Add each player once. Stats come from the leg log.")
header(pl, ["Player", "Legs", "Won", "Win %", "3-dart average", "Best leg average", "Fewest darts (won leg)", "Highest checkout", "180s", "140+", "100+", "Rank (average)"], [13, 7, 7, 8, 11, 11, 12, 11, 7, 7, 7, 10])
G = "Legs!"; B_ = f"{G}$B$4:$B$2003"
for i in range(20):
    r_ = 4 + i
    if i < len(PLY): pl[f"A{r_}"] = PLY[i][0]
    pl[f"A{r_}"].fill = BLUE
    pl[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIF({B_},A{r_}))'; pl[f"C{r_}"] = f'=IF(A{r_}="","",COUNTIFS({B_},A{r_},{G}$K$4:$K$2003,"Won"))'; pl[f"D{r_}"] = f'=IF(N(B{r_})=0,"",C{r_}/B{r_})'
    pl[f"E{r_}"] = f'=IF(N(B{r_})=0,"",SUMIFS({G}$L$4:$L$2003,{B_},A{r_})/SUMIFS({G}$E$4:$E$2003,{B_},A{r_})*3)'; pl[f"F{r_}"] = f'=IF(N(B{r_})=0,"",_xlfn.MAXIFS({G}$M$4:$M$2003,{B_},A{r_}))'
    pl[f"G{r_}"] = f'=IF(N(C{r_})=0,"",_xlfn.MINIFS({G}$E$4:$E$2003,{B_},A{r_},{G}$K$4:$K$2003,"Won"))'; pl[f"H{r_}"] = f'=IF(N(C{r_})=0,"",_xlfn.MAXIFS({G}$G$4:$G$2003,{B_},A{r_}))'
    for j, x in enumerate("IJK"): pl[f"{x}{r_}"] = f'=IF(A{r_}="","",SUMIFS({G}${"HIJ"[j]}$4:${"HIJ"[j]}$2003,{B_},A{r_}))'
    pl[f"L{r_}"] = f'=IF(E{r_}="","",RANK(E{r_},$E$4:$E$23))'
    pl[f"D{r_}"].number_format = "0%"; pl[f"E{r_}"].number_format = "0.00"; pl[f"F{r_}"].number_format = "0.00"
pl.conditional_formatting.add("E4:E23", DataBarRule(start_type="num", start_value=0, end_type="max", color=C))
dv(lg, "=Players!$A$4:$A$23", "B4:C2003")
sc = wb.create_sheet("Scorer"); title(sc, "Match scorer", "Type each visit's score. Remaining counts down, busts are ignored, and a checkout is suggested when you can finish.")
for c_, w in zip("ABCDEFG", [8, 10, 11, 18, 10, 11, 18]): sc.column_dimensions[c_].width = w
sc["A3"] = "Start"; sc["B3"] = 501; sc["B3"].fill = BLUE; sc["A3"].font = Font(bold=True)
sc["B4"] = "Ben"; sc["E4"] = "Sara"; sc["A4"] = "Players"; sc["A4"].font = Font(bold=True)
for x in ("B4", "E4"): sc[x].fill = BLUE; sc[x].font = Font(bold=True, size=13)
sc["C4"] = "=IFERROR(INDEX(C7:C46,COUNT(C7:C46)),$B$3)"; sc["F4"] = "=IFERROR(INDEX(F7:F46,COUNT(F7:F46)),$B$3)"
for x in ("C4", "F4"): sc[x].font = Font(bold=True, size=16, color=C)
sc["D4"] = '=IF(C4=0,"WINNER!",IF(AND(C4<=170,C4>1),IFERROR(VLOOKUP(C4,Checkouts!$A$4:$B$172,2,0),""),""))'; sc["G4"] = '=IF(F4=0,"WINNER!",IF(AND(F4<=170,F4>1),IFERROR(VLOOKUP(F4,Checkouts!$A$4:$B$172,2,0),""),""))'
header(sc, ["Visit", "Score", "Remaining", "Checkout", "Score", "Remaining", "Checkout"], [8, 10, 11, 18, 10, 11, 18], row=6, freeze=False)
SAMPLE = [(60, 45), (100, 81), (45, 60), (140, 26), (85, 100), (41, 57), (30, 85)]
for i in range(40):
    r_ = 7 + i; sc[f"A{r_}"] = i + 1
    for s_, rem, chk in (("B", "C", "D"), ("E", "F", "G")):
        prev = "$B$3" if i == 0 else f"{rem}{r_ - 1}"
        sc[f"{s_}{r_}"].fill = BLUE
        sc[f"{rem}{r_}"] = f'=IF({s_}{r_}="","",IF(OR({s_}{r_}>180,{s_}{r_}>{prev},{prev}-{s_}{r_}=1),{prev},{prev}-{s_}{r_}))'
        sc[f"{chk}{r_}"] = f'=IF({rem}{r_}="","",IF({rem}{r_}=0,"Game shot!",IF(AND({s_}{r_}<>"",{prev}-{s_}{r_}<2,{prev}-{s_}{r_}<>0),"Bust",IF({rem}{r_}<=170,IFERROR(VLOOKUP({rem}{r_},Checkouts!$A$4:$B$172,2,0),""),""))))'
    if i < len(SAMPLE): sc[f"B{r_}"], sc[f"E{r_}"] = SAMPLE[i]
sc.conditional_formatting.add("C7:C46", CellIsRule(operator="equal", formula=["0"], fill=PatternFill("solid", fgColor="D3F9D8")))
sc.conditional_formatting.add("F7:F46", CellIsRule(operator="equal", formula=["0"], fill=PatternFill("solid", fgColor="D3F9D8")))
sc["I6"] = "A bust (scoring more than you have left, or leaving 1) keeps your score where it was. You must finish on a double or the bull: check that yourself when you finish."; sc["I6"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Darts Dashboard", "Averages, wins, checkouts and big scores from the leg log.")
kpis(db, [("Legs played", f'=COUNTIF({G}K4:K2003,"Won")', "0"), ("Match nights", f"=SUM({G}N4:N2003)", "0"), ("Best average (all players)", "=MAX(Players!E4:E23)", "0.00"), ("By", '=IFERROR(INDEX(Players!A4:A23,MATCH(B6,Players!E4:E23,0)),"")', "@"),
          ("Highest checkout", f"=MAX({G}G4:G2003)", "0"), ("By", f'=IFERROR(INDEX({G}B4:B2003,MATCH(B8,{G}G4:G2003,0)),"")', "@"), ("Fewest darts to win a leg", f'=_xlfn.MINIFS({G}E4:E2003,{G}K4:K2003,"Won")', "0"),
          ("Total 180s", f"=SUM({G}H4:H2003)", "0"), ("Total 140+", f"=SUM({G}I4:I2003)", "0"), ("Most wins", '=IFERROR(INDEX(Players!A4:A23,MATCH(MAX(Players!C4:C23),Players!C4:C23,0)),"")', "@")], start=4, wa=26, wb_=13)
bc = BarChart(); bc.title = "3-dart average by player"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(pl, min_col=5, min_row=3, max_row=3 + len(PLY)), titles_from_data=True); bc.set_categories(Reference(pl, min_col=1, min_row=4, max_row=3 + len(PLY))); db.add_chart(bc, "D4")
howto(wb, C, ["1. Players: add everyone who plays (up to 20).",
              "2. Legs: after each leg add one row per player: the date, player, opponent, game (501, 301 or 701), darts thrown, what they had left (0 for the winner), the checkout score for the winner, and their 180s, 140+ and 100+ visits. The result, points scored and 3-dart average work themselves out.",
              "3. Players: legs, wins, win %, 3-dart average, best leg, fewest darts to win, highest checkout, big scores and a ranking.",
              "4. Scorer: use it at the oche. Type each visit's score for both players; remaining counts down, busts are ignored, and a checkout from the chart is suggested whenever a finish is possible.",
              "5. Checkouts: a finish for every score from 170 to 2. The 7 scores with no three-dart finish (169, 168, 166, 165, 163, 162, 159) are marked.",
              "6. Dashboard: legs played, nights, best average, highest checkout, fewest darts, 180s and a chart of everyone's average. The sample is 12 league nights between 4 friends; overwrite it with your own."])
wb.save(OUT / "Darts-Score-Tracker.xlsx")

# 2. Thank-you card & gift tracker
C = "AE3EC9"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Settings", "Set how many days you'd like to send thank-yous within, and list your occasions.")
inputs(st, [("Send thank-yous within (days)", 21, "0")], start=4)
header(st, ["Occasion", "Date"], [30, 12], row=6, freeze=False)
EV = [("Our wedding", today - dt.timedelta(days=40)), ("Baby shower", today - dt.timedelta(days=12)), ("Christmas", dt.date(today.year, 12, 25) if dt.date(today.year, 12, 25) <= today else dt.date(today.year - 1, 12, 25))]
for i in range(15):
    r_ = 7 + i
    if i < len(EV): st[f"A{r_}"], st[f"B{r_}"] = EV[i]
    st[f"A{r_}"].fill = BLUE; st[f"B{r_}"].fill = BLUE; st[f"B{r_}"].number_format = "dd mmm yyyy"
gf = wb.create_sheet("Gifts"); title(gf, "Gifts received", "One row per gift (or group gift). Days waiting and status update by themselves.")
header(gf, ["Occasion", "From", "Gift", "Est. value", "Received", "Address / contact", "Thank-you sent", "How", "Days waiting", "Status", "Notes"], [16, 20, 24, 10, 11, 24, 12, 9, 9, 12, 20])
NAMES = ["Aunt Jo & Uncle Pete", "Grandma Rose", "The Fischers", "Leo & Ana", "Priya", "Mark (work)", "Sophie & Tom", "Nan", "The Kowalskis", "Emma", "Dev & Lucy", "Oliver", "Martina", "Cousin Sam", "Hannah & Joe", "Mr & Mrs Ito", "Clara", "The book club"]
GIFTS = [("Our wedding", ["Stand mixer", "Picture frame set", "Cash gift", "Bedding set", "Wine glasses", "Voucher", "Cookbook", "Cast-iron pan", "Vase"]), ("Baby shower", ["Baby blanket", "Nappy cake", "Sleepsuits", "Soft toy", "Baby carrier", "Board books"]), ("Christmas", ["Scarf", "Chocolates", "Candle"])]
rr = 4; ni = 0
for ev, gl in GIFTS:
    edate = dict(EV)[ev]
    for g_ in gl:
        rec = edate + dt.timedelta(days=random.randint(0, 3)); sent = rec + dt.timedelta(days=random.randint(3, 30))
        gf[f"A{rr}"], gf[f"B{rr}"], gf[f"C{rr}"], gf[f"D{rr}"], gf[f"E{rr}"] = ev, NAMES[ni % len(NAMES)], g_, random.choice([20, 25, 30, 40, 50, 60, 80, 100, 150]), rec
        if sent <= today - dt.timedelta(days=2) and random.random() < .75: gf[f"G{rr}"] = sent; gf[f"H{rr}"] = random.choice(["Card", "Card", "Card", "Email", "Call", "Text"])
        rr += 1; ni += 1
for r_ in range(4, 1004):
    for x in "EG": gf[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGHK": gf[f"{x}{r_}"].fill = BLUE
    gf[f"D{r_}"].number_format = M
    gf[f"I{r_}"] = f'=IF(OR(B{r_}="",E{r_}=""),"",IF(G{r_}="",TODAY()-E{r_},G{r_}-E{r_}))'
    gf[f"J{r_}"] = f'=IF(B{r_}="","",IF(G{r_}<>"","Sent",IF(E{r_}="","To do",IF(TODAY()-E{r_}>Settings!$B$4,"Overdue","To do"))))'
dv(gf, "=Settings!$A$7:$A$21", "A4:A1003"); dv(gf, '"Card,Email,Call,Text,In person,Gift"', "H4:H1003")
gf.conditional_formatting.add("J4:J1003", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
gf.conditional_formatting.add("J4:J1003", CellIsRule(operator="equal", formula=['"Sent"'], fill=PatternFill("solid", fgColor="D3F9D8")))
F_ = "Gifts!"; db = wb.create_sheet("Dashboard", 0); title(db, "Thank-You Dashboard", "Who you still need to thank, and everything you received.")
kpis(db, [("Gifts received", f'=COUNTA({F_}B4:B1003)', "0"), ("Thank-yous sent", f'=COUNTIF({F_}J4:J1003,"Sent")', "0"), ("Still to send", f'=COUNTIF({F_}J4:J1003,"To do")+B7', "0"), ("Overdue", f'=COUNTIF({F_}J4:J1003,"Overdue")', "0"),
          ("Done", "=IFERROR(B5/B4,0)", "0%"), ("Average days to say thanks", f'=IFERROR(AVERAGEIFS({F_}I4:I1003,{F_}J4:J1003,"Sent"),"")', "0.0"), ("Estimated value of gifts", f"=SUM({F_}D4:D1003)", M)], start=4, wa=28, wb_=13)
db.conditional_formatting.add("B7", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B8", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
header(db, ["Occasion", "Gifts", "Sent", "To send", "Done", "Value"], [28, 8, 8, 9, 8, 11], row=13, freeze=False)
for i in range(8):
    r_ = 14 + i; db[f"A{r_}"] = f'=IF(Settings!A{7 + i}="","",Settings!A{7 + i})'
    db[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIF({F_}$A$4:$A$1003,A{r_}))'; db[f"C{r_}"] = f'=IF(A{r_}="","",COUNTIFS({F_}$A$4:$A$1003,A{r_},{F_}$J$4:$J$1003,"Sent"))'
    db[f"D{r_}"] = f'=IF(A{r_}="","",B{r_}-C{r_})'; db[f"E{r_}"] = f'=IF(N(B{r_})=0,"",C{r_}/B{r_})'; db[f"F{r_}"] = f'=IF(A{r_}="","",SUMIFS({F_}$D$4:$D$1003,{F_}$A$4:$A$1003,A{r_}))'
    db[f"E{r_}"].number_format = "0%"; db[f"F{r_}"].number_format = M
db.conditional_formatting.add("E14:E21", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
td = wb.create_sheet("To thank", 1); title(td, "Still to thank", "Everyone you haven't thanked yet, oldest first. Updates by itself.")
header(td, ["#", "From", "Gift", "Occasion", "Received", "Days waiting", "Status"], [5, 22, 24, 16, 11, 10, 10])
for r_ in range(4, 1004): gf[f"L{r_}"] = f'=IF(OR(B{r_}="",J{r_}="Sent"),"",COUNTIFS($J$4:$J$1003,"<>Sent",$B$4:$B$1003,"<>",$I$4:$I$1003,">"&I{r_})+COUNTIFS($J$4:J{r_},"<>Sent",$B$4:B{r_},"<>",$I$4:I{r_},I{r_}))'
gf["L3"] = "Order (helper)"; gf["L3"].font = Font(bold=True, color="999999")
for i in range(60):
    r_ = 4 + i; td[f"A{r_}"] = i + 1; m_ = f"MATCH({i + 1},{F_}$L$4:$L$1003,0)"
    for c_, src in zip("BCDEFG", "BCAEIJ"): td[f"{c_}{r_}"] = f'=IFERROR(INDEX({F_}${src}$4:${src}$1003,{m_}),"")'
    td[f"E{r_}"].number_format = "dd mmm yyyy"
td.conditional_formatting.add("G4:G63", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pc = PieChart(); pc.title = "Thank-yous"; pc.height = 7; pc.width = 10
for k, (lab_, f_) in enumerate([("Sent", "=B5"), ("To send", f'=COUNTIF({F_}J4:J1003,"To do")'), ("Overdue", "=B7")]): db[f"I{24 + k}"] = lab_; db[f"J{24 + k}"] = f_
pc.add_data(Reference(db, min_col=10, min_row=24, max_row=26)); pc.set_categories(Reference(db, min_col=9, min_row=24, max_row=26)); db.add_chart(pc, "H3")
howto(wb, C, ["1. Settings: choose how many days you'd like to send thank-yous within (21 by default) and list your occasions, such as a wedding, baby shower, birthday, graduation or Christmas.",
              "2. Gifts: add each gift as it arrives: the occasion, who it's from, what it was, a rough value, the date and their address or contact. When you've said thank you, enter the date and how (card, email, call...).",
              "3. Status shows Sent, To do or Overdue (older than your target and not thanked yet, in red). Days waiting counts up until you send.",
              "4. To thank: an automatic list of everyone you still need to thank, oldest first, so you can work through it.",
              "5. Dashboard: gifts received, thank-yous sent and still to send, overdue, % done, average days to say thanks, total value and a table for each occasion.",
              "6. The sample is a wedding, a baby shower and Christmas; overwrite it with your own."])
wb.save(OUT / "Thank-You-Gift-Tracker.xlsx")

# 3. Water intake tracker
C = "1C7ED6"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Settings", "Your daily goal is worked out from your weight, or type your own.")
inputs(st, [("Body weight (kg)", 68, "0"), ("ml per kg (a common guide is 30 to 35)", 33, "0"), ("Extra on active days (ml)", 500, "0"), ("Glass or bottle size (ml)", 250, "0"), ("Your own daily goal (ml, optional)", None, "0")], start=4)
st["B8"].fill = BLUE
st["A10"] = "Daily goal (ml)"; st["A10"].font = Font(bold=True); st["B10"] = "=IF(N(B8)>0,B8,ROUND(B4*B5/50,0)*50)"; st["B10"].fill = SOFT; st["B10"].number_format = "#,##0"
st["A11"] = "Goal in glasses"; st["A11"].font = Font(bold=True); st["B11"] = "=ROUNDUP(B10/B7,0)"; st["B11"].fill = SOFT
st["A13"] = "A general guide, not medical advice. Needs vary with heat, exercise, pregnancy and health conditions: ask your doctor if you're unsure."; st["A13"].font = Font(italic=True, color="777777")
st.column_dimensions["A"].width = 40
lg = wb.create_sheet("Daily log"); title(lg, "Daily log", "Every day is already listed. Type how many glasses you drank, plus any other drinks in ml.")
header(lg, ["Date", "Day", "Glasses of water", "Other drinks (ml)", "Active day?", "Total (ml)", "Goal (ml)", "% of goal", "Goal met?", "Streak", "Notes"], [11, 6, 10, 11, 8, 10, 9, 9, 8, 7, 22])
start = today - dt.timedelta(days=75)
for i in range(500):
    r_ = 4 + i; d = start + dt.timedelta(days=i); lg[f"A{r_}"] = d; lg[f"A{r_}"].number_format = "ddd dd mmm yyyy"; lg.column_dimensions["A"].width = 15
    lg[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    if d <= today:
        lg[f"C{r_}"] = max(2, round(random.gauss(8 + (1 if i > 40 else 0), 1.8))); lg[f"D{r_}"] = random.choice([0, 0, 200, 250, 300, 330, 500]); lg[f"E{r_}"] = "Yes" if random.random() < .3 else None
    for x in "CDEK": lg[f"{x}{r_}"].fill = BLUE
    lg[f"F{r_}"] = f'=IF(AND(C{r_}="",D{r_}=""),"",N(C{r_})*Settings!$B$7+N(D{r_}))'; lg[f"G{r_}"] = f'=Settings!$B$10+IF(E{r_}="Yes",Settings!$B$6,0)'
    lg[f"H{r_}"] = f'=IF(F{r_}="","",F{r_}/G{r_})'; lg[f"I{r_}"] = f'=IF(F{r_}="","",IF(F{r_}>=G{r_},"Yes","No"))'
    lg[f"J{r_}"] = f'=IF(I{r_}="Yes",' + ("1" if i == 0 else f"N(J{r_ - 1})+1") + ',0)'
    for x in "FG": lg[f"{x}{r_}"].number_format = "#,##0"
    lg[f"H{r_}"].number_format = "0%"
dv(lg, '"Yes,No"', "E4:E503")
lg.conditional_formatting.add("H4:H503", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1.2, color=C))
lg.conditional_formatting.add("I4:I503", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D0EBFF")))
lg.conditional_formatting.add("A4:A503", FormulaRule(formula=["A4=TODAY()"], fill=PatternFill("solid", fgColor="FFE066"), font=Font(bold=True)))
lg.freeze_panes = "C4"
D_ = "'Daily log'!"; db = wb.create_sheet("Dashboard", 0); title(db, "Water Dashboard", "How well you're keeping hydrated. Change the year in B3 for the monthly table.")
year_cell(db)
kpis(db, [("Today (ml)", f'=IFERROR(INDEX({D_}F4:F503,MATCH(TODAY(),{D_}A4:A503,0)),"")', "#,##0"), ("Today's goal (ml)", f'=IFERROR(INDEX({D_}G4:G503,MATCH(TODAY(),{D_}A4:A503,0)),Settings!B10)', "#,##0"),
          ("Still to drink today (ml)", '=IF(B5="",B6,MAX(0,B6-B5))', "#,##0"), ("Average last 7 days (ml)", f'=IFERROR(AVERAGEIFS({D_}F4:F503,{D_}A4:A503,">"&TODAY()-7,{D_}A4:A503,"<="&TODAY()),"")', "#,##0"),
          ("Average last 30 days (ml)", f'=IFERROR(AVERAGEIFS({D_}F4:F503,{D_}A4:A503,">"&TODAY()-30,{D_}A4:A503,"<="&TODAY()),"")', "#,##0"), ("Goal met, last 30 days", f'=IFERROR(COUNTIFS({D_}I4:I503,"Yes",{D_}A4:A503,">"&TODAY()-30,{D_}A4:A503,"<="&TODAY())/COUNTIFS({D_}F4:F503,"<>",{D_}A4:A503,">"&TODAY()-30,{D_}A4:A503,"<="&TODAY()),"")', "0%"),
          ("Current streak (days)", f'=IFERROR(MAX(INDEX({D_}J4:J503,MATCH(TODAY(),{D_}A4:A503,0)),INDEX({D_}J4:J503,MATCH(TODAY()-1,{D_}A4:A503,0))),0)', "0"), ("Best streak (days)", f"=MAX({D_}J4:J503)", "0"), ("Days logged", f'=COUNT({D_}F4:F503)', "0")], start=5, wa=28, wb_=12)
db["A4"] = None
months_table(db, 16, [("Avg ml per day", "#,##0", f'IFERROR(AVERAGEIFS({D_}$F$4:$F$503,{D_}$A$4:$A$503,">="&{{m1}},{D_}$A$4:$A$503,"<"&{{m2}}),"")'), ("Days goal met", "0", f'COUNTIFS({D_}$I$4:$I$503,"Yes",{D_}$A$4:$A$503,">="&{{m1}},{D_}$A$4:$A$503,"<"&{{m2}})'), ("Days logged", "0", f'COUNTIFS({D_}$F$4:$F$503,"<>",{D_}$A$4:$A$503,">="&{{m1}},{D_}$A$4:$A$503,"<"&{{m2}})')])
# last 30 days helper for chart
db["G16"] = "Date"; db["H16"] = "ml"; db["I16"] = "Goal"
for x in "GHI": db[f"{x}16"].font = Font(bold=True, color="999999")
for k in range(30):
    r_ = 17 + k; db[f"G{r_}"] = f"=TODAY()-{29 - k}"; db[f"G{r_}"].number_format = "dd mmm"
    db[f"H{r_}"] = f'=IFERROR(N(INDEX({D_}$F$4:$F$503,MATCH(G{r_},{D_}$A$4:$A$503,0))),0)'; db[f"I{r_}"] = f'=IFERROR(INDEX({D_}$G$4:$G$503,MATCH(G{r_},{D_}$A$4:$A$503,0)),Settings!$B$10)'
bc = BarChart(); bc.title = "Last 30 days (ml)"; bc.height = 8; bc.width = 18; bc.add_data(Reference(db, min_col=8, min_row=16, max_row=46), titles_from_data=True); bc.set_categories(Reference(db, min_col=7, min_row=17, max_row=46))
ln_ = LineChart(); ln_.add_data(Reference(db, min_col=9, min_row=16, max_row=46), titles_from_data=True); bc += ln_; db.add_chart(bc, "D4")
howto(wb, C, ["1. Settings: enter your weight to get a daily goal (weight × ml per kg, 33 by default), or type your own goal. Set your usual glass or bottle size and how much extra to drink on active days.",
              "2. Daily log: every day is already listed and today is highlighted. Type the number of glasses you drank, any other drinks in ml (tea, milk, juice), and Yes if it was an active or hot day.",
              "3. Total, goal, % of goal and Goal met fill in. The streak counts the days in a row you hit your goal.",
              "4. Dashboard: today's total, what's left to drink, 7 and 30-day averages, how often you hit your goal, current and best streak, a monthly table and a chart of the last 30 days against your goal.",
              "5. A general guide, not medical advice. The sample is ten weeks of logging; overwrite it with your own."])
wb.save(OUT / "Water-Intake-Tracker.xlsx")

# 4. Vocabulary spaced repetition (Leitner boxes)
C = "0C8599"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Settings", "How many days to wait before reviewing a card again, for each box.")
header(st, ["Box", "Review every (days)", "Meaning"], [8, 16, 50], row=4, freeze=False)
for i, (dd, m_) in enumerate([(1, "New or missed words: every day"), (2, "Getting there"), (4, "Know it fairly well"), (8, "Know it well"), (16, "Mastered: a quick check now and then")]):
    st[f"A{5 + i}"] = i + 1; st[f"B{5 + i}"] = dd; st[f"B{5 + i}"].fill = BLUE; st[f"C{5 + i}"] = m_
st["A11"] = "Language / course"; st["A11"].font = Font(bold=True); st["B11"] = "Spanish"; st["B11"].fill = BLUE
st["A12"] = "Daily review goal (cards)"; st["A12"].font = Font(bold=True); st["B12"] = 20; st["B12"].fill = BLUE
WORDS = [("hola", "hello", "Basics"), ("adiós", "goodbye", "Basics"), ("gracias", "thank you", "Basics"), ("por favor", "please", "Basics"), ("perdón", "sorry / excuse me", "Basics"), ("sí", "yes", "Basics"),
         ("perro", "dog", "Animals"), ("gato", "cat", "Animals"), ("pájaro", "bird", "Animals"), ("caballo", "horse", "Animals"), ("pez", "fish", "Animals"),
         ("casa", "house", "Home"), ("mesa", "table", "Home"), ("silla", "chair", "Home"), ("ventana", "window", "Home"), ("puerta", "door", "Home"), ("cocina", "kitchen", "Home"), ("cama", "bed", "Home"),
         ("agua", "water", "Food"), ("pan", "bread", "Food"), ("leche", "milk", "Food"), ("manzana", "apple", "Food"), ("queso", "cheese", "Food"), ("huevo", "egg", "Food"), ("café", "coffee", "Food"),
         ("madre", "mother", "Family"), ("padre", "father", "Family"), ("hermano", "brother", "Family"), ("hermana", "sister", "Family"), ("abuela", "grandmother", "Family"), ("amigo", "friend", "Family"),
         ("sol", "sun", "Nature"), ("luna", "moon", "Nature"), ("lluvia", "rain", "Nature"), ("nieve", "snow", "Nature"), ("árbol", "tree", "Nature"), ("flor", "flower", "Nature"), ("playa", "beach", "Nature"),
         ("rojo", "red", "Colours"), ("azul", "blue", "Colours"), ("verde", "green", "Colours"), ("amarillo", "yellow", "Colours"), ("negro", "black", "Colours"),
         ("comer", "to eat", "Verbs"), ("beber", "to drink", "Verbs"), ("dormir", "to sleep", "Verbs"), ("hablar", "to speak", "Verbs"), ("leer", "to read", "Verbs"), ("escribir", "to write", "Verbs"), ("trabajar", "to work", "Verbs"), ("vivir", "to live", "Verbs"),
         ("hoy", "today", "Time"), ("mañana", "tomorrow / morning", "Time"), ("ayer", "yesterday", "Time"), ("semana", "week", "Time"), ("año", "year", "Time"), ("ahora", "now", "Time"),
         ("grande", "big", "Describing"), ("pequeño", "small", "Describing"), ("feliz", "happy", "Describing")]
EXS = {"hola": "¡Hola! ¿Qué tal?", "perro": "El perro es grande.", "agua": "Un vaso de agua, por favor.", "comer": "Vamos a comer a las dos.", "hoy": "Hoy hace sol.", "casa": "Mi casa es pequeña."}
cd = wb.create_sheet("Cards"); title(cd, "Flashcards", "Review the cards that are due. Right: move the card up a box. Wrong: back to box 1. Then type today's date as Last reviewed.")
header(cd, ["Word / phrase", "Meaning", "Example sentence", "Topic", "Added", "Box (1-5)", "Last reviewed", "Next review", "Due?", "Times right", "Times wrong", "Accuracy", "If right → box", "If wrong → box"], [16, 20, 26, 11, 11, 8, 11, 11, 7, 7, 7, 8, 9, 9])
for i, (w, m_, t) in enumerate(WORDS):
    r_ = 4 + i; added = today - dt.timedelta(days=random.randint(20, 60)); bx = random.choices([1, 2, 3, 4, 5], [3, 3, 3, 2, 1])[0]
    lastr = today - dt.timedelta(days=random.randint(0, [1, 2, 4, 8, 16][bx - 1] + 1)); rt = random.randint(bx, bx + 6); wr = random.randint(0, 4 if bx < 3 else 2)
    for c_, v in zip("ABCDEFGJK", [w, m_, EXS.get(w), t, added, bx, lastr, rt, wr]): cd[f"{c_}{r_}"] = v
for r_ in range(4, 2004):
    for x in "EGH": cd[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGJK": cd[f"{x}{r_}"].fill = BLUE
    cd[f"H{r_}"] = f'=IF(A{r_}="","",IF(G{r_}="",IF(E{r_}="",TODAY(),E{r_}),G{r_}+INDEX(Settings!$B$5:$B$9,MAX(1,MIN(5,N(F{r_}))))))'
    cd[f"I{r_}"] = f'=IF(A{r_}="","",IF(H{r_}<=TODAY(),"Due",""))'; cd[f"L{r_}"] = f'=IF(N(J{r_})+N(K{r_})=0,"",N(J{r_})/(N(J{r_})+N(K{r_})))'; cd[f"L{r_}"].number_format = "0%"
    cd[f"M{r_}"] = f'=IF(A{r_}="","",MIN(5,MAX(1,N(F{r_}))+1))'; cd[f"N{r_}"] = f'=IF(A{r_}="","",1)'
dv(cd, '"1,2,3,4,5"', "F4:F2003")
cd.conditional_formatting.add("I4:I2003", CellIsRule(operator="equal", formula=['"Due"'], fill=PatternFill("solid", fgColor="FFE066"), font=Font(bold=True)))
cd.conditional_formatting.add("F4:F2003", ColorScaleRule(start_type="num", start_value=1, start_color="FFC9C9", end_type="num", end_value=5, end_color="B2F2BB"))
cd.freeze_panes = "B4"
due = wb.create_sheet("Due today", 1); title(due, "Due today", "Every card that is due, in the order they're listed on the Cards tab. Cover the meaning and test yourself.")
header(due, ["#", "Word / phrase", "Meaning", "Topic", "Box"], [5, 20, 24, 12, 6])
for r_ in range(4, 2004): cd[f"O{r_}"] = f'=IF(I{r_}="Due",COUNTIF($I$4:I{r_},"Due"),"")'
cd["O3"] = "Due # (helper)"; cd["O3"].font = Font(bold=True, color="999999")
for i in range(150):
    r_ = 4 + i; due[f"A{r_}"] = f'=IF({i + 1}<=COUNTIF(Cards!$I$4:$I$2003,"Due"),{i + 1},"")'
    for c_, src in zip("BCDE", "ABDF"): due[f"{c_}{r_}"] = f'=IFERROR(INDEX(Cards!${src}$4:${src}$2003,MATCH({i + 1},Cards!$O$4:$O$2003,0)),"")'
rv = wb.create_sheet("Review log"); title(rv, "Review log", "Each day, note how many cards you reviewed and how many you got right.")
header(rv, ["Date", "Cards reviewed", "Right", "Wrong", "Accuracy", "Goal met?", "Streak"], [15, 10, 8, 8, 9, 9, 8])
s0 = today - dt.timedelta(days=45)
for i in range(420):
    r_ = 4 + i; d = s0 + dt.timedelta(days=i); rv[f"A{r_}"] = d; rv[f"A{r_}"].number_format = "ddd dd mmm yyyy"
    if d <= today and random.random() < .85: n_ = random.randint(10, 30); rv[f"B{r_}"] = n_; rv[f"C{r_}"] = round(n_ * random.uniform(.6, .95))
    rv[f"B{r_}"].fill = BLUE; rv[f"C{r_}"].fill = BLUE
    rv[f"D{r_}"] = f'=IF(B{r_}="","",B{r_}-N(C{r_}))'; rv[f"E{r_}"] = f'=IF(N(B{r_})=0,"",N(C{r_})/B{r_})'; rv[f"E{r_}"].number_format = "0%"
    rv[f"F{r_}"] = f'=IF(B{r_}="","",IF(B{r_}>=Settings!$B$12,"Yes","No"))'; rv[f"G{r_}"] = f'=IF(N(B{r_})>0,' + ("1" if i == 0 else f"N(G{r_ - 1})+1") + ',0)'
rv.conditional_formatting.add("A4:A423", FormulaRule(formula=["A4=TODAY()"], fill=PatternFill("solid", fgColor="FFE066"), font=Font(bold=True)))
K_ = "Cards!"; R_ = "'Review log'!"; db = wb.create_sheet("Dashboard", 0); title(db, "Vocabulary Dashboard", "How your deck is doing. Work through the Due today tab every day.")
kpis(db, [("Language", "=Settings!B11", "@"), ("Cards in deck", f"=COUNTA({K_}A4:A2003)", "0"), ("Due today", f'=COUNTIF({K_}I4:I2003,"Due")', "0"), ("Mastered (box 5)", f"=COUNTIF({K_}F4:F2003,5)", "0"),
          ("Mastered %", "=IFERROR(B7/B5,0)", "0%"), ("Overall accuracy", f"=IFERROR(SUM({K_}J4:J2003)/(SUM({K_}J4:J2003)+SUM({K_}K4:K2003)),0)", "0%"), ("Cards added last 7 days", f'=COUNTIFS({K_}E4:E2003,">"&TODAY()-7)', "0"),
          ("Reviews last 7 days", f'=SUMIFS({R_}B4:B423,{R_}A4:A423,">"&TODAY()-7,{R_}A4:A423,"<="&TODAY())', "0"), ("Review streak (days)", f'=IFERROR(MAX(INDEX({R_}G4:G423,MATCH(TODAY(),{R_}A4:A423,0)),INDEX({R_}G4:G423,MATCH(TODAY()-1,{R_}A4:A423,0))),0)', "0"),
          ("Best streak", f"=MAX({R_}G4:G423)", "0")], start=4, wa=26, wb_=12)
db.conditional_formatting.add("B6", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFE066")))
header(db, ["Box", "Cards"], [26, 10], row=16, freeze=False)
for i in range(5): db[f"A{17 + i}"] = f"Box {i + 1}"; db[f"B{17 + i}"] = f"=COUNTIF({K_}$F$4:$F$2003,{i + 1})"
TOP = sorted({t for *_, t in WORDS}, key=lambda t: [x[2] for x in WORDS].index(t))
for c_, h, w in zip("DEFG", ["Topic", "Cards", "Mastered", "Due"], [14, 8, 9, 7]):
    db[f"{c_}16"] = h; db[f"{c_}16"].font = Font(bold=True, color="FFFFFF"); db[f"{c_}16"].fill = PatternFill("solid", fgColor=C); db.column_dimensions[c_].width = w
for i in range(15):
    r_ = 17 + i
    if i < len(TOP): db[f"D{r_}"] = TOP[i]
    db[f"D{r_}"].fill = BLUE
    db[f"E{r_}"] = f'=IF(D{r_}="","",COUNTIF({K_}$D$4:$D$2003,D{r_}))'; db[f"F{r_}"] = f'=IF(D{r_}="","",COUNTIFS({K_}$D$4:$D$2003,D{r_},{K_}$F$4:$F$2003,5))'; db[f"G{r_}"] = f'=IF(D{r_}="","",COUNTIFS({K_}$D$4:$D$2003,D{r_},{K_}$I$4:$I$2003,"Due"))'
bc = BarChart(); bc.title = "Cards in each box"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=21)); db.add_chart(bc, "I4")
howto(wb, C, ["How the Leitner system works: every card lives in one of 5 boxes. New cards start in box 1 and are reviewed every day. Each time you get a card right it moves up a box and you see it less often (every 2, 4, 8 and then 16 days). Get it wrong and it goes back to box 1. Hard words come up often and easy ones rarely, so your time goes where it's needed.",
              "1. Settings: change how many days each box waits if you like, your language and a daily review goal.",
              "2. Cards: add each new word with its meaning, an example sentence and a topic. Leave the box as 1 (or blank) and the date added.",
              "3. Every day open Due today: it lists every card that's due. Cover the meaning, say it, then check.",
              "4. Back on Cards, for each card you reviewed: change the box (the 'If right' and 'If wrong' columns tell you the new box), type today's date as Last reviewed, and add 1 to Times right or Times wrong. The next review date updates itself.",
              "5. Review log: note how many cards you reviewed and got right each day to build your streak.",
              "6. Dashboard: cards in the deck, due today, mastered, accuracy, reviews this week, streak, cards in each box with a chart and a table by topic. Works for any language, exam terms or anything you want to memorise. The sample is a 60-word Spanish starter deck."])
wb.save(OUT / "Vocabulary-Spaced-Repetition.xlsx")

# 5. Online course progress tracker
C = "5C940D"; title, header = kit(C); wb = Workbook(); cs = wb.active; cs.title = "Courses"
title(cs, "Courses", "One row per course. Progress, hours and finish dates come from the study log.")
header(cs, ["Course", "Platform", "Topic", "Price paid", "Start date", "Target finish", "Lessons", "Course hours", "Lessons done", "% done", "Hours studied", "Lessons left", "Lessons / week needed", "Projected finish", "Status", "Certificate?", "Rating (1-5)"], [26, 13, 12, 9, 11, 11, 8, 8, 8, 8, 9, 8, 11, 12, 12, 9, 8])
CR = [("Python for Beginners", "Udemy", "Coding", 14.99, -120, 30, 60, 22), ("Excel: Formulas to Dashboards", "LinkedIn Learning", "Office skills", 0, -90, -10, 40, 9), ("Digital Photography Basics", "Skillshare", "Creative", 0, -60, 40, 24, 6),
      ("Intro to Machine Learning", "Coursera", "Coding", 39, -45, 75, 48, 30), ("Watercolour for Everyone", "YouTube", "Creative", 0, -30, 30, 16, 4), ("Spanish A1", "Other", "Languages", 49, -20, 120, 80, 40), ("Project Management Fundamentals", "Coursera", "Business", 0, 10, 100, 30, 14)]
for i, (n_, p_, t_, pr, s_, tf, ls, hr) in enumerate(CR):
    r_ = 4 + i
    for c_, v in zip("ABCDEFGH", [n_, p_, t_, pr, today + dt.timedelta(days=s_), today + dt.timedelta(days=tf), ls, hr]): cs[f"{c_}{r_}"] = v
    if i == 1: cs[f"P{r_}"] = "Yes"; cs[f"Q{r_}"] = 4
lgs = []
for i, (n_, p_, t_, pr, s_, tf, ls, hr) in enumerate(CR):
    if s_ > 0: continue
    target = ls if i == 1 else int(ls * random.uniform(.25, .8)); d = today + dt.timedelta(days=s_); done = 0
    while done < target and d < today:
        k = min(target - done, random.choice([1, 1, 2, 2, 3])); lgs.append((d, n_, k, round(k * hr / ls * 60 * random.uniform(.9, 1.4) / 5) * 5)); done += k
        d += dt.timedelta(days=random.randint(1, 5))
lgs.sort()
sl = wb.create_sheet("Study log"); title(sl, "Study log", "Add a row each time you study: the course, lessons finished and minutes spent.")
header(sl, ["Date", "Course", "Lessons done", "Minutes", "Notes / what I learned"], [11, 28, 9, 9, 40])
for i, (d, n_, k, mn) in enumerate(lgs): sl[f"A{4 + i}"], sl[f"B{4 + i}"], sl[f"C{4 + i}"], sl[f"D{4 + i}"] = d, n_, k, mn
for r_ in range(4, 3004):
    sl[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDE": sl[f"{x}{r_}"].fill = BLUE
dv(sl, "=Courses!$A$4:$A$63", "B4:B3003")
S_ = "'Study log'!"
for r_ in range(4, 64):
    for x in "EF": cs[f"{x}{r_}"].number_format = "dd mmm yyyy"
    cs[f"N{r_}"].number_format = "dd mmm yyyy"; cs[f"D{r_}"].number_format = M
    for x in "ABCDEFGHPQ": cs[f"{x}{r_}"].fill = BLUE
    cs[f"I{r_}"] = f'=IF(A{r_}="","",MIN(N(G{r_}),SUMIFS({S_}$C$4:$C$3003,{S_}$B$4:$B$3003,A{r_})))'; cs[f"J{r_}"] = f'=IF(N(G{r_})=0,"",I{r_}/G{r_})'; cs[f"J{r_}"].number_format = "0%"
    cs[f"K{r_}"] = f'=IF(A{r_}="","",SUMIFS({S_}$D$4:$D$3003,{S_}$B$4:$B$3003,A{r_})/60)'; cs[f"K{r_}"].number_format = "0.0"
    cs[f"L{r_}"] = f'=IF(A{r_}="","",N(G{r_})-N(I{r_}))'
    cs[f"M{r_}"] = f'=IF(OR(A{r_}="",F{r_}="",N(L{r_})=0),"",IF(F{r_}<=TODAY(),"past target",L{r_}/((F{r_}-TODAY())/7)))'; cs[f"M{r_}"].number_format = "0.0"
    cs[f"N{r_}"] = f'=IF(OR(A{r_}="",N(I{r_})=0,E{r_}=""),"",IF(N(L{r_})=0,_xlfn.MAXIFS({S_}$A$4:$A$3003,{S_}$B$4:$B$3003,A{r_}),TODAY()+ROUNDUP(L{r_}/(I{r_}/MAX(1,TODAY()-E{r_})),0)))'
    cs[f"O{r_}"] = f'=IF(A{r_}="","",IF(AND(N(G{r_})>0,N(L{r_})=0),"Finished",IF(N(I{r_})=0,IF(AND(E{r_}<>"",E{r_}>TODAY()),"Not started yet","Not started"),IF(AND(F{r_}<>"",N{r_}>F{r_}),"Behind","On track"))))'
dv(cs, '"Udemy,Coursera,Skillshare,LinkedIn Learning,edX,YouTube,Khan Academy,Domestika,MasterClass,Other"', "B4:B63"); dv(cs, '"Yes,No"', "P4:P63"); dv(cs, '"1,2,3,4,5"', "Q4:Q63")
cs.conditional_formatting.add("J4:J63", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
cs.conditional_formatting.add("O4:O63", CellIsRule(operator="equal", formula=['"Behind"'], fill=PatternFill("solid", fgColor="FFC9C9")))
cs.conditional_formatting.add("O4:O63", CellIsRule(operator="equal", formula=['"Finished"'], fill=PatternFill("solid", fgColor="D3F9D8")))
cs.freeze_panes = "B4"
db = wb.create_sheet("Dashboard", 0); title(db, "Learning Dashboard", "Your courses at a glance. Change the year in B3 for the monthly table.")
year_cell(db)
kpis(db, [("Courses", "=COUNTA(Courses!A4:A63)", "0"), ("Finished", '=COUNTIF(Courses!O4:O63,"Finished")', "0"), ("In progress", '=COUNTIF(Courses!O4:O63,"On track")+COUNTIF(Courses!O4:O63,"Behind")', "0"), ("Behind target", '=COUNTIF(Courses!O4:O63,"Behind")', "0"),
          ("Hours studied this year", f'=SUMIFS({S_}D4:D3003,{S_}A4:A3003,">="&DATE(B3,1,1),{S_}A4:A3003,"<"&DATE(B3+1,1,1))/60', "0.0"), ("Hours last 7 days", f'=SUMIFS({S_}D4:D3003,{S_}A4:A3003,">"&TODAY()-7,{S_}A4:A3003,"<="&TODAY())/60', "0.0"),
          ("Money spent on courses", "=SUM(Courses!D4:D63)", M), ("Cost per hour studied", "=IFERROR(B11/SUM(Courses!K4:K63),0)", M), ("Lessons finished", "=SUM(Courses!I4:I63)", "0"), ("Study days this year", 0, "0")], start=5, wa=26, wb_=12)
for r_ in range(4, 3004): sl[f"F{r_}"] = f'=IF(A{r_}="","",IF(COUNTIF($A$4:A{r_},A{r_})=1,1,0))'
sl["F3"] = "New day (helper)"; sl["F3"].font = Font(bold=True, color="999999")
db["B14"] = f'=SUMIFS({S_}F4:F3003,{S_}A4:A3003,">="&DATE(B3,1,1),{S_}A4:A3003,"<"&DATE(B3+1,1,1))'
db.conditional_formatting.add("B8", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
months_table(db, 17, [("Hours studied", "0.0", f'SUMIFS({S_}$D$4:$D$3003,{S_}$A$4:$A$3003,">="&{{m1}},{S_}$A$4:$A$3003,"<"&{{m2}})/60'), ("Lessons", "0", f'SUMIFS({S_}$C$4:$C$3003,{S_}$A$4:$A$3003,">="&{{m1}},{S_}$A$4:$A$3003,"<"&{{m2}})')])
bc = BarChart(); bc.title = "Hours studied by month"; bc.height = 8; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=17, max_row=29), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=18, max_row=29)); db.add_chart(bc, "E17")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "% done by course"; bc2.height = 8; bc2.width = 15; bc2.legend = None
bc2.add_data(Reference(cs, min_col=10, min_row=3, max_row=3 + len(CR)), titles_from_data=True); bc2.set_categories(Reference(cs, min_col=1, min_row=4, max_row=3 + len(CR))); db.add_chart(bc2, "E2")
howto(wb, C, ["1. Courses: add each course with the platform, topic, price, start date, the date you'd like to finish by, the number of lessons and the total course hours (both are usually on the course page).",
              "2. Study log: each time you study, add the date, pick the course, and enter how many lessons you finished and how many minutes you spent.",
              "3. Courses then shows lessons done, % complete, hours studied, lessons left, how many lessons a week you need to finish on time, a projected finish date at your current pace and a status: Not started, On track, Behind or Finished.",
              "4. Dashboard: courses, finished, in progress, behind, hours this year and this week, money spent and cost per hour studied, study days, a monthly table and charts of hours and progress.",
              "5. Handy for self-study, work training and keeping track of what you've paid for. The sample is seven courses; overwrite it with your own."])
wb.save(OUT / "Online-Course-Tracker.xlsx")
