# Round 35 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(35)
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
import itertools, json, pathlib
def _vis(seq):
    m = 0; c = 0
    for v in seq:
        if v > m: m = v; c += 1
    return c
_PC = {}
def _perms(n):
    if n not in _PC:
        ps = list(itertools.permutations(range(1, n + 1)))
        _PC[n] = [(p, sum(1 << (c * n + v - 1) for c, v in enumerate(p)), _vis(p), _vis(p[::-1])) for p in ps]
    return _PC[n]
def _sky_count(n, clues, limit=2):
    T, B, Lc, R = clues
    rows_ok = [[(p, m) for p, m, l, rr in _perms(n) if (Lc[r] is None or l == Lc[r]) and (R[r] is None or rr == R[r])] for r in range(n)]
    order = sorted(range(n), key=lambda r: len(rows_ok[r]))
    cnt = [0]; grid = [None] * n
    def colok(final):
        for c in range(n):
            if T[c] is None and B[c] is None: continue
            col = [grid[k][c] for k in range(n)]
            if T[c] is not None and _vis(col) != T[c]: return False
            if B[c] is not None and _vis(col[::-1]) != B[c]: return False
        return True
    def rec(i, used):
        if i == n:
            if colok(True): cnt[0] += 1
            return
        r = order[i]
        for p, m in rows_ok[r]:
            if m & used: continue
            grid[r] = p
            rec(i + 1, used | m)
            if cnt[0] >= limit: return
        grid[r] = None
    rec(0, 0); return cnt[0]
def _latin(n, seed):
    _r.seed(seed)
    while True:
        g = []; ok = True
        for r in range(n):
            for _ in range(200):
                p = list(range(1, n + 1)); _r.shuffle(p)
                if all(p[c] != g[k][c] for k in range(r) for c in range(n)): g.append(p); break
            else: ok = False; break
        if ok: return g
def _clues(S, n):
    return [[_vis([S[r][c] for r in range(n)]) for c in range(n)], [_vis([S[r][c] for r in range(n)][::-1]) for c in range(n)], [_vis(S[r]) for r in range(n)], [_vis(S[r][::-1]) for r in range(n)]]
def _sky_make(n, seed):
    S = _latin(n, seed); full = _clues(S, n)
    if _sky_count(n, full) != 1: return None
    cl = [list(x) for x in full]; idx = [(s, i) for s in range(4) for i in range(n)]; _r.seed(seed * 7 + 1); _r.shuffle(idx)
    for s, i in idx:
        v = cl[s][i]; cl[s][i] = None
        if _sky_count(n, cl) != 1: cl[s][i] = v
    return S, cl
def _sky_html(n, S, cl, cell, fs, sol=False):
    T, B, Lc, R = cl; cfs = f"calc({fs} * .8)"
    cols = " ".join([f"calc({cell} * .7)"] + [cell] * n + [f"calc({cell} * .7)"])
    h = f'<div style="display:grid;grid-template-columns:{cols};grid-template-rows:{cols};margin:0 auto;justify-content:center">'
    clue = lambda v: f'<div style="display:flex;align-items:center;justify-content:center;font-size:{cfs};font-weight:800;color:var(--c)">{"" if v is None else v}</div>'
    h += "<div></div>" + "".join(clue(T[c]) for c in range(n)) + "<div></div>"
    for r in range(n):
        h += clue(Lc[r]) + "".join(f'<div style="border:1.2pt solid #555;margin:-0.6pt;display:flex;align-items:center;justify-content:center;font-size:{fs};font-weight:700;color:var(--c)">{S[r][c] if sol else ""}</div>' for c in range(n)) + clue(R[r])
    h += "<div></div>" + "".join(clue(B[c]) for c in range(n)) + "<div></div>"
    return h + "</div>"
