# Round 26 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def knitting():
    def project():
        return ('<div class="pg"><div class="sub"><h1>Project Page</h1><span>Started: ______  Finished: ______</span></div>' + row(box("Project", lines(1), 2), box("Pattern / designer", lines(1), 2), box("For", lines(1)))
                + two(box("Yarn", lab("Brand & colourway", 1) + lab("Weight & fibre", 1) + lab("Dye lot", 1) + lab("Skeins used / needed", 1)), box("Tools & size", lab("Needles / hook size", 1) + lab("Size made", 1) + lab("Gauge (sts × rows / 10 cm)", 1) + lab("Notions", 1)))
                + row(box("Yarn label / swatch", '<div style="height:120pt"></div>'), box("Photo of the finished piece", '<div style="height:120pt"></div>'))
                + box("Changes I made", lines(4)) + row(box("Cost", lines(1)), box("Time spent", lines(1)), box("Rating", '<div style="font-size:16pt;color:#ccc;margin-top:3pt">★ ★ ★ ★ ★</div>')) + lab("Notes for next time", 3) + '</div>')
    counter = ('<div class="pg"><div class="sub"><h1>Row Counter</h1><span>Project: ______________</span></div><div class="small">Colour or cross off a box for every row or round.</div>'
               + '<div style="display:grid;grid-template-columns:repeat(10,1fr);gap:3pt;margin-top:6pt">' + "".join(f'<div style="border:1pt solid #ccc;height:22pt;font-size:6.5pt;color:#aaa;padding:1pt 2pt">{i}</div>' for i in range(1, 201)) + '</div>'
               + two(box("Increases / decreases", lines(7)), box("Repeats", lines(7))) + '</div>')
    stash = ('<div class="pg"><div class="sub"><h1>Yarn Stash</h1><span>Page ____</span></div><table><tr><th style="width:22%">Brand & name</th><th style="width:13%">Colour</th><th style="width:10%">Weight</th><th style="width:12%">Fibre</th><th style="width:8%">Skeins</th><th style="width:10%">Metres</th><th style="width:10%">Bought</th><th>Earmarked for</th></tr>'
             + ("<tr style='height:28pt'>" + "<td></td>" * 8 + "</tr>") * 22 + '</table></div>')
    needles = ('<div class="pg"><div class="sub"><h1>Needles & Hooks</h1><span></span></div><table><tr><th style="width:16%">Size (mm)</th><th style="width:10%">US</th><th>Straight</th><th>Circular (lengths)</th><th>DPNs</th><th>Hook</th></tr>'
               + "".join(f"<tr style='height:24pt'><td>{mm}</td><td>{us}</td><td></td><td></td><td></td><td></td></tr>" for mm, us in [("2.0", "0"), ("2.25", "1"), ("2.75", "2"), ("3.0", "–"), ("3.25", "3"), ("3.5", "4"), ("3.75", "5"), ("4.0", "6"), ("4.5", "7"), ("5.0", "8"), ("5.5", "9"), ("6.0", "10"), ("6.5", "10.5"), ("8.0", "11"), ("9.0", "13"), ("10.0", "15"), ("12.0", "17")]) + '</table>'
               + two(box("Notions I have", items(["Stitch markers", "Cable needle", "Tapestry needles", "Row counter", "Blocking mats & pins", "Measuring tape"])), box("Need to buy", lines(6))) + lab("Notes", 6) + '</div>')
    queue = ('<div class="pg"><div class="sub"><h1>Project Queue & Wishlist</h1><span></span></div>' + tbl(["Pattern", "Designer / source", "Yarn needed", "For", "Priority"], ["26%", "20%", "22%", "14%", ""], 16, 28)
             + two(box("Gifts to make", tbl(["Who", "What", "By"], ["30%", "", "20%"], 6, 22)), box("Techniques to learn", items(["Cables", "Colourwork", "Brioche", "Magic loop", "Amigurumi", "Granny squares"]))) + '</div>')
    gauge = ('<div class="pg"><div class="sub"><h1>Gauge Swatch Log</h1><span></span></div><div class="small">Knit or crochet a swatch at least 15 cm square, wash and block it, then measure across the middle 10 cm.</div>'
             + tbl(["Date", "Yarn", "Needle / hook", "Stitches / 10 cm", "Rows / 10 cm", "After blocking", "Pattern gauge"], ["10%", "22%", "12%", "13%", "12%", "14%", ""], 18, 30)
             + box("Abbreviations I keep forgetting", '<div class="cols"><div>' + lines(5) + '</div><div>' + lines(5) + '</div></div>') + '</div>')
    return [project(), project(), project(), project(), counter, counter, stash, needles, queue, gauge]

