# Round 42 printables. exec()'d by build_round.py. Reuses all helpers from more_printables35.py (which pulls in 34, 33...).
_s35 = (HERE / "more_printables35.py").read_text(); exec(_s35[:_s35.rindex("PRODUCTS = [")])
_r.seed(42)

# 1. Star battle
def _sb_svg(p, sol=False):
    N = p["N"]; R = p["R"]; S = 50; o = ""
    PAL = ["#fff4e6", "#e7f5ff", "#ebfbee", "#fff0f6", "#f3f0ff", "#fff9db", "#e3fafc", "#f8f0fc"]
    for r in range(N):
        for c in range(N): o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="{PAL[R[r][c] % 8] if sol else "#fff"}" stroke="#ced4da" stroke-width="1"/>'
    for r in range(N):
        for c in range(N):
            if c + 1 < N and R[r][c] != R[r][c + 1]: o += f'<line x1="{(c + 1) * S}" y1="{r * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="square"/>'
            if r + 1 < N and R[r][c] != R[r + 1][c]: o += f'<line x1="{c * S}" y1="{(r + 1) * S}" x2="{(c + 1) * S}" y2="{(r + 1) * S}" stroke="#222" stroke-width="3.5" stroke-linecap="square"/>'
    if sol:
        for r, c in enumerate(p["S"]): o += f'<text x="{c * S + S / 2}" y="{r * S + S * .74}" font-size="34" text-anchor="middle" fill="var(--c)">★</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="5"/>'
    return f'<svg viewBox="-3 -3 {N * S + 6} {N * S + 6}" style="width:100%;height:100%;display:block">{o}</svg>'
