# Round 37 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(37)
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

import json as _json
def ltbl(heads, widths, labels, h=22, flex=False):
    labels = [x.replace("|", "</td><td>") for x in labels]
    t = tbl(heads, widths, 0, 0).replace("</table>", "".join(f"<tr style='height:{h}pt'><td>{x}</td>" + "<td></td>" * (len(heads) - 1 - x.count("</td><td>")) + "</tr>" for x in labels) + "</table>")
    return ft(t) if flex else t
def _board(cell=22, coords=True, fill=None):
    o = "".join(f'<rect x="{20 + c * cell}" y="{r * cell}" width="{cell}" height="{cell}" fill="{"#adb5bd" if (r + c) % 2 else "#fff"}"/>' for r in range(8) for c in range(8))
    if coords:
        o += "".join(f'<text x="{20 + c * cell + cell / 2}" y="{8 * cell + 13}" font-size="10" text-anchor="middle" font-family="sans-serif" fill="#555">{"abcdefgh"[c]}</text>' for c in range(8))
        o += "".join(f'<text x="10" y="{r * cell + cell / 2 + 4}" font-size="10" text-anchor="middle" font-family="sans-serif" fill="#555">{8 - r}</text>' for r in range(8))
    o += f'<rect x="20" y="0" width="{8 * cell}" height="{8 * cell}" fill="none" stroke="#333" stroke-width="1.5"/>'
    return f'<svg viewBox="0 0 {24 + 8 * cell} {8 * cell + 18}" style="width:100%;height:100%;display:block">{o}</svg>'

# 1. Kakuro puzzle book (pre-generated with a uniqueness-checking solver, see kakuro_round37.json)
def _kak_svg(p, sol=False):
    N = p["N"]; S = 60; W = {tuple(x) for x in p["W"]}; V = {(a, b): d for a, b, d in p["v"]}; clue = {}
    for (cells, k, d), s in zip(p["runs"], p["sums"]): clue.setdefault(tuple(k), {})[d] = s
    o = ""
    for r in range(N):
        for c in range(N):
            x, y = c * S, r * S
            if (r, c) in W:
                o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#fff" stroke="#495057" stroke-width="1.5"/>'
                if sol: o += f'<text x="{x + S / 2}" y="{y + S * .7}" font-size="30" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="var(--c)">{V[(r, c)]}</text>'
            else:
                o += f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#495057" stroke="#495057" stroke-width="1.5"/>'
                if (r, c) in clue:
                    o += f'<line x1="{x}" y1="{y}" x2="{x + S}" y2="{y + S}" stroke="#fff" stroke-width="1.5"/>'
                    q = clue[(r, c)]
                    if "a" in q: o += f'<text x="{x + S * .72}" y="{y + S * .4}" font-size="19" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#fff">{q["a"]}</text>'
                    if "d" in q: o += f'<text x="{x + S * .3}" y="{y + S * .88}" font-size="19" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="#fff">{q["d"]}</text>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def kakuro():
    P = _json.load(open(HERE / "kakuro_round37.json"))
    P = sorted(P, key=lambda p: len(p["W"]))[:40]; h = len(P) // 2
    allp = [(p, ("Easy" if i < h else "Medium") + f" · {len(p['W'])} squares") for i, p in enumerate(P)]
    intro = pg("Kakuro", f"{len(allp)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Kakuro is a crossword with numbers. Fill every white square with a digit from 1 to 9.<br>· The number above a diagonal is the total of the white squares to its <b>right</b> (across).<br>· The number below a diagonal is the total of the white squares <b>below</b> it (down).<br>· A digit can\'t be used twice in the same across or down run.<br>Every puzzle has exactly one solution, which was checked by computer.'
                + '<br><br><b>Tips</b><br>· Some totals can only be made one way. Two squares that add to 3 must be 1 and 2; to 17 must be 8 and 9. Three squares that add to 6 must be 1, 2 and 3; to 24 must be 7, 8 and 9.<br>· Where an across run and a down run cross, the digit must fit both: look for the digit they have in common.<br>· Work in pencil and note small candidate digits in the corners.</div>'
                + '<div class="lbl">Handy combinations</div>' + ltbl(["Squares", "Total", "Only possible digits"], ["14%", "14%", ""], [f"{a}|{b}|{c}" for a, b, c in [(2, 3, "1 2"), (2, 4, "1 3"), (2, 16, "7 9"), (2, 17, "8 9"), (3, 6, "1 2 3"), (3, 7, "1 2 4"), (3, 23, "6 8 9"), (3, 24, "7 8 9"), (4, 10, "1 2 3 4"), (4, 11, "1 2 3 5"), (4, 29, "5 7 8 9"), (4, 30, "6 7 8 9")]], 20).replace("|", "</td><td>")
                + '<div class="lbl">Progress</div>' + '<div style="display:grid;grid-template-columns:repeat(12,1fr);gap:4pt">' + "".join(f'<div style="border:.8pt solid #bbb;border-radius:3pt;height:20pt;font-size:8pt;color:#999;padding:2pt">{i + 1}</div>' for i in range(len(allp))) + '</div>')
    pages = [intro]
    for i in range(0, len(allp), 2):
        body = "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;margin-bottom:6pt"><div class="small" style="align-self:stretch;display:flex;justify-content:space-between"><b style="color:var(--c);font-size:11pt">Puzzle {j + 1}</b><span>{allp[j][1]} · Time: ______</span></div><div style="flex:1;min-height:0;aspect-ratio:1">{_kak_svg(allp[j][0])}</div></div>' for j in range(i, min(i + 2, len(allp))))
        pages.append(pg("Kakuro", f"Puzzles {i + 1}–{min(i + 2, len(allp))}", body))
    for i in range(0, len(allp), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(allp))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_kak_svg(allp[j][0], True)}</div></div>' for j in range(i, min(i + 6, len(allp)))) + '</div>'))
    return pages

# 2. Shapes & geometry worksheets
def _poly(n, cx, cy, R, rot=-90, col="none"):
    pts = " ".join(f"{cx + R * math.cos(math.radians(rot + 360 * k / n)):.1f},{cy + R * math.sin(math.radians(rot + 360 * k / n)):.1f}" for k in range(n))
    return f'<polygon points="{pts}" fill="{col}" stroke="#333" stroke-width="3" stroke-linejoin="round"/>'