def learner():
    info = ('<div class="pg"><div class="sub"><h1>Learner Driver Log</h1><span>Started: ______________</span></div>' + row(box("Learner", lines(1), 2), box("Licence / permit no.", lines(1)), box("Test date", lines(1)))
            + two(box("Supervising drivers", lab("Name & licence no.", 1) + lab("Name & licence no.", 1) + lab("Instructor & phone", 1)), box("Hours goal", lab("Total hours needed", 1) + lab("Night hours needed", 1) + lab("Check your local rules", 1)))
            + box("Before every drive", items(["Licence / permit with you", "Learner plates on", "Mirrors & seat adjusted", "Phone away", "Seatbelts on", "Plan the route"]))
            + box("Hours summary", tbl(["", "Day", "Night", "Total"], ["40%", "", "", ""], 0) + '<table>' + "".join(f"<tr style='height:28pt'><td style='width:40%'>{x}</td><td></td><td></td><td></td></tr>" for x in ["Page 1", "Page 2", "Page 3", "Page 4", "Total so far"]) + '</table>') + '</div>')
    def log():
        return ('<div class="pg"><div class="sub"><h1>Driving Log</h1><span>Page ____</span></div><table><tr><th style="width:10%">Date</th><th style="width:9%">Start</th><th style="width:9%">End</th><th style="width:8%">Mins</th><th style="width:8%">Night?</th><th style="width:12%">Conditions</th><th>Route & skills practised</th><th style="width:11%">Supervisor</th></tr>'
                + ("<tr style='height:27pt'>" + "<td></td>" * 8 + "</tr>") * 22 + '</table><div class="small">Conditions: D dry · W wet · F fog · S snow/ice · H heavy traffic</div></div>')
    skills = [("Getting started", ["Cockpit drill", "Moving off & stopping", "Steering", "Clutch control / gears", "Mirrors & signals", "Speed control"]), ("Junctions", ["Turning left", "Turning right", "Emerging", "Roundabouts", "Crossroads", "Traffic lights"]),
              ("Manoeuvres", ["Parallel parking", "Bay parking (forward)", "Bay parking (reverse)", "Three-point turn", "Pulling up on the right", "Hill starts"]), ("Roads & conditions", ["Dual carriageways", "Motorway / highway", "Country roads", "Town centre", "Night driving", "Rain"]),
              ("Safety", ["Emergency stop", "Hazard perception", "Following distance", "Pedestrian crossings", "Cyclists & motorbikes", "Independent driving / sat nav"])]
    sk = ('<div class="pg"><div class="sub"><h1>Skills Checklist</h1><span></span></div><table><tr><th style="width:40%">Skill</th><th style="text-align:center">Introduced</th><th style="text-align:center">With help</th><th style="text-align:center">On my own</th><th style="text-align:center">Test ready</th></tr>'
          + "".join(f"<tr><td colspan='5' style='background:var(--s);font-weight:700'>{g}</td></tr>" + "".join(f"<tr style='height:17pt'><td>{s}</td><td></td><td></td><td></td><td></td></tr>" for s in ss) for g, ss in skills) + '</table></div>')
    notes = ('<div class="pg"><div class="sub"><h1>Lesson Notes</h1><span>Date: ______________</span></div>' + row(box("Lesson with", lines(1)), box("Duration", lines(1)), box("Confidence", scale("nervous", "confident")))
             + two(lab("What we practised", 6), lab("What went well", 6)) + two(lab("What to work on", 6), lab("Questions to ask", 6)) + lab("Notes", 10) + '</div>')
    test = ('<div class="pg"><div class="sub"><h1>Test Day Checklist</h1><span>Test date: ______  Time: ______</span></div>' + two(box("Bring", items(["Licence / permit", "Theory test pass (if needed)", "Glasses / contacts", "Test booking confirmation", "Car documents if using own car", "Water"])), box("The night before", items(["Good sleep", "Check the car: lights, tyres, wipers", "Plan route to test centre", "Lay out comfortable shoes", "Eat a proper breakfast", "Arrive 15 min early"])))
            + box("Mock test results", tbl(["Date", "Minor faults", "Serious", "Areas to improve"], ["14%", "14%", "12%", ""], 6, 28)) + lab("How I'll stay calm", 9) + box("Result", '<div class="small" style="margin-top:4pt">☐ Passed!  ☐ Next time · Date: ________</div>' + lines(2)) + '</div>')
    return [info, log(), log(), log(), log(), sk, notes, notes, test]

