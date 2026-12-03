# Round 23 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def grief():
    about = ('<div class="pg"><div class="sub"><h1>Remembering</h1><span></span></div><div class="small">There is no right way to grieve. Use these pages when they help, skip them when they don\'t.</div>'
             + row(box("Their name", lines(1), 2), box("Born", lines(1)), box("Died", lines(1))) + box("A photo or something that reminds me of them", '<div style="height:150pt"></div>')
             + two(lab("Who they were to me", 5), lab("Things they loved", 5)) + two(lab("Their sayings and habits", 5), lab("What I want to remember always", 5)) + '</div>')
    def daily():
        return ('<div class="pg"><div class="sub"><h1>Today</h1><span>Date: ______________</span></div>' + row(box("How heavy today feels", scale("light", "very heavy"), 2), box("Sleep", lines(1)), box("Ate?", '<div class="small" style="margin-top:3pt">☐ yes ☐ a little ☐ no</div>'))
                + box("Feelings today", '<div class="small" style="line-height:2;margin-top:3pt">☐ sad ☐ numb ☐ angry ☐ guilty ☐ anxious ☐ lonely ☐ relieved ☐ grateful ☐ tired ☐ okay ☐ ________</div>')
                + lab("What's on my mind", 8) + two(lab("A memory that came up", 5), lab("One small thing I did for myself", 5)) + two(lab("Who I talked to or could reach out to", 3), lab("Something I'm grateful for", 3)) + '</div>')
    letter = ('<div class="pg"><div class="sub"><h1>A Letter to You</h1><span>Date: ______________</span></div><div class="small">Write what you wish you could say: thank you, sorry, I miss you, news they\'d want to hear.</div>'
              + '<div style="font-size:13pt;margin:10pt 0 2pt">Dear ________________,</div>' + lines(26) + '</div>')
    memories = ('<div class="pg"><div class="sub"><h1>Memories</h1><span></span></div>' + "".join(f'<div class="box" style="margin-bottom:6pt"><b>{t}</b>{lines(5)}</div>' for t in ["A favourite day together", "Something that made us laugh", "A lesson they taught me", "A place that reminds me of them", "Something others have shared about them", "What I'd tell them about today"]) + '</div>')
    dates = ('<div class="pg"><div class="sub"><h1>Hard Days & Support</h1><span></span></div><div class="small">Birthdays, anniversaries and holidays can be hard. Plan ahead so you\'re not alone.</div>'
             + tbl(["Date", "Why it matters", "What might help", "Who I'll be with"], ["13%", "27%", "", "22%"], 12, 32)
             + two(box("People I can call", tbl(["Name", "Number"], ["", "40%"], 6, 22)), box("Things that help on bad days", items(["Going for a walk", "Talking to a friend", "Writing here", "Looking at photos", "Resting without guilt", "", "", ""])))
             + box("Extra support", '<div class="small" style="margin-top:3pt;line-height:1.7">If grief feels too much to carry, talk to your doctor or a bereavement service, or call a support line in your country. If you ever feel unsafe, contact emergency services.</div>') + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Looking Back on the Week</h1><span>Week of: ______________</span></div><table><tr><th style="width:12%"></th><th style="width:22%">How I felt</th><th>What helped / what was hard</th></tr>'
            + "".join(f"<tr style='height:52pt'><td>{d}</td><td></td><td></td></tr>" for d in WD) + '</table>' + two(lab("Something I noticed this week", 7), lab("Something gentle for next week", 7)) + '</div>')
    return [about, daily(), daily(), daily(), letter, memories, week, dates]

