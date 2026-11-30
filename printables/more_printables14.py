# Round 20 printables. exec()'d by build_round.py, so lines/chks are in scope.
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
def tbl(heads, widths, n, h=22):
    return ('<table><tr>' + "".join(f"<th style='width:{w}'>{x}</th>" if w else f"<th>{x}</th>" for x, w in zip(heads, widths)) + '</tr>'
            + (f"<tr style='height:{h}pt'>" + "<td></td>" * len(heads) + "</tr>") * n + '</table>')
def box(t, body, flex=1, extra=""): return f'<div class="box" style="flex:{flex};margin-bottom:5pt;{extra}"><b>{t}</b>{body}</div>'
def items(xs): return "".join(f'<div class="chk"><i></i>{x}</div>' for x in xs)
def lab(t, n): return f'<div class="lbl">{t}</div>' + lines(n)
def two(a, b): return f'<div class="cols"><div>{a}</div><div>{b}</div></div>'
def row(*bs): return '<div class="cols">' + "".join(bs) + '</div>'
def scale(lo, hi, n=5): return '<div style="display:flex;align-items:center;gap:6pt;margin-top:3pt;font-size:8pt"><span>' + lo + '</span>' + '<span style="width:14pt;height:14pt;border:1.2pt solid #bbb;border-radius:50%"></span>' * n + '<span>' + hi + '</span></div>'

def subteacher():
    info = ('<div class="pg"><div class="sub"><h1>Welcome, Substitute!</h1><span>Class: ______________</span></div>' + row(box("Teacher", lines(1), 2), box("Room", lines(1)), box("Grade / year", lines(1)))
            + two(box("Helpful people", lab("Teacher next door", 1) + lab("Office / front desk", 1) + lab("Teaching assistant", 1) + lab("Reliable students", 1)), box("Key info", lab("Wi-Fi / login", 1) + lab("Where the plans are", 1) + lab("Keys & lanyard", 1) + lab("Toilet / hall pass rules", 1)))
            + two(box("Emergency procedures", lab("Fire exit & assembly point", 1) + lab("Lockdown", 1) + lab("First aid / nurse", 1)), box("Arrival & dismissal", lab("Students arrive", 1) + lab("Bus / pick-up", 1) + lab("Early leavers", 1)))
            + lab("Classroom routines & behaviour system", 9) + lab("Other notes", 8) + '</div>')
    sched = ('<div class="pg"><div class="sub"><h1>Daily Schedule</h1><span>Day: ______________</span></div><table><tr><th style="width:14%">Time</th><th style="width:22%">Subject / period</th><th>Where & what to do</th><th style="width:12%">Duty?</th></tr>'
             + "".join("<tr style='height:46pt'><td></td><td></td><td></td><td></td></tr>" for _ in range(12)) + '</table>' + two(box("Lunch & break", lines(3)), box("If you finish early", lines(3))) + '</div>')
    plan = ('<div class="pg"><div class="sub"><h1>Lesson Plan</h1><span>Period: _____  Subject: ______________</span></div>' + row(box("Learning goal", lines(2), 2), box("Materials", lines(2)))
            + box("Starter (5–10 min)", lines(3)) + box("Main activity", lines(6)) + box("Plenary / exit ticket", lines(3)) + two(box("Students who need support", lines(4)), box("Early finishers", lines(4))) + '</div>')
    roster = ('<div class="pg"><div class="sub"><h1>Class List & Seating</h1><span></span></div>' + tbl(["#", "Student", "Notes (allergies, needs, helpers)", "Present"], ["6%", "30%", "", "11%"], 18, 22)
              + '<div class="lbl">Seating plan (front of room at the top)</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6pt;margin-top:4pt">' + '<div style="border:1.2pt solid #ccc;border-radius:4pt;height:34pt"></div>' * 30 + '</div></div>')
    medical = ('<div class="pg"><div class="sub"><h1>Medical & Student Needs</h1><span>Keep confidential</span></div>' + tbl(["Student", "Condition / allergy", "What to do", "Medicine kept"], ["22%", "24%", "", "16%"], 10, 44)
               + two(box("Students with support plans", lines(10)), box("Students who leave for lessons / therapy", lines(10))) + '</div>')
    report = ('<div class="pg"><div class="sub"><h1>Substitute Report</h1><span>Date: ______________</span></div>' + row(box("Substitute", lines(1), 2), box("Phone / email", lines(1), 2))
              + '<table><tr><th style="width:18%">Period</th><th>What we covered</th><th style="width:22%">Work collected</th></tr>' + "".join("<tr style='height:38pt'><td></td><td></td><td></td></tr>" for _ in range(7)) + '</table>'
              + two(box("Absent students", lines(5)), box("Visitors / messages", lines(5))) + two(box("Students who were super helpful", lines(5)), box("Behaviour issues", lines(5))) + '</div>')
    activities = ('<div class="pg"><div class="sub"><h1>Emergency Sub Activities</h1><span>For when plans run out</span></div>' + box("No-prep ideas", items(["Silent reading + one-paragraph book review", "Write a letter to your future self", "Vocabulary bingo with this week's words", "Draw and label a diagram of today's topic", "Quiz: students write 5 questions, swap and answer", "Journal prompt: the best thing I learned this week", "Heads up, seven up (younger classes)", "Maths fact race in pairs"]))
                  + tbl(["Activity", "Where the materials are", "Time"], ["", "34%", "12%"], 9, 34) + lab("Notes", 8) + '</div>')
    return [info, sched, plan, plan, roster, medical, activities, report]

