"""Round 35 spreadsheet products into products/. Run: python3 make_batch30.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(35)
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

# 1. Unpaid invoices & accounts receivable tracker
C = "1098AD"; title, header = kit(C); wb = Workbook(); iv = wb.active; iv.title = "Invoices"
title(iv, "Invoices", "One row per invoice. Payments are logged on the Payments sheet and the balance, status and age fill in.")
header(iv, ["Invoice no.", "Client", "Issue date", "Terms (days)", "Due date", "Amount", "Paid", "Balance", "Status", "Days overdue", "Age bucket", "Date fully paid", "Days to pay", "Last reminder", "Notes"],
       [11, 20, 11, 8, 11, 11, 11, 11, 10, 9, 11, 12, 8, 12, 24])
CL = ["Bluebell Café", "Northline Logistics", "Harper & Co", "Studio Verde", "Oakwood School", "Pixel Forge", "Riverside Dental", "Marlow Estates"]
inv = []; pays = []
for k in range(48):
    d = today - dt.timedelta(days=int(330 - k * 6.8) + random.randint(0, 3)); cl = random.choice(CL); terms = random.choice([14, 30, 30, 30, 45]); amt = round(random.choice([180, 250, 420, 600, 850, 1200, 1650, 2400]) * random.uniform(.9, 1.15), 2)
    no = f"INV-{1001 + k}"; inv.append((no, cl, d, terms, amt))
    due = d + dt.timedelta(days=terms); r = random.random()
    if due < today - dt.timedelta(days=20) and r < .93 or due >= today - dt.timedelta(days=20) and r < .35:
        pd_ = min(today - dt.timedelta(days=1), due + dt.timedelta(days=random.randint(-8, 25)))
        if pd_ > d:
            if random.random() < .15: pays.append((pd_ - dt.timedelta(days=12), no, round(amt / 2, 2), "Bank transfer")); pays.append((pd_, no, round(amt - round(amt / 2, 2), 2), "Bank transfer"))
            else: pays.append((pd_, no, amt, random.choice(["Bank transfer", "Card", "Bank transfer", "Cheque"])))
    elif due < today and random.random() < .2: pays.append((due + dt.timedelta(days=5), no, round(amt * .4, 2), "Bank transfer"))
for i, (no, cl, d, terms, amt) in enumerate(inv):
    rr = 4 + i; iv[f"A{rr}"], iv[f"B{rr}"], iv[f"C{rr}"], iv[f"D{rr}"], iv[f"F{rr}"] = no, cl, d, terms, amt
P = "Payments!"
for rr in range(4, 404):
    for x in "CENL": iv[f"{x}{rr}"].number_format = "dd mmm yyyy"
    for x in "FGH": iv[f"{x}{rr}"].number_format = M
    for x in "ABCDFNO": iv[f"{x}{rr}"].fill = BLUE
    iv[f"E{rr}"] = f'=IF(OR(A{rr}="",C{rr}=""),"",C{rr}+N(D{rr}))'
    iv[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS({P}$C$4:$C$1003,{P}$B$4:$B$1003,A{rr}))'
    iv[f"H{rr}"] = f'=IF(A{rr}="","",N(F{rr})-N(G{rr}))'
    iv[f"I{rr}"] = f'=IF(A{rr}="","",IF(H{rr}<=0.005,"Paid",IF(TODAY()>E{rr},"Overdue","Not due")))'
    iv[f"J{rr}"] = f'=IF(I{rr}="Overdue",TODAY()-E{rr},"")'
    iv[f"K{rr}"] = f'=IF(OR(A{rr}="",I{rr}="Paid"),"",IF(I{rr}="Not due","Current",IF(J{rr}<=30,"1-30 days",IF(J{rr}<=60,"31-60 days",IF(J{rr}<=90,"61-90 days","90+ days")))))'
    iv[f"L{rr}"] = f'=IF(I{rr}="Paid",_xlfn.MAXIFS({P}$A$4:$A$1003,{P}$B$4:$B$1003,A{rr}),"")'
    iv[f"M{rr}"] = f'=IF(L{rr}="","",L{rr}-C{rr})'
iv.conditional_formatting.add("I4:I403", FormulaRule(formula=['I4="Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
iv.conditional_formatting.add("I4:I403", FormulaRule(formula=['I4="Paid"'], fill=PatternFill("solid", fgColor="D3F9D8")))
pm = wb.create_sheet("Payments"); title(pm, "Payments received", "One row per payment. Use the invoice number exactly as on the Invoices sheet; part payments are fine.")
header(pm, ["Date", "Invoice no.", "Amount", "Method", "Reference"], [12, 12, 12, 15, 22])
for i, (d, no, a, mth) in enumerate(sorted(pays)):
    rr = 4 + i; pm[f"A{rr}"], pm[f"B{rr}"], pm[f"C{rr}"], pm[f"D{rr}"] = d, no, a, mth
for rr in range(4, 1004): pm[f"A{rr}"].number_format = "dd mmm yyyy"; pm[f"C{rr}"].number_format = M
dv(pm, "=Invoices!$A$4:$A$403", "B4:B1003"); dv(pm, '"Bank transfer,Card,Cash,Cheque,PayPal,Other"', "D4:D1003")
I = "Invoices!"; db = wb.create_sheet("Dashboard", 0); title(db, "Money Owed to You", "As of today. The year in B3 drives the monthly table.")
year_cell(db)
kpis(db, [("Outstanding", f"=SUMIFS({I}H4:H403,{I}I4:I403,\"<>Paid\")", M), ("Overdue", f'=SUMIFS({I}H4:H403,{I}I4:I403,"Overdue")', M), ("Share overdue", "=IFERROR(B5/B4,0)", "0%"),
          ("Overdue invoices", f'=COUNTIF({I}I4:I403,"Overdue")', "0"), ("Over 60 days", f'=SUMIFS({I}H4:H403,{I}K4:K403,"61-90 days")+SUMIFS({I}H4:H403,{I}K4:K403,"90+ days")', M),
          ("Average days to pay", f"=IFERROR(AVERAGE({I}M4:M403),0)", "0.0"), ("Invoiced this year", f'=SUMIFS({I}F4:F403,{I}C4:C403,">="&DATE(B3,1,1),{I}C4:C403,"<"&DATE(B3+1,1,1))', M),
          ("Collected this year", f'=SUMIFS({P}C4:C1003,{P}A4:A1003,">="&DATE(B3,1,1),{P}A4:A1003,"<"&DATE(B3+1,1,1))', M)], start=4, wa=24)
db["D3"], db["E3"], db["F3"] = "Age", "Amount", "Invoices"
for k, b in enumerate(["Current", "1-30 days", "31-60 days", "61-90 days", "90+ days"]):
    rr = 4 + k; db[f"D{rr}"] = b; db[f"E{rr}"] = f'=SUMIFS({I}$H$4:$H$403,{I}$K$4:$K$403,D{rr})'; db[f"E{rr}"].number_format = M; db[f"F{rr}"] = f'=COUNTIF({I}$K$4:$K$403,D{rr})'
db["H3"], db["I3"], db["J3"], db["K3"] = "Client", "Outstanding", "Overdue", "Avg days to pay"
for k in range(12):
    rr = 4 + k; db[f"H{rr}"] = CL[k] if k < len(CL) else None; db[f"H{rr}"].fill = BLUE
    db[f"I{rr}"] = f'=IF(H{rr}="","",SUMIFS({I}$H$4:$H$403,{I}$B$4:$B$403,H{rr},{I}$I$4:$I$403,"<>Paid"))'; db[f"J{rr}"] = f'=IF(H{rr}="","",SUMIFS({I}$H$4:$H$403,{I}$B$4:$B$403,H{rr},{I}$I$4:$I$403,"Overdue"))'
    db[f"K{rr}"] = f'=IF(H{rr}="","",IFERROR(AVERAGEIFS({I}$M$4:$M$403,{I}$B$4:$B$403,H{rr}),""))'; db[f"K{rr}"].number_format = "0.0"
    for x in "IJ": db[f"{x}{rr}"].number_format = M
for c in "DEFHIJK": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 12
db.column_dimensions["H"].width = 20
months_table(db, 17, [("Invoiced", M, f'SUMIFS({I}$F$4:$F$403,{I}$C$4:$C$403,">="&{{m1}},{I}$C$4:$C$403,"<"&{{m2}})'), ("Collected", M, f'SUMIFS({P}$C$4:$C$1003,{P}$A$4:$A$1003,">="&{{m1}},{P}$A$4:$A$1003,"<"&{{m2}})')])
db.column_dimensions["A"].width = 24
bc = BarChart(); bc.title = "Outstanding by age"; bc.height = 7; bc.width = 12; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=3, max_row=8), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=8)); db.add_chart(bc, "E17")
howto(wb, C, ["1. Invoices: add each invoice with its number, client, issue date, payment terms in days and amount. The due date, balance, status (Not due, Overdue or Paid), days overdue and age bucket fill in.",
              "2. Payments: log every payment with the date and invoice number. Part payments add up automatically, and the date fully paid and days to pay show once the balance reaches zero.",
              "3. Dashboard: total outstanding and overdue, the share overdue, money over 60 days old, average days to pay, an aging table and chart, a client table (type your client names in column H) and invoiced vs collected per month.",
              "4. Tip: sort or filter the Invoices sheet by Status to see who to chase, and note the date of each reminder you send.",
              "5. The sample is a small agency's year of invoices; overwrite it with your own."])
wb.save(OUT / "Unpaid-Invoice-Tracker.xlsx")

# 2. Till cash-up & daily takings log
C = "087F5B"; title, header = kit(C); wb = Workbook(); ct = wb.active; ct.title = "Count"
title(ct, "Cash count", "Count the till at close. Enter how many of each note and coin; change the denominations to match your currency.")
header(ct, ["Note / coin", "How many", "Value"], [14, 11, 12], row=3, freeze=False)
for i, (d, q_) in enumerate(zip([200, 100, 50, 20, 10, 5, 2, 1, 0.5, 0.2, 0.1, 0.05], [0, 2, 5, 14, 22, 18, 25, 31, 20, 26, 30, 14])):
    rr = 4 + i; ct[f"A{rr}"], ct[f"B{rr}"] = d, q_; ct[f"A{rr}"].number_format = M; ct[f"A{rr}"].fill = BLUE; ct[f"B{rr}"].fill = BLUE
    ct[f"C{rr}"] = f"=N(A{rr})*N(B{rr})"; ct[f"C{rr}"].number_format = M
for rr in range(16, 20): ct[f"C{rr}"] = f"=N(A{rr})*N(B{rr})"; ct[f"C{rr}"].number_format = M; ct[f"A{rr}"].fill = BLUE; ct[f"B{rr}"].fill = BLUE
inputs(ct, [("Cash counted", "=SUM(C4:C19)", M), ("Float to leave in the till", 150, M), ("Cash to bank", "=B21-B22", M)], start=21)
ct["B21"].fill = SOFT; ct["B23"].fill = SOFT; ct.column_dimensions["A"].width = 26
ct["A25"] = "Copy the cash counted into today's row on the Log sheet."; ct["A25"].font = Font(italic=True, color="777777")
lg = wb.create_sheet("Log"); title(lg, "Daily takings log", "One row per till per day. Blue cells are yours; expected cash and over/short work themselves out.")
header(lg, ["Date", "Day", "Till / shift", "Staff", "Opening float", "Cash sales (till report)", "Card sales", "Other (vouchers, apps)", "Paid outs", "Expected cash", "Cash counted", "Over / short", "Total takings", "Banked", "Notes"],
       [11, 6, 10, 11, 10, 12, 11, 12, 9, 11, 11, 10, 12, 10, 24])
STAFF = ["Mia", "Josh", "Priya", "Leon"]; rr = 4
d0 = today - dt.timedelta(days=70)
for k in range(70):
    d = d0 + dt.timedelta(days=k)
    if d.weekday() == 6: continue
    cs = round(random.uniform(180, 520) * (1.35 if d.weekday() >= 4 else 1), 2); cd = round(cs * random.uniform(1.6, 2.6), 2); ot = round(random.choice([0, 0, 0, 12, 25, 40]), 2); po = random.choice([0, 0, 0, 8.5, 14.2, 22])
    diff = random.choices([0, 0, 0, -0.5, 0.2, -5, 1, -10, -20, 2.5], [30, 20, 10, 8, 8, 6, 6, 4, 2, 6])[0]
    lg[f"A{rr}"], lg[f"C{rr}"], lg[f"D{rr}"], lg[f"E{rr}"], lg[f"F{rr}"], lg[f"G{rr}"], lg[f"H{rr}"], lg[f"I{rr}"], lg[f"K{rr}"] = d, "Till 1", random.choice(STAFF), 150, cs, cd, ot, po, round(150 + cs - po + diff, 2)
    if diff <= -10: lg[f"O{rr}"] = "Checked till roll"
    rr += 1
for rr in range(4, 504):
    lg[f"A{rr}"].number_format = "dd mmm yyyy"
    for x in "EFGHIJKLMN": lg[f"{x}{rr}"].number_format = M
    for x in "ACDEFGHIKO": lg[f"{x}{rr}"].fill = BLUE
    lg[f"B{rr}"] = f'=IF(A{rr}="","",{wkday(f"A{rr}")})'
    lg[f"J{rr}"] = f'=IF(A{rr}="","",N(E{rr})+N(F{rr})-N(I{rr}))'
    lg[f"L{rr}"] = f'=IF(OR(A{rr}="",K{rr}=""),"",K{rr}-J{rr})'
    lg[f"M{rr}"] = f'=IF(A{rr}="","",N(F{rr})+N(G{rr})+N(H{rr}))'
    lg[f"N{rr}"] = f'=IF(OR(A{rr}="",K{rr}=""),"",K{rr}-Count!$B$22)'
lg.conditional_formatting.add("L4:L503", CellIsRule(operator="lessThan", formula=["-0.995"], fill=PatternFill("solid", fgColor="FFC9C9")))
lg.conditional_formatting.add("L4:L503", CellIsRule(operator="greaterThan", formula=["0.995"], fill=PatternFill("solid", fgColor="FFF3BF")))
G = "Log!"; db = wb.create_sheet("Dashboard", 0); title(db, "Takings Dashboard", "From the Log sheet. Differences under 1.00 count as balanced.")
year_cell(db)
kpis(db, [("Days logged", f"=COUNT({G}A4:A503)", "0"), ("Total takings", f"=SUM({G}M4:M503)", M), ("Average per day", "=IFERROR(B5/B4,0)", M),
          ("Cash share", f"=IFERROR(SUM({G}F4:F503)/B5,0)", "0%"), ("Net over / short", f"=SUM({G}L4:L503)", M), ("Days short (over 1.00)", f'=COUNTIF({G}L4:L503,"<-0.995")', "0"),
          ("Days over (over 1.00)", f'=COUNTIF({G}L4:L503,">0.995")', "0"), ("Biggest short", f"=MIN(0,MIN({G}L4:L503))", M), ("Paid outs", f"=SUM({G}I4:I503)", M), ("Banked", f"=SUM({G}N4:N503)", M)], start=4, wa=24)
db["D3"], db["E3"], db["F3"], db["G3"] = "Staff", "Shifts", "Takings", "Over / short"
for k in range(8):
    rr = 4 + k; db[f"D{rr}"] = STAFF[k] if k < len(STAFF) else None; db[f"D{rr}"].fill = BLUE
    db[f"E{rr}"] = f'=IF(D{rr}="","",COUNTIF({G}$D$4:$D$503,D{rr}))'; db[f"F{rr}"] = f'=IF(D{rr}="","",SUMIFS({G}$M$4:$M$503,{G}$D$4:$D$503,D{rr}))'; db[f"G{rr}"] = f'=IF(D{rr}="","",SUMIFS({G}$L$4:$L$503,{G}$D$4:$D$503,D{rr}))'
    for x in "FG": db[f"{x}{rr}"].number_format = M
db["I3"], db["J3"] = "Day", "Avg takings"
for k, wd in enumerate(WD7):
    rr = 4 + k; db[f"I{rr}"] = wd; db[f"J{rr}"] = f'=IFERROR(AVERAGEIFS({G}$M$4:$M$503,{G}$B$4:$B$503,I{rr}),0)'; db[f"J{rr}"].number_format = M
for c in "DEFGIJ": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 12
months_table(db, 16, [("Takings", M, f'SUMIFS({G}$M$4:$M$503,{G}$A$4:$A$503,">="&{{m1}},{G}$A$4:$A$503,"<"&{{m2}})'), ("Over / short", M, f'SUMIFS({G}$L$4:$L$503,{G}$A$4:$A$503,">="&{{m1}},{G}$A$4:$A$503,"<"&{{m2}})')])
db.column_dimensions["A"].width = 24
bc = BarChart(); bc.title = "Average takings by day"; bc.height = 7; bc.width = 12; bc.legend = None
bc.add_data(Reference(db, min_col=10, min_row=3, max_row=10), titles_from_data=True); bc.set_categories(Reference(db, min_col=9, min_row=4, max_row=10)); db.add_chart(bc, "E16")
howto(wb, C, ["1. Count: at close, enter how many of each note and coin. It totals the cash and, after the float you leave in the till, shows how much to bank. Change the denominations to match your currency.",
              "2. Log: one row per till per day with the opening float, the cash, card and other sales from your till report, and any cash paid out (for example milk or a window cleaner). Enter the cash you counted.",
              "3. Expected cash = float + cash sales − paid outs. Over/short shows the difference (red when short by more than 1.00, yellow when over). Banked = counted − the float on the Count sheet.",
              "4. Dashboard: total and average takings, cash share, net over/short, days short or over, the biggest short, takings and differences per staff member and per weekday, and a monthly table.",
              "5. The sample is a small café's last ten weeks; overwrite it with your own."])
wb.save(OUT / "Till-Cash-Up-Sheet.xlsx")

# 3. Recipe nutrition calculator
C = "C2255C"; title, header = kit(C); wb = Workbook(); rc = wb.active; rc.title = "Recipe"
title(rc, "Recipe", "Pick each ingredient from the list and enter its weight in grams. Nutrition per serving works itself out.")
inputs(rc, [("Recipe name", "Chicken & vegetable pasta bake", None), ("Servings", 4, "0"), ("Cooked weight (g, optional)", None, "#,##0")], start=4)
rc["B4"].fill = BLUE; rc["B6"].fill = BLUE; rc.column_dimensions["A"].width = 26
NUT = ["Energy (kcal)", "Protein (g)", "Carbs (g)", "of which sugars (g)", "Fat (g)", "of which saturates (g)", "Fibre (g)", "Salt (g)"]
header(rc, ["Ingredient", "Grams"] + NUT, [26, 9] + [11] * 8, row=9, freeze=False)
for i, (f, g) in enumerate([("Pasta (dry)", 320), ("Chicken breast (raw)", 450), ("Broccoli", 250), ("Onion", 150), ("Tinned chopped tomatoes", 400), ("Cheddar cheese", 80), ("Olive oil", 15), ("Garlic", 10), ("Mushrooms", 150)]):
    rc[f"A{10 + i}"], rc[f"B{10 + i}"] = f, g
FD = "Foods!"
for rr in range(10, 40):
    rc[f"A{rr}"].fill = BLUE; rc[f"B{rr}"].fill = BLUE
    for j in range(8):
        c = L(3 + j); rc[f"{c}{rr}"] = f'=IF(OR(A{rr}="",B{rr}=""),"",IFERROR(N(B{rr})/100*INDEX({FD}${L(2 + j)}$4:${L(2 + j)}$203,MATCH(A{rr},{FD}$A$4:$A$203,0)),"?"))'
        rc[f"{c}{rr}"].number_format = "0.0" if j else "0"
rc["A40"] = "Whole recipe"; rc["A41"] = "Per serving"; rc["A42"] = "Per 100 g"
for x in ("A40", "A41", "A42"): rc[x].font = Font(bold=True)
rc["B40"] = "=SUM(B10:B39)"
for j in range(8):
    c = L(3 + j); rc[f"{c}40"] = f"=SUM({c}10:{c}39)"; rc[f"{c}41"] = f"=IFERROR({c}40/$B$5,0)"; rc[f"{c}42"] = f"=IFERROR({c}40/IF(N($B$6)>0,$B$6,$B$40)*100,0)"
    for r_ in (40, 41, 42): rc[f"{c}{r_}"].number_format = "0" if j == 0 else "0.0"; rc[f"{c}{r_}"].fill = SOFT
dv(rc, f"={FD}$A$4:$A$203", "A10:A39")
fd = wb.create_sheet("Foods"); title(fd, "Foods (per 100 g)", "Typical values. Check your packet labels and add your own foods at the bottom of the list.")
header(fd, ["Food"] + NUT, [28] + [11] * 8)
FOODS = [("Wholemeal bread", 217, 9.4, 42, 2.8, 2.5, .5, 7, 1.0), ("White rice (dry)", 360, 7, 79, .1, .6, .2, .4, 0), ("Pasta (dry)", 355, 12.5, 72, 3, 1.5, .3, 3, 0), ("Rolled oats", 375, 11, 60, 1, 8, 1.5, 9, 0),
         ("Plain flour", 345, 10, 72, 1.5, 1.3, .2, 3, 0), ("Potatoes", 77, 2, 17, .8, .1, 0, 2.2, 0), ("Chicken breast (raw)", 106, 24, 0, 0, 1.1, .3, 0, .2), ("Beef mince 10% fat (raw)", 176, 20, 0, 0, 10, 4.5, 0, .2),
         ("Salmon (raw)", 208, 20, 0, 0, 13, 3, 0, .1), ("Tuna, tinned in water", 116, 26, 0, 0, 1, .3, 0, .8), ("Back bacon (raw)", 215, 16.5, 0, 0, 16.5, 6, 0, 2.5), ("Eggs", 143, 12.6, .7, .4, 9.5, 3, 0, .35),
         ("Tofu (firm)", 144, 15.8, 2.8, .6, 8.7, 1.3, 2.3, 0), ("Milk, semi-skimmed", 47, 3.5, 4.8, 4.8, 1.7, 1.1, 0, .1), ("Greek yogurt (0% fat)", 57, 10, 3.6, 3.6, .2, .1, 0, .1), ("Cheddar cheese", 416, 25, .1, .1, 35, 22, 0, 1.8),
         ("Mozzarella", 254, 18.5, 2.2, 1, 19.5, 12, 0, .5), ("Butter (salted)", 744, .6, .6, .6, 82, 52, 0, 1.5), ("Double cream", 449, 1.7, 2.7, 2.7, 48, 30, 0, .1), ("Olive oil", 884, 0, 0, 0, 100, 14, 0, 0),
         ("Coconut milk (tinned)", 230, 2.3, 6, 3.3, 24, 21, 0, .04), ("Sugar", 400, 0, 100, 100, 0, 0, 0, 0), ("Honey", 304, .3, 82, 82, 0, 0, .2, 0), ("Dark chocolate 70%", 600, 8, 46, 24, 43, 24, 11, 0),
         ("Peanut butter", 588, 25, 20, 9, 50, 10, 6, 1.1), ("Almonds", 579, 21, 22, 4.4, 50, 3.8, 12.5, 0), ("Red lentils (dry)", 358, 24, 60, 2, 1.5, .2, 11, 0), ("Chickpeas, tinned (drained)", 119, 7, 16, .4, 2.5, .3, 5, .3),
         ("Black beans, tinned (drained)", 114, 7.5, 16, .3, .5, .1, 7, .4), ("Frozen peas", 81, 5.4, 14, 5.7, .4, .1, 5.1, 0), ("Onion", 40, 1.1, 9.3, 4.2, .1, 0, 1.7, 0), ("Garlic", 149, 6.4, 33, 1, .5, .1, 2.1, 0),
         ("Carrot", 41, .9, 9.6, 4.7, .2, 0, 2.8, .2), ("Tomato", 18, .9, 3.9, 2.6, .2, 0, 1.2, 0), ("Tinned chopped tomatoes", 24, 1.2, 3.8, 3.5, .2, 0, 1, .1), ("Broccoli", 34, 2.8, 6.6, 1.7, .4, 0, 2.6, 0),
         ("Spinach", 23, 2.9, 3.6, .4, .4, 0, 2.2, .2), ("Bell pepper", 31, 1, 6, 4.2, .3, 0, 2.1, 0), ("Mushrooms", 22, 3.1, 3.3, 2, .3, 0, 1, 0), ("Banana", 89, 1.1, 23, 12, .3, .1, 2.6, 0),
         ("Apple", 52, .3, 14, 10, .2, 0, 2.4, 0), ("Salt", 0, 0, 0, 0, 0, 0, 0, 100)]
for i, r_ in enumerate(sorted(FOODS)):
    for j, v in enumerate(r_): fd.cell(4 + i, 1 + j, v)
for rr in range(4, 204):
    for x in "ABCDEFGHI": fd[f"{x}{rr}"].fill = BLUE if rr >= 4 + len(FOODS) else PatternFill()
db = wb.create_sheet("Label", 0); title(db, "Nutrition Label", "Per serving and per 100 g, with % of the reference intake for an average adult (2000 kcal).")
db["A3"] = "=Recipe!B4"; db["A3"].font = Font(bold=True, size=14)
for c, t in zip("ABCD", ["Nutrient", "Per serving", "Per 100 g", "% of reference intake"]): db[f"{c}5"] = t; db[f"{c}5"].font = Font(bold=True)
RI = [2000, 50, 260, 90, 70, 20, 30, 6]
for j, (n, ri) in enumerate(zip(NUT, RI)):
    rr = 6 + j; c = L(3 + j); db[f"A{rr}"] = n; db[f"B{rr}"] = f"=Recipe!{c}41"; db[f"C{rr}"] = f"=Recipe!{c}42"; db[f"D{rr}"] = f"=IFERROR(B{rr}/F{rr},0)"; db[f"F{rr}"] = ri
    db[f"B{rr}"].number_format = db[f"C{rr}"].number_format = "0" if j == 0 else "0.0"; db[f"D{rr}"].number_format = "0%"; db[f"F{rr}"].fill = BLUE
db["F5"] = "Reference intake"; db["F5"].font = Font(bold=True)
db.conditional_formatting.add("D6:D13", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="F783AC"))
db["A15"], db["B15"] = "Calories from", "kcal per serving"; db["A15"].font = db["B15"].font = Font(bold=True)
for k, (n, f) in enumerate([("Protein", "=B7*4"), ("Carbs", "=B8*4"), ("Fat", "=B10*9")]): db[f"A{16 + k}"] = n; db[f"B{16 + k}"] = f; db[f"B{16 + k}"].number_format = "0"
db["A20"] = "Servings"; db["B20"] = "=Recipe!B5"; db["A21"] = "Ingredients not found"; db["B21"] = '=COUNTIF(Recipe!C10:C39,"?")'
db["A23"] = "Values are estimates from typical figures, not a lab analysis. Not for medical use or allergen labelling."; db["A23"].font = Font(italic=True, color="777777")
for c, w in zip("ABCDF", [26, 12, 12, 20, 16]): db.column_dimensions[c].width = w
pc = PieChart(); pc.title = "Calories by macro"; pc.height = 7; pc.width = 10
pc.add_data(Reference(db, min_col=2, min_row=15, max_row=18), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=16, max_row=18)); db.add_chart(pc, "H3")
howto(wb, C, ["1. Recipe: give it a name and the number of servings, then pick each ingredient from the list and enter its weight in grams (raw, as you weigh it).",
              "2. Nutrition is worked out from the Foods sheet: energy, protein, carbs, sugars, fat, saturates, fibre and salt for the whole recipe, per serving and per 100 g. Enter the cooked weight for an accurate per-100 g figure.",
              "3. Foods: about 40 common ingredients with typical values per 100 g. Add your own from packet labels at the bottom of the list and they appear in the dropdown.",
              "4. Label: a nutrition panel per serving and per 100 g with % of reference intakes (change them in column F) and a chart of where the calories come from.",
              "5. Save a copy of the file for each recipe. A question mark means an ingredient isn't in the Foods list yet."])
wb.save(OUT / "Recipe-Nutrition-Calculator.xlsx")

# 4. Car lease vs buy calculator
C = "3B5BDB"; title, header = kit(C); wb = Workbook(); ip = wb.active; ip.title = "Inputs"
title(ip, "Your options", "Blue cells are yours. Compare paying cash, a car loan and a lease over the same number of years.")
rows = [("THE CAR", None, None), ("Car price", 32000, M), ("Years to compare", 4, "0"), ("Distance driven per year (km or miles)", 15000, "#,##0"),
        ("Value after those years (% of price)", 0.45, "0%"), ("Insurance per year", 950, M), ("Servicing & repairs per year", 600, M), ("Interest your savings would earn", 0.03, "0.0%"),
        ("BUY WITH A LOAN", None, None), ("Deposit", 5000, M), ("Loan interest rate (APR)", 0.069, "0.0%"), ("Loan length (months)", 48, "0"), ("Loan fees", 150, M),
        ("LEASE", None, None), ("Upfront payment", 2700, M), ("Monthly payment", 359, M), ("Lease length (months)", 48, "0"), ("Distance allowed per year", 12000, "#,##0"),
        ("Charge per extra km / mile", 0.08, "0.00"), ("End-of-lease fees (wear, collection)", 400, M), ("Servicing included in lease?", "No", None)]
for i, (n, v, f) in enumerate(rows):
    rr = 4 + i; ip[f"A{rr}"] = n; ip[f"A{rr}"].font = Font(bold=True, color=C if v is None else "000000")
    if v is not None: ip[f"B{rr}"] = v; ip[f"B{rr}"].fill = BLUE
    if f: ip[f"B{rr}"].number_format = f
ip.column_dimensions["A"].width = 40; ip.column_dimensions["B"].width = 14; dv(ip, '"Yes,No"', "B24")
# refs
PR, YR, KM, RV, INS, SRV, SAV, DEP, APR, LT, LF, UP, MO, LL, AL, XC, EF, SI = [f"Inputs!$B${r}" for r in (5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24)]
rs = wb.create_sheet("Compare", 0); title(rs, "Lease vs Buy", "Total cost of each option over the years you chose, after selling the car (cash and loan) or handing it back (lease).")
for c, t in zip("ABCD", ["", "Pay cash", "Car loan", "Lease"]): rs[f"{c}4"] = t; rs[f"{c}4"].font = Font(bold=True, color="FFFFFF"); rs[f"{c}4"].fill = PatternFill("solid", fgColor=C)
lines_ = [("Money paid up front", f"={PR}", f"={DEP}+{LF}", f"={UP}"),
          ("Monthly payment", "=0", f"=IFERROR(-PMT({APR}/12,{LT},{PR}-{DEP}),0)", f"={MO}"),
          ("Payments during the period", "=0", f"=C6*MIN({LT},{YR}*12)", f"=D6*MIN({LL},{YR}*12)"),
          ("Loan still owed at the end", "=0", f"=IF({LT}>{YR}*12,IFERROR(-PV({APR}/12,{LT}-{YR}*12,C6),0),0)", "=0"),
          ("Interest your cash could have earned", f"={PR}*((1+{SAV})^{YR}-1)", f"=({DEP}+{LF})*((1+{SAV})^{YR}-1)", f"={UP}*((1+{SAV})^{YR}-1)"),
          ("Insurance", f"={INS}*{YR}", f"={INS}*{YR}", f"={INS}*{YR}"),
          ("Servicing & repairs", f"={SRV}*{YR}", f"={SRV}*{YR}", f'=IF({SI}="Yes",0,{SRV}*{YR})'),
          ("Extra distance & end fees", "=0", "=0", f"=MAX(0,{KM}-{AL})*{YR}*{XC}+{EF}"),
          ("Less: what you sell the car for", f"=-{PR}*{RV}", f"=-{PR}*{RV}", "=0")]
for i, (n, a, b, c_) in enumerate(lines_):
    rr = 5 + i; rs[f"A{rr}"] = n; rs[f"B{rr}"], rs[f"C{rr}"], rs[f"D{rr}"] = a, b, c_
    for x in "BCD": rs[f"{x}{rr}"].number_format = M
rs["A14"] = "Total cost"; rs["A14"].font = Font(bold=True)
for x in "BCD":
    rs[f"{x}14"] = f"={x}5+{x}7+{x}8+{x}9+{x}10+{x}11+{x}12+{x}13"; rs[f"{x}14"].number_format = M; rs[f"{x}14"].font = Font(bold=True); rs[f"{x}14"].fill = SOFT
    rs[f"{x}15"] = f"=IFERROR({x}14/({YR}*12),0)"; rs[f"{x}15"].number_format = M; rs[f"{x}16"] = f"=IFERROR({x}14/({KM}*{YR}),0)"; rs[f"{x}16"].number_format = "0.000"
rs["A15"] = "Cost per month"; rs["A16"] = "Cost per km / mile"
rs["A18"] = "Cheapest"; rs["B18"] = '=INDEX(B4:D4,MATCH(MIN(B14:D14),B14:D14,0))'; rs["A19"] = "Saving vs the dearest"; rs["B19"] = "=MAX(B14:D14)-MIN(B14:D14)"; rs["B19"].number_format = M
rs["A20"] = "Loan interest paid"; rs["B20"] = f"=C7+C8-({PR}-{DEP})"; rs["B20"].number_format = M
for x in ("A18", "A19", "A20"): rs[x].font = Font(bold=True)
rs["B18"].font = Font(bold=True, color=C, size=13)
rs["A22"] = "Value after the period (%)"; rs["A22"].font = Font(bold=True)
for c, t in zip("BCD", ["Pay cash", "Car loan", "Lease"]): rs[f"{c}22"] = t; rs[f"{c}22"].font = Font(bold=True)
for k, p_ in enumerate([0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6]):
    rr = 23 + k; rs[f"A{rr}"] = p_; rs[f"A{rr}"].number_format = "0%"
    rs[f"B{rr}"] = f"=B14-B13-{PR}*A{rr}"; rs[f"C{rr}"] = f"=C14-C13-{PR}*A{rr}"; rs[f"D{rr}"] = "=D14"
    for x in "BCD": rs[f"{x}{rr}"].number_format = M
rs["A31"] = "The table shows total cost if the car ends up worth more or less than you expect. A lease isn't affected."; rs["A31"].font = Font(italic=True, color="777777")
rs.column_dimensions["A"].width = 36
for x in "BCD": rs.column_dimensions[x].width = 14
bc = BarChart(); bc.title = "Total cost"; bc.height = 7; bc.width = 12; bc.legend = None
bc.add_data(Reference(rs, min_col=2, min_row=14, max_col=4), from_rows=True, titles_from_data=False); bc.set_categories(Reference(rs, min_col=2, min_row=4, max_col=4)); rs.add_chart(bc, "F4")
lc = LineChart(); lc.title = "Cost vs value after the period"; lc.height = 7; lc.width = 12
lc.add_data(Reference(rs, min_col=2, min_row=22, max_col=4, max_row=30), titles_from_data=True); lc.set_categories(Reference(rs, min_col=1, min_row=23, max_row=30)); rs.add_chart(lc, "F19")
howto(wb, C, ["1. Inputs: enter the car's price, how many years you want to compare, how far you drive and what you think the car will be worth at the end (as a % of the price; 40-55% after 4 years is common).",
              "2. Add your insurance and servicing costs, the interest your savings earn, your loan offer (deposit, APR, length, fees) and your lease offer (upfront payment, monthly payment, distance allowance, excess charge and end fees).",
              "3. Compare: the total cost of each option over the same period, after selling the car or handing it back, including the interest your cash could have earned. Cost per month and per km/mile, the cheapest option and the saving are shown.",
              "4. The lower table shows how the answer changes if the car keeps more or less of its value than you expect.",
              "5. Taxes, special offers and balloon (PCP) payments differ by country and dealer: add them to the fees or upfront rows. This is a guide to compare offers, not financial advice."])
wb.save(OUT / "Car-Lease-vs-Buy-Calculator.xlsx")

# 5. Wedding seating chart planner
C = "D6336C"; title, header = kit(C); wb = Workbook(); gs = wb.active; gs.title = "Guests"
title(gs, "Guests & seats", "One row per guest. Choose a table for everyone who has said yes; the table plans fill in.")
header(gs, ["Guest", "Household / party", "Side", "Group", "RSVP", "Meal", "Dietary needs", "Child?", "Table", "Notes", "Seat key"], [22, 16, 10, 11, 9, 10, 18, 7, 14, 22, 10])
first = ["Anna", "Ben", "Clara", "David", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Kate", "Leo", "Maya", "Noah", "Olivia", "Paul", "Ruby", "Sam", "Tara", "Will", "Zoe", "Omar", "Lena", "Raj"]
last = ["Smith", "Jones", "Brown", "Taylor", "Wilson", "Evans", "Moore", "Clarke", "Hughes", "Patel", "Walker", "Wright"]
TB = ["Top table", "Table 1", "Table 2", "Table 3", "Table 4", "Table 5", "Table 6", "Table 7"]
rr = 4; seen = set(); used = {t: 0 for t in TB}; used["Top table"] = 4
for h in range(30):
    ln = random.choice(last); side = random.choice(["Partner 1", "Partner 2"]); grp = random.choice(["Family", "Family", "Friends", "Friends", "Work"]); n = random.choice([1, 2, 2, 2, 3, 4])
    rsvp = random.choices(["Yes", "No", "Pending"], [80, 8, 12])[0]; tbl = None
    if rsvp == "Yes" and random.random() < .88:
        free = [t for t in TB[1:] if used[t] + n <= 10]
        if free: tbl = random.choice(free); used[tbl] += n
    for k in range(n):
        while True:
            fn = random.choice(first); nm = f"{fn} {ln}"
            if nm not in seen: seen.add(nm); break
        child = "Yes" if k >= 2 else ""
        gs[f"A{rr}"], gs[f"B{rr}"], gs[f"C{rr}"], gs[f"D{rr}"], gs[f"E{rr}"] = nm, f"{ln} family" if n > 1 else nm, side, grp, rsvp
        if rsvp == "Yes": gs[f"F{rr}"] = "Child" if child else random.choices(["Meat", "Fish", "Vegetarian", "Vegan"], [50, 25, 20, 5])[0]
        if random.random() < .08: gs[f"G{rr}"] = random.choice(["Gluten free", "Nut allergy", "Dairy free", "Halal"])
        gs[f"H{rr}"] = child
        if tbl: gs[f"I{rr}"] = tbl
        rr += 1
for nm in ["Partner One", "Partner Two", "Best person", "Maid of honour"]:
    gs[f"A{rr}"], gs[f"B{rr}"], gs[f"C{rr}"], gs[f"D{rr}"], gs[f"E{rr}"], gs[f"F{rr}"], gs[f"I{rr}"] = nm, "Wedding party", "Both", "Wedding party", "Yes", "Meat", "Top table"; rr += 1
for r_ in range(4, 404):
    for x in "ABCDEFGHIJ": gs[f"{x}{r_}"].fill = BLUE
    gs[f"K{r_}"] = f'=IF(OR(A{r_}="",I{r_}="",E{r_}<>"Yes"),"",I{r_}&"|"&COUNTIFS(I$4:I{r_},I{r_},E$4:E{r_},"Yes"))'
    gs[f"K{r_}"].font = Font(color="AAAAAA")
dv(gs, '"Partner 1,Partner 2,Both"', "C4:C403"); dv(gs, '"Family,Friends,Work,Wedding party,Other"', "D4:D403"); dv(gs, '"Yes,No,Pending"', "E4:E403")
dv(gs, "=Settings!$A$4:$A$13", "F4:F403"); dv(gs, '"Yes"', "H4:H403"); dv(gs, "=Tables!$A$4:$A$33", "I4:I403")
gs.conditional_formatting.add("A4:J403", FormulaRule(formula=['$E4="No"'], font=Font(color="AAAAAA", strike=True)))
st_ = wb.create_sheet("Settings"); title(st_, "Meal options", "Edit the meal choices for the dropdown.")
header(st_, ["Meal"], [20], row=3, freeze=False)
for i, m in enumerate(["Meat", "Fish", "Vegetarian", "Vegan", "Child"]): st_[f"A{4 + i}"] = m
tb = wb.create_sheet("Tables", 1); title(tb, "Tables", "List your tables and how many seats each has. Seated counts guests who said yes.")
MEALS = ["Meat", "Fish", "Vegetarian", "Vegan", "Child"]
header(tb, ["Table", "Seats", "Seated", "Free", "Status"] + MEALS + ["Dietary notes"], [14, 7, 7, 7, 10] + [9] * 5 + [12])
for i, t in enumerate(TB): tb[f"A{4 + i}"] = t; tb[f"B{4 + i}"] = 6 if i == 0 else 10
GG = "Guests!"
for r_ in range(4, 34):
    tb[f"A{r_}"].fill = BLUE; tb[f"B{r_}"].fill = BLUE
    tb[f"C{r_}"] = f'=IF(A{r_}="","",COUNTIFS({GG}$I$4:$I$403,A{r_},{GG}$E$4:$E$403,"Yes"))'; tb[f"D{r_}"] = f'=IF(A{r_}="","",N(B{r_})-C{r_})'
    tb[f"E{r_}"] = f'=IF(A{r_}="","",IF(D{r_}<0,"Over by "&-D{r_},IF(D{r_}=0,"Full","Space")))'
    for j, m in enumerate(MEALS): c = L(6 + j); tb[f"{c}{r_}"] = f'=IF($A{r_}="","",COUNTIFS({GG}$I$4:$I$403,$A{r_},{GG}$E$4:$E$403,"Yes",{GG}$F$4:$F$403,{c}$3))'
    tb[f"K{r_}"] = f'=IF($A{r_}="","",COUNTIFS({GG}$I$4:$I$403,$A{r_},{GG}$E$4:$E$403,"Yes",{GG}$G$4:$G$403,"<>"))'
tb.conditional_formatting.add("E4:E33", FormulaRule(formula=['LEFT(E4,4)="Over"'], fill=PatternFill("solid", fgColor="FFC9C9")))
pl = wb.create_sheet("Table plan", 2); title(pl, "Table plan", "Who sits where, filled in from the Guests sheet. Print this for your venue and caterer.")
for t in range(16):
    col = L(1 + (t % 4) * 2); r0 = 4 + (t // 4) * 16
    pl[f"{col}{r0}"] = f'=IF(Tables!A{4 + t}="","",Tables!A{4 + t})'; pl[f"{col}{r0}"].font = Font(bold=True, color="FFFFFF"); pl[f"{col}{r0}"].fill = PatternFill("solid", fgColor=C)
    for k in range(14):
        pl[f"{col}{r0 + 1 + k}"] = f'=IF({col}${r0}="","",IFERROR(INDEX({GG}$A$4:$A$403,MATCH({col}${r0}&"|"&{k + 1},{GG}$K$4:$K$403,0)),""))'
    pl.column_dimensions[col].width = 22; pl.column_dimensions[L(2 + (t % 4) * 2)].width = 3
db = wb.create_sheet("Dashboard", 0); title(db, "Seating Dashboard", "Where your guest list and seating plan stand.")
kpis(db, [("Guests invited", f'=COUNTA({GG}A4:A403)', "0"), ("Said yes", f'=COUNTIF({GG}E4:E403,"Yes")', "0"), ("Said no", f'=COUNTIF({GG}E4:E403,"No")', "0"), ("Waiting to hear", f'=COUNTIF({GG}E4:E403,"Pending")+COUNTBLANK({GG}E4:E403)-COUNTBLANK({GG}A4:A403)', "0"),
          ("Seated", f'=COUNTIFS({GG}E4:E403,"Yes",{GG}I4:I403,"<>")', "0"), ("Still to seat", "=B5-B8", "0"), ("Tables", "=COUNTA(Tables!A4:A33)", "0"), ("Total seats", "=SUM(Tables!B4:B33)", "0"),
          ("Tables over capacity", '=COUNTIF(Tables!E4:E33,"Over*")', "0"), ("Children", f'=COUNTIFS({GG}E4:E403,"Yes",{GG}H4:H403,"Yes")', "0"), ("Dietary needs", f'=COUNTIFS({GG}E4:E403,"Yes",{GG}G4:G403,"<>")', "0")], start=4, wa=24)
db["D3"], db["E3"] = "Meal", "Count"
for k, m in enumerate(MEALS): db[f"D{4 + k}"] = f"=Settings!A{4 + k}"; db[f"E{4 + k}"] = f'=IF(D{4 + k}="","",COUNTIFS({GG}$E$4:$E$403,"Yes",{GG}$F$4:$F$403,D{4 + k}))'
db["D11"], db["E11"], db["F11"] = "Side", "Yes", "Invited"
for k, s_ in enumerate(["Partner 1", "Partner 2", "Both"]): db[f"D{12 + k}"] = s_; db[f"E{12 + k}"] = f'=COUNTIFS({GG}$C$4:$C$403,D{12 + k},{GG}$E$4:$E$403,"Yes")'; db[f"F{12 + k}"] = f'=COUNTIF({GG}$C$4:$C$403,D{12 + k})'
for c in "DEF": db[f"{c}3"].font = db[f"{c}11"].font = Font(bold=True); db.column_dimensions[c].width = 12
pc = PieChart(); pc.title = "Meals"; pc.height = 7; pc.width = 10
pc.add_data(Reference(db, min_col=5, min_row=3, max_row=8), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=4, max_row=8)); db.add_chart(pc, "H3")
howto(wb, C, ["1. Guests: add everyone you invite, with their household, side, group, RSVP, meal choice, any dietary needs and whether they're a child. Choose a table for each guest who says yes.",
              "2. Tables: list your tables and the seats at each. You'll see how many are seated, free seats, any table that's over capacity, and the meal counts and dietary notes per table for the caterer.",
              "3. Table plan: the names at each table, filled in automatically in the order they appear on the Guests sheet (up to 16 tables of 14). Print it for the venue or use it to write place cards.",
              "4. Dashboard: invited, yes, no and waiting, seated and still to seat, seats and tables, meals, children and dietary needs, and replies by side.",
              "5. Tip: seat households together and fill the top table first. Works for any event: parties, galas, dinners and conferences. The sample is a small wedding; overwrite it with your own."])
wb.save(OUT / "Wedding-Seating-Planner.xlsx")
print("built 5")
