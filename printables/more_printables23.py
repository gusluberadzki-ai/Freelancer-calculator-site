# Round 29 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def hosting():
    plan = ('<div class="pg"><div class="sub"><h1>Holiday Dinner Planner</h1><span>Occasion: ______________</span></div>' + row(box("Date", lines(1)), box("Time guests arrive", lines(1)), box("Dinner served", lines(1)), box("Budget", lines(1)))
            + box("Guest list", tbl(["Guest", "RSVP ✓", "Dietary needs / allergies", "Bringing", "Staying over?"], ["24%", "9%", "", "20%", "12%"], 14, 22), extra="flex:none")
            + two(box("Table & seating", lab("Chairs needed", 1) + lab("Table setting", 1) + lab("Kids' table", 1) + lab("Borrow / hire", 2)), box("Jobs for helpers", tbl(["Who", "Job"], ["35%", ""], 6, 18)))
            + lab("Notes", 4) + '</div>')
    menu = ('<div class="pg"><div class="sub"><h1>Menu</h1><span></span></div>' + "".join(box(c, tbl(["Dish", "Recipe from", "Make ahead?", "Serves", "Diet (V / GF / DF)"], ["32%", "22%", "13%", "10%", ""], n, 22), extra="flex:none") for c, n in [("Drinks & nibbles", 3), ("Starters", 3), ("Main & sides", 6), ("Desserts", 3)])
            + two(box("Drinks", items(["Wine / beer", "Soft drinks", "Something festive", "Hot drinks", "Ice", ""])), box("Leftover plans", lines(6))) + '</div>')
    shop = ('<div class="pg"><div class="sub"><h1>Shopping List</h1><span>Order / shop by: ______</span></div>' + row(box("Meat, fish & mains", items([""] * 14)), box("Fruit & veg", items([""] * 14)), box("Dairy & chilled", items([""] * 14)))
            + row(box("Cupboard & baking", items([""] * 14)), box("Drinks", items([""] * 14)), box("Table & extras", items(["Napkins", "Candles", "Crackers / favours", "Foil & cling film", "Bin bags", "", "", "", "", "", "", "", "", ""])))
            + row(box("Order collected / delivered", lines(1)), box("Spent", lines(1)), box("Budget left", lines(1))) + '</div>')
    ahead = ('<div class="pg"><div class="sub"><h1>Countdown</h1><span></span></div>' + "".join(box(t, items(xs), extra="flex:none") for t, xs in [
        ("2–3 weeks before", ["Confirm guests and diets", "Plan menu", "Order the turkey / main", "Check plates, glasses, chairs", "Make and freeze anything you can"]),
        ("1 week before", ["Big shop for non-perishables", "Plan fridge space", "Defrost timetable for frozen meat", "Clean the house", "Iron tablecloth"]),
        ("2 days before", ["Fresh food shop", "Make desserts and sauces", "Prep veg", "Chill drinks"]),
        ("The day before", ["Set the table", "Final tidy", "Write cooking timeline", "Get a good night's sleep!"])])
             + lab("Notes", 9) + '</div>')
    timeline = ('<div class="pg"><div class="sub"><h1>Cooking Timeline</h1><span>Dinner at: ______</span></div><div class="small">Work back from dinner time. Write what goes in or comes out of the oven, hob and fridge.</div>'
                + '<table style="margin-top:6pt"><tr><th style="width:12%">Time</th><th>Oven</th><th>Hob</th><th>Other / prep</th><th style="width:8%">✓</th></tr>' + "<tr style='height:25pt'><td></td><td></td><td></td><td></td><td></td></tr>" * 22 + '</table>'
                + row(box("Oven temperature notes", lines(2)), box("Resting & carving", lines(2))) + '</div>')
    memories = ('<div class="pg"><div class="sub"><h1>After the Day</h1><span>Year: ______</span></div>' + two(box("Who came", lines(7)), box("Photo", '<div style="height:120pt"></div>'))
                + two(lab("Dishes everyone loved", 5), lab("What I'd change next time", 5)) + two(lab("Funny moments", 5), lab("Thank-you notes to send", 5)) + lab("Recipe tweaks to remember", 6) + '</div>')
    return [plan, menu, shop, ahead, timeline, memories]

