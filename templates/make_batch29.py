"""Round 34 spreadsheet products into products/. Run: python3 make_batch29.py (reuses helpers from make_batch2.py)"""
import pathlib, random
_src = (pathlib.Path(__file__).parent / "make_batch2.py").read_text()
exec(_src[:_src.index("# 1. Small business bookkeeping")])
from openpyxl.chart import PieChart
from openpyxl.formatting.rule import ColorScaleRule
today = dt.date.today(); y = today.year
random.seed(34)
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

# 1. Baker's percentage & recipe scaler
C = "B35A00"; title, header = kit(C); wb = Workbook(); rc = wb.active; rc.title = "Formula"
title(rc, "Dough formula", "Enter baker's percentages (flour = 100%) and how much dough you want. Weights and cost work themselves out.")
inputs(rc, [("Dough pieces", 6, "0"), ("Weight per piece (g)", 450, "0"), ("Extra for loss (%)", 0.03, "0%"), ("Total dough (g)", "=B4*B5*(1+B6)", "#,##0"),
            ("Total flour (g)", '=IFERROR(B7/SUM(B12:B31),0)', "#,##0")], start=4)
rc["B7"].fill = SOFT; rc["B8"].fill = SOFT; rc.column_dimensions["A"].width = 24
header(rc, ["Ingredient", "Baker's %", "Type", "Weight (g)", "Cost per kg", "Cost", "Share of dough"], [24, 11, 11, 12, 11, 10, 12], row=11, freeze=False)
ings = [("Strong white flour", 0.8, "Flour", 1.1), ("Wholemeal flour", 0.2, "Flour", 1.4), ("Water", 0.7, "Liquid", 0), ("Salt", 0.02, "Salt", 0.9), ("Fresh yeast", 0.015, "Leaven", 6.0), ("Olive oil", 0.03, "Fat", 8.0)]
for i, (n, p_, t, c_) in enumerate(ings):
    rc[f"A{12 + i}"], rc[f"B{12 + i}"], rc[f"C{12 + i}"], rc[f"E{12 + i}"] = n, p_, t, c_
for rr in range(12, 32):
    rc[f"B{rr}"].number_format = "0.0%"; rc[f"B{rr}"].fill = BLUE; rc[f"E{rr}"].fill = BLUE; rc[f"E{rr}"].number_format = M
    rc[f"D{rr}"] = f'=IF(A{rr}="","",N(B{rr})*$B$8)'; rc[f"D{rr}"].number_format = "#,##0.0"
    rc[f"F{rr}"] = f'=IF(A{rr}="","",N(D{rr})/1000*N(E{rr}))'; rc[f"F{rr}"].number_format = M
    rc[f"G{rr}"] = f'=IF(OR(A{rr}="",$B$7=0),"",N(D{rr})/$B$7)'; rc[f"G{rr}"].number_format = "0.0%"
rc["A32"] = "Total"; rc["A32"].font = Font(bold=True); rc["B32"] = "=SUM(B12:B31)"; rc["B32"].number_format = "0.0%"; rc["D32"] = "=SUM(D12:D31)"; rc["D32"].number_format = "#,##0"; rc["F32"] = "=SUM(F12:F31)"; rc["F32"].number_format = M
dv(rc, '"Flour,Liquid,Salt,Leaven,Fat,Sugar,Egg,Dairy,Inclusion,Other"', "C12:C31")
cv = wb.create_sheet("Convert"); title(cv, "Convert a recipe", "Got a recipe in grams? Enter it here to see the baker's percentages, then scale it up or down.")
inputs(cv, [("Scale by (×)", 1.5, "0.00"), ("…or new flour weight (g)", None, "#,##0"), ("Flour in recipe (g)", '=SUMIFS(C10:C29,B10:B29,"Flour")', "#,##0"), ("Scale factor used", '=IF(N(B5)>0,IFERROR(B5/B6,0),N(B4))', "0.000")], start=4)
cv["B5"].fill = BLUE; cv["B6"].fill = SOFT; cv["B7"].fill = SOFT; cv.column_dimensions["A"].width = 26
header(cv, ["Ingredient", "Type", "Grams", "Baker's %", "Scaled grams"], [26, 11, 10, 11, 13], row=9, freeze=False)
for i, (n, t, g) in enumerate([("Bread flour", "Flour", 500), ("Water", "Liquid", 350), ("Sourdough starter", "Leaven", 100), ("Salt", "Salt", 10), ("Honey", "Sugar", 15)]):
    cv[f"A{10 + i}"], cv[f"B{10 + i}"], cv[f"C{10 + i}"] = n, t, g
for rr in range(10, 30):
    cv[f"C{rr}"].fill = BLUE
    cv[f"D{rr}"] = f'=IF(A{rr}="","",IFERROR(N(C{rr})/$B$6,0))'; cv[f"D{rr}"].number_format = "0.0%"
    cv[f"E{rr}"] = f'=IF(A{rr}="","",N(C{rr})*$B$7)'; cv[f"E{rr}"].number_format = "#,##0.0"
cv["A30"] = "Total"; cv["A30"].font = Font(bold=True); cv["C30"] = "=SUM(C10:C29)"; cv["E30"] = "=SUM(E10:E29)"; cv["E30"].number_format = "#,##0"
dv(cv, '"Flour,Liquid,Salt,Leaven,Fat,Sugar,Egg,Dairy,Inclusion,Other"', "B10:B29")
cv["G9"] = "Hydration (water ÷ flour)"; cv["G10"] = '=IFERROR(SUMIFS(C10:C29,B10:B29,"Liquid")/B6,0)'; cv["G10"].number_format = "0.0%"; cv["G9"].font = Font(bold=True); cv.column_dimensions["G"].width = 26
rf = wb.create_sheet("Reference"); title(rf, "Typical baker's percentages", "Starting points only. Flours absorb water differently, so adjust hydration to the feel of the dough.")
header(rf, ["Bake", "Water", "Salt", "Yeast / starter", "Fat", "Sugar", "Notes"], [26, 9, 9, 15, 8, 8, 52], row=3, freeze=False)
for i, r_ in enumerate([("Sandwich loaf", "62%", "2%", "1.5% instant", "4%", "4%", "Soft crumb; milk can replace some water"), ("Baguette", "68%", "2%", "1% fresh", "0%", "0%", "Lean dough, long cold rise for flavour"),
                         ("Neapolitan-style pizza", "62%", "2.8%", "0.2% fresh", "0%", "0%", "Long proof; 250 g balls"), ("Pan pizza", "70%", "2%", "1% instant", "3%", "1%", "Oil in the pan for a crisp base"),
                         ("Country sourdough", "75%", "2%", "20% starter", "0%", "0%", "Starter at 100% hydration"), ("Focaccia", "80%", "2.5%", "1% instant", "5%", "0%", "Very wet; stretch and fold"),
                         ("Brioche", "20% + eggs 50%", "2%", "3% fresh", "50% butter", "12%", "Rich dough, chill before shaping"), ("Bagels", "57%", "2%", "1% instant", "0%", "3% malt", "Stiff dough; boil before baking"),
                         ("Ciabatta", "78%", "2%", "0.5% instant", "1%", "0%", "Use a poolish for extra open crumb"), ("Wholemeal loaf", "75%", "2%", "1.5% instant", "2%", "2%", "Wholemeal flour drinks more water")]):
    for j, v in enumerate(r_): rf.cell(4 + i, 1 + j, v)