def skyscrapers():
    spec = [4] * 10 + [5] * 25 + [6] * 15; puz = []; sd = 4400
    # 6x6 puzzles are slow to make in Python, so they were generated once (seeds via _sky_make, 45 s cap each) and stored in sky6_round35.json
    hard = json.load(open(pathlib.Path(__file__).parent / "sky6_round35.json"))
    for n in spec:
        if n == 6: _sd, S, cl = hard.pop(0); puz.append((n, S, cl)); continue
        while True:
            res = _sky_make(n, sd); sd += 1
            if res: break
        puz.append((n,) + res)
    lvl = lambda i: "Easy 4×4" if i < 10 else ("Medium 5×5" if i < 35 else "Hard 6×6")
    ex = puz[0]
    intro = pg("Skyscrapers", "50 puzzles · 4×4 to 6×6", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Each square holds a skyscraper from 1 to the size of the grid (1 to 4 in a 4×4 grid). Every row and every column has one building of each height. '
               + 'The numbers around the edge tell you how many buildings you can see from that side, looking along the row or column: taller buildings hide shorter ones behind them.<br><br><b>Tips</b><br>'
               + '· A clue of 1 means the tallest building is right next to it.<br>· A clue equal to the grid size means the heights climb 1, 2, 3… from that side.<br>· Next to a big clue, the first building must be short.<br>'
               + '· Every puzzle has exactly one answer and can be solved by logic alone.<br><br>Ten easy 4×4 puzzles, 25 medium 5×5 and 15 hard 6×6. Answers are at the back.</div>'
               + '<div class="lbl">Example and its answer</div><div style="display:flex;justify-content:space-around;align-items:center;margin:6pt 0">' + _sky_html(ex[0], ex[1], ex[2], "13mm", "18pt") + _sky_html(ex[0], ex[1], ex[2], "13mm", "18pt", True) + '</div>'
               + '<div class="lbl">Puzzle log</div><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:3pt;flex:1;grid-auto-rows:1fr">' + "".join(f'<div class="box" style="padding:2pt;text-align:center;font-weight:700;font-size:9pt;margin:0">{i + 1}</div>' for i in range(50)) + '</div>')
    pages = [intro]
    for i in range(0, 50, 2):
        n = puz[i][0]; cell = {4: "19mm", 5: "15.5mm", 6: "13mm"}[n]; fs = {4: "24pt", 5: "21pt", 6: "18pt"}[n]
        body = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:{"1pt dashed #ccc" if j == i else "none"}"><div style="display:flex;justify-content:space-between;margin-bottom:4pt"><b style="color:var(--c);font-size:13pt">Puzzle {j + 1}</b><span class="small">{lvl(j)} · Time: ______</span></div>'
                       + _sky_html(*puz[j], cell, fs) + '</div>' for j in (i, i + 1))
        pages.append(pg("Skyscrapers", f"Puzzles {i + 1}–{i + 2}", body))
    for i in range(0, 50, 12):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 12, 50)}", '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12pt 8pt;align-content:start">' + "".join(
            f'<div style="text-align:center"><b style="font-size:10pt">{j + 1}</b>' + _sky_html(*puz[j], "6.2mm", "10pt", True) + '</div>' for j in range(i, min(i + 12, 50))) + '</div>'))
    return pages

# 2. Word scramble puzzle book
def _scr(w, seed):
    _r.seed(seed)
    for _ in range(50):
        l = list(w); _r.shuffle(l); s = "".join(l)
        if s != w and s != w[::-1]: return s
    return w[::-1]
