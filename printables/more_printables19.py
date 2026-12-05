# Round 25 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def seeds():
    plan = ('<div class="pg"><div class="sub"><h1>Seed Starting Plan</h1><span>Year: ______</span></div>' + row(box("Last spring frost", lines(1)), box("First autumn frost", lines(1)), box("Growing zone", lines(1)))
            + '<div class="small">Count back from your last frost date: most seed packets say "sow indoors X weeks before last frost".</div>'
            + tbl(["Crop & variety", "Weeks before frost", "Sow indoors", "Pot on", "Harden off", "Plant out", "Direct sow"], ["24%", "12%", "", "", "", "", ""], 16, 25)
            + two(box("Seeds to buy", items(["", "", "", "", ""])), box("Supplies", items(["Seed compost", "Modules / trays", "Labels & pencil", "Heat mat / windowsill", "Grow light", "Mister / watering can"]))) + '</div>')
    def log():
        return ('<div class="pg"><div class="sub"><h1>Sowing Log</h1><span>Page ____</span></div><table><tr><th style="width:11%">Sown</th><th style="width:23%">Crop & variety</th><th style="width:9%">Seeds</th><th style="width:12%">Where</th><th style="width:11%">Sprouted</th><th style="width:9%">Days</th><th style="width:9%">Germ. %</th><th>Notes</th></tr>'
                + "<tr style='height:28pt'>" + "<td></td>" * 8 + "</tr>" * 1 + ("<tr style='height:28pt'>" + "<td></td>" * 8 + "</tr>") * 21 + '</table><div class="small">Germination % = sprouted ÷ seeds sown × 100. Where: windowsill, heat mat, greenhouse, cold frame, outside.</div></div>')
    def tray():
        cell = '<div style="border:1pt solid #c9c9c9;border-radius:4pt;height:62pt;padding:3pt;font-size:7pt;color:#aaa">crop / date</div>'; cells = cell * 24
        return ('<div class="pg"><div class="sub"><h1>Tray Map</h1><span>Tray: ______  Sown: ______</span></div><div class="small">Write what is in each cell so labels never get mixed up.</div>'
                + f'<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5pt;margin-top:6pt">{cells}</div>'
                + '<div style="height:10pt"></div>' + f'<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5pt">{cell * 12}</div>' + lab("Notes", 5) + '</div>')
    care = ('<div class="pg"><div class="sub"><h1>Seedling Care Tracker</h1><span>Month: ______</span></div><table><tr><th style="width:16%">Tray / crop</th>' + "".join(f"<th style='text-align:center;font-size:7pt'>{i}</th>" for i in range(1, 32)) + '</tr>'
            + ("<tr style='height:26pt'><td></td>" + "<td></td>" * 31 + "</tr>") * 14 + '</table><div class="small">Key: W watered · F fed · T turned · P potted on · H hardening off · X planted out</div>'
            + two(box("Problems spotted", items(["Leggy (needs more light)", "Damping off", "Yellow leaves", "Fungus gnats", "Mould on compost", ""])), box("What I did", lines(6))) + '</div>')
    harden = ('<div class="pg"><div class="sub"><h1>Hardening Off & Planting Out</h1><span></span></div><div class="small">Give seedlings 7–14 days to get used to the outdoors: start with an hour in shade, add time and sun each day, bring them in on cold nights.</div>'
              + tbl(["Day", "Date", "Hours out", "Sun / shade", "Night temp", "Brought in?", "Notes"], ["8%", "12%", "11%", "14%", "12%", "12%", ""], 14, 24)
              + box("Planting out record", tbl(["Crop", "Date planted", "Bed / spot", "How many", "Notes"], ["24%", "14%", "18%", "12%", ""], 8, 24)) + '</div>')
    review = ('<div class="pg"><div class="sub"><h1>Season Review</h1><span>Year: ______</span></div>' + tbl(["Variety", "Germination", "Grew well?", "Taste / yield", "Grow again?"], ["28%", "15%", "15%", "", "14%"], 12, 26)
              + two(lab("What worked", 6), lab("What to change next year", 6)) + box("Seeds to save or reorder", lines(4)) + '</div>')
    return [plan, log(), log(), tray(), tray(), care, care, harden, review]