db = wb.create_sheet("Dashboard", 0); title(db, "Batch Summary", "From the Formula sheet. Change the percentages or piece size there.")
kpis(db, [("Total dough (g)", "=Formula!B7", "#,##0"), ("Total flour (g)", "=Formula!B8", "#,##0"), ("Hydration", '=SUMIFS(Formula!B12:B31,Formula!C12:C31,"Liquid")', "0.0%"),
          ("Salt % of flour", '=SUMIFS(Formula!B12:B31,Formula!C12:C31,"Salt")', "0.0%"), ("Flour adds up to", '=SUMIFS(Formula!B12:B31,Formula!C12:C31,"Flour")', "0%"),
          ("Check", '=IF(ABS(B8-1)<0.0001,"OK","Flour types should total 100%")', "@"), ("Batch cost", "=Formula!F32", M), ("Cost per piece", "=IFERROR(B10/Formula!B4,0)", M), ("Pieces", "=Formula!B4", "0")], start=4, wa=24)
db["D3"] = "Ingredient"; db["E3"] = "Weight (g)"
for k in range(10):
    rr = 4 + k; db[f"D{rr}"] = f'=IF(Formula!A{12 + k}="","",Formula!A{12 + k})'; db[f"E{rr}"] = f'=IF(D{rr}="","",Formula!D{12 + k})'; db[f"E{rr}"].number_format = "#,##0"
db["D3"].font = db["E3"].font = Font(bold=True); db.column_dimensions["D"].width = 22; db.column_dimensions["E"].width = 11
db["A15"] = "Hydration counts ingredients marked Liquid. Starters and milk also add water, so the true hydration is a little higher."; db["A15"].font = Font(italic=True, color="777777")
bc = BarChart(); bc.type = "bar"; bc.title = "Ingredient weights (g)"; bc.height = 7.5; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=5, min_row=3, max_row=9), titles_from_data=True); bc.set_categories(Reference(db, min_col=4, min_row=4, max_row=9)); db.add_chart(bc, "G3")
howto(wb, C, ["1. Formula: list each ingredient with its baker's percentage (each ingredient's weight as a % of the total flour) and its type. All the flours together should come to 100%.",
              "2. Enter how many pieces you want, the weight of each and a little extra for loss in the bowl. The sheet works out the total flour and then every weight, plus the cost if you enter prices per kg.",
              "3. Convert: type in any recipe in grams to see its baker's percentages and hydration, then scale it by a multiplier or to a new flour weight.",
              "4. Reference: typical percentages for loaves, pizza, focaccia, brioche, bagels and more as starting points.",
              "5. Dashboard: total dough, flour, hydration, salt, cost per batch and per piece, a check that flour adds up to 100% and a chart. The sample is a 6-loaf batch; overwrite it with your own."])
wb.save(OUT / "Bakers-Percentage-Calculator.xlsx")

# 2. Customer review & feedback tracker
C = "1864AB"; title, header = kit(C); wb = Workbook(); rv = wb.active; rv.title = "Reviews"
title(rv, "Reviews & feedback", "One row per review, survey answer or complaint. Blue cells are yours; grey cells fill in.")
header(rv, ["Date", "Customer", "Source", "Rating (1-5)", "Recommend (0-10)", "Topic", "Comment", "Sentiment", "NPS group", "Responded?", "Response date", "Days to respond", "Follow-up action", "Status", "Month"],
       [11, 16, 12, 9, 10, 12, 40, 10, 10, 10, 11, 10, 28, 9, 7])
SRC = ["Google", "Facebook", "Etsy", "Email", "In person", "Survey", "Website", "Other"]; TOP = ["Service", "Quality", "Price", "Delivery", "Staff", "Cleanliness", "Website", "Other"]
POS = ["Lovely service, will be back.", "Great quality and fast delivery.", "Staff were so friendly.", "Exactly as described, really happy.", "Best in town!", "Quick reply and helpful.", "Spotless and well organised."]
NEU = ["Good but a bit pricey.", "Fine, nothing special.", "Took a while to arrive.", "Nice product, packaging could be better."]
NEG = ["Order arrived damaged.", "Waited 40 minutes.", "Didn't match the photos.", "No reply to my email.", "Too expensive for what it is."]
names = ["Sam", "Priya", "Tom", "Lucia", "Ben", "Aisha", "Marco", "Hannah", "Jo", "Ravi", "Ella", "Omar", "Nina", "Kai", "Rosa"]
rows = []
for k in range(46):
    d = dt.date(y, 1, 3) + dt.timedelta(days=int(k * 7.4) + random.randint(0, 3))
    if d > today: d = today - dt.timedelta(days=random.randint(1, 20))
    rt = random.choices([5, 4, 3, 2, 1], [46, 26, 12, 9, 7])[0]
    rec = min(10, max(0, rt * 2 + random.randint(-1, 1)))
    cm = random.choice(POS if rt >= 4 else NEU if rt == 3 else NEG)
    resp = random.random() < (0.9 if rt <= 2 else 0.6)
    rows.append((d, random.choice(names) + " " + random.choice("ABCDGHKLMPRSTW") + ".", random.choices(SRC, [40, 15, 12, 8, 10, 8, 5, 2])[0], rt, rec if random.random() < 0.7 else None,
                 random.choice(TOP), cm, "Yes" if resp else "No", d + dt.timedelta(days=random.randint(0, 4)) if resp else None, "Refund sent" if rt <= 2 and resp else "", "Done" if (resp or rt >= 3) else "Open"))
rows.sort()
for i, r_ in enumerate(rows):
    rr = 4 + i
    for col, v in zip("ABCDEFGJKMN", r_):
        if v is not None and v != "": rv[f"{col}{rr}"] = v
for rr in range(4, 404):
    rv[f"A{rr}"].number_format = "dd mmm yyyy"; rv[f"K{rr}"].number_format = "dd mmm yyyy"
    rv[f"H{rr}"] = f'=IF(D{rr}="","",IF(D{rr}>=4,"Positive",IF(D{rr}=3,"Neutral","Negative")))'
    rv[f"I{rr}"] = f'=IF(E{rr}="","",IF(E{rr}>=9,"Promoter",IF(E{rr}>=7,"Passive","Detractor")))'
    rv[f"L{rr}"] = f'=IF(OR(A{rr}="",K{rr}=""),"",K{rr}-A{rr})'
    rv[f"O{rr}"] = f'=IF(A{rr}="","",MONTH(A{rr}))'
