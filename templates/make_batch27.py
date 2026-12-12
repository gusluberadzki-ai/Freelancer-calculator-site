"""Round 32 spreadsheet products into products/. Run: python3 make_batch27.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(32)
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

# 1. Florist order tracker
C = "C2255C"; title, header = kit(C); wb = Workbook(); od = wb.active; od.title = "Orders"; N_ = 3003
title(od, "Orders", "One row per order. Totals, profit, balance due and due-date flags fill in. Cancelled orders are left out of the totals.")
header(od, ["Order date", "Due date", "Customer", "Phone", "Occasion", "Item / description", "Qty", "Price each", "Delivery fee", "Order total", "Flowers & sundries cost", "Labour hours", "Profit", "Deposit / paid", "Balance due", "Status", "Delivery or collection", "Days to due", "Flag"],
       [11, 11, 16, 13, 13, 26, 6, 10, 9, 11, 12, 9, 10, 10, 10, 12, 12, 8, 10])
OCC = ["Wedding", "Funeral", "Birthday", "Anniversary", "Sympathy", "Corporate", "Valentine's", "Mother's Day", "New baby", "Just because", "Event"]
items = {"Wedding": [("Wedding package (bridal bouquet, bridesmaids, buttonholes)", 650, 1900, 0.32, 10), ("Ceremony arch flowers", 350, 900, 0.35, 6)],
         "Funeral": [("Funeral wreath", 90, 180, 0.35, 2), ("Coffin spray", 180, 380, 0.38, 3), ("Letter tribute", 120, 220, 0.34, 3)],
         "Birthday": [("Hand-tied bouquet", 45, 95, 0.33, 0.6)], "Anniversary": [("Dozen red roses", 65, 95, 0.4, 0.5), ("Luxury bouquet", 85, 140, 0.33, 0.8)],
         "Sympathy": [("Sympathy basket", 55, 90, 0.33, 0.7)], "Corporate": [("Weekly reception arrangement", 90, 160, 0.3, 1.2), ("Table centrepieces", 35, 55, 0.3, 0.4)],
         "Valentine's": [("Dozen red roses", 75, 110, 0.42, 0.5)], "Mother's Day": [("Seasonal bouquet", 45, 80, 0.34, 0.5)], "New baby": [("New baby posy", 40, 65, 0.33, 0.5)],
         "Just because": [("Seasonal bouquet", 35, 70, 0.33, 0.5)], "Event": [("Event table flowers", 300, 900, 0.32, 6)]}
names = ["Smith", "Jones", "Taylor", "Brown", "Wilson", "Evans", "Thomas", "Roberts", "Walker", "Wright", "Green", "Hall", "Wood", "Clarke", "Hughes", "Edwards", "Patel", "Khan", "Murphy", "Kelly", "Moreau", "Rossi", "Novak", "Silva"]
inits = "ABCDEGHJKLMNPRST"
r = 4; d = today - dt.timedelta(days=330)
while d <= today + dt.timedelta(days=150):
    n = 0
    if d <= today:
        n = random.choice([0, 1, 1, 2, 2, 3])
        if (d.month, d.day) in [(2, 13), (2, 14)]: n = 18
    elif random.random() < 0.1: n = 1
    for _ in range(n):
        if d > today: occ = random.choice(["Wedding", "Wedding", "Event", "Corporate"])
        elif (d.month, d.day) in [(2, 13), (2, 14)]: occ = "Valentine's"
        else: occ = random.choices(OCC, weights=[3, 8, 12, 6, 6, 5, 0, 2, 4, 9, 2])[0]
        it, lo, hi, cp, hrs = random.choice(items[occ]); price = round(random.uniform(lo, hi) / 5) * 5; qty = random.randint(4, 12) if "centrepieces" in it else 1
        lead = random.randint(60, 240) if occ in ("Wedding", "Event") and d > today else (random.randint(0, 5) if occ not in ("Wedding", "Event") else random.randint(30, 200))
        due = d if d > today else d + dt.timedelta(days=lead)
        od_date = d - dt.timedelta(days=lead) if d > today else d
        od[f"A{r}"], od[f"B{r}"] = od_date, due
        od[f"C{r}"] = random.choice(inits) + ". " + random.choice(names); od[f"D{r}"] = "07" + str(random.randint(100000000, 999999999))
        od[f"E{r}"], od[f"F{r}"], od[f"G{r}"], od[f"H{r}"] = occ, it, qty, price
        deliv = random.random() < 0.6; od[f"Q{r}"] = "Delivery" if deliv else "Collection"
        if deliv: od[f"I{r}"] = random.choice([8, 10, 12, 15])
        od[f"K{r}"] = round(price * qty * cp * random.uniform(0.9, 1.1), 2); od[f"L{r}"] = round(hrs * qty ** 0.5 * random.uniform(0.8, 1.2), 1)
        tot = price * qty + (od[f"I{r}"].value or 0)
        if due < today - dt.timedelta(days=1): st = "Cancelled" if random.random() < 0.03 else "Delivered"; paid = tot
        elif due <= today + dt.timedelta(days=3): st = random.choice(["Confirmed", "In progress", "Ready"]); paid = tot if random.random() < 0.7 else round(tot * 0.3)
        else: st = random.choice(["Confirmed", "Confirmed", "Enquiry"]); paid = round(tot * 0.25) if st == "Confirmed" else 0
        od[f"N{r}"], od[f"P{r}"] = paid, st
        r += 1
    d += dt.timedelta(days=1)
print("florist rows", r - 4)
for rr in range(4, N_ + 1):
    for x in "AB": od[f"{x}{rr}"].number_format = "dd mmm yy"
    od[f"J{rr}"] = f'=IF(OR(C{rr}="",H{rr}=""),"",N(G{rr})*H{rr}+N(I{rr}))'
    od[f"M{rr}"] = f'=IF(J{rr}="","",IF(P{rr}="Cancelled",0,J{rr}-N(K{rr})-N(L{rr})*Settings!$B$4))'
    od[f"O{rr}"] = f'=IF(J{rr}="","",IF(P{rr}="Cancelled",0,J{rr}-N(N{rr})))'
    od[f"R{rr}"] = f'=IF(OR(B{rr}="",P{rr}="Delivered",P{rr}="Cancelled"),"",B{rr}-TODAY())'
    od[f"S{rr}"] = f'=IF(R{rr}="","",IF(R{rr}<0,"Overdue",IF(R{rr}<=2,"Due soon",IF(AND(O{rr}>0,R{rr}<=14),"Chase balance",""))))'
    for x in "HIJKMNO": od[f"{x}{rr}"].number_format = M
dv(od, '"' + ",".join(OCC) + '"', f"E4:E{N_}"); dv(od, '"Enquiry,Confirmed,In progress,Ready,Delivered,Cancelled"', f"P4:P{N_}"); dv(od, '"Delivery,Collection"', f"Q4:Q{N_}")
od.conditional_formatting.add(f"S4:S{N_}", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
od.conditional_formatting.add(f"S4:S{N_}", CellIsRule(operator="equal", formula=['"Due soon"'], fill=PatternFill("solid", fgColor="FFEC99")))
od.conditional_formatting.add(f"S4:S{N_}", CellIsRule(operator="equal", formula=['"Chase balance"'], fill=PatternFill("solid", fgColor="FFE8CC")))
od.freeze_panes = "D4"
pl = wb.create_sheet("Price list"); title(pl, "Stem & sundries price list", "Your wholesale costs. The suggested retail price uses your markup from Settings (or type a markup per row).")
header(pl, ["Item", "Unit", "Wholesale cost", "Markup (blank = default)", "Suggested price", "Supplier"], [26, 10, 12, 12, 12, 16])
stems = [("Rose (red, 60cm)", "stem", 1.10), ("Rose (garden)", "stem", 2.40), ("Peony", "stem", 3.20), ("Tulip", "stem", 0.55), ("Lily (oriental)", "stem", 1.90), ("Ranunculus", "stem", 1.30), ("Eucalyptus", "bunch", 4.50), ("Gypsophila", "bunch", 5.20), ("Chrysanthemum (spray)", "stem", 0.90), ("Hydrangea", "stem", 3.60), ("Carnation", "stem", 0.45), ("Lisianthus", "stem", 1.50), ("Ruscus", "bunch", 3.80), ("Oasis floral foam", "brick", 1.20), ("Wreath frame", "each", 3.50), ("Kraft wrap & ribbon", "per bouquet", 1.60), ("Vase (glass)", "each", 4.20), ("Box & tissue", "each", 2.80)]
for i, (a, b, c) in enumerate(stems):
    rr = 4 + i; pl[f"A{rr}"], pl[f"B{rr}"], pl[f"C{rr}"] = a, b, c
for rr in range(4, 204):
    pl[f"E{rr}"] = f'=IF(C{rr}="","",C{rr}*IF(D{rr}="",Settings!$B$5,D{rr}))'
    for x in "CE": pl[f"{x}{rr}"].number_format = M
se = wb.create_sheet("Settings"); title(se, "Settings", "Your labour rate is used in the profit column. The markup is used for suggested prices.")
inputs(se, [("Labour rate per hour", 22, M), ("Default markup (x wholesale)", 3, "0.0"), ("Tax set-aside %", 0.2, "0%"), ("Monthly fixed costs (rent, van, fridge...)", 1450, M)], start=4)
se.column_dimensions["A"].width = 40
db = wb.create_sheet("Dashboard", 0); title(db, "Florist Dashboard", "Orders, profit and what's due. Totals leave out cancelled orders. Pick a year for the monthly table (by due date)."); year_cell(db)
R = f"Orders!$J$4:$J${N_}"; S_ = f"Orders!$P$4:$P${N_}"; B_ = f"Orders!$B$4:$B${N_}"
kpis(db, [("Orders (all time)", f'=COUNTIFS(Orders!$C$4:$C${N_},"<>",{S_},"<>Cancelled")', "0"),
          ("Revenue", f'=SUMIFS({R},{S_},"<>Cancelled")', M),
          ("Flowers & sundries", f'=SUMIFS(Orders!$K$4:$K${N_},{S_},"<>Cancelled")', M),
          ("Profit after labour", f"=SUM(Orders!$M$4:$M${N_})", M),
          ("Profit margin", "=IFERROR(B8/B6,0)", "0%"),
          ("Average order", "=IFERROR(B6/B5,0)", M),
          ("Balances still to collect", f"=SUM(Orders!$O$4:$O${N_})", M),
          ("Orders due in the next 7 days", f'=COUNTIFS({B_},">="&TODAY(),{B_},"<="&TODAY()+7,{S_},"<>Delivered",{S_},"<>Cancelled")', "0"),
          ("Overdue (not marked delivered)", f'=COUNTIF(Orders!$S$4:$S${N_},"Overdue")', "0"),
          ("Weddings & events booked ahead", f'=COUNTIFS(Orders!$E$4:$E${N_},"Wedding",{B_},">"&TODAY(),{S_},"<>Cancelled")+COUNTIFS(Orders!$E$4:$E${N_},"Event",{B_},">"&TODAY(),{S_},"<>Cancelled")', "0"),
          ("Revenue booked ahead", f'=SUMIFS({R},{B_},">"&TODAY(),{S_},"<>Cancelled")', M),
          ("Top occasion by revenue", '=IFERROR(INDEX(D5:D15,MATCH(MAX(F5:F15),F5:F15,0)),"")', "@")], start=5, wa=34, wb_=14)
for c, t in zip("DEFG", ["Occasion", "Orders", "Revenue", "Profit"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for i, o in enumerate(OCC):
    rr = 5 + i; db[f"D{rr}"] = o
    db[f"E{rr}"] = f'=COUNTIFS(Orders!$E$4:$E${N_},D{rr},{S_},"<>Cancelled")'
    db[f"F{rr}"] = f'=SUMIFS({R},Orders!$E$4:$E${N_},D{rr},{S_},"<>Cancelled")'; db[f"F{rr}"].number_format = M
    db[f"G{rr}"] = f'=SUMIFS(Orders!$M$4:$M${N_},Orders!$E$4:$E${N_},D{rr})'; db[f"G{rr}"].number_format = M
db.column_dimensions["D"].width = 14; db.column_dimensions["F"].width = 12; db.column_dimensions["G"].width = 12
months_table(db, 19, [("Orders", "0", f'COUNTIFS({B_},">="&{{m1}},{B_},"<"&{{m2}},{S_},"<>Cancelled")'),
                      ("Revenue", M, f'SUMIFS({R},{B_},">="&{{m1}},{B_},"<"&{{m2}},{S_},"<>Cancelled")'),
                      ("Profit", M, f'SUMIFS(Orders!$M$4:$M${N_},{B_},">="&{{m1}},{B_},"<"&{{m2}})'),
                      ("After fixed costs", M, "D{r}-Settings!$B$7")])
db.column_dimensions["A"].width = 34
bc = BarChart(); bc.title = "Revenue by occasion"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=6, min_row=4, max_row=15), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=5, max_row=15)); db.add_chart(bc, "I3")
b2 = BarChart(); b2.title = "Revenue by month"; b2.height = 7; b2.width = 14; b2.legend = None
b2.add_data(Reference(db, min_col=3, min_row=19, max_row=31), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(b2, "I18")
howto(wb, C, ["1. Settings: your labour rate per hour (used for profit), default markup, tax set-aside and monthly fixed costs.",
              "2. Price list: your wholesale stem and sundry costs. The suggested price uses the markup, so you can price a recipe quickly.",
              "3. Orders: one row per order, with the due date, occasion, item, quantity, price, delivery fee, what the flowers cost you and labour hours. Log deposits and payments in 'Deposit / paid'.",
              "4. Status: Enquiry, Confirmed, In progress, Ready, Delivered or Cancelled. Flags show Overdue, Due soon (2 days) and Chase balance (money owed and due within 2 weeks).",
              "5. Dashboard: revenue, costs, profit and margin, average order, balances to collect, what's due this week, weddings booked ahead, revenue and profit by occasion and by month (after fixed costs). Delete the sample orders first."])
wb.save(OUT / "Florist-Order-Tracker.xlsx")

# 2. Travel points & miles tracker
C = "1971C2"; title, header = kit(C); wb = Workbook(); pg = wb.active; pg.title = "Programs"; NA = 5003
title(pg, "Loyalty programs", "One row per program. Balances update from Activity. Set your own value per point to see what your points are worth.")
header(pg, ["Program", "Type", "Member number", "Status / tier", "Opening balance", "Earned (inc. bonus & transfers in)", "Redeemed", "Transferred out & expired", "Balance", "Value per point", "Estimated value", "Points expire on", "Days left", "Flag"],
       [20, 12, 14, 11, 11, 13, 11, 12, 11, 9, 12, 12, 8, 14])
progs = [("SkyWays Miles", "Airline", "Silver", 12400, 0.012, 420), ("EuroFly Club", "Airline", "Blue", 3800, 0.010, 200), ("Stayplus Hotels", "Hotel", "Gold", 28000, 0.005, 300),
         ("Comfort Inns Rewards", "Hotel", "Member", 5200, 0.006, 60), ("Card Rewards Points", "Credit card", "", 9100, 0.009, 700), ("RailPass Points", "Rail", "", 640, 0.01, 30)]
for i, (n, t, tier, ob, v, _) in enumerate(progs):
    rr = 4 + i; pg[f"A{rr}"], pg[f"B{rr}"], pg[f"C{rr}"], pg[f"D{rr}"], pg[f"E{rr}"], pg[f"J{rr}"] = n, t, str(random.randint(10 ** 8, 10 ** 9 - 1)), tier, ob, v
    pg[f"L{rr}"] = today + dt.timedelta(days=random.choice([45, 120, 380, 700, 75, 900]))
ac = wb.create_sheet("Activity", 1); title(ac, "Activity", "Every earn and redemption. For redemptions, add the cash price you would have paid to see the value you got per point.")
header(ac, ["Date", "Program", "Type", "Points", "Description", "Fees / taxes paid", "Cash price of the reward", "Value per point you got", "Points (+/-)"], [11, 20, 13, 10, 30, 11, 12, 11, 10])
r = 4; d = today - dt.timedelta(days=420)
earns = {"Airline": ["Flight", "Partner car hire", "Shopping portal"], "Hotel": ["Hotel stay", "Bonus promo"], "Credit card": ["Monthly card spend"], "Rail": ["Train ticket"]}
while d <= today:
    for i, (n, t, tier, ob, v, mo) in enumerate(progs):
        if t == "Credit card" and d.day == 3:
            ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"] = d, n, "Earned", random.randint(900, 1800), "Monthly card spend"; r += 1
        elif t != "Credit card" and random.random() < 0.035 * (2 if t != "Airline" else 1):
            ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"] = d, n, random.choice(["Earned", "Earned", "Earned", "Bonus"]), int(mo * random.uniform(2, 8)), random.choice(earns[t]); r += 1
    d += dt.timedelta(days=1)
for dd, n, pts, desc, fee, cash in [(140, "SkyWays Miles", 15000, "Return flight to Lisbon", 48, 260), (95, "Stayplus Hotels", 20000, "2 nights city break", 0, 190), (60, "Card Rewards Points", 6000, "Statement credit", 0, 45),
                                    (30, "EuroFly Club", 4500, "One-way short-haul", 22, 95), (200, "Comfort Inns Rewards", 4000, "1 night", 0, 70), (10, "RailPass Points", 800, "Day return", 0, 9)]:
    ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"], ac[f"F{r}"], ac[f"G{r}"] = today - dt.timedelta(days=dd), n, "Redeemed", pts, desc, fee, cash; r += 1
ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"] = today - dt.timedelta(days=50), "Card Rewards Points", "Transfer out", 5000, "Transferred to SkyWays Miles"; r += 1
ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"] = today - dt.timedelta(days=50), "SkyWays Miles", "Transfer in", 5000, "From Card Rewards Points"; r += 1
ac[f"A{r}"], ac[f"B{r}"], ac[f"C{r}"], ac[f"D{r}"], ac[f"E{r}"] = today - dt.timedelta(days=170), "EuroFly Club", "Expired", 1200, "Points expired (no activity)"; r += 1
for rr in range(4, NA + 1):
    ac[f"A{rr}"].number_format = "dd mmm yy"; ac[f"D{rr}"].number_format = "#,##0"
    ac[f"H{rr}"] = f'=IF(AND(C{rr}="Redeemed",N(D{rr})>0,N(G{rr})>0),(G{rr}-N(F{rr}))/D{rr},"")'; ac[f"H{rr}"].number_format = "0.0000"
    ac[f"I{rr}"] = f'=IF(D{rr}="","",IF(OR(C{rr}="Redeemed",C{rr}="Transfer out",C{rr}="Expired"),-D{rr},D{rr}))'; ac[f"I{rr}"].number_format = "#,##0"
    for x in "FG": ac[f"{x}{rr}"].number_format = M
dv(ac, "=Programs!$A$4:$A$33", f"B4:B{NA}"); dv(ac, '"Earned,Bonus,Transfer in,Redeemed,Transfer out,Expired"', f"C4:C{NA}")
AB, AC, AD = f"Activity!$B$4:$B${NA}", f"Activity!$C$4:$C${NA}", f"Activity!$D$4:$D${NA}"
for rr in range(4, 34):
    pg[f"F{rr}"] = f'=IF(A{rr}="","",SUMIFS({AD},{AB},A{rr},{AC},"Earned")+SUMIFS({AD},{AB},A{rr},{AC},"Bonus")+SUMIFS({AD},{AB},A{rr},{AC},"Transfer in"))'
    pg[f"G{rr}"] = f'=IF(A{rr}="","",SUMIFS({AD},{AB},A{rr},{AC},"Redeemed"))'
    pg[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS({AD},{AB},A{rr},{AC},"Transfer out")+SUMIFS({AD},{AB},A{rr},{AC},"Expired"))'
    pg[f"I{rr}"] = f'=IF(A{rr}="","",N(E{rr})+F{rr}-G{rr}-H{rr})'
    pg[f"K{rr}"] = f'=IF(A{rr}="","",I{rr}*N(J{rr}))'
    pg[f"M{rr}"] = f'=IF(OR(A{rr}="",L{rr}=""),"",L{rr}-TODAY())'
    pg[f"N{rr}"] = f'=IF(M{rr}="","",IF(M{rr}<0,"Expired?",IF(M{rr}<=90,"Use or extend soon","")))'
    for x in "EFGHI": pg[f"{x}{rr}"].number_format = "#,##0"
    pg[f"J{rr}"].number_format = "0.0000"; pg[f"K{rr}"].number_format = M; pg[f"L{rr}"].number_format = "dd mmm yy"
dv(pg, '"Airline,Hotel,Credit card,Rail,Car hire,Shopping,Other"', "B4:B33")
pg.conditional_formatting.add("N4:N33", CellIsRule(operator="equal", formula=['"Use or extend soon"'], fill=PatternFill("solid", fgColor="FFEC99")))
pg.conditional_formatting.add("N4:N33", CellIsRule(operator="equal", formula=['"Expired?"'], fill=PatternFill("solid", fgColor="FFC9C9")))
go = wb.create_sheet("Goals", 2); title(go, "Reward goals", "What you're saving for. The estimated date uses your average earning in that program over the last 12 months.")
header(go, ["Reward", "Program", "Points needed", "Balance now", "Still needed", "Progress", "Avg earned per month", "Months to go", "Estimated date"], [28, 20, 11, 11, 11, 10, 12, 10, 13])
for i, (w, p, n) in enumerate([("Business class to New York", "SkyWays Miles", 85000), ("Family weekend (3 nights)", "Stayplus Hotels", 45000), ("Weekend rail trip", "RailPass Points", 2500), ("Flight to Rome", "EuroFly Club", 9000)]):
    go[f"A{4 + i}"], go[f"B{4 + i}"], go[f"C{4 + i}"] = w, p, n
for rr in range(4, 24):
    go[f"D{rr}"] = f'=IF(B{rr}="","",IFERROR(INDEX(Programs!$I$4:$I$33,MATCH(B{rr},Programs!$A$4:$A$33,0)),0))'
    go[f"E{rr}"] = f'=IF(D{rr}="","",MAX(0,C{rr}-D{rr}))'
    go[f"F{rr}"] = f'=IF(OR(D{rr}="",N(C{rr})=0),"",MIN(1,D{rr}/C{rr}))'
    go[f"G{rr}"] = f'=IF(B{rr}="","",(SUMIFS({AD},{AB},B{rr},{AC},"Earned",Activity!$A$4:$A${NA},">"&TODAY()-365)+SUMIFS({AD},{AB},B{rr},{AC},"Bonus",Activity!$A$4:$A${NA},">"&TODAY()-365))/12)'
    go[f"H{rr}"] = f'=IF(E{rr}="","",IF(E{rr}=0,0,IF(N(G{rr})=0,"",E{rr}/G{rr})))'
    go[f"I{rr}"] = f'=IF(H{rr}="","",IF(H{rr}=0,"Ready now!",TEXT(EDATE(TODAY(),ROUNDUP(H{rr},0)),"mmm yyyy")))'
    for x in "CDEG": go[f"{x}{rr}"].number_format = "#,##0"
    go[f"F{rr}"].number_format = "0%"; go[f"H{rr}"].number_format = "0.0"
dv(go, "=Programs!$A$4:$A$33", "B4:B23")
go.conditional_formatting.add("F4:F23", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="74C0FC"))
db = wb.create_sheet("Dashboard", 0); title(db, "Points & Miles Dashboard", "Everything you hold, what it's worth and what's about to expire. Pick a year for the monthly table."); year_cell(db)
AA = f"Activity!$A$4:$A${NA}"
kpis(db, [("Programs", '=COUNTA(Programs!A4:A33)', "0"), ("Total points", "=SUM(Programs!I4:I33)", "#,##0"), ("Estimated value", "=SUM(Programs!K4:K33)", M),
          ("Earned in the last 12 months", f'=SUMIFS({AD},{AC},"Earned",{AA},">"&TODAY()-365)+SUMIFS({AD},{AC},"Bonus",{AA},">"&TODAY()-365)', "#,##0"),
          ("Redeemed in the last 12 months", f'=SUMIFS({AD},{AC},"Redeemed",{AA},">"&TODAY()-365)', "#,##0"),
          ("Value you got from redemptions (after fees)", f'=SUMIFS(Activity!$G$4:$G${NA},{AC},"Redeemed")-SUMIFS(Activity!$F$4:$F${NA},{AC},"Redeemed",Activity!$G$4:$G${NA},">0")', M),
          ("Average value per point redeemed", f'=IFERROR(B10/SUMIFS({AD},{AC},"Redeemed",Activity!$G$4:$G${NA},">0"),0)', "0.0000"),
          ("Best redemption (value per point)", f"=IFERROR(MAX(Activity!$H$4:$H${NA}),0)", "0.0000"),
          ("Points lost to expiry", f'=SUMIFS({AD},{AC},"Expired")', "#,##0"),
          ("Points expiring in 90 days", '=SUMIFS(Programs!I4:I33,Programs!L4:L33,">="&TODAY(),Programs!L4:L33,"<="&TODAY()+90)', "#,##0"),
          ("Most valuable program", '=IFERROR(INDEX(Programs!A4:A33,MATCH(MAX(Programs!K4:K33),Programs!K4:K33,0)),"")', "@")], start=5, wa=34, wb_=14)
for c, t in zip("DEF", ["Program", "Points", "Value"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(10):
    rr = 5 + k; db[f"D{rr}"] = f'=IF(Programs!A{4 + k}="","",Programs!A{4 + k})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",Programs!I{4 + k})'; db[f"E{rr}"].number_format = "#,##0"
    db[f"F{rr}"] = f'=IF(D{rr}="","",Programs!K{4 + k})'; db[f"F{rr}"].number_format = M
db.column_dimensions["D"].width = 20; db.column_dimensions["E"].width = 11; db.column_dimensions["F"].width = 11
months_table(db, 18, [("Earned", "#,##0", f'SUMIFS({AD},{AC},"Earned",{AA},">="&{{m1}},{AA},"<"&{{m2}})+SUMIFS({AD},{AC},"Bonus",{AA},">="&{{m1}},{AA},"<"&{{m2}})'),
                      ("Redeemed", "#,##0", f'SUMIFS({AD},{AC},"Redeemed",{AA},">="&{{m1}},{AA},"<"&{{m2}})')])
db.column_dimensions["A"].width = 34
pc = PieChart(); pc.title = "Value by program"; pc.height = 7; pc.width = 13
pc.add_data(Reference(db, min_col=6, min_row=4, max_row=10), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=5, max_row=10)); db.add_chart(pc, "H3")
b2 = BarChart(); b2.title = "Points earned and redeemed by month"; b2.height = 7; b2.width = 13
b2.add_data(Reference(db, min_col=2, max_col=3, min_row=18, max_row=30), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=19, max_row=30)); db.add_chart(b2, "H18")
howto(wb, C, ["1. Programs: every airline, hotel, card, rail or shopping program you're in, with your member number, tier, opening balance, a value per point (what a point is usually worth to you) and when the points expire.",
              "2. Activity: log every earn, bonus, transfer, redemption and expiry. Balances on Programs update automatically. For redemptions, add any fees and the cash price of the reward to see the value per point you got.",
              "3. Flags warn when points expire within 90 days, so you can use them or keep the account active.",
              "4. Goals: what you're saving for. See progress, points still needed and an estimated date at your current earning rate.",
              "5. Dashboard: total points and value, earned and redeemed in the last 12 months, your average and best value per point, points lost to expiry, points expiring soon and charts. Program names in the sample are made up. Delete the sample data first."])
wb.save(OUT / "Travel-Points-Miles-Tracker.xlsx")

# 3. Campervan & RV trip cost log
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); tp = wb.active; tp.title = "Trips"; NN, NE = 3003, 5003
title(tp, "Trips", "One row per trip. Night costs and spending fill in from the Nights and Spending sheets (matched by trip name).")
header(tp, ["Trip", "Start", "End", "Nights", "Start odometer", "End odometer", "Distance", "Budget", "Pitches & nights", "Fuel", "Other spending", "Total cost", "Per night", "Per km", "Left of budget", "Free nights", "Fuel use (L/100)"],
       [22, 11, 11, 7, 10, 10, 9, 10, 11, 10, 11, 11, 9, 8, 10, 8, 9])
TYPES = ["Campsite", "Hook-up pitch", "Aire / stopover", "Farm or vineyard stay", "Wild camp", "Friend's driveway"]
trips = [("Coast weekend", 300, 2, 420, 300), ("Lakes & mountains", 250, 9, 1650, 1400), ("Spring long weekend", 205, 3, 520, 380), ("Vineyards tour", 160, 12, 2380, 1800), ("Summer road trip", 120, 16, 3420, 2600),
         ("Festival weekend", 95, 3, 310, 450), ("Autumn colours", 55, 6, 980, 900), ("Christmas markets", 20, 4, 760, 700), ("Easter trip (planned)", -110, 7, 0, 1100)]
places = ["Seaview Holiday Park", "Riverside Campsite", "Village aire", "Mountain campsite", "Lakeside pitch", "Farm stop", "Forest car park", "Vineyard stay", "Town aire", "Clifftop CL site", "Friend's driveway", "Beach car park"]
od_ = 48210; r = 4; nr = 4; er = 4; ex_cats = ["Fuel", "Food & groceries", "Eating out", "Activities & tickets", "Tolls & ferries", "Gas / LPG", "Laundry & showers", "Repairs & parts", "Other"]
nt = wb.create_sheet("Nights", 1); sp = wb.create_sheet("Spending", 2)
for name, ago, nights, km, bud in trips:
    st = today - dt.timedelta(days=ago); en = st + dt.timedelta(days=nights)
    tp[f"A{r}"], tp[f"B{r}"], tp[f"C{r}"], tp[f"H{r}"] = name, st, en, bud
    if ago > 0:
        tp[f"E{r}"] = od_; od_ += km + random.randint(-30, 30); tp[f"F{r}"] = od_; od_ += random.randint(50, 400)
        for k in range(nights):
            t = random.choices(TYPES, weights=[5, 4, 3, 2, 2, 1])[0]
            cost = {"Campsite": random.randint(22, 42), "Hook-up pitch": random.randint(28, 48), "Aire / stopover": random.choice([0, 8, 10, 12]), "Farm or vineyard stay": random.choice([0, 0, 10, 15]), "Wild camp": 0, "Friend's driveway": 0}[t]
            nt[f"A{nr}"], nt[f"B{nr}"], nt[f"C{nr}"], nt[f"D{nr}"], nt[f"E{nr}"] = st + dt.timedelta(days=k), name, random.choice(places), t, cost
            nt[f"F{nr}"] = "Yes" if t in ("Hook-up pitch", "Campsite") and random.random() < 0.8 else "No"; nt[f"G{nr}"] = random.choices([2, 3, 4, 5], weights=[1, 3, 5, 3])[0]; nr += 1
        lit = km * random.uniform(0.095, 0.115); fills = max(1, round(km / 550))
        for k in range(fills):
            l_ = round(lit / fills, 1); sp[f"A{er}"], sp[f"B{er}"], sp[f"C{er}"], sp[f"D{er}"], sp[f"E{er}"], sp[f"F{er}"] = st + dt.timedelta(days=min(nights, k * 3)), name, "Fuel", "Diesel", round(l_ * random.uniform(1.65, 1.95), 2), l_; er += 1
        for k in range(nights + 1):
            for cat, p_, lo, hi in [("Food & groceries", 0.7, 15, 55), ("Eating out", 0.35, 25, 70), ("Activities & tickets", 0.25, 10, 60), ("Tolls & ferries", 0.12, 5, 90), ("Laundry & showers", 0.08, 4, 12)]:
                if random.random() < p_: sp[f"A{er}"], sp[f"B{er}"], sp[f"C{er}"], sp[f"E{er}"] = st + dt.timedelta(days=k), name, cat, round(random.uniform(lo, hi), 2); er += 1
        if nights > 5: sp[f"A{er}"], sp[f"B{er}"], sp[f"C{er}"], sp[f"D{er}"], sp[f"E{er}"] = st + dt.timedelta(days=2), name, "Gas / LPG", "Refill", 24; er += 1
    r += 1
sp[f"A{er}"], sp[f"C{er}"], sp[f"D{er}"], sp[f"E{er}"] = today - dt.timedelta(days=70), "Repairs & parts", "Leisure battery (not on a trip)", 165; er += 1
title(nt, "Nights", "One row per night away. Free nights (wild camping, aires, friends) are counted on the dashboard.")
header(nt, ["Date", "Trip", "Place / campsite", "Type", "Cost", "Hook-up?", "Rating (1-5)", "Would go back? / notes"], [11, 22, 22, 18, 9, 9, 9, 30])
for rr in range(4, NN + 1): nt[f"A{rr}"].number_format = "dd mmm yy"; nt[f"E{rr}"].number_format = M
dv(nt, "=Trips!$A$4:$A$203", f"B4:B{NN}"); dv(nt, '"' + ",".join(TYPES) + '"', f"D4:D{NN}"); dv(nt, '"Yes,No"', f"F4:F{NN}"); dv(nt, '"1,2,3,4,5"', f"G4:G{NN}")
title(sp, "Spending", "Everything else you spend, on or off a trip. Leave Trip blank for spending at home (it still counts in the yearly totals). Add litres for fuel to see your fuel use.")
header(sp, ["Date", "Trip", "Category", "Description", "Amount", "Litres (fuel)"], [11, 22, 18, 28, 10, 9])
for rr in range(4, NE + 1): sp[f"A{rr}"].number_format = "dd mmm yy"; sp[f"E{rr}"].number_format = M; sp[f"F{rr}"].number_format = "0.0"
dv(sp, "=Trips!$A$4:$A$203", f"B4:B{NE}"); dv(sp, '"' + ",".join(ex_cats) + '"', f"C4:C{NE}")
NB, NEc, SB, SC_, SE = f"Nights!$B$4:$B${NN}", f"Nights!$E$4:$E${NN}", f"Spending!$B$4:$B${NE}", f"Spending!$C$4:$C${NE}", f"Spending!$E$4:$E${NE}"
for rr in range(4, 204):
    for x in "BC": tp[f"{x}{rr}"].number_format = "dd mmm yy"
    tp[f"D{rr}"] = f'=IF(OR(B{rr}="",C{rr}=""),"",C{rr}-B{rr})'
    tp[f"G{rr}"] = f'=IF(OR(E{rr}="",F{rr}=""),"",F{rr}-E{rr})'
    tp[f"I{rr}"] = f'=IF(A{rr}="","",SUMIFS({NEc},{NB},A{rr}))'
    tp[f"J{rr}"] = f'=IF(A{rr}="","",SUMIFS({SE},{SB},A{rr},{SC_},"Fuel"))'
    tp[f"K{rr}"] = f'=IF(A{rr}="","",SUMIFS({SE},{SB},A{rr})-J{rr})'
    tp[f"L{rr}"] = f'=IF(A{rr}="","",I{rr}+J{rr}+K{rr})'
    tp[f"M{rr}"] = f'=IF(OR(L{rr}="",N(D{rr})=0),"",L{rr}/D{rr})'
    tp[f"N{rr}"] = f'=IF(OR(L{rr}="",N(G{rr})=0),"",L{rr}/G{rr})'
    tp[f"O{rr}"] = f'=IF(OR(L{rr}="",H{rr}=""),"",H{rr}-L{rr})'
    tp[f"P{rr}"] = f'=IF(A{rr}="","",COUNTIFS({NB},A{rr},{NEc},0))'
    tp[f"Q{rr}"] = f'=IF(OR(A{rr}="",N(G{rr})=0),"",SUMIFS(Spending!$F$4:$F${NE},{SB},A{rr})/G{rr}*100)'
    for x in "HIJKLMO": tp[f"{x}{rr}"].number_format = M
    tp[f"N{rr}"].number_format = "0.00"; tp[f"Q{rr}"].number_format = "0.0"; tp[f"E{rr}"].number_format = tp[f"F{rr}"].number_format = tp[f"G{rr}"].number_format = "#,##0"
tp.conditional_formatting.add("O4:O203", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
vc = wb.create_sheet("Van costs", 3); title(vc, "Yearly van costs", "Fixed costs of owning the van. They're spread over your nights away to give a true cost per night.")
header(vc, ["Cost", "Per year", "Next due", "Days left", "Notes"], [26, 11, 12, 9, 26])
for i, (a, b, dd) in enumerate([("Insurance", 780, 95), ("Road tax", 290, 40), ("Service & MOT / inspection", 420, 160), ("Habitation (damp) check", 180, 160), ("Storage", 960, 15), ("Breakdown cover", 140, 220), ("Campsite club membership", 60, 300), ("Repairs reserve", 400, None)]):
    rr = 4 + i; vc[f"A{rr}"], vc[f"B{rr}"] = a, b
    if dd: vc[f"C{rr}"] = today + dt.timedelta(days=dd)
for rr in range(4, 34):
    vc[f"B{rr}"].number_format = M; vc[f"C{rr}"].number_format = "dd mmm yy"
    vc[f"D{rr}"] = f'=IF(C{rr}="","",C{rr}-TODAY())'
vc.conditional_formatting.add("D4:D33", CellIsRule(operator="between", formula=["0", "30"], fill=PatternFill("solid", fgColor="FFEC99")))
db = wb.create_sheet("Dashboard", 0); title(db, "Campervan Dashboard", "Your year on the road. Change the year in B3."); year_cell(db)
Y1, Y2 = "DATE($B$3,1,1)", "DATE($B$3+1,1,1)"
NA_ = f"Nights!$A$4:$A${NN}"; SA = f"Spending!$A$4:$A${NE}"
kpis(db, [("Trips started this year", f'=COUNTIFS(Trips!$B$4:$B$203,">="&{Y1},Trips!$B$4:$B$203,"<"&{Y2})', "0"),
          ("Nights away", f'=COUNTIFS({NA_},">="&{Y1},{NA_},"<"&{Y2})', "0"),
          ("Distance on trips", f'=SUMIFS(Trips!$G$4:$G$203,Trips!$B$4:$B$203,">="&{Y1},Trips!$B$4:$B$203,"<"&{Y2})', "#,##0"),
          ("Pitches & nights", f'=SUMIFS({NEc},{NA_},">="&{Y1},{NA_},"<"&{Y2})', M),
          ("Other spending", f'=SUMIFS({SE},{SA},">="&{Y1},{SA},"<"&{Y2})', M),
          ("Running cost per night", "=IFERROR((B8+B9)/B6,0)", M),
          ("Fixed van costs per year", "=SUM('Van costs'!B4:B33)", M),
          ("True cost per night (inc. fixed costs)", "=IFERROR((B8+B9+B11)/B6,0)", M),
          ("Free nights", f'=IFERROR(COUNTIFS({NA_},">="&{Y1},{NA_},"<"&{Y2},{NEc},0)/B6,0)', "0%"),
          ("Average pitch cost (paid nights)", f'=IFERROR(B8/COUNTIFS({NA_},">="&{Y1},{NA_},"<"&{Y2},{NEc},">0"),0)', M),
          ("Fuel use (litres per 100 km)", f'=IFERROR(SUMIFS(Spending!$F$4:$F${NE},{SA},">="&{Y1},{SA},"<"&{Y2})/B7*100,0)', "0.0"),
          ("Top-rated place", f'=IFERROR(INDEX(Nights!$C$4:$C${NN},MATCH(MAX(Nights!$G$4:$G${NN}),Nights!$G$4:$G${NN},0)),"")', "@")], start=5, wa=36, wb_=14)
for c, t in zip("DE", ["Spending this year", "Amount"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
db["D5"] = "Pitches & nights"; db["E5"] = "=B8"
for i, cat in enumerate(ex_cats):
    rr = 6 + i; db[f"D{rr}"] = cat; db[f"E{rr}"] = f'=SUMIFS({SE},{SC_},D{rr},{SA},">="&{Y1},{SA},"<"&{Y2})'
for rr in range(5, 15): db[f"E{rr}"].number_format = M
db.column_dimensions["D"].width = 20; db.column_dimensions["E"].width = 12
months_table(db, 19, [("Nights", "0", f'COUNTIFS({NA_},">="&{{m1}},{NA_},"<"&{{m2}})'),
                      ("Spending", M, f'SUMIFS({NEc},{NA_},">="&{{m1}},{NA_},"<"&{{m2}})+SUMIFS({SE},{SA},">="&{{m1}},{SA},"<"&{{m2}})')])
db.column_dimensions["A"].width = 36
pc = PieChart(); pc.title = "Where the money goes"; pc.height = 7; pc.width = 13
pc.add_data(Reference(db, min_col=5, min_row=4, max_row=14), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=5, max_row=14)); db.add_chart(pc, "G3")
b2 = BarChart(); b2.title = "Nights away by month"; b2.height = 7; b2.width = 13; b2.legend = None
b2.add_data(Reference(db, min_col=2, min_row=19, max_row=31), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=20, max_row=31)); db.add_chart(b2, "G18")
howto(wb, C, ["1. Trips: name each trip with start and end dates, odometer readings and a budget. Nights, distance, costs, cost per night and per km, budget left, free nights and fuel use fill in.",
              "2. Nights: one row per night away with the place, type, cost (0 for free), hook-up and a rating, so you remember the good spots.",
              "3. Spending: fuel (with litres), food, eating out, activities, tolls and ferries, gas, laundry, repairs. Pick the trip, or leave it blank for spending at home.",
              "4. Van costs: insurance, tax, servicing, storage and other yearly costs, with due dates. These give you a true cost per night away.",
              "5. Dashboard: trips, nights, distance, spending, running and true cost per night, share of free nights, average pitch price, fuel use, your top-rated place and charts. Works for campervans, motorhomes, RVs and caravans. Delete the sample data first."])
wb.save(OUT / "Campervan-RV-Trip-Cost-Log.xlsx")

# 4. Estate executor tracker
C = "495057"; title, header = kit(C); wb = Workbook(); dtl = wb.active; dtl.title = "Details"
title(dtl, "Estate details", "Key facts in one place. This is an organiser to keep track, not legal or tax advice. Rules differ by country: check with a professional when unsure.")
dod = today - dt.timedelta(days=150)
inputs(dtl, [("Name of the person who died", "Margaret Ellis (sample)", None), ("Date of death", dod, "dd mmm yyyy"), ("Executor(s)", "Ruth Ellis, David Ellis", None), ("Solicitor / adviser", "", None), ("Estate bank account", "", None),
             ("Will dated", dod - dt.timedelta(days=2400), "dd mmm yyyy"), ("Where the original will is kept", "Solicitor's safe", None), ("Grant / probate reference", "", None)], start=4)
dtl.column_dimensions["A"].width = 32; dtl.column_dimensions["B"].width = 34
as_ = wb.create_sheet("Assets"); title(as_, "Assets", "Everything the person owned. Mark 'Passes outside the will' for things like jointly owned homes, nominated pensions or life policies paid to a named person.")
header(as_, ["Asset", "Type", "Institution / who holds it", "Account / reference", "Value at date of death", "Date notified", "Status", "Amount received", "Date received", "Passes outside the will?", "Notes"], [24, 16, 20, 14, 13, 11, 14, 13, 11, 11, 24])
ASTAT = ["To notify", "Notified", "Valued", "Claim sent", "Collected / sold", "Transferred"]
assets = [("Current account", "Bank account", "High Street Bank", 4210, "Collected / sold", 4228), ("Savings account", "Savings", "Building Society", 18450, "Collected / sold", 18512), ("Premium bonds", "Savings", "National savings", 12000, "Claim sent", None),
          ("Home (sole name)", "Property", "", 285000, "Valued", None), ("Share portfolio", "Investments", "Online broker", 23600, "Valued", None), ("Workplace pension", "Pension", "Pension scheme", 41000, "Claim sent", None),
          ("Life policy (in trust for children)", "Life insurance", "Insurer", 25000, "Notified", None), ("Car", "Vehicle", "", 4500, "Collected / sold", 4200), ("Jewellery & furniture", "Belongings", "", 3500, "Valued", None),
          ("Joint account with spouse", "Bank account", "High Street Bank", 6200, "Transferred", None), ("Utility refunds", "Other", "Energy company", 85, "To notify", None)]
for i, (a, t, inst, v, st, rec) in enumerate(assets):
    rr = 4 + i; as_[f"A{rr}"], as_[f"B{rr}"], as_[f"C{rr}"], as_[f"E{rr}"], as_[f"G{rr}"] = a, t, inst, v, st
    if st != "To notify": as_[f"F{rr}"] = dod + dt.timedelta(days=random.randint(5, 30))
    if rec: as_[f"H{rr}"] = rec; as_[f"I{rr}"] = dod + dt.timedelta(days=random.randint(60, 120))
    as_[f"J{rr}"] = "Yes" if ("trust" in a or "Joint" in a or "pension" in a.lower()) else "No"
for rr in range(4, 204):
    for x in "EH": as_[f"{x}{rr}"].number_format = M
    for x in "FI": as_[f"{x}{rr}"].number_format = "dd mmm yy"
dv(as_, '"Bank account,Savings,Property,Investments,Pension,Life insurance,Vehicle,Belongings,Business,Digital assets,Other"', "B4:B203"); dv(as_, '"' + ",".join(ASTAT) + '"', "G4:G203"); dv(as_, '"Yes,No"', "J4:J203")
de = wb.create_sheet("Debts"); title(de, "Debts & bills", "What the estate owes. Debts are usually paid before gifts to beneficiaries.")
header(de, ["Creditor", "Type", "Reference", "Amount owed", "Date notified", "Status", "Amount paid", "Date paid", "Notes"], [22, 14, 14, 12, 11, 11, 12, 11, 24])
for i, (a, t, v, st) in enumerate([("Credit card", "Credit card", 1840, "Paid"), ("Council / property tax", "Tax", 620, "Paid"), ("Care home final invoice", "Care fees", 3150, "Agreed"), ("Energy supplier", "Utility", 210, "Paid"), ("Income tax to date of death", "Tax", 1400, "Notified"), ("Phone & broadband", "Utility", 48, "Paid")]):
    rr = 4 + i; de[f"A{rr}"], de[f"B{rr}"], de[f"D{rr}"], de[f"F{rr}"], de[f"E{rr}"] = a, t, v, st, dod + dt.timedelta(days=random.randint(5, 30))
    if st == "Paid": de[f"G{rr}"] = v; de[f"H{rr}"] = dod + dt.timedelta(days=random.randint(70, 130))
for rr in range(4, 204):
    for x in "DG": de[f"{x}{rr}"].number_format = M
    for x in "EH": de[f"{x}{rr}"].number_format = "dd mmm yy"
dv(de, '"Mortgage,Credit card,Loan,Utility,Tax,Care fees,Funeral,Other"', "B4:B203"); dv(de, '"To notify,Notified,Agreed,Paid,Disputed"', "F4:F203")
ep = wb.create_sheet("Expenses"); title(ep, "Estate expenses", "Costs of sorting out the estate. If you paid something yourself, mark it so you can be paid back from the estate.")
header(ep, ["Date", "What", "Category", "Amount", "Paid from", "Paid back?", "Notes"], [11, 26, 16, 11, 18, 10, 24])
for i, (dd, w, c, a, pf, rb) in enumerate([(8, "Funeral director", "Funeral", 4250, "Executor personally", "Yes"), (9, "Flowers & wake", "Funeral", 640, "Executor personally", "No"), (12, "Extra death certificates", "Certificates", 55, "Executor personally", "No"),
                                          (40, "Probate application fee", "Probate fee", 300, "Estate account", ""), (45, "House valuation", "Valuation", 350, "Estate account", ""), (50, "Home insurance (unoccupied)", "Property costs", 410, "Estate account", ""),
                                          (55, "Notice to creditors", "Advertising", 95, "Estate account", ""), (60, "Travel to the house", "Travel", 120, "Executor personally", "No"), (90, "Solicitor (part bill)", "Legal", 1800, "Estate account", "")]):
    rr = 4 + i; ep[f"A{rr}"], ep[f"B{rr}"], ep[f"C{rr}"], ep[f"D{rr}"], ep[f"E{rr}"], ep[f"F{rr}"] = dod + dt.timedelta(days=dd), w, c, a, pf, rb
for rr in range(4, 504): ep[f"A{rr}"].number_format = "dd mmm yy"; ep[f"D{rr}"].number_format = M
dv(ep, '"Funeral,Certificates,Probate fee,Legal,Valuation,Property costs,Advertising,Travel,Postage & phone,Accountant,Other"', "C4:C503"); dv(ep, '"Estate account,Executor personally"', "E4:E503"); dv(ep, '"Yes,No"', "F4:F503")
be = wb.create_sheet("Beneficiaries"); title(be, "Beneficiaries", "Who inherits what under the will. Shares of what's left (the residue) use the estimate on the Dashboard.")
header(be, ["Name", "Relationship", "Gift type", "Specific amount", "Share of residue", "Item(s) left to them", "Entitlement (money)", "Paid so far", "Still due"], [18, 14, 16, 12, 10, 26, 13, 12, 12])
for i, (n, rel, gt, amt, sh, it) in enumerate([("Ruth Ellis", "Daughter", "Share of residue", None, 0.5, "Pearl necklace"), ("David Ellis", "Son", "Share of residue", None, 0.5, "Watch, tools"), ("Lily Ellis", "Granddaughter", "Specific sum", 2000, None, ""),
                                               ("Local hospice", "Charity", "Specific sum", 1000, None, ""), ("June Parker", "Friend", "Specific item", None, None, "Painting in the hall")]):
    rr = 4 + i; be[f"A{rr}"], be[f"B{rr}"], be[f"C{rr}"], be[f"F{rr}"] = n, rel, gt, it
    if amt: be[f"D{rr}"] = amt
    if sh: be[f"E{rr}"] = sh
for rr in range(4, 44):
    be[f"G{rr}"] = f'=IF(A{rr}="","",IF(C{rr}="Share of residue",MAX(0,Dashboard!$B$14)*N(E{rr}),N(D{rr})))'
    be[f"H{rr}"] = f'=IF(A{rr}="","",SUMIFS(Distributions!$C$4:$C$503,Distributions!$B$4:$B$503,A{rr}))'
    be[f"I{rr}"] = f'=IF(A{rr}="","",G{rr}-H{rr})'
    for x in "DGHI": be[f"{x}{rr}"].number_format = M
    be[f"E{rr}"].number_format = "0%"
dv(be, '"Specific sum,Specific item,Share of residue"', "C4:C43")
be["A46"] = "Residue shares add up to"; be["A46"].font = Font(bold=True); be["B46"] = "=SUM(E4:E43)"; be["B46"].number_format = "0%"
be["C46"] = '=IF(ROUND(B46,4)=1,"OK","Check: shares should add up to 100%")'
di = wb.create_sheet("Distributions"); title(di, "Payments to beneficiaries", "Every payment out to a beneficiary, including interim payments. Keep a receipt for each.")
header(di, ["Date", "Beneficiary", "Amount", "How paid", "Receipt signed?", "Notes"], [11, 18, 12, 14, 11, 26])
for i, (dd, n, a) in enumerate([(125, "Lily Ellis", 2000), (125, "Local hospice", 1000), (135, "Ruth Ellis", 5000), (135, "David Ellis", 5000)]):
    rr = 4 + i; di[f"A{rr}"], di[f"B{rr}"], di[f"C{rr}"], di[f"D{rr}"], di[f"E{rr}"] = dod + dt.timedelta(days=dd), n, a, "Bank transfer", "Yes"
for rr in range(4, 504): di[f"A{rr}"].number_format = "dd mmm yy"; di[f"C{rr}"].number_format = M
dv(di, "=Beneficiaries!$A$4:$A$43", "B4:B503"); dv(di, '"Yes,No"', "E4:E503")
tk = wb.create_sheet("Tasks"); title(tk, "Executor checklist", "A general list of common steps. Add, remove or reorder to suit. Target dates turn red when they pass.")
header(tk, ["Task", "Stage", "Target date", "Done?", "Date done", "Notes"], [46, 14, 11, 8, 11, 30])
tasks = [("Register the death and get several certificates", "First weeks", 5), ("Find the will and any letter of wishes", "First weeks", 7), ("Arrange the funeral", "First weeks", 14), ("Secure the home, car and valuables", "First weeks", 7),
         ("Tell government offices (benefits, tax, pension, passport, licence)", "First weeks", 21), ("Redirect post", "First weeks", 14), ("Tell banks, building societies and card companies", "Notify", 30), ("Tell pension providers and insurers", "Notify", 30),
         ("Tell utilities, phone, TV, subscriptions; cancel what's not needed", "Notify", 30), ("Insure the empty home (check the policy)", "Notify", 21), ("Close or memorialise online and social accounts", "Notify", 60),
         ("List and value every asset", "Value", 60), ("List every debt and bill", "Value", 60), ("Get the house professionally valued", "Value", 60), ("Work out whether inheritance or estate tax is due", "Value", 75),
         ("Apply for the grant / probate (if needed)", "Probate", 90), ("Open an estate (executor) bank account", "Probate", 100), ("Place a notice for unknown creditors (if used where you live)", "Probate", 100),
         ("Collect money from banks, savings and investments", "Collect", 140), ("Sell or transfer the home", "Collect", 240), ("Sell or hand over the car and belongings", "Collect", 180), ("Pay debts, bills and final taxes", "Pay", 200),
         ("Pay yourself back for expenses", "Pay", 210), ("Give specific gifts (money and items)", "Distribute", 220), ("Prepare estate accounts for the beneficiaries", "Distribute", 260), ("Get signed receipts from each beneficiary", "Distribute", 280),
         ("Distribute what's left (the residue)", "Distribute", 280), ("Close the estate bank account and keep records", "Finish", 300)]
for i, (t, s, dd) in enumerate(tasks):
    rr = 4 + i; tk[f"A{rr}"], tk[f"B{rr}"], tk[f"C{rr}"] = t, s, dod + dt.timedelta(days=dd)
    if dd < 140 and not (dd == 60 and "online" in t) and dd != 100 or (dd == 100 and "bank" in t): tk[f"D{rr}"] = "Yes"; tk[f"E{rr}"] = dod + dt.timedelta(days=dd - random.randint(0, 4))
for rr in range(4, 104): tk[f"C{rr}"].number_format = tk[f"E{rr}"].number_format = "dd mmm yy"
dv(tk, '"Yes,No"', "D4:D103")
tk.conditional_formatting.add("C4:C103", FormulaRule(formula=['AND(C4<>"",C4<TODAY(),D4<>"Yes")'], fill=PatternFill("solid", fgColor="FFC9C9")))
tk.conditional_formatting.add("A4:A103", FormulaRule(formula=['D4="Yes"'], font=Font(color="999999", strike=True)))
db = wb.create_sheet("Dashboard", 0); title(db, "Estate Dashboard", "Where the estate stands. Estimates use values at date of death until money is received."); db["A3"] = "Days since death"; db["A3"].font = Font(bold=True); db["B3"] = "=IFERROR(TODAY()-Details!B5,\"\")"
AE, AJ, AG = "Assets!$E$4:$E$203", "Assets!$J$4:$J$203", "Assets!$G$4:$G$203"
kpis(db, [("Estate assets (value at death)", f'=SUMIFS({AE},{AJ},"<>Yes")', M), ("Passing outside the will", f'=SUMIFS({AE},{AJ},"Yes")', M), ("Collected so far", f'=SUMIFS(Assets!$H$4:$H$203,{AJ},"<>Yes")', M),
          ("Still to collect (value at death)", f'=SUMIFS({AE},{AJ},"<>Yes",{AG},"<>Collected / sold",{AG},"<>Transferred")', M),
          ("Debts & bills", "=SUM(Debts!D4:D203)", M), ("Debts paid", "=SUM(Debts!G4:G203)", M), ("Estate expenses", "=SUM(Expenses!D4:D503)", M),
          ("Owed back to executor", '=SUMIFS(Expenses!D4:D503,Expenses!E4:E503,"Executor personally",Expenses!F4:F503,"<>Yes")', M),
          ("Specific money gifts", '=SUMIFS(Beneficiaries!D4:D43,Beneficiaries!C4:C43,"Specific sum")', M),
          ("Estimated residue (what's left to share)", "=B5-B9-B11-B13", M), ("Paid to beneficiaries", "=SUM(Distributions!C4:C503)", M),
          ("Cash the estate should hold now", '=B7-B10-SUMIFS(Expenses!D4:D503,Expenses!E4:E503,"Estate account")-SUMIFS(Expenses!D4:D503,Expenses!E4:E503,"Executor personally",Expenses!F4:F503,"Yes")-B15', M),
          ("Checklist done", '=IFERROR(COUNTIF(Tasks!D4:D103,"Yes")/COUNTA(Tasks!A4:A103),0)', "0%"), ("Tasks past their target date", '=COUNTIFS(Tasks!C4:C103,"<"&TODAY(),Tasks!D4:D103,"<>Yes")', "0")], start=5, wa=38, wb_=14)
for c, t in zip("DEF", ["Asset status", "Count", "Value"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for i, s in enumerate(ASTAT):
    rr = 5 + i; db[f"D{rr}"] = s; db[f"E{rr}"] = f"=COUNTIF({AG},D{rr})"; db[f"F{rr}"] = f"=SUMIFS({AE},{AG},D{rr})"; db[f"F{rr}"].number_format = M
for c, t in zip("DE", ["Asset type", "Value"]): db[f"{c}13"] = t; db[f"{c}13"].font = Font(bold=True)
for i, s in enumerate(["Bank account", "Savings", "Property", "Investments", "Pension", "Life insurance", "Vehicle", "Belongings", "Other"]):
    rr = 14 + i; db[f"D{rr}"] = s; db[f"E{rr}"] = f"=SUMIFS({AE},Assets!$B$4:$B$203,D{rr})"; db[f"E{rr}"].number_format = M
db.column_dimensions["D"].width = 18; db.column_dimensions["E"].width = 13; db.column_dimensions["F"].width = 13
db["A21"] = "Not legal advice. When in doubt, ask a solicitor, notary or the probate office where you live."; db["A21"].font = Font(italic=True, color="777777")
pc = PieChart(); pc.title = "Assets by type"; pc.height = 8; pc.width = 13
pc.add_data(Reference(db, min_col=5, min_row=13, max_row=22), titles_from_data=True); pc.set_categories(Reference(db, min_col=4, min_row=14, max_row=22)); db.add_chart(pc, "H3")
howto(wb, C, ["1. Details: the key facts (name, date of death, executors, adviser, where the will is). Days since death shows on the Dashboard.",
              "2. Assets: everything they owned, its value at the date of death, who you've told, its status and what you've received. Mark things that pass outside the will (joint accounts, nominated pensions, policies in trust).",
              "3. Debts and Expenses: what the estate owes and the costs of sorting it out. If you paid something yourself, mark it 'Executor personally' so you're paid back.",
              "4. Beneficiaries and Distributions: who gets what (specific sums, items or a share of what's left). Entitlements, payments and amounts still due fill in. Tasks: a general checklist with target dates.",
              "5. Dashboard: estate value, collected and still to collect, debts, expenses, money owed to you, the estimated residue, payments out, cash the estate should hold and checklist progress. This organiser is not legal advice. Delete the sample data first."])
wb.save(OUT / "Estate-Executor-Tracker.xlsx")

# 5. Childcare cost comparison calculator
C = "E8590C"; title, header = kit(C); wb = Workbook(); cp = wb.active; cp.title = "Compare"
title(cp, "Compare childcare options", "Fill in up to 5 options side by side (blue cells). Results below update instantly. Leave a column's name blank to skip it.")
header(cp, ["", "Option 1", "Option 2", "Option 3", "Option 4", "Option 5"], [44, 15, 15, 15, 15, 15], freeze=False)
rows = [("Name", ["Day nursery", "Childminder", "Nanny", "Nursery + grandparents", "After-school club"]), ("Type", ["Nursery", "Childminder", "Nanny", "Nursery", "Club"]),
        ("Charged", ["Per day", "Per hour", "Per hour", "Per day", "Per day"]), ("Rate", [78, 7.5, 15, 78, 18]), ("Hours of care per day", [10, 9, 10, 10, 3]), ("Days per week", [4, 4, 4, 2, 5]),
        ("Weeks per year you pay", [51, 48, 52, 51, 39]), ("Children", [1, 1, 2, 1, 1]), ("Discount per extra child (100% if one price covers all, e.g. nanny)", [0.1, 0, 1, 0.1, 0.1]), ("Extra on top (e.g. nanny employer costs, %)", [0, 0, 0.15, 0, 0]),
        ("Meals / consumables per child per day", [0, 4, 0, 0, 0]), ("Other extras per week (nappies, clubs, outings)", [5, 0, 25, 25, 0]), ("Free / funded hours per week (per child)", [15, 15, 0, 15, 0]),
        ("Funded weeks per year", [38, 38, 0, 38, 0]), ("Help with costs % (tax-free scheme, vouchers, employer)", [0.2, 0.2, 0.2, 0.2, 0.2]), ("Travel km per day", [12, 4, 0, 12, 2]), ("Travel cost per km", [0.25, 0.25, 0.25, 0.25, 0.25]),
        ("Registration / one-off fees", [75, 50, 300, 75, 25])]
fmts = [None, None, None, M, "0.0", "0", "0", "0", "0%", "0%", M, M, "0.0", "0", "0%", "0.0", M, M]
for i, ((lab, vals), f) in enumerate(zip(rows, fmts)):
    rr = 4 + i; cp[f"A{rr}"] = lab; cp[f"A{rr}"].font = Font(bold=True)
    for k, v in enumerate(vals):
        c = cp.cell(rr, 2 + k, v); c.fill = PatternFill("solid", fgColor="DBE4FF")
        if f: c.number_format = f
dv(cp, '"Per hour,Per day,Per week,Per month"', "B6:F6"); dv(cp, '"Nursery,Childminder,Nanny,Au pair,Club,Family,Other"', "B5:F5")
cp["A23"] = "Results"; cp["A23"].font = Font(bold=True, size=13, color=C)
res = [("Hours of care per week", "{c}8*{c}9", "0.0"),
       ("Care cost per year (one child)", 'IF({c}6="Per hour",{c}7*{c}24*{c}10,IF({c}6="Per day",{c}7*{c}9*{c}10,IF({c}6="Per week",{c}7*{c}10,{c}7*12)))', M),
       ("Care cost per year (all children, after discount & extras %)", "{c}25*(1+(MAX(1,{c}11)-1)*(1-{c}12))*(1+{c}13)", M),
       ("Cost per hour before help", "IFERROR({c}26/({c}24*{c}10),0)", M),
       ("Saved by free / funded hours", "MIN({c}26,IFERROR({c}25*(1+{c}13)/({c}24*{c}10),0)*MIN({c}16,{c}24)*MIN({c}17,{c}10)*MAX(1,{c}11))", M),
       ("Help with costs", "({c}26-{c}28)*{c}18", M),
       ("Meals & extras", "({c}14*{c}9*MAX(1,{c}11)+{c}15)*{c}10", M),
       ("Travel", "{c}19*{c}20*{c}9*{c}10", M),
       ("Net cost per year", "{c}26-{c}28-{c}29+{c}30+{c}31", M),
       ("Per month", "{c}32/12", M), ("Per week (average over the year)", "{c}32/52", M), ("Real cost per hour of care", "IFERROR({c}32/({c}24*{c}10),0)", M),
       ("First year total (with one-off fees)", "{c}32+{c}21", M),
       ("Share of household take-home pay", "IFERROR({c}33/Settings!$B$4,0)", "0%"),
       ("Second earner's pay left after childcare (monthly)", "Settings!$B$5-{c}33", M),
       ("Rank (1 = cheapest)", "RANK({c}32,$B$32:$F$32,1)", "0")]
for i, (lab, f, nf_) in enumerate(res):
    rr = 24 + i; cp[f"A{rr}"] = lab; cp[f"A{rr}"].font = Font(bold=True)
    for k in range(5):
        c = L(2 + k); cp[f"{c}{rr}"] = f'=IF({c}$4="","",' + f.format(c=c) + ")"; cp[f"{c}{rr}"].number_format = nf_; cp[f"{c}{rr}"].fill = SOFT
for rr in (32, 33): 
    for k in range(5): cp[f"{L(2 + k)}{rr}"].font = Font(bold=True)
cp.conditional_formatting.add("B39:F39", CellIsRule(operator="equal", formula=["1"], fill=PatternFill("solid", fgColor="D3F9D8")))
cp.conditional_formatting.add("B38:F38", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
cp.freeze_panes = "B4"
se = wb.create_sheet("Settings"); title(se, "Your household", "Used for the 'share of pay' and 'pay left after childcare' rows.")
inputs(se, [("Household take-home pay per month", 5200, M), ("Second earner's take-home pay per month", 2300, M)], start=4)
se["A7"] = "The second earner is whoever would otherwise stay home. Remember childcare costs usually fall as children get older and funded hours increase."; se["A7"].font = Font(italic=True, color="777777")
se.column_dimensions["A"].width = 44
pl = wb.create_sheet("Payments"); title(pl, "Childcare payments", "Once you've chosen, log what you pay and any help received, to track the real cost through the year.")
header(pl, ["Date", "Provider", "Invoice amount", "Help received", "You paid", "Hours / days covered", "Notes"], [11, 18, 12, 12, 12, 12, 24])
for k in range(10):
    d = (today.replace(day=1) - dt.timedelta(days=30 * (9 - k))).replace(day=1); inv = round(78 * 4 * 4.3 * random.uniform(0.95, 1.05) - (15 * 4.3 * 7.8 if d.month not in (8,) else 0), 2)
    pl[f"A{4 + k}"], pl[f"B{4 + k}"], pl[f"C{4 + k}"], pl[f"D{4 + k}"], pl[f"F{4 + k}"] = d, "Day nursery", inv, round(inv * 0.2, 2), "17 days"
for rr in range(4, 504):
    pl[f"A{rr}"].number_format = "dd mmm yy"; pl[f"E{rr}"] = f'=IF(C{rr}="","",C{rr}-N(D{rr}))'
    for x in "CDE": pl[f"{x}{rr}"].number_format = M
db = wb.create_sheet("Dashboard", 0); title(db, "Childcare Cost Dashboard", "Which option is cheapest for your family, and what you're really paying."); year_cell(db)
PA = "Payments!$A$4:$A$503"
kpis(db, [("Options compared", '=COUNTA(Compare!B4:F4)', "0"), ("Cheapest option", '=IFERROR(INDEX(Compare!B4:F4,MATCH(MIN(Compare!B32:F32),Compare!B32:F32,0)),"")', "@"),
          ("Cheapest: cost per month", "=IFERROR(MIN(Compare!B33:F33),0)", M), ("Most expensive option", '=IFERROR(INDEX(Compare!B4:F4,MATCH(MAX(Compare!B32:F32),Compare!B32:F32,0)),"")', "@"),
          ("Most expensive: cost per month", "=IFERROR(MAX(Compare!B33:F33),0)", M), ("Difference per year", "=IFERROR(MAX(Compare!B32:F32)-MIN(Compare!B32:F32),0)", M),
          ("Paid this year (Payments log)", f'=SUMIFS(Payments!$E$4:$E$503,{PA},">="&DATE($B$3,1,1),{PA},"<"&DATE($B$3+1,1,1))', M),
          ("Help received this year", f'=SUMIFS(Payments!$D$4:$D$503,{PA},">="&DATE($B$3,1,1),{PA},"<"&DATE($B$3+1,1,1))', M),
          ("Average paid per month (logged months)", f'=IFERROR(B11/COUNTIFS({PA},">="&DATE($B$3,1,1),{PA},"<"&DATE($B$3+1,1,1)),0)', M)], start=5, wa=36, wb_=16)
for c, t in zip("DEFG", ["Option", "Per month", "Per hour of care", "Pay left (monthly)"]): db[f"{c}4"] = t; db[f"{c}4"].font = Font(bold=True)
for k in range(5):
    rr = 5 + k; c = L(2 + k); db[f"D{rr}"] = f'=IF(Compare!{c}4="","",Compare!{c}4)'
    db[f"E{rr}"] = f'=IF(D{rr}="","",Compare!{c}33)'; db[f"F{rr}"] = f'=IF(D{rr}="","",Compare!{c}35)'; db[f"G{rr}"] = f'=IF(D{rr}="","",Compare!{c}38)'
    for x in "EFG": db[f"{x}{rr}"].number_format = M
for x, w in zip("DEFG", [22, 11, 12, 13]): db.column_dimensions[x].width = w
db.conditional_formatting.add("G5:G9", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db["D11"] = "Pay left = second earner's take-home minus that option's monthly cost (Settings)."; db["D11"].font = Font(italic=True, color="777777")
months_table(db, 16, [("You paid", M, f'SUMIFS(Payments!$E$4:$E$503,{PA},">="&{{m1}},{PA},"<"&{{m2}})'), ("Help received", M, f'SUMIFS(Payments!$D$4:$D$503,{PA},">="&{{m1}},{PA},"<"&{{m2}})')])
db.column_dimensions["A"].width = 36
bc = BarChart(); bc.title = "Monthly cost by option"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=4, max_row=9), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=5, max_row=9)); db.add_chart(bc, "I3")
b2 = BarChart(); b2.title = "Childcare paid by month"; b2.height = 7; b2.width = 14; b2.grouping = "stacked"; b2.overlap = 100
b2.add_data(Reference(db, min_col=2, max_col=3, min_row=16, max_row=28), titles_from_data=True); b2.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(b2, "I18")
howto(wb, C, ["1. Compare: fill in the blue cells for up to five options (nursery, childminder, nanny, au pair, club, family help, or a mix). Choose how each one charges: per hour, day, week or month.",
              "2. Add children and any sibling discount, extra costs on top (like employer costs for a nanny), meals and extras, free or funded hours and weeks, the percentage of help you get and travel.",
              "3. Results: yearly, monthly, weekly and real hourly cost, first-year total with fees, share of your take-home pay, the second earner's pay left after childcare and a rank (cheapest = 1).",
              "4. Settings: your household take-home pay and the second earner's pay. Payments: once you've chosen, log invoices and help received to track the real cost.",
              "5. Dashboard: cheapest and most expensive option, the difference per year, a side-by-side table and chart, and what you've actually paid this year. Check your local funded hours and help schemes: the sample numbers are examples only."])
wb.save(OUT / "Childcare-Cost-Comparison.xlsx")
print("built 5")
