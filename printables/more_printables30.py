# Round 36 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(36)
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
import itertools

# 1. Nonograms (shaded-pattern logic puzzles), every one solvable by line logic alone (so the answer is unique)
def _line(clue, line):
    n = len(line); k = len(clue); memo = {}
    def ok(i, j):
        if (i, j) in memo: return memo[(i, j)]
        if i >= n: r = j == k
        elif j == k: r = all(v != 1 for v in line[i:])
        else:
            r = line[i] != 1 and ok(i + 1, j)
            L = clue[j]
            if not r and i + L <= n and all(v != 0 for v in line[i:i + L]) and (i + L == n or line[i + L] != 1): r = ok(i + L + 1, j + 1)
        memo[(i, j)] = r; return r
    if not ok(0, 0): return None
    can1 = [False] * n; can0 = [False] * n; seen = set(); st = [(0, 0)]
    while st:
        i, j = st.pop()
        if (i, j) in seen or i >= n: continue
        seen.add((i, j))
        if j == k:
            for t in range(i, n): can0[t] = True
            continue
        if line[i] != 1 and ok(i + 1, j): can0[i] = True; st.append((i + 1, j))
        L = clue[j]
        if i + L <= n and all(v != 0 for v in line[i:i + L]) and (i + L == n or line[i + L] != 1) and ok(i + L + 1, j + 1):
            for t in range(i, i + L): can1[t] = True
            if i + L < n: can0[i + L] = True
            st.append((i + L + 1, j + 1))
    return [1 if a and not b else (0 if b and not a else -1) for a, b in zip(can1, can0)]
def _clues(v): return [len(g) for g in "".join(map(str, v)).split("0") if g]
def _nono_ok(G):
    n = len(G); rc = [_clues(r) for r in G]; cc = [_clues([G[r][c] for r in range(n)]) for c in range(n)]
    S = [[-1] * n for _ in range(n)]; ch = True
    while ch:
        ch = False
        for r in range(n):
            nl = _line(rc[r], S[r])
            if nl is None: return False
            if nl != S[r]: S[r] = nl; ch = True
        for c in range(n):
            col = [S[r][c] for r in range(n)]; nl = _line(cc[c], col)
            if nl is None: return False
            if nl != col:
                for r in range(n): S[r][c] = nl[r]
                ch = True
    return all(v != -1 for row_ in S for v in row_)
def _nono(n, seed):
    rnd = _r.Random(seed)
    while True:
        G = [[1 if rnd.random() < .55 else 0 for _ in range(n)] for _ in range(n)]
        for _ in range(rnd.choice([1, 2])):
            H = [[0] * n for _ in range(n)]
            for r in range(n):
                for c in range(n):
                    s = sum(G[rr][cc] for rr in range(max(0, r - 1), min(n, r + 2)) for cc in range(max(0, c - 1), min(n, c + 2)))
                    H[r][c] = 1 if s >= 5 else (0 if s <= 3 else G[r][c])
            G = H
        if rnd.random() < .5: G = [row_[:n // 2] + row_[:n // 2][::-1] if n % 2 == 0 else row_[:n // 2 + 1] + row_[:n // 2][::-1] for row_ in G]
        fill_ = sum(map(sum, G)) / n / n
        if .35 < fill_ < .7 and all(any(r) for r in G) and all(any(G[r][c] for r in range(n)) for c in range(n)) and _nono_ok(G): return G
def _nono_html(G, cell, fs, sol=False, clues=True):
    n = len(G); rc = [_clues(r) for r in G]; cc = [_clues([G[r][c] for r in range(n)]) for c in range(n)]
    mr = max(len(x) for x in rc); mc = max(len(x) for x in cc)
    h = f'<table style="border-collapse:collapse;margin:0 auto;font-size:{fs};font-weight:700;width:auto;table-layout:fixed">'
    if clues:
        for i in range(mc):
            h += f'<tr><td colspan="{mr}"></td>' + "".join(f'<td style="width:{cell};text-align:center;vertical-align:bottom;color:var(--c);padding:0;height:{cell}">{(([""] * (mc - len(cc[c])) + [str(x) for x in cc[c]])[i])}</td>' for c in range(n)) + '</tr>'
    for r in range(n):
        h += '<tr>' + ("".join(f'<td style="text-align:right;padding:0 2pt;color:var(--c);width:{cell}">{x}</td>' for x in [""] * (mr - len(rc[r])) + [str(x) for x in rc[r]]) if clues else "")
        for c in range(n):
            bl = "2pt solid #333" if c % 5 == 0 else ".6pt solid #999"; bt = "2pt solid #333" if r % 5 == 0 else ".6pt solid #999"
            br = "2pt solid #333" if c == n - 1 else "none"; bb = "2pt solid #333" if r == n - 1 else "none"
            h += f'<td style="width:{cell};height:{cell};padding:0;border-left:{bl};border-top:{bt};border-right:{br};border-bottom:{bb};{"background:#333" if sol and G[r][c] else ""}"></td>'
        h += '</tr>'
    return h + '</table>'
def nonograms():
    small = [_nono(10, 8100 + i) for i in range(20)]; big = [_nono(15, 8300 + i) for i in range(15)]
    ex = _nono(5, 8000)
    intro = pg("Nonograms", "35 logic puzzles · 10×10 and 15×15", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Shade squares to reveal a hidden pattern. The patterns are abstract shapes, often symmetrical, rather than pictures of things. The numbers beside each row and above each column give the lengths of the runs of shaded squares in that line, in order. '
               + 'A clue of 3 1 means a run of three shaded squares, then at least one blank square, then a single shaded square.<br><br><b>Tips</b><br>· Start with big clues: in a 10-square row, a clue of 8 means the middle six squares must be shaded.<br>'
               + '· Put a small dot in squares you know are blank.<br>· Work back and forth between rows and columns; every puzzle can be solved by logic alone, with no guessing.<br>· Use a pencil and keep an eraser handy.<br><br>Twenty 10×10 puzzles, then fifteen 15×15. Answers are at the back.</div>'
               + '<div class="lbl">Example and its answer</div><div style="display:flex;justify-content:space-around;align-items:center;margin:8pt 0;flex:1">' + _nono_html(ex, "13mm", "14pt") + _nono_html(ex, "13mm", "14pt", True) + '</div>')
    pages = [intro]
    for i in range(0, 20, 2):
        body = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;{"border-bottom:1pt dashed #ccc" if j == i else ""}"><div style="display:flex;justify-content:space-between;margin-bottom:3pt"><b style="color:var(--c);font-size:13pt">Puzzle {j + 1}</b><span class="small">10×10 · Time: ______</span></div>'
                       + _nono_html(small[j], "7.4mm", "9.5pt") + '</div>' for j in (i, i + 1))
        pages.append(pg("Nonograms", f"Puzzles {i + 1}–{i + 2}", body))
    for j, G in enumerate(big):
        pages.append(pg("Nonograms", f"Puzzle {21 + j} · 15×15", '<div style="flex:1;display:flex;align-items:center;justify-content:center">' + _nono_html(G, "9mm", "11pt") + '</div><div class="small" style="text-align:right">Time: ______</div>'))
    allp = small + big
    for i in range(0, 35, 12):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 12, 35)}", '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14pt 8pt;align-content:start">' + "".join(
            f'<div style="text-align:center"><b style="font-size:10pt">{j + 1}</b>' + _nono_html(allp[j], "3.3mm" if j < 20 else "2.4mm", "7pt", True, False) + '</div>' for j in range(i, min(i + 12, 35))) + '</div>'))
    return pages

