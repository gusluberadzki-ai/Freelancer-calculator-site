# Round 32 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(32)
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

# 1. Sudoku puzzle book
def _sd_solve(g, limit=2):
    """Count solutions (up to limit) of a 81-list grid, 0 = empty."""
    rows = [0] * 9; cols = [0] * 9; bxs = [0] * 9; empt = []
    for i, v in enumerate(g):
        r, c = divmod(i, 9); b = (r // 3) * 3 + c // 3
        if v: m = 1 << v; rows[r] |= m; cols[c] |= m; bxs[b] |= m
        else: empt.append((i, r, c, b))
    cnt = [0]
    def rec(es):
        if cnt[0] >= limit: return
        if not es: cnt[0] += 1; return
        best = None; bm = 0; bc = 10
        for k, (i, r, c, b) in enumerate(es):
            m = ~(rows[r] | cols[c] | bxs[b]) & 0x3FE; n = bin(m).count("1")
            if n < bc: best, bm, bc = k, m, n
            if n <= 1: break
        if bc == 0: return
        i, r, c, b = es[best]; rest = es[:best] + es[best + 1:]
        while bm:
            m = bm & -bm; bm ^= m; rows[r] |= m; cols[c] |= m; bxs[b] |= m
            rec(rest); rows[r] ^= m; cols[c] ^= m; bxs[b] ^= m
            if cnt[0] >= limit: return
    rec(empt); return cnt[0]
def _sd_full():
    g = [0] * 81
    def fill(i):
        if i == 81: return True
        r, c = divmod(i, 9); nums = list(range(1, 10)); _r.shuffle(nums)
        for v in nums:
            if all(g[r * 9 + k] != v for k in range(9)) and all(g[k * 9 + c] != v for k in range(9)) and all(g[(r // 3 * 3 + a) * 9 + c // 3 * 3 + b] != v for a in range(3) for b in range(3)):
                g[i] = v
                if fill(i + 1): return True
                g[i] = 0
        return False
    fill(0); return g
def _sd_make(clues):
    best = None
    for _ in range(6):
        sol = _sd_full(); g = sol[:]; cells = list(range(41)); _r.shuffle(cells)
        for i in cells:
            if sum(1 for v in g if v) <= clues: break
            j = 80 - i; keep = (g[i], g[j]); g[i] = 0; g[j] = 0
            if _sd_solve(g) != 1: g[i], g[j] = keep
        n = sum(1 for v in g if v)
        if best is None or n < best[0]: best = (n, g[:], sol)
        if n <= clues: break
    return best[1], best[2]
def _sd_grid(g, cell="11mm", fs="17pt", sol=None):
    h = '<table style="border-collapse:collapse;margin:0 auto;border:2pt solid #222;width:auto;table-layout:fixed">'
    for r in range(9):
        h += "<tr>"
        for c in range(9):
            v = g[r * 9 + c]; st = f"width:{cell};height:{cell};padding:0;text-align:center;vertical-align:middle;font-size:{fs};border:.5pt solid #999;"
            if c % 3 == 2 and c < 8: st += "border-right:1.6pt solid #222;"
            if r % 3 == 2 and r < 8: st += "border-bottom:1.6pt solid #222;"
            if sol is not None and not v: txt = f'<span style="color:var(--c)">{sol[r * 9 + c]}</span>'
            else: txt = f"<b>{v}</b>" if v else ""
            h += f'<td style="{st}">{txt}</td>'
        h += "</tr>"
    return h + "</table>"
def sudoku():
    _r.seed(3201); levels = [("Easy", 40, 20), ("Medium", 32, 20), ("Hard", 27, 20)]; puz = []
    for name, cl, n in levels:
        for k in range(n): g, s = _sd_make(cl); puz.append((name, g, s))
    intro = pg("Sudoku", "60 puzzles · easy to hard", '<div class="box" style="font-size:10.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Fill every empty square with a number from 1 to 9 so that each row, each column and each 3×3 box contains every number exactly once. '
               + 'Every puzzle has one solution, and can be solved by logic alone: no guessing needed.<br><br><b>Tips</b><br>· Start with the rows, columns or boxes that are nearly full.<br>· For each number, scan the boxes to see where it is still allowed.<br>'
               + '· Write small pencil notes of the candidates in a square, then rub them out as you go.<br>· If a number can only go in one place in a row, column or box, it goes there.<br><br>'
               + 'Puzzles 1–20 are easy (about 40 clues), 21–40 medium (about 32) and 41–60 hard (about 27). Answers are at the back.</div>'
               + '<div class="lbl">My puzzle log: tick each one you finish</div><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:4pt;flex:1;grid-auto-rows:1fr">'
               + "".join(f'<div class="box" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding:2pt"><b style="font-size:11pt;color:var(--c)">{i + 1}</b><span class="small">☐ ___min</span></div>' for i in range(60)) + '</div>')
    pages = [intro]
    for i in range(0, 60, 2):
        body = ""
        for j in (i, i + 1):
            lv, g, s = puz[j]
            body += (f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div style="display:flex;justify-content:space-between;width:99mm;margin:0 auto 4pt"><b style="font-size:13pt;color:var(--c)">Puzzle {j + 1}</b>'
                     f'<span class="small">{lv} · {sum(1 for v in g if v)} clues · Time: ______</span></div>{_sd_grid(g)}</div>')
        pages.append(pg("Sudoku", f"{puz[i][0]}", body))
    for i in range(0, 60, 9):
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center"><b style="font-size:9pt;margin-bottom:2pt">{j + 1} · {puz[j][0]}</b>{_sd_grid(puz[j][1], "5.6mm", "8.5pt", sol=puz[j][2])}</div>' for j in range(i, min(i + 9, 60)))
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 9, 60)}", f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10pt 6pt;align-content:start">{cells}</div>'))
    return pages

# 2. Kids maze book
def _maze(w, h, seed):
    _r.seed(seed); seen = [[False] * w for _ in range(h)]; walls = {}  # (x,y,dir) open
    opn = set(); st = [(0, 0)]; seen[0][0] = True
    while st:
        x, y = st[-1]; nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < w and 0 <= y + dy < h and not seen[y + dy][x + dx]]
        if nb: nx, ny = _r.choice(nb); seen[ny][nx] = True; opn.add(frozenset([(x, y), (nx, ny)])); st.append((nx, ny))
        else: st.pop()
    prev = {(0, 0): None}; q = [(0, 0)]
    while q:
        c = q.pop(0)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + dx, c[1] + dy)
            if n not in prev and frozenset([c, n]) in opn: prev[n] = c; q.append(n)
    path = []; c = (w - 1, h - 1)
    while c: path.append(c); c = prev[c]
    return opn, path[::-1]