def _shape(k, cx=50, cy=50, R=38, col="none"):
    st = f'fill="{col}" stroke="#333" stroke-width="3" stroke-linejoin="round"'
    if k == "circle": return f'<circle cx="{cx}" cy="{cy}" r="{R}" {st}/>'
    if k == "oval": return f'<ellipse cx="{cx}" cy="{cy}" rx="{R}" ry="{R * .62}" {st}/>'
    if k == "square": return f'<rect x="{cx - R * .78}" y="{cy - R * .78}" width="{R * 1.56}" height="{R * 1.56}" {st}/>'
    if k == "rectangle": return f'<rect x="{cx - R}" y="{cy - R * .55}" width="{R * 2}" height="{R * 1.1}" {st}/>'
    if k == "triangle": return _poly(3, cx, cy + R * .18, R * 1.05, col=col)
    if k == "isosceles": return f'<polygon points="{cx},{cy - R} {cx + R * .55},{cy + R * .8} {cx - R * .55},{cy + R * .8}" {st}/>'
    if k == "right triangle": return f'<polygon points="{cx - R * .8},{cy - R * .8} {cx - R * .8},{cy + R * .8} {cx + R * .8},{cy + R * .8}" {st}/>'
    if k == "pentagon": return _poly(5, cx, cy + 3, R, col=col)
    if k == "hexagon": return _poly(6, cx, cy, R, 0, col=col)
    if k == "octagon": return _poly(8, cx, cy, R, 22.5, col=col)
    if k == "rhombus": return f'<polygon points="{cx},{cy - R} {cx + R * .62},{cy} {cx},{cy + R} {cx - R * .62},{cy}" {st}/>'
    if k == "kite": return f'<polygon points="{cx},{cy - R} {cx + R * .6},{cy - R * .25} {cx},{cy + R} {cx - R * .6},{cy - R * .25}" {st}/>'
    if k == "parallelogram": return f'<polygon points="{cx - R * .5},{cy - R * .5} {cx + R},{cy - R * .5} {cx + R * .5},{cy + R * .5} {cx - R},{cy + R * .5}" {st}/>'
    if k == "trapezium": return f'<polygon points="{cx - R * .5},{cy - R * .5} {cx + R * .5},{cy - R * .5} {cx + R},{cy + R * .5} {cx - R},{cy + R * .5}" {st}/>'
    if k == "semicircle": return f'<path d="M{cx - R},{cy + R * .4} A{R},{R} 0 0 1 {cx + R},{cy + R * .4} Z" {st}/>'
    if k == "star":
        pts = " ".join(f"{cx + (R if j % 2 == 0 else R * .42) * math.cos(math.radians(-90 + 36 * j)):.1f},{cy + 4 + (R if j % 2 == 0 else R * .42) * math.sin(math.radians(-90 + 36 * j)):.1f}" for j in range(10))
        return f'<polygon points="{pts}" {st}/>'
    if k == "heart": return f'<path d="M{cx},{cy + R * .85} C{cx - R * 1.4},{cy - R * .1} {cx - R * .6},{cy - R * 1.1} {cx},{cy - R * .35} C{cx + R * .6},{cy - R * 1.1} {cx + R * 1.4},{cy - R * .1} {cx},{cy + R * .85} Z" {st}/>'
def _sv(inner, vb="0 0 100 100", h="100%"): return f'<svg viewBox="{vb}" style="width:100%;height:{h};display:block">{inner}</svg>'
def _solid(k):
    s = 'fill="none" stroke="#333" stroke-width="3" stroke-linejoin="round"'; d = 'fill="none" stroke="#333" stroke-width="2" stroke-dasharray="5 4"'
    if k == "cube": return f'<rect x="18" y="35" width="50" height="50" {s}/><polyline points="18,35 36,17 86,17 86,67 68,85" {s}/><line x1="68" y1="35" x2="86" y2="17" stroke="#333" stroke-width="3"/><polyline points="18,85 36,67 86,67" {d}/><line x1="36" y1="17" x2="36" y2="67" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/>'
    if k == "cuboid": return f'<rect x="8" y="42" width="66" height="42" {s}/><polyline points="8,42 26,24 92,24 92,66 74,84" {s}/><line x1="74" y1="42" x2="92" y2="24" stroke="#333" stroke-width="3"/><polyline points="8,84 26,66 92,66" {d}/><line x1="26" y1="24" x2="26" y2="66" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/>'
    if k == "cylinder": return f'<ellipse cx="50" cy="20" rx="30" ry="10" {s}/><path d="M20,80 A30,10 0 0 0 80,80" {s}/><path d="M20,80 A30,10 0 0 1 80,80" {d}/><line x1="20" y1="20" x2="20" y2="80" stroke="#333" stroke-width="3"/><line x1="80" y1="20" x2="80" y2="80" stroke="#333" stroke-width="3"/>'
    if k == "cone": return f'<path d="M20,80 A30,10 0 0 0 80,80" {s}/><path d="M20,80 A30,10 0 0 1 80,80" {d}/><polyline points="20,80 50,12 80,80" {s}/>'
    if k == "sphere": return f'<circle cx="50" cy="50" r="36" {s}/><path d="M14,50 A36,11 0 0 0 86,50" {s}/><path d="M14,50 A36,11 0 0 1 86,50" {d}/>'
    if k == "pyramid": return f'<polygon points="14,78 62,88 50,12" {s}/><polyline points="62,88 88,70 50,12" {s}/><polyline points="14,78 40,62 88,70" {d}/><line x1="40" y1="62" x2="50" y2="12" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/>'
    if k == "prism": return f'<polygon points="12,82 44,82 28,52" {s}/><polyline points="28,52 70,24 86,54 44,82" {s}/><line x1="86" y1="54" x2="54" y2="54" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/><line x1="12" y1="82" x2="54" y2="54" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/><line x1="54" y1="54" x2="70" y2="24" stroke="#333" stroke-width="2" stroke-dasharray="5 4"/>'
