# Round 30 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
import random as _r
_r.seed(30)
def pg(t, right, body, extra=""): return f'<div class="pg"><div class="sub"><h1>{t}</h1><span>{right}</span></div>{body}</div>'
def ft(html): return html.replace("<table>", '<table style="flex:1">', 1).replace('<table style="table-layout:fixed;margin:6pt auto 0">', '<table style="table-layout:fixed;margin:6pt auto 0;flex:1">', 1)
def flines(t): return box(t, lines(45), extra="overflow:hidden;min-height:0;margin-bottom:0")
def frow(*bs): return '<div class="cols" style="flex:1;min-height:0;margin-bottom:5pt">' + "".join(bs) + '</div>'
def fbox(t, n=45): return box(t, lines(n), extra="overflow:hidden;min-height:0;margin-bottom:0")

# 1. Number tracing workbook
NW = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]
OUTL = "color:#fff;-webkit-text-stroke:1.6pt #888"; GREY = "color:#d4d4d4"
def trace_row(n, size=46, k=None):
    s = str(n); k = k or (6 if len(s) == 1 else 4)
    return ('<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1pt dashed #ccc;flex:1;padding:0 4pt">'
            + "".join(f'<span style="font-size:{size}pt;font-weight:700;line-height:1;{GREY}">{s}</span>' for _ in range(k)) + '</div>')
