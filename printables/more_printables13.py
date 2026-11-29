# Round 19 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def rewards():
    def chart(t, goal, cols=7, rws=None):
        rws = rws or ["Brush teeth", "Get dressed", "Make bed", "Tidy toys", "Homework / reading", "Kind to others", "Bedtime on time"]
        return ('<div class="pg"><div class="sub"><h1>' + t + '</h1><span>Name: ______________  Week of: ______</span></div>'
                + '<table><tr><th style="width:30%">I can...</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD[:cols]) + '</tr>'
                + "".join(f"<tr style='height:58pt'><td style='font-size:11pt'>{x}</td>" + "".join("<td style='text-align:center;color:#ddd;font-size:22pt'>☆</td>" for _ in range(cols)) + "</tr>" for x in rws) + '</table>'
                + row(box("Stars this week", lines(1)), box(goal, lines(1), 2)) + '</div>')
    sticker = ('<div class="pg"><div class="sub"><h1>Sticker Chart</h1><span>Name: ______________</span></div>' + row(box("I'm working on", lines(1), 2), box("My reward", lines(1)))
               + '<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12pt;margin:14pt 20pt 0;box-sizing:border-box">' + "".join(f'<div style="border:2pt dashed var(--c);border-radius:50%;display:flex;align-items:center;justify-content:center;color:#ccc;font-size:16pt;font-weight:700;aspect-ratio:1;width:100%;box-sizing:border-box">{i}</div>' for i in range(1, 26)) + '</div>'
               + '<div class="small" style="text-align:center;margin-top:6pt">Fill all 25 circles to earn your reward!</div></div>')
    potty = chart("Potty Training Chart", "Prize when I fill a row", 7, ["Told someone I needed to go", "Sat on the potty / toilet", "Did a wee", "Did a poo", "Washed my hands", "Dry all morning", "Dry all afternoon", "Dry at night"])
    behave = ('<div class="pg"><div class="sub"><h1>Behaviour Goal Tracker</h1><span>Name: ______________</span></div>' + row(box("My goal", lines(2), 2), box("Why it matters", lines(2)))
              + '<table><tr><th style="width:14%">Day</th><th style="text-align:center">Morning</th><th style="text-align:center">Afternoon</th><th style="text-align:center">Evening</th><th style="width:32%">What went well</th></tr>'
              + "".join(f"<tr style='height:50pt'><td>{d}</td>" + "<td style='text-align:center;font-size:14pt;color:#bbb'>☺ ☹</td>" * 3 + "<td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
              + two(box("Rewards I can earn", lines(4)), box("Grown-up notes", lines(4))) + '</div>')
    menu = ('<div class="pg"><div class="sub"><h1>Reward Menu</h1><span>Spend your stars!</span></div><table><tr><th>Reward</th><th style="width:20%;text-align:center">Stars</th></tr>'
            + "".join(f"<tr style='height:40pt'><td style='font-size:11pt'>{a}</td><td style='text-align:center;font-size:12pt'>{b}</td></tr>" for a, b in [("Choose the dinner", "5 ★"), ("Extra story at bedtime", "5 ★"), ("15 minutes extra screen time", "8 ★"), ("Pick a family film", "10 ★"),
                                                                                                                                  ("Baking together", "12 ★"), ("Trip to the park or playground", "15 ★"), ("Small toy or book", "25 ★"), ("Day out of your choice", "40 ★"), ("", ""), ("", ""), ("", "")]) + '</table>'
            + '<div class="lbl">Star bank</div><div style="display:flex;flex-wrap:wrap;gap:4pt">' + '<span style="width:22pt;height:22pt;border:1.5pt solid var(--c);border-radius:50%;display:inline-block"></span>' * 50 + '</div></div>')
    return [chart("Weekly Reward Chart", "My reward"), chart("Weekly Reward Chart", "My reward", 7, ["", "", "", "", "", "", ""]), chart("Morning & Bedtime Chart", "My reward", 7, ["Wake up & wee", "Get dressed", "Breakfast", "Teeth & face", "Shoes & bag", "Bath / shower", "Pyjamas & teeth", "Story & bed"]),
            sticker, sticker, potty, behave, menu]

def meditation():
    daily = ('<div class="pg"><div class="sub"><h1>Daily Practice</h1><span>Date: ______________</span></div>' + row(box("Practice", '<div class="small" style="margin-top:3pt">☐ breathing ☐ body scan ☐ guided ☐ walking ☐ loving-kindness ☐ silent</div>', 2), box("Minutes", lines(1)))
             + '<div class="box" style="margin-bottom:5pt"><b>Before</b><div class="cols"><div><div class="small">Mood</div>' + scale("low", "great") + '</div><div><div class="small">Stress</div>' + scale("calm", "high") + '</div><div><div class="small">Energy</div>' + scale("tired", "lively") + '</div></div></div>'
             + '<div class="box" style="margin-bottom:5pt"><b>After</b><div class="cols"><div><div class="small">Mood</div>' + scale("low", "great") + '</div><div><div class="small">Stress</div>' + scale("calm", "high") + '</div><div><div class="small">Energy</div>' + scale("tired", "lively") + '</div></div></div>'
             + two(lab("What I noticed (thoughts, body, feelings)", 9), lab("What made it hard / easy", 9)) + two(lab("Three things I'm grateful for", 3), lab("An intention for today", 3)) + '</div>')
    month = ('<div class="pg"><div class="sub"><h1>Monthly Practice Tracker</h1><span>Month: ______________</span></div><div class="small">Shade a circle for each day you practise and write the minutes inside.</div>'
             + '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8pt;margin:8pt 0">' + "".join(f'<div style="border:1.5pt solid var(--c);border-radius:50%;aspect-ratio:1;display:flex;align-items:flex-start;justify-content:center;padding-top:8pt;box-sizing:border-box;font-size:9pt;color:#999">{i}</div>' for i in range(1, 32)) + '</div>'
             + row(box("Days practised", lines(1)), box("Total minutes", lines(1)), box("Longest streak", lines(1))) + two(lab("What changed this month", 4), lab("Next month I'll try", 4)) + '</div>')
    breath = ('<div class="pg"><div class="sub"><h1>Breathing Exercises</h1><span>Quick resets for any moment</span></div>'
              + box("Box breathing (4-4-4-4)", '<div class="small" style="line-height:1.8;margin-top:3pt">Breathe in for 4 · hold for 4 · out for 4 · hold for 4. Repeat four times. Good before a stressful moment.</div>')
              + box("4-7-8 breathing", '<div class="small" style="line-height:1.8;margin-top:3pt">In through the nose for 4 · hold for 7 · out slowly through the mouth for 8. Repeat three or four times. Helps with falling asleep.</div>')
              + box("5-4-3-2-1 grounding", '<div class="small" style="line-height:1.8;margin-top:3pt">Notice 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell and 1 you can taste. Brings you back to the present.</div>')
              + box("Longer out-breath", '<div class="small" style="line-height:1.8;margin-top:3pt">Breathe in for 4 and out for 6 for two minutes. A longer out-breath helps the body relax.</div>')
              + box("Three-minute check-in", '<div class="small" style="line-height:1.8;margin-top:3pt">Minute 1: what am I thinking and feeling? · Minute 2: follow the breath · Minute 3: widen attention to the whole body and room.</div>')
              + lab("Which ones work best for me", 5) + '<div class="small" style="margin-top:6pt">If you feel dizzy, return to normal breathing.</div></div>')
    reflect = ('<div class="pg"><div class="sub"><h1>Weekly Reflection</h1><span>Week of: ______________</span></div>' + '<table><tr><th style="width:16%">Day</th><th style="width:14%">Minutes</th><th style="width:20%">Practice</th><th>One word for today</th></tr>'
               + "".join(f"<tr style='height:36pt'><td>{d}</td><td></td><td></td><td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
               + two(lab("Moments I was fully present", 5), lab("When I felt most stressed", 5)) + two(lab("Kindness I gave or received", 4), lab("Focus for next week", 4)) + '</div>')
    affirm = ('<div class="pg"><div class="sub"><h1>Calm Thoughts</h1><span>Words to come back to</span></div><div class="cols" style="flex-wrap:wrap">'
              + "".join(f'<div class="box" style="flex:0 0 47%;height:64pt;margin-bottom:6pt;display:flex;align-items:center;justify-content:center;text-align:center;font-size:12pt">{x}</div>' for x in
                        ["This moment is enough.", "I can take one breath at a time.", "Thoughts are not facts.", "I can be gentle with myself.", "Feelings come and go like weather.", "I'm doing the best I can.", "", "", "", ""])
              + '</div>' + lab("My own calm thoughts", 10) + '</div>')
    return [breath, daily, daily, daily, month, reflect, reflect, affirm]

def babyshower():
    bingo = ('<div class="pg"><div class="sub"><h1>Baby Shower Bingo</h1><span>Name: ______________</span></div><div class="small">Before the gifts are opened, fill each square with a gift you think the parent-to-be will get. Mark them off as they\'re opened. First to get a line shouts BINGO!</div>'
             + '<table style="margin-top:8pt">' + "".join("<tr style='height:96pt'>" + "".join(f"<td style='width:20%;text-align:center;font-weight:700;color:var(--c);font-size:13pt'>{'FREE' if (i, j) == (2, 2) else ''}</td>" for j in range(5)) + "</tr>" for i in range(5)) + '</table></div>')
    import random as _r
    _r.seed(5); words = ["DIAPER", "BOTTLE", "CRADLE", "NURSERY", "RATTLE", "DUMMY", "BLANKET", "ONESIE", "STROLLER", "LULLABY", "TEDDY", "NAPPY", "PACIFIER", "BOOTIES", "BASSINET"]
    def mix(w):
        while True:
            l = list(w); _r.shuffle(l); x = "".join(l)
            if x != w: return x
    scr = [mix(w) for w in words]
    scramble = ('<div class="pg"><div class="sub"><h1>Baby Word Scramble</h1><span>Name: ______________</span></div><div class="small">Unscramble the baby words. Fastest correct answers win!</div><table style="margin-top:6pt"><tr><th style="width:8%">No.</th><th style="width:36%">Scrambled</th><th>Your answer</th></tr>'
                + "".join(f"<tr style='height:33pt'><td>{i}</td><td style='font-size:13pt;letter-spacing:2pt'>{w}</td><td></td></tr>" for i, w in enumerate(scr, 1)) + '</table>'
                + row(box("My score", lines(1)), box("Time taken", lines(1))) + '</div>')
    predict = ('<div class="pg"><div class="sub"><h1>Baby Predictions</h1><span>Guest: ______________</span></div>' + row(box("Date of birth", lines(1)), box("Time", lines(1)), box("Weight", lines(1)))
               + row(box("Length", lines(1)), box("Hair colour", lines(1)), box("Eye colour", lines(1))) + row(box("Will look like", '<div class="small" style="margin-top:3pt">☐ parent 1 ☐ parent 2 ☐ both</div>'), box("First word will be", lines(1)))
               + row(box("Name guess", lines(1), 2), box("Middle name guess", lines(1))) + two(lab("I hope you grow up to be", 4), lab("When you're older you'll love", 4)) + '<div class="box" style="height:230pt"><b>Draw what you think baby will look like</b></div></div>')
    advice = ('<div class="pg"><div class="sub"><h1>Advice for the Parents</h1><span></span></div><div class="cols" style="flex-wrap:wrap">'
              + "".join('<div class="box" style="flex:0 0 47%;margin-bottom:8pt"><b>' + t + '</b>' + lines(7) + '<div class="small" style="text-align:right;margin-top:4pt">From: __________</div></div>' for t in ["Best advice for the first weeks", "Something to always remember", "My favourite baby hack", "A wish for baby", "Don't forget to...", "For the tough nights"]) + '</div></div>')
    quiz = ('<div class="pg"><div class="sub"><h1>How Well Do You Know the Parent-to-Be?</h1><span>Guest: ______</span></div>'
            + "".join(lab(q, 2) for q in ["1. Where did they grow up?", "2. What's their favourite food craving this pregnancy?", "3. What was their first job?", "4. What's their go-to comfort film?", "5. What were they like as a baby (ask a relative!)?",
                                          "6. What's their favourite colour?", "7. Which baby item are they most excited about?", "8. How many hours of sleep do they get now?", "9. Who will change the first nappy?", "10. What will baby call their grandparents?",
                                          "11. What song will they sing as a lullaby?", "12. Hospital bag: packed or not yet?"]) + row(box("My score", lines(1)), box("Host's notes", lines(1), 2)) + '</div>')
    host = ('<div class="pg"><div class="sub"><h1>Host Sheet & Answers</h1><span></span></div>' + box("Word scramble answers", '<div class="small" style="line-height:1.9;margin-top:3pt">' + " · ".join(f"{i} {w.lower()}" for i, w in enumerate(words, 1)) + '</div>')
            + row(box("Shower date & time", lines(1)), box("Venue", lines(1))) + box("Games order", tbl(["Game", "Time", "Prize", "Winner"], ["30%", "12%", "", "20%"], 5, 22))
            + box("Gift list (for thank-you cards)", tbl(["Guest", "Gift", "Thank-you sent"], ["28%", "", "16%"], 12, 20)) + '</div>')
    return [bingo, bingo, scramble, predict, advice, quiz, host, predict]

def aquarium():
    tank = ('<div class="pg"><div class="sub"><h1>My Tank</h1><span></span></div><div class="cols"><div class="box" style="flex:1;height:170pt"><b>Photo or sketch</b></div><div style="flex:1.3">'
            + lab("Tank size (litres / gallons)", 1) + lab("Set up on", 1) + lab("Type: ☐ freshwater ☐ tropical ☐ marine ☐ pond", 1) + lab("Filter & heater", 1) + lab("Lighting & timer", 1) + '</div></div>'
            + box("Target water values", '<table><tr><th style="width:28%">Parameter</th><th style="width:28%">Ideal range</th><th>Notes</th></tr>' + "".join(f"<tr style='height:20pt'><td>{x}</td><td></td><td></td></tr>" for x in ["Temperature", "pH", "Ammonia", "Nitrite", "Nitrate", "GH", "KH", ""]) + '</table>')
            + '<div class="lbl">Livestock</div>' + tbl(["Species", "How many", "Added", "From", "Notes"], ["28%", "10%", "13%", "17%", ""], 10, 22) + '</div>')
    water = ('<div class="pg"><div class="sub"><h1>Water Test Log</h1><span>Month: ______________</span></div>' + tbl(["Date", "Temp", "pH", "Ammonia", "Nitrite", "Nitrate", "GH / KH", "Notes / action"], ["10%", "8%", "7%", "10%", "9%", "9%", "10%", ""], 18, 26)
             + '<div class="small" style="margin-top:6pt">Ammonia and nitrite should be 0. If they aren\'t, do a partial water change and test again tomorrow.</div></div>')
    maint = ('<div class="pg"><div class="sub"><h1>Maintenance Log</h1><span></span></div>' + tbl(["Date", "Water change %", "Gravel vac", "Filter rinsed", "Glass cleaned", "Plants trimmed", "Notes"], ["10%", "13%", "11%", "11%", "11%", "11%", ""], 18, 24)
             + two(box("Weekly routine", items(["Test water", "25% water change", "Vacuum gravel", "Clean glass", "Check heater & filter", "Top up evaporation"])), box("Monthly routine", items(["Rinse filter media in tank water", "Trim plants", "Clean lid & lights", "Check equipment & tubing", "Restock food & conditioner"]))) + '</div>')
    feed = ('<div class="pg"><div class="sub"><h1>Feeding Chart</h1><span>Week of: ______________</span></div><table><tr><th style="width:24%">Food</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:40pt'><td>{f}</td>" + "<td></td>" * 7 + "</tr>" for f in ["Flakes / pellets (AM)", "Flakes / pellets (PM)", "Frozen food", "Veg / algae wafer", "Live food", "Fast day", "", ""]) + '</table>'
            + two(box("Holiday feeding plan", lines(8)), box("Who's feeding", lines(8))) + '</div>')
    health = ('<div class="pg"><div class="sub"><h1>Fish Health & Events</h1><span></span></div>' + tbl(["Date", "Fish", "What I saw", "Treatment / action", "Outcome"], ["10%", "15%", "", "24%", "15%"], 18, 34)
              + box("Signs to watch for", '<div class="small" style="line-height:1.9;margin-top:3pt">white spots · clamped fins · gasping at the surface · not eating · rubbing on objects · cloudy eyes · torn fins · bloating · hiding more than usual</div>') + '</div>')
    wish = ('<div class="pg"><div class="sub"><h1>Fish & Plants Wish List</h1><span></span></div>' + tbl(["Species", "Tank size needed", "Water", "Compatible?", "Price", "Got it"], ["", "15%", "12%", "13%", "10%", "9%"], 18, 26)
            + '<div class="lbl">Shopping & supplies</div>' + tbl(["Item", "Where", "Price", "Bought"], ["", "22%", "12%", "11%"], 8, 22) + '</div>')
    return [tank, water, water, maint, maint, feed, health, wish]

def babysitter():
    info = ('<div class="pg"><div class="sub"><h1>Babysitter Info Sheet</h1><span>Date: ______________</span></div>' + row(box("Where we'll be", lines(2), 2), box("Back by", lines(2)))
            + two(box("Parent 1", lab("Name", 1) + lab("Mobile", 1)), box("Parent 2", lab("Name", 1) + lab("Mobile", 1)))
            + two(box("Back-up contact", lab("Name & relationship", 1) + lab("Phone", 1)), box("Neighbour", lab("Name", 1) + lab("Phone / door no.", 1)))
            + box("Home", lab("Our address (for emergencies)", 1) + lab("Wi-Fi & password", 1) + lab("Keys, alarm & locks", 1))
            + two(box("Emergencies", lab("Emergency number: 999 / 112 / 911", 1) + lab("Doctor", 1) + lab("Nearest hospital", 1)), box("Where things are", lab("First aid kit", 1) + lab("Torch & fuse box", 1) + lab("Spare nappies / clothes", 1)))
            + lab("House rules (screens, snacks, visitors)", 3) + '</div>')
    kid = ('<div class="pg"><div class="sub"><h1>About Our Child</h1><span></span></div><div class="cols"><div class="box" style="flex:0 0 120pt;height:140pt"><b>Photo</b></div><div style="flex:1">' + lab("Name & age", 1) + lab("Nickname", 1) + lab("Loves", 1) + lab("Scared of", 1) + '</div></div>'
           + '<div class="box" style="margin-bottom:5pt"><b>Allergies & medical</b><div class="small" style="margin-top:3pt">☐ none ☐ food allergy ☐ asthma ☐ medication ☐ other</div>' + lines(2) + '</div>'
           + two(box("Food & drinks", lab("Can have", 2) + lab("Not allowed", 1)), box("Comfort", lab("Favourite toy / blanket", 1) + lab("How to settle them", 2)))
           + two(box("Bedtime routine", lines(5)), box("Toilet / nappies", lines(5))) + lab("Other notes", 7) + '</div>')
    sched = ('<div class="pg"><div class="sub"><h1>Tonight\'s Schedule</h1><span>Date: ______________</span></div><table><tr><th style="width:15%">Time</th><th>What happens</th><th style="width:12%">Done ✓</th></tr>'
             + "".join(f"<tr style='height:42pt'><td>{t}</td><td></td><td></td></tr>" for t in ["", "", "", "", "", "", "", "", "", "", "", ""]) + '</table>' + two(box("Dinner", lines(4)), box("Activities & screen time", lines(4))) + '</div>')
    report = ('<div class="pg"><div class="sub"><h1>Babysitter\'s Report</h1><span>For the parents</span></div>' + row(box("Babysitter", lines(1), 2), box("Date", lines(1)))
              + '<table><tr><th style="width:30%"></th><th>Notes</th></tr>' + "".join(f"<tr style='height:42pt'><td>{x}</td><td></td></tr>" for x in ["Ate", "Drank", "Nappy / toilet", "Played", "Went to sleep at", "Woke up?", "Medicine given (time & dose)", "Mood"]) + '</table>'
              + two(lab("Any problems?", 4), lab("Best bit of the evening", 4)) + row(box("Hours", lines(1)), box("Rate", lines(1)), box("Paid", lines(1))) + '</div>')
    regular = ('<div class="pg"><div class="sub"><h1>Babysitter Log</h1><span>Hours & payments</span></div>' + tbl(["Date", "Babysitter", "From", "To", "Hours", "Rate", "Paid", "Notes"], ["10%", "18%", "8%", "8%", "8%", "8%", "9%", ""], 22, 24)
               + two(box("Our babysitters", tbl(["Name", "Phone", "Rate"], ["32%", "", "18%"], 5, 20)), box("Notes", lines(6))) + '</div>')
    return [info, info, kid, kid, sched, sched, report, regular]

PRODUCTS = [("Kids-Reward-Charts", "#f08c00", "#fff4e6", rewards), ("Meditation-Journal", "#3b5bdb", "#edf2ff", meditation), ("Baby-Shower-Games", "#20c997", "#e6fcf5", babyshower),
            ("Aquarium-Log-Book", "#1098ad", "#e3fafc", aquarium), ("Babysitter-Info-Pack", "#e64980", "#fff0f6", babysitter)]
