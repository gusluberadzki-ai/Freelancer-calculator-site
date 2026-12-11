# Round 31 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(31)
def pg(t, right, body, extra=""): return f'<div class="pg"><div class="sub"><h1>{t}</h1><span>{right}</span></div>{body}</div>'
def ft(html): return html.replace("<table>", '<table style="flex:1">', 1).replace('<table style="table-layout:fixed;margin:6pt auto 0">', '<table style="table-layout:fixed;margin:6pt auto 0;flex:1">', 1)
def flines(t): return box(t, lines(45), extra="overflow:hidden;min-height:0;margin-bottom:0")
def frow(*bs): return '<div class="cols" style="flex:1;min-height:0;margin-bottom:5pt">' + "".join(bs) + '</div>'
def fbox(t, n=45): return box(t, lines(n), extra="overflow:hidden;min-height:0;margin-bottom:0")

def ltbl(heads, widths, labels, h=22, flex=False):
    t = tbl(heads, widths, 0, 0).replace("</table>", "".join(f"<tr style='height:{h}pt'><td>{x}</td>" + "<td></td>" * (len(heads) - 1) + "</tr>" for x in labels) + "</table>")
    return ft(t) if flex else t
def fill(t="Notes"): return f'<div class="lbl">{t}</div><div style="flex:1;overflow:hidden;min-height:0">' + lines(30) + '</div>'
def note(t): return f'<div class="small" style="margin:2pt 0 4pt">{t}</div>'