NAMES = {"triangle": "triangle", "isosceles": "triangle", "right triangle": "triangle"}
SIDES = {"circle": (0, 0), "oval": (0, 0), "square": (4, 4), "rectangle": (4, 4), "triangle": (3, 3), "right triangle": (3, 3), "isosceles": (3, 3), "pentagon": (5, 5), "hexagon": (6, 6), "octagon": (8, 8), "rhombus": (4, 4), "kite": (4, 4), "parallelogram": (4, 4), "trapezium": (4, 4), "semicircle": (2, 2), "star": (10, 10)}
def _wsh(title, n, inst, body):
    return pg(title, f"Sheet {n}", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Name: ______________________</span><span>Date: ____________</span><span>Score: ______</span></div>' + f'<div style="font-size:12pt;margin-bottom:8pt">{inst}</div>' + body)
def _grid(items, cols, rows, gap="8pt"): return f'<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr);gap:{gap}">' + "".join(items) + '</div>'
def _cellbox(svg, foot, num=None): return f'<div class="box" style="display:flex;flex-direction:column;min-height:0;padding:4pt 6pt">' + (f'<span class="small">{num}.</span>' if num else "") + f'<div style="flex:1;min-height:0">{svg}</div>{foot}</div>'
BL_ = '<div style="border-bottom:1.2pt solid #999;height:22pt"></div>'
def _poly_shape(rnd, w=7, h=6):
    while True:
        cells = set(); x0, y0 = rnd.randint(0, 2), rnd.randint(0, 2)
        for _ in range(rnd.randint(2, 3)):
            a, b = rnd.randint(0, w - 3), rnd.randint(0, h - 3); ww, hh = rnd.randint(2, w - a), rnd.randint(2, h - b)
            if cells and not any((x, y) in cells or (x + 1, y) in cells or (x - 1, y) in cells or (x, y + 1) in cells or (x, y - 1) in cells for x in range(a, a + ww) for y in range(b, b + hh)): continue
            cells |= {(x, y) for x in range(a, a + ww) for y in range(b, b + hh)}
        if 6 <= len(cells) <= 24:
            # no holes: every empty cell inside bbox reaches outside
            xs = [c[0] for c in cells]; ys = [c[1] for c in cells]; out = {(x, y) for x in range(-1, w + 1) for y in range(-1, h + 1)} - cells
            st = [(-1, -1)]; seen = {(-1, -1)}
            while st:
                x, y = st.pop()
                for q in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
                    if q in out and q not in seen: seen.add(q); st.append(q)
            if seen == out: return cells
def _per(cells): return sum(1 for x, y in cells for q in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)] if q not in cells)
def _gridsvg(cells, w=7, h=6, s=14, shade="var(--s)"):
    o = "".join(f'<rect x="{x * s}" y="{y * s}" width="{s}" height="{s}" fill="#fff" stroke="#ced4da" stroke-width=".8"/>' for x in range(w) for y in range(h))
    o += "".join(f'<rect x="{x * s}" y="{y * s}" width="{s}" height="{s}" fill="{shade}"/>' for x, y in cells)
    for x, y in cells:
        for (dx, dy), ln in zip([(1, 0), (-1, 0), (0, 1), (0, -1)], [(x + 1, y, x + 1, y + 1), (x, y, x, y + 1), (x, y + 1, x + 1, y + 1), (x, y, x + 1, y)]):
            if (x + dx, y + dy) not in cells: o += f'<line x1="{ln[0] * s}" y1="{ln[1] * s}" x2="{ln[2] * s}" y2="{ln[3] * s}" stroke="var(--c)" stroke-width="2.2" stroke-linecap="round"/>'
    return f'<svg viewBox="-2 -2 {w * s + 4} {h * s + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def shapes():
    rnd = _r.Random(3701); sheets = []; ans = []
    # 1 name the shapes
    ks = ["circle", "square", "triangle", "rectangle", "oval", "pentagon", "hexagon", "octagon", "rhombus", "star", "semicircle", "heart"]; rnd.shuffle(ks)
    sheets.append(_wsh("Name the shapes", 1, "Write the name of each shape on the line.", _grid([_cellbox(_sv(_shape(k)), BL_, i + 1) for i, k in enumerate(ks)], 3, 4))); ans.append([("rhombus (diamond)" if k == "rhombus" else k) for k in ks])
    # 2 sides and corners
    ks2 = ["triangle", "square", "pentagon", "hexagon", "rectangle", "octagon", "trapezium", "circle"]; rnd.shuffle(ks2)
    sheets.append(_wsh("Sides and corners", 2, "Count the straight sides and the corners (vertices) of each shape.", _grid([_cellbox(_sv(_shape(k)), '<div style="display:flex;gap:8pt;font-size:11pt;margin-top:3pt"><span>Sides: ____</span><span>Corners: ____</span></div>', i + 1) for i, k in enumerate(ks2)], 4, 2) + '<div class="box" style="flex:none;margin-top:8pt;font-size:11pt">Which shape has no straight sides and no corners? __________________ &nbsp; Which has the most sides? __________________</div>'))
    ans.append([f"{k}: {SIDES[k][0]} sides, {SIDES[k][1]} corners" for k in ks2] + ["circle; octagon"])
    # 3 colour by shape
    KEY = [("circle", "red"), ("square", "blue"), ("triangle", "yellow"), ("rectangle", "green"), ("star", "orange")]; items = []; cnt = {k: 0 for k, _ in KEY}
    for r_ in range(6):
        for c_ in range(7):
            k = rnd.choice(KEY)[0]; cnt[k] += 1; R = rnd.uniform(5, 6.4); cx = 8 + c_ * 14 + rnd.uniform(-1.5, 1.5); cy = 8 + r_ * 14 + rnd.uniform(-1.5, 1.5)
            items.append(_shape(k, cx, cy, R).replace('stroke-width="3"', 'stroke-width="1"'))
    keyh = '<div style="display:flex;gap:10pt;flex-wrap:wrap;font-size:11pt;margin-bottom:6pt">' + "".join(f'<span style="display:flex;align-items:center;gap:3pt"><span style="width:22pt;height:22pt">{_sv(_shape(k))}</span>{c}</span>' for k, c in KEY) + '</div>'
    sheets.append(_wsh("Colour by shape", 3, "Colour each shape using the key. Then count them.", keyh + f'<div style="flex:1;min-height:0">{_sv("".join(items), "0 0 98 84")}</div>' + '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:6pt;margin-top:6pt;font-size:11pt">' + "".join(f'<div class="box">{k.capitalize()}s: ____</div>' for k, _ in KEY) + '</div>'))
    ans.append([f"{k}s: {cnt[k]}" for k, _ in KEY])
    # 4 lines of symmetry
    SY = [("square", 4), ("rectangle", 2), ("triangle", 3), ("isosceles", 1), ("kite", 1), ("pentagon", 5), ("hexagon", 6), ("parallelogram", 0), ("rhombus", 2)]; rnd.shuffle(SY)
    sheets.append(_wsh("Lines of symmetry", 4, "Draw all the lines of symmetry on each shape with a ruler. Write how many there are.", _grid([_cellbox(_sv(_shape(k)), '<div style="font-size:11pt">Lines of symmetry: ____</div>', i + 1) for i, (k, n) in enumerate(SY)], 3, 3)))
    ans.append([f"{'isosceles triangle' if k == 'isosceles' else ('equilateral triangle' if k == 'triangle' else ('regular ' + k if k in ('pentagon', 'hexagon') else k))}: {n}" for k, n in SY])
    # 5-6 finish the symmetric picture
    for sn in (5, 6):
        grids = []; full = []
        for g in range(2):
            W2, H = 6, 10; L = set()
            while len(L) < 22:
                x, y = rnd.randint(0, W2 - 1), rnd.randint(0, H - 1); L.add((x, y))
            fullc = L | {(2 * W2 - 1 - x, y) for x, y in L}; full.append(fullc)
            o = "".join(f'<rect x="{x * 10}" y="{y * 10}" width="10" height="10" fill="{"var(--c)" if (x, y) in L else "#fff"}" stroke="#adb5bd" stroke-width=".5"/>' for x in range(2 * W2) for y in range(H))
            o += f'<line x1="{W2 * 10}" y1="-3" x2="{W2 * 10}" y2="{H * 10 + 3}" stroke="#e03131" stroke-width="1.6" stroke-dasharray="3 2"/>'
            grids.append(f'<div style="flex:1;min-height:0;display:flex;justify-content:center">{_sv(o, "-1 -4 122 108")}</div>')
        sheets.append(_wsh("Finish the picture", sn, "The dashed red line is a mirror line. Colour squares on the right so the picture is the same on both sides.", '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:12pt">' + "".join(grids) + '</div>'))
        ans.append(full)
    # 7 3D shapes
    SO = [("cube", 6, 12, 8), ("cuboid", 6, 12, 8), ("cylinder", 3, 2, 0), ("cone", 2, 1, 1), ("sphere", 1, 0, 0), ("pyramid", 5, 8, 5), ("prism", 5, 9, 6)]; ord_ = SO[:]; rnd.shuffle(ord_)
    sheets.append(_wsh("3D shapes", 7, "Write the name of each 3D shape. Then fill in the table for the cube, the square-based pyramid and the triangular prism.",
                       _grid([_cellbox(_sv(_solid(k)), BL_, i + 1) for i, (k, *_x) in enumerate(ord_)] + ['<div class="box small" style="display:flex;align-items:center">Word bank: cube, cuboid, cylinder, cone, sphere, square-based pyramid, triangular prism</div>'], 4, 2)
                       + '<div style="margin-top:8pt">' + ltbl(["Shape", "Faces", "Edges", "Vertices (corners)"], ["34%", "", "", ""], ["Cube", "Square-based pyramid", "Triangular prism"], 26) + '</div>'))
    nm = {"pyramid": "square-based pyramid", "prism": "triangular prism"}
    ans.append([nm.get(k, k) for k, *_x in ord_] + ["Cube: 6 faces, 12 edges, 8 vertices", "Square-based pyramid: 5, 8, 5", "Triangular prism: 5, 9, 6"])
    # 8 angles
    AN = [rnd.choice([30, 45, 60, 90, 90, 120, 135, 150, 20, 75, 105, 90]) for _ in range(12)]
    def ang(a, rot):
        x0, y0 = 22, 72; L = 62; r1 = math.radians(-rot); r2 = math.radians(-(rot + a))
        o = f'<line x1="{x0}" y1="{y0}" x2="{x0 + L * math.cos(r1):.1f}" y2="{y0 + L * math.sin(r1):.1f}" stroke="#333" stroke-width="3" stroke-linecap="round"/><line x1="{x0}" y1="{y0}" x2="{x0 + L * math.cos(r2):.1f}" y2="{y0 + L * math.sin(r2):.1f}" stroke="#333" stroke-width="3" stroke-linecap="round"/>'
        return o + f'<circle cx="{x0}" cy="{y0}" r="3" fill="#333"/>'
    rots = [rnd.choice([0, 0, 10, 20, -10]) for _ in AN]
    sheets.append(_wsh("Right angles", 8, "Is each angle less than a right angle (acute), a right angle, or more than a right angle (obtuse)? Tip: use the corner of a piece of paper to check.",
                       _grid([_cellbox(_sv(ang(a, rt), "0 -10 100 100"), '<div style="font-size:10pt">acute &nbsp;/ &nbsp;right &nbsp;/ &nbsp;obtuse</div>', i + 1) for i, (a, rt) in enumerate(zip(AN, rots))], 4, 3)))
    ans.append(["acute" if a < 90 else ("right" if a == 90 else "obtuse") for a in AN])
    # 9-10 perimeter and area
    for sn, what in ((9, "perimeter"), (10, "area")):
        cs = [_poly_shape(rnd) for _ in range(6)]
        inst = "Each square is 1 cm long. Count the edges around the outside of each shape to find its perimeter." if what == "perimeter" else "Each square is 1 square centimetre (1 cm²). Count the squares to find the area of each shape."
        sheets.append(_wsh("Perimeter" if what == "perimeter" else "Area", sn, inst, _grid([_cellbox(_gridsvg(c), f'<div style="font-size:11pt;margin-top:3pt">{"Perimeter" if what == "perimeter" else "Area"} = ______ {"cm" if what == "perimeter" else "cm²"}</div>', i + 1) for i, c in enumerate(cs)], 2, 3)))
        ans.append([f"{_per(c)} cm" if what == "perimeter" else f"{len(c)} cm²" for c in cs])
    # 11 patterns
    PK = ["circle", "square", "triangle", "star", "heart", "hexagon"]; rows_ = []; pa = []; used_ = set()
    for i in range(8):
        while True:
            unit = rnd.sample(PK, [2, 3, 3, 3, 2, 3][i]) if i < 6 else (lambda a, b: [a, a, b] if i == 6 else [a, b, b])(*rnd.sample(PK, 2))
            if tuple(unit) not in used_: used_.add(tuple(unit)); break
        seq = (unit * 5)[:9]; miss = rnd.choice([6, 7, 8]); pa.append(seq[miss])
        cells = "".join(f'<div style="flex:1;border:{"1.6pt dashed var(--c)" if j == miss else ".6pt solid #dee2e6"};border-radius:4pt;aspect-ratio:1;max-height:100%">' + ("" if j == miss else _sv(_shape(seq[j], R=34))) + '</div>' for j in range(9))
        rows_.append(f'<div style="flex:1;min-height:0;display:flex;gap:4pt;align-items:center"><span class="small" style="width:14pt">{i + 1}.</span>{cells}</div>')
    sheets.append(_wsh("Shape patterns", 11, "Look at each pattern. Draw the missing shape in the dashed box.", '<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:6pt">' + "".join(rows_) + '</div>')); ans.append(pa)
    # 12 dot grid drawing
    dots = "".join(f'<circle cx="{x * 10}" cy="{y * 10}" r="1.1" fill="#555"/>' for x in range(15) for y in range(15))
    tasks = ["a square with sides 3 dots apart", "a rectangle that is not a square", "a triangle with a right angle", "a shape with 5 sides (a pentagon)", "a shape with 6 sides (a hexagon)", "a shape with exactly 1 line of symmetry"]
    sheets.append(_wsh("Draw it on the dots", 12, "Use a ruler and join the dots to draw each shape. Draw them anywhere on the grid and number them.", items_ := ('<div class="box" style="flex:none;font-size:11pt;line-height:1.7">' + "".join(f"{i + 1}. Draw {t}.<br>" for i, t in enumerate(tasks)) + '</div><div style="flex:1;min-height:0;margin-top:8pt">' + _sv(dots, "-5 -5 150 150") + '</div>')))
    ans.append(["Answers will vary. Check each shape has the right number of sides and corners."])
    # 13 shape hunt
    sheets.append(_wsh("Shape hunt", 13, "Look around your home or classroom. Find something that is each shape and draw or write it.",
                       ltbl(["Shape", "Something this shape", "Draw it"], ["22%", "38%", ""], ["Circle", "Square", "Rectangle", "Triangle", "Cube", "Cuboid", "Cylinder", "Sphere", "Cone"], 48, True)))
    ans.append(["Answers will vary (for example: a clock, a window, a door, a slice of sandwich, a dice, a cereal box, a tin, a ball, an ice cream cone)."])
    intro = pg("Shapes & Geometry", "13 worksheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>13 worksheets for ages about 5 to 9: naming 2D shapes, counting sides and corners, colour by shape, lines of symmetry, finishing symmetric pictures, 3D shapes with faces, edges and vertices, right angles, perimeter, area, shape patterns, drawing on a dot grid and a shape hunt, followed by answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Have a ruler, pencil and coloured pencils ready.<br>· Real objects help: hold up a tin, a box or a ball when doing the 3D shapes page.<br>· Use the corner of a sheet of paper as a right-angle checker.<br>· Do one sheet a day and tick it off below.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, t in enumerate(["Name the shapes", "Sides and corners", "Colour by shape", "Lines of symmetry", "Finish the picture", "Finish the picture", "3D shapes", "Right angles", "Perimeter", "Area", "Shape patterns", "Draw it on the dots", "Shape hunt"])], 24, True).replace("|", "</td><td>"))
    def mini(cells): return f'<div style="height:60pt;display:inline-block;width:72pt;margin-right:6pt">' + _sv("".join(f'<rect x="{x * 10}" y="{y * 10}" width="10" height="10" fill="{"var(--c)" if (x, y) in cells else "#fff"}" stroke="#adb5bd" stroke-width=".5"/>' for x in range(12) for y in range(10)), "0 0 120 100") + '</div>'
    keys = []
    for i in range(0, 13, 7):
        bx = []
        for j in range(i, min(i + 7, 13)):
            body = "".join(mini(c) for c in ans[j]) if j in (4, 5) else '<div style="font-size:9.5pt;line-height:1.5;margin-top:3pt">' + "; ".join(f'<span class="small">{k + 1}.</span> {x}' for k, x in enumerate(ans[j])) + '</div>'
            bx.append(f'<div class="box" style="margin-bottom:6pt"><b style="color:var(--c)">Sheet {j + 1}</b>{body}</div>')
        keys.append(pg("Answers", f"Sheets {i + 1}–{min(i + 7, 13)}", "".join(bx)))
    return [intro] + sheets + keys + [cert("SHAPE EXPERT", "Brilliant!", "for finishing all 13 shapes and geometry sheets")]

# 3. Pub quiz host pack
QZ = [("General knowledge", [("How many sides does a hexagon have?", "6"), ("What is the capital city of Australia?", "Canberra"), ("Which planet is known as the Red Planet?", "Mars"), ("How many minutes are there in a day?", "1,440"),
                              ("In which country is the ancient city of Machu Picchu?", "Peru"), ("What is the largest ocean on Earth?", "The Pacific"), ("Who painted the Mona Lisa?", "Leonardo da Vinci"), ("What is the chemical symbol for gold?", "Au"),
                              ("How many players does each team have on the pitch in a football (soccer) match?", "11"), ("At how many degrees Fahrenheit does water freeze?", "32 °F")]),
      ("Science & nature", [("Which gas do plants take in from the air to make food?", "Carbon dioxide"), ("What is the hardest natural substance?", "Diamond"), ("How many bones are there in an adult human body?", "206"), ("What is the largest planet in our solar system?", "Jupiter"),
                             ("What is H₂O better known as?", "Water"), ("What is the largest mammal?", "The blue whale"), ("How many legs does a spider have?", "8"), ("What force pulls objects towards the Earth?", "Gravity"),
                             ("What is the closest star to Earth?", "The Sun"), ("What do bees collect from flowers to make honey?", "Nectar")]),
      ("Geography", [("What is the capital city of Canada?", "Ottawa"), ("Which is the largest hot desert in the world?", "The Sahara"), ("How many continents are there?", "7"), ("Which European country is shaped like a boot?", "Italy"),
                      ("What is the capital city of Japan?", "Tokyo"), ("In which city is the Eiffel Tower?", "Paris"), ("What is the smallest country in the world?", "Vatican City"), ("Mount Everest sits on the border of Nepal and which other country?", "China"),
                      ("Which ocean lies between Africa and Australia?", "The Indian Ocean"), ("Through which country does most of the Amazon river flow?", "Brazil")])]
def _teamsheet(half=False):
    h = 17 if half else 30
    t = ('<div style="display:flex;gap:10pt;font-size:11pt;margin-bottom:5pt"><div style="flex:2">Team: ____________________</div><div style="flex:1">Round: ______</div><div style="flex:1;display:flex;align-items:center;gap:4pt">Joker <span style="width:13pt;height:13pt;border:1.2pt solid #999;border-radius:3pt;display:inline-block"></span></div></div>'
         + '<table><tr><th style="width:8%">#</th><th>Answer</th><th style="width:14%">Points</th></tr>' + "".join(f"<tr style='height:{h}pt'><td>{i + 1}</td><td></td><td></td></tr>" for i in range(10)) + "<tr style='height:" + str(h) + "pt'><td></td><td style='text-align:right'><b>Round total</b></td><td></td></tr></table>")
    return t
def pubquiz():
    cover = pg("Pub Quiz Host Pack", "Everything to run a quiz night", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>A planner, a checklist, question sheets for the host, team answer sheets (full page and two to a page), picture and music round sheets, a scoreboard for up to 20 teams, a tie-breaker sheet, an entry and prizes tracker, and three ready-made rounds of questions with answers to get you started.'
                + '<br><br><b>Running order that works</b><br>· 6 to 8 rounds of 10 questions, about 1½–2 hours with a break.<br>· Teams of up to 6. Each team may play a joker on one round to double those points (hand it in before the round starts).<br>· Read each question twice. Collect answer sheets after each round, swap them between teams to mark, or mark them yourself.<br>· Read the scores out at the break and before the last round to keep it exciting.</div>'
                + '<div class="lbl">Quiz night checklist</div><div class="cols"><div>' + items(["Venue booked and date set", "Rounds and questions written", "Answers double-checked", "Picture round printed", "Music clips ready and tested", "Microphone or speaker", "Pens for every team"]) + '</div><div>' + items(["Answer sheets printed (one per team per round)", "Scoreboard printed or on a screen", "Prizes bought", "Float / card reader for entry fees", "Tie-breaker question ready", "Timer or phone", "Thank-you notes for helpers"]) + '</div></div>')
    plan = pg("Quiz planner", "Pub Quiz Host Pack", two(lab("Date and time", 1) + lab("Venue", 1) + lab("Host", 1), lab("Entry fee and team size", 1) + lab("Prizes", 1) + lab("Charity / cause (if any)", 1))
               + '<div class="lbl">Rounds</div>' + ltbl(["Round", "Theme", "Type (normal / picture / music)", "Questions", "Points each", "Ready?"], ["9%", "", "24%", "12%", "12%", "10%"], [str(i + 1) for i in range(8)] + ["Break", "Tie-breaker"], 26) + fill("Notes"))
    host = pg("Host question sheet", "Round ____ · Theme ____________________", ft('<table><tr><th style="width:6%">#</th><th style="width:56%">Question</th><th>Answer</th><th style="width:9%">Points</th></tr>' + "".join(f"<tr><td>{i + 1}</td><td></td><td></td><td></td></tr>" for i in range(10)) + '</table>').replace("<tr><td>", "<tr style='height:40pt'><td>") + note("Tip: write the answers in a different colour and check any facts you are unsure of before the night."))
    team = pg("Team answer sheet", "Pub Quiz", _teamsheet() + fill("Scrap paper / working out"))
    half = pg("Team answer sheets", "Two to a page: cut along the line", _teamsheet(True) + '<div style="border-top:1.2pt dashed #999;margin:12pt 0 10pt;position:relative"><span class="small" style="position:absolute;right:0;top:-12pt">✂ cut here</span></div>' + _teamsheet(True))
    pic = pg("Picture round", "Team: ____________________", '<div style="flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);gap:6pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-between;padding:4pt"><span class="small">{i + 1}</span><div style="border-bottom:1pt solid #bbb;height:16pt"></div></div>' for i in range(12)) + '</div>' + note("Host: paste or print a picture in each box (famous faces, logos, landmarks, flags, film stills, close-ups). Teams write the answer on the line."))
    mus = pg("Music round", "Team: ____________________", ft('<table><tr><th style="width:6%">#</th><th>Song title</th><th>Artist</th><th style="width:9%">Points</th></tr>' + "".join(f"<tr><td>{i + 1}</td><td></td><td></td><td></td></tr>" for i in range(12)) + "</table>") + note("Usually one point for the song and one for the artist. Play about 15–20 seconds of each track."))
    sc = pg("Scoreboard", "Pub Quiz", ft(tbl(["Team"] + [f"R{i + 1}" for i in range(8)] + ["Joker round", "Total", "Place"], ["22%"] + [""] * 8 + ["10%", "8%", "7%"], 20, 20)))
    tie = pg("Tie-breaker", "Closest answer wins", '<div class="box" style="flex:none;font-size:12pt"><b>Question</b>' + lines(2) + '<b>Correct answer</b>' + lines(1) + '</div><div class="lbl">Answers</div>'
              + ltbl(["Team", "Their answer", "Difference from correct answer", "Place"], ["30%", "22%", "", "12%"], [""] * 8, 30) + '<div class="box" style="margin-top:8pt;font-size:11pt;flex:none"><b>Spare tie-breakers</b> (number answers work best)<br>· How many keys are there on a standard piano? <i>88</i><br>· How many days are there in a leap year? <i>366</i><br>· How many squares are there on a chessboard (8 × 8)? <i>64</i></div>' + fill("Notes"))
    ent = pg("Entry & prizes", "Pub Quiz", '<div class="lbl">Teams</div>' + ft(tbl(["Team name", "Captain", "Players", "Paid", "Table"], ["30%", "26%", "12%", "14%", ""], 20, 20)) + '<div class="lbl">Money</div>' + ltbl(["", "Amount"], ["60%", ""], ["Entry fees collected", "Raffle / extras", "Prizes and costs", "Left over / for charity"], 22))
    sample = []
    for k, (rt, qs) in enumerate(QZ):
        sample.append(pg(f"Round {k + 1}: {rt}", "Ready-made questions", '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around;font-size:13pt">' + "".join(f'<div style="border-bottom:.7pt solid #ddd;padding:6pt 0"><b style="color:var(--c)">{i + 1}.</b> {q}</div>' for i, (q, a) in enumerate(qs)) + '</div>'))
    keyp = pg("Answers", "Ready-made rounds", "".join(f'<div class="box" style="margin-bottom:6pt"><b style="color:var(--c)">Round {k + 1}: {rt}</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:1pt 14pt;margin-top:4pt;font-size:10pt">' + "".join(f'<span><span class="small">{i + 1}.</span> {a}</span>' for i, (q, a) in enumerate(qs)) + '</div></div>' for k, (rt, qs) in enumerate(QZ)) + note("Facts were correct at the time of writing. It is always worth double-checking before the night."))
    return [cover, plan, host, team, half, pic, mus, sc, tie, ent] + sample + [keyp]