def weightloss():
    start = ('<div class="pg"><div class="sub"><h1>My Starting Point</h1><span>Date: ______________</span></div>' + row(box("Start weight", lines(1)), box("Goal weight", lines(1)), box("Target date", lines(1)))
             + '<table><tr><th>Measurement</th><th>Start</th><th>Month 1</th><th>Month 2</th><th>Month 3</th><th>Goal</th></tr>' + "".join(f"<tr style='height:28pt'><td>{m}</td>" + "<td></td>" * 5 + "</tr>" for m in ["Chest", "Waist", "Hips", "Thigh", "Arm", "Body fat %"]) + '</table>'
             + two(lab("Why I'm doing this", 8), lab("Rewards along the way (not food!)", 8)) + row(box("Before photo", '<div style="height:175pt"></div>'), box("After photo", '<div style="height:175pt"></div>')) + '</div>')
    day = ('<div class="pg"><div class="sub"><h1>Daily Food & Activity</h1><span>Date: ______________</span></div><table><tr><th style="width:16%">Meal</th><th>What I ate</th><th style="width:12%">Calories</th><th style="width:14%">Hunger 1–5</th></tr>'
           + "".join(f"<tr style='height:46pt'><td>{m}</td><td></td><td></td><td></td></tr>" for m in ["Breakfast", "Snack", "Lunch", "Snack", "Dinner", "Treats / drinks"]) + '</table>'
           + '<div class="box" style="margin-bottom:5pt"><b>Water</b><div style="display:flex;gap:8pt;margin-top:4pt">' + '<span style="width:20pt;height:26pt;border:1.4pt solid var(--c);border-radius:0 0 5pt 5pt"></span>' * 10 + '</div></div>'
           + row(box("Exercise", lines(2), 2), box("Minutes", lines(2)), box("Steps", lines(2))) + row(box("Sleep (hrs)", lines(1)), box("Total calories", lines(1)), box("Mood", scale("low", "great")))
           + lab("Wins & notes", 7) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Check-in</h1><span>Week of: ______________</span></div>' + row(box("Weight", lines(1)), box("Change", lines(1)), box("Total lost", lines(1)))
            + '<table><tr><th style="width:24%">Habit</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>' + "".join(f"<tr style='height:32pt'><td>{h}</td>" + "<td></td>" * 7 + "</tr>" for h in ["Ate to plan", "8 glasses water", "Exercised", "10k steps", "No late snacking", "7+ hours sleep", "Veg at 2 meals", ""]) + '</table>'
            + two(lab("What went well", 5), lab("What I'll change next week", 5)) + lab("Meal ideas for next week", 9) + '</div>')
    graph = ('<div class="pg"><div class="sub"><h1>Weight Progress Chart</h1><span>Write your start weight at the top and count down</span></div>'
             + '<table style="table-layout:fixed"><tr><th style="width:12%">Weight</th>' + "".join(f"<th style='text-align:center;font-size:7pt'>W{i}</th>" for i in range(1, 17)) + '</tr>'
             + "".join("<tr style='height:21pt'><td></td>" + "<td></td>" * 16 + "</tr>" for _ in range(33)) + '</table><div class="small" style="margin-top:4pt">Mark a dot each week and join them up. Plateaus are normal: look at the trend, not one week.</div></div>')
    log = ('<div class="pg"><div class="sub"><h1>Weigh-in Log</h1><span></span></div>' + tbl(["Date", "Weight", "Change", "Total lost", "Waist", "Notes"], ["13%", "13%", "11%", "13%", "11%", ""], 33, 22) + '</div>')
    return [start, day, day, day, week, week, graph, log]