def cat():
    prof = ('<div class="pg"><div class="sub"><h1>My Cat</h1><span></span></div><div style="display:flex;gap:10pt"><div class="box" style="width:140pt;height:150pt;text-align:center;color:#bbb;font-size:9pt">photo</div><div style="flex:1">'
            + row(box("Name", lines(1)), box("Nicknames", lines(1))) + row(box("Breed / colour", lines(1)), box("Sex / neutered", lines(1))) + row(box("Birthday / gotcha day", lines(1)), box("Microchip no.", lines(1))) + '</div></div>'
            + two(box("Vet", lab("Practice", 1) + lab("Phone", 1) + lab("Emergency vet", 1) + lab("Insurance & policy no.", 1)), box("Food", lab("Brand & type", 1) + lab("Amount per day", 1) + lab("Treats allowed", 1) + lab("Can't eat", 1)))
            + two(lab("Personality & quirks", 7), lab("Favourite toys & spots", 7)) + lab("Cat sitter notes (routine, where things are)", 10) + '</div>')
    health = ('<div class="pg"><div class="sub"><h1>Health Record</h1><span></span></div>' + box("Vaccinations", tbl(["Date", "Vaccine", "Vet", "Next due"], ["16%", "", "22%", "16%"], 5, 22), extra="flex:none")
              + two(box("Flea treatment", tbl(["Date", "Product", "Next"], ["28%", "", "28%"], 6, 18)), box("Worming", tbl(["Date", "Product", "Next"], ["28%", "", "28%"], 6, 18)))
              + box("Vet visits", tbl(["Date", "Reason", "What the vet said", "Cost"], ["13%", "22%", "", "11%"], 7, 26), extra="flex:none") + lab("Medicines & allergies", 4) + '</div>')
    weight = ('<div class="pg"><div class="sub"><h1>Weight & Wellbeing</h1><span></span></div>' + tbl(["Date", "Weight", "Eating", "Drinking", "Litter normal ✓", "Coat & energy", "Notes"], ["12%", "10%", "11%", "11%", "11%", "14%", ""], 18, 24)
              + two(box("Signs to call the vet", items(["Not eating for 24 hours", "Straining in the litter tray", "Hiding more than usual", "Vomiting a lot", "Breathing fast", "Sudden weight change"])), box("Dental & grooming", tbl(["Date", "Done"], ["35%", ""], 6, 18))) + '</div>')
    def month():
        return ('<div class="pg"><div class="sub"><h1>Monthly Care Tracker</h1><span>Month: ______</span></div><table><tr><th style="width:24%">Task</th>' + "".join(f"<th style='font-size:7pt;padding:1pt'>{i}</th>" for i in range(1, 32)) + '</tr>'
                + "".join(f"<tr style='height:33pt'><td>{t}</td>" + "<td></td>" * 31 + "</tr>" for t in ["Breakfast", "Dinner", "Fresh water", "Litter scooped", "Play time", "Brushing", "Medicine", "Litter changed", "Claws checked", "Cuddles ♥", "", ""]) + '</table>'
                + two(lab("Notes this month", 9), lab("Things to buy", 9)) + '</div>')
    sit = ('<div class="pg"><div class="sub"><h1>Cat Sitter Sheet</h1><span>Dates: ______</span></div>' + row(box("My phone", lines(1)), box("Back-up contact", lines(1)), box("Vet", lines(1)))
           + two(box("Daily routine", tbl(["Time", "What"], ["25%", ""], 7, 20)), box("Where things are", lab("Food & treats", 1) + lab("Litter & bags", 1) + lab("Carrier", 1) + lab("First aid", 1) + lab("Spare key", 1)))
           + two(box("Please don't", items(["Let them outside", "Feed human food", "", "", ""])), box("Hiding spots", lines(5)))
           + box("Visit log", tbl(["Date", "Time", "Ate", "Litter", "Notes"], ["14%", "12%", "10%", "10%", ""], 7, 22), extra="flex:none") + '</div>')
    mem = ('<div class="pg"><div class="sub"><h1>Memories</h1><span></span></div>' + row(box("Photo", '<div style="height:150pt"></div>'), box("Photo", '<div style="height:150pt"></div>'))
           + tbl(["Date", "Milestone or funny moment"], ["16%", ""], 12, 26) + lab("Why I love this cat", 5) + '</div>')
    return [prof, health, weight, month(), month(), sit, mem]