def postpartum():
    plan = ('<div class="pg"><div class="sub"><h1>My Postpartum Plan</h1><span>Due / birth date: ______</span></div>' + two(box("Support people", lab("Partner / main helper", 1) + lab("Family & friends", 2) + lab("Midwife / health visitor", 1) + lab("Doctor", 1)), box("Who's doing what", lab("Meals", 1) + lab("Laundry & cleaning", 1) + lab("Older kids / pets", 1) + lab("Night feeds / help", 1)))
            + two(box("Visitors", lab("Welcome when", 2) + lab("Please bring / do", 2)), box("Postpartum kit", items(["Maternity pads", "Peri bottle", "Nipple cream", "Comfy pants", "Water bottle", "Snacks by the bed"])))
            + box("Important numbers", tbl(["Who", "Number"], ["50%", ""], 5, 20)) + lab("What I want to remember to ask for", 4) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Recovery Check-in</h1><span>Date: ______  Baby is ____ days old</span></div>' + row(box("Mood", scale("low", "good")), box("Energy", scale("empty", "full")), box("Pain", scale("none", "a lot")))
                + two(box("My body", items(["Bleeding: light / medium / heavy", "Stitches / scar OK", "Breasts / feeding comfort", "Bowels OK", "Took pain relief", "Pelvic floor exercises"])), box("Basics", lab("Water (glasses)", 1) + lab("Meals & snacks", 1) + lab("Sleep (hours, total)", 1) + lab("Fresh air / short walk", 1)))
                + '<table><tr><th style="width:18%">Time</th><th>Medicine / dose</th><th style="width:40%">Notes</th></tr>' + "<tr style='height:22pt'><td></td><td></td><td></td></tr>" * 5 + '</table>'
                + two(lab("Today I feel", 5), lab("Someone helped me by", 5)) + lab("One kind thing for myself tomorrow", 3) + '</div>')
    mood = ('<div class="pg"><div class="sub"><h1>Mood Tracker · 6 Weeks</h1><span></span></div><div class="small">Colour each day: green good, yellow OK, orange hard, red very hard. Baby blues often ease within two weeks; feelings that last longer or feel heavy are worth talking about.</div>'
            + '<table style="margin-top:6pt"><tr><th style="width:12%">Week</th>' + "".join(f"<th style='text-align:center'>Day {i}</th>" for i in range(1, 8)) + '</tr>' + "".join(f"<tr style='height:52pt'><td><b>{w}</b></td>" + "<td></td>" * 7 + "</tr>" for w in range(1, 7)) + '</table>'
            + box("Talk to your midwife, doctor or health visitor if you", '<div class="small" style="line-height:1.8;margin-top:3pt">feel low, hopeless or numb most days for more than two weeks · can\'t sleep even when baby sleeps · feel anxious or panicky a lot · have thoughts of harming yourself or your baby (get help straight away).</div>')
            + lab("Notes", 4) + '</div>')
    warning = ('<div class="pg"><div class="sub"><h1>Physical Warning Signs</h1><span></span></div>' + box("Call your doctor, midwife or emergency services straight away for", '<div class="small" style="line-height:1.9;margin-top:3pt">Heavy bleeding (soaking a pad an hour) or large clots · Fever of 38°C / 100.4°F or more · Chest pain or trouble breathing · Severe headache or vision changes · A red, painful, swollen calf · Wound that is red, hot, leaking or opening · Smelly discharge · Breast that is red, hot and painful with fever</div>')
               + two(box("My numbers", lab("Maternity unit", 1) + lab("Midwife", 1) + lab("Out of hours", 1)), box("Questions for my 6-week check", lines(5)))
               + box("Appointments", tbl(["Date", "Who", "For", "Notes"], ["14%", "22%", "22%", ""], 11, 26)) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Reflection</h1><span>Week ____</span></div>' + two(lab("Wins this week (big or small)", 6), lab("What was hard", 6)) + two(lab("How my body is healing", 6), lab("What I need more of", 6))
            + box("Movement & rest", items(["Gentle walks", "Pelvic floor exercises", "Naps when possible", "Time outside", "Time for me", "Asked for help"])) + lab("A note to myself", 4) + '</div>')
    return [plan, day(), day(), day(), day(), mood, warning, week, week]

