# Round 38 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(38)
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
_s31 = (HERE / "more_printables31.py").read_text(); exec(_s31[_s31.index("def _poly("):_s31.index("def _poly_shape(")])
def _ans_pages(title, ans, per=6, cols=1):
    out = []
    for i in range(0, len(ans), per):
        out.append(pg("Answers", f"Sheets {i + 1}–{min(i + per, len(ans))}", "".join(f'<div class="box" style="margin-bottom:6pt"><b style="color:var(--c)">Sheet {j + 1}: {ans[j][0]}</b><div style="font-size:9.5pt;line-height:1.55;margin-top:3pt">' + "; ".join(f'<span class="small">{k + 1}.</span> {x}' for k, x in enumerate(ans[j][1])) + '</div></div>' for j in range(i, min(i + per, len(ans))))))
    return out

# 1. Number fill-in puzzles
def _fi_svg(p, sol=False):
    N = p["N"]; S = 40; W = {tuple(x) for x in p["W"]}; D = p["D"]; o = ""
    giv = {tuple(x) for i in p["given"] for x in p["slots"][int(i)]}
    for r in range(N):
        for c in range(N):
            if (r, c) in W:
                o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="#fff" stroke="#495057" stroke-width="1.3"/>'
                if sol or (r, c) in giv: o += f'<text x="{c * S + S / 2}" y="{r * S + S * .72}" font-size="24" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="{"var(--c)" if sol else "#222"}">{D[f"{r},{c}"]}</text>'
            else: o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="#343a40" stroke="#343a40" stroke-width="1.3"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def fillin():
    P = _json.load(open(HERE / "fillin_round38.json")); lev = {8: "Easy", 10: "Medium", 12: "Hard"}
    intro = pg("Number Fill-In Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Every number in the list fits into the grid exactly once, reading across (left to right) or down (top to bottom). Numbers are grouped by how many digits they have. Cross each one off as you place it. Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Start with the longest numbers, or with any length that has only one or two numbers in the list.<br>· Look for a number whose first or last digit is different from all the others of that length.<br>· When a slot already has a digit or two in it, only a few numbers can fit: test each one.<br>· Use a pencil, and count the white squares in a slot carefully.</div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], [f"1–10|Easy|8 × 8", f"11–20|Medium|10 × 10", f"21–{len(P)}|Hard|12 × 12"], 26)
                 + '<div class="lbl">Progress</div><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:4pt">' + "".join(f'<div style="border:.8pt solid #bbb;border-radius:3pt;height:22pt;font-size:8pt;color:#999;padding:2pt">{i + 1}</div>' for i in range(len(P))) + '</div>' + fill("Notes"))
    pages = [intro]
    for i, p in enumerate(P):
        by = {}
        for n in p["nums"]: by.setdefault(len(n), []).append(n)
        lst = "".join(f'<div style="break-inside:avoid;margin-bottom:5pt"><b style="color:var(--c);font-size:9pt">{L_} DIGITS</b><div style="font-size:{"10.5" if p["N"] < 12 else "9.5"}pt;line-height:1.45;font-family:monospace">' + " &nbsp; ".join(sorted(by[L_])) + '</div></div>' for L_ in sorted(by))
        gsize = {8: "62%", 10: "66%", 12: "70%"}[p["N"]]
        body = f'<div style="display:flex;justify-content:center;margin-bottom:8pt"><div style="width:{gsize};aspect-ratio:1">{_fi_svg(p)}</div></div><div class="box" style="flex:1;min-height:0;overflow:hidden;column-count:3;column-gap:12pt">{lst}</div>'
        pages.append(pg(f"Puzzle {i + 1}", f"{lev[p['N']]} · {p['N']}×{p['N']} · Time: ______", body))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_fi_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Measurement worksheets
def _ruler(cm, x0=10, y0=40, u=20):
    o = f'<rect x="{x0 - 6}" y="{y0}" width="{cm * u + 12}" height="34" fill="#fff9db" stroke="#adb5bd" stroke-width="1"/>'
    for k in range(cm * 10 + 1):
        h = 16 if k % 10 == 0 else (11 if k % 5 == 0 else 6); x = x0 + k * u / 10
        o += f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y0 + h}" stroke="#495057" stroke-width="{1.1 if k % 10 == 0 else .6}"/>'
        if k % 10 == 0: o += f'<text x="{x:.1f}" y="{y0 + 29}" font-size="9" text-anchor="middle" font-family="sans-serif" fill="#495057">{k // 10}</text>'
    return o
def _dial(v, mx, step, unit, lab):
    cx, cy, R = 60, 62, 48; o = f'<circle cx="{cx}" cy="{cy}" r="{R + 6}" fill="#f1f3f5" stroke="#495057" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="#adb5bd"/>'
    n = int(mx / step)
    for k in range(n * 5):
        a = math.radians(-225 + 270 * k / (n * 5)); big = k % 5 == 0; r1 = R - (9 if big else 5)
        o += f'<line x1="{cx + R * math.cos(a):.1f}" y1="{cy + R * math.sin(a):.1f}" x2="{cx + r1 * math.cos(a):.1f}" y2="{cy + r1 * math.sin(a):.1f}" stroke="#495057" stroke-width="{1.4 if big else .7}"/>'
        if big: o += f'<text x="{cx + (R - 17) * math.cos(a):.1f}" y="{cy + (R - 17) * math.sin(a) + 3:.1f}" font-size="7.5" text-anchor="middle" font-family="sans-serif">{int(k // 5 * step)}</text>'
    a = math.radians(-225 + 270 * n * 5 / (n * 5)); o += f'<line x1="{cx + R * math.cos(a):.1f}" y1="{cy + R * math.sin(a):.1f}" x2="{cx + (R - 9) * math.cos(a):.1f}" y2="{cy + (R - 9) * math.sin(a):.1f}" stroke="#495057" stroke-width="1.4"/><text x="{cx + (R - 17) * math.cos(a):.1f}" y="{cy + (R - 17) * math.sin(a) + 3:.1f}" font-size="7.5" text-anchor="middle" font-family="sans-serif">{mx}</text>'
    a = math.radians(-225 + 270 * v / mx)
    o += f'<line x1="{cx}" y1="{cy}" x2="{cx + (R - 6) * math.cos(a):.1f}" y2="{cy + (R - 6) * math.sin(a):.1f}" stroke="#e03131" stroke-width="2.5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="3.5" fill="#e03131"/><text x="{cx}" y="{cy + 26}" font-size="8" text-anchor="middle" font-family="sans-serif" fill="#777">{unit}</text>'
    return f'<svg viewBox="0 0 120 120" style="width:100%;height:100%;display:block">{o}</svg>'
