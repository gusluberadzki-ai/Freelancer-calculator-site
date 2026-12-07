# Round 27 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def coparent():
    info = ('<div class="pg"><div class="sub"><h1>Co-Parenting Plan</h1><span>Agreed on: ______________</span></div>' + two(box("Parent A", lab("Name", 1) + lab("Phone", 1) + lab("Address", 2)), box("Parent B", lab("Name", 1) + lab("Phone", 1) + lab("Address", 2)))
            + box("Children", tbl(["Name", "Birthday", "School / nursery", "Doctor", "Allergies / medicines"], ["20%", "13%", "22%", "17%", ""], 4, 24))
            + two(box("How we communicate", items(["Shared calendar / app: ________", "Messages about the children only", "Reply within ____ hours", "Urgent: phone call", "No messages through the children", ""])), box("Handovers", lab("Usual place", 1) + lab("Usual times", 1) + lab("Who drives", 1) + lab("If someone is late", 1)))
            + lab("Things we agree on (bedtimes, screens, phones, discipline)", 6) + '</div>')
    def month():
        return ('<div class="pg"><div class="sub"><h1>Parenting Time Calendar</h1><span>Month: ______________</span></div><div class="small">Colour each day: one colour for Parent A, another for Parent B. Mark handovers with an arrow ↔.</div>'
                + '<table style="margin-top:6pt"><tr>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>' + ("<tr style='height:70pt'>" + "<td style='vertical-align:top;font-size:7pt;color:#aaa'>__</td>" * 7 + "</tr>") * 6 + '</table>'
                + row(box("Key", '<div class="small" style="margin-top:4pt">☐ Parent A ☐ Parent B ☐ Shared / holiday</div>'), box("Nights this month", lab("Parent A", 1) + lab("Parent B", 1))) + lab("Changes agreed this month", 3) + '</div>')
    holidays = ('<div class="pg"><div class="sub"><h1>Holidays & Special Days</h1><span>Year: ______</span></div>' + tbl(["Occasion", "Date(s)", "With", "Handover time & place", "Notes"], ["22%", "16%", "14%", "22%", ""], 19, 28)
                + two(box("Birthdays", lines(5)), box("Travel abroad: agree in writing", items(["Dates & destination shared", "Passports", "Consent letter", "Contact while away", "", ""]))) + '</div>')
    expenses = ('<div class="pg"><div class="sub"><h1>Shared Expenses</h1><span>Split: ____ % / ____ %</span></div>' + tbl(["Date", "What", "Paid by", "Amount", "Other parent owes", "Settled ✓"], ["11%", "31%", "13%", "13%", "17%", ""], 25, 24)
                + row(box("Total paid by A", lines(1)), box("Total paid by B", lines(1)), box("Balance", lines(1))) + '</div>')
    def handover():
        return ('<div class="pg"><div class="sub"><h1>Handover Notes</h1><span></span></div><div class="small">Pass this sheet with the children so both homes stay in the loop.</div>'
                + "".join(f'<div class="box" style="margin-top:6pt"><div style="display:flex;justify-content:space-between"><b>Handover</b><span class="small">Date: ________  From: ________ To: ________</span></div><div class="cols"><div>{lab("Sleep, food & mood", 2)}</div><div>{lab("Medicines given", 2)}</div></div><div class="cols"><div>{lab("School / homework / events", 2)}</div><div>{lab("Packed: clothes, kit, comfort items", 2)}</div></div></div>' for _ in range(4)) + '</div>')
    log = ('<div class="pg"><div class="sub"><h1>Communication Log</h1><span></span></div><div class="small">A calm, factual record of important conversations and decisions.</div>'
           + tbl(["Date", "How (call / text / email)", "About", "What was agreed", "Follow-up"], ["11%", "16%", "20%", "", "15%"], 23, 30) + '</div>')
    return [info, month(), month(), holidays, expenses, handover(), handover(), log]

