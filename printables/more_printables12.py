# Round 18 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def datenight():
    plan = ('<div class="pg"><div class="sub"><h1>Date Night Plan</h1><span>Date: ______________</span></div>' + row(box("The idea", lines(1), 2), box("Whose turn to plan", lines(1)))
            + row(box("Where", lines(1), 2), box("Time", lines(1)), box("Budget", lines(1)))
            + row(box("To book / prepare", items(["Table / tickets", "Babysitter", "Transport", "Outfit", "Playlist", "Surprise"])), box("What to bring", lines(6)))
            + box("Conversation starters", '<div class="small" style="line-height:1.9;margin-top:3pt">What made you smile this week? · What\'s something you\'d love us to try this year? · Which memory of us do you think about most? · What\'s one small thing I do that you love?</div>')
            + two(lab("How it went", 5), lab("Favourite moment", 5)) + '<div class="box" style="height:130pt"><b>Photo or ticket stub</b>  <span style="float:right">☆ ☆ ☆ ☆ ☆</span></div></div>')
    ideas = ('<div class="pg"><div class="sub"><h1>50 Date Ideas</h1><span>Tick them off as you go</span></div><div class="cols">'
             + "".join('<div>' + items(col) + '</div>' for col in [
                 ["Cook a new recipe together", "Picnic in the park", "Sunrise walk & coffee", "Board game night", "Stargazing", "Visit a museum", "Bake something", "Bike ride", "Thrift shop challenge", "Movie marathon at home", "Try a new restaurant", "Paint & sip at home", "Farmers' market", "Watch the sunset", "Karaoke night", "Bowling", "Mini golf"],
                 ["Build a blanket fort", "Write letters to each other", "Go to a comedy show", "Take a dance class", "Escape room", "Pottery class", "Day trip by train", "Plan a dream holiday", "Ice skating", "Breakfast in bed", "Hike a new trail", "Live music", "Visit a zoo or aquarium", "Do a puzzle", "Wine or cheese tasting", "Volunteer together", "Photo walk"],
                 ["Recreate your first date", "Dessert crawl", "Go camping", "Couples' quiz night", "Learn a TikTok dance", "Book shop & café", "Spa night at home", "Drive-in or outdoor cinema", "Plant something", "Arcade", "Fancy dress-up dinner", "Fruit picking", "Make a scrapbook", "Kayak or paddleboard", "Road trip playlist drive", "Surprise date", ""]]) + '</div>' + lab("Our own ideas", 9) + '</div>')
    jar = ('<div class="pg"><div class="sub"><h1>Date Jar Cards</h1><span>Cut out, fold and pop in a jar</span></div><div class="cols" style="flex-wrap:wrap;gap:0">'
           + "".join(f'<div style="flex:0 0 33.33%;height:78pt;border:1pt dashed #bbb;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;padding:6pt;font-size:10pt">{x}</div>' for x in
                     ["At-home cinema with popcorn", "Cook a meal from a country you've never visited", "Breakfast date somewhere new", "Walk + hot chocolate", "Games night: loser does the dishes", "Recreate your first date",
                      "Phones-off evening", "Plan a dream trip", "Try a class together", "Sunset picnic", "Dessert-only dinner", "Dance in the kitchen", "Write each other a letter", "Day trip, no plan", "Try a new hobby for an evening",
                      "Your turn to choose", "", "", "", "", "", "", "", ""]) + '</div></div>')
    mem = ('<div class="pg"><div class="sub"><h1>Our Dates This Year</h1><span>Year: ________</span></div>' + tbl(["Date", "What we did", "Cost", "Rating", "Do again?"], ["12%", "", "10%", "12%", "12%"], 24, 23)
           + two(lab("Best date of the year", 2), lab("Next year we want to", 2)) + '</div>')
    budget = ('<div class="pg"><div class="sub"><h1>Date Fund</h1><span></span></div>' + row(box("Monthly date budget", lines(1)), box("Saving for something bigger", lines(1)))
              + '<table><tr><th style="width:12%">Month</th><th>Planned date</th><th style="width:13%">Budget</th><th style="width:13%">Spent</th><th style="width:13%">Left</th></tr>'
              + "".join(f"<tr style='height:28pt'><td>{m}</td>" + "<td></td>" * 4 + "</tr>" for m in ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]) + '</table>'
              + two(lab("Free & cheap ideas", 4), lab("Special occasions", 4)) + '</div>')
    return [ideas, plan, plan, plan, jar, jar, mem, budget]