def scramble():
    puz = []
    for i, (t, ws) in enumerate(WS_THEMES):
        words = [w for w in ws.split() if len(w) <= 9][:12]; puz.append((t, [(w, _scr(w, 6600 + i * 20 + k)) for k, w in enumerate(words)]))
    intro = pg("Word Scramble", "30 themed puzzles · 360 words", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Each puzzle has a theme and 12 scrambled words. Unscramble the letters to find each word and write it in the boxes. '
               + 'The theme at the top of the page is your clue. Words get a little longer as you go down the page.<br><br><b>Tips</b><br>· Look for common pairs like TH, SH, CH, ER and ING.<br>· Find the vowels first and try putting them between the other letters.<br>· Stuck? Skip it and come back; solving the others often helps. Answers are at the back.</div>'
               + '<div class="lbl">Puzzle log</div>' + ft(tbl(["No.", "Theme", "Score /12", "No.", "Theme", "Score /12"], ["7%", "", "12%", "7%", "", "12%"], 0, 0).replace("</table>", "".join(
                   f"<tr><td>{i + 1}</td><td>{puz[i][0]}</td><td></td><td>{i + 16}</td><td>{puz[i + 15][0]}</td><td></td></tr>" for i in range(15)) + "</table>")))
    pages = [intro]
    for i, (t, ws) in enumerate(puz):
        ws = sorted(ws, key=lambda x: (len(x[0]), x[1]))
        rows = "".join(f'<div style="display:flex;align-items:center;gap:12pt;border-bottom:.7pt solid #eee;flex:1"><span class="small" style="width:16pt">{k + 1}.</span><span style="font-size:17pt;font-weight:800;letter-spacing:.18em;width:170pt;color:var(--c)">{s}</span>'
                       + '<span style="display:flex;gap:3pt">' + f'<span style="width:19pt;height:23pt;border:1.2pt solid #999;border-radius:2pt"></span>' * len(w) + '</span></div>' for k, (w, s) in enumerate(ws))
        pages.append(pg(f"{i + 1}. {t}", "Unscramble 12 words", f'<div style="flex:1;display:flex;flex-direction:column">{rows}</div>'))
    for i in range(0, 30, 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{i + 6}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">{j + 1}. {puz[j][0]}</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:2pt 8pt;margin-top:4pt;font-size:9.5pt">' + "".join(f'<span><span class="small">{s} =</span> <b>{w}</b></span>' for w, s in sorted(puz[j][1], key=lambda x: (len(x[0]), x[1]))) + '</div></div>' for j in range(i, i + 6)) + '</div>'))
    return pages

# 3. Multiplication & division worksheets
def _md(kind, n, seed):
    _r.seed(seed); out = []
    while len(out) < n:
        if kind == "x":
            t = _r.randint(2, 12); b = _r.randint(1, 12); q = (t, "×", b, t * b)
        elif kind == "d":
            t = _r.randint(2, 12); b = _r.randint(1, 12); q = (t * b, "÷", t, b)
        elif kind == "x21": a = _r.randint(12, 99); b = _r.randint(2, 9); q = (a, "×", b, a * b)
        elif kind == "x31": a = _r.randint(102, 999); b = _r.randint(2, 9); q = (a, "×", b, a * b)
        elif kind == "x22": a = _r.randint(12, 99); b = _r.randint(11, 39); q = (a, "×", b, a * b)
        elif kind == "dn": b = _r.randint(2, 9); a = b * _r.randint(12, 99); q = (a, "÷", b, a // b)
        elif kind == "dr":
            b = _r.randint(3, 9); a = b * _r.randint(11, 99) + _r.randint(1, b - 1); q = (a, "÷", b, f"{a // b} r {a % b}")
        elif kind == "miss":
            t = _r.randint(2, 12); b = _r.randint(2, 12); f_ = _r.choice(["a", "b", "d"]); q = (t, b, f_, t * b)
        if q not in out: out.append(q)
    return out
MD_LEVELS = [("Times tables ×2 to ×12", "x", "h"), ("Times tables ×2 to ×12", "x", "h"), ("Division facts", "d", "h"), ("Division facts", "d", "h"), ("Missing numbers", "miss", "h"), ("Missing numbers", "miss", "h"),
             ("2-digit × 1-digit", "x21", "c"), ("2-digit × 1-digit", "x21", "c"), ("3-digit × 1-digit", "x31", "c"), ("3-digit × 1-digit", "x31", "c"), ("2-digit × 2-digit", "x22", "c"), ("2-digit × 2-digit", "x22", "c"),
             ("Short division", "dn", "b"), ("Short division", "dn", "b"), ("Division with remainders", "dr", "b"), ("Division with remainders", "dr", "b")]
BLANK = '<span style="display:inline-block;width:44pt;border-bottom:1.2pt solid #999;height:22pt;vertical-align:bottom"></span>'
def _mdsheet(i, name, kind, lay):
    if lay == "h":
        ps = _md(kind, 30, 5500 + i); items = []; ans = []
        for k, q in enumerate(ps):
            if kind == "miss":
                t, b, f_, p = q
                s = {"a": f"{BLANK} × {b} = {p}", "b": f"{t} × {BLANK} = {p}", "d": f"{p} ÷ {BLANK} = {b}"}[f_]; ans.append({"a": t, "b": b, "d": t}[f_])
            else: s = f"{q[0]} {q[1]} {q[2]} = {BLANK}"; ans.append(q[3])
            items.append(f'<div style="display:flex;align-items:center;font-size:19pt;font-weight:600;border-bottom:.6pt solid #eee;gap:4pt"><span class="small" style="width:22pt">{k + 1}.</span>{s}</div>')
        body = '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>'
    elif lay == "c":
        nq = 12 if kind == "x22" else 16; ps = _md(kind, nq, 5500 + i); ans = [q[3] for q in ps]; cols = 4
        hgt = "62pt" if kind == "x22" else "30pt"
        body = f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:6pt;flex:1">' + "".join(
            f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="small" style="align-self:flex-start">{k + 1}.</span><div style="font-size:23pt;font-weight:600;text-align:right;font-variant-numeric:tabular-nums;line-height:1.2">'
            f'<div>{a}</div><div style="border-bottom:1.6pt solid #333;padding-bottom:2pt">× {b}</div><div style="height:{hgt}"></div></div></div>' for k, (a, _, b, _x) in enumerate(ps)) + '</div>'
    else:
        ps = _md(kind, 12, 5500 + i); ans = [q[3] for q in ps]
        body = '<div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(
            f'<div style="display:flex;flex-direction:column;justify-content:center;align-items:center"><span class="small" style="align-self:flex-start">{k + 1}.</span><div style="display:flex;align-items:flex-start;font-size:23pt;font-weight:600;font-variant-numeric:tabular-nums">'
            f'<span style="padding:16pt 6pt 0 0">{b}</span><span style="border-left:1.8pt solid #333;border-top:1.8pt solid #333;padding:2pt 6pt 0 6pt;margin-top:14pt;border-top-left-radius:6pt">{a}</span></div></div>' for k, (a, _, b, _x) in enumerate(ps)) + '</div>'
    return pg(f"Sheet {i + 1}", name, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:6pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / ' + str(len(ans)) + ' &nbsp;☆☆☆</span></div>' + body), ans
def muldiv():
    grid = '<table style="border-collapse:collapse;width:100%;table-layout:fixed;flex:1">' + "".join("<tr>" + "".join(
        f'<td style="border:.6pt solid #bbb;text-align:center;font-size:10.5pt;padding:0;{"background:var(--c);color:#fff;font-weight:800" if (r == 0 or c == 0) else ("background:var(--s);font-weight:700" if r == c else "")}">{"×" if r == c == 0 else (r if c == 0 else (c if r == 0 else r * c))}</td>' for c in range(13)) + "</tr>" for r in range(13)) + "</table>"
    intro = pg("Multiplication & Division", "16 worksheets · ages 7–11", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>The sheets build step by step: times tables to 12, division facts, missing numbers, then written methods: 2-digit and 3-digit by 1-digit, 2-digit by 2-digit (long multiplication), '
                + 'short division (bus stop) and division with remainders. Two sheets at each step. Use the times table grid below while learning, then cover it up. Answers are at the back.</div>'
                + '<div class="lbl">Times table grid</div>' + grid
                + '<div class="lbl">My progress: colour a box for each sheet</div><div style="display:grid;grid-template-columns:repeat(16,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:4pt 0;text-align:center;font-weight:700;font-size:10pt;margin:0">{i + 1}</div>' for i in range(16)) + '</div>')
    sheets = []; ans = []
    for i, (n, k, lay) in enumerate(MD_LEVELS): p_, a = _mdsheet(i, n, k, lay); sheets.append(p_); ans.append(a)
    keys = []
    for i in range(0, 16, 4):
        keys.append(pg("Answers", f"Sheets {i + 1}–{i + 4}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">Sheet {j + 1}: {MD_LEVELS[j][0]}</b><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2pt 6pt;margin-top:4pt;font-size:9pt">' + "".join(f'<span><span class="small">{k + 1}.</span> {x}</span>' for k, x in enumerate(ans[j])) + '</div></div>' for j in range(i, i + 4)) + '</div>'))
    return [intro] + sheets + keys + [cert("TIMES TABLE STAR", "Amazing!", "for finishing all 16 multiplication & division sheets")]

# 4. Symmetry drawing worksheets
def _sym_shape(w, h, k, seed, axis="v"):
    _r.seed(seed); hw = w // 2 if axis in ("v", "b") else w; hh = h // 2 if axis in ("h", "b") else h
    start = (hw - 1, _r.randrange(hh)) if axis == "v" else ((_r.randrange(hw), hh - 1) if axis == "h" else (hw - 1, hh - 1))
    cells = {start}
    while len(cells) < k:
        x, y = _r.choice(sorted(cells)); dx, dy = _r.choice([(1, 0), (-1, 0), (0, 1), (0, -1)]); nx, ny = x + dx, y + dy
        if 0 <= nx < hw and 0 <= ny < hh: cells.add((nx, ny))
    full = set(cells)
    for x, y in cells:
        if axis in ("v", "b"): full.add((w - 1 - x, y))
        if axis in ("h", "b"): full.add((x, h - 1 - y))
        if axis == "b": full.add((w - 1 - x, h - 1 - y))
    return cells, full
def _sym_grid(w, h, on, axis, cell):
    t = f'<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed">'
    for y in range(h):
        t += "<tr>" + "".join(f'<td style="width:{cell};height:{cell};padding:0;border:.7pt solid #aaa;{"border-right:2.4pt dashed #e03131;" if axis in ("v", "b") and x == w // 2 - 1 else ""}{"border-bottom:2.4pt dashed #e03131;" if axis in ("h", "b") and y == h // 2 - 1 else ""}background:{"var(--c)" if (x, y) in on else "#fff"}"></td>' for x in range(w)) + "</tr>"
    return t + "</table>"
SYM = [("Mirror line down the middle", 8, 8, "v", 10, "10mm")] * 4 + [("Mirror line down the middle", 10, 10, "v", 18, "8.5mm")] * 4 + [("Mirror line down the middle", 12, 12, "v", 26, "7mm")] * 4 + \
      [("Mirror line across the middle", 10, 10, "h", 18, "8.5mm")] * 4 + [("Two mirror lines: copy into all four quarters", 12, 12, "b", 14, "7mm")] * 4
def symmetry():
    shapes = [(_sym_shape(w, h, k, 4100 + i, ax), (t, w, h, ax, cell)) for i, (t, w, h, ax, k, cell) in enumerate(SYM)]
    intro = pg("Symmetry Drawing", "20 grids · ages 5–10", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Each grid shows half a picture next to a red dashed mirror line. Colour the squares on the other side so the picture is the same on both sides, as if you held a mirror on the line. '
               + 'Count squares from the mirror line to get each one in the right place. The grids get bigger as you go, then the mirror line turns sideways, and the last grids have two mirror lines, so you copy the quarter three times. Answers are at the back.</div>'
               + '<div class="lbl">Example</div><div style="display:flex;justify-content:space-around;align-items:center">' + _sym_grid(8, 8, shapes[0][0][0], "v", "8mm") + '<span style="font-size:30pt;color:var(--c)">→</span>' + _sym_grid(8, 8, shapes[0][0][1], "v", "8mm") + '</div>'
               + '<div class="lbl">Make your own: draw half, then ask someone to finish it</div><div style="flex:1;display:flex;align-items:center;justify-content:center">' + _sym_grid(12, 12, set(), "v", "8mm") + '</div>')
    pages = [intro]
    for i in range(0, 20, 2):
        body = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;border-bottom:{"1pt dashed #ccc" if j == i else "none"}"><div style="display:flex;justify-content:space-between;margin-bottom:4pt"><b style="color:var(--c);font-size:13pt">Grid {j + 1}</b><span class="small">{shapes[j][1][0]}</span></div>'
                       + _sym_grid(shapes[j][1][1], shapes[j][1][2], shapes[j][0][0], shapes[j][1][3], shapes[j][1][4]) + '</div>' for j in (i, i + 1))
        pages.append(pg("Symmetry", f"Grids {i + 1}–{i + 2}", body))
    for i in range(0, 20, 6):
        pages.append(pg("Answers", f"Grids {i + 1}–{min(i + 6, 20)}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14pt 10pt;align-content:start">' + "".join(
            f'<div style="text-align:center"><b style="font-size:10pt">Grid {j + 1}</b>' + _sym_grid(shapes[j][1][1], shapes[j][1][2], shapes[j][0][1], shapes[j][1][3], "4.6mm") + '</div>' for j in range(i, min(i + 6, 20))) + '</div>'))
    return pages + [cert("SYMMETRY STAR", "Perfect!", "for finishing all 20 symmetry grids")]

