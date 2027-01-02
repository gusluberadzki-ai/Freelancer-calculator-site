# Round 48 printables. exec()'d by build_round.py. Reuses all helpers from more_printables41.py (which pulls in 40, 39...).
_s41 = (HERE / "more_printables41.py").read_text(); exec(_s41[:_s41.rindex("PRODUCTS = [")])
_r.seed(48)
from math import pi as _pi

# 1. Kropki
def _kr_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""; X = p["solution"]; G = p["given"]
    for r in range(N):
        for c in range(N):
            x, y = c * S, r * S; o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#fff" stroke="#adb5bd" stroke-width="1.2"/>'
            v = G[r][c] or (X[r][c] if sol else 0)
            if v: o += f'<text x="{x + S / 2}" y="{y + S / 2 + 10}" font-size="28" font-weight="{700 if G[r][c] else 400}" fill="{"#212529" if G[r][c] else "#1971c2"}" text-anchor="middle" font-family="sans-serif">{v}</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    def dot(cx, cy, k): return f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#222" if k == "B" else "#fff"}" stroke="#222" stroke-width="2.2"/>' if k in "BW" else ""
    for r in range(N):
        for c in range(N - 1): o += dot((c + 1) * S, r * S + S / 2, p["H"][r][c])
    for r in range(N - 1):
        for c in range(N): o += dot(c * S + S / 2, (r + 1) * S, p["V"][r][c])
    return f'<svg viewBox="-9 -9 {N * S + 18} {N * S + 18}" style="width:100%;height:100%;display:block">{o}</svg>'