# 1. Birth plan & hospital bag
def birth():
    p1 = pg("Birth Plan", "Due date: ______________", row(box("My name", lines(1)), box("Hospital / birth centre", lines(1)), box("Midwife / doctor", lines(1)))
            + row(box("Birth partner(s)", lines(2)), box("Phone numbers", lines(2)), box("Allergies & medical notes", lines(2)))
            + note("A birth plan is a wish list to share with your midwife or doctor. Things can change on the day, and that's OK.")
            + two(box("The room", items(["Lights dimmed", "My own music", "Own clothes / pillow", "Quiet voices", "Photos / video OK", "Students present OK", ""])),
                  box("During labour", items(["Free to move and change position", "Birth ball / mat", "Water or birth pool", "Eat and drink if I can", "Monitoring kept to a minimum if safe", ""])))
            + box("Pain relief", '<div class="small" style="margin:2pt 0 3pt">Tick yes, maybe or no.</div>' + ltbl(["Option", "Yes", "Maybe", "No", "Notes"], ["30%", "9%", "9%", "9%", ""], ["Breathing & relaxation", "Massage / hypnobirthing", "TENS machine", "Water", "Gas and air", "Opioid injection", "Epidural", "Please offer only if I ask"], 24, True), extra="display:flex;flex-direction:column;min-height:0"))
    p2 = pg("Birth Plan", "Birth & after", two(box("Pushing & birth", items(["Follow my body's urge to push", "Coached pushing", "Mirror to see the head", "Partner to announce the sex", "Partner to cut the cord", "Delayed cord clamping", ""])),
                                                  box("Straight after", items(["Skin-to-skin right away", "Baby placed on my chest", "Quiet first hour together", "Placenta: natural delivery", "Placenta: injection to speed it up", "Keep the placenta", ""])))
            + two(box("If I need a caesarean", items(["Partner with me", "Screen lowered to see baby", "Music in theatre", "Skin-to-skin in theatre", "Partner does skin-to-skin if I can't", ""])),
                  box("Baby", items(["Breastfeeding", "Bottle feeding", "Combination", "Vitamin K (talk to my midwife)", "Hold off on first bath", "Partner present for all checks", ""])))
            + flines("Anything else my team should know"))
    bag = pg("Hospital Bag", "Pack by 36 weeks", row(box("For me", items(["Birth plan & notes", "Loose nightie / T-shirt", "Dressing gown & slippers", "Socks", "Big comfy knickers", "Maternity pads", "Nursing bras & pads", "Toiletries & lip balm", "Hair ties", "Phone charger (long cable)", "Snacks & drinks", "Going-home clothes", "", ""])),
                                                     box("For baby", items(["Sleepsuits ×4", "Vests ×4", "Hat", "Socks / scratch mitts", "Nappies (newborn)", "Wipes / cotton wool", "Muslins", "Blanket", "Car seat (fitted!)", "Going-home outfit", "Formula & bottles (if using)", "", "", ""])))
          + row(box("For my birth partner", items(["Snacks & water bottle", "Change of clothes", "Toiletries", "Camera / phone", "Coins / parking app", "Pillow", "Something to read", ""])),
                box("Documents & extras", items(["Maternity notes", "ID & insurance card", "Hospital directions", "Eye mask & earplugs", "Pen", "Small cash", "", ""])))
          + fbox("Last-minute grab list (things you use daily)"))
    contacts = pg("Contacts", "", ltbl(["Who", "Name", "Phone", "Call when"], ["22%", "28%", "22%", ""], ["Maternity unit", "Midwife", "Doctor", "Birth partner", "Back-up partner", "Childcare for older kids", "Pet care", "Taxi", "Work (me)", "Work (partner)"], 26)
                  + box("Who to tell when baby arrives", ft(tbl(["Name", "Phone", "Told ✓"], ["40%", "", "12%"], 14, 22)), extra="display:flex;flex-direction:column;min-height:0;margin-top:6pt"))
    timer = pg("Contraction Timer", "Date: ______", note("Time from the start of one contraction to the start of the next. Call your maternity unit when they told you to (often 3–4 in 10 minutes, lasting about a minute).")
               + ft(tbl(["Start", "End", "Length (sec)", "Minutes apart", "Strength 1–10", "Notes (waters, show, position)"], ["11%", "11%", "12%", "12%", "12%", ""], 26, 22)))
    def feeds():
        return pg("Feeding & Nappies", "Date: ______", ft(tbl(["Time", "Breast L / R", "Mins or ml", "Wet", "Dirty", "Notes (sleep, cluster feeding, colour)"], ["11%", "13%", "12%", "8%", "8%", ""], 24, 22))
                  + row(box("Total feeds", lines(1)), box("Wet nappies", lines(1)), box("Dirty nappies", lines(1))))
    post = pg("Postnatal Plan", "", two(box("Visitors", tbl(["Who", "When"], ["55%", ""], 7, 20)), box("Meals & help offered", tbl(["Who", "What"], ["40%", ""], 7, 20)))
              + two(box("Recovery checks", items(["Midwife visit", "Health visitor visit", "6-week check (me)", "6–8 week check (baby)", "Register the birth", ""])), box("How I'm feeling", lines(6)))
              + frow(fbox("Questions for the midwife"), fbox("First days memories")))
    return [p1, p2, bag, contacts, timer, feeds(), feeds(), post]

# 2. Sight words workbook
SW = ["the", "and", "a", "to", "is", "in", "it", "you", "of", "he", "she", "we", "me", "my", "can", "see", "look", "up", "go", "said",
      "here", "for", "not", "was", "are", "they", "have", "this", "what", "with", "like", "come", "play", "on", "at", "big", "little", "down", "jump", "yes"]