# 2. Logic grid puzzles
NAMES = [["Amy", "Ben", "Cara", "Dan"], ["Eva", "Finn", "Gita", "Hugo"], ["Iris", "Jake", "Lola", "Max"], ["Nina", "Owen", "Priya", "Sam"], ["Tess", "Umar", "Vera", "Will"], ["Zara", "Alfie", "Bea", "Carl"]]
LG = [("At the pet show, four friends each brought a different pet, and each pet won a different coloured ribbon.", ("pet", ["cat", "dog", "rabbit", "hamster"], "the {} owner", "owns the {}", "does not own the {}"), ("ribbon", ["red", "blue", "green", "gold"], "the person with the {} ribbon", "won the {} ribbon", "did not win the {} ribbon")),
      ("Four friends went to an ice cream van. Each chose a different flavour and a different topping.", ("flavour", ["vanilla", "chocolate", "mint", "strawberry"], "the person who chose {}", "chose {}", "did not choose {}"), ("topping", ["sprinkles", "a flake", "sauce", "nuts"], "the person who had {}", "had {}", "did not have {}")),
      ("Four neighbours each grow a different vegetable and have a different coloured front door.", ("vegetable", ["carrots", "beans", "potatoes", "peas"], "the person who grows {}", "grows {}", "does not grow {}"), ("door", ["blue", "red", "green", "yellow"], "the person with the {} door", "has the {} door", "does not have the {} door")),
      ("Four children each play a different instrument and practise on a different day.", ("instrument", ["piano", "violin", "drums", "flute"], "the {} player", "plays the {}", "does not play the {}"), ("day", ["Monday", "Tuesday", "Wednesday", "Thursday"], "the child who practises on {}", "practises on {}", "does not practise on {}")),
      ("Four travellers each visited a different city and travelled a different way.", ("city", ["Paris", "Rome", "Vienna", "Lisbon"], "the person who visited {}", "visited {}", "did not visit {}"), ("transport", ["train", "plane", "coach", "car"], "the person who went by {}", "went by {}", "did not go by {}")),
      ("Four friends each read a different kind of book and drank a different drink at the café.", ("book", ["mystery", "comic", "biography", "fantasy"], "the {} reader", "read the {}", "did not read the {}"), ("drink", ["tea", "coffee", "juice", "cocoa"], "the person who drank {}", "drank {}", "did not drink {}")),
      ("Four classmates each have a different favourite sport and a different favourite fruit.", ("sport", ["tennis", "football", "swimming", "netball"], "the person who loves {}", "loves {}", "does not love {}"), ("fruit", ["apples", "bananas", "grapes", "pears"], "the person who likes {}", "likes {}", "does not like {}")),
      ("Four bakers each made a different cake for the fair and sold it for a different price.", ("cake", ["lemon cake", "carrot cake", "sponge", "brownies"], "the baker of the {}", "made the {}", "did not make the {}"), ("price", ["1.50", "2.00", "2.50", "3.00"], "the baker who charged {}", "charged {}", "did not charge {}"))]
