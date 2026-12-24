# Round 39 printables. exec()'d by build_round.py, so lines/chks are in scope. Reuses all helpers from more_printables32.py.
_s32 = (HERE / "more_printables32.py").read_text(); exec(_s32[:_s32.index("PRODUCTS = [")])
_r.seed(39)

# 1. Binary puzzles (Takuzu)
def _bin_svg(p, sol=False):
    N = p["N"]; S = 40; o = ""
    for r in range(N):
        for c in range(N):
            ch = p["P"][r * N + c]; v = p["S"][r * N + c]; giv = ch != "."
            o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="{"#f1f3f5" if giv else "#fff"}" stroke="#868e96" stroke-width="1"/>'
            if giv or sol: o += f'<text x="{c * S + S / 2}" y="{r * S + S * .72}" font-size="25" text-anchor="middle" font-family="sans-serif" font-weight="{700 if giv else 600}" fill="{"#222" if giv else "var(--c)"}">{v}</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def binary():
    P = _json.load(open(HERE / "binary_round39.json")); lev = {6: "Easy", 8: "Medium", 10: "Hard"}
    ex = {"N": 4, "P": "1.....0.0..1....", "S": "1001011001101010"}
    intro = pg("Binary Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Fill every empty square with a 0 or a 1 so that:<br>1. No more than two of the same number sit next to each other in a row or column (no 000 or 111).<br>2. Every row and every column has the same number of 0s and 1s.<br>3. No two rows are the same, and no two columns are the same.<br>Every puzzle has exactly one solution, checked by computer, and can be solved by logic without guessing.'
                 + '<br><br><b>Tips</b><br>· Look for pairs: next to 00 there must be a 1 on each side.<br>· Look for gaps: in 0_0 the middle must be 1.<br>· Count: once a row has its share of 0s, the rest are 1s.<br>· In the hard puzzles, compare nearly-finished rows with finished ones to use rule 3.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example puzzle</div><div style="width:120pt;height:120pt">{_bin_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:120pt;height:120pt">{_bin_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–8|Easy|6 × 6", "9–20|Medium|8 × 8", f"21–{len(P)}|Hard|10 × 10"], 24)
                 + '<div class="lbl">Progress</div><div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(10,1fr);grid-auto-rows:minmax(0,1fr);gap:4pt">' + "".join(f'<div style="border:.8pt solid #bbb;border-radius:3pt;font-size:8pt;color:#999;padding:2pt">{i + 1}</div>' for i in range(len(P))) + '</div>')
    pages = [intro]; i = 0
    while i < len(P):
        p = P[i]
        if p["N"] < 10:
            pair = P[i:i + 2]
            pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_bin_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>')); i += 2
        else:
            pages.append(pg(f"Puzzle {i + 1}", f"Hard · 10×10 · Time: ______", f'<div style="flex:1;display:flex;align-items:center;justify-content:center;min-height:0"><div style="width:92%;aspect-ratio:1">{_bin_svg(p)}</div></div>')); i += 1
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_bin_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# helpers for worksheets
def _ws(t, n, inst, body): return pg(t, f"Sheet {n}", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Name: ______________________</span><span>Date: ____________</span><span>Score: ______</span></div>' + f'<div style="font-size:12pt;margin-bottom:8pt">{inst}</div>' + body)
def _qgrid(qs, cols=2, fs=16): return f'<div style="flex:1;display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:0 20pt">' + "".join(f'<div style="display:flex;align-items:center;font-size:{fs}pt;border-bottom:.6pt solid #eee"><span class="small" style="width:20pt">{k + 1}.</span>{q}</div>' for k, q in enumerate(qs)) + '</div>'
BX = '<span style="display:inline-block;width:34pt;height:26pt;border:1.3pt solid #999;border-radius:4pt;vertical-align:middle"></span>'
def _pw(whole, a, b):
    """part-whole diagram; None = blank"""
    def circ(cx, cy, r, v, col):
        t = f'<text x="{cx}" y="{cy + r * .36}" font-size="{r * 1.0:.0f}" text-anchor="middle" font-family="sans-serif" font-weight="700">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" stroke="#495057" stroke-width="2"/>{t}'
    o = '<line x1="60" y1="34" x2="30" y2="84" stroke="#495057" stroke-width="2"/><line x1="60" y1="34" x2="90" y2="84" stroke="#495057" stroke-width="2"/>'
    o += circ(60, 30, 24, whole, "var(--s)") + circ(28, 92, 21, a, "#fff") + circ(92, 92, 21, b, "#fff")
    return _sv(o, "0 0 120 118")
def _tenframe(k, tot=10):
    o = ""
    for i in range(tot):
        x, y = (i % 5) * 22 + 2, (i // 5) * 22 + 2 + (tot > 10 and i >= 10) * 6
        o += f'<rect x="{x}" y="{y}" width="22" height="22" fill="#fff" stroke="#495057" stroke-width="1.4"/>'
        if i < k: o += f'<circle cx="{x + 11}" cy="{y + 11}" r="7.5" fill="var(--c)"/>'
    return _sv(o, f"0 0 114 {(tot // 5) * 22 + 4 + (tot > 10) * 6}")

# 2. Number bonds
def bonds():
    rnd = _r.Random(3902); sheets = []; ans = []
    def pwsheet(t, inst, tot, n=12, lo=0):
        items_ = []; a = []
        for k in range(n):
            w = tot if tot else rnd.randint(lo, 20); x = rnd.randint(0, w); mode = rnd.choice(["a", "b", "w"] if k >= n // 2 else ["a", "b"])
            if mode == "a": svg = _pw(w, None, w - x); a.append(str(x))
            elif mode == "b": svg = _pw(w, x, None); a.append(str(w - x))
            else: svg = _pw(None, x, w - x); a.append(str(w))
            if mode == "a": svg = _pw(w, None, w - x); a[-1] = str(x)
            items_.append(_cellbox(svg, "", k + 1))
        sheets.append(_ws(t, len(sheets) + 1, inst, _grid(items_, 4, 3))); ans.append((t, a))
    pwsheet("Bonds to 5", "Write the missing number. The two small circles (parts) add up to the big circle (whole).", 5)
    pwsheet("Bonds to 10", "Write the missing number in each part-whole diagram.", 10)
    # ten frames
    ks = rnd.sample(range(0, 11), 10) + [rnd.randint(1, 9), rnd.randint(1, 9)]
    sheets.append(_ws("Ten frames", len(sheets) + 1, "How many dots? How many more make 10? Fill in the number sentence.", _grid([_cellbox(_tenframe(k), f'<div style="font-size:14pt;text-align:center;margin-top:4pt">{k} + ____ = 10</div>', i + 1) for i, k in enumerate(ks)], 3, 4)))
    ans.append(("Ten frames", [str(10 - k) for k in ks]))
    def eqs(t, inst, gen, n=20, cols=2, fs=17):
        qs, a = zip(*[gen() for _ in range(n)]); sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, cols, fs))); ans.append((t, list(a)))
    def g10():
        x = rnd.randint(0, 10); m = rnd.choice([0, 1, 2])
        return [(f"{x} + {BX} = 10", str(10 - x)), (f"{BX} + {x} = 10", str(10 - x)), (f"10 − {x} = {BX}", str(10 - x))][m]
    eqs("Missing numbers to 10", "Write the missing number in each box.", g10)
    pwsheet("Bonds to 20", "Write the missing number in each part-whole diagram.", 20)
    def g20():
        x = rnd.randint(0, 20); m = rnd.choice([0, 1, 2])
        return [(f"{x} + {BX} = 20", str(20 - x)), (f"{BX} + {x} = 20", str(20 - x)), (f"20 − {x} = {BX}", str(20 - x))][m]
    eqs("Missing numbers to 20", "Write the missing number in each box.", g20)
    def g100t():
        x = rnd.randint(0, 10) * 10; return (f"{x} + {BX} = 100", str(100 - x))
    def g100():
        x = rnd.randint(1, 99); m = rnd.choice([0, 1])
        return [(f"{x} + {BX} = 100", str(100 - x)), (f"100 − {x} = {BX}", str(100 - x))][m]
    eqs("Tens to 100", "Use your bonds to 10 to help: 3 + 7 = 10, so 30 + 70 = 100.", g100t, 16, 2, 17)
    eqs("Bonds to 100", "Write the missing number. Tip: make the next ten first, then count on in tens.", g100, 20, 2, 17)
    # rainbow
    arcs = ""
    for k in range(6):
        r = 120 - k * 18; arcs += f'<path d="M{150 - r},150 A{r},{r} 0 0 1 {150 + r},150" fill="none" stroke="{["#e03131", "#f76707", "#fcc419", "#2f9e44", "#1c7ed6", "#7048e8"][k]}" stroke-width="4"/>'
    nums = "".join(f'<text x="{150 + 130 * math.cos(math.pi - math.pi * i / 10):.1f}" y="{150 - 130 * math.sin(math.pi - math.pi * i / 10) + 5:.1f}" font-size="14" text-anchor="middle" font-family="sans-serif" font-weight="700">{i}</text>' for i in range(11))
    sheets.append(_ws("Rainbow to 10", len(sheets) + 1, "The rainbow joins the pairs that make 10 (0 and 10, 1 and 9 ...). Colour each arch, then write all the pairs.", f'<div style="height:200pt">{_sv(arcs + nums, "0 0 300 160")}</div>' + _qgrid([f"{BX} + {BX} = 10" for _ in range(6)], 2, 17)))
    ans.append(("Rainbow to 10", ["0+10", "1+9", "2+8", "3+7", "4+6", "5+5"]))
    # fact families
    fam = []; a = []
    for k in range(6):
        w = rnd.randint(6, 20); x = rnd.randint(1, w - 1); y_ = w - x
        fam.append(f'<div class="box" style="display:flex;gap:10pt;align-items:center"><div style="width:80pt;height:78pt;flex:none">{_pw(w, x, y_)}</div><div style="flex:1;font-size:13pt;line-height:2.1">____ + ____ = ____<br>____ + ____ = ____<br>____ − ____ = ____<br>____ − ____ = ____</div></div>')
        a.append(f"{x}+{y_}={w}, {y_}+{x}={w}, {w}−{x}={y_}, {w}−{y_}={x}")
    sheets.append(_ws("Fact families", len(sheets) + 1, "Each number bond gives four number sentences. Write them all.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(fam) + '</div>')); ans.append(("Fact families", a))
    intro = pg("Number Bonds Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 4 to 8: part-whole diagrams for bonds to 5, 10 and 20, ten frames, missing-number sentences, tens to 100, bonds to 100, a number bond rainbow and fact families, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Number bonds are pairs of numbers that make a total. Knowing the bonds to 10 by heart makes all adding and taking away easier.<br>· Use real objects first: 10 buttons split into two piles.<br>· Say the bonds out loud: "6 and 4 make 10".<br>· Bonds to 10 help with bonds to 100: 6 + 4 = 10, so 60 + 40 = 100.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 6) + [cert("NUMBER BONDS", "Super star!", "for finishing all the number bonds sheets")]

# 3. Grid copy drawing
PAL = {"R": "#e03131", "Y": "#fcc419", "G": "#2f9e44", "B": "#1c7ed6", "O": "#f76707", "K": "#343a40", "S": "#adb5bd", "N": "#8d5524", "P": "#e64980"}
CNAME = {"R": "red", "Y": "yellow", "G": "green", "B": "blue", "O": "orange", "K": "black", "S": "grey", "N": "brown", "P": "pink"}
PICS = [("Heart", ["........", ".RR..RR.", "RRRRRRRR", "RRRRRRRR", ".RRRRRR.", "..RRRR..", "...RR...", "........"]),
        ("House", ["...RR...", "..RRRR..", ".RRRRRR.", "RRRRRRRR", ".YYYYYY.", ".YBYYBY.", ".YYNNYY.", ".YYNNYY."]),
        ("Smiley", ["..YYYY..", ".YYYYYY.", "YYKYYKYY", "YYYYYYYY", "YKYYYYKY", "YYKKKKYY", ".YYYYYY.", "..YYYY.."]),
        ("Tree", ["...GG...", "..GGGG..", ".GGGGGG.", "..GGGG..", ".GGGGGG.", "GGGGGGGG", "...NN...", "...NN..."]),
        ("Fish", ["..........", "..........", "...OOOO...", ".OOOOOOO.O", "OOKOOOOOOO", "OOOOOOOOOO", ".OOOOOOO.O", "...OOOO...", "..........", "BBBBBBBBBB"]),
        ("Rocket", ["....RR....", "...RSSR...", "...SSSS...", "...SBBS...", "...SBBS...", "...SSSS...", "..RSSSSR..", ".RRSSSSRR.", ".R.OOOO.R.", "....OO...."]),
        ("Mushroom", ["...RRRR...", ".RRR..RRR.", "RR.RRRR.RR", "RRRRRRRRRR", "..SSSSSS..", "...SSSS...", "...SSSS...", "...SSSS...", "..GGGGGG..", "GGGGGGGGGG"]),
        ("Cat", ["O........O", "OO......OO", "OOOOOOOOOO", "OOKOOOOKOO", "OOOOOOOOOO", "OOOOPPOOOO", ".OOOOOOOO.", "..OOOOOO..", "...OOOO...", ".........."]),
        ("Star", [".....YY.....", ".....YY.....", "....YYYY....", "YYYYYYYYYYYY", ".YYYYYYYYYY.", "..YYYYYYYY..", "...YYYYYY...", "...YYYYYY...", "..YYY..YYY..", ".YYY....YYY.", ".YY......YY.", "............"]),
        ("Flower", ["....PPPP....", "...PPPPPP...", "..PPPYYPPP..", "..PPYYYYPP..", "..PPPYYPPP..", "...PPPPPP...", "....PPPP....", ".....GG.....", "..GG.GG.....", "...GGGG.....", ".....GG.GG..", ".....GGGG..."]),
        ("Boat", ["......R.....", "......RR....", "......RRR...", "......RRRR..", "......RRRRR.", "......S.....", "NNNNNNNNNNNN", ".NNNNNNNNNN.", "..NNNNNNNN..", "BBBBBBBBBBBB", ".BB..BB..BB.", "BBBBBBBBBBBB"]),
        ("Robot", [".....RR.....", ".....SS.....", "..SSSSSSSS..", "..SBBSSBBS..", "..SBBSSBBS..", "..SSSSSSSS..", "..SSRRRRSS..", "SSSSSSSSSSSS", "S.SSYYYYSS.S", "S.SSSSSSSS.S", "..SSSSSSSS..", "...SS..SS..."])]
for _n, _g in PICS: assert all(len(r) == len(_g) for r in _g), _n
def _pix(g, blank=False, S=20):
    n = len(g); o = ""; lab = 14
    for c in range(n): o += f'<text x="{lab + c * S + S / 2}" y="11" font-size="9" text-anchor="middle" font-family="sans-serif" fill="#868e96">{chr(65 + c)}</text>'
    for r in range(n):
        o += f'<text x="7" y="{lab + r * S + S * .66}" font-size="9" text-anchor="middle" font-family="sans-serif" fill="#868e96">{r + 1}</text>'
        for c in range(n):
            ch = g[r][c]; fill = "#fff" if blank or ch == "." else PAL[ch]
            o += f'<rect x="{lab + c * S}" y="{lab + r * S}" width="{S}" height="{S}" fill="{fill}" stroke="#868e96" stroke-width=".8"/>'
    o += f'<rect x="{lab}" y="{lab}" width="{n * S}" height="{n * S}" fill="none" stroke="#343a40" stroke-width="1.6"/>'
    return _sv(o, f"0 0 {lab + n * S + 2} {lab + n * S + 2}")
def gridcopy():
    pages = []
    lv = lambda n: {8: "Easy · 8×8", 10: "Medium · 10×10", 12: "Tricky · 12×12"}[n]
    for k, (nm, g) in enumerate(PICS):
        cols = sorted({ch for r in g for ch in r if ch != "."}, key="RYGBOKSNP".index)
        key = " ".join(f'<span style="display:inline-flex;align-items:center;gap:3pt;margin-right:8pt"><span style="width:12pt;height:12pt;background:{PAL[c]};border:.6pt solid #666;display:inline-block"></span>{CNAME[c]}</span>' for c in cols)
        pages.append(pg(f"{k + 1}. {nm}", lv(len(g)), f'<div class="small" style="margin-bottom:4pt">Name: ______________________ &nbsp; Date: ____________</div><div style="font-size:11.5pt;margin-bottom:4pt">Copy the picture square by square into the empty grid, then colour it in. Use the letters and numbers to find each square. Colours: {key}</div>'
                        + f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:8pt;align-items:center"><div style="flex:1;min-height:0;aspect-ratio:1">{_pix(g)}</div><div style="flex:1;min-height:0;aspect-ratio:1">{_pix(g, True)}</div></div>'))
    blank = ["." * 12] * 12
    for t in ("Design your own", "Design your own"):
        pages.append(pg(t, "12×12", '<div style="font-size:11.5pt;margin-bottom:4pt">Draw your own pixel picture in the top grid, then ask a friend to copy it into the bottom grid.</div>' + f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:8pt;align-items:center"><div style="flex:1;min-height:0;aspect-ratio:1">{_pix(blank, True)}</div><div style="flex:1;min-height:0;aspect-ratio:1">{_pix(blank, True)}</div></div>'))
    intro = pg("Grid Copy Drawing", f"{len(PICS)} pixel pictures to copy", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(PICS)) + ' pixel pictures to copy and colour, from easy 8×8 grids to tricky 12×12 ones: heart, house, smiley, tree, fish, rocket, mushroom, cat, star, flower, boat and robot. Each sheet has the picture on top and an empty grid underneath, with letters and numbers along the edges. Two design-your-own pages and a certificate are included.'
                 + '<br><br><b>Why it helps</b><br>Copying a picture square by square builds concentration, visual memory, counting and early coordinate skills, and it\'s calm, screen-free fun.<br><br><b>Tips</b><br>· Start in the top-left corner and work along each row.<br>· Use the letters and numbers to check where you are: B3 means column B, row 3.<br>· Draw lightly in pencil first, then colour with felt tips or crayons.<br>· Ages about 5 to 10.</div>'
                 + '<div class="lbl">Pictures I have finished</div>' + ltbl(["Picture", "Level", "Done", "Stars"], ["30%", "30%", "14%", ""], [f"{nm}|{lv(len(g)).split(' · ')[0]}" for nm, g in PICS], 22, True))
    return [intro] + pages + [cert("PIXEL ARTIST", "Brilliant!", "for copying all the grid pictures")]

# 4. Skip counting
def skipcount():
    rnd = _r.Random(3904); sheets = []; ans = []
    def seqrow(vals, blanks):
        return '<div style="display:flex;gap:5pt;align-items:center;flex:1">' + "".join(f'<div style="flex:1;height:32pt;border:1.3pt solid {"#999" if i in blanks else "var(--c)"};border-radius:6pt;display:flex;align-items:center;justify-content:center;font-size:15pt;font-weight:700;background:{"#fff" if i in blanks else "var(--s)"}">{"" if i in blanks else v}</div>' for i, v in enumerate(vals)) + '</div>'
    def countsheet(step, t, n=9, ln=8, up=True, start_max=None):
        rows = []; a = []
        for k in range(n):
            st_ = step * rnd.randint(0, (start_max or 6)) if up else step * rnd.randint(ln, ln + 8)
            vals = [st_ + step * i if up else st_ - step * i for i in range(ln)]
            bl = set(rnd.sample(range(1, ln), 3 if k < 4 else 4))
            rows.append(f'<div style="display:flex;align-items:center;gap:6pt;flex:1"><span class="small" style="width:14pt">{k + 1}.</span>{seqrow(vals, bl)}</div>'); a.append(", ".join(str(vals[i]) for i in sorted(bl)))
        sheets.append(_ws(t, len(sheets) + 1, f"Count {'on' if up else 'back'} in {step}s. Fill in the missing numbers.", '<div style="flex:1;display:flex;flex-direction:column;gap:4pt">' + "".join(rows) + '</div>')); ans.append((t, a))
    countsheet(2, "Count in 2s"); countsheet(5, "Count in 5s"); countsheet(10, "Count in 10s"); countsheet(3, "Count in 3s"); countsheet(4, "Count in 4s")
    countsheet(rnd.choice([2, 5, 10]), "Count back", up=False)
    # number line jumps
    items_ = []; a = []
    for k in range(5):
        step = [2, 3, 4, 5, 10][k]; jumps = rnd.randint(4, 6); top = step * jumps
        o = f'<line x1="10" y1="60" x2="290" y2="60" stroke="#333" stroke-width="1.5"/>'
        for v in range(top + 1):
            x = 10 + 280 * v / top; big = v % step == 0
            o += f'<line x1="{x:.1f}" y1="{55 if big else 57}" x2="{x:.1f}" y2="{65 if big else 63}" stroke="#333" stroke-width="{1.2 if big else .6}"/>'
            if v == 0: o += f'<text x="{x:.1f}" y="80" font-size="10" text-anchor="middle" font-family="sans-serif">0</text>'
        for j in range(jumps):
            x1 = 10 + 280 * j * step / top; x2 = 10 + 280 * (j + 1) * step / top
            o += f'<path d="M{x1:.1f},55 Q{(x1 + x2) / 2:.1f},{25} {x2:.1f},55" fill="none" stroke="var(--c)" stroke-width="1.6"/>'
        o += f'<text x="150" y="16" font-size="11" text-anchor="middle" font-family="sans-serif">Jumps of {step}. Write the number under each jump.</text>'
        items_.append(f'<div class="box" style="flex:1;min-height:0;display:flex;align-items:center;gap:6pt"><span class="small">{k + 1}.</span><div style="flex:1;height:100%">{_sv(o, "0 0 300 90")}</div><span style="font-size:12pt;white-space:nowrap">{jumps} jumps = ____</span></div>')
        a.append(", ".join(str(step * (j + 1)) for j in range(jumps)) + f"; {jumps} jumps = {top}")
    sheets.append(_ws("Number line jumps", len(sheets) + 1, "Write the number where each jump lands, then how far you got altogether.", '<div style="flex:1;display:flex;flex-direction:column;gap:5pt;min-height:0">' + "".join(items_) + '</div>')); ans.append(("Number line jumps", a))
    # hundred square
    step = 3
    hs = '<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(10,1fr);grid-template-rows:repeat(10,1fr);gap:2pt">' + "".join(f'<div style="border:.9pt solid #adb5bd;border-radius:2pt;display:flex;align-items:center;justify-content:center;font-size:13pt">{n}</div>' for n in range(1, 101)) + '</div>'
    sheets.append(_ws("Hundred square pattern", len(sheets) + 1, "Count in 3s from 3 and colour every number you land on. What pattern do you see? (Try 2s, 5s and 9s on spare copies.)", hs + lab("The pattern I can see", 1)))
    ans.append(("Hundred square pattern", [", ".join(str(n) for n in range(3, 101, 3)), "they make diagonal stripes"]))
    # what's the rule
    qs = []; a = []
    for k in range(10):
        kind = rnd.choice(["+", "+", "-", "x2"]) if k > 3 else "+"
        if kind == "+": s_ = rnd.randint(1, 30); d = rnd.choice([2, 3, 4, 5, 6, 10, 11, 20, 25]); vals = [s_ + d * i for i in range(6)]; rule = f"add {d}"
        elif kind == "-": d = rnd.choice([2, 3, 5, 10, 4]); s_ = d * 6 + rnd.randint(0, 40); vals = [s_ - d * i for i in range(6)]; rule = f"take away {d}"
        else: s_ = rnd.choice([1, 2, 3, 5]); vals = [s_ * 2 ** i for i in range(6)]; rule = "double"
        bl = rnd.sample(range(2, 6), 2); qs.append(", ".join("____" if i in bl else str(v) for i, v in enumerate(vals)) + " &nbsp; Rule: __________")
        a.append(f"{', '.join(str(vals[i]) for i in sorted(bl))} ({rule})")
    sheets.append(_ws("What's the rule?", len(sheets) + 1, "Find the rule for each number pattern, then fill in the missing numbers.", _qgrid(qs, 1, 15))); ans.append(("What's the rule?", a))
    # odd and even
    nums = rnd.sample(range(1, 100), 20)
    sheets.append(_ws("Odd and even", len(sheets) + 1, "Even numbers end in 0, 2, 4, 6 or 8 (you can count them in 2s). Odd numbers end in 1, 3, 5, 7 or 9. Write each number in the right box.", '<div class="box" style="flex:none;font-size:17pt;letter-spacing:.05em;text-align:center;line-height:1.8">' + " &nbsp; ".join(map(str, nums)) + '</div>'
                     + '<div class="cols" style="flex:1;margin-top:8pt"><div class="box" style="display:flex;flex-direction:column"><b style="color:var(--c);font-size:14pt">Even</b></div><div class="box" style="display:flex;flex-direction:column"><b style="color:#f08c00;font-size:14pt">Odd</b></div></div>'))
    ans.append(("Odd and even", ["even: " + ", ".join(str(n) for n in sorted(nums) if n % 2 == 0), "odd: " + ", ".join(str(n) for n in sorted(nums) if n % 2)]))
    intro = pg("Skip Counting Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 5 to 8: counting in 2s, 5s, 10s, 3s and 4s, counting back, number line jumps, a hundred square pattern, finding the rule in number patterns, and odd and even numbers, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Skip counting is the first step to times tables: counting in 5s is the 5 times table.<br>· Say the numbers out loud with a clap or a jump for each one.<br>· On the hundred square, try colouring 2s, 5s and 10s in different colours on spare copies and look for the patterns.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("SKIP COUNTING", "Fantastic!", "for finishing all the skip counting sheets")]

# 5. Bullet journal starter pack
DOT = 'background-image:radial-gradient(circle,#9aa0a6 .55pt,transparent .75pt);background-size:5mm 5mm;background-position:center'
def _dots(extra=""): return f'<div style="flex:1;min-height:0;border:.6pt solid #e9ecef;border-radius:4pt;{DOT};{extra}"></div>'
def bujo():
    P = []
    P.append(pg("Bullet Journal Starter Pack", "How it works", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>The idea</b><br>A bullet journal is a notebook you build yourself. Quick symbols ("bullets") turn to-dos, events and notes into one tidy list, and you add only the pages you actually use. This pack gives you the core pages ready to print, plus dot grid pages for everything else.'
              + '<br><br><b>Getting started</b><br>1. Number your pages and fill in the Index as you go.<br>2. Fill in the Future Log with birthdays, holidays and deadlines for the next 12 months.<br>3. At the start of each month, set up a Monthly Log: dates down the side, tasks on the right.<br>4. Each day (or week), write a Daily Log or a Weekly page using the bullets below.<br>5. At the end of the month, migrate: move unfinished tasks forward (>) or cross them out if they no longer matter.</div>'
              + '<div class="lbl">The key</div><div class="cols" style="flex:none">' + "".join(f'<div class="box" style="font-size:11pt;line-height:1.9">{x}</div>' for x in ['<b>•</b> &nbsp;Task<br><b>×</b> &nbsp;Task done<br><b>&gt;</b> &nbsp;Migrated (moved forward)<br><b>&lt;</b> &nbsp;Scheduled for a set date', '<b>○</b> &nbsp;Event<br><b>–</b> &nbsp;Note<br><b>✱</b> &nbsp;Priority<br><b>!</b> &nbsp;Idea or inspiration']) + '</div>'
              + '<div class="lbl">My own symbols</div>' + ltbl(["Symbol", "Means"], ["18%", ""], [""] * 5, 22, True)))
    for half in (0, 1):
        P.append(pg("Index", f"Page {half + 1} of 2", ltbl(["Topic / collection", "Pages"], ["", "20%"], [""] * 26, 22, True)))
    MN = ["Month 1", "Month 2", "Month 3", "Month 4", "Month 5", "Month 6"]
    for half in (0, 1):
        P.append(pg("Future log", f"Months {half * 6 + 1}–{half * 6 + 6}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b>Month: __________</b>{lines(12)}</div>' for _ in range(6)) + '</div>'))
    P.append(pg("Monthly log", "Month: ______________", '<div class="cols" style="flex:1;min-height:0"><div style="flex:0 0 40%;display:flex;flex-direction:column">' + '<table style="flex:1">' + "".join(f"<tr><td style='width:16%;font-size:8pt;text-align:center'>{d}</td><td style='width:14%'></td><td></td></tr>" for d in range(1, 32)) + '</table></div><div style="display:flex;flex-direction:column"><div class="lbl" style="margin-top:0">Tasks this month</div>' + _dots() + '<div class="lbl">Goals</div>' + lines(4) + '</div></div>'))
    P.append(pg("Monthly habits", "Month: ______________", '<table style="table-layout:fixed;flex:1"><tr><th style="width:22%">Habit</th>' + "".join(f"<th style='font-size:6.5pt;padding:0'>{d}</th>" for d in range(1, 32)) + '</tr>' + "".join("<tr><td></td>" + "<td></td>" * 31 + "</tr>" for _ in range(16)) + '</table>'))
    P.append(pg("Weekly spread", "Week of: ______________", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:7pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b>{d}</b>{_dots("border:none")}</div>' for d in WD + ["Notes & priorities"]) + '</div>'))
    P.append(pg("Daily log", "Date: ______________", '<div class="cols" style="flex:none"><div class="box"><b>Top 3</b>' + lines(3) + '</div><div class="box"><b>Today I\'m grateful for</b>' + lines(3) + '</div></div><div class="lbl">Rapid log</div>' + _dots()))
    # year in pixels
    MS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    P.append(pg("Year in pixels", "Colour one square a day", '<div class="cols" style="flex:none;font-size:9pt">' + "".join(f'<span style="display:flex;align-items:center;gap:4pt"><span style="width:12pt;height:12pt;border:.8pt solid #999;border-radius:2pt"></span>______</span>' for _ in range(5)) + '</div>'
              + '<table style="table-layout:fixed;flex:1;margin-top:6pt"><tr><th style="width:7%"></th>' + "".join(f"<th>{m}</th>" for m in MS) + '</tr>' + "".join(f"<tr><td style='font-size:7pt;text-align:center'>{d}</td>" + "<td></td>" * 12 + "</tr>" for d in range(1, 32)) + '</table>'))
    for t, n in [("Books to read", 24), ("Goals for the year", 0), ("Brain dump", 0)]:
        if n: P.append(pg(t, "Collection", ltbl(["Title", "Author", "Started", "Finished", "Rating"], ["34%", "26%", "12%", "12%", ""], [""] * n, 22, True)))
        elif t.startswith("Goals"): P.append(pg(t, "Collection", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b>{x}</b>{lines(9)}</div>' for x in ["Health", "Work & money", "Home", "People", "Learning", "Fun & adventure"]) + '</div>'))
        else: P.append(pg(t, "Get it all out of your head", _dots()))
    P.append(pg("Monthly reflection", "Month: ______________", "".join(box(x, lines(n), flex=0) for x, n in [("Highlights", 4), ("What didn't go to plan", 3), ("What I learned", 3), ("Move forward to next month", 4)]) + fbox("Next month I want to")))
    for k in range(6): P.append(pg("Dot grid", f"Page ____", _dots()))
    return P

PRODUCTS = [("Binary-Puzzles", "#364fc7", "#edf2ff", binary), ("Number-Bonds-Worksheets", "#e8590c", "#fff4e6", bonds), ("Grid-Copy-Drawing", "#0c8599", "#e3fafc", gridcopy),
            ("Skip-Counting-Worksheets", "#2b8a3e", "#ebfbee", skipcount), ("Bullet-Journal-Starter-Pack", "#495057", "#f1f3f5", bujo)]
