# Round 40 printables. exec()'d by build_round.py. Reuses all helpers from more_printables33.py (which pulls in 32).
_s33 = (HERE / "more_printables33.py").read_text(); exec(_s33[:_s33.rindex("PRODUCTS = [")])
_r.seed(40)

# 1. Math cage puzzles
def _cage_svg(p, sol=False):
    N = p["N"]; S = 60; o = ""; cid = {}
    for k, (cells, op, t) in enumerate(p["C"]):
        for r, c in cells: cid[(r, c)] = k
    for r in range(N):
        for c in range(N): o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="#fff" stroke="#ced4da" stroke-width="1"/>'
    for r in range(N):
        for c in range(N):
            if c + 1 < N and cid[(r, c)] != cid[(r, c + 1)]: o += f'<line x1="{(c + 1) * S}" y1="{r * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="square"/>'
            if r + 1 < N and cid[(r, c)] != cid[(r + 1, c)]: o += f'<line x1="{c * S}" y1="{(r + 1) * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="square"/>'
    for cells, op, t in p["C"]:
        r, c = min(tuple(x) for x in cells); o += f'<text x="{c * S + 4}" y="{r * S + 16}" font-size="14" font-family="sans-serif" font-weight="700" fill="#222">{t}{op}</text>'
    if sol:
        for r in range(N):
            for c in range(N): o += f'<text x="{c * S + S / 2}" y="{r * S + S * .74}" font-size="30" text-anchor="middle" font-family="sans-serif" font-weight="600" fill="var(--c)">{p["S"][r][c]}</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="5"/>'
    return f'<svg viewBox="-3 -3 {N * S + 6} {N * S + 6}" style="width:100%;height:100%;display:block">{o}</svg>'
