# Round 34 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(34)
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

import math
def cert(top, big, line, icon='<div style="font-size:90pt;color:#ffd43b;-webkit-text-stroke:2pt #f08c00;line-height:1">★</div>'):
    return ('<div class="pg" style="align-items:center;justify-content:center;text-align:center;border:4pt double var(--c);border-radius:12pt;padding:30pt">'
            f'<div style="font-size:14pt;letter-spacing:.2em;color:#777">{top}</div><h1 style="font-size:40pt;margin:10pt 0">{big}</h1>{icon}'
            '<div style="font-size:14pt;margin-top:20pt">This certificate is for</div><div style="width:70%;border-bottom:1.2pt solid #999;height:36pt"></div>'
            f'<div style="font-size:13pt;margin-top:16pt">{line}</div><div style="display:flex;gap:40pt;margin-top:40pt;width:80%"><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Date</div><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Signed</div></div></div>')
def _fu_count(n, giv, ineq, limit=2):
    less = {}; more = {}
    for a, b in ineq: less.setdefault(a, []).append(b); more.setdefault(b, []).append(a)
    g = [[0] * n for _ in range(n)]; rows = [0] * n; cols = [0] * n
    for (r, c), v in giv.items(): g[r][c] = v; rows[r] |= 1 << v; cols[c] |= 1 << v
    cnt = [0]; sol = [None]
    def cands(r, c):
        lo, hi = 1, n
        if (r, c) in less: hi = n - 1
        if (r, c) in more: lo = 2
        for b in less.get((r, c), []):
            if g[b[0]][b[1]]: hi = min(hi, g[b[0]][b[1]] - 1)
        for a in more.get((r, c), []):
            if g[a[0]][a[1]]: lo = max(lo, g[a[0]][a[1]] + 1)
        used = rows[r] | cols[c]
        return [v for v in range(lo, hi + 1) if not used >> v & 1]
    def rec():
        best = None
        for r in range(n):
            for c in range(n):
                if not g[r][c]:
                    cs = cands(r, c)
                    if not cs: return
                    if best is None or len(cs) < len(best[2]): best = (r, c, cs)
                    if len(cs) == 1: break
            if best and len(best[2]) == 1: break
        if best is None:
            cnt[0] += 1; sol[0] = [row[:] for row in g]; return
        r, c, cs = best
        for v in cs:
            g[r][c] = v; rows[r] |= 1 << v; cols[c] |= 1 << v
            rec()
            g[r][c] = 0; rows[r] &= ~(1 << v); cols[c] &= ~(1 << v)
            if cnt[0] >= limit: return
    rec(); return cnt[0], sol[0]
def _fu_make(n, seed, extra=0):
    _r.seed(seed)
    base = [[(r + c) % n + 1 for c in range(n)] for r in range(n)]
    _r.shuffle(base); base = [list(x) for x in zip(*base)]; _r.shuffle(base)
    perm = list(range(1, n + 1)); _r.shuffle(perm); S = [[perm[v - 1] for v in row] for row in base]
    clues = [("g", (r, c)) for r in range(n) for c in range(n)] + [("h", (r, c)) for r in range(n) for c in range(n - 1)] + [("v", (r, c)) for r in range(n - 1) for c in range(n)]
    def build(cl):
        giv = {}; ineq = []
        for k, (r, c) in cl:
            if k == "g": giv[(r, c)] = S[r][c]
            else:
                a, b = ((r, c), (r, c + 1)) if k == "h" else ((r, c), (r + 1, c))
                ineq.append((a, b) if S[a[0]][a[1]] < S[b[0]][b[1]] else (b, a))
        return giv, ineq
    _r.shuffle(clues); clues.sort(key=lambda x: x[0] != "g")  # try removing givens first
    keep = list(clues); removed = []
    for cl in clues:
        t = [x for x in keep if x != cl]
        if _fu_count(n, *build(t))[0] == 1: keep = t; removed.append(cl)
    gs = [x for x in removed if x[0] == "g"]; _r.shuffle(gs); keep += gs[:extra]
    giv, ineq = build(keep)
    return S, giv, keep
def _fu_html(n, S, keep, cell, fs, sol=False):
    gap = "7mm" if n <= 5 else "5.5mm"; sfs = "15pt" if n <= 5 else "13pt"
    giv = {rc for k, rc in keep if k == "g"}; hs = {rc for k, rc in keep if k == "h"}; vs = {rc for k, rc in keep if k == "v"}
    cols = " ".join([cell, gap] * (n - 1) + [cell]); h = f'<div style="display:grid;grid-template-columns:{cols};grid-template-rows:{cols};margin:0 auto;justify-content:center">'
    for R in range(2 * n - 1):
        for Cc in range(2 * n - 1):
            r, c = R // 2, Cc // 2
            if R % 2 == 0 and Cc % 2 == 0:
                v = S[r][c] if ((r, c) in giv or sol) else ""
                col = "#222" if (r, c) in giv else "var(--c)"
                h += f'<div style="border:1.4pt solid #555;border-radius:2pt;display:flex;align-items:center;justify-content:center;font-size:{fs};font-weight:700;color:{col}">{v}</div>'
            elif R % 2 == 0:
                s = ("<" if S[r][c] < S[r][c + 1] else ">") if (r, c) in hs else ""
                h += f'<div style="display:flex;align-items:center;justify-content:center;font-size:{sfs};font-weight:800;color:var(--c)">{s}</div>'
            elif Cc % 2 == 0:
                s = ("∧" if S[r][c] < S[r + 1][c] else "∨") if (r, c) in vs else ""
                h += f'<div style="display:flex;align-items:center;justify-content:center;font-size:{sfs};font-weight:800;color:var(--c)">{s}</div>'
            else: h += '<div></div>'
    return h + '</div>'