def abroad():
    over = ('<div class="pg"><div class="sub"><h1>Moving Abroad Planner</h1><span>Moving date: ______________</span></div>' + row(box("From", lines(1)), box("To", lines(1)), box("Reason (job, study, family)", lines(1)))
            + row(box("Who's moving", lines(2)), box("Pets", lines(2))) + box("Big decisions", tbl(["Decision", "Options", "Decided ✓"], ["30%", "", "14%"], 6, 24), extra="flex:none")
            + two(box("Budget", tbl(["Item", "Estimate", "Actual"], ["44%", "28%", ""], 1, 0).replace("<tr style='height:0pt'><td></td><td></td><td></td></tr>", "").replace("</table>", "".join(f"<tr style='height:18pt'><td>{c}</td><td></td><td></td></tr>" for c in ["Visa & permits", "Flights", "Shipping / removals", "Temporary housing", "Deposit & first rent", "Pet travel", "Car / transport", "Setting up home", "Emergency fund", "Total"]) + "</table>")),
                  box("Key dates", tbl(["Date", "What"], ["30%", ""], 10, 18))) + lab("Notes", 9) + '</div>')
    def tl(title_, groups):
        return (f'<div class="pg"><div class="sub"><h1>{title_}</h1><span></span></div>' + "".join(box(t, items(xs + [""]), extra="flex:none") for t, xs in groups) + lab("Notes", 5) + '</div>')
    t1 = tl("Countdown: 6 to 2 Months", [("6 months before", ["Research visa rules and apply", "Check passports are valid", "Research cost of living & areas", "Talk to employer / school", "Look into healthcare & insurance"]),
                                          ("4 months before", ["Decide what to ship, sell, store", "Get removal quotes", "Give notice on rental / plan to sell", "Research schools", "Check driving licence rules"]),
                                          ("2 months before", ["Book flights", "Book temporary housing", "Pet vaccines & paperwork", "Tell bank you're moving", "Sort phone plan"])])
    t2 = tl("Countdown: Last Month & Arrival", [("Last month", ["Cancel or transfer utilities", "Redirect post", "Get medical & dental records", "Prescriptions to last", "Sell car / furniture", "Tax: tell the authorities you're leaving"]),
                                                ("Last week", ["Pack suitcases (essentials box)", "Copies of documents in the cloud", "Cash in new currency", "Say goodbyes"]),
                                                ("First weeks after arrival", ["Register address / residence", "Open local bank account", "Get local SIM", "Register with a doctor", "Tax / social security number", "Explore the neighbourhood"])])
    docs = ('<div class="pg"><div class="sub"><h1>Documents Checklist</h1><span></span></div><table><tr><th style="width:36%">Document</th><th style="width:12%">Have ✓</th><th style="width:14%">Copy ✓</th><th>Expires / notes</th></tr>'
            + "".join(f"<tr style='height:29pt'><td>{d}</td><td></td><td></td><td></td></tr>" for d in ["Passports", "Visas / residence permits", "Birth certificates", "Marriage certificate", "Job offer / contract", "Degree & school certificates", "Driving licence (+ international permit)", "Medical records & vaccinations", "Prescriptions", "Insurance policies", "Bank statements", "Tax records", "Pet passport & vet records", "Lease / property papers", "Kids' school records", "", "", ""]) + '</table>'
            + lab("Where originals are kept", 7) + '</div>')
    pack = ('<div class="pg"><div class="sub"><h1>Ship, Sell, Store or Give</h1><span></span></div><table style="margin-top:4pt"><tr><th>Ship</th><th>Sell</th><th>Store</th><th>Give away / bin</th></tr>' + "<tr style='height:21pt'><td></td><td></td><td></td><td></td></tr>" * 27 + '</table>'
            + two(box("Suitcase essentials", items(["Documents folder", "Chargers & adapters", "Medicines", "Clothes for 2 weeks", "Laptop", "Comfort items for kids"])), box("Removals", lab("Company", 1) + lab("Pick-up date", 1) + lab("Arrival estimate", 1) + lab("Insurance ref", 1))) + '</div>')
    contacts = ('<div class="pg"><div class="sub"><h1>New Country Contacts</h1><span></span></div>' + tbl(["Who", "Name", "Phone", "Email / address"], ["22%", "24%", "18%", ""], 1, 0).replace("<tr style='height:0pt'><td></td><td></td><td></td><td></td></tr>", "")
                .replace("</table>", "".join(f"<tr style='height:24pt'><td>{c}</td><td></td><td></td><td></td></tr>" for c in ["Embassy / consulate", "Employer / HR", "Landlord / agent", "Relocation agent", "Bank", "Doctor", "School", "Emergency number", "Neighbour", "", ""]) + "</table>")
                + two(lab("Useful phrases to learn", 10), lab("First impressions & things to explore", 10)) + '</div>')
    return [over, t1, t2, docs, pack, contacts]