def potty():
    WDS = WD
    ready = ('<div class="pg"><div class="sub"><h1>Getting Ready</h1><span>Child: ______________</span></div>' + two(box("Signs they might be ready", items(["Stays dry for 2 hours", "Tells you when nappy is wet or dirty", "Shows interest in the toilet", "Can pull pants up and down", "Can follow simple instructions", "Dislikes a wet nappy"])),
             box("What you'll need", items(["Potty or toilet seat", "Step stool", "Pants (lots!)", "Spare clothes", "Wipes & bags", "Reward stickers", "Waterproof sheet", "Travel potty"])))
             + two(lab("Words we'll use (wee, poo, potty...)", 3), lab("Our start date and why", 3)) + box("Tips", '<div class="small" style="line-height:1.8;margin-top:3pt">Stay calm and positive · Offer the potty after waking, meals and before going out · Praise trying, not just success · Expect accidents, they\'re part of learning · Keep the same routine at nursery and with grandparents</div>')
             + lab("Notes", 6) + '</div>')
    def log():
        return ('<div class="pg"><div class="sub"><h1>Daily Potty Log</h1><span>Date: ______________</span></div><div class="small">Tick each time: W = wee, P = poo, A = accident, T = tried</div><table><tr><th style="width:16%">Time</th><th style="width:10%;text-align:center">W</th><th style="width:10%;text-align:center">P</th><th style="width:10%;text-align:center">A</th><th style="width:10%;text-align:center">T</th><th>Notes (drinks, mood, where)</th></tr>'
                + "".join(f"<tr style='height:34pt'><td>{t}</td><td></td><td></td><td></td><td></td><td></td></tr>" for t in ["Wake up", "7:00", "8:00", "9:00", "10:00", "11:00", "12:00", "1:00", "2:00", "3:00", "4:00", "5:00", "6:00", "Bedtime", "Night"]) + '</table>'
                + row(box("Dry at nap?", '<div class="small" style="margin-top:3pt">☐ yes ☐ no</div>'), box("Dry overnight?", '<div class="small" style="margin-top:3pt">☐ yes ☐ no</div>'), box("Stickers earned", lines(1))) + '</div>')
    def chart(title, sub):
        return (f'<div class="pg"><div class="sub"><h1>{title}</h1><span>{sub}</span></div><div class="small" style="text-align:center">Add a sticker or colour a star every time!</div><div style="display:grid;grid-template-columns:110pt repeat(7,1fr);gap:4pt;margin-top:8pt">'
                + '<div></div>' + "".join(f'<div style="text-align:center;font-weight:700;color:var(--c);font-size:11pt">{d}</div>' for d in WDS)
                + "".join(f'<div style="display:flex;align-items:center;font-weight:700;font-size:10pt">Week {w}</div>' + "".join('<div style="border:1.5pt solid #ddd;border-radius:6pt;height:74pt;display:flex;align-items:center;justify-content:center;font-size:28pt;color:#eee">★</div>' for _ in WDS) for w in range(1, 7)) + '</div>'
                + '<div style="display:flex;gap:10pt;margin-top:14pt">' + "".join(f'<div class="box" style="flex:1;text-align:center"><b>{n} stickers</b><div style="margin-top:4pt">{lines(1)}</div><div class="small">my prize</div></div>' for n in (5, 15, 30)) + '</div></div>')
    big = ('<div class="pg"><div class="sub"><h1>I Did It!</h1><span>Name: ______________</span></div><div class="small" style="text-align:center">Colour a circle each time you use the potty. Can you fill them all?</div><div style="display:grid;grid-template-columns:repeat(8,1fr);gap:8pt;margin-top:12pt">'
           + "".join(f'<div style="border:2pt solid var(--c);border-radius:50%;aspect-ratio:1;display:flex;align-items:center;justify-content:center;font-size:14pt;font-weight:700;color:#ccc">{i}</div>' for i in range(1, 65)) + '</div>'
           + '<div style="text-align:center;font-size:22pt;font-weight:700;color:var(--c);margin-top:18pt">Superstar!</div></div>')
    cert = ('<div class="pg" style="display:flex;flex-direction:column;justify-content:center"><div style="border:6pt double var(--c);border-radius:14pt;padding:40pt 30pt;text-align:center;margin:40pt 10pt">'
            + '<div style="font-size:34pt;font-weight:700;color:var(--c)">Potty Champion</div><div style="font-size:14pt;margin:18pt 0 6pt">This certificate is awarded to</div><div style="border-bottom:1.5pt solid #999;height:34pt;margin:0 40pt"></div>'
            + '<div style="font-size:14pt;margin:18pt 0">for learning to use the potty like a big kid!</div><div style="font-size:44pt;color:var(--c)">★ ★ ★</div><div style="display:flex;justify-content:space-between;margin:30pt 30pt 0;font-size:11pt"><span>Date: ______________</span><span>Signed: ______________</span></div></div></div>')
    return [ready, log(), log(), chart("Sticker Chart", "Weeks 1–6"), big, cert]