def blank_row(): return '<div style="border-bottom:1pt dashed #ccc;flex:1"></div>'
def tracing():
    cover = pg("Number Tracing", "1 to 20", '<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18pt">'
               + '<div style="font-size:120pt;font-weight:800;line-height:1;' + OUTL + '">123</div><div style="font-size:16pt">This book belongs to</div><div style="width:70%;border-bottom:1.2pt solid #999;height:30pt"></div>'
               + '<div class="box" style="width:85%;font-size:9.5pt;line-height:1.6"><b>For grown-ups</b><br>Start at the top of each number and follow it round with a finger first, then a crayon or pencil. Count the stars out loud and colour them in. '
               + 'Little and often works best: one or two numbers a day. Laminate a page or slip it into a plastic sleeve and use a dry-wipe pen to practise again and again.</div></div>')
    def half(n):
        stars = "".join('<span style="font-size:22pt;color:#ccc;-webkit-text-stroke:1pt #999;margin:0 2pt">★</span>' for _ in range(n))
        return (f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:8pt"><div style="display:flex;align-items:center;gap:16pt">'
                f'<div style="font-size:84pt;font-weight:800;line-height:1;{OUTL}">{n}</div><div><div style="font-size:22pt;font-weight:700;color:var(--c)">{NW[n]}</div>'
                f'<div class="small">Count and colour</div><div style="margin-top:2pt;max-width:330pt">{stars}</div></div></div>' + trace_row(n) + trace_row(n) + blank_row() + '</div>')
    ones = [pg("Trace & Count", f"{a} and {a + 1}", half(a) + half(a + 1)) for a in (1, 3, 5, 7, 9)]
    def teens(ns):
        return pg("Trace", f"{ns[0]} to {ns[-1]}", "".join(f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:6pt"><div style="display:flex;align-items:baseline;gap:10pt"><b style="font-size:16pt;color:var(--c)">{n}</b><span class="small">{NW[n]}</span></div>'
                                                      + trace_row(n, 40) + blank_row() + '</div>' for n in ns))
    def count_page(seed):
        _r.seed(seed); cells = []
        for _ in range(10):
            n = _r.randint(1, 10); shape = _r.choice(["●", "■", "▲", "♥", "★"])
            cells.append(f'<div class="box" style="display:flex;align-items:center;gap:8pt;padding:6pt"><div style="flex:1;font-size:17pt;color:#999;line-height:1.25;letter-spacing:3pt">{shape * n}</div>'
                         '<div style="width:52pt;height:52pt;border:1.2pt solid #999;border-radius:6pt;flex:none"></div></div>')
        return pg("Count & Write", "Count the shapes and write the number in the box", f'<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt;flex:1">{"".join(cells)}</div>')
    def missing():
        _r.seed(7); rows = []
        for _ in range(9):
            st = _r.randint(1, 15); seq = list(range(st, st + 6)); gaps = set(_r.sample(range(6), 2))
            rows.append('<div style="display:flex;gap:8pt;flex:1;align-items:center">' + "".join(
                f'<div style="flex:1;height:48pt;border:1.2pt solid {"#999" if i in gaps else "#ddd"};border-radius:6pt;display:flex;align-items:center;justify-content:center;font-size:24pt;font-weight:700">{"" if i in gaps else v}</div>' for i, v in enumerate(seq)) + '</div>')
        return pg("Missing Numbers", "Fill in the numbers that are missing", '<div style="flex:1;display:flex;flex-direction:column;gap:6pt">' + "".join(rows) + '</div>')
    line = pg("Number Line", "1 to 20", '<div class="small">Trace the numbers, then point and count along the line.</div>'
              + "".join('<div style="display:flex;justify-content:space-between;margin:12pt 0 0;border-top:2pt solid var(--c);padding-top:4pt">' + "".join(f'<span style="font-size:24pt;font-weight:700;width:9%;text-align:center;{GREY}">{i}</span>' for i in rng) + '</div>' for rng in (range(1, 11), range(11, 21)))
              + '<div class="lbl" style="margin-top:16pt">How many? Draw your own</div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8pt;flex:1">'
              + "".join(f'<div class="box" style="display:flex;flex-direction:column"><b style="font-size:18pt;color:var(--c)">{n}</b><span class="small">draw {n} {t}</span></div>' for n, t in [(2, "suns"), (3, "flowers"), (4, "balls"), (5, "apples"), (6, "dots"), (7, "hearts"), (8, "stars"), (9, "fish"), (10, "circles")]) + '</div>')
    cert = ('<div class="pg" style="align-items:center;justify-content:center;text-align:center;border:4pt double var(--c);border-radius:12pt;padding:30pt">'
            '<div style="font-size:14pt;letter-spacing:.2em;color:#777">WELL DONE!</div><h1 style="font-size:40pt;margin:10pt 0">Number Star</h1><div style="font-size:90pt;color:#ffd43b;-webkit-text-stroke:2pt #f08c00;line-height:1">★</div>'
            '<div style="font-size:14pt;margin-top:20pt">This certificate is for</div><div style="width:70%;border-bottom:1.2pt solid #999;height:36pt"></div>'
            '<div style="font-size:13pt;margin-top:16pt">for learning to write the numbers 1 to 20</div><div style="display:flex;gap:40pt;margin-top:40pt;width:80%"><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Date</div><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Signed</div></div></div>')
    return [cover] + ones + [teens(list(range(11, 16))), teens(list(range(16, 21))), count_page(3), count_page(11), missing(), line, cert]