def _lg_make(n, seed):
    rnd = _r.Random(seed); story, A, B = LG[seed % len(LG)]; story = story if n == 4 else story.replace("Four ", "Three ", 1); names = NAMES[(seed // len(LG)) % len(NAMES)][:n]
    Ai = rnd.sample(A[1], n); Bi = rnd.sample(B[1], n); sa = list(range(n)); rnd.shuffle(sa); sb = list(range(n)); rnd.shuffle(sb)
    cats = [("name", names, "{}", "is {}", "is not {}"), (A[0], Ai) + A[2:], (B[0], Bi) + B[2:]]
    sol = [list(range(n)), sa, sb]
    def holds(c, p, x, ca, y, cb):  # person index with category ca value x has category cb value y
        P = [list(range(n)), p, c]
        return any(P[ca][k] == x and P[cb][k] == y for k in range(n))
    cand = []
    for ca, cb in [(0, 1), (0, 2), (1, 2)]:
        for x in range(n):
            for y in range(n): cand.append(("pos" if holds(sb, sa, x, ca, y, cb) else "neg", ca, x, cb, y))
        for x1 in range(n):
            for x2 in range(x1 + 1, n):
                for y in range(n):
                    h1, h2 = holds(sb, sa, x1, ca, y, cb), holds(sb, sa, x2, ca, y, cb)
                    if h1 != h2: cand.append(("or", ca, (x1, x2), cb, y))
    def test(cl, p, c):
        t, ca, x, cb, y = cl
        if t == "pos": return holds(c, p, x, ca, y, cb)
        if t == "neg": return not holds(c, p, x, ca, y, cb)
        return holds(c, p, x[0], ca, y, cb) != holds(c, p, x[1], ca, y, cb)
    perms = list(itertools.permutations(range(n)))
    def count(cls):
        k = 0
        for p in perms:
            for c in perms:
                if all(test(cl, list(p), list(c)) for cl in cls): k += 1
                if k > 1: return k
        return k
    rnd.shuffle(cand); w = {"pos": 1, "neg": 3, "or": 3}
    cand.sort(key=lambda cl: rnd.random() / w[cl[0]])
    cls = []
    for cl in cand:
        cls.append(cl)
        if count(cls) == 1: break
    for cl in list(cls):
        t = [x for x in cls if x is not cl]
        if count(t) == 1: cls = t
    rnd.shuffle(cls)
    def NP(ci, v): return cats[ci][2].format(cats[ci][1][v])
    def PR(ci, v, neg=False): return cats[ci][4 if neg else 3].format(cats[ci][1][v])
    txt = []
    for t, ca, x, cb, y in cls:
        if t == "or": s = f"Either {NP(ca, x[0])} or {NP(ca, x[1])} {PR(cb, y)}."
        else: s = f"{NP(ca, x)} {PR(cb, y, t == 'neg')}."
        txt.append(s[0].upper() + s[1:])
    return story, cats, txt, (sa, sb)
def _lg_grid(cats, n, cell="10mm"):
    th = lambda t: f'<td style="width:{cell};height:30mm;padding:2pt 0;vertical-align:bottom;text-align:center;border:.8pt solid #999;background:var(--s)"><div style="writing-mode:vertical-rl;transform:rotate(180deg);margin:0 auto;font-size:9.5pt;font-weight:700">{t}</div></td>'
    rh = lambda t: f'<td style="height:{cell};padding:0 4pt;text-align:right;border:.8pt solid #999;background:var(--s);font-size:9.5pt;font-weight:700;white-space:nowrap">{t}</td>'
    cl = lambda thick: f'<td style="width:{cell};height:{cell};border:.8pt solid #999;{"border-right:2pt solid #333" if thick else ""}"></td>'
    h = '<table style="border-collapse:collapse;margin:0 auto"><tr><td></td>' + "".join(th(x) for x in cats[1][1]) + "".join(th(x) for x in cats[2][1]) + '</tr>'
    for v in cats[0][1]: h += '<tr>' + rh(v) + "".join(cl(i == n - 1) for i in range(n)) + "".join(cl(False) for _ in range(n)) + '</tr>'
    for k, v in enumerate(cats[2][1]): h += f'<tr style="{"border-top:2pt solid #333" if k == 0 else ""}">' + rh(v) + "".join(cl(i == n - 1) for i in range(n)) + '</tr>'
    return h + '</table>'
def _lg_ans(cats, sol, n, fs="10pt", blank=False):
    sa, sb = sol
    return (f'<table style="border-collapse:collapse;width:100%;font-size:{fs}"><tr>' + "".join(f'<th style="border:.8pt solid #999;background:var(--s);padding:3pt">{c[0].capitalize()}</th>' for c in cats) + '</tr>'
            + "".join(f'<tr><td style="border:.8pt solid #999;padding:{"8pt" if blank else "2pt"} 4pt;font-weight:700">{cats[0][1][k]}</td><td style="border:.8pt solid #999;padding:2pt 4pt">{"" if blank else cats[1][1][sa[k]]}</td><td style="border:.8pt solid #999;padding:2pt 4pt">{"" if blank else cats[2][1][sb[k]]}</td></tr>' for k in range(n)) + '</table>')
def logicgrid():
    spec = [3] * 8 + [4] * 22; P = [(n, _lg_make(n, 9100 + i)) for i, n in enumerate(spec)]
    intro = pg("Logic Grid Puzzles", "30 puzzles · easy to medium", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Each puzzle is a short story with a few clues. Use the clues to work out which things go together. '
               + 'Mark a ✗ in the grid when two things can\'t go together and a ✓ when they must. When you place a ✓, put ✗ in the rest of that row and column inside the same block.<br><br><b>Tips</b><br>'
               + '· "Either A or B owns the cat" means exactly one of them does, so nobody else does.<br>· Use the bottom block to carry facts across: if Amy owns the cat and the cat owner won gold, Amy won gold.<br>'
               + '· Fill in the answer table when you are done. Every puzzle has exactly one answer.<br><br>Puzzles 1–8 have three of everything; puzzles 9–30 have four. Answers are at the back.</div>'
               + '<div class="lbl">Puzzle log</div>' + ft(tbl(["No.", "Done", "Time", "No.", "Done", "Time", "No.", "Done", "Time"], ["8%", "", "", "8%", "", "", "8%", "", ""], 0, 0).replace("</table>", "".join(
                   f"<tr><td>{i + 1}</td><td></td><td></td><td>{i + 11}</td><td></td><td></td><td>{i + 21}</td><td></td><td></td></tr>" for i in range(10)) + "</table>")))
    pages = [intro]
    for i, (n, (story, cats, txt, sol)) in enumerate(P):
        body = (f'<div class="box" style="flex:none;font-size:11.5pt;line-height:1.5"><i>{story}</i></div><div class="cols" style="flex:none;align-items:flex-start;margin-top:4pt"><div><div class="lbl">Clues</div><ol style="margin:2pt 0 0 14pt;padding:0;font-size:11.5pt;line-height:1.55">'
                + "".join(f"<li>{t}</li>" for t in txt) + f'</ol></div><div>{_lg_grid(cats, n, "11mm" if n == 3 else "9.5mm")}</div></div>'
                + '<div class="lbl" style="margin-top:8pt">Answer</div>' + _lg_ans(cats, sol, n, "11pt", True) + fill("Working out"))
        pages.append(pg(f"Puzzle {i + 1}", ("Easy" if n == 3 else "Medium") + " · Time: ______", body))
    for i in range(0, 30, 10):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{i + 10}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8pt 12pt;align-content:start">' + "".join(
            f'<div><b style="font-size:10pt;color:var(--c)">Puzzle {j + 1}</b>' + _lg_ans(P[j][1][1], P[j][1][3], P[j][0], "8.5pt") + '</div>' for j in range(i, i + 10)) + '</div>'))
    return pages

# 3. Addition & subtraction worksheets
AS_LEVELS = [("Number bonds to 10", "b10", "h"), ("Number bonds to 20", "b20", "h"), ("Adding within 20", "a20", "h"), ("Adding within 20", "a20", "h"), ("Taking away within 20", "s20", "h"), ("Taking away within 20", "s20", "h"),
             ("Missing numbers to 50", "m50", "h"), ("Missing numbers to 100", "m100", "h"), ("2-digit + 2-digit", "a22", "c"), ("2-digit + 2-digit", "a22", "c"), ("2-digit − 2-digit", "s22", "c"), ("2-digit − 2-digit", "s22", "c"),
             ("3-digit + 3-digit", "a33", "c"), ("3-digit + 3-digit", "a33", "c"), ("3-digit − 3-digit", "s33", "c"), ("3-digit − 3-digit", "s33", "c")]