def yoga():
    me = ('<div class="pg"><div class="sub"><h1>My Yoga Practice</h1><span>Started: ______</span></div>' + row(box("Style(s) I practise", lines(1)), box("Teacher / studio", lines(1)), box("Sessions per week goal", lines(1)))
          + two(lab("Why I practise", 5), lab("What I want to work on", 5)) + box("Body notes (injuries, tight spots, things to avoid)", lines(4), extra="flex:none")
          + box("Poses I'm working towards", tbl(["Pose", "Started", "Progress notes", "Got it! ✓"], ["26%", "14%", "", "12%"], 11, 26), extra="flex:none") + '</div>')
    def log():
        return ('<div class="pg"><div class="sub"><h1>Practice Log</h1><span>Week of: ______</span></div>'
                + "".join(f'<div class="box" style="margin-top:5pt"><div style="display:flex;justify-content:space-between"><b>{d}</b><span class="small">Minutes: ____  Style: __________  Class / home</span></div><div class="cols"><div>{lab("Focus & poses", 2)}</div><div>{lab("How I felt (before → after)", 2)}</div></div></div>' for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</div>')
    def seq():
        return ('<div class="pg"><div class="sub"><h1>My Sequence</h1><span>Name: ______________</span></div>' + row(box("Length", lines(1)), box("Level", lines(1)), box("Focus", lines(1)))
                + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6pt;margin-top:6pt;flex:1">' + "".join(f'<div class="box" style="display:flex;flex-direction:column"><b style="color:var(--c)">{i}</b><div style="flex:1"></div><div class="small">Pose: ___________</div><div class="small">Breaths / time: ___</div></div>' for i in range(1, 17)) + '</div>'
                + lab("Cues & modifications", 3) + '</div>')
    habit = ('<div class="pg"><div class="sub"><h1>30-Day Practice Tracker</h1><span>Month: ______</span></div>' + '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6pt;margin-top:6pt;flex:1">'
             + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-between"><b style="color:var(--c)">Day {i}</b><div class="small">☐ practised · ___ min</div></div>' for i in range(1, 31)) + '</div>'
             + row(box("Total minutes", lines(1)), box("Favourite session", lines(1), 2)) + two(lab("What changed this month", 4), lab("Next month's intention", 4)) + '</div>')
    class_ = ('<div class="pg"><div class="sub"><h1>Class Notes</h1><span></span></div>' + "".join(f'<div class="box" style="margin-top:6pt"><div style="display:flex;justify-content:space-between"><b>Class</b><span class="small">Date: ______  Teacher: ____________  Style: ________</span></div><div class="cols"><div>{lab("Poses & cues to remember", 4)}</div><div>{lab("Themes, quotes, how I felt", 4)}</div></div></div>' for _ in range(4)) + '</div>')
    breath = ('<div class="pg"><div class="sub"><h1>Breath & Meditation</h1><span></span></div>' + tbl(["Date", "Technique (e.g. box breathing)", "Minutes", "Before", "After", "Notes"], ["11%", "26%", "9%", "10%", "10%", ""], 18, 26)
              + two(box("Techniques to try", items(["Box breathing", "Alternate nostril", "Ocean breath", "4-7-8 breathing", "Body scan", "Loving kindness"])), lab("Reflections", 7)) + '</div>')
    return [me, log(), log(), seq(), seq(), habit, class_, breath]

def photo():
    gear = ('<div class="pg"><div class="sub"><h1>Photography Journal</h1><span>Photographer: ______________</span></div>' + box("My gear", tbl(["Item", "Model", "Bought", "Serial no.", "Notes"], ["18%", "26%", "12%", "18%", ""], 1, 0).replace("<tr style='height:0pt'><td></td><td></td><td></td><td></td><td></td></tr>", "")
            .replace("</table>", "".join(f"<tr style='height:22pt'><td>{c}</td><td></td><td></td><td></td><td></td></tr>" for c in ["Camera", "Lens", "Lens", "Lens", "Flash", "Tripod", "Filters", "Memory cards", "Bag", ""]) + "</table>"), extra="flex:none")
            + two(lab("What I love to shoot", 7), lab("Skills to learn this year", 7)) + two(box("Settings cheat sheet", '<div class="small" style="margin-top:4pt;line-height:1.7">Aperture: f/1.8 blurry background · f/8 landscapes<br>Shutter: 1/500 freeze action · 1/30 handheld limit<br>ISO: as low as the light allows</div>' + lines(2)), lab("Photographers who inspire me", 5)) + '</div>')
    def shots():
        return ('<div class="pg"><div class="sub"><h1>Shot Log</h1><span>Date: ______  Place: ______________</span></div>' + row(box("Light / weather", lines(1)), box("Theme / goal", lines(1), 2))
                + tbl(["#", "Subject", "Lens", "Aperture", "Shutter", "ISO", "Notes / keeper ★"], ["5%", "24%", "12%", "10%", "10%", "8%", ""], 18, 24)
                + two(lab("What worked", 4), lab("Try next time", 4)) + '</div>')
    walk = ('<div class="pg"><div class="sub"><h1>Photo Walk Plan</h1><span></span></div>' + row(box("Location", lines(1), 2), box("Date", lines(1)), box("Golden hour", lines(1)))
            + two(box("Shot list", items([""] * 12)), box("Packing list", items(["Camera & charged batteries", "Lenses", "Memory cards (empty)", "Tripod", "Lens cloth", "Rain cover", "Snacks & water", "Phone / map", "", "", "", ""])))
            + box("Map / sketch of spots", '<div style="height:150pt"></div>', extra="flex:none") + lab("Notes", 4) + '</div>')
    challenge = ('<div class="pg"><div class="sub"><h1>52-Week Photo Challenge</h1><span>Year: ______</span></div>' + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4pt;margin-top:6pt;flex:1">'
                 + "".join(f'<div class="box" style="padding:3pt 5pt"><b style="color:var(--c);font-size:8pt">Week {i + 1}</b> <span style="font-size:8pt">{t}</span> <span class="small">☐</span></div>' for i, t in enumerate(
                     ["Self-portrait", "Shadows", "Red", "Reflections", "Close-up", "Leading lines", "Black & white", "Window light", "Street", "Pattern", "Motion blur", "Golden hour", "Food", "Water", "Symmetry", "Silhouette",
                      "Texture", "Pet", "Minimal", "Night", "Doors", "Hands", "Sky", "Old & new", "Framing", "Low angle", "Bird's eye", "Candid", "Rule of thirds", "Bokeh", "Green", "Architecture",
                      "Flowers", "Fog / mist", "Light trails", "Hometown", "Breakfast", "Something blue", "Contrast", "Negative space", "Wildlife", "Long exposure", "Portrait", "Curves", "Circles", "Rain",
                      "Festive", "One lens only", "Abstract", "Stranger", "Favourite place", "Best of the year"])) + '</div></div>')
    edit = ('<div class="pg"><div class="sub"><h1>Editing & Sharing Log</h1><span></span></div>' + tbl(["Photo / file", "Edits (crop, exposure, colour)", "Preset", "Shared where", "Likes / feedback", "Print? ✓"], ["18%", "", "12%", "15%", "14%", "9%"], 18, 26)
            + two(box("Backup routine", items(["Copy cards to computer", "Second backup (drive / cloud)", "Delete rejects", "Keywords & folders", "Format cards in camera", ""])), lab("Prints & projects", 6)) + '</div>')
    return [gear, shots(), shots(), shots(), walk, challenge, edit]

PRODUCTS = [("Holiday-Dinner-Planner", "#c92a2a", "#fff5f5", hosting), ("Cat-Care-Journal", "#f08c00", "#fff9db", cat), ("Moving-Abroad-Planner", "#1c7ed6", "#e7f5ff", abroad),
            ("Yoga-Practice-Journal", "#0ca678", "#e6fcf5", yoga), ("Photography-Journal", "#495057", "#f1f3f5", photo)]