def menopause():
    profile = ('<div class="pg"><div class="sub"><h1>My Menopause Profile</h1><span>Bring to appointments</span></div>' + row(box("Age", lines(1)), box("Last period", lines(1)), box("Stage", '<div class="small" style="margin-top:3pt">☐ peri ☐ meno ☐ post ☐ not sure</div>', 2))
               + box("Current treatment & supplements", tbl(["Name", "Dose", "Started", "Effect"], ["30%", "16%", "15%", ""], 6, 22))
               + two(lab("Main symptoms right now", 6), lab("What I've tried and how it went", 6)) + two(lab("Family history (menopause age, heart, bones, breast)", 4), lab("Questions for my doctor", 4)) + '</div>')
    SYM = ["Hot flushes", "Night sweats", "Sleep problems", "Low mood", "Anxiety", "Brain fog", "Fatigue", "Joint aches", "Headaches", "Palpitations", "Low libido", "Vaginal dryness", "Bloating", "Irritability"]
    week = ('<div class="pg"><div class="sub"><h1>Weekly Symptom Tracker</h1><span>Week of: ______________</span></div><div class="small">Score each day: 0 none · 1 mild · 2 moderate · 3 severe</div><table><tr><th style="width:24%">Symptom</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:28pt'><td>{s}</td>" + "<td></td>" * 7 + "</tr>" for s in SYM + ["", ""]) + "<tr style='height:28pt'><td><b>Bleeding / spotting</b></td>" + "<td></td>" * 7 + "</tr>" + '</table>'
            + two(lab("Possible triggers (alcohol, caffeine, stress, spicy food...)", 3), lab("What helped", 3)) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Daily Check-in</h1><span>Date: ______________</span></div>' + row(box("Hot flushes (count)", lines(1)), box("Night sweats", '<div class="small" style="margin-top:3pt">☐ none ☐ some ☐ soaked</div>'), box("Sleep hours", lines(1)))
                + row(box("Mood", scale("low", "great")), box("Energy", scale("drained", "lots")), box("Focus", scale("foggy", "sharp")))
                + two(box("Lifestyle", lab("Exercise", 1) + lab("Alcohol & caffeine", 1) + lab("Water", 1) + lab("Stress level", 1)), box("Body", lab("Period / bleeding", 1) + lab("Aches & pains", 1) + lab("Skin, hair & other", 2)))
                + lab("How I'm feeling", 11) + lab("Kind thing I did for myself", 3) + '</div>')
    month = ('<div class="pg"><div class="sub"><h1>Monthly Overview</h1><span>Month: ______________</span></div><div class="small">Mark each day: ● period · ○ spotting · H bad flushes · N bad night · M low mood</div><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:5pt;margin-top:6pt">'
             + "".join(f'<div style="text-align:center;font-weight:700;font-size:9pt">{d}</div>' for d in WD) + '<div style="border:1.2pt solid #ccc;border-radius:4pt;height:70pt"></div>' * 35 + '</div>'
             + two(lab("Worst symptoms this month", 7), lab("Changes to try next month", 7)) + '</div>')
    appts = ('<div class="pg"><div class="sub"><h1>Appointments & Treatment Changes</h1><span></span></div>' + tbl(["Date", "Who", "What we discussed", "Changes / prescriptions", "Review date"], ["11%", "15%", "", "26%", "12%"], 14, 40)
             + box("Not medical advice", '<div class="small" style="margin-top:3pt">This journal helps you notice patterns and share them with a health professional. Always speak to your doctor about symptoms and treatment.</div>') + '</div>')
    return [profile, week, week, day(), day(), month, appts]