def futoshiki():
    spec = [(4, 2)] * 10 + [(5, 3)] * 10 + [(5, 0)] * 10 + [(6, 1)] * 10 + [(6, 0)] * 10
    puz = [(n,) + _fu_make(n, 8800 + i, e)[::2] for i, (n, e) in enumerate(spec)]
    lvl = lambda i: ["Warm-up 4×4", "Easy 5×5", "Medium 5×5", "Tricky 6×6", "Hard 6×6"][i // 10]
    ex = puz[0]
    intro = pg("Futoshiki", "50 puzzles · 4×4 to 6×6", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Fill the grid so that every row and every column contains each number exactly once: 1 to 4 in a 4×4 grid, 1 to 5 in a 5×5 grid and 1 to 6 in a 6×6 grid. '
               + 'The signs between squares must be obeyed: the arrow always points to the smaller number, so 2 &lt; 4 and 5 &gt; 3. Up and down signs (∧ ∨) work the same way. Some numbers are given to start you off.<br><br>'
               + '<b>Tips</b><br>· A square that is smaller than a neighbour can never be the biggest number, and a bigger one can never be 1.<br>· Follow chains of signs: in a row of three going &lt; &lt;, the middle cannot be 1 or the biggest.<br>· Every puzzle has exactly one answer, which you can reach by logic alone.<br><br>'
               + 'Puzzles get harder as you go: 10 warm-up 4×4, 10 easy and 10 medium 5×5, then 10 tricky and 10 hard 6×6. Answers are at the back.</div>'
               + '<div class="lbl">Example and its answer</div><div style="display:flex;justify-content:space-around;align-items:center;margin:6pt 0">' + _fu_html(ex[0], ex[1], ex[2], "13mm", "18pt") + _fu_html(ex[0], ex[1], ex[2], "13mm", "18pt", True) + '</div>'
               + '<div class="lbl">Puzzle log</div><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:3pt;flex:1;grid-auto-rows:1fr">' + "".join(f'<div class="box" style="padding:2pt;text-align:center;font-weight:700;font-size:9pt;margin:0">{i + 1}</div>' for i in range(50)) + '</div>')
    pages = [intro]
    for i in range(0, 50, 2):
        n = puz[i][0]; cell = {4: "20mm", 5: "16mm", 6: "12.5mm"}[n]; fs = {4: "26pt", 5: "23pt", 6: "19pt"}[n]
        body = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:{"1pt dashed #ccc" if j == i else "none"}"><div style="display:flex;justify-content:space-between;margin-bottom:4pt"><b style="color:var(--c);font-size:13pt">Puzzle {j + 1}</b><span class="small">{lvl(j)} · Time: ______</span></div>'
                       + _fu_html(*puz[j], cell, fs) + '</div>' for j in (i, i + 1))
        pages.append(pg("Futoshiki", f"Puzzles {i + 1}–{i + 2}", body))
    for i in range(0, 50, 12):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 12, 50)}", '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12pt 8pt;align-content:start">' + "".join(
            f'<div style="text-align:center"><b style="font-size:10pt">{j + 1}</b>' + _fu_html(*puz[j], "6.5mm", "10pt", True).replace("7mm", "3mm").replace("5.5mm", "3mm").replace("font-size:15pt", "font-size:7pt").replace("font-size:13pt", "font-size:7pt") + '</div>' for j in range(i, min(i + 12, 50))) + '</div>'))
    return pages

# 2. Number search puzzle book (large print)
WS_DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (-1, 0), (0, -1), (-1, -1), (-1, 1)]
def _ns_make(words, n, seed):
    _r.seed(seed)
    for _ in range(200):
        g = [[""] * n for _ in range(n)]; placed = []; ok = True
        for w in sorted(words, key=len, reverse=True):
            done = False
            for _t in range(400):
                dx, dy = _r.choices(WS_DIRS, weights=[6, 6, 3, 3, 1, 1, 1, 1])[0]
                x, y = _r.randrange(n), _r.randrange(n); ex, ey = x + dx * (len(w) - 1), y + dy * (len(w) - 1)
                if not (0 <= ex < n and 0 <= ey < n): continue
                if all(g[y + dy * k][x + dx * k] in ("", w[k]) for k in range(len(w))):
                    for k in range(len(w)): g[y + dy * k][x + dx * k] = w[k]
                    placed.append([(x + dx * k, y + dy * k) for k in range(len(w))]); done = True; break
            if not done: ok = False; break
        if ok:
            for yy in range(n):
                for xx in range(n):
                    if not g[yy][xx]: g[yy][xx] = _r.choice("0123456789")
            return g, placed
    raise RuntimeError("could not place")
