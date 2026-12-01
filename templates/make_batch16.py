"""Round 21 spreadsheet products into products/. Run: python3 make_batch16.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(21)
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
# 1. Self-employed tax estimator
C = "1864AB"; title, header = kit(C); wb = Workbook(); st = wb.active; st.title = "Settings"
title(st, "Tax settings", "Enter your own country's bands and rates in the blue cells. This is an estimate, not tax advice.")
inputs(st, [("Tax year starts", dt.date(y, 1, 1), "dd mmm yyyy"), ("Social / self-employment contribution rate", 0.09, "0.0%"), ("Contributions start above profit of", 12000, M), ("Tax already withheld elsewhere (e.g. a job)", 0, M)], start=4, color="D0EBFF")
header(st, ["Profit from", "Up to", "Tax rate"], [40, 14, 12], row=10, freeze=False)
for r, (a, b, c) in enumerate([(0, 12000, 0), (12000, 50000, 0.20), (50000, 125000, 0.40), (125000, None, 0.45)], 11):
    st[f"A{r}"] = a; st[f"B{r}"] = b; st[f"C{r}"] = c
    for x in "ABC": st[f"{x}{r}"].fill = PatternFill("solid", fgColor="D0EBFF")
    st[f"A{r}"].number_format = st[f"B{r}"].number_format = M; st[f"C{r}"].number_format = "0%"
st["A15"] = "Leave the last 'Up to' blank. Each rate applies only to profit inside its band."; st["A15"].font = Font(italic=True, color="777777")
def taxf(p): return "+".join(f'MAX(0,MIN({p},IF(Settings!$B${r}="",{p},Settings!$B${r}))-Settings!$A${r})*Settings!$C${r}' for r in range(11, 15))
span = max(1, (today - dt.date(y, 1, 1)).days)
inc = wb.create_sheet("Income", 1); title(inc, "Income", "Every payment you receive for your work.")
header(inc, ["Date", "Client", "Description", "Amount", "Received?"], [11, 18, 26, 12, 10])
for r in range(4, 4 + 34):
    inc[f"A{r}"] = dt.date(y, 1, 1) + dt.timedelta(days=random.randint(0, span)); inc[f"B{r}"] = random.choice(["Northwind", "Bluebird Studio", "Kettle & Co", "Marsh Legal", "Orbit Apps"])
    inc[f"C{r}"] = random.choice(["Design project", "Monthly retainer", "Consulting day", "Website update", "Workshop"]); inc[f"D{r}"] = random.choice([450, 800, 1200, 1500, 2200, 650]); inc[f"E{r}"] = "Yes" if r < 35 else "No"
dv(inc, '"Yes,No"', "E4:E3000")
for r in range(4, 3001): inc[f"A{r}"].number_format = "dd mmm yy"; inc[f"D{r}"].number_format = M
ex = wb.create_sheet("Expenses", 2); title(ex, "Business expenses", "Use Business % for things you also use privately, like your phone.")
header(ex, ["Date", "Item", "Category", "Amount", "Business %", "Deductible"], [11, 24, 16, 11, 11, 12])
cats = ["Software", "Equipment", "Phone & internet", "Travel", "Home office", "Training", "Insurance", "Accountant", "Marketing", "Other"]
names = {"Software": "Design software", "Equipment": "Monitor", "Phone & internet": "Mobile bill", "Travel": "Train to client", "Home office": "Heating share", "Training": "Online course", "Insurance": "Professional indemnity", "Accountant": "Bookkeeping help", "Marketing": "Business cards", "Other": "Postage"}
for r in range(4, 4 + 26):
    c = random.choice(cats); ex[f"A{r}"] = dt.date(y, 1, 1) + dt.timedelta(days=random.randint(0, span)); ex[f"B{r}"] = names[c]
    ex[f"C{r}"] = c; ex[f"D{r}"] = random.choice([12, 25, 40, 60, 90, 150, 220]); ex[f"E{r}"] = 0.6 if c in ("Phone & internet", "Home office") else 1
dv(ex, '"' + ",".join(cats) + '"', "C4:C3000")
for r in range(4, 3001):
    ex[f"A{r}"].number_format = "dd mmm yy"; ex[f"D{r}"].number_format = ex[f"F{r}"].number_format = M; ex[f"E{r}"].number_format = "0%"
    ex[f"F{r}"] = f'=IF(D{r}="","",D{r}*IF(E{r}="",1,E{r}))'
pm = wb.create_sheet("Payments", 3); title(pm, "Tax payments made", "Instalments or payments on account already paid for this tax year.")
header(pm, ["Date", "What", "Amount"], [11, 30, 12])
pm["A4"] = dt.date(y, 1, 31); pm["B4"] = "Payment on account 1"; pm["C4"] = 2400; pm["A5"] = dt.date(y, 7, 31); pm["B5"] = "Payment on account 2"; pm["C5"] = 2400
for r in range(4, 201): pm[f"A{r}"].number_format = "dd mmm yy"; pm[f"C{r}"].number_format = M
qt = wb.create_sheet("Quarters", 1); title(qt, "Quarter by quarter", "Running estimate: how much of each quarter's tax to set aside.")
header(qt, ["Quarter", "Starts", "Income", "Expenses", "Profit", "Profit to date", "Tax + contrib. to date", "Set aside this quarter", "Paid this quarter"], [10, 11, 12, 12, 12, 14, 18, 18, 14])
for i in range(4):
    r = 4 + i; qt[f"A{r}"] = f"Q{i + 1}"; qt[f"B{r}"] = f"=EDATE(Settings!$B$4,{3 * i})"; qt[f"B{r}"].number_format = "dd mmm yy"
    qt[f"C{r}"] = f'=SUMIFS(Income!$D$4:$D$3000,Income!$A$4:$A$3000,">="&B{r},Income!$A$4:$A$3000,"<"&EDATE(B{r},3))'
    qt[f"D{r}"] = f'=SUMIFS(Expenses!$F$4:$F$3000,Expenses!$A$4:$A$3000,">="&B{r},Expenses!$A$4:$A$3000,"<"&EDATE(B{r},3))'
    qt[f"E{r}"] = f"=C{r}-D{r}"; qt[f"F{r}"] = f"=SUM($E$4:E{r})"
    qt[f"G{r}"] = f"=MAX(0,{taxf(f'F{r}')})+MAX(0,F{r}-Settings!$B$6)*Settings!$B$5"
    qt[f"H{r}"] = f"=G{r}-G{r - 1}" if i else "=G4"
    qt[f"I{r}"] = f'=SUMIFS(Payments!$C$4:$C$200,Payments!$A$4:$A$200,">="&B{r},Payments!$A$4:$A$200,"<"&EDATE(B{r},3))'
    for c in "CDEFGHI": qt[f"{c}{r}"].number_format = M
qt["A8"] = "Year"; qt["A8"].font = Font(bold=True)
for c in "CDEHI": qt[f"{c}8"] = f"=SUM({c}4:{c}7)"; qt[f"{c}8"].number_format = M; qt[f"{c}8"].font = Font(bold=True)
bc = BarChart(); bc.title = "Profit and tax to set aside by quarter"; bc.height = 7; bc.width = 16
bc.add_data(Reference(qt, min_col=5, min_row=3, max_row=7), titles_from_data=True); bc.add_data(Reference(qt, min_col=8, min_row=3, max_row=7), titles_from_data=True); bc.set_categories(Reference(qt, min_col=1, min_row=4, max_row=7)); qt.add_chart(bc, "A11")
sm = wb.create_sheet("Summary", 0); title(sm, "Tax Estimate", "For the tax year set on Settings. Use it to plan, then check with your tax office or accountant.")
YI = 'Income!$A$4:$A$3000,">="&Settings!$B$4,Income!$A$4:$A$3000,"<"&EDATE(Settings!$B$4,12)'; YE = 'Expenses!$A$4:$A$3000,">="&Settings!$B$4,Expenses!$A$4:$A$3000,"<"&EDATE(Settings!$B$4,12)'
kpis(sm, [("Income this tax year", f"=SUMIFS(Income!$D$4:$D$3000,{YI})", M), ("Deductible expenses", f"=SUMIFS(Expenses!$F$4:$F$3000,{YE})", M),
          ("Taxable profit", "=B4-B5", M), ("Estimated income tax", f"=MAX(0,{taxf('B6')})", M), ("Estimated contributions", "=MAX(0,B6-Settings!B6)*Settings!B5", M), ("Total estimate", "=B7+B8", M),
          ("Effective rate on profit", "=IFERROR(B9/B6,0)", "0.0%"), ("Already paid / withheld", "=SUM(Payments!C4:C200)+Settings!B7", M), ("Still to set aside", "=MAX(0,B9-B11)", M),
          ("Set aside from each new payment", "=IFERROR(B9/B4,0)", "0%"), ("Invoiced but not yet received", '=SUMIFS(Income!D4:D3000,Income!E4:E3000,"No")', M)], start=4, wa=36)
sm["B9"].font = Font(bold=True, size=13, color=C); sm["B12"].font = Font(bold=True, size=13, color="C0392B")
header(sm, ["Category", "Deductible"], [36, 14], row=17, freeze=False)
for i, c in enumerate(cats):
    r = 18 + i; sm[f"A{r}"] = c; sm[f"B{r}"] = f"=SUMIFS(Expenses!$F$4:$F$3000,Expenses!$C$4:$C$3000,A{r},{YE})"; sm[f"B{r}"].number_format = M
pc = PieChart(); pc.title = "Expenses by category"; pc.height = 8; pc.width = 13
pc.add_data(Reference(sm, min_col=2, min_row=17, max_row=27), titles_from_data=True); pc.set_categories(Reference(sm, min_col=1, min_row=18, max_row=27)); sm.add_chart(pc, "D3")
howto(wb, C, ["1. Settings: when your tax year starts, your income tax bands and rates, the contribution rate and the profit it starts above. The sample bands are examples only; enter the ones for your country.",
              "2. Income: every payment for your work. Mark anything invoiced but not yet paid as No.",
              "3. Expenses: business costs with a category. Set Business % below 100% for things you also use privately.",
              "4. Payments: tax you've already paid this year, such as instalments or payments on account.",
              "5. Summary: profit, estimated tax and contributions, effective rate, what's left to set aside and the percentage to save from each new payment. Quarters shows how it builds up through the year.",
              "6. This is a planning tool, not tax advice. Delete the sample rows first."])
wb.save(OUT / "Self-Employed-Tax-Estimator.xlsx")

# 2. Personal trainer client tracker
C = "D9480F"; title, header = kit(C); wb = Workbook(); pk = wb.active; pk.title = "Packages"
title(pk, "Packages", "Session packs you sell. Payments look up sessions and price.")
header(pk, ["Package", "Sessions", "Price", "Price per session"], [22, 10, 10, 16], freeze=False)
pkgs = [("Single session", 1, 50), ("5-pack", 5, 225), ("10-pack", 10, 420), ("Monthly 8", 8, 320), ("Online coaching (month)", 4, 120)]
for r, (a, b, c) in enumerate(pkgs, 4):
    pk[f"A{r}"], pk[f"B{r}"], pk[f"C{r}"] = a, b, c; pk[f"D{r}"] = f"=C{r}/B{r}"; pk[f"C{r}"].number_format = pk[f"D{r}"].number_format = M
clients = [("Hannah M.", "Lose 6 kg", 78, -1), ("Raj P.", "First half marathon", 72, -1), ("Claire O.", "Strength after baby", 66, -1), ("Tom W.", "Build muscle", 70, 1), ("Grace L.", "Mobility & back pain", 81, -1), ("Ben K.", "Wedding fitness", 92, -1)]
cl = wb.create_sheet("Clients", 0); title(cl, "Clients", "Sessions left update from Payments and Sessions. Latest weight comes from Progress.")
header(cl, ["Client", "Phone", "Goal", "Start date", "Start weight", "Health notes", "Sessions bought", "Sessions used", "Sessions left", "Last session", "Latest weight", "Change", "Total paid"], [14, 13, 20, 11, 11, 16, 12, 12, 11, 11, 12, 9, 11])
pay = wb.create_sheet("Payments", 2); title(pay, "Payments", "Each package sold. Sessions and amount fill in from Packages; type over the amount for a discount.")
header(pay, ["Date", "Client", "Package", "Sessions", "Amount", "Method"], [11, 14, 22, 10, 10, 13])
ses = wb.create_sheet("Sessions", 2); title(ses, "Sessions", "Attended and no-shows use up a session. Cancelled with notice does not.")
header(ses, ["Date", "Time", "Client", "Type", "Status", "Focus / notes"], [12, 8, 14, 14, 11, 30])
pr = wb.create_sheet("Progress", 3); title(pr, "Progress check-ins", "Weigh-ins, measurements and personal bests.")
header(pr, ["Date", "Client", "Weight", "Body fat %", "Waist", "Best lift / run", "Notes"], [11, 14, 9, 11, 9, 20, 22])
pr_r = pay_r = ses_r = 4
for ci, (n, g, w, sgn) in enumerate(clients):
    start = today - dt.timedelta(days=random.randint(70, 110)); d = start
    r = 4 + ci; cl[f"A{r}"], cl[f"C{r}"], cl[f"D{r}"], cl[f"E{r}"] = n, g, start, w; cl[f"B{r}"] = f"07700 9{random.randint(10000, 99999)}"; cl[f"F{r}"] = ["", "Old knee injury", "", "", "Lower back", "Asthma"][ci]
    bought = 10; pay[f"A{pay_r}"] = start; pay[f"B{pay_r}"] = n; pay[f"C{pay_r}"] = "10-pack"; pay[f"F{pay_r}"] = random.choice(["Card", "Bank transfer"]); pay_r += 1
    used = 0
    while d <= today + dt.timedelta(days=7):
        stt = "Booked" if d > today else random.choices(["Attended", "No-show", "Cancelled"], [88, 5, 7])[0]
        if stt in ("Attended", "No-show", "Booked") and used >= bought - (1 if ci % 3 == 0 else 0):
            pay[f"A{pay_r}"] = d; pay[f"B{pay_r}"] = n; pay[f"C{pay_r}"] = random.choice(["10-pack", "Monthly 8"]); pay[f"F{pay_r}"] = "Card"
            bought += 10 if pay[f"C{pay_r}"].value == "10-pack" else 8; pay_r += 1
        ses[f"A{ses_r}"] = d; ses[f"B{ses_r}"] = dt.time(random.choice([6, 7, 12, 17, 18]), 0); ses[f"C{ses_r}"] = n; ses[f"D{ses_r}"] = random.choice(["1:1 gym", "1:1 gym", "Outdoor", "Online"])
        ses[f"E{ses_r}"] = stt; ses[f"F{ses_r}"] = random.choice(["Legs & core", "Upper body", "Intervals", "Mobility", "Full body", "Technique"])
        if stt in ("Attended", "No-show"): used += 1
        ses_r += 1; d += dt.timedelta(days=random.choice([3, 4, 4, 7]))
    wt = w
    for k in range(0, (today - start).days, 21):
        pr[f"A{pr_r}"] = start + dt.timedelta(days=k); pr[f"B{pr_r}"] = n; pr[f"C{pr_r}"] = wt; pr[f"D{pr_r}"] = round(18 + wt / 6, 1); pr[f"E{pr_r}"] = round(wt * 1.1)
        if k == 42: pr[f"F{pr_r}"] = random.choice(["Squat 60 kg", "5 km in 29:10", "10 push-ups", "Deadlift 80 kg"])
        pr_r += 1; wt = round(wt + sgn * random.uniform(0.3, 1.3), 1)
dv(pay, "=Clients!$A$4:$A$200", "B4:B3000"); dv(pay, "=Packages!$A$4:$A$30", "C4:C3000"); dv(pay, '"Card,Cash,Bank transfer,App"', "F4:F3000")
dv(ses, "=Clients!$A$4:$A$200", "C4:C5000"); dv(ses, '"Booked,Attended,No-show,Cancelled"', "E4:E5000"); dv(pr, "=Clients!$A$4:$A$200", "B4:B2000")
for r in range(4, 201):
    cl[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Payments!$D$4:$D$3000,Payments!$B$4:$B$3000,A{r}))'
    cl[f"H{r}"] = f'=IF(A{r}="","",COUNTIFS(Sessions!$C$4:$C$5000,A{r},Sessions!$E$4:$E$5000,"Attended")+COUNTIFS(Sessions!$C$4:$C$5000,A{r},Sessions!$E$4:$E$5000,"No-show"))'
    cl[f"I{r}"] = f'=IF(A{r}="","",G{r}-H{r})'
    cl[f"J{r}"] = f'=IF(A{r}="","",IF(COUNTIFS(Sessions!$C$4:$C$5000,A{r},Sessions!$E$4:$E$5000,"Attended")=0,"",_xlfn.MAXIFS(Sessions!$A$4:$A$5000,Sessions!$C$4:$C$5000,A{r},Sessions!$E$4:$E$5000,"Attended")))'
    cl[f"K{r}"] = f'=IF(A{r}="","",IFERROR(LOOKUP(2,1/(Progress!$B$4:$B$2000=A{r}),Progress!$C$4:$C$2000),E{r}))'; cl[f"L{r}"] = f'=IF(OR(A{r}="",E{r}=""),"",K{r}-E{r})'
    cl[f"M{r}"] = f'=IF(A{r}="","",SUMIFS(Payments!$E$4:$E$3000,Payments!$B$4:$B$3000,A{r}))'
    cl[f"D{r}"].number_format = cl[f"J{r}"].number_format = "dd mmm yy"; cl[f"E{r}"].number_format = cl[f"K{r}"].number_format = "0.0"; cl[f"L{r}"].number_format = "+0.0;-0.0;0"; cl[f"M{r}"].number_format = M
cl.conditional_formatting.add("I4:I200", FormulaRule(formula=['AND($A4<>"",I4<=2)'], fill=PatternFill("solid", fgColor="FFE8CC"), font=Font(bold=True, color="C0392B")))
for r in range(4, 3001):
    pay[f"A{r}"].number_format = "dd mmm yy"; pay[f"E{r}"].number_format = M
    pay[f"D{r}"] = f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Packages!$A$4:$C$30,2,FALSE),0))'; pay[f"E{r}"] = f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Packages!$A$4:$C$30,3,FALSE),0))'
for r in range(4, 5001): ses[f"A{r}"].number_format = "ddd dd mmm"; ses[f"B{r}"].number_format = "hh:mm"
for r in range(4, 2001): pr[f"A{r}"].number_format = "dd mmm yy"
for s, col in [("Attended", "D3F9D8"), ("No-show", "FFC9C9"), ("Cancelled", "E9ECEF"), ("Booked", "D0EBFF")]:
    ses.conditional_formatting.add("E4:E5000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
ses.freeze_panes = "C4"
db = wb.create_sheet("Dashboard", 0); title(db, "Personal Trainer Dashboard", "Pick a year for the monthly table. Revenue counts by payment date.")
db["A3"] = "Year"; db["B3"] = y; db["B3"].fill = PatternFill("solid", fgColor="FFE8CC"); db["A3"].font = Font(bold=True)
TM = 'Sessions!$A$4:$A$5000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Sessions!$A$4:$A$5000,"<="&TODAY()'
kpis(db, [("Active clients (seen in last 30 days)", '=COUNTIFS(Clients!J4:J200,">="&TODAY()-30)', "0"), ("Sessions this month", f'=COUNTIFS({TM},Sessions!$E$4:$E$5000,"Attended")', "0"),
          ("Revenue this month", '=SUMIFS(Payments!E4:E3000,Payments!A4:A3000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Payments!A4:A3000,"<="&TODAY())', M),
          ("Revenue this year", '=SUMIFS(Payments!E4:E3000,Payments!A4:A3000,">="&DATE($B$3,1,1),Payments!A4:A3000,"<"&DATE($B$3+1,1,1))', M),
          ("Sessions booked next 7 days", '=COUNTIFS(Sessions!A4:A5000,">"&TODAY(),Sessions!A4:A5000,"<="&TODAY()+7,Sessions!E4:E5000,"Booked")', "0"),
          ("No-show rate", '=IFERROR(COUNTIF(Sessions!E4:E5000,"No-show")/(COUNTIF(Sessions!E4:E5000,"Attended")+COUNTIF(Sessions!E4:E5000,"No-show")),0)', "0.0%"),
          ("Clients with 2 or fewer sessions left", '=COUNTIFS(Clients!A4:A200,"<>",Clients!I4:I200,"<=2")', "0"), ("Prepaid sessions not yet used", '=SUMIF(Clients!I4:I200,">0")', "0"),
          ("Average income per session", '=IFERROR(SUM(Payments!E4:E3000)/SUM(Payments!D4:D3000),0)', M)], start=5, wa=40)
db["B7"].font = Font(bold=True, size=13, color=C)
header(db, ["Month", "Revenue", "Sessions"], [40, 12, 10], row=16, freeze=False)
for i, m in enumerate(MONTHS):
    r = 17 + i; db[f"A{r}"] = m
    db[f"B{r}"] = f'=SUMIFS(Payments!$E$4:$E$3000,Payments!$A$4:$A$3000,">="&DATE($B$3,{i + 1},1),Payments!$A$4:$A$3000,"<"&DATE($B$3,{i + 2},1))'; db[f"B{r}"].number_format = M
    db[f"C{r}"] = f'=COUNTIFS(Sessions!$A$4:$A$5000,">="&DATE($B$3,{i + 1},1),Sessions!$A$4:$A$5000,"<"&DATE($B$3,{i + 2},1),Sessions!$E$4:$E$5000,"Attended")'
bc = BarChart(); bc.title = "Revenue by month"; bc.height = 7; bc.width = 16; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E3")
lc = LineChart(); lc.title = "Sessions by month"; lc.height = 7; lc.width = 16; lc.legend = None
lc.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); lc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(lc, "E18")
howto(wb, C, ["1. Packages: the session packs you sell, with the number of sessions and price.",
              "2. Clients: name, phone, goal, start date, start weight and health notes. Sessions bought, used and left, last session, latest weight and total paid fill in by themselves. Two or fewer sessions left turns orange: time to rebook.",
              "3. Payments: each package sold. Sessions and price come from Packages; type over the amount for a discount.",
              "4. Sessions: every booking. Mark it Attended, No-show or Cancelled. Attended and no-shows use a session; cancelled with notice does not.",
              "5. Progress: weigh-ins, body fat, waist and personal bests.",
              "6. Dashboard: active clients, sessions and revenue this month and year, bookings this week, no-show rate and who needs to renew. Delete the sample data first."])
wb.save(OUT / "Personal-Trainer-Client-Tracker.xlsx")

# 3. Childminder attendance & invoicing
C = "5C940D"; title, header = kit(C); wb = Workbook(); ch = wb.active; ch.title = "Children"
title(ch, "Children", "Rates and funded hours per child. Funded hours are taken off each month's bill.")
header(ch, ["Child", "Parent / carer", "Phone", "Hourly rate", "Funded hours per month", "Allergies / notes", "Usual days"], [14, 18, 14, 11, 14, 22, 16])
kids = [("Amelia", "Sarah J.", 7.5, 0, "None", "Mon Tue Thu", [0, 1, 3]), ("Noah", "Daniel & Kim", 7.5, 60, "Nut allergy", "Mon to Fri", [0, 1, 2, 3, 4]), ("Isla", "Fiona R.", 8, 0, "Dairy free", "Wed Fri", [2, 4]),
        ("Oscar", "Mark T.", 7.5, 45, "None", "Tue Wed Thu", [1, 2, 3]), ("Freya", "Priya S.", 8, 0, "Inhaler in bag", "Mon Fri", [0, 4])]
for r, (a, b, c, d, e, f, _) in enumerate(kids, 4):
    ch[f"A{r}"], ch[f"B{r}"], ch[f"D{r}"], ch[f"E{r}"], ch[f"F{r}"], ch[f"G{r}"] = a, b, c, d, e, f; ch[f"C{r}"] = f"07700 9{random.randint(10000, 99999)}"
for r in range(4, 16): ch[f"D{r}"].number_format = M
ch["A17"] = "Settings"; ch["A17"].font = Font(bold=True, size=12, color=C)
inputs(ch, [("Price per meal / snack", 2.5, M), ("Late pick-up fee (per 15 min)", 5, M), ("Your business name", "Little Acorns Childminding", None)], start=18, color="D8F5A2")
ch.column_dimensions["A"].width = 30
at = wb.create_sheet("Attendance", 1); title(at, "Attendance register", "One row per child per day. Hours are worked out from drop-off and pick-up.")
header(at, ["Date", "Child", "Drop-off", "Pick-up", "Hours", "Meals", "Late (15-min blocks)", "Extras", "Notes"], [12, 13, 9, 9, 8, 7, 12, 9, 24])
recs = []; r = 4; d = (today.replace(day=1) - dt.timedelta(days=1)).replace(day=1) - dt.timedelta(days=31); d = d.replace(day=1)
while d <= today:
    for k, _, _, _, _, _, wd in kids:
        if d.weekday() in wd:
            at[f"A{r}"] = d; at[f"B{r}"] = k; at[f"C{r}"] = dt.time(random.choice([7, 8, 8, 9]), random.choice([0, 15, 30])); at[f"D{r}"] = dt.time(random.choice([15, 16, 17, 17]), random.choice([0, 30, 45])); at[f"F{r}"] = random.choice([1, 2, 2, 3])
            if random.random() < 0.05: at[f"G{r}"] = 1; at[f"I{r}"] = "Late pick-up"
            if random.random() < 0.04: at[f"H{r}"] = 6; at[f"I{r}"] = "Farm trip"
            hrs = round(((at[f"D{r}"].value.hour * 60 + at[f"D{r}"].value.minute) - (at[f"C{r}"].value.hour * 60 + at[f"C{r}"].value.minute)) / 60, 2)
            recs.append((d, k, hrs, at[f"F{r}"].value, at[f"G{r}"].value or 0, at[f"H{r}"].value or 0)); r += 1
    d += dt.timedelta(days=1)
dv(at, "=Children!$A$4:$A$15", "B4:B8000")
for r in range(4, 8001):
    at[f"A{r}"].number_format = "ddd dd mmm yy"; at[f"C{r}"].number_format = at[f"D{r}"].number_format = "hh:mm"; at[f"H{r}"].number_format = M
    at[f"E{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",ROUND(MOD(D{r}-C{r},1)*24,2))'; at[f"E{r}"].number_format = "0.00"
at.freeze_panes = "C4"
py = wb.create_sheet("Payments", 2); title(py, "Payments received", "From parents or funding bodies. 'For month' links the payment to that month's bill.")
header(py, ["Date", "Child", "Amount", "Method", "For month"], [11, 13, 11, 13, 12])
mo = wb.create_sheet("Monthly", 1); title(mo, "Monthly bills", "Pick a month (yellow). Each child's bill, what's been paid for it and what's left.")
mo["A3"] = "Month (any date in it)"; mo["B3"] = (today.replace(day=1) - dt.timedelta(days=1)).replace(day=1); mo["B3"].number_format = "mmm yyyy"; mo["B3"].fill = PatternFill("solid", fgColor="FFF3BF"); mo["A3"].font = Font(bold=True)
mo["A4"] = "From"; mo["B4"] = "=DATE(YEAR(B3),MONTH(B3),1)"; mo["A5"] = "To"; mo["B5"] = "=EDATE(B4,1)-1"; mo["B4"].number_format = mo["B5"].number_format = "dd mmm yyyy"
header(mo, ["Child", "Days", "Hours", "Funded hours", "Paid hours", "Childcare", "Meals", "Late fees", "Extras", "Bill", "Paid for this month", "Still owed"], [22, 7, 8, 12, 10, 11, 9, 10, 9, 11, 16, 11], row=7, freeze=False)
for i in range(12):
    r = 8 + i; c4 = 4 + i; a = f'Attendance!$B$4:$B$8000,$A{r},Attendance!$A$4:$A$8000,">="&$B$4,Attendance!$A$4:$A$8000,"<="&$B$5'
    mo[f"A{r}"] = f'=IF(Children!A{c4}="","",Children!A{c4})'
    mo[f"B{r}"] = f'=IF(A{r}="","",COUNTIFS({a}))'; mo[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Attendance!$E$4:$E$8000,{a}))'
    mo[f"D{r}"] = f'=IF(A{r}="","",MIN(C{r},N(Children!E{c4})))'; mo[f"E{r}"] = f'=IF(A{r}="","",C{r}-D{r})'; mo[f"F{r}"] = f'=IF(A{r}="","",E{r}*Children!D{c4})'
    mo[f"G{r}"] = f'=IF(A{r}="","",SUMIFS(Attendance!$F$4:$F$8000,{a})*Children!$B$18)'; mo[f"H{r}"] = f'=IF(A{r}="","",SUMIFS(Attendance!$G$4:$G$8000,{a})*Children!$B$19)'
    mo[f"I{r}"] = f'=IF(A{r}="","",SUMIFS(Attendance!$H$4:$H$8000,{a}))'; mo[f"J{r}"] = f'=IF(A{r}="","",F{r}+G{r}+H{r}+I{r})'
    mo[f"K{r}"] = f'=IF(A{r}="","",SUMIFS(Payments!$C$4:$C$3000,Payments!$B$4:$B$3000,A{r},Payments!$E$4:$E$3000,">="&$B$4,Payments!$E$4:$E$3000,"<="&$B$5))'; mo[f"L{r}"] = f'=IF(A{r}="","",J{r}-K{r})'
    for c in "CDE": mo[f"{c}{r}"].number_format = "0.0"
    for c in "FGHIJKL": mo[f"{c}{r}"].number_format = M
mo["A20"] = "Total"; mo["A20"].font = Font(bold=True)
for c in "BCDEFGHIJKL": mo[f"{c}20"] = f"=SUM({c}8:{c}19)"; mo[f"{c}20"].font = Font(bold=True); mo[f"{c}20"].number_format = M if c in "FGHIJKL" else "0.0"
mo.conditional_formatting.add("L8:L19", CellIsRule(operator="greaterThan", formula=["0.005"], font=Font(bold=True, color="C0392B")))
# sample payments: full for older month, partial for the selected month
prev = mo["B3"].value; older = (prev - dt.timedelta(days=1)).replace(day=1)
pr_ = 4
for k, _, rate, fund, _, _, wd in kids:
    for mstart, frac in [(older, 1.0), (prev, 1.0 if k in ("Amelia", "Isla", "Freya") else 0)]:
        if frac == 0: continue
        mend = (mstart + dt.timedelta(days=32)).replace(day=1); mine = [x for x in recs if x[1] == k and mstart <= x[0] < mend]
        py[f"C{pr_}"] = round(rate * max(0, sum(x[2] for x in mine) - fund) + 2.5 * sum(x[3] for x in mine) + 5 * sum(x[4] for x in mine) + sum(x[5] for x in mine), 2)
        py[f"A{pr_}"] = min(today, mend + dt.timedelta(days=4)); py[f"B{pr_}"] = k; py[f"D{pr_}"] = random.choice(["Bank transfer", "Childcare voucher"]); py[f"E{pr_}"] = mstart; pr_ += 1
for r in range(4, 3001): py[f"A{r}"].number_format = "dd mmm yy"; py[f"E{r}"].number_format = "mmm yyyy"; py[f"C{r}"].number_format = M
inv = wb.create_sheet("Invoice", 2); title(inv, "Invoice", "Pick a child (yellow). Uses the month chosen on the Monthly tab. Print or save as PDF.")
inv["A3"] = "Child"; inv["B3"] = "Amelia"; inv["B3"].fill = PatternFill("solid", fgColor="FFF3BF"); inv["A3"].font = Font(bold=True); dv(inv, "=Children!$A$4:$A$15", "B3")
inv["A5"] = "=Children!B20"; inv["A5"].font = Font(bold=True, size=16, color=C)
inv["A6"] = '="Invoice for "&TEXT(Monthly!B4,"mmmm yyyy")'; inv["A7"] = '="To: "&IFERROR(INDEX(Children!B4:B15,MATCH(B3,Children!A4:A15,0)),"")&"  (parent of "&B3&")"'
inv["A8"] = '="Invoice no. "&TEXT(Monthly!B4,"yyyymm")&"-"&UPPER(LEFT(B3,3))'
header(inv, ["Item", "Quantity", "Rate", "Amount"], [34, 12, 12, 13], row=10, freeze=False)
mr = 'MATCH($B$3,Monthly!$A$8:$A$19,0)'
rows_ = [("Childcare hours", f"=IFERROR(INDEX(Monthly!C8:C19,{mr}),0)", "=IFERROR(INDEX(Children!D4:D15,MATCH(B3,Children!A4:A15,0)),0)", "=B11*C11"),
         ("Less funded hours", f"=-IFERROR(INDEX(Monthly!D8:D19,{mr}),0)", "=C11", "=B12*C12"),
         ("Meals & snacks", f'=IFERROR(SUMIFS(Attendance!F4:F8000,Attendance!B4:B8000,B3,Attendance!A4:A8000,">="&Monthly!B4,Attendance!A4:A8000,"<="&Monthly!B5),0)', "=Children!B18", "=B13*C13"),
         ("Late pick-up (15-min blocks)", f'=IFERROR(SUMIFS(Attendance!G4:G8000,Attendance!B4:B8000,B3,Attendance!A4:A8000,">="&Monthly!B4,Attendance!A4:A8000,"<="&Monthly!B5),0)', "=Children!B19", "=B14*C14"),
         ("Trips & extras", "", "", f"=IFERROR(INDEX(Monthly!I8:I19,{mr}),0)")]
for i, (a, b, c, d) in enumerate(rows_):
    r = 11 + i; inv[f"A{r}"] = a; inv[f"B{r}"] = b; inv[f"C{r}"] = c; inv[f"D{r}"] = d; inv[f"C{r}"].number_format = inv[f"D{r}"].number_format = M; inv[f"B{r}"].number_format = "0.##"
inv["C17"] = "Total"; inv["D17"] = "=SUM(D11:D15)"; inv["C18"] = "Paid"; inv["D18"] = f"=IFERROR(INDEX(Monthly!K8:K19,{mr}),0)"; inv["C19"] = "Amount due"; inv["D19"] = "=D17-D18"
for c in ("C17", "C18", "C19"): inv[c].font = Font(bold=True)
for c in ("D17", "D18", "D19"): inv[c].number_format = M
inv["D19"].font = Font(bold=True, size=13, color=C); inv["A21"] = "Thank you! Please pay by bank transfer within 7 days."; inv["A21"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Dashboard", 0); title(db, "Childminding Dashboard", "This month so far and the year to date.")
TMA = 'Attendance!$A$4:$A$8000,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Attendance!$A$4:$A$8000,"<="&TODAY()'
kpis(db, [("Children on roll", "=COUNTA(Children!A4:A15)", "0"), ("Attendances this month", f"=COUNTIFS({TMA})", "0"), ("Hours this month", f"=SUMIFS(Attendance!$E$4:$E$8000,{TMA})", "0.0"),
          ("Billed for month on Monthly tab", "=Monthly!J20", M), ("Still owed for that month", "=Monthly!L20", M), ("Payments received this year", '=SUMIFS(Payments!C4:C3000,Payments!A4:A3000,">="&DATE(YEAR(TODAY()),1,1))', M),
          ("Average hours per day this month", f"=IFERROR(B6/B5,0)", "0.0")], start=4, wa=36)
db["B7"].font = Font(bold=True, size=13, color=C)
bc = BarChart(); bc.title = "Bill by child (Monthly tab month)"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(mo, min_col=10, min_row=7, max_row=12), titles_from_data=True); bc.set_categories(Reference(mo, min_col=1, min_row=8, max_row=12)); db.add_chart(bc, "D3")
howto(wb, C, ["1. Children: each child's parent, phone, hourly rate, funded or free hours per month, allergies and usual days. Set meal price, late pick-up fee and your business name below.",
              "2. Attendance: one row per child per day with drop-off and pick-up times. Hours are worked out. Add meals, late pick-ups and extras like trips.",
              "3. Monthly: choose a month to see every child's hours, funded hours, childcare, meals, late fees, extras, bill, payments for that month and what's still owed.",
              "4. Invoice: pick a child to get a ready-to-print invoice for the month chosen on Monthly.",
              "5. Payments: log what parents pay and which month it's for. Delete the sample data first."])
wb.save(OUT / "Childminder-Attendance-Invoice-Tracker.xlsx")

# 4. Contractor job costing
C = "495057"; title, header = kit(C); wb = Workbook(); wk = wb.active; wk.title = "Team"
title(wk, "Team & rates", "What each person costs you per hour (wages plus on-costs), and what you charge.")
header(wk, ["Name", "Role", "Cost per hour", "Charge-out rate"], [16, 16, 13, 14], freeze=False)
team = [("Me", "Owner / joiner", 0, 55), ("Dave", "Carpenter", 22, 45), ("Liam", "Apprentice", 11, 25), ("Sue", "Decorator", 18, 38)]
for r, (a, b, c, d) in enumerate(team, 4):
    wk[f"A{r}"], wk[f"B{r}"], wk[f"C{r}"], wk[f"D{r}"] = a, b, c, d; wk[f"C{r}"].number_format = wk[f"D{r}"].number_format = M
wk["A10"] = "Tip: put your own cost at 0 to see the job's profit including your wage, or your target wage to see true profit."; wk["A10"].font = Font(italic=True, color="777777")
jb = wb.create_sheet("Jobs", 0); title(jb, "Jobs", "Quote vs actual for every job. Costs and payments fill in from the other tabs.")
header(jb, ["Job ID", "Client", "Description", "Start", "Finish", "Status", "Quoted price", "Labour cost", "Materials & other", "Total cost", "Profit", "Margin", "Cost vs budget", "Invoiced", "Paid", "Owed"],
       [8, 14, 22, 10, 10, 12, 12, 11, 13, 11, 11, 8, 12, 11, 11, 11])
jobs = [("J101", "Mr & Mrs Hart", "Kitchen refit", 14800, "Complete", 0.9), ("J102", "Ms Okoye", "Loft boarding & ladder", 3200, "Complete", 1.15), ("J103", "Patel family", "Garden room", 21500, "In progress", 0.6),
        ("J104", "Corner Café", "Shop counter & shelving", 6400, "Complete", 0.8), ("J105", "Mr Byrne", "Bathroom", 9800, "In progress", 0.4), ("J106", "Lime St flats", "Fire doors x12", 7200, "Won", 0), ("J107", "Mrs Dunn", "Decking", 4100, "Quoted", 0), ("J108", "Mr Ali", "Extension 1st fix", 18000, "Lost", 0)]
lab = wb.create_sheet("Labour", 1); title(lab, "Labour log", "Hours worked on each job. Cost comes from the Team tab.")
header(lab, ["Date", "Job ID", "Who", "Hours", "Cost", "What was done"], [11, 8, 12, 8, 10, 28])
co = wb.create_sheet("Costs", 2); title(co, "Materials & other costs", "Materials, subcontractors, hire, skips and anything else charged to a job.")
header(co, ["Date", "Job ID", "Supplier", "Category", "Amount", "Notes"], [11, 8, 18, 15, 11, 24])
pay = wb.create_sheet("Payments", 3); title(pay, "Invoices & payments", "Deposits, stage payments and final invoices.")
header(pay, ["Date", "Job ID", "Type", "Invoiced", "Paid", "Notes"], [11, 8, 14, 11, 11, 22])
ccat = ["Materials", "Subcontractor", "Equipment hire", "Skip / waste", "Fixings & consumables", "Other"]
lr = cr = pr_ = 4
for i, (jid, cli, desc, q, stt, prog) in enumerate(jobs):
    r = 4 + i; s0 = today - dt.timedelta(days=150 - i * 18); jb[f"A{r}"], jb[f"B{r}"], jb[f"C{r}"], jb[f"F{r}"], jb[f"G{r}"] = jid, cli, desc, stt, q
    if stt not in ("Quoted", "Lost"): jb[f"D{r}"] = s0
    if stt == "Complete": jb[f"E{r}"] = s0 + dt.timedelta(days=int(q / 400))
    if prog:
        budget = q * 0.72 * prog; lab_b = budget * 0.45; mat_b = budget * 0.55; spent = 0; d = s0
        while spent < lab_b:
            who = random.choice(team[1:]); h = random.choice([4, 6, 8, 8]); lab[f"A{lr}"] = d; lab[f"B{lr}"] = jid; lab[f"C{lr}"] = who[0]; lab[f"D{lr}"] = h; lab[f"F{lr}"] = random.choice(["Strip out", "First fix", "Fitting", "Second fix", "Finishing", "Snagging"])
            spent += h * who[2]; lr += 1; d += dt.timedelta(days=random.choice([0, 1, 1, 2]))
        spent = 0
        while spent < mat_b:
            a = round(random.uniform(80, 1400), 2); cc = random.choices(ccat, [6, 2, 1, 1, 2, 1])[0]; co[f"A{cr}"] = s0 + dt.timedelta(days=random.randint(0, 30)); co[f"B{cr}"] = jid; co[f"D{cr}"] = cc; co[f"E{cr}"] = a
            co[f"C{cr}"] = {"Materials": random.choice(["Timber Yard Ltd", "BuildBase", "Tile Depot"]), "Subcontractor": random.choice(["J. Sparks Electrical", "FlowRight Plumbing"]), "Equipment hire": "HireAll", "Skip / waste": "QuickSkip", "Fixings & consumables": "Screwfix", "Other": "Misc"}[cc]
            spent += a; cr += 1
        pay[f"A{pr_}"] = s0 - dt.timedelta(days=7); pay[f"B{pr_}"] = jid; pay[f"C{pr_}"] = "Deposit"; pay[f"D{pr_}"] = round(q * 0.25); pay[f"E{pr_}"] = round(q * 0.25); pr_ += 1
        if stt == "Complete":
            pay[f"A{pr_}"] = s0 + dt.timedelta(days=int(q / 400) + 2); pay[f"B{pr_}"] = jid; pay[f"C{pr_}"] = "Final invoice"; pay[f"D{pr_}"] = q - round(q * 0.25)
            pay[f"E{pr_}"] = q - round(q * 0.25) if jid != "J104" else None; pr_ += 1
        elif prog >= 0.5:
            pay[f"A{pr_}"] = s0 + dt.timedelta(days=20); pay[f"B{pr_}"] = jid; pay[f"C{pr_}"] = "Stage payment"; pay[f"D{pr_}"] = round(q * 0.35); pr_ += 1
    elif stt == "Won":
        pay[f"A{pr_}"] = today - dt.timedelta(days=3); pay[f"B{pr_}"] = jid; pay[f"C{pr_}"] = "Deposit"; pay[f"D{pr_}"] = round(q * 0.25); pr_ += 1
dv(jb, '"Quoted,Won,In progress,Complete,Lost"', "F4:F500"); dv(lab, "=Jobs!$A$4:$A$500", "B4:B8000"); dv(lab, "=Team!$A$4:$A$30", "C4:C8000")
dv(co, "=Jobs!$A$4:$A$500", "B4:B8000"); dv(co, '"' + ",".join(ccat) + '"', "D4:D8000"); dv(pay, "=Jobs!$A$4:$A$500", "B4:B3000"); dv(pay, '"Deposit,Stage payment,Final invoice,Variation,Other"', "C4:C3000")
for r in range(4, 501):
    jb[f"H{r}"] = f'=IF(A{r}="","",SUMIFS(Labour!$E$4:$E$8000,Labour!$B$4:$B$8000,A{r}))'; jb[f"I{r}"] = f'=IF(A{r}="","",SUMIFS(Costs!$E$4:$E$8000,Costs!$B$4:$B$8000,A{r}))'
    jb[f"J{r}"] = f'=IF(A{r}="","",H{r}+I{r})'; jb[f"K{r}"] = f'=IF(OR(A{r}="",F{r}="Quoted",F{r}="Lost",F{r}="Won"),"",G{r}-J{r})'; jb[f"L{r}"] = f'=IF(K{r}="","",IFERROR(K{r}/G{r},0))'
    jb[f"M{r}"] = f'=IF(OR(A{r}="",J{r}=0),"",IFERROR(J{r}/(G{r}*Settings!$B$4),0))'
    jb[f"N{r}"] = f'=IF(A{r}="","",SUMIFS(Payments!$D$4:$D$3000,Payments!$B$4:$B$3000,A{r}))'; jb[f"O{r}"] = f'=IF(A{r}="","",SUMIFS(Payments!$E$4:$E$3000,Payments!$B$4:$B$3000,A{r}))'; jb[f"P{r}"] = f'=IF(A{r}="","",N{r}-O{r})'
    jb[f"D{r}"].number_format = jb[f"E{r}"].number_format = "dd mmm yy"; jb[f"L{r}"].number_format = jb[f"M{r}"].number_format = "0%"
    for c in "GHIJKNOP": jb[f"{c}{r}"].number_format = M
for s, col in [("Complete", "D3F9D8"), ("In progress", "D0EBFF"), ("Won", "FFF3BF"), ("Quoted", "F1F3F5"), ("Lost", "E9ECEF")]:
    jb.conditional_formatting.add("F4:F500", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
jb.conditional_formatting.add("M4:M500", FormulaRule(formula=['AND(M4<>"",M4>1)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True, color="C0392B")))
jb.conditional_formatting.add("K4:K500", FormulaRule(formula=['AND(K4<>"",K4<0)'], font=Font(bold=True, color="C0392B")))
jb.freeze_panes = "C4"
for r in range(4, 8001):
    lab[f"A{r}"].number_format = co[f"A{r}"].number_format = "dd mmm yy"; co[f"E{r}"].number_format = lab[f"E{r}"].number_format = M
    lab[f"E{r}"] = f'=IF(OR(C{r}="",D{r}=""),"",D{r}*IFERROR(VLOOKUP(C{r},Team!$A$4:$C$30,3,FALSE),0))'
for r in range(4, 3001): pay[f"A{r}"].number_format = "dd mmm yy"; pay[f"D{r}"].number_format = pay[f"E{r}"].number_format = M
se = wb.create_sheet("Settings", 5); title(se, "Settings", "Cost budget as a share of the quoted price. 'Cost vs budget' turns red over 100%.")
inputs(se, [("Cost budget (% of quote)", 0.72, "0%"), ("Target margin", 0.25, "0%")], start=4, color="E9ECEF")
db = wb.create_sheet("Dashboard", 0); title(db, "Job Costing Dashboard", "Quote vs actual across all jobs.")
kpis(db, [("Jobs in progress", '=COUNTIF(Jobs!F4:F500,"In progress")', "0"), ("Won, not started", '=COUNTIF(Jobs!F4:F500,"Won")', "0"), ("Open quotes value", '=SUMIFS(Jobs!G4:G500,Jobs!F4:F500,"Quoted")', M),
          ("Win rate", '=IFERROR((COUNTIF(Jobs!F4:F500,"Won")+COUNTIF(Jobs!F4:F500,"In progress")+COUNTIF(Jobs!F4:F500,"Complete"))/(COUNTA(Jobs!A4:A500)-COUNTIF(Jobs!F4:F500,"Quoted")),0)', "0%"),
          ("Completed jobs: revenue", '=SUMIFS(Jobs!G4:G500,Jobs!F4:F500,"Complete")', M), ("Completed jobs: profit", '=SUMIFS(Jobs!K4:K500,Jobs!F4:F500,"Complete")', M), ("Completed jobs: average margin", "=IFERROR(B9/B8,0)", "0%"),
          ("Jobs over cost budget", '=COUNTIF(Jobs!M4:M500,">1")', "0"), ("Money owed to you", "=SUM(Jobs!P4:P500)", M), ("Labour cost (all jobs)", "=SUM(Jobs!H4:H500)", M), ("Materials & other (all jobs)", "=SUM(Jobs!I4:I500)", M)], start=4, wa=34)
db["B9"].font = Font(bold=True, size=13, color="2B8A3E"); db["B12"].font = Font(bold=True, size=13, color="C0392B")
db.conditional_formatting.add("B10", FormulaRule(formula=["B10<Settings!B5"], font=Font(bold=True, color="C0392B")))
bc = BarChart(); bc.title = "Quoted price vs total cost by job"; bc.height = 8; bc.width = 18
bc.add_data(Reference(jb, min_col=7, min_row=3, max_row=8), titles_from_data=True); bc.add_data(Reference(jb, min_col=10, min_row=3, max_row=8), titles_from_data=True); bc.set_categories(Reference(jb, min_col=1, min_row=4, max_row=8)); db.add_chart(bc, "D3")
howto(wb, C, ["1. Team: each person's cost per hour (wage plus on-costs) and charge-out rate.",
              "2. Jobs: one row per job with client, description, dates, status and quoted price. Labour, materials, total cost, profit, margin, cost vs budget, invoiced, paid and owed fill in by themselves.",
              "3. Labour: hours worked per job and person. Costs: materials, subcontractors, hire, skips and other costs per job. Payments: deposits, stage payments and final invoices.",
              "4. Settings: your cost budget as a % of the quote and your target margin. Jobs that go over budget turn red.",
              "5. Dashboard: jobs on, open quotes, win rate, revenue, profit and margin on completed jobs, jobs over budget and money owed. Delete the sample data first."])
wb.save(OUT / "Contractor-Job-Costing-Tracker.xlsx")

# 5. Grant application tracker
C = "0B7285"; title, header = kit(C); wb = Workbook(); ap = wb.active; ap.title = "Applications"
title(ap, "Applications", "Every grant you're researching, writing or waiting on. Days left and alerts update by themselves.")
header(ap, ["Funder", "Programme", "Amount requested", "Deadline", "Days left", "Submitted", "Decision expected", "Status", "Amount awarded", "Report due", "Contact", "Website", "Notes"], [18, 20, 13, 11, 9, 11, 13, 12, 13, 11, 16, 18, 22])
apps = [("Community Foundation", "Small Grants", 5000, 40, "Drafting"), ("Arts Council", "Project Grants", 15000, -120, "Awarded"), ("Lottery Fund", "Awards for All", 10000, -60, "Submitted"), ("Rotary Club", "Local Projects", 1500, -200, "Awarded"),
        ("Green Futures Trust", "Climate Action", 25000, -90, "Declined"), ("City Council", "Neighbourhood Fund", 3000, 12, "Drafting"), ("Hope Foundation", "Youth Programmes", 8000, 75, "Researching"), ("Tech for Good", "Digital Inclusion", 12000, -30, "Submitted"),
        ("Heritage Trust", "Restoration", 20000, 120, "Researching"), ("Local Bank", "Community Pot", 2000, -150, "Awarded")]
for r, (f, p, a, dd, stt) in enumerate(apps, 4):
    dl = today + dt.timedelta(days=dd); ap[f"A{r}"], ap[f"B{r}"], ap[f"C{r}"], ap[f"D{r}"], ap[f"H{r}"] = f, p, a, dl, stt
    if stt in ("Submitted", "Awarded", "Declined"): ap[f"F{r}"] = dl - dt.timedelta(days=2); ap[f"G{r}"] = dl + dt.timedelta(days=90)
    if stt == "Awarded": ap[f"I{r}"] = a if a < 10000 else round(a * 0.8); ap[f"J{r}"] = dl + dt.timedelta(days=365)
    ap[f"K{r}"] = random.choice(["Grants team", "J. Evans", "Programme officer", "M. Clarke"]); ap[f"L{r}"] = f.lower().replace(" ", "") + ".org"
dv(ap, '"Researching,Drafting,Submitted,Awarded,Declined,Withdrawn"', "H4:H1000")
for r in range(4, 1001):
    ap[f"E{r}"] = f'=IF(OR(D{r}="",AND(H{r}<>"Researching",H{r}<>"Drafting")),"",D{r}-TODAY())'
    for c in "DFGJ": ap[f"{c}{r}"].number_format = "dd mmm yy"
    ap[f"C{r}"].number_format = ap[f"I{r}"].number_format = M
for s, col in [("Researching", "F1F3F5"), ("Drafting", "FFF3BF"), ("Submitted", "D0EBFF"), ("Awarded", "D3F9D8"), ("Declined", "FFC9C9"), ("Withdrawn", "E9ECEF")]:
    ap.conditional_formatting.add("H4:H1000", CellIsRule(operator="equal", formula=[f'"{s}"'], fill=PatternFill("solid", fgColor=col)))
ap.conditional_formatting.add("E4:E1000", FormulaRule(formula=['AND(E4<>"",E4<=14)'], fill=PatternFill("solid", fgColor="FFC9C9"), font=Font(bold=True, color="C0392B")))
ap.conditional_formatting.add("J4:J1000", FormulaRule(formula=['AND(J4<>"",J4-TODAY()<=30,J4>=TODAY())'], font=Font(bold=True, color="E8590C")))
ap.freeze_panes = "B4"
sp = wb.create_sheet("Spending", 1); title(sp, "Spending against awards", "Log spending for each awarded grant so you can report on it.")
header(sp, ["Date", "Funder", "Item", "Budget line", "Amount", "Receipt?"], [11, 20, 24, 16, 11, 10])
for r, (f, it, bl, a) in enumerate([("Arts Council", "Artist fees", "Staff", 4200), ("Arts Council", "Venue hire", "Venue", 1800), ("Arts Council", "Printing", "Marketing", 650), ("Rotary Club", "Sports kit", "Equipment", 900), ("Local Bank", "Garden tools", "Equipment", 780), ("Arts Council", "Materials", "Materials", 1150), ("Local Bank", "Seeds & compost", "Materials", 320)], 4):
    sp[f"A{r}"] = today - dt.timedelta(days=random.randint(10, 100)); sp[f"B{r}"], sp[f"C{r}"], sp[f"D{r}"], sp[f"E{r}"], sp[f"F{r}"] = f, it, bl, a, "Yes"
dv(sp, "=Applications!$A$4:$A$1000", "B4:B5000"); dv(sp, '"Yes,No"', "F4:F5000")
for r in range(4, 5001): sp[f"A{r}"].number_format = "dd mmm yy"; sp[f"E{r}"].number_format = M
aw = wb.create_sheet("Awards", 1); title(aw, "Awarded grants", "Awarded, spent and left for each grant, with report dates.")
header(aw, ["Funder", "Awarded", "Spent", "Left", "% spent", "Report due", "Days to report"], [22, 12, 12, 12, 10, 12, 13], freeze=False)
for i in range(15):
    r = 4 + i; k = i + 1
    aw[f"A{r}"] = f'=IFERROR(INDEX(Applications!$A$4:$A$1000,_xlfn.AGGREGATE(15,6,(ROW(Applications!$A$4:$A$1000)-3)/(Applications!$H$4:$H$1000="Awarded"),{k})),"")'
    aw[f"B{r}"] = f'=IF(A{r}="","",SUMIFS(Applications!$I$4:$I$1000,Applications!$A$4:$A$1000,A{r},Applications!$H$4:$H$1000,"Awarded"))'
    aw[f"C{r}"] = f'=IF(A{r}="","",SUMIFS(Spending!$E$4:$E$5000,Spending!$B$4:$B$5000,A{r}))'; aw[f"D{r}"] = f'=IF(A{r}="","",B{r}-C{r})'; aw[f"E{r}"] = f'=IF(A{r}="","",IFERROR(C{r}/B{r},0))'
    aw[f"F{r}"] = f'=IF(A{r}="","",IFERROR(INDEX(Applications!$J$4:$J$1000,MATCH(A{r},Applications!$A$4:$A$1000,0)),""))'; aw[f"G{r}"] = f'=IF(OR(A{r}="",F{r}=""),"",F{r}-TODAY())'
    for c in "BCD": aw[f"{c}{r}"].number_format = M
    aw[f"E{r}"].number_format = "0%"; aw[f"F{r}"].number_format = "dd mmm yy"
aw.conditional_formatting.add("E4:E18", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="3BC9DB"))
db = wb.create_sheet("Dashboard", 0); title(db, "Grant Dashboard", "Your funding pipeline at a glance.")
kpis(db, [("Applications tracked", "=COUNTA(Applications!A4:A1000)", "0"), ("In progress (researching / drafting)", '=COUNTIF(Applications!H4:H1000,"Researching")+COUNTIF(Applications!H4:H1000,"Drafting")', "0"),
          ("Waiting for a decision", '=COUNTIF(Applications!H4:H1000,"Submitted")', "0"), ("Value waiting for a decision", '=SUMIFS(Applications!C4:C1000,Applications!H4:H1000,"Submitted")', M),
          ("Total awarded", "=SUM(Applications!I4:I1000)", M), ("Success rate (decided)", '=IFERROR(COUNTIF(Applications!H4:H1000,"Awarded")/(COUNTIF(Applications!H4:H1000,"Awarded")+COUNTIF(Applications!H4:H1000,"Declined")),0)', "0%"),
          ("Deadlines in next 30 days", '=COUNTIFS(Applications!D4:D1000,">="&TODAY(),Applications!D4:D1000,"<="&TODAY()+30,Applications!H4:H1000,"Drafting")+COUNTIFS(Applications!D4:D1000,">="&TODAY(),Applications!D4:D1000,"<="&TODAY()+30,Applications!H4:H1000,"Researching")', "0"),
          ("Next deadline", '=IFERROR(INDEX(Applications!A4:A1000,MATCH(_xlfn.MINIFS(Applications!D4:D1000,Applications!D4:D1000,">="&TODAY(),Applications!H4:H1000,"Drafting"),Applications!D4:D1000,0))&" · "&TEXT(_xlfn.MINIFS(Applications!D4:D1000,Applications!D4:D1000,">="&TODAY(),Applications!H4:H1000,"Drafting"),"dd mmm"),"None")', "@"),
          ("Awarded money still to spend", "=SUM(Awards!D4:D18)", M), ("Next report due", '=IFERROR(TEXT(_xlfn.MINIFS(Applications!J4:J1000,Applications!J4:J1000,">="&TODAY()),"dd mmm yyyy"),"None")', "@")], start=4, wa=36)
db["B8"].font = Font(bold=True, size=13, color=C); db.column_dimensions["B"].width = 26
header(db, ["Status", "Applications", "Value requested"], [36, 26, 15], row=16, freeze=False)
for i, s in enumerate(["Researching", "Drafting", "Submitted", "Awarded", "Declined", "Withdrawn"]):
    r = 17 + i; db[f"A{r}"] = s; db[f"B{r}"] = f"=COUNTIF(Applications!$H$4:$H$1000,A{r})"; db[f"C{r}"] = f"=SUMIFS(Applications!$C$4:$C$1000,Applications!$H$4:$H$1000,A{r})"; db[f"C{r}"].number_format = M
bc = BarChart(); bc.title = "Value requested by status"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=16, max_row=22), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=22)); db.add_chart(bc, "E3")
bc2 = BarChart(); bc2.type = "bar"; bc2.title = "Awarded vs spent"; bc2.height = 7; bc2.width = 15
bc2.add_data(Reference(aw, min_col=2, min_row=3, max_row=6), titles_from_data=True); bc2.add_data(Reference(aw, min_col=3, min_row=3, max_row=6), titles_from_data=True); bc2.set_categories(Reference(aw, min_col=1, min_row=4, max_row=6)); db.add_chart(bc2, "E18")
howto(wb, C, ["1. Applications: funder, programme, amount requested, deadline, dates submitted and decision expected, status, amount awarded, report due date, contact and website. Deadlines within 14 days turn red while you're still researching or drafting.",
              "2. Spending: log spending against each awarded grant, with a budget line and whether you have the receipt.",
              "3. Awards: each awarded grant with amount, spent, left, % spent and days to the report.",
              "4. Dashboard: applications in progress, waiting and awarded, success rate, upcoming deadlines, the next deadline, money still to spend and the next report due.",
              "5. Works for charities, community groups, artists and researchers. Delete the sample rows first."])
wb.save(OUT / "Grant-Application-Tracker.xlsx")
print("built 5")
