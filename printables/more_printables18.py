# Round 24 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def surgery():
    plan = ('<div class="pg"><div class="sub"><h1>My Surgery Plan</h1><span>Bring this with you</span></div>' + row(box("Procedure", lines(1), 2), box("Date & time", lines(1)), box("Arrive by", lines(1)))
            + two(box("Hospital", lab("Name & ward", 1) + lab("Address & parking", 2) + lab("Phone", 1)), box("Care team", lab("Surgeon", 1) + lab("Anaesthetist", 1) + lab("GP", 1) + lab("Pharmacy", 1)))
            + two(box("Before surgery", items(["Pre-op assessment done", "Stop eating at: ______", "Stop drinking at: ______", "Medicines to pause", "Shower / wash instructions", "Remove jewellery & nail polish"])), box("Who's helping", lab("Driver home", 1) + lab("Staying with me first nights", 1) + lab("Pets / kids covered by", 1) + lab("Emergency contact", 1)))
            + box("Current medicines & allergies", tbl(["Medicine / allergy", "Dose", "Notes"], ["40%", "18%", ""], 6, 20)) + lab("Questions for my surgeon", 4) + '</div>')
    bag = ('<div class="pg"><div class="sub"><h1>Hospital Bag</h1><span></span></div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Documents", ["ID & insurance card", "Hospital letter", "Medicine list", "This journal & pen", "Emergency contacts", "Some cash / card"]), ("Clothes", ["Loose, comfy outfit for going home", "Button-up pyjamas", "Dressing gown", "Non-slip slippers", "Socks", "Underwear"])])
           + '</div><div class="cols">' + "".join(f'<div class="box"><b>{t}</b>{items(xs)}</div>' for t, xs in [("Comfort", ["Long phone charger", "Headphones", "Eye mask & earplugs", "Book / tablet", "Lip balm", "Small pillow for the car"]), ("Toiletries", ["Toothbrush & paste", "Hairbrush", "Wipes", "Deodorant", "Glasses / contacts", "Your own medicines"])])
           + '</div>' + two(box("Get the house ready", items(["Clean sheets on the bed", "Easy meals in the freezer", "Things you need at waist height", "Clear trip hazards", "Grabber / shower stool", "Prescriptions collected"])), box("Don't forget", lines(7))) + lab("Notes", 4) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Recovery Day ____</h1><span>Date: ______________</span></div><table><tr><th style="width:14%">Time</th><th style="width:28%">Medicine & dose</th><th style="width:12%">Pain 0–10</th><th>Notes</th></tr>'
                + "".join("<tr style='height:26pt'><td></td><td></td><td></td><td></td></tr>" for _ in range(8)) + '</table>'
                + row(box("Wound / dressing", '<div class="small" style="margin-top:3pt">☐ clean ☐ changed ☐ redness ☐ swelling ☐ leaking</div>', 2), box("Temperature", lines(1)))
                + row(box("Eating", scale("nothing", "normal")), box("Sleep", scale("poor", "good")), box("Mood", scale("low", "good")))
                + two(box("Movement & exercises", items(["Short walks: ____ times", "Physio exercises done", "Deep breathing", "Out of bed for meals"])), box("Bowels, fluids & other", lab("Fluids (glasses)", 1) + lab("Bowels", 1) + lab("Other", 1)))
                + lab("How I'm feeling", 8) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Weekly Recovery Overview</h1><span>Week: ____</span></div><table><tr><th style="width:22%"></th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:38pt'><td>{x}</td>" + "<td></td>" * 7 + "</tr>" for x in ["Worst pain", "Pain medicine taken", "Steps / walking", "Exercises done", "Sleep (hours)", "Wound OK?", "Mood (1–5)", "Energy (1–5)", "Something I could do"]) + '</table>'
            + two(lab("Milestones this week", 6), lab("Questions for my follow-up", 6)) + '</div>')
    warn = ('<div class="pg"><div class="sub"><h1>Warning Signs & Follow-ups</h1><span></span></div>' + box("Call your doctor or hospital if you notice", '<div class="small" style="line-height:1.9;margin-top:3pt">A fever of 38°C / 100.4°F or more · Wound getting redder, hotter, more swollen or leaking pus · Pain that gets worse instead of better · Calf pain or swelling · Not able to keep fluids down · Anything your surgeon told you to watch for<br><b>Call emergency services for chest pain, sudden breathlessness or heavy bleeding.</b></div>')
            + two(box("Numbers", lab("Ward / nurse line", 1) + lab("Out of hours", 1) + lab("GP", 1)), box("Signs my team told me about", lines(5)))
            + box("Follow-up appointments", tbl(["Date", "With", "Why", "Notes / what changed"], ["13%", "20%", "22%", ""], 8, 30)) + lab("Recovery goals (back to work, driving, exercise)", 5) + '</div>')
    return [plan, bag, day(), day(), day(), day(), week, week, warn]