def _ns_grid(g, cell, fs, mark=None):
    n = len(g); on = set(c for p in (mark or []) for c in p)
    return ('<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed;border:1.2pt solid #999">' + "".join("<tr>" + "".join(
        f'<td style="width:{cell};height:{cell};padding:0;text-align:center;vertical-align:middle;font-size:{fs};font-weight:600;border:none;{"background:var(--s);color:var(--c);font-weight:800" if (x, y) in on else ("color:#bbb" if mark is not None else "")}">{g[y][x]}</td>' for x in range(n)) + "</tr>" for y in range(n)) + "</table>")
NS_THEMES = ["Phone numbers", "Years", "Prices", "Postcodes", "Pin codes", "Times", "Dates", "Scores", "Distances", "Heights"]
def numsearch():
    N = 14; puz = []
    for i in range(30):
        _r.seed(9100 + i); lens = [4] * 5 + [5] * 5 + [6] * 3 + [7] * 2; ws = []
        while len(ws) < 15:
            w = str(_r.randint(1, 9)) + "".join(_r.choice("0123456789") for _ in range(lens[len(ws)] - 1))
            if w not in ws and w[::-1] not in ws and w != w[::-1]: ws.append(w)
        g, pl = _ns_make(ws, N, 9300 + i)
        # make sure no number appears twice in the grid (forwards or backwards in any direction)
        def count(w):
            c = set()
            for y in range(N):
                for x in range(N):
                    for dx, dy in WS_DIRS:
                        if all(0 <= x + dx * k < N and 0 <= y + dy * k < N and g[y + dy * k][x + dx * k] == w[k] for k in range(len(w))): c.add(frozenset((x + dx * k, y + dy * k) for k in range(len(w))))
            return len(c)
        tries = 0
        while any(count(w) != 1 for w in ws):
            tries += 1; assert tries < 300, i; g, pl = _ns_make(ws, N, 9300 + i + 1000 * tries)
        puz.append((ws, g, pl))
    intro = pg("Large Print Number Search", "30 puzzles", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Find every number from the list hidden in the grid. Numbers run across, down and diagonally, and a few run backwards. '
               + 'Circle each number in the grid and tick it off the list. Digits can be shared between numbers.<br><br>Tip: look for the less common pairs of digits first, then check along every direction. Each number appears exactly once. Answers are at the back.</div>'
               + '<div class="lbl">Puzzle log: tick each one when you\'ve found every number</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:4pt;flex:1;grid-auto-rows:1fr">' + "".join(f'<div class="box" style="padding:2pt;text-align:center;font-weight:700;font-size:12pt;margin:0;display:flex;align-items:center;justify-content:center">{i + 1}</div>' for i in range(30)) + '</div>')
    pages = [intro]
    for i, (ws, g, pl) in enumerate(puz):
        wl = '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2pt 10pt;margin-top:8pt">' + "".join(f'<div style="display:flex;align-items:center;gap:6pt;font-size:14pt;font-weight:600;border-bottom:.7pt solid #e0e0e0;height:21pt;font-variant-numeric:tabular-nums"><span style="width:9pt;height:9pt;border:1pt solid #888;border-radius:2pt;flex:none"></span>{w}</div>' for w in sorted(ws, key=lambda w: (len(w), w))) + '</div>'
        pages.append(pg(f"Puzzle {i + 1}", "Find all 15 numbers", '<div style="flex:1;display:flex;align-items:center">' + _ns_grid(g, "11.4mm", "21pt") + '</div>' + wl))
    for i in range(0, 30, 4):
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center"><b style="font-size:10pt;margin-bottom:3pt">Puzzle {j + 1}</b>{_ns_grid(puz[j][1], "5.8mm", "9pt", mark=puz[j][2])}</div>' for j in range(i, min(i + 4, 30)))
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 4, 30)}", f'<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:14pt 10pt;align-content:start">{cells}</div>'))
    return pages

# 3. Fractions worksheets
from math import gcd, cos, sin, pi, sqrt
def fr(a, b, fs="17pt"): return f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;font-size:{fs};font-weight:700;line-height:1.1;margin:0 2pt"><span>{a}</span><span style="border-top:1.4pt solid #333;padding:0 3pt">{b}</span></span>'
BLANKFR = '<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:0 3pt"><span style="width:22pt;height:20pt;border:1pt solid #aaa;border-radius:2pt"></span><span style="border-top:1.4pt solid #333;width:28pt;margin:2pt 0"></span><span style="width:22pt;height:20pt;border:1pt solid #aaa;border-radius:2pt"></span></span>'
def _fcircle(n, k, size=70):
    c = size / 2; r = c - 2
    if n == 1: return f'<svg width="{size}" height="{size}"><circle cx="{c}" cy="{c}" r="{r}" fill="{"var(--c)" if k else "#fff"}" fill-opacity=".55" stroke="#333" stroke-width="1.5"/></svg>'
    s = f'<svg width="{size}" height="{size}">'
    for i in range(n):
        a0 = -pi / 2 + 2 * pi * i / n; a1 = a0 + 2 * pi / n
        p0 = (c + r * cos(a0), c + r * sin(a0)); p1 = (c + r * cos(a1), c + r * sin(a1))
        s += f'<path d="M{c},{c} L{p0[0]:.2f},{p0[1]:.2f} A{r},{r} 0 0 1 {p1[0]:.2f},{p1[1]:.2f} Z" fill="{"#a5d8ff" if i < k else "#fff"}" stroke="#333" stroke-width="1.3"/>'
    return s + '</svg>'