# 5. Maths puzzles for kids
def _pyr(rows, show, w=34, fs="15pt"):
    n = len(rows[0]); h = '<div style="display:flex;flex-direction:column-reverse;align-items:center;gap:2pt">'
    for r in range(n):
        h += '<div style="display:flex;gap:2pt">' + "".join(f'<div style="width:{w}pt;height:{w * .7:.0f}pt;border:1.3pt solid #555;border-radius:2pt;display:flex;align-items:center;justify-content:center;font-size:{fs};font-weight:700;background:{"var(--s)" if (r, k) in show else "#fff"}">{rows[r][k] if (r, k) in show else ""}</div>' for k in range(n - r)) + '</div>'
    return h + '</div>'
def _pyr_make(seed, hard):
    _r.seed(seed); b = [_r.randint(1, 10 if not hard else 15) for _ in range(4)]; rows = [b]
    while len(rows[-1]) > 1: p = rows[-1]; rows.append([p[k] + p[k + 1] for k in range(len(p) - 1)])
    pats = [{(0, 0), (0, 1), (0, 2), (0, 3)}] if not hard else [{(0, 0), (0, 1), (0, 3), (1, 2)}, {(0, 0), (0, 3), (1, 1), (2, 0)}, {(3, 0), (0, 0), (0, 1), (0, 2)}, {(0, 1), (0, 2), (1, 0), (1, 2)}]
    return rows, _r.choice(pats)