def spelling():
    words = {"Short a": ["cat", "hat", "map", "bag", "fan", "jam"], "Short e": ["bed", "hen", "leg", "net", "red", "ten"], "Short i": ["pig", "sit", "fin", "lip", "win", "zip"], "Short o": ["dog", "hot", "box", "mop", "fox", "pot"], "Short u": ["bus", "cup", "sun", "mud", "rug", "hug"],
             "sh & ch": ["ship", "shop", "fish", "chip", "chin", "much"], "th & wh": ["this", "that", "with", "when", "what", "bath"], "Magic e (a_e, i_e)": ["cake", "name", "game", "bike", "kite", "time"], "Magic e (o_e, u_e)": ["home", "bone", "rope", "cube", "tune", "mule"], "Tricky words": ["the", "said", "was", "you", "they", "come"]}
    def page(t, ws):
        g = lambda w: f'<div style="display:flex;align-items:center;gap:8pt;height:33pt;border-bottom:1pt solid #e3e3e3"><div style="width:62pt;font-family:Arial,Helvetica,sans-serif;font-size:19pt;font-weight:700;color:var(--c)">{w}</div><div style="width:84pt;font-family:Arial,Helvetica,sans-serif;font-size:19pt;color:#c8c8c8;letter-spacing:1pt">{w}</div><div style="flex:1;border-bottom:1.3pt solid #999;height:20pt"></div><div style="width:46pt;font-size:8pt;color:#aaa;text-align:center">☐ ☐ ☐</div></div>'
        return (f'<div class="pg"><div class="sub"><h1>{t}</h1><span>Name: __________  Week of: ______</span></div><div class="small">Read it · trace it · write it · tick a box each time you spell it right without looking</div>' + "".join(g(w) for w in ws)
                + two(box("Fill in the missing letters", '<div style="font-family:Arial,Helvetica,sans-serif;font-size:15pt;line-height:2.1;margin-top:3pt">' + "<br>".join(w[0] + " _ " * (len(w) - 2) + w[-1] for w in ws[:4]) + '</div>'), box("Draw a word", '<div style="height:130pt"></div>'))
                + box("Use two words in a sentence", lines(6)) + '</div>')
    test = ('<div class="pg"><div class="sub"><h1>Spelling Test</h1><span>Name: __________  Date: ______  Score: ___/10</span></div><div class="small">A grown-up reads each word aloud. Write it on the line.</div>'
            + "".join(f'<div style="display:flex;align-items:center;height:50pt;font-size:14pt"><span style="width:28pt;color:var(--c);font-weight:700">{i}.</span><div style="flex:1;border-bottom:1.3pt solid #999;height:26pt"></div><span style="width:40pt;text-align:center;font-size:16pt;color:#ccc">✓ ✗</span></div>' for i in range(1, 11))
            + two(box("Words to practise again", lines(4)), box("Well done!", '<div style="text-align:center;font-size:30pt;color:var(--c);margin-top:6pt">★ ★ ★</div>')) + '</div>')
    blank = ('<div class="pg"><div class="sub"><h1>My Spelling Words</h1><span>Name: __________  Week of: ______</span></div><table><tr><th style="width:24%">Word</th><th>Look, say, cover, write, check</th><th style="width:20%">Check ✓</th></tr>'
             + "".join("<tr style='height:40pt'><td></td><td></td><td></td></tr>" for _ in range(12)) + '</table>' + lab("Sentences using my words", 4) + '</div>')
    tracker = ('<div class="pg"><div class="sub"><h1>Spelling Star Chart</h1><span>Name: ______________</span></div><div class="small">Colour a star for every test score. 10/10 = gold!</div><table style="margin-top:6pt"><tr><th style="width:30%">Word list</th><th style="text-align:center">Practice</th><th style="text-align:center">Test score</th><th style="text-align:center">Star</th></tr>'
               + "".join(f"<tr style='height:58pt'><td>{t}</td><td style='text-align:center;font-size:16pt;color:#ddd'>☐ ☐ ☐ ☐ ☐</td><td></td><td style='text-align:center;font-size:26pt;color:#ddd'>★</td></tr>" for t in words) + '</table></div>')
    return [page(t, w) for t, w in words.items()] + [test, test, blank, tracker]