# 2. Quit smoking journal
def quit():
    start = pg("Quit Smoking Journal", "Quit date: ______________", row(box("Name", lines(1)), box("Quit date", lines(1)), box("Method (cold turkey, patches, gum, app)", lines(1)))
               + box("My reasons for quitting", lines(7), extra="flex:none") + two(box("Money I'll save", '<div class="small" style="margin-top:3pt;line-height:1.8">Cigarettes / packs per day: ______ × cost each: ______<br>= per day: ______ per week: ______<br>per month: ______ per year: ______</div>'),
                                                                                         box("What I'll spend it on", lines(4)))
               + two(box("Who's supporting me", tbl(["Name", "Phone"], ["55%", ""], 5, 20)), box("Quitline / doctor / app", lab("Quitline number", 1) + lab("Doctor or pharmacist", 1) + lab("App", 1)))
               + box("Promise to myself", lines(3) + '<div class="small" style="margin-top:6pt">Signed: ______________________ Date: __________</div>'))
    trig = pg("Triggers & Plan", "", '<div class="small">When do you usually smoke? Plan something else to do instead, before the moment comes.</div>'
              + ft(tbl(["Trigger (time, place, feeling, person)", "What I'll do instead"], ["50%", ""], 12, 30))
              + two(box("Quick craving busters", items(["Wait 5 minutes, it will pass", "10 deep breaths", "Drink a glass of water", "Go for a short walk", "Chew gum / snack on carrots", "Text a friend", "Keep hands busy", ""])),
                    box("Places & things to avoid at first", lines(8))))
    def cravings():
        return pg("Cravings Log", "Week of: ______", ft(tbl(["Date", "Time", "Where / what was happening", "Strength 1–10", "What I did", "Smoked? ✓"], ["11%", "9%", "", "11%", "26%", "9%"], 20, 25))
                  + two(lab("What helped most this week", 4), lab("Hardest moment", 4)))
    track = pg("Smoke-Free Days", "Colour a square for every day without a cigarette", '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5pt;flex:1">'
               + "".join(f'<div class="box" style="padding:3pt 5pt;display:flex;flex-direction:column;justify-content:space-between"><b style="color:var(--c)">Day {i}</b><span class="small">saved: ______</span></div>' for i in range(1, 61)) + '</div>'
               + row(box("Total saved after 30 days", lines(1)), box("Total saved after 60 days", lines(1))))
    health = pg("What Happens When You Stop", "", '<div class="small">A rough guide to how the body recovers. Tick each one as you reach it.</div>'
                + "".join(f'<div class="chk" style="height:30pt"><i></i><b style="width:110pt">{t}</b><span>{d}</span></div>' for t, d in [
                    ("20 minutes", "Heart rate and blood pressure start to drop"), ("12 hours", "Carbon monoxide in your blood falls to normal"), ("2–3 days", "Taste and smell start to improve"),
                    ("2–12 weeks", "Circulation improves and walking gets easier"), ("1–9 months", "Coughing and shortness of breath ease"), ("1 year", "Risk of heart disease is about half a smoker's"),
                    ("5–10 years", "Risk of mouth, throat and some other cancers drops a lot"), ("10 years", "Risk of lung cancer is about half a smoker's")])
                + frow(fbox("Changes I've noticed"), fbox("How I feel now vs. before")))
    rewards = pg("Rewards & Milestones", "", tbl(["Milestone", "Money saved by then", "My reward", "Done ✓"], ["22%", "20%", "", "10%"], 0, 0).replace("</table>", "".join(
        f"<tr style='height:28pt'><td>{m}</td><td></td><td></td><td></td></tr>" for m in ["1 day", "3 days", "1 week", "2 weeks", "1 month", "2 months", "3 months", "6 months", "1 year", ""]) + "</table>")
                  + box("If I slip up", '<div class="small" style="margin:3pt 0 2pt">A slip is not failure. Write what happened, what you learned, and get straight back on track.</div>' + tbl(["Date", "What happened", "What I'll do differently"], ["14%", "", "40%"], 5, 26), extra="flex:none")
                  + flines("Note to my future self"))
    def weekly():
        return pg("Weekly Check-In", "Week: ______", row(box("Smoke-free days", lines(1)), box("Money saved", lines(1)), box("Cravings (fewer / same / more)", lines(1)))
                  + frow(fbox("Wins this week"), fbox("Challenges")) + frow(fbox("Mood & sleep"), fbox("Next week I'll"))
                  + box("Rate my week", scale("Tough", "Great", 10), extra="flex:none"))
    return [start, trig, cravings(), cravings(), track, health, rewards, weekly(), weekly()]