dv(rv, '"' + ",".join(SRC) + '"', "C4:C403"); dv(rv, '"1,2,3,4,5"', "D4:D403"); dv(rv, '"' + ",".join(TOP) + '"', "F4:F403"); dv(rv, '"Yes,No"', "J4:J403"); dv(rv, '"Open,Done"', "N4:N403")
rv.conditional_formatting.add("H4:H403", FormulaRule(formula=['H4="Negative"'], fill=PatternFill("solid", fgColor="FFE3E3")))
rv.conditional_formatting.add("H4:H403", FormulaRule(formula=['H4="Positive"'], fill=PatternFill("solid", fgColor="D3F9D8")))
R = "Reviews!"; db = wb.create_sheet("Dashboard", 0); title(db, "Feedback Dashboard", "All reviews in the list. Change the year in B3 for the monthly table.")
year_cell(db)
kpis(db, [("Reviews", f'=COUNT({R}A4:A403)', "0"), ("Average rating", f'=IFERROR(AVERAGE({R}D4:D403),0)', "0.00"), ("5-star share", f'=IFERROR(COUNTIF({R}D4:D403,5)/COUNT({R}D4:D403),0)', "0%"),
          ("Negative share", f'=IFERROR(COUNTIF({R}H4:H403,"Negative")/COUNT({R}D4:D403),0)', "0%"),
          ("Net Promoter Score", f'=IFERROR(ROUND((COUNTIF({R}I4:I403,"Promoter")-COUNTIF({R}I4:I403,"Detractor"))/COUNT({R}E4:E403)*100,0),0)', "0"),
          ("Negative reviews not answered", f'=COUNTIFS({R}H4:H403,"Negative",{R}J4:J403,"<>Yes")', "0"), ("Open follow-ups", f'=COUNTIF({R}N4:N403,"Open")', "0"),
          ("Average days to respond", f'=IFERROR(AVERAGE({R}L4:L403),0)', "0.0"), ("Response rate", f'=IFERROR(COUNTIF({R}J4:J403,"Yes")/COUNT({R}A4:A403),0)', "0%")], start=4, wa=30)
db["D3"], db["E3"], db["F3"], db["G3"] = "Source", "Reviews", "Avg rating", "Negative"
for k, s_ in enumerate(SRC):
    rr = 4 + k; db[f"D{rr}"] = s_; db[f"E{rr}"] = f'=COUNTIF({R}$C$4:$C$403,D{rr})'
    db[f"F{rr}"] = f'=IFERROR(AVERAGEIFS({R}$D$4:$D$403,{R}$C$4:$C$403,D{rr}),"")'; db[f"F{rr}"].number_format = "0.00"
    db[f"G{rr}"] = f'=COUNTIFS({R}$C$4:$C$403,D{rr},{R}$H$4:$H$403,"Negative")'
db["I3"], db["J3"], db["K3"], db["L3"] = "Topic", "Mentions", "Avg rating", "Negative"
for k, s_ in enumerate(TOP):
    rr = 4 + k; db[f"I{rr}"] = s_; db[f"J{rr}"] = f'=COUNTIF({R}$F$4:$F$403,I{rr})'
    db[f"K{rr}"] = f'=IFERROR(AVERAGEIFS({R}$D$4:$D$403,{R}$F$4:$F$403,I{rr}),"")'; db[f"K{rr}"].number_format = "0.00"
    db[f"L{rr}"] = f'=COUNTIFS({R}$F$4:$F$403,I{rr},{R}$H$4:$H$403,"Negative")'
for c in "DEFGIJKL": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 11
db.column_dimensions["D"].width = 12; db.column_dimensions["I"].width = 12
months_table(db, 15, [("Reviews", "0", f'COUNTIFS({R}$A$4:$A$403,">="&{{m1}},{R}$A$4:$A$403,"<"&{{m2}})'), ("Avg rating", "0.00", f'IFERROR(AVERAGEIFS({R}$D$4:$D$403,{R}$A$4:$A$403,">="&{{m1}},{R}$A$4:$A$403,"<"&{{m2}}),"")'),
                      ("Negative", "0", f'COUNTIFS({R}$A$4:$A$403,">="&{{m1}},{R}$A$4:$A$403,"<"&{{m2}},{R}$H$4:$H$403,"Negative")')])
db.column_dimensions["A"].width = 30
bc = BarChart(); bc.title = "Reviews per month"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=15, max_row=27), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=16, max_row=27)); db.add_chart(bc, "F14")
howto(wb, C, ["1. Reviews: add each review, survey answer or complaint with the date, source, star rating and topic. The 0-10 'how likely to recommend' score is optional and feeds the Net Promoter Score.",
              "2. Sentiment fills in from the stars (4-5 positive, 3 neutral, 1-2 negative). Mark whether you replied and when, and note any follow-up such as a refund or a call.",
              "3. Dashboard: average rating, 5-star and negative share, NPS (promoters minus detractors), unanswered negative reviews, response time and rate, plus breakdowns by source and topic and a monthly table.",
              "4. Tip: reply to every negative review within two days, and look at the topic table every month to see what to fix first.",
              "5. The sample is a small shop's year of reviews; overwrite it with your own."])
wb.save(OUT / "Customer-Review-Tracker.xlsx")

# 3. Snag list / punch list tracker
C = "D9480F"; title, header = kit(C); wb = Workbook(); sn = wb.active; sn.title = "Snags"
title(sn, "Snag list", "One row per defect. Pick the location and trade, set a target date and update the status as it gets fixed.")
header(sn, ["No.", "Date found", "Location", "Trade", "Description", "Priority", "Assigned to", "Target date", "Status", "Date fixed", "Days open", "Overdue?", "Photo ref", "Cost to fix", "Notes"],
       [5, 11, 15, 14, 38, 9, 16, 11, 11, 11, 9, 9, 10, 10, 26])
