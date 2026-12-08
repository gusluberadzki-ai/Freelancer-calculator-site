# Round 28 printables. exec()'d by build_round.py, so lines/chks are in scope.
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

def allergy():
    prof = ('<div class="pg"><div class="sub"><h1>Food Allergy Profile</h1><span>Updated: ______________</span></div><div style="display:flex;gap:10pt"><div class="box" style="width:120pt;height:130pt;text-align:center;color:#bbb;font-size:9pt">photo</div><div style="flex:1">'
            + row(box("Name", lines(1)), box("Date of birth", lines(1))) + row(box("Weight", lines(1)), box("School / nursery", lines(1))) + '</div></div>'
            + box("Allergies", tbl(["Allergen", "Type of reaction", "Severity (mild / severe)", "Since"], ["26%", "", "22%", "14%"], 6, 24), extra="flex:none")
            + two(box("Emergency medicine", lab("Auto-injector brand & dose", 1) + lab("Antihistamine & dose", 1) + lab("Inhaler", 1) + lab("Where it's kept", 1)), box("Doctors", lab("GP / paediatrician", 1) + lab("Allergy clinic", 1) + lab("Phone", 1) + lab("Hospital", 1)))
            + two(box("Emergency contacts", lab("1.", 1) + lab("2.", 1) + lab("3.", 1)), box("Other conditions (asthma, eczema)", lines(5))) + '</div>')
    plan = ('<div class="pg"><div class="sub"><h1>Emergency Action Plan</h1><span>Name: ______________</span></div><div class="small">Keep a copy with the medicine, at school and in the car. Follow your doctor\'s written plan if it differs.</div>'
            + two(box("Mild to moderate reaction", items(["Swollen lips, face or eyes", "Hives or itchy skin", "Tingling mouth", "Tummy pain or vomiting", ""]) + lab("What to do", 4)),
                  box("Severe reaction (anaphylaxis)", items(["Difficult or noisy breathing", "Swollen tongue / throat", "Hoarse voice, wheeze or cough", "Pale, floppy, dizzy or collapsed", ""]) + lab("What to do", 4)))
            + box("Steps in an emergency", "".join(f'<div style="display:flex;gap:8pt;align-items:flex-end;margin-top:7pt"><b style="font-size:13pt;color:var(--c)">{i}</b><div style="flex:1;border-bottom:1pt solid #ccc;height:16pt"></div></div>' for i in range(1, 7)), extra="flex:none")
            + row(box("Emergency number", lines(1)), box("Parent phone", lines(1)), box("Doctor phone", lines(1))) + lab("Notes from the doctor", 10) + '</div>')
    safe = ('<div class="pg"><div class="sub"><h1>Safe Foods & Brands</h1><span></span></div><div class="small">Recipes change. Re-check labels every time you buy.</div>'
            + tbl(["Food / product", "Brand", "Label checked on", "Safe ✓", "Where to buy", "Notes"], ["24%", "16%", "14%", "8%", "15%", ""], 27, 22) + '</div>')
    out = ('<div class="pg"><div class="sub"><h1>Eating Out Log</h1><span></span></div><div class="small">Restaurants, cafés and friends\' houses: what worked and what to ask next time.</div>'
           + tbl(["Date", "Place", "What we ate", "Staff aware? ✓", "Safe? ✓ ✗", "Would go back?"], ["11%", "20%", "", "12%", "10%", "12%"], 16, 30)
           + box("Questions to ask", items(["Does this contain ____ or may contain traces?", "Can it be cooked on clean surfaces / separate oil?", "Can I see the allergen menu?", "Is the chef told about the allergy?"]), extra="flex:none") + '</div>')
    log = ('<div class="pg"><div class="sub"><h1>Reaction Log</h1><span></span></div><div class="small">Write down every reaction, however small. Bring this to allergy appointments.</div>'
           + "".join(f'<div class="box" style="margin-top:6pt"><div style="display:flex;justify-content:space-between"><b>Reaction</b><span class="small">Date & time: ____________  Where: ____________</span></div><div class="cols"><div>{lab("Food eaten / suspected cause", 2)}</div><div>{lab("Symptoms & how fast", 2)}</div></div><div class="cols"><div>{lab("Treatment given", 3)}</div><div>{lab("Outcome / follow-up", 3)}</div></div></div>' for _ in range(4)) + '</div>')
    school = ('<div class="pg"><div class="sub"><h1>School & Childcare Plan</h1><span>Year / class: ______</span></div>' + two(box("Key people", lab("Class teacher", 1) + lab("Trained to use auto-injector", 2) + lab("School nurse / first aider", 1)), box("Medicine at school", lab("Where it's kept", 1) + lab("Spare in", 1) + lab("Expiry", 1) + lab("Goes on trips with", 1)))
              + two(box("Lunch plan", items(["Packed lunch from home", "School meals with allergy menu", "Sits at a safe table", "Hand washing before eating", ""])), box("Parties, cooking & trips", items(["Tell me before class parties", "Safe treat box in class", "Cooking lessons: check ingredients", "Trip forms mention allergy", ""])))
              + tbl(["Date", "Spoke to", "About", "Agreed"], ["12%", "18%", "28%", ""], 8, 26) + lab("Other notes", 7) + '</div>')
    meds = ('<div class="pg"><div class="sub"><h1>Medicine Expiry & Label Checks</h1><span></span></div>' + box("Medicine expiry tracker", tbl(["Medicine", "Where kept", "Expires", "Reminder set ✓", "Replaced on"], ["26%", "20%", "14%", "14%", ""], 9, 24), extra="flex:none")
            + two(box("Label reading checklist", items(["Read the full ingredients list", "Check 'may contain' warnings", "Look for other names for the allergen", "Check every time, not just the first time", "If in doubt, leave it out", ""])), box("Other names to watch for", lines(7)))
            + lab("Questions for the next allergy appointment", 10) + '</div>')
    week = ('<div class="pg"><div class="sub"><h1>Safe Meal Planner</h1><span>Week of: ______</span></div><table><tr><th style="width:14%">Day</th><th>Breakfast</th><th>Lunch / packed lunch</th><th>Dinner</th><th>Snacks</th></tr>'
            + "".join(f"<tr style='height:62pt'><td><b>{d}</b></td><td></td><td></td><td></td><td></td></tr>" for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]) + '</table>'
            + two(box("Shopping list", lines(7)), box("Safe swaps to try", lines(7))) + '</div>')
    return [prof, plan, safe, out, log, school, meds, week]