BL = '<span style="display:inline-block;width:40pt;border-bottom:1.2pt solid #999;height:22pt;vertical-align:bottom"></span>'
def _as(kind, k, seed):
    rnd = _r.Random(seed); out = []
    while len(out) < k:
        if kind in ("b10", "b20"):
            T = 10 if kind == "b10" else 20; a = rnd.randint(0, T); f_ = rnd.random()
            q = (f"{a} + {BL} = {T}", T - a) if f_ < .4 else ((f"{BL} + {a} = {T}", T - a) if f_ < .7 else (f"{T} − {a} = {BL}", T - a))
        elif kind == "a20": a = rnd.randint(1, 12); b = rnd.randint(1, 20 - a); q = (f"{a} + {b} = {BL}", a + b)
        elif kind == "s20": a = rnd.randint(5, 20); b = rnd.randint(1, a); q = (f"{a} − {b} = {BL}", a - b)
        elif kind in ("m50", "m100"):
            T = 50 if kind == "m50" else 100; a = rnd.randint(2, T - 10); b = rnd.randint(1, T - a); f_ = rnd.choice("abcd")
            q = {"a": (f"{a} + {BL} = {a + b}", b), "b": (f"{BL} + {b} = {a + b}", a), "c": (f"{a + b} − {BL} = {a}", b), "d": (f"{BL} − {b} = {a}", a + b)}[f_]
        elif kind == "a22": a = rnd.randint(11, 89); b = rnd.randint(10, 99 - a) if a < 89 else 10; q = (a, "+", b, a + b)
        elif kind == "s22": a = rnd.randint(25, 99); b = rnd.randint(10, a - 5); q = (a, "−", b, a - b)
        elif kind == "a33": a = rnd.randint(105, 800); b = rnd.randint(100, 999 - a); q = (a, "+", b, a + b)
        else: a = rnd.randint(300, 999); b = rnd.randint(101, a - 50); q = (a, "−", b, a - b)
        if q not in out: out.append(q)
    return out
def _assheet(i, name, kind, lay):
    if lay == "h":
        ps = _as(kind, 30, 7700 + i); ans = [q[1] for q in ps]
        items = [f'<div style="display:flex;align-items:center;font-size:19pt;font-weight:600;border-bottom:.6pt solid #eee;gap:4pt"><span class="small" style="width:22pt">{k + 1}.</span>{q[0]}</div>' for k, q in enumerate(ps)]
        body = '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>'
    else:
        ps = _as(kind, 16, 7700 + i); ans = [q[3] for q in ps]
        body = '<div style="display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:1fr;gap:6pt;flex:1">' + "".join(
            f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="small" style="align-self:flex-start">{k + 1}.</span><div style="font-size:23pt;font-weight:600;text-align:right;font-variant-numeric:tabular-nums;line-height:1.2">'
            f'<div>{a}</div><div style="border-bottom:1.6pt solid #333;padding-bottom:2pt">{o} {b}</div><div style="height:30pt"></div></div></div>' for k, (a, o, b, _x) in enumerate(ps)) + '</div>'
    return pg(f"Sheet {i + 1}", name, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:6pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / ' + str(len(ans)) + ' &nbsp;☆☆☆</span></div>' + body), ans
def addsub():
    line_ = '<svg viewBox="0 0 1000 70" style="width:100%;height:auto"><line x1="10" y1="35" x2="990" y2="35" stroke="#333" stroke-width="2.5"/>' + "".join(
        f'<line x1="{10 + k * 49}" y1="{22 if k % 5 else 15}" x2="{10 + k * 49}" y2="{48 if k % 5 else 55}" stroke="#333" stroke-width="{3 if k % 5 == 0 else 1.6}"/><text x="{10 + k * 49}" y="68" font-size="15" text-anchor="middle" font-family="sans-serif" font-weight="700">{k}</text>' for k in range(21)) + '</svg>'
    hund = '<table style="border-collapse:collapse;width:100%;table-layout:fixed;flex:1">' + "".join("<tr>" + "".join(f'<td style="border:.6pt solid #bbb;text-align:center;font-size:10.5pt;padding:0;{"background:var(--s);font-weight:700" if (r * 10 + c + 1) % 10 == 0 else ""}">{r * 10 + c + 1}</td>' for c in range(10)) + "</tr>" for r in range(10)) + "</table>"
    intro = pg("Addition & Subtraction", "16 worksheets · ages 5–9", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>The sheets build step by step: number bonds to 10 and 20, adding and taking away within 20, missing numbers to 50 and 100, '
                + 'then column addition and subtraction with 2-digit and 3-digit numbers (some need carrying or exchanging). Two sheets at each step. Use the number line and hundred square below to help, then try without. Answers are at the back.</div>'
                + '<div class="lbl">Number line to 20</div>' + line_ + '<div class="lbl">Hundred square</div>' + hund
                + '<div class="lbl">My progress: colour a box for each sheet</div><div style="display:grid;grid-template-columns:repeat(16,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:4pt 0;text-align:center;font-weight:700;font-size:10pt;margin:0">{i + 1}</div>' for i in range(16)) + '</div>')
    sheets = []; ans = []
    for i, (n, k, lay) in enumerate(AS_LEVELS): p_, a = _assheet(i, n, k, lay); sheets.append(p_); ans.append(a)
    keys = [pg("Answers", f"Sheets {i + 1}–{i + 4}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
        f'<div class="box"><b style="color:var(--c)">Sheet {j + 1}: {AS_LEVELS[j][0]}</b><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2pt 6pt;margin-top:4pt;font-size:9pt">' + "".join(f'<span><span class="small">{k + 1}.</span> {x}</span>' for k, x in enumerate(ans[j])) + '</div></div>' for j in range(i, i + 4)) + '</div>') for i in range(0, 16, 4)]
    return [intro] + sheets + keys + [cert("MATHS SUPERSTAR", "Brilliant!", "for finishing all 16 addition & subtraction sheets")]

# 4. Place value worksheets
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def words(n):
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " and " + words(n % 100))
    return words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else (" and " if n % 1000 < 100 else " ") + words(n % 1000))
