# Round 22 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def interview():
    role = ('<div class="pg"><div class="sub"><h1>The Role</h1><span>Interview date: ______________</span></div>' + row(box("Company", lines(1), 2), box("Job title", lines(1), 2))
            + row(box("Format", '<div class="small" style="margin-top:3pt">☐ phone ☐ video ☐ in person ☐ panel ☐ task</div>', 2), box("Time", lines(1)), box("Salary range", lines(1)))
            + two(box("Who I'm meeting", lab("Names & roles", 2) + lab("Where / link", 1)), box("Getting there", lab("Address & route", 2) + lab("Leave by", 1)))
            + lab("What the company does, its products and customers", 5) + lab("Recent news, values and culture", 4) + two(lab("Top 5 requirements in the job ad", 6), lab("My matching evidence", 6)) + '</div>')
    star = ('<div class="pg"><div class="sub"><h1>STAR Stories</h1><span>Situation · Task · Action · Result</span></div>'
            + "".join(f'<div class="box" style="margin-bottom:6pt"><b>Story {i}: ______________________  Shows: ______________</b><div class="cols">' + "".join(f'<div>{lab(x, 5)}</div>' for x in ["Situation & task", "Action (what I did)", "Result (numbers!)"]) + '</div></div>' for i in (1, 2, 3, 4))
            + '</div>')
    qs = ('<div class="pg"><div class="sub"><h1>Common Questions</h1><span>Draft short, honest answers</span></div>'
          + "".join(f'<div class="lbl">{q}</div>' + lines(3) for q in ["Tell me about yourself.", "Why do you want this job?", "Why are you leaving your current role?", "What is your greatest strength?", "Tell me about a weakness and what you're doing about it.", "Describe a conflict and how you handled it.", "Where do you see yourself in a few years?", "What are your salary expectations?"]) + '</div>')
    ask = ('<div class="pg"><div class="sub"><h1>Questions to Ask Them</h1><span>Pick 3 to 5</span></div>' + box("Ideas", items(["What does success look like in the first 90 days?", "What's the biggest challenge facing the team right now?", "How would you describe the team culture?", "How is performance reviewed and feedback given?", "What do you enjoy most about working here?", "What are the next steps in the process?"]))
           + lab("My own questions", 10) + two(box("Day-before checklist", items(["Outfit ready", "Copies of CV", "Portfolio / examples", "Route or video link tested", "Questions printed", "Early night"])), box("Things to mention", lines(7))) + '</div>')
    debrief = ('<div class="pg"><div class="sub"><h1>After the Interview</h1><span>Fill in the same day</span></div>' + row(box("How it went", scale("badly", "great"), 2), box("Thank-you email sent", '<div class="small" style="margin-top:4pt">☐ yes, on ________</div>'))
               + two(lab("Questions they asked", 9), lab("What went well", 9)) + two(lab("What I'd answer differently", 6), lab("What I learned about the role", 6)) + row(box("Next step & date", lines(2), 2), box("Follow up on", lines(2))) + '</div>')
    tracker = ('<div class="pg"><div class="sub"><h1>Interview Tracker</h1><span></span></div>' + tbl(["Company", "Role", "Stage", "Date", "Contact", "Result / next step"], ["18%", "18%", "13%", "11%", "16%", ""], 22, 30) + '</div>')
    return [role, role, star, qs, ask, debrief, debrief, tracker]