def tennis():
    profile = ('<div class="pg"><div class="sub"><h1>My Tennis Profile</h1><span>Season: ______</span></div>' + row(box("Name", lines(1), 2), box("Rating / level", lines(1)), box("Plays", '<div class="small" style="margin-top:3pt">☐ right ☐ left</div>'))
               + two(box("My game", lab("Strengths", 2) + lab("Weaknesses", 2) + lab("Favourite shot", 1)), box("Kit", lab("Racket & string", 1) + lab("Tension", 1) + lab("Restrung on", 1) + lab("Shoes", 1)))
               + box("Season goals", tbl(["Goal", "How I'll work on it", "By", "Done ✓"], ["30%", "", "12%", "10%"], 5, 26)) + lab("Coach's notes", 6) + '</div>')
    match = ('<div class="pg"><div class="sub"><h1>Match Log</h1><span>Date: ______________</span></div>' + row(box("Opponent", lines(1), 2), box("Event / league", lines(1), 2), box("Surface", '<div class="small" style="margin-top:3pt">☐ hard ☐ clay ☐ grass ☐ indoor</div>', 2))
             + '<table><tr><th style="width:22%"></th><th style="text-align:center">Set 1</th><th style="text-align:center">Set 2</th><th style="text-align:center">Set 3</th><th style="text-align:center">Result</th></tr>' + "".join(f"<tr style='height:26pt'><td>{x}</td><td></td><td></td><td></td><td></td></tr>" for x in ["Me", "Opponent"]) + '</table>'
             + '<table style="margin-top:6pt"><tr><th style="width:34%">Stat</th><th style="text-align:center">Count</th><th style="width:34%">Stat</th><th style="text-align:center">Count</th></tr>' + "".join(f"<tr style='height:24pt'><td>{a}</td><td></td><td>{b}</td><td></td></tr>" for a, b in [("1st serves in / total", "Aces"), ("Double faults", "Winners"), ("Unforced errors", "Break points won"), ("Net points won", "Break points saved")]) + '</table>'
             + two(box("Opponent", lab("Their strengths", 2) + lab("Their weaknesses", 2)), box("My game today", lab("What worked", 2) + lab("What didn't", 2)))
             + row(box("Focus", scale("poor", "locked in")), box("Fitness", scale("tired", "strong"))) + lab("Next time I will...", 7) + '</div>')
    practice = ('<div class="pg"><div class="sub"><h1>Practice Session</h1><span>Date: __________  Time: ______</span></div>' + row(box("With", lines(1), 2), box("Focus for today", lines(1), 3))
                + '<table><tr><th style="width:30%">Drill</th><th style="width:12%">Minutes</th><th style="width:18%">Success rate</th><th>Notes</th></tr>' + "".join("<tr style='height:38pt'><td></td><td></td><td></td><td></td></tr>" for _ in range(9)) + '</table>'
                + two(box("Serve check", lab("Toss", 1) + lab("Trophy position", 1) + lab("Follow-through", 1)), box("Footwork & fitness", lab("Split step", 1) + lab("Recovery", 1) + lab("Conditioning", 1))) + lab("What clicked today", 5) + '</div>')
    record = ('<div class="pg"><div class="sub"><h1>Season Record</h1><span>Won: ____  Lost: ____</span></div>' + tbl(["Date", "Opponent", "Event", "Score", "W/L", "Key lesson"], ["11%", "20%", "16%", "16%", "7%", ""], 24, 30) + '</div>')
    return [profile, match, match, match, practice, practice, record]

