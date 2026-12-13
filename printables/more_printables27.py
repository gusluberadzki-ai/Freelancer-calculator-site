# Round 33 printables. exec()'d by build_round.py, so lines/chks are in scope.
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
_r.seed(33)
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

# 1. Number bingo cards (75-ball)
def _bingo_card(seed):
    _r.seed(seed); cols = [sorted(_r.sample(range(1 + 15 * k, 16 + 15 * k), 5)) for k in range(5)]
    return cols
def _card_html(cols, no, cell="20mm", fs="24pt"):
    h = f'<table style="border-collapse:collapse;margin:0 auto;width:auto;table-layout:fixed;border:2pt solid var(--c)"><tr>' + "".join(f'<td style="width:{cell};height:13mm;padding:0;text-align:center;vertical-align:middle;background:var(--c);color:#fff;font-size:26pt;font-weight:800;border:none">{x}</td>' for x in "BINGO") + "</tr>"
    for r in range(5):
        h += "<tr>" + "".join(f'<td style="width:{cell};height:{cell};padding:0;text-align:center;vertical-align:middle;border:1pt solid #aaa;font-size:{fs};font-weight:700">' + ('<span style="font-size:11pt;color:var(--c);font-weight:800">FREE<br>★</span>' if (r == 2 and k == 2) else str(cols[k][r])) + '</td>' for k in range(5)) + "</tr>"
    return h + f'</table><div class="small" style="text-align:center;margin-top:3pt">Card {no:02d}</div>'