def pain():
    profile = ('<div class="pg"><div class="sub"><h1>My Health Summary</h1><span>Bring to appointments</span></div>' + two(box("About me", lab("Name & date of birth", 1) + lab("Diagnoses", 2) + lab("Allergies", 1)), box("Care team", lab("Doctor", 1) + lab("Specialist", 1) + lab("Physio / therapist", 1) + lab("Pharmacy", 1)))
               + box("Current medicines", tbl(["Medicine", "Dose", "When", "For", "Started"], ["26%", "14%", "16%", "", "13%"], 7, 22)) + two(lab("What makes my pain worse", 6), lab("What helps", 6)) + lab("Questions for my next appointment", 5) + '</div>')
    bodymap = ('<div class="pg"><div class="sub"><h1>Body Map</h1><span>Date: ______________</span></div><div class="small">Shade where it hurts. Use colours or symbols: / ache · X sharp · O burning · ~ tingling</div>'
               + '<div class="cols" style="margin-top:6pt">' + "".join(f'<div class="box" style="text-align:center"><b>{s}</b><svg viewBox="0 0 100 220" style="height:330pt;margin-top:6pt" fill="none" stroke="#999" stroke-width="1.2"><circle cx="50" cy="20" r="13"/><path d="M44 33v8M56 33v8M30 44h40l6 60-8 2-6-48v60l4 76h-10l-6-66-6 66H34l4-76V58l-6 48-8-2z"/></svg></div>' for s in ["Front", "Back"]) + '</div>'
               + row(box("Worst pain today (0–10)", lines(1)), box("Type of pain", lines(1), 2)) + lab("Notes", 4) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Daily Pain Log</h1><span>Date: ______________</span></div><table><tr><th style="width:14%">Time</th><th style="width:12%">Pain 0–10</th><th style="width:20%">Where</th><th style="width:22%">Activity / trigger</th><th>Medicine & relief</th></tr>'
                + "".join("<tr style='height:34pt'><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(9)) + '</table>'
                + row(box("Sleep (hrs & quality)", lines(1)), box("Mood", scale("low", "good")), box("Energy", scale("none", "lots")))
                + two(box("What I managed today", lines(4)), box("Flare signs / notes", lines(4))) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Overview</h1><span>Week of: ______________</span></div><table><tr><th style="width:22%"></th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:38pt'><td>{x}</td>" + "<td></td>" * 7 + "</tr>" for x in ["Average pain", "Worst pain", "Sleep hours", "Mood (1–5)", "Steps / movement", "Flare? (Y/N)", "Extra medicine", "Stretching / exercise", "Pacing kept?"]) + '</table>'
            + two(lab("Patterns I noticed", 6), lab("Goals for next week", 6)) + '</div>')
    month = ('<div class="pg"><div class="sub"><h1>Monthly Pain Tracker</h1><span>Month: ______________</span></div><div class="small">Colour each day by pain level: 0–2 green · 3–5 yellow · 6–8 orange · 9–10 red</div><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:5pt;margin-top:6pt">'
             + "".join(f'<div style="text-align:center;font-weight:700;font-size:9pt">{d}</div>' for d in WD) + '<div style="border:1.2pt solid #ccc;border-radius:4pt;height:62pt"></div>' * 35 + '</div>'
             + two(lab("Flare days & causes", 6), lab("Medication changes", 6)) + '</div>')
    appts = ('<div class="pg"><div class="sub"><h1>Appointments & Treatments</h1><span></span></div>' + tbl(["Date", "Who / where", "Why", "What they said / changed", "Next"], ["11%", "18%", "16%", "", "12%"], 16, 36) + '</div>')
    return [profile, bodymap, day(), day(), day(), week, month, appts]

def cruise():
    over = ('<div class="pg"><div class="sub"><h1>Cruise Overview</h1><span>Booking ref: ______________</span></div>' + row(box("Cruise line & ship", lines(1), 2), box("Dates", lines(1)), box("Cabin", lines(1)))
            + two(box("Embarkation", lab("Port & check-in time", 1) + lab("Getting there", 2) + lab("Parking / hotel night before", 1)), box("Travellers", tbl(["Name", "Passport exp.", "Dining"], ["44%", "28%", ""], 5, 20)))
            + two(box("Documents", items(["Passports / ID", "Boarding passes", "Travel insurance", "Visas", "Luggage tags printed", "Credit card for onboard account"])), box("Emergency", lab("Insurance & phone", 1) + lab("Ship's contact", 1) + lab("Contact at home", 1)))
            + box("Budget", tbl(["Item", "Budget", "Actual"], ["", "18%", "18%"], 7, 20)) + '</div>')
    itin = ('<div class="pg"><div class="sub"><h1>Itinerary</h1><span></span></div><table><tr><th style="width:10%">Day</th><th style="width:12%">Date</th><th style="width:20%">Port / at sea</th><th style="width:16%">Arrive – depart</th><th style="width:14%">All aboard</th><th>Plan</th></tr>'
            + "".join(f"<tr style='height:48pt'><td>{i}</td><td></td><td></td><td></td><td></td><td></td></tr>" for i in range(1, 15)) + '</table></div>')
    port = ('<div class="pg"><div class="sub"><h1>Port Day Plan</h1><span>Port: ______________  Day: ____</span></div>' + row(box("Docked at", lines(1)), box("All aboard", lines(1)), box("Local currency", lines(1)), box("Tender?", lines(1)))
            + two(box("Excursion / plan", lab("What & where", 3) + lab("Meeting point & time", 1) + lab("Cost & booked with", 1)), box("Must-see & eat", lines(7)))
            + box("Bring", items(["Cruise card & ID", "Cash / card", "Water & sunscreen", "Ship's phone number", "Comfortable shoes"])) + lab("Notes & memories", 6) + '</div>')
    pack = ('<div class="pg"><div class="sub"><h1>Cruise Packing List</h1><span></span></div><div class="cols">'
            + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Clothes", ["Day outfits", "Swimwear & cover-up", "Formal night outfit", "Smart-casual evenings", "Light jacket", "Walking shoes", "Sandals", "Pyjamas", "Underwear & socks", "Hat & sunglasses"]), ("Essentials", ["Passports & documents", "Cards & some cash", "Phone & charger", "Power bank", "Medicines (hand luggage)", "Seasickness tablets", "Sunscreen", "Toiletries", "Lanyard for cruise card", "Reusable water bottle"])])
            + '</div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Handy extras", ["Magnetic hooks", "Highlighter for daily planner", "Small day bag", "Dry bag", "Binoculars", "Travel adaptor (non-surge)", "Laundry bag", "Snorkel set"]), ("Embarkation day bag", ["Documents", "Medicines", "Swimwear", "Change of clothes", "Chargers", "Valuables", "", ""])])
            + '</div>' + lab("Don't forget", 4) + '</div>')
    onboard = ('<div class="pg"><div class="sub"><h1>Onboard Planner</h1><span>Day: ____  Date: __________</span></div><table><tr><th style="width:16%">Time</th><th>Show / activity / dining</th><th style="width:20%">Where on ship</th></tr>'
               + "".join("<tr style='height:32pt'><td></td><td></td><td></td></tr>" for _ in range(12)) + '</table>' + two(box("Dining", lab("Breakfast", 1) + lab("Lunch", 1) + lab("Dinner & time", 1)), box("Spend today", tbl(["Item", "Cost"], ["", "26%"], 4, 18))) + '</div>')
    journal = ('<div class="pg"><div class="sub"><h1>Cruise Journal</h1><span>Day: ____  Where: ______________</span></div>' + row(box("Weather", lines(1)), box("Sea", '<div class="small" style="margin-top:3pt">☐ calm ☐ choppy ☐ rough</div>'), box("Mood", scale("meh", "amazing")))
               + lab("Today we...", 12) + two(lab("Best moment", 4), lab("Food highlight", 4)) + box("Ticket stub / photo", '<div style="height:110pt"></div>') + '</div>')
    return [over, itin, port, port, pack, onboard, journal, journal]

ALPHA = [("A", "apple"), ("B", "ball"), ("C", "cat"), ("D", "dog"), ("E", "egg"), ("F", "fish"), ("G", "goat"), ("H", "hat"), ("I", "igloo"), ("J", "jam"), ("K", "kite"), ("L", "lion"), ("M", "moon"), ("N", "nest"), ("O", "owl"), ("P", "pig"), ("Q", "queen"), ("R", "rain"), ("S", "sun"), ("T", "tree"), ("U", "umbrella"), ("V", "van"), ("W", "whale"), ("X", "fox"), ("Y", "yo-yo"), ("Z", "zebra")]
def gline(text, size=34, color="#c8c8c8", ls=0.42):
    H = size * 1.5; fs = H / 0.74
    t = text.replace("&", "&amp;")
    return (f'<div style="position:relative;height:{H}pt;margin:7pt 0;border-top:1.2pt solid #9aa;border-bottom:1.2pt solid #9aa"><div style="position:absolute;left:0;right:0;top:50%;border-top:1pt dashed #b5bfbf"></div>'
            f'<svg style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:hidden" viewBox="0 0 500 {H}" preserveAspectRatio="xMinYMax meet"><text x="8" y="{H - 0.6}" font-family="Arial,Helvetica,sans-serif" font-size="{fs:.1f}" fill="{color}" letter-spacing="{fs * ls:.1f}" xml:space="preserve">{t}</text></svg></div>')
def tracing():
    name = ('<div class="pg"><div class="sub"><h1>My Alphabet Book</h1><span></span></div><div style="text-align:center;font-size:20pt;margin:20pt 0 6pt">This book belongs to</div>' + gline("", 40) + '<div style="text-align:center;font-size:14pt;margin:14pt 0 6pt">Practise writing your name</div>'
            + gline("", 34) * 5 + '<div class="small" style="text-align:center;margin-top:10pt">Grown-ups: write your child\'s name lightly in pencil on the first line for them to trace.</div>'
            + '<div style="display:grid;grid-template-columns:repeat(13,1fr);gap:4pt;margin-top:16pt;font-family:Arial,Helvetica,sans-serif">' + "".join(f'<div style="text-align:center;font-size:20pt;font-weight:700;color:var(--c)">{a}{a.lower()}</div>' for a, _ in ALPHA) + '</div></div>')
    def letter(a, w):
        return (f'<div class="box" style="margin-bottom:8pt"><div style="display:flex;align-items:center;gap:14pt"><div style="font-family:Arial,Helvetica,sans-serif;font-size:58pt;font-weight:700;color:var(--c);line-height:1">{a}{a.lower()}</div>'
                f'<div style="font-size:15pt"><b style="color:var(--c)">{a}</b> is for <b>{w}</b></div><div style="margin-left:auto;width:90pt;height:62pt;border:1.5pt dashed #ccc;border-radius:6pt;display:flex;align-items:center;justify-content:center;font-size:7pt;color:#aaa">draw it!</div></div>'
                + gline(a * 6) + gline(a.lower() * 8) + gline(w, 34, "#c8c8c8") + gline("", 34) + gline("", 34) + '</div>')
    pages = [name] + [f'<div class="pg"><div class="sub"><h1>Letters {ALPHA[i][0]} & {ALPHA[i + 1][0]}</h1><span>Name: ______________</span></div>' + letter(*ALPHA[i]) + letter(*ALPHA[i + 1]) + '</div>' for i in range(0, 26, 2)]
    nums = ('<div class="pg"><div class="sub"><h1>Numbers 0–10</h1><span>Name: ______________</span></div>' + "".join(f'<div style="display:flex;align-items:center;gap:10pt"><div style="width:40pt;font-family:Arial,Helvetica,sans-serif;font-size:30pt;font-weight:700;color:var(--c)">{n}</div><div style="flex:1">{(gline(str(n) * 7, 26) if n < 10 else gline("10   10   10   10", 26, ls=0.05))}</div><div style="width:120pt;font-size:16pt;letter-spacing:2pt;color:#999">{"● " * n if n <= 5 else "● " * 5 + "<br>" + "● " * (n - 5)}</div></div>' for n in range(11)) + '</div>')
    return pages + [nums]

def couples():
    us = ('<div class="pg"><div class="sub"><h1>About Us</h1><span></span></div>' + row(box("Our names", lines(1), 2), box("Together since", lines(1)))
          + two(box("Partner 1", lab("Love language", 1) + lab("Favourite way to relax", 1) + lab("Comfort food", 1) + lab("Feels loved when...", 2)), box("Partner 2", lab("Love language", 1) + lab("Favourite way to relax", 1) + lab("Comfort food", 1) + lab("Feels loved when...", 2)))
          + two(lab("Our story so far", 7), lab("Things we want to do together", 7)) + box("Our shared values", lines(3)) + '</div>')
    weekly = ('<div class="pg"><div class="sub"><h1>Weekly Check-in</h1><span>Week of: ______________</span></div><div class="small">Take turns. Listen to understand, not to reply. 20–30 minutes is plenty.</div>'
              + two(box("Partner 1", lab("Something I appreciated about you this week", 2) + lab("How I'm feeling (1–10) and why", 2) + lab("Something on my mind", 2) + lab("One thing that would help me next week", 2)),
                    box("Partner 2", lab("Something I appreciated about you this week", 2) + lab("How I'm feeling (1–10) and why", 2) + lab("Something on my mind", 2) + lab("One thing that would help me next week", 2)))
              + two(box("Logistics", lab("Calendar & plans", 2) + lab("Money & bills", 1) + lab("Chores & errands", 1)), box("Fun", lab("Date idea for this week", 2) + lab("Something to look forward to", 2))) + lab("We agreed to...", 3) + '</div>')
    monthly = ('<div class="pg"><div class="sub"><h1>Monthly Relationship Review</h1><span>Month: ______________</span></div><table><tr><th style="width:34%">Area</th><th style="text-align:center">Partner 1 (1–5)</th><th style="text-align:center">Partner 2 (1–5)</th><th style="width:30%">One small improvement</th></tr>'
               + "".join(f"<tr style='height:34pt'><td>{x}</td><td></td><td></td><td></td></tr>" for x in ["Quality time", "Communication", "Affection & intimacy", "Fun & adventure", "Sharing the load at home", "Money teamwork", "Support for each other's goals", "Time with friends & family", "Rest & health"]) + '</table>'
               + two(lab("Highlights of the month", 6), lab("What we'll focus on next month", 6)) + '</div>')
    conflict = ('<div class="pg"><div class="sub"><h1>Working Through a Disagreement</h1><span>Date: ______________</span></div>' + box("What it's about (in neutral words)", lines(2))
                + two(box("Partner 1", lab("What I felt", 2) + lab("What I need", 2) + lab("My part in it", 2)), box("Partner 2", lab("What I felt", 2) + lab("What I need", 2) + lab("My part in it", 2)))
                + lab("Ideas that could work for both of us", 5) + lab("What we agreed", 3) + box("Ground rules", '<div class="small" style="line-height:1.9;margin-top:3pt">One person talks at a time · No name-calling · Take a 20-minute break if it gets heated · Stick to this one topic · End with something kind</div>') + '</div>')
    goals = ('<div class="pg"><div class="sub"><h1>Our Goals & Dreams</h1><span>Year: ______</span></div>' + "".join(f'<div class="box" style="margin-bottom:5pt"><b>{t}</b><div class="cols"><div>{lab("Goal", 2)}</div><div>{lab("First steps", 2)}</div><div>{lab("By when", 2)}</div></div></div>' for t in ["Home", "Money", "Travel & adventures", "Health", "Family & friends", "Just for fun"])
             + lab("Bucket list together", 4) + '</div>')
    dates = ('<div class="pg"><div class="sub"><h1>Date Ideas & Memories</h1><span></span></div>' + tbl(["Idea", "Cost", "Done ✓", "Date", "Rating ♥", "Memory"], ["26%", "9%", "9%", "11%", "11%", ""], 22, 30) + '</div>')
    return [us, weekly, weekly, weekly, monthly, conflict, goals, dates]

PRODUCTS = [("Interview-Prep-Workbook", "#1864ab", "#e7f5ff", interview), ("Chronic-Pain-Journal", "#7048e8", "#f3f0ff", pain), ("Cruise-Planner", "#0c8599", "#e3fafc", cruise),
            ("Alphabet-Tracing-Worksheets", "#e64980", "#fff0f6", tracing), ("Couples-Check-in-Journal", "#c92a2a", "#fff5f5", couples)]
