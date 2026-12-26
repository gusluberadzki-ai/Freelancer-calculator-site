# Round 41 printables. exec()'d by build_round.py. Reuses all helpers from more_printables34.py (which pulls in 33, 32...).
_s34 = (HERE / "more_printables34.py").read_text(); exec(_s34[:_s34.rindex("PRODUCTS = [")])
_r.seed(41)
from decimal import Decimal as _D
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("hitori_gen", HERE / "hitori_gen.py"); _hg = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_hg)

# 1. Hitori puzzles
def _hit_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""
    for r in range(N):
        for c in range(N):
            shd = sol and p["S"][r][c]
            o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="{"#343a40" if shd else "#fff"}" stroke="#495057" stroke-width="1.2"/>'
            o += f'<text x="{c * S + S / 2}" y="{r * S + S * .7}" font-size="26" text-anchor="middle" font-family="sans-serif" font-weight="600" fill="{"#868e96" if shd else "#222"}">{p["G"][r][c]}</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def hitori():
    P = _json.load(open(HERE / "hitori_round41.json")); lev = {6: "Easy", 7: "Medium", 8: "Hard"}
    ex = _hg.make(5, _r.Random(7))
    intro = pg("Hitori Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Shade some of the squares so that:<br>1. No number appears more than once in any row or column among the white squares.<br>2. Shaded squares never touch each other side by side (touching at a corner is fine).<br>3. All the white squares stay joined together in one group, so you could walk from any white square to any other without crossing a shaded one.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· When you shade a square, circle the squares next to it: they must stay white.<br>· If a number appears three times in a row as A B A, the middle one is safe; shade the outside ones only if needed.<br>· A white square can never be cut off, so check the corners and edges.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example</div><div style="width:130pt;height:130pt">{_hit_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_hit_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|6 × 6", "11–20|Medium|7 × 7", "21–30|Hard|8 × 8"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_hit_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_hit_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Rounding
def _rhu(n, to): return (n + to // 2) // to * to
def _nline(lo, hi, mark):
    o = f'<line x1="10" y1="30" x2="230" y2="30" stroke="#333" stroke-width="1.6"/>'
    for k in range(11):
        x = 10 + k * 22; big = k in (0, 5, 10); o += f'<line x1="{x}" y1="{22 if big else 25}" x2="{x}" y2="{38 if big else 35}" stroke="#333" stroke-width="{1.6 if big else 1}"/>'
        if k in (0, 10): o += f'<text x="{x}" y="52" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700">{lo if k == 0 else hi}</text>'
    xm = 10 + (mark - lo) * 220 / (hi - lo); o += f'<path d="M{xm:.1f},20 l-5,-9 h10 z" fill="var(--c)"/><text x="{xm:.1f}" y="9" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="var(--c)">{mark}</text>'
    return _sv(o, "0 -4 240 60")
def rounding():
    rnd = _r.Random(4101); sheets = []; ans = []
    def eqs(t, inst, gen, n=18, cols=2, fs=15):
        seen = set(); qs = []; a = []
        while len(qs) < n:
            q, x = gen()
            if q in seen: continue
            seen.add(q); qs.append(q); a.append(x)
        sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, cols, fs))); ans.append((t, a))
    ns = []
    while len(ns) < 12:
        lo = rnd.randint(1, 18) * 10; m = lo + rnd.randint(1, 9)
        if m not in ns: ns.append(m)
    sheets.append(_ws("Number lines", 1, "Which ten is each number closer to? Write the number rounded to the nearest 10. If it is exactly halfway (5), round up.", _grid([_cellbox(_nline(m // 10 * 10, m // 10 * 10 + 10, m), f'<div style="font-size:13pt;text-align:center;margin-top:2pt">{m} rounds to ______</div>', i + 1) for i, m in enumerate(ns)], 2, 6)))
    ans.append(("Number lines", [str(_rhu(m, 10)) for m in ns]))
    def g(lo, hi, to):
        def f():
            n = rnd.randint(lo, hi); return (f"{n:,} &nbsp;→&nbsp; {BX}", f"{_rhu(n, to):,}")
        return f
    eqs("Nearest 10", "Round each number to the nearest 10. Look at the ones digit: 5 or more rounds up, 4 or less rounds down.", g(11, 999, 10))
    eqs("Nearest 100", "Round each number to the nearest 100. Look at the tens digit.", g(101, 9999, 100))
    eqs("Nearest 1,000", "Round each number to the nearest 1,000. Look at the hundreds digit.", g(1001, 99999, 1000))
    def gd():
        h = rnd.randint(11, 999); 
        if h % 10 == 0: h += 3
        return (f"{h / 10:.1f} &nbsp;→&nbsp; {BX}", str(_rhu(h, 10) // 10))
    eqs("Decimals to whole numbers", "Round each decimal to the nearest whole number. Look at the tenths digit.", gd)
    def gd2():
        h = rnd.randint(101, 9999)
        if h % 10 == 0: h += 7
        return (f"{h / 100:.2f} &nbsp;→&nbsp; {BX}", f"{_rhu(h, 10) / 100:.1f}")
    eqs("One decimal place", "Round each number to one decimal place (the nearest tenth). Look at the hundredths digit.", gd2)
    def ge():
        a, b = rnd.randint(11, 98), rnd.randint(11, 98); op = rnd.choice(["+", "−"])
        if op == "−" and a < b: a, b = b, a
        ra, rb = _rhu(a, 10), _rhu(b, 10); e = ra + rb if op == "+" else ra - rb
        return (f"{a} {op} {b} ≈ ____ {op} ____ = ______", f"{ra} {op} {rb} = {e} (exact {a + b if op == '+' else a - b})")
    eqs("Estimate first", "Round both numbers to the nearest 10, then work out the estimate. Then check with the exact answer if you like.", ge, 14, 1, 15)
    rows = []; a = []
    for k in range(6):
        tgt = rnd.choice([30, 50, 70, 80, 120, 200, 400, 600]); to = 10 if tgt < 200 or tgt % 100 else 100
        if tgt >= 200: to = 100
        cand = sorted(rnd.sample([x for x in range(tgt - to, tgt + to + 1) if x > 0], 8)); ok = [x for x in cand if _rhu(x, to) == tgt]
        if not ok: cand[3] = tgt - to // 2 + 1 if tgt - to // 2 + 1 not in cand else tgt; cand.sort(); ok = [x for x in cand if _rhu(x, to) == tgt]
        rows.append(f'<div class="box" style="flex:1;display:flex;flex-direction:column;justify-content:center"><div style="font-size:12.5pt;margin-bottom:6pt"><b>{k + 1}.</b> Circle the numbers that round to <b>{tgt}</b> (nearest {to}).</div><div style="display:flex;justify-content:space-around;font-size:16pt">' + "".join(f"<span>{x}</span>" for x in cand) + '</div></div>')
        a.append(", ".join(map(str, ok)))
    sheets.append(_ws("Which ones round?", len(sheets) + 1, "Read each target carefully: is it the nearest 10 or the nearest 100?", '<div style="flex:1;display:flex;flex-direction:column;gap:6pt">' + "".join(rows) + '</div>')); ans.append(("Which ones round?", a))
    WP = [("A school has 487 pupils. About how many is that, to the nearest 100?", "500"), ("A football match had 23,642 fans. Round this to the nearest 1,000.", "24,000"), ("A book costs 7.49. Round it to the nearest whole number.", "7"),
          ("Mia ran 3.86 km. Round this to one decimal place.", "3.9 km"), ("A shop sold 154 ice creams on Saturday and 238 on Sunday. Estimate the total by rounding to the nearest 10.", "150 + 240 = 390"), ("A tower is 328 m tall. Round to the nearest 10 m.", "330 m"),
          ("A bag weighs 2.45 kg. Round to the nearest whole kilogram.", "2 kg"), ("A town has 9,550 people. Round to the nearest 1,000.", "10,000")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Read each question carefully. Which place are you rounding to?", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    def gm():
        k = rnd.choice([10, 100, 1000, 1, 0.1])
        if k == 1: h = rnd.randint(11, 999); h += 3 if h % 10 == 0 else 0; return (f"{h / 10:.1f} to the nearest whole = {BX}", str(_rhu(h, 10) // 10))
        if k == 0.1: h = rnd.randint(101, 999); h += 7 if h % 10 == 0 else 0; return (f"{h / 100:.2f} to 1 decimal place = {BX}", f"{_rhu(h, 10) / 100:.1f}")
        n = rnd.randint(k + 1, k * 100 - 1); return (f"{n:,} to the nearest {k:,} = {BX}", f"{_rhu(n, k):,}")
    eqs("Mixed review", "All kinds of rounding mixed together. Read each one carefully.", gm, 16, 1, 15)
    intro = pg("Rounding Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 7 to 11: rounding on number lines, to the nearest 10, 100 and 1,000, decimals to whole numbers and to one decimal place, estimating sums and differences, which numbers round to a target, word problems and a mixed review, plus answer keys and a certificate.'
                 + '<br><br><b>The rule</b><br>· Find the digit to the right of the place you are rounding to.<br>· 5, 6, 7, 8 or 9: round up. 0, 1, 2, 3 or 4: round down.<br>· Halfway (like 35 to the nearest 10) rounds up, to 40.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("ROUNDING", "Well rounded!", "for finishing all the rounding sheets")]

# 3. Decimals
def _df(d): s = format(d.normalize(), "f"); return s if "." in s or True else s
def _strip(k):
    o = "".join(f'<rect x="{i * 20}" y="0" width="20" height="30" fill="#fff" stroke="#adb5bd" stroke-width=".8"/>' for i in range(10)) + '<rect x="0" y="0" width="200" height="30" fill="none" stroke="#333" stroke-width="1.4"/>'
    return _sv(o, "-1 -1 202 32")
def _dline(lo, step, mark_i):
    o = f'<line x1="10" y1="30" x2="230" y2="30" stroke="#333" stroke-width="1.6"/>'
    for k in range(11):
        x = 10 + k * 22; big = k in (0, 10); o += f'<line x1="{x}" y1="{22 if big else 25}" x2="{x}" y2="{38 if big else 35}" stroke="#333" stroke-width="{1.6 if big else 1}"/>'
        if big: o += f'<text x="{x}" y="52" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700">{_df(lo + step * k)}</text>'
    xm = 10 + mark_i * 22; o += f'<path d="M{xm},20 l-5,-9 h10 z" fill="var(--c)"/>'
    return _sv(o, "0 -4 240 60")
def decimals():
    rnd = _r.Random(4102); sheets = []; ans = []
    def eqs(t, inst, gen, n=18, cols=2, fs=15):
        seen = set(); qs = []; a = []
        while len(qs) < n:
            q, x = gen()
            if q in seen: continue
            seen.add(q); qs.append(q); a.append(x)
        sheets.append(_ws(t, len(sheets) + 1, inst, _qgrid(qs, cols, fs))); ans.append((t, a))
    ts = rnd.sample(range(1, 10), 6)
    hs = rnd.sample([7, 15, 23, 38, 46, 50, 62, 75, 81, 94], 4)
    cells = [_cellbox(_strip(k), f'<div style="font-size:14pt;text-align:center;font-weight:700;margin-top:4pt">{_df(_D(k) / 10)}</div>') for k in ts] + [_cellbox(_hgrid(), f'<div style="font-size:14pt;text-align:center;font-weight:700">{_df(_D(h) / 100)}</div>') for h in hs[:2]]
    sheets.append(_ws("Shade tenths and hundredths", 1, "Each strip has 10 equal parts (tenths). Each square grid has 100 parts (hundredths). Shade the amount shown.", _grid(cells[:6], 2, 3) + '<div style="height:6pt"></div>' + _grid(cells[6:], 2, 1)))
    ans.append(("Shade tenths and hundredths", [f"{k} tenths shaded" for k in ts] + [f"{h} hundredths shaded" for h in hs[:2]]))
    PV = ["ones", "tenths", "hundredths"]
    def gpv():
        while True:
            n = rnd.randint(101, 9999); s = f"{n / 100:.2f}"; digs = [s[-4], s[-2], s[-1]]; k = rnd.randint(0, 2)
            if digs[k] != "0" and len(set(digs)) == 3: break
        d = int(digs[k]); val = [str(d), _df(_D(d) / 10), _df(_D(d) / 100)][k]
        return (f"In <b>{s}</b>, the {d} is worth ________", f"{val} ({d} {PV[k] if d != 1 else PV[k][:-1]})")
    eqs("Place value", "Write what the digit is worth. Example: in 4.73 the 7 is worth 0.7 (7 tenths).", gpv, 16)
    lines_ = []; a = []
    for k in range(10):
        if k < 6: lo, st = _D(rnd.randint(0, 5)), _D("0.1")
        else: lo, st = _D(rnd.randint(0, 9)) / 10, _D("0.01")
        mi = rnd.randint(1, 9); lines_.append(_cellbox(_dline(lo, st, mi), '<div style="font-size:13pt;text-align:center">The arrow points to ________</div>', k + 1)); a.append(_df(lo + st * mi))
    sheets.append(_ws("Decimal number lines", len(sheets) + 1, "Each line is split into 10 equal steps. Count the steps from the start to find the number at the arrow.", _grid(lines_, 2, 5))); ans.append(("Decimal number lines", a))
    def gc():
        while True:
            a1 = _D(rnd.randint(1, 999)) / rnd.choice([10, 100]); a2 = _D(rnd.randint(1, 999)) / rnd.choice([10, 100])
            if a1 != a2 and abs(a1 - a2) < 3: break
        return (f'{_df(a1)} &nbsp;<span style="display:inline-block;width:22pt;height:22pt;border:1.4pt solid #999;border-radius:50%;vertical-align:middle"></span>&nbsp; {_df(a2)}', f"{_df(a1)} {'>' if a1 > a2 else '<'} {_df(a2)}")
    eqs("Compare decimals", "Write &lt; or &gt; in each circle. Line up the decimal points and compare digit by digit: 0.5 is bigger than 0.45.", gc, 18)
    rows = []; a = []
    for k in range(8):
        base = rnd.randint(0, 6); vs = set()
        while len(vs) < 5: vs.add(_D(base) + _D(rnd.randint(1, 99)) / rnd.choice([10, 100, 100]))
        vs = list(vs); rnd.shuffle(vs)
        rows.append(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:.6pt solid #eee"><div style="font-size:14pt"><span class="small" style="display:inline-block;width:20pt">{k + 1}.</span>' + " &nbsp;&nbsp; ".join(_df(v) for v in vs) + '</div><div style="text-align:right;color:#999;margin-top:4pt">smallest ________ ________ ________ ________ ________ largest</div></div>')
        a.append(", ".join(_df(v) for v in sorted(vs)))
    sheets.append(_ws("Order decimals", len(sheets) + 1, "Write each set in order from smallest to largest.", '<div style="flex:1;display:flex;flex-direction:column">' + "".join(rows) + '</div>')); ans.append(("Order decimals", a))
    def gadd():
        dp = rnd.choice([1, 1, 2]); q = 10 ** dp; x, y = _D(rnd.randint(11, 999)) / q, _D(rnd.randint(11, 999)) / q
        return (f"{_df(x)} + {_df(y)} = ________", _df(x + y))
    eqs("Adding decimals", "Line up the decimal points. Add zeros as place holders if it helps: 2.5 + 1.25 = 2.50 + 1.25.", gadd, 16)
    def gsub():
        dp = rnd.choice([1, 1, 2]); q = 10 ** dp; x, y = _D(rnd.randint(11, 999)) / q, _D(rnd.randint(11, 999)) / q
        if x < y: x, y = y, x
        if x == y: x += 1
        return (f"{_df(x)} − {_df(y)} = ________", _df(x - y))
    eqs("Subtracting decimals", "Line up the decimal points. 5 − 1.3 is the same as 5.0 − 1.3.", gsub, 16)
    def gmd():
        x = _D(rnd.randint(1, 999)) / rnd.choice([10, 100]); k = rnd.choice([10, 100]); m = rnd.choice(["×", "÷"])
        return (f"{_df(x)} {m} {k} = ________", _df(x * k if m == "×" else x / k))
    eqs("× and ÷ by 10 and 100", "× 10 moves every digit one place to the left; ÷ 10 moves them one place to the right. For 100, move two places.", gmd, 18)
    WP = [("A ribbon is 2.4 m long. Jo cuts off 0.75 m. How much is left?", "1.65 m"), ("A melon weighs 1.35 kg and an apple weighs 0.2 kg. What do they weigh together?", "1.55 kg"), ("Sam ran 100 m in 15.8 seconds. Ali was 0.9 seconds faster. What was Ali's time?", "14.9 seconds"),
          ("A jug holds 1.5 litres. How much do 10 jugs hold?", "15 litres"), ("Which is longer: 0.6 m or 0.58 m? By how much?", "0.6 m, by 0.02 m"), ("A plant grew 0.4 cm, 0.35 cm and 0.6 cm in three weeks. How much in total?", "1.35 cm"),
          ("A pack of 10 pencils weighs 72 g. What does one pencil weigh?", "7.2 g"), ("Put these times in order, fastest first: 12.5 s, 12.05 s, 12.45 s.", "12.05 s, 12.45 s, 12.5 s")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working for each one.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Word problems", [a_ for _, a_ in WP]))
    intro = pg("Decimals Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 8 to 11: shading tenths and hundredths, place value, decimal number lines, comparing and ordering decimals, adding and subtracting, multiplying and dividing by 10 and 100, and word problems, plus answer keys and a certificate.'
                 + '<br><br><b>Key facts</b><br>· 0.1 = one tenth = 1/10 &nbsp; · 0.01 = one hundredth = 1/100<br>· In 3.47: 3 ones, 4 tenths, 7 hundredths.<br>· Always line up the decimal points when you add, subtract or compare.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("DECIMALS", "Point perfect!", "for finishing all the decimals sheets")]

# 4. Angles
def _P(cx, cy, r, a): return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))
def _ang(deg, rot=0, R=62, lab=None, arc=True, cx=70, cy=70, vb="0 0 140 140"):
    x0, y0 = _P(cx, cy, R, rot); x1, y1 = _P(cx, cy, R, rot + deg)
    o = f'<line x1="{cx}" y1="{cy}" x2="{x0:.1f}" y2="{y0:.1f}" stroke="#222" stroke-width="2" stroke-linecap="round"/><line x1="{cx}" y1="{cy}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#222" stroke-width="2" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="2.2" fill="#222"/>'
    if arc:
        if deg == 90:
            a, b = _P(cx, cy, 11, rot), _P(cx, cy, 11, rot + 90); c_ = (a[0] + b[0] - cx, a[1] + b[1] - cy)
            o += f'<path d="M{a[0]:.1f},{a[1]:.1f} L{c_[0]:.1f},{c_[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" fill="none" stroke="var(--c)" stroke-width="1.6"/>'
        else:
            r = 14 if deg < 200 else 12; a, b = _P(cx, cy, r, rot), _P(cx, cy, r, rot + deg)
            o += f'<path d="M{a[0]:.1f},{a[1]:.1f} A{r},{r} 0 {1 if deg > 180 else 0} 0 {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="var(--c)" stroke-width="1.6"/>'
    if lab:
        m = _P(cx, cy, 30, rot + deg / 2); o += f'<text x="{m[0]:.1f}" y="{m[1] + 4:.1f}" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="var(--c)">{lab}</text>'
    return _sv(o, vb)
def _rays(angles, labels, rot=0, straight=False):
    cx, cy, R = 80, 70 if not straight else 90, 62; o = ""; a = rot
    edges = [rot]
    for d in angles: a += d; edges.append(a)
    for e in (edges[:-1] if not straight and abs(edges[-1] - rot - 360) < 1e-6 else edges):
        x, y = _P(cx, cy, R, e); o += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#222" stroke-width="2" stroke-linecap="round"/>'
    a = rot
    for i_, (d, lb) in enumerate(zip(angles, labels)):
        r = 13 + 6 * i_ + (5 if d < 40 else 0); p0, p1 = _P(cx, cy, r, a), _P(cx, cy, r, a + d)
        o += f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 {1 if d > 180 else 0} 0 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="var(--c)" stroke-width="1.4"/>'
        m = _P(cx, cy, r + 16 + (8 if d < 40 else 0), a + d / 2); o += f'<text x="{m[0]:.1f}" y="{m[1] + 4:.1f}" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="{"#e03131" if lb == "x" else "#222"}">{lb}</text>'
        a += d
    o += f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="#222"/>'
    return _sv(o, f"0 0 160 {140 if not straight else 100}")
def _tri(A, B, la, lb, lc):
    C = 180 - A - B; s = math.sin(math.radians(B)) / math.sin(math.radians(C)); ax, ay = 10, 110; bx, by = 150, 110
    L = 140 * s; cx_, cy_ = ax + L * math.cos(math.radians(A)), ay - L * math.sin(math.radians(A))
    sc = min(1, 100 / (ay - cy_)) if ay - cy_ > 100 else 1
    if sc < 1: cy_ = ay - (ay - cy_) * sc; cx_ = ax + (cx_ - ax) * sc; bx = ax + 140 * sc
    o = f'<polygon points="{ax},{ay} {bx:.1f},{by} {cx_:.1f},{cy_:.1f}" fill="var(--s)" stroke="#222" stroke-width="2" stroke-linejoin="round"/>'
    def labat(px, py, qx, qy, rx, ry, t):
        mx, my = (qx + rx) / 2 - px, (qy + ry) / 2 - py; d = math.hypot(mx, my) or 1
        v1 = (qx - px, qy - py); v2 = (rx - px, ry - py); ang_ = math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))))); k = min(52, 17 / math.sin(ang_ / 2))
        return f'<text x="{px + mx / d * k:.1f}" y="{py + my / d * k + 4:.1f}" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="{"#e03131" if t == "x" else "#222"}">{t}</text>'
    o += labat(ax, ay, bx, by, cx_, cy_, la) + labat(bx, by, ax, ay, cx_, cy_, lb) + labat(cx_, cy_, ax, ay, bx, by, lc)
    return _sv(o, "0 0 160 120")
def _clock(h):
    o = '<circle cx="60" cy="60" r="54" fill="#fff" stroke="#222" stroke-width="2.5"/>'
    for k in range(12):
        x, y = _P(60, 60, 44, 90 - k * 30); o += f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="10" text-anchor="middle" font-family="sans-serif">{k or 12}</text>'
    hx, hy = _P(60, 60, 28, 90 - (h % 12) * 30); mx, my = _P(60, 60, 40, 90)
    o += f'<line x1="60" y1="60" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#222" stroke-width="4" stroke-linecap="round"/><line x1="60" y1="60" x2="{mx:.1f}" y2="{my:.1f}" stroke="var(--c)" stroke-width="2.5" stroke-linecap="round"/><circle cx="60" cy="60" r="3" fill="#222"/>'
    return _sv(o, "0 0 120 120")
def _kind(d): return "acute" if d < 90 else "right" if d == 90 else "obtuse" if d < 180 else "straight" if d == 180 else "reflex"
def angles():
    rnd = _r.Random(4103); sheets = []; ans = []
    ds = rnd.sample([20, 35, 50, 65, 80, 90, 90, 110, 125, 140, 160, 180, 200, 235, 260, 300, 330, 75], 12)
    sheets.append(_ws("Acute, right, obtuse or reflex?", 1, "Write the type of each angle: acute (less than 90°), right (90°), obtuse (between 90° and 180°), straight (180°) or reflex (more than 180°). Look at the marked angle.", _grid([_cellbox(_ang(d, rnd.choice([0, 0, 20, 200, 300, 120])), '<div style="font-size:12pt;text-align:center">______________</div>', i + 1) for i, d in enumerate(ds)], 4, 3)))
    ans.append(("Acute, right, obtuse or reflex?", [_kind(d) for d in ds]))
    cells = []; a = []
    for i in range(12):
        d = rnd.choice([30, 45, 60, 90, 120, 150, 170, 100, 15, 135]); opts = sorted({d, *rnd.sample([x for x in (15, 30, 45, 60, 90, 120, 150, 170, 100, 135) if abs(x - d) >= 40], 2)})
        cells.append(_cellbox(_ang(d, rnd.choice([0, 10, 30])), '<div style="font-size:12.5pt;text-align:center">' + " &nbsp; ".join(f"☐ {o_}°" for o_ in opts) + '</div>', i + 1)); a.append(f"{d}°")
    sheets.append(_ws("Estimate the angle", len(sheets) + 1, "Don't measure! Use a right angle (90°) to help you guess, then tick the closest size.", _grid(cells, 4, 3))); ans.append(("Estimate the angle", a))
    for t, rots in (("Measure with a protractor", [0]), ("Measure: turned angles", [25, 70, 110, 160, 200, 290, 330])):
        ds = rnd.sample(range(15, 175, 5), 8); sheets.append(_ws(t, len(sheets) + 1, "Put the centre of your protractor on the corner (the dot) and line up 0 with one arm. Read the scale where the other arm crosses it. Write the angle in degrees.",
                                                              _grid([_cellbox(_ang(d, rnd.choice(rots), R=64, vb="-2 -2 144 144"), '<div style="font-size:13pt;text-align:center">Angle = ______°</div>', i + 1) for i, d in enumerate(ds)], 2, 4))); ans.append((t, [f"{d}°" for d in ds]))
    cells = []; a = []
    for i in range(8):
        k = rnd.choice(range(25, 156, 5)); cells.append(_cellbox(_rays([k, 180 - k], [f"{k}°", "x"], straight=True), '<div style="font-size:13pt;text-align:center">x = ______°</div>', i + 1)); a.append(f"{180 - k}°")
    sheets.append(_ws("Angles on a straight line", len(sheets) + 1, "Angles on a straight line add up to 180°. Work out the missing angle x. They are drawn to scale, so you can check with a protractor.", _grid(cells, 2, 4))); ans.append(("Angles on a straight line", a))
    cells = []; a = []
    for i in range(6):
        p = rnd.choice(range(50, 141, 10)); q = rnd.choice(range(50, 141, 10)); x = 360 - p - q
        cells.append(_cellbox(_rays([p, q, x], [f"{p}°", f"{q}°", "x"], rot=rnd.choice([0, 30, 90])), '<div style="font-size:13pt;text-align:center">x = ______°</div>', i + 1)); a.append(f"{x}°")
    sheets.append(_ws("Angles around a point", len(sheets) + 1, "Angles all the way around a point add up to 360°. Work out the missing angle x.", _grid(cells, 2, 3))); ans.append(("Angles around a point", a))
    cells = []; a = []
    for i in range(6):
        while True:
            A_, B_ = rnd.choice(range(30, 91, 5)), rnd.choice(range(30, 91, 5))
            if 40 <= 180 - A_ - B_ <= 110 and A_ <= 80 and B_ <= 80: break
        cells.append(_cellbox(_tri(A_, B_, f"{A_}°", f"{B_}°", "x"), '<div style="font-size:13pt;text-align:center">x = ______°</div>', i + 1)); a.append(f"{180 - A_ - B_}°")
    sheets.append(_ws("Angles in a triangle", len(sheets) + 1, "The three angles inside any triangle add up to 180°. Work out the missing angle x.", _grid(cells, 2, 3))); ans.append(("Angles in a triangle", a))
    hrs = rnd.sample(range(1, 12), 8); sheets.append(_ws("Clock angles", len(sheets) + 1, "There are 12 hours around a clock face, so each hour is 360° ÷ 12 = 30°. What is the smaller angle between the hands?", _grid([_cellbox(_clock(h), f'<div style="font-size:13pt;text-align:center">{h} o\'clock: ______°</div>', i + 1) for i, h in enumerate(hrs)], 4, 2)))
    ans.append(("Clock angles", [f"{min(30 * h, 360 - 30 * h)}°" for h in hrs]))
    DIR = ["North", "North-east", "East", "South-east", "South", "South-west", "West", "North-west"]
    qs = []; a = []
    for i in range(10):
        s_ = rnd.randrange(8); t_ = rnd.choice([45, 90, 90, 135, 180, 270]); cw = rnd.choice([True, False]); e = (s_ + (t_ // 45) * (1 if cw else -1)) % 8
        qs.append(f"Face <b>{DIR[s_]}</b>. Turn {t_}° {'clockwise' if cw else 'anticlockwise'}. Now facing: ____________"); a.append(DIR[e])
    comp = '<div style="height:120pt;display:flex;justify-content:center;margin-bottom:6pt"><div style="width:120pt">' + _sv("".join(f'<line x1="60" y1="60" x2="{_P(60, 60, 40 if k % 2 else 48, 90 - k * 45)[0]:.1f}" y2="{_P(60, 60, 40 if k % 2 else 48, 90 - k * 45)[1]:.1f}" stroke="#222" stroke-width="{2 if k % 2 == 0 else 1}"/><text x="{_P(60, 60, 55, 90 - k * 45)[0]:.1f}" y="{_P(60, 60, 55, 90 - k * 45)[1] + 4:.1f}" font-size="9" text-anchor="middle" font-family="sans-serif" font-weight="700">{["N", "NE", "E", "SE", "S", "SW", "W", "NW"][k]}</text>' for k in range(8)), "0 0 120 120") + '</div></div>'
    sheets.append(_ws("Compass turns", len(sheets) + 1, "A quarter turn is 90°, a half turn is 180° and a three-quarter turn is 270°. Clockwise means the way clock hands move.", comp + _qgrid(qs, 1, 13))); ans.append(("Compass turns", a))
    dr = rnd.sample(range(20, 171, 10), 6)
    base = lambda: _sv('<line x1="20" y1="100" x2="130" y2="100" stroke="#222" stroke-width="2" stroke-linecap="round"/><circle cx="20" cy="100" r="2.5" fill="#222"/>', "0 0 140 120")
    sheets.append(_ws("Draw the angle", len(sheets) + 1, "Use a protractor and a ruler. Put the centre on the dot, mark the angle, then join the mark to the dot. Label your angle.", _grid([_cellbox(base(), f'<div style="font-size:13pt;text-align:center;font-weight:700">Draw {d}°</div>', i + 1) for i, d in enumerate(dr)], 2, 3)))
    ans.append(("Draw the angle", [f"{d}° (check with a protractor)" for d in dr]))
    intro = pg("Angles Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>' + str(len(sheets)) + ' worksheets for ages about 8 to 12: naming acute, right, obtuse and reflex angles, estimating, measuring with a protractor (straight and turned), angles on a straight line, around a point and in a triangle, clock angles, compass turns and drawing angles, plus answer keys and a certificate.'
                 + '<br><br><b>Key facts</b><br>· Right angle = 90° &nbsp; · Straight line = 180° &nbsp; · Full turn = 360°<br>· Acute: less than 90°. Obtuse: between 90° and 180°. Reflex: more than 180°.<br>· The angles in a triangle add up to 180°.<br>· Print at 100% (no "fit to page") so the angles measure correctly. You will need a protractor.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 24, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 6) + [cert("ANGLES", "Right on!", "for finishing all the angles sheets")]

# 5. Kids weather journal
def weather():
    F = lambda labels, h=26: '<table style="flex:none">' + "".join(f"<tr style='height:{h}pt'><td style='width:36%;font-weight:600;font-size:10.5pt'>{x}</td><td></td></tr>" for x in labels) + '</table>'
    SYM = [("☀️", "Sunny", "Clear sky, bright sunshine"), ("🌤️", "Mostly sunny", "Sun with a few small clouds"), ("⛅", "Partly cloudy", "Sun and clouds taking turns"), ("☁️", "Cloudy", "Grey sky, no sun"), ("🌧️", "Rain", "Drops falling, puddles"),
           ("⛈️", "Thunderstorm", "Thunder, lightning, heavy rain"), ("🌨️", "Snow", "White flakes falling"), ("🌫️", "Fog", "Hard to see far away"), ("💨", "Windy", "Trees bend, leaves blow"), ("🌈", "Rainbow", "Sun and rain at the same time"), ("🧊", "Frost / ice", "White and sparkly, slippery"), ("🌡️", "Hot", "Shorts and sun cream weather")]
    P = []
    P.append(pg("My Weather Journal", "Be a weather watcher", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to use this journal</b><br>Every day, go outside (or look out of the window) at about the same time. Draw the weather, check the temperature if you have a thermometer, see which way the wind is blowing and measure any rain. After a month, fill in your summary and see what you discovered!'
             + '<br><br><b>Handy things to have</b><br>· A thermometer (outdoor, in the shade) &nbsp; · A homemade rain gauge (see the Rain gauge page) &nbsp; · A ribbon or streamer for the wind &nbsp; · Coloured pencils</div>'
             + '<div class="lbl">About my weather station</div>' + F(["Weather watcher's name", "Age", "Where I live", "I started on", "My thermometer is in", "I check the weather at (time)"]) + '<div class="lbl">My weather station drawing</div>' + _dots()))
    P.append(pg("Weather symbols", "Use these in your journal", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:repeat(4,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center"><div style="font-size:40pt;line-height:1.1">{e}</div><b style="font-size:13pt;color:var(--c)">{n}</b><span class="small">{d}</span></div>' for e, n, d in SYM) + '</div>'))
    for w in range(1, 5):
        P.append(pg(f"Week {w}", "Weather log", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Week starting: ______________</span><span>Month: ______________</span></div>'
                 + ltbl(["Day", "Draw the weather", "Temp (°C / °F)", "Wind (none / light / strong)", "Rain (mm)", "Clouds", "What I wore"], ["9%", "17%", "12%", "16%", "10%", "14%", ""], WD, 60, True) + lab("This week the weather was", 2)))
    cal = '<div style="flex:1;display:grid;grid-template-columns:repeat(7,1fr);grid-template-rows:auto repeat(6,1fr);gap:3pt;min-height:0">' + "".join(f'<div style="text-align:center;font-weight:700;color:var(--c);font-size:10pt">{d}</div>' for d in WD) + "".join('<div style="border:.8pt solid #adb5bd;border-radius:3pt;position:relative"><span style="position:absolute;top:2pt;left:3pt;font-size:8pt;color:#999">___</span></div>' for _ in range(42)) + '</div>'
    P.append(pg("Month calendar", "Draw a symbol each day", '<div class="small" style="margin-bottom:6pt">Month: ______________ &nbsp;&nbsp; Write the date in the corner of each box and draw that day\'s weather.</div>' + cal
             + '<div class="lbl">Count the days</div>' + ltbl(["☀️ Sunny", "⛅ Partly cloudy", "☁️ Cloudy", "🌧️ Rain", "⛈️ Storm", "🌨️ Snow", "💨 Windy"], [""] * 7, [""], 30)))
    g = '<line x1="30" y1="10" x2="30" y2="210" stroke="#333" stroke-width="1.4"/><line x1="30" y1="210" x2="340" y2="210" stroke="#333" stroke-width="1.4"/>'
    for k in range(1, 32): x = 30 + k * 10; g += f'<line x1="{x}" y1="10" x2="{x}" y2="210" stroke="#dee2e6" stroke-width=".6"/>' + (f'<text x="{x}" y="222" font-size="6.5" text-anchor="middle" font-family="sans-serif">{k}</text>' if k % 2 or k == 30 else "")
    for k in range(0, 21): y = 210 - k * 10; g += f'<line x1="30" y1="{y}" x2="340" y2="{y}" stroke="#dee2e6" stroke-width=".6"/><rect x="6" y="{y - 4}" width="18" height="8" fill="none" stroke="#ced4da" stroke-width=".5"/>' if k % 2 == 0 else f'<line x1="30" y1="{y}" x2="340" y2="{y}" stroke="#dee2e6" stroke-width=".6"/>'
    g += '<text x="185" y="236" font-size="8" text-anchor="middle" font-family="sans-serif" font-weight="700">Day of the month</text>'
    P.append(pg("Temperature graph", "Plot a dot each day, then join them", '<div class="small" style="margin-bottom:6pt">Month: ______________ &nbsp;&nbsp; Write your own temperature numbers in the little boxes up the side (for example 0, 2, 4, 6...).</div><div style="flex:1;min-height:0">' + _sv(g, "0 0 350 240") + '</div>'
             + '<div class="cols" style="flex:none"><div>' + lab("Warmest day", 1) + '</div><div>' + lab("Coldest day", 1) + '</div></div>'))
    P.append(pg("Rain gauge", "Make one and measure the rain", box("Make your own rain gauge", '<div style="font-size:11pt;line-height:1.6">1. Ask a grown-up to cut the top off a clear plastic bottle, about a third of the way down.<br>2. Put some pebbles in the bottom so it doesn\'t blow over, then add water just to cover them. Mark this as 0.<br>3. Stick a ruler or a strip of paper marked in millimetres up the side, starting at 0.<br>4. Turn the top upside down and push it into the bottle like a funnel.<br>5. Put it outside in an open space, away from trees and roofs. Check it at the same time each day, then tip the water back to 0.</div>', flex=0)
             + '<div class="lbl">Rain log</div>' + ltbl(["Date", "Rain (mm)", "What the rain was like", "Date", "Rain (mm)", "What the rain was like"], ["13%", "11%", "", "13%", "11%", ""], [""] * 16, 24, True)))
    CL = [("Cumulus", "Fluffy and white, like cotton wool. Usually means nice weather."), ("Stratus", "A flat grey blanket covering the sky. Can bring drizzle."), ("Cirrus", "High, thin and wispy, like feathers or horse tails."),
          ("Cumulonimbus", "Huge, tall storm clouds with flat tops. Thunder and heavy rain!"), ("Nimbostratus", "Thick, dark grey layer that brings steady rain or snow."), ("Altocumulus", "Lots of small puffy clouds in rows, in the middle of the sky.")]
    P.append(pg("Cloud spotter", "Tick them off when you see them", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c);font-size:13pt">☐ {n}</b><span class="small">{d}</span><div style="flex:1;border:.8pt dashed #ced4da;border-radius:4pt;margin:4pt 0;display:flex;align-items:center;justify-content:center;color:#bbb;font-size:9pt">Draw it</div><span class="small">I saw it on: ____________</span></div>' for n, d in CL) + '</div>'))
    WS = [("0", "Calm", "Smoke goes straight up. Nothing moves."), ("1", "Light air", "Smoke drifts a little. Leaves stay still."), ("2", "Light breeze", "You feel it on your face. Leaves rustle."), ("3", "Gentle breeze", "Leaves and twigs move all the time. Flags flutter."),
          ("4", "Breezy", "Dust and paper blow about. Small branches move."), ("5", "Strong wind", "Big branches sway. Hard to hold an umbrella."), ("6", "Gale", "Whole trees move. Hard to walk into the wind. Stay safe indoors!")]
    P.append(pg("Wind watcher", "How windy is it?", ltbl(["Level", "Name", "What you notice"], ["10%", "22%", ""], [f"{a}|{b}|{c}" for a, b, c in WS], 30).replace("<td></td><td></td></tr>", "</tr>").replace("<td>", "<td style='font-size:11pt'>")
             + '<div class="lbl">Make a wind streamer</div><div style="font-size:11pt">Tie a long ribbon to a stick and push it into the ground. The ribbon points the way the wind is blowing <i>to</i>.</div>'
             + '<div class="lbl">Wind log</div>' + ltbl(["Date", "Level (0–6)", "Wind coming from (N, E, S, W)", "What I saw"], ["14%", "14%", "26%", ""], [""] * 12, 24, True)))
    P.append(pg("Seasons", "What is the weather like?", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:8pt;min-height:0">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c);font-size:14pt">{s}</b><div style="flex:1;border:.8pt dashed #ced4da;border-radius:4pt;margin:4pt 0"></div><span class="small">In {s.lower()} the weather is usually:</span>{lines(2)}</div>' for s in ["Spring", "Summer", "Autumn", "Winter"]) + '</div>'))
    P.append(pg("Weather presenter", "Give your own forecast", '<div class="cols" style="flex:none"><div class="box" style="height:150pt;display:flex;align-items:center;justify-content:center;color:#bbb">Draw your weather map</div><div>' + F(["Today's date", "Place", "Morning", "Afternoon", "Evening", "Temperature"], 24) + '</div></div>'
             + lab("Good evening! Here is the weather...", 8) + lab("What to wear tomorrow", 2) + '<div class="lbl">Was I right? (check the next day)</div><div style="font-size:14pt">☐ Yes &nbsp;&nbsp; ☐ Nearly &nbsp;&nbsp; ☐ Not this time</div>'))
    P.append(pg("My month of weather", "Summary", F(["Month", "Sunny days", "Rainy days", "Snowy days", "Windiest day", "Warmest day and temperature", "Coldest day and temperature", "Total rain (mm)", "Clouds I spotted", "My favourite weather day"], 26)
             + lab("Something surprising I noticed", 3) + fill("Draw the best weather day of the month")))
    return P

PRODUCTS = [("Hitori-Puzzles", "#0c8599", "#e3fafc", hitori), ("Rounding-Worksheets", "#e8590c", "#fff4e6", rounding), ("Decimals-Worksheets", "#1971c2", "#e7f5ff", decimals),
            ("Angles-Worksheets", "#5f3dc4", "#f3f0ff", angles), ("Kids-Weather-Journal", "#1098ad", "#e3fafc", weather)]
