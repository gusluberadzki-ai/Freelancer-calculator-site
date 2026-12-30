# Round 45 printables. exec()'d by build_round.py. Reuses all helpers from more_printables38.py (which pulls in 37, 36...).
_s38 = (HERE / "more_printables38.py").read_text(); exec(_s38[:_s38.rindex("PRODUCTS = [")])
_r.seed(45)

# 1. Light Up (Akari)
def _ak_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""; B = {tuple(x) for x in p["black"]}; CL = {(r, c): n for r, c, n in p["clues"]}; Lt = {tuple(x) for x in p["lights"]}
    for r in range(N):
        for c in range(N):
            x, y = c * S, r * S
            if (r, c) in B:
                o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#212529"/>'
                if (r, c) in CL: o += f'<text x="{x + S / 2}" y="{y + S / 2 + 9}" font-size="26" font-weight="700" fill="#fff" text-anchor="middle" font-family="sans-serif">{CL[(r, c)]}</text>'
            else:
                o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{"#fff9db" if sol else "#fff"}" stroke="#adb5bd" stroke-width="1"/>'
                if sol and (r, c) in Lt: o += f'<circle cx="{x + S / 2}" cy="{y + S / 2 - 3}" r="13" fill="#fcc419" stroke="#e67700" stroke-width="2"/><rect x="{x + S / 2 - 6}" y="{y + S / 2 + 9}" width="12" height="7" rx="2" fill="#868e96"/>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def lightup():
    P = _json.load(open(HERE / "akari_round45.json")); lev = {7: "Easy", 8: "Medium", 10: "Hard"}
    ex = {'N': 4, 'black': [[1, 1], [1, 3], [2, 0], [2, 2]], 'clues': [[1, 1, 4], [1, 3, 2], [2, 0, 2]], 'lights': [[0, 1], [1, 0], [1, 2], [2, 1], [2, 3], [3, 2]]}
    intro = pg("Light Up Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Place light bulbs in the white squares:<br>1. A bulb lights its own square and shines along its row and column until it hits a black square or the edge.<br>2. Every white square must be lit.<br>3. No bulb may shine on another bulb.<br>4. A number in a black square says exactly how many bulbs touch it (above, below, left and right). Black squares without numbers can have any number.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Start with 0s (no bulbs next to them: put dots there) and with numbers that have exactly that many free neighbours.<br>· A 4 always has bulbs on all four sides.<br>· Look for a white square that only one possible bulb can light.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:130pt;height:130pt">{_ak_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_ak_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|7 × 7", "11–20|Medium|8 × 8", "21–30|Hard|10 × 10"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_ak_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_ak_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Synonyms and antonyms
def synonyms():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    def bank(ws): return '<div class="box" style="flex:none;font-size:15pt;line-height:1.9;text-align:center;letter-spacing:.5pt;margin-bottom:6pt">' + " &nbsp; · &nbsp; ".join(ws) + '</div>'
    S1 = [("big", "large"), ("small", "tiny"), ("happy", "glad"), ("fast", "quick"), ("angry", "cross"), ("begin", "start"), ("shut", "close"), ("cold", "chilly"), ("pretty", "lovely"), ("shout", "yell"), ("scared", "afraid"), ("hard", "difficult"), ("end", "finish"), ("smart", "clever"), ("jump", "leap"), ("sad", "unhappy")]
    b = [y for _, y in S1]; _r.Random(4501).shuffle(b)
    add("Synonym match", "A <b>synonym</b> is a word that means the same, or nearly the same: big → large.", "Choose a synonym from the box for each word.", [f"{a} → __________" for a, _ in S1], [y for _, y in S1], cols=2, fs=15, extra=bank(b))
    S2 = [("hot", "cold"), ("up", "down"), ("open", "closed"), ("full", "empty"), ("early", "late"), ("heavy", "light"), ("wet", "dry"), ("loud", "quiet"), ("young", "old"), ("rich", "poor"), ("push", "pull"), ("win", "lose"), ("inside", "outside"), ("buy", "sell"), ("brave", "cowardly"), ("first", "last")]
    b = [y for _, y in S2]; _r.Random(4502).shuffle(b)
    add("Antonym match", "An <b>antonym</b> is a word with the opposite meaning: hot → cold.", "Choose an antonym from the box for each word.", [f"{a} → __________" for a, _ in S2], [y for _, y in S2], cols=2, fs=15, extra=bank(b))
    S3 = [("happy", "unhappy"), ("kind", "unkind"), ("lock", "unlock"), ("agree", "disagree"), ("honest", "dishonest"), ("possible", "impossible"), ("polite", "impolite"), ("like", "dislike"), ("correct", "incorrect"), ("visible", "invisible"), ("tidy", "untidy"), ("appear", "disappear"), ("patient", "impatient"), ("fair", "unfair"), ("complete", "incomplete"), ("obey", "disobey")]
    add("Antonyms with prefixes", "You can make many antonyms by adding a prefix: <b>un</b>-, <b>dis</b>-, <b>in</b>- or <b>im</b>- (im- often comes before p: impolite).", "Add un, dis, in or im to make the opposite.", [f"{a} → __________" for a, _ in S3], [y for _, y in S3], cols=2, fs=15)
    S4 = [("The dog was very <u>big</u>.", "huge / large / enormous"), ("We had a <u>nice</u> day at the beach.", "lovely / wonderful / great"), ("She <u>said</u> \"Help!\"", "shouted / cried / screamed"), ("The film was <u>good</u>.", "brilliant / excellent / exciting"), ("He <u>walked</u> slowly home.", "strolled / wandered / trudged"),
          ("The room was very <u>bad</u>.", "awful / dreadful / terrible"), ("I was <u>sad</u> when my fish died.", "upset / miserable / heartbroken"), ("The cake looked <u>tasty</u>.", "delicious / mouth-watering / yummy"), ("The old house was <u>scary</u>.", "spooky / creepy / terrifying"), ("She <u>ate</u> her dinner quickly.", "gobbled / wolfed / devoured"),
          ("It was a <u>cold</u> morning.", "freezing / icy / frosty"), ("The baby was <u>small</u>.", "tiny / little / petite")]
    add("Better words", "Swapping a plain word for a stronger synonym makes writing more interesting: <i>The dog was big</i> → <i>The dog was enormous</i>.", "Write a more interesting synonym for each underlined word.", [f"{s} &nbsp; → ______________" for s, _ in S4], [f"e.g. {a}" for _, a in S4], fs=13.5)
    S5 = [("tiny, small, little, huge", "huge"), ("glad, happy, cheerful, gloomy", "gloomy"), ("fast, rapid, slow, quick", "slow"), ("shout, whisper, yell, scream", "whisper"), ("cold, freezing, icy, boiling", "boiling"), ("smart, clever, bright, foolish", "foolish"),
          ("begin, start, finish, commence", "finish"), ("brave, bold, timid, fearless", "timid"), ("enormous, giant, huge, minute", "minute"), ("calm, peaceful, noisy, quiet", "noisy"), ("rich, wealthy, poor, well-off", "poor"), ("scared, afraid, frightened, fearless", "fearless")]
    add("Odd one out", "In each group, three words are synonyms. One is an antonym of the others.", "Circle the odd one out.", [s for s, _ in S5], [a for _, a in S5], cols=1, fs=15)
    S6 = [("warm", "hot", "boiling", "scorching"), ("cool", "chilly", "cold", "freezing"), ("content", "happy", "delighted", "ecstatic"), ("whisper", "talk", "shout", "scream"), ("walk", "jog", "run", "sprint"), ("good", "great", "excellent", "outstanding")]
    mixed = [list(x) for x in S6]
    for m in mixed: _r.Random(len(m[0])).shuffle(m)
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-around;font-size:14pt"><span class="small">Words: <b style="font-size:14pt">{", ".join(m)}</b></span><span>weakest ____________ → ____________ → ____________ → ____________ strongest</span></div>' for m in mixed) + '</div>'
    sheets.append(_ws("Shades of meaning", len(sheets) + 1, "Synonyms don't all mean exactly the same. Put each group in order from weakest to strongest.", _tip("Warm is a little hot; scorching is very hot. Choosing the right shade of meaning makes your writing precise.") + body)); ans.append(("Shades of meaning", [" → ".join(x) for x in S6] + ["(other sensible orders are fine: talk about why)"]))
    S7 = [("The water was <b>cold</b>.", "hot / warm"), ("The shop was <b>open</b>.", "closed / shut"), ("He is very <b>tall</b>.", "short"), ("The box is <b>heavy</b>.", "light"), ("We arrived <b>early</b>.", "late"), ("The street was <b>noisy</b>.", "quiet / silent"), ("My hands are <b>clean</b>.", "dirty / grubby"),
          ("The puzzle was <b>easy</b>.", "hard / difficult"), ("She <b>remembered</b> her bag.", "forgot"), ("The answer was <b>right</b>.", "wrong / incorrect"), ("He <b>accepted</b> the gift.", "refused / rejected"), ("The tortoise was <b>slow</b>.", "fast / quick")]
    add("Opposite sentences", "Change the meaning of a whole sentence by swapping one word for its antonym.", "Rewrite each sentence with an antonym for the word in bold.", [f"{s}<br>_______________________________________________" for s, _ in S7], [a for _, a in S7], fs=12.5)
    S8 = [("glad", "happy", "S"), ("ancient", "modern", "A"), ("vanish", "disappear", "S"), ("generous", "mean", "A"), ("tired", "exhausted", "S"), ("expand", "shrink", "A"), ("gentle", "rough", "A"), ("weep", "cry", "S"), ("shy", "timid", "S"), ("victory", "defeat", "A"),
          ("damp", "moist", "S"), ("arrive", "depart", "A"), ("simple", "complicated", "A"), ("gift", "present", "S"), ("rare", "common", "A"), ("chilly", "cool", "S"), ("borrow", "lend", "A"), ("silent", "quiet", "S"), ("float", "sink", "A"), ("journey", "trip", "S")]
    add("Synonym or antonym?", "Think about whether the two words mean the same or the opposite. Use each in a sentence in your head if you're not sure.", "Write S for synonyms or A for antonyms.", [f"{a} – {b} &nbsp; ______" for a, b, _ in S8], [f"{a}–{b}: {k}" for a, b, k in S8], cols=2, fs=14)
    intro = _intro("Synonyms and Antonyms Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 6 to 11: matching synonyms and antonyms, making opposites with prefixes, choosing better words, odd one out, shades of meaning, opposite sentences and synonym-or-antonym pairs, plus answers and a certificate.",
                   ["Keep a thesaurus or dictionary nearby and look words up together.", "Collect favourite 'better words' on a wall chart for writing time.", "Many answers have more than one good option: talk about the differences."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("SYNONYMS & ANTONYMS", "Word wizard!", "for finishing all the synonyms and antonyms sheets")]

# 3. Solving equations
def equations():
    rnd = _r.Random(4503); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + _qgrid(qs, cols, fs))); ans.append((t, a))
    V = "xyabnmkp"
    def gen(n, f):
        qs = []; a = []; seen = set()
        while len(qs) < n:
            q, x = f()
            if q in seen: continue
            seen.add(q); qs.append(q); a.append(x)
        return qs, a
    def f0():
        x = rnd.randint(2, 20); op = rnd.choice(["+", "−", "×", "÷"]); k = rnd.randint(2, 12)
        if op == "+": return f"□ + {k} = {x + k}", str(x)
        if op == "−": return f"□ − {k} = {x}", str(x + k)
        if op == "×": x = rnd.randint(2, 12); return f"{k} × □ = {k * x}", str(x)
        x = rnd.randint(2, 12); return f"□ ÷ {k} = {x}", str(x * k)
    add("Missing numbers", "An equation is a balance: both sides are equal. Find the number in the box that makes it true. Use the opposite operation: □ + 7 = 15 → 15 − 7 = 8.", "Find the missing number.", *gen(20, f0), fs=16)
    def f1():
        v = rnd.choice(V); x = rnd.randint(1, 30); k = rnd.randint(2, 25)
        return (f"{v} + {k} = {x + k}", f"{v} = {x}") if rnd.random() < .5 else (f"{v} − {k} = {x}", f"{v} = {x + k}")
    add("One step: + and −", "A letter stands for an unknown number. Undo what has been done: x + 5 = 12 → take 5 from both sides → x = 7.", "Solve each equation.", *gen(20, f1))
    def f2():
        v = rnd.choice(V); x = rnd.randint(2, 15); k = rnd.randint(2, 12)
        return (f"{k}{v} = {k * x}", f"{v} = {x}") if rnd.random() < .55 else (f"{v} ÷ {k} = {x}", f"{v} = {x * k}")
    add("One step: × and ÷", "4x means 4 × x. Undo multiplying by dividing: 4x = 28 → x = 28 ÷ 4 = 7. Undo dividing by multiplying: x ÷ 3 = 6 → x = 18.", "Solve each equation.", *gen(20, f2))
    def f3():
        v = rnd.choice(V); x = rnd.randint(1, 12); a_ = rnd.randint(2, 9); b = rnd.randint(1, 20)
        return (f"{a_}{v} + {b} = {a_ * x + b}", f"{v} = {x}") if rnd.random() < .55 else (f"{a_}{v} − {b} = {a_ * x - b}", f"{v} = {x}")
    add("Two steps", "Undo in reverse order: first the + or −, then the × or ÷. 3x + 4 = 19 → 3x = 15 → x = 5.", "Solve each equation. Show your steps.", *gen(18, f3))
    def f4():
        v = rnd.choice(V); x = rnd.randint(-10, 10); a_ = rnd.randint(2, 7); b = rnd.randint(-15, 15)
        if x >= 0 and b >= 0 and rnd.random() < .7: x = -abs(x) - 1
        rhs = a_ * x + b; bs = f"+ {b}" if b >= 0 else f"− {-b}"
        return f"{a_}{v} {bs} = {_m(rhs)}", f"{v} = {_m(x)}"
    add("Negative answers", "The same steps work with negative numbers: 2x + 9 = 3 → 2x = −6 → x = −3. Check by putting your answer back in.", "Solve each equation.", *gen(18, f4))
    def f5():
        v = rnd.choice(V); x = rnd.randint(1, 10); a_ = rnd.randint(2, 6); b = rnd.randint(1, 9)
        k = rnd.choice(["br", "frac"])
        if k == "br": return f"{a_}({v} + {b}) = {a_ * (x + b)}", f"{v} = {x}"
        return f"({v} + {b}) ÷ {a_} = {(x + b) // a_ if (x + b) % a_ == 0 else 'X'}", f"{v} = {x}"
    def f5b():
        while True:
            q, a_ = f5()
            if "X" not in q: return q, a_
    add("Brackets", "Either divide both sides by the number outside the bracket first, or multiply it out: 3(x + 2) = 21 → x + 2 = 7 → x = 5.", "Solve each equation.", *gen(18, f5b))
    def f6():
        v = rnd.choice(V); x = rnd.randint(-5, 12); a_ = rnd.randint(3, 9); c = rnd.randint(1, a_ - 1); b = rnd.randint(-10, 15); d = (a_ - c) * x + b
        bs = f"+ {b}" if b >= 0 else f"− {-b}"; ds = f"+ {d}" if d >= 0 else f"− {-d}"
        return f"{a_}{v} {bs} = {c}{v} {ds}", f"{v} = {_m(x)}"
    add("Letters on both sides", "Get the letters on one side first: 5x + 3 = 2x + 15 → take 2x from both sides → 3x + 3 = 15 → 3x = 12 → x = 4.", "Solve each equation.", *gen(16, f6), fs=14.5)
    WP = [("I think of a number, multiply it by 4 and add 7. The answer is 43. What was my number?", "9 (4n + 7 = 43)"), ("A taxi charges 3 plus 2 per km. A ride costs 19. How many km?", "8 km (2k + 3 = 19)"),
          ("The perimeter of a square is 52 cm. Write an equation and find the side length.", "4s = 52, s = 13 cm"), ("Tom is 3 years older than Ana. Together they are 27. How old is Ana?", "12 (a + a + 3 = 27)"),
          ("Three friends share a bill equally and each pays 14.50. What was the bill?", "43.50 (b ÷ 3 = 14.50)"), ("Two angles in a triangle are 50° and 65°. Find the third angle.", "65° (x + 115 = 180)"),
          ("A phone plan costs 12 a month plus a 30 setup fee. After how many months has it cost 138?", "9 months (12m + 30 = 138)"), ("I think of a number, double it and take away 5. I get the same as adding 4 to it. What is it?", "9 (2n − 5 = n + 4)")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Write an equation using a letter for the unknown, then solve it.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Solving Equations Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 10 to 14, from missing-number boxes to letters on both sides: one-step equations with + − × ÷, two-step equations, negative answers, brackets, unknowns on both sides and word problems, plus answers and a certificate.",
                   ["Think of an equation as a balance: whatever you do to one side, do to the other.", "Write each step on a new line, keeping the = signs lined up.", "Always check: put your answer back into the equation."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("ALGEBRA", "Equation solver!", "for finishing all the solving equations sheets")]

# 4. Averages
def averages():
    rnd = _r.Random(4504); sheets = []; ans = []
    from statistics import mean, median, multimode
    def fmt(x): return str(int(x)) if abs(x - round(x)) < 1e-9 else (f"{x:.1f}" if abs(x * 10 - round(x * 10)) < 1e-9 else f"{x:.2f}")
    def sets(n, lo, hi, k, int_mean=True):
        out = []
        while len(out) < n:
            s = [rnd.randint(lo, hi) for _ in range(k)]
            if int_mean and sum(s) % k: continue
            out.append(s)
        return out
    def add(t, tip, inst, qs, a, cols=1, fs=14): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + _qgrid(qs, cols, fs))); ans.append((t, a))
    S = sets(12, 1, 20, 5); add("Mean", "The mean is the total shared equally: add all the numbers, then divide by how many there are. 4, 6, 8 → 18 ÷ 3 = 6.", "Find the mean of each set.", [", ".join(map(str, s)) + " &nbsp; Mean = ______" for s in S], [fmt(mean(s)) for s in S], fs=15)
    S = [sorted(rnd.sample(range(1, 40), k)) for k in [5, 7, 5, 7, 6, 8, 5, 6, 7, 9, 6, 8]]
    for s in S: rnd.shuffle(s)
    add("Median", "The median is the middle number once the numbers are in order. With an even count, it's halfway between the two middle numbers.", "Put each set in order, then find the median.", [", ".join(map(str, s)) + " &nbsp; Median = ______" for s in S], [fmt(median(s)) for s in S], fs=15)
    S = []
    while len(S) < 12:
        s = [rnd.randint(1, 12) for _ in range(rnd.randint(6, 9))]
        if len(multimode(s)) == 1 and s.count(multimode(s)[0]) >= 2: S.append(s)
    add("Mode", "The mode is the value that appears most often. Tally or put the numbers in order to spot it.", "Find the mode of each set.", [", ".join(map(str, s)) + " &nbsp; Mode = ______" for s in S], [str(multimode(s)[0]) for s in S], fs=15)
    S = [[rnd.randint(-5 if i > 8 else 2, 60) for _ in range(rnd.randint(5, 8))] for i in range(12)]
    add("Range", "The range shows how spread out the data is: biggest minus smallest. 3, 9, 14, 6 → 14 − 3 = 11.", "Find the range of each set.", [", ".join(_m(x) for x in s) + " &nbsp; Range = ______" for s in S], [str(max(s) - min(s)) for s in S], fs=15)
    S = []
    while len(S) < 8:
        s = [rnd.randint(1, 15) for _ in range(7)]
        if sum(s) % 7 == 0 and len(multimode(s)) == 1 and s.count(multimode(s)[0]) >= 2: S.append(s)
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-around;font-size:13pt"><b style="font-size:14pt">{", ".join(map(str, s))}</b><span>Mean ______ &nbsp; Median ______</span><span>Mode ______ &nbsp; Range ______</span></div>' for s in S) + '</div>'
    sheets.append(_ws("All four averages", len(sheets) + 1, "Find the mean, median, mode and range of each set.", _tip("Put the numbers in order first: it makes the median, mode and range easy to see.") + body)); ans.append(("All four averages", [f"mean {fmt(mean(s))}, median {fmt(median(s))}, mode {multimode(s)[0]}, range {max(s) - min(s)}" for s in S]))
    T = [("Goals scored", [0, 1, 2, 3, 4], [3, 5, 6, 4, 2]), ("Pets owned", [0, 1, 2, 3], [6, 9, 4, 1]), ("Siblings", [0, 1, 2, 3, 4], [4, 8, 5, 2, 1])]
    def tbl(n, xs, fs_): return f'<div class="box" style="flex:none;margin-bottom:6pt"><b>{n}</b><table style="width:100%;border-collapse:collapse;font-size:13pt;text-align:center;margin-top:3pt"><tr><td style="border:1pt solid #ccc;padding:3pt;font-weight:700">{n}</td>' + "".join(f'<td style="border:1pt solid #ccc">{x}</td>' for x in xs) + '</tr><tr><td style="border:1pt solid #ccc;padding:3pt;font-weight:700">Frequency</td>' + "".join(f'<td style="border:1pt solid #ccc">{f}</td>' for f in fs_) + '</tr></table></div>'
    qs = []; a = []
    for n, xs, fs_ in T:
        data = [x for x, f in zip(xs, fs_) for _ in range(f)]
        qs += [f"{n}: how many people? ______", f"{n}: mode = ______", f"{n}: median = ______", f"{n}: mean (to 1 d.p.) = ______"]
        a += [str(len(data)), str(multimode(data)[0]), fmt(median(data)), f"{mean(data):.1f}"]
    sheets.append(_ws("Frequency tables", len(sheets) + 1, "Use each frequency table to answer the questions.", _tip("Frequency means how many times. For the mean, multiply each value by its frequency, add them up, then divide by the total frequency.") + "".join(tbl(*t) for t in T) + _qgrid(qs, 2, 12.5))); ans.append(("Frequency tables", a))
    qs = ["The mean of 4 numbers is 9. What is their total?", "The mean of 5, 8, 11 and x is 9. Find x.", "Three numbers have a mean of 10. Two of them are 7 and 12. Find the third.", "Five test scores have a mean of 70. A sixth score of 88 is added. What is the new mean?",
          "Write five numbers with a mode of 4 and a median of 6.", "Write four numbers with a mean of 5 and a range of 6.", "The median of 3, 7, x, 12, 15 (in order) is 9. Find x.", "Ages: 8, 9, 9, 10, 44. Which average best describes them, and why?"]
    a = ["36", "12", "11", "73", "e.g. 4, 4, 6, 7, 9", "e.g. 2, 5, 5, 8", "9", "the median (9): the 44 makes the mean misleadingly high"]
    add("Thinking backwards", "If you know the mean and how many numbers there are, you can find the total: total = mean × count.", "Solve each problem. Show your working.", [q + "<br>______________________________________" for q in qs], a, fs=12.5)
    WP = [("A cricketer scores 34, 12, 56, 0 and 48. What is the mean score?", "30"), ("The temperatures this week were 4, 7, 6, 3, 7, 9, 6 °C. What is the median?", "6 °C"), ("Shoe sizes in a group: 5, 6, 6, 7, 6, 8, 5. Which size should a shop stock most of?", "6 (the mode)"),
          ("Maya's times for 100 m were 15.2, 14.8, 15.6 and 14.4 s. What is the range?", "1.2 s"), ("A family spends 85, 92, 78 and 105 on food in four weeks. Mean per week?", "90"), ("Class A's mean score is 62 with range 40. Class B's mean is 62 with range 12. Which class is more consistent?", "Class B (smaller range)"),
          ("A bakery sells 120, 95, 110, 130 and 95 loaves. Find the mean and the mode.", "mean 110, mode 95"), ("After 4 games, Leo's mean is 15 points. How many must he score in game 5 to make the mean 16?", "20")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Decide which average or measure you need, then work it out.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Mean, Median, Mode and Range Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 9 to 13: mean, median, mode and range on their own, all four together, frequency tables, thinking backwards from an average, and real-life word problems, plus answers and a certificate.",
                   ["Remember: mean = share out, median = middle, mode = most, range = spread.", "Always put the data in order before finding the median.", "Ask which average is fairest: one very big or small value can pull the mean a long way."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("AVERAGES", "Data detective!", "for finishing all the mean, median, mode and range sheets")]

# 5. Ratio and proportion
def ratio():
    rnd = _r.Random(4505); sheets = []; ans = []
    from math import gcd
    def add(t, tip, inst, qs, a, cols=2, fs=14.5, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    C_ = ["#e03131", "#1971c2", "#2f9e44", "#f08c00"]
    qs = []; a = []
    for _ in range(10):
        r_, b = rnd.randint(1, 6), rnd.randint(1, 6)
        dots = "".join(f'<span style="display:inline-block;width:14pt;height:14pt;border-radius:50%;background:{C_[0]};margin:1pt"></span>' for _ in range(r_)) + "".join(f'<span style="display:inline-block;width:14pt;height:14pt;border-radius:50%;background:{C_[1]};margin:1pt"></span>' for _ in range(b))
        qs.append(f'<span style="width:180pt">{dots}</span> red : blue = ____ : ____'); a.append(f"{r_} : {b}")
    add("What is a ratio?", "A ratio compares amounts of things. 3 red to 2 blue is written 3 : 2 (said '3 to 2'). The order matters: blue to red would be 2 : 3.", "Write the ratio of red to blue counters.", qs, a, cols=1, fs=14)
    qs = []; a = []; seen = set()
    while len(qs) < 20:
        x, y = rnd.randint(1, 9), rnd.randint(1, 9); k = rnd.randint(2, 8)
        if gcd(x, y) != 1 or (x, y, k) in seen: continue
        seen.add((x, y, k)); qs.append(f"{x * k} : {y * k} = ____ : ____"); a.append(f"{x} : {y}")
    add("Simplifying ratios", "Divide both sides by the same number (the highest common factor) until you can't go further: 12 : 18 → ÷6 → 2 : 3.", "Write each ratio in its simplest form.", qs, a)
    qs = []; a = []; seen = set()
    while len(qs) < 16:
        x, y = rnd.randint(1, 7), rnd.randint(1, 7); k = rnd.randint(2, 12); sd = rnd.random() < .5
        if gcd(x, y) != 1 or (x, y, k) in seen: continue
        seen.add((x, y, k))
        if sd: qs.append(f"{x} : {y} = {x * k} : ____"); a.append(str(y * k))
        else: qs.append(f"{x} : {y} = ____ : {y * k}"); a.append(str(x * k))
    add("Equivalent ratios", "Multiply or divide both parts by the same number and the ratio stays the same: 2 : 5 = 4 : 10 = 6 : 15.", "Fill in the missing number.", qs, a, fs=15)
    qs = []; a = []; seen = set()
    while len(qs) < 14:
        x, y = rnd.randint(1, 5), rnd.randint(1, 5); k = rnd.randint(2, 15)
        if (x, y, k) in seen: continue
        seen.add((x, y, k)); tot = (x + y) * k
        qs.append(f"Share {tot} in the ratio {x} : {y}: &nbsp; ______ and ______"); a.append(f"{x * k} and {y * k}")
    add("Sharing in a ratio", "Add the parts to find how many shares: 3 : 2 → 5 shares. Divide the total by the shares, then multiply: share 40 in 3 : 2 → 40 ÷ 5 = 8 → 24 and 16.", "Share each amount in the given ratio.", qs, a, cols=1, fs=14)
    REC = [("flour", 300, "g"), ("butter", 150, "g"), ("sugar", 100, "g"), ("eggs", 2, ""), ("milk", 120, "ml")]
    tbl = '<div class="box" style="flex:none;margin-bottom:6pt"><b>Pancakes for 4 people</b>: ' + ", ".join(f"{q}{u} {n}" if u else f"{q} {n}" for n, q, u in REC) + '</div>'
    qs = []; a = []
    for ppl in (2, 8, 6, 10):
        for n, q, u in REC[:3] + REC[4:]:
            qs.append(f"For {ppl} people: {n} ______ {u}"); a.append(f"{q * ppl / 4:g}{u}")
    add("Recipes (direct proportion)", "If you need more people, scale everything by the same amount. For 8 people instead of 4, double every ingredient. For 6 people, find 1 person first (÷4), then ×6.", "Scale the recipe for each number of people.", qs, a, cols=2, fs=13.5, extra=tbl)
    PR = [("5 pens cost 3.50. How much do 8 pens cost?", "5.60"), ("A car uses 6 litres of fuel to go 100 km. How much for 250 km?", "15 litres"), ("3 kg of apples cost 4.20. How much do 5 kg cost?", "7.00"), ("12 bottles fill 3 crates. How many bottles fill 7 crates?", "28"),
          ("A worker earns 66 for 6 hours. How much for 9 hours?", "99"), ("A map uses 1 cm : 5 km. Two towns are 7.5 cm apart. Real distance?", "37.5 km"), ("A 500 g pack costs 2.40 and a 750 g pack costs 3.45. Which is better value?", "750 g (0.46 vs 0.48 per 100 g)"), ("4 builders take 6 days to build a wall. How long for 3 builders?", "8 days (inverse proportion)")]
    add("Unitary method", "Find the value of ONE first, then multiply: 4 tickets cost 18 → 1 costs 4.50 → 7 cost 31.50.", "Solve each problem. Show the 'one' step.", [q + "<br>______________________________________" for q, _ in PR], [x for _, x in PR], cols=1, fs=12.5)
    qs = []; a = []
    for _ in range(10):
        while True:
            x, y = rnd.randint(1, 6), rnd.randint(1, 7)
            if gcd(x, y) == 1 and x != y: break
        k = rnd.randint(2, 9); kind = rnd.choice(["frac", "diff"])
        if kind == "frac": qs.append(f"Boys to girls is {x} : {y}. What fraction are girls? ______"); a.append(f"{y}/{x + y}")
        else:
            qs.append(f"Ratio {x} : {y}. The larger part is {max(x, y) * k}. Find the smaller part. ______"); a.append(str(min(x, y) * k))
    add("Ratios and fractions", "A ratio of 2 : 3 means 5 parts altogether, so the first part is 2/5 and the second is 3/5 of the whole.", "Answer each question.", qs, a, cols=1, fs=13.5)
    WP = [("A fruit drink is orange and mango in the ratio 3 : 1. How much orange is in 2 litres?", "1.5 litres"), ("Sam and Zoe share 45 sweets in the ratio 4 : 5. How many does Zoe get?", "25"), ("A class has 12 boys and 18 girls. Write the ratio of boys to girls in its simplest form.", "2 : 3"),
          ("Paint is mixed blue : yellow = 2 : 5 to make green. How much yellow with 6 tins of blue?", "15 tins"), ("A model car is 1 : 40 scale. The model is 11 cm long. How long is the real car?", "440 cm (4.4 m)"), ("In a bag, red : blue = 3 : 7. There are 21 blue. How many altogether?", "30"),
          ("A recipe for 6 uses 450 g of pasta. How much for 4 people?", "300 g"), ("Mum, Dad and Ella share 120 in the ratio 3 : 2 : 1. How much does each get?", "60, 40, 20")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Draw bars to show the parts if it helps. Show your working.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Ratio and Proportion Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 9 to 13: what a ratio is, simplifying, equivalent ratios, sharing in a ratio, scaling recipes, the unitary method, ratios and fractions, and word problems with maps, models and mixing paint, plus answers and a certificate.",
                   ["Bar models help: draw a box for each part of the ratio.", "Keep the order of a ratio the same as the words: boys to girls means boys first.", "Check: do the shared parts add back up to the total?"], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("RATIO & PROPORTION", "Ratio ace!", "for finishing all the ratio and proportion sheets")]

PRODUCTS = [("Light-Up-Puzzles", "#f08c00", "#fff9db", lightup), ("Synonyms-Antonyms-Worksheets", "#7048e8", "#f3f0ff", synonyms), ("Solving-Equations-Worksheets", "#1864ab", "#e7f5ff", equations),
            ("Averages-Worksheets", "#2b8a3e", "#ebfbee", averages), ("Ratio-Proportion-Worksheets", "#c2255c", "#fff0f6", ratio)]
