"""Round 37 spreadsheet products into products/. Run: python3 make_batch32.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(37)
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

# 1. Class attendance register
C = "0B7285"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Register settings", "Blue cells are yours. School days run Monday to Friday from the first day of term.")
t0 = today - dt.timedelta(days=60)
while t0.weekday() != 0: t0 -= dt.timedelta(days=1)
inputs(st, [("Class / group", "Year 4 Oak", None), ("Teacher", "Ms Rivera", None), ("First day of term", t0, "dd mmm yyyy"), ("Attendance target", 0.95, "0%"), ("Flag students below", 0.9, "0%")])
st.column_dimensions["A"].width = 24; st.column_dimensions["B"].width = 22
st["A11"] = "Codes"; st["A11"].font = Font(bold=True, color=C)
for i, (k, v) in enumerate([("P", "Present"), ("L", "Late (counts as present)"), ("A", "Absent, not authorised"), ("E", "Absent, authorised (ill, appointment)"), ("X", "No school / not expected (not counted)")]): st[f"A{12 + i}"], st[f"B{12 + i}"] = k, v
ND = 65; rg = wb.create_sheet("Register"); title(rg, "Attendance register", "Type P, L, A, E or X for each school day. Weekend days are skipped; mark holidays and training days X.")
rg["A3"], rg["B3"] = "Student", "Present %"; FD = 9
for x, w in zip("ABCDEFGH", [20, 9, 8, 8, 8, 8, 8, 9]): rg.column_dimensions[x].width = w
for x, h in zip("BCDEFGH", ["Present %", "Present", "Late", "Absent", "Authorised", "Days", "Flag"]):
    rg[f"{x}3"] = h; rg[f"{x}3"].font = Font(bold=True, color="FFFFFF"); rg[f"{x}3"].fill = PatternFill("solid", fgColor=C); rg[f"{x}3"].alignment = Alignment(horizontal="center", wrap_text=True)
rg["A3"].font = Font(bold=True, color="FFFFFF"); rg["A3"].fill = PatternFill("solid", fgColor=C)
for d in range(ND):
    c = L(FD + d); rg.column_dimensions[c].width = 4.2
    rg[f"{c}3"] = "=Settings!B6" if d == 0 else f"=WORKDAY({L(FD + d - 1)}3,1)"; rg[f"{c}3"].number_format = "dd/mm"; rg[f"{c}3"].alignment = Alignment(text_rotation=90, horizontal="center")
    rg[f"{c}2"] = f'={wkday(f"{c}3")}'; rg[f"{c}2"].font = Font(size=8, color="777777"); rg[f"{c}2"].alignment = Alignment(horizontal="center")
rg.row_dimensions[3].height = 42; rg.freeze_panes = "I4"
FN = ["Ava", "Leo", "Mia", "Noah", "Isla", "Theo", "Ella", "Oscar", "Lily", "Arlo", "Zara", "Finn", "Ruby", "Jude", "Nia", "Sami", "Maya", "Kai", "Esme", "Ravi", "Poppy", "Omar", "Grace", "Toby", "Ivy", "Dev", "Ada", "Max"]
NS = 34; LAST = L(FD + ND - 1); filled = 40
for s in range(NS):
    r_ = 4 + s
    if s < len(FN):
        rg[f"A{r_}"] = f"{FN[s]} {chr(65 + (s * 7) % 26)}."; prof = random.choice([0.99, 0.98, 0.97, 0.95, 0.93, 0.88, 0.82])
        for d in range(filled):
            c = L(FD + d)
            if d == 23: rg[f"{c}{r_}"] = "X"; continue
            u = random.random(); rg[f"{c}{r_}"] = "P" if u < prof - 0.03 else ("L" if u < prof else random.choice(["A", "E", "E"]))
    rg[f"A{r_}"].fill = BLUE
    rr_ = f"{L(FD)}{r_}:{LAST}{r_}"
    rg[f"C{r_}"] = f'=IF(A{r_}="","",COUNTIF({rr_},"P")+COUNTIF({rr_},"L"))'; rg[f"D{r_}"] = f'=IF(A{r_}="","",COUNTIF({rr_},"L"))'
    rg[f"E{r_}"] = f'=IF(A{r_}="","",COUNTIF({rr_},"A"))'; rg[f"F{r_}"] = f'=IF(A{r_}="","",COUNTIF({rr_},"E"))'; rg[f"G{r_}"] = f'=IF(A{r_}="","",C{r_}+E{r_}+F{r_})'
    rg[f"B{r_}"] = f'=IF(OR(A{r_}="",N(G{r_})=0),"",C{r_}/G{r_})'; rg[f"B{r_}"].number_format = "0.0%"
    rg[f"H{r_}"] = f'=IF(B{r_}="","",IF(B{r_}<Settings!$B$8,"Below",IF(B{r_}<Settings!$B$7,"Watch","")))'
RT = 4 + NS
rg[f"A{RT}"] = "Present % that day"; rg[f"A{RT}"].font = Font(bold=True); rg[f"A{RT + 1}"] = "Absent that day"; rg[f"A{RT + 1}"].font = Font(bold=True)
for d in range(ND):
    c = L(FD + d); col = f"{c}4:{c}{RT - 1}"
    rg[f"{c}{RT}"] = f'=IFERROR((COUNTIF({col},"P")+COUNTIF({col},"L"))/(COUNTIF({col},"P")+COUNTIF({col},"L")+COUNTIF({col},"A")+COUNTIF({col},"E")),"")'; rg[f"{c}{RT}"].number_format = "0%"; rg[f"{c}{RT}"].font = Font(size=8)
    rg[f"{c}{RT + 1}"] = f'=IF({c}{RT}="","",COUNTIF({col},"A")+COUNTIF({col},"E"))'; rg[f"{c}{RT + 1}"].font = Font(size=8)
rng = f"{L(FD)}4:{LAST}{RT - 1}"
dv(rg, '"P,L,A,E,X"', rng)
for k, col_ in [("P", "D3F9D8"), ("L", "FFF3BF"), ("A", "FFC9C9"), ("E", "E5DBFF"), ("X", "E9ECEF")]:
    rg.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{k}"'], fill=PatternFill("solid", fgColor=col_)))
rg.conditional_formatting.add(f"H4:H{RT - 1}", CellIsRule(operator="equal", formula=['"Below"'], fill=PatternFill("solid", fgColor="FFC9C9")))
rg.conditional_formatting.add(f"H4:H{RT - 1}", CellIsRule(operator="equal", formula=['"Watch"'], fill=PatternFill("solid", fgColor="FFF3BF")))
for r_ in range(4, RT):
    for d in range(ND): rg[f"{L(FD + d)}{r_}"].alignment = Alignment(horizontal="center")
R = "Register!"; db = wb.create_sheet("Dashboard", 0); title(db, "Attendance Dashboard", "From the Register sheet. Present includes late.")
db["A3"] = "=Settings!B4&\"  ·  \"&Settings!B5"; db["A3"].font = Font(bold=True, size=13)
kpis(db, [("Students", f'=COUNTA({R}A4:A{RT - 1})', "0"), ("Days recorded", f'=COUNT({R}{L(FD)}{RT}:{LAST}{RT})', "0"), ("Class attendance", f"=IFERROR(SUM({R}C4:C{RT - 1})/SUM({R}G4:G{RT - 1}),0)", "0.0%"), ("Target", "=Settings!B7", "0%"),
          ("Students below the flag line", f'=COUNTIF({R}H4:H{RT - 1},"Below")', "0"), ("Students to watch", f'=COUNTIF({R}H4:H{RT - 1},"Watch")', "0"), ("Lates", f"=SUM({R}D4:D{RT - 1})", "0"),
          ("Unauthorised absences", f"=SUM({R}E4:E{RT - 1})", "0"), ("Authorised absences", f"=SUM({R}F4:F{RT - 1})", "0"), ("Students at 100%", f'=COUNTIF({R}B4:B{RT - 1},1)', "0")], start=4, wa=30)
db.conditional_formatting.add("B6", DataBarRule(start_type="num", start_value=0.8, end_type="num", end_value=1, color=C))
db["D3"], db["E3"] = "Day", "Attendance"
for k, wd in enumerate(WD7[:5]):
    r_ = 4 + k; db[f"D{r_}"] = wd; db[f"E{r_}"] = f'=IFERROR(AVERAGEIFS({R}${L(FD)}${RT}:${LAST}${RT},{R}${L(FD)}$2:${LAST}$2,D{r_}),0)'; db[f"E{r_}"].number_format = "0.0%"
db["G3"], db["H3"] = "Week starting", "Attendance"
for k in range(13):
    r_ = 4 + k; c0 = L(FD + k * 5); c1 = L(FD + k * 5 + 4)
    db[f"G{r_}"] = f"={R}{c0}3"; db[f"G{r_}"].number_format = "dd mmm"
    db[f"H{r_}"] = f'=IFERROR(AVERAGE({R}{c0}{RT}:{c1}{RT}),"")'; db[f"H{r_}"].number_format = "0.0%"
for c, w in zip("DEGH", [8, 11, 13, 11]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
lc = LineChart(); lc.title = "Attendance by week"; lc.height = 7; lc.width = 14; lc.legend = None; lc.y_axis.number_format = "0%"
lc.add_data(Reference(db, min_col=8, min_row=3, max_row=16), titles_from_data=True); lc.set_categories(Reference(db, min_col=7, min_row=4, max_row=16)); db.add_chart(lc, "D18")
howto(wb, C, ["1. Settings: class name, teacher, the first day of term (a Monday works best), your attendance target and the level below which a student is flagged.",
              "2. Register: list up to 34 students. The date row fills in with school days (Monday to Friday). Each day, type P (present), L (late), A (unauthorised absence), E (authorised absence) or X (no school, not counted). Cells colour themselves.",
              "3. Each student's present %, lates, absences and a Watch / Below flag work themselves out. The bottom rows give each day's attendance and number absent.",
              "4. Dashboard: class attendance against target, students flagged, lates, absences, attendance by weekday and week, with a chart.",
              "5. 65 school days fit one term. For a new term, save a copy and change the first day. The sample is a class's first eight weeks; overwrite it with your own. Also works for clubs, Sunday schools, sports teams and training courses."])
wb.save(OUT / "Class-Attendance-Register.xlsx")

# 2. Knockout tournament bracket
C = "C2255C"; title, header = kit(C); wb = Workbook(); pl = wb.active; pl.title = "Players"
title(pl, "Players & seeds", "Up to 16 players or teams, best first. Leave blanks for fewer: top seeds get byes.")
header(pl, ["Seed", "Player / team", "Club / notes"], [7, 24, 24], freeze=False)
PLN = ["Ana Costa", "Ben Ford", "Chloe Ng", "Dev Shah", "Eli Moss", "Fay Burke", "Gus Lund", "Hana Ito", "Ivo Petrov", "Jess Okoro", "Kim Larsen", "Luca Bianchi"]
for i in range(16):
    pl[f"A{4 + i}"] = i + 1; pl[f"B{4 + i}"] = PLN[i] if i < len(PLN) else None; pl[f"B{4 + i}"].fill = BLUE; pl[f"C{4 + i}"].fill = BLUE
inputs(pl, [("Tournament name", "Winter Table Tennis Cup", None), ("Date", today, "dd mmm yyyy")], start=22)
mt = wb.create_sheet("Matches"); title(mt, "Matches", "Type the score for each match. The winner moves on automatically; a bye moves the other player straight through.")
header(mt, ["Round", "Match", "Player A", "Player B", "Score A", "Score B", "Winner", "Loser", "Court / time"], [14, 7, 20, 20, 8, 8, 20, 20, 14])
PAIRS = [(1, 16), (8, 9), (5, 12), (4, 13), (3, 14), (6, 11), (7, 10), (2, 15)]
rows = []; r_ = 4
def pname(seed): return f'=IF(Players!B{3 + seed}="","",Players!B{3 + seed})'
for k, (a, b) in enumerate(PAIRS): mt[f"A{r_}"], mt[f"B{r_}"], mt[f"C{r_}"], mt[f"D{r_}"] = "Round of 16", k + 1, pname(a), pname(b); rows.append(r_); r_ += 1
qf = []
for k in range(4): mt[f"A{r_}"], mt[f"B{r_}"], mt[f"C{r_}"], mt[f"D{r_}"] = "Quarter-final", 9 + k, f"=G{rows[2 * k]}", f"=G{rows[2 * k + 1]}"; qf.append(r_); r_ += 1
sf = []
for k in range(2): mt[f"A{r_}"], mt[f"B{r_}"], mt[f"C{r_}"], mt[f"D{r_}"] = "Semi-final", 13 + k, f"=G{qf[2 * k]}", f"=G{qf[2 * k + 1]}"; sf.append(r_); r_ += 1
mt[f"A{r_}"], mt[f"B{r_}"], mt[f"C{r_}"], mt[f"D{r_}"] = "Third place", 15, f"=H{sf[0]}", f"=H{sf[1]}"; tp_ = r_; r_ += 1
mt[f"A{r_}"], mt[f"B{r_}"], mt[f"C{r_}"], mt[f"D{r_}"] = "Final", 16, f"=G{sf[0]}", f"=G{sf[1]}"; fin = r_
SC = {5: (3, 1), 6: (3, 2), 9: (3, 1), 10: (2, 3), 12: (3, 2), 13: (3, 0)}
for rr, (x, y) in SC.items(): mt[f"E{rr}"], mt[f"F{rr}"] = x, y
for rr in range(4, fin + 1):
    for x in "EFI": mt[f"{x}{rr}"].fill = BLUE
    play = f'IF(OR(C{rr}="",D{rr}="",E{rr}="",F{rr}="",E{rr}=F{rr}),"",IF(E{rr}>F{rr},C{rr},D{rr}))'
    mt[f"G{rr}"] = (f'=IF(AND(C{rr}<>"",D{rr}=""),C{rr},IF(AND(D{rr}<>"",C{rr}=""),D{rr},{play}))' if rr in rows else "=" + play)
    mt[f"H{rr}"] = f'=IF(OR(C{rr}="",D{rr}="",E{rr}="",F{rr}="",E{rr}=F{rr}),"",IF(E{rr}>F{rr},D{rr},C{rr}))'
mt.conditional_formatting.add(f"A4:I{fin}", FormulaRule(formula=['AND($C4<>"",$D4<>"",$G4="")'], fill=PatternFill("solid", fgColor="FFF3BF")))
mt[f"A{fin + 2}"] = "Yellow rows are ready to play. A drawn score leaves the winner blank: play a decider and enter the final score."; mt[f"A{fin + 2}"].font = Font(italic=True, color="777777")
br = wb.create_sheet("Bracket", 0); title(br, "=Players!B22", "The bracket fills in from the Matches sheet. Print it landscape for the wall.")
br["A1"] = "=Players!B22"
for c, w in zip("ABCDEFGHI", [22, 3, 22, 3, 22, 3, 22, 3, 22]): br.column_dimensions[c].width = w
hd = ["Round of 16", "", "Quarter-finals", "", "Semi-finals", "", "Final", "", "Champion"]
for i, h in enumerate(hd):
    if h: br.cell(3, i + 1, h).font = Font(bold=True, color=C)
BOX = PatternFill("solid", fgColor="FCE4EC")
def put(col, row, f, bold=False):
    br[f"{col}{row}"] = f; br[f"{col}{row}"].fill = BOX; br[f"{col}{row}"].font = Font(bold=bold)
for k, rr in enumerate(rows):
    put("A", 5 + 4 * k, f"=Matches!C{rr}"); put("A", 6 + 4 * k, f"=Matches!D{rr}")
for k, rr in enumerate(qf):
    put("C", 6 + 8 * k, f"=Matches!C{rr}"); put("C", 9 + 8 * k, f"=Matches!D{rr}")
for k, rr in enumerate(sf):
    put("E", 9 + 16 * k, f"=Matches!C{rr}"); put("E", 16 + 16 * k, f"=Matches!D{rr}")
put("G", 16, f"=Matches!C{fin}"); put("G", 25, f"=Matches!D{fin}")
put("I", 20, f"=Matches!G{fin}", True); br["I20"].font = Font(bold=True, size=14, color=C); br["I19"] = "Champion"; br["I22"] = f'=IF(Matches!G{tp_}="","","Third: "&Matches!G{tp_})'
st2 = br; st2["K3"] = "Matches played"; st2["L3"] = f'=COUNTIF(Matches!H4:H{fin},"?*")'; st2["K4"] = "Ready to play"; st2["L4"] = f'=COUNTIFS(Matches!C4:C{fin},"?*",Matches!D4:D{fin},"?*",Matches!G4:G{fin},"")'
st2["K3"].font = Font(bold=True); st2["K4"].font = Font(bold=True); br.column_dimensions["K"].width = 16
howto(wb, C, ["1. Players: list up to 16 players or teams in seed order (best first). With fewer than 16, leave the bottom rows blank: the top seeds get byes and go straight through.",
              "2. Matches: the round of 16 pairs 1 v 16, 8 v 9 and so on, so the top two seeds can only meet in the final. Type the score of each match; the winner moves to the next round. Yellow rows are ready to be played.",
              "3. Bracket: a printable tree of the whole draw that fills in as results come in, with the champion and third place.",
              "4. Scores can be games, sets, goals or points: the higher score wins. A draw leaves the winner blank until you enter the decider.",
              "5. The sample is a 12-player table tennis cup part-way through; overwrite it with your own. Works for darts, pool, chess, tennis, five-a-side, esports and quiz knockouts."])
wb.save(OUT / "Knockout-Tournament-Bracket.xlsx")

# 3. YouTube channel growth tracker
C = "E03131"; title, header = kit(C); wb = Workbook(); vd = wb.active; vd.title = "Videos"
title(vd, "Videos", "One row per upload. Copy the numbers from YouTube Studio whenever you check in; the rates fill in.")
header(vd, ["Published", "Title", "Format", "Topic / series", "Length (m:ss)", "Views", "Watch time (hours)", "Impressions", "Click-through rate", "Likes", "Comments", "Subscribers gained", "Revenue", "Days live", "Views per day", "Engagement", "Notes"],
       [11, 30, 9, 14, 9, 9, 10, 11, 10, 7, 9, 10, 9, 8, 9, 10, 20])
TOP = ["Tutorial", "Review", "Vlog", "Tips", "Behind the scenes"]; rr = 4
for k in range(48):
    d = today - dt.timedelta(days=int(k * 7.4) + random.randint(0, 3)); fm = random.choices(["Long", "Short", "Live"], [55, 40, 5])[0]; tp = random.choice(TOP)
    v = int((random.lognormvariate(6.6, 0.9) if fm == "Long" else random.lognormvariate(7.4, 1.1)) * (1 + (48 - k) / 40))
    ln = (random.randint(6, 18) * 60 + random.randint(0, 59)) if fm == "Long" else (random.randint(15, 59) if fm == "Short" else random.randint(40, 90) * 60)
    wt = round(v * ln * (0.42 if fm == "Long" else 0.8) / 3600, 1); im = int(v / random.uniform(.035, .08)) if fm == "Long" else None
    vd[f"A{rr}"], vd[f"B{rr}"], vd[f"C{rr}"], vd[f"D{rr}"], vd[f"E{rr}"], vd[f"F{rr}"], vd[f"G{rr}"] = d, f"{tp} #{48 - k}", fm, tp, ln / 86400, v, wt
    if im: vd[f"H{rr}"] = im
    vd[f"J{rr}"], vd[f"K{rr}"], vd[f"L{rr}"] = int(v * random.uniform(.02, .05)), int(v * random.uniform(.002, .008)), int(v * random.uniform(.003, .012))
    if k < 30 and fm == "Long": vd[f"M{rr}"] = round(v / 1000 * random.uniform(1.2, 3.5), 2)
    rr += 1
for r_ in range(4, 1004):
    vd[f"A{r_}"].number_format = "dd mmm yyyy"; vd[f"E{r_}"].number_format = "[m]:ss"; vd[f"M{r_}"].number_format = M
    for x in "FHJKL": vd[f"{x}{r_}"].number_format = "#,##0"
    for x in "ABCDEFGHJKLMQ": vd[f"{x}{r_}"].fill = BLUE
    vd[f"I{r_}"] = f'=IF(N(H{r_})=0,"",F{r_}/H{r_})'; vd[f"I{r_}"].number_format = "0.0%"
    vd[f"N{r_}"] = f'=IF(A{r_}="","",MAX(1,TODAY()-A{r_}))'; vd[f"O{r_}"] = f'=IF(A{r_}="","",F{r_}/N{r_})'; vd[f"O{r_}"].number_format = "#,##0.0"
    vd[f"P{r_}"] = f'=IF(N(F{r_})=0,"",(N(J{r_})+N(K{r_}))/F{r_})'; vd[f"P{r_}"].number_format = "0.0%"
dv(vd, '"Long,Short,Live"', "C4:C1003")
vd["I3"].value = "Click-through rate (views ÷ impressions)"
ch = wb.create_sheet("Channel"); title(ch, "Channel by month", "Once a month, note your subscriber count and the month's totals from YouTube Studio.")
header(ch, ["Month", "Subscribers at month end", "Views", "Watch time (hours)", "Revenue", "Net new subscribers", "Growth %"], [11, 14, 11, 12, 10, 12, 10], freeze=False)
subs = 380
for i in range(12):
    m0 = dt.date(today.year - (1 if today.month + i < 12 else 0), (today.month + i) % 12 + 1, 1)
    if i < 11:
        subs = int(subs * random.uniform(1.06, 1.16) + random.randint(10, 40)); ch[f"B{4 + i}"] = subs; ch[f"C{4 + i}"] = int(subs * random.uniform(9, 16)); ch[f"D{4 + i}"] = int(subs * random.uniform(.6, 1.1)); ch[f"E{4 + i}"] = round(subs * random.uniform(.02, .06), 2) if i > 5 else 0
    ch[f"A{4 + i}"] = m0
for r_ in range(4, 40):
    ch[f"A{r_}"].number_format = "mmm yyyy"
    for x in "ABCDE": ch[f"{x}{r_}"].fill = BLUE
    for x in "BCDF": ch[f"{x}{r_}"].number_format = "#,##0"
    ch[f"E{r_}"].number_format = M
    if r_ > 4:
        ch[f"F{r_}"] = f'=IF(OR(B{r_}="",B{r_ - 1}=""),"",B{r_}-B{r_ - 1})'; ch[f"G{r_}"] = f'=IF(F{r_}="","",IFERROR(F{r_}/B{r_ - 1},""))'; ch[f"G{r_}"].number_format = "0.0%"
V = "Videos!"; db = wb.create_sheet("Dashboard", 0); title(db, "Channel Dashboard", "Totals from your video log and monthly channel numbers.")
inputs(db, [("Subscribers needed (programme goal)", 1000, "#,##0"), ("Watch hours needed (last 12 months)", 4000, "#,##0")], start=4)
kpis(db, [("Subscribers now", "=LOOKUP(2,1/(Channel!B4:B39<>\"\"),Channel!B4:B39)", "#,##0"), ("Progress to subscriber goal", "=MIN(1,IFERROR(B7/B4,0))", "0%"), ("Watch hours, last 12 months", f'=SUMIFS({V}G4:G1003,{V}A4:A1003,">="&EDATE(TODAY(),-12))', "#,##0"),
          ("Progress to watch-hour goal", "=MIN(1,IFERROR(B9/B5,0))", "0%"), ("Videos published", f"=COUNT({V}A4:A1003)", "0"), ("Total views", f"=SUM({V}F4:F1003)", "#,##0"),
          ("Average views, long videos", f'=IFERROR(AVERAGEIFS({V}F4:F1003,{V}C4:C1003,"Long"),0)', "#,##0"), ("Average views, Shorts", f'=IFERROR(AVERAGEIFS({V}F4:F1003,{V}C4:C1003,"Short"),0)', "#,##0"),
          ("Average click-through rate", f"=IFERROR(AVERAGE({V}I4:I1003),0)", "0.0%"), ("Average engagement", f"=IFERROR(AVERAGE({V}P4:P1003),0)", "0.0%"), ("Most-viewed video", f"=IFERROR(INDEX({V}B4:B1003,MATCH(MAX({V}F4:F1003),{V}F4:F1003,0)),\"\")", "@"),
          ("Revenue logged on videos", f"=SUM({V}M4:M1003)", M), ("Uploads in the last 30 days", f'=COUNTIFS({V}A4:A1003,">="&TODAY()-30)', "0")], start=7, wa=36, wb_=22)
for c_ in ("B8", "B10"): db.conditional_formatting.add(c_, DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=C))
db["D3"], db["E3"], db["F3"], db["G3"] = "Topic", "Videos", "Avg views", "Subs gained"
for k, tp in enumerate(TOP + ["", "", ""]):
    r_ = 4 + k; db[f"D{r_}"] = tp or None; db[f"D{r_}"].fill = BLUE
    db[f"E{r_}"] = f'=IF(D{r_}="","",COUNTIF({V}$D$4:$D$1003,D{r_}))'; db[f"F{r_}"] = f'=IF(D{r_}="","",IFERROR(AVERAGEIFS({V}$F$4:$F$1003,{V}$D$4:$D$1003,D{r_}),0))'; db[f"G{r_}"] = f'=IF(D{r_}="","",SUMIFS({V}$L$4:$L$1003,{V}$D$4:$D$1003,D{r_}))'
    db[f"F{r_}"].number_format = "#,##0"
for c, w in zip("DEFG", [18, 8, 10, 11]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
db["A21"] = "The goals default to YouTube's usual Partner Programme levels; check YouTube's current rules for your country and change them if needed."; db["A21"].font = Font(italic=True, color="777777")
lc = LineChart(); lc.title = "Subscribers by month"; lc.height = 7; lc.width = 14; lc.legend = None
lc.add_data(Reference(ch, min_col=2, min_row=3, max_row=15), titles_from_data=True); lc.set_categories(Reference(ch, min_col=1, min_row=4, max_row=15)); db.add_chart(lc, "D13")
howto(wb, C, ["1. Videos: one row per upload with the date, title, format (Long, Short or Live), topic and length. When you check YouTube Studio, update views, watch time, impressions, likes, comments, subscribers gained and revenue.",
              "2. Click-through rate (views ÷ impressions), days live, views per day and engagement ((likes + comments) ÷ views) work themselves out.",
              "3. Channel: once a month, note your subscriber count and the month's views, watch hours and revenue to see growth.",
              "4. Dashboard: subscribers and watch hours against the goals you set, totals, average views for long videos and Shorts, CTR, engagement, your most-viewed video, uploads in the last 30 days, performance by topic and a subscriber chart.",
              "5. The sample is a small channel's last year; overwrite it with your own. Not affiliated with YouTube."])
wb.save(OUT / "YouTube-Channel-Tracker.xlsx")

# 4. Coffee brew ratio calculator & bean journal
C = "8D5524"; title, header = kit(C); wb = Workbook(); cl = wb.active; cl.title = "Brew calculator"
title(cl, "Brew ratio calculator", "Pick a method and how much coffee you want to make. Change the ratios in the table to suit your taste.")
inputs(cl, [("Brew method", "Pour-over (V60)", None), ("Drinks", 2, "0"), ("Drink size (ml of water each)", 250, "0")], start=4, color="F3E8DC")
MET = [("Espresso", 2, "Fine", "90-96 °C", "25-30 s"), ("Moka pot", 7, "Fine-medium", "Hot water in base", "4-5 min"), ("AeroPress", 14, "Fine-medium", "85-92 °C", "1-2 min"), ("French press", 15, "Coarse", "93-96 °C", "4 min"), ("Pour-over (V60)", 16, "Medium-fine", "92-96 °C", "2:30-3:30"),
       ("Chemex", 16, "Medium-coarse", "93-96 °C", "4-5 min"), ("Drip machine", 17, "Medium", "Machine", "5 min"), ("Cold brew (concentrate)", 8, "Coarse", "Cold", "12-18 h")]
header(cl, ["Method", "Water per 1 g coffee", "Grind", "Water temperature", "Brew time"], [24, 12, 14, 16, 12], row=10, freeze=False)
for i, m in enumerate(MET):
    for j, v in enumerate(m): cl.cell(11 + i, 1 + j, v).fill = PatternFill("solid", fgColor="F3E8DC") if j < 2 else PatternFill()
dv(cl, "=$A$11:$A$18", "B4")
kpis(cl, [("Total water (ml or g)", "=N(B5)*N(B6)", "#,##0"), ("Ratio 1 :", "=IFERROR(INDEX(B11:B18,MATCH(B4,A11:A18,0)),16)", "0.0"), ("Coffee to use (g)", "=IFERROR(B21/B22,0)", "0.0"), ("Grind", "=IFERROR(INDEX(C11:C18,MATCH(B4,A11:A18,0)),\"\")", "@"),
          ("Water temperature", "=IFERROR(INDEX(D11:D18,MATCH(B4,A11:A18,0)),\"\")", "@"), ("Brew time", "=IFERROR(INDEX(E11:E18,MATCH(B4,A11:A18,0)),\"\")", "@"), ("Level tablespoons (about 6 g each)", "=B23/6", "0.0")], start=21, wa=34, wb_=16)
cl["A29"] = "For espresso, 'water' means the drink weight out (a 1:2 ratio is 18 g in, 36 g out)."; cl["A29"].font = Font(italic=True, color="777777")
bn = wb.create_sheet("Beans"); title(bn, "Beans", "One row per bag. Cost per gram and days since roasting work themselves out.")
header(bn, ["Bean / name", "Roaster", "Origin", "Process", "Roast", "Roast date", "Bag size (g)", "Price", "Cost per g", "Days since roast", "Brews", "Avg rating", "Tasting notes"], [22, 16, 14, 10, 10, 11, 9, 9, 9, 10, 7, 9, 26])
BEANS = [("Huila Pink Bourbon", "North Star", "Colombia", "Washed", "Light", 250, 14.5, "Red apple, caramel"), ("Yirgacheffe Kochere", "Hatch & Co", "Ethiopia", "Natural", "Light", 250, 13, "Blueberry, jasmine"), ("House Espresso", "Hatch & Co", "Brazil / Guatemala", "Natural", "Medium", 1000, 32, "Chocolate, nuts"),
         ("Kenya AA Nyeri", "North Star", "Kenya", "Washed", "Light", 250, 16, "Blackcurrant, tomato"), ("Sumatra Mandheling", "Corner Roast", "Indonesia", "Wet-hulled", "Dark", 500, 15, "Earthy, cedar"), ("Decaf Swiss Water", "Corner Roast", "Mexico", "Washed", "Medium", 250, 10, "Cocoa, toffee")]
for i, b in enumerate(BEANS):
    r_ = 4 + i; bn[f"A{r_}"], bn[f"B{r_}"], bn[f"C{r_}"], bn[f"D{r_}"], bn[f"E{r_}"], bn[f"G{r_}"], bn[f"H{r_}"], bn[f"M{r_}"] = b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7]; bn[f"F{r_}"] = today - dt.timedelta(days=12 + i * 9)
for r_ in range(4, 104):
    bn[f"F{r_}"].number_format = "dd mmm yyyy"; bn[f"H{r_}"].number_format = M; bn[f"I{r_}"].number_format = "0.000"; bn[f"L{r_}"].number_format = "0.0"
    for x in "ABCDEFGHM": bn[f"{x}{r_}"].fill = BLUE
    bn[f"I{r_}"] = f'=IF(N(G{r_})=0,"",H{r_}/G{r_})'; bn[f"J{r_}"] = f'=IF(F{r_}="","",TODAY()-F{r_})'
    bn[f"K{r_}"] = f'=IF(A{r_}="","",COUNTIF(Brews!$B$4:$B$2003,A{r_}))'; bn[f"L{r_}"] = f'=IF(OR(A{r_}="",N(K{r_})=0),"",AVERAGEIFS(Brews!$J$4:$J$2003,Brews!$B$4:$B$2003,A{r_}))'
dv(bn, '"Washed,Natural,Honey,Anaerobic,Wet-hulled,Other"', "D4:D103"); dv(bn, '"Light,Medium-light,Medium,Medium-dark,Dark"', "E4:E103")
bw = wb.create_sheet("Brews"); title(bw, "Brew log", "Log the brews you want to remember or improve. Ratio and cost per cup work themselves out.")
header(bw, ["Date", "Bean", "Method", "Dose (g)", "Water / yield (g)", "Ratio 1 :", "Grind setting", "Water temp", "Brew time", "Rating (1-5)", "Cost per cup", "What to change next time"], [11, 22, 18, 8, 11, 8, 10, 9, 9, 9, 10, 30])
rr = 4
for k in range(70):
    b = random.choice(BEANS); m = random.choice(MET[:6]) if b[0] != "House Espresso" else MET[0]; dose = {2: 18, 7: 15, 14: 15, 15: 30, 16: 20}[m[1]]
    bw[f"A{rr}"], bw[f"B{rr}"], bw[f"C{rr}"], bw[f"D{rr}"], bw[f"E{rr}"] = today - dt.timedelta(days=k // 2), b[0], m[0], dose, round(dose * m[1] * random.uniform(.95, 1.05))
    bw[f"G{rr}"], bw[f"J{rr}"] = random.choice(["12", "14", "16", "18", "22", "24"]), random.choices([2, 3, 4, 5], [5, 25, 45, 25])[0]; rr += 1
for r_ in range(4, 2004):
    bw[f"A{r_}"].number_format = "dd mmm yyyy"; bw[f"F{r_}"].number_format = "0.0"; bw[f"K{r_}"].number_format = M
    for x in "ABCDEGHIJL": bw[f"{x}{r_}"].fill = BLUE
    bw[f"F{r_}"] = f'=IF(OR(N(D{r_})=0,N(E{r_})=0),"",E{r_}/D{r_})'
    bw[f"K{r_}"] = f'=IF(OR(B{r_}="",N(D{r_})=0),"",IFERROR(D{r_}*INDEX(Beans!$I$4:$I$103,MATCH(B{r_},Beans!$A$4:$A$103,0)),""))'
dv(bw, "=Beans!$A$4:$A$103", "B4:B2003"); dv(bw, "='Brew calculator'!$A$11:$A$18", "C4:C2003"); dv(bw, '"1,2,3,4,5"', "J4:J2003")
B_ = "Brews!"; db = wb.create_sheet("Dashboard", 0); title(db, "Coffee Dashboard", "Your brews, beans and what each cup costs.")
kpis(db, [("Brews logged", f"=COUNT({B_}A4:A2003)", "0"), ("Average rating", f"=IFERROR(AVERAGE({B_}J4:J2003),0)", "0.0"), ("Average cost per cup", f"=IFERROR(AVERAGE({B_}K4:K2003),0)", M), ("Coffee used (g)", f"=SUM({B_}D4:D2003)", "#,##0"),
          ("Spent on beans", "=SUM(Beans!H4:H103)", M), ("Bags of beans", "=COUNTA(Beans!A4:A103)", "0"), ("Top-rated bean (3+ brews)", f'=IFERROR(INDEX(Beans!A4:A103,MATCH(0,Beans!L4:L103,0)),"")', "@"),
          ("Brews in the last 7 days", f'=COUNTIFS({B_}A4:A2003,">="&TODAY()-7)', "0"), ("Average ratio", f"=IFERROR(AVERAGE({B_}F4:F2003),0)", "0.0")], start=4, wa=28, wb_=22)
db["B10"] = '=IFERROR(INDEX(Beans!A4:A103,MATCH(_xlfn.MAXIFS(Beans!L4:L103,Beans!K4:K103,">=3"),Beans!L4:L103,0)),"")'
db["D3"], db["E3"], db["F3"] = "Method", "Brews", "Avg rating"
for k, m in enumerate(MET):
    r_ = 4 + k; db[f"D{r_}"] = m[0]; db[f"E{r_}"] = f'=COUNTIF({B_}$C$4:$C$2003,D{r_})'; db[f"F{r_}"] = f'=IFERROR(AVERAGEIFS({B_}$J$4:$J$2003,{B_}$C$4:$C$2003,D{r_}),"")'; db[f"F{r_}"].number_format = "0.0"
for c, w in zip("DEF", [22, 8, 10]): db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = w
bc = BarChart(); bc.title = "Brews by method"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=3, max_row=11), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=11)); db.add_chart(bc, "D14")
howto(wb, C, ["1. Brew calculator: choose a method, how many drinks and how big. You get the water, coffee dose, grind, temperature and brew time. The ratio table holds common starting points; change them to your taste.",
              "2. Beans: log each bag with the roaster, origin, process, roast level, roast date, bag size and price. Cost per gram, days since roasting, how many times you brewed it and its average rating fill in.",
              "3. Brews: log a brew with the bean, method, dose and water (or espresso yield), grind setting, temperature, time and a 1-5 rating. The ratio and cost per cup are worked out. Note what to change next time to dial in.",
              "4. Dashboard: brews, average rating and cost per cup, coffee used, spending, your top-rated bean (with at least 3 brews), brews per method and a chart.",
              "5. The sample is a month of home brewing; overwrite it with your own."])
wb.save(OUT / "Coffee-Brew-Bean-Journal.xlsx")

# 5. Newsletter growth tracker
C = "087F5B"; title, header = kit(C); wb = Workbook(); iss = wb.active; iss.title = "Issues"
title(iss, "Issues sent", "One row per email you send. Copy the numbers from your email platform a few days after sending.")
header(iss, ["Sent", "Subject line", "Type", "Sent to", "Opens", "Clicks", "Unsubscribes", "Open rate", "Click rate", "Click-to-open", "Unsubscribe rate", "Notes"], [11, 34, 11, 9, 8, 8, 9, 9, 9, 9, 10, 24])
TY = ["Weekly", "Weekly", "Weekly", "Promotion", "Special"]; base = 820; rr = 4
for k in range(52):
    d = today - dt.timedelta(days=(51 - k) * 7); base = int(base * random.uniform(1.005, 1.03) + random.randint(2, 14)); t = random.choice(TY)
    op = int(base * random.uniform(.36, .52)); clk = int(op * random.uniform(.08, .22) * (1.4 if t == "Promotion" else 1)); un = int(base * random.uniform(.001, .006) * (2 if t == "Promotion" else 1))
    iss[f"A{rr}"], iss[f"B{rr}"], iss[f"C{rr}"], iss[f"D{rr}"], iss[f"E{rr}"], iss[f"F{rr}"], iss[f"G{rr}"] = d, f"Issue {k + 1}: " + random.choice(["5 quick tips", "What I learned this week", "Reader questions", "The big guide", "Tools I use", "A story", "New this month"]), t, base, op, clk, un
    rr += 1
for r_ in range(4, 1004):
    iss[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "DEFG": iss[f"{x}{r_}"].number_format = "#,##0"
    for x in "ABCDEFGL": iss[f"{x}{r_}"].fill = BLUE
    iss[f"H{r_}"] = f'=IF(N(D{r_})=0,"",E{r_}/D{r_})'; iss[f"I{r_}"] = f'=IF(N(D{r_})=0,"",F{r_}/D{r_})'; iss[f"J{r_}"] = f'=IF(N(E{r_})=0,"",F{r_}/E{r_})'; iss[f"K{r_}"] = f'=IF(N(D{r_})=0,"",G{r_}/D{r_})'
    for x in "HIJK": iss[f"{x}{r_}"].number_format = "0.0%"
dv(iss, '"Weekly,Monthly,Promotion,Special,Welcome,Survey"', "C4:C1003")
sb = wb.create_sheet("Subscribers"); title(sb, "Subscribers by month", "New sign-ups by source and unsubscribes each month. The start of each month carries on from the last.")
header(sb, ["Month", "Start", "New: website", "New: social", "New: referrals", "New: paid ads", "New: other", "Unsubscribed / cleaned", "End", "Net growth", "Growth %"], [11, 9, 10, 10, 10, 10, 9, 13, 9, 10, 9], freeze=False)
st0 = 640
for i in range(24):
    r_ = 4 + i; y = today.year
    sb[f"A{r_}"] = dt.date(y - 1 + i // 12, i % 12 + 1, 1); sb[f"A{r_}"].number_format = "mmm yyyy"
    sb[f"B{r_}"] = st0 if i == 0 else f"=I{r_ - 1}"
    if dt.date(y - 1 + i // 12, i % 12 + 1, 1) <= today:
        sb[f"C{r_}"], sb[f"D{r_}"], sb[f"E{r_}"], sb[f"F{r_}"], sb[f"G{r_}"], sb[f"H{r_}"] = random.randint(20, 55), random.randint(8, 40), random.randint(3, 15), random.choice([0, 0, 25, 40]), random.randint(0, 6), random.randint(10, 30)
    for x in "CDEFGH": sb[f"{x}{r_}"].fill = BLUE
    sb[f"I{r_}"] = f"=B{r_}+SUM(C{r_}:G{r_})-N(H{r_})"; sb[f"J{r_}"] = f"=I{r_}-B{r_}"; sb[f"K{r_}"] = f"=IFERROR(J{r_}/B{r_},0)"; sb[f"K{r_}"].number_format = "0.0%"
sb["B4"].fill = BLUE
rv = wb.create_sheet("Revenue"); title(rv, "Revenue", "Sponsorships, paid subscriptions, affiliate commission and product sales from the newsletter.")
header(rv, ["Date", "Type", "From / issue", "Amount", "Notes"], [11, 16, 22, 10, 24])
for i in range(14):
    rv[f"A{4 + i}"], rv[f"B{4 + i}"], rv[f"C{4 + i}"], rv[f"D{4 + i}"] = today - dt.timedelta(days=330 - i * 24), random.choice(["Sponsorship", "Affiliate", "Paid subscriptions", "Product sale"]), random.choice(["Issue sponsor", "Tool link", "Monthly paid tier", "Guide"]), round(random.uniform(20, 180), 2)
for r_ in range(4, 504):
    rv[f"A{r_}"].number_format = "dd mmm yyyy"; rv[f"D{r_}"].number_format = M
    for x in "ABCDE": rv[f"{x}{r_}"].fill = BLUE
dv(rv, '"Sponsorship,Affiliate,Paid subscriptions,Product sale,Donations,Other"', "B4:B503")
I_ = "Issues!"; db = wb.create_sheet("Dashboard", 0); title(db, "Newsletter Dashboard", "Audience, engagement and revenue. The year in B3 drives the monthly table.")
year_cell(db)
kpis(db, [("Subscribers now", f'=INDEX(Subscribers!I4:I27,MATCH(DATE(YEAR(TODAY()),MONTH(TODAY()),1),Subscribers!A4:A27,0))', "#,##0"), ("Subscribers a year ago", f'=INDEX(Subscribers!B4:B27,MATCH(DATE(YEAR(TODAY())-1,MONTH(TODAY())+1,1),Subscribers!A4:A27,0))', "#,##0"),
          ("Growth over the year", "=IFERROR(B4/B5-1,0)", "0%"), ("Issues sent this year", f'=COUNTIFS({I_}A4:A1003,">="&DATE($B$3,1,1),{I_}A4:A1003,"<"&DATE($B$3+1,1,1))', "0"),
          ("Average open rate (last 10)", f"=IFERROR(AVERAGE(INDEX({I_}H4:H1003,MAX(1,COUNT({I_}A4:A1003)-9)):INDEX({I_}H4:H1003,COUNT({I_}A4:A1003))),0)", "0.0%"),
          ("Average click rate (last 10)", f"=IFERROR(AVERAGE(INDEX({I_}I4:I1003,MAX(1,COUNT({I_}A4:A1003)-9)):INDEX({I_}I4:I1003,COUNT({I_}A4:A1003))),0)", "0.0%"),
          ("Best open rate", f"=IFERROR(MAX({I_}H4:H1003),0)", "0.0%"), ("Best issue (opens)", f'=IFERROR(INDEX({I_}B4:B1003,MATCH(MAX({I_}H4:H1003),{I_}H4:H1003,0)),"")', "@"),
          ("Revenue this year", '=SUMIFS(Revenue!D4:D503,Revenue!A4:A503,">="&DATE($B$3,1,1),Revenue!A4:A503,"<"&DATE($B$3+1,1,1))', M), ("Revenue per subscriber", "=IFERROR(B12/B4,0)", "0.00"),
          ("Top source of sign-ups", '=INDEX(Subscribers!C3:G3,MATCH(MAX(SUM(Subscribers!C4:C27),SUM(Subscribers!D4:D27),SUM(Subscribers!E4:E27),SUM(Subscribers!F4:F27),SUM(Subscribers!G4:G27)),CHOOSE({1,2,3,4,5},SUM(Subscribers!C4:C27),SUM(Subscribers!D4:D27),SUM(Subscribers!E4:E27),SUM(Subscribers!F4:F27),SUM(Subscribers!G4:G27)),0))', "@")], start=4, wa=30, wb_=26)
months_table(db, 18, [("Issues", "0", f'COUNTIFS({I_}$A$4:$A$1003,">="&{{m1}},{I_}$A$4:$A$1003,"<"&{{m2}})'), ("Avg open rate", "0.0%", f'IFERROR(AVERAGEIFS({I_}$H$4:$H$1003,{I_}$A$4:$A$1003,">="&{{m1}},{I_}$A$4:$A$1003,"<"&{{m2}}),"")'),
                      ("Revenue", M, f'SUMIFS(Revenue!$D$4:$D$503,Revenue!$A$4:$A$503,">="&{{m1}},Revenue!$A$4:$A$503,"<"&{{m2}})')])
db.column_dimensions["A"].width = 30
lc = LineChart(); lc.title = "Subscribers at month end"; lc.height = 7; lc.width = 15; lc.legend = None
lc.add_data(Reference(sb, min_col=9, min_row=3, max_row=27), titles_from_data=True); lc.set_categories(Reference(sb, min_col=1, min_row=4, max_row=27)); db.add_chart(lc, "F18")
howto(wb, C, ["1. Issues: one row per email with the date, subject, type and how many it went to. A few days later, add opens, clicks and unsubscribes from your platform (Substack, Beehiiv, Mailchimp, Kit and so on). Open, click, click-to-open and unsubscribe rates work themselves out.",
              "2. Subscribers: for each month, enter new sign-ups by source and how many unsubscribed or were cleaned from the list. The start of the first month is yours; after that each month carries on from the last.",
              "3. Revenue: sponsorships, paid subscriptions, affiliate commission and product sales.",
              "4. Dashboard: subscribers now and a year ago, growth, issues sent, recent open and click rates, your best issue, revenue and revenue per subscriber, your top sign-up source and a monthly table and chart.",
              "5. Open rates can be inflated by privacy features in some email apps, so compare trends rather than exact numbers. The sample is a growing weekly newsletter; overwrite it with your own."])
wb.save(OUT / "Newsletter-Growth-Tracker.xlsx")