def times():
    def table_page(a, b):
        def block(n):
            return (f'<div class="box" style="margin-bottom:6pt"><b style="font-size:13pt">{n} times table</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:2pt 18pt;margin-top:5pt;font-size:14pt;font-family:Arial,Helvetica,sans-serif">'
                    + "".join(f'<div style="display:flex;align-items:center;height:29pt">{i} × {n} = <span style="display:inline-block;width:52pt;border-bottom:1.3pt solid #999;margin-left:6pt"></span></div>' for i in range(1, 13)) + '</div></div>')
        return f'<div class="pg"><div class="sub"><h1>{a} and {b} Times Tables</h1><span>Name: __________  Date: ______</span></div>' + block(a) + block(b) + row(box("My time", lines(1)), box("Score / 24", lines(1)), box("Tricky ones", lines(1), 2)) + '</div>'
    grid = ('<div class="pg"><div class="sub"><h1>Multiplication Grid</h1><span>Fill in the missing numbers</span></div><table style="font-family:Arial,Helvetica,sans-serif"><tr><th style="text-align:center;width:7.6%">×</th>' + "".join(f"<th style='text-align:center'>{i}</th>" for i in range(1, 13)) + '</tr>'
            + "".join(f"<tr style='height:48pt'><th style='text-align:center'>{r}</th>" + "".join(f"<td style='text-align:center;font-size:12pt;color:#555'>{r * c if (r * 7 + c * 3) % 4 == 0 or r == 1 or c == 1 else ''}</td>" for c in range(1, 13)) + "</tr>" for r in range(1, 13)) + '</table>'
            + '<div class="small" style="margin-top:8pt">Tip: every number appears twice (3 × 4 and 4 × 3) — use the ones you know to fill in the rest.</div></div>')
    ref = ('<div class="pg"><div class="sub"><h1>Times Tables Reference</h1><span>Keep this handy</span></div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6pt;font-family:Arial,Helvetica,sans-serif">'
           + "".join(f'<div class="box" style="padding:5pt 7pt"><b style="color:var(--c);font-size:12pt">{n}×</b>' + "".join(f'<div style="font-size:10pt;line-height:1.6">{i} × {n} = <b>{i * n}</b></div>' for i in range(1, 13)) + '</div>' for n in range(1, 13)) + '</div></div>')
    import random; random.seed(7)
    def mixed(k):
        qs = [(random.randint(2, 12), random.randint(2, 12)) for _ in range(60)]
        return (f'<div class="pg"><div class="sub"><h1>Mixed Practice {k}</h1><span>Name: __________  Time: ______  Score: ___/60</span></div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2pt 16pt;font-size:13.5pt;font-family:Arial,Helvetica,sans-serif;margin-top:4pt">'
                + "".join(f'<div style="display:flex;align-items:center;height:30.5pt"><span style="width:22pt;color:#999;font-size:9pt">{i + 1}.</span>{a} × {b} = <span style="display:inline-block;width:40pt;border-bottom:1.3pt solid #999;margin-left:5pt"></span></div>' for i, (a, b) in enumerate(qs)) + '</div></div>')
    def missing():
        qs = [(random.randint(2, 12), random.randint(2, 12)) for _ in range(40)]
        cell = lambda a, b, i: (f"{a} × ___ = {a * b}" if i % 3 == 0 else (f"___ × {b} = {a * b}" if i % 3 == 1 else f"{a * b} ÷ {a} = ___"))
        return ('<div class="pg"><div class="sub"><h1>Missing Numbers & Division</h1><span>Name: __________  Score: ___/40</span></div><div style="display:grid;grid-template-columns:repeat(2,1fr);gap:2pt 20pt;font-size:14pt;font-family:Arial,Helvetica,sans-serif;margin-top:4pt">'
                + "".join(f'<div style="display:flex;align-items:center;height:32pt"><span style="width:24pt;color:#999;font-size:9pt">{i + 1}.</span>{cell(a, b, i)}</div>' for i, (a, b) in enumerate(qs)) + '</div>'
                + box("Word problems", '<div class="small" style="line-height:2.2;margin-top:3pt">1. There are 6 boxes with 8 pencils in each. How many pencils? ________<br>2. 7 friends share 63 sweets equally. How many each? ________<br>3. A spider has 8 legs. How many legs do 9 spiders have? ________</div>', extra="margin-top:8pt") + '</div>')
    def tracker():
        return ('<div class="pg"><div class="sub"><h1>My Progress</h1><span>Name: ______________</span></div><div class="small">Colour a star when you know a table by heart. Record your best time for each test.</div>'
                + '<table style="margin-top:6pt"><tr><th style="width:18%">Table</th><th style="text-align:center">Practised</th><th style="text-align:center">Know it!</th><th style="text-align:center">Best time</th><th style="text-align:center">Best score</th></tr>'
                + "".join(f"<tr style='height:44pt'><td style='font-size:13pt;font-weight:700'>{n} ×</td><td style='text-align:center;font-size:20pt;color:#ddd'>☆ ☆ ☆</td><td style='text-align:center;font-size:24pt;color:#ddd'>★</td><td></td><td></td></tr>" for n in range(1, 13)) + '</table>'
                + lab("Tables I need to practise", 6) + '</div>')
    return [ref, grid, table_page(2, 5), table_page(10, 3), table_page(4, 8), table_page(6, 7), table_page(9, 11), table_page(12, 3), mixed(1), mixed(2), missing(), tracker()]

PRODUCTS = [("Grief-Journal", "#5c7cfa", "#edf2ff", grief), ("Potty-Training-Chart", "#f08c00", "#fff9db", potty), ("Menopause-Symptom-Tracker", "#ae3ec9", "#f8f0fc", menopause),
            ("Tennis-Journal", "#2f9e44", "#ebfbee", tennis), ("Times-Tables-Practice", "#1971c2", "#e7f5ff", times)]