# 4. Chess score sheets & training log
def _scoretbl(a, b):
    return '<table style="flex:1"><tr><th style="width:12%">#</th><th>White</th><th>Black</th></tr>' + "".join(f"<tr><td>{i}</td><td></td><td></td></tr>" for i in range(a, b + 1)) + '</table>'
def _gamehead():
    f = lambda t, w: f'<div style="flex:{w};border-bottom:.8pt solid #bbb;font-size:8pt;color:#777;padding-top:10pt">{t}</div>'
    return ('<div style="display:flex;gap:8pt">' + f("Event", 3) + f("Date", 1.4) + f("Round", 1) + f("Board", 1) + '</div><div style="display:flex;gap:8pt">' + f("White", 3) + f("Rating", 1) + f("Black", 3) + f("Rating", 1) + '</div>'
            + '<div style="display:flex;gap:8pt;margin-bottom:6pt">' + f("Opening", 4) + f("Time control", 2) + f("Result  1-0 / 0-1 / ½-½", 2.5) + '</div>')
def chess():
    sheet = pg("Chess score sheet", "Moves 1–60", _gamehead() + '<div class="cols" style="flex:1;min-height:0">' + f'<div style="display:flex;flex-direction:column">{_scoretbl(1, 30)}</div><div style="display:flex;flex-direction:column">{_scoretbl(31, 60)}</div></div>' + '<div style="display:flex;gap:30pt;margin-top:6pt" class="small"><span style="flex:1;border-top:1pt solid #999;padding-top:2pt">White signature</span><span style="flex:1;border-top:1pt solid #999;padding-top:2pt">Black signature</span></div>')
    cont = pg("Chess score sheet", "Moves 61–120 (continued)", '<div style="display:flex;gap:8pt;margin-bottom:6pt;font-size:9pt"><span style="flex:1">White: ________________</span><span style="flex:1">Black: ________________</span></div><div class="cols" style="flex:1;min-height:0">' + f'<div style="display:flex;flex-direction:column">{_scoretbl(61, 90)}</div><div style="display:flex;flex-direction:column">{_scoretbl(91, 120)}</div></div>')
    PC = [("K", "King"), ("Q", "Queen"), ("R", "Rook"), ("B", "Bishop"), ("N", "Knight"), ("(none)", "Pawn")]
    SYM = [("x", "captures (Nxe5 = knight takes on e5)"), ("+", "check"), ("#", "checkmate"), ("O-O", "castles kingside"), ("O-O-O", "castles queenside"), ("e8=Q", "pawn promotes to a queen"), ("exd6 e.p.", "en passant capture"), ("!  /  ?", "good move  /  mistake"), ("!!  /  ??", "brilliant move  /  blunder"), ("1-0  0-1  ½-½", "White wins, Black wins, draw")]
    guide = pg("How to write moves", "Algebraic notation", '<div class="cols" style="flex:none"><div style="height:180pt">' + _board() + '</div><div style="font-size:11pt;line-height:1.6">Each square has a name: a letter for the column (file, a–h from White\'s left) and a number for the row (rank, 1–8 from White\'s side).<br><br>Write the piece letter and the square it moves to: <b>Nf3</b> means a knight moves to f3. Pawn moves have no letter: <b>e4</b>.<br><br>If two of the same piece could move there, add the file or rank they come from: <b>Nbd2</b>, <b>R1e2</b>.</div></div>'
                  + '<div class="cols" style="margin-top:8pt"><div><div class="lbl">Pieces</div>' + ltbl(["Letter", "Piece"], ["30%", ""], [f"{a}</td><td>{b}" for a, b in PC], 22) + '</div><div><div class="lbl">Symbols</div>' + ltbl(["Write", "Means"], ["30%", ""], [f"{a}</td><td>{b}" for a, b in SYM], 20) + '</div></div>'
                  + '<div class="box" style="margin-top:8pt;font-size:11pt;flex:none"><b>Example game start</b><br>1. e4 e5 &nbsp; 2. Nf3 Nc6 &nbsp; 3. Bb5 a6 &nbsp; 4. Ba4 Nf6 &nbsp; 5. O-O Be7</div>')
    review = pg("Game review", "Learn from every game", two(lab("Opponent / event", 1) + lab("Opening", 1), lab("Result and colour", 1) + lab("Date", 1))
                + '<div class="lbl">Key moments</div>' + ltbl(["Move", "What happened", "Better was", "Why"], ["10%", "34%", "20%", ""], [""] * 6, 26)
                + '<div class="cols" style="margin-top:6pt;flex:1;min-height:0"><div style="display:flex;flex-direction:column"><div class="lbl">Critical position</div><div style="flex:1;min-height:0">' + _board() + '</div></div><div style="display:flex;flex-direction:column">' + lab("What I did well", 3) + lab("My biggest mistake", 3) + lab("Lesson to remember", 3) + '</div></div>')
    diags = pg("Position diagrams", "Draw positions to study", '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt">' + "".join(f'<div style="display:flex;flex-direction:column;min-height:0"><div style="flex:1;min-height:0">{_board()}</div><div class="small" style="display:flex;gap:8pt;margin-top:2pt"><span style="flex:1;border-bottom:.8pt solid #bbb">Source / game</span><span>White ○ Black ○ to play</span></div></div>' for _ in range(6)) + '</div>')
    tac = pg("Tactics log", "Puzzles and exercises", ft(tbl(["Date", "Source / book / site", "Theme", "Solved?", "Time", "Notes"], ["11%", "26%", "17%", "10%", "9%", ""], 26, 20)) + note("Themes: fork, pin, skewer, discovered attack, double check, deflection, decoy, overloading, back-rank mate, zwischenzug, removing the defender."))
    rep = pg("Opening repertoire", "What I play", '<div class="cols" style="flex:1;min-height:0">' + "".join(f'<div style="display:flex;flex-direction:column">{fbox(t, 40)}</div>' for t in ["As White", "As Black against 1. e4"]) + '</div><div class="cols" style="flex:1;min-height:0">' + "".join(f'<div style="display:flex;flex-direction:column">{fbox(t, 40)}</div>' for t in ["As Black against 1. d4", "Against other first moves"]) + '</div>')
    tour = pg("Tournament log", "Rated and club games", ft(tbl(["Date", "Event", "Rd", "Colour", "Opponent", "Rating", "Result", "Points"], ["11%", "20%", "6%", "9%", "", "10%", "9%", "9%"], 28, 20)))
    rat = pg("Rating tracker", "Progress over time", '<div style="flex:1;min-height:0;display:flex;flex-direction:column"><div class="lbl">Rating graph: write your ratings up the side and dates along the bottom</div><div style="flex:1;min-height:0">'
             + _sv("".join(f'<line x1="{x * 10}" y1="0" x2="{x * 10}" y2="100" stroke="#dee2e6" stroke-width=".5"/>' for x in range(21)) + "".join(f'<line x1="0" y1="{y * 10}" x2="200" y2="{y * 10}" stroke="#dee2e6" stroke-width=".5"/>' for y in range(11)) + '<rect x="0" y="0" width="200" height="100" fill="none" stroke="#868e96" stroke-width="1"/>', "-2 -2 204 104") + '</div></div>'
             + '<div class="lbl">Ratings</div>' + ltbl(["Date", "Rating (FIDE / national / club / online)", "Change", "Notes"], ["14%", "36%", "12%", ""], [""] * 10, 20))
    plan = pg("Weekly training plan", "Week of ______________", ltbl(["Day", "Tactics", "Openings", "Endgames", "Play / games", "Review", "Minutes"], ["13%", "", "", "", "", "", "11%"], WD, 46) + lab("This week's goal", 2) + '<div class="lbl">Endgames to know</div><div class="cols"><div>' + items(["King and queen vs king", "King and rook vs king", "King and pawn vs king (opposition)", "The square of the pawn", "Two bishops mate"]) + '</div><div>' + items(["Lucena position", "Philidor position", "Rook behind a passed pawn", "Queen vs pawn on the 7th", "Bishop and knight mate (advanced)"]) + '</div></div>')
    cover = pg("Chess Score Sheets & Training Log", "Record, review, improve", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>A score sheet for 60 moves with a continuation sheet to 120, a guide to algebraic notation, a game review sheet, six blank position diagrams, a tactics log, an opening repertoire page, a tournament log, a rating tracker and graph, and a weekly training plan with an endgame checklist.'
                 + '<br><br><b>How to use it</b><br>· Print a stack of score sheets for club nights and tournaments.<br>· Review every game the same day while it is fresh: one key moment is enough.<br>· Little and often beats long sessions: 20 minutes of tactics a day adds up quickly.</div>' + '<div class="lbl">Goals</div>' + ltbl(["Goal", "By when", "Done"], ["", "20%", "12%"], ["", "", "", ""], 30) + fill("Notes"))
    return [cover, guide, sheet, cont, review, diags, tac, rep, tour, rat, plan]