def welcome():
    cover = ('<div class="pg"><div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">'
             '<div style="font-size:46pt;font-weight:800;color:var(--c);line-height:1">Welcome!</div><div style="font-size:14pt;margin-top:10pt">We\'re so glad you\'re here. Everything you need for your stay is inside.</div>'
             '<div class="box" style="width:70%;height:200pt;margin-top:24pt"><b>Photo of your home</b></div><div style="margin-top:24pt;width:70%">' + lab("Property name", 1) + lab("Hosted by", 1) + '</div></div></div>')
    basics = ('<div class="pg"><div class="sub"><h1>The Essentials</h1><span></span></div>' + row(box("Wi-Fi network", lines(1)), box("Password", lines(1)))
              + row(box("Check-in time", lines(1)), box("Check-out time", lines(1)), box("Door / key code", lines(1)))
              + two(box("Getting in", lines(5)), box("Parking", lines(5))) + two(box("Heating & hot water", lines(4)), box("TV & entertainment", lines(4)))
              + two(box("Bins & recycling", lines(4)), box("Washing machine & kitchen", lines(4))) + box("Your host", lab("Name", 1) + lab("Phone / message", 1)) + '</div>')
    rules = ('<div class="pg"><div class="sub"><h1>House Rules</h1><span>Thank you for looking after our home</span></div>'
             + box("Please", items(["Keep noise down after ____ pm", "No smoking inside", "No parties or events", "Remove shoes indoors", "Pets: __________", "Turn off lights & heating when out", "Report any breakages, no stress!", "Lock doors & windows when leaving"]) + lines(2))
             + box("Check-out checklist", items(["Load & start the dishwasher", "Put rubbish in the outside bin", "Strip the beds (leave linen in the bathroom)", "Turn off heating & lights", "Close windows", "Leave keys __________", "Let us know you've left"]))
             + box("Safety", lab("Fire extinguisher & blanket", 1) + lab("First aid kit", 1) + lab("Fuse box / stopcock", 1) + lab("Emergency: 999 / 112 / 911  ·  Nearest hospital", 1)) + '</div>')
    local = ('<div class="pg"><div class="sub"><h1>Our Local Favourites</h1><span></span></div>' + "".join(box(t, tbl(["Name", "Why we love it", "Distance"], ["28%", "", "16%"], 4, 22)) for t in ["Places to eat", "Coffee & breakfast", "Pubs & bars", "Things to do", "Shops & supermarkets"]) + '</div>')
    guest = ('<div class="pg"><div class="sub"><h1>Guest Book</h1><span>Leave us a note!</span></div>' + "".join('<div class="box" style="margin-bottom:6pt">' + row(box("Name(s)", lines(1), 2), box("From", lines(1)), box("Dates", lines(1))) + lab("Message", 3) + '</div>' for _ in range(4)) + '</div>')
    transport = ('<div class="pg"><div class="sub"><h1>Getting Around</h1><span></span></div>' + two(box("Nearest bus / train", lines(4)), box("Taxis", lines(4))) + two(box("Airport", lines(4)), box("Bike & car hire", lines(4)))
                 + box("Walks from the door", lines(8)) + box("Day trips", tbl(["Place", "How to get there", "Time"], ["30%", "", "14%"], 8, 24)) + '</div>')
    return [cover, basics, rules, local, transport, guest, guest, guest]