def newborn():
    def day(t):
        return ('<div class="pg"><div class="sub"><h1>' + t + '</h1><span>Date: ______________  Day: ____</span></div>'
                + '<table><tr><th style="width:11%">Time</th><th style="width:10%">Breast L</th><th style="width:10%">Breast R</th><th style="width:11%">Bottle ml/oz</th><th style="width:8%">Wet</th><th style="width:8%">Dirty</th><th style="width:16%">Sleep from–to</th><th>Notes</th></tr>'
                + "".join("<tr style='height:29pt'>" + "<td></td>" * 8 + "</tr>" for _ in range(20)) + '</table>'
                + row(box("Total feeds", lines(1)), box("Wet / dirty", lines(1)), box("Total sleep", lines(1)), box("Meds / vitamin D", lines(1))) + '</div>')
    profile = ('<div class="pg"><div class="sub"><h1>Baby\'s Details</h1><span></span></div><div class="cols"><div class="box" style="flex:0 0 130pt;height:150pt"><b>Photo</b></div><div style="flex:1">' + lab("Name", 1) + lab("Born (date & time)", 1) + lab("Birth weight & length", 1) + lab("Where", 1) + '</div></div>'
               + two(box("Contacts", lab("Midwife / health visitor", 1) + lab("Doctor / paediatrician", 1) + lab("Out-of-hours line", 1)), box("Feeding", lab("Breast / bottle / both", 1) + lab("Formula & amount", 1) + lab("Lactation support", 1)))
               + box("Weight checks", tbl(["Date", "Weight", "Length", "Head", "Who"], ["18%", "18%", "18%", "18%", ""], 14, 24)) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Overview</h1><span>Week of: ______________</span></div><table><tr><th style="width:18%"></th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:40pt'><td>{x}</td>" + "<td></td>" * 7 + "</tr>" for x in ["Feeds", "Wet nappies", "Dirty nappies", "Total sleep", "Longest sleep", "Tummy time", "Bath", "Meds", "Mum: how I feel"]) + '</table>'
            + two(lab("Questions for the health visitor", 9), lab("Firsts this week", 9)) + '</div>')
    pump = ('<div class="pg"><div class="sub"><h1>Pumping & Milk Stash</h1><span></span></div>' + tbl(["Date", "Time", "Left", "Right", "Total", "Stored (fridge / freezer)", "Use by"], ["12%", "10%", "10%", "10%", "10%", "", "13%"], 28, 22)
            + box("Storage guide (check your local advice)", '<div class="small" style="line-height:1.8;margin-top:3pt">Room temp up to 4 hours · Fridge up to 4 days · Freezer about 6 months · Thawed milk: use within 24 hours, never refreeze</div>') + '</div>')
    return [profile, day("Feeding, Nappies & Sleep"), day("Feeding, Nappies & Sleep"), day("Feeding, Nappies & Sleep"), day("Feeding, Nappies & Sleep"), week, week, pump]