def _maze_svg(w, h, seed, solve=False, style="width:100%;flex:1;min-height:0"):
    opn, path = _maze(w, h, seed); s = 10; W, H = w * s, h * s; sw = max(1.0, 2.2 - w * 0.05); L_ = []
    for y in range(h):
        for x in range(w):
            if x < w - 1 and frozenset([(x, y), (x + 1, y)]) not in opn: L_.append(f"M{(x + 1) * s} {y * s}v{s}")
            if y < h - 1 and frozenset([(x, y), (x, y + 1)]) not in opn: L_.append(f"M{x * s} {(y + 1) * s}h{s}")
    L_.append(f"M0 {s}V{H}H{W}"); L_.append(f"M0 0H{W}V{H - s}")
    sol = ""
    if solve: sol = f'<polyline fill="none" stroke="var(--c)" stroke-width="{s * 0.35}" stroke-linecap="round" stroke-linejoin="round" points="{-s / 2},{s / 2} ' + " ".join(f"{x * s + s / 2},{y * s + s / 2}" for x, y in path) + f' {W + s / 2},{H - s / 2}"/>'
    return (f'<svg viewBox="{-s * 1.2} {-s * 0.6} {W + s * 2.4} {H + s * 1.2}" style="{style}" xmlns="http://www.w3.org/2000/svg">{sol}<path d="{"".join(L_)}" fill="none" stroke="#222" stroke-width="{sw}" stroke-linecap="square"/>'
            f'<circle cx="{-s * 0.55}" cy="{s / 2}" r="{s * 0.38}" fill="#40c057"/><path transform="translate({W + s * 0.6},{H - s / 2}) scale({s * 0.045})" d="M0,-10 L2.9,-4 L9.5,-3.1 L4.7,1.5 L5.9,8.1 L0,5 L-5.9,8.1 L-4.7,1.5 L-9.5,-3.1 L-2.9,-4Z" fill="#fab005" stroke="#e67700" stroke-width="1"/></svg>')
MZ = [(8, 8)] * 5 + [(10, 10)] * 5 + [(12, 12)] * 5 + [(14, 14)] * 5 + [(16, 16)] * 5 + [(18, 18)] * 5 + [(20, 20)] * 5 + [(24, 24)] * 5
MZN = ["Find the way to the star!", "Help the frog get home", "Off to the park", "Through the garden", "Find the treasure", "Rocket to the moon", "Through the forest", "Under the sea", "Castle adventure", "Snail trail",
       "Racing car track", "Find the honey", "To the lighthouse", "Puppy's bone", "Jungle path", "Find the ice cream", "Dragon's cave", "Space station", "Penguin slide", "Pirate island", "The great escape", "Train tracks", "Mountain climb", "Bunny's carrot",
       "Ancient pyramid", "Deep cave", "Robot factory", "Snowy trail", "Busy city", "Desert oasis", "Hedge maze", "Spider web", "Super maze", "Zigzag challenge", "Midnight maze", "Mega maze", "Champion maze", "Master maze", "Ultimate maze", "The final maze"]