def salon():
    card = ('<div class="pg"><div class="sub"><h1>Client Record Card</h1><span>Client since: ______________</span></div>' + row(box("Name", lines(1), 2), box("Date of birth", lines(1)))
            + row(box("Phone", lines(1)), box("Email", lines(1), 2)) + row(box("Address", lines(1), 2), box("How did you hear about us?", lines(1)))
            + '<div class="box" style="margin-bottom:5pt"><b>Health & allergies</b><div class="small" style="margin-top:3pt">☐ allergies ☐ sensitive skin / scalp ☐ pregnant ☐ medication ☐ skin condition ☐ recent treatments</div>' + lines(2) + '</div>'
            + two(box("Patch / skin test", lab("Date & product", 1) + lab("Result", 1)), box("Preferences", lines(3)))
            + '<div class="lbl">Visit history</div>' + tbl(["Date", "Service", "Products / colour formula", "Price", "Stylist"], ["11%", "20%", "", "10%", "13%"], 9, 24)
            + '<div class="small" style="margin-top:5pt">I confirm the details above are correct. Signature: ______________________  Date: __________</div></div>')
    colour = ('<div class="pg"><div class="sub"><h1>Colour Formula Record</h1><span>Client: ______________</span></div>' + row(box("Natural level", lines(1)), box("Grey %", lines(1)), box("Texture", lines(1)), box("Porosity", lines(1)))
              + tbl(["Date", "Roots formula", "Lengths formula", "Developer", "Time", "Result / notes"], ["11%", "20%", "20%", "11%", "8%", ""], 14, 30) + lab("Notes", 3) + '</div>')
    consult = ('<div class="pg"><div class="sub"><h1>Consultation Form</h1><span>Date: ______________</span></div>' + row(box("Client", lines(1), 2), box("Service requested", lines(1), 2))
               + two(lab("What would you like today?", 4), lab("What do you not want?", 4)) + two(lab("Daily routine & products used", 3), lab("Recent treatments or colour", 3))
               + '<div class="box" style="height:140pt;margin-bottom:5pt"><b>Inspiration / sketch</b></div>' + lab("Agreed plan & aftercare advice", 4) + '<div class="small" style="margin-top:4pt">Client signature: ______________________</div></div>')
    appts = ('<div class="pg"><div class="sub"><h1>Daily Appointments</h1><span>Date: ______________</span></div><table><tr><th style="width:11%">Time</th><th>Client</th><th style="width:22%">Service</th><th style="width:12%">Price</th><th style="width:10%">Paid</th></tr>'
             + "".join(f"<tr style='height:22pt'><td>{h}:{m}</td>" + "<td></td>" * 4 + "</tr>" for h in range(9, 19) for m in ("00", "30")) + '</table>' + row(box("Takings", lines(1)), box("Tips", lines(1)), box("Products sold", lines(1))) + '</div>')
    aftercare = ('<div class="pg"><div class="sub"><h1>Client Aftercare & Rebooking</h1><span></span></div>' + "".join('<div class="box" style="margin-bottom:6pt">' + row(box("Client", lines(1), 2), box("Service", lines(1)), box("Date", lines(1)))
                 + two(lab("Aftercare advice", 2), lab("Recommended products", 2)) + row(box("Next appointment", lines(1)), box("Rebooked ✓", lines(1))) + '</div>' for _ in range(3)) + '</div>')
    return [card, card, card, consult, colour, colour, appts, aftercare]

def bookclub():
    meet = ('<div class="pg"><div class="sub"><h1>Book Club Meeting</h1><span>Date: ______________</span></div>' + row(box("Book", lines(1), 2), box("Author", lines(1)))
            + row(box("Host & place", lines(1), 2), box("Chosen by", lines(1)), box("Attending", lines(1)))
            + '<div class="box" style="margin-bottom:5pt"><b>Discussion questions</b><div class="small" style="line-height:1.9;margin-top:3pt">1. What was your first impression, and did it change? · 2. Which character did you connect with most, and why? · 3. What scene stayed with you? · 4. What do you think the author wanted us to feel? · 5. Did the ending work? · 6. Would you recommend it, and to whom?</div></div>'
            + two(lab("Our own questions", 4), lab("Favourite quotes", 4)) + lab("What the group said", 6)
            + '<table><tr><th style="width:40%">Member</th><th style="text-align:center">Rating ☆☆☆☆☆</th></tr>' + "<tr style='height:18pt'><td></td><td></td></tr>" * 6 + '</table></div>')
    notes = ('<div class="pg"><div class="sub"><h1>My Reading Notes</h1><span>Book: ______________</span></div>' + row(box("Started", lines(1)), box("Finished", lines(1)), box("Pages", lines(1)))
             + two(box("Characters", lines(6)), box("Places & timeline", lines(6))) + lab("Thoughts as I read (page no.)", 8) + two(lab("Questions to bring", 4), lab("Quotes I loved", 4)) + '</div>')
    sched = ('<div class="pg"><div class="sub"><h1>Reading Schedule</h1><span>Year: ________</span></div>' + tbl(["Month", "Book & author", "Chosen by", "Host", "Meeting date", "Group rating"], ["9%", "", "14%", "14%", "13%", "13%"], 12, 30)
             + lab("Notes", 3) + '</div>')
    members = ('<div class="pg"><div class="sub"><h1>Members</h1><span></span></div>' + tbl(["Name", "Phone / email", "Favourite genres", "Can host?", "Birthday"], ["20%", "26%", "", "11%", "12%"], 14, 24)
               + two(box("Club rules & how we pick books", lines(6)), box("Snack & hosting rota", lines(6))) + '</div>')
    wish = ('<div class="pg"><div class="sub"><h1>Books to Consider</h1><span>Suggestions & votes</span></div>' + tbl(["Title & author", "Suggested by", "Genre", "Pages", "Votes", "Picked"], ["", "16%", "14%", "9%", "10%", "9%"], 22, 24)
            + two(lab("Books we loved most", 4), lab("Club outings & ideas", 4)) + '</div>')
    return [meet, meet, meet, sched, notes, notes, members, wish]