def _magic(seed, ng):
    _r.seed(seed)
    while True:
        c = _r.randint(5, 20); a = _r.randint(-4, 4); b = _r.randint(-4, 4)
        if a and b and abs(a) != abs(b) and abs(a + b) != abs(a) and abs(a - b) > 0 and abs(a - b) != abs(b) and abs(a + b) != abs(b): break
    g = [[c - b, c + a + b, c - a], [c - a + b, c, c + a - b], [c + a, c - a - b, c + b]]
    if min(min(r) for r in g) < 1 or len({x for r in g for x in r}) < 9: return _magic(seed + 97, ng)
    giv = [(0, 0), (0, 2)] + ([(1, 1)] if ng >= 3 else []) + ([(2, 1)] if ng >= 4 else [])
    return g, set(giv), 3 * c
def _sq(g, show, cell="15mm", fs="17pt", total=None):
    t = '<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed;border:2pt solid var(--c)">' + "".join("<tr>" + "".join(f'<td style="width:{cell};height:{cell};padding:0;text-align:center;vertical-align:middle;border:1.2pt solid #888;font-size:{fs};font-weight:700;background:{"var(--s)" if (r, c) in show else "#fff"}">{g[r][c] if (r, c) in show else ""}</td>' for c in range(len(g[0]))) + "</tr>" for r in range(len(g))) + "</table>"
    return t + (f'<div class="small" style="text-align:center;margin-top:3pt">Every row, column and diagonal adds up to <b>{total}</b></div>' if total else "")