def fertility():
    about = ('<div class="pg"><div class="sub"><h1>Our Fertility Journey</h1><span>Started: ______________</span></div>' + row(box("Cycle length (usual)", lines(1)), box("Trying since", lines(1)), box("Clinic", lines(1)))
             + two(box("Care team", lab("Doctor / consultant", 1) + lab("Nurse / coordinator", 1) + lab("Clinic phone", 1) + lab("Pharmacy", 1)), box("Health basics", lab("Medicines & supplements", 2) + lab("Allergies", 1) + lab("Previous tests", 1)))
             + box("Appointments", tbl(["Date", "Time", "What", "Notes / results"], ["14%", "11%", "28%", ""], 9, 25)) + lab("Questions to ask next time", 5) + '</div>')
    def cycle():
        return ('<div class="pg"><div class="sub"><h1>Cycle Chart</h1><span>Cycle #____  Start date: ______</span></div><table><tr><th style="width:9%">Day</th><th style="width:11%">Date</th><th style="width:10%">Temp</th><th style="width:11%">Period</th><th style="width:11%">Mucus</th><th style="width:11%">OPK test</th><th style="width:9%">Intimacy</th><th>Symptoms / notes</th></tr>'
                + "".join(f"<tr style='height:17.5pt'><td style='text-align:center'>{i}</td>" + "<td></td>" * 7 + "</tr>" for i in range(1, 36)) + '</table><div class="small">Mucus: D dry · S sticky · C creamy · W watery · E egg-white. OPK: − negative · + positive · ++ peak.</div></div>')
    tww = ('<div class="pg"><div class="sub"><h1>The Two-Week Wait</h1><span>Cycle #____</span></div><div class="small">Be kind to yourself. Write down how each day feels, and plan one small nice thing.</div>'
           + "".join(f'<div style="display:flex;gap:6pt;align-items:stretch;height:44pt;border-bottom:1pt solid #e3e3e3"><div style="width:44pt;font-weight:700;color:var(--c);padding-top:4pt">Day {i}</div><div style="flex:1"></div><div style="width:120pt;font-size:7.5pt;color:#aaa;padding-top:4pt">one nice thing:</div></div>' for i in range(1, 15))
           + '<div style="height:6pt"></div>' + two(box("Test date & result", lines(3)), box("Next step", lines(3))) + '</div>')
    meds = ('<div class="pg"><div class="sub"><h1>Treatment Medication Log</h1><span>Cycle / round: ______</span></div><table><tr><th style="width:11%">Date</th><th style="width:10%">Time</th><th style="width:25%">Medicine</th><th style="width:12%">Dose</th><th style="width:13%">Site / how</th><th style="width:8%">Done</th><th>Side effects</th></tr>'
            + ("<tr style='height:24pt'>" + "<td></td>" * 7 + "</tr>") * 22 + '</table>' + row(box("Scan / blood test results", lines(3)), box("Retrieval / transfer notes", lines(3))) + '</div>')
    feel = ('<div class="pg"><div class="sub"><h1>How I\'m Feeling</h1><span>Date: ______________</span></div>' + row(box("Mood", scale("low", "good")), box("Hope", scale("low", "high")), box("Stress", scale("calm", "high")))
            + lab("Today I feel...", 6) + two(lab("What helped", 5), lab("What was hard", 5)) + two(box("Self-care this week", items(["Walk / gentle movement", "Time with a friend", "Early night", "Something just for fun", "Talked about it", ""])), box("Grateful for", lines(6))) + lab("Notes for my partner / support person", 4) + '</div>')
    costs = ('<div class="pg"><div class="sub"><h1>Costs & Insurance</h1><span></span></div>' + tbl(["Date", "What", "Cost", "Covered / claimed", "Paid"], ["13%", "37%", "14%", "20%", ""], 18, 24)
             + row(box("Total spent", lines(1)), box("Total reimbursed", lines(1)), box("Budget left", lines(1))) + lab("Insurance / funding notes", 4) + '</div>')
    return [about, cycle(), cycle(), cycle(), tww, tww, meds, feel, feel, costs]