def _fbar(n, k, w=150, h=30):
    s = f'<svg width="{w + 4}" height="{h + 4}">'
    for i in range(n): s += f'<rect x="{2 + i * w / n:.2f}" y="2" width="{w / n:.2f}" height="{h}" fill="{"#a5d8ff" if i < k else "#fff"}" stroke="#333" stroke-width="1.3"/>'
    return s + '</svg>'
def _fwall(w=480, h=26, fs=11):
    rows = [1, 2, 3, 4, 5, 6, 8, 10, 12]; cols = ["#ffc9c9", "#ffd8a8", "#ffec99", "#d8f5a2", "#b2f2bb", "#99e9f2", "#a5d8ff", "#d0bfff", "#fcc2d7"]
    s = f'<svg width="{w + 4}" height="{len(rows) * (h + 3) + 2}">'
    for j, n in enumerate(rows):
        for i in range(n):
            x = 2 + i * w / n; y = 2 + j * (h + 3)
            s += f'<rect x="{x:.2f}" y="{y}" width="{w / n:.2f}" height="{h}" fill="{cols[j]}" stroke="#333" stroke-width="1"/><text x="{x + w / n / 2:.2f}" y="{y + h / 2 + fs / 3}" font-size="{fs}" text-anchor="middle" font-weight="700">{"1" if n == 1 else f"1/{n}"}</text>'
    return s + '</svg>'