def cagebook():
    P = _json.load(open(HERE / "cage_round40.json")); lev = {4: "Easy", 5: "Medium", 6: "Hard"}
    ex = {"N": 3, "S": [[1, 2, 3], [3, 1, 2], [2, 3, 1]], "C": [[[[0, 0], [1, 0]], "+", 4], [[[0, 1], [0, 2]], "×", 6], [[[1, 1], [2, 1]], "+", 4], [[[1, 2], [2, 2]], "−", 1], [[[2, 0]], "", 2]]}
    intro = pg("Math Cage Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Fill the grid so that every row and every column contains each number from 1 up to the size of the grid exactly once (1 to 4 in a 4×4, 1 to 6 in a 6×6).<br>The thick lines mark cages. The numbers in each cage must make the target in its corner using the sign shown: add (+), take away (−), multiply (×) or divide (÷). For − and ÷, start with the bigger number. A cage with no sign is simply that number. A number can repeat inside a cage as long as it is not in the same row or column.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Fill in the single-number cages first.<br>· Look for cages with only one possible pair: in a 4×4, 7+ must be 3 and 4.<br>· When a row has only one empty square, the missing number goes there.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example</div><div style="width:120pt;height:120pt">{_cage_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:120pt;height:120pt">{_cage_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|4 × 4", "11–22|Medium|5 × 5", f"23–{len(P)}|Hard|6 × 6"], 24, True))
    pages = [intro]; i = 0
    while i < len(P):
        p = P[i]
        if p["N"] < 6:
            pair = P[i:i + 2]
            pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_cage_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>')); i += 2
        else:
            pages.append(pg(f"Puzzle {i + 1}", "Hard · 6×6 · Time: ______", f'<div style="flex:1;display:flex;align-items:center;justify-content:center;min-height:0"><div style="width:92%;aspect-ratio:1">{_cage_svg(p)}</div></div>')); i += 1
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_cage_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Doubling and halving
def _dots2(k):
    o = ""
    for side in (0, 1):
        for i in range(k):
            x = side * 60 + 8 + (i % 5) * 10; y = 10 + (i // 5) * 12; o += f'<circle cx="{x}" cy="{y}" r="4" fill="{"var(--c)" if side == 0 else "#f08c00"}"/>'
    o += '<line x1="58" y1="2" x2="58" y2="30" stroke="#adb5bd" stroke-width="1.2" stroke-dasharray="3 2"/>'
    return _sv(o, "0 0 118 32")
def doubling():
    rnd = _r.Random(4002); sheets = []; ans = []
    def eqs(t, inst, gen, n=20, cols=2, fs=17):
        qs, a = zip(*[gen() for _ in range(n)]); sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, cols, fs))); ans.append((t, list(a)))
    ks = rnd.sample(range(1, 11), 10) + rnd.sample(range(1, 11), 2)
    sheets.append(_ws("Double the dots", 1, "Each side has the same number of dots. Count one side, then double it.", _grid([_cellbox(_dots2(k), f'<div style="font-size:14pt;text-align:center;margin-top:4pt">{k} + {k} = ____</div>', i + 1) for i, k in enumerate(ks)], 3, 4)))
    ans.append(("Double the dots", [str(2 * k) for k in ks]))
    def uni(rng, f):
        seen = set()
        def g():
            while True:
                n = rnd.randint(*rng)
                if n not in seen or len(seen) >= rng[1] - rng[0] + 1: seen.add(n); return f(n)
        return g
    eqs("Doubles to 20", "Double each number.", uni((1, 10), lambda n: (f"Double {n} = {BX}", str(2 * n))), 16)
    eqs("Halves to 20", "Halve each number (split it into two equal groups).", uni((1, 10), lambda n: (f"Half of {2 * n} = {BX}", str(n))), 16)
    eqs("Doubles to 100", "Double the tens, double the ones, then add them together: double 24 = 40 + 8 = 48.", uni((11, 49), lambda n: (f"Double {n} = {BX}", str(2 * n))), 18)
    eqs("Halves to 100", "Halve each number. Tip: halve the tens and the ones separately.", uni((6, 50), lambda n: (f"Half of {2 * n} = {BX}", str(n))), 18)
    def g10():
        n = rnd.choice([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 15, 25, 35, 45]); m = rnd.choice([0, 1])
        return (f"Double {n} = {BX}", str(2 * n)) if m == 0 else (f"Half of {2 * n} = {BX}", str(n))
    eqs("Tens and hundreds", "Use what you know: double 3 = 6, so double 30 = 60 and double 300 = 600.", g10, 18)
    # function machines
    def machine(op, ins):
        outs = [n * 2 if op == "×2" else n // 2 for n in ins]; hide = rnd.sample(range(len(ins)), 3)
        tbl_ = '<table style="flex:1;table-layout:fixed"><tr><th>In</th>' + "".join(f"<td style='text-align:center;font-size:13pt'>{'' if (k in hide and k % 2) else n}</td>" for k, n in enumerate(ins)) + '</tr><tr><th>Out</th>' + "".join(f"<td style='text-align:center;font-size:13pt'>{'' if (k in hide and not k % 2) else o_}</td>" for k, o_ in enumerate(outs)) + '</tr></table>'
        a = [f"in {n}" if (k in hide and k % 2) else f"out {o_}" for k, (n, o_) in enumerate(zip(ins, outs)) if k in hide]
        return f'<div class="box" style="display:flex;align-items:center;gap:10pt;flex:1;min-height:0"><div style="flex:none;width:80pt;height:46pt;border:2pt solid var(--c);border-radius:8pt;display:flex;align-items:center;justify-content:center;font-size:18pt;font-weight:700;color:var(--c)">{"Double" if op == "×2" else "Halve"}</div>{tbl_}</div>', a
    ms = []; a = []
    for k in range(6):
        op = "×2" if k % 2 == 0 else "÷2"; ins = rnd.sample(range(2, 50), 6) if op == "×2" else [2 * x for x in rnd.sample(range(2, 50), 6)]
        h, aa = machine(op, ins); ms.append(h); a.append("; ".join(aa))
    sheets.append(_ws("Function machines", len(sheets) + 1, "Numbers go in, get doubled or halved, and come out. Fill in the empty boxes.", '<div style="flex:1;display:flex;flex-direction:column;gap:6pt">' + "".join(ms) + '</div>')); ans.append(("Function machines", a))
    # chains
    rows = []; a = []
    for k in range(8):
        s_ = rnd.choice([1, 2, 3, 5, 6, 7]) if k < 4 else rnd.choice([96, 160, 200, 128, 240, 400, 320, 80])
        seq = [s_ * 2 ** i for i in range(5)] if k < 4 else [s_ // 2 ** i for i in range(5)]
        rows.append(f'<div style="display:flex;align-items:center;gap:6pt;flex:1"><span class="small" style="width:14pt">{k + 1}.</span><b style="width:60pt">{"Double" if k < 4 else "Halve"}</b>' + " → ".join(f'<span style="display:inline-flex;width:54pt;height:30pt;border:1.3pt solid {"var(--c)" if j == 0 else "#999"};border-radius:6pt;align-items:center;justify-content:center;font-size:14pt;font-weight:700;background:{"var(--s)" if j == 0 else "#fff"}">{v if j == 0 else ""}</span>' for j, v in enumerate(seq)) + '</div>')
        a.append(", ".join(map(str, seq[1:])))
    sheets.append(_ws("Doubling chains", len(sheets) + 1, "Keep doubling (or halving) the number in each box to fill the chain.", '<div style="flex:1;display:flex;flex-direction:column">' + "".join(rows) + '</div>')); ans.append(("Doubling chains", a))
    WP = [("Mia has 14 stickers. Her brother has double that. How many does he have?", "28"), ("A pizza is cut into 16 slices. Half are eaten. How many are left?", "8"), ("A bus has 23 people on it. At the next stop the number doubles. How many now?", "46"),
          ("Sam saved 60p. He spent half. How much has he left?", "30p"), ("A recipe needs 35 g of butter. Double the recipe. How much butter?", "70 g"), ("There are 90 children. Half go swimming. How many go swimming?", "45"),
          ("A plant was 12 cm tall. A month later it was twice as tall. How tall?", "24 cm"), ("Ella read 48 pages. Tom read half as many. How many did Tom read?", "24")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Read each question carefully. Show your working.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    def gmix():
        n = rnd.randint(3, 60); m = rnd.choice([0, 1, 2])
        return [(f"Double {n} = {BX}", str(2 * n)), (f"Half of {2 * n} = {BX}", str(n)), (f"{BX} is double {n}", str(2 * n))][m]
    eqs("Mixed review", "Doubles and halves all mixed up. How fast can you go?", gmix, 20)
    intro = pg("Doubling & Halving Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 5 to 9: doubling dot pictures, doubles and halves to 20, doubles and halves to 100, tens and hundreds, function machines, doubling and halving chains, word problems and a mixed review, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Doubling is adding a number to itself: double 6 = 6 + 6 = 12. Halving is the opposite: splitting into two equal groups.<br>· Learn the doubles to 10 by heart first; everything else builds on them.<br>· For bigger numbers, split them: double 37 = double 30 + double 7 = 60 + 14 = 74.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("DOUBLE STAR", "Twice as good!", "for finishing all the doubling and halving sheets")]

# 3. Coordinates
def _cgrid(pts=None, lo=0, hi=10, lines_=None, icons=None, size=None):
    span = hi - lo; S = 300 / span; pad = 22; o = ""
    X = lambda x: pad + (x - lo) * S; Y = lambda y: pad + (hi - y) * S
    for k in range(lo, hi + 1):
        o += f'<line x1="{X(k):.1f}" y1="{Y(lo):.1f}" x2="{X(k):.1f}" y2="{Y(hi):.1f}" stroke="{"#495057" if k == 0 else "#ced4da"}" stroke-width="{1.6 if k == 0 else .7}"/><line x1="{X(lo):.1f}" y1="{Y(k):.1f}" x2="{X(hi):.1f}" y2="{Y(k):.1f}" stroke="{"#495057" if k == 0 else "#ced4da"}" stroke-width="{1.6 if k == 0 else .7}"/>'
        ax = 0 if lo < 0 else lo
        o += f'<text x="{X(k):.1f}" y="{Y(ax) + 13:.1f}" font-size="9" text-anchor="middle" font-family="sans-serif">{k}</text>' if not (lo < 0 and k == 0) else ""
        o += f'<text x="{X(ax) - 5:.1f}" y="{Y(k) + 3:.1f}" font-size="9" text-anchor="end" font-family="sans-serif">{k}</text>' if k != ax else ""
    o += f'<text x="{X(hi) + 8:.1f}" y="{Y(0 if lo < 0 else lo) + 4:.1f}" font-size="11" font-family="sans-serif" font-style="italic">x</text><text x="{X(0 if lo < 0 else lo) - 3:.1f}" y="{Y(hi) - 7:.1f}" font-size="11" font-family="sans-serif" font-style="italic">y</text>'
    for seg in (lines_ or []): o += '<polyline points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in seg) + '" fill="none" stroke="var(--c)" stroke-width="2.4" stroke-linejoin="round"/>'
    for lab, x, y in (pts or []): o += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="var(--c)"/><text x="{X(x) + 6:.1f}" y="{Y(y) - 5:.1f}" font-size="12" font-weight="700" font-family="sans-serif" fill="var(--c)">{lab}</text>'
    for em, x, y in (icons or []): o += f'<text x="{X(x):.1f}" y="{Y(y) + 6:.1f}" font-size="17" text-anchor="middle">{em}</text>'
    return _sv(o, f"0 0 {pad * 2 + 300} {pad * 2 + 300}")
PICS_C = [("House", [[(2, 1), (2, 6), (5, 9), (8, 6), (8, 1), (2, 1)], [(4, 1), (4, 4), (6, 4), (6, 1)]]), ("Star", [[(5, 10), (6, 7), (9, 7), (7, 5), (8, 2), (5, 4), (2, 2), (3, 5), (1, 7), (4, 7), (5, 10)]]),
          ("Sailing boat", [[(1, 4), (9, 4), (8, 2), (2, 2), (1, 4)], [(5, 5), (5, 10), (9, 5), (5, 5)]]), ("Fish", [[(1, 5), (3, 7), (6, 8), (8, 6), (10, 8), (10, 2), (8, 4), (6, 2), (3, 3), (1, 5)]]),
          ("Arrow", [[(1, 4), (6, 4), (6, 2), (9, 5), (6, 8), (6, 6), (1, 6), (1, 4)]]), ("Rocket", [[(4, 2), (4, 7), (5, 9), (6, 7), (6, 2), (4, 2)], [(4, 3), (3, 1), (3, 3), (4, 4)], [(6, 3), (7, 1), (7, 3), (6, 4)]])]
def coords():
    rnd = _r.Random(4003); sheets = []; ans = []
    def ws2(t, inst, left, right): sheets.append(_ws(t, len(sheets) + 1, inst, f'<div class="cols" style="flex:1;min-height:0"><div style="flex:0 0 62%;display:flex;align-items:flex-start">{left}</div><div style="display:flex;flex-direction:column">{right}</div></div>'))
    pts = []; used = set()
    while len(pts) < 10:
        x, y = rnd.randint(0, 10), rnd.randint(0, 10)
        if (x, y) not in used: used.add((x, y)); pts.append((chr(65 + len(pts)), x, y))
    ws2("Read the coordinates", "Write the coordinates of each point. Go along the x-axis first, then up the y-axis: (across, up).", f'<div style="width:100%;aspect-ratio:1">{_cgrid(pts)}</div>', "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:15pt;border-bottom:.6pt solid #eee"><b style="width:24pt;color:var(--c)">{l}</b>( ____ , ____ )</div>' for l, _, _ in pts))
    ans.append(("Read the coordinates", [f"{l} ({x},{y})" for l, x, y in pts]))
    pts2 = []; used = set()
    while len(pts2) < 10:
        x, y = rnd.randint(0, 10), rnd.randint(0, 10)
        if (x, y) not in used: used.add((x, y)); pts2.append((chr(75 + len(pts2)), x, y))
    ws2("Plot the points", "Mark each point on the grid with a dot and write its letter next to it.", f'<div style="width:100%;aspect-ratio:1">{_cgrid()}</div>', "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:15pt;border-bottom:.6pt solid #eee"><b style="width:24pt;color:var(--c)">{l}</b>({x}, {y})</div>' for l, x, y in pts2))
    ans.append(("Plot the points", ["check each point is at the coordinates shown: across first, then up"]))
    for nm, segs in PICS_C:
        lst = "".join(f'<div style="font-size:12.5pt;line-height:1.7;margin-bottom:6pt">{"<b>Start again:</b><br>" if j else ""}' + " → ".join(f"({x},{y})" for x, y in seg) + '</div>' for j, seg in enumerate(segs))
        ws2(f"Mystery picture: {len(sheets) - 1}", "Plot each point and join them in order with a ruler. What picture do you get?", f'<div style="width:100%;aspect-ratio:1">{_cgrid()}</div>', f'<div class="box" style="flex:1">{lst}</div>' + lab("My picture is a", 1))
        ans.append((f"Mystery picture: {len(sheets) - 2}", [nm.lower()]))
    IC = [("🌴", 2, 8), ("💎", 7, 3), ("⚓", 1, 1), ("🦜", 9, 9), ("🏰", 5, 6), ("🐙", 8, 1), ("🗝️", 3, 4), ("⛵", 9, 5)]
    names = {"🌴": "palm tree", "💎": "diamond", "⚓": "anchor", "🦜": "parrot", "🏰": "castle", "🐙": "octopus", "🗝️": "key", "⛵": "boat"}
    qs = [f"What is at ({x},{y})?" for em, x, y in IC[:4]] + [f"Where is the {names[em]}?" for em, x, y in IC[4:]] + ["Draw an X for treasure at (6,9)."]
    ws2("Treasure island", "Use the coordinates to explore the island.", f'<div style="width:100%;aspect-ratio:1">{_cgrid(icons=IC)}</div>', "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;font-size:12pt;border-bottom:.6pt solid #eee"><span>{k + 1}. {q}</span><span style="text-align:right">__________</span></div>' for k, q in enumerate(qs)))
    ans.append(("Treasure island", [names[em] for em, *_ in IC[:4]] + [f"({x},{y})" for _, x, y in IC[4:]] + ["X at (6,9)"]))
    SQ = [("square", [(2, 2), (2, 5), (5, 5)], (5, 2)), ("rectangle", [(6, 1), (6, 3), (10, 3)], (10, 1)), ("square", [(1, 7), (3, 7), (3, 9)], (1, 9)), ("rectangle", [(6, 6), (9, 6), (9, 10)], (6, 10))]
    ws2("Find the missing corner", "Each shape has three corners plotted. Plot the fourth corner, join the shape and write the missing coordinates.", f'<div style="width:100%;aspect-ratio:1">{_cgrid(pts=[(str(k + 1), x, y) for k, (_, cs, _) in enumerate(SQ) for x, y in cs])}</div>',
        "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;font-size:12.5pt;border-bottom:.6pt solid #eee"><span>{k + 1}. A {s} with corners ' + ", ".join(f"({x},{y})" for x, y in cs) + '</span><span style="text-align:right">4th corner: ( ___ , ___ )</span></div>' for k, (s, cs, _) in enumerate(SQ)))
    ans.append(("Find the missing corner", [f"({x},{y})" for *_, (x, y) in SQ]))
    p4 = []; used = set()
    while len(p4) < 8:
        x, y = rnd.randint(-5, 5), rnd.randint(-5, 5)
        if (x, y) not in used and x and y: used.add((x, y)); p4.append((chr(65 + len(p4)), x, y))
    ws2("Four quadrants", "The grid now has negative numbers too. Write the coordinates of each point. Left of 0 and below 0 are negative.", f'<div style="width:100%;aspect-ratio:1">{_cgrid(p4, -5, 5)}</div>', "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:15pt;border-bottom:.6pt solid #eee"><b style="width:24pt;color:var(--c)">{l}</b>( ____ , ____ )</div>' for l, _, _ in p4))
    ans.append(("Four quadrants", [f"{l} ({x},{y})" for l, x, y in p4]))
    game = pg("Coordinates battle game", "For 2 players", '<div style="font-size:11.5pt;margin-bottom:6pt">Each player secretly draws 4 ships on <b>My ships</b>: one 4 squares long, one 3 long and two 2 long, along the grid lines\' crossing points. Take turns calling a coordinate, like (3,7). Mark hits ✗ and misses • on <b>Enemy waters</b>. Sink all the other player\'s ships to win!</div>'
              + f'<div class="cols" style="flex:1;min-height:0"><div><div class="lbl">My ships</div><div style="aspect-ratio:1">{_cgrid()}</div></div><div><div class="lbl">Enemy waters</div><div style="aspect-ratio:1">{_cgrid()}</div></div></div>')
    intro = pg("Coordinates Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 7 to 11: reading and plotting coordinates, six mystery pictures to plot and join, a treasure island map, finding the missing corner of squares and rectangles, and four-quadrant coordinates with negative numbers, plus a two-player coordinates battle game, answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Coordinates are written (x, y): go along the corridor, then up the stairs.<br>· Points sit where the lines cross, not in the squares.<br>· Use a sharp pencil and a ruler for the mystery pictures.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 24, True))
    return [intro] + sheets + [game] + _ans_pages("Answers", ans, 6) + [cert("COORDINATES", "On target!", "for finishing all the coordinates sheets")]

# 4. House & pet sitter pack
def sitter():
    F = lambda labels: '<table style="flex:none">' + "".join(f"<tr style='height:24pt'><td style='width:34%;font-weight:600;font-size:10pt'>{x}</td><td></td></tr>" for x in labels) + '</table>'
    P = []
    P.append(pg("House & Pet Sitter Pack", "Everything your sitter needs to know", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to use this pack</b><br>Fill in the pages before you leave, print them, and leave them somewhere easy to find, like on the kitchen counter or in a folder by the door. Go through them with your sitter on a walk-round. There are pages for contacts, the house, each pet, feeding, walks, medicines, plants, bins and post, house rules and what to do in an emergency, plus a daily report for the sitter to fill in.'
              + '<br><br><b>A note on security</b><br>Don\'t write alarm codes, safe combinations or passwords on these pages if they will be left out. Tell your sitter in person or send them separately.</div>'
              + '<div class="lbl">Trip details</div>' + F(["Sitter's name", "We leave on", "We're back on (time)", "Where we'll be", "Best way to reach us", "Time difference"]) + '<div class="lbl">Notes</div>' + _dots()))
    P.append(pg("Contacts", "Who to call", F(["Our phone (1)", "Our phone (2)", "Emergency contact", "Their phone", "Trusted neighbour", "Their phone / house number", "Vet practice", "Vet phone and address", "Emergency vet (out of hours)", "Doctor / local hospital", "Plumber", "Electrician", "Locksmith", "Insurance (home)", "Other"]) + fill("Notes")))
    P.append(pg("About the house", "Where things are", F(["Wi-Fi network", "Spare keys", "Stopcock (water shut-off)", "Fuse box / breakers", "Thermostat and heating", "Smoke alarm / extinguisher", "First aid kit", "Torch", "Cleaning supplies", "Rubbish bags", "TV and remote tips", "Locking up (doors and windows)", "Parking", "Anywhere off limits"]) + fill("Quirks of the house")))
    for k in (1, 2):
        P.append(pg(f"Pet profile {k}", "One page per pet", '<div class="cols" style="flex:none"><div class="box" style="flex:0 0 32%;height:110pt;display:flex;align-items:center;justify-content:center;color:#aaa;font-size:10pt">Photo</div><div>' + F(["Name", "Type / breed", "Age", "Microchip number", "Vet notes / allergies"]) + '</div></div>'
                  + '<div class="lbl">Food & treats</div>' + F(["Food and where it's kept", "How much and when", "Treats allowed", "Water"]) + '<div class="lbl">Daily care</div>' + F(["Walks / play / exercise", "Toilet routine / litter", "Sleeping spot", "Likes", "Dislikes / fears", "Escape artist? Behaviour notes"]) + fill("Anything else")))
    P.append(pg("Feeding schedule", "Week at a glance", ltbl(["Day", "Breakfast", "Lunch / snack", "Dinner", "Water topped up", "Done"], ["13%", "", "", "", "13%", "9%"], WD, 30, True) + lab("Food notes", 2)))
    P.append(pg("Walks & toilet log", "For the sitter", ltbl(["Date", "Time", "Pet", "Walk (mins)", "Wee / poo", "Notes"], ["13%", "10%", "14%", "12%", "12%", ""], [""] * 22, 24, True)))
    P.append(pg("Medicine log", "Only give what's written here", ltbl(["Pet", "Medicine", "Dose", "When", "How to give it"], ["16%", "20%", "12%", "16%", ""], [""] * 5, 28) + '<div class="lbl">Doses given</div>' + ltbl(["Date", "Time", "Pet", "Medicine", "Given by", "Notes"], ["13%", "10%", "14%", "20%", "14%", ""], [""] * 14, 22, True)))
    P.append(pg("Plants, garden & bins", "Little jobs", '<div class="lbl" style="margin-top:0">Plants to water</div>' + ltbl(["Plant / where", "How much", "How often", "Done on"], ["34%", "20%", "18%", ""], [""] * 7, 24) + '<div class="lbl">Bins and recycling</div>' + ltbl(["Bin", "Collection day", "Put out by", "Done"], ["30%", "22%", "22%", ""], ["General waste", "Recycling", "Garden / food waste"], 24)
              + '<div class="lbl">Post, deliveries and other jobs</div>' + F(["Post: where to leave it", "Expected deliveries", "Curtains / lights", "Car / garden"]) + fill("Other")))
    P.append(pg("House rules", "Make yourself at home", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b>{x}</b>{lines(8)}</div>' for x in ["Please help yourself to", "Please don't", "Visitors", "Pets on furniture / beds?", "Leaving the house", "Anything else"]) + '</div>'))
    P.append(pg("In an emergency", "What to do", "".join(box(x, lines(n), flex=0) for x, n in [("If a pet is ill or hurt", 3), ("If a pet goes missing", 3), ("If there's a leak or flood", 2), ("If the power goes off", 2), ("If you're locked out", 2), ("If you can't reach us", 2)]) + fbox("Our wishes and budget for vet treatment")))
    for d in range(2): P.append(pg("Daily report", "Filled in by the sitter", '<div style="flex:1;display:grid;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b>Date: ____________ &nbsp; Fed ☐ &nbsp; Walked ☐ &nbsp; Litter / toilet ☐ &nbsp; Medicine ☐ &nbsp; Plants ☐ &nbsp; Post ☐</b><div class="small" style="margin-top:3pt">How everyone was today:</div>{lines(6)}</div>' for _ in range(3)) + '</div>'))
    P.append(pg("Payment & thank you", "", F(["Dates", "Rate", "Total agreed", "Paid on / how", "Extras (food, vet, travel)"]) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;border:2pt dashed var(--c);border-radius:12pt;margin-top:14pt;padding:16pt;text-align:center"><div style="font-size:32pt;font-weight:700;color:var(--c)">Thank you!</div><div style="font-size:12pt;margin:8pt 0 14pt">for looking after our home and our pets</div>' + '<div style="width:90%">' + lines(5) + '</div></div>'))
    return P

# 5. Percentages
def _hgrid():
    o = "".join(f'<rect x="{c * 10}" y="{r * 10}" width="10" height="10" fill="#fff" stroke="#adb5bd" stroke-width=".6"/>' for r in range(10) for c in range(10)) + '<rect x="0" y="0" width="100" height="100" fill="none" stroke="#333" stroke-width="1.4"/>'
    return _sv(o, "-1 -1 102 102")
def _pie(parts):
    o = ""; a0 = -90; cols = ["#1971c2", "#f08c00", "#2f9e44", "#e03131", "#7048e8"]
    for k, (lab_, p) in enumerate(parts):
        a1 = a0 + 360 * p / 100; la = 1 if p > 50 else 0
        x0, y0 = 60 + 50 * math.cos(math.radians(a0)), 60 + 50 * math.sin(math.radians(a0)); x1, y1 = 60 + 50 * math.cos(math.radians(a1)), 60 + 50 * math.sin(math.radians(a1))
        o += f'<path d="M60,60 L{x0:.2f},{y0:.2f} A50,50 0 {la} 1 {x1:.2f},{y1:.2f} Z" fill="{cols[k]}" stroke="#fff" stroke-width="1.5"/>'
        am = math.radians((a0 + a1) / 2); o += f'<text x="{60 + 32 * math.cos(am):.1f}" y="{60 + 32 * math.sin(am) + 3:.1f}" font-size="8" text-anchor="middle" font-family="sans-serif" fill="#fff" font-weight="700">{lab_}</text>'
        a0 = a1
    return _sv(o, "0 0 120 120")
def percents():
    rnd = _r.Random(4005); sheets = []; ans = []
    def eqs(t, inst, gen, n=16, cols=2, fs=15):
        qs, a = zip(*[gen() for _ in range(n)]); sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, cols, fs))); ans.append((t, list(a)))
    ps = rnd.sample([7, 12, 25, 30, 45, 50, 63, 75, 88], 6)
    sheets.append(_ws("Shade the percentage", 1, "Per cent means 'out of 100'. Each grid has 100 squares. Shade the percentage shown.", _grid([_cellbox(_hgrid(), f'<div style="font-size:15pt;text-align:center;font-weight:700">{p}%</div>') for p in ps], 3, 2)))
    ans.append(("Shade the percentage", [f"{p} squares shaded" for p in ps]))
    FR = [("1/2", "0.5", "50%"), ("1/4", "0.25", "25%"), ("3/4", "0.75", "75%"), ("1/10", "0.1", "10%"), ("3/10", "0.3", "30%"), ("1/5", "0.2", "20%"), ("2/5", "0.4", "40%"), ("1/100", "0.01", "1%"), ("7/10", "0.7", "70%"), ("1/20", "0.05", "5%"), ("9/10", "0.9", "90%"), ("1/8", "0.125", "12.5%")]
    rows = []; a = []
    for k, tr in enumerate(FR):
        h = rnd.choice([0, 1, 2]); shown = [x if j == h else "" for j, x in enumerate(tr)]; rows.append("|".join(shown)); a.append(" = ".join(tr))
    sheets.append(_ws("Fractions, decimals, percentages", 2, "Each row shows the same amount three ways. Fill in the two missing ones.", ltbl(["Fraction", "Decimal", "Percentage"], ["33%", "33%", ""], rows, 26, True).replace("<td>", "<td style='text-align:center;font-size:14pt'>")))
    ans.append(("Fractions, decimals, percentages", a))
    def g1():
        p = rnd.choice([10, 50, 25, 20, 100, 1]); base = {10: 10, 50: 2, 25: 4, 20: 5, 100: 1, 1: 100}[p]; n = base * rnd.randint(2, 40)
        return (f"{p}% of {n} = ________", f"{n * p // 100}")
    eqs("Easy percentages of amounts", "10% = divide by 10. 50% = halve. 25% = halve and halve again. 1% = divide by 100.", g1, 18)
    def g2():
        p = rnd.choice([5, 15, 30, 40, 60, 75, 35, 90]); n = 20 * rnd.randint(1, 25)
        return (f"{p}% of {n} = ________", f"{n * p // 100}")
    eqs("Harder percentages of amounts", "Build them from easy ones: 15% = 10% + 5%, and 5% is half of 10%. 30% = 3 × 10%.", g2, 18)
    def g3():
        d = rnd.choice([10, 20, 25, 50, 4, 5]); x = rnd.randint(1, d - 1) if d > 1 else 1; return (f"{x} out of {d} = ______ %", f"{x * 100 // d}%" if x * 100 % d == 0 else f"{x * 100 / d:g}%")
    eqs("Write it as a percentage", "Change it to 'out of 100'. 3 out of 20: 20 × 5 = 100, so 3 × 5 = 15%.", g3, 18)
    def g4():
        pr = rnd.choice([20, 40, 50, 60, 80, 120, 150, 200, 250]); p = rnd.choice([10, 20, 25, 50, 5]); up = rnd.choice([True, False]); r = pr + pr * p // 100 if up else pr - pr * p // 100
        return (f"{pr} {'increased' if up else 'decreased'} by {p}% = ________", str(r))
    eqs("Increase and decrease", "Find the percentage first, then add it on (increase) or take it away (decrease).", g4, 16)
    IT = [("T-shirt", 18, 50), ("Trainers", 60, 25), ("Board game", 24, 10), ("Headphones", 80, 30), ("Backpack", 35, 20), ("Bike helmet", 45, 40), ("Book", 12, 25), ("Football", 16, 50)]
    sheets.append(_ws("Sale shopping", len(sheets) + 1, "Everything is in the sale! Work out how much you save and the new price.", ltbl(["Item", "Price", "Discount", "You save", "Sale price"], ["24%", "15%", "15%", "", ""], [f"{n}|{p:.2f}|{d}% off" for n, p, d in IT], 30, True)))
    ans.append(("Sale shopping", [f"{n}: save {p * d / 100:.2f}, pay {p - p * d / 100:.2f}" for n, p, d in IT]))
    def g5():
        while True:
            p1, n1 = rnd.choice([10, 20, 25, 50, 30]), 20 * rnd.randint(1, 10); p2, n2 = rnd.choice([10, 20, 25, 50, 75]), 20 * rnd.randint(1, 10)
            a1, a2 = n1 * p1 / 100, n2 * p2 / 100
            if a1 != a2: return (f'{p1}% of {n1} &nbsp;<span style="display:inline-block;width:22pt;height:22pt;border:1.4pt solid #999;border-radius:50%;vertical-align:middle"></span>&nbsp; {p2}% of {n2}', f"{a1:g} {'>' if a1 > a2 else '<'} {a2:g}")
    eqs("Compare", "Work out both sides and write &lt; or &gt; in the circle.", g5, 12, 1, 15)
    PIE = [("Football", 40), ("Swim", 25), ("Dance", 20), ("Tennis", 15)]
    qs = [("What percentage chose football?", "40%"), ("Which activity was least popular?", "Tennis"), ("What percentage did NOT choose swimming?", "75%"), ("200 children were asked. How many chose dance?", "40"), ("How many of the 200 chose football or tennis?", "110")]
    sheets.append(_ws("Pie chart", len(sheets) + 1, "200 children chose their favourite after-school club. The pie chart shows the results.", f'<div style="height:220pt;display:flex;justify-content:center"><div style="width:220pt">{_pie(PIE)}</div></div>' + '<div class="small" style="text-align:center;margin-bottom:6pt">' + " · ".join(f"{n} {p}%" for n, p in PIE) + '</div>'
                     + '<div style="flex:1;display:flex;flex-direction:column">' + "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:12.5pt;border-bottom:.6pt solid #eee"><span class="small" style="width:18pt">{k + 1}.</span>{q}<span style="margin-left:auto">________</span></div>' for k, (q, _) in enumerate(qs)) + '</div>'))
    ans.append(("Pie chart", [a_ for _, a_ in qs]))
    WP = [("A class has 30 pupils. 40% are boys. How many boys are there?", "12"), ("Sara scored 18 out of 25 in a test. What percentage is that?", "72%"), ("A coat costs 80. It is reduced by 15%. What is the new price?", "68"), ("A school has 400 pupils. 5% walk to school. How many walk?", "20"),
          ("A 500 ml bottle says '20% extra free'. How much is in it now?", "600 ml"), ("Tom saves 25% of his 12 pocket money. How much does he save?", "3"), ("A town of 2,000 grows by 10%. What is the new population?", "2,200"), ("In a bag of 50 sweets, 14 are red. What percentage are red?", "28%")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working for each one.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    intro = pg("Percentages Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 9 to 12: shading percentages on hundred grids, matching fractions, decimals and percentages, finding percentages of amounts, writing amounts as percentages, increases and decreases, sale shopping, comparing, reading a pie chart and word problems, plus answer keys and a certificate.'
                 + '<br><br><b>Key facts</b><br>· 50% = ½ &nbsp; · 25% = ¼ &nbsp; · 75% = ¾ &nbsp; · 10% = 1/10 &nbsp; · 20% = 1/5 &nbsp; · 1% = 1/100<br>· To find 10%, divide by 10. Then build: 30% = 3 × 10%, 5% = half of 10%, 15% = 10% + 5%.<br>· Amounts are left without a currency sign so they work anywhere.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PERCENTAGES", "100% brilliant!", "for finishing all the percentages sheets")]

PRODUCTS = [("Math-Cage-Puzzles", "#c2255c", "#fff0f6", cagebook), ("Doubling-Halving-Worksheets", "#1971c2", "#e7f5ff", doubling), ("Coordinates-Worksheets", "#2b8a3e", "#ebfbee", coords),
            ("House-Pet-Sitter-Pack", "#e67700", "#fff9db", sitter), ("Percentages-Worksheets", "#5f3dc4", "#f3f0ff", percents)]
