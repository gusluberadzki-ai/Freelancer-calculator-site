"""Round 27 spreadsheet products into products/. Run: python3 make_batch22.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(27)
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


# 1. Tip pool calculator
C = "087F5B"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Staff"
title(st, "Staff & points", "Each role gets a share weight (points). A server at 1.0 earns twice what a 0.5 runner earns per hour.")
header(st, ["Name", "Role", "Points per hour", "Hours this period", "Weighted hours", "Share %", "Tips this period", "Tips per hour", "Tips this year"], [16, 14, 13, 14, 13, 9, 14, 12, 13], freeze=False)
roles = [("Server", 1.0), ("Bartender", 1.0), ("Runner", 0.6), ("Busser", 0.5), ("Host", 0.4), ("Kitchen", 0.3)]
staff = [("Maya", "Server"), ("Luca", "Server"), ("Priya", "Server"), ("Tom", "Bartender"), ("Sara", "Bartender"), ("Jamal", "Runner"), ("Ines", "Busser"), ("Ollie", "Host"), ("Chen", "Kitchen"), ("Rosa", "Kitchen")]
for i, (n, rl) in enumerate(staff): st[f"A{4 + i}"], st[f"B{4 + i}"] = n, rl
for rr in range(4, 64):
    st[f"C{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},Settings!$D$4:$E$20,2,FALSE),0))'
    st[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(Shifts!$C$4:$C$10000,Shifts!$B$4:$B$10000,A{rr},Shifts!$A$4:$A$10000,">="&Settings!$B$4,Shifts!$A$4:$A$10000,"<="&Settings!$B$5))'
    st[f"E{rr}"] = f'=IF(A{rr}="","",N(C{rr})*N(D{rr}))'; st[f"F{rr}"] = f'=IF(OR(A{rr}="",SUM($E$4:$E$63)=0),"",E{rr}/SUM($E$4:$E$63))'
    st[f"G{rr}"] = f'=IF(F{rr}="","",ROUND(F{rr}*Settings!$B$8,2))'; st[f"H{rr}"] = f'=IF(OR(G{rr}="",N(D{rr})=0),"",G{rr}/D{rr})'
    st[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Shifts!$F$4:$F$10000,Shifts!$B$4:$B$10000,A{rr},Shifts!$A$4:$A$10000,">="&DATE(YEAR(TODAY()),1,1)))'
    st[f"D{rr}"].number_format = "0.0"; st[f"E{rr}"].number_format = "0.0"; st[f"F{rr}"].number_format = "0.0%"
    for x in "GHI": st[f"{x}{rr}"].number_format = M
dv(st, "=Settings!$D$4:$D$20", "B4:B63")
st.conditional_formatting.add("G4:G63", DataBarRule(start_type="num", start_value=0, end_type="max", color="63E6BE"))
sh = wb.create_sheet("Shifts", 1); title(sh, "Shifts", "Hours worked per person per day. Tips earned per shift fill in from that day's pool.")
header(sh, ["Date", "Name", "Hours", "Role", "Weighted", "Tip share", "Notes"], [12, 16, 8, 13, 10, 11, 22])
dp = wb.create_sheet("Daily tips", 2); title(dp, "Daily tip pool", "Cash and card tips collected each day. Card fees come off before sharing.")
header(dp, ["Date", "Cash tips", "Card tips", "Card fee %", "To share", "Hours worked", "Weighted hours", "Per weighted hour"], [12, 11, 11, 11, 11, 12, 13, 15])
r = 4; dr = 4
for d0 in range(120, -1, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() == 0: continue
    busy = 1.5 if d.weekday() in (4, 5) else 1
    dp[f"A{dr}"] = d; dp[f"B{dr}"] = round(random.uniform(80, 160) * busy); dp[f"C{dr}"] = round(random.uniform(250, 450) * busy, 2); dr += 1
    for n, rl in staff:
        if random.random() < 0.72:
            sh[f"A{r}"] = d; sh[f"B{r}"] = n; sh[f"C{r}"] = random.choice([4, 5, 6, 6, 7, 8]); r += 1
dv(sh, "=Staff!$A$4:$A$63", "B4:B10000")
for rr in range(4, 10001):
    sh[f"A{rr}"].number_format = "ddd dd mmm"
    sh[f"D{rr}"] = f'=IF(B{rr}="","",IFERROR(VLOOKUP(B{rr},Staff!$A$4:$B$63,2,FALSE),""))'
    sh[f"E{rr}"] = f'=IF(B{rr}="","",N(C{rr})*IFERROR(VLOOKUP(D{rr},Settings!$D$4:$E$20,2,FALSE),0))'; sh[f"E{rr}"].number_format = "0.0"
    sh[f"F{rr}"] = f'=IF(B{rr}="","",IFERROR(E{rr}*VLOOKUP(A{rr},\'Daily tips\'!$A$4:$H$2000,8,FALSE),0))'; sh[f"F{rr}"].number_format = M
sh.freeze_panes = "C4"
for rr in range(4, 2001):
    dp[f"A{rr}"].number_format = "ddd dd mmm yy"
    dp[f"D{rr}"] = f'=IF(A{rr}="","",Settings!$B$6)'; dp[f"D{rr}"].number_format = "0.0%"
    dp[f"E{rr}"] = f'=IF(A{rr}="","",N(B{rr})+N(C{rr})*(1-N(D{rr}))-IF(N(B{rr})+N(C{rr})=0,0,Settings!$B$7*(N(B{rr})+N(C{rr}))))'
    dp[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Shifts!$C$4:$C$10000,Shifts!$A$4:$A$10000,A{rr}))'; dp[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Shifts!$E$4:$E$10000,Shifts!$A$4:$A$10000,A{rr}))'
    dp[f"H{rr}"] = f'=IF(OR(A{rr}="",N(G{rr})=0),"",E{rr}/G{rr})'
    for x in "BCEH": dp[f"{x}{rr}"].number_format = M
dp.freeze_panes = "B4"
se = wb.create_sheet("Settings"); title(se, "Settings", "Pick the pay period to split. Kitchen tip-out comes off the pool first if your venue does one.")
inputs(se, [("Period start", today - dt.timedelta(days=today.weekday() + 7), "dd mmm yyyy"), ("Period end", today - dt.timedelta(days=today.weekday() + 1), "dd mmm yyyy"), ("Card processing fee on tips", 0.02, "0.0%"),
            ("House / admin deduction (if any)", 0, "0.0%")], start=4)
se["A8"] = "Tips to share this period"; se["A8"].font = Font(bold=True); se["B8"] = '=SUMIFS(\'Daily tips\'!E4:E2000,\'Daily tips\'!A4:A2000,">="&B4,\'Daily tips\'!A4:A2000,"<="&B5)'; se["B8"].number_format = M; se["B8"].fill = SOFT
se.column_dimensions["A"].width = 34
se["D3"] = "Role"; se["E3"] = "Points per hour"
for c in ("D3", "E3"): se[c].font = Font(bold=True)
for i, (a, b) in enumerate(roles): se[f"D{4 + i}"] = a; se[f"E{4 + i}"] = b; se[f"E{4 + i}"].fill = PatternFill("solid", fgColor="DBE4FF")
se.column_dimensions["D"].width = 14; se.column_dimensions["E"].width = 15
db = wb.create_sheet("Dashboard", 0); title(db, "Tip Pool Dashboard", "The split for the period on Settings, plus trends.")
kpis(db, [("Period", '=TEXT(Settings!B4,"dd mmm")&" – "&TEXT(Settings!B5,"dd mmm yyyy")', "@"), ("Tips to share", "=Settings!B8", M), ("Hours worked", "=SUM(Staff!D4:D63)", "0.0"),
          ("Average tips per hour", "=IFERROR(B5/B6,0)", M), ("Top earner per hour", '=IFERROR(INDEX(Staff!A4:A63,MATCH(MAX(Staff!H4:H63),Staff!H4:H63,0)),"")', "@"),
          ("Best day this period", '=IFERROR(TEXT(INDEX(\'Daily tips\'!A4:A2000,MATCH(_xlfn.MAXIFS(\'Daily tips\'!E4:E2000,\'Daily tips\'!A4:A2000,">="&Settings!B4,\'Daily tips\'!A4:A2000,"<="&Settings!B5),\'Daily tips\'!E4:E2000,0)),"ddd dd mmm"),"")', "@"),
          ("Tips shared this year", '=SUMIFS(\'Daily tips\'!E4:E2000,\'Daily tips\'!A4:A2000,">="&DATE(YEAR(TODAY()),1,1))', M), ("Check: split adds up", '=IF(ABS(SUM(Staff!G4:G63)-B5)<1,"Yes","Rounding: "&TEXT(SUM(Staff!G4:G63)-B5,"0.00"))', "@")], start=4, wa=28, wb_=22)
db["B5"].font = Font(bold=True, size=13, color=C)
db["A14"] = "Payout sheet"; db["A14"].font = Font(bold=True, size=13, color=C)
header(db, ["Name", "Role", "Hours", "Share", "Payout", "Signature"], [28, 14, 9, 9, 12, 20], row=15, freeze=False)
for i in range(30):
    rr = 16 + i; s_ = 4 + i
    db[f"A{rr}"] = f'=IF(Staff!A{s_}="","",Staff!A{s_})'; db[f"B{rr}"] = f'=IF(Staff!B{s_}="","",Staff!B{s_})'; db[f"C{rr}"] = f'=IF(A{rr}="","",Staff!D{s_})'
    db[f"D{rr}"] = f'=IF(A{rr}="","",Staff!F{s_})'; db[f"E{rr}"] = f'=IF(A{rr}="","",Staff!G{s_})'
    db[f"C{rr}"].number_format = "0.0"; db[f"D{rr}"].number_format = "0.0%"; db[f"E{rr}"].number_format = M
db["H3"] = "Week starting"; db["I3"] = "Tips shared"
for c in ("H3", "I3"): db[c].font = Font(bold=True)
for i in range(12):
    rr = 4 + i; db[f"H{rr}"] = f"=TODAY()-WEEKDAY(TODAY(),2)+1-{(11 - i) * 7}"; db[f"H{rr}"].number_format = "dd mmm"
    db[f"I{rr}"] = f'=SUMIFS(\'Daily tips\'!$E$4:$E$2000,\'Daily tips\'!$A$4:$A$2000,">="&H{rr},\'Daily tips\'!$A$4:$A$2000,"<"&H{rr}+7)'; db[f"I{rr}"].number_format = M
bc = BarChart(); bc.title = "Tips shared by week"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=9, min_row=3, max_row=15), titles_from_data=True); bc.set_categories(Reference(db, min_col=8, min_row=4, max_row=15)); db.add_chart(bc, "K3")
howto(wb, C, ["1. Settings: give each role points per hour (e.g. servers 1.0, runners 0.6, kitchen 0.3), set the card fee and any house deduction, and pick the period start and end dates.",
              "2. Staff: names and roles. Hours, weighted hours, share %, tips and tips per hour fill in for the period.",
              "3. Daily tips: cash and card tips collected each day. The amount to share and the value of one weighted hour fill in.",
              "4. Shifts: who worked and for how long each day. Each shift's tip share fills in from that day's pool.",
              "5. Dashboard: the period's total, hours, average per hour, top earner, best day and a printable payout sheet with a signature column, plus a weekly chart. Check local laws on tip pooling. Delete the sample data first."])
wb.save(OUT / "Tip-Pool-Calculator.xlsx")

# 2. Freelance translator job tracker
C = "1C7ED6"; title, header = kit(C); wb = Workbook(); jb = wb.active; jb.title = "Jobs"
title(jb, "Jobs", "One row per job. Fee = words x rate (or a minimum fee). Deadlines in the next 2 days turn orange; late payments turn red.")
header(jb, ["Received", "Client", "Language pair", "Type", "Words", "Rate per word", "Minimum fee", "Fee", "Deadline", "Delivered", "Status", "Invoice no.", "Invoiced", "Paid", "Days to pay", "Words per hour", "Hours", "Notes"],
       [11, 16, 12, 13, 8, 10, 10, 10, 11, 11, 11, 10, 11, 11, 10, 11, 7, 18])
clients = [("LinguaPro Agency", "EN>DE", 0.10, 30, 30), ("Medica Translate", "EN>FR", 0.12, 40, 45), ("Direct: Hoffmann GmbH", "DE>EN", 0.14, 50, 14), ("GlobalWords", "EN>DE", 0.08, 25, 60), ("Legalis Partners", "FR>EN", 0.15, 60, 30), ("App Studio Nord", "EN>DE", 0.11, 30, 21)]
types = [("Translation", 1), ("Proofreading", 0.4), ("MT post-editing", 0.55), ("Transcreation", 1.6)]
r = 4
for d0 in range(330, -3, -1):
    if random.random() < 0.32:
        c = random.choices(clients, [5, 3, 2, 4, 1, 2])[0]; t = random.choices(types, [7, 2, 3, 0.6])[0]; d = today - dt.timedelta(days=d0)
        words = random.choice([350, 800, 1200, 1800, 2500, 3500, 5000]); dl = d + dt.timedelta(days=max(1, words // 1500 + random.randint(1, 3)))
        jb[f"A{r}"] = d; jb[f"B{r}"] = c[0]; jb[f"C{r}"] = c[1]; jb[f"D{r}"] = t[0]; jb[f"E{r}"] = words; jb[f"F{r}"] = round(c[2] * t[1], 3); jb[f"G{r}"] = c[3]; jb[f"I{r}"] = dl
        jb[f"Q{r}"] = round(words / ({"Translation": 400, "Proofreading": 1200, "MT post-editing": 750, "Transcreation": 200}[t[0]] * random.uniform(0.8, 1.2)), 1)
        if dl <= today:
            jb[f"J{r}"] = dl - dt.timedelta(days=random.choice([0, 0, 1])); jb[f"K{r}"] = "Delivered"
            if (today - dl).days > 3: jb[f"L{r}"] = f"{y}-{r:03d}"; jb[f"M{r}"] = dl + dt.timedelta(days=random.randint(0, 5))
            if jb[f"M{r}"].value and (today - jb[f"M{r}"].value).days > c[4] * random.uniform(0.6, 1.3): jb[f"N{r}"] = jb[f"M{r}"].value + dt.timedelta(days=int(c[4] * random.uniform(0.6, 1.2)))
        else: jb[f"K{r}"] = "In progress"
        r += 1
dv(jb, "=Clients!$A$4:$A$200", "B4:B5000"); dv(jb, '"Translation,Proofreading,MT post-editing,Transcreation,Subtitling,Certified translation,Other"', "D4:D5000"); dv(jb, '"Quoted,In progress,Delivered,Cancelled"', "K4:K5000")
for rr in range(4, 5001):
    for x in "AIJMN": jb[f"{x}{rr}"].number_format = "dd mmm yy"
    jb[f"H{rr}"] = f'=IF(OR(E{rr}="",K{rr}="Cancelled"),"",MAX(N(E{rr})*N(F{rr}),N(G{rr})))'
    jb[f"O{rr}"] = f'=IF(OR(M{rr}="",N{rr}=""),"",N{rr}-M{rr})'
    jb[f"P{rr}"] = f'=IF(OR(N(Q{rr})=0,E{rr}=""),"",E{rr}/Q{rr})'; jb[f"P{rr}"].number_format = "#,##0"
    for x in "FG": jb[f"{x}{rr}"].number_format = "0.000" if x == "F" else M
    jb[f"H{rr}"].number_format = M
jb.conditional_formatting.add("I4:I5000", FormulaRule(formula=['AND($I4<>"",$K4="In progress",$I4-TODAY()<=2)'], fill=PatternFill("solid", fgColor="FFD8A8")))
jb.conditional_formatting.add("N4:N5000", FormulaRule(formula=['AND($M4<>"",$N4="",TODAY()-$M4>IFERROR(VLOOKUP($B4,Clients!$A$4:$E$200,5,FALSE),30))'], fill=PatternFill("solid", fgColor="FFC9C9")))
jb.conditional_formatting.add("M4:M5000", FormulaRule(formula=['AND($K4="Delivered",$M4="")'], fill=PatternFill("solid", fgColor="FFF3BF")))
jb.freeze_panes = "C4"
cl = wb.create_sheet("Clients", 1); title(cl, "Clients", "Agencies and direct clients. Payment terms drive the overdue warning.")
header(cl, ["Client", "Main pair", "Usual rate", "Minimum fee", "Payment terms (days)", "Jobs this year", "Words this year", "Billed this year", "Avg days to pay", "Unpaid", "Contact"], [22, 11, 10, 11, 14, 12, 13, 14, 13, 11, 22], freeze=False)
for i, c in enumerate(clients):
    for x, v in zip("ABCDE", c): cl[f"{x}{4 + i}"] = v
YJ = 'Jobs!$A$4:$A$5000,">="&DATE(YEAR(TODAY()),1,1)'
for rr in range(4, 201):
    cl[f"C{rr}"].number_format = "0.000"; cl[f"D{rr}"].number_format = M
    cl[f"F{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Jobs!$B$4:$B$5000,A{rr},{YJ}))'; cl[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Jobs!$E$4:$E$5000,Jobs!$B$4:$B$5000,A{rr},{YJ}))'
    cl[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Jobs!$H$4:$H$5000,Jobs!$B$4:$B$5000,A{rr},{YJ}))'; cl[f"I{rr}"] = f'=IF(A{rr}="","",IFERROR(AVERAGEIFS(Jobs!$O$4:$O$5000,Jobs!$B$4:$B$5000,A{rr}),""))'
    cl[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS(Jobs!$H$4:$H$5000,Jobs!$B$4:$B$5000,A{rr},Jobs!$M$4:$M$5000,"<>",Jobs!$N$4:$N$5000,""))'
    for x in "HJ": cl[f"{x}{rr}"].number_format = M
    cl[f"G{rr}"].number_format = "#,##0"; cl[f"I{rr}"].number_format = "0"
cl.conditional_formatting.add("I4:I200", FormulaRule(formula=['AND(ISNUMBER(I4),I4>E4)'], font=Font(bold=True, color="C0392B")))
se = wb.create_sheet("Settings"); title(se, "Settings", "")
inputs(se, [("Monthly income goal", 3500, M), ("Words per day capacity", 2500, "#,##0"), ("Tax set-aside %", 0.25, "0%")], start=4)
db = wb.create_sheet("Dashboard", 0); title(db, "Translation Dashboard", "Pick a year.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="DBE4FF"); db["A3"].font = Font(bold=True)
YD = 'Jobs!$A$4:$A$5000,">="&DATE($B$3,1,1),Jobs!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Jobs", f"=COUNTIFS({YD},Jobs!$K$4:$K$5000,\"<>Cancelled\")", "0"), ("Words", f"=SUMIFS(Jobs!$E$4:$E$5000,{YD},Jobs!$K$4:$K$5000,\"<>Cancelled\")", "#,##0"), ("Billed", f"=SUMIFS(Jobs!$H$4:$H$5000,{YD})", M),
          ("Paid", f'=SUMIFS(Jobs!$H$4:$H$5000,{YD},Jobs!$N$4:$N$5000,"<>")', M), ("Invoiced, not paid", '=SUMIFS(Jobs!H4:H5000,Jobs!M4:M5000,"<>",Jobs!N4:N5000,"")', M), ("Delivered, not invoiced", '=SUMIFS(Jobs!H4:H5000,Jobs!K4:K5000,"Delivered",Jobs!M4:M5000,"")', M),
          ("Average rate per word", "=IFERROR(B7/B6,0)", "0.000"), ("Effective hourly rate", f"=IFERROR(B7/SUMIFS(Jobs!$Q$4:$Q$5000,{YD}),0)", M), ("Tax to set aside", "=B8*Settings!B6", M),
          ("This month vs goal", '=IFERROR(SUMIFS(Jobs!H4:H5000,Jobs!A4:A5000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))/Settings!B4,0)', "0%"), ("Words due in next 7 days", '=SUMIFS(Jobs!E4:E5000,Jobs!K4:K5000,"In progress",Jobs!I4:I5000,"<="&TODAY()+7)', "#,##0"),
          ("Days of work booked", "=IFERROR(B15/Settings!B5,0)", "0.0"), ("Biggest client", '=IFERROR(INDEX(Clients!A4:A200,MATCH(MAX(Clients!H4:H200),Clients!H4:H200,0)),"")', "@")], start=5, wa=28, wb_=20)
db["B7"].font = Font(bold=True, size=13, color=C)
months_table(db, 20, [("Words", "#,##0", "SUMIFS(Jobs!$E$4:$E$5000,Jobs!$A$4:$A$5000,\">=\"&{m1},Jobs!$A$4:$A$5000,\"<\"&{m2})"), ("Billed", M, "SUMIFS(Jobs!$H$4:$H$5000,Jobs!$A$4:$A$5000,\">=\"&{m1},Jobs!$A$4:$A$5000,\"<\"&{m2})"), ("Goal", M, "Settings!$B$4")])
bc = BarChart(); bc.title = "Billed by month vs goal"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=3, min_row=20, max_row=32), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=21, max_row=32))
lc = LineChart(); lc.add_data(Reference(db, min_col=4, min_row=20, max_row=32), titles_from_data=True); bc += lc; db.add_chart(bc, "D3")
pc = PieChart(); pc.title = "Billed by client this year"; pc.height = 8; pc.width = 12
pc.add_data(Reference(cl, min_col=8, min_row=3, max_row=9), titles_from_data=True); pc.set_categories(Reference(cl, min_col=1, min_row=4, max_row=9)); db.add_chart(pc, "D19")
howto(wb, C, ["1. Clients: agencies and direct clients with their usual rate, minimum fee and payment terms. Jobs, words, billing, average days to pay (red if slower than terms) and unpaid amounts fill in.",
              "2. Jobs: date received, client, language pair, type, word count, rate and minimum fee. Fee fills in. Add deadline, delivery date, invoice number and dates; time spent gives your words per hour.",
              "3. Colours: orange = due within 2 days, yellow = delivered but not invoiced, red = unpaid past the client's terms.",
              "4. Settings: monthly income goal, daily word capacity and tax set-aside.",
              "5. Dashboard: jobs, words, billed, paid, money owed, unbilled work, average rate, effective hourly rate, tax to set aside, goal progress, workload booked and biggest client, with charts. Delete the sample data first."])
wb.save(OUT / "Translator-Job-Tracker.xlsx")

# 3. Dog breeder litter tracker
C = "A0522D"; title, header = kit(C); wb = Workbook(); dg = wb.active; dg.title = "Dogs"
title(dg, "Breeding dogs", "Your dams and sires with health tests. Litters and puppies so far fill in.")
header(dg, ["Call name", "Registered name", "Sex", "Born", "Age", "Colour", "Health tests", "Tests due", "Last season / litter", "Litters", "Puppies", "Notes"], [12, 22, 7, 11, 7, 12, 20, 11, 15, 8, 8, 22], freeze=False)
dogs = [("Bella", "Meadowbrook Summer Belle", "F", dt.date(y - 5, 3, 12), "Golden", "Hips 5/6, Elbows 0/0, Eyes clear", dt.date(y + 1, 3, 1)), ("Rosie", "Meadowbrook Wild Rose", "F", dt.date(y - 3, 6, 2), "Cream", "Hips 4/4, Elbows 0/0, Eyes clear", dt.date(y + 1, 6, 1)),
        ("Duke", "Highfield Iron Duke", "M", dt.date(y - 4, 1, 20), "Red", "Hips 6/5, Elbows 0/0, PRA clear", dt.date(y, 1, 20)), ("Daisy", "Meadowbrook Daisy Chain", "F", dt.date(y - 2, 9, 9), "Golden", "Prelims done", dt.date(y + 1, 9, 9))]
for i, d_ in enumerate(dogs):
    rr = 4 + i
    for x, v in zip("ABCDFGH", d_): dg[f"{x}{rr}"] = v
for rr in range(4, 51):
    dg[f"D{rr}"].number_format = "dd mmm yy"; dg[f"H{rr}"].number_format = "dd mmm yy"
    dg[f"E{rr}"] = f'=IF(D{rr}="","",DATEDIF(D{rr},TODAY(),"y")&"y "&DATEDIF(D{rr},TODAY(),"ym")&"m")'
    dg[f"I{rr}"] = f'=IF(OR(A{rr}="",C{rr}<>"F",COUNTIFS(Litters!$B$4:$B$500,A{rr})=0),"",_xlfn.MAXIFS(Litters!$F$4:$F$500,Litters!$B$4:$B$500,A{rr}))'; dg[f"I{rr}"].number_format = "dd mmm yy"
    dg[f"J{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Litters!$B$4:$B$500,A{rr})+COUNTIFS(Litters!$C$4:$C$500,A{rr}))'
    dg[f"K{rr}"] = f'=IF(A{rr}="","",SUMIFS(Litters!$G$4:$G$500,Litters!$B$4:$B$500,A{rr})+SUMIFS(Litters!$G$4:$G$500,Litters!$C$4:$C$500,A{rr}))'
dg.conditional_formatting.add("H4:H50", FormulaRule(formula=['AND($H4<>"",$H4-TODAY()<=60)'], fill=PatternFill("solid", fgColor="FFD8A8")))
dv(dg, '"F,M"', "C4:C50")
lt = wb.create_sheet("Litters", 1); title(lt, "Litters", "Due date is mating + 63 days. Totals and income fill in from Puppies.")
header(lt, ["Litter", "Dam", "Sire", "Mated", "Due", "Born", "Puppies", "Males", "Females", "Price", "Sold", "Income", "Costs", "Profit", "Notes"], [10, 11, 11, 11, 11, 11, 8, 7, 8, 9, 7, 11, 11, 11, 22])
lits = [("L1", "Bella", "Duke", dt.date(y - 1, 4, 10)), ("L2", "Rosie", "Duke", dt.date(y - 1, 9, 5)), ("L3", "Bella", "Duke", today - dt.timedelta(days=100)), ("L4", "Rosie", "Duke", today - dt.timedelta(days=25))]
for i, (a, b, c, m) in enumerate(lits):
    rr = 4 + i; lt[f"A{rr}"], lt[f"B{rr}"], lt[f"C{rr}"], lt[f"D{rr}"] = a, b, c, m
    if m + dt.timedelta(days=62) <= today: lt[f"F{rr}"] = m + dt.timedelta(days=random.choice([61, 62, 63, 64]))
    lt[f"J{rr}"] = 1800 if i < 2 else 1950
for rr in range(4, 501):
    for x in "DEF": lt[f"{x}{rr}"].number_format = "dd mmm yy"
    lt[f"E{rr}"] = f'=IF(D{rr}="","",D{rr}+63)'
    lt[f"G{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Puppies!$A$4:$A$3000,A{rr}))'; lt[f"H{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Puppies!$A$4:$A$3000,A{rr},Puppies!$C$4:$C$3000,"M"))'; lt[f"I{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Puppies!$A$4:$A$3000,A{rr},Puppies!$C$4:$C$3000,"F"))'
    lt[f"K{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Puppies!$A$4:$A$3000,A{rr},Puppies!$I$4:$I$3000,"Sold"))'
    lt[f"L{rr}"] = f'=IF(A{rr}="","",SUMIFS(Puppies!$K$4:$K$3000,Puppies!$A$4:$A$3000,A{rr}))'; lt[f"M{rr}"] = f'=IF(A{rr}="","",SUMIFS(Costs!$D$4:$D$3000,Costs!$B$4:$B$3000,A{rr}))'
    lt[f"N{rr}"] = f'=IF(A{rr}="","",L{rr}-M{rr})'
    for x in "JLMN": lt[f"{x}{rr}"].number_format = M
dv(lt, "=Dogs!$A$4:$A$50", "B4:C500")
pp = wb.create_sheet("Puppies", 2); title(pp, "Puppies", "One row per puppy. Weights track growth; go-home date is 8 weeks from birth.")
header(pp, ["Litter", "Collar / name", "Sex", "Colour", "Birth weight (g)", "Week 1 (g)", "Week 4 (g)", "Microchip", "Status", "Buyer", "Price paid", "Deposit", "Go-home date", "Notes"], [9, 13, 6, 10, 13, 10, 10, 15, 10, 16, 10, 9, 12, 20])
collars = ["Red", "Blue", "Green", "Yellow", "Purple", "Orange", "Pink", "Black", "White", "Teal"]
buyers = ["The Smiths", "J. Okafor", "M. Rossi", "The Lees", "A. Brennan", "K. Novak", "The Patels", "S. Wright", "R. Haddad"]
r = 4
for i, (a, b, c, m) in enumerate(lits):
    born = lt[f"F{4 + i}"].value
    if not born: continue
    for k in range(random.randint(6, 9)):
        pp[f"A{r}"] = a; pp[f"B{r}"] = collars[k]; pp[f"C{r}"] = random.choice(["M", "F"]); pp[f"D{r}"] = random.choice(["Golden", "Cream", "Light gold"])
        bw = random.randint(340, 470); pp[f"E{r}"] = bw; pp[f"F{r}"] = int(bw * random.uniform(1.8, 2.1))
        if (today - born).days >= 28: pp[f"G{r}"] = int(bw * random.uniform(5.5, 6.8))
        if (today - born).days >= 56:
            pp[f"H{r}"] = f"9851{random.randint(10**10, 10**11 - 1)}"; pp[f"I{r}"] = "Kept" if (i == 0 and k == 0) else "Sold"
            if pp[f"I{r}"].value == "Sold": pp[f"J{r}"] = random.choice(buyers); pp[f"K{r}"] = lt[f"J{4 + i}"].value; pp[f"L{r}"] = 300
        else:
            pp[f"I{r}"] = random.choice(["Reserved", "Reserved", "Available"])
            if pp[f"I{r}"].value == "Reserved": pp[f"J{r}"] = random.choice(buyers); pp[f"L{r}"] = 300
        r += 1
dv(pp, "=Litters!$A$4:$A$500", "A4:A3000"); dv(pp, '"M,F"', "C4:C3000"); dv(pp, '"Available,Reserved,Sold,Kept,Not for sale"', "I4:I3000")
for rr in range(4, 3001):
    pp[f"M{rr}"] = f'=IF(A{rr}="","",IFERROR(INDEX(Litters!$F$4:$F$500,MATCH(A{rr},Litters!$A$4:$A$500,0))+56,""))'; pp[f"M{rr}"].number_format = "dd mmm yy"
    for x in "KL": pp[f"{x}{rr}"].number_format = M
for s_, col in [("Available", "D3F9D8"), ("Reserved", "FFF3BF"), ("Sold", "E9ECEF"), ("Kept", "D0EBFF")]:
    pp.conditional_formatting.add("I4:I3000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
pp.freeze_panes = "C4"
co = wb.create_sheet("Costs", 3); title(co, "Costs", "Stud fees, vet, health tests, food, registration, whelping kit. Pick a litter or leave blank for general costs.")
header(co, ["Date", "Litter", "Item", "Amount"], [11, 9, 30, 10])
for rr_, (lit, it, amt, dd) in enumerate([("L1", "Progesterone tests", 180, 600), ("L1", "Vet checks & vaccinations", 520, 520), ("L1", "Registration & microchips", 240, 500), ("L1", "Puppy food & supplies", 380, 510), ("", "Hip & elbow scoring", 350, 400),
                                          ("L2", "Progesterone tests", 180, 460), ("L2", "Scan", 70, 425), ("L2", "Vet checks & vaccinations", 560, 370), ("L2", "Puppy food & supplies", 400, 380), ("L3", "Progesterone tests", 190, 105), ("L3", "Scan", 70, 70), ("L3", "Vet checks & first vaccinations", 420, 5), ("L4", "Progesterone tests", 190, 30)], 4):
    co[f"A{rr_}"] = today - dt.timedelta(days=dd); co[f"B{rr_}"], co[f"C{rr_}"], co[f"D{rr_}"] = lit, it, amt
dv(co, "=Litters!$A$4:$A$500", "B4:B3000")
for rr in range(4, 3001): co[f"A{rr}"].number_format = "dd mmm yy"; co[f"D{rr}"].number_format = M
wl = wb.create_sheet("Waitlist", 4); title(wl, "Waiting list", "Enquiries in order. Mark deposit paid and which litter they're matched to.")
header(wl, ["Date", "Name", "Contact", "Wants (sex / colour)", "Home checked", "Deposit paid", "Matched litter", "Notes"], [11, 16, 22, 18, 12, 12, 13, 24], freeze=False)
for i, (dd, n, w) in enumerate([(30, "The Garcias", "Female, any colour"), (21, "D. Murphy", "Male, golden"), (12, "The Becks", "Either, cream"), (4, "L. Tanaka", "Female, light gold")]):
    wl[f"A{4 + i}"] = today - dt.timedelta(days=dd); wl[f"B{4 + i}"] = n; wl[f"D{4 + i}"] = w; wl[f"E{4 + i}"] = "Yes" if i < 3 else ""; wl[f"F{4 + i}"] = "Yes" if i < 2 else ""
for rr in range(4, 501): wl[f"A{rr}"].number_format = "dd mmm yy"
dv(wl, '"Yes"', "E4:F500"); dv(wl, "=Litters!$A$4:$A$500", "G4:G500")
db = wb.create_sheet("Dashboard", 0); title(db, "Breeding Dashboard", "Litters, puppies, money and what's coming up.")
kpis(db, [("Litters recorded", '=COUNTA(Litters!A4:A500)', "0"), ("Puppies born", '=COUNTA(Puppies!A4:A3000)', "0"), ("Average litter size", '=IFERROR(B5/COUNT(Litters!F4:F500),0)', "0.0"),
          ("Available now", '=COUNTIFS(Puppies!I4:I3000,"Available")', "0"), ("Reserved", '=COUNTIFS(Puppies!I4:I3000,"Reserved")', "0"), ("Next due date", '=IFERROR(1/(1/_xlfn.MINIFS(Litters!E4:E500,Litters!F4:F500,"",Litters!E4:E500,">="&TODAY()-7)),"None")', "dd mmm yyyy"),
          ("Next go-home date", '=IFERROR(1/(1/_xlfn.MINIFS(Puppies!M4:M3000,Puppies!M4:M3000,">="&TODAY())),"None")', "dd mmm yyyy"), ("Income (all litters)", '=SUM(Litters!L4:L500)', M), ("Litter costs", '=SUM(Costs!D4:D3000)', M),
          ("Profit", "=B11-B12", M), ("Deposits held (not yet sold)", '=SUMIFS(Puppies!L4:L3000,Puppies!I4:I3000,"Reserved")', M), ("Waiting list (no match yet)", '=COUNTIFS(Waitlist!B4:B500,"<>",Waitlist!G4:G500,"")', "0"),
          ("Health tests due in 60 days", '=COUNTIFS(Dogs!H4:H50,"<="&TODAY()+60,Dogs!H4:H50,"<>")', "0")], start=4, wa=30, wb_=16)
db["B13"].font = Font(bold=True, size=13, color=C)
for rr in (9, 10): db[f"B{rr}"].number_format = "dd mmm yyyy"
db["D19"] = "Puppy"; db["E19"] = "Birth (g)"; db["F19"] = "Week 1 (g)"; db["G19"] = "Week 4 (g)"
for c in "DEFG": db[f"{c}19"].font = Font(bold=True)
for i in range(9):
    rr = 20 + i; src = 4 + i
    db[f"D{rr}"] = f'=IF(Puppies!B{src}="","",Puppies!A{src}&" "&Puppies!B{src})'
    for c, s in zip("EFG", "EFG"): db[f"{c}{rr}"] = f'=IF(Puppies!{s}{src}="",0,Puppies!{s}{src})'
bc = BarChart(); bc.title = "Litter L1 growth (g)"; bc.height = 8; bc.width = 16
bc.add_data(Reference(db, min_col=5, max_col=7, min_row=19, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=20, max_row=28)); db.add_chart(bc, "D3")
howto(wb, C, ["1. Dogs: your breeding dogs with registered names, health test results and when the next test is due (orange within 60 days). Litters and puppies fill in.",
              "2. Litters: dam, sire and mating date. The due date (mating + 63 days) fills in. Add the birth date and puppy price; counts, income, costs and profit fill in.",
              "3. Puppies: collar colour, sex, colour, weights, microchip, status, buyer, price and deposit. Go-home date is 8 weeks after birth.",
              "4. Costs: stud fees, vet, tests, food and registration, by litter. Waitlist: enquiries, home checks, deposits and matched litter.",
              "5. Dashboard: litters, puppies, average litter size, available and reserved, next due and go-home dates, income, costs, profit, deposits held, waiting list and tests due. Delete the sample data first."])
wb.save(OUT / "Dog-Breeder-Litter-Tracker.xlsx")

# 4. Farmers market stall tracker
C = "5C940D"; title, header = kit(C); wb = Workbook(); pr = wb.active; pr.title = "Products"
title(pr, "Products", "What you sell, with cost and price. Units, takings and margin fill in from Market days.")
header(pr, ["Product", "Category", "Unit", "Cost per unit", "Price", "Margin %", "Units sold this year", "Takings this year", "Profit this year"], [22, 13, 9, 12, 9, 10, 15, 15, 14], freeze=False)
prods = [("Sourdough loaf", "Bread", "loaf", 1.4, 5.5), ("Seeded rye", "Bread", "loaf", 1.6, 6.0), ("Cinnamon bun", "Pastry", "each", 0.55, 3.0), ("Jam 340g", "Preserves", "jar", 1.8, 5.0), ("Chutney 300g", "Preserves", "jar", 1.6, 5.0),
         ("Salad bag", "Veg", "bag", 0.9, 3.0), ("Free-range eggs (6)", "Eggs", "box", 1.5, 3.5), ("Honey 340g", "Preserves", "jar", 3.0, 8.0)]
for i, p in enumerate(prods):
    for x, v in zip("ABCDE", p): pr[f"{x}{4 + i}"] = v
YM = 'Sales!$A$4:$A$20000,">="&DATE(YEAR(TODAY()),1,1)'
for rr in range(4, 101):
    for x in "DEHI": pr[f"{x}{rr}"].number_format = M
    pr[f"F{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",(E{rr}-D{rr})/E{rr})'; pr[f"F{rr}"].number_format = "0%"
    pr[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$D$4:$D$20000,Sales!$C$4:$C$20000,A{rr},{YM}))'
    pr[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$F$4:$F$20000,Sales!$C$4:$C$20000,A{rr},{YM}))'; pr[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$H$4:$H$20000,Sales!$C$4:$C$20000,A{rr},{YM}))'
pr.conditional_formatting.add("F4:F100", ColorScaleRule(start_type="num", start_value=0.3, start_color="FFE3E3", end_type="num", end_value=0.8, end_color="D3F9D8"))
mk = wb.create_sheet("Market days", 0); title(mk, "Market days", "One row per market. Takings and profit fill in from Sales; pitch fee and travel come off.")
header(mk, ["Date", "Market", "Weather", "Pitch fee", "Travel", "Hours", "Takings", "Product cost", "Profit", "Profit per hour", "Card %", "Footfall", "Notes"], [12, 18, 11, 10, 9, 7, 11, 12, 10, 13, 9, 10, 22])
markets = [("Saturday Town Market", 35), ("Riverside Farmers Market", 45), ("Village Hall Market", 20), ("Christmas Fair", 60)]
sl = wb.create_sheet("Sales", 1); title(sl, "Sales", "Units sold per product per market (count stock out and back). Prices and cost fill in from Products.")
header(sl, ["Date", "Market", "Product", "Units", "Price", "Takings", "Cost", "Profit", "Brought", "Left over"], [12, 18, 22, 7, 9, 10, 9, 10, 9, 10])
r = 4; s_r = 4
for d0 in range(330, -1, -1):
    d = today - dt.timedelta(days=d0)
    m = None
    if d.weekday() == 5: m = markets[0]
    elif d.weekday() == 6 and d.day <= 7: m = markets[1]
    elif d.weekday() == 3 and d.day > 21: m = markets[2]
    if d.month == 12 and d.weekday() == 6 and 8 <= d.day <= 21: m = markets[3]
    if not m: continue
    wthr = random.choice(["Sunny", "Cloudy", "Rain", "Cloudy", "Sunny", "Cold"]); boost = {"Sunny": 1.2, "Cloudy": 1, "Rain": 0.65, "Cold": 0.85}[wthr] * (1.5 if m == markets[3] else 1)
    mk[f"A{r}"] = d; mk[f"B{r}"] = m[0]; mk[f"C{r}"] = wthr; mk[f"D{r}"] = m[1]; mk[f"E{r}"] = 6 if m != markets[1] else 12; mk[f"F{r}"] = 6; mk[f"K{r}"] = round(random.uniform(0.45, 0.7), 2); r += 1
    for p in prods:
        if p[1] == "Veg" and d.month in (12, 1, 2, 3): continue
        brought = {"Bread": 18, "Pastry": 24, "Preserves": 10, "Veg": 15, "Eggs": 12}[p[1]]; units = min(brought, max(0, round(brought * random.uniform(0.45, 0.95) * boost)))
        sl[f"A{s_r}"] = d; sl[f"B{s_r}"] = m[0]; sl[f"C{s_r}"] = p[0]; sl[f"D{s_r}"] = units; sl[f"I{s_r}"] = brought; s_r += 1
dv(mk, "=Settings!$D$4:$D$20", "B4:B3000"); dv(mk, '"Sunny,Cloudy,Rain,Cold,Windy,Hot"', "C4:C3000"); dv(sl, "=Settings!$D$4:$D$20", "B4:B20000"); dv(sl, "=Products!$A$4:$A$100", "C4:C20000")
for rr in range(4, 20001):
    sl[f"A{rr}"].number_format = "dd mmm yy"
    sl[f"E{rr}"] = f'=IF(C{rr}="","",IFERROR(VLOOKUP(C{rr},Products!$A$4:$E$100,5,FALSE),0))'; sl[f"F{rr}"] = f'=IF(C{rr}="","",N(D{rr})*E{rr})'
    sl[f"G{rr}"] = f'=IF(C{rr}="","",N(D{rr})*IFERROR(VLOOKUP(C{rr},Products!$A$4:$E$100,4,FALSE),0))'; sl[f"H{rr}"] = f'=IF(C{rr}="","",F{rr}-G{rr})'
    sl[f"J{rr}"] = f'=IF(OR(C{rr}="",I{rr}=""),"",I{rr}-N(D{rr}))'
    for x in "EFGH": sl[f"{x}{rr}"].number_format = M
sl.conditional_formatting.add("J4:J20000", FormulaRule(formula=['AND(ISNUMBER(J4),J4=0)'], fill=PatternFill("solid", fgColor="FFD8A8")))
sl.freeze_panes = "C4"
for rr in range(4, 3001):
    mk[f"A{rr}"].number_format = "ddd dd mmm yy"; mk[f"K{rr}"].number_format = "0%"
    mk[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$F$4:$F$20000,Sales!$A$4:$A$20000,A{rr},Sales!$B$4:$B$20000,B{rr}))'
    mk[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Sales!$G$4:$G$20000,Sales!$A$4:$A$20000,A{rr},Sales!$B$4:$B$20000,B{rr}))'
    mk[f"I{rr}"] = f'=IF(A{rr}="","",G{rr}-H{rr}-N(D{rr})-N(E{rr})-N(G{rr})*N(K{rr})*Settings!$B$4)'; mk[f"J{rr}"] = f'=IF(OR(A{rr}="",N(F{rr})=0),"",I{rr}/F{rr})'
    for x in "DEGHIJ": mk[f"{x}{rr}"].number_format = M
mk.conditional_formatting.add("J4:J3000", ColorScaleRule(start_type="min", start_color="FFE3E3", end_type="max", end_color="D3F9D8"))
mk.freeze_panes = "C4"
se = wb.create_sheet("Settings"); title(se, "Settings", "Card reader fee comes off card takings.")
inputs(se, [("Card reader fee", 0.0175, "0.00%"), ("Monthly profit goal", 800, M)], start=4)
se.column_dimensions["A"].width = 24
se["D3"] = "Markets"; se["D3"].font = Font(bold=True); se.column_dimensions["D"].width = 26
for i, (a, _) in enumerate(markets): se[f"D{4 + i}"] = a
cmp_ = wb.create_sheet("Compare markets", 2); title(cmp_, "Compare markets", "Which market is worth the early start? This year's figures.")
header(cmp_, ["Market", "Days", "Takings", "Profit", "Avg profit per day", "Profit per hour", "Rainy-day profit"], [26, 7, 12, 12, 16, 14, 15], freeze=False)
YK = '\'Market days\'!$A$4:$A$3000,">="&DATE(YEAR(TODAY()),1,1)'
for i in range(12):
    rr = 4 + i; cmp_[f"A{rr}"] = f'=IF(Settings!D{4 + i}="","",Settings!D{4 + i})'
    cmp_[f"B{rr}"] = f'=IF(A{rr}="","",COUNTIFS(\'Market days\'!$B$4:$B$3000,A{rr},{YK}))'
    cmp_[f"C{rr}"] = f'=IF(A{rr}="","",SUMIFS(\'Market days\'!$G$4:$G$3000,\'Market days\'!$B$4:$B$3000,A{rr},{YK}))'; cmp_[f"D{rr}"] = f'=IF(A{rr}="","",SUMIFS(\'Market days\'!$I$4:$I$3000,\'Market days\'!$B$4:$B$3000,A{rr},{YK}))'
    cmp_[f"E{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",D{rr}/B{rr})'; cmp_[f"F{rr}"] = f'=IF(OR(A{rr}="",N(B{rr})=0),"",D{rr}/SUMIFS(\'Market days\'!$F$4:$F$3000,\'Market days\'!$B$4:$B$3000,A{rr},{YK}))'
    cmp_[f"G{rr}"] = f'=IF(A{rr}="","",IFERROR(AVERAGEIFS(\'Market days\'!$I$4:$I$3000,\'Market days\'!$B$4:$B$3000,A{rr},\'Market days\'!$C$4:$C$3000,"Rain"),""))'
    for x in "CDEFG": cmp_[f"{x}{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Market Stall Dashboard", "Pick a year.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="D8F5A2"); db["A3"].font = Font(bold=True)
YD = '\'Market days\'!$A$4:$A$3000,">="&DATE($B$3,1,1),\'Market days\'!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Market days", f"=COUNTIFS({YD})", "0"), ("Takings", f"=SUMIFS('Market days'!$G$4:$G$3000,{YD})", M), ("Product costs", f"=SUMIFS('Market days'!$H$4:$H$3000,{YD})", M),
          ("Pitch fees & travel", f"=SUMIFS('Market days'!$D$4:$D$3000,{YD})+SUMIFS('Market days'!$E$4:$E$3000,{YD})", M), ("Profit", f"=SUMIFS('Market days'!$I$4:$I$3000,{YD})", M),
          ("Average takings per day", "=IFERROR(B6/B5,0)", M), ("Profit per hour", f"=IFERROR(B9/SUMIFS('Market days'!$F$4:$F$3000,{YD}),0)", M), ("Best market", '=IFERROR(INDEX(\'Compare markets\'!A4:A15,MATCH(MAX(\'Compare markets\'!E4:E15),\'Compare markets\'!E4:E15,0)),"")', "@"),
          ("Best seller (takings)", '=IFERROR(INDEX(Products!A4:A100,MATCH(MAX(Products!H4:H100),Products!H4:H100,0)),"")', "@"), ("Times a product sold out", '=COUNTIFS(Sales!J4:J20000,0,Sales!A4:A20000,">="&DATE($B$3,1,1))', "0"),
          ("Rainy day vs average", '=IFERROR(AVERAGEIFS(\'Market days\'!I4:I3000,\'Market days\'!C4:C3000,"Rain")/AVERAGE(\'Market days\'!I4:I3000)-1,0)', "+0%;-0%;0%"),
          ("This month vs goal", '=IFERROR(SUMIFS(\'Market days\'!I4:I3000,\'Market days\'!A4:A3000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))/Settings!B5,0)', "0%")], start=5, wa=28, wb_=24)
db["B9"].font = Font(bold=True, size=13, color=C)
months_table(db, 19, [("Takings", M, "SUMIFS('Market days'!$G$4:$G$3000,'Market days'!$A$4:$A$3000,\">=\"&{m1},'Market days'!$A$4:$A$3000,\"<\"&{m2})"), ("Profit", M, "SUMIFS('Market days'!$I$4:$I$3000,'Market days'!$A$4:$A$3000,\">=\"&{m1},'Market days'!$A$4:$A$3000,\"<\"&{m2})")])
bc = BarChart(); bc.title = "Takings and profit by month"; bc.height = 7; bc.width = 16
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=19, max_row=31), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(bc, "D3")
pc = PieChart(); pc.title = "Takings by product this year"; pc.height = 8; pc.width = 12
pc.add_data(Reference(pr, min_col=8, min_row=3, max_row=11), titles_from_data=True); pc.set_categories(Reference(pr, min_col=1, min_row=4, max_row=11)); db.add_chart(pc, "D18")
howto(wb, C, ["1. Products: what you sell with cost and price per unit. Margin, units, takings and profit fill in.",
              "2. Market days: date, market, weather, pitch fee, travel, hours and the share paid by card. Takings, product cost, profit (after card fees) and profit per hour fill in.",
              "3. Sales: units sold per product per market, plus how many you brought. Left over shows waste; orange = sold out (bring more next time).",
              "4. Compare markets: days, takings, profit per day and per hour, and rainy-day profit for each market. Settings: card fee, monthly goal and your market list.",
              "5. Dashboard: days, takings, costs, fees, profit, profit per hour, best market and product, sell-outs, how much rain hurts and goal progress, with charts. Delete the sample data first."])
wb.save(OUT / "Farmers-Market-Stall-Tracker.xlsx")

# 5. Tattoo artist booking tracker
C = "343A40"; title, header = kit(C); wb = Workbook(); bk = wb.active; bk.title = "Bookings"
title(bk, "Bookings", "One row per session. Price = hours x rate (or a flat fee). Deposits come off the balance.")
header(bk, ["Date", "Client", "Design / placement", "Style", "Size", "Hours", "Hourly rate", "Flat fee", "Price", "Deposit", "Deposit paid", "Balance", "Tip", "Status", "Session #", "Consent form", "Aftercare sent", "Notes"],
       [12, 16, 24, 13, 9, 7, 10, 9, 10, 9, 11, 10, 8, 11, 9, 11, 12, 20])
clients = ["Ava R.", "Jordan M.", "Sam K.", "Lena P.", "Marcus T.", "Chloe W.", "Rio D.", "Hana S.", "Dev P.", "Nina F.", "Kai L.", "Ella B.", "Omar Z.", "Tess G."]
designs = [("Fine-line flowers, forearm", "Fine line", "Small"), ("Traditional swallow, chest", "Traditional", "Medium"), ("Japanese koi, half sleeve", "Japanese", "Large"), ("Script, ribs", "Lettering", "Small"), ("Blackwork mandala, thigh", "Blackwork", "Large"),
           ("Portrait, upper arm", "Realism", "Medium"), ("Minimal wave, ankle", "Fine line", "Small"), ("Neo-trad tiger, calf", "Neo-traditional", "Medium"), ("Geometric, back", "Blackwork", "Large"), ("Flash: snake & dagger", "Traditional", "Small")]
r = 4
for d0 in range(330, -30, -1):
    d = today - dt.timedelta(days=d0)
    if d.weekday() in (0, 6): continue
    for _ in range(random.choices([0, 1, 2], [3, 5, 2])[0]):
        de = random.choice(designs); c = random.choice(clients); hrs = {"Small": random.choice([1, 1.5, 2]), "Medium": random.choice([3, 4]), "Large": random.choice([5, 6])}[de[2]]
        bk[f"A{r}"] = d; bk[f"B{r}"] = c; bk[f"C{r}"], bk[f"D{r}"], bk[f"E{r}"] = de; bk[f"F{r}"] = hrs; bk[f"G{r}"] = 120
        if de[0].startswith("Flash"): bk[f"H{r}"] = 150; bk[f"G{r}"] = None
        bk[f"J{r}"] = 50 if de[2] == "Small" else 100; bk[f"K{r}"] = "Yes"; bk[f"O{r}"] = 1 if de[2] != "Large" else random.choice([1, 2, 3])
        if d > today: bk[f"N{r}"] = "Booked"; bk[f"K{r}"] = "Yes" if random.random() < 0.8 else ""
        else:
            bk[f"N{r}"] = random.choices(["Done", "No-show", "Rescheduled"], [30, 1, 1])[0]
            if bk[f"N{r}"].value == "Done": bk[f"M{r}"] = random.choice([0, 0, 10, 20, 30]); bk[f"P{r}"] = "Yes"; bk[f"Q{r}"] = "Yes" if random.random() < 0.95 else ""
        r += 1
dv(bk, '"Fine line,Traditional,Neo-traditional,Japanese,Blackwork,Realism,Lettering,Watercolour,Other"', "D4:D6000"); dv(bk, '"Small,Medium,Large"', "E4:E6000"); dv(bk, '"Yes"', "K4:K6000"); dv(bk, '"Yes"', "P4:Q6000")
dv(bk, '"Enquiry,Booked,Done,No-show,Rescheduled,Cancelled"', "N4:N6000")
for rr in range(4, 6001):
    bk[f"A{rr}"].number_format = "ddd dd mmm yy"
    bk[f"I{rr}"] = f'=IF(B{rr}="","",IF(N(H{rr})>0,H{rr},N(F{rr})*N(G{rr})))'
    bk[f"L{rr}"] = f'=IF(OR(B{rr}="",N{rr}="Cancelled"),"",IF(N{rr}="No-show",0,I{rr}-IF(K{rr}="Yes",N(J{rr}),0)))'
    for x in "GHIJLM": bk[f"{x}{rr}"].number_format = M
for s_, col in [("Done", "D3F9D8"), ("Booked", "D0EBFF"), ("No-show", "FFC9C9"), ("Enquiry", "FFF3BF"), ("Rescheduled", "E9ECEF")]:
    bk.conditional_formatting.add("N4:N6000", CellIsRule(operator="equal", formula=[f'"{s_}"'], fill=PatternFill("solid", fgColor=col)))
bk.conditional_formatting.add("K4:K6000", FormulaRule(formula=['AND($N4="Booked",$K4<>"Yes")'], fill=PatternFill("solid", fgColor="FFD8A8")))
bk.conditional_formatting.add("P4:P6000", FormulaRule(formula=['AND($N4="Done",$P4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
bk.freeze_panes = "C4"
cl = wb.create_sheet("Clients", 1); title(cl, "Clients", "Type a name to see their history. Allergies and skin notes stay here.")
header(cl, ["Client", "Phone / Instagram", "Age verified", "Allergies / skin notes", "Sessions", "Spent", "Tips", "Last visit", "Next booking"], [16, 18, 12, 26, 9, 11, 9, 11, 12], freeze=False)
for i, c in enumerate(clients): cl[f"A{4 + i}"] = c; cl[f"C{4 + i}"] = "Yes"
cl["D6"] = "Latex allergy: use nitrile"; cl["D9"] = "Keloid history, test spot first"
for rr in range(4, 501):
    cl[f"E{rr}"] = f'=IF(A{rr}="","",COUNTIFS(Bookings!$B$4:$B$6000,A{rr},Bookings!$N$4:$N$6000,"Done"))'; cl[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS(Bookings!$I$4:$I$6000,Bookings!$B$4:$B$6000,A{rr},Bookings!$N$4:$N$6000,"Done"))'
    cl[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS(Bookings!$M$4:$M$6000,Bookings!$B$4:$B$6000,A{rr}))'
    cl[f"H{rr}"] = f'=IF(OR(A{rr}="",N(E{rr})=0),"",_xlfn.MAXIFS(Bookings!$A$4:$A$6000,Bookings!$B$4:$B$6000,A{rr},Bookings!$N$4:$N$6000,"Done"))'
    cl[f"I{rr}"] = f'=IF(OR(A{rr}="",COUNTIFS(Bookings!$B$4:$B$6000,A{rr},Bookings!$N$4:$N$6000,"Booked")=0),"",_xlfn.MINIFS(Bookings!$A$4:$A$6000,Bookings!$B$4:$B$6000,A{rr},Bookings!$N$4:$N$6000,"Booked"))'
    for x in "FG": cl[f"{x}{rr}"].number_format = M
    for x in "HI": cl[f"{x}{rr}"].number_format = "dd mmm yy"
dv(cl, '"Yes,No"', "C4:C500")
cl.conditional_formatting.add("D4:D500", FormulaRule(formula=['$D4<>""'], font=Font(bold=True, color="C0392B")))
su = wb.create_sheet("Supplies", 2); title(su, "Supplies & studio costs", "Ink, needles, gloves, booth rent, licences and insurance.")
header(su, ["Date", "Item", "Category", "Amount"], [11, 28, 16, 10])
for rr_, (it, cat, amt, dd) in enumerate([("Booth rent", "Rent", 600, 330), ("Cartridge needles (box)", "Needles", 85, 320), ("Black ink 8oz", "Ink", 40, 300), ("Gloves, wrap, barrier film", "Hygiene", 70, 280), ("Booth rent", "Rent", 600, 300),
                                           ("Second-skin bandage", "Aftercare", 55, 250), ("Insurance (yearly)", "Insurance", 380, 240), ("Booth rent", "Rent", 600, 270), ("Colour ink set", "Ink", 160, 150), ("Booth rent", "Rent", 600, 30)], 4):
    su[f"A{rr_}"] = today - dt.timedelta(days=dd); su[f"B{rr_}"], su[f"C{rr_}"], su[f"D{rr_}"] = it, cat, amt
dv(su, '"Rent,Ink,Needles,Hygiene,Aftercare,Equipment,Insurance,Licence,Marketing,Other"', "C4:C3000")
for rr in range(4, 3001): su[f"A{rr}"].number_format = "dd mmm yy"; su[f"D{rr}"].number_format = M
se = wb.create_sheet("Settings"); title(se, "Settings", "")
inputs(se, [("Studio commission %", 0, "0%"), ("Monthly income goal", 5000, M), ("Tax set-aside %", 0.25, "0%")], start=4)
se["A8"] = "Studio commission: if you pay the shop a % instead of booth rent, set it here; it's taken off income on the Dashboard."; se["A8"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Tattoo Dashboard", "Pick a year. Only Done sessions count as income.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="E9ECEF"); db["A3"].font = Font(bold=True)
YB = 'Bookings!$A$4:$A$6000,">="&DATE($B$3,1,1),Bookings!$A$4:$A$6000,"<"&DATE($B$3+1,1,1)'; YS = 'Supplies!$A$4:$A$3000,">="&DATE($B$3,1,1),Supplies!$A$4:$A$3000,"<"&DATE($B$3+1,1,1)'
kpis(db, [("Sessions done", f'=COUNTIFS({YB},Bookings!$N$4:$N$6000,"Done")', "0"), ("Hours tattooing", f'=SUMIFS(Bookings!$F$4:$F$6000,{YB},Bookings!$N$4:$N$6000,"Done")', "0.0"), ("Income", f'=SUMIFS(Bookings!$I$4:$I$6000,{YB},Bookings!$N$4:$N$6000,"Done")', M),
          ("Tips", f'=SUMIFS(Bookings!$M$4:$M$6000,{YB})', M), ("Kept no-show deposits", f'=SUMIFS(Bookings!$J$4:$J$6000,{YB},Bookings!$N$4:$N$6000,"No-show",Bookings!$K$4:$K$6000,"Yes")', M),
          ("Studio commission", "=B7*Settings!B4", M), ("Supplies & studio costs", f"=SUMIFS(Supplies!$D$4:$D$3000,{YS})", M), ("Profit", "=B7+B8+B9-B10-B11", M), ("Profit per tattoo hour", "=IFERROR(B12/B6,0)", M),
          ("Tax to set aside", "=MAX(B12,0)*Settings!B6", M), ("Deposits held (upcoming)", '=SUMIFS(Bookings!J4:J6000,Bookings!N4:N6000,"Booked",Bookings!K4:K6000,"Yes")', M),
          ("Booked sessions ahead", '=COUNTIFS(Bookings!N4:N6000,"Booked",Bookings!A4:A6000,">="&TODAY())', "0"), ("Booked out until", '=IFERROR(1/(1/_xlfn.MAXIFS(Bookings!A4:A6000,Bookings!N4:N6000,"Booked")),"No bookings")', "dd mmm yyyy"),
          ("No-show rate", f'=IFERROR(COUNTIFS({YB},Bookings!$N$4:$N$6000,"No-show")/(B5+COUNTIFS({YB},Bookings!$N$4:$N$6000,"No-show")),0)', "0.0%"), ("Most popular style", '=IFERROR(INDEX(D22:D30,MATCH(MAX(E22:E30),E22:E30,0)),"")', "@")], start=5, wa=28, wb_=18)
db["B12"].font = Font(bold=True, size=13, color=C)
db["D21"] = "Style"; db["E21"] = "Sessions"; db["F21"] = "Income"
for c in "DEF": db[f"{c}21"].font = Font(bold=True)
for i, s_ in enumerate(["Fine line", "Traditional", "Neo-traditional", "Japanese", "Blackwork", "Realism", "Lettering", "Watercolour", "Other"]):
    rr = 22 + i; db[f"D{rr}"] = s_; db[f"E{rr}"] = f'=COUNTIFS(Bookings!$D$4:$D$6000,D{rr},{YB},Bookings!$N$4:$N$6000,"Done")'; db[f"F{rr}"] = f'=SUMIFS(Bookings!$I$4:$I$6000,Bookings!$D$4:$D$6000,D{rr},{YB},Bookings!$N$4:$N$6000,"Done")'; db[f"F{rr}"].number_format = M
months_table(db, 22, [("Income", M, "SUMIFS(Bookings!$I$4:$I$6000,Bookings!$A$4:$A$6000,\">=\"&{m1},Bookings!$A$4:$A$6000,\"<\"&{m2},Bookings!$N$4:$N$6000,\"Done\")")])
db.column_dimensions["D"].width = 16
bc = BarChart(); bc.title = "Income by month"; bc.height = 7; bc.width = 15
bc.add_data(Reference(db, min_col=2, min_row=22, max_row=34), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=23, max_row=34)); db.add_chart(bc, "H3")
pc = PieChart(); pc.title = "Income by style"; pc.height = 8; pc.width = 12
pc.add_data(Reference(db, min_col=6, min_row=21, max_row=30), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=22, max_row=30)); db.add_chart(pc, "H18")
howto(wb, C, ["1. Bookings: date, client, design and placement, style, size, hours and hourly rate (or a flat fee for flash). Price and balance after the deposit fill in. Add tips, status, session number and tick consent form and aftercare.",
              "2. Colours: orange = booked without a deposit; red = done but no consent form on file; red status = no-show.",
              "3. Clients: contact, age verified and allergies or skin notes (shown in red). Sessions, spend, tips, last visit and next booking fill in.",
              "4. Supplies: ink, needles, hygiene, booth rent, insurance and licences. Settings: studio commission %, monthly goal and tax set-aside.",
              "5. Dashboard: sessions, hours, income, tips, kept deposits, costs, profit, profit per hour, tax, deposits held, how far ahead you're booked, no-show rate and most popular style, with charts. Delete the sample data first."])
wb.save(OUT / "Tattoo-Artist-Booking-Tracker.xlsx")
print("built 5")