def _fsheet(i, kind, seed):
    _r.seed(seed); items = []; ans = []
    if kind == "shade":
        for k in range(12):
            n = _r.choice([2, 3, 4, 5, 6, 8]); a = _r.randint(1, n - 1)
            shp = _fcircle(n, 0, 92) if k % 2 == 0 else _fbar(n, 0, 160, 40)
            items.append(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6pt"><div style="font-size:12pt">Shade {fr(a, n)}</div>{shp}</div>'); ans.append(f"any {a} of {n}")
        return "Shade the fraction", "Colour in the parts to show each fraction.", '<div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "name":
        for k in range(12):
            n = _r.choice([2, 3, 4, 5, 6, 8, 10]); a = _r.randint(1, n - 1)
            shp = _fcircle(n, a, 92) if k % 2 else _fbar(n, a, 160, 40)
            items.append(f'<div style="display:flex;align-items:center;justify-content:center;gap:10pt">{shp}{BLANKFR}</div>'); ans.append(f"{a}/{n}")
        return "What fraction is shaded?", "Write the shaded part as a fraction.", '<div style="display:grid;grid-template-columns:repeat(2,1fr);grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(items) + '</div>', ans
    if kind in ("cmp1", "cmp2"):
        for k in range(10):
            if kind == "cmp1": n = m = _r.choice([3, 4, 5, 6, 8, 10]); a = _r.randint(1, n - 1); b = _r.randint(1, m - 1)
            else:
                n, m = _r.choice([(2, 4), (3, 6), (4, 8), (2, 3), (3, 4), (2, 5), (4, 6), (5, 10), (2, 6), (3, 5)]); a = _r.randint(1, n - 1); b = _r.randint(1, m - 1)
                if _r.random() < .5: n, m, a, b = m, n, b, a
            sgn = "&lt;" if a * m < b * n else (">" if a * m > b * n else "=")
            items.append(f'<div style="display:flex;align-items:center;justify-content:center;gap:10pt"><div style="display:flex;flex-direction:column;align-items:center">{fr(a, n)}{_fbar(n, a, 120, 22)}</div>'
                         f'<span style="width:30pt;height:30pt;border:1.4pt solid #aaa;border-radius:50%"></span><div style="display:flex;flex-direction:column;align-items:center">{fr(b, m)}{_fbar(m, b, 120, 22)}</div></div>'); ans.append(f"{a}/{n} {sgn.replace('&lt;', '<')} {b}/{m}")
        return "Compare fractions", "Write &lt;, &gt; or = in each circle. Use the bars to help.", '<div style="display:grid;grid-template-columns:repeat(2,1fr);grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "of":
        for k in range(20):
            n = _r.choice([2, 3, 4, 5, 10] if k < 10 else [3, 4, 5, 6, 8]); a = 1 if k < 10 else _r.randint(1, n - 1); t = n * _r.randint(2, 10)
            items.append(f'<div style="display:flex;align-items:center;font-size:17pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{fr(a, n)} of {t} = <span style="display:inline-block;width:50pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt"></span></div>'); ans.append(str(a * t // n))
        return "Fractions of amounts", "Divide by the bottom number, then multiply by the top number.", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "equiv":
        for k in range(16):
            n = _r.choice([2, 3, 4, 5, 6]); a = _r.randint(1, n - 1); f_ = _r.choice([2, 3, 4]) if n * 4 <= 12 or n <= 3 else 2
            if n * f_ > 12: f_ = 2
            items.append(f'<div style="display:flex;align-items:center;font-size:17pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{fr(a, n)} = {fr("<span style=\'display:inline-block;width:20pt;border-bottom:1pt dotted #999\'>&nbsp;</span>", n * f_) if k % 2 == 0 else fr(a * f_, "<span style=\'display:inline-block;width:20pt;border-bottom:1pt dotted #999\'>&nbsp;</span>")}</div>'); ans.append(f"{a * f_}/{n * f_}")
        return "Equivalent fractions", "Fill in the missing number. Use the fraction wall to check.", '<div style="text-align:center;margin-bottom:6pt">' + _fwall(470, 17, 9) + '</div><div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "addsub":
        for k in range(20):
            n = _r.choice([3, 4, 5, 6, 7, 8, 9, 10, 12])
            if k % 2 == 0: a = _r.randint(1, n - 2); b = _r.randint(1, n - a - 1) if n - a - 1 >= 1 else 1; op = "+"; res = a + b
            else: a = _r.randint(2, n - 1); b = _r.randint(1, a - 1); op = "−"; res = a - b
            items.append(f'<div style="display:flex;align-items:center;font-size:17pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{fr(a, n)} {op} {fr(b, n)} = <span style="display:inline-block;width:40pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt"></span></div>'); ans.append(f"{res}/{n}")
        return "Adding & taking away", "Same bottom number: add or take away the top numbers only.", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "simp":
        for k in range(20):
            while True:
                n0 = _r.choice([2, 3, 4, 5, 6, 7, 8]); a0 = _r.randint(1, n0 - 1)
                if gcd(a0, n0) == 1: break
            f_ = _r.choice([2, 3, 4, 5]); items.append(f'<div style="display:flex;align-items:center;font-size:17pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{fr(a0 * f_, n0 * f_)} = <span style="display:inline-block;width:40pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt"></span></div>'); ans.append(f"{a0}/{n0}")
        return "Simplify", "Divide the top and bottom by the same number until you can't any more.", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>', ans
    if kind == "mixed":
        for k in range(20):
            n = _r.choice([2, 3, 4, 5, 6, 8]); w = _r.randint(1, 4); a = _r.randint(1, n - 1); imp = w * n + a
            if k < 10: q = f"{fr(imp, n)} = <span style='display:inline-block;width:60pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt'></span>"; ans.append(f"{w} {a}/{n}")
            else: q = f"{w}{fr(a, n)} = <span style='display:inline-block;width:50pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt'></span>"; ans.append(f"{imp}/{n}")
            items.append(f'<div style="display:flex;align-items:center;font-size:17pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{q}</div>')
        return "Mixed numbers", "1–10: turn into a mixed number. 11–20: turn into an improper (top-heavy) fraction.", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>', ans
FR_LEVELS = ["shade", "shade", "name", "name", "cmp1", "cmp2", "of", "of", "equiv", "equiv", "addsub", "addsub", "simp", "simp", "mixed", "mixed"]
def fractions():
    sheets = []; ans = []
    for i, k in enumerate(FR_LEVELS):
        t, how, body, a = _fsheet(i, k, 7700 + i); ans.append((t, a))
        sheets.append(pg(f"Sheet {i + 1}", t, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:4pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / ' + str(len(a)) + ' &nbsp;☆☆☆</span></div>' + note(how) + body))
    intro = pg("Fractions Worksheets", "16 sheets · ages 6–10", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>The sheets build step by step: shading and naming fractions, comparing them with bars, fractions of amounts, equivalent fractions, '
               + 'adding and taking away with the same denominator, simplifying, and mixed numbers. Two sheets at each step. Talk about the top number (how many parts we have) and the bottom number (how many equal parts the whole is cut into). Use the fraction wall to check answers. Answers are at the back.</div>'
               + '<div class="lbl">Fraction wall</div><div style="text-align:center">' + _fwall(560, 27, 11) + '</div>'
               + '<div class="lbl">My progress: colour a box for each sheet</div><div style="display:grid;grid-template-columns:repeat(16,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:4pt 0;text-align:center;font-weight:700;font-size:10pt;margin:0">{i + 1}</div>' for i in range(16)) + '</div>'
               + '<div class="lbl">Key words</div><div class="box" style="flex:1;font-size:10.5pt;line-height:1.7">Numerator: the top number. Denominator: the bottom number. Equivalent: worth the same, like 1/2 and 2/4. Simplify: write with the smallest numbers possible. Improper fraction: the top is bigger than the bottom, like 7/4. Mixed number: a whole number and a fraction, like 1 3/4.</div>')
    keys = []
    for i in range(0, 16, 4):
        keys.append(pg("Answers", f"Sheets {i + 1}–{i + 4}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">Sheet {j + 1}: {ans[j][0]}</b><div style="display:grid;grid-template-columns:repeat({2 if ans[j][0] == "Compare fractions" else 4},1fr);gap:2pt 6pt;margin-top:4pt;font-size:9pt">' + "".join(f'<span><span class="small">{k + 1}.</span> {x}</span>' for k, x in enumerate(ans[j][1])) + '</div></div>' for j in range(i, i + 4)) + '</div>'))
    return [intro] + sheets + keys + [cert("FRACTION STAR", "Well done!", "for finishing all 16 fractions worksheets")]

# 4. Pen & paper games pad
def _ttt(sz=100):
    a, b = sz / 3, 2 * sz / 3
    return f'<svg width="{sz}" height="{sz}"><g stroke="#333" stroke-width="2.4" stroke-linecap="round"><line x1="{a}" y1="4" x2="{a}" y2="{sz - 4}"/><line x1="{b}" y1="4" x2="{b}" y2="{sz - 4}"/><line x1="4" y1="{a}" x2="{sz - 4}" y2="{a}"/><line x1="4" y1="{b}" x2="{sz - 4}" y2="{b}"/></g></svg>'
def _dots(cols, rows, gap):
    w, h = (cols - 1) * gap + 10, (rows - 1) * gap + 10
    return f'<svg width="{w}" height="{h}">' + "".join(f'<circle cx="{5 + x * gap}" cy="{5 + y * gap}" r="2.6" fill="#333"/>' for x in range(cols) for y in range(rows)) + '</svg>'
def _bship(label, cell=21):
    h = f'<div style="text-align:center"><b style="font-size:12pt;color:var(--c)">{label}</b><table style="border-collapse:collapse;margin:3pt auto 0;width:auto;table-layout:fixed">'
    h += "<tr><td style='border:none;width:" + str(cell) + "pt'></td>" + "".join(f'<td style="border:none;width:{cell}pt;height:{cell - 3}pt;text-align:center;font-weight:700;font-size:9pt;padding:0">{c}</td>' for c in "ABCDEFGHIJ") + "</tr>"
    for r in range(10): h += f'<tr><td style="border:none;text-align:center;font-weight:700;font-size:9pt;padding:0;height:{cell}pt">{r + 1}</td>' + f'<td style="border:1pt solid #999;padding:0;height:{cell}pt"></td>' * 10 + '</tr>'
    return h + '</table></div>'
def _hang():
    gl = '<svg width="90" height="100"><g stroke="#bbb" stroke-width="2" stroke-dasharray="4 3" fill="none"><line x1="10" y1="95" x2="70" y2="95"/><line x1="25" y1="95" x2="25" y2="8"/><line x1="25" y1="8" x2="65" y2="8"/><line x1="65" y1="8" x2="65" y2="20"/></g></svg>'
    return ('<div class="box" style="margin:0;display:flex;gap:8pt;align-items:center">' + gl + '<div style="flex:1"><div style="display:flex;gap:5pt;margin-bottom:8pt">' + '<span style="width:15pt;border-bottom:1.6pt solid #333;height:18pt"></span>' * 9
            + '</div><div style="display:grid;grid-template-columns:repeat(13,1fr);gap:2pt;font-size:10pt;font-weight:700;text-align:center;color:#666">' + "".join(f"<span>{c}</span>" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ") + '</div></div></div>')
def _grid(n, m, cell):
    return f'<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed">' + (f'<tr>' + f'<td style="border:1.2pt solid #888;width:{cell};height:{cell};padding:0"></td>' * n + '</tr>') * m + '</table>'
def _c4(cell=20):
    return (f'<div style="display:grid;grid-template-columns:repeat(7,{cell}pt);gap:3pt;background:var(--s);border:1.5pt solid var(--c);border-radius:5pt;padding:5pt;width:max-content;margin:0 auto">'
            + f'<span style="width:{cell}pt;height:{cell}pt;border:1.3pt solid #888;border-radius:50%;background:#fff"></span>' * 42 + '</div>')
def scorebox(names=("Player 1", "Player 2")): return '<div style="display:flex;gap:10pt;margin-top:6pt">' + "".join(f'<div class="box" style="flex:1;margin:0"><b>{n}:</b> __________ &nbsp; Score: ______</div>' for n in names) + '</div>'
def games():
    rules = pg("Pen & Paper Games", "7 classic games · 2 players", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt;flex:1;grid-auto-rows:1fr">' + "".join(
        f'<div class="box" style="margin:0;font-size:9.8pt;line-height:1.55"><b style="color:var(--c);font-size:12pt">{t}</b><br>{d}</div>' for t, d in [
            ("Noughts & crosses", "Take turns to draw an X or an O in an empty square. The first to get three in a row (across, down or diagonally) wins. If every square fills up with no winner, it's a draw."),
            ("Dots & boxes", "Take turns to join two dots next to each other with a line. If your line finishes a box, write your initial in it and have another go. When every box is taken, the player with the most boxes wins."),
            ("Battleships", "Each player secretly draws a fleet on My fleet: one ship of 5 squares, one of 4, two of 3 and one of 2, in straight lines. Take turns to call a square like C7. The other player says hit or miss; mark it on the Opponent grid. Sink the whole fleet to win."),
            ("Hangman", "One player thinks of a word and draws a dash for each letter. The other guesses letters. Right letters go on their dashes; each wrong one adds a part to the hangman drawing. Guess the word before the drawing is finished."),
            ("SOS", "Take turns to write an S or an O in any empty square. If you make S-O-S in a line (across, down or diagonally), score a point and go again. When the grid is full, the most points wins."),
            ("Four in a row", "Take turns to colour a circle, always choosing the lowest empty circle in a column, as if the counters drop down. The first to get four in a row in any direction wins."),
            ("Squares", "Use the dots pages with three or more players for a longer game, or try the big grid for a game that lasts all evening. Keep track of wins on the score sheet at the back."),
            ("Tips", "Print as many copies as you like. Slip pages into plastic sleeves and play with dry-wipe pens. Great for travel, rainy days, restaurants and waiting rooms.")]) + '</div>')
    pages = [rules]
    for k in range(2):
        pages.append(pg("Noughts & Crosses", f"Page {k + 1} · 20 games", '<div style="display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:1fr;gap:4pt;flex:1;justify-items:center;align-items:center">' + _ttt(118) * 20 + '</div>'))
    for cols, rows, gap, nm in [(9, 9, 52, "Small"), (11, 13, 44, "Medium"), (14, 18, 34, "Large")]:
        pages.append(pg("Dots & Boxes", f"{nm} board", '<div style="flex:1;display:flex;align-items:center;justify-content:center">' + _dots(cols, rows, gap) + '</div>' + scorebox()))
    for k in range(3):
        pages.append(pg("Battleships", f"Game {k + 1}", '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + _bship("My fleet") + _bship("Opponent") + '</div>'
                        + '<div class="small" style="text-align:center">Fleet: ▭▭▭▭▭ carrier · ▭▭▭▭ battleship · ▭▭▭ cruiser · ▭▭▭ submarine · ▭▭ destroyer</div>'))
    for k in range(2):
        pages.append(pg("Hangman", f"Page {k + 1} · 6 games", '<div style="display:grid;grid-auto-rows:1fr;gap:6pt;flex:1">' + _hang() * 6 + '</div>'))
    for k in range(2):
        pages.append(pg("SOS", f"Page {k + 1} · 4 games", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:10pt;flex:1;align-items:center">' + ('<div>' + _grid(8, 8, "22pt") + '<div class="small" style="text-align:center;margin-top:3pt">Points: ______ v ______</div></div>') * 4 + '</div>'))
    for k in range(2):
        pages.append(pg("Four in a Row", f"Page {k + 1} · 6 games", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">' + _c4(23) * 6 + '</div>'))
    pages.append(pg("Score Sheet", "Who's winning?", '<div class="lbl">Players</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6pt">' + '<div class="box" style="margin:0;height:22pt"></div>' * 4 + '</div><div class="lbl">Results</div>'
                    + ft(tbl(["Date", "Game", "Winner", "Score / notes"], ["14%", "24%", "22%", ""], 22, 20))))
    return pages

# 5. Graph, dot & isometric paper pack
PX = 96 / 25.4
def _paper(pid, w, h, inner, extra=""):
    return (f'<div style="flex:1;min-height:0;border:.8pt solid #999;overflow:hidden"><svg width="100%" height="100%"><defs><pattern id="{pid}" patternUnits="userSpaceOnUse" width="{w:.3f}" height="{h:.3f}">{inner}</pattern></defs>'
            f'<rect width="100%" height="100%" fill="url(#{pid})"/>{extra}</svg></div>')
def _sq(pid, mm, major=None, col="#74c0fc", unit=PX):
    s = mm * unit
    if not major: return _paper(pid, s, s, f'<path d="M{s} 0 L0 0 0 {s}" fill="none" stroke="{col}" stroke-width=".7"/>')
    S = s * major; inner = "".join(f'<line x1="{k * s:.3f}" y1="0" x2="{k * s:.3f}" y2="{S:.3f}" stroke="{col}" stroke-width=".45"/><line x1="0" y1="{k * s:.3f}" x2="{S:.3f}" y2="{k * s:.3f}" stroke="{col}" stroke-width=".45"/>' for k in range(1, major))
    return _paper(pid, S, S, inner + f'<path d="M{S:.3f} 0 L0 0 0 {S:.3f}" fill="none" stroke="#339af0" stroke-width="1.1"/>')
def _dot(pid, mm, r=1.1):
    s = mm * PX; return _paper(pid, s, s, f'<circle cx="{s / 2:.3f}" cy="{s / 2:.3f}" r="{r}" fill="#666"/>')
def _isodot(pid, mm):
    s = mm * PX; dx = s * sqrt(3) / 2
    return _paper(pid, 2 * dx, s, f'<circle cx="0" cy="0" r="1.1" fill="#666"/><circle cx="{2 * dx:.3f}" cy="0" r="1.1" fill="#666"/><circle cx="0" cy="{s:.3f}" r="1.1" fill="#666"/><circle cx="{2 * dx:.3f}" cy="{s:.3f}" r="1.1" fill="#666"/><circle cx="{dx:.3f}" cy="{s / 2:.3f}" r="1.1" fill="#666"/>')
def _isogrid(pid, mm):
    s = mm * PX; dx = s * sqrt(3) / 2; st = 'stroke="#74c0fc" stroke-width=".6"'
    return _paper(pid, 2 * dx, s, f'<line x1="0" y1="0" x2="0" y2="{s:.3f}" {st}/><line x1="{dx:.3f}" y1="0" x2="{dx:.3f}" y2="{s:.3f}" {st}/><line x1="0" y1="0" x2="{2 * dx:.3f}" y2="{s:.3f}" {st}/><line x1="0" y1="{s:.3f}" x2="{2 * dx:.3f}" y2="0" {st}/>')
def _hex(pid, mm):
    r = mm * PX; h = r * sqrt(3)
    p = f"M0,{h / 2:.3f} L{r / 2:.3f},0 L{1.5 * r:.3f},0 L{2 * r:.3f},{h / 2:.3f} L{1.5 * r:.3f},{h:.3f} L{r / 2:.3f},{h:.3f} Z M{2 * r:.3f},{h / 2:.3f} L{3 * r:.3f},{h / 2:.3f}"
    return _paper(pid, 3 * r, h, f'<path d="{p}" fill="none" stroke="#74c0fc" stroke-width=".7"/>')
def _coord(n=10, size=300):
    c = size / 2; g = size / (2 * n); s = f'<svg width="{size + 20}" height="{size + 20}" viewBox="-10 -10 {size + 20} {size + 20}">'
    for k in range(2 * n + 1): s += f'<line x1="{k * g}" y1="0" x2="{k * g}" y2="{size}" stroke="#a5d8ff" stroke-width=".6"/><line x1="0" y1="{k * g}" x2="{size}" y2="{k * g}" stroke="#a5d8ff" stroke-width=".6"/>'
    s += f'<line x1="{c}" y1="-6" x2="{c}" y2="{size + 6}" stroke="#333" stroke-width="1.4"/><line x1="-6" y1="{c}" x2="{size + 6}" y2="{c}" stroke="#333" stroke-width="1.4"/>'
    for k in range(-n, n + 1, 2):
        if k: s += f'<text x="{c + k * g}" y="{c + 9}" font-size="6.5" text-anchor="middle" fill="#555">{k}</text><text x="{c - 3}" y="{c - k * g + 2.3}" font-size="6.5" text-anchor="end" fill="#555">{k}</text>'
    return s + f'<text x="{size + 7}" y="{c - 3}" font-size="8" font-style="italic">x</text><text x="{c + 4}" y="-3" font-size="8" font-style="italic">y</text></svg>'
def _staff():
    return '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:4pt 0">' + ('<div>' + '<div style="border-top:.8pt solid #555;height:6.2pt"></div>' * 4 + '<div style="border-top:.8pt solid #555"></div></div>') * 12 + '</div>'
def paper():
    P = [("5 mm graph paper", "Squares 5 mm", lambda: _sq("g5", 5)), ("1 cm graph paper", "1 cm squares, 2 mm grid inside", lambda: _sq("g10", 2, 5)),
         ("Quarter-inch graph paper", "4 squares per inch", lambda: _sq("gq", 6.35, 4)), ("1 cm squared paper", "Big squares for maths", lambda: _sq("g1c", 10)),
         ("5 mm dot grid", "Bullet-journal style", lambda: _dot("d5", 5, .9)), ("1 cm dot grid", "Bigger spacing", lambda: _dot("d10", 10, 1.3)),
         ("Isometric dot paper", "For 3D drawing", lambda: _isodot("id", 7)), ("Isometric grid paper", "Triangles 7 mm", lambda: _isogrid("ig", 7)),
         ("Small hexagon paper", "For maps and games", lambda: _hex("hs", 4)), ("Large hexagon paper", "For board games and quilts", lambda: _hex("hl", 8)),
         ("Coordinate planes", "−10 to 10, four per page", lambda: '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;flex:1;align-items:center;justify-items:center">' + _coord() * 4 + '</div>'),
         ("Music manuscript", "12 staves", _staff)]
    intro = pg("Graph & Dot Paper", "12 printable papers", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>What\'s inside</b><br>Twelve useful papers for maths, design, journaling, games and music, sized in real millimetres and inches. '
               + 'Print at 100% (actual size, not "fit to page") so the squares come out exactly the stated size. Print as many as you need.</div>'
               + '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6pt;flex:1;grid-auto-rows:1fr;margin-top:6pt">' + "".join(f'<div class="box" style="margin:0;display:flex;flex-direction:column"><b style="color:var(--c)">{i + 2}. {t}</b><span class="small">{s}</span></div>' for i, (t, s, _) in enumerate(P)) + '</div>')
    return [intro] + [pg(t, s, f()) for t, s, f in P]

PRODUCTS = [("Futoshiki-Puzzle-Book", "#5f3dc4", "#f3f0ff", futoshiki), ("Large-Print-Number-Search", "#0b7285", "#e3fafc", numsearch), ("Fractions-Worksheets", "#1971c2", "#e7f5ff", fractions),
            ("Pen-and-Paper-Games-Pad", "#e8590c", "#fff4e6", games), ("Graph-Dot-Isometric-Paper", "#2b8a3e", "#ebfbee", paper)]