def science():
    me = ('<div class="pg"><div class="sub"><h1>My Science Journal</h1><span>Scientist: ______________</span></div>' + row(box("Age", lines(1)), box("Started", lines(1)), box("Lab partner", lines(1)))
          + two(box("My favourite science", items(["Space", "Animals", "Plants", "Chemistry", "Electricity", "Weather", "Rocks", "The human body"])), box("Draw yourself as a scientist", '<div style="height:150pt"></div>'))
          + box("Lab safety rules", items(["Ask a grown-up before starting", "Wear goggles when told to", "Never taste experiments", "Wash hands afterwards", "Clean up when finished", "Tell a grown-up if something spills"]), extra="flex:none")
          + lab("Questions I wonder about", 10) + '</div>')
    def exp():
        return ('<div class="pg"><div class="sub"><h1>Experiment</h1><span>Date: ______________</span></div>' + box("Experiment name", lines(1), extra="flex:none") + box("My question", lines(2), extra="flex:none")
                + box("I think this will happen because… (hypothesis)", lines(2), extra="flex:none") + two(box("I need", items(["", "", "", "", "", ""])), box("What I did (steps)", "".join(f'<div style="display:flex;gap:6pt;align-items:flex-end;margin-top:6pt"><b>{i}.</b><div style="flex:1;border-bottom:1pt solid #ccc;height:14pt"></div></div>' for i in range(1, 7))))
                + two(box("What I saw (draw it)", '<div style="height:120pt"></div>'), box("Results", tbl(["Try", "What happened"], ["22%", ""], 4, 22)))
                + lab("What I found out (conclusion)", 3) + row(box("Was I right?", '<div class="small" style="margin-top:4pt">☐ Yes ☐ No ☐ Partly</div>'), box("Fun rating", '<div style="font-size:15pt;margin-top:2pt">☆ ☆ ☆ ☆ ☆</div>'), box("Next time I'll try", lines(1), 2)) + '</div>')
    obs = ('<div class="pg"><div class="sub"><h1>Nature Observations</h1><span></span></div>' + "".join(f'<div class="box" style="flex:1;margin-top:6pt;display:flex;flex-direction:column"><div style="display:flex;justify-content:space-between"><b>I spotted…</b><span class="small">Date: ______  Weather: ☀ ⛅ 🌧 ❄  Where: ________</span></div><div style="display:flex;gap:10pt;flex:1"><div style="flex:1;border:1pt dashed #ccc;border-radius:6pt;margin-top:6pt"></div><div style="width:45%">{lab("What it looks like", 3)}{lab("What it was doing", 3)}</div></div></div>' for _ in range(3)) + '</div>')
    words = ('<div class="pg"><div class="sub"><h1>Science Words</h1><span></span></div><div class="small">Write new words you learn and what they mean, then draw a tiny picture.</div>'
             + tbl(["Word", "What it means", "Picture"], ["22%", "", "18%"], 15, 40) + '</div>')
    wish = ('<div class="pg"><div class="sub"><h1>Experiments I Want to Try</h1><span></span></div>' + tbl(["Experiment idea", "What I need", "Done ✓", "Stars"], ["38%", "", "10%", "14%"], 18, 28)
            + two(box("Science I saw on TV / books / trips", lines(6)), box("Big questions for a grown-up", lines(6))) + '</div>')
    return [me, exp(), exp(), exp(), exp(), obs, words, wish]