def yardsale():
    plan = ('<div class="pg"><div class="sub"><h1>Yard Sale Planner</h1><span>Sale date: ______________</span></div>' + row(box("Location", lines(1), 2), box("Start – end", lines(1)), box("Rain date", lines(1)))
            + box("Countdown checklist", '<div class="cols"><div><div class="lbl">2–3 weeks before</div>' + items(["Check local permit rules", "Pick a date (Sat mornings sell best)", "Ask neighbours to join in", "Start sorting room by room"]) + '<div class="lbl">1 week before</div>' + items(["Post online & on local groups", "Make signs", "Get price stickers", "Gather tables, rails & boxes"]) + '</div>'
                  + '<div><div class="lbl">Day before</div>' + items(["Price everything", "Get change: coins & small notes", "Charge phone for card / app payments", "Put signs up", "Group items by category"]) + '<div class="lbl">On the day</div>' + items(["Set up 1 hour early", "Cash box or apron", "Bags & newspaper for wrapping", "Extension lead to test electronics", "Water & snacks"]) + '</div></div>')
            + two(box("Where I'll advertise", lines(5)), box("Helpers & jobs", lines(5))) + '</div>')
    inv = ('<div class="pg"><div class="sub"><h1>Inventory & Pricing</h1><span>Room / box: ______________</span></div>' + tbl(["Item", "Category", "Price", "Lowest I'll take", "Sold for", "✓"], ["", "16%", "11%", "15%", "11%", "6%"], 31, 23) + '</div>')
    guide = ('<div class="pg"><div class="sub"><h1>Pricing Guide</h1><span>Rule of thumb: 10–30% of the new price</span></div><table><tr><th>Category</th><th style="width:22%">Typical price</th><th style="width:22%">My price</th></tr>'
             + "".join(f"<tr style='height:30pt'><td>{a}</td><td>{b}</td><td></td></tr>" for a, b in [("Paperback books", "0.50 – 1"), ("Hardback books", "1 – 3"), ("DVDs / games", "1 – 5"), ("Kids' clothes", "0.50 – 2"), ("Adult clothes", "1 – 5"), ("Coats & shoes", "3 – 10"), ("Toys", "1 – 10"), ("Kitchenware", "0.50 – 5"), ("Small appliances", "5 – 20"), ("Furniture", "10 – 80"), ("Tools", "2 – 20"), ("Bikes", "15 – 60"), ("Electronics", "5 – 50"), ("Decor & frames", "1 – 8"), ("", ""), ("", ""), ("", ""), ("", "")]) + '</table>'
             + box("Tips", '<div class="small" style="line-height:1.8;margin-top:3pt">Bundle deals sell more · Use round prices · Put eye-catching items near the road · Half price after 12pm · Have a free box</div>') + '</div>')
    sales = ('<div class="pg"><div class="sub"><h1>Sales Log</h1><span>Starting float: ________</span></div>' + tbl(["Time", "Item(s)", "Seller", "Cash", "Card / app", "Total"], ["10%", "", "14%", "11%", "12%", "11%"], 28, 22)
             + row(box("Total cash", lines(1)), box("Total card", lines(1)), box("Minus float", lines(1)), box("Takings", lines(1))) + '</div>')
    split = ('<div class="pg"><div class="sub"><h1>Multi-Family Sale Split</h1><span>Use coloured stickers or initials for each seller</span></div><table><tr><th>Seller</th><th style="width:16%">Sticker colour</th><th style="width:14%">Items sold</th><th style="width:14%">Takings</th><th style="width:14%">Costs share</th><th style="width:14%">Owed</th></tr>'
             + "".join("<tr style='height:32pt'>" + "<td></td>" * 6 + "</tr>" for _ in range(8)) + '</table>' + box("Shared costs (ads, signs, stickers)", tbl(["Item", "Paid by", "Amount"], ["", "26%", "16%"], 6, 22)) + lab("Notes", 8) + '</div>')
    signs = '<div class="pg" style="display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;border:6pt solid var(--c);box-sizing:border-box"><div style="font-size:72pt;font-weight:800;color:var(--c);line-height:1">YARD<br>SALE</div><div style="font-size:30pt;margin-top:20pt">→</div><div style="font-size:18pt;margin-top:20pt">Date: ________________</div><div style="font-size:18pt;margin-top:10pt">Time: ________________</div><div style="font-size:18pt;margin-top:10pt">Address: ______________________</div></div>'
    after = ('<div class="pg"><div class="sub"><h1>After the Sale</h1><span></span></div>' + two(box("Unsold items: what next?", items(["Donate to charity shop", "List online", "Free to a good home", "Keep for the next sale", "Recycle / tip"])), box("Clean-up", items(["Take signs down", "Return borrowed tables", "Count & bank the money", "Thank helpers", "Remove online posts"])))
             + tbl(["Unsold item", "Plan", "Done"], ["", "28%", "9%"], 14, 24) + two(lab("What sold best", 8), lab("Next time I'll...", 8)) + '</div>')
    return [plan, inv, inv, guide, sales, split, signs, after]