TRC = "color:#d0d0d0;font-weight:700;letter-spacing:.06em"
def sight():
    intro = pg("Sight Words", "40 first words", '<div class="box" style="font-size:9.5pt;line-height:1.6;flex:none"><b>For grown-ups</b><br>Sight words are the little words that turn up everywhere in early reading. '
               + 'Do one page at a time: read the word together, trace it, write it, then find it in a book. Colour the star once your child reads it without help. Laminate pages to reuse with a dry-wipe pen.</div>'
               + '<div class="lbl">My words: colour the star when you know it</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:5pt;flex:1">'
               + "".join(f'<div class="box" style="display:flex;align-items:center;justify-content:space-between;padding:4pt 8pt"><span style="font-size:15pt;font-weight:700">{w}</span><span style="font-size:16pt;color:#fff;-webkit-text-stroke:1pt #999">★</span></div>' for w in SW) + '</div>'
               + '<div class="small" style="margin-top:6pt">Name: ______________________</div>')
    def wordbox(w):
        return (f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:6pt"><div style="display:flex;align-items:center;justify-content:space-between">'
                f'<span style="font-size:38pt;font-weight:800;color:var(--c);line-height:1.1">{w}</span><span class="small">Read it ☐ &nbsp; Know it <span style="font-size:14pt;color:#fff;-webkit-text-stroke:1pt #999">★</span></span></div>'
                f'<div style="display:flex;gap:24pt;align-items:center;border-bottom:1pt dashed #ccc;flex:1"><span class="small" style="width:34pt">Trace</span>' + "".join(f'<span style="font-size:30pt;{TRC}">{w}</span>' for _ in range(3 if len(w) <= 4 else 2)) + '</div>'
                '<div style="display:flex;align-items:center;border-bottom:1pt dashed #ccc;flex:1"><span class="small" style="width:34pt">Write</span></div>'
                '<div style="display:flex;align-items:flex-end;border-bottom:1pt solid #ddd;flex:.7"><span class="small">Say a sentence with it, or find it in a book ✓</span></div></div>')
    words = [pg("Trace & Write", f"Words {i + 1}–{i + 4}", "".join(wordbox(w) for w in SW[i:i + 4])) for i in range(0, 40, 4)]
    def circle(ws, seed):
        _r.seed(seed); rows = []
        for w in ws:
            pool = [x for x in SW if x != w and abs(len(x) - len(w)) <= 1]; pool = pool if len(pool) >= 4 else [x for x in SW if x != w]; opts = _r.sample(pool, 4) + [w, w]; _r.shuffle(opts)
            rows.append(f'<div style="display:flex;align-items:center;gap:10pt;flex:1;border-bottom:.7pt solid #e0e0e0"><span style="width:70pt;font-size:16pt;font-weight:800;color:var(--c)">{w}</span>'
                        + "".join(f'<span style="flex:1;text-align:center;font-size:17pt">{o}</span>' for o in opts) + '</div>')
        return pg("Find & Circle", "Circle the word every time you see it", "".join(rows))
    finds = [circle(SW[0:14], 1), circle(SW[14:28], 2), circle(SW[28:40], 3)]
    def bingo(seed):
        _r.seed(seed); ws = _r.sample(SW, 16)
        return ('<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:8pt"><b style="color:var(--c);font-size:14pt">Sight Word Bingo</b><div style="display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:1fr;flex:1;margin-top:4pt;border:.8pt solid #c8c8c8">'
                + "".join(f'<div style="border:.5pt solid #c8c8c8;display:flex;align-items:center;justify-content:center;font-size:22pt;font-weight:700">{w}</div>' for w in ws) + '</div></div>')
    bing = pg("Bingo", "Call out words; cover them with a counter", bingo(5) + bingo(6))
    sent = pg("Fill the Gap", "Pick a word from the box", '<div class="box" style="flex:none;text-align:center;font-size:15pt;letter-spacing:.1em">the · is · can · see · my · we · like · go · big · up · said · you</div>'
              + "".join(f'<div style="display:flex;align-items:flex-end;gap:6pt;flex:1;border-bottom:.7pt solid #e0e0e0;font-size:16pt;padding-bottom:4pt"><b style="color:var(--c);width:20pt;font-size:12pt">{i + 1}</b>{s}</div>' for i, s in enumerate([
                  "I ______ a big dog.", "______ cat is on the mat.", "We ______ go to the park.", "Look ______ at the sky!", "I ______ to play.", "This ______ my hat.", "______ like red apples.", "Can ______ see me?",
                  "The bus is ______.", "Mum ______ yes.", "Let's ______ home.", "______ toy is little."])))
    cert = ('<div class="pg" style="align-items:center;justify-content:center;text-align:center;border:4pt double var(--c);border-radius:12pt;padding:30pt">'
            '<div style="font-size:14pt;letter-spacing:.2em;color:#777">SUPER READER</div><h1 style="font-size:40pt;margin:10pt 0">Well done!</h1><div style="font-size:90pt;color:#ffd43b;-webkit-text-stroke:2pt #f08c00;line-height:1">★</div>'
            '<div style="font-size:14pt;margin-top:20pt">This certificate is for</div><div style="width:70%;border-bottom:1.2pt solid #999;height:36pt"></div>'
            '<div style="font-size:13pt;margin-top:16pt">for learning to read ____ sight words</div><div style="display:flex;gap:40pt;margin-top:40pt;width:80%"><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Date</div><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Signed</div></div></div>')
    return [intro] + words + finds + [bing, sent, cert]