def kids_travel():
    me = ('<div class="pg"><div class="sub"><h1>My Travel Journal</h1><span></span></div>' + '<div style="display:flex;gap:10pt"><div class="box" style="flex:1;height:150pt;text-align:center"><b>Draw yourself as a traveller!</b></div><div style="flex:1">'
          + box("All about me", lab("Name", 1) + lab("Age", 1) + lab("I live in", 1)) + '</div></div>' + two(box("Where we're going", lines(3)), box("How we'll get there", items(["Plane ✈️", "Car 🚗", "Train 🚆", "Boat ⛴️", "Bus 🚌", ""])))
          + two(box("Who's coming", lines(4)), box("I'm most excited about", lines(4))) + box("Things I want to see or do", items(["", "", "", ""])) + '</div>')
    pack = ('<div class="pg"><div class="sub"><h1>My Packing List</h1><span>Tick it when it\'s in your bag!</span></div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Clothes", ["T-shirts", "Shorts / trousers", "Pyjamas", "Socks & pants", "Jumper", "Swimsuit", "Hat", "Shoes"]), ("Fun stuff", ["Book", "Colouring pens", "Headphones", "Cuddly toy", "Card game", "This journal!", "", ""])])
            + '</div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Wash bag", ["Toothbrush", "Toothpaste", "Hairbrush", "Sun cream", "", ""]), ("Snacks for the journey", ["", "", "", "", "", ""])]) + '</div>' + box("Don't forget!", lines(3)) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Day ____</h1><span>Date: ______  Where: ______________</span></div>' + row(box("Weather", '<div style="font-size:18pt;margin-top:3pt">☀️ ⛅ 🌧️ ❄️ 🌬️</div>'), box("Today I felt", '<div style="font-size:18pt;margin-top:3pt">😀 🙂 😐 😴 🤩</div>'))
                + box("Draw the best thing you saw today", '<div style="height:200pt"></div>') + two(lab("What we did", 5), lab("What I ate", 5)) + row(box("Something new I learned", lines(2)), box("Funniest moment", lines(2))) + '</div>')
    bingo_items = ["A red car", "A dog", "A bridge", "A flag", "Someone with a hat", "A boat", "A bird", "A statue", "Ice cream", "A bike", "A tower", "A map", "A fountain", "A bus", "Free space ⭐", "A cow or sheep", "A train", "A tree with flowers", "Graffiti", "A plane in the sky", "A church", "A sign in another language", "A market", "A castle", "A mountain"]
    bingo = ('<div class="pg"><div class="sub"><h1>Travel Bingo</h1><span>Cross them off as you spot them</span></div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5pt;margin-top:8pt">' + "".join(f'<div style="border:2pt solid var(--c);border-radius:8pt;height:82pt;display:flex;align-items:center;justify-content:center;text-align:center;font-size:10pt;font-weight:600;padding:4pt">{x}</div>' for x in bingo_items) + '</div>'
             + two(box("Other things I spotted", lines(5)), box("Number plates / countries", lines(5))) + '</div>')
    new = ('<div class="pg"><div class="sub"><h1>New Words & Foods</h1><span></span></div>' + box("Words in another language", tbl(["Word", "What it means", "How to say it"], ["30%", "35%", ""], 12, 26)) + box("Foods I tried", tbl(["Food", "Where", "Yum or yuck?"], ["35%", "35%", ""], 10, 26)) + '</div>')
    postcard = ('<div class="pg"><div class="sub"><h1>Postcard Home</h1><span></span></div><div class="box" style="height:240pt;display:flex;align-items:center;justify-content:center;color:#bbb">Draw the front of your postcard</div>'
                + '<div style="display:flex;gap:10pt;margin-top:8pt;border:1.5pt solid #ccc;border-radius:8pt;padding:10pt;height:250pt"><div style="flex:1.3;border-right:1pt dashed #ccc;padding-right:10pt">Dear ____________,' + lines(8) + '</div><div style="flex:1"><div style="width:60pt;height:70pt;border:1.5pt dashed #bbb;margin-left:auto;font-size:8pt;color:#bbb;text-align:center;padding-top:26pt">stamp</div>' + lines(4) + '</div></div></div>')
    end = ('<div class="pg"><div class="sub"><h1>My Trip Awards</h1><span></span></div>' + "".join(f'<div style="display:flex;align-items:center;gap:10pt;height:56pt;border-bottom:1pt solid #e3e3e3"><span style="font-size:24pt">{e}</span><b style="width:170pt">{t}</b><div style="flex:1;border-bottom:1.3pt solid #999;height:24pt"></div></div>' for e, t in [("🏆", "Best day"), ("🍝", "Best food"), ("😂", "Funniest moment"), ("😮", "Most amazing sight"), ("🐾", "Best animal"), ("🎒", "Best souvenir"), ("🌟", "Something brave I did")])
           + two(box("I want to come back because", lines(4)), box("Next time I want to go to", lines(4))) + '</div>')
    return [me, pack, day(), day(), day(), day(), day(), bingo, new, postcard, end]