def coins():
    log = ('<div class="pg"><div class="sub"><h1>Coin Collection Log</h1><span>Page ____</span></div>' + tbl(["#", "Country", "Denomination", "Year", "Mint mark", "Grade", "Paid", "Value", "Where kept"], ["5%", "12%", "13%", "8%", "9%", "8%", "9%", "9%", ""], 31, 23) + '</div>')
    detail = ('<div class="pg"><div class="sub"><h1>Coin Record</h1><span>Catalogue #: ______________</span></div>'
              + '<div class="cols">' + "".join(f'<div class="box" style="text-align:center"><b>{s}</b><div style="width:150pt;height:150pt;border:1.5pt dashed #bbb;border-radius:50%;margin:8pt auto"></div></div>' for s in ["Obverse (front)", "Reverse (back)"]) + '</div>'
              + two(box("Details", lab("Country & denomination", 1) + lab("Year & mint mark", 1) + lab("Metal & weight", 1) + lab("Diameter", 1)), box("Condition", lab("Grade", 1) + lab("Errors / varieties", 1) + lab("Certified by", 1) + lab("Cert. number", 1)))
              + two(box("Purchase", lab("Bought from & date", 1) + lab("Price paid", 1)), box("Value", lab("Current value & source", 1) + lab("Date valued", 1))) + lab("History & notes", 8) + '</div>')
    grades = ('<div class="pg"><div class="sub"><h1>Grading Quick Guide</h1><span>A rough guide: use your catalogue for detail</span></div><table><tr><th style="width:14%">Grade</th><th style="width:22%">Name</th><th>What it looks like</th></tr>'
              + "".join(f"<tr style='height:44pt'><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [("P / FR", "Poor / Fair", "Heavily worn, date may be hard to read"), ("G", "Good", "Main design visible but flat; rim mostly complete"), ("VG", "Very Good", "Design clear, little fine detail left"), ("F", "Fine", "Moderate even wear, some detail on high points"),
                  ("VF", "Very Fine", "Light wear on high points, most detail sharp"), ("EF / XF", "Extremely Fine", "Slight wear only on the highest points"), ("AU", "About Uncirculated", "Traces of wear, most mint lustre left"), ("UNC / MS", "Uncirculated", "No wear at all; may have bag marks"), ("PR / PF", "Proof", "Specially struck, mirror-like fields")]) + '</table>'
              + box("Handling tips", '<div class="small" style="line-height:1.8;margin-top:3pt">Hold coins by the edge · Never clean coins, it lowers value · Use acid-free holders · Store somewhere dry and steady in temperature</div>') + '</div>')
    want = ('<div class="pg"><div class="sub"><h1>Want List</h1><span>Coins I\'m looking for</span></div>' + tbl(["Country", "Denomination", "Year / mint", "Grade wanted", "Max price", "Found ✓"], ["15%", "17%", "15%", "15%", "13%", ""], 31, 23) + '</div>')
    sets = ('<div class="pg"><div class="sub"><h1>Set Tracker</h1><span>Set: ______________</span></div><div class="small">Write each year / variety in a square and tick or shade it when you have it.</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5pt;margin-top:6pt">'
            + '<div style="border:1.2pt solid #ccc;border-radius:4pt;height:44pt;position:relative"><span style="position:absolute;right:4pt;bottom:2pt;width:10pt;height:10pt;border:1pt solid #bbb"></span></div>' * 84 + '</div></div>')
    trade = ('<div class="pg"><div class="sub"><h1>Buy, Sell & Trade Log</h1><span></span></div>' + tbl(["Date", "Coin", "Bought / sold / traded", "With", "Price", "Profit / loss"], ["11%", "", "18%", "17%", "11%", "13%"], 22, 24)
             + row(box("Total spent", lines(1)), box("Total sold", lines(1)), box("Collection value", lines(1))) + two(lab("Dealers & shows", 7), lab("Insurance & storage notes", 7)) + '</div>')
    return [log, log, detail, detail, grades, want, sets, trade]

PRODUCTS = [("Substitute-Teacher-Binder", "#5f3dc4", "#f3f0ff", subteacher), ("Weight-Loss-Journal", "#2f9e44", "#ebfbee", weightloss), ("Newborn-Feeding-Log", "#f783ac", "#fff0f6", newborn),
            ("Yard-Sale-Planner", "#e8590c", "#fff4e6", yardsale), ("Coin-Collection-Log", "#a87d00", "#fff9db", coins)]