def mazes():
    lv = lambda i: "Easy" if i < 10 else "Medium" if i < 20 else "Tricky" if i < 30 else "Expert"
    intro = pg("Maze Book", "40 mazes · ages 4–10", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>How to play</b><br>Start at the green dot and find a path to the star without crossing any lines. Use a pencil so you can rub out wrong turns. '
               + 'The mazes start easy and get bigger as you go: Easy (1–10), Medium (11–20), Tricky (21–30) and Expert (31–40). Answers are at the back.<br><br><b>Grown-ups:</b> mazes build pencil control, planning and patience. Let children try first; peek at the answers only if they get stuck.</div>'
               + '<div class="lbl">My maze tracker: colour a box each time you finish a maze</div><div style="display:grid;grid-template-columns:repeat(8,1fr);gap:5pt;flex:1;grid-auto-rows:1fr">'
               + "".join(f'<div class="box" style="display:flex;align-items:center;justify-content:center;font-size:16pt;font-weight:800;color:var(--c)">{i + 1}</div>' for i in range(40)) + '</div>')
    pages = [intro]
    for i, (w, h) in enumerate(MZ):
        pages.append(pg(f"Maze {i + 1}", f"{lv(i)} · {MZN[i]}", _maze_svg(w, h, 900 + i) + '<div class="small" style="display:flex;justify-content:space-between;margin-top:4pt"><span>● Start</span><span>Time: ______ &nbsp; Done ☐</span><span>★ Finish</span></div>'))
    for i in range(0, 40, 6):
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;min-height:0"><b style="font-size:9pt">Maze {j + 1}</b>{_maze_svg(*MZ[j], 900 + j, solve=True, style="width:100%;height:72mm")}</div>' for j in range(i, min(i + 6, 40)))
        pages.append(pg("Answers", f"Mazes {i + 1}–{min(i + 6, 40)}", f'<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:6pt 14pt;align-content:start">{cells}</div>'))
    cert = ('<div class="pg" style="align-items:center;justify-content:center;text-align:center;border:4pt double var(--c);border-radius:12pt;padding:30pt">'
            '<div style="font-size:14pt;letter-spacing:.2em;color:#777">MAZE MASTER</div><h1 style="font-size:40pt;margin:10pt 0">Amazing!</h1><div style="font-size:90pt;color:#ffd43b;-webkit-text-stroke:2pt #f08c00;line-height:1">★</div>'
            '<div style="font-size:14pt;margin-top:20pt">This certificate is for</div><div style="width:70%;border-bottom:1.2pt solid #999;height:36pt"></div>'
            '<div style="font-size:13pt;margin-top:16pt">for finishing ____ mazes</div><div style="display:flex;gap:40pt;margin-top:40pt;width:80%"><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Date</div><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Signed</div></div></div>')
    return pages + [cert]

# 3. Nurse report sheets
def _fish_cbc(w=120):
    return (f'<svg viewBox="0 0 120 50" style="width:{w}pt;height:{w * 50 / 120}pt"><g stroke="#888" stroke-width="1" fill="none"><path d="M10 5 L35 25 L10 45 M35 25 H85 M85 25 L110 5 M85 25 L110 45"/></g>'
            '<g font-size="6.5" fill="#999" text-anchor="middle"><text x="12" y="28">WBC</text><text x="60" y="20">Hgb</text><text x="60" y="38">Hct</text><text x="108" y="28">Plt</text></g></svg>')
def _fish_bmp(w=150):
    return (f'<svg viewBox="0 0 150 50" style="width:{w}pt;height:{w * 50 / 150}pt"><g stroke="#888" stroke-width="1" fill="none"><path d="M5 25 H115 M40 5 V45 M78 5 V45 M115 25 L135 5 M115 25 L135 45"/></g>'
            '<g font-size="6.5" fill="#999" text-anchor="middle"><text x="22" y="14">Na</text><text x="59" y="14">Cl</text><text x="96" y="14">BUN</text><text x="22" y="42">K</text><text x="59" y="42">CO2</text><text x="96" y="42">Cr</text><text x="140" y="28">Glu</text></g></svg>')
SYS = ["Neuro / LOC", "Cardiac", "Respiratory", "GI / diet", "GU / output", "Skin / wounds", "Pain", "Mobility / falls", "Psych / social", "Lines / drains / IV"]
def _pinfo(compact=False):
    f = ["Room", "Name", "Age / sex", "Code status", "Allergies", "Isolation", "Admitted for", "Doctor / team"]
    return '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:0 8pt">' + "".join(f'<div style="border-bottom:.7pt solid #c8c8c8;height:{17 if compact else 20}pt;font-size:7.5pt;color:#777;padding-top:2pt">{x}</div>' for x in f) + '</div>'
