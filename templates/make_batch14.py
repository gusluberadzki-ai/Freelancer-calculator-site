"""Round 19 spreadsheet products into products/. Run: python3 make_batch14.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(19)
def kpis(ws, rows, start=4, wa=28, wb_=14):
    for r, (a, f, nf_) in enumerate(rows, start):
        ws[f"A{r}"] = a; ws[f"B{r}"] = f; ws[f"B{r}"].number_format = nf_; ws[f"A{r}"].font = Font(bold=True); ws[f"B{r}"].fill = SOFT
    ws.column_dimensions["A"].width = wa; ws.column_dimensions["B"].width = wb_
def inputs(ws, rows, start=4, color="DBE4FF"):
    for r, (n, v, f) in enumerate(rows, start):
        ws[f"A{r}"] = n; ws[f"A{r}"].font = Font(bold=True)
        if v is not None: ws[f"B{r}"] = v; ws[f"B{r}"].fill = PatternFill("solid", fgColor=color)
        if f: ws[f"B{r}"].number_format = f

# 1. Hours & overtime pay tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Pay settings", "Your pay rate and overtime rules. Change the blue cells.")
inputs(st, [("Hourly rate", 16.5, M), ("Overtime after (hours per day)", 8, "0.0"), ("Overtime after (hours per week)", 40, "0.0"), ("Overtime multiplier", 1.5, "0.00x"),
            ("Weekend / holiday multiplier", 1.5, "0.00x"), ("Night shift extra per hour", 1.5, M), ("Night hours start", dt.time(22, 0), "hh:mm"), ("Estimated tax & deductions", 0.22, "0%")], color="D0EBFF")
st.column_dimensions["A"].width = 32; st.column_dimensions["B"].width = 12
st["A13"] = "Overtime is counted per day or per week, whichever gives more overtime hours that week."; st["A13"].font = Font(italic=True, color="777777")
sh = wb.create_sheet("Shifts", 0); title(sh, "Shifts", "One row per shift. Hours, overtime and pay are worked out.")
header(sh, ["Date", "Day", "Start", "End", "Unpaid break (min)", "Weekend / holiday?", "Hours", "Daily OT hours", "Night hours", "Week start", "Base pay", "OT + premiums", "Gross pay", "Notes"], [11, 6, 8, 8, 10, 11, 8, 9, 9, 11, 10, 11, 11, 20])
r = 4; d = today - dt.timedelta(days=55)
while d <= today:
    if d.weekday() < 5 or random.random() < 0.3:
        s = random.choice([7, 8, 9, 14, 22]); ln = random.choice([8, 8, 9, 10, 8.5])
        sh[f"A{r}"] = d; sh[f"C{r}"] = dt.time(s, 0); e = (s + ln) % 24; sh[f"D{r}"] = dt.time(int(e), int((e % 1) * 60)); sh[f"E{r}"] = 30; sh[f"F{r}"] = "Yes" if d.weekday() >= 5 else "No"; r += 1
    d += dt.timedelta(days=1)
dv(sh, '"Yes,No"', "F4:F3000")
for r in range(4, 3001):
    sh[f"A{r}"].number_format = "dd mmm yy"; sh[f"C{r}"].number_format = sh[f"D{r}"].number_format = "hh:mm"
    sh[f"B{r}"] = f'=IF(A{r}="","",CHOOSE(WEEKDAY(A{r},2),"Mon","Tue","Wed","Thu","Fri","Sat","Sun"))'
    sh[f"G{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",MAX(0,MOD(D{r}-C{r},1)*24-N(E{r})/60))'
    sh[f"H{r}"] = f'=IF(G{r}="","",MAX(0,G{r}-Settings!$B$5))'
    # night hours: overlap of shift with [night start, 6:00 next day]
    sh[f"I{r}"] = (f'=IF(G{r}="","",MAX(0,MIN(IF(D{r}<C{r},D{r}+1,D{r}),1+6/24)-MAX(C{r},Settings!$B$10))*24+MAX(0,MIN(IF(D{r}<C{r},D{r}+1,D{r}),6/24)-C{r})*24)')
    sh[f"J{r}"] = f'=IF(A{r}="","",A{r}-WEEKDAY(A{r},2)+1)'
    sh[f"K{r}"] = f'=IF(G{r}="","",G{r}*Settings!$B$4)'
    sh[f"L{r}"] = f'=IF(G{r}="","",IF(F{r}="Yes",G{r}*Settings!$B$4*(Settings!$B$8-1),H{r}*Settings!$B$4*(Settings!$B$7-1))+I{r}*Settings!$B$9)'
    sh[f"M{r}"] = f'=IF(G{r}="","",K{r}+L{r})'
    sh[f"J{r}"].number_format = "dd mmm yy"
    for c in "GHI": sh[f"{c}{r}"].number_format = "0.00"
    for c in "KLM": sh[f"{c}{r}"].number_format = M
sh.conditional_formatting.add("H4:H3000", CellIsRule(operator="greaterThan", formula=["0"], font=Font(bold=True, color="E8590C")))
sh.conditional_formatting.add("A4:N3000", FormulaRule(formula=['$F4="Yes"'], fill=PatternFill("solid", fgColor="E7F5FF")))
sh.freeze_panes = "C4"
wk = wb.create_sheet("Weeks", 1); title(wk, "Weekly totals", "Weekly overtime is added when you go over the weekly limit (beyond daily overtime already paid).")
header(wk, ["Week starting", "Shifts", "Hours", "Daily OT hours", "Extra weekly OT hours", "Gross pay", "Est. take-home"], [14, 9, 10, 13, 15, 12, 13])
for i in range(16):
    r = 4 + i; wk[f"A{r}"] = f"=TODAY()-WEEKDAY(TODAY(),2)+1-7*{15 - i}"; wk[f"A{r}"].number_format = "ddd dd mmm yy"
    wk[f"B{r}"] = f"=COUNTIF(Shifts!$J$4:$J$3000,A{r})"; wk[f"C{r}"] = f"=SUMIFS(Shifts!$G$4:$G$3000,Shifts!$J$4:$J$3000,A{r})"; wk[f"D{r}"] = f"=SUMIFS(Shifts!$H$4:$H$3000,Shifts!$J$4:$J$3000,A{r})"
    wk[f"E{r}"] = f"=MAX(0,C{r}-Settings!$B$6-D{r})"
    wk[f"F{r}"] = f"=SUMIFS(Shifts!$M$4:$M$3000,Shifts!$J$4:$J$3000,A{r})+E{r}*Settings!$B$4*(Settings!$B$7-1)"; wk[f"G{r}"] = f"=F{r}*(1-Settings!$B$11)"
    for c in "CDE": wk[f"{c}{r}"].number_format = "0.00"
    for c in "FG": wk[f"{c}{r}"].number_format = M
wk.conditional_formatting.add("C4:C19", FormulaRule(formula=["C4>Settings!$B$6"], font=Font(bold=True, color="E8590C")))
bc = BarChart(); bc.title = "Hours per week"; bc.height = 7; bc.width = 18; bc.legend = None
bc.add_data(Reference(wk, min_col=3, min_row=3, max_row=19), titles_from_data=True); bc.set_categories(Reference(wk, min_col=1, min_row=4, max_row=19)); wk.add_chart(bc, "I3")
sm = wb.create_sheet("Summary", 0); title(sm, "Pay Summary", "This week, this month and a pay check against your payslip.")
kpis(sm, [("Hours this week", "=Weeks!C19", "0.00"), ("Gross pay this week", "=Weeks!F19", M), ("Hours this month", '=SUMIFS(Shifts!G4:G3000,Shifts!A4:A3000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))', "0.00"),
          ("Gross pay this month (excl. weekly OT)", '=SUMIFS(Shifts!M4:M3000,Shifts!A4:A3000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1))', M), ("Overtime hours (last 16 weeks)", "=SUM(Weeks!D4:E19)", "0.00"),
          ("Average hours per week", '=IFERROR(AVERAGEIF(Weeks!B4:B19,">0",Weeks!C4:C19),0)', "0.0"), ("Average gross per week", '=IFERROR(AVERAGEIF(Weeks!B4:B19,">0",Weeks!F4:F19),0)', M),
          ("Effective hourly rate (with OT & premiums)", "=IFERROR(SUM(Weeks!F4:F19)/SUM(Weeks!C4:C19),0)", M)], start=4, wa=40)
sm["B5"].font = Font(bold=True, size=13, color=C)
sm["A14"] = "PAYSLIP CHECK"; sm["A14"].font = Font(bold=True, color=C)
inputs(sm, [("Pay period from", today - dt.timedelta(days=14), "dd mmm yy"), ("Pay period to", today - dt.timedelta(days=1), "dd mmm yy"), ("Gross pay on your payslip", 1830, M)], start=15, color="D0EBFF")
for r, (a, f, nf_) in enumerate([("Gross pay by your records", '=SUMIFS(Shifts!M4:M3000,Shifts!A4:A3000,">="&B15,Shifts!A4:A3000,"<="&B16)', M), ("Difference", "=B17-B18", M),
                                 ("Result", '=IF(ABS(B19)<1,"Matches ✓",IF(B19<0,"Payslip is "&TEXT(-B19,"0.00")&" short: ask payroll","Payslip is "&TEXT(B19,"0.00")&" more than your records"))', "@")], 18):
    sm[f"A{r}"] = a; sm[f"A{r}"].font = Font(bold=True); sm[f"B{r}"] = f; sm[f"B{r}"].number_format = nf_; sm[f"B{r}"].fill = SOFT
sm.column_dimensions["B"].width = 40
sm["A22"] = "Weekly overtime beyond daily overtime is only in the Weeks tab. Tax is a rough estimate."; sm["A22"].font = Font(italic=True, color="777777")
howto(wb, C, ["1. Settings: your hourly rate, when overtime starts (per day and per week), the overtime and weekend multipliers, any night-shift extra and a rough tax rate.",
              "2. Shifts: date, start, end, unpaid break and whether it's a weekend or holiday. Hours, overtime, night hours and pay are worked out. Overnight shifts are fine.",
              "3. Weeks: the last 16 weeks with hours, overtime (daily plus any extra weekly overtime), gross pay and estimated take-home, with a chart.",
              "4. Summary: this week and month, averages, your effective hourly rate, and a payslip check that compares your records with what you were paid.",
              "5. For hourly workers, nurses, carers, retail and hospitality staff. Delete the sample shifts first."])
wb.save(OUT / "Hours-Overtime-Pay-Tracker.xlsx")

# 2. GPA calculator
C = "5F3DC4"; title, header = kit(C); wb = Workbook(); sc = wb.active; sc.title = "Scale"
title(sc, "Grade scale", "Letter grades and grade points. Edit to match your school (a 4.0 scale is set up).")
header(sc, ["Letter", "Grade points", "Min %"], [10, 13, 10], freeze=False)
for r, (l, p, m) in enumerate([("A+", 4.0, 97), ("A", 4.0, 93), ("A-", 3.7, 90), ("B+", 3.3, 87), ("B", 3.0, 83), ("B-", 2.7, 80), ("C+", 2.3, 77), ("C", 2.0, 73), ("C-", 1.7, 70), ("D+", 1.3, 67), ("D", 1.0, 63), ("D-", 0.7, 60), ("F", 0.0, 0)], 4):
    sc[f"A{r}"], sc[f"B{r}"], sc[f"C{r}"] = l, p, m; sc[f"B{r}"].number_format = "0.0"
co = wb.create_sheet("Courses", 0); title(co, "Courses", "One row per course. Enter a letter grade, or a % and the letter is found for you.")
header(co, ["Term", "Course", "Credits", "Grade %", "Letter (or leave blank)", "Final letter", "Grade points", "Quality points", "Counts in GPA?", "Type"], [12, 26, 8, 9, 12, 10, 11, 12, 11, 12])
terms = ["Fall Y1", "Spring Y1", "Fall Y2", "Spring Y2"]; courses = ["Calculus I", "English Composition", "Intro to Psychology", "Biology I", "History of Art", "Statistics", "Chemistry", "Spanish I", "Microeconomics", "Physics", "Data Structures", "Philosophy", "Spanish II", "Sociology", "Linear Algebra", "Creative Writing"]
r = 4
for i, c in enumerate(courses):
    co[f"A{r}"] = terms[i // 4]; co[f"B{r}"] = c; co[f"C{r}"] = random.choice([3, 3, 4, 4, 2]); co[f"I{r}"] = "Yes"; co[f"J{r}"] = random.choice(["Core", "Major", "Elective"])
    if i % 3 == 0: co[f"E{r}"] = random.choice(["A", "A-", "B+", "B"])
    else: co[f"D{r}"] = random.randint(78, 98)
    r += 1
dv(co, "=Scale!$A$4:$A$20", "E4:E500"); dv(co, '"Yes,No"', "I4:I500"); dv(co, '"Core,Major,Elective,Honors,AP"', "J4:J500")
for r in range(4, 501):
    co[f"F{r}"] = f'=IF(B{r}="","",IF(E{r}<>"",E{r},IF(D{r}="","",INDEX(Scale!$A$4:$A$20,MATCH(1,INDEX((Scale!$C$4:$C$20<=D{r})*(Scale!$C$4:$C$20<>""),0),0)))))'
    co[f"G{r}"] = f'=IF(OR(F{r}="",F{r}="0"),"",IFERROR(VLOOKUP(F{r},Scale!$A$4:$B$20,2,FALSE),""))'
    co[f"H{r}"] = f'=IF(OR(G{r}="",I{r}="No"),"",G{r}*C{r})'; co[f"G{r}"].number_format = "0.0"; co[f"H{r}"].number_format = "0.0"
co.conditional_formatting.add("G4:G500", ColorScaleRule(start_type="num", start_value=0, start_color="FFC9C9", mid_type="num", mid_value=2.5, mid_color="FFF3BF", end_type="num", end_value=4, end_color="D3F9D8"))
gp = wb.create_sheet("GPA", 0); title(gp, "GPA Summary", "Cumulative and term GPA, plus what you need to reach your goal.")
inputs(gp, [("Target cumulative GPA", 3.6, "0.00"), ("Credits still to take", 60, "0")], color="E5DBFF")
Q = 'Courses!$H$4:$H$500'; CR = 'Courses!$C$4:$C$500'
kpis(gp, [("Cumulative GPA", f'=IFERROR(SUM({Q})/SUMIFS({CR},{Q},"<>"),0)', "0.00"), ("Credits counted", f'=SUMIFS({CR},{Q},"<>")', "0"), ("Quality points", f"=SUM({Q})", "0.0"),
          ("Major GPA", f'=IFERROR(SUMIFS({Q},Courses!$J$4:$J$500,"Major")/SUMIFS({CR},{Q},"<>",Courses!$J$4:$J$500,"Major"),"")', "0.00"),
          ("GPA needed in remaining credits", '=IFERROR((B4*(B8+B5)-B9)/B5,"")', "0.00"),
          ("Is the target reachable?", f'=IF(B11="","",IF(B11<=MAX(Scale!B4:B20),IF(B11<=0,"Already secured ✓","Yes, average "&TEXT(B11,"0.00")&" or better"),"Not on this scale; consider a lower target"))', "@"),
          ("Best term", '=IFERROR(INDEX(A17:A26,MATCH(_xlfn.AGGREGATE(14,6,C17:C26,1),C17:C26,0)),"")', "@")], start=7, wa=34, wb_=34)
gp["B7"].font = Font(bold=True, size=16, color=C)
header(gp, ["Term", "Credits", "Term GPA", "Cumulative to date"], [34, 10, 12, 18], row=16, freeze=False)
for i in range(10):
    r = 17 + i; gp[f"A{r}"] = terms[i] if i < len(terms) else None
    gp[f"B{r}"] = f'=IF(A{r}="","",SUMIFS({CR},Courses!$A$4:$A$500,A{r},{Q},"<>"))'
    gp[f"C{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),NA(),SUMIFS({Q},Courses!$A$4:$A$500,A{r})/B{r})'
    gp[f"D{r}"] = f'=IF(OR(A{r}="",N(B{r})=0),NA(),SUMPRODUCT(SUMIFS({Q},Courses!$A$4:$A$500,$A$17:A{r}))/SUM($B$17:B{r}))'
    gp[f"C{r}"].number_format = gp[f"D{r}"].number_format = "0.00"
gp.conditional_formatting.add("C17:D26", FormulaRule(formula=["ISNA(C17)"], font=Font(color="FFFFFF")))
lc = LineChart(); lc.title = "GPA by term"; lc.height = 7; lc.width = 16
lc.add_data(Reference(gp, min_col=3, max_col=4, min_row=16, max_row=20), titles_from_data=True); lc.set_categories(Reference(gp, min_col=1, min_row=17, max_row=20)); lc.y_axis.scaling.min = 2; lc.y_axis.scaling.max = 4; gp.add_chart(lc, "F3")
wi = wb.create_sheet("What if", 2); title(wi, "What if?", "Try grades for next term's courses and see your new GPA.")
header(wi, ["Planned course", "Credits", "Expected letter", "Points"], [26, 9, 14, 10])
for r, (c, cr, l) in enumerate([("Organic Chemistry", 4, "B+"), ("Research Methods", 3, "A-"), ("Elective", 3, "A"), ("Seminar", 2, "A")], 4):
    wi[f"A{r}"], wi[f"B{r}"], wi[f"C{r}"] = c, cr, l
dv(wi, "=Scale!$A$4:$A$20", "C4:C13")
for r in range(4, 14): wi[f"D{r}"] = f'=IF(OR(C{r}="",B{r}=""),"",VLOOKUP(C{r},Scale!$A$4:$B$20,2,FALSE)*B{r})'
for r, (a, f) in enumerate([("Term GPA", '=IFERROR(SUM(D4:D13)/SUMIFS(B4:B13,D4:D13,"<>"),"")'), ("New cumulative GPA", '=IFERROR((GPA!B9+SUM(D4:D13))/(GPA!B8+SUMIFS(B4:B13,D4:D13,"<>")),"")'), ("Change", '=IFERROR(B16-GPA!B7,"")')], 15):
    wi[f"A{r}"] = a; wi[f"A{r}"].font = Font(bold=True); wi[f"B{r}"] = f; wi[f"B{r}"].number_format = "+0.00;-0.00" if a == "Change" else "0.00"; wi[f"B{r}"].fill = SOFT
wi["B16"].font = Font(bold=True, size=13, color=C)
howto(wb, C, ["1. Scale: the 4.0 scale is set up with letter grades, points and minimum percentages. Change it to match your school, or for weighted honors/AP points.",
              "2. Courses: one row per course with term, credits and either a percentage or a letter grade. The final letter, grade points and quality points fill in. Set 'Counts in GPA?' to No for pass/fail courses.",
              "3. GPA: cumulative GPA, major GPA, GPA by term with a chart, and the average you need in your remaining credits to hit your target.",
              "4. What if: enter next term's planned courses and expected grades to see your new cumulative GPA. Delete the sample courses first."])
wb.save(OUT / "GPA-Calculator.xlsx")

# 3. Club membership & dues tracker
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); mb = wb.active; mb.title = "Members"
title(mb, "Members", "Membership type sets the fee. Renewal date and status update automatically.")
header(mb, ["Member no.", "Name", "Email", "Phone", "Membership type", "Joined", "Last renewed", "Renewal due", "Fee", "Paid this year", "Owed", "Status", "Gift Aid / notes"], [10, 18, 24, 13, 15, 11, 12, 12, 9, 12, 9, 13, 18])
types = [("Adult", 60, 12), ("Concession", 35, 12), ("Family", 95, 12), ("Junior", 20, 12), ("Life", 0, 1200)]
names = ["Alice Brown", "Ben Carter", "Chen Li", "Diana Ross", "Ed Murphy", "Fatima Khan", "George Hill", "Hana Sato", "Ian Wood", "Jade Patel", "Kofi Mensah", "Laura Green", "Max Novak", "Nina Rossi", "Omar Aziz", "Pia Larsen", "Quinn Walsh", "Rosa Diaz"]
for r, n in enumerate(names, 4):
    t = random.choice(types[:4] + [types[0], types[0]]) if n != "George Hill" else types[4]
    mb[f"A{r}"] = f"M{r - 3:03d}"; mb[f"B{r}"] = n; mb[f"C{r}"] = n.split()[0].lower() + "@example.com"; mb[f"E{r}"] = t[0]; mb[f"F{r}"] = today - dt.timedelta(days=random.randint(200, 2500))
    mb[f"G{r}"] = today - dt.timedelta(days=random.randint(20, 400))
dv(mb, "=Types!$A$4:$A$13", "E4:E1000")
for r in range(4, 1001):
    mb[f"H{r}"] = f'=IF(OR(B{r}="",G{r}=""),"",EDATE(G{r},IFERROR(VLOOKUP(E{r},Types!$A$4:$C$13,3,FALSE),12)))'
    mb[f"I{r}"] = f'=IF(B{r}="","",IFERROR(VLOOKUP(E{r},Types!$A$4:$B$13,2,FALSE),0))'
    mb[f"J{r}"] = f'=IF(B{r}="","",SUMIFS(Payments!$D$4:$D$5000,Payments!$B$4:$B$5000,B{r},Payments!$A$4:$A$5000,">="&DATE(YEAR(TODAY()),1,1)))'
    mb[f"K{r}"] = f'=IF(B{r}="","",IF(L{r}="Lapsed",I{r},0))'
    mb[f"L{r}"] = f'=IF(B{r}="","",IF(H{r}="","No renewal date",IF(H{r}<TODAY(),"Lapsed",IF(H{r}-TODAY()<=30,"Due soon","Current"))))'
    for c in "FGH": mb[f"{c}{r}"].number_format = "dd mmm yy"
    for c in "IJK": mb[f"{c}{r}"].number_format = M
for s, col in [("Lapsed", "FFC9C9"), ("Due soon", "FFF3BF"), ("Current", "D3F9D8")]:
    mb.conditional_formatting.add("L4:L1000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
mb.freeze_panes = "C4"
ty = wb.create_sheet("Types", 1); title(ty, "Membership types", "Fee and how many months a renewal lasts.")
header(ty, ["Type", "Fee", "Months", "Members", "Yearly value"], [16, 10, 10, 10, 12], freeze=False)
for r, (a, b, c) in enumerate(types, 4): ty[f"A{r}"], ty[f"B{r}"], ty[f"C{r}"] = a, b, c
for r in range(4, 14):
    ty[f"D{r}"] = f'=IF(A{r}="","",COUNTIF(Members!$E$4:$E$1000,A{r}))'; ty[f"E{r}"] = f'=IF(OR(A{r}="",N(C{r})=0),"",D{r}*B{r}*12/MIN(12,C{r}))'
    ty[f"B{r}"].number_format = ty[f"E{r}"].number_format = M
py = wb.create_sheet("Payments", 2); title(py, "Payments", "Record each payment. Tick 'Renewal' to update the member's renewal date by hand on the Members tab.")
header(py, ["Date", "Member", "What for", "Amount", "Method", "Receipt no.", "Notes"], [11, 18, 16, 10, 13, 11, 20])
r = 4
for mr in range(4, 4 + len(names)):
    if random.random() < 0.8:
        py[f"A{r}"] = mb[f"G{mr}"].value; py[f"B{r}"] = mb[f"B{mr}"].value; py[f"C{r}"] = "Membership"; py[f"D{r}"] = dict((a, b) for a, b, c in types)[mb[f"E{mr}"].value]; py[f"E{r}"] = random.choice(["Bank transfer", "Card", "Cash"]); py[f"F{r}"] = f"R{r - 3:04d}"; r += 1
for k in range(8):
    py[f"A{r}"] = today - dt.timedelta(days=random.randint(5, 300)); py[f"B{r}"] = random.choice(names); py[f"C{r}"] = random.choice(["Event ticket", "Kit / merchandise", "Donation"]); py[f"D{r}"] = random.choice([10, 15, 25]); py[f"E{r}"] = "Card"; r += 1
dv(py, "=Members!$B$4:$B$1000", "B4:B5000"); dv(py, '"Membership,Event ticket,Kit / merchandise,Donation,Other"', "C4:C5000"); dv(py, '"Bank transfer,Card,Cash,Cheque,Other"', "E4:E5000")
for r in range(4, 5001): py[f"A{r}"].number_format = "dd mmm yy"; py[f"D{r}"].number_format = M
sm = wb.create_sheet("Summary", 0); title(sm, "Membership Summary", "Pick a year for income figures.")
sm["A3"] = "Year"; sm["B3"] = y; sm["B3"].fill = PatternFill("solid", fgColor="D3F9D8"); sm["A3"].font = Font(bold=True)
YP = 'Payments!$A$4:$A$5000,">="&DATE($B$3,1,1),Payments!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(sm, [("Total members", '=COUNTA(Members!B4:B1000)', "0"), ("Current", '=COUNTIF(Members!L4:L1000,"Current")', "0"), ("Due in next 30 days", '=COUNTIF(Members!L4:L1000,"Due soon")', "0"),
          ("Lapsed", '=COUNTIF(Members!L4:L1000,"Lapsed")', "0"), ("Retention (current + due ÷ total)", "=IFERROR((B6+B7)/B5,0)", "0%"), ("Money owed by lapsed members", "=SUM(Members!K4:K1000)", M),
          ("Income this year", f"=SUMIFS(Payments!$D$4:$D$5000,{YP})", M), ("Of which membership fees", f'=SUMIFS(Payments!$D$4:$D$5000,{YP},Payments!$C$4:$C$5000,"Membership")', M),
          ("New members this year", '=COUNTIFS(Members!F4:F1000,">="&DATE($B$3,1,1),Members!F4:F1000,"<"&DATE($B$3+1,1,1))', "0")], start=5, wa=34)
sm["B5"].font = Font(bold=True, size=13, color=C)
header(sm, ["Status", "Members"], [34, 12], row=16, freeze=False)
for i, s in enumerate(["Current", "Due soon", "Lapsed"]): sm[f"A{17 + i}"] = s; sm[f"B{17 + i}"] = f'=COUNTIF(Members!$L$4:$L$1000,A{17 + i})'
pc = PieChart(); pc.title = "Membership status"; pc.height = 7; pc.width = 11
pc.add_data(Reference(sm, min_col=2, min_row=16, max_row=19), titles_from_data=True); pc.set_categories(Reference(sm, min_col=1, min_row=17, max_row=19)); sm.add_chart(pc, "D3")
header(sm, ["Renewals due", "Name", "Due"], [34, 12, 12], row=22, freeze=False)
sm["A22"] = "Next renewals"
for i in range(10):
    r = 23 + i
    sm[f"C{r}"] = f'=IFERROR(SMALL(Members!$H$4:$H$1000,COUNTIF(Members!$H$4:$H$1000,"<"&TODAY())+{i + 1}),"")'; sm[f"C{r}"].number_format = "dd mmm yy"
    sm[f"A{r}"] = f'=IF(C{r}="","",INDEX(Members!$B$4:$B$1000,_xlfn.AGGREGATE(15,6,(ROW(Members!$H$4:$H$1000)-3)/(Members!$H$4:$H$1000=C{r}),COUNTIF($C$23:C{r},C{r}))))'
    sm[f"B{r}"] = f'=IF(A{r}="","",INDEX(Members!$E$4:$E$1000,MATCH(A{r},Members!$B$4:$B$1000,0)))'
howto(wb, C, ["1. Types: membership types with the fee and how many months a renewal lasts (12 for yearly; a large number for life members).",
              "2. Members: name, contact details, type, join date and the date they last renewed. Renewal due date, fee and status (Current, Due soon, Lapsed) fill in automatically. Update 'Last renewed' when someone pays.",
              "3. Payments: record membership fees, event tickets, kit and donations with receipt numbers.",
              "4. Summary: totals by status, retention, money owed, income this year, new members and the next 10 renewals coming up, so you know who to remind.",
              "5. For sports clubs, societies, gyms, churches, PTAs and community groups. Delete the sample members first."])
wb.save(OUT / "Club-Membership-Dues-Tracker.xlsx")

# 4. Garden harvest tracker
C = "2F9E44"; title, header = kit(C); wb = Workbook(); cr = wb.active; cr.title = "Crops"
title(cr, "Crops & shop prices", "List what you grow and roughly what it costs in the shops, so you can see what your harvest is worth.")
header(cr, ["Crop", "Unit", "Shop price per unit", "Plants / area", "Seeds & costs", "Harvested", "Value", "Profit", "First pick", "Last pick", "Value per £/$ spent"], [16, 8, 14, 13, 12, 11, 11, 11, 11, 11, 15])
crops = [("Tomatoes", "kg", 4.5, "8 plants", 6), ("Courgettes", "kg", 2.8, "3 plants", 3), ("Potatoes", "kg", 1.2, "2 rows", 8), ("Runner beans", "kg", 6.0, "12 plants", 3.5), ("Strawberries", "kg", 8.0, "15 plants", 12),
         ("Lettuce", "head", 0.9, "Succession", 2.5), ("Raspberries", "kg", 12.0, "6 canes", 15), ("Herbs", "bunch", 0.8, "Pots", 4), ("Apples", "kg", 2.5, "1 tree", 0), ("Garlic", "bulb", 0.5, "40 cloves", 5)]
for r, (a, b, c, d, e) in enumerate(crops, 4): cr[f"A{r}"], cr[f"B{r}"], cr[f"C{r}"], cr[f"D{r}"], cr[f"E{r}"] = a, b, c, d, e
for r in range(4, 54):
    cr[f"F{r}"] = f'=IF(A{r}="","",SUMIFS(Harvest!$C$4:$C$5000,Harvest!$B$4:$B$5000,A{r},Harvest!$A$4:$A$5000,">="&DATE(Summary!$B$3,1,1),Harvest!$A$4:$A$5000,"<"&DATE(Summary!$B$3+1,1,1)))'
    cr[f"G{r}"] = f'=IF(A{r}="","",F{r}*N(C{r}))'; cr[f"H{r}"] = f'=IF(A{r}="","",G{r}-N(E{r}))'
    cr[f"I{r}"] = f'=IF(OR(A{r}="",COUNTIF(Harvest!$B$4:$B$5000,A{r})=0),"",_xlfn.MINIFS(Harvest!$A$4:$A$5000,Harvest!$B$4:$B$5000,A{r}))'
    cr[f"J{r}"] = f'=IF(I{r}="","",_xlfn.MAXIFS(Harvest!$A$4:$A$5000,Harvest!$B$4:$B$5000,A{r}))'
    cr[f"K{r}"] = f'=IF(OR(A{r}="",N(E{r})=0),"",G{r}/E{r})'
    for c in "CEGH": cr[f"{c}{r}"].number_format = M
    cr[f"F{r}"].number_format = "#,##0.0"; cr[f"I{r}"].number_format = cr[f"J{r}"].number_format = "dd mmm"; cr[f"K{r}"].number_format = "0.0x"
cr.conditional_formatting.add("G4:G53", DataBarRule(start_type="num", start_value=0, end_type="max", color="51CF66"))
hv = wb.create_sheet("Harvest", 1); title(hv, "Harvest log", "Weigh or count each pick.")
header(hv, ["Date", "Crop", "Amount", "Unit", "Value", "Quality", "Notes"], [11, 16, 10, 8, 10, 10, 24])
season = {"Tomatoes": (190, 280, 0.6), "Courgettes": (175, 260, 0.9), "Potatoes": (185, 250, 3), "Runner beans": (195, 275, 0.4), "Strawberries": (150, 200, 0.35), "Lettuce": (130, 260, 2), "Raspberries": (180, 260, 0.3), "Herbs": (120, 290, 2), "Apples": (240, 290, 3), "Garlic": (195, 200, 20)}
rows = []
for c, (a, b, amt) in season.items():
    for _ in range(random.randint(4, 11)):
        dd = dt.date(y, 1, 1) + dt.timedelta(days=random.randint(a, b))
        if dd <= today: rows.append((dd, c, round(amt * random.uniform(0.5, 1.4), 1) if amt < 5 else round(amt * random.uniform(0.6, 1.2))))
rows.sort()
for r, (d, c, a) in enumerate(rows, 4): hv[f"A{r}"] = d; hv[f"B{r}"] = c; hv[f"C{r}"] = a; hv[f"F{r}"] = random.choice(["Great", "Good", "Good", "OK"])
dv(hv, "=Crops!$A$4:$A$53", "B4:B5000"); dv(hv, '"Great,Good,OK,Poor"', "F4:F5000")
for r in range(4, 5001):
    hv[f"A{r}"].number_format = "dd mmm yy"; hv[f"D{r}"] = f'=IF(B{r}="","",IFERROR(VLOOKUP(B{r},Crops!$A$4:$B$53,2,FALSE),""))'
    hv[f"E{r}"] = f'=IF(OR(B{r}="",C{r}=""),"",C{r}*IFERROR(VLOOKUP(B{r},Crops!$A$4:$C$53,3,FALSE),0))'; hv[f"E{r}"].number_format = M
sm = wb.create_sheet("Summary", 0); title(sm, "Harvest Summary", "Pick a year. See what your garden produced and what it saved you.")
sm["A3"] = "Year"; sm["B3"] = y; sm["B3"].fill = PatternFill("solid", fgColor="D3F9D8"); sm["A3"].font = Font(bold=True)
YH = 'Harvest!$A$4:$A$5000,">="&DATE($B$3,1,1),Harvest!$A$4:$A$5000,"<"&DATE($B$3+1,1,1)'
kpis(sm, [("Harvest value (shop prices)", f"=SUMIFS(Harvest!$E$4:$E$5000,{YH})", M), ("Seeds, plants & costs", "=SUM(Crops!E4:E53)", M), ("Saved vs buying", "=B5-B6", M),
          ("Picks logged", f"=COUNTIFS({YH})", "0"), ("Total kg harvested", f'=SUMIFS(Harvest!$C$4:$C$5000,{YH},Harvest!$D$4:$D$5000,"kg")', "#,##0.0"),
          ("Most valuable crop", '=IFERROR(INDEX(Crops!A4:A53,MATCH(MAX(Crops!G4:G53),Crops!G4:G53,0)),"")', "@"), ("Best return on cost", '=IFERROR(INDEX(Crops!A4:A53,MATCH(MAX(Crops!K4:K53),Crops!K4:K53,0)),"")', "@"),
          ("Best month", '=INDEX(A18:A29,MATCH(MAX(B18:B29),B18:B29,0))', "@")], start=5, wa=30)
sm["B7"].font = Font(bold=True, size=13, color=C)
header(sm, ["Month", "Value", "Picks"], [30, 12, 10], row=17, freeze=False)
for i, m in enumerate(MONTHS):
    r = 18 + i; cond = f'Harvest!$A$4:$A$5000,">="&DATE($B$3,{i + 1},1),Harvest!$A$4:$A$5000,"<"&DATE($B$3,{i + 2},1)'
    sm[f"A{r}"] = m; sm[f"B{r}"] = f"=SUMIFS(Harvest!$E$4:$E$5000,{cond})"; sm[f"C{r}"] = f"=COUNTIFS({cond})"; sm[f"B{r}"].number_format = M
bc = BarChart(); bc.title = "Harvest value by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(sm, min_col=2, min_row=17, max_row=29), titles_from_data=True); bc.set_categories(Reference(sm, min_col=1, min_row=18, max_row=29)); sm.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Value by crop"; bc2.height = 8; bc2.width = 16; bc2.legend = None
bc2.add_data(Reference(cr, min_col=7, min_row=3, max_row=13), titles_from_data=True); bc2.set_categories(Reference(cr, min_col=1, min_row=4, max_row=13)); sm.add_chart(bc2, "E18")
howto(wb, C, ["1. Crops: list what you grow, the unit you measure it in (kg, head, bunch, bulb), roughly what it costs in the shops and what you spent on seeds, plants and compost.",
              "2. Harvest: each time you pick, enter the date, crop and amount. The value at shop prices fills in.",
              "3. Crops tab then shows each crop's total harvest, value, profit, first and last pick and value per unit of money spent.",
              "4. Summary: pick a year to see what your garden was worth, what it saved you, your most valuable crop and the best month, with charts.",
              "5. For allotments, veg patches and balcony gardens. Delete the sample harvest first."])
wb.save(OUT / "Garden-Harvest-Tracker.xlsx")

# 5. Warranty & receipt tracker
C = "495057"; title, header = kit(C); wb = Workbook(); it = wb.active; it.title = "Items"
title(it, "Purchases & warranties", "Know what's still under warranty, when returns close and where the receipt is.")
header(it, ["Item", "Brand / model", "Category", "Bought from", "Purchase date", "Price", "Return window (days)", "Return by", "Warranty (months)", "Warranty ends", "Days left", "Status", "Serial no.", "Receipt kept where", "Notes"],
       [22, 18, 13, 14, 12, 10, 12, 11, 12, 12, 9, 15, 14, 20, 18])
items = [("Washing machine", "Bosch Serie 6", "Appliance", "Currys", 690, 30, 24, 400), ("Laptop", "Lenovo ThinkPad", "Electronics", "Online", 1100, 14, 12, 300), ("Headphones", "Sony WH-1000", "Electronics", "Amazon", 280, 30, 12, 20),
         ("Fridge freezer", "Samsung", "Appliance", "AO", 750, 14, 60, 700), ("Sofa", "Made", "Furniture", "Online", 900, 14, 24, 150), ("Phone", "Pixel 9", "Electronics", "Carrier", 799, 14, 24, 260), ("Vacuum", "Dyson V12", "Appliance", "Argos", 450, 30, 24, 520),
         ("Winter coat", "Patagonia", "Clothing", "Shop", 240, 30, 0, 12), ("Kettle", "Smeg", "Appliance", "John Lewis", 120, 30, 24, 760), ("Drill", "Bosch", "Tools", "B&Q", 95, 30, 36, 900), ("TV", "LG OLED", "Electronics", "Richer Sounds", 1300, 30, 72, 610)]
for r, (a, b, c, d, p, rw, wm, ago) in enumerate(items, 4):
    it[f"A{r}"], it[f"B{r}"], it[f"C{r}"], it[f"D{r}"], it[f"F{r}"], it[f"G{r}"], it[f"I{r}"] = a, b, c, d, p, rw, wm; it[f"E{r}"] = today - dt.timedelta(days=ago)
    it[f"N{r}"] = random.choice(["Email (Gmail)", "Folder in kitchen drawer", "Photo in phone", "Account online"])
dv(it, '"Appliance,Electronics,Furniture,Clothing,Tools,Garden,Kids,Car,Other"', "C4:C1000")
for r in range(4, 1001):
    it[f"H{r}"] = f'=IF(OR(E{r}="",N(G{r})=0),"",E{r}+G{r})'
    it[f"J{r}"] = f'=IF(OR(E{r}="",N(I{r})=0),"",EDATE(E{r},I{r}))'
    it[f"K{r}"] = f'=IF(J{r}="","",J{r}-TODAY())'
    it[f"L{r}"] = (f'=IF(A{r}="","",IF(AND(H{r}<>"",H{r}>=TODAY()),"Can still return",IF(J{r}="","No warranty",IF(K{r}<0,"Expired",IF(K{r}<=60,"Ends soon","Under warranty")))))')
    for c in "EHJ": it[f"{c}{r}"].number_format = "dd mmm yy"
    it[f"F{r}"].number_format = M
for s, col in [("Expired", "E9ECEF"), ("Ends soon", "FFE8CC"), ("Under warranty", "D3F9D8"), ("Can still return", "D0EBFF")]:
    it.conditional_formatting.add("L4:L1000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
it.freeze_panes = "B4"
cl = wb.create_sheet("Claims", 1); title(cl, "Repairs & claims", "Keep a record of every fault, repair and warranty claim.")
header(cl, ["Date", "Item", "Problem", "Contacted", "Reference no.", "Outcome", "Cost to me", "Closed?"], [11, 20, 26, 16, 14, 22, 10, 9])
cl["A4"] = today - dt.timedelta(days=40); cl["B4"] = "Washing machine"; cl["C4"] = "Drum not spinning"; cl["D4"] = "Bosch service"; cl["E4"] = "BS-44821"; cl["F4"] = "Engineer replaced motor brush, free"; cl["G4"] = 0; cl["H4"] = "Yes"
dv(cl, "=Items!$A$4:$A$1000", "B4:B500"); dv(cl, '"Yes,No"', "H4:H500")
for r in range(4, 501): cl[f"A{r}"].number_format = "dd mmm yy"; cl[f"G{r}"].number_format = M
sm = wb.create_sheet("Summary", 0); title(sm, "Warranty Summary", "What's covered, what's ending and what's worth claiming.")
kpis(sm, [("Items tracked", "=COUNTA(Items!A4:A1000)", "0"), ("Under warranty", '=COUNTIF(Items!L4:L1000,"Under warranty")+COUNTIF(Items!L4:L1000,"Ends soon")', "0"),
          ("Value of items under warranty", '=SUMIFS(Items!F4:F1000,Items!L4:L1000,"Under warranty")+SUMIFS(Items!F4:F1000,Items!L4:L1000,"Ends soon")', M),
          ("Warranties ending in 60 days", '=COUNTIF(Items!L4:L1000,"Ends soon")', "0"), ("Return windows still open", '=COUNTIF(Items!L4:L1000,"Can still return")', "0"),
          ("Total spent (all items)", "=SUM(Items!F4:F1000)", M), ("Open claims", '=COUNTIFS(Claims!B4:B500,"<>",Claims!H4:H500,"<>Yes")', "0"), ("Repair costs paid", "=SUM(Claims!G4:G500)", M)], start=4, wa=32)
sm["B6"].font = Font(bold=True, size=13, color=C)
header(sm, ["Ending soonest", "Ends", "Days left"], [32, 12, 10], row=14, freeze=False)
for i in range(8):
    r = 15 + i
    sm[f"C{r}"] = f'=IFERROR(SMALL(Items!$K$4:$K$1000,COUNTIF(Items!$K$4:$K$1000,"<0")+{i + 1}),"")'
    sm[f"A{r}"] = f'=IF(C{r}="","",INDEX(Items!$A$4:$A$1000,_xlfn.AGGREGATE(15,6,(ROW(Items!$K$4:$K$1000)-3)/(Items!$K$4:$K$1000=C{r}),COUNTIF($C$15:C{r},C{r}))))'
    sm[f"B{r}"] = f'=IF(C{r}="","",TODAY()+C{r})'; sm[f"B{r}"].number_format = "dd mmm yy"
header(sm, ["Status", "Items"], [32, 12], row=24, freeze=False)
for i, s in enumerate(["Can still return", "Under warranty", "Ends soon", "Expired", "No warranty"]): sm[f"A{25 + i}"] = s; sm[f"B{25 + i}"] = f"=COUNTIF(Items!$L$4:$L$1000,A{25 + i})"
pc = PieChart(); pc.title = "Items by status"; pc.height = 7; pc.width = 11
pc.add_data(Reference(sm, min_col=2, min_row=24, max_row=29), titles_from_data=True); pc.set_categories(Reference(sm, min_col=1, min_row=25, max_row=29)); sm.add_chart(pc, "E3")
howto(wb, C, ["1. Items: for each purchase enter the item, brand and model, where you bought it, the date, price, return window in days and warranty length in months. Note where the receipt is kept and the serial number.",
              "2. Return-by date, warranty end date, days left and a status fill in: Can still return, Under warranty, Ends soon (60 days or less), Expired or No warranty.",
              "3. Claims: log faults, repairs and warranty claims with reference numbers and outcomes.",
              "4. Summary: how many items are covered and their value, warranties ending soon, open return windows, open claims and a list of the warranties ending next.",
              "5. Tip: when something breaks, check here before paying for a repair. Delete the sample items first."])
wb.save(OUT / "Warranty-Receipt-Tracker.xlsx")
print("built 5")