# 3. Skincare routine journal
def skin():
    prof = pg("Skincare Journal", "Started: ______________", row(box("Skin type", items(["Dry", "Oily", "Combination", "Normal", "Sensitive"])), box("Main concerns", items(["Breakouts", "Dryness / flaking", "Redness", "Dark spots", "Fine lines", ""])), box("Goals", lines(5)))
               + two(box("Allergies & reactions", lines(4)), box("Things that make my skin worse", lines(4)))
               + box("My routine", '<div class="cols" style="margin-top:4pt"><div><div class="lbl">Morning</div>' + tbl(["Step", "Product"], ["32%", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{s}</td><td></td></tr>" for s in ["Cleanse", "Tone / essence", "Serum", "Eye cream", "Moisturise", "SPF"]) + "</table>")
                     + '</div><div><div class="lbl">Evening</div>' + tbl(["Step", "Product"], ["32%", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{s}</td><td></td></tr>" for s in ["Remove makeup / SPF", "Cleanse", "Treatment", "Serum", "Eye cream", "Moisturise"]) + "</table>") + '</div></div>')
               + box("Weekly extras", tbl(["Treatment", "Product", "How often", "Day(s)"], ["22%", "", "18%", "18%"], 4, 20), extra="flex:none"))
    inv = pg("Product Shelf", "", '<div class="small">Most products show how long they last after opening (e.g. 12M on the little open-jar symbol).</div>'
             + ft(tbl(["Product", "Brand", "Step", "Key ingredients", "Opened", "Use by", "Price", "Rating ★"], ["17%", "13%", "10%", "", "10%", "10%", "8%", "9%"], 19, 24))
             + two(box("Repurchase", items([""] * 5)), box("Never again (and why)", lines(5))))
    cheat = pg("Ingredient Notes", "", two(box("Good to know", '<div class="small" style="line-height:1.75;margin-top:3pt">'
                                                + "• SPF every morning, even on cloudy days, and reapply when outdoors.<br>• Introduce one new product at a time and wait about two weeks before adding another.<br>"
                                                + "• Retinoids: start 2–3 nights a week; skip exfoliating acids on the same night.<br>• Vitamin C usually goes on in the morning, under SPF.<br>"
                                                + "• Over-exfoliating causes stinging and redness: cut back if it happens.<br>• Patch test new products behind the ear or on the inner arm.<br>• See a dermatologist for anything painful, spreading or not improving.</div>"),
                                            box("My ingredient list", tbl(["Ingredient", "Works for me?"], ["55%", ""], 10, 20)))
             + box("Patch test log", tbl(["Date", "Product", "Where", "24h", "48h", "OK to use? ✓"], ["12%", "", "14%", "12%", "12%", "14%"], 8, 24), extra="flex:none")
             + box("Wishlist", ft(tbl(["Product", "Why", "Price", "Got it ✓"], ["30%", "", "12%", "11%"], 6, 22)), extra="display:flex;flex-direction:column;min-height:0"))
    def log():
        return pg("Skin Log", "Month: ______", '<table style="flex:1"><tr><th style="width:7%">Day</th><th style="width:7%">AM ✓</th><th style="width:7%">PM ✓</th><th style="width:9%">Sleep (h)</th><th style="width:9%">Water</th><th style="width:12%">Skin today</th><th>Notes (new product, period, stress, food)</th></tr>'
                  + "".join(f"<tr style='height:20pt'><td>{i}</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>" for i in range(1, 32)) + '</table>'
                  + '<div class="small" style="margin-top:4pt">Skin today: 1 = bad day … 5 = glowing</div>')
    prog = pg("Progress Check", "", "".join(row(box(f"Month {m}", lab("Date", 1) + lab("What's improved", 2) + lab("What's not", 2)), box("Photo notes (same light, same spot)", lines(5) + '<div class="small" style="margin-top:4pt">Front ☐  Left ☐  Right ☐</div>')) for m in (1, 2, 3))
              + flines("Routine changes I'm making"))
    spend = pg("Spending", "Year: ______", ft(tbl(["Date", "Product", "Shop", "Price", "Running total"], ["12%", "", "18%", "12%", "14%"], 26, 22))
               + row(box("Monthly budget", lines(1)), box("Spent this year", lines(1)), box("Best value product", lines(1))))
    return [prof, inv, cheat, log(), log(), log(), prog, spend]

# 4. Rental inspection checklist
ROOMS = [("Entrance & hall", ["Front door & lock", "Doorbell", "Walls", "Ceiling", "Floor / carpet", "Lights & switches", "Sockets", "Stairs & handrail", "Coat hooks / cupboard", "Smoke alarm"]),
         ("Living room", ["Door", "Walls", "Ceiling", "Floor / carpet", "Windows & locks", "Blinds / curtains", "Lights & switches", "Sockets", "Radiator / heating", "Fireplace", "Furniture"]),
         ("Kitchen", ["Walls & tiles", "Ceiling", "Floor", "Worktops", "Cupboards & drawers", "Sink & taps", "Oven & hob", "Extractor fan", "Fridge / freezer", "Dishwasher", "Washing machine", "Windows", "Lights & sockets"]),
         ("Bathroom", ["Door & lock", "Walls & tiles", "Ceiling", "Floor", "Bath / shower", "Shower screen / curtain", "Toilet", "Basin & taps", "Mirror & cabinet", "Extractor fan", "Towel rail", "Sealant / grout"]),
         ("Bedroom 1", ["Door", "Walls", "Ceiling", "Floor / carpet", "Windows & locks", "Blinds / curtains", "Lights & switches", "Sockets", "Radiator", "Wardrobe", "Bed & mattress", "Other furniture"]),
         ("Bedroom 2", ["Door", "Walls", "Ceiling", "Floor / carpet", "Windows & locks", "Blinds / curtains", "Lights & switches", "Sockets", "Radiator", "Wardrobe", "Bed & mattress", "Other furniture"]),
         ("Outside & storage", ["Garden / yard", "Fences & gates", "Patio / balcony", "Bins", "Shed / garage", "Parking", "Outside lights", "Gutters (visible)", "Exterior walls", "Loft / storage"])]
def room_page(name, its):
    return pg(name, "Condition: G good · F fair · P poor · D damaged",
              ft(tbl(["Item", "Move-in", "Move-in notes", "Move-out", "Move-out notes"], ["21%", "9%", "", "9%", ""], 0, 0)).replace("</table>", "".join(f"<tr style='height:{min(34, 470 // len(its))}pt'><td>{i}</td><td></td><td></td><td></td><td></td></tr>" for i in its + ["", ""]) + "</table>")
              + two(box("Photos taken (numbers / file names)", lines(4)), box("Agreed by", lab("Move-in initials", 1) + lab("Move-out initials", 1))))
def rental():
    det = pg("Rental Inspection Checklist", "Move-in / move-out condition report", row(box("Property address", lines(2), 2), box("Tenancy start", lines(1) + '<div class="lbl">Tenancy end</div>' + lines(1)))
             + two(box("Tenant(s)", lab("Name(s)", 2) + lab("Phone / email", 1)), box("Landlord / agent", lab("Name", 1) + lab("Company", 1) + lab("Phone / email", 1)))
             + row(box("Deposit amount", lines(1)), box("Protected with", lines(1)), box("Reference no.", lines(1)))
             + box("How to use this report", '<div class="small" style="line-height:1.7;margin-top:3pt">Walk through every room on move-in day with the landlord or agent if you can. Rate each item and note marks, stains, chips and anything not working. '
                   + 'Take dated photos and write their numbers down. Both sign each page and keep a copy. Do the same at move-out to compare. Normal wear and tear (light scuffs, faded paint) is different from damage.</div>', extra="flex:none")
             + box("Inspection dates", tbl(["Inspection", "Date", "Done by", "Present"], ["24%", "18%", "", "24%"], 0, 0).replace("</table>", "".join(f"<tr style='height:24pt'><td>{t}</td><td></td><td></td><td></td></tr>" for t in ["Move-in", "Mid-tenancy", "Mid-tenancy", "Move-out"]) + "</table>"), extra="flex:none")
             + flines("Overall notes"))
    util = pg("Meters, Keys & Safety", "", box("Meter readings", tbl(["Meter", "Location", "Serial no.", "Move-in reading", "Move-out reading"], ["14%", "20%", "", "18%", "18%"], 0, 0).replace("</table>", "".join(f"<tr style='height:26pt'><td>{t}</td><td></td><td></td><td></td><td></td></tr>" for t in ["Electricity", "Gas", "Water", "Heating / oil", ""]) + "</table>"), extra="flex:none")
              + box("Keys & fobs", tbl(["Key", "How many at move-in", "How many returned"], ["40%", "", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{t}</td><td></td><td></td></tr>" for t in ["Front door", "Back door", "Windows", "Building / fob", "Mailbox", "Garage / shed", ""]) + "</table>"), extra="flex:none")
              + box("Safety checks", tbl(["Item", "Present & working at move-in", "At move-out"], ["40%", "", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{t}</td><td></td><td></td></tr>" for t in ["Smoke alarms", "Carbon monoxide alarm", "Fire blanket / extinguisher", "Gas safety certificate seen", "Electrical certificate seen", "Window locks"]) + "</table>"), extra="flex:none")
              + flines("Where things are (stopcock, fuse box, boiler, manuals)"))
    repairs = pg("Repairs & Requests", "", ft(tbl(["Date reported", "Problem", "Reported how", "Fixed on", "Notes"], ["13%", "", "14%", "12%", "24%"], 18, 28))
                 + two(box("Landlord / agent contact", lab("Emergency number", 1) + lab("Email", 1)), box("Rent paid", lab("Amount & due date", 1) + lab("Paid to", 1))))
    sign = pg("Sign-Off", "", "".join(box(t, '<div class="small" style="margin:3pt 0 6pt">We agree this report is a fair record of the property\'s condition on this date.</div>'
                                         + two(lab("Tenant signature", 1) + lab("Name & date", 1), lab("Landlord / agent signature", 1) + lab("Name & date", 1)), extra="flex:none") for t in ("Move-in", "Move-out"))
              + box("Deposit return", tbl(["Deduction", "Reason", "Amount", "Agreed ✓"], ["24%", "", "14%", "12%"], 6, 24) + row(box("Total deductions", lines(1)), box("Deposit returned", lines(1)), box("Date returned", lines(1))), extra="flex:none")
              + flines("Notes / disputes"))
    return [det, util] + [room_page(n, its) for n, its in ROOMS] + [repairs, sign]

# 5. Bridal shower games
BINGO = ["Candles", "Towels", "Wine glasses", "Cookbook", "Lingerie", "Blender", "Photo frame", "Gift card", "Cake stand", "Bath robe", "Mixing bowls", "Knife set", "Bedding", "Coffee maker",
         "Picnic set", "Cocktail set", "Spa set", "Plant", "Serving board", "Mugs", "Recipe box", "Toaster", "Cheese board", "Champagne", "Slippers", "Pans", "Throw blanket", "Vase", "Apron", "Jewellery"]
WORDS = ["BOUQUET", "VEIL", "RING", "CAKE", "HONEYMOON", "GARTER", "TOAST", "VOWS", "BRIDESMAID", "CHAMPAGNE", "TUXEDO", "CONFETTI", "CEREMONY", "RECEPTION", "ENGAGED", "DANCE", "GROOM", "AISLE", "FLOWERS", "KISS"]
def search_grid(words, n=13):
    _r.seed(42); g = [[None] * n for _ in range(n)]; dirs = [(0, 1), (1, 0), (1, 1), (-1, 1)]; placed = []
    for w in sorted(words, key=len, reverse=True):
        for _ in range(500):
            dr, dc = _r.choice(dirs); r0, c0 = _r.randrange(n), _r.randrange(n); cells = [(r0 + dr * i, c0 + dc * i) for i in range(len(w))]
            if all(0 <= a < n and 0 <= b < n and g[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                for i, (a, b) in enumerate(cells): g[a][b] = w[i]
                placed.append((w, cells)); break
    sol = {c for _, cs in placed for c in cs}
    for a in range(n):
        for b in range(n):
            if g[a][b] is None: g[a][b] = _r.choice("ABCDEFGHIJKLMNOPRSTUVWY")
    return g, sol, [w for w, _ in placed]
def scramble(w):
    _r.seed(w); s = w
    while s == w: s = "".join(_r.sample(w, len(w)))
    return s
def bingo_card(seed):
    _r.seed(seed); picks = _r.sample(BINGO, 24); picks.insert(12, "FREE ♥")
    return ('<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:8pt"><div style="display:flex;justify-content:space-between;align-items:baseline"><b style="font-size:16pt;color:var(--c)">B · I · N · G · O</b><span class="small">Name: ____________</span></div>'
            '<div style="display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:1fr;flex:1;margin-top:4pt;border:.8pt solid #c8c8c8">'
            + "".join(f'<div style="border:.5pt solid #c8c8c8;display:flex;align-items:center;justify-content:center;text-align:center;font-size:9pt;padding:2pt;{"background:var(--s);font-weight:700" if p.startswith("FREE") else ""}">{p}</div>' for p in picks) + '</div></div>')
def shower():
    intro = pg("Bridal Shower Games", "", '<div class="small">Print one game sheet per guest (or one card each for bingo). Have pens ready and a small prize for each winner.</div>'
               + tbl(["Game", "How to play", "Time"], ["22%", "", "10%"], 0, 0).replace("</table>", "".join(f"<tr style='height:34pt'><td><b>{g}</b></td><td style='font-size:8pt'>{h}</td><td>{t}</td></tr>" for g, h, t in [
                   ("Gift bingo", "Guests mark gifts as the bride opens them. First to get a full row, column or diagonal shouts BINGO.", "During gifts"),
                   ("How well do you know the bride?", "Guests answer questions about the bride. The bride reads out the real answers; most correct wins.", "10 min"),
                   ("Who's more likely to…", "Guests circle Bride or Partner for each statement. Compare with the bride's answers.", "10 min"),
                   ("Word scramble", "Unscramble the wedding words. First to finish correctly wins (answer key included).", "5 min"),
                   ("Word search", "Find all 20 wedding words in the grid (answer key included).", "10 min"),
                   ("Advice & wishes", "Guests write advice or a wish for the couple. Collect them in a jar or keepsake book.", "Any time")]) + "</table>")
               + two(box("Prizes", items([""] * 6)), box("Host notes", lines(6))) + box("Gift list (for thank-you notes)", ft(tbl(["Guest", "Gift", "Thank-you sent ✓"], ["30%", "", "18%"], 8, 21)), extra="display:flex;flex-direction:column;min-height:0"))
    b1 = pg("Gift Bingo", "", bingo_card(1) + bingo_card(2)); b2 = pg("Gift Bingo", "", bingo_card(3) + bingo_card(4))
    qs = ["Where did the couple meet?", "Where was their first date?", "Who said 'I love you' first?", "What's the bride's favourite food?", "What's her go-to drink?", "What was her first job?", "What's her favourite film?",
          "Where is the honeymoon?", "How long have they been together?", "What's her biggest pet peeve?", "Who proposed, and where?", "What's her dream holiday?", "What's her favourite flower?", "What's her hidden talent?", "What will she miss most about being single?"]
    quiz = pg("How Well Do You Know the Bride?", "Name: ____________", "".join(f'<div style="display:flex;align-items:flex-end;gap:6pt;flex:1;border-bottom:.7pt solid #c8c8c8;padding-bottom:3pt"><b style="color:var(--c);width:18pt">{i + 1}</b><span style="width:45%">{q}</span><span style="flex:1"></span></div>' for i, q in enumerate(qs))
              + '<div style="text-align:right;margin-top:8pt"><b>Score: ____ / 15</b></div>')
    st = ["Cry at a film", "Be late", "Cook dinner", "Plan the holidays", "Lose their keys", "Fall asleep first", "Spend too much shopping", "Start a dance-off", "Get lost while driving", "Apologise first",
          "Hog the blanket", "Forget an anniversary", "Want a pet", "Sing in the shower", "Eat the last slice", "Win an argument", "Make friends with strangers", "Organise the wedding"]
    likely = pg("Who's More Likely To…", "Name: ____________", '<div class="small">Circle one for each. The bride reveals the answers!</div>' + "".join(
        f'<div style="display:flex;align-items:center;gap:8pt;flex:1;border-bottom:.7pt solid #c8c8c8"><b style="color:var(--c);width:18pt">{i + 1}</b><span style="flex:1">{s}</span><span style="border:1pt solid #999;border-radius:10pt;padding:1pt 10pt">Bride</span><span style="border:1pt solid #999;border-radius:10pt;padding:1pt 10pt">Partner</span></div>' for i, s in enumerate(st))
                  + '<div style="text-align:right;margin-top:8pt"><b>Score: ____ / 18</b></div>')
    sw = WORDS[:16]
    scr = pg("Wedding Word Scramble", "Name: ____________", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt 18pt;flex:1">' + "".join(
        f'<div style="display:flex;align-items:flex-end;gap:8pt;border-bottom:.7pt solid #c8c8c8;padding-bottom:4pt"><b style="color:var(--c);width:16pt">{i + 1}</b><span style="font-size:15pt;letter-spacing:.18em;font-weight:600">{scramble(w)}</span></div>' for i, w in enumerate(sw)) + '</div>'
               + '<div style="text-align:right;margin-top:8pt"><b>Time: ______  Score: ____ / 16</b></div>')
    g, sol, placed = search_grid(WORDS)
    def grid(show):
        return ('<table style="table-layout:fixed;margin:6pt auto 0">' + "".join("<tr>" + "".join(f'<td style="height:30pt;text-align:center;font-size:15pt;font-weight:600;padding:0;{"background:var(--s);color:var(--c)" if show and (a, b) in sol else ""}">{g[a][b]}</td>' for b in range(len(g))) + "</tr>" for a in range(len(g))) + '</table>')
    ws = pg("Wedding Word Search", "Name: ____________", ft(grid(False)) + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4pt;margin-top:10pt;align-content:start">' + "".join(f'<div class="chk"><i></i>{w}</div>' for w in sorted(placed)) + '</div>')
    key = pg("Answer Keys", "For the host", box("Word scramble", '<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:4pt;margin-top:4pt;font-size:9pt">' + "".join(f'<div>{i + 1}. {w}</div>' for i, w in enumerate(sw)) + '</div>', extra="flex:none")
              + box("Word search", grid(True).replace("height:30pt", "height:24pt").replace("font-size:15pt", "font-size:12pt"), extra="flex:none")
              + box("The bride's answers (quiz & who's more likely)", lines(6)))
    def card(t, p): return f'<div class="box" style="display:flex;flex-direction:column"><b style="color:var(--c);font-size:13pt">{t}</b><span class="small">{p}</span>' + lines(6) + '<div class="small" style="margin-top:auto;padding-top:4pt">From: ______________</div></div>'
    adv = pg("Advice for the Bride", "Cut along the edges", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:10pt;flex:1">' + "".join(card(t, p) for t, p in [("Advice for the bride", "My best marriage advice is…"), ("Date night idea", "Try this together…"), ("Advice for the bride", "Never forget to…"), ("Recipe for a happy marriage", "Ingredients & method…")]) + '</div>')
    wish = pg("Wishes for the Couple", "Cut along the edges", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:10pt;flex:1">' + "".join(card(t, p) for t, p in [("For your first anniversary", "I hope you…"), ("Wish for the couple", "May you always…"), ("For a rainy day", "Open this when…"), ("Prediction", "In ten years you'll be…")]) + '</div>')
    return [intro, b1, b2, quiz, likely, scr, ws, key, adv, wish]

PRODUCTS = [("Number-Tracing-Workbook", "#1971c2", "#e7f5ff", tracing), ("Quit-Smoking-Journal", "#2f9e44", "#ebfbee", quit), ("Skincare-Routine-Journal", "#d6336c", "#fff0f6", skin),
            ("Rental-Inspection-Checklist", "#5c7cfa", "#edf2ff", rental), ("Bridal-Shower-Games", "#ae3ec9", "#f8f0fc", shower)]