def _opgrid(seed, op, hard):
    _r.seed(seed); rs = _r.sample(range(2, 13 if op == "×" else 20), 4); cs = _r.sample(range(2, 13 if op == "×" else 20), 4)
    val = lambda a, b: a * b if op == "×" else a + b
    g = [[op] + cs] + [[r] + [val(r, c) for c in cs] for r in rs]
    show = {(0, 0)} | {(0, k) for k in range(1, 5)} | {(k, 0) for k in range(1, 5)}
    if hard:
        hide = {(0, _r.randint(1, 4)), (_r.randint(1, 4), 0)}; show -= hide
        for (r, c) in hide:
            if r == 0: show.add((_r.randint(1, 4), c))
            else: show.add((r, _r.randint(1, 4)))
    return g, show
def mathpuzzles():
    pages = []; ans = []
    intro = pg("Maths Puzzles", "130 puzzles · ages 6–10", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>Puzzle types</b><br>'
               + '<b>Number pyramids:</b> each brick is the sum of the two bricks under it. Fill in the empty bricks. In the harder ones, work backwards by taking away.<br>'
               + '<b>Magic squares:</b> use each number once so that every row, column and diagonal adds up to the magic total. Hint: the middle square is always the total divided by 3.<br>'
               + '<b>Adding and times grids:</b> add or multiply the number at the start of the row by the number at the top of the column. In the harder ones, find the missing header numbers first.<br>'
               + '<b>Number patterns:</b> work out the rule (add or take away the same amount each time) and fill in the gaps.<br><br>Answers are at the back.</div>'
               + '<div class="lbl">Try one</div><div style="display:flex;justify-content:space-around;align-items:center;flex:1">' + _pyr(*_pyr_make(1, False)) + _sq(*_magic(2, 4)[:2], total=_magic(2, 4)[2]) + '</div>'
               + '<div class="lbl">My score</div>' + ft(tbl(["Page", "Puzzle type", "Score", "Page", "Puzzle type", "Score"], ["8%", "", "11%", "8%", "", "11%"], 6, 20)))
    pages.append(intro)
    for pi, hard in enumerate([False, False, True, True]):
        ps = [_pyr_make(3000 + pi * 10 + k, hard) for k in range(6)]; ans.append(("Pyramids " + ("(harder) " if hard else "") + f"p{len(pages) + 1}", [" / ".join(" ".join(map(str, r)) for r in rows[::-1]) for rows, _ in ps]))
        pages.append(pg("Number Pyramids" + (" · harder" if hard else ""), f"Page {len(pages) + 1}", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">' + "".join(f'<div><span class="small">{k + 1}.</span>{_pyr(rows, sh, 40, "16pt")}</div>' for k, (rows, sh) in enumerate(ps)) + '</div>'))
    for pi, ng in enumerate([4, 3]):
        ms = [_magic(3500 + pi * 10 + k, ng) for k in range(6)]; ans.append((f"Magic squares p{len(pages) + 1}", [" | ".join(" ".join(map(str, r)) for r in g) for g, _, _ in ms]))
        pages.append(pg("Magic Squares", f"Page {len(pages) + 1}", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">' + "".join(f'<div><span class="small">{k + 1}.</span>{_sq(g, sh, "15mm", "18pt", tot)}</div>' for k, (g, sh, tot) in enumerate(ms)) + '</div>'))
    for pi, (op, hard) in enumerate([("+", False), ("+", True), ("×", False), ("×", True)]):
        gsx = [_opgrid(3700 + pi * 10 + k, op, hard) for k in range(4)]; ans.append((f"{'Adding' if op == '+' else 'Times'} grids p{len(pages) + 1}", [" | ".join(" ".join(map(str, r[1:])) for r in g[1:]) for g, _ in gsx]))
        pages.append(pg(("Adding" if op == "+" else "Times") + " Grids" + (" · harder" if hard else ""), f"Page {len(pages) + 1}", '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">' + "".join(f'<div><span class="small">{k + 1}.</span>{_sq(g, sh, "14mm", "16pt")}</div>' for k, (g, sh) in enumerate(gsx)) + '</div>'))
    for pi in range(2):
        _r.seed(3900 + pi); seqs = []
        for k in range(12):
            st = _r.choice([2, 3, 4, 5, 10, 25] if pi == 0 else [3, 6, 7, 9, 11, 12, 15, 20]); s0 = _r.randint(1, 30); dn = _r.random() < (.3 if pi == 0 else .45)
            if dn: s0 += st * 7
            seq = [s0 + (-st if dn else st) * j for j in range(7)]; gaps = sorted(_r.sample(range(1, 7), 2 if pi == 0 else 3)); seqs.append((seq, gaps))
        ans.append((f"Number patterns p{len(pages) + 1}", [", ".join(str(s[g]) for g in gp) for s, gp in seqs]))
        pages.append(pg("Number Patterns", f"Page {len(pages) + 1}", '<div style="display:grid;grid-auto-rows:1fr;flex:1">' + "".join(
            f'<div style="display:flex;align-items:center;gap:6pt;border-bottom:.6pt solid #eee"><span class="small" style="width:18pt">{k + 1}.</span>' + "".join(f'<span style="width:40pt;height:28pt;border:1.3pt solid #888;border-radius:14pt;display:flex;align-items:center;justify-content:center;font-size:14pt;font-weight:700;background:{"#fff" if j in gp else "var(--s)"}">{"" if j in gp else s[j]}</span>' for j in range(7)) + '</div>' for k, (s, gp) in enumerate(seqs)) + '</div>'))
    for i in range(0, len(ans), 4):
        pages.append(pg("Answers", "", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">{t}</b><div style="margin-top:4pt;font-size:8.8pt;line-height:1.5">' + "<br>".join(f'<span class="small">{k + 1}.</span> {x}' for k, x in enumerate(xs)) + '</div></div>' for t, xs in ans[i:i + 4]) + '</div>'))
    return pages

PRODUCTS = [("Skyscrapers-Puzzle-Book", "#364fc7", "#edf2ff", skyscrapers), ("Word-Scramble-Puzzle-Book", "#c2255c", "#fff0f6", scramble), ("Multiplication-Division-Worksheets", "#1971c2", "#e7f5ff", muldiv),
            ("Symmetry-Drawing-Worksheets", "#e8590c", "#fff4e6", symmetry), ("Maths-Puzzles-for-Kids", "#2b8a3e", "#ebfbee", mathpuzzles)]