def adhd():
    brain = ('<div class="pg"><div class="sub"><h1>Brain Dump</h1><span>Date: ______________</span></div><div class="small">Get everything out of your head. Then sort it: circle 3 things for today, star anything urgent, cross out what can wait.</div>'
             + '<div style="border:1.5pt dashed #ccc;border-radius:8pt;height:430pt;margin-top:6pt"></div>' + two(box("Today's top 3", items(["", "", ""])), box("Can wait / someday", lines(4))) + '</div>')
    def day():
        return ('<div class="pg"><div class="sub"><h1>Today</h1><span>Date: ______________</span></div>' + row(box("Energy", scale("empty", "full")), box("Meds taken", '<div class="small" style="margin-top:3pt">☐ AM ☐ PM ☐ n/a</div>'), box("Water", '<div style="font-size:16pt;color:#ccc;margin-top:2pt">○○○○○○○○</div>'))
                + two(box("Must do (max 3)", items(["", "", ""])), box("Would be nice", items(["", "", ""])))
                + '<table><tr><th style="width:16%">Time</th><th>Plan (with a buffer!)</th><th style="width:14%">Done</th></tr>' + "".join(f"<tr style='height:28pt'><td>{t}</td><td></td><td></td></tr>" for t in ["Morning", "8:00", "9:00", "10:00", "11:00", "12:00", "1:00", "2:00", "3:00", "4:00", "5:00", "Evening"]) + '</table>'
                + two(box("Don't forget", lines(3)), box("Win of the day 🎉", lines(3))) + '</div>')
    def routine():
        return ('<div class="pg"><div class="sub"><h1>Routines</h1><span>Tick as you go</span></div><div class="cols">'
                + "".join(f'<div class="box"><b>{t}</b><table style="margin-top:4pt"><tr><th>Step</th>' + "".join(f"<th style='width:8%;text-align:center;font-size:7pt'>{d[0]}</th>" for d in WD) + '</tr>' + "".join(f"<tr style='height:22pt'><td style='font-size:8.5pt'>{s}</td>" + "<td></td>" * 7 + "</tr>" for s in steps) + '</table></div>'
                          for t, steps in [("Morning", ["Wake & water", "Meds", "Shower", "Get dressed", "Breakfast", "Check today's plan", "Keys, phone, wallet", "", ""]), ("Evening", ["Tidy for 10 min", "Prep bag & clothes", "Plan tomorrow", "Phone on charge", "Wind down", "Meds", "Lights out by ___", "", ""])]) + '</div>'
                + two(box("Launch pad (by the door)", items(["Keys", "Wallet", "Phone", "Headphones", "Bag", ""])), box("Rewards for sticking with it", lines(5))) + lab("What made it easier / harder this week", 8) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Week at a Glance</h1><span>Week of: ______________</span></div><div class="cols">' + "".join(f'<div class="box" style="min-height:150pt"><b>{d}</b>{lines(6)}</div>' for d in WD[:4]) + '</div><div class="cols">' + "".join(f'<div class="box" style="min-height:150pt"><b>{d}</b>{lines(6)}</div>' for d in WD[4:]) + box("Notes", lines(5)) + '</div>'
            + two(box("Appointments & deadlines", lines(5)), box("Bills & admin", items(["", "", "", ""]))) + lab("Focus for this week", 3) + '</div>')
    focus = ('<div class="pg"><div class="sub"><h1>Focus Sessions</h1><span>Date: ______________</span></div><div class="small">Pick one task, set a timer (15–25 min), work, then take a 5 min break. Colour a tomato for each session.</div>'
             + '<table style="margin-top:6pt"><tr><th style="width:36%">Task</th><th style="width:30%;text-align:center">Sessions</th><th>Distractions / notes</th></tr>' + "".join("<tr style='height:47pt'><td></td><td style='text-align:center;font-size:20pt;color:#ddd'>● ● ● ●</td><td></td></tr>" for _ in range(9)) + '</table>'
             + two(box("Distraction parking lot", lines(6)), box("Break ideas", items(["Stretch", "Glass of water", "Walk outside", "Song & dance", "Snack", "Fresh air"]))) + '</div>')
    review = ('<div class="pg"><div class="sub"><h1>Weekly Reset</h1><span>Week of: ______________</span></div>' + two(lab("What went well", 5), lab("What was hard", 5)) + two(lab("What I'll try differently", 5), lab("Things I'm proud of (big or small)", 5))
              + box("Reset checklist", '<div class="cols">' + "".join(f'<div>{items(xs)}</div>' for xs in [["Empty bag & pockets", "Clear inbox to 10", "Check calendar", "Laundry"], ["Plan meals", "Bills paid", "Tidy desk", "Charge devices"]]) + '</div>') + lab("Next week's top 3", 3) + '</div>')
    return [brain, day(), day(), day(), routine(), week, focus, review]