def starbattle():
    P = _json.load(open(HERE / "starbattle_round42.json")); lev = {6: "Easy", 7: "Medium", 8: "Hard"}
    ex = {"N": 4, "R": [[0, 0, 1, 1], [0, 2, 2, 1], [3, 2, 2, 1], [3, 3, 2, 1]], "S": [1, 3, 0, 2]}
    intro = pg("Star Battle Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Place stars in the grid so that:<br>1. Every row has exactly one star.<br>2. Every column has exactly one star.<br>3. Every outlined region has exactly one star.<br>4. Stars never touch each other, not even diagonally.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Mark squares that can\'t hold a star with a small dot.<br>· When you place a star, dot all eight squares around it, plus the rest of its row, column and region.<br>· Small regions are a great place to start: a region of two squares side by side means the star is in one of them, so the squares touching both can be dotted.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:120pt;height:120pt">{_sb_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:120pt;height:120pt">{_sb_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|6 × 6", "11–20|Medium|7 × 7", "21–30|Hard|8 × 8"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_sb_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_sb_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Telling time
def _clk(h=None, m=0, nums=True):
    o = '<circle cx="60" cy="60" r="55" fill="#fff" stroke="#222" stroke-width="2.6"/>'
    for k in range(60):
        a, b = _P(60, 60, 54, 90 - k * 6), _P(60, 60, 50 if k % 5 else 46, 90 - k * 6); o += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#222" stroke-width="{1.6 if k % 5 == 0 else .6}"/>'
    if nums:
        for k in range(12): x, y = _P(60, 60, 38, 90 - k * 30); o += f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="600">{k or 12}</text>'
    if h is not None:
        ha = 90 - ((h % 12) + m / 60) * 30; ma = 90 - m * 6; hx, hy = _P(60, 60, 25, ha); mx, my = _P(60, 60, 40, ma)
        o += f'<line x1="60" y1="60" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#222" stroke-width="4.5" stroke-linecap="round"/><line x1="60" y1="60" x2="{mx:.1f}" y2="{my:.1f}" stroke="var(--c)" stroke-width="2.6" stroke-linecap="round"/>'
    o += '<circle cx="60" cy="60" r="3.2" fill="#222"/>'
    return _sv(o, "0 0 120 120")
def _tw(h, m):
    H = lambda x: (x - 1) % 12 + 1
    if m == 0: return f"{H(h)} o'clock"
    if m == 15: return f"quarter past {H(h)}"
    if m == 30: return f"half past {H(h)}"
    if m == 45: return f"quarter to {H(h + 1)}"
    if m < 30: return f"{m} minutes past {H(h)}" if m != 1 else f"1 minute past {H(h)}"
    return f"{60 - m} minutes to {H(h + 1)}"
def _dg(h, m): return f"{(h - 1) % 12 + 1}:{m:02d}"
def telltime():
    rnd = _r.Random(4201); sheets = []; ans = []
    def clocks(t, inst, times, cols=4, rows=3, foot='<div style="font-size:13pt;text-align:center">______ : ______</div>', a=None):
        sheets.append(_ws(t, len(sheets) + 1, inst, _grid([_cellbox(_clk(h, m), foot, i + 1) for i, (h, m) in enumerate(times)], cols, rows))); ans.append((t, a or [_dg(h, m) for h, m in times]))
    def pick(n, ms):
        out = []; seen = set()
        while len(out) < n:
            t = (rnd.randint(1, 12), rnd.choice(ms))
            if t not in seen: seen.add(t); out.append(t)
        return out
    clocks("O'clock", "The short hand shows the hour. When the long hand points straight up to 12, it's something o'clock. Write the time.", pick(12, [0]), foot='<div style="font-size:13pt;text-align:center">______ o\'clock</div>', a=None)
    ans[-1] = ("O'clock", [_tw(h, m) for h, m in [(int(x.split(':')[0]), 0) for x in ans[-1][1]]])
    clocks("Half past", "When the long hand points down to 6, it's half past. The short hand is halfway between two numbers.", pick(6, [0]) + pick(6, [30]))
    clocks("Quarter past and quarter to", "Long hand on 3: quarter past. Long hand on 9: quarter to the next hour. Write the time in words.", pick(12, [15, 45]), foot='<div style="font-size:12pt;text-align:center">________________</div>')
    ans[-1] = (ans[-1][0], [_tw(*t) for t in sheets and [tuple(map(int, x.split(':'))) for x in ans[-1][1]]])
    clocks("Five minutes", "Each number on the clock is 5 minutes for the long hand. Count in fives from the 12.", pick(12, [5, 10, 20, 25, 35, 40, 50, 55]))
    clocks("To the minute", "Count the small marks: each one is one minute. Write the exact time.", pick(12, [m for m in range(60) if m % 5]))
    dr = pick(8, [0, 15, 30, 45, 10, 20, 40, 50])
    sheets.append(_ws("Draw the hands", len(sheets) + 1, "Draw the hands to show each time. Make the hour hand shorter than the minute hand!", _grid([_cellbox(_clk(), f'<div style="font-size:14pt;text-align:center;font-weight:700">{_dg(h, m)}</div>', i + 1) for i, (h, m) in enumerate(dr)], 4, 2)))
    ans.append(("Draw the hands", [f"{_dg(h, m)} (hour hand {'on' if m == 0 else 'past'} {(h - 1) % 12 + 1}, minute hand on {m // 5 or 12})" for h, m in dr]))
    ws_ = pick(16, [0, 15, 30, 45, 5, 10, 20, 25, 35, 40, 50, 55])
    qs = [f"{_tw(h, m).capitalize()} = ____ : ____" if k % 2 == 0 else f"{_dg(h, m)} in words: ______________________" for k, (h, m) in enumerate(ws_)]
    sheets.append(_ws("Words and digits", len(sheets) + 1, "Change words to digital time, and digital time to words.", _qgrid(qs, 1, 13))); ans.append(("Words and digits", [_dg(h, m) if k % 2 == 0 else _tw(h, m) for k, (h, m) in enumerate(ws_)]))
    cells = []; a = []
    for i in range(6):
        h1, m1 = rnd.randint(1, 10), rnd.choice([0, 15, 30, 45, 10, 20]); d = rnd.choice([15, 30, 45, 60, 90, 120, 25, 40]); t2 = h1 * 60 + m1 + d; h2, m2 = t2 // 60, t2 % 60
        cells.append(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><span class="small">{i + 1}.</span><div style="flex:1;display:flex;align-items:center;gap:6pt;min-height:0"><div style="flex:1;height:100%">{_clk(h1, m1)}</div><span style="font-size:16pt">→</span><div style="flex:1;height:100%">{_clk(h2, m2)}</div></div><div style="font-size:12.5pt;text-align:center">Start ____ &nbsp; End ____ &nbsp; Time taken ________</div></div>')
        a.append(f"{_dg(h1, m1)} to {_dg(h2, m2)}: {d // 60} h {d % 60} min" if d >= 60 else f"{_dg(h1, m1)} to {_dg(h2, m2)}: {d} minutes")
    sheets.append(_ws("How long did it take?", len(sheets) + 1, "Read the start and end clocks, then work out how much time passed.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(cells) + '</div>')); ans.append(("How long did it take?", a))
    qs = []; a = []
    for k in range(16):
        h = rnd.randint(0, 23); m = rnd.choice([0, 15, 30, 45, 5, 20, 40, 10, 50])
        if k % 2 == 0: qs.append(f"{(h - 1) % 12 + 1}:{m:02d} {'am' if h < 12 else 'pm'} = ______ (24-hour)"); a.append(f"{h:02d}:{m:02d}")
        else: qs.append(f"{h:02d}:{m:02d} = ______ am / pm"); a.append(f"{(h - 1) % 12 + 1}:{m:02d} {'am' if h < 12 else 'pm'}")
    sheets.append(_ws("24-hour clock", len(sheets) + 1, "After midday, add 12 to the hour: 3:15 pm = 15:15. Midnight is 00:00 and midday is 12:00.", _qgrid(qs, 2, 14))); ans.append(("24-hour clock", a))
    WP = [("School starts at 8:45. Mia arrives 10 minutes early. What time does she arrive?", "8:35"), ("A film starts at 6:30 pm and lasts 1 hour 45 minutes. When does it finish?", "8:15 pm"), ("The bus leaves at 14:20 and arrives at 15:05. How long is the journey?", "45 minutes"),
          ("Sam went to bed at 8:15 pm and woke at 7:00 am. How long did he sleep?", "10 hours 45 minutes"), ("A cake needs 40 minutes in the oven. It went in at 3:35. When is it ready?", "4:15"), ("Swimming is from 10:00 to 11:30. How long is that in minutes?", "90 minutes"),
          ("It's quarter to 5. What time was it half an hour ago?", "quarter past 4 (4:15)"), ("A train is 25 minutes late. It was due at 09:50. When does it arrive?", "10:15")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Draw a clock or a time line to help you.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    intro = pg("Telling Time Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 5 to 10: o\'clock, half past, quarter past and quarter to, five minutes, to the minute, drawing the hands, words and digital times, how long did it take, the 24-hour clock and word problems, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· The short hand is the hour hand; the long hand is the minute hand.<br>· The minute hand counts in fives: 1 = 5 minutes, 2 = 10 minutes, 3 = quarter past...<br>· At half past, the hour hand is halfway to the next number.</div>'
                 + f'<div class="cols" style="flex:none;margin-top:8pt"><div style="height:140pt;display:flex;justify-content:center"><div style="width:140pt">{_clk(10, 10)}</div></div><div class="small" style="display:flex;align-items:center">Ten past ten (10:10): the minute hand points to 2 and the hour hand has just moved past 10.</div></div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 22, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("TIME", "Right on time!", "for finishing all the telling time sheets")]

# 3. Area and perimeter
def _gshape(cells, W=10, H=8, dims=False):
    S = 14; o = "".join(f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="none" stroke="#dee2e6" stroke-width=".6"/>' for r in range(H) for c in range(W))
    st = set(cells); o += "".join(f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="var(--s)" stroke="none"/>' for r, c in cells)
    for r, c in cells:
        for (dr, dc), (x1, y1, x2, y2) in [((-1, 0), (c, r, c + 1, r)), ((1, 0), (c, r + 1, c + 1, r + 1)), ((0, -1), (c, r, c, r + 1)), ((0, 1), (c + 1, r, c + 1, r + 1))]:
            if (r + dr, c + dc) not in st: o += f'<line x1="{x1 * S}" y1="{y1 * S}" x2="{x2 * S}" y2="{y2 * S}" stroke="var(--c)" stroke-width="2" stroke-linecap="round"/>'
    return _sv(o, f"-2 -2 {W * S + 4} {H * S + 4}")
def _perim(cells):
    st = set(cells); return sum((r + a, c + b) not in st for r, c in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
def _rshape(rnd, W=10, H=8):
    while True:
        w, h = rnd.randint(2, 6), rnd.randint(2, 5); r0, c0 = rnd.randint(0, H - h), rnd.randint(0, W - w); cells = {(r, c) for r in range(r0, r0 + h) for c in range(c0, c0 + w)}
        if rnd.random() < 0.7:
            w2, h2 = rnd.randint(1, 4), rnd.randint(1, 4); r1, c1 = rnd.randint(0, H - h2), rnd.randint(0, W - w2); add = {(r, c) for r in range(r1, r1 + h2) for c in range(c1, c1 + w2)}
            if not any((r + a, c + b) in cells for r, c in add for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))): continue
            cells |= add
        # must be simply connected-ish: reject holes
        hole = any((r, c) not in cells and all((r + a, c + b) in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) for r in range(H) for c in range(W))
        if not hole and len(cells) >= 4: return sorted(cells)
def _rect(w, h, lw=None, lh=None, sc=None):
    sc = sc or min(130 / w, 80 / h); W_, H_ = w * sc, h * sc; x0, y0 = (160 - W_) / 2, (110 - H_) / 2
    o = f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{W_:.1f}" height="{H_:.1f}" fill="var(--s)" stroke="var(--c)" stroke-width="2"/>'
    o += f'<text x="{80}" y="{y0 + H_ + 13:.1f}" font-size="11" text-anchor="middle" font-family="sans-serif" font-weight="700">{lw if lw is not None else w}</text><text x="{x0 + W_ + 5:.1f}" y="{y0 + H_ / 2 + 4:.1f}" font-size="11" font-family="sans-serif" font-weight="700">{lh if lh is not None else h}</text>'
    return _sv(o, "0 0 175 120")
def _lshape(a, b, c, d):
    # outer a × b with a c × d notch cut from the top-right corner
    sc = min(130 / a, 85 / b); X = lambda v: 30 + v * sc; Y = lambda v: 10 + v * sc
    pts = [(0, 0), (a - c, 0), (a - c, d), (a, d), (a, b), (0, b)]
    o = '<polygon points="' + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts) + '" fill="var(--s)" stroke="var(--c)" stroke-width="2"/>'
    T = lambda x, y, t, anc="middle": f'<text x="{x:.1f}" y="{y:.1f}" font-size="10.5" text-anchor="{anc}" font-family="sans-serif" font-weight="700">{t}</text>'
    o += T(X(a / 2), Y(b) + 12, f"{a} m") + T(X(0) - 4, Y(b / 2) + 4, f"{b} m", "end") + T(X((a - c) / 2), Y(0) - 3, f"{a - c} m") + T(X(a) + 4, Y((d + b) / 2) + 4, f"{b - d} m", "start") + T(X(a - c) - 4, Y(d / 2) + 4, f"{d} m", "end") + T(X(a - c / 2), Y(d) - 3, f"{c} m")
    return _sv(o, "0 0 195 120")
def areaperim():
    rnd = _r.Random(4202); sheets = []; ans = []
    sh = [_rshape(rnd) for _ in range(6)]
    sheets.append(_ws("Count the squares", 1, "Each small square is 1 square unit. Count the shaded squares to find the area of each shape.", _grid([_cellbox(_gshape(s), '<div style="font-size:13pt;text-align:center">Area = ______ squares</div>', i + 1) for i, s in enumerate(sh)], 2, 3)))
    ans.append(("Count the squares", [f"{len(s)} squares" for s in sh]))
    sh = [_rshape(rnd) for _ in range(6)]
    sheets.append(_ws("Perimeter on a grid", len(sheets) + 1, "The perimeter is the distance all the way around the outside. Count the edges of the squares around each shape.", _grid([_cellbox(_gshape(s), '<div style="font-size:13pt;text-align:center">Perimeter = ______ units</div>', i + 1) for i, s in enumerate(sh)], 2, 3)))
    ans.append(("Perimeter on a grid", [f"{_perim(s)} units" for s in sh]))
    sh = [_rshape(rnd) for _ in range(6)]
    sheets.append(_ws("Area and perimeter", len(sheets) + 1, "Find both the area and the perimeter of each shape.", _grid([_cellbox(_gshape(s), '<div style="font-size:12.5pt;text-align:center">Area = ____ &nbsp; Perimeter = ____</div>', i + 1) for i, s in enumerate(sh)], 2, 3)))
    ans.append(("Area and perimeter", [f"A = {len(s)}, P = {_perim(s)}" for s in sh]))
    rs = [(rnd.randint(2, 12), rnd.randint(2, 9)) for _ in range(8)]; un = ["cm", "m", "cm", "m", "cm", "mm", "m", "cm"]
    sheets.append(_ws("Rectangles", len(sheets) + 1, "Area = length × width. Perimeter = add up all four sides (or 2 × length + 2 × width). Remember the units: cm² for area, cm for perimeter.", _grid([_cellbox(_rect(w, h, f"{w} {u}", f"{h} {u}"), '<div style="font-size:12pt;text-align:center">Area ______ &nbsp; Perimeter ______</div>', i + 1) for i, ((w, h), u) in enumerate(zip(rs, un))], 2, 4)))
    ans.append(("Rectangles", [f"A = {w * h} {u}², P = {2 * (w + h)} {u}" for (w, h), u in zip(rs, un)]))
    cells = []; a = []
    for i in range(8):
        w, h = rnd.randint(3, 12), rnd.randint(2, 9)
        if i % 2 == 0: cells.append(_cellbox(_rect(w, h, f"{w} cm", "? cm"), f'<div style="font-size:12pt;text-align:center">Area = {w * h} cm². Missing side = ______</div>', i + 1)); a.append(f"{h} cm")
        else: cells.append(_cellbox(_rect(w, h, f"{w} cm", "? cm"), f'<div style="font-size:12pt;text-align:center">Perimeter = {2 * (w + h)} cm. Missing side = ______</div>', i + 1)); a.append(f"{h} cm")
    sheets.append(_ws("Missing sides", len(sheets) + 1, "Use the area or the perimeter to work out the missing side. Area ÷ length = width. For perimeter: halve it, then take away the length.", _grid(cells, 2, 4))); ans.append(("Missing sides", a))
    cells = []; a = []
    for i in range(6):
        A_, B_ = rnd.randint(7, 14), rnd.randint(5, 10); c_, d_ = rnd.randint(2, A_ - 3), rnd.randint(2, B_ - 2)
        cells.append(_cellbox(_lshape(A_, B_, c_, d_), '<div style="font-size:12pt;text-align:center">Area ______ &nbsp; Perimeter ______</div>', i + 1)); a.append(f"A = {A_ * B_ - c_ * d_} m², P = {2 * (A_ + B_)} m")
    sheets.append(_ws("L-shapes", len(sheets) + 1, "Split each shape into two rectangles, find their areas and add them. For the perimeter, add every outside edge. (Not drawn to scale.)", _grid(cells, 2, 3))); ans.append(("L-shapes", a))
    cells = []; a = []
    for i in range(6):
        A_ = rnd.choice([12, 16, 18, 20, 24, 36]); fs = [(w, A_ // w) for w in range(1, A_ + 1) if A_ % w == 0 and w <= A_ // w]
        cells.append(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><b>{i + 1}. Draw every rectangle with an area of {A_} squares.</b><div style="flex:1;min-height:0;margin-top:4pt;background-image:linear-gradient(#dee2e6 .6pt,transparent .6pt),linear-gradient(90deg,#dee2e6 .6pt,transparent .6pt);background-size:12pt 12pt"></div><span class="small">Which one has the smallest perimeter? ______</span></div>')
        a.append(", ".join(f"{w}×{h}" for w, h in fs) + f"; smallest perimeter {min(fs, key=lambda t: t[0] + t[1])[0]}×{min(fs, key=lambda t: t[0] + t[1])[1]}")
    sheets.append(_ws("Same area, different shapes", len(sheets) + 1, "Draw on the squared paper. Think about all the pairs of numbers that multiply to make the area.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(cells) + '</div>')); ans.append(("Same area, different shapes", a))
    WP = [("A garden is 8 m long and 5 m wide. What is its area?", "40 m²"), ("How much fence goes all the way around the same garden?", "26 m"), ("A square tile has sides of 9 cm. What is its area?", "81 cm²"), ("A rug is 3 m by 2 m. What is its perimeter?", "10 m"),
          ("A room has an area of 24 m². It is 6 m long. How wide is it?", "4 m"), ("A square has a perimeter of 36 cm. How long is each side?", "9 cm"), ("A playground is 20 m by 15 m. Grass costs 3 per square metre. What does it cost?", "900"), ("A picture is 30 cm by 20 cm. How much ribbon goes around the edge?", "100 cm")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Draw a sketch to help. Is the question about area (inside) or perimeter (around)?", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    intro = pg("Area & Perimeter Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 7 to 11: counting squares for area, perimeter on a grid, area and perimeter together, rectangles with measurements, missing sides, L-shapes, drawing rectangles with the same area, and word problems, plus answer keys and a certificate.'
                 + '<br><br><b>Key facts</b><br>· Area is the space inside a shape, measured in square units (cm², m²).<br>· Perimeter is the distance all the way around, measured in units (cm, m).<br>· Rectangle: area = length × width; perimeter = 2 × (length + width).</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("AREA & PERIMETER", "All around brilliant!", "for finishing all the area and perimeter sheets")]

# 4. Kids cooking journal
def cooking():
    F = lambda labels, h=24: '<table style="flex:none">' + "".join(f"<tr style='height:{h}pt'><td style='width:36%;font-weight:600;font-size:10.5pt'>{x}</td><td></td></tr>" for x in labels) + '</table>'
    P = []
    P.append(pg("My Cooking Journal", "For young chefs", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>Welcome, chef!</b><br>Use this journal to write down the recipes you make, how they turned out and what you learned. Always cook with a grown-up, especially when using knives, the oven or the hob.</div>'
             + '<div class="lbl">About me</div>' + F(["Chef's name", "Age", "My favourite food", "Food I'd like to learn to make", "My cooking helper", "My best dish so far"]) + '<div class="lbl">Draw yourself in your chef\'s hat</div>' + _dots()))
    SAFE = ["Wash your hands with soap before you start and after touching raw meat or eggs.", "Tie back long hair and roll up your sleeves.", "Ask a grown-up before using knives, the oven, the hob or anything electric.", "Turn pan handles inwards so they can't be knocked.",
            "Use oven gloves for anything hot.", "Keep raw meat away from food that's ready to eat.", "Wipe up spills straight away so nobody slips.", "Clean up as you go, and leave the kitchen tidy!"]
    P.append(pg("Kitchen safety", "Read before you cook", '<div style="flex:1;display:flex;flex-direction:column;gap:6pt">' + "".join(f'<div class="box" style="flex:1;display:flex;align-items:center;gap:10pt;font-size:13pt"><span style="font-size:20pt;font-weight:700;color:var(--c);width:26pt">{i + 1}</span>{t}<span style="margin-left:auto;font-size:16pt">☐</span></div>' for i, t in enumerate(SAFE)) + '</div>'
             + '<div style="margin-top:8pt;font-size:12pt">I promise to cook safely. Signed: ____________________</div>'))
    MS = [("tsp", "teaspoon", "5 ml"), ("tbsp", "tablespoon", "15 ml (3 teaspoons)"), ("cup", "cup", "about 240 ml"), ("g", "gram", "1 g ≈ a paper clip"), ("kg", "kilogram", "1,000 g"), ("ml", "millilitre", "1 ml ≈ 20 drops"), ("l", "litre", "1,000 ml"), ("°C / °F", "oven temperature", "180 °C ≈ 350 °F")]
    P.append(pg("Measuring", "Cooking words and amounts", ltbl(["Short", "Word", "How much"], ["16%", "28%", ""], [f"{a}|{b}|{c}" for a, b, c in MS], 28).replace("<td></td><td></td></tr>", "</tr>")
             + '<div class="lbl">Cooking words</div>' + ltbl(["Word", "What it means"], ["24%", ""], ["Whisk|Beat quickly to add air", "Fold|Mix gently so the air stays in", "Simmer|Cook just below boiling, with small bubbles", "Knead|Push and fold dough with your hands", "Grate|Rub on a grater to make small pieces", "Preheat|Turn the oven on before you need it", "Season|Add salt, pepper or herbs to taste"], 26).replace("<td></td></tr>", "</tr>")
             + fill("New words I learned")))
    for k in range(1, 7):
        P.append(pg(f"Recipe {k}", "My recipe", '<div class="cols" style="flex:none"><div>' + F(["Recipe name", "Makes / serves", "Time it takes", "Who I cooked with", "Date"], 22) + '</div><div class="box" style="flex:0 0 38%;height:118pt;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:10pt">Draw or stick a photo</div></div>'
                 + '<div class="cols" style="flex:1;min-height:0"><div style="flex:0 0 40%;display:flex;flex-direction:column">' + box("Ingredients", lines(12), extra="overflow:hidden;min-height:0") + '</div><div style="display:flex;flex-direction:column">' + box("Steps", "".join(f'<div style="display:flex;align-items:flex-end;height:22pt;border-bottom:.6pt solid #ccc"><b style="width:14pt;color:var(--c)">{s}</b></div>' for s in range(1, 13)), extra="overflow:hidden;min-height:0") + '</div></div>'
                 + '<div style="display:flex;gap:14pt;font-size:12pt;margin-top:4pt"><span>How did it taste?</span><span style="font-size:15pt;letter-spacing:4pt">☆☆☆☆☆</span><span style="margin-left:auto">Make it again? ☐ Yes ☐ No</span></div>'))
    P.append(pg("Taste test", "Try something new", ltbl(["Food I tried", "Sweet, salty, sour, bitter?", "Crunchy, soft, chewy?", "Rating ☆☆☆☆☆", "Try again?"], ["24%", "20%", "18%", "20%", ""], [""] * 14, 30, True)))
    P.append(pg("Shopping list", "What we need", '<div class="cols" style="flex:1;min-height:0">' + "".join(f'<div style="display:flex;flex-direction:column">{box(t, lines(16), extra="overflow:hidden;min-height:0")}</div>' for t in ["Fruit & vegetables", "Cupboard & fridge"]) + '</div>' + lab("For the recipe", 3)))
    P.append(pg("Plan a meal", "Be the chef for the day", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c);font-size:13pt">{t}</b><div style="flex:1;border:.8pt dashed #ced4da;border-radius:4pt;margin:4pt 0"></div>{lines(3)}</div>' for t in ["Starter", "Main course", "Dessert", "Drink"]) + '</div>'
             + F(["Who's coming", "Time we eat", "Table decorations"], 22)))
    P.append(cert("JUNIOR CHEF", "Star cook!", "for cooking all the recipes in this journal"))
    return P

# 5. Number patterns
def _shapes_pat(seq):
    o = ""; x = 8
    for s, col in seq:
        if s == "c": o += f'<circle cx="{x + 9}" cy="18" r="9" fill="{col}"/>'
        elif s == "s": o += f'<rect x="{x}" y="9" width="18" height="18" fill="{col}"/>'
        elif s == "t": o += f'<polygon points="{x + 9},8 {x + 18},27 {x},27" fill="{col}"/>'
        else: o += f'<rect x="{x}" y="9" width="18" height="18" fill="none" stroke="#999" stroke-dasharray="3 2" stroke-width="1.2"/><text x="{x + 9}" y="23" font-size="12" text-anchor="middle" font-family="sans-serif" fill="#999">?</text>'
        x += 24
    return _sv(o, f"0 0 {x + 8} 36")
def patterns():
    rnd = _r.Random(4203); sheets = []; ans = []
    def seqsheet(t, inst, gen, n=12):
        qs = []; a = []
        for _ in range(n):
            s, blanks = gen(); qs.append(" , ".join(("____" if i in blanks else str(v)) for i, v in enumerate(s))); a.append(", ".join(str(s[i]) for i in sorted(blanks)))
        sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, 1, 15))); ans.append((t, a))
    def g_add():
        st = rnd.randint(1, 50); d = rnd.choice([2, 3, 4, 5, 6, 10, 11, 25]); s = [st + d * i for i in range(7)]; return s, {4, 5, 6}
    seqsheet("Counting on", "Each pattern goes up by the same amount every time. Find the rule, then fill in the next three numbers.", g_add)
    def g_sub():
        d = rnd.choice([2, 3, 4, 5, 7, 9, 10, 20]); st = d * 7 + rnd.randint(0, 40); s = [st - d * i for i in range(7)]; return s, {4, 5, 6}
    seqsheet("Counting back", "These patterns go down by the same amount each time. Fill in the next three numbers.", g_sub)
    def g_miss():
        st = rnd.randint(0, 60); d = rnd.choice([2, 3, 4, 5, 6, 8, 10, -3, -5]); s = [st + d * i + (60 if d < 0 else 0) for i in range(7)]; b = set(rnd.sample(range(7), 3)); return s, b
    seqsheet("Missing numbers", "Some numbers are missing from the middle. Work out the rule and fill in the gaps.", g_miss)
    def g_mul():
        st = rnd.choice([1, 2, 3, 5]); k = rnd.choice([2, 3, 10]) if st != 5 else 2; s = [st * k ** i for i in range(6)]
        if rnd.random() < 0.4: s = s[::-1]
        return s, {3, 4, 5}
    seqsheet("Doubling, tripling and ×10", "These patterns multiply (or divide) by the same number each time. Fill in the last three.", g_mul, 10)
    qs = []; a = []
    for _ in range(12):
        kind = rnd.choice(["add", "sub", "mul"])
        if kind == "add": d = rnd.choice([3, 4, 6, 7, 9, 12, 15]); st = rnd.randint(1, 30); s = [st + d * i for i in range(5)]; a.append(f"add {d}")
        elif kind == "sub": d = rnd.choice([3, 4, 6, 8, 11, 15]); st = d * 6 + rnd.randint(0, 30); s = [st - d * i for i in range(5)]; a.append(f"subtract {d}")
        else: k = rnd.choice([2, 3]); st = rnd.choice([1, 2, 3, 4]); s = [st * k ** i for i in range(5)]; a.append(f"multiply by {k}")
        qs.append(", ".join(map(str, s)) + " &nbsp; Rule: ____________")
    sheets.append(_ws("What's the rule?", len(sheets) + 1, "Look at how each number changes to the next one. Write the rule, like 'add 4' or 'multiply by 2'.", _qgrid(qs, 1, 15))); ans.append(("What's the rule?", a))
    COLS = ["#e03131", "#1971c2", "#2f9e44", "#f08c00", "#7048e8"]; rows = []; a = []
    for k in range(8):
        while True:
            unit = [(rnd.choice("cst"), rnd.choice(COLS)) for _ in range(rnd.choice([2, 3, 3, 4]))]
            if len(set(unit)) == len(unit): break
        full = (unit * 6)[:10]; hide = {7, 8, 9}; shown = [x if i not in hide else ("?", "") for i, x in enumerate(full)]
        rows.append(f'<div style="flex:1;display:flex;align-items:center;gap:8pt;border-bottom:.6pt solid #eee"><span class="small" style="width:14pt">{k + 1}.</span><div style="flex:1;height:85%">{_shapes_pat(shown)}</div></div>')
        nm = {"c": "circle", "s": "square", "t": "triangle"}; cn = {"#e03131": "red", "#1971c2": "blue", "#2f9e44": "green", "#f08c00": "orange", "#7048e8": "purple"}
        a.append(", ".join(f"{cn[full[i][1]]} {nm[full[i][0]]}" for i in sorted(hide)))
    sheets.append(_ws("Shape patterns", len(sheets) + 1, "Find the part that repeats. Draw and colour the three missing shapes in the dashed boxes.", '<div style="flex:1;display:flex;flex-direction:column">' + "".join(rows) + '</div>')); ans.append(("Shape patterns", a))
    m = rnd.choice([3, 4, 6, 7]); m2 = rnd.choice([x for x in (5, 9, 4) if x != m])
    hsq = '<table style="flex:none;table-layout:fixed;width:100%">' + "".join("<tr style='height:26pt'>" + "".join(f"<td style='text-align:center;font-size:12pt;border:.8pt solid #adb5bd'>{r * 10 + c + 1}</td>" for c in range(10)) + "</tr>" for r in range(10)) + "</table>"
    sheets.append(_ws("Hundred square patterns", len(sheets) + 1, f"Colour all the multiples of {m} in one colour. Circle the multiples of {m2}. What patterns do you see? Which numbers are coloured AND circled?", hsq + lab("I noticed", 3)))
    ans.append(("Hundred square patterns", [f"multiples of {m}: " + ", ".join(str(x) for x in range(m, 101, m)), f"coloured and circled (multiples of {m * m2 // math.gcd(m, m2)}): " + ", ".join(str(x) for x in range(m * m2 // math.gcd(m, m2), 101, m * m2 // math.gcd(m, m2)))]))
    def dots(n, kind):
        o = ""
        if kind == "sq":
            for r in range(n):
                for c in range(n): o += f'<circle cx="{8 + c * 12}" cy="{8 + r * 12}" r="4" fill="var(--c)"/>'
            return _sv(o, f"0 0 {16 + (n - 1) * 12} {16 + (n - 1) * 12}")
        for r in range(n):
            for c in range(r + 1): o += f'<circle cx="{8 + (n - 1 - r) * 6 + c * 12}" cy="{8 + r * 11}" r="4" fill="var(--c)"/>'
        return _sv(o, f"0 0 {16 + (n - 1) * 12} {16 + (n - 1) * 11}")
    body = ""
    for kind, nm in (("sq", "Square numbers"), ("tr", "Triangle numbers")):
        body += f'<div class="lbl">{nm}</div><div style="display:flex;align-items:flex-end;gap:14pt;height:80pt">' + "".join(f'<div style="display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end"><div style="width:{14 + n * 12}pt">{dots(n, kind)}</div><span>{n * n if kind == "sq" else n * (n + 1) // 2}</span></div>' for n in range(1, 5)) + '<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;color:#999">?<br>____</div></div>'
    body += '<div style="flex:1;display:flex;flex-direction:column;font-size:13pt;margin-top:6pt">' + "".join(f'<div style="flex:1;display:flex;align-items:center;border-bottom:.6pt solid #eee">{q}</div>' for q in ["1. Draw the next square number pattern. How many dots? ______", "2. Write the first 10 square numbers: _______________________________", "3. Draw the next triangle number pattern. How many dots? ______", "4. Write the first 10 triangle numbers: _______________________________", "5. Add two triangle numbers next to each other (like 3 + 6). What do you notice? ______________________"]) + '</div>'
    sheets.append(_ws("Square and triangle numbers", len(sheets) + 1, "Some number patterns make shapes! Look at the dots and continue each pattern.", body))
    ans.append(("Square and triangle numbers", ["25 dots", "1, 4, 9, 16, 25, 36, 49, 64, 81, 100", "15 dots", "1, 3, 6, 10, 15, 21, 28, 36, 45, 55", "they make square numbers (3 + 6 = 9)"]))
    WP = [("Ava saves 5 every week. She has 15 now. How much will she have in 4 more weeks?", "35"), ("A plant is 4 cm tall and grows 3 cm a week. How tall is it after 5 weeks?", "19 cm"), ("A frog jumps 2, 4, 6, 8... How far is its 10th jump?", "20"),
          ("Chairs are set out in rows: 6, 9, 12, 15... How many in the 7th row?", "24"), ("A bacteria colony doubles every hour. It starts with 3. How many after 5 hours?", "96"), ("Tom counts back from 100 in 7s. What is the first number below 50?", "44"),
          ("A pattern goes red, blue, blue, red, blue, blue... What colour is the 20th?", "blue"), ("Matchstick squares in a row use 4, 7, 10, 13 matches. How many for 8 squares?", "25")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Write out the pattern to help you, or find the rule.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    intro = pg("Number Patterns Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 6 to 10: counting on and back, missing numbers, doubling and ×10 patterns, finding the rule, shape patterns, hundred square patterns, square and triangle numbers, and word problems, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Look at the difference between each pair of numbers next to each other.<br>· If the numbers grow faster and faster, try multiplying.<br>· For shape patterns, find the smallest part that repeats.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PATTERNS", "Pattern spotter!", "for finishing all the number pattern sheets")]

PRODUCTS = [("Star-Battle-Puzzles", "#d9480f", "#fff4e6", starbattle), ("Telling-Time-Worksheets", "#1971c2", "#e7f5ff", telltime), ("Area-Perimeter-Worksheets", "#2b8a3e", "#ebfbee", areaperim),
            ("Kids-Cooking-Journal", "#e03131", "#fff5f5", cooking), ("Number-Patterns-Worksheets", "#7048e8", "#f3f0ff", patterns)]
