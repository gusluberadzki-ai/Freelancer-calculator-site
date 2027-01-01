# Round 47 printables. exec()'d by build_round.py. Reuses all helpers from more_printables40.py (which pulls in 39, 38...).
_s40 = (HERE / "more_printables40.py").read_text(); exec(_s40[:_s40.rindex("PRODUCTS = [")])
_r.seed(47)
from math import sqrt as _sqrt
_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
def _up(x): return str(x).translate(_SUP) if str(x) != "□" else '<span style="position:relative;top:-.45em;font-size:75%">□</span>'

# 1. Suguru
def _sg_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""; R = p["regions"]; G = p["given"]; X = p["solution"]
    for r in range(N):
        for c in range(N):
            x, y = c * S, r * S
            o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{"#f1f3f5" if G[r][c] else "#fff"}" stroke="#ced4da" stroke-width="1"/>'
            v = G[r][c] or (X[r][c] if sol else 0)
            if v: o += f'<text x="{x + S / 2}" y="{y + S / 2 + 10}" font-size="28" font-weight="{700 if G[r][c] else 400}" fill="{"#212529" if G[r][c] else "#1971c2"}" text-anchor="middle" font-family="sans-serif">{v}</text>'
    for r in range(N):
        for c in range(N):
            if c + 1 < N and R[r][c] != R[r][c + 1]: o += f'<line x1="{(c + 1) * S}" y1="{r * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="round"/>'
            if r + 1 < N and R[r][c] != R[r + 1][c]: o += f'<line x1="{c * S}" y1="{(r + 1) * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="round"/>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="4"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def suguru():
    P = _json.load(open(HERE / "suguru_round47.json")); lev = {6: "Easy", 7: "Medium", 8: "Hard"}
    ex = {"N": 4, "regions": [[0, 1, 2, 2], [0, 1, 2, 2], [0, 1, 1, 2], [0, 0, 3, 3]], "given": [[0, 0, 4, 2], [5, 1, 0, 0], [0, 0, 0, 0], [0, 2, 0, 0]], "solution": [[3, 2, 4, 2], [5, 1, 5, 1], [4, 3, 4, 3], [1, 2, 1, 2]]}
    intro = pg("Suguru Puzzles", f"{len(P)} number puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>The grid is divided into outlined regions (shapes) of 1 to 5 squares.<br>1. Fill each region with the numbers 1 up to its size: a region of 3 squares holds 1, 2 and 3; a region of 5 holds 1 to 5.<br>2. The same number can never touch itself, not even diagonally.<br>3. Grey squares with bold numbers are given to start you off.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Start with small regions: a 2-square region next to a given number is often forced.<br>· A number placed in a square rules it out of all eight squares around it.<br>· Look for the only place a number can go in a region.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:130pt;height:130pt">{_sg_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_sg_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|6 × 6", "11–20|Medium|7 × 7", "21–30|Hard|8 × 8"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_sg_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_sg_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

def _t(c, v, first=False):
    """format a term c*v with sign; v '' for constant"""
    if c == 0: return ""
    s = "−" if c < 0 else ("" if first else "+")
    a = abs(c); body = (v if a == 1 and v else f"{a}{v}")
    return (f"{s}{body}" if first else f" {s} {body}")
def _expr(terms):
    out = ""; first = True
    for c, v in terms:
        if c == 0: continue
        out += _t(c, v, first); first = False
    return out or "0"

# 2. Algebraic expressions
def algebra():
    rnd = _r.Random(4701); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    qs = []; a = []; V = "abxymn"
    while len(qs) < 16:
        v = rnd.choice(V); cs = [rnd.choice([1, 2, 3, 4, 5, 6, 7, -1, -2, -3]) for _ in range(rnd.randint(2, 4))]
        if sum(cs) == 0: continue
        qs.append(_expr([(c, v) for c in cs]).replace(" ", " ")); a.append(_expr([(sum(cs), v)]))
    add("Collecting like terms (1)", "Like terms have exactly the same letter. Add or subtract the numbers in front: 3a + 5a − 2a = 6a. If there's no number, it means 1: a = 1a.", "Simplify each expression.", qs, a)
    qs = []; a = []
    while len(qs) < 14:
        v1, v2 = rnd.sample("abxypq", 2); c1 = [rnd.randint(-4, 7) or 1 for _ in range(2)]; c2 = [rnd.randint(-4, 7) or 2 for _ in range(2)]
        k = rnd.choice([0, rnd.randint(1, 9)])
        terms = [(c1[0], v1), (c2[0], v2), (c1[1], v1), (c2[1], v2)] + ([(k, "")] if k else [])
        rnd.shuffle(terms)
        if sum(c1) == 0 or sum(c2) == 0: continue
        qs.append(_expr(terms)); a.append(_expr([(sum(c1), v1), (sum(c2), v2)] + ([(k, "")] if k else [])))
    add("Collecting like terms (2)", "Group each kind of term separately: letters with the same letter, numbers with numbers. 4x + 3y − x + 2y = 3x + 5y. Keep the sign in front of each term with it.", "Simplify by collecting like terms.", qs, a, cols=1, fs=15)
    qs = []; a = []
    for _ in range(18):
        kind = rnd.choice(["mul", "mul2", "sq", "div"])
        p, q_ = rnd.randint(2, 6), rnd.randint(2, 6); v, w = rnd.sample("abxymn", 2)
        if kind == "mul": qs.append(f"{p}{v} × {q_}"); a.append(f"{p * q_}{v}")
        elif kind == "mul2": qs.append(f"{p}{v} × {q_}{w}"); a.append(f"{p * q_}{''.join(sorted(v + w))}")
        elif kind == "sq": qs.append(f"{p}{v} × {v}"); a.append(f"{p}{v}²")
        else: qs.append(f"{p * q_}{v} ÷ {q_}"); a.append(f"{p}{v}")
    add("Multiplying and dividing terms", "Multiply the numbers, then write the letters next to each other: 3a × 4b = 12ab. a × a = a². Divide the numbers: 12x ÷ 3 = 4x.", "Simplify.", qs, a, cols=3, fs=15)
    x, y, z = rnd.randint(2, 6), rnd.randint(1, 5), rnd.randint(-4, -1)
    ex = [("a + b", lambda: x + y), ("3a", lambda: 3 * x), ("2a + 5", lambda: 2 * x + 5), ("ab", lambda: x * y), ("a²", lambda: x * x), ("4b − a", lambda: 4 * y - x), ("a + c", lambda: x + z), ("2c", lambda: 2 * z), ("c²", lambda: z * z),
          ("3a + 2b − c", lambda: 3 * x + 2 * y - z), ("(a + b)²", lambda: (x + y) ** 2), ("a² + b²", lambda: x * x + y * y), ("10 − 2b", lambda: 10 - 2 * y), ("abc", lambda: x * y * z), ("5(a − b)", lambda: 5 * (x - y)), ("ab − 2c", lambda: x * y - 2 * z)]
    box = f'<div class="box" style="flex:none;font-size:16pt;text-align:center;margin-bottom:6pt"><b>a = {x}</b> &nbsp;&nbsp; <b>b = {y}</b> &nbsp;&nbsp; <b>c = {_m(z)}</b></div>'
    add("Substitution", "Replace each letter with its number, then work it out using the order of operations. Careful with negatives: if c = −2, then c² = (−2)² = 4.", "Work out the value of each expression.", [f"{e} = ______" for e, _ in ex], [_m(f()) for _, f in ex], cols=2, fs=15, extra=box)
    qs = []; a = []
    while len(qs) < 18:
        k = rnd.choice([2, 3, 4, 5, 6, -2, -3]); p = rnd.choice([1, 2, 3]); v = rnd.choice("xyabn"); c = rnd.choice([1, 2, 3, 4, 5, 7, -1, -2, -3, -4])
        inner = _expr([(p, v), (c, "")]); outs = f"{k}" if k > 0 else f"−{-k}"
        qs.append(f"{outs}({inner})"); a.append(_expr([(k * p, v), (k * c, "")]))
    add("Expanding brackets", "Multiply everything inside the bracket by the term outside: 3(x + 4) = 3x + 12. With a negative outside, every sign inside flips: −2(x − 5) = −2x + 10.", "Expand each bracket.", qs, a, cols=3, fs=15)
    qs = []; a = []
    while len(qs) < 16:
        k = rnd.choice([2, 3, 4, 5, 6, 7]); p = rnd.choice([1, 2, 3]); c = rnd.choice([1, 2, 3, 4, 5, -1, -2, -3]); v = rnd.choice("xyabn")
        from math import gcd
        if gcd(p, abs(c)) != 1: continue
        qs.append(_expr([(k * p, v), (k * c, "")]) + " = ____(________)"); a.append(f"{k}({_expr([(p, v), (c, '')])})")
    add("Factorising", "Factorising is expanding backwards. Find the highest number that divides every term, put it outside the bracket: 6x + 9 = 3(2x + 3). Check by expanding.", "Factorise fully.", qs, a, cols=2, fs=15)
    WE = [("5 more than n", "n + 5"), ("n multiplied by 7", "7n"), ("3 less than x", "x − 3"), ("x divided by 4", "x/4"), ("double y, then add 1", "2y + 1"), ("the square of a", "a²"), ("8 take away m", "8 − m"), ("p added to q", "p + q"), ("half of t", "t/2 or ½t"), ("3 lots of (k + 2)", "3(k + 2)"),
          ("a pen costs p pence. The cost of 6 pens", "6p"), ("Tom is t years old. His age in 5 years", "t + 5"), ("A bag has b sweets. Sam eats 3", "b − 3"), ("the perimeter of a square with side s", "4s")]
    add("Writing expressions", "Turn words into algebra: 'more than' or 'added to' means +, 'less than' means − (and watch the order: 3 less than x is x − 3), 'lots of' or 'times' means ×.", "Write an expression for each.", [f"{w}: &nbsp; ______________" for w, _ in WE], [x_ for _, x_ in WE], cols=1, fs=13.5)
    WP = [("A rectangle has length 2x + 3 and width x. Write and simplify an expression for its perimeter.", "6x + 6"), ("Cinema tickets cost a each and popcorn costs b. Write the cost for 4 tickets and 2 popcorns.", "4a + 2b"), ("Write an expression for the area of a rectangle 3 by (x + 5). Then expand it.", "3(x + 5) = 3x + 15"), ("Find the value of 4n − 7 when n = 12.", "41"),
          ("A triangle has sides x, x + 2 and 2x − 1. Simplify its perimeter.", "4x + 1"), ("Simplify 3(2a + 1) + 2(a − 4).", "8a − 5"), ("Sara thinks of a number n, doubles it and subtracts 6. Write this, then factorise it.", "2n − 6 = 2(n − 3)"), ("A taxi charges 3 plus 2 per km. Write the cost for k km. How much for 8 km?", "3 + 2k; 19")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Algebraic Expressions Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 11 to 14: collecting like terms, multiplying and dividing terms, substitution (including negatives), expanding brackets, factorising, writing expressions from words and word problems, plus answers and a certificate.",
                   ["Circle like terms in the same colour before collecting them.", "Keep the sign in front of a term attached to it.", "Check factorising by expanding your answer."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("ALGEBRA", "Algebra ace!", "for finishing all the algebraic expressions sheets")]

# 3. Pythagoras
def _rtri(a, b, la, lb, lc, sz=120):
    # right angle at bottom-left; a = vertical leg, b = horizontal leg (relative)
    m = max(a, b); W = 100 * b / m; H = 100 * a / m; ox, oy = 14, 10 + (100 - H)
    o = f'<polygon points="{ox},{oy} {ox},{oy + H} {ox + W},{oy + H}" fill="var(--s)" stroke="#222" stroke-width="2"/><rect x="{ox}" y="{oy + H - 8}" width="8" height="8" fill="none" stroke="#222" stroke-width="1.5"/>'
    o += f'<text x="{ox - 4}" y="{oy + H / 2 + 4}" font-size="11" text-anchor="end" font-family="sans-serif">{la}</text><text x="{ox + W / 2}" y="{oy + H + 14}" font-size="11" text-anchor="middle" font-family="sans-serif">{lb}</text>'
    o += f'<text x="{ox + W / 2 + 6}" y="{oy + H / 2 - 4}" font-size="11" font-family="sans-serif">{lc}</text>'
    return f'<svg viewBox="-30 0 160 130" style="width:{sz}pt;height:{sz * 130 / 160}pt;flex:none">{o}</svg>'
def pythagoras():
    rnd = _r.Random(4702); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    nums = rnd.sample(range(2, 21), 10); rts = rnd.sample([16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 400, 900], 10)
    add("Squares and square roots", "To square a number, multiply it by itself: 7² = 49. The square root undoes it: √49 = 7. You'll need both for Pythagoras.", "Work these out.", [f"{n}² = ______" for n in nums] + [f"√{x} = ______" for x in rts], [str(n * n) for n in nums] + [str(int(_sqrt(x))) for x in rts], cols=2, fs=15)
    TR = [(3, 4), (6, 8), (5, 12), (8, 15), (9, 12), (7, 24), (12, 16), (20, 21), (10, 24), (15, 20)]
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;align-items:center;gap:8pt">{_rtri(a, b, f"{a} cm", f"{b} cm", "c = ?", 105)}<div style="font-size:12.5pt;line-height:2">c² = ____ + ____<br>c² = ______<br>c = ______ cm</div></div>' for a, b in TR[:8]) + '</div>'
    sheets.append(_ws("Finding the hypotenuse", len(sheets) + 1, "Find the longest side (the hypotenuse) of each right-angled triangle.", _tip("<b>a² + b² = c²</b>. The hypotenuse c is the longest side, opposite the right angle. Square the two shorter sides, add them, then square root: 3² + 4² = 9 + 16 = 25, √25 = 5.") + body)); ans.append(("Finding the hypotenuse", [f"{int(_sqrt(a * a + b * b))} cm" for a, b in TR[:8]]))
    qs = []; a = []
    for _ in range(12):
        p, q_ = rnd.randint(2, 15), rnd.randint(2, 15); c = _sqrt(p * p + q_ * q_)
        qs.append(f"Shorter sides {p} cm and {q_} cm: hypotenuse = ______ cm"); a.append(f"{c:.1f}")
    add("Hypotenuse to 1 decimal place", "Most answers aren't whole numbers. Use a calculator for the square root and round to 1 decimal place: √45 = 6.708... ≈ 6.7.", "Find the hypotenuse. Round to 1 decimal place.", qs, a, cols=1, fs=14)
    qs = []; a = []
    for (p, q_) in [(3, 4), (5, 12), (8, 15), (6, 8), (7, 24), (9, 40)]:
        c = int(_sqrt(p * p + q_ * q_)); qs.append(f"Hypotenuse {c} cm, one side {q_} cm: other side = ______ cm"); a.append(str(p))
    for _ in range(6):
        c, q_ = rnd.randint(10, 25), rnd.randint(3, 9); qs.append(f"Hypotenuse {c} cm, one side {q_} cm: other side = ______ cm (1 d.p.)"); a.append(f"{_sqrt(c * c - q_ * q_):.1f}")
    add("Finding a shorter side", "To find a shorter side, <b>subtract</b>: a² = c² − b². Hypotenuse 13, side 5: 169 − 25 = 144, √144 = 12. Always check: the hypotenuse must be the longest side.", "Find the missing shorter side.", qs, a, cols=1, fs=13.5)
    SETS = [(3, 4, 5), (6, 7, 9), (5, 12, 13), (8, 15, 17), (4, 5, 6), (9, 12, 15), (7, 8, 11), (20, 21, 29), (10, 10, 14), (12, 35, 37), (2, 3, 4), (11, 60, 61)]
    add("Is it right-angled?", "If a² + b² equals c² (with c the longest side), the triangle has a right angle. If not, it doesn't. 6, 8, 10: 36 + 64 = 100 = 10², so yes.", "Write yes or no. Show the check.", [f"Sides {x}, {y}, {z}: &nbsp; ____ + ____ = ____ ? &nbsp; ______" for x, y, z in SETS], [f"{x * x} + {y * y} = {x * x + y * y} vs {z * z}: {'yes' if x * x + y * y == z * z else 'no'}" for x, y, z in SETS], cols=1, fs=13.5)
    qs = []; a = []
    for _ in range(12):
        x1, y1 = rnd.randint(-5, 5), rnd.randint(-5, 5); dx, dy = rnd.randint(1, 8), rnd.randint(1, 8); x2, y2 = x1 + dx * rnd.choice([1, -1]), y1 + dy * rnd.choice([1, -1])
        d = _sqrt(dx * dx + dy * dy); qs.append(f"({_m(x1)}, {_m(y1)}) to ({_m(x2)}, {_m(y2)}) &nbsp; distance = ______"); a.append(f"{d:.1f}" if d != int(d) else str(int(d)))
    add("Distance between points", "Draw a right-angled triangle between the points. The across and up distances are the shorter sides: (1, 2) to (4, 6) → across 3, up 4 → distance √(9 + 16) = 5.", "Find the distance between each pair of points (1 d.p. where needed).", qs, a, cols=1, fs=14)
    WP = [("A 5 m ladder leans against a wall. Its foot is 1.5 m from the wall. How high up the wall does it reach?", "4.8 m"), ("A TV screen is 80 cm wide and 45 cm tall. How long is its diagonal?", "91.8 cm"), ("A rectangular field is 120 m by 50 m. How far is it corner to corner?", "130 m"), ("A ship sails 9 km north then 12 km east. How far is it from where it started?", "15 km"),
          ("A square has a diagonal of 10 cm. How long is each side?", "7.1 cm"), ("A ramp rises 0.6 m over a horizontal distance of 3.5 m. How long is the ramp surface?", "3.6 m"), ("A kite string is 30 m long. The kite is directly above a point 18 m away. How high is the kite?", "24 m"), ("Is a triangle with sides 1.5 m, 2 m and 2.5 m right-angled?", "Yes: 2.25 + 4 = 6.25")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Draw a sketch of the right-angled triangle first. Round to 1 decimal place.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Pythagoras Theorem Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 12 to 15: squares and roots, finding the hypotenuse (whole numbers and 1 d.p.), finding a shorter side, testing for right angles, distance between coordinates and real-life word problems, plus answers and a certificate.",
                   ["Label the hypotenuse first: it's opposite the right angle.", "Longest side? Add the squares. Shorter side? Subtract.", "Sketch a diagram for every word problem."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PYTHAGORAS", "Triangle master!", "for finishing all the Pythagoras sheets")]

# 4. Speed, distance and time
def _dtgraph(pts, ymax, xmax, xl="Time (hours)", yl="Distance (km)"):
    W, H = 300, 170; ox, oy = 40, 10
    o = ""
    for i in range(xmax + 1):
        x = ox + W * i / xmax; o += f'<line x1="{x}" y1="{oy}" x2="{x}" y2="{oy + H}" stroke="#dee2e6"/><text x="{x}" y="{oy + H + 14}" font-size="10" text-anchor="middle" font-family="sans-serif">{i}</text>'
    for j in range(0, ymax + 1, ymax // 5):
        yy = oy + H - H * j / ymax; o += f'<line x1="{ox}" y1="{yy}" x2="{ox + W}" y2="{yy}" stroke="#dee2e6"/><text x="{ox - 5}" y="{yy + 4}" font-size="10" text-anchor="end" font-family="sans-serif">{j}</text>'
    o += f'<polyline points="{" ".join(f"{ox + W * t / xmax:.1f},{oy + H - H * d / ymax:.1f}" for t, d in pts)}" fill="none" stroke="var(--c)" stroke-width="3"/>'
    for k, (t, d) in enumerate(pts): o += f'<circle cx="{ox + W * t / xmax:.1f}" cy="{oy + H - H * d / ymax:.1f}" r="3.5" fill="var(--c)"/><text x="{ox + W * t / xmax + 5:.1f}" y="{oy + H - H * d / ymax - 5:.1f}" font-size="11" font-weight="700" font-family="sans-serif">{"ABCDEFG"[k]}</text>'
    o += f'<line x1="{ox}" y1="{oy + H}" x2="{ox + W}" y2="{oy + H}" stroke="#222" stroke-width="1.5"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy + H}" stroke="#222" stroke-width="1.5"/>'
    o += f'<text x="{ox + W / 2}" y="{oy + H + 30}" font-size="11" text-anchor="middle" font-family="sans-serif">{xl}</text><text x="10" y="{oy + H / 2}" font-size="11" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 10 {oy + H / 2})">{yl}</text>'
    return f'<svg viewBox="0 0 350 215" style="width:100%;max-height:100%">{o}</svg>'
def sdt():
    rnd = _r.Random(4703); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    tri = '<div class="box" style="flex:none;display:flex;align-items:center;gap:16pt;margin-bottom:6pt"><svg viewBox="0 0 120 100" style="width:95pt;height:80pt;flex:none"><polygon points="60,4 116,96 4,96" fill="var(--s)" stroke="#222" stroke-width="2"/><line x1="30" y1="55" x2="90" y2="55" stroke="#222" stroke-width="2"/><line x1="60" y1="55" x2="60" y2="96" stroke="#222" stroke-width="2"/><text x="60" y="44" font-size="22" font-weight="700" text-anchor="middle" font-family="sans-serif">D</text><text x="40" y="84" font-size="22" font-weight="700" text-anchor="middle" font-family="sans-serif">S</text><text x="80" y="84" font-size="22" font-weight="700" text-anchor="middle" font-family="sans-serif">T</text></svg><div style="font-size:13pt;line-height:1.9">Cover what you want to find:<br><b>Speed = Distance ÷ Time</b><br><b>Distance = Speed × Time</b><br><b>Time = Distance ÷ Speed</b></div></div>'
    qs = []; a = []
    for _ in range(14):
        s, t = rnd.choice([20, 30, 40, 45, 50, 60, 70, 80, 90, 5, 12, 15]), rnd.choice([2, 3, 4, 5, 6, 1.5, 2.5, 0.5])
        d = s * t; k = rnd.choice(["s", "d", "t"]); dd = f"{d:g}"
        if k == "s": qs.append(f"Distance {dd} km, time {t:g} hours. Speed = ______ km/h"); a.append(f"{s} km/h")
        elif k == "d": qs.append(f"Speed {s} km/h for {t:g} hours. Distance = ______ km"); a.append(f"{dd} km")
        else: qs.append(f"Distance {dd} km at {s} km/h. Time = ______ hours"); a.append(f"{t:g} hours")
    add("Using the formula triangle", "Always check the units match: km and hours give km/h.", "Find the missing value.", qs, a, fs=14, extra=tri)
    MIN = [(30, "0.5"), (15, "0.25"), (45, "0.75"), (20, "1/3 ≈ 0.33"), (90, "1.5"), (12, "0.2"), (6, "0.1"), (150, "2.5")]
    qs = [f"{m} minutes = ______ hours" for m, _ in MIN]; a = [x for _, x in MIN]
    HR = [(0.5, 30), (1.25, 75), (0.2, 12), (2.75, 165), (0.1, 6), (1.5, 90)]
    qs += [f"{h:g} hours = ______ minutes" for h, _ in HR]; a += [str(m) for _, m in HR]
    MX = [("A car travels 40 km in 30 minutes. Speed in km/h?", "80 km/h"), ("A cyclist rides at 18 km/h for 20 minutes. Distance?", "6 km"), ("A train goes 210 km at 140 km/h. Time in minutes?", "90 minutes"), ("A runner covers 5 km in 25 minutes. Speed in km/h?", "12 km/h")]
    qs += [q for q, _ in MX]; a += [x for _, x in MX]
    add("Minutes and hours", "Minutes must be changed to hours before using km/h: divide by 60. 45 minutes = 45 ÷ 60 = 0.75 hours. To go back, multiply by 60.", "Convert, then solve the problems.", qs, a, cols=1, fs=13.5)
    J = []; seen = set()
    while len(J) < 8:
        d1, t1, d2, t2 = rnd.choice([60, 90, 120, 150]), rnd.choice([1, 1.5, 2]), rnd.choice([20, 30, 40, 50]), rnd.choice([0.5, 1])
        if (d1, t1, d2, t2) in seen: continue
        seen.add((d1, t1, d2, t2)); J.append((f"A coach travels {d1} km in {t1:g} hours, then {d2} km in {t2:g} hours. Average speed for the whole journey?", f"{(d1 + d2) / (t1 + t2):.1f}".rstrip("0").rstrip(".") + " km/h"))
    add("Average speed", "Average speed = <b>total</b> distance ÷ <b>total</b> time. Don't just average the two speeds! Include stops in the total time if the question says so.", "Find the average speed (1 d.p. where needed).", [q + " ______" for q, _ in J], [x for _, x in J], fs=13)
    MS = [(10, "36"), (5, "18"), (20, "72"), (25, "90"), (1, "3.6"), (30, "108")]
    KH = [(36, "10"), (72, "20"), (18, "5"), (54, "15"), (90, "25"), (144, "40")]
    MX2 = [("A sprinter runs 100 m in 10 seconds. Speed in m/s? In km/h?", "10 m/s = 36 km/h"), ("A lift rises 45 m in 15 seconds. Speed in m/s?", "3 m/s"), ("A drone flies at 12 m/s for 50 seconds. Distance in metres?", "600 m"), ("A swimmer goes 400 m at 1.6 m/s. Time in seconds and minutes?", "250 s ≈ 4 min 10 s")]
    add("Metres per second", "For short distances we use metres and seconds: speed in m/s. To change m/s to km/h multiply by 3.6 (there are 3,600 seconds in an hour and 1,000 m in a km). To change km/h to m/s divide by 3.6.", "Convert, then solve the problems.", [f"{v} m/s = ______ km/h" for v, _ in MS] + [f"{v} km/h = ______ m/s" for v, _ in KH] + [q for q, _ in MX2], [x for _, x in MS] + [x for _, x in KH] + [x for _, x in MX2], cols=1, fs=13.5)
    g1 = [(0, 0), (1, 40), (1.5, 40), (3, 100), (4, 0)]
    gr = f'<div class="box" style="flex:none;height:185pt;display:flex;justify-content:center">{_dtgraph(g1, 100, 4)}</div>'
    GQ = [("How far had the car gone after 1 hour?", "40 km"), ("What was the speed from A to B?", "40 km/h"), ("What happened between B and C?", "It stopped for half an hour"), ("How far did it travel from C to D?", "60 km"), ("What was the speed from C to D?", "40 km/h (60 km in 1.5 h)"), ("How far from home was it at 3 hours?", "100 km"), ("What was the speed on the way back (D to E)?", "100 km/h"), ("What was the total distance travelled?", "200 km"), ("Which part of the journey was fastest? How can you tell from the graph?", "D to E: the steepest line")]
    add("Distance-time graphs", "On a distance-time graph the slope is the speed: steeper = faster. A flat line means stopped. A line going down means coming back.", "A car's journey is shown. Answer the questions.", [q + " ______" for q, _ in GQ], [x for _, x in GQ], fs=13, extra=gr)
    WP = [("A plane flies 2,400 km in 3 hours. What is its average speed?", "800 km/h"), ("Maya walks at 5 km/h. How long does a 7.5 km walk take?", "1.5 hours (1 h 30 min)"), ("A snail moves at 0.05 m per second. How far does it go in 5 minutes?", "15 m"), ("Sound travels at about 340 m/s. Thunder is heard 6 seconds after the lightning. How far away is the storm?", "about 2,040 m (2 km)"),
          ("A bus leaves at 09:40 and arrives at 11:10. It travels 66 km. Average speed?", "44 km/h"), ("Leo cycles 24 km at 16 km/h, then walks 3 km at 6 km/h. Total time?", "2 hours"), ("A cheetah runs at 30 m/s. What is that in km/h?", "108 km/h"), ("Two towns are 180 km apart. A car averages 72 km/h. If it leaves at 14:15, when does it arrive?", "16:45")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working and include units.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Speed, Distance and Time Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 10 to 14: the formula triangle, converting minutes and hours, average speed, metres per second over a journey, reading distance-time graphs and real-life word problems, plus answers and a certificate.",
                   ["Write the formula before you put numbers in.", "Check the units: km with hours, m with seconds.", "Sketch a timeline for journeys with more than one part."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("SPEED, DISTANCE & TIME", "Speed star!", "for finishing all the speed, distance and time sheets")]

# 5. Powers and roots
def powers():
    rnd = _r.Random(4704); sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=2, fs=15, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    n1 = rnd.sample(range(1, 16), 10); c1 = rnd.sample(range(1, 11), 6); cr = rnd.sample([8, 27, 64, 125, 216, 343, 512, 729, 1000], 4)
    add("Squares and cubes", "A square number is a number times itself: 6² = 36. A cube is a number times itself three times: 4³ = 4 × 4 × 4 = 64. The cube root undoes a cube: ∛64 = 4.", "Work these out.", [f"{n}² = ______" for n in n1] + [f"{n}³ = ______" for n in c1] + [f"∛{x} = ______" for x in cr], [str(n * n) for n in n1] + [str(n ** 3) for n in c1] + [str(round(x ** (1 / 3))) for x in cr], cols=2, fs=15)
    qs = []; a = []; seen = set()
    while len(qs) < 10:
        b, e = rnd.randint(2, 6), rnd.randint(2, 5)
        if (b, e) in seen: continue
        seen.add((b, e)); qs.append(f"{' × '.join([str(b)] * e)} = {b}{_up("□")} = ______"); a.append(f"{b}{_up(e)} = {b ** e}")
    while len(qs) < 18:
        b, e = rnd.choice([2, 3, 10]), rnd.randint(2, 6)
        if (b, e) in seen: continue
        seen.add((b, e)); qs.append(f"{b}{_up(e)} = ______"); a.append(f"{b ** e:,}")
    add("Index notation", "The small raised number is the <b>index</b> (or power). It says how many times the base is multiplied by itself: 2⁵ = 2 × 2 × 2 × 2 × 2 = 32. Anything to the power 1 is itself; anything (except 0) to the power 0 is 1.", "Write in index form (and work out the value), or work out the value.", qs, a, cols=1, fs=14)
    EST = []; seen = set()
    while len(EST) < 12:
        x = rnd.randint(5, 150)
        if int(_sqrt(x)) ** 2 == x or x in seen: continue
        seen.add(x)
        lo = int(_sqrt(x)); EST.append((f"√{x} is between ____ and ____", f"{lo} and {lo + 1} (≈ {_sqrt(x):.1f})"))
    add("Estimating square roots", "Find the square numbers either side: 30 is between 25 and 36, so √30 is between 5 and 6 (closer to 5, about 5.5).", "Fill in the two whole numbers each root lies between.", [q for q, _ in EST], [x for _, x in EST], cols=2, fs=14.5)
    qs = []; a = []
    for _ in range(18):
        b = rnd.choice(["2", "3", "5", "x", "a", "y"]); p, q_ = rnd.randint(2, 9), rnd.randint(2, 6); k = rnd.choice(["m", "d", "p"])
        if k == "m": qs.append(f"{b}{_up(p)} × {b}{_up(q_)} = {b}{_up("□")}"); a.append(f"{b}{_up(p + q_)}")
        elif k == "d":
            if p <= q_: p, q_ = q_ + 2, p
            qs.append(f"{b}{_up(p)} ÷ {b}{_up(q_)} = {b}{_up("□")}"); a.append(f"{b}{_up(p - q_)}")
        else: qs.append(f"({b}{_up(p)}){_up(q_)} = {b}{_up("□")}"); a.append(f"{b}{_up(p * q_)}")
    add("Laws of indices", "Same base only! <b>Multiply: add the powers</b> (a³ × a⁴ = a⁷). <b>Divide: subtract the powers</b> (a⁶ ÷ a² = a⁴). <b>Power of a power: multiply</b> ((a²)³ = a⁶).", "Write each answer as a single power.", qs, a, cols=2, fs=15)
    P10 = [("10²", "100"), ("10³", "1,000"), ("10⁶", "1,000,000"), ("10¹", "10"), ("10⁰", "1"), ("4 × 10³", "4,000"), ("3.5 × 10²", "350"), ("7 × 10⁴", "70,000"), ("6.2 × 10⁵", "620,000"), ("2.15 × 10³", "2,150")]
    P10b = [("5,000", "5 × 10³"), ("80,000", "8 × 10⁴"), ("3,400", "3.4 × 10³"), ("120,000", "1.2 × 10⁵"), ("9,000,000", "9 × 10⁶"), ("46,000", "4.6 × 10⁴")]
    add("Powers of 10", "10ⁿ is 1 followed by n zeros. Big numbers can be written as a number from 1 to 10 times a power of 10: 3,000 = 3 × 10³. This is called <b>standard form</b>.", "Write as ordinary numbers, then write the last six in standard form.", [f"{x} = ______________" for x, _ in P10] + [f"{x} = ______________" for x, _ in P10b], [y for _, y in P10] + [y for _, y in P10b], cols=2, fs=14.5)
    OO = [("3 + 4²", "19"), ("(3 + 4)²", "49"), ("2 × 3²", "18"), ("(2 × 3)²", "36"), ("5² − 3²", "16"), ("(5 − 3)²", "4"), ("10 − 2³", "2"), ("4² ÷ 2", "8"), ("√36 + 2²", "10"), ("√(9 + 16)", "5"), ("2³ + 3²", "17"), ("100 − 6² × 2", "28"), ("(1 + 2)³", "27"), ("3 × √49 − 1", "20")]
    add("Powers in calculations", "Order of operations: <b>B</b>rackets, <b>I</b>ndices (powers and roots), then <b>D</b>ivide and <b>M</b>ultiply, then <b>A</b>dd and <b>S</b>ubtract (BIDMAS). So 3 + 4² = 3 + 16 = 19, but (3 + 4)² = 49.", "Work out each answer.", [f"{x} = ______" for x, _ in OO], [y for _, y in OO], cols=2, fs=15)
    WP = [("A square garden has an area of 81 m². How long is each side?", "9 m"), ("A cube-shaped box has sides of 6 cm. What is its volume?", "216 cm³"), ("A cube has a volume of 125 cm³. How long is each edge?", "5 cm"), ("Bacteria double every hour. Starting with 1, how many after 10 hours? Write it as a power of 2 too.", "1,024 = 2¹⁰"),
          ("Which is bigger: 2⁶ or 6²? By how much?", "2⁶ = 64, 6² = 36: 28 bigger"), ("A chessboard has 8 × 8 squares. Write the number of squares as a power.", "8² = 64"), ("Light travels about 3 × 10⁵ km per second. Write this as an ordinary number.", "300,000 km"), ("Find two square numbers that add up to 100.", "36 + 64")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working.", _wp(WP))); ans.append(("Word problems", [x_ for _, x_ in WP]))
    intro = _intro("Powers, Roots and Indices Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 10 to 14: squares, cubes and cube roots, index notation, estimating square roots, the laws of indices, powers of 10 and standard form, powers in calculations (BIDMAS) and word problems, plus answers and a certificate.",
                   ["Learn the squares up to 15² and cubes up to 5³ by heart.", "Index laws only work when the base is the same.", "Brackets first, then powers, then × ÷, then + −."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("POWERS & ROOTS", "Power player!", "for finishing all the powers and roots sheets")]

PRODUCTS = [("Suguru-Puzzles", "#5f3dc4", "#f3f0ff", suguru), ("Algebraic-Expressions-Worksheets", "#1864ab", "#e7f5ff", algebra), ("Pythagoras-Worksheets", "#087f5b", "#e6fcf5", pythagoras),
            ("Speed-Distance-Time-Worksheets", "#e8590c", "#fff4e6", sdt), ("Powers-Roots-Worksheets", "#c2255c", "#fff0f6", powers)]
