"""Round 44 spreadsheet products into products/. Run: python3 make_batch39.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(44); import math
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
# 1. New Year's resolutions tracker
C = "D9480F"; title, header = kit(C); wb = Workbook(); gl = wb.active; gl.title = "Resolutions"
title(gl, "My resolutions", "Up to 15 resolutions. Score each one from 0 to 10 at the end of every month.")
MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
header(gl, ["Resolution", "Area", "Why it matters", "How I'll measure it"] + MN + ["Average", "Latest", "Trend", "Status"], [26, 12, 24, 22] + [5] * 12 + [8, 7, 8, 12])
RS = [("Run 3 times a week", "Health", "More energy", "Runs per week", [6, 7, 7, 8, 5, 7, 8, 9, 8, 7, 8, 9]), ("Read 24 books", "Learning", "Less screen time", "Books finished", [5, 6, 6, 7, 7, 8, 8, 7, 8, 8, 9, 9]),
      ("Save 10% of income", "Money", "House deposit", "% saved each month", [8, 8, 9, 7, 9, 9, 6, 8, 9, 9, 10, 9]), ("Learn Spanish", "Learning", "Trip in summer", "Lessons done", [7, 6, 5, 4, 4, 3, 5, 4, 3, 3, 2, 2]),
      ("Call family weekly", "Relationships", "Stay close", "Calls per month", [9, 8, 9, 9, 8, 9, 10, 9, 9, 8, 9, 10]), ("No phone in bed", "Wellbeing", "Better sleep", "Nights without phone", [4, 5, 6, 6, 7, 6, 7, 8, 7, 8, 8, 8]),
      ("Cook at home 5 nights", "Health", "Save money, eat better", "Home-cooked dinners", [7, 7, 8, 6, 7, 7, 5, 6, 7, 8, 8, 7])]
LIVE = 11 if today.month == 12 else today.month - 2
for i, (n, a, w, m_, sc) in enumerate(RS):
    r_ = 4 + i
    for c_, x in zip("ABCD", [n, a, w, m_]): gl[f"{c_}{r_}"] = x
    for j in range(LIVE + 1): gl[f"{L(5 + j)}{r_}"] = sc[j]
for r_ in range(4, 19):
    for x in "ABCD": gl[f"{x}{r_}"].fill = BLUE
    for j in range(12): gl[f"{L(5 + j)}{r_}"].fill = BLUE
    gl[f"Q{r_}"] = f'=IF(COUNT(E{r_}:P{r_})=0,"",AVERAGE(E{r_}:P{r_}))'; gl[f"Q{r_}"].number_format = "0.0"
    gl[f"R{r_}"] = f'=IF(COUNT(E{r_}:P{r_})=0,"",LOOKUP(2,1/(E{r_}:P{r_}<>""),E{r_}:P{r_}))'
    gl[f"S{r_}"] = f'=IF(COUNT(E{r_}:P{r_})<4,"",IF(R{r_}-Q{r_}>=0.5,"Up",IF(Q{r_}-R{r_}>=0.5,"Down","Steady")))'
    gl[f"T{r_}"] = f'=IF(A{r_}="","",IF(R{r_}="","Not started",IF(R{r_}>=8,"On track",IF(R{r_}>=5,"Needs work","Off track"))))'
dv(gl, '"Health,Money,Learning,Career,Relationships,Wellbeing,Home,Fun,Other"', "B4:B18")
v = DataValidation(type="whole", operator="between", formula1="0", formula2="10", allow_blank=True); gl.add_data_validation(v); v.add("E4:P18")
gl.conditional_formatting.add("E4:P18", ColorScaleRule(start_type="num", start_value=0, start_color="FFC9C9", mid_type="num", mid_value=5, mid_color="FFF3BF", end_type="num", end_value=10, end_color="B2F2BB"))
for t, col in [("On track", "D3F9D8"), ("Needs work", "FFF3BF"), ("Off track", "FFC9C9")]: gl.conditional_formatting.add("T4:T18", CellIsRule(operator="equal", formula=[f'"{t}"'], fill=PatternFill("solid", fgColor=col)))
gl.freeze_panes = "B4"
ms = wb.create_sheet("Milestones"); title(ms, "Milestones", "Break each resolution into small steps and tick them off.")
header(ms, ["Resolution", "Milestone", "Target date", "Done?", "Date done", "Notes"], [26, 30, 12, 8, 12, 22])
MSL = [("Run 3 times a week", "Run 5 km without stopping", 60, "Yes"), ("Run 3 times a week", "Sign up for a 10 km race", 150, "Yes"), ("Run 3 times a week", "Finish the 10 km race", 240, "Yes"), ("Read 24 books", "12 books by June", 180, "Yes"), ("Read 24 books", "24 books by December", 360, ""),
       ("Save 10% of income", "Open a savings account", 15, "Yes"), ("Save 10% of income", "Reach 5,000 saved", 300, "Yes"), ("Learn Spanish", "Finish beginner course", 120, "Yes"), ("Learn Spanish", "Hold a 5-minute conversation", 200, ""), ("No phone in bed", "Buy an alarm clock", 10, "Yes")]
y0 = dt.date(today.year, 1, 1)
for i, (rs, mi, d_, dn) in enumerate(MSL):
    r_ = 4 + i; ms[f"A{r_}"] = rs; ms[f"B{r_}"] = mi; ms[f"C{r_}"] = y0 + dt.timedelta(days=d_); ms[f"D{r_}"] = dn
    if dn: ms[f"E{r_}"] = y0 + dt.timedelta(days=d_ - random.randint(0, 10))
for r_ in range(4, 104):
    for x in "ABCDEF": ms[f"{x}{r_}"].fill = BLUE
    for x in "CE": ms[f"{x}{r_}"].number_format = "dd mmm yyyy"
dv(ms, "=Resolutions!$A$4:$A$18", "A4:A103"); dv(ms, '"Yes"', "D4:D103")
ms.conditional_formatting.add("A4:F103", FR(formula=['AND($D4<>"Yes",$C4<>"",$C4<TODAY())'], fill=PatternFill("solid", fgColor="FFE3E3")))
db = wb.create_sheet("Dashboard", 0); title(db, "Resolutions Dashboard", "How your year is going, month by month."); year_cell(db)
kpis(db, [("Resolutions", "=COUNTA(Resolutions!A4:A18)", "0"), ("On track", '=COUNTIF(Resolutions!T4:T18,"On track")', "0"), ("Needs work", '=COUNTIF(Resolutions!T4:T18,"Needs work")', "0"), ("Off track", '=COUNTIF(Resolutions!T4:T18,"Off track")', "0"),
          ("Average score this year", "=IFERROR(AVERAGE(Resolutions!E4:P18),\"\")", "0.0"), ("Best resolution", '=IFERROR(INDEX(Resolutions!A4:A18,MATCH(MAX(Resolutions!Q4:Q18),Resolutions!Q4:Q18,0)),"")', "@"),
          ("Needs most attention", '=IFERROR(INDEX(Resolutions!A4:A18,MATCH(MIN(Resolutions!R4:R18),Resolutions!R4:R18,0)),"")', "@"), ("Milestones done", '=COUNTIF(Milestones!D4:D103,"Yes")&" of "&COUNTA(Milestones!B4:B103)', "@"),
          ("Milestones overdue", '=COUNTIFS(Milestones!C4:C103,"<"&TODAY(),Milestones!D4:D103,"<>Yes",Milestones!B4:B103,"<>")', "0")], start=4, wa=26, wb_=26)
header(db, ["Month", "Average score"], [26, 14], row=15, freeze=False)
for j, m_ in enumerate(MN):
    r_ = 16 + j; db[f"A{r_}"] = m_; db[f"B{r_}"] = f'=IF(COUNT(Resolutions!{L(5 + j)}4:{L(5 + j)}18)=0,NA(),AVERAGE(Resolutions!{L(5 + j)}4:{L(5 + j)}18))'; db[f"B{r_}"].number_format = "0.0"
db.conditional_formatting.add("B16:B27", FR(formula=["ISNA(B16)"], font=Font(color="FFFFFF")))
lc = LineChart(); lc.title = "Average score by month"; lc.height = 7.5; lc.width = 16; lc.legend = None
lc.add_data(Reference(db, min_col=2, min_row=15, max_row=27), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=16, max_row=27)); db.add_chart(lc, "D4")
bc = BarChart(); bc.title = "Average score per resolution"; bc.type = "bar"; bc.height = 7.5; bc.width = 16; bc.legend = None
bc.add_data(Reference(gl, min_col=17, min_row=3, max_row=10), titles_from_data=True); bc.set_categories(Reference(gl, min_col=1, min_row=4, max_row=10)); db.add_chart(bc, "D20")
howto(wb, C, ["1. Resolutions: write up to 15 resolutions with the area of life, why it matters to you and how you'll measure it. Fewer, specific resolutions work best.",
              "2. At the end of each month, give every resolution a score from 0 (didn't happen) to 10 (nailed it). The cells turn red, yellow or green.",
              "3. Average, latest score, trend (up, down or steady) and a status (On track, Needs work, Off track) fill in.",
              "4. Milestones: break big resolutions into steps with target dates. Mark Done with Yes; late steps turn pink.",
              "5. Dashboard: how many resolutions are on track, your average score, best resolution, the one needing most attention, milestones done and overdue, plus monthly and per-resolution charts.",
              "6. The sample is a made-up year of resolutions; clear the scores and write your own to start."])
wb.save(OUT / "New-Year-Resolutions-Tracker.xlsx")

# 2. Alcohol & drinks tracker
C = "862E9C"; title, header = kit(C); wb = Workbook(); dk = wb.active; dk.title = "Drinks list"
title(dk, "Drinks list", "Your usual drinks with their size, strength and price. Units fill in (1 unit = 10 ml or 8 g of pure alcohol).")
header(dk, ["Drink", "Size (ml)", "ABV %", "Units", "Price"], [24, 9, 7, 7, 9])
DR = [("Pint of beer 4%", 568, 4.0, 6.5), ("Pint of strong lager 5.2%", 568, 5.2, 7.0), ("Bottle of beer 330 ml", 330, 5.0, 4.5), ("Glass of wine 175 ml", 175, 12.5, 7.5), ("Large wine 250 ml", 250, 12.5, 10.0),
      ("Single spirit 25 ml", 25, 40, 4.0), ("Double spirit 50 ml", 50, 40, 7.0), ("Cocktail", 200, 12, 12.0), ("Cider pint", 568, 4.5, 6.0), ("Alcohol-free beer", 330, 0, 3.5)]
for i, (n, s_, a, p) in enumerate(DR):
    for c_, x in zip("ABCE", [n, s_, a, p]): dk[f"{c_}{4 + i}"] = x
for r_ in range(4, 44):
    for x in "ABCE": dk[f"{x}{r_}"].fill = BLUE
    dk[f"D{r_}"] = f'=IF(OR(B{r_}="",C{r_}=""),"",ROUND(B{r_}*C{r_}/1000,1))'; dk[f"D{r_}"].number_format = "0.0"; dk[f"E{r_}"].number_format = M
lg = wb.create_sheet("Log"); title(lg, "Drinks log", "One row per drink (or several of the same). Units and cost fill in.")
header(lg, ["Date", "Day", "Drink", "How many", "Units", "Cost", "Where / with whom", "Week starting"], [11, 7, 24, 8, 7, 9, 20, 11])
rows = []
for d in range(60, -1, -1):
    dd = today - dt.timedelta(days=d); wkend = dd.weekday() >= 4
    if random.random() < (0.65 if wkend else 0.2):
        for _ in range(random.choice([1, 1, 2] if wkend else [1])):
            rows.append((dd, random.choice([x[0] for x in DR[:9]]), random.choice([1, 1, 2, 2, 3]) if wkend else 1))
for i, (dd, n, k) in enumerate(rows):
    lg[f"A{4 + i}"] = dd; lg[f"C{4 + i}"] = n; lg[f"D{4 + i}"] = k
N = 2000; LA = f"Log!$A$4:$A${N + 3}"; LE = f"Log!$E$4:$E${N + 3}"; LF_ = f"Log!$F$4:$F${N + 3}"
for r_ in range(4, N + 4):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"; lg[f"H{r_}"].number_format = "dd mmm"
    for x in "ACDG": lg[f"{x}{r_}"].fill = BLUE
    lg[f"B{r_}"] = f'=IF(A{r_}="","",{wkday(f"A{r_}")})'
    lg[f"E{r_}"] = f'=IF(OR(C{r_}="",D{r_}=""),"",IFERROR(VLOOKUP(C{r_},\'Drinks list\'!$A$4:$E$43,4,FALSE)*D{r_},""))'; lg[f"E{r_}"].number_format = "0.0"
    lg[f"F{r_}"] = f'=IF(OR(C{r_}="",D{r_}=""),"",IFERROR(VLOOKUP(C{r_},\'Drinks list\'!$A$4:$E$43,5,FALSE)*D{r_},""))'; lg[f"F{r_}"].number_format = M
    lg[f"H{r_}"] = f'=IF(A{r_}="","",A{r_}-WEEKDAY(A{r_},2)+1)'
dv(lg, "='Drinks list'!$A$4:$A$43", f"C4:C{N + 3}")
st = wb.create_sheet("Settings"); title(st, "Settings", "Your weekly limit and goals. Many health services suggest no more than 14 units a week, spread over 3 or more days.")
inputs(st, [("Weekly unit limit", 14, "0"), ("Goal: alcohol-free days per week", 4, "0"), ("Challenge start date (e.g. Dry January)", dt.date(today.year + (1 if today.month == 12 else 0), 1, 1), "dd mmm yyyy"), ("Usual spend per week before the challenge", 40, M)], start=4); st.column_dimensions["A"].width = 44
dy = wb.create_sheet("Days"); title(dy, "Last 8 weeks", "Units each day, alcohol-free days and streaks.")
header(dy, ["Date", "Day", "Units", "Alcohol-free?", "AF streak"], [12, 7, 8, 11, 9])
for i in range(56):
    r_ = 4 + i; dy[f"A{r_}"] = f"=TODAY()-{55 - i}"; dy[f"A{r_}"].number_format = "dd mmm"; dy[f"B{r_}"] = f"={wkday(f'A{r_}')}"
    dy[f"C{r_}"] = f"=SUMIFS({LE},{LA},A{r_})"; dy[f"C{r_}"].number_format = "0.0"; dy[f"D{r_}"] = f'=IF(C{r_}=0,"Yes","")'
    dy[f"E{r_}"] = f'=IF(C{r_}=0,{"1" if i == 0 else f"E{r_ - 1}+1"},0)'
dy.conditional_formatting.add("D4:D59", CellIsRule(operator="equal", formula=['"Yes"'], fill=PatternFill("solid", fgColor="D3F9D8")))
wk = wb.create_sheet("Weeks"); title(wk, "Weekly totals", "Units, cost and alcohol-free days for the last 8 weeks.")
header(wk, ["Week starting", "Units", "Over limit?", "Cost", "AF days"], [13, 8, 10, 10, 8])
for i in range(8):
    r_ = 4 + i; wk[f"A{r_}"] = f"=TODAY()-WEEKDAY(TODAY(),2)+1-{7 * (7 - i)}"; wk[f"A{r_}"].number_format = "dd mmm"
    wk[f"B{r_}"] = f'=SUMIFS({LE},Log!$H$4:$H${N + 3},A{r_})'; wk[f"B{r_}"].number_format = "0.0"; wk[f"C{r_}"] = f'=IF(B{r_}>Settings!$B$4,"Over","")'
    wk[f"D{r_}"] = f'=SUMIFS({LF_},Log!$H$4:$H${N + 3},A{r_})'; wk[f"D{r_}"].number_format = M
    wk[f"E{r_}"] = f'=COUNTIFS(Days!$A$4:$A$59,">="&A{r_},Days!$A$4:$A$59,"<"&A{r_}+7,Days!$D$4:$D$59,"Yes")'
wk.conditional_formatting.add("C4:C11", CellIsRule(operator="equal", formula=['"Over"'], fill=PatternFill("solid", fgColor="FFC9C9")))
db = wb.create_sheet("Dashboard", 0); title(db, "Drinks Dashboard", "Units, alcohol-free days, money and your challenge. A personal log, not medical advice.")
kpis(db, [("Units this week", "=Weeks!B11", "0.0"), ("Weekly limit", "=Settings!B4", "0"), ("Alcohol-free days this week", "=Weeks!E11", "0"), ("Average units per week (8 weeks)", "=AVERAGE(Weeks!B4:B11)", "0.0"),
          ("Weeks over the limit (of 8)", '=COUNTIF(Weeks!C4:C11,"Over")', "0"), ("Current alcohol-free streak", "=Days!E59", "0"), ("Longest AF streak (8 weeks)", "=MAX(Days!E4:E59)", "0"),
          ("Spent in the last 30 days", f'=SUMIFS({LF_},{LA},">"&TODAY()-30)', M), ("Challenge: days since start", '=IF(TODAY()>=Settings!B6,TODAY()-Settings!B6+1,"Starts in "&(Settings!B6-TODAY())&" days")', "@"),
          ("Challenge: units since start", f'=IF(TODAY()>=Settings!B6,SUMIFS({LE},{LA},">="&Settings!B6),"")', "0.0"), ("Challenge: money saved", f'=IF(TODAY()>=Settings!B6,Settings!B7*(TODAY()-Settings!B6+1)/7-SUMIFS({LF_},{LA},">="&Settings!B6),"")', M)], start=4, wa=32, wb_=18)
db.conditional_formatting.add("B4", FR(formula=["B4>B5"], fill=PatternFill("solid", fgColor="FFC9C9")))
bc = BarChart(); bc.title = "Units per week"; bc.height = 7.5; bc.width = 15; bc.legend = None
bc.add_data(Reference(wk, min_col=2, min_row=3, max_row=11), titles_from_data=True); bc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=11)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Drinks list: your usual drinks with size in ml, strength (ABV %) and price. Units fill in. Add your own favourites.",
              "2. Log: add a row whenever you drink, with the date, the drink and how many. Units and cost fill in. Log alcohol-free days by simply not adding anything.",
              "3. Settings: set your weekly unit limit, a goal for alcohol-free days and the start date of a challenge like Dry January or Sober October, plus what you used to spend in a week.",
              "4. Days and Weeks: units each day and week, alcohol-free days, streaks and weeks over your limit.",
              "5. Dashboard: units this week against your limit, alcohol-free days, averages, streaks, spending and your challenge: days in, units since the start and money saved.",
              "6. This is a personal log, not medical advice. If you're worried about your drinking, talk to a doctor or a support service. The sample log is made up; delete it to start."])
wb.save(OUT / "Alcohol-Units-Dry-January-Tracker.xlsx")

# 3. Gym workout log
C = "C92A2A"; title, header = kit(C); wb = Workbook(); lg = wb.active; lg.title = "Workout log"
title(lg, "Workout log", "One row per exercise per session. Volume and estimated 1-rep max fill in.")
header(lg, ["Date", "Workout", "Exercise", "Sets", "Reps", "Weight (kg)", "Volume (kg)", "Est. 1RM (kg)", "RPE (1-10)", "PR?", "Notes"], [11, 12, 20, 6, 6, 9, 10, 10, 8, 6, 20])
EX = [("Squat", "Legs", 60), ("Bench press", "Chest", 45), ("Deadlift", "Back", 80), ("Overhead press", "Shoulders", 30), ("Barbell row", "Back", 45), ("Pull-up", "Back", 0), ("Lunge", "Legs", 20), ("Bicep curl", "Arms", 12), ("Plank (sec)", "Core", 0)]
PLAN = {"Push": ["Bench press", "Overhead press"], "Pull": ["Deadlift", "Barbell row", "Pull-up", "Bicep curl"], "Legs": ["Squat", "Lunge", "Plank (sec)"]}
rows = []; base = {e: w for e, _, w in EX}; d = today - dt.timedelta(days=84); cyc = ["Push", "Pull", "Legs"]; k = 0
while d <= today:
    if d.weekday() in (0, 2, 4, 5):
        wo = cyc[k % 3]; k += 1
        for e in PLAN[wo]:
            wgt = round(base[e] * (1 + 0.018 * (k // 3)) / 2.5) * 2.5 if base[e] else 0; rp = random.choice([5, 6, 8, 8, 10]) if base[e] else random.choice([6, 8, 10])
            rows.append((d, wo, e, random.choice([3, 3, 4]), rp if e != "Plank (sec)" else 45 + k, wgt if base[e] else None, random.randint(6, 9)))
    d += dt.timedelta(days=1)
for i, row in enumerate(rows):
    for c_, x in zip("ABCDEFI", row): lg[f"{c_}{4 + i}"] = x
N = 3000; LC = f"'Workout log'!$C$4:$C${N + 3}"; LA = f"'Workout log'!$A$4:$A${N + 3}"; LH = f"'Workout log'!$H$4:$H${N + 3}"; LG = f"'Workout log'!$G$4:$G${N + 3}"
for r_ in range(4, N + 4):
    lg[f"A{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFIK": lg[f"{x}{r_}"].fill = BLUE
    lg[f"G{r_}"] = f'=IF(OR(D{r_}="",E{r_}="",F{r_}=""),"",D{r_}*E{r_}*F{r_})'; lg[f"G{r_}"].number_format = "#,##0"
    lg[f"H{r_}"] = f'=IF(OR(F{r_}="",N(E{r_})=0,N(F{r_})=0,E{r_}>12),"",ROUND(F{r_}*(1+E{r_}/30),1))'; lg[f"H{r_}"].number_format = "0.0"
    lg[f"J{r_}"] = f'=IF(H{r_}="","",IF(COUNTIFS($C$4:C{r_},C{r_},$H$4:H{r_},">="&H{r_})=1,"PR",""))'
lg.conditional_formatting.add(f"J4:J{N + 3}", CellIsRule(operator="equal", formula=['"PR"'], fill=PatternFill("solid", fgColor="FFD43B")))
ex = wb.create_sheet("Exercises"); title(ex, "Exercises", "Your exercise list with personal bests and progress.")
header(ex, ["Exercise", "Muscle group", "Sessions", "Best weight (kg)", "Best est. 1RM", "First est. 1RM", "Progress", "Last done", "Total volume"], [20, 12, 9, 10, 10, 10, 9, 11, 11])
for i, (e, g, _) in enumerate(EX):
    ex[f"A{4 + i}"] = e; ex[f"B{4 + i}"] = g
for r_ in range(4, 44):
    for x in "AB": ex[f"{x}{r_}"].fill = BLUE
    ex[f"C{r_}"] = f'=IF(A{r_}="","",COUNTIF({LC},A{r_}))'
    ex[f"D{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MAXIFS(\'Workout log\'!$F$4:$F${N + 3},{LC},A{r_})),""))'
    ex[f"E{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MAXIFS({LH},{LC},A{r_})),""))'
    ex[f"F{r_}"] = f'=IF(A{r_}="","",IFERROR(INDEX({LH},MATCH(1,INDEX(({LC}=A{r_})*({LH}<>""),0),0)),""))'
    ex[f"G{r_}"] = f'=IF(OR(E{r_}="",F{r_}="",N(F{r_})=0),"",E{r_}/F{r_}-1)'; ex[f"G{r_}"].number_format = "0%"
    ex[f"H{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MAXIFS({LA},{LC},A{r_})),""))'; ex[f"H{r_}"].number_format = "dd mmm yyyy"
    ex[f"I{r_}"] = f'=IF(A{r_}="","",SUMIFS({LG},{LC},A{r_}))'; ex[f"I{r_}"].number_format = "#,##0"
    for x in "DEF": ex[f"{x}{r_}"].number_format = "0.0"
ex.conditional_formatting.add("G4:G43", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=0.5, color="FF8787"))
dv(lg, "=Exercises!$A$4:$A$43", f"C4:C{N + 3}"); dv(lg, '"Push,Pull,Legs,Upper,Lower,Full body,Cardio,Other"', f"B4:B{N + 3}"); dv(ex, '"Chest,Back,Legs,Shoulders,Arms,Core,Full body,Cardio"', "B4:B43")
wk = wb.create_sheet("Weeks"); title(wk, "Last 12 weeks", "Sessions and total volume per week.")
header(wk, ["Week starting", "Sessions", "Volume (kg)", "PRs"], [13, 9, 12, 7])
for i in range(12):
    r_ = 4 + i; wk[f"A{r_}"] = f"=TODAY()-WEEKDAY(TODAY(),2)+1-{7 * (11 - i)}"; wk[f"A{r_}"].number_format = "dd mmm"
    wk[f"C{r_}"] = f'=SUMIFS({LG},{LA},">="&A{r_},{LA},"<"&A{r_}+7)'; wk[f"C{r_}"].number_format = "#,##0"
    wk[f"D{r_}"] = f'=COUNTIFS({LA},">="&A{r_},{LA},"<"&A{r_}+7,\'Workout log\'!$J$4:$J${N + 3},"PR")'
dd = wb.create_sheet("Days"); title(dd, "Training days", "Helper: one row per day for counting sessions.")
header(dd, ["Date", "Trained?"], [12, 9])
for i in range(84):
    r_ = 4 + i; dd[f"A{r_}"] = f"=TODAY()-{83 - i}"; dd[f"A{r_}"].number_format = "dd mmm"; dd[f"B{r_}"] = f'=IF(COUNTIF({LA},A{r_})>0,1,0)'
for i in range(12):
    r_ = 4 + i; wk[f"B{r_}"] = f'=SUMIFS(Days!$B$4:$B$87,Days!$A$4:$A$87,">="&A{r_},Days!$A$4:$A$87,"<"&A{r_}+7)'
db = wb.create_sheet("Dashboard", 0); title(db, "Gym Dashboard", "Sessions, volume, personal records and progress.")
kpis(db, [("Sessions this week", "=Weeks!B15", "0"), ("Sessions in the last 4 weeks", "=SUM(Weeks!B12:B15)", "0"), ("Volume this week (kg)", "=Weeks!C15", "#,##0"), ("Volume last week (kg)", "=Weeks!C14", "#,##0"),
          ("PRs in the last 4 weeks", "=SUM(Weeks!D12:D15)", "0"), ("Days since last workout", f"=IFERROR(TODAY()-MAX({LA}),\"\")", "0"), ("Biggest improvement", '=IFERROR(INDEX(Exercises!A4:A43,MATCH(MAX(Exercises!G4:G43),Exercises!G4:G43,0)),"")', "@"),
          ("Best squat 1RM (est.)", '=IFERROR(VLOOKUP("Squat",Exercises!A4:E43,5,FALSE),"")', "0.0"), ("Best bench 1RM (est.)", '=IFERROR(VLOOKUP("Bench press",Exercises!A4:E43,5,FALSE),"")', "0.0"), ("Best deadlift 1RM (est.)", '=IFERROR(VLOOKUP("Deadlift",Exercises!A4:E43,5,FALSE),"")', "0.0")], start=4, wa=30, wb_=16)
bc = BarChart(); bc.title = "Volume per week (kg)"; bc.height = 7.5; bc.width = 16; bc.legend = None
bc.add_data(Reference(wk, min_col=3, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=15)); db.add_chart(bc, "D4")
b2 = BarChart(); b2.title = "Progress per exercise (est. 1RM)"; b2.type = "bar"; b2.height = 7.5; b2.width = 16; b2.legend = None
b2.add_data(Reference(ex, min_col=7, min_row=3, max_row=11), titles_from_data=True); b2.set_categories(Reference(ex, min_col=1, min_row=4, max_row=11)); db.add_chart(b2, "D20")
howto(wb, C, ["1. Exercises: list the exercises you do with the muscle group. Common lifts are filled in.",
              "2. Workout log: for each exercise in a session add the date, workout name, sets, reps, weight and how hard it felt (RPE 1-10). Volume (sets × reps × weight) and an estimated 1-rep max fill in.",
              "3. A gold PR appears whenever you beat your best estimated 1-rep max for that exercise.",
              "4. Exercises tab: sessions, best weight, best and first estimated 1RM, % progress, when you last did it and total volume.",
              "5. Dashboard: sessions this week and in the last 4 weeks, weekly volume, recent PRs, days since your last workout, your biggest improvement, estimated 1RMs for the big three and charts.",
              "6. The 1RM estimate uses the Epley formula and is only shown for sets of 12 reps or fewer. The sample is 12 weeks of a push/pull/legs plan; delete it to start."])
wb.save(OUT / "Strength-Training-Progress-Tracker.xlsx")

# 4. Lent & borrowed items tracker
C = "0C8599"; title, header = kit(C); wb = Workbook(); it = wb.active; it.title = "Items"
title(it, "Lent and borrowed", "Everything you've lent out or borrowed: who has it, since when and when it's due back.")
header(it, ["Item", "Category", "Lent or borrowed", "Person", "Date out", "Due back", "Value", "Returned on", "Days out", "Status", "Condition / notes"], [24, 11, 12, 14, 11, 11, 9, 11, 8, 11, 24])
IT = [("Cordless drill", "Tools", "Lent", "Mark (neighbour)", -95, -60, 90, -58, "Fine"), ("The Hobbit (book)", "Books", "Lent", "Sophie", -120, -60, 12, None, "Hardback"), ("Camping tent", "Outdoor", "Lent", "Jonas", -40, -20, 180, -18, "Returned dry"),
      ("Ladder", "Tools", "Borrowed", "Dad", -30, 10, 70, None, "Give back after painting"), ("Board game: Catan", "Games", "Lent", "Priya", -25, -5, 45, None, ""), ("Baking tins", "Kitchen", "Borrowed", "Anna", -12, 3, 20, None, "Wash first"),
      ("Projector", "Electronics", "Lent", "Office party", -8, 7, 250, None, "With remote and cable"), ("Kids' bike", "Outdoor", "Lent", "Lucas", -60, -30, 60, -31, ""), ("Suitcase", "Travel", "Borrowed", "Sophie", -3, 20, 80, None, ""), ("Pasta maker", "Kitchen", "Lent", "Mum", -200, -170, 40, None, "No rush")]
for i, (n, c_, lb, pe, o_, d_, v_, r_, nt) in enumerate(IT):
    r = 4 + i
    for col, x in zip("ABCDEFGK", [n, c_, lb, pe, today + dt.timedelta(days=o_), today + dt.timedelta(days=d_), v_, nt]): it[f"{col}{r}"] = x
    if r_ is not None: it[f"H{r}"] = today + dt.timedelta(days=r_)
for r in range(4, 204):
    for x in "ABCDEFGHK": it[f"{x}{r}"].fill = BLUE
    for x in "EFH": it[f"{x}{r}"].number_format = "dd mmm yyyy"
    it[f"G{r}"].number_format = M
    it[f"I{r}"] = f'=IF(E{r}="","",IF(H{r}="",TODAY(),H{r})-E{r})'
    it[f"J{r}"] = f'=IF(A{r}="","",IF(H{r}<>"","Returned",IF(F{r}="","Out",IF(F{r}<TODAY(),"Overdue",IF(F{r}-TODAY()<=7,"Due soon","Out")))))'
for t, col in [("Overdue", "FFC9C9"), ("Due soon", "FFE066"), ("Returned", "D3F9D8")]: it.conditional_formatting.add("J4:J203", CellIsRule(operator="equal", formula=[f'"{t}"'], fill=PatternFill("solid", fgColor=col)))
dv(it, '"Lent,Borrowed"', "C4:C203"); dv(it, '"Books,Tools,Games,Kitchen,Outdoor,Electronics,Travel,Clothes,Baby & kids,Money,Other"', "B4:B203")
pp = wb.create_sheet("People"); title(pp, "People", "Who has your things, and whose things you have.")
header(pp, ["Person", "Items they have", "Items I have of theirs", "Overdue", "Value with them"], [18, 14, 18, 9, 14])
for i, n in enumerate(sorted({x[3] for x in IT})): pp[f"A{4 + i}"] = n
for r in range(4, 44):
    pp[f"A{r}"].fill = BLUE
    pp[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS(Items!$D$4:$D$203,A{r},Items!$C$4:$C$203,"Lent",Items!$H$4:$H$203,""))'
    pp[f"C{r}"] = f'=IF(A{r}="","",COUNTIFS(Items!$D$4:$D$203,A{r},Items!$C$4:$C$203,"Borrowed",Items!$H$4:$H$203,""))'
    pp[f"D{r}"] = f'=IF(A{r}="","",COUNTIFS(Items!$D$4:$D$203,A{r},Items!$J$4:$J$203,"Overdue"))'
    pp[f"E{r}"] = f'=IF(A{r}="","",SUMIFS(Items!$G$4:$G$203,Items!$D$4:$D$203,A{r},Items!$C$4:$C$203,"Lent",Items!$H$4:$H$203,""))'; pp[f"E{r}"].number_format = M
dv(it, "=People!$A$4:$A$43", "D4:D203")
db = wb.create_sheet("Dashboard", 0); title(db, "Lent & Borrowed Dashboard", "What's out, what's overdue and what you need to give back.")
kpis(db, [("My things lent out now", '=COUNTIFS(Items!C4:C203,"Lent",Items!H4:H203,"",Items!A4:A203,"<>")', "0"), ("Value of things lent out", '=SUMIFS(Items!G4:G203,Items!C4:C203,"Lent",Items!H4:H203,"")', M), ("Overdue to come back to me", '=COUNTIFS(Items!C4:C203,"Lent",Items!J4:J203,"Overdue")', "0"),
          ("Things I've borrowed", '=COUNTIFS(Items!C4:C203,"Borrowed",Items!H4:H203,"",Items!A4:A203,"<>")', "0"), ("I need to give back soon", '=COUNTIFS(Items!C4:C203,"Borrowed",Items!J4:J203,"Due soon")+COUNTIFS(Items!C4:C203,"Borrowed",Items!J4:J203,"Overdue")', "0"),
          ("Out the longest", '=IFERROR(INDEX(Items!A4:A203,MATCH(_xlfn.MAXIFS(Items!I4:I203,Items!H4:H203,"",Items!C4:C203,"Lent"),Items!I4:I203,0))&" ("&_xlfn.MAXIFS(Items!I4:I203,Items!H4:H203,"",Items!C4:C203,"Lent")&" days)","")', "@"),
          ("Next due back", '=IFERROR(INDEX(Items!A4:A203,MATCH(_xlfn.MINIFS(Items!F4:F203,Items!F4:F203,">="&TODAY(),Items!H4:H203,""),Items!F4:F203,0))&" on "&TEXT(_xlfn.MINIFS(Items!F4:F203,Items!F4:F203,">="&TODAY(),Items!H4:H203,""),"dd mmm"),"")', "@"),
          ("Returned so far", '=COUNTIF(Items!J4:J203,"Returned")', "0")], start=4, wa=30, wb_=26)
header(db, ["Category", "Out now"], [30, 10], row=14, freeze=False)
for i, c_ in enumerate(["Books", "Tools", "Games", "Kitchen", "Outdoor", "Electronics", "Travel"]):
    r = 15 + i; db[f"A{r}"] = c_; db[f"B{r}"] = f'=COUNTIFS(Items!$B$4:$B$203,A{r},Items!$H$4:$H$203,"",Items!$A$4:$A$203,"<>")'
bc = BarChart(); bc.title = "Items out by category"; bc.height = 7.5; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=14, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=15, max_row=21)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Items: add a row whenever you lend something out or borrow something, with the category, Lent or Borrowed, the person, the date and when it should come back. Add a value if you like.",
              "2. When it comes back, type the date in Returned on. Status shows Out, Due soon (within 7 days, yellow), Overdue (red) or Returned (green), and Days out counts up.",
              "3. People: everyone you lend to or borrow from, with how many of your things they have, how many of theirs you have, what's overdue and the value with them.",
              "4. Dashboard: things lent out and their value, what's overdue, what you've borrowed and need to give back, the item out the longest, the next one due back, and a chart by category.",
              "5. Use it for books, tools, games, baby gear, camping kit, or even small money loans between friends.",
              "6. The sample items are made up; delete them to start."])
wb.save(OUT / "Lent-Borrowed-Items-Tracker.xlsx")

# 5. Renter's rent & deposit tracker
C = "5C940D"; title, header = kit(C); wb = Workbook(); ls = wb.active; ls.title = "Tenancy"
title(ls, "My tenancy", "The key details of your rental, all in one place.")
inputs(ls, [("Address", "Flat 2, 14 Garden Road", None), ("Landlord / agent", "Northside Lettings", None), ("Landlord contact", "lettings@example.com", None), ("Monthly rent", 1450, M), ("Rent due day of month", 1, "0"),
            ("Tenancy start", dt.date(today.year - 1, 3, 1), "dd mmm yyyy"), ("Tenancy end / renewal date", dt.date(today.year + 1, 8, 31), "dd mmm yyyy"), ("Notice period (days)", 60, "0"), ("Deposit paid", 2900, M), ("Deposit protection scheme / reference", "DPS-123456", None),
            ("Days until tenancy ends", "=B10-TODAY()", "0"), ("Last day to give notice", "=B10-B11", "dd mmm yyyy")], start=4); ls.column_dimensions["A"].width = 36; ls.column_dimensions["B"].width = 26
for r_ in (14, 15): ls[f"B{r_}"].fill = SOFT
ls.conditional_formatting.add("B14", CellIsRule(operator="lessThan", formula=["90"], fill=PatternFill("solid", fgColor="FFE066")))
py = wb.create_sheet("Rent payments"); title(py, "Rent payments", "One row per month. Type what you paid and when; late or short payments are flagged.")
header(py, ["Month", "Due date", "Rent due", "Amount paid", "Date paid", "Method", "Reference", "Difference", "Status", "Days late"], [10, 11, 10, 11, 11, 12, 14, 10, 10, 8])
m0 = dt.date(today.year - 1, 3, 1)
for i in range(36):
    r_ = 4 + i; md = dt.date(m0.year + (m0.month - 1 + i) // 12, (m0.month - 1 + i) % 12 + 1, 1)
    py[f"A{r_}"] = md; py[f"A{r_}"].number_format = "mmm yyyy"
    py[f"B{r_}"] = f"=DATE(YEAR(A{r_}),MONTH(A{r_}),MIN(Tenancy!$B$8,DAY(EOMONTH(A{r_},0))))"; py[f"B{r_}"].number_format = "dd mmm yyyy"
    py[f"C{r_}"] = f"=Tenancy!$B$7"; py[f"C{r_}"].number_format = M
    if md <= today:
        py[f"D{r_}"] = 1450 if i != 7 else 1400; py[f"E{r_}"] = md + dt.timedelta(days=(0 if i not in (4, 11) else 5)) - dt.timedelta(days=random.choice([1, 0, 2])); py[f"F{r_}"] = "Standing order"; py[f"G{r_}"] = f"RENT {md.strftime('%b').upper()}"
    for x in "DEFG": py[f"{x}{r_}"].fill = BLUE
    py[f"D{r_}"].number_format = M; py[f"E{r_}"].number_format = "dd mmm yyyy"; py[f"H{r_}"].number_format = M
    py[f"H{r_}"] = f'=IF(D{r_}="","",D{r_}-C{r_})'
    py[f"I{r_}"] = f'=IF(B{r_}>TODAY(),"",IF(D{r_}="","Not paid",IF(D{r_}<C{r_},"Short",IF(E{r_}>B{r_},"Late","Paid"))))'
    py[f"J{r_}"] = f'=IF(OR(E{r_}="",B{r_}=""),"",MAX(0,E{r_}-B{r_}))'
for t, col in [("Paid", "D3F9D8"), ("Late", "FFE066"), ("Short", "FFC9C9"), ("Not paid", "FFC9C9")]: py.conditional_formatting.add("I4:I39", CellIsRule(operator="equal", formula=[f'"{t}"'], fill=PatternFill("solid", fgColor=col)))
dv(py, '"Standing order,Bank transfer,Card,Cash,Other"', "F4:F39")
rp = wb.create_sheet("Repairs"); title(rp, "Repairs and requests", "Everything you've reported to the landlord, with dates, so you have a record.")
header(rp, ["Date reported", "Issue", "Room", "Urgency", "How reported", "Landlord response", "Date fixed", "Days to fix", "Status", "Photos / notes"], [12, 26, 11, 9, 12, 22, 11, 8, 11, 20])
RP = [(-200, "Dripping kitchen tap", "Kitchen", "Low", "Email", "Plumber booked", -185), (-120, "Boiler not heating water", "Bathroom", "High", "Phone + email", "Engineer came next day", -119), (-60, "Mould on bedroom wall", "Bedroom", "Medium", "Email", "Asked to ventilate; will inspect", None), (-15, "Broken window latch", "Living room", "Medium", "Email", "No reply yet", None)]
for i, (d_, iss, ro, u, how, resp, fx) in enumerate(RP):
    r_ = 4 + i
    for c_, x in zip("ABCDEF", [today + dt.timedelta(days=d_), iss, ro, u, how, resp]): rp[f"{c_}{r_}"] = x
    if fx: rp[f"G{r_}"] = today + dt.timedelta(days=fx)
for r_ in range(4, 104):
    for x in "ABCDEFGJ": rp[f"{x}{r_}"].fill = BLUE
    for x in "AG": rp[f"{x}{r_}"].number_format = "dd mmm yyyy"
    rp[f"H{r_}"] = f'=IF(A{r_}="","",IF(G{r_}="",TODAY()-A{r_},G{r_}-A{r_}))'
    rp[f"I{r_}"] = f'=IF(A{r_}="","",IF(G{r_}<>"","Fixed",IF(TODAY()-A{r_}>Settings!$B$4,"Chase up","Waiting")))'
rp.conditional_formatting.add("I4:I103", CellIsRule(operator="equal", formula=['"Chase up"'], fill=PatternFill("solid", fgColor="FFC9C9")))
rp.conditional_formatting.add("I4:I103", CellIsRule(operator="equal", formula=['"Fixed"'], fill=PatternFill("solid", fgColor="D3F9D8")))
dv(rp, '"Low,Medium,High,Emergency"', "D4:D103")
st = wb.create_sheet("Settings"); title(st, "Settings", "When an unfixed repair should be chased up.")
inputs(st, [("Chase up repairs after this many days", 14, "0")], start=4); st.column_dimensions["A"].width = 40
dp = wb.create_sheet("Deposit & move-out"); title(dp, "Deposit and move-out checklist", "Track what you might lose from your deposit and get ready to move out.")
header(dp, ["Item", "Done?", "Notes"], [40, 8, 30])
for i, t in enumerate(["Photos of every room on move-in day", "Inventory signed and saved", "Deposit protection certificate saved", "Give notice in writing (see Tenancy tab for the last day)", "Book final clean", "Repair any damage you caused", "Take meter readings and photos", "Return all keys and get a receipt", "Send forwarding address", "Ask for the deposit back in writing"]):
    dp[f"A{4 + i}"] = t; dp[f"B{4 + i}"].fill = BLUE; dp[f"C{4 + i}"].fill = BLUE
dp["B4"] = "Yes"; dp["B5"] = "Yes"; dp["B6"] = "Yes"
dv(dp, '"Yes"', "B4:B23")
db = wb.create_sheet("Dashboard", 0); title(db, "Renter's Dashboard", "Rent paid, repairs and key dates for your tenancy.")
kpis(db, [("Monthly rent", "=Tenancy!B7", M), ("Rent paid so far", "=SUM('Rent payments'!D4:D39)", M), ("Months paid", "=COUNTIF('Rent payments'!I4:I39,\"Paid\")+COUNTIF('Rent payments'!I4:I39,\"Late\")", "0"), ("Late payments", '=COUNTIF(\'Rent payments\'!I4:I39,"Late")', "0"),
          ("Owed (short or unpaid)", "=-SUMIFS('Rent payments'!H4:H39,'Rent payments'!H4:H39,\"<0\")+SUMIFS('Rent payments'!C4:C39,'Rent payments'!I4:I39,\"Not paid\")", M), ("Next rent due", '=IFERROR(TEXT(_xlfn.MINIFS(\'Rent payments\'!B4:B39,\'Rent payments\'!B4:B39,">="&TODAY()),"dd mmm yyyy"),"")', "@"),
          ("Open repairs", '=COUNTIF(Repairs!I4:I103,"Waiting")+COUNTIF(Repairs!I4:I103,"Chase up")', "0"), ("Repairs to chase up", '=COUNTIF(Repairs!I4:I103,"Chase up")', "0"), ("Average days to fix", '=IFERROR(AVERAGEIFS(Repairs!H4:H103,Repairs!I4:I103,"Fixed"),"")', "0"),
          ("Days until tenancy ends", "=Tenancy!B14", "0"), ("Last day to give notice", "=Tenancy!B15", "dd mmm yyyy"), ("Move-out checklist", '=COUNTIF(\'Deposit & move-out\'!B4:B23,"Yes")&" of "&COUNTA(\'Deposit & move-out\'!A4:A23)&" done"', "@")], start=4, wa=28, wb_=18)
db.conditional_formatting.add("B8", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B11", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Year", "Rent paid"], [28, 18], row=18, freeze=False)
for i in range(3):
    r_ = 19 + i; db[f"A{r_}"] = today.year - 1 + i; db[f"B{r_}"] = f"=SUMIFS('Rent payments'!$D$4:$D$39,'Rent payments'!$A$4:$A$39,\">=\"&DATE(A{r_},1,1),'Rent payments'!$A$4:$A$39,\"<\"&DATE(A{r_}+1,1,1))"; db[f"B{r_}"].number_format = M
bc = BarChart(); bc.title = "Rent paid per year"; bc.height = 7; bc.width = 13; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=18, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=19, max_row=21)); db.add_chart(bc, "D4")
howto(wb, C, ["1. Tenancy: fill in your address, landlord or agent, rent, the day it's due, start and end dates, notice period and deposit details. Days until the end and the last day to give notice work out (yellow under 90 days).",
              "2. Rent payments: the months and due dates are set up for three years from the first month. Type what you paid, the date and the method. Status shows Paid, Late, Short or Not paid.",
              "3. Repairs: log every problem you report with the date, urgency and how you reported it, and the date it was fixed. Unfixed repairs older than the days in Settings turn red: chase them up.",
              "4. Deposit & move-out: a checklist to protect your deposit, from move-in photos to getting the money back.",
              "5. Dashboard: rent paid, late payments, anything owed, next rent due, open repairs, average days to fix, key tenancy dates and your checklist progress.",
              "6. Keep emails and photos as well: this sheet is your record, not legal advice. The sample tenancy is made up; replace it with yours."])
wb.save(OUT / "Renters-Rent-Repairs-Tracker.xlsx")
