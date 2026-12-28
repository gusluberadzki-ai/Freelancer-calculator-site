# Round 43 printables. exec()'d by build_round.py. Reuses all helpers from more_printables36.py (which pulls in 35, 34...).
_s36 = (HERE / "more_printables36.py").read_text(); exec(_s36[:_s36.rindex("PRODUCTS = [")])
_r.seed(43)
def _wp(WP): return '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:12pt"><span><b>{k + 1}.</b> {q}</span><span style="margin-top:auto;text-align:right">Answer: ________</span></div>' for k, (q, _) in enumerate(WP)) + '</div>'
def _intro(t, n, what, tips, ans, rows=26, extra=""):
    return pg(t, f"{n} sheets with answers", f'<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>{what}<br><br><b>Tips</b><br>' + "<br>".join("· " + x for x in tips) + '</div>' + extra
              + '<div class="lbl">My progress</div>' + ltbl(["Sheet", "Topic", "Done", "Score"], ["10%", "", "12%", "14%"], [f"{i + 1}|{t_}" for i, (t_, _) in enumerate(ans)], rows, True))
def _tip(t): return f'<div class="box" style="flex:none;background:var(--s);font-size:11.5pt;margin-bottom:8pt"><b>Strategy:</b> {t}</div>'

# 1. Tents
def _tents_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""; tr = {tuple(x) for x in p["trees"]}; te = {tuple(x) for x in p["tents"]}
    for r in range(N):
        for c in range(N):
            o += f'<rect x="{c * S}" y="{r * S}" width="{S}" height="{S}" fill="{"#ebfbee" if sol and (r, c) not in tr and (r, c) not in te else "#fff"}" stroke="#adb5bd" stroke-width="1"/>'
            x, y = c * S + S / 2, r * S + S / 2
            if (r, c) in tr: o += f'<rect x="{x - 3}" y="{y + 6}" width="6" height="13" fill="#8d5524"/><circle cx="{x}" cy="{y - 4}" r="14" fill="#2f9e44"/><circle cx="{x - 8}" cy="{y + 3}" r="9" fill="#2b8a3e"/><circle cx="{x + 8}" cy="{y + 3}" r="9" fill="#37b24d"/>'
            if sol and (r, c) in te: o += f'<polygon points="{x},{y - 16} {x + 18},{y + 15} {x - 18},{y + 15}" fill="var(--c)"/><polygon points="{x},{y - 2} {x + 6},{y + 15} {x - 6},{y + 15}" fill="#fff"/>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    for r in range(N): o += f'<text x="{N * S + 16}" y="{r * S + 33}" font-size="24" font-weight="700" text-anchor="middle" font-family="sans-serif">{p["rows"][r]}</text>'
    for c in range(N): o += f'<text x="{c * S + 25}" y="{N * S + 30}" font-size="24" font-weight="700" text-anchor="middle" font-family="sans-serif">{p["cols"][c]}</text>'
    return f'<svg viewBox="-3 -3 {N * S + 38} {N * S + 42}" style="width:100%;height:100%;display:block">{o}</svg>'