def feelings():
    faces = [("Happy", "😊"), ("Sad", "😢"), ("Angry", "😠"), ("Scared", "😨"), ("Worried", "😟"), ("Excited", "🤩"), ("Calm", "😌"), ("Silly", "😜"), ("Tired", "😴"), ("Surprised", "😮"), ("Proud", "😎"), ("Lonely", "🥺")]
    chart = ('<div class="pg"><div class="sub"><h1>My Feelings Chart</h1><span>Name: ______________</span></div><div class="small">All feelings are OK. Point to how you feel, then say it: "I feel ____ because ____."</div>'
             + '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:9pt;margin-top:8pt">' + "".join(f'<div class="box" style="text-align:center;height:112pt"><div style="font-size:52pt;line-height:1.3">{e}</div><b style="font-size:14pt">{n}</b></div>' for n, e in faces) + '</div>'
             + box("I feel _______ because", lines(3)) + '</div>')
    def checkin():
        return ('<div class="pg"><div class="sub"><h1>Daily Feelings Check-in</h1><span>Name: __________  Week of: ______</span></div><table><tr><th style="width:14%">Day</th><th style="width:26%">Circle a face</th><th>Why do I feel this way?</th><th style="width:22%">What helped?</th></tr>'
                + "".join(f"<tr style='height:72pt'><td><b>{d}</b></td><td style='font-size:19pt;text-align:center'>😊 😢 😠 😨</td><td></td><td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
                + box("My best moment this week", '<div style="height:60pt"></div>') + '</div>')
    def draw(t, prompt):
        return (f'<div class="pg"><div class="sub"><h1>{t}</h1><span>Name: ______________</span></div><div class="small">{prompt}</div><div style="border:2pt dashed #ccc;border-radius:12pt;height:380pt;margin-top:8pt"></div>'
                + lab("Tell me about your picture", 5) + box("Where do I feel it in my body?", items(["Tummy", "Head", "Chest / heart", "Hands", "Legs", "Face"]), extra="margin-top:6pt") + '</div>')
    calm = ('<div class="pg"><div class="sub"><h1>My Calm-Down Toolbox</h1><span></span></div><div class="small">When big feelings come, try one of these. Colour the ones that work for you.</div>'
            + '<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:9pt;margin-top:8pt">' + "".join(f'<div class="box" style="height:66pt"><b style="font-size:12pt">{t}</b><div class="small" style="margin-top:4pt">{d}</div></div>' for t, d in [
                ("🌬️ Smell the flower, blow the candle", "Breathe in slowly through your nose, out through your mouth. 5 times."), ("🤗 Squeeze and let go", "Squeeze your hands into fists, count to 5, then let go."), ("🔢 Count to 10", "Count slowly. Then count backwards."), ("🧸 Hug something soft", "A teddy, a pillow or a person you love."),
                ("💧 Drink some water", "Take little sips and notice how it feels."), ("🎨 Draw or colour", "Scribble the feeling out on paper."), ("🚶 Move your body", "Jump, stretch, dance or take a walk."), ("🗣️ Tell a grown-up", "Say: I feel ____ and I need ____."),
                ("👀 5-4-3-2-1", "Find 5 things you see, 4 you hear, 3 you can touch, 2 you smell, 1 you taste."), ("🤫 Quiet corner", "Sit somewhere cosy until you feel ready.")]) + '</div>'
            + box("My own ideas", lines(3)) + '</div>')
    scenarios = ('<div class="pg"><div class="sub"><h1>How Would You Feel?</h1><span>Name: ______________</span></div><div class="small">Read each one. Draw or write the feeling, then what you could do.</div><table style="margin-top:6pt"><tr><th style="width:42%">What happens</th><th style="width:22%">How I would feel</th><th>What I could do</th></tr>'
                 + "".join(f"<tr style='height:56pt'><td>{s}</td><td></td><td></td></tr>" for s in ["Your friend won't share a toy.", "You lose a game.", "You get a present you really wanted.", "It's your first day somewhere new.", "Someone laughs at your drawing.", "You can't find your mum or dad in a shop.", "You finish a hard puzzle.", "Your pet is poorly.", "A friend says sorry to you."]) + '</table></div>')
    meter = ('<div class="pg"><div class="sub"><h1>My Feelings Thermometer</h1><span></span></div><div style="display:flex;gap:20pt;margin-top:8pt"><div style="width:110pt">' + "".join(f'<div style="height:66pt;background:{c};border-radius:8pt;margin-bottom:5pt;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:20pt;color:#fff">{n}</div>' for n, c in [(5, "#e03131"), (4, "#f76707"), (3, "#fab005"), (2, "#74b816"), (1, "#1c7ed6")])
             + '</div><div style="flex:1">' + "".join(f'<div style="height:66pt;margin-bottom:5pt;border-bottom:1pt solid #ddd"><b>{t}</b><div class="small">{d}</div></div>' for t, d in [("5 · Exploding", "I need help from a grown-up right now."), ("4 · Very upset", "I need to stop and use my calm-down toolbox."), ("3 · Bothered", "I can take deep breaths and talk about it."), ("2 · A little wobbly", "I can keep going and keep an eye on it."), ("1 · Calm & ready", "I feel good and can learn and play.")])
             + '</div></div>' + two(box("At a 4 or 5 I can...", lines(4)), box("At a 2 or 3 I can...", lines(4))) + box("People who help me", lines(2)) + '</div>')
    return [chart, checkin(), checkin(), draw("Draw How You Feel", "Draw a picture of how you feel today. Use any colours you like."), draw("A Time I Felt Brave", "Draw a time you felt scared but did it anyway."), calm, scenarios, meter]

def sobriety():
    why = ('<div class="pg"><div class="sub"><h1>My Alcohol-Free Plan</h1><span>Day 1: ______________</span></div>' + lab("Why I'm doing this", 5) + two(lab("What I'm looking forward to", 5), lab("What I'm scared of", 5))
           + two(box("My triggers", items(["", "", "", "", ""])), box("What I'll do instead", items(["", "", "", "", ""]))) + two(box("My support people", lab("Name & number", 1) + lab("Name & number", 1) + lab("Group / meeting", 1)), box("Emergency plan for cravings", lines(4)))
           + box("If you drink heavily every day, stopping suddenly can be dangerous. Talk to a doctor first.", "", extra="font-size:8pt;flex:none") + lab("A note to future me", 9) + '</div>')
    def tracker(m):
        return (f'<div class="pg"><div class="sub"><h1>Sober Days · {m}</h1><span>Month: ______________</span></div><div class="small">Colour a circle for every alcohol-free day. Write a word about the day if you like.</div>'
                + '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6pt;margin-top:8pt">' + "".join(f'<div style="border:1pt solid #ddd;border-radius:6pt;height:74pt;padding:4pt;position:relative"><span style="font-size:8pt;color:#999">{i}</span><div style="width:30pt;height:30pt;border:2pt solid var(--c);border-radius:50%;margin:4pt auto 0"></div></div>' for i in range(1, 32)) + '</div>'
                + row(box("Days this month", lines(1)), box("Total days", lines(1)), box("Money saved", lines(1))) + lab("Biggest win this month", 3) + '</div>')
    def daily():
        return ('<div class="pg"><div class="sub"><h1>Daily Check-in</h1><span>Date: ________  Day # ______</span></div>' + row(box("Mood", scale("low", "great")), box("Cravings", scale("none", "strong")), box("Sleep", scale("poor", "great")))
                + two(lab("This morning I intend to...", 4), lab("Tonight: how did it go?", 4)) + two(box("If a craving hit", lab("When & where", 1) + lab("What I felt", 1) + lab("What I did", 2)), box("Took care of myself by", items(["Ate proper meals", "Drank water", "Moved my body", "Talked to someone", "Went outside", "Rested"])))
                + two(lab("Grateful for", 4), lab("Tomorrow I'll", 4)) + '</div>')
    cravings = ('<div class="pg"><div class="sub"><h1>Craving Log</h1><span></span></div><div class="small">Cravings peak and pass, often within 20–30 minutes. Noting them helps you spot patterns.</div>'
                + tbl(["Date & time", "Where / who with", "Trigger", "Strength 1–10", "What I did", "Passed after"], ["14%", "17%", "18%", "11%", "", "11%"], 18, 26) + lab("Patterns I notice", 4) + '</div>')
    money = ('<div class="pg"><div class="sub"><h1>Milestones & Money Saved</h1><span></span></div><div class="small">Usual weekly spend on drinks: ________ → saved per day: ________</div>'
             + tbl(["Milestone", "Date reached", "Money saved", "How I'll celebrate"], ["22%", "16%", "16%", ""], 0) + '<table>' + "".join(f"<tr style='height:33pt'><td style='width:22%'><b>{m}</b></td><td style='width:16%'></td><td style='width:16%'></td><td></td></tr>" for m in ["24 hours", "3 days", "1 week", "2 weeks", "30 days", "60 days", "90 days", "6 months", "9 months", "1 year"]) + '</table>'
             + two(box("Changes I've noticed", items(["Better sleep", "More energy", "Clearer skin", "Better mood", "Saving money", ""])), box("Things I've done with the money", lines(6))) + '</div>')
    reflect = ('<div class="pg"><div class="sub"><h1>Weekly Reflection</h1><span>Week ending: ______</span></div>' + two(lab("What went well", 6), lab("What was hard", 6)) + two(lab("A situation I handled", 6), lab("Something to plan for next week", 6))
               + box("Letter to myself on day 1", lines(7)) + '</div>')
    return [why, tracker("Month 1"), tracker("Month 2"), tracker("Month 3"), daily(), daily(), daily(), cravings, money, reflect]

def ramadan():
    P = ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]
    goals = ('<div class="pg"><div class="sub"><h1>Ramadan Goals</h1><span>Ramadan ______ AH</span></div>' + row(box("Starts", lines(1)), box("Eid (expected)", lines(1)), box("Laylat al-Qadr nights", lines(1)))
             + two(box("Worship goals", items(["Pray all five on time", "Taraweeh", "Finish the Quran: ____ times", "Daily dhikr", "Learn a new surah", "Dua list"])), box("Character goals", items(["Patience", "Less screen time", "Kind words", "Help at home", "Forgive someone", ""])))
             + two(box("Charity plan", lab("Zakat due", 1) + lab("Sadaqah each day", 1) + lab("Causes", 2)), box("Health", items(["Water at suhoor & iftar", "Sleep plan", "Light exercise", "Less sugar & fried food", "", ""])))
             + lab("My intention (niyyah) for this Ramadan", 5) + '</div>')
    track = ('<div class="pg"><div class="sub"><h1>30-Day Tracker</h1><span></span></div><table><tr><th style="width:7%">Day</th><th style="width:8%">Fast</th>' + "".join(f"<th style='text-align:center;font-size:7.5pt'>{p}</th>" for p in P) + "<th style='font-size:7.5pt'>Taraweeh</th><th style='font-size:7.5pt'>Quran</th><th style='font-size:7.5pt'>Charity</th></tr>"
             + "".join(f"<tr style='height:21pt'><td style='text-align:center'>{i}</td>" + "<td></td>" * 9 + "</tr>" for i in range(1, 31)) + '</table></div>')
    quran = ('<div class="pg"><div class="sub"><h1>Quran Reading Tracker</h1><span>Goal: ____ khatm</span></div><div class="small">One juz a day finishes the Quran in 30 days. Colour each juz when you finish it.</div>'
             + '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:8pt;margin-top:8pt">' + "".join(f'<div style="border:1.5pt solid var(--c);border-radius:8pt;height:60pt;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font-size:15pt;color:var(--c)">{i}</b><span style="font-size:7pt;color:#999">Juz</span></div>' for i in range(1, 31)) + '</div>'
             + two(lab("Ayat that stayed with me", 7), lab("Reflections", 7)) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Ramadan Day ____</h1><span>Date: ______________</span></div>' + row(box("Suhoor", lines(2)), box("Iftar", lines(2)), box("Water (glasses)", '<div style="font-size:15pt;color:#ccc;margin-top:4pt">○○○○○○○○</div>'))
                + box("Prayers", '<div style="display:flex;justify-content:space-between;margin-top:5pt">' + "".join(f'<span><i style="display:inline-block;width:11pt;height:11pt;border:1.3pt solid #999;border-radius:3pt;vertical-align:middle;margin-right:4pt"></i>{p}</span>' for p in P + ["Taraweeh"]) + '</div>', extra="flex:none")
                + two(box("Quran today", lab("From – to", 1) + lab("Pages / juz", 1)), box("Good deed today", lines(2))) + two(lab("Dua for today", 4), lab("Grateful for", 4)) + lab("Reflection", 13) + '</div>')
    meals = ('<div class="pg"><div class="sub"><h1>Suhoor & Iftar Meal Plan</h1><span>Week ____</span></div><table><tr><th style="width:12%"></th><th>Suhoor</th><th>Iftar</th><th style="width:20%">Shopping</th></tr>'
             + "".join(f"<tr style='height:62pt'><td><b>{d}</b></td><td></td><td></td><td></td></tr>" for d in WD) + '</table>' + two(box("Guests / iftar invites", lines(4)), box("Prep ahead", lines(4))) + '</div>')
    deeds = ('<div class="pg"><div class="sub"><h1>Charity & Good Deeds</h1><span></span></div>' + tbl(["Date", "Who / what", "Amount or deed", "Notes"], ["13%", "35%", "22%", ""], 14, 25)
             + box("Good deed ideas", '<div class="cols">' + "".join(f'<div>{items(xs)}</div>' for xs in [["Feed a fasting person", "Visit someone ill", "Call a relative", "Smile and greet"], ["Donate clothes", "Help a neighbour", "Share an iftar", "Plant something"]]) + '</div>')
             + box("Zakat al-Fitr", lab("Paid for (names)", 1) + lab("Amount & date", 1)) + '</div>')
    eid = ('<div class="pg"><div class="sub"><h1>Eid Planner & Reflection</h1><span></span></div>' + two(box("Eid to-do", items(["Zakat al-Fitr paid", "Outfits ready", "Gifts / Eidi", "Food & sweets", "Prayer time & place", "Visits planned"])), box("Gift list", tbl(["Who", "Gift", "✓"], ["38%", "", "12%"], 6, 20)))
           + two(lab("What I learned this Ramadan", 7), lab("Habits I'll keep", 7)) + lab("My dua for the year ahead", 5) + '</div>')
    return [goals, track, quran] + [day() for _ in range(6)] + [meals, deeds, eid]

PRODUCTS = [("Seed-Starting-Log", "#5c940d", "#f4fce3", seeds), ("Fertility-Journal", "#d6336c", "#fff0f6", fertility), ("Kids-Feelings-Workbook", "#f59f00", "#fff9db", feelings),
            ("Sobriety-Tracker-Journal", "#1c7ed6", "#e7f5ff", sobriety), ("Ramadan-Planner", "#087f5b", "#e6fcf5", ramadan)]