LOC = ["Kitchen", "Living room", "Hallway", "Bedroom 1", "Bedroom 2", "Bedroom 3", "Bathroom", "En suite", "Utility", "Garage", "Garden", "Exterior", "Loft", "Stairs & landing"]
TRD = ["Plumbing", "Electrical", "Joinery", "Decorating", "Plastering", "Flooring", "Tiling", "Windows & doors", "Roofing", "Landscaping", "Heating", "Other"]
snags = [("Kitchen", "Joinery", "Wall unit door misaligned, rubs on next door", "Medium"), ("Kitchen", "Tiling", "Cracked tile behind hob", "Medium"), ("Kitchen", "Plumbing", "Slow drip from mixer tap", "High"),
         ("Living room", "Decorating", "Paint splashes on skirting by window", "Low"), ("Living room", "Electrical", "Double socket loose on wall", "High"), ("Hallway", "Plastering", "Hairline crack above front door", "Low"),
         ("Hallway", "Windows & doors", "Front door hard to lock", "High"), ("Bedroom 1", "Joinery", "Wardrobe door catches carpet", "Medium"), ("Bedroom 1", "Decorating", "Patchy paint finish on ceiling", "Low"),
         ("Bedroom 2", "Windows & doors", "Window handle stiff", "Medium"), ("Bathroom", "Plumbing", "Toilet cistern keeps running", "High"), ("Bathroom", "Tiling", "Grout missing at bath edge", "Medium"),
         ("Bathroom", "Other", "Extractor fan very noisy", "Medium"), ("En suite", "Plumbing", "Shower tray silicone gap", "High"), ("Stairs & landing", "Joinery", "Creaking third step", "Low"),
         ("Garage", "Electrical", "Light switch does nothing", "Medium"), ("Garden", "Landscaping", "Turf dying along fence", "Low"), ("Exterior", "Roofing", "Missing ridge tile mortar", "High"),
         ("Exterior", "Other", "Gutter leaks at corner", "Medium"), ("Loft", "Heating", "Insulation not laid over hatch", "Low"), ("Utility", "Flooring", "Vinyl lifting by door", "Medium"),
         ("Bedroom 3", "Plastering", "Nail pops in wall", "Low"), ("Living room", "Flooring", "Laminate gap at threshold", "Medium"), ("Kitchen", "Electrical", "Under-cupboard light flickers", "Low"),
         ("Hallway", "Heating", "Radiator cold at top", "Medium"), ("Bedroom 2", "Decorating", "Scuffs on door frame", "Low"), ("Exterior", "Windows & doors", "Patio door seal loose", "Medium"), ("Bathroom", "Decorating", "Mould spot above shower", "Medium")]
who = {"Plumbing": "Site plumber", "Electrical": "Spark Electrical", "Joinery": "Builder (joiner)", "Decorating": "Builder (decorator)", "Plastering": "Builder (plasterer)", "Tiling": "Builder (tiler)",
       "Windows & doors": "Window fitter", "Roofing": "Roofer", "Landscaping": "Builder", "Heating": "Site plumber", "Flooring": "Flooring team", "Other": "Site manager"}