def house():
    money = ('<div class="pg"><div class="sub"><h1>Home Buying Budget</h1><span>Started: ______________</span></div>' + row(box("Savings for deposit", lines(1)), box("Mortgage agreed in principle", lines(1)), box("Max price", lines(1)))
             + row(box("Lender / broker", lines(1)), box("Rate & term", lines(1)), box("Monthly payment", lines(1)))
             + box("Buying costs", tbl(["Cost", "Estimate", "Actual", "Paid ✓"], ["40%", "20%", "20%", ""], 1, 0).replace("<tr style='height:0pt'><td></td><td></td><td></td><td></td></tr>", "")
                   .replace("</table>", "".join(f"<tr style='height:21pt'><td>{c}</td><td></td><td></td><td></td></tr>" for c in ["Deposit", "Property / stamp tax", "Solicitor / conveyancer", "Survey", "Mortgage fees", "Broker fee", "Searches", "Removals", "Furniture & repairs", "Other", "Total"]) + "</table>"), extra="flex:none")
             + two(box("Monthly costs after moving", tbl(["Item", "Per month"], ["60%", ""], 10, 18)), box("Notes", lines(11))) + '</div>')
    wants = ('<div class="pg"><div class="sub"><h1>What We\'re Looking For</h1><span></span></div>' + row(box("Must-haves", items(["Bedrooms: ____", "Garden / outdoor space", "Parking", "", "", "", ""])), box("Nice to have", items(["", "", "", "", "", "", ""])), box("Deal breakers", items(["", "", "", "", "", "", ""])))
             + box("Areas we're considering", tbl(["Area", "Typical price", "Commute", "Schools", "Shops & transport", "Feel"], ["20%", "15%", "13%", "13%", "", "12%"], 6, 24), extra="flex:none")
             + two(box("Check the area", items(["Visit at night and at rush hour", "Flood risk", "Crime stats", "Planned building nearby", "Broadband speed", "Noise (roads, flight paths)", "Parking at evenings"])), box("Agents registered with", tbl(["Agent", "Contact"], ["50%", ""], 6, 20)))
             + lab("Notes", 5) + '</div>')
    def view():
        rooms = ["Kitchen", "Living room", "Bedroom 1", "Bedroom 2", "Bedroom 3", "Bathroom", "Garden", "Storage / loft"]
        return ('<div class="pg"><div class="sub"><h1>Viewing Scorecard</h1><span>Viewing date: ______</span></div>' + row(box("Address", lines(1), 3), box("Asking price", lines(1)))
                + row(box("Agent", lines(1)), box("Tenure / lease years", lines(1)), box("Council tax / fees", lines(1)), box("Energy rating", lines(1)))
                + two(box("Rooms", '<table>' + "".join(f"<tr style='height:17pt'><td style='width:42%'>{r_}</td><td>1 2 3 4 5</td><td></td></tr>" for r_ in rooms) + '</table>'),
                      box("Check while you're there", items(["Damp, mould or smells", "Cracks in walls / ceilings", "Windows & doors", "Boiler age & service", "Water pressure", "Roof & gutters", "Phone signal", "Light & which way it faces"])))
                + two(lab("Things we loved", 4), lab("Worries / work needed", 4)) + two(lab("Questions to follow up", 3), box("Overall", '<div style="font-size:15pt;margin-top:3pt">☆ ☆ ☆ ☆ ☆</div>' + lab("Offer we'd make", 1))) + box("Floor plan sketch", "") + '</div>')
    qs = ('<div class="pg"><div class="sub"><h1>Questions to Ask</h1><span></span></div>' + two(box("Ask the agent / seller", items(["Why are they selling?", "How long has it been on the market?", "Any offers so far?", "Is there a chain?", "What's included in the sale?", "How old are the boiler and roof?", "Any work done (and paperwork)?", "Any disputes with neighbours?", "How much are the bills?", "When do they want to move?"])),
                                                                                         box("Ask yourself", items(["Can we afford it if rates rise?", "Does it meet our must-haves?", "Commute on a bad day?", "Room to grow?", "Would we still love it in 5 years?", "What would we change, and the cost?", "Is the price fair vs sold prices?", "Resale appeal?", "", ""])))
          + lab("Answers & notes", 14) + '</div>')
    comp = ('<div class="pg"><div class="sub"><h1>Compare Properties</h1><span></span></div><table><tr><th style="width:22%"></th><th>Home 1</th><th>Home 2</th><th>Home 3</th><th>Home 4</th></tr>'
            + "".join(f"<tr style='height:35pt'><td><b>{c}</b></td><td></td><td></td><td></td><td></td></tr>" for c in ["Address", "Price", "Bedrooms", "Size", "Garden", "Parking", "Condition", "Work needed (cost)", "Commute", "Schools", "Running costs", "Score / 5", "Offer?"]) + '</table>'
            + lab("Our decision and why", 9) + '</div>')
    prog = ('<div class="pg"><div class="sub"><h1>Offer to Keys Tracker</h1><span></span></div>' + box("Offers made", tbl(["Date", "Property", "Offer", "Response", "Final"], ["12%", "34%", "15%", "", "15%"], 4, 22), extra="flex:none")
            + '<table style="margin-top:6pt"><tr><th style="width:44%">Step</th><th style="width:14%">Target</th><th style="width:14%">Done</th><th>Notes</th></tr>'
            + "".join(f"<tr style='height:26pt'><td>☐ {s_}</td><td></td><td></td><td></td></tr>" for s_ in ["Offer accepted", "Solicitor instructed", "Mortgage application sent", "Survey booked", "Survey results back", "Mortgage offer received", "Searches back", "Contract & questions reviewed", "Buildings insurance arranged", "Exchange of contracts", "Removals booked", "Completion day", "Keys collected!"]) + '</table>'
            + lab("Notes", 7) + '</div>')
    contacts = ('<div class="pg"><div class="sub"><h1>Contacts & Moving Day</h1><span></span></div>' + tbl(["Who", "Name / company", "Phone", "Email", "Ref no."], ["20%", "24%", "16%", "", "13%"], 1, 0).replace("<tr style='height:0pt'><td></td><td></td><td></td><td></td><td></td></tr>", "")
                .replace("</table>", "".join(f"<tr style='height:28pt'><td>{c}</td><td></td><td></td><td></td><td></td></tr>" for c in ["Estate agent", "Seller's agent", "Mortgage broker", "Lender", "Solicitor", "Surveyor", "Removals", "Insurance", ""]) + "</table>")
                + two(box("Tell them you've moved", items(["Bank", "Employer", "Doctor & dentist", "Council", "Car / licence", "Post redirect", "Insurance", "Subscriptions"])), box("Moving day", items(["Meter readings", "Keys for every door", "Bins & recycling day", "Wifi set up", "Kettle & first-night box", "Check the house is empty", "", ""])))
                + lab("Notes", 8) + '</div>')
    return [money, wants, view(), view(), view(), qs, comp, prog, contacts]

