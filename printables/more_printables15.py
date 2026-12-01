# Round 21 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def wishes():
    about = ('<div class="pg"><div class="sub"><h1>About Me</h1><span>Last updated: ______________</span></div>' + row(box("Full legal name", lines(1), 2), box("Date of birth", lines(1)))
             + two(box("Identity", lab("Other names used", 1) + lab("ID / passport number & where kept", 1) + lab("National insurance / social security no.", 1)), box("Family", lab("Partner / spouse", 1) + lab("Children", 2)))
             + two(box("Where my documents are", lab("Will", 1) + lab("Birth & marriage certificates", 1) + lab("Property deeds", 1) + lab("Spare keys", 1)), box("Key people", lab("Executor", 1) + lab("Solicitor / lawyer", 1) + lab("Power of attorney", 1) + lab("Accountant", 1)))
             + lab("Who should be told first (names & numbers)", 6) + lab("Other important notes", 5) + '</div>')
    contacts = ('<div class="pg"><div class="sub"><h1>People to Contact</h1><span>Family, friends, work, groups</span></div>' + tbl(["Name", "Relationship", "Phone", "Email / address", "Contacted ✓"], ["22%", "15%", "16%", "", "11%"], 26, 25) + '</div>')
    money = ('<div class="pg"><div class="sub"><h1>Accounts & Money</h1><span>Never write passwords here</span></div>' + tbl(["Bank / provider", "Type", "Last 4 digits / ref", "Contact", "Notes"], ["22%", "14%", "16%", "18%", ""], 12, 30)
             + '<div class="lbl">Pensions, insurance & investments</div>' + tbl(["Provider", "Policy / plan", "Reference", "Beneficiary"], ["26%", "24%", "20%", ""], 7, 28) + lab("Debts, loans & regular payments to cancel", 4) + '</div>')
    digital = ('<div class="pg"><div class="sub"><h1>Digital Life & Subscriptions</h1><span>Say where passwords are kept, not the passwords</span></div>' + box("Password manager / where logins are kept", lines(2))
               + tbl(["Account / service", "Username / email", "Wish (close, memorialise, pass on)"], ["30%", "30%", ""], 13, 26) + '<div class="lbl">Subscriptions to cancel</div>' + tbl(["Service", "Paid how", "Monthly cost"], ["", "28%", "18%"], 7, 24) + '</div>')
    home = ('<div class="pg"><div class="sub"><h1>Home, Pets & Belongings</h1><span></span></div>' + two(box("Home", lab("Owned / rented & landlord", 1) + lab("Mortgage provider", 1) + lab("Utilities to notify", 2)), box("Vehicles", lab("Make, model & reg.", 1) + lab("Finance / insurance", 1) + lab("Keys & documents", 2)))
            + box("Pets: who will care for them", tbl(["Pet", "Carer", "Vet & care notes"], ["20%", "26%", ""], 4, 26))
            + '<div class="lbl">Special items & who I\'d like to have them</div>' + tbl(["Item", "For", "Notes / where it is"], ["32%", "24%", ""], 11, 26) + '</div>')
    funeral = ('<div class="pg"><div class="sub"><h1>Funeral & Service Wishes</h1><span>A guide for my family, not a rule</span></div>' + box("I would like", '<div class="small" style="line-height:2;margin-top:3pt">☐ burial ☐ cremation ☐ natural / woodland ☐ donation to science ☐ no preference ☐ other: ________________</div>')
               + two(box("The service", lab("Religious / non-religious / celebration", 1) + lab("Place", 1) + lab("Who leads it", 1) + lab("Readings & poems", 2)), box("Music", lab("Arriving", 1) + lab("During", 2) + lab("Leaving", 1) + lab("Song I'd love played", 1)))
               + two(box("Flowers & donations", lab("Flowers", 1) + lab("Charity for donations", 1)), box("Ashes / resting place", lines(4))) + box("Pre-paid plan or insurance", lab("Provider & reference", 1)) + lab("Anything else (dress code, gathering afterwards, food)", 5) + '</div>')
    health = ('<div class="pg"><div class="sub"><h1>Health & Care Wishes</h1><span>Discuss with your doctor and loved ones</span></div>' + two(box("Medical", lab("Doctor / surgery", 1) + lab("Conditions & medicines", 2) + lab("Allergies", 1)), box("Decisions", lab("Who speaks for me", 1) + lab("Advance directive / living will kept at", 1) + lab("Organ donation wishes", 2)))
              + lab("If I become seriously ill, what matters most to me", 11) + lab("Where I would like to be cared for", 5) + lab("Things that comfort me", 7) + '</div>')
    letter = ('<div class="pg"><div class="sub"><h1>A Letter to My Loved Ones</h1><span></span></div>' + lines(34) + '<div class="cols" style="margin-top:6pt"><div>' + lab("Signed", 1) + '</div><div>' + lab("Date", 1) + '</div></div></div>')
    return [about, contacts, money, digital, home, funeral, health, letter]