# 3. Emergency preparedness binder
def emerg():
    plan = pg("Family Emergency Plan", "Last updated: ______", box("Our household", tbl(["Name", "Date of birth", "Mobile", "Medical needs / medicines"], ["26%", "15%", "18%", ""], 6, 22), extra="flex:none")
              + box("Where we meet", ltbl(["Place", "Address / description"], ["30%", ""], ["Just outside home", "In our neighbourhood", "Outside our area", "If we can't get home"], 26), extra="flex:none")
              + two(box("Out-of-area contact (everyone calls them)", lab("Name", 1) + lab("Phone", 1) + lab("Email", 1)), box("How we'll stay in touch", lab("Group chat / app", 1) + lab("If phones are down", 2)))
              + flines("Plans for school, work and anyone who needs extra help"))
    cont = pg("Emergency Contacts", "", ltbl(["Who", "Name / company", "Phone", "Account / policy no."], ["24%", "28%", "20%", ""], ["Emergency services", "Non-emergency police", "Poison help line", "Doctor", "Hospital", "Pharmacy", "Vet", "Electricity", "Gas", "Water", "Home insurance", "Car insurance", "Landlord / building", "School", "Work", "Work (partner)", "Neighbour", "Neighbour", "", ""], 25, True))
    def med():
        one = lambda: box("Medical information", row(box("Name", lines(1)), box("Date of birth", lines(1)), box("Blood type", lines(1))) + two(lab("Allergies", 2) + lab("Conditions", 2), lab("Medicines & doses", 2) + lab("Doctor & insurance no.", 2)) + fill("In an emergency, please…"), extra="display:flex;flex-direction:column;min-height:0;overflow:hidden")
        return pg("Medical Info", "One per person", one() + one())
    gobag = pg("Go-Bag Checklist", "One bag per person, ready by the door", row(box("Basics", items(["Water (2 litres per person)", "Food bars & snacks (3 days)", "Torch + spare batteries", "Wind-up / battery radio", "Power bank & cables", "Whistle", "Multi-tool", "Cash in small notes", "Spare keys", "Map of the area", "", ""])),
                                                                                       box("Health & hygiene", items(["First aid kit", "Medicines (1 week)", "Glasses / contacts", "Masks", "Hand gel & wipes", "Toothbrush & paste", "Period products", "Nappies & formula", "Rubbish bags", "", "", ""])),
                                                                                       box("Clothes & comfort", items(["Change of clothes", "Warm layer & hat", "Rain poncho", "Sturdy shoes", "Emergency blanket", "Small toy / book", "Pet food & lead", "Copies of documents", "Notebook & pen", "", "", ""])))
             + ft(tbl(["Bag", "Kept where", "Last checked", "Food / water use by", "Batteries checked"], ["16%", "", "14%", "16%", "16%"], 5, 24)))
    supplies = pg("Home Supplies", "Enough for at least 3 days", ft(tbl(["Item", "How many", "Where", "Use by", "Checked on", "Replace? ✓"], ["28%", "11%", "20%", "12%", "12%", ""], 0, 0).replace("</table>", "".join(
        f"<tr style='height:22pt'><td>{x}</td><td></td><td></td><td></td><td></td><td></td></tr>" for x in ["Bottled water", "Tinned food", "Tin opener", "Dry food (pasta, rice, oats)", "Baby / pet food", "Torches", "Batteries", "Candles & matches", "Camping stove & gas", "First aid kit", "Prescription medicines", "Painkillers", "Toilet paper", "Bin bags", "Fire extinguisher", "Fire blanket", "Duct tape", "Blankets", "", "", "", ""]) + "</table>")))
    home = pg("Home Shut-Offs", "Know where they are before you need them", ltbl(["Shut-off", "Where it is", "How to turn it off", "Tool needed"], ["16%", "26%", "", "14%"], ["Water stopcock", "Gas meter / valve", "Fuse box / breakers", "Boiler / heating", "Outside tap", "Solar / battery"], 40)
            + two(box("Smoke & CO alarms", tbl(["Room", "Tested"], ["55%", ""], 6, 18)), box("Ways out of each room", lines(6)))
            + box("Escape route sketch", '<div class="small">Draw your home, both ways out of each room and where you meet outside.</div>', extra="min-height:0"))
    docs = pg("Important Documents", "", note("Keep originals somewhere safe and a copy (paper or encrypted USB) in your go-bag or with your out-of-area contact.")
            + ft(tbl(["Document", "Original kept", "Copy kept", "Number / notes"], ["28%", "20%", "20%", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{x}</td><td></td><td></td><td></td></tr>" for x in [
                "Passports", "Driving licences", "Birth certificates", "Marriage / partnership certificate", "Insurance policies", "Mortgage / lease", "Wills & power of attorney", "Bank account list", "Medical records", "Vaccination records", "Pet records & microchip", "Car documents", "Recent family photos", "", ""]) + "</table>")))
    pets = pg("Pets & Practice", "", box("Pet plan", tbl(["Pet", "Species / breed", "Microchip", "Vet", "Food & meds"], ["16%", "18%", "16%", "18%", ""], 4, 26) + two(lab("Where pets can stay", 2), lab("Carrier / lead kept", 2)), extra="flex:none")
            + box("Drills & reviews", ft(tbl(["Date", "What we practised", "How long", "What to improve"], ["13%", "", "12%", "32%"], 10, 26)), extra="display:flex;flex-direction:column;min-height:0"))
    return [plan, cont, med(), med(), gobag, supplies, home, docs, pets]