def sewing():
    meas = ('<div class="pg"><div class="sub"><h1>My Measurements</h1><span></span></div><div class="small">Measure over underwear, keep the tape snug but not tight, and re-measure every few months.</div>'
            + '<table style="margin-top:6pt"><tr><th style="width:30%">Measurement</th><th>Date: ____</th><th>Date: ____</th><th>Date: ____</th><th>Date: ____</th></tr>'
            + "".join(f"<tr style='height:24pt'><td>{m}</td><td></td><td></td><td></td><td></td></tr>" for m in ["Height", "Bust / chest", "High bust", "Under bust", "Waist", "High hip", "Hip", "Shoulder width", "Back width", "Arm length", "Bicep", "Wrist", "Neck", "Nape to waist", "Inside leg", "Thigh", "Rise", "Dress size used"]) + '</table>'
            + two(box("Usual adjustments", items(["Full bust", "Sway back", "Shorten bodice", "Lengthen legs", "Broad shoulders", ""])), box("Notes", lines(6))) + '</div>')
    stash = ('<div class="pg"><div class="sub"><h1>Fabric Stash</h1><span></span></div>' + tbl(["Swatch", "Fabric & fibre", "Colour / print", "Width", "Length", "Bought (where, price)", "Pre-washed ✓", "Earmarked for"], ["9%", "18%", "13%", "8%", "8%", "17%", "9%", ""], 18, 38) + '</div>')
    pats = ('<div class="pg"><div class="sub"><h1>Pattern Library</h1><span></span></div>' + tbl(["Pattern / company", "No.", "Garment", "Sizes", "Fabric needed", "Made ✓", "Rating", "Notes"], ["20%", "8%", "14%", "9%", "14%", "8%", "9%", ""], 25, 26) + '</div>')
    def proj():
        return ('<div class="pg"><div class="sub"><h1>Sewing Project</h1><span>Started: ______  Finished: ______</span></div><div style="display:flex;gap:10pt"><div style="flex:1">'
                + row(box("Project", lines(1))) + row(box("Pattern", lines(1)), box("Size", lines(1))) + row(box("For", lines(1)), box("Deadline", lines(1))) + '</div><div class="box" style="width:120pt;text-align:center;color:#bbb;font-size:9pt">fabric swatch</div></div>'
                + two(box("Fabric & notions", items(["Main fabric: ______ m", "Lining: ______ m", "Interfacing", "Thread", "Zip / buttons", "Elastic", "Bias binding", ""])), box("Alterations made", lines(8)))
                + box("Steps", "".join(f'<div class="chk"><i></i><div style="flex:1;border-bottom:1pt solid #ccc;height:13pt"></div></div>' for _ in range(9)), extra="flex:none")
                + two(box("Finished photo", '<div style="height:110pt"></div>'), box("Cost & time", lab("Materials cost", 1) + lab("Hours", 1) + lab("Would I make it again?", 1) + lab("Next time", 1))) + '</div>')
    queue = ('<div class="pg"><div class="sub"><h1>Project Queue & Wishlist</h1><span></span></div>' + tbl(["Project idea", "Pattern", "Fabric (stash / buy)", "For / occasion", "Priority", "Done ✓"], ["24%", "18%", "18%", "", "10%", "9%"], 18, 26)
             + two(box("Skills to learn", items(["Invisible zip", "Buttonholes", "French seams", "Set-in sleeves", "Fitting a muslin", "Pattern drafting", "", ""])), box("Inspiration", lines(8))) + '</div>')
    shop = ('<div class="pg"><div class="sub"><h1>Supplies & Shopping</h1><span></span></div>' + two(box("Notions to stock", items(["Thread: black, white, navy", "Machine needles", "Hand needles", "Pins", "Interfacing", "Elastic", "Zips", "Bias binding", "Buttons", "Chalk / marking pen", "Seam ripper", "Overlocker thread"])),
                                                                                                    box("Machine care", lab("Machine & model", 1) + lab("Last service", 1) + lab("Needle changed", 1) + lab("Overlocker", 1) + lab("Settings I use", 4)))
            + tbl(["To buy", "For project", "Shop", "Price", "Got ✓"], ["30%", "22%", "18%", "12%", ""], 15, 22) + '</div>')
    return [meas, stash, pats, proj(), proj(), proj(), queue, shop]