def tents():
    P = _json.load(open(HERE / "tents_round43.json")); lev = {6: "Easy", 7: "Medium", 8: "Hard"}
    ex = {"N": 4, "trees": [[0, 1], [2, 3], [3, 1]], "tents": [[0, 0], [2, 2], [3, 0]], "rows": [1, 0, 1, 1], "cols": [2, 0, 1, 0]}
    intro = pg("Tents Puzzles", f"{len(P)} puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Pitch one tent for every tree:<br>1. Each tent is right next to its own tree: above, below, left or right (not diagonally).<br>2. Tents never touch each other, not even diagonally.<br>3. The numbers outside the grid say how many tents are in that row or column.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Draw a small cross in squares that can\'t have a tent: squares with no tree next to them, and rows or columns with a 0.<br>· When a row needs as many tents as it has free squares (with gaps), fill them all.<br>· Around every tent you place, cross out the eight squares that touch it.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:130pt;height:130pt">{_tents_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_tents_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|6 × 6", "11–20|Medium|7 × 7", "21–30|Hard|8 × 8"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']} · {len(p['trees'])} trees", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_tents_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_tents_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

# 2. Phonics
def phonics():
    sheets = []; ans = []
    def add(t, inst, body, a): sheets.append(_ws(t, len(sheets) + 1, inst, body)); ans.append((t, a))
    SV = [("c_t", "cat, cot, cut"), ("p_n", "pan, pen, pin"), ("b_g", "bag, beg, big, bog, bug"), ("h_t", "hat, hit, hot, hut"), ("d_g", "dig, dog, dug"), ("m_p", "map, mop"), ("t_p", "tap, tip, top"), ("s_t", "sat, set, sit"),
          ("r_g", "rag, rig, rug"), ("f_n", "fan, fin, fun"), ("n_t", "net, nit, not, nut"), ("w_g", "wag, wig"), ("l_g", "leg, log"), ("j_g", "jog, jug"), ("b_d", "bad, bed, bid, bud"), ("h_m", "ham, hem, him, hum")]
    add("Short vowels", "Write a, e, i, o or u in the gap to make a real word. Can you make more than one word? Say each word out loud.", _qgrid([f'<span style="font-size:20pt;letter-spacing:3pt;width:90pt">{w.replace("_", "___")}</span> &nbsp; Words: _________________________' for w, _ in SV], 1, 13), [a for _, a in SV])
    FAM = {"-at": ["cat", "hat", "mat", "sat", "bat"], "-ig": ["pig", "dig", "wig", "big", "fig"], "-op": ["hop", "top", "mop", "pop", "stop"], "-un": ["sun", "run", "bun", "fun", "gun"]}
    allw = [w for v in FAM.values() for w in v]; _r.Random(431).shuffle(allw)
    body = '<div class="box" style="flex:none;font-size:17pt;line-height:2;text-align:center;letter-spacing:1pt">' + " &nbsp; · &nbsp; ".join(allw) + '</div><div style="flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:8pt;margin-top:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column"><b style="font-size:20pt;text-align:center;color:var(--c)">{k}</b>' + "".join('<div style="flex:1;border-bottom:.8pt solid #ccc"></div>' for _ in range(6)) + '</div>' for k in FAM) + '</div>'
    add("Word families", "Read the words. Write each one in its word family house. Then add one more word of your own to each family.", body, [f"{k}: " + ", ".join(v) for k, v in FAM.items()])
    RH = [("cat", "hat"), ("dog", "log"), ("bed", "red"), ("sun", "run"), ("pin", "win"), ("cake", "lake"), ("ship", "lip"), ("king", "ring"), ("boat", "coat"), ("tree", "bee")]
    right = [b for _, b in RH]; _r.Random(432).shuffle(right)
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 80pt;font-size:20pt">' + "".join(f'<div style="display:flex;align-items:center;justify-content:space-between;border-bottom:.6pt solid #eee"><span>{a}</span><span style="font-size:14pt">●</span></div><div style="display:flex;align-items:center;gap:10pt;border-bottom:.6pt solid #eee"><span style="font-size:14pt">●</span><span>{b}</span></div>' for (a, _), b in zip(RH, right)) + '</div>'
    add("Rhyming pairs", "Draw a line from each word to the word that rhymes with it.", body, [f"{a} – {b}" for a, b in RH])
    DG = [("__ip", "sh / ch", "ship, chip"), ("__ell", "sh", "shell"), ("__in", "ch / sh / th", "chin, shin, thin"), ("du__", "ck", "duck"), ("fi__", "sh", "fish"), ("__en", "wh / th", "when, then"), ("ba__", "th", "bath"), ("lo__", "ck", "lock"),
          ("__op", "sh / ch", "shop, chop"), ("ri__", "ch", "rich"), ("__ip", "wh", "whip"), ("mo__", "th", "moth"), ("so__", "ck", "sock"), ("__eese", "ch", "cheese"), ("ca__", "sh", "cash"), ("__ink", "th", "think")]
    add("Digraphs: sh, ch, th, wh, ck", "Two letters, one sound! Write the missing digraph to make a word. The hint shows which ones fit.", _qgrid([f'<span style="font-size:20pt;letter-spacing:3pt;width:100pt">{w.replace("__", "____")}</span><span class="small" style="width:80pt">({h})</span> Word: _______________' for w, h, _ in DG], 2, 13), [a for _, _, a in DG])
    BL = [("__og", "fr", "frog"), ("__ab", "cr", "crab"), ("__ar", "st", "star"), ("__ock", "bl", "block"), ("__ee", "tr", "tree"), ("__in", "sp / gr", "spin, grin"), ("__ag", "fl", "flag"), ("__um", "dr / pl", "drum, plum"),
          ("__ide", "sl", "slide"), ("__ass", "gr / gl", "grass, glass"), ("__ap", "cl / sn", "clap, snap"), ("__ip", "dr / tr / sk", "drip, trip, skip"), ("__ug", "pl / sn / dr", "plug, snug, drug"), ("__ot", "sp / sl", "spot, slot"), ("__ess", "dr / pr", "dress, press"), ("__ue", "bl / gl", "blue, glue")]
    add("Blends", "Blends are two consonants you can hear both sounds of. Write the blend from the hint to make a word.", _qgrid([f'<span style="font-size:20pt;letter-spacing:3pt;width:100pt">{w.replace("__", "____")}</span><span class="small" style="width:80pt">({h})</span> Word: _______________' for w, h, _ in BL], 2, 13), [a for _, _, a in BL])
    ME = [("cap", "cape"), ("tap", "tape"), ("kit", "kite"), ("pin", "pine"), ("hop", "hope"), ("not", "note"), ("cub", "cube"), ("tub", "tube"), ("rob", "robe"), ("fin", "fine"), ("can", "cane"), ("hat", "hate"), ("bit", "bite"), ("cut", "cute"), ("mad", "made"), ("rid", "ride")]
    add("Magic e", "Add an e to the end and the vowel says its name! Write the new word and read both words to a grown-up.", _qgrid([f'<span style="font-size:20pt;width:70pt">{a}</span> + e = <span style="margin-left:10pt">_______________</span>' for a, _ in ME], 2, 13), [b for _, b in ME])
    SN = [("cat", 3), ("dog", 3), ("ship", 3), ("frog", 4), ("chick", 3), ("stop", 4), ("fish", 3), ("hand", 4), ("moth", 3), ("splash", 5), ("tree", 3), ("bath", 3), ("crab", 4), ("duck", 3), ("lunch", 4), ("milk", 4)]
    add("Count the sounds", "Say each word slowly. Put a dot under each sound you hear (sh, ch, th, ck and ee are one sound each). Write how many sounds.", _qgrid([f'<span style="font-size:22pt;letter-spacing:6pt;width:130pt">{w}</span> Sounds: ______' for w, _ in SN], 2, 13), [f"{w}: {n}" for w, n in SN])
    RN = [("tap", 1), ("vop", 0), ("sun", 1), ("jix", 0), ("bed", 1), ("muv", 0), ("shop", 1), ("chag", 0), ("frog", 1), ("plim", 0), ("thin", 1), ("zat", 0), ("duck", 1), ("blen", 0), ("crab", 1), ("sheb", 0), ("hump", 1), ("tob", 0), ("chin", 1), ("gled", 0)]
    _r.Random(433).shuffle(RN)
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:10pt"><div class="box" style="display:flex;flex-direction:column"><b style="text-align:center;font-size:16pt;color:var(--c)">Real words</b></div><div class="box" style="display:flex;flex-direction:column"><b style="text-align:center;font-size:16pt;color:var(--c)">Nonsense words</b></div></div>'
    add("Real or nonsense?", "Sound out each word. Is it a real word or a nonsense (alien) word? Write it in the right box.", '<div class="box" style="flex:none;font-size:19pt;line-height:2.1;text-align:center;letter-spacing:1pt">' + " &nbsp; · &nbsp; ".join(w for w, _ in RN) + '</div>' + body,
        ["Real: " + ", ".join(w for w, k in RN if k), "Nonsense: " + ", ".join(w for w, k in RN if not k)])
    SE = [("The ___ sat on the mat.", "cat"), ("I can ___ fast.", "run"), ("The ___ is hot today.", "sun"), ("A ___ can hop.", "frog"), ("Put the cup on the ___.", "box"), ("The ___ is in the pond.", "duck"), ("I like to ___ in the bath.", "splash"), ("Mum has a red ___.", "hat"), ("The ___ is in the sea.", "fish"), ("I go to ___ at night.", "bed")]
    bank = [w for _, w in SE]; _r.Random(434).shuffle(bank)
    add("Read and complete", "Read each sentence. Choose the word from the box that makes sense and write it in the gap.", '<div class="box" style="flex:none;font-size:18pt;text-align:center;letter-spacing:1pt">' + " &nbsp; · &nbsp; ".join(bank) + '</div>' + _qgrid([s.replace("___", "__________") for s, _ in SE], 1, 17), [w for _, w in SE])
    intro = _intro("Phonics Worksheets", len(sheets), f"{len(sheets)} worksheets for early readers (about ages 4 to 7): short vowels, word families, rhyming pairs, digraphs (sh, ch, th, wh, ck), blends, magic e, counting sounds, real and nonsense words, and reading sentences, plus answers and a certificate.",
                   ["Say the sounds, not the letter names: c-a-t, then blend them together: cat.", "Point to each letter as you say its sound.", "Little and often works best: one sheet a day is plenty."], ans)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PHONICS", "Super reader!", "for finishing all the phonics sheets")]

# 3. Money
def _coin(v, x, y, sc=1.0):
    big = v >= 100; r = (13 + {1: 0, 2: 1.5, 5: 3, 10: 2, 20: 4, 50: 6, 100: 7, 200: 8}[v]) * sc
    fill, st = ("#e8a87c", "#b5651d") if v < 10 else (("#dee2e6", "#868e96") if v < 100 else ("#ffd43b", "#e67700"))
    lab = f"{v}c" if v < 100 else str(v // 100)
    inner = f'<circle cx="{x}" cy="{y}" r="{r * .62:.1f}" fill="#dee2e6" stroke="#868e96" stroke-width="1"/>' if big else ""
    return f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{fill}" stroke="{st}" stroke-width="2"/>{inner}<text x="{x}" y="{y + 5 * sc:.1f}" font-size="{(13 if len(lab) < 3 else 11) * sc:.1f}" font-weight="700" text-anchor="middle" font-family="sans-serif" fill="#343a40">{lab}</text>'
def _note(v, x, y):
    col = {500: "#a5d8ff", 1000: "#ffc9c9", 2000: "#b2f2bb"}[v]
    return f'<rect x="{x - 32}" y="{y - 17}" width="64" height="34" rx="3" fill="{col}" stroke="#495057" stroke-width="1.5"/><text x="{x}" y="{y + 7}" font-size="18" font-weight="700" text-anchor="middle" font-family="sans-serif">{v // 100}</text>'
def _purse(vals, W=200, H=110, tight=False):
    o = ""; notes = [v for v in vals if v >= 500]; coins = [v for v in vals if v < 500]; x = 38; y = 22
    for v in notes: o += _note(v, x, y); x += 70
    if notes: y = 66; x = 22
    else: y = 30; x = 22
    for v in coins:
        if x > W - 15: x = 22; y += 40
        o += _coin(v, x, y); x += 38
    return _sv(o, f"0 0 {W} {H}")
def _fmt(c): return f"{c // 100}.{c % 100:02d}"
def _fewest(c):
    out = []
    for v in [2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]:
        while c >= v: out.append(v); c -= v
    return out
def _nm(v): return f"{v}c" if v < 100 else str(v // 100)
def money():
    rnd = _r.Random(4302); sheets = []; ans = []
    def add(t, inst, body, a): sheets.append(_ws(t, len(sheets) + 1, inst, body)); ans.append((t, a))
    cells = []; a = []
    for i in range(8):
        vals = sorted(rnd.choices([1, 2, 5, 10, 20, 50], k=rnd.randint(3, 6)), reverse=True); cells.append(_cellbox(_purse(vals), '<div style="font-size:13pt;text-align:center">Total: ______ c</div>', i + 1)); a.append(f"{sum(vals)}c")
    add("Counting coins", "Add up the coins in each purse. Start with the biggest coin and count on.", _grid(cells, 2, 4), a)
    cells = []; a = []
    for i in range(8):
        vals = sorted(rnd.choices([5, 10, 20, 50, 100, 200, 500] if i > 3 else [10, 20, 50, 100, 200], k=rnd.randint(3, 6)), reverse=True); cells.append(_cellbox(_purse(vals), '<div style="font-size:13pt;text-align:center">Total: ______ . ______</div>', i + 1)); a.append(_fmt(sum(vals)))
    add("Counting money", "Coins and notes this time. Write each total with a point, like 3.45 (3 and 45c).", _grid(cells, 2, 4), a)
    am = rnd.sample([15, 25, 35, 40, 55, 65, 75, 80, 95, 120, 150, 185], 8)
    cells = [f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><b style="font-size:15pt">{i + 1}. Make {_nm(c) if c < 100 else _fmt(c)}</b><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:6pt;margin-top:4pt"><div style="border:.8pt dashed #ced4da;border-radius:4pt"></div><div style="border:.8pt dashed #ced4da;border-radius:4pt"></div></div><span class="small">Two different ways</span></div>' for i, c in enumerate(am)]
    add("Make the amount", "Draw coins to make each amount in two different ways. Write the value inside each coin you draw.", _grid(cells, 2, 4), [f"{_nm(c) if c < 100 else _fmt(c)}: e.g. " + " + ".join(_nm(v) for v in _fewest(c)) for c in am])
    am = rnd.sample([8, 13, 17, 26, 34, 48, 57, 63, 79, 88, 99, 115, 140, 176, 230, 365], 12)
    add("Fewest coins", "What is the smallest number of coins you need for each amount? Write the coins.", _qgrid([f'<span style="width:70pt;font-weight:700">{_nm(c) if c < 100 else _fmt(c)}</span> Coins: _____________________ &nbsp; How many? ____' for c in am], 1, 14),
        [f"{_nm(c) if c < 100 else _fmt(c)}: " + " + ".join(_nm(v) for v in _fewest(c)) + f" ({len(_fewest(c))} coins)" for c in am])
    cells = []; a = []
    for i in range(5):
        A = sorted(rnd.choices([5, 10, 20, 50, 100, 200], k=rnd.randint(2, 5)), reverse=True); B = sorted(rnd.choices([5, 10, 20, 50, 100, 200], k=rnd.randint(2, 5)), reverse=True)
        cells.append(f'<div class="box" style="display:flex;flex-direction:column;min-height:0"><span class="small">{i + 1}.</span><div style="flex:1;display:flex;align-items:center;gap:6pt;min-height:0"><div style="flex:1;height:100%">{_purse(A, H=90)}</div><div style="font-size:26pt;border:1.2pt solid #adb5bd;border-radius:6pt;width:42pt;height:42pt"></div><div style="flex:1;height:100%">{_purse(B, H=90)}</div></div><div style="font-size:12pt;text-align:center">______ &nbsp; and &nbsp; ______</div></div>')
        sa, sb = sum(A), sum(B); a.append(f"{_fmt(sa)} {'>' if sa > sb else '<' if sa < sb else '='} {_fmt(sb)}")
    add("More or less?", "Count each purse and write the totals. Write &gt;, &lt; or = in the middle box.", '<div style="flex:1;display:grid;grid-template-columns:1fr;grid-template-rows:repeat(5,1fr);gap:6pt;min-height:0">' + "".join(cells) + '</div>', a)
    SHOP = [("Apple", 45), ("Banana", 30), ("Juice", 120), ("Sandwich", 285), ("Cookie", 75), ("Water", 90), ("Crisps", 65), ("Yogurt", 110)]
    menu = '<div class="box" style="flex:none;display:grid;grid-template-columns:repeat(4,1fr);gap:4pt 14pt;font-size:13pt;margin-bottom:8pt">' + "".join(f'<div style="display:flex;justify-content:space-between;border-bottom:.6pt solid #eee"><span>{n}</span><b>{_fmt(p)}</b></div>' for n, p in SHOP) + '</div>'
    qs = []; a = []
    for i in range(12):
        k = 2 if i < 6 else 3; it = rnd.sample(SHOP, k); qs.append(" + ".join(n for n, _ in it) + " = ________"); a.append(_fmt(sum(p for _, p in it)))
    add("At the shop", "Use the price list. How much does each shopping basket cost?", menu + _qgrid(qs, 1, 14), a)
    qs = []; a = []
    for i in range(14):
        paid = rnd.choice([100, 200, 500, 500, 1000, 1000, 2000]); cost = rnd.randrange(5, paid - 4, 5); qs.append(f"Cost {_fmt(cost)}, paid {_fmt(paid)} &nbsp; Change: ________"); a.append(_fmt(paid - cost))
    add("Giving change", "Count up from the cost to the amount paid to find the change. Example: cost 3.60, paid 5.00: 3.60 + 0.40 = 4.00, + 1.00 = 5.00, so the change is 1.40.", _qgrid(qs, 2, 13), a)
    qs = []; a = []
    for i in range(16):
        c = rnd.choice([rnd.randint(101, 999), rnd.randint(5, 99), rnd.randint(1000, 2500)])
        if i % 2: qs.append(f"{c}c = ________"); a.append(_fmt(c))
        else: qs.append(f"{_fmt(c)} = ________ c"); a.append(f"{c}c")
    add("Units and cents", "100 cents (c) make 1. So 1.35 is 135c, and 250c is 2.50.", _qgrid(qs, 2, 15), a)
    WP = [("Sam has 2.00. He buys a comic for 1.35. How much does he have left?", "0.65"), ("Pencils cost 40c each. How much for 3 pencils?", "1.20"), ("Mia has three 20c coins and two 5c coins. How much is that?", "70c"), ("A drink costs 1.25 and a snack costs 85c. What is the total?", "2.10"),
          ("Ben saves 50c every day. How many days until he has 5.00?", "10 days"), ("A toy costs 4.75. Ella pays with a 5 note. What is her change?", "25c"), ("Stickers are 3 for 1.00. How much for 9 stickers?", "3.00"), ("Leo has 3.40 and finds 75c. How much now?", "4.15")]
    add("Money word problems", "Read carefully. Do you need to add, take away, multiply or count up?", _wp(WP), [a_ for _, a_ in WP])
    ex = '<div class="cols" style="flex:none;margin-top:6pt"><div style="height:90pt">' + _sv("".join(_coin(v, 25 + i * 40, 30) for i, v in enumerate([1, 2, 5, 10, 20, 50, 100, 200])) + _note(500, 50, 75) + _note(1000, 125, 75) + _note(2000, 200, 75), "0 0 330 100") + '</div><div class="small" style="display:flex;align-items:center">The coins and notes in this pack: 1c, 2c, 5c, 10c, 20c, 50c, 1 and 2 coins, and 5, 10 and 20 notes. They work like dollars and cents, euros and cents, pounds and pence or francs and centimes.</div></div>'
    intro = _intro("Money Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 6 to 10: counting coins, counting coins and notes, making amounts, fewest coins, comparing amounts, shopping with a price list, giving change, units and cents, and word problems, plus answers and a certificate.",
                   ["Count the biggest coins first, then count on.", "Practise with real coins too: let your child pay at the shop.", "100 cents make 1, so 1.05 means 1 and 5 cents."], ans, extra=ex)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("MONEY", "Money master!", "for finishing all the money sheets")]

# 4. Music theory
TRE = "EFGABCD"; BAS = "GABCDEF"
def _staff(notes, clef="treble", W=None, lab=False, empty_slots=0):
    n = len(notes) if notes else empty_slots; W = W or 70 + n * 46; o = ""
    for k in range(5): o += f'<line x1="4" y1="{20 + k * 10}" x2="{W - 4}" y2="{20 + k * 10}" stroke="#222" stroke-width="1.1"/>'
    o += f'<line x1="4" y1="20" x2="4" y2="60" stroke="#222" stroke-width="1.4"/><line x1="{W - 4}" y1="20" x2="{W - 4}" y2="60" stroke="#222" stroke-width="1.4"/>'
    o += (f'<text x="8" y="58" font-size="54" font-family="FreeSerif">𝄞</text>' if clef == "treble" else f'<text x="9" y="50" font-size="40" font-family="FreeSerif">𝄢</text>')
    for i, s in enumerate(notes or []):
        x = 72 + i * 46; y = 60 - s * 5
        for L_ in range(-2, s - 1, -2) if s < 0 else []: o += f'<line x1="{x - 11}" y1="{60 - L_ * 5}" x2="{x + 11}" y2="{60 - L_ * 5}" stroke="#222" stroke-width="1.1"/>'
        for L_ in range(10, s + 1, 2) if s > 8 else []: o += f'<line x1="{x - 11}" y1="{60 - L_ * 5}" x2="{x + 11}" y2="{60 - L_ * 5}" stroke="#222" stroke-width="1.1"/>'
        o += f'<ellipse cx="{x}" cy="{y}" rx="6.4" ry="4.6" transform="rotate(-20 {x} {y})" fill="#222"/>'
        if lab: o += f'<text x="{x}" y="92" font-size="12" text-anchor="middle" font-family="sans-serif" font-weight="700" fill="var(--c)">{lab[i]}</text>'
        else: o += f'<line x1="{x - 12}" y1="92" x2="{x + 12}" y2="92" stroke="#adb5bd" stroke-width="1"/>'
    if empty_slots:
        for i in range(empty_slots): x = 72 + i * 46; o += f'<text x="{x}" y="92" font-size="13" text-anchor="middle" font-family="sans-serif" font-weight="700">{lab[i] if lab else ""}</text>'
    return _sv(o, f"0 0 {W} 98")
def _nname(s, clef): return (TRE if clef == "treble" else BAS)[s % 7]
def _rn(kind, x, y=40):
    # kind: w h q e (notes), W H Q E (rests), "hd" dotted half
    if kind in "WHQE":
        g = {"W": "𝄻", "H": "𝄼", "Q": "𝄽", "E": "𝄾"}[kind]; return f'<text x="{x}" y="{y + 12}" font-size="40" text-anchor="middle" font-family="FreeSerif">{g}</text>'
    fill = "#222" if kind in ("q", "e") else "#fff"; o = f'<ellipse cx="{x}" cy="{y + 10}" rx="7" ry="5" transform="rotate(-20 {x} {y + 10})" fill="{fill}" stroke="#222" stroke-width="2"/>'
    if kind != "w": o += f'<line x1="{x + 6.3}" y1="{y + 8}" x2="{x + 6.3}" y2="{y - 22}" stroke="#222" stroke-width="1.8"/>'
    if kind == "e": o += f'<path d="M{x + 6.3} {y - 22} q 2 10 11 15 q -6 -6 -11 -8" fill="#222" stroke="#222" stroke-width="1.2"/>'
    if kind == "hd": o += f'<circle cx="{x + 13}" cy="{y + 9}" r="2.2" fill="#222"/>'
    return o
BEATS = {"w": 4, "h": 2, "hd": 3, "q": 1, "e": 0.5, "W": 4, "H": 2, "Q": 1, "E": 0.5}
def _bt(b): return str(int(b)) if b == int(b) else ("½" if b == 0.5 else f"{int(b)}½")
def music():
    rnd = _r.Random(4304); sheets = []; ans = []
    def add(t, inst, body, a): sheets.append(_ws(t, len(sheets) + 1, inst, body)); ans.append((t, a))
    def staffrows(groups, clef, foot="Write the letter name under each note."):
        return '<div style="flex:1;display:flex;flex-direction:column;gap:6pt;min-height:0">' + "".join(f'<div class="box" style="flex:1;min-height:0;display:flex;align-items:center;padding:2pt 6pt"><span class="small" style="width:16pt">{k + 1}.</span><div style="flex:1;height:100%">{_staff(g, clef)}</div></div>' for k, g in enumerate(groups)) + '</div>'
    lines_ = [[rnd.choice([0, 2, 4, 6, 8]) for _ in range(8)] for _ in range(5)]
    add("Treble clef: line notes", "The lines of the treble clef from the bottom are E G B D F (Every Good Boy Deserves Fun). Name each note.", staffrows(lines_, "treble"), [" ".join(_nname(s, "treble") for s in g) for g in lines_])
    sp = [[rnd.choice([1, 3, 5, 7]) for _ in range(8)] for _ in range(5)]
    add("Treble clef: space notes", "The spaces of the treble clef from the bottom spell F A C E. Name each note.", staffrows(sp, "treble"), [" ".join(_nname(s, "treble") for s in g) for g in sp])
    mx = [[rnd.randint(0, 8) for _ in range(8)] for _ in range(5)]
    add("Treble clef: mixed notes", "Lines and spaces mixed. Use E G B D F for lines and F A C E for spaces.", staffrows(mx, "treble"), [" ".join(_nname(s, "treble") for s in g) for g in mx])
    bs = [[rnd.randint(0, 8) for _ in range(8)] for _ in range(5)]
    add("Bass clef notes", "Bass clef lines from the bottom: G B D F A (Good Boys Do Fine Always). Spaces: A C E G (All Cows Eat Grass).", staffrows(bs, "bass"), [" ".join(_nname(s, "bass") for s in g) for g in bs])
    lg = [[rnd.choice([-2, -1, 9, 10, -3, 11]) if k % 2 == 0 else rnd.randint(0, 8) for k in range(8)] for _ in range(4)]
    lgb = [[rnd.choice([-2, -1, 9, 10, 11]) if k % 2 else rnd.randint(0, 8) for k in range(8)] for _ in range(1)]
    add("Ledger lines and middle C", "Notes above or below the staff sit on short ledger lines. Middle C is on the first ledger line below the treble staff (and above the bass staff). Rows 1–4 are treble clef; row 5 is bass clef.",
        '<div style="flex:1;display:flex;flex-direction:column;gap:6pt;min-height:0">' + "".join(f'<div class="box" style="flex:1;min-height:0;display:flex;align-items:center;padding:2pt 6pt"><span class="small" style="width:16pt">{k + 1}.</span><div style="flex:1;height:100%">{_staff(g, c)}</div></div>' for k, (g, c) in enumerate([(g, "treble") for g in lg] + [(g, "bass") for g in lgb])) + '</div>',
        [" ".join(_nname(s, "treble") for s in g) for g in lg] + [" ".join(_nname(s, "bass") for s in g) for g in lgb])
    WORDS = ["CAB", "BAG", "FACE", "BEAD", "CAFE", "EGG", "DAD", "BADGE", "CAGE", "FADE", "BEEF", "DEAF"]
    POS = {"E": [0, 7], "F": [1, 8], "G": [2], "A": [3], "B": [4], "C": [5], "D": [6]}
    rows = []
    for w in WORDS: rows.append([rnd.choice(POS[ch]) for ch in w])
    cells = "".join(f'<div class="box" style="display:flex;flex-direction:column;min-height:0;padding:2pt 6pt"><span class="small">{k + 1}.</span><div style="flex:1;min-height:0">{_staff(g, "treble", W=70 + 5 * 46)}</div></div>' for k, g in enumerate(rows))
    add("Note words", "Name the notes to spell a word. Write the letters on the lines.", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(6,1fr);gap:6pt;min-height:0">' + cells + '</div>', WORDS)
    NV = [("w", "Whole note (semibreve)", 4), ("h", "Half note (minim)", 2), ("hd", "Dotted half note", 3), ("q", "Quarter note (crotchet)", 1), ("e", "Eighth note (quaver)", "½")]
    tbl = '<table style="flex:none"><tr><th style="width:18%">Note</th><th>Name</th><th style="width:16%">Beats</th></tr>' + "".join(f'<tr style="height:40pt"><td style="height:40pt">{_sv(_rn(k, 40), "0 0 80 60", "40pt")}</td><td style="font-size:13pt">{n}</td><td style="font-size:15pt;text-align:center;font-weight:700">{b}</td></tr>' for k, n, b in NV) + '</table>'
    qs = []; a = []
    for i in range(10):
        k = rnd.sample(["w", "h", "q", "e", "hd"], 2); qs.append(f'<span style="display:inline-block;width:110pt;height:40pt;vertical-align:middle">{_sv(_rn(k[0], 25) + "<text x=\'62\' y=\'52\' font-size=\'24\' font-family=\'sans-serif\'>+</text>" + _rn(k[1], 100), "0 0 140 60")}</span> = ______ beats'); a.append(_bt(BEATS[k[0]] + BEATS[k[1]]))
    add("Note values", "Learn how many beats each note lasts. Then add up the beats.", tbl + _qgrid(qs, 2, 14), a)
    RS = [("W", "Whole rest", 4), ("H", "Half rest", 2), ("Q", "Quarter rest", 1), ("E", "Eighth rest", "½")]
    tbl = '<table style="flex:none"><tr><th style="width:18%">Rest</th><th>Name</th><th style="width:16%">Beats of silence</th></tr>' + "".join(f'<tr style="height:38pt"><td>{_sv(_rn(k, 40, 25), "0 0 80 60", "38pt")}</td><td style="font-size:13pt">{n}</td><td style="font-size:15pt;text-align:center;font-weight:700">{b}</td></tr>' for k, n, b in RS) + '</table>'
    qs = []; a = []
    for i in range(10):
        k = [rnd.choice(["q", "h", "e", "Q", "H", "E", "W", "w"]) for _ in range(rnd.choice([2, 3]))]
        svg = "".join(_rn(x, 25 + j * 48, 30 if x.isupper() else 40) for j, x in enumerate(k)); qs.append(f'<span style="display:inline-block;width:130pt;height:40pt;vertical-align:middle">{_sv(svg, "0 0 160 60")}</span> = ______ beats'); a.append(_bt(sum(BEATS[x] for x in k)))
    add("Rests", "A rest means silence. Learn how long each rest lasts, then count the beats of notes and rests together.", tbl + _qgrid(qs, 2, 14), a)
    bars = []; a = []
    while len(bars) < 8:
        k = []; tot = 0
        while True:
            x = rnd.choice(["q", "q", "h", "e", "hd", "Q"]); b = BEATS[x]
            if tot + b >= 4: break
            k.append(x); tot += b
        if tot == 0 or tot == 4 or 4 - tot not in (0.5, 1, 1.5, 2, 3): continue
        bars.append(k); a.append(_bt(4 - tot) + " beat" + ("s" if 4 - tot != 1 else ""))
    def bar_svg(k):
        o = '<text x="14" y="34" font-size="22" font-weight="700" font-family="serif">4</text><text x="14" y="56" font-size="22" font-weight="700" font-family="serif">4</text>'
        for L_ in range(5): o += f'<line x1="4" y1="{20 + L_ * 10}" x2="296" y2="{20 + L_ * 10}" stroke="#222" stroke-width="1"/>'
        o += '<line x1="296" y1="20" x2="296" y2="60" stroke="#222" stroke-width="1.6"/>'
        for j, x in enumerate(k): o += _rn(x, 52 + j * 44, 28 if x.isupper() else 30)
        o += f'<rect x="{52 + len(k) * 44 - 14}" y="14" width="{292 - (52 + len(k) * 44 - 14)}" height="52" fill="none" stroke="var(--c)" stroke-dasharray="4 3" stroke-width="1.2"/>'
        return _sv(o, "0 0 300 70")
    add("Complete the bar", "Every bar in 4/4 time has 4 beats. How many beats are missing? Draw notes or rests in the dashed box to fill the bar.", _grid([_cellbox(bar_svg(k), '<div style="font-size:12.5pt;text-align:center">Missing: ______ beats</div>', i + 1) for i, k in enumerate(bars)], 2, 4), a)
    seq = [[rnd.choice("CDEFGAB") for _ in range(8)] for _ in range(5)]
    pos = {"C": "C (space or ledger)", "D": "D", "E": "E", "F": "F", "G": "G", "A": "A", "B": "B"}
    add("Draw the notes", "Draw a filled-in note above each letter on the treble staff. Use the lines and spaces you have learned.",
        '<div style="flex:1;display:flex;flex-direction:column;gap:6pt;min-height:0">' + "".join(f'<div class="box" style="flex:1;min-height:0;display:flex;align-items:center;padding:2pt 6pt"><span class="small" style="width:16pt">{k + 1}.</span><div style="flex:1;height:100%">{_staff(None, "treble", lab=g, empty_slots=8)}</div></div>' for k, g in enumerate(seq)) + '</div>',
        ["Any correct position: C on the 3rd space (or middle C ledger line), D 4th line, E 1st line or 4th space, F 1st space or 5th line, G 2nd line, A 2nd space, B 3rd line"])
    ex = '<div class="cols" style="flex:none;margin-top:8pt;height:95pt"><div>' + _staff([0, 1, 2, 3, 4, 5, 6, 7, 8], "treble", lab="EFGABCDEF") + '</div><div>' + _staff([0, 1, 2, 3, 4, 5, 6, 7, 8], "bass", lab="GABCDEFGA") + '</div></div>'
    intro = _intro("Music Theory Worksheets", len(sheets), f"{len(sheets)} beginner music theory worksheets for ages about 6 to 12 and adult beginners: treble clef line and space notes, mixed notes, bass clef, ledger lines and middle C, note words, note values, rests, completing bars in 4/4 and drawing notes, plus answers and a certificate.",
                   ["Learn the treble clef first: lines E G B D F, spaces F A C E.", "Say the note names out loud as you write them.", "Clap the rhythms: one clap per beat helps you feel note values."], ans, rows=24, extra=ex)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("MUSIC THEORY", "Note-perfect!", "for finishing all the music theory sheets", icon='<div style="font-size:100pt;line-height:1;font-family:FreeSerif;color:var(--c)">𝄞</div>')]

# 5. Mental maths
def mentalmaths():
    rnd = _r.Random(4305); sheets = []; ans = []
    def add(t, tip, qs, a, cols=2, fs=15): sheets.append(_ws(t, len(sheets) + 1, "Work these out in your head. Write only the answer.", _tip(tip) + _qgrid(qs, cols, fs))); ans.append((t, a))
    def gen(n, f):
        qs = []; a = []; seen = set()
        while len(qs) < n:
            q, x = f()
            if q in seen: continue
            seen.add(q); qs.append(q + " = ______"); a.append(str(x))
        return qs, a
    def f1():
        a_ = rnd.randint(12, 89); k = rnd.choice([9, 11, 19, 21, 99]) if rnd.random() < 0.3 else rnd.choice([9, 11]); s = rnd.random() < 0.35
        return (f"{a_ + 30} − {k}", a_ + 30 - k) if s else (f"{a_} + {k}", a_ + k)
    add("Adding and taking 9 and 11", "To add 9, add 10 then take 1 away: 46 + 9 → 56 − 1 = 55. To add 11, add 10 then 1 more. To take away 9, take 10 then add 1 back.", *gen(24, f1))
    def f2():
        a_ = rnd.randint(5, 9); b = rnd.randint(11 - a_, 9) if rnd.random() < 0.7 else rnd.randint(3, 9); t = rnd.choice([0, 0, 10, 20, 30]); return f"{a_ + t} + {b}", a_ + t + b
    add("Bridging through 10", "Make a ten first: 8 + 5 → 8 + 2 = 10, then 3 more = 13. For 28 + 5: 28 + 2 = 30, then 3 more = 33.", *gen(24, f2))
    def f3():
        a_ = rnd.randint(11, 79); k = rnd.choice([10, 20, 30, 40, 50]); return (f"{a_ + k} − {k}", a_) if rnd.random() < 0.4 else (f"{a_} + {k}", a_ + k)
    add("Adding and taking tens", "Only the tens digit changes: 46 + 30 → 4 tens + 3 tens = 7 tens, so 76. The ones digit stays the same.", *gen(24, f3))
    def f4():
        a_ = rnd.randint(4, 12); d = rnd.choice([1, 1, 2, 3, 4]); return f"{a_} + {a_ + d}", 2 * a_ + d
    add("Near doubles", "Use a double you know: 7 + 8 → double 7 is 14, plus 1 more = 15. Or double 8 is 16, minus 1 = 15.", *gen(24, f4))
    def f5():
        a_ = rnd.randint(12, 68); b = rnd.randint(11, 98 - a_) if a_ < 87 else 11; return f"{a_} + {b}", a_ + b
    add("Partitioning", "Split the second number into tens and ones: 34 + 25 → 34 + 20 = 54, then 54 + 5 = 59.", *gen(24, f5))
    def f6():
        a_ = rnd.randint(21, 95); b = rnd.randint(a_ - 19, a_ - 4); return f"{a_} − {b}", a_ - b
    add("Taking away by counting up", "When the numbers are close, count up from the smaller one: 62 − 48 → 48 + 2 = 50, + 12 = 62, so the answer is 2 + 12 = 14.", *gen(24, f6))
    def f7():
        k = rnd.choice(["×10", "×100", "÷10", "÷100"])
        if k == "×10": a_ = rnd.randint(3, 99); return f"{a_} × 10", a_ * 10
        if k == "×100": a_ = rnd.randint(3, 45); return f"{a_} × 100", a_ * 100
        if k == "÷10": a_ = rnd.randint(3, 99); return f"{a_ * 10} ÷ 10", a_
        a_ = rnd.randint(3, 60); return f"{a_ * 100} ÷ 100", a_
    add("Multiplying and dividing by 10 and 100", "× 10 moves every digit one place to the left (add a zero for whole numbers): 37 × 10 = 370. ÷ 10 moves them one place right: 450 ÷ 10 = 45.", *gen(24, f7))
    def f8():
        k = rnd.choice([4, 5, 8, 4, 5]); a_ = rnd.randint(6, 25) if k != 5 else rnd.choice(range(12, 60, 2)); return f"{a_} × {k}", a_ * k
    add("Times 4, 5 and 8", "× 4 = double, double: 13 × 4 → 26 → 52. × 8 = double three times. × 5 = × 10 then halve: 18 × 5 → 180 → 90.", *gen(24, f8))
    def fmix():
        k = rnd.choice(["+", "−", "×", "÷"])
        if k == "+": a_, b = rnd.randint(6, 60), rnd.randint(5, 39); return f"{a_} + {b}", a_ + b
        if k == "−": a_ = rnd.randint(20, 99); b = rnd.randint(5, a_ - 5); return f"{a_} − {b}", a_ - b
        if k == "×": a_, b = rnd.randint(2, 12), rnd.randint(2, 12); return f"{a_} × {b}", a_ * b
        a_, b = rnd.randint(2, 12), rnd.randint(2, 12); return f"{a_ * b} ÷ {a_}", b
    for t in ("1-minute challenge A", "1-minute challenge B"):
        qs, a = gen(30, fmix)
        sheets.append(_ws(t, len(sheets) + 1, "Set a timer for one minute. How many can you answer? Try again another day and beat your score!", '<div style="flex:none;display:flex;gap:14pt;font-size:12pt;margin-bottom:6pt"><span>Try 1: ____ / 30</span><span>Try 2: ____ / 30</span><span>Try 3: ____ / 30</span></div>' + _qgrid(qs, 3, 15))); ans.append((t, a))
    WP = [("A bus has 47 people. 9 more get on. How many now?", "56"), ("Tom has 63 stickers and gives away 38. How many are left?", "25"), ("A box holds 8 eggs. How many in 6 boxes?", "48"), ("Pencils come in packs of 10. How many packs make 230 pencils?", "23"),
          ("Ava ran 35 laps on Monday and 26 on Tuesday. How many altogether?", "61"), ("A book costs 15. How much for 5 books?", "75"), ("There are 72 sweets shared between 8 children. How many each?", "9"), ("A plant was 28 cm. It grew 7 cm. How tall is it now?", "35 cm")]
    sheets.append(_ws("Mental word problems", len(sheets) + 1, "Solve each problem in your head using the strategies you've learned. Write only the answer.", _wp(WP))); ans.append(("Mental word problems", [a_ for _, a_ in WP]))
    intro = _intro("Mental Maths Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 7 to 11, each teaching a quick mental strategy with a worked example: adding 9 and 11, bridging through 10, adding tens, near doubles, partitioning, counting up to subtract, × and ÷ by 10 and 100, times 4, 5 and 8, two 1-minute challenges and word problems, plus answers and a certificate.",
                   ["Read the strategy box together before starting each sheet.", "Speed comes later: get them right first, then try the 1-minute challenges.", "Talk about how you worked it out: there's often more than one good way."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 4) + [cert("MENTAL MATHS", "Brain power!", "for finishing all the mental maths sheets")]

PRODUCTS = [("Tents-Puzzles", "#2f9e44", "#ebfbee", tents), ("Phonics-Worksheets", "#e64980", "#fff0f6", phonics), ("Money-Worksheets", "#e67700", "#fff9db", money),
            ("Music-Theory-Worksheets", "#5f3dc4", "#f3f0ff", music), ("Mental-Maths-Worksheets", "#1971c2", "#e7f5ff", mentalmaths)]