def _jug(v, mx, step):
    o = f'<path d="M30,10 L30,110 Q30,116 36,116 L84,116 Q90,116 90,110 L90,10" fill="none" stroke="#495057" stroke-width="2.5"/><path d="M90,30 Q108,30 108,52 Q108,74 90,74" fill="none" stroke="#495057" stroke-width="2.5"/>'
    top = 16; bot = 112; h = (bot - top) * v / mx
    o += f'<rect x="31.5" y="{bot - h:.1f}" width="57" height="{h:.1f}" fill="#a5d8ff" opacity=".85"/>'
    n = int(mx / step)
    for k in range(1, n * 2 + 1):
        y = bot - (bot - top) * k / (n * 2); big = k % 2 == 0
        o += f'<line x1="30" y1="{y:.1f}" x2="{44 if big else 38}" y2="{y:.1f}" stroke="#495057" stroke-width="{1.2 if big else .7}"/>'
        if big: o += f'<text x="47" y="{y + 3:.1f}" font-size="7.5" font-family="sans-serif">{int(k // 2 * step)}</text>'
    o += '<text x="60" y="126" font-size="8" text-anchor="middle" font-family="sans-serif" fill="#777">ml</text>'
    return f'<svg viewBox="0 0 120 130" style="width:100%;height:100%;display:block">{o}</svg>'
def _thermo(v):
    o = '<rect x="50" y="8" width="20" height="96" rx="10" fill="#fff" stroke="#495057" stroke-width="2"/><circle cx="60" cy="112" r="13" fill="#e03131" stroke="#495057" stroke-width="2"/>'
    y = lambda t: 98 - (t + 10) / 50 * 84
    o += f'<rect x="56" y="{y(v):.1f}" width="8" height="{112 - y(v):.1f}" fill="#e03131"/>'
    for t in range(-10, 41, 2):
        big = t % 10 == 0; o += f'<line x1="70" y1="{y(t):.1f}" x2="{80 if big else 75}" y2="{y(t):.1f}" stroke="#495057" stroke-width="{1.2 if big else .6}"/>'
        if big: o += f'<text x="83" y="{y(t) + 3:.1f}" font-size="8" font-family="sans-serif">{t}</text>'
    o += '<text x="30" y="60" font-size="9" text-anchor="middle" font-family="sans-serif" fill="#777">°C</text>'
    return f'<svg viewBox="0 0 120 130" style="width:100%;height:100%;display:block">{o}</svg>'