def declutter():
    tasks = ["Junk drawer", "Fridge", "Spices & pantry", "Mugs & cups", "Plastic tubs", "Bathroom cabinet", "Towels & bedding", "Shoes", "Coats & bags", "Socks & underwear", "Wardrobe: tops", "Wardrobe: bottoms",
             "Bedside tables", "Books", "Paperwork pile", "Old cables & chargers", "Phone photos", "Email inbox", "Makeup & toiletries", "Cleaning cupboard", "Kids' toys", "Crafts & hobbies", "Under the bed", "Car",
             "Garage / shed", "Kitchen gadgets", "Sentimental box", "Decorations", "Entryway", "Celebrate!"]
    challenge = ('<div class="pg"><div class="sub"><h1>30-Day Declutter Challenge</h1><span>Start date: ______</span></div><div class="small">One small area a day, 15 to 30 minutes. Tick it off and write how many things left the house.</div>'
                 + '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6pt;margin-top:8pt;flex:1">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-between"><div><b style="color:var(--c)">Day {i + 1}</b><div style="font-size:9pt">{t}</div></div><div class="small">☐ done · items: ___</div></div>' for i, t in enumerate(tasks)) + '</div>'
                 + row(box("Total items gone", lines(1)), box("Reward when I finish", lines(1), 2)) + '</div>')
    rooms = {"Kitchen": ["Worktops cleared", "Duplicate utensils", "Out-of-date food", "Unused appliances", "Odd containers", "Under the sink"], "Bedroom": ["Clothes not worn in a year", "Bedside clutter", "Under the bed", "Spare bedding", "Old chargers", "Dressing table"],
             "Bathroom": ["Expired medicines", "Old toiletries", "Samples", "Worn towels", "Hair tools", "Cleaning products"], "Living room": ["Magazines & papers", "DVDs & games", "Cushions & throws", "Ornaments", "Remote & cable mess", "Toys"],
             "Wardrobe": ["Doesn't fit", "Damaged / stained", "Never worn", "Shoes & bags", "Hangers", "Out-of-season storage"], "Garage / storage": ["Broken tools", "Old paint", "Unused sports kit", "Boxes never unpacked", "Garden stuff", "Car boot"]}
    room_check = ('<div class="pg"><div class="sub"><h1>Room-by-Room Checklist</h1><span></span></div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6pt;flex:1">'
                  + "".join(f'<div class="box"><b>{k}</b>{items(v + ["", ""])}</div>' for k, v in rooms.items()) + '</div></div>')
    def room():
        return ('<div class="pg"><div class="sub"><h1>Room Plan</h1><span>Date: ______</span></div>' + row(box("Room / area", lines(1), 2), box("Time set aside", lines(1))) + box("How I want it to feel", lines(2), extra="flex:none")
                + '<table style="margin-top:6pt"><tr><th>Keep</th><th>Donate</th><th>Sell</th><th>Recycle / bin</th></tr>' + "<tr style='height:21pt'><td></td><td></td><td></td><td></td></tr>" * 16 + '</table>'
                + two(box("Storage I need", lines(4)), box("Before → after notes", lines(4))) + row(box("Items gone", lines(1)), box("Time spent", lines(1)), box("Feels", '<div style="font-size:15pt;margin-top:2pt">😫 😐 🙂 😄</div>')) + '</div>')
    sell = ('<div class="pg"><div class="sub"><h1>Donate & Sell Log</h1><span></span></div>' + tbl(["Item", "Donate / sell", "Where (charity, app, market)", "Listed for", "Sold for", "Gone ✓"], ["26%", "12%", "22%", "12%", "12%", ""], 22, 24)
            + row(box("Total raised", lines(1)), box("Bags donated", lines(1)), box("What I'll do with the money", lines(1), 2)) + '</div>')
    paper = ('<div class="pg"><div class="sub"><h1>Paperwork & Digital Declutter</h1><span></span></div>' + two(box("Paperwork: keep", items(["ID & certificates", "Property & tenancy", "Pensions & investments", "Tax records (local rules)", "Insurance policies", "Warranties still valid", "Medical records", ""])),
                                                                                                        box("Paperwork: shred / recycle", items(["Old bank statements (check rules)", "Expired warranties", "Old utility bills", "Manuals (find online)", "Old payslips beyond needed", "Junk mail & flyers", "Expired policies", ""])))
             + two(box("Digital declutter", items(["Unsubscribe from emails", "Delete unused apps", "Back up and sort photos", "Clear downloads folder", "Cancel unused subscriptions", "Change passwords / password manager", "Tidy desktop", ""])), box("Subscriptions cancelled", tbl(["Service", "Saved / month"], ["60%", ""], 7, 18)))
             + lab("Notes", 11) + '</div>')
    keep = ('<div class="pg"><div class="sub"><h1>Keep It Tidy Routine</h1><span></span></div>' + two(box("Every day (10 minutes)", items(["Make the bed", "Clear the kitchen worktops", "Put things back where they live", "Open post & bin junk mail", "Reset the living room", "Dishes done", ""])),
                                                                                                    box("Every week", items(["Laundry put away", "Fridge check", "Empty bins", "Paper pile sorted", "One drawer or shelf", "Car tidy", ""])))
            + two(box("Every month", items(["Donation bag out", "Bathroom cabinet", "Inbox to zero", "Kids' toy rotation", "Freezer check", "", ""])), box("Every season", items(["Swap wardrobes", "Garage / shed", "Decorations sorted", "Paperwork filed", "Deep clean one room", "", ""])))
            + box("One in, one out rules", lines(4), extra="flex:none") + lab("My notes", 10) + '</div>')
    return [challenge, room_check, room(), room(), sell, paper, keep]

PRODUCTS = [("Food-Allergy-Binder", "#c2255c", "#fff0f6", allergy), ("Kids-Science-Journal", "#1098ad", "#e3fafc", science), ("House-Viewing-Binder", "#364fc7", "#edf2ff", house),
            ("Sewing-Project-Planner", "#ae3ec9", "#f8f0fc", sewing), ("Declutter-Planner", "#e8590c", "#fff4e6", declutter)]