# 5. Quilt planner
def _sqgrid(w, h, bold=0):
    o = "".join(f'<line x1="{x * 10}" y1="0" x2="{x * 10}" y2="{h * 10}" stroke="{"#868e96" if bold and x % bold == 0 else "#ced4da"}" stroke-width="{1 if bold and x % bold == 0 else .5}"/>' for x in range(w + 1))
    o += "".join(f'<line x1="0" y1="{y * 10}" x2="{w * 10}" y2="{y * 10}" stroke="{"#868e96" if bold and y % bold == 0 else "#ced4da"}" stroke-width="{1 if bold and y % bold == 0 else .5}"/>' for y in range(h + 1))
    return _sv(o, f"-1 -1 {w * 10 + 2} {h * 10 + 2}")
def quilt():
    cover = pg("Quilt Planner", "Plan, cut, piece and finish", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>A project overview, a quilt maths sheet (sizes, blocks, backing and binding), a layout grid, block design grids, fabric requirements, a cutting list, a progress checklist, a fabric stash inventory, a time and cost log, quilt labels and a page for ideas.'
                 + '<br><br><b>Tips</b><br>· Print one set per quilt and keep it with the fabric.<br>· Pre-wash (or don\'t) consistently, and buy a little extra of every fabric for mistakes.<br>· Measures are in inches as most quilting rulers and patterns use them; 1 inch = 2.54 cm.</div>'
                 + '<div class="lbl">My quilts</div>' + ltbl(["Quilt", "For", "Started", "Finished"], ["", "26%", "15%", "15%"], [""] * 8, 30, True))
    ov = pg("Project overview", "Quilt Planner", two(lab("Quilt name", 1) + lab("Made for", 1) + lab("Pattern / source", 1) + lab("Start date / deadline", 1), lab("Finished size (width × length)", 1) + lab("Block size and number of blocks", 1) + lab("Layout (blocks across × down)", 1) + lab("Sashing / borders", 1))
             + '<div class="lbl">Colour palette: paste fabric swatches or colour in</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6pt">' + "".join('<div style="height:54pt;border:.8pt solid #bbb;border-radius:4pt"></div>' for _ in range(6)) + '</div>'
             + two(lab("Batting", 1) + lab("Backing fabric", 1), lab("Binding fabric", 1) + lab("Quilting design (in the ditch, free motion, hand...)", 1)) + fill("Notes and inspiration"))
    SZ = [("Baby / cot", "36 × 52"), ("Lap / throw", "50 × 65"), ("Single / twin", "68 × 90"), ("Double / full", "84 × 90"), ("Queen", "90 × 100"), ("King", "105 × 100")]
    maths = pg("Quilt maths", "Sizes, backing and binding", '<div class="cols"><div><div class="lbl">Typical finished sizes (inches)</div>' + ltbl(["Quilt", "Width × length"], ["50%", ""], [f"{a}</td><td>{b}" for a, b in SZ], 22) + note("Sizes vary by pattern and bed. Measure the bed and add the drop you want on each side.") + '</div><div><div class="lbl">Cutting sizes (with ¼ inch seams)</div>'
             + ltbl(["Piece", "Cut size"], ["55%", ""], ["Square</td><td>finished size + ½ in", "Half-square triangles (2 at a time)</td><td>finished size + ⅞ in", "Quarter-square triangles (4 at a time)</td><td>finished size + 1¼ in", "Strips</td><td>finished width + ½ in", "Binding strips</td><td>usually 2¼–2½ in wide"], 22) + '</div></div>'
             + '<div class="lbl">Work it out</div>' + ltbl(["", "How", "My quilt"], ["24%", "50%", ""], ["Blocks across</td><td>(quilt width − borders) ÷ finished block size", "Blocks down</td><td>(quilt length − borders) ÷ finished block size", "Total blocks</td><td>blocks across × blocks down", "Backing size</td><td>quilt size + 4 in on every side (8 in each way)", "Backing widths</td><td>backing width ÷ usable fabric width (about 40 in), round up", "Batting size</td><td>same as the backing", "Binding length</td><td>(2 × width) + (2 × length) + 12 in", "Binding strips</td><td>binding length ÷ 40 in, round up"], 26)
             + '<div class="box" style="margin-top:8pt;font-size:10.5pt;flex:none"><b>Example:</b> a 50 × 65 in throw needs about (100 + 130 + 12) = 242 in of binding, so 242 ÷ 40 = 6.05, which rounds up to 7 strips. Its backing is 58 × 73 in, so two 40 in widths sewn together.</div>')
    lay = pg("Layout grid", "1 square = ______ in", '<div style="flex:1;min-height:0">' + _sqgrid(36, 48, 6) + '</div>')
    blocks = pg("Block designs", "8 × 8 grids", '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10pt 14pt">' + "".join(f'<div style="display:flex;flex-direction:column;min-height:0"><div style="flex:1;min-height:0;display:flex;justify-content:center">{_sqgrid(8, 8, 4)}</div><div class="small" style="display:flex;gap:6pt;margin-top:3pt"><span style="flex:2;border-bottom:.8pt solid #bbb">Block name</span><span style="flex:1;border-bottom:.8pt solid #bbb">Size</span><span style="flex:1;border-bottom:.8pt solid #bbb">How many</span></div></div>' for _ in range(4)) + '</div>')
    blocks6 = pg("Block designs", "6 × 6 grids", '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:10pt 14pt">' + "".join(f'<div style="display:flex;flex-direction:column;min-height:0"><div style="flex:1;min-height:0;display:flex;justify-content:center">{_sqgrid(6, 6, 3)}</div><div class="small" style="display:flex;gap:6pt;margin-top:3pt"><span style="flex:2;border-bottom:.8pt solid #bbb">Block name</span><span style="flex:1;border-bottom:.8pt solid #bbb">How many</span></div></div>' for _ in range(6)) + '</div>')
    fab = pg("Fabric requirements", "Quilt Planner", ft('<table><tr><th style="width:10%">Swatch</th><th>Fabric / colour</th><th style="width:20%">Used for</th><th style="width:13%">Amount needed</th><th style="width:11%">Have</th><th style="width:11%">To buy</th><th style="width:9%">Cost</th></tr>' + "<tr style='height:38pt'><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>" * 14 + "</table>"))
    cut = pg("Cutting list", "Quilt Planner", ft(tbl(["Fabric", "Shape", "Cut size", "Quantity", "From strips of", "Cut ✓"], ["22%", "16%", "15%", "11%", "", "10%"], 24, 20)) + note("Tip: cut the largest pieces (borders, sashing) first, then the smaller pieces from what is left."))
    steps = ["Choose the pattern and size", "Work out fabric amounts", "Buy fabric, batting and thread", "Pre-wash and press fabric (if you do)", "Cut all pieces", "Piece the blocks", "Press and square up the blocks", "Lay out and arrange blocks", "Sew blocks into rows", "Sew rows together", "Add sashing and borders", "Make the backing", "Make the quilt sandwich and baste", "Quilt", "Trim and square up", "Make and attach the binding", "Sew on a label", "Wash and enjoy!"]
    prog = pg("Progress checklist", "Quilt Planner", ltbl(["Step", "Done ✓", "Date", "Notes"], ["42%", "10%", "14%", ""], steps, 24, True))
    stash = pg("Fabric stash", "What I have", ft('<table><tr><th style="width:10%">Swatch</th><th>Fabric / designer</th><th style="width:13%">Colour</th><th style="width:12%">Type</th><th style="width:12%">Amount</th><th style="width:14%">Where bought</th><th style="width:9%">Price</th></tr>' + "<tr style='height:38pt'><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>" * 14 + "</table>") + note("Type: quilting cotton, fat quarter, jelly roll, charm pack, layer cake, scrap, backing, flannel..."))
    tm = pg("Time & cost log", "Quilt Planner", ft(tbl(["Date", "Hours", "What I did", "Spent on", "Cost"], ["12%", "9%", "", "22%", "11%"], 24, 20)) + '<div class="cols" style="margin-top:6pt"><div class="box">Total hours: ______</div><div class="box">Total cost: ______</div></div>')
    lbl_ = '<div class="box" style="display:flex;flex-direction:column;justify-content:space-around;border:1.4pt dashed var(--c);border-radius:8pt;font-size:11pt;padding:10pt 14pt"><b style="font-size:14pt;color:var(--c);text-align:center">Made with love</b>' + "".join(f'<div style="border-bottom:.8pt solid #bbb;height:20pt;font-size:9pt;color:#777">{t}</div>' for t in ["Quilt name", "Made by", "Made for", "Date and place", "Message"]) + '</div>'
    labels = pg("Quilt labels", "Print on fabric sheets or trace onto fabric", '<div style="flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14pt">' + lbl_ * 4 + '</div>' + note("Write with a fabric pen, press to set the ink, turn the edges under and hand-stitch the label to a back corner."))
    ideas = pg("Ideas", "Patterns to try, colour combinations, sketches", '<div style="flex:1;min-height:0">' + _sqgrid(36, 48) + '</div>')
    return [cover, ov, maths, lay, blocks, blocks6, fab, cut, prog, stash, tm, labels, ideas]

PRODUCTS = [("Kakuro-Puzzle-Book", "#364fc7", "#edf2ff", kakuro), ("Shapes-Geometry-Worksheets", "#f08c00", "#fff4e6", shapes), ("Pub-Quiz-Host-Pack", "#5f3dc4", "#f3f0ff", pubquiz),
            ("Chess-Score-Sheets-Training-Log", "#343a40", "#f1f3f5", chess), ("Quilt-Planner", "#c2255c", "#fff0f6", quilt)]