def retirement():
    vision = ('<div class="pg"><div class="sub"><h1>My Retirement Vision</h1><span></span></div>' + row(box("Age now", lines(1)), box("Planned retirement age", lines(1)), box("Years to go", lines(1)))
              + lab("A typical week in retirement looks like...", 6) + two(lab("Where I want to live", 4), lab("Who I'll spend time with", 4)) + two(lab("Things I want to do or learn", 5), lab("Travel I want to do", 5)) + lab("What worries me most about retiring", 4) + '</div>')
    budget = ('<div class="pg"><div class="sub"><h1>Retirement Budget</h1><span>Per month, today\'s money</span></div><table><tr><th style="width:40%">Expense</th><th style="text-align:right">Now</th><th style="text-align:right">In retirement</th><th style="width:28%">Notes</th></tr>'
              + "".join(f"<tr style='height:25pt'><td>{x}</td><td></td><td></td><td></td></tr>" for x in ["Housing (rent / mortgage)", "Property tax & insurance", "Utilities", "Groceries", "Transport & car", "Health insurance & care", "Phone & internet", "Eating out & fun", "Travel", "Hobbies & clubs", "Gifts & family", "Charity", "Home repairs", "Personal & clothing", "Other"]) + "<tr style='height:28pt'><td><b>Total per month</b></td><td></td><td></td><td></td></tr><tr style='height:28pt'><td><b>× 12 = per year</b></td><td></td><td></td><td></td></tr>" + '</table>'
              + two(box("Big one-off costs", tbl(["Item", "When", "Cost"], ["", "22%", "24%"], 5, 20)), box("Notes", lines(6))) + '</div>')
    income = ('<div class="pg"><div class="sub"><h1>Income & Savings</h1><span>Date: ______________</span></div>' + box("Pensions & savings", tbl(["Account / scheme", "Provider", "Balance", "Monthly contribution", "Can access from age"], ["26%", "18%", "16%", "18%", ""], 9, 26))
              + box("Expected retirement income (per year)", tbl(["Source", "Starts at age", "Amount"], ["", "20%", "22%"], 6, 24))
              + row(box("Total expected income / year", lines(1)), box("Spending needed / year", lines(1)), box("Gap (− short / + spare)", lines(1)))
              + box("Rule of thumb", '<div class="small" style="margin-top:3pt">Many people use the 4% guide: savings × 0.04 ≈ a sustainable first-year withdrawal. It is only a starting point; check with a qualified adviser.</div>') + '</div>')
    goals = ('<div class="pg"><div class="sub"><h1>Action Plan</h1><span></span></div>' + tbl(["Action", "Why", "By when", "Done ✓"], ["34%", "", "14%", "10%"], 10, 38)
             + two(box("Questions for an adviser", lines(6)), box("Documents to gather", items(["Pension statements", "State pension forecast", "Bank & savings", "Mortgage details", "Insurance policies", "Will & power of attorney"])))
             + box("Not financial advice", '<div class="small" style="margin-top:3pt">This workbook helps you organise your thinking. Speak to a qualified financial adviser before making decisions.</div>') + '</div>')
    review = ('<div class="pg"><div class="sub"><h1>Yearly Check-in</h1><span>Year: ______</span></div><table><tr><th style="width:32%"></th><th style="text-align:right">Last year</th><th style="text-align:right">This year</th><th>Change</th></tr>'
              + "".join(f"<tr style='height:30pt'><td>{x}</td><td></td><td></td><td></td></tr>" for x in ["Total pension pots", "Other savings & investments", "Debts / mortgage left", "Net worth", "Amount saved this year", "Planned retirement age"]) + '</table>'
              + two(lab("What changed in my life or plans", 8), lab("Adjustments for next year", 8)) + two(lab("Feeling about retirement (1–10) and why", 6), lab("Next steps", 6)) + '</div>')
    return [vision, budget, income, goals, review, review]