def measure():
    rnd = _r.Random(3801); sheets = []; ans = []
    def ws(t, n, inst, body): return pg(t, f"Sheet {n}", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Name: ______________________</span><span>Date: ____________</span><span>Score: ______</span></div>' + f'<div style="font-size:12pt;margin-bottom:8pt">{inst}</div>' + body)
    # 1 read the ruler
    items_ = []; a = []
    for k in range(8):
        cm = rnd.randint(2, 9); st_ = rnd.choice([0, 0, 0, 1, 2]) if k >= 4 else 0; a.append(f"{cm} cm")
        o = _ruler(10) + f'<line x1="{10 + st_ * 20}" y1="28" x2="{10 + (st_ + cm) * 20}" y2="28" stroke="var(--c)" stroke-width="5" stroke-linecap="round"/>'
        items_.append(f'<div style="display:flex;align-items:center;gap:8pt;flex:1;min-height:0"><span class="small">{k + 1}.</span><div style="flex:1;height:100%">{_sv(o, "0 14 224 64")}</div><span style="font-size:12pt;white-space:nowrap">____ cm</span></div>')
    sheets.append(ws("Read the ruler", 1, "How long is each line? Careful: in questions 5 to 8 some lines don't start at 0.", '<div style="flex:1;display:flex;flex-direction:column;gap:4pt;min-height:0">' + "".join(items_) + '</div>')); ans.append(("Read the ruler", a))
    # 2 measure with your ruler
    a = []; items_ = []
    for k in range(10):
        cm = rnd.randint(3, 15); a.append(f"{cm} cm"); items_.append(f'<div style="display:flex;align-items:center;gap:8pt;flex:1;min-height:0"><span class="small" style="width:14pt">{k + 1}.</span><div style="width:{cm}cm;height:4pt;background:#495057;border-radius:2pt"></div><span style="margin-left:auto;font-size:12pt">____ cm</span></div>')
    sheets.append(ws("Measure the lines", 2, "Use your own ruler to measure each line to the nearest centimetre. (Print at 100% size, not 'fit to page'.)", '<div style="flex:1;display:flex;flex-direction:column;min-height:0">' + "".join(items_) + '</div>')); ans.append(("Measure the lines", a))
    # 3 draw lines
    DL = [4, 7, 10, 3, 12, 6, 9, 15]
    sheets.append(ws("Draw the lines", 3, "Use a ruler to draw a straight line of each length, starting at the dot.", '<div style="flex:1;display:flex;flex-direction:column;min-height:0">' + "".join(f'<div style="flex:1;display:flex;align-items:center;gap:10pt;border-bottom:.6pt solid #eee"><span class="small" style="width:14pt">{k + 1}.</span><b style="width:44pt;font-size:13pt">{c} cm</b><span style="width:7pt;height:7pt;border-radius:50%;background:#333;display:inline-block"></span></div>' for k, c in enumerate(DL)) + '</div>'))
    ans.append(("Draw the lines", ["Check each line with a ruler: " + ", ".join(f"{c} cm" for c in DL)]))
    # 4 kitchen scales
    a = []; items_ = []
    for k in range(6):
        mx, stp = rnd.choice([(1000, 100), (500, 50), (2000, 200)]); v = rnd.randint(1, mx // (stp // 2) - 1) * (stp // 2); a.append(f"{v} g"); items_.append(_cellbox(_dial(v, mx, stp, "grams", ""), '<div style="font-size:12pt;text-align:center">______ g</div>', k + 1))
    sheets.append(ws("Kitchen scales", 4, "How heavy is each item? Read where the red needle points. Look at the numbers to see what each small mark is worth.", _grid(items_, 3, 2))); ans.append(("Kitchen scales", a))
    # 5 measuring jugs
    a = []; items_ = []
    for k in range(6):
        mx, stp = rnd.choice([(1000, 100), (500, 50), (200, 20)]); v = rnd.randint(1, mx // (stp // 2) - 1) * (stp // 2); a.append(f"{v} ml"); items_.append(_cellbox(_jug(v, mx, stp), '<div style="font-size:12pt;text-align:center">______ ml</div>', k + 1))
    sheets.append(ws("Measuring jugs", 5, "How much water is in each jug? Read the scale at the top of the water.", _grid(items_, 3, 2))); ans.append(("Measuring jugs", a))
    # 6 thermometers
    a = []; items_ = []
    for k in range(8):
        v = rnd.choice(range(-8, 39, 2)); a.append(f"{v} °C"); items_.append(_cellbox(_thermo(v), '<div style="font-size:12pt;text-align:center">______ °C</div>', k + 1))
    sheets.append(ws("Thermometers", 6, "What temperature does each thermometer show? Each small mark is 2 degrees. Below 0 is minus.", _grid(items_, 4, 2))); ans.append(("Thermometers", a))
    # 7 conversions
    qs = []; a = []
    for k in range(18):
        t = k % 6
        if t == 0: m_ = rnd.randint(1, 9); qs.append(f"{m_} m = ______ cm"); a.append(f"{m_ * 100} cm")
        elif t == 1: c_ = rnd.randint(1, 9) * 100; qs.append(f"{c_} cm = ______ m"); a.append(f"{c_ // 100} m")
        elif t == 2: k_ = rnd.randint(1, 9); qs.append(f"{k_} kg = ______ g"); a.append(f"{k_ * 1000} g")
        elif t == 3: g_ = rnd.choice([500, 1500, 2500, 3000, 250, 4000]); qs.append(f"{g_} g = ______ kg"); a.append(f"{g_ / 1000:g} kg")
        elif t == 4: l_ = rnd.randint(1, 5); qs.append(f"{l_} l = ______ ml"); a.append(f"{l_ * 1000} ml")
        else: c_ = rnd.randint(2, 9) * 10; qs.append(f"{c_} mm = ______ cm"); a.append(f"{c_ // 10} cm")
    sheets.append(ws("Changing units", 7, "Fill in the missing numbers. Remember: 1 m = 100 cm, 1 cm = 10 mm, 1 kg = 1000 g, 1 l = 1000 ml.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:0 20pt">' + "".join(f'<div style="display:flex;align-items:center;font-size:15pt;border-bottom:.6pt solid #eee"><span class="small" style="width:20pt">{k + 1}.</span>{q}</div>' for k, q in enumerate(qs)) + '</div>')); ans.append(("Changing units", a))
    # 8 best unit
    U = [("the length of a pencil", "cm"), ("the distance to the next town", "km"), ("the height of a door", "m"), ("the weight of an apple", "g"), ("the weight of a bag of potatoes", "kg"), ("the water in a bath", "l"),
         ("a spoonful of medicine", "ml"), ("the length of a football pitch", "m"), ("the width of a fingernail", "mm"), ("the weight of a car", "kg"), ("the juice in a carton", "l or ml"), ("the length of a bus", "m")]
    sheets.append(ws("Choose the unit", 8, "Which unit would you use to measure each thing? Choose from mm, cm, m, km, g, kg, ml or l.", ltbl(["#", "Thing to measure", "Unit"], ["8%", "", "22%"], [f"{k + 1}|{t}" for k, (t, u) in enumerate(U)], 30, True))); ans.append(("Choose the unit", [u for _, u in U]))
    # 9 word problems
    WP = [("A ribbon is 85 cm long. Ana cuts off 30 cm. How long is the ribbon now?", "55 cm"), ("A bag of flour weighs 1 kg. A cake uses 250 g. How much flour is left?", "750 g"), ("Tom drinks 200 ml of milk every day. How much does he drink in 5 days?", "1000 ml (1 litre)"),
          ("A plank is 2 m long. It is cut into 4 equal pieces. How long is each piece in cm?", "50 cm"), ("The temperature was 4 °C in the morning and rose by 9 degrees. What was it then?", "13 °C"), ("A jug holds 1 litre. Sam pours out 3 glasses of 250 ml. How much is left?", "250 ml"),
          ("Mia is 128 cm tall. Her brother is 15 cm taller. How tall is he?", "143 cm"), ("It was 3 °C at noon and 5 degrees colder at night. What was the night temperature?", "−2 °C")]
    sheets.append(ws("Measuring problems", 9, "Solve each problem. Show your working and write the unit in your answer.", '<div style="flex:1;display:flex;flex-direction:column;min-height:0">' + "".join(f'<div class="box" style="flex:1;margin-bottom:5pt;font-size:12pt"><span class="small">{k + 1}.</span> {q}<div style="text-align:right;margin-top:auto">Answer: __________</div></div>' for k, (q, _) in enumerate(WP)) + '</div>'))
    ans.append(("Measuring problems", [x for _, x in WP]))
    # 10 measure at home
    sheets.append(ws("Measure at home", 10, "Guess first, then measure with a ruler, tape measure, scales or jug. How close was your guess?",
                     ltbl(["Thing", "My guess", "Measured", "Difference"], ["34%", "", "", ""], ["My hand span", "A spoon", "My bed (length)", "A book (weight)", "A mug (how much it holds)", "My height", "A shoe", "A door (height)", "", ""], 36, True)))
    ans.append(("Measure at home", ["Answers will vary."]))
    intro = pg("Measurement Worksheets", "10 sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>10 worksheets for ages about 6 to 9 on length, weight, capacity and temperature: reading a ruler, measuring and drawing lines, reading kitchen scales, measuring jugs and thermometers, changing units, choosing the right unit, word problems and a guess-and-measure hunt at home, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Print at 100% size (turn off "fit to page") so the lines are true centimetres.<br>· A ruler with a 0 a little way in from the end is easiest: start measuring at the 0, not at the edge.<br>· Real scales, jugs and a tape measure make the last sheet much more fun.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 10) + [cert("MEASURING STAR", "Super work!", "for finishing all 10 measurement sheets")]

# 3. Data handling worksheets
def _bars(labels, vals, mx, step, ylab="", blank=False, w=200, h=120):
    o = ""; x0, y0 = 26, h - 18; W_ = w - x0 - 6; H_ = y0 - 8
    for k in range(0, mx + 1, step):
        y = y0 - H_ * k / mx; o += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + W_}" y2="{y:.1f}" stroke="#dee2e6" stroke-width=".6"/><text x="{x0 - 4}" y="{y + 3:.1f}" font-size="7" text-anchor="end" font-family="sans-serif">{k}</text>'
    bw = W_ / len(labels)
    for i, (l_, v) in enumerate(zip(labels, vals)):
        if not blank: o += f'<rect x="{x0 + i * bw + bw * .18:.1f}" y="{y0 - H_ * v / mx:.1f}" width="{bw * .64:.1f}" height="{H_ * v / mx:.1f}" fill="var(--c)" opacity=".85"/>'
        o += f'<text x="{x0 + i * bw + bw / 2:.1f}" y="{y0 + 10}" font-size="{7 if len(labels) < 6 else 6}" text-anchor="middle" font-family="sans-serif">{l_}</text>'
    o += f'<line x1="{x0}" y1="{y0}" x2="{x0 + W_}" y2="{y0}" stroke="#333" stroke-width="1.2"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="4" stroke="#333" stroke-width="1.2"/>'
    if ylab: o += f'<text x="8" y="{y0 / 2}" font-size="7" text-anchor="middle" font-family="sans-serif" transform="rotate(-90 8 {y0 / 2})">{ylab}</text>'
    return _sv(o, f"0 0 {w} {h}")
def _tally(n): return " ".join("卌" if False else "<span style='letter-spacing:1pt'>" + "|" * 4 + "</span><s>/</s>" for _ in range(n // 5))
def datahandling():
    rnd = _r.Random(3802); sheets = []; ans = []
    def ws(t, n, inst, body): return pg(t, f"Sheet {n}", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Name: ______________________</span><span>Date: ____________</span><span>Score: ______</span></div>' + f'<div style="font-size:12pt;margin-bottom:8pt">{inst}</div>' + body)
    # 1 tally the shapes
    KS = ["circle", "square", "triangle", "star", "heart"]; cnt = {k: 0 for k in KS}; items = []
    for r_ in range(5):
        for c_ in range(8):
            k = rnd.choice(KS); cnt[k] += 1; items.append(_shape(k, 8 + c_ * 12 + rnd.uniform(-1, 1), 8 + r_ * 12 + rnd.uniform(-1, 1), 4.6).replace('stroke-width="3"', 'stroke-width=".9"'))
    sheets.append(ws("Tally chart", 1, "Count each shape. Make a tally mark for each one (group them in fives: four lines and one across), then write the total.", f'<div style="height:200pt">{_sv("".join(items), "0 0 98 62")}</div>' + ltbl(["Shape", "Tally", "Total"], ["22%", "", "16%"], [k.capitalize() + "s" for k in KS], 34) + '<div class="box" style="margin-top:8pt;font-size:11.5pt;flex:none">Which shape is there most of? ____________ &nbsp; Least? ____________ &nbsp; How many shapes altogether? ______</div>'))
    mx_ = max(cnt, key=cnt.get); mn_ = min(cnt, key=cnt.get)
    ans.append(("Tally chart", [f"{k}s: {cnt[k]}" for k in KS] + [f"most: {mx_}s", f"least: {mn_}s", f"total: {sum(cnt.values())}"]))
    # 2 pictogram reading
    FR = ["Apples", "Bananas", "Grapes", "Oranges", "Pears"]; vals = [rnd.randint(1, 8) * 2 for _ in FR]
    icon = lambda half=False: f'<span style="display:inline-block;width:22pt;height:22pt;margin-right:2pt;vertical-align:middle">{_sv(_shape("circle", 50, 50, 40, "#ffd43b") if not half else "<path d=\"M50,10 A40,40 0 0 0 50,90 Z\" fill=\"#ffd43b\" stroke=\"#333\" stroke-width=\"3\"/>")}</span>'
    rows_ = "".join(f'<tr style="height:30pt"><td style="width:22%">{f}</td><td>{icon() * (v // 2)}</td></tr>' for f, v in zip(FR, vals))
    qs = [("How many children chose apples?", vals[0]), ("How many chose grapes?", vals[2]), ("Which fruit was chosen most?", FR[vals.index(max(vals))] if vals.count(max(vals)) == 1 else " and ".join(f for f, v in zip(FR, vals) if v == max(vals))), (f"How many more chose bananas than pears?", vals[1] - vals[4]), ("How many children were asked altogether?", sum(vals))]
    sheets.append(ws("Pictogram", 2, "Class 3 voted for their favourite fruit. Each circle stands for 2 children.", f'<table>{rows_}</table><div class="small" style="margin:4pt 0 8pt">Key: {icon()} = 2 children</div>' + '<div style="flex:1;display:flex;flex-direction:column">' + "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:12.5pt;border-bottom:.6pt solid #eee"><span class="small" style="width:18pt">{k + 1}.</span>{q}<span style="margin-left:auto">________</span></div>' for k, (q, _) in enumerate(qs)) + '</div>'))
    ans.append(("Pictogram", [str(a) for _, a in qs]))
    # 3 make a pictogram
    PETS = ["Dogs", "Cats", "Fish", "Rabbits", "Birds"]; pv = [rnd.randint(1, 6) * 2 for _ in PETS]
    sheets.append(ws("Make a pictogram", 3, "Use the table to draw a pictogram. Draw one circle for every 2 pets.", ltbl(["Pet", "Number of children"], ["40%", ""], [f"{p}|{v}" for p, v in zip(PETS, pv)], 24)
                     + '<div class="lbl" style="margin-top:10pt">My pictogram (key: one circle = 2 children)</div>' + ltbl(["Pet", "Pictures"], ["22%", ""], PETS, 46, True)))
    ans.append(("Make a pictogram", [f"{p}: {v // 2} circles" for p, v in zip(PETS, pv)]))
    # 4 read a bar chart
    SP = ["Football", "Swimming", "Dance", "Tennis", "Gym", "Cycling"]; sv = [rnd.randint(2, 18) for _ in SP]
    while len(set(sv)) < len(sv): sv = [rnd.randint(2, 18) for _ in SP]
    qs = [("How many children chose swimming?", sv[1]), ("Which sport was the most popular?", SP[sv.index(max(sv))]), ("Which sport was the least popular?", SP[sv.index(min(sv))]), ("How many more chose football than tennis?", abs(sv[0] - sv[3])), ("How many chose dance or cycling?", sv[2] + sv[5]), ("How many children voted altogether?", sum(sv))]
    sheets.append(ws("Read a bar chart", 4, "This bar chart shows the favourite sports of children in Year 4.", f'<div style="height:260pt">{_bars(SP, sv, 20, 2, "Number of children")}</div>' + '<div style="flex:1;display:flex;flex-direction:column">' + "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:12.5pt;border-bottom:.6pt solid #eee"><span class="small" style="width:18pt">{k + 1}.</span>{q}<span style="margin-left:auto">________</span></div>' for k, (q, _) in enumerate(qs)) + '</div>'))
    ans.append(("Read a bar chart", [str(a) for _, a in qs]))
    # 5 draw a bar chart
    CO = ["Red", "Blue", "Green", "Yellow", "Purple"]; cv = [rnd.randint(1, 10) for _ in CO]
    sheets.append(ws("Draw a bar chart", 5, "Children were asked their favourite colour. Draw a bar for each colour using the table.", ltbl(["Colour", "Votes"], ["40%", ""], [f"{c}|{v}" for c, v in zip(CO, cv)], 24) + f'<div style="flex:1;min-height:0;margin-top:8pt">{_bars(CO, [0] * 5, 10, 1, "Votes", True, 200, 140)}</div>'))
    ans.append(("Draw a bar chart", [f"{c}: bar up to {v}" for c, v in zip(CO, cv)]))
    # 6 Venn diagram
    nums = rnd.sample(range(1, 31), 16)
    venn = '<svg viewBox="0 0 300 180" style="width:100%;height:100%"><rect x="2" y="2" width="296" height="176" fill="none" stroke="#333" stroke-width="1.5"/><circle cx="115" cy="95" r="68" fill="var(--s)" stroke="var(--c)" stroke-width="2" opacity=".9"/><circle cx="185" cy="95" r="68" fill="none" stroke="#f08c00" stroke-width="2"/><text x="80" y="20" font-size="12" font-family="sans-serif" fill="var(--c)" font-weight="700">Even numbers</text><text x="170" y="20" font-size="12" font-family="sans-serif" fill="#f08c00" font-weight="700">More than 15</text></svg>'
    sheets.append(ws("Venn diagram", 6, "Write each number in the right place. Numbers that are even AND more than 15 go in the middle. Numbers that are neither go outside the circles.", '<div class="box" style="flex:none;font-size:16pt;letter-spacing:.06em;text-align:center">' + " &nbsp; ".join(map(str, nums)) + f'</div><div style="flex:1;min-height:0;margin-top:8pt">{venn}</div>'))
    both = [n for n in nums if n % 2 == 0 and n > 15]; ev = [n for n in nums if n % 2 == 0 and n <= 15]; gt = [n for n in nums if n % 2 and n > 15]; nei = [n for n in nums if n % 2 and n <= 15]
    ans.append(("Venn diagram", [f"even only: {', '.join(map(str, sorted(ev)))}", f"both: {', '.join(map(str, sorted(both)))}", f"more than 15 only: {', '.join(map(str, sorted(gt)))}", f"outside: {', '.join(map(str, sorted(nei)))}"]))
    # 7 Carroll diagram
    SH = ["circle", "square", "triangle", "star"]; items = [(rnd.choice(SH), rnd.choice([True, False])) for _ in range(12)]
    pics = "".join(f'<div class="box" style="display:flex;flex-direction:column;align-items:center;padding:3pt"><span class="small">{chr(65 + k)}</span><div style="width:44pt;height:44pt">{_sv(_shape(s, 50, 50, 38 if big else 22))}</div></div>' for k, (s, big) in enumerate(items))
    sheets.append(ws("Carroll diagram", 7, "Sort the shapes. Write each letter in the right box of the table.", f'<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:5pt">{pics}</div>' + '<table style="margin-top:12pt;flex:1"><tr style="height:22pt"><th style="width:20%"></th><th>Has straight sides</th><th>Has no straight sides</th></tr><tr><th>Big</th><td></td><td></td></tr><tr><th>Small</th><td></td><td></td></tr></table>'))
    cell_ = lambda bg, st_: ", ".join(chr(65 + k) for k, (s, big) in enumerate(items) if big == bg and (s != "circle") == st_) or "none"
    ans.append(("Carroll diagram", [f"big, straight sides: {cell_(True, True)}", f"big, no straight sides: {cell_(True, False)}", f"small, straight sides: {cell_(False, True)}", f"small, no straight sides: {cell_(False, False)}"]))
    # 8 line graph
    hrs = ["6am", "8am", "10am", "12pm", "2pm", "4pm", "6pm", "8pm"]; tv = [4, 6, 10, 14, 16, 15, 11, 8]
    o = ""; x0, y0, Wd, Hd = 30, 120, 240, 108
    for t in range(0, 21, 2):
        y = y0 - Hd * t / 20; o += f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + Wd}" y2="{y:.1f}" stroke="#dee2e6" stroke-width=".6"/><text x="{x0 - 4}" y="{y + 3:.1f}" font-size="7" text-anchor="end" font-family="sans-serif">{t}</text>'
    pts = [(x0 + Wd * i / 7, y0 - Hd * v / 20) for i, v in enumerate(tv)]
    o += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="none" stroke="var(--c)" stroke-width="2.2"/>' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="var(--c)"/>' for x, y in pts)
    o += "".join(f'<text x="{x0 + Wd * i / 7:.1f}" y="{y0 + 11}" font-size="7" text-anchor="middle" font-family="sans-serif">{h}</text>' for i, h in enumerate(hrs)) + f'<line x1="{x0}" y1="{y0}" x2="{x0 + Wd}" y2="{y0}" stroke="#333"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="8" stroke="#333"/><text x="10" y="64" font-size="7" font-family="sans-serif" transform="rotate(-90 10 64)" text-anchor="middle">Temperature (°C)</text>'
    qs = [("What was the temperature at 10am?", "10 °C"), ("What was the highest temperature?", "16 °C"), ("At what time was it hottest?", "2pm"), ("How much warmer was it at 12pm than at 6am?", "10 degrees"), ("Between which two times did it cool down the most?", "4pm and 6pm (4 degrees)")]
    sheets.append(ws("Line graph", 8, "This line graph shows the temperature in a garden during one day.", f'<div style="height:240pt">{_sv(o, "0 0 280 132")}</div>' + '<div style="flex:1;display:flex;flex-direction:column">' + "".join(f'<div style="flex:1;display:flex;align-items:center;font-size:12.5pt;border-bottom:.6pt solid #eee"><span class="small" style="width:18pt">{k + 1}.</span>{q}<span style="margin-left:auto">________</span></div>' for k, (q, _) in enumerate(qs)) + '</div>'))
    ans.append(("Line graph", [a for _, a in qs]))
    # 9 my survey
    sheets.append(ws("My own survey", 9, "Ask your family, friends or class a question. Record the answers as tally marks, then draw a bar chart.",
                     lab("My question", 1) + ltbl(["Answer choice", "Tally", "Total"], ["30%", "", "14%"], [""] * 6, 26) + f'<div class="lbl">My bar chart</div><div style="flex:1;min-height:0">{_bars([""] * 6, [0] * 6, 10, 1, "", True, 200, 120)}</div>' + lab("What did you find out?", 2)))
    ans.append(("My own survey", ["Answers will vary."]))
    intro = pg("Data Handling Worksheets", "9 sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>9 worksheets for ages about 6 to 10 on collecting and showing data: tally charts, reading and drawing pictograms, reading and drawing bar charts, Venn and Carroll diagrams for sorting, reading a line graph and running your own survey, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Tally marks go in fives: four lines and a fifth across them, so they are quick to count.<br>· Always check the key on a pictogram and the scale on a bar chart before reading it.<br>· The survey sheet works well with family at the dinner table.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro] + sheets + _ans_pages("Answers", ans, 9) + [cert("DATA DETECTIVE", "Well done!", "for finishing all 9 data handling sheets")]

# 4. Roman numerals worksheets
def roman(n):
    out = ""
    for v, s in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v: out += s; n -= v
    return out
def romans():
    rnd = _r.Random(3803); sheets = []; ans = []
    def ws(t, n, inst, body): return pg(t, f"Sheet {n}", '<div style="display:flex;gap:14pt;margin-bottom:6pt" class="small"><span>Name: ______________________</span><span>Date: ____________</span><span>Score: ______</span></div>' + f'<div style="font-size:12pt;margin-bottom:8pt">{inst}</div>' + body)
    def qgrid(qs, cols=2, fs=15): return f'<div style="flex:1;display:grid;grid-template-columns:repeat({cols},1fr);gap:0 20pt">' + "".join(f'<div style="display:flex;align-items:center;font-size:{fs}pt;border-bottom:.6pt solid #eee"><span class="small" style="width:20pt">{k + 1}.</span>{q}</div>' for k, q in enumerate(qs)) + '</div>'
    chart = pg("Roman numerals chart", "1 to 100", '<div class="box" style="flex:none;font-size:12pt;line-height:1.7"><b>The seven symbols</b><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6pt;margin-top:4pt;text-align:center">' + "".join(f'<div style="border:1pt solid var(--c);border-radius:5pt;padding:4pt"><div style="font-size:20pt;font-weight:700;color:var(--c)">{s}</div>{v}</div>' for s, v in [("I", 1), ("V", 5), ("X", 10), ("L", 50), ("C", 100), ("D", 500), ("M", 1000)]) + '</div>'
               + '<div style="margin-top:6pt">Add symbols that go from big to small: VI = 5 + 1 = 6. A smaller symbol before a bigger one is taken away: IV = 5 − 1 = 4, IX = 9, XL = 40, XC = 90. Never use the same symbol more than three times in a row.</div></div>'
               + '<div style="flex:1;display:grid;grid-template-columns:repeat(10,1fr);grid-template-rows:repeat(10,1fr);gap:2pt;margin-top:6pt">' + "".join(f'<div style="border:.6pt solid #dee2e6;border-radius:2pt;display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="small" style="font-size:6.5pt">{n}</span><b style="font-size:{8.5 if len(roman(n)) < 6 else 7}pt">{roman(n)}</b></div>' for n in range(1, 101)) + '</div>')
    # sheets
    def conv(name, inst, gen, n=20, cols=2, fs=15):
        qs, a = zip(*[gen() for _ in range(n)]); sheets.append(ws(name, len(sheets) + 1, inst, qgrid(qs, cols, fs))); ans.append((name, list(a)))
    def uniq(f, rng):
        seen = set()
        def g():
            while True:
                n = rnd.randint(*rng)
                if n not in seen: seen.add(n); return f(n)
        return g
    conv("Numbers to 20", "Write each number in Roman numerals.", uniq(lambda n: (f"{n} = ________", roman(n)), (1, 20)))
    conv("Roman numerals to 20", "Write each Roman numeral as a number.", uniq(lambda n: (f"{roman(n)} = ______", str(n)), (1, 20)))
    conv("Numbers to 100", "Write each number in Roman numerals.", uniq(lambda n: (f"{n} = ____________", roman(n)), (21, 100)))
    conv("Roman numerals to 100", "Write each Roman numeral as a number.", uniq(lambda n: (f"{roman(n)} = ______", str(n)), (21, 100)))
    conv("Bigger numbers", "Write these in Roman numerals or as numbers. Remember D = 500 and M = 1000.", uniq(lambda n: ((f"{n} = ________________", roman(n)) if n % 2 else (f"{roman(n)} = ________", str(n))), (101, 3000)), 16, 1, 15)
    def cmpg():
        a, b = rnd.sample(range(1, 200), 2); return (f'{roman(a)} <span style="display:inline-block;width:24pt;height:24pt;border:1.4pt solid #999;border-radius:50%;vertical-align:middle;margin:0 6pt"></span> {roman(b)}', "<" if a < b else ">")
    conv("Compare", "Write &lt; or &gt; in each circle.", cmpg, 16, 2, 15)
    def addg():
        a, b = rnd.randint(1, 50), rnd.randint(1, 49); op = rnd.choice(["+", "−"])
        if op == "−" and b > a: a, b = b, a
        if op == "−" and a == b: a += 1
        r = a + b if op == "+" else a - b; return (f"{roman(a)} {op} {roman(b)} = ________", roman(r) + f" ({r})")
    conv("Roman sums", "Work out each answer and write it in Roman numerals. (Tip: change to numbers first.)", addg, 14, 1, 15)
    YR = [(1066, "Battle of Hastings"), (1492, "Columbus crosses the Atlantic"), (1666, "Great Fire of London"), (1776, "American Declaration of Independence"), (1789, "French Revolution begins"), (1903, "First powered aeroplane flight"), (1969, "First people walk on the Moon"), (2000, "The year 2000")]
    sheets.append(ws("Famous years", len(sheets) + 1, "Roman numerals are still used for years, for example on films, buildings and clocks. Write each year in Roman numerals.", ltbl(["Year", "Event", "In Roman numerals"], ["12%", "48%", ""], [f"{y}|{e}" for y, e in YR] + ["|The year I was born", "|This year"], 34, True)))
    ans.append(("Famous years", [f"{y} = {roman(y)}" for y, _ in YR] + ["your birth year and this year will vary"]))
    # clock reading
    def clock(h, m):
        o = '<circle cx="60" cy="60" r="54" fill="#fff" stroke="#333" stroke-width="3"/>'
        for k in range(1, 13):
            a = math.radians(-90 + 30 * k); o += f'<text x="{60 + 42 * math.cos(a):.1f}" y="{60 + 42 * math.sin(a) + 3.5:.1f}" font-size="{9 if len(roman(k)) < 4 else 7.5}" text-anchor="middle" font-family="serif" font-weight="700">{roman(k)}</text>'
        for k in range(60):
            a = math.radians(-90 + 6 * k); o += f'<line x1="{60 + 54 * math.cos(a):.1f}" y1="{60 + 54 * math.sin(a):.1f}" x2="{60 + (50 if k % 5 else 48) * math.cos(a):.1f}" y2="{60 + (50 if k % 5 else 48) * math.sin(a):.1f}" stroke="#555" stroke-width="{1.4 if k % 5 == 0 else .6}"/>'
        ah = math.radians(-90 + 30 * (h % 12) + m / 2); am = math.radians(-90 + 6 * m)
        o += f'<line x1="60" y1="60" x2="{60 + 26 * math.cos(ah):.1f}" y2="{60 + 26 * math.sin(ah):.1f}" stroke="#222" stroke-width="4" stroke-linecap="round"/><line x1="60" y1="60" x2="{60 + 38 * math.cos(am):.1f}" y2="{60 + 38 * math.sin(am):.1f}" stroke="var(--c)" stroke-width="2.5" stroke-linecap="round"/><circle cx="60" cy="60" r="3" fill="#222"/>'
        return _sv(o, "0 0 120 120")
    tms = [(rnd.randint(1, 12), rnd.choice([0, 15, 30, 45, 0, 30, 10, 20, 40, 50])) for _ in range(9)]
    sheets.append(ws("Roman numeral clocks", len(sheets) + 1, "Many clocks use Roman numerals. What time does each clock show?", _grid([_cellbox(clock(h, m), '<div style="font-size:12pt;text-align:center">______ : ______</div>', k + 1) for k, (h, m) in enumerate(tms)], 3, 3)))
    ans.append(("Roman numeral clocks", [f"{h}:{m:02d}" for h, m in tms]))
    intro = pg("Roman Numerals Worksheets", f"{len(sheets)} sheets with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>A Roman numerals chart from 1 to 100 and ' + str(len(sheets)) + ' worksheets for ages about 7 to 11: converting both ways up to 20, 100 and beyond, comparing, Roman sums, famous years and reading Roman numeral clocks, plus answer keys and a certificate.'
                 + '<br><br><b>Tips</b><br>· Keep the chart next to you for the first sheets, then try without it.<br>· Split a number into thousands, hundreds, tens and ones: 1984 = 1000 + 900 + 80 + 4 = M + CM + LXXX + IV = MCMLXXXIV.<br>· Look for Roman numerals on clocks, film credits, book chapters and buildings.</div>'
                 + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t}" for i, (t, _) in enumerate(ans)], 26, True))
    return [intro, chart] + sheets + _ans_pages("Answers", ans, 5) + [cert("ROMAN NUMERALS", "Optime!", "for finishing all the Roman numerals sheets")]

# 5. Scavenger hunt pack
HUNTS = [("Nature hunt", "Outdoors · park, garden or woods", ["A feather", "A smooth stone", "Something yellow", "A leaf bigger than your hand", "A pine cone or seed", "A flower (look, don't pick)", "A spider web", "Something that smells nice", "A stick shaped like a letter", "Moss", "A bird (you can see or hear it)", "A bug or beetle", "Something rough", "A puddle or water", "A cloud shaped like an animal", "Something round"]),
         ("Indoor hunt", "Rainy-day fun at home", ["Something that starts with B", "A sock without its partner", "Something soft", "A spoon", "Something that makes a noise", "A book with an animal on the cover", "Something smaller than your thumb", "Something red", "A key", "Something you wear on your head", "A photo of someone smiling", "Something that is cold", "Something with a number on it", "A button", "Something that shines", "Your favourite toy"]),
         ("Neighbourhood walk", "Look around as you go", ["A red car", "A dog on a walk", "A house number 7", "A post box", "A bicycle", "A street sign with a name", "A tree taller than a house", "A cat in a window", "A bus", "Someone waving", "A door painted blue", "A bench", "A flag", "Something being built", "A bird on a roof", "A letter Z on a sign"]),
         ("Senses hunt", "Use your eyes, ears, nose and hands", ["Something you can hear far away", "Something that smells sweet", "Something bumpy", "Something you can see through", "Something very quiet", "Something that feels cold", "Something that smells of soap", "Something squishy", "Something that sparkles", "A sound that makes you smile", "Something fluffy", "Something that tastes sour (ask first!)", "Something hard", "Something with stripes", "A sound made by water", "Something warm"]),
         ("Playground & park", "Spot it, then tick it", ["A swing", "A slide", "Someone running", "A ball", "A tree you could climb", "A bin", "A duck or pigeon", "A path", "A gate", "Something green that is not a plant", "A footprint", "Someone on a scooter", "A sign with a picture", "Something shaped like a triangle", "A shadow that looks funny", "A bench with a plaque"]),
         ("Winter hunt", "Wrap up warm", ["Frost on a leaf", "Your breath in the air", "A bare tree", "Someone in a hat", "An evergreen tree", "Berries on a bush", "A bird looking for food", "A puddle with ice", "Lights in a window", "A scarf", "Something white", "A robin or small bird", "A footprint in mud or snow", "Steam from a hot drink", "A pine cone", "Something that sparkles in the cold"])]
COLORS = [("Red", "#e03131"), ("Orange", "#f76707"), ("Yellow", "#fcc419"), ("Green", "#2f9e44"), ("Blue", "#1971c2"), ("Purple", "#7048e8"), ("Pink", "#e64980"), ("Brown", "#8d5524"), ("Black", "#212529"), ("White", "#ffffff"), ("Grey", "#868e96"), ("Gold or silver", "#d4af37")]
def _hunt(t, sub, its):
    cells = "".join(f'<div style="display:flex;align-items:center;gap:7pt;border:.8pt solid #dee2e6;border-radius:6pt;padding:4pt 7pt;font-size:11.5pt"><span style="width:16pt;height:16pt;border:1.4pt solid var(--c);border-radius:4pt;flex:none"></span>{x}</div>' for x in its)
    return pg(t, sub, '<div class="small" style="margin-bottom:6pt">Name: ______________________ &nbsp; Date: ____________ &nbsp; Found: ____ / ' + str(len(its)) + '</div>' + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt">{cells}</div>' + lab("My favourite find was", 1))
def scavenger():
    cover = pg("Scavenger Hunt Pack", "10 hunts for kids", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>Ten ready-to-play hunts for ages about 4 to 10: nature, indoor, neighbourhood walk, senses, playground and park, winter, a colour hunt, a shape hunt, an alphabet hunt and a photo challenge, plus a make-your-own hunt and a certificate.'
                 + '<br><br><b>How to play</b><br>· Give each child (or team) a sheet and a pencil, or slip it onto a clipboard.<br>· Tick each thing as you find it. Most hunts are for spotting, not collecting: leave flowers, nests and animals where they are.<br>· Set a time limit, play in teams, or just see who finds the most.<br>· Little ones can hunt with a grown-up who reads the list aloud.</div>'
                 + '<div class="lbl">Hunts we have done</div>' + ltbl(["Hunt", "Date", "Who played", "Winner"], ["30%", "16%", "", "18%"], [h[0] for h in HUNTS] + ["Colour hunt", "Shape hunt", "Alphabet hunt", "Photo challenge"], 22, True))
    colour = pg("Colour hunt", "Find something of every colour", '<div class="small" style="margin-bottom:6pt">Name: ______________________ &nbsp; Date: ____________</div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt">'
                + "".join(f'<div style="display:flex;align-items:center;gap:8pt;border:.8pt solid #dee2e6;border-radius:6pt;padding:4pt 8pt"><span style="width:30pt;height:30pt;border-radius:50%;background:{c};border:1pt solid #999;flex:none"></span><div style="flex:1"><b style="font-size:12pt">{n}</b><div style="border-bottom:.8pt solid #bbb;height:16pt"></div></div><span style="width:16pt;height:16pt;border:1.4pt solid var(--c);border-radius:4pt"></span></div>' for n, c in COLORS) + '</div>')
    SHP = ["circle", "square", "triangle", "rectangle", "oval", "star", "heart", "hexagon", "semicircle", "pentagon"]
    shapes_ = pg("Shape hunt", "Find something shaped like each one", '<div class="small" style="margin-bottom:6pt">Name: ______________________ &nbsp; Date: ____________</div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt">'
                 + "".join(f'<div style="display:flex;align-items:center;gap:8pt;border:.8pt solid #dee2e6;border-radius:6pt;padding:4pt 8pt"><span style="width:40pt;height:40pt;flex:none">{_sv(_shape(s))}</span><div style="flex:1"><b style="font-size:12pt">{s.capitalize()}</b><div style="border-bottom:.8pt solid #bbb;height:16pt"></div></div><span style="width:16pt;height:16pt;border:1.4pt solid var(--c);border-radius:4pt"></span></div>' for s in SHP) + '</div>')
    alpha = pg("Alphabet hunt", "Find something for every letter", '<div class="small" style="margin-bottom:6pt">Name: ______________________ &nbsp; Date: ____________</div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:3pt 10pt">'
                + "".join(f'<div style="display:flex;align-items:center;gap:6pt;border-bottom:.8pt solid #dee2e6"><b style="font-size:16pt;color:var(--c);width:20pt">{ch}</b><span style="flex:1"></span></div>' for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ") + '</div>')
    PH = ["Something that looks like a face", "Your shadow", "The tallest thing you can find", "Something tiny up close", "A reflection", "Something upside down", "Two things that match", "A pattern", "Something that makes you laugh", "The view from up high", "Something old", "A team selfie"]
    photo = pg("Photo challenge", "Take a photo of each (with a grown-up's phone or camera)", '<div class="small" style="margin-bottom:6pt">Name / team: ______________________ &nbsp; Date: ____________</div><div style="flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:6pt">'
                + "".join(f'<div class="box" style="display:flex;flex-direction:column;padding:5pt"><span style="width:14pt;height:14pt;border:1.4pt solid var(--c);border-radius:4pt"></span><div style="font-size:11pt;margin-top:4pt">{x}</div></div>' for x in PH) + '</div>')
    own = pg("Make your own hunt", "Write or draw what to find", '<div class="small" style="margin-bottom:6pt">Hunt name: ______________________ &nbsp; Made by: ____________</div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt">'
              + "".join('<div style="display:flex;align-items:center;gap:7pt;border:.8pt solid #dee2e6;border-radius:6pt;padding:4pt 7pt"><span style="width:16pt;height:16pt;border:1.4pt solid var(--c);border-radius:4pt;flex:none"></span><div style="flex:1;border-bottom:.8pt solid #bbb;height:18pt"></div></div>' for _ in range(16)) + '</div>')
    return [cover] + [_hunt(*h) for h in HUNTS] + [colour, shapes_, alpha, photo, own, cert("HUNT CHAMPION", "Great finding!", "for completing the scavenger hunts")]

PRODUCTS = [("Number-Fill-In-Puzzles", "#1971c2", "#e7f5ff", fillin), ("Measurement-Worksheets", "#2f9e44", "#ebfbee", measure), ("Data-Handling-Worksheets", "#7048e8", "#f3f0ff", datahandling),
            ("Roman-Numerals-Worksheets", "#a61e4d", "#fff0f6", romans), ("Scavenger-Hunt-Pack", "#e67700", "#fff9db", scavenger)]