def homebrew():
    brew = ('<div class="pg"><div class="sub"><h1>Brew Day Log</h1><span>Batch #: ______  Date: __________</span></div>' + row(box("Beer name", lines(1), 2), box("Style", lines(1)), box("Batch size", lines(1)))
            + row(box("Target OG", lines(1)), box("Target FG", lines(1)), box("Target ABV", lines(1)), box("IBU / SRM", lines(1)))
            + box("Grain / extract bill", tbl(["Fermentable", "Amount", "%"], ["", "20%", "12%"], 6, 20)) + box("Hops & additions", tbl(["Hop / addition", "Amount", "Alpha %", "Time"], ["", "16%", "14%", "14%"], 6, 20))
            + two(box("Mash & boil", lab("Strike water & temp", 1) + lab("Mash temp & time", 1) + lab("Sparge", 1) + lab("Pre-boil volume & gravity", 1) + lab("Boil length", 1)), box("Yeast & fermentation", lab("Yeast & starter", 1) + lab("Pitch temp", 1) + lab("Actual OG", 1) + lab("Into fermenter (volume)", 1) + lab("Water treatment", 1)))
            + lab("Notes & what went wrong", 3) + '</div>')
    ferm = ('<div class="pg"><div class="sub"><h1>Fermentation & Packaging</h1><span>Batch #: ______</span></div><table><tr><th style="width:14%">Date</th><th style="width:10%">Day</th><th style="width:13%">Gravity</th><th style="width:12%">Temp</th><th>Activity / notes</th></tr>'
            + "".join("<tr style='height:26pt'><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(16)) + '</table>'
            + two(box("Dry hop / additions", lab("What & when", 3)), box("Packaging", lab("Date & FG", 1) + lab("Bottled / kegged", 1) + lab("Priming sugar / CO₂", 1)))
            + row(box("Final ABV", lines(1)), box("Bottles / volume", lines(1)), box("Ready on", lines(1))) + '</div>')
    taste = ('<div class="pg"><div class="sub"><h1>Tasting Notes</h1><span>Batch #: ______  Date: __________</span></div>' + row(box("Beer", lines(1), 2), box("Age", lines(1)))
             + "".join(f'<div class="box" style="margin-bottom:5pt"><b>{t}</b><div class="cols"><div>{scale("low", "high")}</div><div style="flex:2">{lines(3)}</div></div></div>' for t in ["Aroma", "Appearance (colour, clarity, head)", "Flavour", "Mouthfeel & carbonation", "Overall"])
             + two(lab("What I'd change next time", 6), lab("What others said", 6)) + '</div>')
    recipes = ('<div class="pg"><div class="sub"><h1>Recipe Card</h1><span>Recipe: ______________</span></div>' + row(box("Style", lines(1)), box("Batch size", lines(1)), box("Efficiency", lines(1)), box("OG / FG / ABV", lines(1)))
               + tbl(["Ingredient", "Amount", "When / how"], ["", "18%", "30%"], 14, 24) + two(lab("Method", 8), lab("Tweaks & versions", 8)) + '</div>')
    batches = ('<div class="pg"><div class="sub"><h1>Batch Index</h1><span></span></div>' + tbl(["#", "Date", "Beer", "Style", "OG", "FG", "ABV", "Rating"], ["6%", "11%", "", "16%", "8%", "8%", "8%", "10%"], 28, 23) + '</div>')
    stock = ('<div class="pg"><div class="sub"><h1>Ingredients & Kit</h1><span></span></div><div class="lbl">Ingredient stock</div>' + tbl(["Ingredient", "Amount", "Bought", "Use by", "Where"], ["", "13%", "13%", "13%", "16%"], 14, 22)
             + '<div class="lbl">Shopping list</div>' + tbl(["Item", "For batch", "Shop", "✓"], ["", "18%", "20%", "7%"], 8, 22) + two(box("Kit wish list", lines(4)), box("Cleaning & sanitising notes", lines(4))) + '</div>')
    return [brew, brew, ferm, ferm, taste, recipes, batches, stock]

def sourdough():
    starter = ('<div class="pg"><div class="sub"><h1>Starter Care Log</h1><span>Starter name: ______________</span></div>' + row(box("Born on", lines(1)), box("Flour", lines(1)), box("Hydration", lines(1)), box("Kept in", lines(1)))
               + tbl(["Date", "Time", "Starter", "Flour", "Water", "Rise / peak time", "Smell & notes"], ["11%", "8%", "9%", "9%", "9%", "16%", ""], 24, 24) + '</div>')
    bake = ('<div class="pg"><div class="sub"><h1>Bake Log</h1><span>Date: ______________</span></div>' + row(box("Loaf / recipe", lines(1), 2), box("Hydration", lines(1)), box("Salt %", lines(1)))
            + box("Formula", tbl(["Ingredient", "Grams", "Baker's %"], ["", "18%", "18%"], 6, 20))
            + '<table><tr><th style="width:24%">Step</th><th style="width:14%">Time</th><th style="width:14%">Temp</th><th>Notes</th></tr>' + "".join(f"<tr style='height:23pt'><td>{s}</td><td></td><td></td><td></td></tr>" for s in ["Levain built", "Autolyse", "Mix + salt", "Stretch & fold 1", "Stretch & fold 2", "Stretch & fold 3", "Bulk ends", "Shape", "Cold proof", "Bake (lid on / off)"]) + '</table>'
            + two(box("Crumb", scale("tight", "open") + lines(2)), box("Crust & oven spring", scale("flat", "tall") + lines(2))) + lab("Next time", 3) + '</div>')
    crumb = ('<div class="pg"><div class="sub"><h1>Crumb Shot Gallery</h1><span>Stick photos or sketch the crumb</span></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt">'
             + '<div class="box" style="height:205pt"><b>Date / loaf</b></div>' * 6 + '</div></div>')
    schedule = ('<div class="pg"><div class="sub"><h1>Bake Schedule Planner</h1><span>Work back from when you want bread</span></div>' + row(box("Bread ready at", lines(1)), box("Kitchen temp", lines(1)))
                + '<table><tr><th style="width:26%">Step</th><th style="width:14%">Hours before</th><th style="width:16%">Day & time</th><th>Reminder</th></tr>' + "".join(f"<tr style='height:32pt'><td>{s}</td><td>{h}</td><td></td><td></td></tr>" for s, h in [("Feed starter", "~30"), ("Build levain", "~24"), ("Mix dough", "~20"), ("Folds done", "~18"), ("End bulk & shape", "~15"), ("Into fridge", "~14"), ("Preheat oven", "1"), ("Bake", "0.75"), ("Cool before cutting", "1–2")]) + '</table>'
                + box("Timing tips", '<div class="small" style="line-height:1.8;margin-top:3pt">Warmer kitchen = faster bulk · Watch the dough, not the clock · A 50% rise in bulk is a good start · Longer cold proofs add sour flavour</div>') + lab("Notes", 6) + '</div>')
    recipes = ('<div class="pg"><div class="sub"><h1>Recipe Card</h1><span>Recipe: ______________</span></div>' + row(box("Makes", lines(1)), box("Hydration", lines(1)), box("Total time", lines(1)))
               + tbl(["Ingredient", "Grams", "Baker's %"], ["", "18%", "18%"], 10, 24) + lab("Method", 12) + lab("Variations (seeds, inclusions, flours)", 4) + '</div>')
    index = ('<div class="pg"><div class="sub"><h1>Bake Index & Ratings</h1><span></span></div>' + tbl(["#", "Date", "Loaf", "Flour mix", "Hydration", "Rating ★", "Best bit"], ["6%", "11%", "", "18%", "11%", "11%", "18%"], 28, 23) + '</div>')
    return [starter, bake, bake, bake, schedule, crumb, recipes, index]

def horse():
    profile = ('<div class="pg"><div class="sub"><h1>Horse Profile</h1><span></span></div><div class="cols"><div class="box" style="flex:0 0 150pt;height:165pt"><b>Photo</b></div><div style="flex:1">'
               + lab("Name & stable name", 1) + lab("Breed, colour & markings", 1) + lab("Height & age", 1) + lab("Passport / microchip no.", 1) + lab("Owner & phone", 1) + '</div></div>'
               + two(box("Care team", lab("Vet", 1) + lab("Farrier", 1) + lab("Dentist", 1) + lab("Physio / saddler", 1)), box("Yard", lab("Livery / yard", 1) + lab("Yard manager", 1) + lab("Insurance & policy", 1) + lab("Emergency contact", 1)))
               + two(box("Feeding", lab("Morning", 1) + lab("Evening", 1) + lab("Supplements", 1)), box("Health notes", lab("Allergies & conditions", 2) + lab("Normal temp / pulse / resp.", 1)))
               + lab("Quirks, likes & dislikes", 4) + '</div>')
    health = ('<div class="pg"><div class="sub"><h1>Health Records</h1><span></span></div><div class="lbl">Vaccinations</div>' + tbl(["Date", "Vaccine", "Vet", "Next due"], ["14%", "", "22%", "14%"], 6, 22)
              + '<div class="lbl">Worming & worm counts</div>' + tbl(["Date", "Product / test", "Result", "Next due"], ["14%", "", "18%", "14%"], 6, 22)
              + '<div class="lbl">Vet visits, injuries & treatments</div>' + tbl(["Date", "Problem", "Treatment", "Cost"], ["14%", "28%", "", "12%"], 9, 26) + '</div>')
    farrier = ('<div class="pg"><div class="sub"><h1>Farrier & Dentist</h1><span></span></div><div class="lbl">Farrier</div>' + tbl(["Date", "Trim / shoes", "Notes", "Cost", "Next due"], ["13%", "18%", "", "11%", "13%"], 12, 24)
               + '<div class="lbl">Dentist</div>' + tbl(["Date", "Work done", "Notes", "Cost", "Next due"], ["13%", "22%", "", "11%", "13%"], 6, 24) + lab("Saddle fit, tack & rug notes", 6) + '</div>')
    exercise = ('<div class="pg"><div class="sub"><h1>Riding & Exercise Log</h1><span>Week of: ______________</span></div><table><tr><th style="width:12%">Day</th><th style="width:16%">Type</th><th style="width:10%">Mins</th><th style="width:14%">Rider</th><th>What we worked on / how it went</th></tr>'
                + "".join(f"<tr style='height:62pt'><td>{d}</td><td></td><td></td><td></td><td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
                + two(box("Goals this week", lines(6)), box("Turnout & rest", lines(6))) + '</div>')
    feed = ('<div class="pg"><div class="sub"><h1>Feed Chart</h1><span>Pin this in the feed room</span></div><table><tr><th style="width:24%">Feed</th><th style="text-align:center">Morning</th><th style="text-align:center">Lunch</th><th style="text-align:center">Evening</th><th style="text-align:center">Night</th></tr>'
            + "".join("<tr style='height:46pt'><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(9)) + '</table>' + two(box("Hay / haylage", lab("Type & amount", 2) + lab("Soaked?", 1)), box("Water & salt", lines(3)))
            + lab("Feed stock & order dates", 7) + '</div>')
    costs = ('<div class="pg"><div class="sub"><h1>Horse Costs</h1><span>Month: ______________</span></div>' + tbl(["Date", "Item", "Category", "Amount"], ["13%", "", "22%", "14%"], 26, 22)
             + row(box("Livery", lines(1)), box("Feed & bedding", lines(1)), box("Vet & farrier", lines(1)), box("Total", lines(1))) + '</div>')
    comp = ('<div class="pg"><div class="sub"><h1>Shows & Lessons</h1><span></span></div>' + tbl(["Date", "Event / instructor", "Class / focus", "Result", "Notes"], ["12%", "24%", "18%", "12%", ""], 20, 30) + '</div>')
    return [profile, health, farrier, exercise, exercise, feed, costs, comp]

def music():
    goals = ('<div class="pg"><div class="sub"><h1>My Music Goals</h1><span>Instrument: ______________</span></div>' + row(box("Teacher", lines(1), 2), box("Lesson day & time", lines(1)))
             + two(lab("Long-term goals (this year)", 8), lab("Pieces I want to learn", 8)) + two(lab("Exams / performances coming up", 6), lab("Skills to work on", 6))
             + box("Repertoire", tbl(["Piece", "Composer / artist", "Started", "Status"], ["", "26%", "14%", "16%"], 8, 22)) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Practice Log</h1><span>Week of: ______________</span></div><table><tr><th style="width:11%">Day</th><th style="width:9%">Mins</th><th style="width:20%">Warm-up / technique</th><th style="width:24%">Pieces</th><th>How it went</th></tr>'
            + "".join(f"<tr style='height:56pt'><td>{d}</td><td></td><td></td><td></td><td></td></tr>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]) + '</table>'
            + row(box("Total minutes", lines(1)), box("Days practised", lines(1)), box("Teacher's initials", lines(1))) + two(lab("Lesson notes", 6), lab("Focus for next week", 6)) + '</div>')
    session = ('<div class="pg"><div class="sub"><h1>Practice Session Planner</h1><span>Date: ______________</span></div>' + row(box("Time available", lines(1)), box("Main goal today", lines(1), 2))
               + '<table><tr><th style="width:22%">Block</th><th style="width:10%">Mins</th><th>What exactly</th><th style="width:10%">Done</th></tr>' + "".join(f"<tr style='height:40pt'><td>{b}</td><td></td><td></td><td></td></tr>" for b in ["Warm-up", "Scales / technique", "Sight-reading", "Piece 1: tricky bar", "Piece 2", "Ear / theory", "Play for fun"]) + '</table>'
               + box("How did it feel?", scale("hard", "easy")) + lab("Breakthroughs & problems", 5) + '</div>')
    tracker = ('<div class="pg"><div class="sub"><h1>Practice Streak</h1><span>Year: ______</span></div><div class="small">Shade a square for each day you practise. Write the minutes inside if you like.</div><table style="table-layout:fixed;margin-top:4pt"><tr><th style="width:9%"></th>'
               + "".join(f"<th style='text-align:center;font-size:7pt'>{i}</th>" for i in range(1, 32)) + '</tr>'
               + "".join(f"<tr style='height:40pt'><td style='font-size:8pt'>{m}</td>" + "<td></td>" * 31 + "</tr>" for m in ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]) + '</table>'
               + row(box("Longest streak", lines(1)), box("Total hours", lines(1)), box("Reward", lines(1))) + '</div>')
    scales = ('<div class="pg"><div class="sub"><h1>Scales & Technique Tracker</h1><span>Tick when you can play it cleanly</span></div><table><tr><th style="width:20%">Scale / exercise</th><th style="text-align:center">Slow</th><th style="text-align:center">Medium</th><th style="text-align:center">Fast</th><th style="text-align:center">Memorised</th><th style="width:16%">Tempo (bpm)</th></tr>'
              + "".join(f"<tr style='height:29pt'><td>{s}</td>" + "<td></td>" * 5 + "</tr>" for s in ["C major", "G major", "D major", "A major", "E major", "F major", "B♭ major", "E♭ major", "A minor", "E minor", "D minor", "B minor", "Chromatic", "Arpeggios", "", "", "", "", "", "", "", ""]) + '</table></div>')
    repert = ('<div class="pg"><div class="sub"><h1>Piece Breakdown</h1><span>Piece: ______________</span></div>' + row(box("Composer", lines(1)), box("Target tempo", lines(1)), box("Performance date", lines(1)))
              + '<table><tr><th style="width:16%">Section / bars</th><th>Problem</th><th style="width:22%">Fix / exercise</th><th style="width:12%">Tempo now</th><th style="width:9%">✓</th></tr>' + "".join("<tr style='height:35pt'><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(14)) + '</table>'
              + lab("Musical ideas: dynamics, mood, story", 6) + '</div>')
    perform = ('<div class="pg"><div class="sub"><h1>Performances & Exams</h1><span></span></div>' + tbl(["Date", "Event / exam", "Pieces played", "Result / mark", "How I felt"], ["12%", "22%", "", "14%", "16%"], 18, 32) + '</div>')
    return [goals, week, week, session, tracker, scales, repert, perform]

PRODUCTS = [("End-of-Life-Wishes-Planner", "#495057", "#f1f3f5", wishes), ("Homebrew-Beer-Log", "#c77c02", "#fff9db", homebrew), ("Sourdough-Baking-Journal", "#a0522d", "#fbf1ea", sourdough),
            ("Horse-Care-Log", "#5c7cfa", "#edf2ff", horse), ("Music-Practice-Journal", "#be4bdb", "#f8f0fc", music)]