def bingo():
    cards = []; seen = set(); s = 7000
    while len(cards) < 50:
        c = _bingo_card(s); key = tuple(tuple(x) for x in c); s += 1
        if key not in seen: seen.add(key); cards.append(c)
    intro = pg("Number Bingo", "50 cards · 75-ball", '<div class="box" style="font-size:11.5pt;line-height:1.7;flex:none"><b>How to play</b><br>Give everyone a card (or two) and some counters or a pen. The caller draws numbers 1 to 75 at random '
               + '(cut up the calling cards at the back, or use the caller sheet and any random number method) and calls them out with the letter, like "B 7" or "N 42". Players cover the number if it is on their card. The centre square is free. '
               + 'The first to complete the pattern for that game shouts "Bingo!" and the caller checks their numbers against the caller sheet.<br><br>Every card is different. Print on card, laminate and use dry-wipe pens to play again and again.</div>'
               + '<div class="lbl">Winning patterns</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10pt">' + "".join(
                   f'<div style="text-align:center"><div style="display:grid;grid-template-columns:repeat(5,16pt);gap:2pt;justify-content:center">' + "".join(f'<span style="width:16pt;height:16pt;border:1pt solid #aaa;background:{"var(--c)" if f(r, c) else "#fff"}"></span>' for r in range(5) for c in range(5)) + f'</div><b style="font-size:10pt">{n}</b></div>'
                   for n, f in [("Any line", lambda r, c: r == 2), ("Four corners", lambda r, c: r in (0, 4) and c in (0, 4)), ("Letter X", lambda r, c: r == c or r + c == 4), ("Full house", lambda r, c: True),
                                ("Picture frame", lambda r, c: r in (0, 4) or c in (0, 4)), ("Letter T", lambda r, c: r == 0 or c == 2), ("Postage stamp", lambda r, c: r < 2 and c > 2), ("Plus sign", lambda r, c: r == 2 or c == 2)]) + '</div>'
               + '<div class="lbl">Game log</div>' + ft(tbl(["Game", "Pattern", "Prize", "Winner"], ["10%", "30%", "20%", ""], 10, 20)))
    pages = [intro]
    for i in range(0, 50, 2):
        pages.append(pg("Bingo", f"Cards {i + 1}–{i + 2}", '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + _card_html(cards[i], i + 1) + _card_html(cards[i + 1], i + 2) + '</div>'))
    caller = pg("Caller Sheet", "Cross off each number as it is called", '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8pt;flex:1">' + "".join(
        f'<div style="display:flex;flex-direction:column"><div style="background:var(--c);color:#fff;text-align:center;font-size:24pt;font-weight:800;border-radius:4pt 4pt 0 0">{L_}</div>'
        + "".join(f'<div style="flex:1;border:1pt solid #ccc;border-top:none;display:flex;align-items:center;justify-content:center;font-size:17pt;font-weight:700">{n}</div>' for n in range(1 + 15 * k, 16 + 15 * k)) + '</div>' for k, L_ in enumerate("BINGO")) + '</div>')
    calls = [pg("Calling Cards", f"Cut out and draw from a bag · {a}–{a + 24}", '<div style="display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:1fr;flex:1;border:1pt dashed #bbb">' + "".join(
        f'<div style="border:1pt dashed #bbb;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="color:var(--c);font-size:14pt">{"BINGO"[(n - 1) // 15]}</b><span style="font-size:28pt;font-weight:800">{n}</span></div>' for n in range(a, a + 25)) + '</div>') for a in (1, 26, 51)]
    return pages + [caller] + calls

# 2. Cryptogram puzzle book
PROVERBS = ["Actions speak louder than words.", "A journey of a thousand miles begins with a single step.", "Every cloud has a silver lining.", "Where there is a will, there is a way.", "Practice makes perfect.",
            "The early bird catches the worm.", "Better late than never.", "Do not count your chickens before they hatch.", "Many hands make light work.", "Rome was not built in a day.", "Still waters run deep.",
            "Too many cooks spoil the broth.", "You cannot judge a book by its cover.", "An apple a day keeps the doctor away.", "Fortune favours the bold.", "Honesty is the best policy.", "Laughter is the best medicine.",
            "Look before you leap.", "Necessity is the mother of invention.", "Slow and steady wins the race.", "The pen is mightier than the sword.", "Two heads are better than one.", "When in Rome, do as the Romans do.",
            "A picture is worth a thousand words.", "A friend in need is a friend indeed.", "All good things must come to an end.", "Birds of a feather flock together.", "Curiosity killed the cat.", "Don't put all your eggs in one basket.",
            "Great minds think alike.", "Home is where the heart is.", "If it is not broken, do not fix it.", "Knowledge is power.", "Make hay while the sun shines.", "No news is good news.", "Out of sight, out of mind.",
            "Patience is a virtue.", "The grass is always greener on the other side.", "There is no place like home.", "Time and tide wait for no one.", "Absence makes the heart grow fonder.", "An ounce of prevention is worth a pound of cure.",
            "Beauty is in the eye of the beholder.", "Every dog has its day.", "Hope for the best, prepare for the worst.", "It takes two to tango.", "Little strokes fell great oaks.", "Old habits die hard.", "The best things in life are free.", "Variety is the spice of life."]
def _cipher(seed):
    _r.seed(seed); A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    while True:
        b = list(A); _r.shuffle(b)
        if all(x != y for x, y in zip(A, b)): return dict(zip(A, b))
def _crypto_html(text, key, hints, big=True):
    words = text.upper().split(); out = '<div style="display:flex;flex-wrap:wrap;gap:4pt 12pt;align-items:flex-end">'
    fs, w = ("18pt", "20pt") if big else ("8pt", "9pt")
    for wd in words:
        out += '<div style="display:flex">'
        for ch in wd:
            if ch.isalpha():
                top = key[ch]; ans = ch if (ch in hints or not big) else ""
                out += (f'<div style="width:{w};text-align:center;margin-right:1pt"><div style="height:{"24pt" if big else "10pt"};border-bottom:1pt solid #555;font-size:{fs};font-weight:700;color:var(--c)">{ans}</div>'
                        f'<div style="font-size:{"12pt" if big else "6.5pt"};color:#555;font-weight:600">{top}</div></div>')
            else: out += f'<div style="width:{"6pt" if big else "3pt"};font-size:{fs};font-weight:700;align-self:flex-start">{ch}</div>'
        out += '</div>'
    return out + '</div>'
def crypto():
    puz = []
    for i, t in enumerate(PROVERBS):
        key = _cipher(5100 + i); letters = sorted(set(c for c in t.upper() if c.isalpha())); _r.seed(5300 + i)
        nh = 3 if i < 15 else (2 if i < 35 else 1); hints = set(_r.sample(letters, nh)); puz.append((t, key, hints))
    intro = pg("Cryptograms", "50 puzzles · easy to hard", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>How to play</b><br>Each puzzle is a well-known saying written in code: every letter has been swapped for a different letter. '
               + 'The code changes from puzzle to puzzle, but inside one puzzle a letter always stands for the same letter. Write your guess on the line above each coded letter. A few letters are given to start you off.<br><br><b>Tips</b><br>'
               + '· One-letter words are almost always A or I.<br>· Common short words: THE, AND, YOU, ARE, IS, IT, OF, TO, IN.<br>· E, T, A, O and N are the most common letters in English.<br>· Look for double letters (LL, EE, SS, OO) and word endings like -ING and -ED.<br><br>'
               + 'Puzzles 1–15 give three letters, 16–35 two, and 36–50 one. Answers are at the back.</div>'
               + '<div class="lbl">Example</div><div class="box" style="flex:none">' + _crypto_html("Practice makes perfect.", _cipher(1), set("PRACTICE")) + '</div>'
               + '<div class="lbl">Letter frequency helper</div><div style="display:grid;grid-template-columns:repeat(13,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:2pt;text-align:center;font-weight:700">{c}<div style="height:16pt"></div></div>' for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ") + '</div>'
               + '<div class="lbl">Notes</div><div style="flex:1;overflow:hidden;min-height:0">' + lines(30) + '</div>')
    pages = [intro]
    for i in range(0, 50, 3):
        body = "".join(f'<div class="box" style="flex:1;display:flex;flex-direction:column;margin-bottom:6pt"><div style="display:flex;justify-content:space-between"><b style="color:var(--c);font-size:13pt">Puzzle {j + 1}</b><span class="small">Hints: '
                       + ", ".join(f"{puz[j][1][h]} = {h}" for h in sorted(puz[j][2])) + '</span></div><div style="flex:1;display:flex;align-items:center">' + _crypto_html(*puz[j]) + '</div>'
                       + '<div style="display:grid;grid-template-columns:repeat(13,1fr);gap:1pt;margin-top:4pt">' + "".join(f'<div style="font-size:6.5pt;color:#999;border-bottom:.6pt solid #ddd;height:12pt">{c}=</div>' for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ") + '</div></div>' for j in range(i, min(i + 3, 50)))
        pages.append(pg("Cryptograms", f"Puzzles {i + 1}–{min(i + 3, 50)}", body))
    for i in range(0, 50, 25):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 25, 50)}", ft(tbl(["No.", "Answer"], ["8%", ""], 0, 0).replace("</table>", "".join(f"<tr><td>{j + 1}</td><td style='font-size:10pt'>{PROVERBS[j]}</td></tr>" for j in range(i, min(i + 25, 50))) + "</table>"))))
    return pages

# 3. Addition & subtraction worksheets
def _probs(kind, n, seed):
    _r.seed(seed); out = []; seen = set()
    while len(out) < n:
        if kind == "add10": a = _r.randint(0, 10); b = _r.randint(0, 10 - a); op = "+"
        elif kind == "sub10": a = _r.randint(1, 10); b = _r.randint(0, a); op = "−"
        elif kind == "add20": a = _r.randint(2, 18); b = _r.randint(1, 20 - a); op = "+"
        elif kind == "sub20": a = _r.randint(5, 20); b = _r.randint(1, a); op = "−"
        elif kind == "mix20": a = _r.randint(2, 20); b = _r.randint(1, a); op = _r.choice("+−"); a, b = (a - b, b) if op == "+" and a - b >= 0 else (a, b)
        elif kind == "add2": a = _r.randint(10, 89); b = _r.randint(10, 99 - a) if a < 89 else 10; op = "+"
        elif kind == "add2n":  # no regrouping
            a = _r.randint(11, 88); op = "+"
            if a % 10 == 9: continue
            b = _r.randint(0, 9 - a % 10) + 10 * _r.randint(1, 9 - a // 10)
        elif kind == "sub2n": a = _r.randint(21, 99); b = 10 * _r.randint(1, a // 10 - 1) + _r.randint(0, a % 10); op = "−"
        elif kind == "add2r":
            a = _r.randint(15, 79); b = _r.randint(10 - a % 10 if a % 10 else 1, 9) + 10 * _r.randint(1, max(1, 8 - a // 10)); op = "+"
            if (a % 10) + (b % 10) < 10 or a + b > 99: continue
        elif kind == "sub2r":
            a = _r.randint(31, 98); b = 10 * _r.randint(1, a // 10 - 1) + _r.randint(a % 10 + 1, 9) if a % 10 < 9 else 19; op = "−"
            if b % 10 <= a % 10 or b >= a: continue
        elif kind == "mix100": op = _r.choice("+−"); a = _r.randint(20, 99); b = _r.randint(5, 99 - a) if op == "+" and a < 94 else _r.randint(5, a - 1); op = op if (op == "−" or a + b <= 99) else "−"
        k = (a, op, b)
        if k in seen and len(seen) < 60: continue
        seen.add(k); out.append((a, op, b, a + b if op == "+" else a - b))
    return out
WS_LEVELS = [("Adding within 10", "add10", "h"), ("Adding within 10", "add10", "h"), ("Taking away within 10", "sub10", "h"), ("Taking away within 10", "sub10", "h"), ("Adding within 20", "add20", "h"), ("Adding within 20", "add20", "h"),
             ("Taking away within 20", "sub20", "h"), ("Taking away within 20", "sub20", "h"), ("Mixed within 20", "mix20", "h"), ("Mixed within 20", "mix20", "h"), ("2-digit adding (no carrying)", "add2n", "v"), ("2-digit adding (no carrying)", "add2n", "v"),
             ("2-digit taking away (no borrowing)", "sub2n", "v"), ("2-digit taking away (no borrowing)", "sub2n", "v"), ("2-digit adding with carrying", "add2r", "v"), ("2-digit adding with carrying", "add2r", "v"),
             ("2-digit taking away with borrowing", "sub2r", "v"), ("2-digit taking away with borrowing", "sub2r", "v"), ("Mixed to 100", "mix100", "v"), ("Mixed to 100", "mix100", "v")]
def _sheet(i, name, kind, lay):
    if lay == "h":
        ps = _probs(kind, 30, 6000 + i)
        body = '<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:0 24pt;flex:1">' + "".join(
            f'<div style="display:flex;align-items:center;font-size:20pt;font-weight:600;border-bottom:.6pt solid #eee"><span class="small" style="width:22pt">{k + 1}.</span>{a} {op} {b} = <span style="display:inline-block;width:48pt;border-bottom:1.2pt solid #999;margin-left:6pt;height:22pt"></span></div>' for k, (a, op, b, _) in enumerate(ps)) + '</div>'
    else:
        ps = _probs(kind, 20, 6000 + i)
        body = '<div style="display:grid;grid-template-columns:repeat(5,1fr);grid-auto-rows:1fr;gap:6pt;flex:1">' + "".join(
            f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="small" style="align-self:flex-start">{k + 1}.</span><div style="font-size:24pt;font-weight:600;text-align:right;font-variant-numeric:tabular-nums;line-height:1.2">'
            f'<div>&nbsp;&nbsp;{a:>2}</div><div style="border-bottom:1.6pt solid #333;padding-bottom:2pt">{op} {b:>2}</div><div style="height:30pt"></div></div></div>' for k, (a, op, b, _) in enumerate(ps)) + '</div>'
    return pg(f"Sheet {i + 1}", name, '<div class="small" style="display:flex;justify-content:space-between;margin-bottom:6pt"><span>Name: ____________________</span><span>Date: __________</span><span>Score: ____ / ' + str(len(ps)) + ' &nbsp;☆☆☆</span></div>' + body), ps
def addsub():
    intro = pg("Adding & Taking Away", "20 worksheets · ages 5–8", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>The sheets build up step by step: adding and taking away within 10, then within 20, then mixed, then two-digit sums in columns, first without and then with carrying and borrowing. '
                + 'Two sheets at each step mean extra practice. Little and often works best: one sheet a day, then mark it together and colour in the stars. Use counters, fingers or the number line below for the early sheets. Answers are at the back.</div>'
                + '<div class="lbl">Number line 0–20</div><div style="display:flex;justify-content:space-between;border-top:2pt solid #333;padding-top:2pt;margin:6pt 0 10pt">' + "".join(f'<span style="font-size:11pt;font-weight:700;width:14pt;text-align:center;border-left:1pt solid #333">{n}</span>' for n in range(21)) + '</div>'
                + '<div class="lbl">Hundred square</div><div style="display:grid;grid-template-columns:repeat(10,1fr);grid-auto-rows:1fr;flex:1;border:1pt solid #bbb">' + "".join(f'<div style="border:.5pt solid #ccc;display:flex;align-items:center;justify-content:center;font-size:12pt;font-weight:600;{"background:var(--s)" if n % 10 == 0 else ""}">{n}</div>' for n in range(1, 101)) + '</div>'
                + '<div class="lbl">My progress: colour a box for each sheet</div><div style="display:grid;grid-template-columns:repeat(20,1fr);gap:3pt">' + "".join(f'<div class="box" style="padding:3pt 0;text-align:center;font-weight:700;font-size:9pt">{i + 1}</div>' for i in range(20)) + '</div>')
    sheets = []; ans = []
    for i, (n, k, lay) in enumerate(WS_LEVELS): p_, ps = _sheet(i, n, k, lay); sheets.append(p_); ans.append(ps)
    keys = []
    for i in range(0, 20, 4):
        keys.append(pg("Answers", f"Sheets {i + 1}–{i + 4}", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10pt;align-content:start">' + "".join(
            f'<div class="box"><b style="color:var(--c)">Sheet {j + 1}</b><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2pt 6pt;margin-top:4pt;font-size:9pt">' + "".join(f'<span><span class="small">{k + 1}.</span> {x}</span>' for k, (*_, x) in enumerate(ans[j])) + '</div></div>' for j in range(i, i + 4)) + '</div>'))
    return [intro] + sheets + keys + [cert("MATHS STAR", "Brilliant!", "for finishing all 20 adding & taking away sheets")]

# 4. Telling the time worksheets
def _clock(h=None, m=None, size="100%", nums=True, minutes=False):
    s = '<svg viewBox="-60 -60 120 120" style="width:' + size + ';height:auto;display:block" xmlns="http://www.w3.org/2000/svg"><circle r="54" fill="#fff" stroke="#333" stroke-width="2.4"/>'
    for k in range(60):
        a = k * 6 * math.pi / 180; r1 = 48 if k % 5 else 44
        s += f'<line x1="{r1 * math.sin(a):.1f}" y1="{-r1 * math.cos(a):.1f}" x2="{51 * math.sin(a):.1f}" y2="{-51 * math.cos(a):.1f}" stroke="#555" stroke-width="{1.6 if k % 5 == 0 else .6}"/>'
    if nums:
        for k in range(1, 13):
            a = k * 30 * math.pi / 180; s += f'<text x="{37 * math.sin(a):.1f}" y="{-37 * math.cos(a) + 4.5:.1f}" font-size="12" font-weight="700" text-anchor="middle" fill="#222">{k}</text>'
    if minutes:
        for k in range(0, 60, 5):
            a = k * 6 * math.pi / 180; s += f'<text x="{59 * math.sin(a):.1f}" y="{-59 * math.cos(a) + 2:.1f}" font-size="5.5" text-anchor="middle" fill="var(--c)">{k:02d}</text>'
    if h is not None:
        ha = ((h % 12) + m / 60) * 30 * math.pi / 180; ma = m * 6 * math.pi / 180
        s += f'<line x1="0" y1="0" x2="{24 * math.sin(ha):.1f}" y2="{-24 * math.cos(ha):.1f}" stroke="#222" stroke-width="4.2" stroke-linecap="round"/>'
        s += f'<line x1="0" y1="0" x2="{38 * math.sin(ma):.1f}" y2="{-38 * math.cos(ma):.1f}" stroke="var(--c)" stroke-width="2.6" stroke-linecap="round"/>'
    return s + '<circle r="3" fill="#222"/></svg>'
def _tword(h, m):
    nxt = h % 12 + 1; hh = h if h else 12
    if m == 0: return f"{hh} o'clock"
    if m == 30: return f"half past {hh}"
    if m == 15: return f"quarter past {hh}"
    if m == 45: return f"quarter to {nxt}"
    return f"{m} past {hh}" if m < 30 else f"{60 - m} to {nxt}"
T_LEVELS = [("O'clock", [0]), ("O'clock", [0]), ("Half past", [0, 30]), ("Half past", [0, 30]), ("Quarter past & quarter to", [0, 15, 30, 45]), ("Quarter past & quarter to", [0, 15, 30, 45]),
            ("5 minutes", list(range(0, 60, 5))), ("5 minutes", list(range(0, 60, 5))), ("To the minute", list(range(60))), ("To the minute", list(range(60)))]
def clocks():
    intro = pg("Telling the Time", "Worksheets · ages 5–9", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>For grown-ups</b><br>The short black hand shows the hour. The long coloured hand shows the minutes. '
               + 'Work through the levels in order: o\'clock, half past, quarter past and quarter to, five minutes, then to the minute. Each level has "read the clock" pages (write the time) and "draw the hands" pages. '
               + 'Talk about times in your day too: "We have lunch at 12 o\'clock." Answers are at the back.</div>'
               + '<div style="display:flex;gap:16pt;align-items:center;flex:1;min-height:0"><div style="flex:1.2">' + _clock(10, 10, "100%", True, True) + '</div><div style="flex:1;font-size:11pt;line-height:1.9">'
               + '<b style="color:var(--c)">Minutes around the clock</b><br>Each number on the clock is 5 minutes for the long hand.<br>12 → o\'clock (:00)<br>3 → quarter past (:15)<br>6 → half past (:30)<br>9 → quarter to (:45)<br><br>This clock says <b>10 past 10</b>, or <b>10:10</b>.</div></div>')
    pages = [intro]; keys = []; _r.seed(8800)
    for i, (name, mins) in enumerate(T_LEVELS):
        ts = [(_r.randint(1, 12), _r.choice(mins)) for _ in range(9)]
        if i % 2 == 0:
            cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:4pt"><div style="width:52mm">{_clock(h, m)}</div><div style="display:flex;gap:6pt;align-items:center;font-size:16pt"><span style="width:26pt;border-bottom:1.2pt solid #999;height:20pt"></span>:<span style="width:26pt;border-bottom:1.2pt solid #999;height:20pt"></span></div></div>' for h, m in ts)
            pages.append(pg(f"{name}", "Read the clock: write the time", f'<div class="small" style="margin-bottom:6pt">Name: ____________________ &nbsp; Date: __________</div><div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">{cells}</div>'))
            keys.append((name + " (read)", [f"{h}:{m:02d}" for h, m in ts]))
        else:
            cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:4pt"><div style="width:52mm">{_clock()}</div><div style="font-size:15pt;font-weight:700">{h}:{m:02d}</div><div class="small">{_tword(h, m)}</div></div>' for h, m in ts)
            pages.append(pg(f"{name}", "Draw the hands", f'<div class="small" style="margin-bottom:6pt">Name: ____________________ &nbsp; Date: __________</div><div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:6pt;flex:1;align-items:center">{cells}</div>'))
            keys.append((name + " (draw)", [f"{h}:{m:02d}" for h, m in ts]))
    # words <-> digital matching page and my day page
    _r.seed(8900); ts = [(_r.randint(1, 12), _r.choice([0, 15, 30, 45, 5, 20, 40, 50])) for _ in range(10)]
    pages.append(pg("Words & Numbers", "Write each time in words", ft(tbl(["", "Time", "In words"], ["6%", "18%", ""], 0, 0).replace("</table>", "".join(f"<tr><td>{k + 1}</td><td style='font-size:16pt;font-weight:700'>{h}:{m:02d}</td><td></td></tr>" for k, (h, m) in enumerate(ts)) + "</table>"))))
    keys.append(("Words & numbers", [_tword(h, m) for h, m in ts]))
    pages.append(pg("My Day", "Draw the hands and write what you do", '<div style="display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:1fr;gap:8pt;flex:1">' + "".join(
        f'<div class="box" style="display:flex;flex-direction:column;align-items:center"><b>{t}</b><div style="width:36mm">{_clock()}</div><div style="width:100%;flex:1;min-height:0;overflow:hidden">' + lines(3) + '</div></div>' for t in ["Wake up", "Breakfast", "School / play", "Lunch", "Afternoon", "Dinner", "Bath", "Story time", "Bedtime"]) + '</div>'))
    keys_html = "".join(f'<div class="box" style="margin-bottom:5pt"><b style="color:var(--c)">{n}</b><div style="display:grid;grid-template-columns:repeat({5 if "words" in n else 9},1fr);gap:2pt;font-size:{"8" if "words" in n else "10"}pt;margin-top:3pt">' + "".join(f"<span>{k + 1}. {x}</span>" for k, x in enumerate(v)) + '</div></div>' for n, v in keys)
    pages.append(pg("Answers", "Draw-the-hands pages: check the hands match the time", keys_html))
    return pages + [cert("TIME TELLER", "Super!", "for learning to tell the time", '<div style="width:110pt">' + _clock(3, 0) + '</div>')]

# 5. Geometric mandala colouring book
def _petal(r1, r2, w):
    m = (r1 + r2) / 2; return f"M0 {-r1:.1f} Q{w:.1f} {-m:.1f} 0 {-r2:.1f} Q{-w:.1f} {-m:.1f} 0 {-r1:.1f}Z"
def _ring(kind, r1, r2, n, rot):
    seg = 360 / n; out = ""; w = math.pi * (r1 + r2) / n * 0.55
    for k in range(n):
        a = rot + k * seg; g = f'<g transform="rotate({a:.2f})">'
        if kind == "petal": out += g + f'<path d="{_petal(r1, r2, w)}"/>' + (f'<path d="{_petal(r1 + (r2 - r1) * .25, r2 - (r2 - r1) * .2, w * .45)}"/>' if r2 - r1 > 10 else "") + "</g>"
        elif kind == "dot": out += g + f'<circle cx="0" cy="{-(r1 + r2) / 2:.1f}" r="{min((r2 - r1) / 2, w * .8):.1f}"/></g>'
        elif kind == "tri": out += g + f'<path d="M{-w:.1f} {-r1:.1f} L0 {-r2:.1f} L{w:.1f} {-r1:.1f}Z"/></g>'
        elif kind == "drop":
            out += g + f'<path d="M0 {-r1:.1f} C{w * 1.1:.1f} {-r1 - (r2 - r1) * .35:.1f} {w * .5:.1f} {-r2:.1f} 0 {-r2:.1f} C{-w * .5:.1f} {-r2:.1f} {-w * 1.1:.1f} {-r1 - (r2 - r1) * .35:.1f} 0 {-r1:.1f}Z"/><circle cx="0" cy="{-r1 - (r2 - r1) * .6:.1f}" r="{(r2 - r1) * .12:.1f}"/></g>'
        elif kind == "scallop":
            a0 = math.radians(-seg / 2); a1 = math.radians(seg / 2)
            out += g + f'<path d="M{r1 * math.sin(a0):.1f} {-r1 * math.cos(a0):.1f} Q0 {-r2 * 1.08:.1f} {r1 * math.sin(a1):.1f} {-r1 * math.cos(a1):.1f}"/></g>'
        elif kind == "leaf": out += g + f'<path d="{_petal(r1, r2, w * .7)}" transform="rotate(12)"/><line x1="0" y1="{-r1:.1f}" x2="0" y2="{-r2:.1f}" transform="rotate(12)"/></g>'
        elif kind == "diamond": m = (r1 + r2) / 2; out += g + f'<path d="M0 {-r1:.1f} L{w * .6:.1f} {-m:.1f} L0 {-r2:.1f} L{-w * .6:.1f} {-m:.1f}Z"/></g>'
        elif kind == "spoke": out += g + f'<line x1="0" y1="{-r1:.1f}" x2="0" y2="{-r2:.1f}"/></g>'
    return out
def _mandala(seed):
    _r.seed(seed); r = _r.uniform(6, 10); body = f'<circle r="{r:.1f}"/>'; ns = [6, 8, 10, 12, 16]; n = _r.choice(ns)
    while r < 88:
        kind = _r.choice(["petal", "petal", "dot", "tri", "drop", "scallop", "leaf", "diamond", "petal", "spoke"])
        h = _r.uniform(7, 16) if kind not in ("dot", "spoke") else _r.uniform(4, 8); r2 = min(92, r + h)
        n = _r.choice([x for x in [n, n * 2, max(6, n // 2)] if 6 <= x <= 48]) if kind != "dot" else _r.choice([n * 2, n * 3]) if n * 2 <= 48 else n
        rot = _r.choice([0, 180 / n])
        if _r.random() < 0.5 or kind in ("tri", "spoke", "scallop"): body += f'<circle r="{r:.1f}"/>'
        body += _ring(kind, r, r2, n, rot); r = r2 + _r.choice([0, 0, 1.5])
    body += f'<circle r="{min(r, 93):.1f}"/>'
    return f'<svg viewBox="-96 -96 192 192" style="width:100%;flex:1;min-height:0" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width=".55" stroke-linejoin="round">{body}</g></svg>'
def _tess(kind, seed):
    _r.seed(seed); el = []
    if kind == "hex":
        R = 12
        for row in range(-1, 21):
            for col in range(-1, 11):
                cx = col * R * 1.732 + (R * .866 if row % 2 else 0); cy = row * R * 1.5
                pts = " ".join(f"{cx + R * math.cos(math.radians(60 * k + 30)):.1f},{cy + R * math.sin(math.radians(60 * k + 30)):.1f}" for k in range(6))
                el.append(f'<polygon points="{pts}"/>'); el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R * .45:.1f}"/>' if (row + col) % 3 == 0 else "")
    elif kind == "circles":
        R = 14
        for row in range(-1, 19):
            for col in range(-1, 14): el.append(f'<circle cx="{col * R:.1f}" cy="{row * R:.1f}" r="{R:.1f}"/>')
    elif kind == "waves":
        for k in range(-2, 40): el.append(f'<path d="M-10 {k * 7} ' + " ".join(f"Q{x * 20 + 5} {k * 7 + (-6 if x % 2 else 6)} {x * 20 + 10} {k * 7}" for x in range(0, 12)) + '"/>')
        for k in range(0, 9): el.append(f'<line x1="{k * 22 + 5}" y1="0" x2="{k * 22 + 5}" y2="260"/>')
    elif kind == "stars":
        S = 30
        for row in range(-1, 10):
            for col in range(-1, 8):
                cx, cy = col * S + (S / 2 if row % 2 else 0), row * S
                el.append(f'<path transform="translate({cx},{cy}) scale(1.35)" d="M0,-10 L2.9,-4 L9.5,-3.1 L4.7,1.5 L5.9,8.1 L0,5 L-5.9,8.1 L-4.7,1.5 L-9.5,-3.1 L-2.9,-4Z"/><circle cx="{cx + S / 2}" cy="{cy + S / 2}" r="5"/><rect x="{cx - 14}" y="{cy - 14}" width="28" height="28"/>')
    elif kind == "squares":
        S = 20
        for row in range(0, 14):
            for col in range(0, 10):
                x, y = col * S, row * S; el.append(f'<rect x="{x}" y="{y}" width="{S}" height="{S}"/>')
                t = (row * 3 + col * 7 + seed) % 4
                el.append([f'<path d="M{x} {y} L{x + S} {y + S} M{x + S} {y} L{x} {y + S}"/>', f'<circle cx="{x + S / 2}" cy="{y + S / 2}" r="{S / 2 - 2}"/>', f'<path d="M{x + S / 2} {y} L{x + S} {y + S / 2} L{x + S / 2} {y + S} L{x} {y + S / 2}Z"/>', f'<path d="M{x} {y + S} A{S} {S} 0 0 1 {x + S} {y}"/>'][t])
    elif kind == "triangles":
        S = 20; Hh = S * .866
        for row in range(-1, 17):
            for col in range(-1, 12):
                x = col * S + (S / 2 if row % 2 else 0); y = row * Hh
                el.append(f'<path d="M{x} {y + Hh} L{x + S / 2} {y} L{x + S} {y + Hh}Z"/>')
                if (row * col + seed) % 3 == 0: el.append(f'<circle cx="{x + S / 2}" cy="{y + Hh * .62}" r="{S * .17}"/>')
    return f'<svg viewBox="0 0 180 240" preserveAspectRatio="xMidYMid slice" style="width:100%;flex:1;min-height:0;border:1pt solid #222" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#222" stroke-width=".55">{"".join(el)}</g></svg>'
def mandalas():
    intro = pg("Geometric Colouring", "30 designs for adults", '<div class="box" style="font-size:11pt;line-height:1.7;flex:none"><b>Slow down and colour</b><br>24 mandalas and 6 all-over patterns, each on its own page with plenty of small and large shapes to fill. '
               + 'There is no right way: work from the centre out, pick a palette of three or four colours, or colour by feel. Each design is printed on one side only, so pens won\'t show through onto the next design. Print on thicker paper for markers.</div>'
               + '<div class="lbl">Palette ideas: test your pens and pencils here</div><div style="display:grid;grid-template-columns:repeat(8,1fr);gap:6pt">' + "".join('<div style="height:34pt;border:1pt solid #aaa;border-radius:50%"></div>' for _ in range(16)) + '</div>'
               + '<div class="lbl">Colouring log</div>' + ft(tbl(["Design", "Date", "Colours I used", "Favourite?"], ["10%", "14%", "", "12%"], 14, 20)))
    pages = [intro]; tk = ["hex", "circles", "waves", "stars", "squares", "triangles"]
    for i in range(30):
        if i % 5 == 4: art = _tess(tk[i // 5], 40 + i); nm = "Pattern"
        else: art = _mandala(1200 + i); nm = "Mandala"
        pages.append(f'<div class="pg" style="align-items:center"><div class="small" style="align-self:stretch;display:flex;justify-content:space-between;margin-bottom:4pt"><span>{nm} · design {i + 1}</span><span>Coloured by ____________ on ________</span></div>{art}</div>')
        pages.append('<div class="pg"></div>')
    return pages

PRODUCTS = [("Number-Bingo-Cards", "#e03131", "#fff5f5", bingo), ("Cryptogram-Puzzle-Book", "#5f3dc4", "#f3f0ff", crypto), ("Adding-Taking-Away-Worksheets", "#1971c2", "#e7f5ff", addsub),
            ("Telling-the-Time-Worksheets", "#2f9e44", "#ebfbee", clocks), ("Geometric-Mandala-Colouring-Book", "#495057", "#f1f3f5", mandalas)]