def _blocks(n):
    h, t, o = n // 100, n // 10 % 10, n % 10
    H = '<span style="display:inline-block;width:34pt;height:34pt;margin:1pt;border:1pt solid #333;background:repeating-linear-gradient(90deg,transparent 0 3.2pt,#333 3.2pt 3.4pt),repeating-linear-gradient(0deg,var(--s) 0 3.2pt,#333 3.2pt 3.4pt)"></span>'
    T = '<span style="display:inline-block;width:5pt;height:34pt;margin:1pt;border:1pt solid #333;background:repeating-linear-gradient(0deg,var(--s) 0 3.2pt,#333 3.2pt 3.4pt)"></span>'
    O = '<span style="display:inline-block;width:5pt;height:5pt;margin:1pt;border:1pt solid #333;background:var(--s)"></span>'
    return f'<div style="display:flex;align-items:flex-end;gap:6pt;flex-wrap:wrap">{"<span>" + H * h + "</span>" if h else ""}<span>{T * t}</span><span style="display:inline-flex;flex-wrap:wrap;width:24pt">{O * o}</span></div>'
PV_LEVELS = [("Tens and ones", "b2"), ("Tens and ones", "b2"), ("Hundreds, tens and ones", "b3"), ("Hundreds, tens and ones", "b3"), ("Expanded form", "ex"), ("Put it back together", "ex2"), ("What is the digit worth?", "dig"), ("What is the digit worth?", "dig"),
             ("Compare: <, > or =", "cmp"), ("Compare: <, > or =", "cmp"), ("Order the numbers", "ord"), ("Order the numbers", "ord"), ("Round to the nearest 10", "r10"), ("Round to the nearest 100", "r100"), ("Numbers in words", "w2d"), ("Write it in words", "d2w")]