def speech():
    start = ('<div class="pg"><div class="sub"><h1>Wedding Speech & Vows Workbook</h1><span></span></div>' + row(box("My role", '<div class="small" style="margin-top:3pt">☐ Bride ☐ Groom ☐ Partner ☐ Best man / woman ☐ Maid of honour ☐ Parent ☐ Other</div>', 3), box("Wedding date", lines(1)))
             + row(box("Speech length goal", lines(1)), box("Speaking order", lines(1)), box("Couple's names", lines(1)))
             + box("Good speeches usually", items(["Last 3 to 5 minutes (about 400–700 words)", "Open with who you are and how you know them", "Tell one or two short, kind stories", "Keep inside jokes to a minimum", "Thank people (if that's your role)", "End with a toast"]), extra="flex:none")
             + two(lab("Three words that describe the couple", 3), lab("What I want the room to feel", 3)) + lab("Things to avoid mentioning", 4) + lab("Opening line ideas", 6) + lab("Toast ideas", 4) + '</div>')
    brainstorm = ('<div class="pg"><div class="sub"><h1>Memory Brainstorm</h1><span></span></div><div class="small">Write fast, edit later. Circle the best two or three.</div>'
                  + "".join(f'<div class="lbl">{q}</div>' + lines(3) for q in ["How did you meet them / how did they meet each other?", "A funny story everyone will enjoy", "A moment that shows who they really are", "When did you know they were right for each other?", "What do they bring out in each other?", "Advice or a wish for their future"]) + '</div>')
    outline = ('<div class="pg"><div class="sub"><h1>Speech Outline</h1><span></span></div>' + "".join(box(f"{i}. {t}", f'<div class="small">{h}</div>' + lines(n)) for i, (t, h, n) in enumerate([("Opening", "Hello, who I am, how I know the couple. A light first line.", 3), ("Story one", "Set the scene, what happened, why it matters.", 4), ("Story two / the couple together", "What you've seen in them as a pair.", 4), ("Thank-yous", "Hosts, families, guests, helpers (if your role needs it).", 3), ("Wishes", "What you hope for them.", 3), ("The toast", "Ask everyone to stand and raise a glass: 'To ...'", 2)], 1)) + '</div>')
    draft = ('<div class="pg"><div class="sub"><h1>Draft</h1><span>Version ____  Word count: ____</span></div>' + lines(31) + '</div>')
    vows = ('<div class="pg"><div class="sub"><h1>Writing My Vows</h1><span></span></div><div class="small">Vows are usually 1 to 2 minutes. Agree a rough length with your partner so they match.</div>'
            + "".join(f'<div class="lbl">{q}</div>' + lines(3) for q in ["What I love most about you", "The moment I knew", "What our life together looks like", "Promises: serious ones", "Promises: playful ones", "How I'll love you when things are hard"]) + lab("First draft", 6) + '</div>')
    practice = ('<div class="pg"><div class="sub"><h1>Practice & Delivery</h1><span></span></div>' + tbl(["Date", "Read to", "Time", "Feedback / changes"], ["14%", "22%", "12%", ""], 8, 28)
                + two(box("On the day", items(["Final copy printed (large font) or on cards", "Spare copy with someone", "Glass of water nearby", "Know where the microphone is", "Phone on silent", "Pause for laughs, breathe, look up"])), box("Calm-down tips", items(["Practise out loud 5+ times", "Slow down: slower than feels normal", "Breathe in for 4, out for 6", "Find a friendly face", "Hold notes with both hands", "Smile: they're on your side"])))
                + lab("Final timing & notes", 10) + '</div>')
    cards = ('<div class="pg"><div class="sub"><h1>Cue Cards</h1><span>Cut along the dashed lines</span></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:0">' + "".join(f'<div style="border:1.2pt dashed #bbb;height:170pt;padding:8pt"><b style="color:var(--c)">Card {i}</b>{lines(5)}</div>' for i in range(1, 9)) + '</div></div>')
    return [start, brainstorm, outline, draft, draft, vows, vows, practice, cards]

PRODUCTS = [("Knitting-Crochet-Journal", "#c2255c", "#fff0f6", knitting), ("Learner-Driver-Log", "#1971c2", "#e7f5ff", learner), ("Postpartum-Recovery-Journal", "#9c36b5", "#f8f0fc", postpartum),
            ("Kids-Travel-Journal", "#f76707", "#fff4e6", kids_travel), ("Wedding-Speech-Vows-Workbook", "#5f3dc4", "#f3f0ff", speech)]