def nurse():
    def hour_row(start):
        hs = [f"{(start + k) % 24:02d}" for k in range(13)]
        return tbl(["Time"] + hs, ["9%"] + [""] * 13, 0, 0).replace("</table>", "".join(f"<tr style='height:16pt'><td style='font-size:7.5pt'>{x}</td>" + "<td></td>" * 13 + "</tr>" for x in ["Vitals", "Meds", "Assess", "Labs", "Other"]) + "</table>")
    one = pg("Patient Report", "1 patient · full shift", _pinfo()
             + row(box("History / background", lines(3)), box("Situation (why here, today's plan)", lines(3)))
             + '<div class="lbl">Vital signs</div>' + tbl(["Time", "BP", "HR", "RR", "Temp", "SpO2 / O2", "Pain", "BG", "Initials"], ["10%", "13%", "", "", "", "14%", "", "", ""], 4, 17)
             + '<div class="lbl">Systems</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:4pt 10pt">' + "".join(f'<div style="border-bottom:.7pt solid #c8c8c8;height:24pt;font-size:7.5pt;color:#777;padding-top:2pt">{x}</div>' for x in SYS) + '</div>'
             + row('<div><div class="lbl">Labs</div><div style="display:flex;gap:8pt;align-items:center">' + _fish_cbc(105) + _fish_bmp(130) + '</div>' + lines(1) + '</div>')
             + '<div class="lbl">Hourly plan</div>' + hour_row(7)
             + frow(box("To do", '<div style="overflow:hidden;flex:1;min-height:0">' + chks(20) + '</div>', extra="display:flex;flex-direction:column;overflow:hidden;min-height:0;margin-bottom:0"), fbox("Handover (SBAR) & notes")))
    def two_pt(i):
        return (f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:6pt;min-height:0;overflow:hidden"><b style="color:var(--c)">Patient {i}</b>' + _pinfo(True)
                + tbl(["Time", "BP", "HR", "RR", "Temp", "SpO2", "Pain"], ["12%", "16%", "", "", "", "", ""], 3, 15)
                + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 8pt">' + "".join(f'<div style="border-bottom:.7pt solid #c8c8c8;height:19pt;font-size:7pt;color:#777;padding-top:1pt">{x}</div>' for x in SYS[:9]) + '</div>'
                + '<div style="display:flex;gap:8pt;align-items:center;margin-top:3pt">' + _fish_cbc(80) + _fish_bmp(100) + '<div style="flex:1;font-size:7pt;color:#777">To do:</div></div>'
                + '<div style="flex:1;min-height:0;overflow:hidden">' + chks(12) + '</div></div>')
    two_p = pg("Patient Report", "2 patients", two_pt(1) + two_pt(2))
    def four_pt(i):
        return (f'<div class="box" style="display:flex;flex-direction:column;min-height:0;overflow:hidden"><b style="color:var(--c)">Patient {i}</b>'
                + "".join(f'<div style="border-bottom:.7pt solid #c8c8c8;height:15pt;font-size:7pt;color:#777;padding-top:1pt">{x}</div>' for x in ["Room / name / age", "Code / allergies / isolation", "Here for", "History", "Neuro · Cardiac · Resp", "GI · GU · Skin", "Lines / drains / IV", "Vitals", "Labs", "Meds due"])
                + '<div style="font-size:7pt;color:#777;margin-top:3pt">To do</div><div style="flex:1;min-height:0;overflow:hidden">' + chks(12) + '</div></div>')
    four = pg("Patient Report", "4 patients", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:6pt;flex:1;min-height:0">' + "".join(four_pt(i) for i in range(1, 5)) + '</div>')
    def timeline(start, lab_):
        hs = [f"{(start + k) % 24:02d}:00" for k in range(13)]
        return pg("Shift Timeline", lab_, ft(tbl(["Time", "Patient 1", "Patient 2", "Patient 3", "Patient 4", "Patient 5"], ["10%", "", "", "", "", ""], 0, 0).replace("</table>", "".join(f"<tr><td style='font-weight:600'>{h}</td><td></td><td></td><td></td><td></td><td></td></tr>" for h in hs) + "</table>"))
                  + row(box("Room / name for each column", lines(2)), box("Reminders", lines(2))))
    meds = pg("Medication Times", "Plan your med passes", ft(tbl(["Patient / room", "Medication & dose", "Route", "Times due", "Given ✓", "Notes"], ["15%", "27%", "8%", "16%", "10%", ""], 26, 20)))
    hand = pg("Handover (SBAR)", "", "".join(box(f"Patient {i}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 10pt">' + "".join(f'<div style="border-bottom:.7pt solid #c8c8c8;height:20pt;font-size:7.5pt;color:#777;padding-top:2pt">{x}</div>' for x in ["S · Situation", "B · Background", "A · Assessment", "R · Recommendation", "Pending / follow up", "Family / other"]) + '</div>', extra="flex:1;margin-bottom:6pt") for i in range(1, 5)))
    log = pg("Shift Log", "Learning & reflection", ft(tbl(["Date", "Unit", "Shift", "Patients", "Something I learned / did well", "Next time"], ["11%", "11%", "8%", "9%", "", "22%"], 22, 26)))
    return [one, two_p, four, timeline(7, "Day shift 07:00–19:00"), timeline(19, "Night shift 19:00–07:00"), meds, hand, log]

# 4. Large print word search
WS_THEMES = [("Garden", "ROSE TULIP SPADE HOSE SHED BENCH LAWN DAISY FENCE POND SEEDS COMPOST HEDGE WEEDS POTS"), ("In the Kitchen", "KETTLE TOASTER OVEN SPOON FORK LADLE WHISK APRON PLATE BOWL GRATER TEAPOT SINK MUG JUG"),
             ("Weather", "SUNNY RAIN CLOUD STORM SNOW FROST BREEZE THUNDER FOG HAIL DRIZZLE RAINBOW WIND MIST SLEET"), ("Seaside", "BEACH WAVES SHELL SAND PIER CRAB GULL TIDE YACHT DUNES ROCKPOOL SPADE BUCKET SURF HARBOUR"),
             ("Birds", "ROBIN WREN SPARROW OWL EAGLE HERON SWAN DUCK FINCH CROW MAGPIE THRUSH PIGEON GOOSE PARROT"), ("Fruit", "APPLE BANANA CHERRY GRAPE LEMON MANGO MELON ORANGE PEACH PEAR PLUM KIWI LIME APRICOT FIG"),
             ("Vegetables", "CARROT ONION POTATO LEEK CABBAGE PEAS BEANS CELERY TURNIP RADISH SPINACH PEPPER MARROW SWEDE KALE"), ("Music", "PIANO VIOLIN GUITAR DRUM FLUTE HARP CELLO TRUMPET CHOIR SONG MELODY RHYTHM TEMPO BASS OBOE"),
             ("Trees", "OAK ASH BEECH BIRCH ELM PINE WILLOW MAPLE CEDAR HOLLY YEW LARCH ALDER POPLAR ROWAN"), ("Baking", "FLOUR SUGAR BUTTER EGGS SCONE MUFFIN BREAD DOUGH OVEN ICING CAKE TART PASTRY YEAST WHISK"),
             ("Animals", "LION TIGER ZEBRA HORSE RABBIT MOUSE BADGER OTTER BEAR WOLF FOX DEER MOOSE CAMEL GIRAFFE"), ("Colours", "RED BLUE GREEN YELLOW PURPLE ORANGE PINK BROWN BLACK WHITE GREY SILVER GOLD TEAL CREAM"),
             ("Travel", "TICKET PASSPORT SUITCASE TRAIN PLANE HOTEL MAP CRUISE JOURNEY ROUTE BEACH TOUR CAMERA LUGGAGE VISA"), ("Breakfast", "TOAST CEREAL PORRIDGE BACON EGGS JUICE COFFEE TEA HONEY JAM MUFFIN MILK YOGURT WAFFLE CROISSANT"),
             ("Autumn", "LEAVES ACORN CONKER PUMPKIN HARVEST APPLE SCARF MIST BONFIRE CHESTNUT SQUIRREL OCTOBER RAKE BOOTS GOLDEN"), ("Winter", "SNOW FROST SCARF GLOVES ICICLE SLEDGE COCOA BLANKET FIRESIDE SNOWMAN BOOTS WOOLLY CHILLY ICE JANUARY"),
             ("Spring", "BLOSSOM LAMB DAFFODIL TULIP NEST EGGS SHOWER BUDS BLUEBELL APRIL MEADOW SEEDLING CHICK BUNNY GREEN"), ("Summer", "SUNSHINE PICNIC HOLIDAY ICECREAM SANDALS BARBECUE SWIM SUNHAT LEMONADE CAMPING DAISY JULY GARDEN BEACH SALAD"),
             ("Sports", "TENNIS GOLF RUGBY CRICKET HOCKEY ROWING BOXING SKIING DARTS SNOOKER CYCLING RUNNING NETBALL BOWLS ARCHERY"), ("Jobs", "DOCTOR NURSE TEACHER BAKER FARMER PILOT CHEF BUILDER DENTIST VET LAWYER PLUMBER ARTIST WRITER POLICE"),
             ("Body", "HEAD SHOULDER KNEE ELBOW ANKLE WRIST THUMB FINGER HEART LUNGS SPINE CHIN NOSE EAR TOOTH"), ("Hobbies", "KNITTING READING PAINTING FISHING CHESS BAKING SEWING HIKING DANCING SINGING CROCHET GARDENING PUZZLES CARDS BINGO"),
             ("Countries", "FRANCE SPAIN ITALY GREECE PORTUGAL NORWAY SWEDEN POLAND IRELAND EGYPT CANADA MEXICO BRAZIL INDIA JAPAN"), ("Space", "PLANET COMET STAR MOON ORBIT ROCKET GALAXY METEOR SATURN MARS VENUS JUPITER NEBULA ASTEROID COSMOS"),
             ("Ocean", "WHALE DOLPHIN SHARK CORAL OCTOPUS SQUID SEAL TURTLE REEF KELP STARFISH LOBSTER PLANKTON CURRENT DEPTHS"), ("Insects", "BEE ANT WASP BEETLE MOTH MIDGE CRICKET LADYBIRD BUTTERFLY DRAGONFLY GNAT FLEA TERMITE HORNET APHID"),
             ("Flowers", "ROSE LILY POPPY DAISY IRIS ORCHID PEONY TULIP VIOLET LAVENDER SUNFLOWER MARIGOLD PANSY DAHLIA ASTER"), ("At Home", "SOFA TABLE CHAIR LAMP CURTAIN CARPET CLOCK MIRROR SHELF PILLOW DRAWER RADIATOR DOOR WINDOW STAIRS"),
             ("Things That Fly", "KITE BALLOON PLANE ROCKET BIRD BAT BEE GLIDER DRONE JET HELICOPTER BUTTERFLY FRISBEE CLOUD AIRSHIP"), ("Celebrations", "BIRTHDAY WEDDING PARTY CAKE CANDLES BALLOONS PRESENTS CARDS TOAST DANCE MUSIC FAMILY FEAST GUESTS CHEERS")]
WS_DIRS = [(1, 0), (0, 1), (1, 1), (1, -1), (-1, 0), (0, -1), (-1, -1), (-1, 1)]
def _ws_make(words, n, seed):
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
            letters = "".join(words); 
            for yy in range(n):
                for xx in range(n):
                    if not g[yy][xx]: g[yy][xx] = _r.choice(letters)
            return g, placed
    raise RuntimeError("could not place")
def _ws_grid(g, cell, fs, mark=None):
    n = len(g); on = set(c for p in (mark or []) for c in p)
    return ('<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed;border:1.2pt solid #999">' + "".join("<tr>" + "".join(
        f'<td style="width:{cell};height:{cell};padding:0;text-align:center;vertical-align:middle;font-size:{fs};font-weight:600;border:none;{"background:var(--s);color:var(--c);font-weight:800" if (x, y) in on else ("color:#bbb" if mark is not None else "")}">{g[y][x]}</td>' for x in range(n)) + "</tr>" for y in range(n)) + "</table>")
def wordsearch():
    N = 15; puz = [(t, ws.split(), *_ws_make(ws.split(), N, 3300 + i)) for i, (t, ws) in enumerate(WS_THEMES)]
    intro = pg("Large Print Word Search", "30 themed puzzles", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Find every word from the list hidden in the grid. Words go across, down and diagonally, and a few go backwards. '
               + 'Circle each word in the grid and tick it off the list. Letters can be shared between words.<br><br>Big, bold letters make these easy on the eyes. Answers are at the back.</div>'
               + '<div class="lbl">Puzzle log</div>' + ft(tbl(["No.", "Theme", "Found all ✓", "No.", "Theme", "Found all ✓"], ["7%", "", "13%", "7%", "", "13%"], 0, 0).replace("</table>", "".join(
                   f"<tr><td>{i + 1}</td><td>{puz[i][0]}</td><td></td><td>{i + 16}</td><td>{puz[i + 15][0]}</td><td></td></tr>" for i in range(15)) + "</table>")))
    pages = [intro]
    for i, (t, ws, g, pl) in enumerate(puz):
        wl = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2pt 10pt;margin-top:8pt">' + "".join(f'<div style="display:flex;align-items:center;gap:6pt;font-size:13pt;font-weight:600;border-bottom:.7pt solid #e0e0e0;height:20pt"><span style="width:9pt;height:9pt;border:1pt solid #888;border-radius:2pt;flex:none"></span>{w}</div>' for w in sorted(ws)) + '</div>'
        pages.append(pg(f"{i + 1}. {t}", "Find all 15 words", '<div style="flex:1;display:flex;align-items:center">' + _ws_grid(g, "10.6mm", "19pt") + '</div>' + wl))
    for i in range(0, 30, 4):
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center"><b style="font-size:10pt;margin-bottom:3pt">{j + 1}. {puz[j][0]}</b>{_ws_grid(puz[j][2], "5.4mm", "8.5pt", mark=puz[j][3])}</div>' for j in range(i, min(i + 4, 30)))
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 4, 30)}", f'<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:14pt 10pt;align-content:start">{cells}</div>'))
    return pages

# 5. Scissor skills cutting practice
def _band(d, guide=True):
    return ((f'<path d="{d}" fill="none" stroke="var(--s)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>' if guide else "")
            + f'<path d="{d}" fill="none" stroke="#333" stroke-width="1.1" stroke-dasharray="4 3" stroke-linejoin="round"/>')
def _scis(x, y): return f'<text x="{x}" y="{y + 3.5}" font-size="11" fill="var(--c)" text-anchor="middle">✂</text>'
def _end(x, y): return f'<circle cx="{x}" cy="{y}" r="4" fill="#ffd43b" stroke="#f08c00" stroke-width=".8"/>'
def _strips(kind, n, amp=10, per=20, guide=True):
    rows = []; top = 12; gap = (232 - top) / n
    for i in range(n):
        y = top + gap * i + gap / 2; x0, x1 = 16, 172
        if kind == "straight": d = f"M{x0} {y}H{x1}"
        elif kind == "zigzag":
            k = int((x1 - x0) / (per / 2)); d = f"M{x0} {y}" + "".join(f"L{x0 + (j + 1) * (x1 - x0) / k:.1f} {y + (amp / 2 if j % 2 == 0 else -amp / 2):.1f}" for j in range(k - 1)) + f"L{x1} {y}"
        elif kind == "wave":
            k = int((x1 - x0) / per); s_ = (x1 - x0) / k; d = f"M{x0} {y}" + "".join(f"Q{x0 + s_ * j + s_ / 4:.1f} {y - amp:.1f} {x0 + s_ * j + s_ / 2:.1f} {y}T{x0 + s_ * (j + 1):.1f} {y}" for j in range(k))
        elif kind == "steps":
            k = int((x1 - x0) / per); s_ = (x1 - x0) / k; d = f"M{x0} {y}" + "".join(f"H{x0 + s_ * j + s_ / 2:.1f}V{y + (amp / 2 if j % 2 == 0 else -amp / 2):.1f}" if False else f"H{x0 + s_ * (j + .5):.1f}V{y - amp / 2:.1f}H{x0 + s_ * (j + 1):.1f}V{y:.1f}" for j in range(k))
        elif kind == "bumps":
            k = int((x1 - x0) / per); s_ = (x1 - x0) / k; d = f"M{x0} {y}" + "".join(f"A{s_ / 2:.1f} {s_ / 2:.1f} 0 0 1 {x0 + s_ * (j + 1):.1f} {y}" for j in range(k))
        rows.append(_band(d, guide) + _scis(x0 - 8, y) + _end(x1 + 6, y))
    return rows
def _svgpage(t, right, inner, tip):
    return pg(t, right, f'<svg viewBox="0 0 190 240" style="width:100%;flex:1;min-height:0" xmlns="http://www.w3.org/2000/svg">{"".join(inner) if isinstance(inner, list) else inner}</svg><div class="small" style="margin-top:4pt">{tip} · Name: ______________</div>')
def _spiral(cx, cy, turns, gap):
    import math
    pts = []; tmax = turns * 2 * math.pi
    for k in range(int(turns * 60) + 1):
        th = tmax * k / (turns * 60); r_ = gap * th / (2 * math.pi) + 2; pts.append(f"{cx + r_ * math.cos(th):.1f} {cy + r_ * math.sin(th):.1f}")
    return "M" + " L".join(pts[::-1])
SHAPES = {"circle": "M0 -30 A30 30 0 1 1 0 30 A30 30 0 1 1 0 -30Z", "square": "M-28 -28H28V28H-28Z", "triangle": "M0 -32L32 26H-32Z", "heart": "M0 28 C-40 0 -30 -32 0 -14 C30 -32 40 0 0 28Z",
          "star": "M0,-32 L9,-11 L31,-10 L14,4 L20,27 L0,14 L-20,27 L-14,4 L-31,-10 L-9,-11Z", "diamond": "M0 -32L26 0L0 32L-26 0Z", "hexagon": "M-16 -28H16L32 0L16 28H-16L-32 0Z", "leaf": "M-32 0 Q0 -34 32 0 Q0 34 -32 0Z",
          "oval": "M0 -22 A34 22 0 1 1 0 22 A34 22 0 1 1 0 -22Z", "cloud": "M-30 14 A12 12 0 0 1 -22 -8 A16 16 0 0 1 6 -18 A14 14 0 0 1 28 -4 A10 10 0 0 1 30 14Z", "house": "M-26 30V-4L0 -30L26 -4V30Z", "fish": "M-30 0 C-14 -22 14 -22 22 0 L36 -14 V14 L22 0 C14 22 -14 22 -30 0Z"}
def scissors():
    intro = pg("Scissor Skills", "Cutting practice · ages 3–6", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>Cutting builds hand strength, control and coordination for writing. Use child-safe scissors and sit with your child. '
               + 'Show them the "thumb on top" grip and to turn the paper, not the scissors, for curves. Start at the scissors ✂ and cut along the dashed line to the yellow dot. The shaded band gives a wider target to begin with; later pages drop it.<br><br>'
               + 'Order: straight lines, zigzags, waves, steps and bumps, then spirals and shapes. Print on thicker paper if you can. A little and often works best: one page a day is plenty.</div>'
               + '<div class="lbl">My cutting chart: colour a star for every page you finish</div><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:6pt;flex:1;grid-auto-rows:1fr">'
               + "".join(f'<div class="box" style="display:flex;flex-direction:column;align-items:center;justify-content:center"><span style="font-size:22pt;color:#fff;-webkit-text-stroke:1.2pt #999">★</span><b class="small">{i + 1}</b></div>' for i in range(24)) + '</div>')
    P = [_svgpage("1. Straight Lines", "Big and easy", _strips("straight", 5), "Cut along the dashed lines"), _svgpage("2. Straight Lines", "Closer together", _strips("straight", 8), "Keep the paper still and cut slowly"),
         _svgpage("3. Gentle Zigzags", "", _strips("zigzag", 5, amp=12, per=36), "Stop at each corner, turn the paper, then keep cutting"), _svgpage("4. Zigzags", "", _strips("zigzag", 6, amp=16, per=24), "Stop, turn, cut"),
         _svgpage("5. Pointy Zigzags", "", _strips("zigzag", 7, amp=18, per=16), "Little cuts at the points"), _svgpage("6. Gentle Waves", "", _strips("wave", 5, amp=8, per=40), "Turn the paper slowly as you cut"),
         _svgpage("7. Waves", "", _strips("wave", 6, amp=12, per=28), "Smooth and slow"), _svgpage("8. Big Waves", "", _strips("wave", 6, amp=16, per=22), "Turn the paper, not the scissors"),
         _svgpage("9. Steps", "", _strips("steps", 5, amp=16, per=36), "Stop at every corner"), _svgpage("10. Small Steps", "", _strips("steps", 6, amp=14, per=24), "Corner, turn, cut"),
         _svgpage("11. Bumps", "", _strips("bumps", 5, per=26), "Round and round"), _svgpage("12. Little Bumps", "", _strips("bumps", 6, per=18), "Small curves: go slowly"),
         _svgpage("13. Mixed Lines", "No guide band", [_strips(k, 6, amp=14, per=24, guide=False)[i] for i, k in enumerate(["straight", "straight", "zigzag", "zigzag", "wave", "wave"])], "Can you cut without the band?"),
         _svgpage("14. Zigzags & Waves", "No guide band", _strips("zigzag", 6, amp=16, per=22, guide=False)[:3] + _strips("wave", 6, amp=14, per=24, guide=False)[3:], "Slow and steady"),
         _svgpage("15. Snail Spiral", "", _band(_spiral(95, 120, 3, 24)) + _scis(95 + 74 + 9, 120) + _end(97, 121), "Start outside and spiral in to the middle"),
         _svgpage("16. Tight Spiral", "No guide band", _band(_spiral(95, 120, 4.5, 17), False) + _scis(95 + 78 + 9, 120) + _end(97, 121), "Keep turning the paper")]
    def shp(names, cols, sc, guide=True):
        out = []; rows_ = (len(names) + cols - 1) // cols
        for k, nm in enumerate(names):
            cx = 190 / cols * (k % cols + .5); cy = 12 + (228 / rows_) * (k // cols + .5)
            out.append(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({sc})">' + _band(SHAPES[nm], guide).replace('stroke-width="9"', f'stroke-width="{9 / sc:.1f}"').replace('stroke-width="1.1"', f'stroke-width="{1.1 / sc:.2f}"').replace('stroke-dasharray="4 3"', f'stroke-dasharray="{4 / sc:.1f} {3 / sc:.1f}"') + '</g>')
            out.append(f'<text x="{cx:.1f}" y="{cy + 34 * sc + 9:.1f}" font-size="6" fill="#999" text-anchor="middle">{nm}</text>')
        return out
    P += [_svgpage("17. Circle & Square", "", shp(["circle", "square"], 1, 1.45), "Cut out each shape"), _svgpage("18. Triangle & Diamond", "", shp(["triangle", "diamond"], 1, 1.45), "Stop at the corners"),
          _svgpage("19. Heart & Star", "", shp(["heart", "star"], 1, 1.45), "Tricky corners on the star!"), _svgpage("20. Six Shapes", "", shp(["circle", "square", "triangle", "heart", "oval", "hexagon"], 2, 1.0), "Cut out all six"),
          _svgpage("21. Leaf, Cloud & More", "", shp(["leaf", "cloud", "house", "fish"], 2, 1.25), "Curves and corners"), _svgpage("22. Shapes Challenge", "No guide band", shp(["star", "heart", "diamond", "hexagon", "leaf", "fish"], 2, 1.0, False), "Cut out all six"),
          _svgpage("23. Cut & Stick Picture", "Make a house", shp(["square", "triangle", "square", "circle"], 2, 1.25), "Cut out the shapes and stick them together to make a house with a sun"),
          _svgpage("24. Free Cutting", "My own lines", _strips("straight", 1, guide=False)[:0] + [f'<rect x="10" y="10" width="170" height="222" rx="6" fill="none" stroke="#ccc" stroke-width=".8"/><text x="95" y="24" font-size="7" fill="#999" text-anchor="middle">Draw your own lines and shapes, then cut them out!</text>'], "Grown-up draws, child cuts")]
    cert = ('<div class="pg" style="align-items:center;justify-content:center;text-align:center;border:4pt double var(--c);border-radius:12pt;padding:30pt">'
            '<div style="font-size:14pt;letter-spacing:.2em;color:#777">SUPER CUTTER</div><h1 style="font-size:40pt;margin:10pt 0">Snip snip hooray!</h1><div style="font-size:80pt;color:var(--c);line-height:1">✂</div>'
            '<div style="font-size:14pt;margin-top:20pt">This certificate is for</div><div style="width:70%;border-bottom:1.2pt solid #999;height:36pt"></div>'
            '<div style="font-size:13pt;margin-top:16pt">for finishing the cutting practice book</div><div style="display:flex;gap:40pt;margin-top:40pt;width:80%"><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Date</div><div style="flex:1;border-top:1pt solid #999;padding-top:4pt" class="small">Signed</div></div></div>')
    return [intro] + P + [cert]

PRODUCTS = [("Sudoku-Puzzle-Book", "#364fc7", "#edf2ff", sudoku), ("Kids-Maze-Book", "#2f9e44", "#ebfbee", mazes), ("Nurse-Report-Sheets", "#0c8599", "#e3fafc", nurse),
            ("Large-Print-Word-Search", "#c2255c", "#fff0f6", wordsearch), ("Scissor-Skills-Cutting-Practice", "#e8590c", "#fff4e6", scissors)]