def _pvsheet(i, name, kind):
    rnd = _r.Random(6600 + i); ans = []; items = []
    big = lambda s: f'<span style="font-size:19pt;font-weight:600">{s}</span>'
    if kind in ("b2", "b3"):
        for k in range(8):
            n = rnd.randint(11, 99) if kind == "b2" else rnd.randint(101, 499); ans.append(n)
            lab_ = ("___ tens and ___ ones = " if kind == "b2" else "___ hundreds ___ tens ___ ones = ") + BL
            items.append(f'<div class="box" style="margin:0;display:flex;flex-direction:column;justify-content:space-between"><span class="small">{k + 1}.</span>{_blocks(n)}<div style="font-size:13pt;margin-top:6pt">{lab_}</div></div>')
        body = '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(items) + '</div>'
        return pg(f"Sheet {i + 1}", name, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:6pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / 8 &nbsp;☆☆☆</span></div>'
                  + note("Big squares are hundreds, sticks are tens and small cubes are ones. Count them and write the number.") + body), ans
    nq = 20
    for k in range(nq):
        if kind == "ex": n = rnd.randint(101, 999); s = big(f"{n} = {BL} + {BL} + {BL}"); ans.append(" + ".join(str(x) for x in [n // 100 * 100, n // 10 % 10 * 10, n % 10]))
        elif kind == "ex2": n = rnd.randint(101, 9999); parts = [p for p in [n // 1000 * 1000, n // 100 % 10 * 100, n // 10 % 10 * 10, n % 10] if p]; rnd.shuffle(parts); s = big(" + ".join(map(str, parts)) + f" = {BL}"); ans.append(n)
        elif kind == "dig":
            n = rnd.randint(1000, 9999); d = str(n); p = rnd.randrange(4)
            while d[p] == "0": p = rnd.randrange(4)
            s = big("".join(f'<u style="color:var(--c)">{c}</u>' if j == p else c for j, c in enumerate(d)) + f" &nbsp;→ {BL}"); ans.append(int(d[p]) * 10 ** (3 - p))
        elif kind == "cmp":
            a = rnd.randint(100, 999); b = a if rnd.random() < .1 else (int(str(a)[::-1]) if rnd.random() < .3 and a % 10 else rnd.randint(100, 999))
            s = big(f'{a} <span style="display:inline-block;width:26pt;height:26pt;border:1.4pt solid #999;border-radius:50%;vertical-align:middle"></span> {b}'); ans.append("<" if a < b else (">" if a > b else "="))
        elif kind == "ord":
            if k >= 10: break
            xs = rnd.sample(range(100, 999), 4); s = big(", ".join(map(str, xs))) + f'<div style="margin-top:4pt">{BL} {BL} {BL} {BL}</div>'; ans.append(", ".join(map(str, sorted(xs))))
        elif kind == "r10": n = rnd.randint(11, 999); s = big(f"{n} → {BL}"); ans.append(int((n + 5) // 10 * 10))
        elif kind == "r100": n = rnd.randint(101, 9999); s = big(f"{n} → {BL}"); ans.append(int((n + 50) // 100 * 100))
        elif kind == "w2d":
            if k >= 12: break
            n = rnd.randint(13, 999); s = f'<span style="font-size:13pt">{words(n)}</span> → {BL}'; ans.append(n)
        else:
            if k >= 10: break
            n = rnd.randint(13, 999); s = big(str(n)) + '<div style="border-bottom:1.2pt solid #999;height:22pt;margin-top:2pt"></div>'; ans.append(words(n))
        items.append(f'<div style="display:flex;align-items:center;border-bottom:.6pt solid #eee;gap:6pt"><span class="small" style="width:20pt">{k + 1}.</span><div>{s}</div></div>')
    cols = 1 if kind in ("ord", "w2d", "d2w", "ex") else 2
    body = f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(items) + '</div>'
    tip = {"ex": "Split each number into hundreds, tens and ones.", "ex2": "Add the parts back together to make the number.", "dig": "Write what the underlined digit is worth. In 3482, the 4 is worth 400.", "cmp": "Write <, > or = in the circle. The mouth eats the bigger number.",
           "ord": "Write the four numbers from smallest to largest.", "r10": "Round to the nearest 10. Ones of 5 or more round up.", "r100": "Round to the nearest 100. Tens of 5 or more round up.", "w2d": "Write each number in digits.", "d2w": "Write each number in words."}[kind]
    return pg(f"Sheet {i + 1}", name, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:6pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / ' + str(len(ans)) + ' &nbsp;☆☆☆</span></div>' + note(tip) + body), ans
def placevalue():
    chart = '<table style="border-collapse:collapse;width:100%;table-layout:fixed;text-align:center;font-size:14pt"><tr>' + "".join(f'<th style="border:1pt solid #999;background:var(--c);color:#fff;padding:6pt">{x}</th>' for x in ["Thousands", "Hundreds", "Tens", "Ones"]) + '</tr><tr>' + "".join(
        f'<td style="border:1pt solid #999;padding:10pt;font-size:28pt;font-weight:800">{d}</td>' for d in "3482") + '</tr><tr>' + "".join(f'<td style="border:1pt solid #999;padding:6pt">{v}</td>' for v in ["3000", "400", "80", "2"]) + '</tr></table>'
    intro = pg("Place Value", "16 worksheets · ages 6–10", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>Place value is how much a digit is worth because of where it sits. These sheets build from counting tens and ones with pictures of blocks, to hundreds, '
               + 'expanded form, the value of a digit in 4-digit numbers, comparing and ordering, rounding to 10 and 100, and reading and writing numbers in words. Two sheets for most steps. Answers are at the back.</div>'
               + '<div class="lbl">Place value chart: 3482</div>' + chart + note("3482 = 3000 + 400 + 80 + 2: three thousand, four hundred and eighty-two.")
               + '<div class="lbl">Blocks</div><div style="display:flex;justify-content:space-around;align-items:flex-end;margin:6pt 0">' + "".join(f'<div style="text-align:center">{_blocks(v)}<div class="small" style="margin-top:4pt">{t}</div></div>' for v, t in [(100, "1 hundred"), (10, "1 ten"), (1, "1 one"), (234, "234")]) + '</div>'
               + '<div class="lbl">My progress: colour a box for each sheet</div><div style="display:grid;grid-template-columns:repeat(16,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:4pt 0;text-align:center;font-weight:700;font-size:10pt;margin:0">{i + 1}</div>' for i in range(16)) + '</div>' + fill("Notes"))
    sheets = []; ans = []
    for i, (n, k) in enumerate(PV_LEVELS): p_, a = _pvsheet(i, n, k); sheets.append(p_); ans.append(a)
    keys = []
    for i in range(0, 16, 4):
        keys.append(pg("Answers", f"Sheets {i + 1}–{i + 4}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">Sheet {j + 1}: {PV_LEVELS[j][0]}</b><div style="display:grid;grid-template-columns:repeat({1 if PV_LEVELS[j][1] in ("d2w", "ord") else (2 if PV_LEVELS[j][1] == "ex" else 4)},1fr);gap:2pt 6pt;margin-top:4pt;font-size:8.5pt">'
            + "".join(f'<span><span class="small">{k + 1}.</span> {x}</span>' for k, x in enumerate(ans[j])) + '</div></div>' for j in range(i, i + 4)) + '</div>'))
    return [intro] + sheets + keys + [cert("PLACE VALUE PRO", "Well done!", "for finishing all 16 place value sheets")]

# 5. Printable board games pack
def _svgpg(t, right, svg, foot=""):
    return pg(t, right, f'<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center">{svg}</div>' + (note(foot) if foot else ""))
def _snakes():
    S = 100; cells = []
    def xy(n):
        r = (n - 1) // 10; c = (n - 1) % 10; c = c if r % 2 == 0 else 9 - c; return 50 + c * S, 50 + (9 - r) * S
    for n in range(1, 101):
        r = (n - 1) // 10; c = (n - 1) % 10; cc = c if r % 2 == 0 else 9 - c
        fillc = ["#fff4e6", "#e7f5ff", "#ebfbee", "#fff0f6"][(r + cc) % 4]
        cells.append(f'<rect x="{cc * S}" y="{(9 - r) * S}" width="{S}" height="{S}" fill="{fillc}" stroke="#adb5bd" stroke-width="2"/><text x="{cc * S + 8}" y="{(9 - r) * S + 28}" font-size="24" font-weight="700" font-family="sans-serif" fill="#495057">{n}</text>')
    lad = [(3, 22), (8, 30), (28, 55), (36, 57), (51, 72), (63, 84), (71, 92), (80, 99)]
    snk = [(17, 4), (32, 10), (48, 26), (62, 19), (75, 54), (88, 67), (95, 73), (98, 78)]
    out = "".join(cells)
    for a, b in lad:
        (x1, y1), (x2, y2) = xy(a), xy(b); dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L * 16, dx / L * 16
        out += f'<line x1="{x1 + nx}" y1="{y1 + ny}" x2="{x2 + nx}" y2="{y2 + ny}" stroke="#8d5524" stroke-width="9" stroke-linecap="round"/><line x1="{x1 - nx}" y1="{y1 - ny}" x2="{x2 - nx}" y2="{y2 - ny}" stroke="#8d5524" stroke-width="9" stroke-linecap="round"/>'
        for k in range(1, int(L // 34)):
            t = k * 34 / L; out += f'<line x1="{x1 + dx * t + nx}" y1="{y1 + dy * t + ny}" x2="{x1 + dx * t - nx}" y2="{y1 + dy * t - ny}" stroke="#b07d48" stroke-width="6"/>'
    cols = ["#2f9e44", "#e03131", "#7048e8", "#f08c00", "#1971c2", "#c2255c", "#0c8599", "#5c940d"]
    for i, (a, b) in enumerate(snk):
        (x1, y1), (x2, y2) = xy(a), xy(b); dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L; w = 38
        pts = [(x1 + dx * t + nx * w * math.sin(t * math.pi * 3), y1 + dy * t + ny * w * math.sin(t * math.pi * 3)) for t in [k / 24 for k in range(25)]]
        d = "M" + " L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
        out += f'<path d="{d}" fill="none" stroke="{cols[i]}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/><path d="{d}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="4 14" opacity=".8"/>'
        out += f'<circle cx="{x1}" cy="{y1}" r="19" fill="{cols[i]}"/><circle cx="{x1 - 7}" cy="{y1 - 5}" r="4" fill="#fff"/><circle cx="{x1 + 7}" cy="{y1 - 5}" r="4" fill="#fff"/>'
    return f'<svg viewBox="-4 -4 1008 1008" style="width:100%;height:100%;max-height:100%">{out}<rect x="0" y="0" width="1000" height="1000" fill="none" stroke="#333" stroke-width="6"/></svg>'
def _draughts():
    o = "".join(f'<rect x="{c * 100}" y="{r * 100}" width="100" height="100" fill="{"#495057" if (r + c) % 2 else "#f1f3f5"}"/>' for r in range(8) for c in range(8))
    return f'<svg viewBox="-10 -10 820 820" style="width:100%;height:100%">{o}<rect x="0" y="0" width="800" height="800" fill="none" stroke="#212529" stroke-width="10"/></svg>'
def _morris():
    o = ""
    for k in range(3):
        a = 60 + k * 120; b = 780 - k * 120; o += f'<rect x="{a}" y="{a}" width="{b - a}" height="{b - a}" fill="none" stroke="#333" stroke-width="7"/>'
    o += '<line x1="420" y1="60" x2="420" y2="300" stroke="#333" stroke-width="7"/><line x1="420" y1="540" x2="420" y2="780" stroke="#333" stroke-width="7"/><line x1="60" y1="420" x2="300" y2="420" stroke="#333" stroke-width="7"/><line x1="540" y1="420" x2="780" y2="420" stroke="#333" stroke-width="7"/>'
    for k in range(3):
        a = 60 + k * 120; b = 780 - k * 120; m = 420
        for x, y in [(a, a), (m, a), (b, a), (a, m), (b, m), (a, b), (m, b), (b, b)]: o += f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="#333" stroke-width="6"/>'
    return f'<svg viewBox="0 0 840 840" style="width:100%;height:100%">{o}</svg>'
def _foxgeese():
    pts = [(x, y) for x in range(7) for y in range(7) if (2 <= x <= 4) or (2 <= y <= 4)]; P = set(pts); o = ""; s = 110; off = 60
    for x, y in pts:
        for dx, dy in [(1, 0), (0, 1)] + ([(1, 1), (1, -1)] if (x + y) % 2 == 0 else []):
            if (x + dx, y + dy) in P: o += f'<line x1="{off + x * s}" y1="{off + y * s}" x2="{off + (x + dx) * s}" y2="{off + (y + dy) * s}" stroke="#333" stroke-width="5"/>'
    for x, y in pts: o += f'<circle cx="{off + x * s}" cy="{off + y * s}" r="20" fill="#fff" stroke="#333" stroke-width="5"/>'
    return f'<svg viewBox="0 0 780 780" style="width:100%;height:100%">{o}</svg>'
def _mancala():
    o = '<rect x="10" y="10" width="1380" height="560" rx="120" fill="#f4e3c7" stroke="#8d5524" stroke-width="10"/>'
    o += '<ellipse cx="130" cy="290" rx="80" ry="220" fill="#e6c79c" stroke="#8d5524" stroke-width="6"/><ellipse cx="1270" cy="290" rx="80" ry="220" fill="#e6c79c" stroke="#8d5524" stroke-width="6"/>'
    for r in range(2):
        for c in range(6): o += f'<circle cx="{300 + c * 160}" cy="{160 + r * 260}" r="70" fill="#e6c79c" stroke="#8d5524" stroke-width="6"/>'
    o += '<text x="700" y="300" font-size="30" text-anchor="middle" font-family="sans-serif" fill="#8d5524" font-weight="700">← play goes this way (anticlockwise) ←</text>'
    return f'<svg viewBox="0 0 1400 580" style="width:100%;height:100%"><g transform="rotate(0)">{o}</g></svg>'
def _hex(n=11):
    r = 30; w = math.sqrt(3) * r; o = ""
    for i in range(n):
        for j in range(n):
            cx = 60 + j * w + i * w / 2; cy = 60 + i * 1.5 * r
            pts = " ".join(f"{cx + r * math.cos(math.radians(60 * k - 30)):.1f},{cy + r * math.sin(math.radians(60 * k - 30)):.1f}" for k in range(6))
            o += f'<polygon points="{pts}" fill="#fff" stroke="#495057" stroke-width="2.5"/>'
    W = 60 + (n - 1) * w * 1.5 + 60; H = 60 + (n - 1) * 1.5 * r + 60
    o += f'<line x1="{60 - w / 2}" y1="{60 - r - 8}" x2="{60 + (n - 1) * w + w / 2}" y2="{60 - r - 8}" stroke="#e03131" stroke-width="12"/>'
    o += f'<line x1="{60 + (n - 1) * w / 2 - w / 2}" y1="{60 + (n - 1) * 1.5 * r + r + 8}" x2="{60 + (n - 1) * w * 1.5 + w / 2}" y2="{60 + (n - 1) * 1.5 * r + r + 8}" stroke="#e03131" stroke-width="12"/>'
    o += f'<line x1="{60 - w / 2 - 8}" y1="{60 - r / 2}" x2="{60 + (n - 1) * w / 2 - w / 2 - 8}" y2="{60 + (n - 1) * 1.5 * r + r / 2}" stroke="#1971c2" stroke-width="12"/>'
    o += f'<line x1="{60 + (n - 1) * w + w / 2 + 8}" y1="{60 - r / 2}" x2="{60 + (n - 1) * w * 1.5 + w / 2 + 8}" y2="{60 + (n - 1) * 1.5 * r + r / 2}" stroke="#1971c2" stroke-width="12"/>'
    return f'<svg viewBox="0 0 {W + 20:.0f} {H:.0f}" style="width:100%;height:100%">{o}</svg>'
def _counters():
    cols = [("#e03131", "#fff"), ("#1971c2", "#fff"), ("#2f9e44", "#fff"), ("#f08c00", "#fff"), ("#212529", "#fff"), ("#f8f9fa", "#212529")]
    o = ""
    for r in range(6):
        for c in range(9):
            f_, t = cols[r]; o += f'<circle cx="{60 + c * 110}" cy="{60 + r * 120}" r="45" fill="{f_}" stroke="#333" stroke-width="3" stroke-dasharray="8 6"/><circle cx="{60 + c * 110}" cy="{60 + r * 120}" r="30" fill="none" stroke="{t}" stroke-width="3" opacity=".6"/>'
    return f'<svg viewBox="0 0 1000 730" style="width:100%;height:100%">{o}</svg>'
def _dice():
    pip = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (0, 2), (2, 0), (2, 2)], 5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)], 6: [(0, 0), (0, 2), (1, 0), (1, 2), (2, 0), (2, 2)]}
    def face(x, y, n, s=150): return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fff" stroke="#333" stroke-width="4"/>' + "".join(f'<circle cx="{x + s * (0.25 + 0.25 * c)}" cy="{y + s * (0.25 + 0.25 * r)}" r="{s * .08}" fill="#212529"/>' for r, c in pip[n])
    def net(ox, oy):
        s = 150; pos = [(1, 0, 1), (0, 1, 2), (1, 1, 3), (2, 1, 5), (3, 1, 4), (1, 2, 6)]
        g = "".join(face(ox + c * s, oy + r * s, n) for c, r, n in pos)
        for c, r in [(0, 0), (2, 0), (0, 2), (2, 2)]:
            x, y = ox + c * s, oy + r * s; g += f'<path d="M{x + (s if c == 0 else 0)},{y + (s if r == 0 else 0)} l{(-1 if c == 0 else 1) * 0},{0}" />'
        tabs = [(ox + s, oy, "t"), (ox + 2 * s, oy + s, "t"), (ox + 3 * s, oy + s, "t"), (ox + 2 * s, oy + 2 * s, "b"), (ox + 3 * s, oy + 2 * s, "b"), (ox + s, oy + 3 * s, "b2")]
        for x, y, k in [(ox + s, oy + s, "")]: pass
        return g
    return f'<svg viewBox="0 0 1300 960" style="width:100%;height:100%">{net(30, 20)}{net(660, 20)}<text x="650" y="940" text-anchor="middle" font-size="28" font-family="sans-serif" fill="#555">Cut round each cross, fold along the lines and tape the edges. Opposite faces add up to 7.</text></svg>'
def boardgames():
    rules = [("Snakes and Ladders", "2–6 players · ages 4+", "Everyone starts off the board next to square 1. Take turns to roll one dice and move that many squares, following the numbers. Land at the foot of a ladder and climb up it; land on a snake's head and slide down to its tail. The first to reach 100 exactly wins (if your roll would take you past 100, stay where you are)."),
             ("Draughts (Checkers)", "2 players · ages 6+", "Each player puts 12 counters on the dark squares of the three rows nearest them. Take turns to move one counter diagonally forward onto an empty dark square. Jump over an opponent's counter into an empty square just beyond to capture it, and keep jumping if you can. You must capture when you can. Reach the far row to crown your counter (stack two): kings move and jump backwards too. Win by capturing or blocking all your opponent's counters."),
             ("Nine Men's Morris", "2 players · ages 7+", "Each player has 9 counters. Take turns to place one on any empty point. Three of yours in a straight line along a line of the board is a mill: remove one of your opponent's counters (not from a mill, unless there is nothing else). When all are placed, take turns to slide a counter along a line to a neighbouring empty point, still making mills. When a player is down to 3 counters they may jump to any empty point. You win when your opponent has only 2 counters or cannot move."),
             ("Fox and Geese", "2 players · ages 6+", "One player is the fox (1 counter, starting in the centre) and the other has 13 geese (filling the bottom arm and the row above it). Take turns to move one piece one step along a line to an empty point. Geese can't move backwards (up); the fox can move any way and captures by jumping over a goose into an empty point, as in draughts. The fox wins by capturing enough geese that they can't trap him; the geese win by hemming the fox in so he can't move."),
             ("Mancala", "2 players · ages 6+", "Put 4 seeds (beans, buttons or counters) in each of the 12 small pits. Each player owns the 6 pits nearest them and the store on their right. On your turn, scoop up all the seeds from one of your pits and sow them one at a time anticlockwise into the following pits, including your own store but not your opponent's. If your last seed lands in your store, go again. If it lands in an empty pit on your side, capture it and the seeds in the pit opposite into your store. When one side is empty, the other player stores their remaining seeds. Most seeds wins."),
             ("Hex", "2 players · ages 8+", "One player is red and owns the top and bottom edges; the other is blue and owns the left and right edges. Take turns to colour in (or place a counter on) any empty hexagon. Red tries to make a connected chain of red hexagons joining the two red edges; blue tries to join the blue edges. There are no draws: someone always wins. Tip: to make it fair, after the first move the second player may choose to swap colours.")]
    rp = lambda rs: pg("How to play", "Board Games Pack", "".join(f'<div class="box" style="flex:1;margin-bottom:6pt"><b style="font-size:14pt;color:var(--c)">{t}</b> <span class="small">{w}</span><div style="font-size:11pt;line-height:1.55;margin-top:4pt">{x}</div></div>' for t, w, x in rs))
    cover = pg("Board Games Pack", "6 classic games to print and play", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>What\'s inside</b><br>Six classic board games, each on its own full page: Snakes and Ladders, Draughts (Checkers), Nine Men\'s Morris, Fox and Geese, Mancala and Hex, plus easy rules, a page of counters to cut out, two dice to fold, and a score sheet.'
                + '<br><br><b>Tips</b><br>· Print on thick paper or card, or glue the boards onto cereal-box card.<br>· Slip boards into plastic sleeves to keep them clean.<br>· No dice? Use the fold-up dice, or a spinner made from a pencil and a paperclip.<br>· Buttons, coins or dried beans make great counters, and Mancala needs 48 small seeds.</div>'
                + '<div class="lbl">Games</div>' + ltbl(["Game", "Players", "Played?", "Favourite?"], ["", "16%", "14%", "14%"], [r[0] for r in rules], 34, True))
    score = pg("Score sheet", "Board Games Pack", ft(tbl(["Date", "Game", "Players", "Winner", "Notes"], ["13%", "20%", "25%", "16%", ""], 22, 22)))
    return [cover, rp(rules[:3]), rp(rules[3:]), _svgpg("Snakes and Ladders", "2–6 players", _snakes()), _svgpg("Draughts (Checkers)", "2 players", _draughts(), "Put the board so each player has a light square in their bottom-right corner."),
            _svgpg("Nine Men's Morris", "2 players", _morris()), _svgpg("Fox and Geese", "2 players", _foxgeese(), "Fox starts in the centre. The 13 geese fill the bottom arm and the full row just above it."),
            _svgpg("Mancala", "2 players", _mancala(), "Turn the page sideways if you like. Each player owns the row of pits nearest them and the big store on their right."),
            _svgpg("Hex", "2 players", _hex(), "Red joins top and bottom; blue joins left and right."), _svgpg("Counters", "Cut out", _counters(), "Cut out along the dashed circles. Print twice if you need more, or glue onto card first."),
            _svgpg("Fold-up dice", "Cut, fold, tape", _dice()), score]

PRODUCTS = [("Nonogram-Puzzle-Book", "#0b7285", "#e3fafc", nonograms), ("Logic-Grid-Puzzles", "#862e9c", "#f8f0fc", logicgrid), ("Addition-Subtraction-Worksheets", "#e03131", "#fff5f5", addsub),
            ("Place-Value-Worksheets", "#0c8599", "#e3fafc", placevalue), ("Printable-Board-Games-Pack", "#2f9e44", "#ebfbee", boardgames)]