def grandparent():
    def qpage(t, qs, n=4):
        return f'<div class="pg"><div class="sub"><h1>{t}</h1><span></span></div>' + "".join(f'<div class="lbl">{q}</div>' + lines(n) for q in qs) + '</div>'
    cover = ('<div class="pg" style="display:flex;flex-direction:column;justify-content:center;text-align:center"><div style="font-size:40pt;font-weight:700;color:var(--c)">My Life Story</div><div style="font-size:15pt;margin:10pt 0 30pt;color:#666">memories from Grandma / Grandpa, for</div>'
             + '<div style="border-bottom:1.5pt solid #999;height:34pt;margin:0 80pt"></div><div class="box" style="margin:34pt 60pt 0;height:230pt;display:flex;align-items:center;justify-content:center;color:#aaa;font-size:10pt">a photo of us</div>'
             + '<div style="display:flex;justify-content:space-around;margin-top:24pt;font-size:11pt"><span>Started: ______________</span><span>Finished: ______________</span></div></div>')
    tree = ('<div class="pg"><div class="sub"><h1>Our Family</h1><span></span></div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8pt;margin-top:8pt">' + "".join(f'<div class="box" style="height:62pt;text-align:center"><b style="font-size:8pt">{x}</b>{lines(1)}</div>' for x in ["Great-grandparent", "Great-grandparent", "Great-grandparent", "Great-grandparent"])
            + '</div><div style="display:grid;grid-template-columns:repeat(2,1fr);gap:8pt;margin-top:10pt">' + "".join(f'<div class="box" style="height:70pt;text-align:center"><b>{x}</b>{lines(1)}</div>' for x in ["My mother", "My father"])
            + '</div><div style="display:grid;grid-template-columns:1fr;gap:8pt;margin:10pt 120pt 0"><div class="box" style="height:70pt;text-align:center"><b>Me</b>' + lines(1) + '</div></div>'
            + '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8pt;margin-top:10pt">' + "".join(f'<div class="box" style="height:70pt;text-align:center"><b>{x}</b>{lines(1)}</div>' for x in ["My children", "", ""])
            + '</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8pt;margin-top:10pt">' + "".join(f'<div class="box" style="height:70pt;text-align:center"><b>{x}</b>{lines(1)}</div>' for x in ["Grandchildren", "", "", ""]) + '</div>' + lab("Family notes", 5) + '</div>')
    pages = [cover, tree,
             qpage("When I Was Little", ["When and where were you born?", "What was your home like?", "What were your parents like?", "What games did you play?", "What was your favourite food?", "Did you have a pet or a best friend?"]),
             qpage("School Days", ["What was your school like?", "Favourite and least favourite subjects?", "A teacher you remember and why", "What did you want to be when you grew up?", "What did you do after school and at weekends?", "A school memory that makes you smile"]),
             qpage("Growing Up", ["What music, films and fashion did you love?", "What was your first job?", "How much did things cost back then?", "What did you do for fun as a teenager?", "Who was important to you?", "Something you did that your parents never knew"]),
             qpage("Love & Family", ["How did you meet your partner?", "What was your wedding or big day like?", "Where was your first home together?", "What was it like when your children were born?", "Family traditions you loved", "The best advice about love you can give"]),
             qpage("Work & Life", ["What jobs have you done?", "What are you most proud of?", "What was the hardest time and how did you get through it?", "Big events you lived through and remember", "Places you've travelled", "What's changed most in your lifetime?"]),
             qpage("Wisdom for You", ["What makes you happiest?", "What do you wish you'd known at my age?", "What do you hope for me?", "Your favourite saying or motto", "Something you'd like me to always remember"], 5),
             ('<div class="pg"><div class="sub"><h1>Favourites</h1><span></span></div><table>' + "".join(f"<tr style='height:34pt'><td style='width:34%'><b>{x}</b></td><td></td></tr>" for x in ["Song", "Book", "Film", "Food / recipe", "Place", "Season", "Flower / colour", "Hobby", "Holiday memory", "Sweet / treat", "Saying", "Thing about me"]) + '</table>'
              + box("A recipe I want to pass on", lines(8)) + '</div>'),
             ('<div class="pg"><div class="sub"><h1>Photos & Memories</h1><span></span></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt">' + "".join(f'<div><div class="box" style="height:190pt;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:9pt">photo</div>{lines(2)}</div>' for _ in range(4)) + '</div></div>'),
             ('<div class="pg"><div class="sub"><h1>A Letter to My Grandchild</h1><span>Date: ______________</span></div><div style="font-size:13pt;margin:8pt 0 2pt">Dear ________________,</div>' + lines(27) + '<div style="text-align:right;margin-top:6pt">With love, ________________</div></div>')]
    return pages

PRODUCTS = [("Surgery-Recovery-Journal", "#1098ad", "#e3fafc", surgery), ("Spelling-Practice-Worksheets", "#e64980", "#fff0f6", spelling), ("ADHD-Daily-Planner", "#7048e8", "#f3f0ff", adhd),
            ("Retirement-Planning-Workbook", "#2b8a3e", "#ebfbee", retirement), ("Grandparent-Memory-Journal", "#a0522d", "#fdf3ea", grandparent)]
