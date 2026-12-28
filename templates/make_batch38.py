"""Round 43 spreadsheet products into products/. Run: python3 make_batch38.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(43); import math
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
# 1. Family vaccination & immunisation record
C = "0B7285"; title, header = kit(C); wb = Workbook(); vx = wb.active; vx.title = "Vaccinations"
title(vx, "Vaccination record", "One row per dose. Add the next due date from your doctor's schedule and the status works itself out.")
header(vx, ["Person", "Vaccine", "Protects against", "Dose", "Date given", "Where / by whom", "Batch no.", "Next dose due", "Days until due", "Status", "Reaction?", "Notes"], [12, 16, 22, 9, 12, 18, 11, 12, 9, 12, 12, 22])
FAM = [("Anna", dt.date(1986, 4, 12)), ("Marc", dt.date(1984, 9, 3)), ("Lena", dt.date(2017, 6, 20)), ("Noah", dt.date(2021, 2, 8))]
VX = [("Anna", "Tetanus booster (Td)", "Tetanus, diphtheria", "Booster", -2900, 3650 - 2900), ("Anna", "Flu", "Seasonal influenza", "Yearly", -75, 290), ("Anna", "COVID-19", "COVID-19", "Booster", -400, None),
      ("Marc", "Tetanus booster (Td)", "Tetanus, diphtheria", "Booster", -3700, -50), ("Marc", "Flu", "Seasonal influenza", "Yearly", -70, 295), ("Marc", "Hepatitis A", "Hepatitis A (travel)", "1 of 2", -160, 20),
      ("Lena", "MMR", "Measles, mumps, rubella", "2 of 2", -1600, None), ("Lena", "DTaP-IPV", "Diphtheria, tetanus, whooping cough, polio", "Pre-school booster", -1500, None), ("Lena", "HPV", "Human papillomavirus", "1 of 2", -30, 150),
      ("Noah", "MMR", "Measles, mumps, rubella", "1 of 2", -900, 12), ("Noah", "DTaP-IPV-Hib-HepB", "6-in-1", "3 of 3", -1300, None), ("Noah", "Pneumococcal", "Pneumonia, meningitis", "Booster", -1100, None), ("Noah", "Flu (nasal)", "Seasonal influenza", "Yearly", -60, 305)]
for i, (p, v, pr_, d_, g, nx) in enumerate(VX):
    r_ = 4 + i
    for c_, x in zip("ABCDE", [p, v, pr_, d_, today + dt.timedelta(days=g)]): vx[f"{c_}{r_}"] = x
    vx[f"F{r_}"] = random.choice(["GP surgery", "Pharmacy", "Travel clinic", "School nurse"]); vx[f"G{r_}"] = f"{random.choice('ABFKLM')}{random.randint(1000, 9999)}"
    if nx is not None: vx[f"H{r_}"] = today + dt.timedelta(days=nx)
    vx[f"K{r_}"] = random.choice(["None", "None", "None", "Sore arm", "Mild fever"])
for r_ in range(4, 404):
    for x in "EH": vx[f"{x}{r_}"].number_format = "dd mmm yyyy"
    for x in "ABCDEFGHKL": vx[f"{x}{r_}"].fill = BLUE
    vx[f"I{r_}"] = f'=IF(H{r_}="","",H{r_}-TODAY())'
    vx[f"J{r_}"] = f'=IF(B{r_}="","",IF(H{r_}="","Complete",IF(I{r_}<0,"Overdue",IF(I{r_}<=Settings!$B$4,"Due soon","Up to date"))))'
dv(vx, "=Family!$A$4:$A$23", "A4:A403"); dv(vx, '"None,Sore arm,Mild fever,Rash,Other"', "K4:K403")
vx.conditional_formatting.add("J4:J403", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
vx.conditional_formatting.add("J4:J403", CellIsRule(operator="equal", formula=['"Due soon"'], fill=PatternFill("solid", fgColor="FFE066")))
vx.conditional_formatting.add("J4:J403", CellIsRule(operator="equal", formula=['"Up to date"'], fill=PatternFill("solid", fgColor="D3F9D8")))
fm = wb.create_sheet("Family"); title(fm, "Family", "Everyone whose vaccinations you keep track of.")
header(fm, ["Name", "Date of birth", "Age", "Doses recorded", "Overdue", "Due soon", "Next due", "Next vaccine", "Allergies / notes"], [14, 12, 6, 9, 8, 8, 12, 20, 24])
V_ = "Vaccinations!"
for i, (n, b) in enumerate(FAM): fm[f"A{4 + i}"] = n; fm[f"B{4 + i}"] = b
fm["I4"] = "Penicillin allergy"
for r_ in range(4, 24):
    for x in "ABI": fm[f"{x}{r_}"].fill = BLUE
    fm[f"B{r_}"].number_format = "dd mmm yyyy"; fm[f"G{r_}"].number_format = "dd mmm yyyy"
    fm[f"C{r_}"] = f'=IF(B{r_}="","",DATEDIF(B{r_},TODAY(),"y"))'
    fm[f"D{r_}"] = f'=IF(A{r_}="","",COUNTIF({V_}$A$4:$A$403,A{r_}))'
    fm[f"E{r_}"] = f'=IF(A{r_}="","",COUNTIFS({V_}$A$4:$A$403,A{r_},{V_}$J$4:$J$403,"Overdue"))'
    fm[f"F{r_}"] = f'=IF(A{r_}="","",COUNTIFS({V_}$A$4:$A$403,A{r_},{V_}$J$4:$J$403,"Due soon"))'
    fm[f"G{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MINIFS({V_}$H$4:$H$403,{V_}$A$4:$A$403,A{r_})),""))'
    fm[f"H{r_}"] = f'=IF(OR(A{r_}="",G{r_}=""),"",IFERROR(INDEX({V_}$B$4:$B$403,MATCH(1,INDEX(({V_}$A$4:$A$403=A{r_})*({V_}$H$4:$H$403=G{r_}),0),0)),""))'
st = wb.create_sheet("Settings"); title(st, "Settings", "How early to flag a dose as due soon.")
inputs(st, [("Warn me this many days before a dose is due", 30, "0")], start=4); st.column_dimensions["A"].width = 42
db = wb.create_sheet("Dashboard", 0); title(db, "Family Vaccination Dashboard", "What's due, what's overdue and who's next. A personal record: always follow your doctor's advice.")
kpis(db, [("People", "=COUNTA(Family!A4:A23)", "0"), ("Doses recorded", f"=COUNTA({V_}B4:B403)", "0"), ("Overdue", f'=COUNTIF({V_}J4:J403,"Overdue")', "0"), ("Due soon", f'=COUNTIF({V_}J4:J403,"Due soon")', "0"),
          ("Next due", f'=IFERROR(INDEX({V_}A4:A403,MATCH(_xlfn.MINIFS({V_}H4:H403,{V_}H4:H403,">="&TODAY()),{V_}H4:H403,0))&": "&INDEX({V_}B4:B403,MATCH(_xlfn.MINIFS({V_}H4:H403,{V_}H4:H403,">="&TODAY()),{V_}H4:H403,0)),"")', "@"),
          ("Next due date", f'=IFERROR(1/(1/_xlfn.MINIFS({V_}H4:H403,{V_}H4:H403,">="&TODAY())),"")', "dd mmm yyyy"), ("Doses given this year", f'=COUNTIFS({V_}E4:E403,">="&DATE(YEAR(TODAY()),1,1),{V_}E4:E403,"<="&TODAY())', "0"),
          ("Doses with a reaction", f'=COUNTIFS({V_}K4:K403,"<>None",{V_}K4:K403,"<>")', "0")], start=4, wa=26, wb_=30)
db.conditional_formatting.add("B6", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
db.conditional_formatting.add("B7", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFE066")))
header(db, ["Person", "Doses", "Overdue", "Due soon", "Next due"], [26, 9, 9, 9, 12], row=14, freeze=False)
for i in range(8):
    r_ = 15 + i; s = 4 + i
    db[f"A{r_}"] = f'=IF(Family!A{s}="","",Family!A{s})'; db[f"B{r_}"] = f'=Family!D{s}'; db[f"C{r_}"] = f'=Family!E{s}'; db[f"D{r_}"] = f'=Family!F{s}'; db[f"E{r_}"] = f'=Family!G{s}'; db[f"E{r_}"].number_format = "dd mmm yyyy"
bc = BarChart(); bc.title = "Doses recorded per person"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=14, max_row=18), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=15, max_row=18)); db.add_chart(bc, "G4")
howto(wb, C, ["1. Family: add everyone with their date of birth and any allergies.",
              "2. Vaccinations: add a row for each dose with the person, vaccine, what it protects against, which dose it was, the date, where it was given and the batch number (on the record card or sticker).",
              "3. If another dose or booster is needed, add the next due date from your doctor's or your country's schedule. Leave it blank when a course is complete.",
              "4. Status fills in: Overdue (red), Due soon (yellow, within the days in Settings), Up to date or Complete.",
              "5. Family tab and Dashboard: doses per person, what's overdue or due soon, the next vaccine for each person, doses this year and reactions noted.",
              "6. This is a personal record to bring to appointments and for travel or school forms. It doesn't tell you which vaccines you need: always follow your doctor's advice.",
              "7. The sample family is made up; delete their rows to start."])
wb.save(OUT / "Family-Vaccination-Record.xlsx")

# 2. Flight log
C = "1864AB"; title, header = kit(C); wb = Workbook(); fl = wb.active; fl.title = "Flights"
title(fl, "Flight log", "One row per flight. Distance and time come from your booking or a flight-distance website.")
header(fl, ["Date", "From (airport)", "To (airport)", "Country of arrival", "Airline", "Flight no.", "Aircraft", "Distance (km)", "Duration (h:mm)", "Hours", "Class", "Purpose", "Seat", "CO₂ estimate (kg)", "Rating (1-5)", "Notes"], [11, 12, 12, 14, 14, 9, 11, 10, 9, 7, 11, 10, 6, 10, 8, 20])
RT = [("ZRH", "LHR", "United Kingdom", "Swiss Skies", 780, (1, 45), "A320"), ("LHR", "ZRH", "Switzerland", "Swiss Skies", 780, (1, 40), "A320"), ("ZRH", "BCN", "Spain", "Iberia Air", 860, (1, 55), "A321"), ("BCN", "ZRH", "Switzerland", "Iberia Air", 860, (1, 50), "A321"),
      ("ZRH", "JFK", "United States", "Atlantic One", 6330, (9, 0), "B787"), ("JFK", "ZRH", "Switzerland", "Atlantic One", 6330, (7, 55), "B787"), ("ZRH", "ATH", "Greece", "Aegean Blue", 1630, (2, 35), "A320"), ("ATH", "ZRH", "Switzerland", "Aegean Blue", 1630, (2, 50), "A320"),
      ("ZRH", "LIS", "Portugal", "Tejo Air", 1720, (2, 45), "A319"), ("LIS", "ZRH", "Switzerland", "Tejo Air", 1720, (2, 40), "A319"), ("ZRH", "BER", "Germany", "Swiss Skies", 670, (1, 25), "E190"), ("BER", "ZRH", "Switzerland", "Swiss Skies", 670, (1, 25), "E190"),
      ("ZRH", "DXB", "United Arab Emirates", "Desert Wings", 4780, (6, 10), "A380"), ("DXB", "BKK", "Thailand", "Desert Wings", 4900, (6, 20), "B777"), ("BKK", "ZRH", "Switzerland", "Desert Wings", 9020, (12, 30), "B777")]
d0 = today - dt.timedelta(days=345); rows = []
for i, (f, t, co, al, km, (hh, mm), ac) in enumerate(RT):
    d0 += dt.timedelta(days=random.randint(15, 35) if i % 2 == 0 else random.randint(3, 10)); rows.append((d0, f, t, co, al, f"{al[:2].upper()}{random.randint(100, 999)}", ac, km, dt.time(hh, mm)))
for i, row in enumerate(rows):
    r_ = 4 + i
    for c_, x in zip("ABCDEFGHI", row): fl[f"{c_}{r_}"] = x
    fl[f"K{r_}"] = "Business" if row[7] > 4000 and random.random() < 0.3 else "Economy"; fl[f"L{r_}"] = random.choice(["Holiday", "Holiday", "Work", "Family"]); fl[f"M{r_}"] = f"{random.randint(5, 40)}{random.choice('ACDF')}"; fl[f"O{r_}"] = random.randint(3, 5)
for r_ in range(4, 1004):
    fl[f"A{r_}"].number_format = "dd mmm yyyy"; fl[f"I{r_}"].number_format = "[h]:mm"; fl[f"H{r_}"].number_format = "#,##0"
    for x in "ABCDEFGHIKLMOP": fl[f"{x}{r_}"].fill = BLUE
    fl[f"J{r_}"] = f'=IF(I{r_}="","",ROUND(I{r_}*24,2))'; fl[f"J{r_}"].number_format = "0.0"
    fl[f"N{r_}"] = f'=IF(N(H{r_})=0,"",ROUND(H{r_}*IF(H{r_}<1500,Settings!$B$4,Settings!$B$5)*IF(K{r_}="Business",Settings!$B$6,IF(K{r_}="First",Settings!$B$7,1)),0))'; fl[f"N{r_}"].number_format = "#,##0"
dv(fl, '"Economy,Premium economy,Business,First"', "K4:K1003"); dv(fl, '"Holiday,Work,Family,Other"', "L4:L1003"); dv(fl, '"1,2,3,4,5"', "O4:O1003")
st = wb.create_sheet("Settings"); title(st, "Settings", "Rough CO₂ per passenger-km, used for the estimate. Change them if you have better numbers.")
inputs(st, [("Short flights (under 1,500 km), kg CO₂ per km", 0.15, "0.000"), ("Longer flights, kg CO₂ per km", 0.11, "0.000"), ("Business class multiplier", 2.9, "0.0"), ("First class multiplier", 4.0, "0.0"), ("Home airport", "ZRH", None)], start=4); st.column_dimensions["A"].width = 46
F_ = "Flights!"; FA = f"{F_}$A$4:$A$1003"
cn = wb.create_sheet("Countries"); title(cn, "Countries and airports", "Every country you've flown to and the airports you've used most.")
header(cn, ["Country", "Arrivals", "First visit", "Last visit"], [22, 9, 12, 12])
for i in range(40):
    r_ = 4 + i
    cn[f"A{r_}"] = f'=IFERROR(INDEX({F_}$D$4:$D$1003,MATCH(0,INDEX(COUNTIF($A$3:A{r_ - 1},{F_}$D$4:$D$1003)+({F_}$D$4:$D$1003="")+({F_}$C$4:$C$1003=Settings!$B$8),0),0)),"")'
    cn[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIF({F_}$D$4:$D$1003,A{r_}))'
    cn[f"C{r_}"] = f'=IF(A{r_}="","",_xlfn.MINIFS({FA},{F_}$D$4:$D$1003,A{r_}))'; cn[f"D{r_}"] = f'=IF(A{r_}="","",_xlfn.MAXIFS({FA},{F_}$D$4:$D$1003,A{r_}))'
    for x in "CD": cn[f"{x}{r_}"].number_format = "dd mmm yyyy"
for k, h in enumerate(["Airline", "Flights", "Km"]):
    x = cn.cell(3, 6 + k, h); x.font = Font(bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor=C)
cn.column_dimensions["F"].width = 16; cn.column_dimensions["G"].width = 8; cn.column_dimensions["H"].width = 10
for i in range(20):
    r_ = 4 + i
    cn[f"F{r_}"] = f'=IFERROR(INDEX({F_}$E$4:$E$1003,MATCH(0,INDEX(COUNTIF($F$3:F{r_ - 1},{F_}$E$4:$E$1003)+({F_}$E$4:$E$1003=""),0),0)),"")'
    cn[f"G{r_}"] = f'=IF(F{r_}="","",COUNTIF({F_}$E$4:$E$1003,F{r_}))'; cn[f"H{r_}"] = f'=IF(F{r_}="","",SUMIFS({F_}$H$4:$H$1003,{F_}$E$4:$E$1003,F{r_}))'; cn[f"H{r_}"].number_format = "#,##0"
Y0 = '">="&DATE($B$3,1,1)'; Y1 = '"<"&DATE($B$3+1,1,1)'
db = wb.create_sheet("Dashboard", 0); title(db, "Flight Log Dashboard", "Your flying year: flights, distance, time in the air, countries and CO₂."); year_cell(db)
kpis(db, [("Flights this year", f"=COUNTIFS({FA},{Y0},{FA},{Y1})", "0"), ("Km this year", f"=SUMIFS({F_}H4:H1003,{FA},{Y0},{FA},{Y1})", "#,##0"), ("Hours in the air this year", f"=SUMIFS({F_}J4:J1003,{FA},{Y0},{FA},{Y1})", "0.0"),
          ("CO₂ this year (kg)", f"=SUMIFS({F_}N4:N1003,{FA},{Y0},{FA},{Y1})", "#,##0"), ("Times around the Earth (all time)", f"=SUM({F_}H4:H1003)/40075", "0.00"), ("Flights (all time)", f"=COUNT({FA})", "0"),
          ("Countries visited", '=COUNTIF(Countries!A4:A43,"?*")', "0"), ("Longest flight", f'=IFERROR(INDEX({F_}B4:B1003,MATCH(MAX({F_}H4:H1003),{F_}H4:H1003,0))&" → "&INDEX({F_}C4:C1003,MATCH(MAX({F_}H4:H1003),{F_}H4:H1003,0))&" ("&TEXT(MAX({F_}H4:H1003),"#,##0")&" km)","")', "@"),
          ("Most flown airline", '=IFERROR(INDEX(Countries!F4:F23,MATCH(MAX(Countries!G4:G23),Countries!G4:G23,0)),"")', "@"), ("Average rating", f'=IFERROR(AVERAGE({F_}O4:O1003),"")', "0.0")], start=4, wa=32, wb_=26)
months_table(db, 16, [("Flights", "0", "COUNTIFS(" + FA + ',">="&{m1},' + FA + ',"<"&{m2})'), ("Km", "#,##0", f"SUMIFS({F_}$H$4:$H$1003," + FA + ',">="&{m1},' + FA + ',"<"&{m2})')])
bc = BarChart(); bc.title = "Km flown per month"; bc.height = 7; bc.width = 15; bc.legend = None
bc.add_data(Reference(db, min_col=3, min_row=16, max_row=28), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=28)); db.add_chart(bc, "E4")
pc = PieChart(); pc.title = "Flights by airline"; pc.height = 7; pc.width = 12
pc.add_data(Reference(cn, min_col=7, min_row=3, max_row=10), titles_from_data=True); pc.set_categories(Reference(cn, min_col=6, min_row=4, max_row=10)); db.add_chart(pc, "E19")
howto(wb, C, ["1. Flights: add a row for every flight with the date, airports (codes like ZRH or city names), the country you arrived in, airline, flight number, aircraft, distance in km and the flight time (type 2:35 for 2 hours 35 minutes).",
              "2. Choose the class and purpose, and rate the flight. Hours and a rough CO₂ estimate fill in.",
              "3. Settings: put your home airport, so flights home don't count as new countries, and adjust the CO₂ factors if you like. The estimate is a rough guide only.",
              "4. Countries: every country you've flown to with the number of arrivals and first and last visit, plus your airlines with flights and km.",
              "5. Dashboard: flights, km, hours and CO₂ for the year in cell B3, times around the Earth, countries visited, your longest flight, most flown airline, average rating, a month-by-month table and charts.",
              "6. The sample flights are made up, with made-up airline names; delete them to start."])
wb.save(OUT / "Flight-Log-Tracker.xlsx")

# 3. Unit price comparison calculator
C = "E8590C"; title, header = kit(C); wb = Workbook(); cp = wb.active; cp.title = "Compare"
title(cp, "Unit price comparison", "Type the price and pack size of each option. The cheapest per kg, litre or item is highlighted.")
header(cp, ["Item", "Option / brand", "Shop", "Price", "Pack size", "Unit", "Packs in a multibuy", "Price per kg / l / item", "Per 100 g / 100 ml", "Cheapest?", "% more than cheapest", "Notes"], [16, 18, 12, 9, 9, 7, 9, 12, 11, 10, 10, 20])
UN = {"g": ("kg", 1000), "kg": ("kg", 1), "ml": ("l", 1000), "l": ("l", 1), "item": ("item", 1), "sheet": ("100 sheets", 0.01), "roll": ("roll", 1)}
CMP = [("Rice", [("Own brand 1 kg", "Super A", 1.89, 1, "kg", 1), ("Basmati 500 g", "Super A", 1.49, 500, "g", 1), ("Big bag 5 kg", "Cash & Carry", 7.99, 5, "kg", 1)]),
       ("Olive oil", [("Extra virgin 500 ml", "Super A", 5.49, 500, "ml", 1), ("Extra virgin 1 l", "Super B", 9.29, 1, "l", 1), ("Tin 3 l", "Cash & Carry", 24.90, 3, "l", 1)]),
       ("Washing-up liquid", [("Brand 450 ml", "Super A", 2.20, 450, "ml", 1), ("Own brand 1 l", "Super B", 1.79, 1, "l", 1), ("Refill 2 l", "Refill shop", 4.50, 2, "l", 1)]),
       ("Toilet paper", [("9 rolls", "Super A", 4.99, 9, "roll", 1), ("24 rolls", "Super B", 11.49, 24, "roll", 1), ("4 rolls, 3 for 2", "Super A", 2.49, 4, "roll", 1.5)]),
       ("Coffee beans", [("250 g", "Super A", 4.29, 250, "g", 1), ("1 kg", "Roaster", 15.90, 1, "kg", 1), ("500 g", "Super B", 7.99, 500, "g", 1)]),
       ("Yogurt", [("4 × 125 g", "Super A", 1.69, 500, "g", 1), ("1 kg tub", "Super B", 2.29, 1, "kg", 1), ("6 × 150 g", "Super B", 2.89, 900, "g", 1)]),
       ("Batteries AA", [("4 pack", "Super A", 4.49, 4, "item", 1), ("12 pack", "Online", 9.99, 12, "item", 1), ("8 pack", "DIY store", 7.50, 8, "item", 1)])]
r_ = 4
for it, opts in CMP:
    for o, sh, p, sz, u, mb in opts:
        for c_, x in zip("ABCDEFG", [it, o, sh, p, sz, u, mb]): cp[f"{c_}{r_}"] = x
        r_ += 1
for r_ in range(4, 304):
    for x in "ABCDEFGL": cp[f"{x}{r_}"].fill = BLUE
    cp[f"D{r_}"].number_format = M
    cp[f"H{r_}"] = f'=IF(OR(D{r_}="",N(E{r_})=0,F{r_}=""),"",IFERROR(D{r_}/(E{r_}*IF(G{r_}="",1,G{r_})/VLOOKUP(F{r_},Units!$A$4:$C$20,3,FALSE)),""))'; cp[f"H{r_}"].number_format = "#,##0.000"
    cp[f"I{r_}"] = f'=IF(H{r_}="","",IF(OR(F{r_}="g",F{r_}="kg",F{r_}="ml",F{r_}="l"),H{r_}/10,""))'; cp[f"I{r_}"].number_format = "#,##0.000"
    cp[f"J{r_}"] = f'=IF(H{r_}="","",IF(H{r_}=_xlfn.MINIFS($H$4:$H$303,$A$4:$A$303,A{r_},$H$4:$H$303,">0"),"Cheapest",""))'
    cp[f"K{r_}"] = f'=IF(H{r_}="","",H{r_}/_xlfn.MINIFS($H$4:$H$303,$A$4:$A$303,A{r_},$H$4:$H$303,">0")-1)'; cp[f"K{r_}"].number_format = "0%"
cp.conditional_formatting.add("A4:L303", __import__("openpyxl").formatting.rule.FormulaRule(formula=['$J4="Cheapest"'], fill=PatternFill("solid", fgColor="D3F9D8")))
dv(cp, "=Units!$A$4:$A$20", "F4:F303")
un = wb.create_sheet("Units"); title(un, "Units", "How each pack unit converts. Add your own (e.g. 'pod', 'sheet').")
header(un, ["Pack unit", "Compared per", "Pack units in one"], [12, 14, 14])
for i, (k, (per, f)) in enumerate(UN.items()): un[f"A{4 + i}"] = k; un[f"B{4 + i}"] = per; un[f"C{4 + i}"] = f
for r_ in range(4, 21):
    for x in "ABC": un[f"{x}{r_}"].fill = BLUE
sm = wb.create_sheet("Best buys"); title(sm, "Best buys", "The cheapest option for each item and how much you save against the dearest.")
header(sm, ["Item", "Options", "Cheapest option", "Shop", "Best price per unit", "Dearest per unit", "Saving vs dearest"], [18, 8, 22, 14, 12, 12, 12])
for i in range(40):
    r_ = 4 + i
    sm[f"A{r_}"] = (f'=IFERROR(INDEX(Compare!$A$4:$A$303,MATCH(0,INDEX(COUNTIF($A$3:A{r_ - 1},Compare!$A$4:$A$303)+(Compare!$A$4:$A$303=""),0),0)),"")')
    sm[f"B{r_}"] = f'=IF(A{r_}="","",COUNTIF(Compare!$A$4:$A$303,A{r_}))'
    sm[f"E{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MINIFS(Compare!$H$4:$H$303,Compare!$A$4:$A$303,A{r_},Compare!$H$4:$H$303,">0")),""))'
    sm[f"F{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MAXIFS(Compare!$H$4:$H$303,Compare!$A$4:$A$303,A{r_})),""))'
    sm[f"C{r_}"] = f'=IF(E{r_}="","",IFERROR(INDEX(Compare!$B$4:$B$303,MATCH(1,INDEX((Compare!$A$4:$A$303=A{r_})*(Compare!$H$4:$H$303=E{r_}),0),0)),""))'
    sm[f"D{r_}"] = f'=IF(E{r_}="","",IFERROR(INDEX(Compare!$C$4:$C$303,MATCH(1,INDEX((Compare!$A$4:$A$303=A{r_})*(Compare!$H$4:$H$303=E{r_}),0),0)),""))'
    sm[f"G{r_}"] = f'=IF(OR(E{r_}="",F{r_}=""),"",1-E{r_}/F{r_})'
    for x in "EF": sm[f"{x}{r_}"].number_format = "#,##0.000"
    sm[f"G{r_}"].number_format = "0%"
sm.conditional_formatting.add("G4:G43", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FFA94D"))
qc = wb.create_sheet("Quick check", 1); title(qc, "Quick check in the shop", "Two packs, which is cheaper? Type the price and size of each.")
for i, (lab, a, b) in enumerate([("Price", 3.49, 5.99), ("Size (same unit for both)", 400, 750), ("Packs (multibuy)", 1, 1)]):
    r_ = 5 + i; qc[f"A{r_}"] = lab; qc[f"B{r_}"] = a; qc[f"C{r_}"] = b; qc[f"A{r_}"].font = Font(bold=True)
    for x in "BC": qc[f"{x}{r_}"].fill = BLUE
qc["B4"] = "Option A"; qc["C4"] = "Option B"
for x in "BC": qc[f"{x}4"].font = Font(bold=True)
qc["A8"] = "Price per unit"; qc["B8"] = "=IFERROR(B5/(B6*B7),\"\")"; qc["C8"] = "=IFERROR(C5/(C6*C7),\"\")"
qc["A9"] = "Better buy"; qc["B9"] = '=IF(OR(B8="",C8=""),"",IF(B8<C8,"Option A",IF(C8<B8,"Option B","Same")))'
qc["A10"] = "You save per unit"; qc["B10"] = '=IF(OR(B8="",C8=""),"",1-MIN(B8,C8)/MAX(B8,C8))'; qc["B10"].number_format = "0%"
for x in ("B8", "C8"): qc[x].number_format = "#,##0.0000"
for r_ in range(8, 11): qc[f"A{r_}"].font = Font(bold=True)
qc.column_dimensions["A"].width = 28; qc.column_dimensions["B"].width = 14; qc.column_dimensions["C"].width = 14
db = wb.create_sheet("Dashboard", 0); title(db, "Unit Price Dashboard", "Are you buying the best value?")
kpis(db, [("Items compared", "=COUNTIF('Best buys'!A4:A43,\"?*\")", "0"), ("Options entered", "=COUNTA(Compare!A4:A303)", "0"), ("Average saving, cheapest vs dearest", "=IFERROR(AVERAGE('Best buys'!G4:G43),0)", "0%"),
          ("Biggest saving", "=IFERROR(INDEX('Best buys'!A4:A43,MATCH(MAX('Best buys'!G4:G43),'Best buys'!G4:G43,0)),\"\")", "@"), ("Shop with most best buys", "=IFERROR(INDEX(F16:F25,MATCH(MAX(G16:G25),G16:G25,0)),\"\")", "@")], start=4, wa=34, wb_=18)
for k, h in enumerate(["Shop", "Best buys"]):
    x = db.cell(15, 6 + k, h); x.font = Font(bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor=C)
db.column_dimensions["F"].width = 16; db.column_dimensions["G"].width = 10
for i in range(10):
    r_ = 16 + i
    db[f"F{r_}"] = f'=IFERROR(INDEX(Compare!$C$4:$C$303,MATCH(0,INDEX(COUNTIF($F$15:F{r_ - 1},Compare!$C$4:$C$303)+(Compare!$C$4:$C$303=""),0),0)),"")'
    db[f"G{r_}"] = f'=IF(F{r_}="","",COUNTIF(\'Best buys\'!$D$4:$D$43,F{r_}))'
header(db, ["Item", "Saving vs dearest"], [34, 18], row=15, freeze=False)
for i in range(10): db[f"A{16 + i}"] = f"='Best buys'!A{4 + i}"; db[f"B{16 + i}"] = f"=IF('Best buys'!G{4 + i}=\"\",0,'Best buys'!G{4 + i})"; db[f"B{16 + i}"].number_format = "0%"
bc = BarChart(); bc.type = "bar"; bc.title = "Saving: cheapest vs dearest"; bc.height = 7.5; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=15, max_row=22), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=16, max_row=22)); db.add_chart(bc, "I4")
howto(wb, C, ["1. Compare: for each item, add a row per option with the shop, price, pack size and unit (g, kg, ml, l, item, roll...). For a multibuy like 3 for 2, put the price you pay for one pack and 1.5 in 'Packs in a multibuy'.",
              "2. Price per kg, litre or item and per 100 g or 100 ml fill in. The cheapest option for each item turns green, and the others show how much more they cost.",
              "3. Quick check: compare two packs in the shop in seconds.",
              "4. Best buys: the cheapest option and shop for each item and the saving against the dearest.",
              "5. Dashboard: items compared, the average and biggest saving, which shop wins most often and a chart.",
              "6. Units: add a new pack unit with what it's compared per. Use the same unit for options you compare (or g and kg, ml and l, which convert).",
              "7. The sample prices are made up; replace them with your own."])
wb.save(OUT / "Unit-Price-Comparison-Calculator.xlsx")

# 4. DIY & home project tracker
C = "C92A2A"; title, header = kit(C); wb = Workbook(); pj = wb.active; pj.title = "Projects"
title(pj, "Projects", "One row per project. Costs and hours add up from the Materials and Work log tabs.")
header(pj, ["Project", "Room / area", "Status", "Priority", "Start", "Target finish", "Budget", "Materials cost", "Other costs", "Total spent", "Budget left", "% of budget", "Hours", "Items still to buy", "Notes"], [22, 12, 11, 8, 11, 11, 10, 11, 10, 11, 11, 9, 7, 9, 20])
PJ = [("Paint the bedroom", "Bedroom", "Done", "Medium", -60, -40, 250, 25), ("Build garden planters", "Garden", "In progress", "High", -20, 15, 300, 0), ("Retile bathroom splashback", "Bathroom", "In progress", "High", -10, 20, 400, 120),
      ("Put up shelves", "Living room", "Planned", "Low", 10, 25, 120, 0), ("Fix squeaky stairs", "Hallway", "Planned", "Medium", 30, 35, 40, 0), ("Upcycle a chest of drawers", "Bedroom", "Done", "Low", -90, -75, 80, 0)]
MT = {"Paint the bedroom": [("Wall paint 5 l", 2, 34.99, "Bought"), ("Roller & tray set", 1, 12.50, "Bought"), ("Masking tape", 3, 3.20, "Bought"), ("Filler", 1, 6.80, "Bought"), ("Dust sheets", 2, 4.99, "Bought")],
      "Build garden planters": [("Decking boards 2.4 m", 12, 8.95, "Bought"), ("Fence posts", 4, 6.50, "Bought"), ("Exterior screws (box)", 2, 9.99, "Bought"), ("Weed membrane", 1, 14.99, "To buy"), ("Compost 50 l", 6, 5.50, "To buy"), ("Wood stain 2.5 l", 1, 24.99, "To buy")],
      "Retile bathroom splashback": [("Wall tiles (box)", 3, 32.00, "Bought"), ("Tile adhesive", 1, 14.50, "Bought"), ("Grout", 1, 8.99, "To buy"), ("Tile spacers", 1, 2.99, "Bought"), ("Silicone sealant", 2, 6.49, "To buy")],
      "Put up shelves": [("Floating shelves", 3, 22.00, "To buy"), ("Wall plugs & screws", 1, 4.50, "To buy")], "Fix squeaky stairs": [("Wood screws", 1, 5.99, "To buy"), ("Talc / graphite", 1, 4.00, "To buy")],
      "Upcycle a chest of drawers": [("Sandpaper pack", 1, 7.99, "Bought"), ("Furniture paint", 1, 18.50, "Bought"), ("New handles", 6, 3.50, "Bought"), ("Wax finish", 1, 9.99, "Bought")]}
mt = wb.create_sheet("Materials"); title(mt, "Materials & shopping list", "Everything each project needs. Mark it Bought when you have it.")
header(mt, ["Project", "Item", "Qty", "Unit price", "Cost", "Shop", "Status", "Notes"], [22, 24, 6, 10, 10, 14, 9, 20])
wl = wb.create_sheet("Work log"); title(wl, "Work log", "Time spent and any other costs (tool hire, skip, tradesperson).")
header(wl, ["Date", "Project", "Hours", "What I did", "Other cost", "Cost type"], [11, 22, 7, 30, 10, 14])
r_m = 4; r_w = 4
for p, ro, s_, pr_, st_, fi, bu, oth in PJ:
    i = PJ.index((p, ro, s_, pr_, st_, fi, bu, oth)); r_ = 4 + i
    for c_, x in zip("ABCDEFG", [p, ro, s_, pr_, today + dt.timedelta(days=st_), today + dt.timedelta(days=fi), bu]): pj[f"{c_}{r_}"] = x
    for it, q_, up, stt in MT[p]:
        for c_, x in zip("ABCDFG", [p, it, q_, up, random.choice(["DIY store", "Online", "Hardware shop"]), stt]): mt[f"{c_}{r_m}"] = x
        r_m += 1
    if s_ != "Planned":
        days = sorted(random.sample(range(0, max(2, min(-st_, 40))), min(5, max(2, -st_ // 4))))
        for k, d_ in enumerate(days):
            wl[f"A{r_w}"] = today + dt.timedelta(days=st_ + d_); wl[f"B{r_w}"] = p; wl[f"C{r_w}"] = random.choice([1, 1.5, 2, 3, 4]); wl[f"D{r_w}"] = random.choice(["Prep and sanding", "Measuring and cutting", "First coat", "Assembly", "Clean up", "Finishing touches"])
            if k == 0 and oth: wl[f"E{r_w}"] = oth; wl[f"F{r_w}"] = "Tool hire"
            r_w += 1
for r_ in range(4, 504):
    for x in "ABCDFGH": mt[f"{x}{r_}"].fill = BLUE
    mt[f"D{r_}"].number_format = M; mt[f"E{r_}"].number_format = M; mt[f"E{r_}"] = f'=IF(B{r_}="","",N(C{r_})*N(D{r_}))'
    for x in "ABCDEF": wl[f"{x}{r_}"].fill = BLUE
    wl[f"A{r_}"].number_format = "dd mmm yyyy"; wl[f"E{r_}"].number_format = M
mt.conditional_formatting.add("G4:G503", CellIsRule(operator="equal", formula=['"To buy"'], fill=PatternFill("solid", fgColor="FFE066")))
MP = "Materials!$A$4:$A$503"; WP_ = "'Work log'!$B$4:$B$503"
for r_ in range(4, 54):
    for x in "ABCDEFGO": pj[f"{x}{r_}"].fill = BLUE
    for x in "EF": pj[f"{x}{r_}"].number_format = "dd mmm yyyy"
    pj[f"H{r_}"] = f'=IF(A{r_}="","",SUMIFS(Materials!$E$4:$E$503,{MP},A{r_},Materials!$G$4:$G$503,"Bought"))'
    pj[f"I{r_}"] = f'=IF(A{r_}="","",SUMIFS(\'Work log\'!$E$4:$E$503,{WP_},A{r_}))'
    pj[f"J{r_}"] = f'=IF(A{r_}="","",H{r_}+I{r_})'; pj[f"K{r_}"] = f'=IF(OR(A{r_}="",G{r_}=""),"",G{r_}-J{r_})'
    pj[f"L{r_}"] = f'=IF(OR(A{r_}="",N(G{r_})=0),"",J{r_}/G{r_})'; pj[f"L{r_}"].number_format = "0%"
    pj[f"M{r_}"] = f'=IF(A{r_}="","",SUMIFS(\'Work log\'!$C$4:$C$503,{WP_},A{r_}))'
    pj[f"N{r_}"] = f'=IF(A{r_}="","",COUNTIFS({MP},A{r_},Materials!$G$4:$G$503,"To buy"))'
    for x in "GHIJK": pj[f"{x}{r_}"].number_format = M
pj.conditional_formatting.add("K4:K53", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
pj.conditional_formatting.add("L4:L53", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="FF8787"))
pj.conditional_formatting.add("C4:C53", CellIsRule(operator="equal", formula=['"Done"'], fill=PatternFill("solid", fgColor="D3F9D8")))
dv(pj, '"Idea,Planned,In progress,On hold,Done"', "C4:C53"); dv(pj, '"High,Medium,Low"', "D4:D53"); dv(mt, "=Projects!$A$4:$A$53", "A4:A503"); dv(wl, "=Projects!$A$4:$A$53", "B4:B503"); dv(mt, '"To buy,Bought,Have already"', "G4:G503")
dv(wl, '"Tool hire,Skip / waste,Tradesperson,Delivery,Other"', "F4:F503")
db = wb.create_sheet("Dashboard", 0); title(db, "DIY Projects Dashboard", "Budgets, spending, time and what's left to buy.")
kpis(db, [("Projects", "=COUNTA(Projects!A4:A53)", "0"), ("In progress", '=COUNTIF(Projects!C4:C53,"In progress")', "0"), ("Done", '=COUNTIF(Projects!C4:C53,"Done")', "0"), ("Total budget", "=SUM(Projects!G4:G53)", M),
          ("Total spent", "=SUM(Projects!J4:J53)", M), ("Over budget projects", '=COUNTIF(Projects!K4:K53,"<0")', "0"), ("Hours spent", "=SUM(Projects!M4:M53)", "0.0"), ("Still to buy (items)", '=COUNTIF(Materials!G4:G503,"To buy")', "0"),
          ("Still to buy (cost)", '=SUMIFS(Materials!E4:E503,Materials!G4:G503,"To buy")', M), ("Overdue projects", '=COUNTIFS(Projects!F4:F53,"<"&TODAY(),Projects!C4:C53,"<>Done",Projects!A4:A53,"<>")', "0")], start=4, wa=26, wb_=16)
db.conditional_formatting.add("B9", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Project", "Budget", "Spent"], [26, 12, 12], row=16, freeze=False)
for i in range(8):
    r_ = 17 + i; s = 4 + i; db[f"A{r_}"] = f'=IF(Projects!A{s}="","",Projects!A{s})'; db[f"B{r_}"] = f"=N(Projects!G{s})"; db[f"C{r_}"] = f"=N(Projects!J{s})"
    for x in "BC": db[f"{x}{r_}"].number_format = M
bc = BarChart(); bc.title = "Budget vs spent"; bc.height = 7.5; bc.width = 16
bc.add_data(Reference(db, min_col=2, max_col=3, min_row=16, max_row=22), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=17, max_row=22)); db.add_chart(bc, "E4")
howto(wb, C, ["1. Projects: add each job with the room, status, priority, start and target finish dates and a budget.",
              "2. Materials: list everything each project needs with quantity, unit price and shop. Mark items Bought when you have them; To buy items make your shopping list.",
              "3. Work log: note the hours you spend and any other costs like tool hire, a skip or a tradesperson.",
              "4. Projects fills in materials bought, other costs, total spent, budget left (red if over), % of budget, hours and items still to buy.",
              "5. Dashboard: projects in progress and done, total budget and spending, projects over budget or overdue, hours spent, what's still to buy and a budget-vs-spent chart.",
              "6. Filter Materials by 'To buy' before a trip to the DIY store. The sample projects are made up; delete them to start."])
wb.save(OUT / "DIY-Home-Project-Tracker.xlsx")

# 5. Networking & contacts tracker
C = "364FC7"; title, header = kit(C); wb = Workbook(); ct = wb.active; ct.title = "Contacts"
title(ct, "Contacts", "People you want to stay in touch with. Set how often, and the next catch-up date works itself out.")
header(ct, ["Name", "Company", "Role", "How we met", "Group", "Email / LinkedIn", "Keep in touch every (days)", "Last contact", "Next catch-up", "Days until", "Status", "Times contacted", "Notes"], [18, 16, 16, 18, 12, 22, 10, 11, 11, 8, 11, 9, 24])
PP = [("Maya Chen", "Northwind Studio", "Design lead", "Conference 2025", "Industry", 60), ("Tom Fischer", "Brightline", "Hiring manager", "LinkedIn", "Recruiters", 30), ("Priya Nair", "Old team", "Former manager", "Previous job", "Mentors", 90),
      ("Jonas Weber", "Freelance", "Developer", "Meetup", "Industry", 45), ("Sara Okafor", "Kindred Health", "Product manager", "Friend of a friend", "Industry", 60), ("Leo Martin", "Talent Bridge", "Recruiter", "Email", "Recruiters", 30),
      ("Amira Haddad", "University", "Lecturer", "University", "Mentors", 120), ("Ben Carter", "Harbor Digital", "Founder", "Podcast", "Potential clients", 45), ("Ines Duarte", "Studio Nove", "Art director", "Portfolio review", "Potential clients", 60)]
it = wb.create_sheet("Interactions"); title(it, "Interactions", "Every coffee, call, email or message. The last contact date updates from here.")
header(it, ["Date", "Name", "Type", "What we talked about", "Follow-up to do", "Follow-up done?"], [11, 18, 12, 34, 26, 10])
r_i = 4; rows = []
for n, co, ro, how, g, ev in PP:
    for _ in range(random.randint(1, 4)):
        rows.append((today - dt.timedelta(days=random.randint(5, 200)), n))
rows.sort()
for d_, n in rows:
    it[f"A{r_i}"] = d_; it[f"B{r_i}"] = n; it[f"C{r_i}"] = random.choice(["Coffee", "Video call", "Email", "LinkedIn message", "Event", "Phone"]); it[f"D{r_i}"] = random.choice(["Catch-up on projects", "Industry news", "Job opening", "Portfolio feedback", "Introductions", "Advice on pricing"])
    if random.random() < 0.4: it[f"E{r_i}"] = random.choice(["Send portfolio link", "Introduce to a colleague", "Share article", "Send thank-you note"]); it[f"F{r_i}"] = random.choice(["Yes", "No"])
    r_i += 1
IA = "Interactions!$A$4:$A$1003"; IB = "Interactions!$B$4:$B$1003"
for i, (n, co, ro, how, g, ev) in enumerate(PP):
    r_ = 4 + i
    for c_, x in zip("ABCDEFG", [n, co, ro, how, g, n.lower().replace(" ", ".") + "@example.com", ev]): ct[f"{c_}{r_}"] = x
for r_ in range(4, 304):
    for x in "ABCDEFGM": ct[f"{x}{r_}"].fill = BLUE
    for x in "HI": ct[f"{x}{r_}"].number_format = "dd mmm yyyy"
    ct[f"H{r_}"] = f'=IF(A{r_}="","",IFERROR(1/(1/_xlfn.MAXIFS({IA},{IB},A{r_})),""))'
    ct[f"I{r_}"] = f'=IF(OR(A{r_}="",N(G{r_})=0),"",IF(H{r_}="",TODAY(),H{r_}+G{r_}))'
    ct[f"J{r_}"] = f'=IF(I{r_}="","",I{r_}-TODAY())'
    ct[f"K{r_}"] = f'=IF(J{r_}="","",IF(J{r_}<0,"Overdue",IF(J{r_}<=7,"This week","OK")))'
    ct[f"L{r_}"] = f'=IF(A{r_}="","",COUNTIF({IB},A{r_}))'
ct.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
ct.conditional_formatting.add("K4:K303", CellIsRule(operator="equal", formula=['"This week"'], fill=PatternFill("solid", fgColor="FFE066")))
GR = ["Industry", "Recruiters", "Mentors", "Potential clients", "Friends", "Other"]
dv(ct, '"' + ",".join(GR) + '"', "E4:E303"); dv(ct, '"14,30,45,60,90,120,180,365"', "G4:G303")
for r_ in range(4, 1004):
    for x in "ABCDEF": it[f"{x}{r_}"].fill = BLUE
    it[f"A{r_}"].number_format = "dd mmm yyyy"
dv(it, "=Contacts!$A$4:$A$303", "B4:B1003"); dv(it, '"Coffee,Video call,Phone,Email,LinkedIn message,Event,Lunch,Other"', "C4:C1003"); dv(it, '"Yes,No"', "F4:F1003")
it.conditional_formatting.add("F4:F1003", CellIsRule(operator="equal", formula=['"No"'], fill=PatternFill("solid", fgColor="FFE066")))
db = wb.create_sheet("Dashboard", 0); title(db, "Networking Dashboard", "Who to get back in touch with, and how active your network is.")
kpis(db, [("Contacts", "=COUNTA(Contacts!A4:A303)", "0"), ("Overdue catch-ups", '=COUNTIF(Contacts!K4:K303,"Overdue")', "0"), ("Due this week", '=COUNTIF(Contacts!K4:K303,"This week")', "0"),
          ("Most overdue", '=IFERROR(INDEX(Contacts!A4:A303,MATCH(MIN(Contacts!J4:J303),Contacts!J4:J303,0)),"")', "@"), ("Interactions in the last 30 days", f'=COUNTIFS({IA},">="&TODAY()-30,{IA},"<="&TODAY())', "0"),
          ("Interactions this year", f'=COUNTIFS({IA},">="&DATE(YEAR(TODAY()),1,1))', "0"), ("Open follow-ups", '=COUNTIF(Interactions!F4:F1003,"No")', "0"), ("Most contacted", '=IFERROR(INDEX(Contacts!A4:A303,MATCH(MAX(Contacts!L4:L303),Contacts!L4:L303,0)),"")', "@")], start=4, wa=30, wb_=18)
db.conditional_formatting.add("B5", CellIsRule(operator="greaterThan", formula=["0"], fill=PatternFill("solid", fgColor="FFC9C9")))
header(db, ["Group", "Contacts", "Overdue"], [30, 10, 10], row=14, freeze=False)
for i, g in enumerate(GR):
    r_ = 15 + i; db[f"A{r_}"] = g; db[f"B{r_}"] = f"=COUNTIF(Contacts!$E$4:$E$303,A{r_})"; db[f"C{r_}"] = f'=COUNTIFS(Contacts!$E$4:$E$303,A{r_},Contacts!$K$4:$K$303,"Overdue")'
for k, h in enumerate(["Month", "Interactions"]):
    x = db.cell(14, 5 + k, h); x.font = Font(bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor=C)
db.column_dimensions["E"].width = 10; db.column_dimensions["F"].width = 12
for j in range(6):
    r_ = 15 + j; db[f"E{r_}"] = f"=EDATE(DATE(YEAR(TODAY()),MONTH(TODAY()),1),{j - 5})"; db[f"E{r_}"].number_format = "mmm yy"
    db[f"F{r_}"] = f'=COUNTIFS({IA},">="&E{r_},{IA},"<"&EDATE(E{r_},1))'
bc = BarChart(); bc.title = "Interactions per month"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=6, min_row=14, max_row=20), titles_from_data=True); bc.set_categories(Reference(db, min_col=5, min_row=15, max_row=20)); db.add_chart(bc, "H4")
howto(wb, C, ["1. Contacts: add the people you want to keep in touch with: colleagues, mentors, recruiters, clients. Choose a group and how often you'd like to reach out (every 30, 60, 90 days...).",
              "2. Interactions: each time you meet, call, email or message someone, add a row with what you talked about and any follow-up you promised.",
              "3. Contacts fills in the last contact date, the next catch-up, days until it's due and a status: Overdue (red), This week (yellow) or OK. Times contacted counts up.",
              "4. Dashboard: overdue and upcoming catch-ups, the most overdue person, interactions in the last 30 days and this year, open follow-ups, your most contacted person, a table by group and a monthly chart.",
              "5. Sort Contacts by 'Days until' each Monday and send a few messages. Great for job hunting, freelancers and anyone growing a career.",
              "6. The sample people and companies are made up; delete them to start."])
wb.save(OUT / "Networking-Contacts-Tracker.xlsx")