start = today - dt.timedelta(days=60)
for i, (lc, tr, ds, pr_) in enumerate(snags):
    rr = 4 + i; found = start + dt.timedelta(days=(i // 10) * 14 + random.randint(0, 3)); tgt = found + dt.timedelta(days={"High": 7, "Medium": 21, "Low": 42}[pr_])
    st = random.choices(["Signed off", "Fixed", "In progress", "Open", "Disputed"], [30, 20, 15, 30, 5])[0]
    if found > today - dt.timedelta(days=10): st = random.choice(["Open", "In progress"])
    sn[f"B{rr}"], sn[f"C{rr}"], sn[f"D{rr}"], sn[f"E{rr}"], sn[f"F{rr}"], sn[f"G{rr}"], sn[f"H{rr}"], sn[f"I{rr}"] = found, lc, tr, ds, pr_, who[tr], tgt, st
    if st in ("Fixed", "Signed off"): sn[f"J{rr}"] = min(today, found + dt.timedelta(days=random.randint(3, 25)))
    sn[f"M{rr}"] = f"IMG_{2040 + i}"
    if st == "Disputed": sn[f"O{rr}"] = "Builder says within tolerance"
for rr in range(4, 304):
    for x in "BHJ": sn[f"{x}{rr}"].number_format = "dd mmm yyyy"
    sn[f"A{rr}"] = f'=IF(E{rr}="","",ROW()-3)'
    sn[f"K{rr}"] = f'=IF(B{rr}="","",IF(J{rr}<>"",J{rr},TODAY())-B{rr})'
    sn[f"L{rr}"] = f'=IF(OR(E{rr}="",H{rr}="",J{rr}<>"",I{rr}="Fixed",I{rr}="Signed off"),"",IF(H{rr}<TODAY(),"Overdue",""))'
    sn[f"N{rr}"].number_format = M
dv(sn, "=Lists!$A$4:$A$33", "C4:C303"); dv(sn, "=Lists!$B$4:$B$23", "D4:D303"); dv(sn, '"High,Medium,Low"', "F4:F303"); dv(sn, '"Open,In progress,Fixed,Signed off,Disputed"', "I4:I303")
sn.conditional_formatting.add("L4:L303", FormulaRule(formula=['L4="Overdue"'], fill=PatternFill("solid", fgColor="FFC9C9")))
sn.conditional_formatting.add("A4:O303", FormulaRule(formula=['$I4="Signed off"'], font=Font(color="999999")))
ls = wb.create_sheet("Lists"); title(ls, "Lists & contacts", "Edit the locations and trades used in the dropdowns, and keep your contacts here.")
header(ls, ["Locations", "Trades", "", "Trade / role", "Company", "Contact name", "Phone", "Email"], [18, 16, 3, 18, 20, 18, 14, 24], row=3, freeze=False)
for i, x in enumerate(LOC): ls[f"A{4 + i}"] = x
for i, x in enumerate(TRD): ls[f"B{4 + i}"] = x
for i, (a, b) in enumerate([("Site manager", "Your builder"), ("Customer care", "Your builder"), ("Window fitter", ""), ("Electrician", ""), ("Plumber", ""), ("Warranty provider", "")]): ls[f"D{4 + i}"], ls[f"E{4 + i}"] = a, b
S = "Snags!"; db = wb.create_sheet("Dashboard", 0); title(db, "Snag Dashboard", "Where things stand. Fixed and signed-off snags count as closed.")
kpis(db, [("Snags logged", f'=COUNTA({S}E4:E303)', "0"), ("Still open", f'=COUNTIF({S}I4:I303,"Open")+COUNTIF({S}I4:I303,"In progress")+COUNTIF({S}I4:I303,"Disputed")', "0"),
          ("Fixed, awaiting sign-off", f'=COUNTIF({S}I4:I303,"Fixed")', "0"), ("Signed off", f'=COUNTIF({S}I4:I303,"Signed off")', "0"), ("Overdue", f'=COUNTIF({S}L4:L303,"Overdue")', "0"),
          ("High priority still open", f'=COUNTIFS({S}F4:F303,"High",{S}I4:I303,"Open")+COUNTIFS({S}F4:F303,"High",{S}I4:I303,"In progress")', "0"),
          ("Disputed", f'=COUNTIF({S}I4:I303,"Disputed")', "0"), ("Average days to fix", f'=IFERROR(AVERAGEIFS({S}K4:K303,{S}J4:J303,"<>"),0)', "0.0"),
          ("Percent closed", "=IFERROR((B6+B7)/B4,0)", "0%"), ("Cost to fix (charged)", f'=SUM({S}N4:N303)', M)], start=4, wa=28)
db["D3"], db["E3"], db["F3"], db["G3"] = "Trade", "Total", "Open", "Overdue"
for k in range(12):
    rr = 4 + k; db[f"D{rr}"] = f'=IF(Lists!B{4 + k}="","",Lists!B{4 + k})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",COUNTIF({S}$D$4:$D$303,D{rr}))'
    db[f"F{rr}"] = f'=IF(D{rr}="","",COUNTIFS({S}$D$4:$D$303,D{rr},{S}$I$4:$I$303,"Open")+COUNTIFS({S}$D$4:$D$303,D{rr},{S}$I$4:$I$303,"In progress")+COUNTIFS({S}$D$4:$D$303,D{rr},{S}$I$4:$I$303,"Disputed"))'
    db[f"G{rr}"] = f'=IF(D{rr}="","",COUNTIFS({S}$D$4:$D$303,D{rr},{S}$L$4:$L$303,"Overdue"))'
db["I3"], db["J3"], db["K3"] = "Location", "Total", "Open"
for k in range(14):
    rr = 4 + k; db[f"I{rr}"] = f'=IF(Lists!A{4 + k}="","",Lists!A{4 + k})'
    db[f"J{rr}"] = f'=IF(I{rr}="","",COUNTIF({S}$C$4:$C$303,I{rr}))'
    db[f"K{rr}"] = f'=IF(I{rr}="","",COUNTIFS({S}$C$4:$C$303,I{rr},{S}$I$4:$I$303,"Open")+COUNTIFS({S}$C$4:$C$303,I{rr},{S}$I$4:$I$303,"In progress")+COUNTIFS({S}$C$4:$C$303,I{rr},{S}$I$4:$I$303,"Disputed"))'
for c in "DEFGIJK": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 9
db.column_dimensions["D"].width = 16; db.column_dimensions["I"].width = 16
db["A16"], db["B16"] = "Status", "Snags"; db["A16"].font = db["B16"].font = Font(bold=True)
for k, s_ in enumerate(["Open", "In progress", "Fixed", "Signed off", "Disputed"]): db[f"A{17 + k}"] = s_; db[f"B{17 + k}"] = f'=COUNTIF({S}$I$4:$I$303,A{17 + k})'
pc = PieChart(); pc.title = "Snags by status"; pc.height = 7; pc.width = 11
pc.add_data(Reference(db, min_col=2, min_row=16, max_row=21), titles_from_data=True); pc.set_categories(Reference(db, min_col=1, min_row=17, max_row=21)); db.add_chart(pc, "A24")
howto(wb, C, ["1. Snags: log every defect with where it is, the trade responsible, a clear description, priority and who it's assigned to. Add a photo reference so you can match it to your pictures.",
              "2. Set a target date (for example 7 days for high priority). Update the status as it moves from Open to In progress, Fixed and Signed off, and enter the date fixed. Days open and Overdue fill in.",
              "3. Lists: edit the locations and trades in the dropdowns, and keep your builder's and trades' contact details in one place.",
              "4. Dashboard: open, fixed, signed-off and overdue snags, high priority still open, average days to fix, and breakdowns by trade, location and status.",
              "5. Works for new-build homes, renovations, rental move-outs and commercial fit-outs. The sample is a new-build home; overwrite it with your own."])
wb.save(OUT / "Snag-List-Tracker.xlsx")

# 4. Fixed asset register & depreciation
C = "364FC7"; title, header = kit(C); wb = Workbook(); st_ = wb.active; st_.title = "Settings"
title(st_, "Settings", "Set your financial year end. Everything else works from it.")
inputs(st_, [("Financial year end", dt.date(y, 12, 31), "dd mmm yyyy"), ("Financial year start", "=EDATE(B4,-12)+1", "dd mmm yyyy"), ("Currency note", "Amounts in your own currency", None)], start=4)
st_["B5"].fill = SOFT; st_.column_dimensions["A"].width = 26; st_.column_dimensions["B"].width = 16
header(st_, ["Category", "Typical life (years)", "Typical method"], [26, 16, 20], row=9, freeze=False)
CAT = [("Computer equipment", 3, "Straight line"), ("Office furniture", 7, "Straight line"), ("Vehicles", 5, "Reducing balance"), ("Machinery", 8, "Reducing balance"), ("Tools & equipment", 5, "Straight line"),
       ("Software", 3, "Straight line"), ("Fixtures & fittings", 10, "Straight line"), ("Building improvements", 15, "Straight line")]
for i, r_ in enumerate(CAT):
    for j, v in enumerate(r_): st_.cell(10 + i, 1 + j, v)
st_["A20"] = "Typical lives are a guide only. Check the rules where you are: tax allowances often work differently from accounting depreciation."; st_["A20"].font = Font(italic=True, color="777777")
a = wb.create_sheet("Assets"); title(a, "Asset register", "One row per asset. Depreciation is worked out day by day from the purchase date up to the year end (or the disposal date).")
header(a, ["Asset", "Category", "Purchase date", "Cost", "Residual value", "Life (years)", "Method", "Rate % (reducing)", "Rate used", "Disposal date", "Disposal proceeds",
           "Acc. dep. at year start", "Depreciation this year", "Acc. dep. at year end", "Book value at year end", "Gain / (loss) on disposal", "Status", "Serial / location"],
       [24, 18, 11, 11, 10, 8, 15, 10, 9, 11, 10, 12, 12, 12, 12, 12, 15, 18])
assets = [("Laptop (design)", "Computer equipment", dt.date(y - 2, 3, 14), 1650, 100, 3, "Straight line", None, None, None), ("Laptop (admin)", "Computer equipment", dt.date(y, 2, 2), 980, 50, 3, "Straight line", None, None, None),
          ("Desk set x4", "Office furniture", dt.date(y - 3, 6, 1), 2400, 0, 7, "Straight line", None, None, None), ("Delivery van", "Vehicles", dt.date(y - 2, 9, 20), 24500, 4000, 5, "Reducing balance", 0.25, None, None),
          ("Espresso machine", "Machinery", dt.date(y - 1, 4, 10), 6800, 500, 8, "Reducing balance", None, None, None), ("Printer", "Computer equipment", dt.date(y - 4, 1, 15), 420, 0, 3, "Straight line", None, dt.date(y, 5, 31), 60),
          ("Accounting software", "Software", dt.date(y - 1, 1, 5), 900, 0, 3, "Straight line", None, None, None), ("Shop fit-out", "Fixtures & fittings", dt.date(y - 2, 11, 1), 15200, 0, 10, "Straight line", None, None, None),
          ("Power tools kit", "Tools & equipment", dt.date(y, 7, 18), 1340, 100, 5, "Straight line", None, None, None)]
for i, r_ in enumerate(assets):
    rr = 4 + i
    for col, v in zip("ABCDEFGHJK", r_):
        if v is not None: a[f"{col}{rr}"] = v
YE, YS = "Settings!$B$4", "Settings!$B$5"
def dep(r, d, s=""):
    yrs = f"MAX(0,({d}-{s}$C{r}+1)/365.25)"
    return f'IF({s}$G{r}="Reducing balance",{s}$D{r}-MAX({s}$E{r},{s}$D{r}*(1-{s}$I{r})^{yrs}),MIN({s}$D{r}-{s}$E{r},({s}$D{r}-{s}$E{r})/{s}$F{r}*{yrs}))'
for rr in range(4, 204):
    for x in "CJ": a[f"{x}{rr}"].number_format = "dd mmm yyyy"
    for x in "DEKLMNOP": a[f"{x}{rr}"].number_format = M
    for x in "ABCDEFGHJKR": a[f"{x}{rr}"].fill = BLUE
    a[f"H{rr}"].number_format = "0%"; a[f"I{rr}"].number_format = "0.0%"
    a[f"I{rr}"] = f'=IF(OR(A{rr}="",G{rr}<>"Reducing balance"),"",IF(N(H{rr})>0,H{rr},IFERROR(MIN(1,2/F{rr}),0)))'
    a[f"L{rr}"] = f'=IF(OR(A{rr}="",C{rr}="",N(F{rr})=0),"",{dep(rr, f"IF($J{rr}=\"\",{YS}-1,MIN({YS}-1,$J{rr}))")})'
    a[f"N{rr}"] = f'=IF(OR(A{rr}="",C{rr}="",N(F{rr})=0),"",{dep(rr, f"IF($J{rr}=\"\",{YE},MIN({YE},$J{rr}))")})'
    a[f"M{rr}"] = f'=IF(L{rr}="","",N{rr}-L{rr})'
    a[f"O{rr}"] = f'=IF(L{rr}="","",IF(C{rr}>{YE},0,IF(AND(J{rr}<>"",J{rr}<={YE}),0,D{rr}-N{rr})))'
    a[f"P{rr}"] = f'=IF(OR(L{rr}="",J{rr}=""),"",IF(AND(J{rr}>={YS},J{rr}<={YE}),N(K{rr})-(D{rr}-N{rr}),""))'
    a[f"Q{rr}"] = f'=IF(L{rr}="","",IF(C{rr}>{YE},"Not yet bought",IF(AND(J{rr}<>"",J{rr}<={YE}),"Disposed",IF(D{rr}-N{rr}<=E{rr}+0.005,"Fully depreciated","In use"))))'
dv(a, "=Settings!$A$10:$A$29", "B4:B203"); dv(a, '"Straight line,Reducing balance"', "G4:G203")
fc = wb.create_sheet("Forecast"); title(fc, "Depreciation forecast", "Depreciation charge per asset for this year and the next five. Assets with a disposal date stop there.")
header(fc, ["Asset"] + [f"Year {k + 1}" for k in range(6)], [24] + [12] * 6, row=4, freeze=False)
fc["A3"] = "Year ending"; fc["A3"].font = Font(bold=True)
for k in range(6):
    c = L(2 + k); fc[f"{c}3"] = f"=EDATE({YE},{12 * k})"; fc[f"{c}3"].number_format = "dd mmm yyyy"; fc[f"{c}4"] = f'="Year to "&TEXT({c}3,"yyyy")'
for i in range(60):
    rr = 5 + i; ar = 4 + i; fc[f"A{rr}"] = f'=IF(Assets!A{ar}="","",Assets!A{ar})'
    for k in range(6):
        c = L(2 + k); cur = dep(ar, f"MIN({c}$3,IF(Assets!$J{ar}=\"\",{c}$3,Assets!$J{ar}))", "Assets!")
        prev = (f"EDATE({c}$3,-12)")
        prv = dep(ar, f"MIN({prev},IF(Assets!$J{ar}=\"\",{prev},Assets!$J{ar}))", "Assets!")
        fc[f"{c}{rr}"] = f'=IF(OR($A{rr}="",N(Assets!$F{ar})=0,Assets!$C{ar}=""),"",MAX(0,({cur})-({prv})))'; fc[f"{c}{rr}"].number_format = M
fc["A65"] = "Total"; fc["A65"].font = Font(bold=True)
for k in range(6): c = L(2 + k); fc[f"{c}65"] = f"=SUM({c}5:{c}64)"; fc[f"{c}65"].number_format = M; fc[f"{c}65"].font = Font(bold=True)
A_ = "Assets!"; db = wb.create_sheet("Dashboard", 0); title(db, "Asset Summary", "For the financial year set on Settings.")
kpis(db, [("Year end", f"={YE}", "dd mmm yyyy"), ("Assets in use", f'=COUNTIF({A_}Q4:Q203,"In use")+COUNTIF({A_}Q4:Q203,"Fully depreciated")', "0"),
          ("Cost of assets held", f'=SUMIFS({A_}D4:D203,{A_}Q4:Q203,"In use")+SUMIFS({A_}D4:D203,{A_}Q4:Q203,"Fully depreciated")', M), ("Depreciation this year", f"=SUM({A_}M4:M203)", M),
          ("Book value at year end", f"=SUM({A_}O4:O203)", M), ("Bought this year", f'=SUMIFS({A_}D4:D203,{A_}C4:C203,">="&{YS},{A_}C4:C203,"<="&{YE})', M),
          ("Disposals gain / (loss)", f"=SUM({A_}P4:P203)", M), ("Fully depreciated (still in use)", f'=COUNTIF({A_}Q4:Q203,"Fully depreciated")', "0")], start=4, wa=30)
db["D3"], db["E3"], db["F3"], db["G3"] = "Category", "Cost held", "Dep. this year", "Book value"
for k in range(8):
    rr = 4 + k; db[f"D{rr}"] = f'=IF(Settings!A{10 + k}="","",Settings!A{10 + k})'
    db[f"E{rr}"] = f'=IF(D{rr}="","",SUMIFS({A_}$D$4:$D$203,{A_}$B$4:$B$203,D{rr},{A_}$Q$4:$Q$203,"In use")+SUMIFS({A_}$D$4:$D$203,{A_}$B$4:$B$203,D{rr},{A_}$Q$4:$Q$203,"Fully depreciated"))'
    db[f"F{rr}"] = f'=IF(D{rr}="","",SUMIFS({A_}$M$4:$M$203,{A_}$B$4:$B$203,D{rr}))'; db[f"G{rr}"] = f'=IF(D{rr}="","",SUMIFS({A_}$O$4:$O$203,{A_}$B$4:$B$203,D{rr}))'
    for c in "EFG": db[f"{c}{rr}"].number_format = M
for c in "DEFG": db[f"{c}3"].font = Font(bold=True); db.column_dimensions[c].width = 14
db.column_dimensions["D"].width = 22
db["A15"], db["B15"] = "Forecast", "Depreciation"; db["A15"].font = db["B15"].font = Font(bold=True)
for k in range(6): c = L(2 + k); db[f"A{16 + k}"] = f"=Forecast!{c}4"; db[f"B{16 + k}"] = f"=Forecast!{c}65"; db[f"B{16 + k}"].number_format = M
bc = BarChart(); bc.title = "Depreciation forecast"; bc.height = 7; bc.width = 14; bc.legend = None
bc.add_data(Reference(db, min_col=2, min_row=15, max_row=21), titles_from_data=True); bc.set_categories(Reference(db, min_col=1, min_row=16, max_row=21)); db.add_chart(bc, "D14")
howto(wb, C, ["1. Settings: enter your financial year end. The typical lives and methods per category are a guide; change them to suit your business.",
              "2. Assets: add each asset with its category, purchase date, cost, the value you expect it to have at the end (residual), useful life and method. Straight line spreads the cost evenly; reducing balance takes a fixed % of the remaining value each year (twice the straight-line rate unless you enter your own).",
              "3. Depreciation is worked out day by day, so assets bought part way through the year get a part-year charge. When you sell or scrap an asset, enter the disposal date and proceeds to see the gain or loss.",
              "4. Forecast: the charge per asset for this year and the next five, and the Dashboard shows cost held, depreciation this year, book value, purchases, disposals and totals by category.",
              "5. This is a bookkeeping aid, not tax advice: tax allowances often follow different rules. The sample is a small café; overwrite it with your own."])
wb.save(OUT / "Fixed-Asset-Register.xlsx")

# 5. League table & round-robin fixtures
C = "2B8A3E"; title, header = kit(C); wb = Workbook(); tm = wb.active; tm.title = "Teams"
title(tm, "Teams & settings", "List up to 16 teams. Fixtures for everyone-plays-everyone are made automatically.")
header(tm, ["Team", "Contact", "Phone / email", "Home ground / court"], [22, 18, 22, 22], row=3, freeze=False)
TEAMS = ["Riverside Rovers", "Hilltop United", "Oak Lane FC", "Harbour Hawks", "Northfield Athletic", "Meadow Rangers", "Old Town Albion", "Parkside Panthers"]
for i, t in enumerate(TEAMS): tm[f"A{4 + i}"] = t
for rr in range(4, 20): tm[f"A{rr}"].fill = BLUE
for i, (n, v, f) in enumerate([("Points for a win", 3, "0"), ("Points for a draw", 1, "0"), ("Points for a loss", 0, "0"), ("Play each team twice (home & away)?", "Yes", None),
                               ("Teams", "=COUNTA(A4:A19)", "0"), ("Slots (adds a bye if odd)", "=F8+MOD(F8,2)", "0"), ("Rounds per half", "=MAX(1,F9-1)", "0"), ("Matches per round", "=F9/2", "0"),
                               ("Fixture rows", '=IF(F8<2,0,F10*F11*IF(F7="Yes",2,1))', "0")]):
    tm[f"E{4 + i}"] = n; tm[f"E{4 + i}"].font = Font(bold=True); tm[f"F{4 + i}"] = v
    if f: tm[f"F{4 + i}"].number_format = f
    tm[f"F{4 + i}"].fill = BLUE if i < 4 else SOFT
tm.column_dimensions["E"].width = 34; tm.column_dimensions["F"].width = 10
dv(tm, '"Yes,No"', "F7")
fx = wb.create_sheet("Fixtures"); title(fx, "Fixtures & results", "Fixtures fill in from the Teams sheet. Type the scores in the blue cells; leave them empty until the match is played.")
header(fx, ["Round", "Date", "Home", "Home score", "Away score", "Away", "Result", "Notes", "", "i", "rnd", "m", "rr", "swap", "a", "b", "home idx", "away idx", "played", "H pts", "A pts", "Margin"],
       [7, 11, 20, 8, 8, 20, 8, 20, 2, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 5, 5, 6])
NR = 240; T = "Teams!"
for rr in range(4, 4 + NR):
    fx[f"J{rr}"] = f"=ROW()-4"
    fx[f"K{rr}"] = f"=INT(J{rr}/{T}$F$11)"; fx[f"L{rr}"] = f"=MOD(J{rr},{T}$F$11)"; fx[f"M{rr}"] = f"=MOD(K{rr},{T}$F$10)"
    fx[f"N{rr}"] = f"=IF(K{rr}>={T}$F$10,1,0)+IF(AND(L{rr}=0,MOD(M{rr},2)=1),1,0)"
    fx[f"O{rr}"] = f"=IF(L{rr}=0,{T}$F$9-1,MOD(M{rr}+L{rr},{T}$F$10))"; fx[f"P{rr}"] = f"=IF(L{rr}=0,M{rr},MOD(M{rr}-L{rr}+{T}$F$10,{T}$F$10))"
    fx[f"Q{rr}"] = f"=IF(MOD(N{rr},2)=1,P{rr},O{rr})"; fx[f"R{rr}"] = f"=IF(MOD(N{rr},2)=1,O{rr},P{rr})"
    fx[f"A{rr}"] = f'=IF(J{rr}<{T}$F$12,K{rr}+1,"")'
    fx[f"C{rr}"] = f'=IF(A{rr}="","",IF(Q{rr}+1>{T}$F$8,"Bye",INDEX({T}$A$4:$A$19,Q{rr}+1)))'
    fx[f"F{rr}"] = f'=IF(A{rr}="","",IF(R{rr}+1>{T}$F$8,"Bye",INDEX({T}$A$4:$A$19,R{rr}+1)))'
    fx[f"S{rr}"] = f'=IF(AND(A{rr}<>"",C{rr}<>"Bye",F{rr}<>"Bye",ISNUMBER(D{rr}),ISNUMBER(E{rr})),1,0)'
    fx[f"G{rr}"] = f'=IF(S{rr}=0,"",IF(D{rr}>E{rr},"H",IF(D{rr}<E{rr},"A","D")))'
    fx[f"T{rr}"] = f'=IF(S{rr}=0,0,IF(G{rr}="H",{T}$F$4,IF(G{rr}="D",{T}$F$5,{T}$F$6)))'; fx[f"U{rr}"] = f'=IF(S{rr}=0,0,IF(G{rr}="A",{T}$F$4,IF(G{rr}="D",{T}$F$5,{T}$F$6)))'
    fx[f"V{rr}"] = f'=IF(S{rr}=0,-1,ABS(D{rr}-E{rr})+(D{rr}+E{rr})/100+(1000-ROW())/1000000)'
    fx[f"D{rr}"].fill = BLUE; fx[f"E{rr}"].fill = BLUE; fx[f"B{rr}"].number_format = "dd mmm"
    for x in "JKLMNOPQRSTUV": fx[f"{x}{rr}"].font = Font(color="BBBBBB", size=8)
# sample: first 5 rounds of 8 teams played, weekly from a Saturday
sat = today - dt.timedelta(days=(today.weekday() - 5) % 7) - dt.timedelta(days=35)
for i in range(4 * 14):
    rr = 4 + i; rnd = i // 4; fx[f"B{rr}"] = sat + dt.timedelta(days=7 * rnd)
    if rnd < 5:
        fx[f"D{rr}"] = random.choices([0, 1, 2, 3, 4], [24, 34, 24, 12, 6])[0]; fx[f"E{rr}"] = random.choices([0, 1, 2, 3], [32, 36, 22, 10])[0]
fx.conditional_formatting.add("A4:H243", FormulaRule(formula=['MOD($A4,2)=0'], fill=PatternFill("solid", fgColor="F1F3F5")))
tb = wb.create_sheet("Table", 0); title(tb, "League Table", "Sorted by points, then goal difference, then goals scored. Updates as you enter results.")
header(tb, ["Pos", "Team", "P", "W", "D", "L", "GF", "GA", "GD", "Pts", "", "Team (working)", "P", "W", "D", "L", "GF", "GA", "GD", "Pts", "Sort key"],
       [5, 22, 5, 5, 5, 5, 5, 5, 6, 6, 2, 20, 5, 5, 5, 5, 5, 5, 6, 6, 12])
F_ = "Fixtures!"
for k in range(16):
    rr = 4 + k; tr = f"L{rr}"
    tb[tr] = f'=IF({T}A{4 + k}="","",{T}A{4 + k})'
    tb[f"M{rr}"] = f'=IF({tr}="","",COUNTIFS({F_}$C$4:$C$243,{tr},{F_}$S$4:$S$243,1)+COUNTIFS({F_}$F$4:$F$243,{tr},{F_}$S$4:$S$243,1))'
    tb[f"N{rr}"] = f'=IF({tr}="","",COUNTIFS({F_}$C$4:$C$243,{tr},{F_}$G$4:$G$243,"H")+COUNTIFS({F_}$F$4:$F$243,{tr},{F_}$G$4:$G$243,"A"))'
    tb[f"O{rr}"] = f'=IF({tr}="","",COUNTIFS({F_}$C$4:$C$243,{tr},{F_}$G$4:$G$243,"D")+COUNTIFS({F_}$F$4:$F$243,{tr},{F_}$G$4:$G$243,"D"))'
    tb[f"P{rr}"] = f'=IF({tr}="","",M{rr}-N{rr}-O{rr})'
    tb[f"Q{rr}"] = f'=IF({tr}="","",SUMIFS({F_}$D$4:$D$243,{F_}$C$4:$C$243,{tr},{F_}$S$4:$S$243,1)+SUMIFS({F_}$E$4:$E$243,{F_}$F$4:$F$243,{tr},{F_}$S$4:$S$243,1))'
    tb[f"R{rr}"] = f'=IF({tr}="","",SUMIFS({F_}$E$4:$E$243,{F_}$C$4:$C$243,{tr},{F_}$S$4:$S$243,1)+SUMIFS({F_}$D$4:$D$243,{F_}$F$4:$F$243,{tr},{F_}$S$4:$S$243,1))'
    tb[f"S{rr}"] = f'=IF({tr}="","",Q{rr}-R{rr})'
    tb[f"T{rr}"] = f'=IF({tr}="","",SUMIFS({F_}$T$4:$T$243,{F_}$C$4:$C$243,{tr})+SUMIFS({F_}$U$4:$U$243,{F_}$F$4:$F$243,{tr}))'
    tb[f"U{rr}"] = f'=IF({tr}="",-1000000+ROW(),T{rr}*1000000+(S{rr}+500)*1000+Q{rr}+(100-ROW())/1000)'
    for x in "LMNOPQRSTU": tb[f"{x}{rr}"].font = Font(color="AAAAAA")
    tb[f"A{rr}"] = f'=IF({k + 1}>{T}$F$8,"",{k + 1})'
    mt = f'MATCH(LARGE($U$4:$U$19,{k + 1}),$U$4:$U$19,0)'
    tb[f"B{rr}"] = f'=IF(A{rr}="","",INDEX($L$4:$L$19,{mt}))'
    for src, dst in zip("MNOPQRST", "CDEFGHIJ"): tb[f"{dst}{rr}"] = f'=IF(A{rr}="","",INDEX(${src}$4:${src}$19,{mt}))'
    tb[f"B{rr}"].font = Font(bold=True); tb[f"J{rr}"].font = Font(bold=True)
tb.conditional_formatting.add("A4:J19", FormulaRule(formula=['$A4=1'], fill=PatternFill("solid", fgColor="D3F9D8")))
tb["A21"] = "Want a different tie-break (head to head, goals scored first)? Adjust the sort key in column U."; tb["A21"].font = Font(italic=True, color="777777")
db = wb.create_sheet("Summary", 1); title(db, "Season Summary", "Key numbers from the results so far.")
kpis(db, [("Leader", '=IF(Table!B4="","",Table!B4)', "@"), ("Leader's points", '=IF(Table!J4="","",Table!J4)', "0"), ("Matches played", f"=SUM({F_}S4:S243)", "0"),
          ("Matches to play", f'=COUNTIFS({F_}A4:A243,">0",{F_}C4:C243,"<>Bye",{F_}F4:F243,"<>Bye")-B6', "0"),
          ("Goals scored", f"=SUMIFS({F_}D4:D243,{F_}S4:S243,1)+SUMIFS({F_}E4:E243,{F_}S4:S243,1)", "0"), ("Goals per match", "=IFERROR(B8/B6,0)", "0.00"),
          ("Home wins", f'=COUNTIF({F_}G4:G243,"H")', "0"), ("Draws", f'=COUNTIF({F_}G4:G243,"D")', "0"), ("Away wins", f'=COUNTIF({F_}G4:G243,"A")', "0"),
          ("Biggest win", f'=IF(B6=0,"",INDEX({F_}C4:C243,MATCH(MAX({F_}V4:V243),{F_}V4:V243,0))&" "&INDEX({F_}D4:D243,MATCH(MAX({F_}V4:V243),{F_}V4:V243,0))&"-"&INDEX({F_}E4:E243,MATCH(MAX({F_}V4:V243),{F_}V4:V243,0))&" "&INDEX({F_}F4:F243,MATCH(MAX({F_}V4:V243),{F_}V4:V243,0)))', "@"),
          ("Top scorers (team)", '=IF(B6=0,"",INDEX(Table!L4:L19,MATCH(MAX(Table!Q4:Q19),Table!Q4:Q19,0)))', "@")], start=4, wa=22, wb_=34)
bc = BarChart(); bc.type = "bar"; bc.title = "Points"; bc.height = 8; bc.width = 13; bc.legend = None
bc.add_data(Reference(tb, min_col=10, min_row=3, max_row=11), titles_from_data=True); bc.set_categories(Reference(tb, min_col=2, min_row=4, max_row=11)); db.add_chart(bc, "D3")
howto(wb, C, ["1. Teams: type up to 16 team names and choose the points for a win, draw and loss and whether everyone plays each other once or twice. With an odd number of teams, one team gets a bye each round.",
              "2. Fixtures: every round is generated for you (round-robin, so each team plays every other team). Add dates, then type the scores in the blue cells after each match.",
              "3. Table: the league table sorts itself by points, then goal difference, then goals scored, showing played, won, drawn, lost, goals for and against.",
              "4. Summary: the leader, matches played and still to play, goals per match, home and away wins, the biggest win and the highest-scoring team, with a points chart.",
              "5. Works for football, five-a-side, hockey, netball, table tennis, darts, pool, chess and any game with scores. Set up all the teams before entering results, since changing the team list reshuffles the fixtures. The sample is an 8-team league after 5 rounds."])
wb.save(OUT / "League-Table-Fixtures.xlsx")
print("built 5")