# 4. Drawing prompts journal
PROMPTS = ["A house built inside a giant teapot", "Your breakfast, drawn as a city skyline", "A cat who runs a bakery", "The view from a hot-air balloon", "A robot learning to garden", "Your shoes, from three angles",
           "A forest where the trees are made of books", "A fish wearing a fancy hat", "The inside of a pocket", "A bus stop on the moon", "A dragon who is afraid of mice", "Your hand holding something you love",
           "A tiny door at the bottom of a tree", "A monster made of socks", "The busiest street you can imagine", "A plant growing out of a boot", "An umbrella that rains upwards", "Your favourite mug, very large and very detailed",
           "A snail's house, room by room", "A lighthouse in a storm", "A bicycle for an octopus", "What lives under your bed", "A picnic for ants", "A cloud shaped like your mood today",
           "A key and the lock it opens", "A shop that sells only one thing", "A bird building an impossible nest", "Your street, a hundred years from now", "A teacup storm at sea", "A knight made of kitchen tools",
           "A window with a different season in each pane", "A secret garden on a rooftop", "A sleepy owl at breakfast time", "The world's smallest library", "A ship in a bottle, from the inside", "A cactus with a new haircut",
           "A map of an island you invent", "A clock that tells feelings, not time", "A train that runs through the sea", "Your pet (or a dream pet) as a superhero", "A pile of fruit, in only three colours", "A castle made of sand and shells",
           "Footprints of a creature nobody has seen", "A mountain with a face", "The best hat ever made", "A rainy window and what's behind it", "A treehouse village", "Something old next to something new",
           "A beetle with patterned armour", "A market stall in a busy square", "A garden gnome on holiday", "The view from your favourite chair", "A bridge between two cliffs", "A family of mushrooms",
           "An instrument that plays colours", "A chair for a giant", "A whale swimming through the clouds", "Your morning routine as a comic strip", "A wizard's messy desk", "Draw today, in one picture"]