def chickens():
    eggs = ('<div class="pg"><div class="sub"><h1>Egg Log</h1><span>Month: ______________</span></div><table><tr><th style="width:10%">Day</th><th style="width:12%;text-align:center">Eggs</th><th>Notes</th><th style="width:10%">Day</th><th style="width:12%;text-align:center">Eggs</th><th>Notes</th></tr>'
            + "".join(f"<tr style='height:28pt'><td>{d}</td><td></td><td></td><td>{d + 16 if d + 16 <= 31 else ''}</td><td></td><td></td></tr>" for d in range(1, 17)) + '</table>'
            + row(box("Total this month", lines(1)), box("Best day", lines(1)), box("Eggs given / sold", lines(1)), box("Income", lines(1))) + lab("Notes", 3) + '</div>')
    flock = ('<div class="pg"><div class="sub"><h1>Meet the Flock</h1><span></span></div><div class="cols" style="flex-wrap:wrap">'
             + "".join('<div class="box" style="flex:0 0 47%;margin-bottom:6pt"><div class="cols"><div style="flex:0 0 70pt;height:70pt;border:1pt solid #ddd;border-radius:6pt"></div><div>' + lab("Name", 1) + lab("Breed", 1) + '</div></div>' + row(box("Hatched / got", lines(1)), box("Egg colour", lines(1))) + lab("Personality", 1) + lab("Notes", 2) + '</div>' for _ in range(6))
             + '</div></div>')
    health = ('<div class="pg"><div class="sub"><h1>Health Log</h1><span></span></div>' + tbl(["Date", "Hen", "Symptoms / issue", "Treatment", "Egg withdrawal until", "Outcome"], ["10%", "13%", "", "20%", "14%", "14%"], 12, 34)
              + two(box("Regular checks", items(["Mites & lice (monthly)", "Worming (every ____ months)", "Feet & beak", "Weight / crop", "Vent check", "Combs & wattles"])), box("Vet & supplies", lab("Poultry vet", 1) + lab("Phone", 1) + lab("Feed supplier", 1)))
              + lab("Notes", 7) + '</div>')
    care = ('<div class="pg"><div class="sub"><h1>Coop Chore Chart</h1><span>Week of: ______________</span></div><table><tr><th style="width:34%">Task</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in WD) + '</tr>'
            + "".join(f"<tr style='height:30pt'><td>{t}</td>" + "<td></td>" * 7 + "</tr>" for t in ["Let out & check everyone", "Fresh water", "Top up feed", "Collect eggs", "Scatter treats / greens", "Shut in at dusk", "Spot-clean coop", "Check run & fencing", "Clean waterer (weekly)", "Change bedding (weekly)", "Dust bath top-up", "", ""]) + '</table>'
            + two(box("Who's doing what", lines(6)), box("Holiday cover notes", lines(6))) + '</div>')
    costs = ('<div class="pg"><div class="sub"><h1>Feed & Costs</h1><span>Year: ________</span></div>' + tbl(["Date", "Item (feed, grit, bedding, treats)", "Qty", "Cost", "Where from"], ["11%", "", "9%", "11%", "18%"], 26, 24)
             + row(box("Total spent", lines(1)), box("Eggs this year", lines(1)), box("Cost per egg", lines(1)), box("Egg income", lines(1))) + '</div>')
    year = ('<div class="pg"><div class="sub"><h1>Egg Year at a Glance</h1><span>Year: ________</span></div><table><tr><th style="width:14%">Month</th><th style="width:12%;text-align:center">Eggs</th><th style="width:12%;text-align:center">Hens laying</th><th>Moult, weather & notes</th></tr>'
            + "".join(f"<tr style='height:44pt'><td>{m}</td><td></td><td></td><td></td></tr>" for m in ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]) + '</table>'
            + row(box("Total eggs", lines(1)), box("Best month", lines(1)), box("Average per hen", lines(1))) + '</div>')
    return [flock, eggs, eggs, year, care, health, costs, eggs]

PRODUCTS = [("Date-Night-Planner", "#d6336c", "#fff0f6", datenight), ("Guest-Welcome-Book", "#1c7ed6", "#e7f5ff", welcome), ("Salon-Client-Record-Cards", "#9c36b5", "#f8f0fc", salon),
            ("Book-Club-Planner", "#5c940d", "#f4fce3", bookclub), ("Backyard-Chicken-Journal", "#e67700", "#fff9db", chickens)]