def kropki():
    P = _json.load(open(HERE / "kropki_round48.json")); lev = {6: "Medium", 7: "Hard"}
    ex = {"N": 4, "given": [[0] * 4 for _ in range(4)], "solution": [[1, 2, 3, 4], [3, 4, 1, 2], [4, 3, 2, 1], [2, 1, 4, 3]]}
    X = ex["solution"]
    def rel(a, b): return "B" if a == 2 * b or b == 2 * a else ("W" if abs(a - b) == 1 else ".")
    ex["H"] = [[rel(X[r][c], X[r][c + 1]) for c in range(3)] for r in range(4)]; ex["V"] = [[rel(X[r][c], X[r + 1][c]) for c in range(4)] for r in range(3)]
    intro = pg("Kropki Puzzles", f"{len(P)} dot logic puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>1. Fill every row and every column with the numbers 1 up to the grid size (1–6 or 1–7), each exactly once.<br>2. A <b>white dot</b> between two squares means the numbers are <b>consecutive</b> (they differ by 1, like 4 and 5).<br>3. A <b>black dot</b> means one number is <b>double</b> the other (like 3 and 6). Between 1 and 2 the dot is always black.<br>4. <b>No dot</b> means neither is true: the two numbers are not consecutive and neither is double the other.<br>There are no starting numbers: the dots alone lead to exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· A black dot can only join pairs like 1–2, 2–4, 3–6. So a black dot never touches 5 or 7.<br>· A run of white dots forms a chain of consecutive numbers.<br>· Squares with no dots at all are strong clues too: cross off every number that would need a dot.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:130pt;height:130pt">{_kr_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_kr_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–16|Medium|6 × 6 (numbers 1–6)", "17–30|Hard|7 × 7 (numbers 1–7)"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']} · numbers 1–{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_kr_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_kr_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Circles
def _circ(lab, kind="r", part="full", sz=105):
    cx, cy, R = 50, 50, 38; o = ""
    if part == "full": o += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="var(--s)" stroke="#222" stroke-width="2"/>'
    elif part == "semi": o += f'<path d="M{cx - R},{cy + 10} A{R},{R} 0 0 1 {cx + R},{cy + 10} Z" fill="var(--s)" stroke="#222" stroke-width="2"/>'; cy += 10
    else: o += f'<path d="M{cx - 30},{cy + 30} L{cx - 30},{cy + 30 - 66} A66,66 0 0 1 {cx - 30 + 66},{cy + 30} Z" fill="var(--s)" stroke="#222" stroke-width="2"/>'
    if part == "quarter":
        o += f'<text x="{cx + 3}" y="{cy + 44}" font-size="12" text-anchor="middle" font-family="sans-serif">{lab}</text>'
    elif kind == "r":
        o += f'<line x1="{cx}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="#c92a2a" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="2.5" fill="#222"/><text x="{cx + R / 2}" y="{cy - 5}" font-size="12" text-anchor="middle" font-family="sans-serif">{lab}</text>'
    else:
        o += f'<line x1="{cx - R}" y1="{cy}" x2="{cx + R}" y2="{cy}" stroke="#1971c2" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="2.5" fill="#222"/><text x="{cx}" y="{cy - 5}" font-size="12" text-anchor="middle" font-family="sans-serif">{lab}</text>'
    return f'<svg viewBox="-10 0 120 100" style="width:{sz}pt;height:{sz * 100 / 120}pt;flex:none">{o}</svg>'
def _cgrid_pics(items, cols=4):
    return '<div style="flex:1;display:grid;grid-template-columns:repeat(' + str(cols) + ',1fr);grid-auto-rows:1fr;gap:6pt">' + "".join(
        f'<div class="box" style="display:flex;flex-direction:column;align-items:center;font-size:11.5pt;padding:4pt"><span style="align-self:flex-start"><b>{k + 1}.</b> {t}</span>{pic}<span style="margin-top:auto;align-self:stretch;text-align:right">= __________</span></div>' for k, (t, pic) in enumerate(items)) + '</div>'
def _f1(x): return f"{x:,.1f}"
def circles():
    rnd = _r.Random(4802); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    def addp(t, tip, inst, items, a, cols=4): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + _cgrid_pics(items, cols))); ans.append((t, a))
    PARTS = '<div class="box" style="flex:none;display:flex;gap:14pt;align-items:center;margin-bottom:6pt"><svg viewBox="0 0 220 200" style="width:170pt;height:155pt;flex:none"><circle cx="100" cy="100" r="80" fill="var(--s)" stroke="#222" stroke-width="2.5"/>' \
        '<line x1="100" y1="100" x2="180" y2="100" stroke="#c92a2a" stroke-width="2.5"/><text x="140" y="94" font-size="13" text-anchor="middle" font-family="sans-serif">A</text>' \
        '<line x1="43" y1="43" x2="157" y2="157" stroke="#1971c2" stroke-width="2.5"/><text x="66" y="84" font-size="13" font-family="sans-serif">B</text>' \
        '<line x1="30" y1="138" x2="100" y2="180" stroke="#2b8a3e" stroke-width="2.5"/><text x="55" y="172" font-size="13" font-family="sans-serif">C</text>' \
        '<line x1="100" y1="20" x2="205" y2="20" stroke="#e8590c" stroke-width="2.5"/><line x1="-5" y1="20" x2="100" y2="20" stroke="#e8590c" stroke-width="2.5"/><text x="190" y="14" font-size="13" font-family="sans-serif">D</text>' \
        '<circle cx="100" cy="100" r="3" fill="#222"/><text x="106" y="114" font-size="13" font-family="sans-serif">E</text>' \
        '<path d="M150 38 A80 80 0 0 1 178 80" fill="none" stroke="#862e9c" stroke-width="5"/><text x="172" y="52" font-size="13" font-family="sans-serif">F</text></svg>' \
        '<div style="font-size:12.5pt;line-height:1.9">Write the letter for each part:<br>radius ____ &nbsp; diameter ____<br>chord ____ &nbsp; tangent ____<br>centre ____ &nbsp; arc ____</div></div>'
    rs = rnd.sample(range(2, 40), 8); ds = [2 * x for x in rnd.sample(range(3, 45), 8)]
    add("Parts of a circle", "The <b>radius</b> goes from the centre to the edge. The <b>diameter</b> goes right across through the centre, so it is 2 × the radius. The <b>circumference</b> is the distance all the way round.", "Label the diagram, then find the missing radius or diameter.",
        [f"radius {x} cm → diameter ______" for x in rs] + [f"diameter {x} mm → radius ______" for x in ds], [f"{2 * x} cm" for x in rs] + [f"{x // 2} mm" for x in ds] + ["Diagram: A radius, B diameter, C chord, D tangent, E centre, F arc"], cols=2, fs=14, extra=PARTS)
    D = rnd.sample(range(2, 30), 12)
    addp("Circumference from the diameter", "<b>C = π × d</b>. Use π ≈ 3.14 (or the π button) and round to 1 decimal place. Example: d = 10 cm, C = 3.14 × 10 = 31.4 cm.", "Find the circumference of each circle.", [("C = ?", _circ(f"{d} cm", "d")) for d in D], [f"{_f1(_pi * d)} cm" for d in D])
    R = rnd.sample(range(1, 25), 12)
    addp("Circumference from the radius", "Double the radius to get the diameter first, then <b>C = π × d</b> (or use <b>C = 2 × π × r</b>). r = 5 cm, d = 10 cm, C ≈ 31.4 cm.", "Find the circumference of each circle.", [("C = ?", _circ(f"{r} m", "r")) for r in R], [f"{_f1(2 * _pi * r)} m" for r in R])
    R = rnd.sample(range(1, 21), 12)
    addp("Area from the radius", "<b>A = π × r²</b>: square the radius first, then multiply by π. r = 3 cm: A = 3.14 × 9 ≈ 28.3 cm². Area is measured in square units.", "Find the area of each circle.", [("A = ?", _circ(f"{r} cm", "r")) for r in R], [f"{_f1(_pi * r * r)} cm²" for r in R])
    D = [2 * x for x in rnd.sample(range(1, 16), 6)] + rnd.sample([3, 5, 7, 9, 11, 13, 15, 17], 6)
    addp("Area from the diameter", "Halve the diameter to get the radius first! d = 8 cm, r = 4 cm, A = π × 4² ≈ 50.3 cm². A common mistake is squaring the diameter.", "Find the area of each circle.", [("A = ?", _circ(f"{d} cm", "d")) for d in D], [f"{_f1(_pi * (d / 2) ** 2)} cm²" for d in D])
    qs = []; a = []
    for _ in range(5):
        d = rnd.randint(4, 40); qs.append(f"C = {_f1(_pi * d)} cm. Find the diameter."); a.append(f"{d} cm")
    for _ in range(5):
        r = rnd.randint(2, 30); qs.append(f"C = {_f1(2 * _pi * r)} m. Find the radius."); a.append(f"{r} m")
    for _ in range(6):
        r = rnd.randint(2, 15); qs.append(f"A = {_f1(_pi * r * r)} cm². Find the radius."); a.append(f"{r} cm")
    add("Working backwards", "Undo the formula. From the circumference: d = C ÷ π. From the area: r² = A ÷ π, then take the square root. Round to the nearest whole number.", "Find the missing measurement.", qs, a, cols=1, fs=14)
    items = []; a = []
    for _ in range(4):
        d = rnd.choice([4, 6, 8, 10, 12, 14, 20]); items.append(("Area of the semicircle", _circ(f"{d} cm", "d", "semi"))); a.append(f"{_f1(_pi * (d / 2) ** 2 / 2)} cm²")
    for _ in range(4):
        d = rnd.choice([6, 8, 10, 12, 16, 18]); items.append(("Perimeter of the semicircle", _circ(f"{d} cm", "d", "semi"))); a.append(f"{_f1(_pi * d / 2 + d)} cm")
    for _ in range(4):
        r = rnd.choice([2, 3, 4, 5, 6, 8, 10]); items.append((f"Area of the quarter circle", _circ(f"r = {r} cm", "r", "quarter"))); a.append(f"{_f1(_pi * r * r / 4)} cm²")
    addp("Semicircles and quarter circles", "A semicircle is half a circle: area = π × r² ÷ 2. Its perimeter is half the circumference <b>plus the straight diameter</b>. A quarter circle has area π × r² ÷ 4.", "Round to 1 decimal place.", items, a, cols=4)
    WP = [("A round table has a diameter of 1.2 m. How far is it around the edge?", "3.8 m"), ("A bike wheel has a radius of 35 cm. How far does the bike go in one turn of the wheel?", "219.9 cm (≈ 2.2 m)"), ("A circular pond has a radius of 3 m. What is its area?", "28.3 m²"),
          ("A pizza is 30 cm across. What is its area? How much is half of it?", "706.9 cm²; 353.4 cm²"), ("A running track's bend is a semicircle with diameter 64 m. How long is the bend?", "100.5 m"), ("Ribbon goes once around a cake tin with diameter 20 cm. How much ribbon is needed (add 3 cm overlap)?", "65.8 cm"),
          ("A circular rug has an area of 12.6 m². Roughly what is its radius?", "2 m"), ("Which has the bigger area: a circle with radius 5 cm or a square with side 9 cm?", "circle 78.5 cm² vs square 81 cm²: the square")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working. Use π ≈ 3.14 and round to 1 decimal place.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Circles Worksheets: Area and Circumference", len(sheets), f"{len(sheets)} worksheets for ages about 11 to 14: parts of a circle, radius and diameter, circumference from the diameter and the radius, area from the radius and the diameter, working backwards, semicircles and quarter circles and real-life word problems, with diagrams, answers and a certificate.",
                   ["C = π × d = 2πr, and A = πr².", "Check: is it the radius or the diameter you've been given?", "Square the radius before multiplying by π."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("CIRCLES", "Circle champion!", "for finishing all the circles sheets")]

# 3. Inequalities
def _nl(v=None, op=None, v2=None, op2=None, lo=-6, hi=6, sz=250):
    W = 300; S = (W - 30) / (hi - lo); X = lambda t: 15 + (t - lo) * S; y = 22; o = f'<line x1="4" y1="{y}" x2="{W - 4}" y2="{y}" stroke="#222" stroke-width="1.6"/><path d="M4 {y} l7 -4 v8 z M{W - 4} {y} l-7 -4 v8 z" fill="#222"/>'
    for t in range(lo, hi + 1): o += f'<line x1="{X(t)}" y1="{y - 5}" x2="{X(t)}" y2="{y + 5}" stroke="#222" stroke-width="1.2"/><text x="{X(t)}" y="{y + 18}" font-size="10" text-anchor="middle" font-family="sans-serif">{_m(t)}</text>'
    def mark(t, closed): return f'<circle cx="{X(t)}" cy="{y}" r="5" fill="{"#c92a2a" if closed else "#fff"}" stroke="#c92a2a" stroke-width="2.2"/>'
    if v is not None and v2 is None:
        end = W - 8 if op in (">", "≥") else 8; o = o + f'<line x1="{X(v)}" y1="{y}" x2="{end}" y2="{y}" stroke="#c92a2a" stroke-width="4"/>' + mark(v, op in ("≥", "≤"))
    elif v is not None:
        o += f'<line x1="{X(v)}" y1="{y}" x2="{X(v2)}" y2="{y}" stroke="#c92a2a" stroke-width="4"/>' + mark(v, op == "≤") + mark(v2, op2 == "≤")
    return f'<svg viewBox="0 0 {W} 44" style="width:{sz}pt;height:{sz * 44 / W}pt;flex:none">{o}</svg>'
def inequalities():
    rnd = _r.Random(4803); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    qs = []; a = []
    for _ in range(20):
        k = rnd.choice(["int", "int", "neg", "dec", "frac"])
        if k == "int": x, y = rnd.randint(0, 99), rnd.randint(0, 99); sx, sy = str(x), str(y)
        elif k == "neg": x, y = rnd.randint(-15, 5), rnd.randint(-15, 5); sx, sy = _m(x), _m(y)
        elif k == "dec": x, y = round(rnd.uniform(0, 5), rnd.choice([1, 2])), round(rnd.uniform(0, 5), 1); sx, sy = str(x), str(y)
        else: x, y = rnd.choice([(0.5, "½"), (0.25, "¼"), (0.75, "¾"), (1 / 3, "⅓")]), rnd.choice([0.3, 0.5, 0.6, 0.2, 0.75]); sx, sy = x[1], str(y); x = x[0]
        qs.append(f"{sx} &nbsp; ◯ &nbsp; {sy}"); a.append("<" if x < y else (">" if x > y else "="))
    add("Comparing with < and >", "The symbol points to the smaller number, like a mouth eating the bigger one: 3 < 8 (3 is less than 8), 8 > 3. With negatives, the further left on the number line, the smaller: −7 < −2.", "Write <, > or = in each circle.", qs, a, cols=2, fs=16)
    qs = []; a = []; seen = set()
    while len(qs) < 10:
        v = rnd.randint(-4, 4); op = rnd.choice(["<", ">", "≤", "≥"])
        if (v, op) in seen: continue
        seen.add((v, op)); qs.append(_nl(v, op, sz=230) + "&nbsp; x ____"); a.append(f"x {op} {_m(v)}")
    add("Reading number lines", "An <b>open circle</b> ○ means the number is NOT included (< or >). A <b>filled circle</b> ● means it IS included (≤ or ≥). The arrow shows which way the values go.", "Write the inequality shown on each number line.", qs, a, cols=1, fs=13)
    qs = []; a = []; seen = set()
    while len(qs) < 10:
        v = rnd.randint(-4, 4); op = rnd.choice(["<", ">", "≤", "≥"])
        if (v, op) in seen: continue
        seen.add((v, op)); qs.append(f'<span style="width:70pt;display:inline-block">x {op} {_m(v)}</span>' + _nl(sz=230)); a.append(f"{'filled' if op in '≤≥' else 'open'} circle at {_m(v)}, arrow {'right' if op in '>≥' else 'left'}")
    add("Drawing inequalities", "Put a circle on the number (filled for ≤ or ≥, open for < or >), then draw the arrow: to the right for greater than, to the left for less than.", "Show each inequality on the number line.", qs, a, cols=1, fs=13)
    qs = []; a = []
    for _ in range(14):
        lo = rnd.randint(-6, 3); hi = lo + rnd.randint(2, 5); o1, o2 = rnd.choice(["<", "≤"]), rnd.choice(["<", "≤"])
        vals = [t for t in range(lo, hi + 1) if (t > lo or o1 == "≤") and (t < hi or o2 == "≤")]
        qs.append(f"{_m(lo)} {o1} x {o2} {_m(hi)}: &nbsp; ________________"); a.append(", ".join(_m(t) for t in vals))
    add("Listing whole numbers", "List every integer (whole number) that fits. −2 < x ≤ 3 means x is bigger than −2 (not including it) and up to 3 (including it): −1, 0, 1, 2, 3.", "List the integers that satisfy each inequality.", qs, a, cols=1, fs=14)
    qs = []; a = []
    for _ in range(18):
        k = rnd.choice(["+", "−", "×", "÷"]); v = rnd.choice("xyn"); op = rnd.choice(["<", ">", "≤", "≥"]); s = rnd.randint(-5, 12); c = rnd.randint(2, 9)
        if k == "+": qs.append(f"{v} + {c} {op} {s + c}"); a.append(f"{v} {op} {_m(s)}")
        elif k == "−": qs.append(f"{v} − {c} {op} {_m(s - c)}"); a.append(f"{v} {op} {_m(s)}")
        elif k == "×": qs.append(f"{c}{v} {op} {_m(c * s)}"); a.append(f"{v} {op} {_m(s)}")
        else: qs.append(f"{v}/{c} {op} {_m(s)}"); a.append(f"{v} {op} {_m(s * c)}")
    add("Solving one-step inequalities", "Solve them just like equations: do the same to both sides. x + 4 > 9 → x > 5. 3x ≤ 12 → x ≤ 4. Keep the same symbol.", "Solve each inequality.", qs, a, cols=3, fs=15)
    qs = []; a = []
    FL = {"<": ">", ">": "<", "≤": "≥", "≥": "≤"}
    for i in range(16):
        v = rnd.choice("xyn"); op = rnd.choice(["<", ">", "≤", "≥"]); s = rnd.randint(-4, 9); c = rnd.randint(2, 6); b = rnd.randint(1, 9) * rnd.choice([1, -1])
        if i < 11: qs.append(f"{c}{v} {'+' if b > 0 else '−'} {abs(b)} {op} {_m(c * s + b)}"); a.append(f"{v} {op} {_m(s)}")
        else: qs.append(f"−{c}{v} {op} {_m(-c * s)}"); a.append(f"{v} {FL[op]} {_m(s)}")
    add("Two-step inequalities", "Undo + and − first, then × and ÷. <b>Watch out:</b> if you multiply or divide by a negative number, flip the sign! −2x < 6 → x > −3.", "Solve each inequality. The last five need the sign flipped.", qs, a, cols=2, fs=15)
    qs = []; a = []
    for _ in range(10):
        lo = rnd.randint(-3, 3); hi = lo + rnd.randint(2, 5); c = rnd.randint(1, 8); m = rnd.choice([1, 2, 3])
        L_, H_ = m * lo + c, m * hi + c; e = f"{m if m > 1 else ''}x + {c}"
        qs.append(f"{_m(L_)} < {e} ≤ {_m(H_)}"); a.append(f"{_m(lo)} < x ≤ {_m(hi)}")
    add("Double inequalities", "Do the same thing to all three parts: 3 < x + 2 ≤ 8 → subtract 2 from every part → 1 < x ≤ 6.", "Solve each double inequality.", qs, a, cols=2, fs=15)
    WP = [("You must be at least 120 cm tall to ride. Write this as an inequality for height h.", "h ≥ 120"), ("A lift holds less than 8 people. Write an inequality for the number of people p.", "p < 8 (p ≤ 7)"), ("Sam has 20 to spend. Books cost 6 each. Write and solve an inequality for the number of books b.", "6b ≤ 20, b ≤ 3.33: up to 3 books"),
          ("A taxi costs 4 plus 2 per km. Mia has 15. How far can she go?", "4 + 2k ≤ 15, k ≤ 5.5 km"), ("Three times a number, minus 5, is more than 16. What can the number be?", "3n − 5 > 16, n > 7"), ("A film is rated for ages 12 and over but under 18 for the youth price. Write this for age a.", "12 ≤ a < 18"),
          ("The temperature stayed above −3 °C and at most 4 °C. List the whole-number temperatures possible.", "−2, −1, 0, 1, 2, 3, 4"), ("A box holds at most 25 kg. Each parcel weighs 3 kg and the box weighs 1 kg. How many parcels fit?", "3p + 1 ≤ 25, p ≤ 8")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Write an inequality, then solve it.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Inequalities Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 11 to 14: comparing numbers with < and >, reading and drawing inequalities on number lines, listing integers, solving one-step, two-step and double inequalities (including flipping the sign) and word problems, plus answers and a certificate.",
                   ["< and > mean open circles; ≤ and ≥ mean filled circles.", "Solve inequalities like equations.", "Multiply or divide by a negative: flip the sign."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("INEQUALITIES", "Inequality expert!", "for finishing all the inequalities sheets")]

# 4. Figurative language
def _lines(h=27): return f'<div style="flex:1;min-height:0;overflow:hidden;background:repeating-linear-gradient(#fff 0 {h}pt,#adb5bd {h}pt {h + .8}pt)"></div>'
def figurative():
    rnd = _r.Random(4804); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=13.5, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    SM = [("The baby's skin was as soft as silk.", "S"), ("My brother is a couch potato.", "M"), ("She ran like the wind.", "S"), ("The classroom was a zoo.", "M"), ("His voice was music to my ears.", "M"), ("The lake was like a mirror.", "S"),
          ("Time is money.", "M"), ("He was as busy as a bee.", "S"), ("The stars were diamonds in the sky.", "M"), ("She eats like a bird.", "S"), ("My teacher is a walking dictionary.", "M"), ("The snow was a white blanket over the town.", "M"),
          ("The cake was as light as a feather.", "S"), ("Life is a rollercoaster.", "M"), ("He fought like a lion.", "S"), ("Her smile was as bright as the sun.", "S")]
    rnd.shuffle(SM)
    add("Simile or metaphor?", "A <b>simile</b> compares two things using <b>like</b> or <b>as</b>: 'as brave as a lion'. A <b>metaphor</b> says something IS something else: 'he is a lion in battle'.", "Circle S for simile or M for metaphor.", [f"{q} &nbsp;<span style='margin-left:auto'>S &nbsp; / &nbsp; M</span>" for q, _ in SM], [x for _, x in SM], cols=1, fs=13.5)
    CS = [("as cold as", "ice"), ("as busy as a", "bee"), ("as quiet as a", "mouse"), ("as light as a", "feather"), ("as strong as an", "ox"), ("as white as", "snow"), ("as slow as a", "snail / tortoise"), ("as brave as a", "lion"), ("as blind as a", "bat"), ("as hard as", "nails / rock"),
          ("as flat as a", "pancake"), ("as sly as a", "fox"), ("as fit as a", "fiddle"), ("as cool as a", "cucumber"), ("as good as", "gold"), ("as sharp as a", "knife / tack"), ("sleeps like a", "log / baby"), ("swims like a", "fish")]
    add("Complete the simile", "Many similes are well-known sayings. Finish each one with the usual ending, or make up a better one of your own! Both count.", "Finish each simile.", [f"{q} ____________" for q, _ in CS], [x for _, x in CS], cols=2, fs=14)
    MM = [("The world is a stage.", "life is like a play; we all have parts"), ("My room is a pigsty.", "it's very messy"), ("She has a heart of gold.", "she is very kind"), ("The test was a breeze.", "it was very easy"), ("He is the black sheep of the family.", "he is different from / gets in more trouble than the rest"),
          ("Her words were daggers.", "they were hurtful"), ("The city is a jungle.", "it is busy, wild or dangerous"), ("My dad is a night owl.", "he stays up late"), ("That news was a bombshell.", "it was a big shock"), ("His memory is a sieve.", "he forgets things easily")]
    add("What does the metaphor mean?", "Ask: what two things are being compared, and what do they have in common? 'The classroom was a zoo' means it was noisy and wild, like animals in a zoo.", "Explain what each metaphor really means.", [f"{q}<br><span class='small'>It means:</span> ___________________________________" for q, _ in MM], [x for _, x in MM], cols=1, fs=13)
    PP = [("The wind howled through the trees.", "wind – howled"), ("The sun smiled down on us.", "sun – smiled"), ("My alarm clock yelled at me to get up.", "alarm clock – yelled"), ("The leaves danced in the breeze.", "leaves – danced"), ("The old house groaned in the storm.", "house – groaned"),
          ("Lightning danced across the sky.", "lightning – danced"), ("The flowers begged for water.", "flowers – begged"), ("The car coughed and spluttered.", "car – coughed, spluttered"), ("The waves whispered on the shore.", "waves – whispered"), ("My tummy grumbled angrily.", "tummy – grumbled angrily"),
          ("The moon peeked out from behind a cloud.", "moon – peeked"), ("The pencil raced across the page.", "pencil – raced")]
    add("Personification", "<b>Personification</b> gives human actions or feelings to things that aren't human: 'the trees whispered'. Trees can't really whisper!", "Underline the object and circle the human action.", [q for q, _ in PP], [x for _, x in PP], cols=1, fs=15)
    ID = [("It's raining cats and dogs.", "it's raining very heavily"), ("Break a leg!", "good luck (before a performance)"), ("That costs an arm and a leg.", "it is very expensive"), ("I'm feeling under the weather.", "I feel ill"), ("Let's call it a day.", "let's stop working"), ("He spilled the beans.", "he told a secret"),
          ("It's a piece of cake.", "it's very easy"), ("Hold your horses.", "wait, be patient"), ("She let the cat out of the bag.", "she revealed a secret by accident"), ("We only go there once in a blue moon.", "very rarely"), ("We're in the same boat.", "we're in the same situation"), ("Hit the sack.", "go to bed")]
    lets = "ABCDEFGHIJKL"; order = list(range(len(ID))); rnd.shuffle(order)
    box = '<div class="box" style="flex:none;font-size:12pt;line-height:1.6;margin-bottom:6pt;columns:2"><b>Meanings</b><br>' + "<br>".join(f"<b>{lets[k]}</b> &nbsp;{ID[j][1]}" for k, j in enumerate(order)) + '</div>'
    add("Idioms", "An <b>idiom</b> is a saying that means something different from its words. Nobody's pets fall from the sky when 'it's raining cats and dogs'!", "Write the letter of the matching meaning next to each idiom.", [f"{q} &nbsp;<span style='margin-left:auto'>____</span>" for q, _ in ID], [lets[order.index(j)] for j in range(len(ID))], cols=1, fs=14, extra=box)
    HO = [("I've told you a million times!", "hyperbole"), ("Buzz! went the bee.", "onomatopoeia"), ("Sally sells seashells by the seashore.", "alliteration"), ("My bag weighs a ton.", "hyperbole"), ("The bacon sizzled in the pan.", "onomatopoeia"), ("Big brown bears bounce on beds.", "alliteration"),
          ("I'm so hungry I could eat a horse.", "hyperbole"), ("The door creaked open.", "onomatopoeia"), ("Peter picked a peck of peppers.", "alliteration"), ("This queue is taking forever.", "hyperbole"), ("Crash! The plates hit the floor.", "onomatopoeia"), ("Tiny Tim tiptoed to the tent.", "alliteration"),
          ("My grandad is a thousand years old!", "hyperbole"), ("The clock went tick-tock.", "onomatopoeia"), ("Wild winds whipped the waves.", "alliteration"), ("I nearly died of embarrassment.", "hyperbole")]
    rnd.shuffle(HO)
    add("Hyperbole, onomatopoeia or alliteration?", "<b>Hyperbole</b> is a huge exaggeration ('I've told you a million times'). <b>Onomatopoeia</b> is a word that sounds like its noise (buzz, splash). <b>Alliteration</b> repeats the same first sound (silly snakes slither).", "Write H, O or A for each sentence.", [f"{q} &nbsp;<span style='margin-left:auto'>____</span>" for q, _ in HO], [x[0].upper() for _, x in HO], cols=1, fs=13.5)
    MX = [("The thunder grumbled like an old man.", "simile (and personification)"), ("She's a shining star.", "metaphor"), ("Boom! The fireworks began.", "onomatopoeia"), ("The trees waved their arms.", "personification"), ("I've got a mountain of homework.", "hyperbole / metaphor"), ("Kevin kicked the crunchy cans.", "alliteration"),
          ("His hands were as cold as ice.", "simile"), ("Don't cry over spilt milk.", "idiom"), ("The computer died on me.", "personification"), ("My heart is a drum.", "metaphor"), ("The bees buzzed busily.", "alliteration (and onomatopoeia)"), ("She's got her head in the clouds.", "idiom"),
          ("The sea swallowed the ship.", "personification"), ("I could sleep for a year.", "hyperbole"), ("He's as stubborn as a mule.", "simile"), ("Hiss! went the angry cat.", "onomatopoeia")]
    rnd.shuffle(MX)
    add("Name the device", "Look for clues: <b>like/as</b> = simile; <b>is/was</b> something else = metaphor; an object doing human things = personification; a noise word = onomatopoeia; same first sounds = alliteration; huge exaggeration = hyperbole; a saying = idiom.", "Write the type of figurative language. Some have two!", [f"{q}<br>______________________" for q, _ in MX], [x for _, x in MX], cols=2, fs=12.5)
    WY = [("a simile about the sun", "e.g. The sun was as hot as an oven."), ("a metaphor about your bedroom", "e.g. My bedroom is a cave."), ("personification about the rain", "e.g. The rain drummed its fingers on the roof."), ("alliteration about a snake", "e.g. Sneaky Sid slithered silently."),
          ("onomatopoeia about a kitchen", "e.g. The kettle whistled and the toast popped."), ("hyperbole about being tired", "e.g. I'm so tired I could sleep for a week."), ("a simile about a cat", "e.g. The cat was as quiet as a shadow."), ("a metaphor about school", "e.g. The playground was a battlefield."),
          ("personification about a car", "e.g. The old car groaned up the hill."), ("an idiom you know (and its meaning)", "e.g. Piece of cake: very easy.")]
    add("Write your own", "Use the rules from earlier sheets. There are no wrong answers as long as it's the right kind of figurative language, so be creative!", "Write one sentence for each.", [f"Write {q}:<br>_____________________________________________" for q, _ in WY], [x for _, x in WY], cols=1, fs=13)
    chk = '<div class="box" style="flex:none;font-size:12pt;margin-bottom:6pt"><b>Use at least one of each:</b> &nbsp; ☐ simile &nbsp; ☐ metaphor &nbsp; ☐ personification &nbsp; ☐ onomatopoeia &nbsp; ☐ alliteration &nbsp; ☐ hyperbole</div>'
    sheets.append(_ws("Writing challenge: the storm", len(sheets) + 1, "Describe a thunderstorm at night. Tick each device when you've used it.", chk + _lines())); ans.append(("Writing challenge: the storm", ["Answers will vary: check that each ticked device is used correctly."]))
    intro = _intro("Figurative Language Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 8 to 12: similes, metaphors, personification, idioms, hyperbole, onomatopoeia and alliteration, naming the device, writing your own and a descriptive writing challenge, plus answers and a certificate.",
                   ["Like or as? It's a simile.", "Read idioms for their meaning, not their words.", "Use figurative language to make writing vivid."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("FIGURATIVE LANGUAGE", "Word wizard!", "for finishing all the figurative language sheets")]

# 5. Contractions
def contractions():
    rnd = _r.Random(4805); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=16, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    NOT = [("do not", "don't"), ("does not", "doesn't"), ("did not", "didn't"), ("is not", "isn't"), ("are not", "aren't"), ("was not", "wasn't"), ("were not", "weren't"), ("has not", "hasn't"), ("have not", "haven't"), ("had not", "hadn't"),
           ("cannot", "can't"), ("could not", "couldn't"), ("should not", "shouldn't"), ("would not", "wouldn't"), ("will not", "won't"), ("must not", "mustn't")]
    add("Contractions with not", "A <b>contraction</b> squashes two words into one. The <b>apostrophe</b> (') goes where the missing letters were: do not → don't (the o is missing). Tricky one: will not → won't.", "Write the contraction.", [f"{a} → ________" for a, _ in NOT], [b for _, b in NOT])
    BE = [("I am", "I'm"), ("you are", "you're"), ("he is", "he's"), ("she is", "she's"), ("it is", "it's"), ("we are", "we're"), ("they are", "they're"), ("that is", "that's"), ("there is", "there's"), ("what is", "what's"), ("who is", "who's"), ("where is", "where's"), ("here is", "here's"), ("let us", "let's")]
    add("Contractions with am, is and are", "am → 'm, is → 's, are → 're. So I am → I'm, she is → she's, they are → they're. Let us → let's.", "Write the contraction.", [f"{a} → ________" for a, _ in BE], [b for _, b in BE])
    WW = [("I will", "I'll"), ("you will", "you'll"), ("he will", "he'll"), ("she will", "she'll"), ("we will", "we'll"), ("they will", "they'll"), ("it will", "it'll"), ("that will", "that'll"), ("I would", "I'd"), ("you would", "you'd"), ("he would", "he'd"), ("she would", "she'd"), ("we would", "we'd"), ("they would", "they'd")]
    add("Contractions with will and would", "will → 'll (I'll), would → 'd (I'd). The apostrophe stands in for 'wi' or 'woul'.", "Write the contraction.", [f"{a} → ________" for a, _ in WW], [b for _, b in WW])
    HV = [("I have", "I've"), ("you have", "you've"), ("we have", "we've"), ("they have", "they've"), ("I had", "I'd"), ("you had", "you'd"), ("he had", "he'd"), ("she had", "she'd"), ("could have", "could've"), ("should have", "should've"), ("would have", "would've"), ("might have", "might've"), ("must have", "must've"), ("who have", "who've")]
    add("Contractions with have and had", "have → 've (I've), had → 'd (I'd). Careful: it's 'could have' (could've), never 'could of'!", "Write the contraction.", [f"{a} → ________" for a, _ in HV], [b for _, b in HV])
    _seen = set(); AL = []
    for a_, b_ in rnd.sample(NOT + BE + WW + HV, len(NOT + BE + WW + HV)):
        if b_ not in _seen and len(AL) < 20: _seen.add(b_); AL.append((a_, b_))
    AMB = {"I'd": "I had / I would", "you'd": "you had / you would", "he'd": "he had / he would", "she'd": "she had / she would", "we'd": "we had / we would", "they'd": "they had / they would", "he's": "he is / he has", "she's": "she is / she has", "it's": "it is / it has"}
    add("Back to two words", "Think about which letters the apostrophe replaces. Some have two answers: he'd can be 'he had' or 'he would', and it's can be 'it is' or 'it has'.", "Write the two words each contraction stands for.", [f"{b} → ______________" for _, b in AL], [AMB.get(b, a) for a, b in AL], cols=2, fs=15)
    FS = [("She ______ coming to the party.", "is not", "isn't"), ("______ go to the park after lunch.", "Let us", "Let's"), ("I ______ find my shoes anywhere.", "cannot", "can't"), ("______ going to be late!", "We are", "We're"), ("He ______ like broccoli.", "does not", "doesn't"), ("______ been to Spain twice.", "I have", "I've"),
          ("They ______ finished yet.", "have not", "haven't"), ("______ help you carry that.", "I will", "I'll"), ("You ______ touch the oven.", "must not", "mustn't"), ("______ my favourite book.", "That is", "That's"), ("We ______ see the film, it was sold out.", "could not", "couldn't"), ("______ raining again.", "It is", "It's"),
          ("I ______ do that if I were you.", "would not", "wouldn't"), ("______ your coat?", "Where is", "Where's")]
    add("Fill the gap", "Read the words in brackets and squash them into a contraction. Start a sentence with a capital letter: We are → We're.", "Write the contraction for the words in brackets.", [f"{q} <span class='small'>({w})</span>" for q, w, _ in FS], [c for _, _, c in FS], cols=1, fs=15)
    HM = [("______ tail was wagging. (Its / It's)", "Its"), ("______ time for bed. (Its / It's)", "It's"), ("Is this ______ bag? (your / you're)", "your"), ("______ my best friend. (Your / You're)", "You're"), ("______ going to win! (Their / There / They're)", "They're"), ("Put it over ______. (their / there / they're)", "there"),
          ("The children ate ______ lunch. (their / there / they're)", "their"), ("______ is the ball? (Who's / Whose)", "Whose"), ("______ at the door? (Who's / Whose)", "Who's"), ("The dog hurt ______ paw. (its / it's)", "its"), ("I think ______ right. (your / you're)", "you're"), ("______ are three cats. (Their / There / They're)", "There"),
          ("______ been a long day. (Its / It's)", "It's"), ("Did you finish ______ homework? (your / you're)", "your")]
    rnd.shuffle(HM)
    add("Tricky pairs", "An apostrophe means letters are missing. <b>it's</b> = it is, <b>you're</b> = you are, <b>they're</b> = they are, <b>who's</b> = who is. Without the apostrophe (its, your, their, whose) the word shows who something belongs to.", "Write the correct word in each gap.", [q for q, _ in HM], [x for _, x in HM], cols=1, fs=14.5)
    RW = [("I am happy that you are here.", "I'm happy that you're here."), ("We have not got any milk.", "We haven't got any milk."), ("She will not eat her peas.", "She won't eat her peas."), ("They are sure it is true.", "They're sure it's true."), ("I do not think he is ready.", "I don't think he's ready."),
          ("You should have told me.", "You should've told me."), ("Let us see what is inside.", "Let's see what's inside."), ("He could not hear because it was not loud.", "He couldn't hear because it wasn't loud."), ("We will tell you when we are done.", "We'll tell you when we're done."), ("There is nothing I would not do.", "There's nothing I wouldn't do.")]
    add("Rewrite with contractions", "Look for pairs of words that can be squashed together. Most sentences have two!", "Rewrite each sentence using contractions.", [f"{q}<br>____________________________________________" for q, _ in RW], [x for _, x in RW], cols=1, fs=14)
    PARA = "It's Saturday and I can't wait! We're going to the beach, but Mum says we mustn't forget the sun cream. Dad's made sandwiches and they're in the cool box. I've packed my bucket, though I don't know where my spade is. If it doesn't rain, we'll stay all day. My sister says she won't swim, but I'd bet she will!"
    CF = ["It's = it is", "can't = cannot", "We're = we are", "mustn't = must not", "Dad's = Dad has", "they're = they are", "I've = I have", "don't = do not", "doesn't = does not", "we'll = we will", "won't = will not", "I'd = I would"]
    tb = f'<div class="box" style="flex:none;font-size:15pt;line-height:1.9;margin-bottom:8pt">{PARA}</div>' + ltbl(["Contraction", "Two words"], ["40%", ""], [""] * 12, 24, True)
    sheets.append(_ws("Contraction hunt", len(sheets) + 1, "Find and circle 12 contractions in the story. Write each one and its two words in the table.", tb)); ans.append(("Contraction hunt", CF))
    intro = _intro("Contractions Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 6 to 9: contractions with not; am, is and are; will and would; have and had; back to two words; filling gaps; tricky pairs (its/it's, your/you're, their/there/they're, whose/who's); rewriting sentences and a contraction hunt, plus answers and a certificate.",
                   ["The apostrophe goes where the letters are missing.", "won't is the odd one out: it means will not.", "Say it in full: if 'it is' fits, write it's."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("CONTRACTIONS", "Apostrophe ace!", "for finishing all the contractions sheets")]

PRODUCTS = [("Kropki-Puzzles", "#212529", "#f1f3f5", kropki), ("Circles-Area-Circumference-Worksheets", "#c92a2a", "#fff5f5", circles), ("Inequalities-Worksheets", "#5f3dc4", "#f3f0ff", inequalities),
            ("Figurative-Language-Worksheets", "#0b7285", "#e3fafc", figurative), ("Contractions-Worksheets", "#e67700", "#fff9db", contractions)]