def drawing():
    intro = pg("Drawing Prompts", "60 ideas to get you sketching", '<div class="box" style="font-size:9.5pt;line-height:1.6;flex:none"><b>How to use</b><br>Pick any prompt, in order or at random. Give yourself 10 to 30 minutes and don\'t aim for perfect: '
               + 'try a new material or style every few pages. Date each drawing and colour its number below when you finish it.</div><div class="lbl">Prompts done</div>'
               + '<div style="display:grid;grid-template-columns:repeat(10,1fr);grid-auto-rows:1fr;gap:4pt;flex:1;min-height:0">' + "".join(f'<div style="display:flex;align-items:center;justify-content:center"><div style="border:1pt solid #bbb;border-radius:50%;width:30pt;height:30pt;display:flex;align-items:center;justify-content:center;font-size:10pt;color:#888">{i}</div></div>' for i in range(1, 61)) + '</div>'
               + row(box("Materials I have", lines(3)), box("Styles to try", lines(3))))
    def dbox(i, p):
        return (f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:8pt"><div style="display:flex;justify-content:space-between;align-items:baseline"><span><b style="color:var(--c);font-size:13pt">{i}.</b> <span style="font-size:11pt">{p}</span></span>'
                '<span class="small">Date: ______  Time: ____</span></div><div style="flex:1"></div></div>')
    pages = [pg("Draw", f"Prompts {i + 1}–{i + 2}", dbox(i + 1, PROMPTS[i]) + dbox(i + 2, PROMPTS[i + 1])) for i in range(0, 60, 2)]
    warm = pg("Warm-Ups", "Quick 2-minute sketches", '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(f'<div class="box"><span class="small">{t}</span></div>' for t in ["A spoon", "Your thumb", "A leaf", "Something round", "A face in 10 lines", "Your keys", "A shoe", "A cup", "Draw with your other hand", "Clouds", "A pattern", "Anything you see right now"]) + '</div>')
    fav = pg("My Favourites", "", two(box("Best drawings (page numbers)", lines(8)), box("What I learned", lines(8))) + frow(fbox("My own prompts for next time"), fbox("Artists & ideas to explore")))
    return [intro, warm] + pages + [fav]

# 5. Back to school planner
def school():
    kid = lambda: box("Child", row(box("Name", lines(1)), box("School", lines(1)), box("Class / grade", lines(1))) + row(box("Teacher", lines(1)), box("First day", lines(1)), box("Start & finish times", lines(1)))
                      + two(lab("Getting there (walk, bus, car, club)", 2) + lab("Lunch (packed, school, money on account)", 2), lab("Allergies / medical notes for school", 2) + lab("After-school club / pick-up", 2)) + fill("Friends, worries, goals for the year"), extra="display:flex;flex-direction:column;min-height:0;overflow:hidden")
    over = pg("Back to School", "School year: ______", kid() + kid())
    SUP = ["Backpack", "Lunch box & bottle", "Pencil case", "Pencils & sharpener", "Pens", "Colouring pencils", "Ruler & rubber", "Glue stick", "Scissors", "Notebooks", "Folders", "Calculator", "Reading book bag", "PE kit & bag", "Name labels"] + [""] * 20
    supplies = pg("School Supplies", "Budget: ______", frow(box("Child: ______", items(SUP), extra="overflow:hidden;min-height:0;margin-bottom:0"), box("Child: ______", items(SUP), extra="overflow:hidden;min-height:0;margin-bottom:0"))
                + row(box("Spent", lines(1)), box("Still to buy", lines(1)), box("Shops / online orders", lines(1))))
    clothes = pg("Uniform & Clothes", "", ft(tbl(["Item", "Child", "Size", "Have", "Need", "Bought ✓", "Cost"], ["24%", "14%", "10%", "9%", "9%", "11%", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{x}</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>" for x in [
        "Shirts / polos", "Jumpers / cardigans", "Trousers / skirts", "Dresses", "School shoes", "Trainers", "Socks / tights", "Coat", "PE top", "PE shorts", "Swimming kit", "Hat & gloves", "Hair accessories", "", "", "", "", ""]) + "</table>"))
               + row(box("Name-labelled ✓", lines(1)), box("Hand-me-downs to check", lines(1))))
    week = pg("Weekly Schedule", "Week of: ______", '<table style="flex:1"><tr><th style="width:16%"></th>' + "".join(f"<th>{d}</th>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri"]) + '</tr>'
              + "".join(f"<tr><td><b>{t}</b></td>" + "<td></td>" * 5 + "</tr>" for t in ["Drop-off (who)", "Bring to school", "PE / clubs", "Pick-up (who)", "After school", "Homework", "Dinner", "Notes"]) + '</table>')
    dates = pg("Important Dates", "", ft(tbl(["Date", "What (term dates, holidays, trips, parents' evening, photos)", "Child", "On calendar ✓"], ["14%", "", "14%", "13%"], 24, 22)))
    contacts = pg("Contacts", "", ltbl(["Who", "Name", "Phone", "Email"], ["22%", "26%", "20%", ""], ["School office", "Class teacher", "Class teacher", "Head teacher", "After-school club", "Bus / transport", "Doctor"], 26)
                  + box("Other parents & carpool", ft(tbl(["Name", "Child", "Phone", "Can help with"], ["24%", "18%", "20%", ""], 10, 22)), extra="display:flex;flex-direction:column;min-height:0;margin-top:6pt"))
    lunch = pg("Lunch Planner", "Week of: ______", '<table style="flex:1"><tr><th style="width:16%"></th>' + "".join(f"<th>{d}</th>" for d in ["Mon", "Tue", "Wed", "Thu", "Fri"]) + '</tr>'
               + "".join(f"<tr><td><b>{t}</b></td>" + "<td></td>" * 5 + "</tr>" for t in ["Main", "Fruit / veg", "Snack", "Drink", "Treat"]) + '</table>'
               + two(box("Easy lunch ideas", lines(6)), box("Shopping list", items([""] * 6))))
    def routine(t, xs):
        return box(t, '<table style="margin-top:3pt"><tr><th style="width:44%">Task</th>' + "".join(f"<th style='text-align:center'>{d}</th>" for d in ["M", "T", "W", "T", "F"]) + '</tr>' + "".join(f"<tr style='height:21pt'><td>{x}</td>" + "<td></td>" * 5 + "</tr>" for x in xs) + '</table>', extra="flex:1")
    rout = pg("Routines", "Tick each day", row(routine("Morning", ["Get dressed", "Breakfast", "Brush teeth", "Hair", "Pack bag", "Shoes & coat", "Lunch & water bottle", ""]), routine("After school", ["Unpack bag", "Snack", "Homework", "Reading", "Play / outside", "Lay out clothes", "Bath & teeth", ""]))
              + frow(fbox("Rewards we agreed"), fbox("Bedtime: ______  Screen rules")))
    forms = pg("Forms & Payments", "", ft(tbl(["Form / payment", "Child", "Due", "Amount", "Done / paid ✓"], ["32%", "15%", "13%", "12%", ""], 0, 0).replace("</table>", "".join(f"<tr style='height:22pt'><td>{x}</td><td></td><td></td><td></td><td></td></tr>" for x in [
        "Contact details form", "Medical / allergy form", "Photo consent", "Trip consent", "Lunch account top-up", "After-school club", "Music lessons", "Uniform order", "School fund", "", "", "", "", "", "", ""]) + "</table>"))
              + row(box("Total paid", lines(1)), box("Still to pay", lines(1))))
    return [over, supplies, clothes, week, dates, contacts, lunch, rout, forms]

PRODUCTS = [("Birth-Plan-Hospital-Bag", "#1098ad", "#e3fafc", birth), ("Sight-Words-Workbook", "#7048e8", "#f3f0ff", sight), ("Emergency-Preparedness-Binder", "#e03131", "#fff5f5", emerg),
            ("Drawing-Prompts-Journal", "#f76707", "#fff4e6", drawing), ("Back-to-School-Planner", "#f59f00", "#fff9db", school)]