def novel():
    idea = ('<div class="pg"><div class="sub"><h1>Novel Planner</h1><span>Started: ______________</span></div>' + row(box("Working title", lines(1), 3), box("Genre", lines(1)), box("Target words", lines(1)))
            + box("One-sentence pitch", '<div class="small">When [character] [inciting incident], they must [goal] or else [stakes].</div>' + lines(2), extra="flex:none")
            + two(lab("What the story is really about (theme)", 4), lab("Books it's like", 4)) + two(lab("Why I want to write it", 4), lab("Ideal reader", 4)) + lab("Blurb draft", 10) + '</div>')
    def character():
        return ('<div class="pg"><div class="sub"><h1>Character Profile</h1><span></span></div><div style="display:flex;gap:10pt"><div class="box" style="width:150pt;height:150pt;text-align:center;color:#bbb;font-size:9pt">sketch / photo</div><div style="flex:1">'
                + row(box("Name", lines(1)), box("Age", lines(1))) + row(box("Role in story", lines(1)), box("Job", lines(1))) + '</div></div>'
                + two(lab("Appearance & voice", 4), lab("Personality & habits", 4)) + two(lab("Wants (outer goal)", 3), lab("Needs (inner change)", 3)) + two(lab("Biggest fear / flaw", 3), lab("Backstory wound", 3)) + lab("How they change by the end", 4) + '</div>')
    structure = ('<div class="pg"><div class="sub"><h1>Plot Structure</h1><span>Three acts</span></div>' + "".join(box(f"{t}", f'<div class="small">{h}</div>' + lines(3)) for t, h in [
        ("Opening image", "Who is the hero before the story starts?"), ("Inciting incident (~10%)", "What knocks their world off balance?"), ("Turning point into Act 2 (~25%)", "The choice they can't take back."),
        ("Midpoint (~50%)", "A twist or reveal that raises the stakes."), ("All is lost (~75%)", "The lowest point."), ("Climax", "The final confrontation."), ("Resolution", "How the world and the hero have changed.")]) + '</div>')
    world = ('<div class="pg"><div class="sub"><h1>Setting & World</h1><span></span></div>' + two(lab("Time & place", 4), lab("Rules of this world", 4)) + box("Key locations", tbl(["Place", "What happens there", "Sensory details"], ["24%", "38%", ""], 7, 30), extra="flex:none")
             + two(lab("Culture, politics, history", 9), lab("Words & names to keep consistent", 9)) + '</div>')
    chapters = ('<div class="pg"><div class="sub"><h1>Chapter Outline</h1><span>Page ____</span></div><table><tr><th style="width:7%">Ch.</th><th style="width:15%">POV</th><th>What happens</th><th style="width:16%">Purpose</th><th style="width:9%">Words</th><th style="width:8%">Done</th></tr>'
                + "".join(f"<tr style='height:32pt'><td style='text-align:center'></td><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(23)) + '</table></div>')
    tracker = ('<div class="pg"><div class="sub"><h1>Word Count Tracker</h1><span>Goal: ________ words by ________</span></div><div class="small">Write the day\'s words in each box. Colour the bar as you pass each 10%.</div>'
               + '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:4pt;margin-top:6pt">' + "".join(f'<div style="border:1pt solid #ccc;border-radius:4pt;height:50pt;padding:2pt 4pt;font-size:7pt;color:#aaa">Day {i}</div>' for i in range(1, 50)) + '</div>'
               + '<div style="display:flex;gap:2pt;margin-top:10pt">' + "".join(f'<div style="flex:1;height:26pt;border:1.5pt solid var(--c);text-align:center;font-size:8pt;padding-top:7pt">{i * 10}%</div>' for i in range(1, 11)) + '</div>'
               + two(box("Best writing time & place", lines(3)), box("Rewards at milestones", lines(3))) + '</div>')
    revision = ('<div class="pg"><div class="sub"><h1>Revision Checklist</h1><span>Draft ____</span></div>' + two(box("Big picture", items(["Does the opening hook?", "Is the goal clear by chapter 3?", "Stakes rise through the middle", "Every subplot pays off", "Ending answers the main question", "Character changes are earned"])), box("Line level", items(["Cut filler words", "Vary sentence length", "Show, don't tell (key scenes)", "Dialogue sounds natural", "Check names & timeline", "Read it aloud"])))
                + box("Beta reader feedback", tbl(["Reader", "Loved", "Confused by", "Fix?"], ["18%", "", "", "12%"], 6, 30)) + lab("Next draft priorities", 6) + '</div>')
    return [idea, character(), character(), character(), structure, world, chapters, chapters, tracker, revision]

def iep():
    profile = ('<div class="pg"><div class="sub"><h1>All About My Child</h1><span>Updated: ______________</span></div><div style="display:flex;gap:10pt"><div class="box" style="width:130pt;height:140pt;text-align:center;color:#bbb;font-size:9pt">photo</div><div style="flex:1">'
               + row(box("Name", lines(1)), box("Date of birth", lines(1))) + row(box("School & year", lines(1)), box("Diagnosis / needs", lines(1))) + '</div></div>'
               + two(lab("Strengths & interests", 5), lab("What helps them learn", 5)) + two(lab("Challenges", 5), lab("Signs they're overwhelmed & what calms them", 5)) + lab("Communication: how they tell you what they need", 6) + lab("Favourite things &amp; rewards", 5) + '</div>')
    team = ('<div class="pg"><div class="sub"><h1>Support Team Contacts</h1><span></span></div>' + tbl(["Role", "Name", "Phone / email", "Notes"], ["22%", "22%", "26%", ""], 0) + '<table>'
            + "".join(f"<tr style='height:34pt'><td style='width:22%'><b>{x}</b></td><td style='width:22%'></td><td style='width:26%'></td><td></td></tr>" for x in ["Class teacher", "SENCO / case manager", "Teaching assistant", "Head teacher", "Speech therapist", "Occupational therapist", "Psychologist", "Paediatrician", "GP / doctor", "Social worker", "Advocate", "Other"]) + '</table>'
            + lab("Notes", 5) + '</div>')
    def meeting():
        return ('<div class="pg"><div class="sub"><h1>Meeting Prep & Notes</h1><span>Date: ______  Type: ______</span></div>' + two(box("Before the meeting", items(["Read last plan & reports", "List my top 3 concerns", "Bring work samples", "Ask for a draft in advance", "Bring a support person", "Ask how progress is measured"])), box("My top concerns", lines(6)))
                + box("Who attended", lines(2), extra="flex:none") + two(lab("What was discussed", 6), lab("What was agreed", 6)) + box("Actions", tbl(["Action", "Who", "By when"], ["", "22%", "16%"], 4, 22)) + '</div>')
    goals = ('<div class="pg"><div class="sub"><h1>Goals & Progress</h1><span>Plan dates: ______ to ______</span></div>' + tbl(["Goal", "How it's measured", "Support / service", "Term 1", "Term 2", "Term 3"], ["26%", "18%", "18%", "", "", ""], 10, 58)
             + box("Progress key", '<div class="small" style="margin-top:3pt">✓ achieved · ↑ progressing · → no change · ↓ going backwards</div>') + '</div>')
    services = ('<div class="pg"><div class="sub"><h1>Services & Accommodations</h1><span></span></div>' + box("Services", tbl(["Service", "How often", "Minutes", "By whom", "Started", "Happening? ✓"], ["24%", "14%", "11%", "18%", "13%", ""], 7, 26))
                + box("Accommodations", items(["Extra time on tests", "Seat near the front", "Movement breaks", "Visual timetable", "Quiet space", "Reduced homework", "Use of laptop", "Instructions in writing"]), extra="flex:none")
                + lab("Things that aren't happening as agreed", 8) + '</div>')
    comms = ('<div class="pg"><div class="sub"><h1>Communication Log</h1><span></span></div><div class="small">Keep a record of every call, email and meeting with dates.</div>'
             + tbl(["Date", "With", "How", "Summary", "Follow-up needed"], ["11%", "17%", "11%", "", "18%"], 23, 30) + '</div>')
    behaviour = ('<div class="pg"><div class="sub"><h1>Behaviour & Incident Log</h1><span></span></div>' + tbl(["Date & time", "Where", "What happened before", "What happened", "What helped", "School told? ✓"], ["13%", "12%", "20%", "", "18%", "10%"], 18, 36) + '</div>')
    return [profile, team, meeting(), meeting(), goals, services, comms, behaviour]

def themepark():
    plan = ('<div class="pg"><div class="sub"><h1>Theme Park Trip Planner</h1><span></span></div>' + row(box("Park(s)", lines(1), 2), box("Dates", lines(1)), box("Travellers", lines(1)))
            + two(box("Booked", items(["Park tickets", "Hotel", "Flights / travel", "Parking", "Fast pass / express", "Dining reservations", "Travel insurance", "Pet sitter"])), box("Confirmation numbers", lines(8)))
            + box("Budget", tbl(["Item", "Estimate", "Actual"], ["50%", "", ""], 0) + '<table>' + "".join(f"<tr style='height:22pt'><td style='width:50%'>{x}</td><td></td><td></td></tr>" for x in ["Tickets", "Hotel", "Travel", "Food & drink", "Souvenirs", "Extras (photos, express)", "Total"]) + '</table>', extra="flex:none") + lab("Notes", 7) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Park Day Plan</h1><span>Date: ______  Park: ______</span></div>' + row(box("Opening time", lines(1)), box("Arrive by", lines(1)), box("Parade / show times", lines(1)))
                + '<table><tr><th style="width:12%">Time</th><th>Ride / show / meal</th><th style="width:14%">Area</th><th style="width:12%">Wait</th><th style="width:8%">✓</th></tr>' + "".join(f"<tr style='height:30pt'><td>{t}</td><td></td><td></td><td></td><td></td></tr>" for t in ["Rope drop", "", "", "", "Snack", "", "", "Lunch", "", "", "Rest", "", "", "Dinner", "", "Fireworks"]) + '</table>'
                + two(box("Must-do today", items(["", "", ""])), box("Height check", lines(3))) + '</div>')
    rides = ('<div class="pg"><div class="sub"><h1>Ride Wish List</h1><span>Tick when you ride it, star your favourites</span></div><table><tr><th style="width:30%">Ride / attraction</th><th style="width:14%">Area</th><th style="width:12%">Min height</th><th style="width:14%">Who wants it</th><th style="width:10%">Done</th><th>Rating ★</th></tr>'
             + ("<tr style='height:26pt'>" + "<td></td>" * 6 + "</tr>") * 26 + '</table></div>')
    pack = ('<div class="pg"><div class="sub"><h1>Park Day Bag</h1><span></span></div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Essentials", ["Tickets / app", "Phone & power bank", "Card & some cash", "ID", "Reusable water bottles", "Snacks", "Hand sanitiser", "Wipes"]), ("Comfort", ["Sun cream", "Hats & sunglasses", "Ponchos", "Spare socks", "Blister plasters", "Small fan", "Change of clothes (water rides)", "Ziplock bags for phones"])])
            + '</div>' + two(box("For the kids", items(["Autograph book & pen", "Ear defenders", "Comfort toy", "Stroller & rain cover", "Wristband with phone number", ""])), box("Meet-up plan if we get separated", lines(6))) + lab("Notes", 10) + '</div>')
    memories = ('<div class="pg"><div class="sub"><h1>Trip Memories</h1><span></span></div>' + "".join(f'<div style="display:flex;align-items:center;gap:10pt;height:46pt;border-bottom:1pt solid #e3e3e3"><b style="width:170pt">{t}</b><div style="flex:1;border-bottom:1.3pt solid #999;height:22pt"></div></div>' for t in ["Best ride", "Scariest ride", "Best snack", "Favourite show", "Characters we met", "Funniest moment", "Longest queue", "Best souvenir"])
                + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;margin-top:10pt">' + "".join('<div class="box" style="height:150pt;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:9pt">photo or ticket</div>' for _ in range(2)) + '</div></div>')
    return [plan, day(), day(), day(), rides, pack, memories]

def nanny():
    info = ('<div class="pg"><div class="sub"><h1>Nanny & Babysitter Info</h1><span></span></div>' + two(box("Child", lab("Name & age", 1) + lab("Allergies", 1) + lab("Medicines & doses", 2) + lab("Doctor", 1)), box("Contacts", lab("Parent 1", 1) + lab("Parent 2", 1) + lab("Emergency backup", 1) + lab("Neighbour", 1)))
            + two(box("Routine", lab("Wake", 1) + lab("Naps", 1) + lab("Meals", 1) + lab("Bath", 1) + lab("Bedtime", 1)), box("House rules", items(["Screen time: ______", "Snacks allowed: ______", "Outings: ______", "Visitors: ______", "Phone use: ______", ""])))
            + two(lab("Comfort & settling tips", 7), lab("Where things are (first aid, spare keys, wifi)", 7)) + '</div>')
    def daily():
        return ('<div class="pg"><div class="sub"><h1>Daily Report</h1><span>Date: ______  Carer: ______</span></div>' + row(box("Arrived", lines(1)), box("Left", lines(1)), box("Mood today", '<div style="font-size:16pt;margin-top:3pt">😀 🙂 😐 😢 😴</div>'))
                + two(box("Meals & drinks", tbl(["Time", "What", "How much"], ["20%", "", "22%"], 5, 18)), box("Sleep", tbl(["Fell asleep", "Woke"], ["50%", ""], 3, 22)))
                + two(box("Nappies / toilet", tbl(["Time", "Wet", "Dirty"], ["30%", "", ""], 5, 16)), box("Medicine given", tbl(["Time", "What & dose"], ["30%", ""], 3, 22)))
                + two(lab("What we did today", 5), lab("Learned / new words / milestones", 5)) + two(box("Running low on", items(["Nappies", "Wipes", "Milk", "Snacks", "Spare clothes", ""])), box("Notes for parents", lines(6))) + lab("Plans for tomorrow", 4) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Hours & Pay</h1><span>Week of: ______</span></div><table><tr><th style="width:16%">Day</th><th>Start</th><th>Finish</th><th>Hours</th><th>Extras (mileage, overtime)</th><th>Initials</th></tr>'
            + "".join(f"<tr style='height:36pt'><td><b>{d}</b></td><td></td><td></td><td></td><td></td><td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
            + row(box("Total hours", lines(1)), box("Rate", lines(1)), box("Total due", lines(1))) + row(box("Paid on", lines(1)), box("Method", lines(1))) + lab("Notes", 9) + '</div>')
    incident = ('<div class="pg"><div class="sub"><h1>Accident & Incident Record</h1><span></span></div>' + "".join(f'<div class="box" style="margin-top:6pt"><div style="display:flex;justify-content:space-between"><b>Record</b><span class="small">Date & time: ____________  Where: ____________</span></div><div class="cols"><div>{lab("What happened", 3)}</div><div>{lab("First aid given", 3)}</div></div><div class="small" style="margin-top:4pt">Parent told: ☐ in person ☐ phone ☐ text · Time: ______ · Signed (carer) ________ (parent) ________</div></div>' for _ in range(4)) + '</div>')
    return [info, daily(), daily(), daily(), daily(), daily(), week, incident]

PRODUCTS = [("Co-Parenting-Planner", "#1971c2", "#e7f5ff", coparent), ("Novel-Writing-Planner", "#5f3dc4", "#f3f0ff", novel), ("Special-Needs-Parent-Binder", "#0c8599", "#e3fafc", iep),
            ("Theme-Park-Trip-Planner", "#e64980", "#fff0f6", themepark), ("Nanny-Daily-Report", "#f08c00", "#fff9db", nanny)]
