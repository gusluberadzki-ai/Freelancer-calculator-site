# Round 46 printables. exec()'d by build_round.py. Reuses all helpers from more_printables39.py (which pulls in 38, 37...).
_s39 = (HERE / "more_printables39.py").read_text(); exec(_s39[:_s39.rindex("PRODUCTS = [")])
_r.seed(46)

# 1. Shikaku (rectangles)
_SKC = ["#ffc9c9", "#a5d8ff", "#b2f2bb", "#ffec99", "#d0bfff", "#ffd8a8", "#99e9f2", "#fcc2d7", "#c0eb75", "#eebefa", "#96f2d7", "#bac8ff"]
def _sk_svg(p, sol=False):
    N = p["N"]; S = 50; o = ""
    if sol:
        for k, (r0, c0, h, w) in enumerate(p["rects"]):
            o += f'<rect x="{c0 * S + 3}" y="{r0 * S + 3}" width="{w * S - 6}" height="{h * S - 6}" rx="6" fill="{_SKC[k % len(_SKC)]}" stroke="#495057" stroke-width="2.5"/>'
    for i in range(N + 1):
        o += f'<line x1="0" y1="{i * S}" x2="{N * S}" y2="{i * S}" stroke="#ced4da" stroke-width="1" stroke-dasharray="{"" if not sol else "3 3"}"/><line x1="{i * S}" y1="0" x2="{i * S}" y2="{N * S}" stroke="#ced4da" stroke-width="1" stroke-dasharray="{"" if not sol else "3 3"}"/>'
    for r, c, a in p["clues"]:
        o += f'<text x="{c * S + S / 2}" y="{r * S + S / 2 + 10}" font-size="28" font-weight="700" fill="#212529" text-anchor="middle" font-family="sans-serif">{a}</text>'
    o += f'<rect x="0" y="0" width="{N * S}" height="{N * S}" fill="none" stroke="#222" stroke-width="3"/>'
    return f'<svg viewBox="-2 -2 {N * S + 4} {N * S + 4}" style="width:100%;height:100%;display:block">{o}</svg>'
def shikaku():
    P = _json.load(open(HERE / "shikaku_round46.json")); lev = {7: "Easy", 9: "Medium", 11: "Hard"}
    ex = {"N": 4, "clues": [[0, 0, 4], [0, 3, 4], [2, 1, 6], [3, 3, 2]], "rects": [[0, 0, 2, 2], [0, 2, 2, 2], [2, 0, 2, 3], [2, 3, 2, 1]]}
    intro = pg("Shikaku Puzzles", f"{len(P)} rectangle puzzles with answers", '<div class="box" style="font-size:12pt;line-height:1.75;flex:none"><b>How to play</b><br>Divide the grid into rectangles (squares count too):<br>1. Each rectangle contains exactly one number.<br>2. The number is the area of its rectangle: how many squares it covers. A 6 could be 1 × 6, 2 × 3, 3 × 2 or 6 × 1.<br>3. Every square of the grid belongs to exactly one rectangle; no gaps, no overlaps.<br>Every puzzle has exactly one solution, checked by computer.'
                 + '<br><br><b>Tips</b><br>· Start with big numbers in tight corners and with numbers that can only fit one way.<br>· A prime number (2, 3, 5, 7, 11) must be a single row or column.<br>· Draw rectangles lightly in pencil, then go over them when you are sure. Check: all the numbers add up to the number of squares.</div>'
                 + f'<div class="cols" style="margin-top:8pt;flex:none"><div><div class="lbl">Example (4 × 4)</div><div style="width:130pt;height:130pt">{_sk_svg(ex)}</div></div><div><div class="lbl">Solved</div><div style="width:130pt;height:130pt">{_sk_svg(ex, True)}</div></div></div>'
                 + '<div class="lbl">Levels</div>' + ltbl(["Puzzles", "Level", "Grid", "Done"], ["20%", "20%", "20%", ""], ["1–10|Easy|7 × 7", "11–20|Medium|9 × 9", "21–30|Hard|11 × 11"], 24, True))
    pages = [intro]
    for i in range(0, len(P), 2):
        pair = P[i:i + 2]; p = pair[0]
        pages.append(pg(f"Puzzles {i + 1}–{i + len(pair)}", f"{lev[p['N']]} · {p['N']}×{p['N']}", '<div style="flex:1;display:flex;flex-direction:column;gap:12pt;align-items:center;min-height:0">' + "".join(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;align-items:center"><div class="small" style="align-self:stretch">Puzzle {i + k + 1} &nbsp; · &nbsp; Time: ______</div><div style="flex:1;min-height:0;aspect-ratio:1">{_sk_svg(q)}</div></div>' for k, q in enumerate(pair)) + '</div>'))
    for i in range(0, len(P), 6):
        pages.append(pg("Answers", f"Puzzles {i + 1}–{min(i + 6, len(P))}", '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:8pt 14pt;min-height:0">' + "".join(
            f'<div style="display:flex;flex-direction:column;min-height:0"><b style="color:var(--c)">Puzzle {j + 1}</b><div style="flex:1;min-height:0;aspect-ratio:1;align-self:center">{_sk_svg(P[j], True)}</div></div>' for j in range(i, min(i + 6, len(P)))) + '</div>'))
    return pages

def _bank(ws): return '<div class="box" style="flex:none;font-size:15pt;line-height:1.9;text-align:center;letter-spacing:.5pt;margin-bottom:6pt">' + " &nbsp; · &nbsp; ".join(ws) + '</div>'

# 2. Prefixes and suffixes
def affixes():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    PM = [("re", "again"), ("pre", "before"), ("mis", "wrongly"), ("over", "too much"), ("sub", "under"), ("inter", "between"), ("super", "above / extra"), ("anti", "against"), ("auto", "self"), ("bi", "two"), ("tri", "three"), ("semi", "half")]
    b = [m for _, m in PM]; _r.Random(4601).shuffle(b)
    add("Prefix meanings", "A <b>prefix</b> is a group of letters added to the <b>start</b> of a word to change its meaning: <b>re</b> + play = replay (play again).", "Match each prefix to its meaning from the box. Then write one word that uses it.", [f"<b>{p}-</b> means __________ &nbsp; e.g. ______________" for p, _ in PM], [m for _, m in PM], fs=14, extra=_bank(b))
    P2 = [("Write it again", "re", "rewrite"), ("Heat before cooking", "pre", "preheat"), ("Spell wrongly", "mis", "misspell"), ("Sleep too long", "over", "oversleep"), ("A boat that goes under the sea", "sub", "submarine"), ("A cycle with two wheels", "bi", "bicycle"),
          ("Build again", "re", "rebuild"), ("Understand wrongly", "mis", "misunderstand"), ("A circle cut in half", "semi", "semicircle"), ("A shape with three angles", "tri", "triangle"), ("Cook too long", "over", "overcook"), ("Your own signature", "auto", "autograph"),
          ("A cream against germs", "anti", "antiseptic"), ("A view before a film comes out", "pre", "preview")]
    add("Add a prefix", "Read the meaning, then pick the prefix that fits: re-, pre-, mis-, over-, sub-, bi-, semi-, tri-, auto- or anti-.", "Write the word.", [f"{m} → ______________" for m, _, _ in P2], [w for _, _, w in P2], cols=2, fs=13.5)
    SM = [("-ful", "full of"), ("-less", "without"), ("-ness", "state of being"), ("-ment", "action or result"), ("-able", "can be done"), ("-er", "a person who"), ("-ly", "in a way"), ("-ish", "a bit / like"), ("-ist", "a person who does"), ("-ous", "full of / having")]
    b = [m for _, m in SM]; _r.Random(4602).shuffle(b)
    add("Suffix meanings", "A <b>suffix</b> is added to the <b>end</b> of a word: hope + <b>ful</b> = hopeful (full of hope). Suffixes often change the word type: kind (adjective) → kindness (noun).", "Match each suffix to its meaning. Then write one word that uses it.", [f"<b>{s}</b> means __________ &nbsp; e.g. ______________" for s, _ in SM], [m for _, m in SM], fs=14, extra=_bank(b))
    S2 = [("care", "ful", "careful"), ("help", "less", "helpless"), ("kind", "ness", "kindness"), ("enjoy", "ment", "enjoyment"), ("wash", "able", "washable"), ("teach", "er", "teacher"), ("quick", "ly", "quickly"), ("child", "ish", "childish"),
          ("art", "ist", "artist"), ("danger", "ous", "dangerous"), ("fear", "less", "fearless"), ("dark", "ness", "darkness"), ("move", "ment", "movement"), ("play", "ful", "playful"), ("read", "able", "readable"), ("slow", "ly", "slowly")]
    add("Add a suffix", "Most of the time you just add the suffix: help + less = helpless.", "Add the suffix and write the new word.", [f"{w} + {s} = ______________" for w, s, _ in S2], [x for _, _, x in S2], cols=2, fs=14.5)
    S3 = [("hope", "ful", "hopeful", "keep the e: -ful starts with a consonant"), ("make", "er", "maker", "drop the e"), ("hope", "ing", "hoping", "drop the e"), ("happy", "ness", "happiness", "y → i"), ("beauty", "ful", "beautiful", "y → i"), ("run", "er", "runner", "double the n"),
          ("big", "est", "biggest", "double the g"), ("care", "less", "careless", "keep the e"), ("easy", "ly", "easily", "y → i"), ("stop", "ed", "stopped", "double the p"), ("adore", "able", "adorable", "drop the e"), ("swim", "ing", "swimming", "double the m"),
          ("lazy", "ness", "laziness", "y → i"), ("enjoy", "ment", "enjoyment", "vowel + y: keep the y"), ("fame", "ous", "famous", "drop the e"), ("hot", "est", "hottest", "double the t")]
    add("Spelling rules", "Watch out! Drop the <b>e</b> before a suffix starting with a vowel (make → making). Change <b>y</b> to <b>i</b> after a consonant (happy → happiness). Double the last letter after a short vowel (run → running).", "Add the suffix. Use the rules.", [f"{w} + {s} = ______________" for w, s, _, _ in S3], [f"{x} ({why})" for _, _, x, why in S3], cols=2, fs=14.5)
    B3 = [("unhelpful", "un", "help", "ful"), ("rebuilding", "re", "build", "ing"), ("disagreement", "dis", "agree", "ment"), ("misbehaving", "mis", "behave", "ing"), ("uncomfortable", "un", "comfort", "able"), ("replacement", "re", "place", "ment"),
          ("preheated", "pre", "heat", "ed"), ("unkindness", "un", "kind", "ness"), ("disrespectful", "dis", "respect", "ful"), ("overeating", "over", "eat", "ing"), ("unbelievable", "un", "believe", "able"), ("impatiently", "im", "patient", "ly")]
    add("Word builders", "Long words are often built from a prefix + root word + suffix: <b>un</b> + help + <b>ful</b> = unhelpful.", "Split each word into prefix, root word and suffix.", [f"{w} = ______ + __________ + ______" for w, _, _, _ in B3], [f"{p} + {r} + {s}" for _, p, r, s in B3], cols=1, fs=15)
    SE = [("Grandma had to ______ the wrong number. (dial again)", "redial"), ("The plate was ______ and smashed. (could break)", "breakable"), ("She was so ______ she couldn't stop smiling. (full of joy)", "joyful"), ("We waited ______ for the bus. (in a patient way)", "patiently"),
          ("The ______ fixed our sink. (person who does plumbing)", "plumber"), ("It was ______ to swim in the storm. (full of danger)", "dangerous"), ("I ______ the instructions and got lost. (read wrongly)", "misread"), ("The ______ of the puppy made us smile. (state of being playful)", "playfulness"),
          ("Please ______ the oven to 180 °C. (heat before)", "preheat"), ("The broken toy was ______. (without use)", "useless")]
    add("Sentence fill", "Use the clue in brackets to build the right word with a prefix or suffix.", "Fill each gap.", [s for s, _ in SE], [a for _, a in SE], fs=13.5)
    intro = _intro("Prefixes and Suffixes Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 7 to 11: what prefixes and suffixes mean, adding them to words, spelling rules (drop the e, y to i, double the letter), splitting long words into parts and using them in sentences, plus answers and a certificate.",
                   ["Make word sums with cards: one pile of prefixes, one of root words, one of suffixes.", "Hunt for prefixes and suffixes in a reading book.", "Say the spelling rule out loud before writing the word."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PREFIXES & SUFFIXES", "Word builder!", "for finishing all the prefixes and suffixes sheets")]

# 3. Homophones
def homophones():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    H1 = [("I can ___ the sea from here.", "see / sea", "see"), ("We swam in the ___.", "see / sea", "sea"), ("She has a ___ dress.", "blue / blew", "blue"), ("The wind ___ my hat off.", "blue / blew", "blew"), ("Can you ___ me?", "here / hear", "hear"), ("Come over ___.", "here / hear", "here"),
          ("I ___ a letter to Gran.", "write / right", "write"), ("Turn ___ at the shop.", "write / right", "right"), ("We ___ the match!", "won / one", "won"), ("I have ___ brother.", "won / one", "one"), ("A ___ of shoes.", "pair / pear", "pair"), ("I ate a juicy ___.", "pair / pear", "pear"),
          ("The ___ is shining.", "son / sun", "sun"), ("Their ___ is six.", "son / sun", "son")]
    add("Pick the homophone", "<b>Homophones</b> sound the same but have different spellings and meanings: see (look) and sea (water).", "Circle the right word and write it in the gap.", [f"{s} &nbsp; ({o})" for s, o, _ in H1], [a for _, _, a in H1], cols=1, fs=13.5)
    T3 = [("___ going to the park.", "They're"), ("Is that ___ dog?", "their"), ("Put it over ___.", "there"), ("___ is a cat on the wall.", "There"), ("The children packed ___ bags.", "their"), ("I think ___ late.", "they're"), ("___ house is the blue one.", "Their"), ("Look ___!", "there"),
          ("___ my favourite band.", "They're"), ("Is ___ any cake left?", "there")]
    T2 = [("I want to go ___.", "too"), ("I gave it ___ Sam.", "to"), ("I have ___ sisters.", "two"), ("It is ___ hot.", "too"), ("We went ___ school.", "to"), ("Can I come ___?", "too"), ("She is ___ years old.", "two"), ("I'm going ___ bed.", "to")]
    add("There, their, they're / to, too, two", "<b>there</b> = a place (here and there) · <b>their</b> = belongs to them · <b>they're</b> = they are. <b>to</b> = towards · <b>too</b> = also or very · <b>two</b> = 2.", "Write the correct word in each gap.", [s for s, _ in T3 + T2], [a for _, a in T3 + T2], cols=2, fs=13)
    Y = [("___ coat is on the floor.", "Your"), ("___ my best friend.", "You're"), ("___ very kind.", "You're"), ("Is this ___ pen?", "your"), ("___ going to love this.", "You're"), ("Wash ___ hands.", "your"),
         ("The dog wagged ___ tail.", "its"), ("___ raining again.", "It's"), ("___ time for bed.", "It's"), ("The tree lost ___ leaves.", "its"), ("I think ___ broken.", "it's"), ("The bird built ___ nest.", "its"),
         ("___ coming to the party?", "Who's"), ("___ bag is this?", "Whose")]
    add("Your/you're, its/it's, whose/who's", "<b>you're</b>, <b>it's</b> and <b>who's</b> are short for you are, it is (or it has) and who is. If you can say the long form, use the apostrophe!", "Write the correct word in each gap.", [s for s, _ in Y], [a for _, a in Y], cols=2, fs=14)
    MP = [("knight", "night"), ("flower", "flour"), ("mail", "male"), ("hole", "whole"), ("meat", "meet"), ("week", "weak"), ("bear", "bare"), ("tail", "tale"), ("road", "rode"), ("plain", "plane"), ("knows", "nose"), ("piece", "peace"), ("eight", "ate"), ("hair", "hare"), ("sail", "sale"), ("deer", "dear")]
    b = [y for _, y in MP]; _r.Random(4603).shuffle(b)
    add("Homophone pairs", "Every word below has a homophone partner in the box.", "Write the partner for each word.", [f"{a} → __________" for a, _ in MP], [y for _, y in MP], cols=2, fs=15, extra=_bank(b))
    MD = [("The time after sunset", "night", "knight"), ("Used to make bread", "flour", "flower"), ("Not strong", "weak", "week"), ("To get together with someone", "meet", "meat"), ("Part of your face", "nose", "knows"), ("A big wild animal", "bear", "bare"),
          ("7 days", "week", "weak"), ("A story", "tale", "tail"), ("All of something", "whole", "hole"), ("A flying machine", "plane", "plain"), ("Calm, no fighting", "peace", "piece"), ("A rabbit-like animal", "hare", "hair")]
    add("Which meaning?", "Read the meaning, then choose the right spelling.", "Circle the word that matches the meaning.", [f"{m}: &nbsp; {a} &nbsp; / &nbsp; {b_}" if i % 2 else f"{m}: &nbsp; {b_} &nbsp; / &nbsp; {a}" for i, (m, a, b_) in enumerate(MD)], [a for _, a, _ in MD], cols=1, fs=15)
    ER = [("I went too the shop.", "to"), ("Their is a spider in the bath.", "There"), ("The night rode a white horse.", "knight"), ("I need a peace of paper.", "piece"), ("We had stake and chips.", "steak"), ("Can you here the birds?", "hear"),
          ("The dog hurt it's paw.", "its"), ("I no the answer.", "know"), ("She ate the hole cake!", "whole"), ("Your the best!", "You're"), ("The see was rough today.", "sea"), ("Wear are my shoes?", "Where")]
    add("Spot the mistake", "Each sentence has one wrong homophone. Read it aloud: it sounds right, but it looks wrong!", "Underline the wrong word and write the correct spelling.", [f"{s} &nbsp; ______________" for s, _ in ER], [a for _, a in ER], cols=1, fs=14)
    WP = [("sea / see", ""), ("right / write", ""), ("flour / flower", ""), ("their / there", ""), ("knew / new", ""), ("bored / board", ""), ("break / brake", ""), ("son / sun", "")]
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr;grid-auto-rows:1fr;gap:6pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-around;font-size:13pt"><b>{p}</b><span>1. ________________________________________________</span><span>2. ________________________________________________</span></div>' for p, _ in WP) + '</div>'
    sheets.append(_ws("Write your own", len(sheets) + 1, "Write a sentence for each word in the pair to show what it means.", _tip("Drawing a tiny picture next to each word helps you remember: a flower and a bag of flour.") + body)); ans.append(("Write your own", ["Answers will vary: check each word is used with its own meaning."]))
    intro = _intro("Homophones Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 7 to 11: choosing the right homophone, there/their/they're, to/too/two, your/you're, its/it's, whose/who's, homophone pairs, meanings, spotting mistakes and writing sentences, plus answers and a certificate.",
                   ["Read sentences aloud and ask 'which meaning do I want?'.", "For contractions, try saying the long form: you're = you are.", "Make a homophone memory game with pairs of cards."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("HOMOPHONES", "Spelling star!", "for finishing all the homophones sheets")]

# 4. Probability
def _spinner(cols, labels=None, sz=92):
    n = len(cols); o = ""; import math
    for k, c in enumerate(cols):
        a0 = 2 * math.pi * k / n - math.pi / 2; a1 = 2 * math.pi * (k + 1) / n - math.pi / 2
        x0, y0, x1, y1 = 50 + 46 * math.cos(a0), 50 + 46 * math.sin(a0), 50 + 46 * math.cos(a1), 50 + 46 * math.sin(a1)
        o += f'<path d="M50 50 L{x0:.2f} {y0:.2f} A46 46 0 {1 if n == 1 else 0} 1 {x1:.2f} {y1:.2f} Z" fill="{c}" stroke="#222" stroke-width="1.5"/>'
        if labels:
            am = (a0 + a1) / 2; o += f'<text x="{50 + 30 * math.cos(am):.1f}" y="{50 + 30 * math.sin(am) + 4:.1f}" font-size="12" font-weight="700" text-anchor="middle" font-family="sans-serif">{labels[k]}</text>'
    o += '<circle cx="50" cy="50" r="4" fill="#222"/><path d="M50 50 L50 14" stroke="#222" stroke-width="3"/>'
    return f'<svg viewBox="0 0 100 100" style="width:{sz}pt;height:{sz}pt;flex:none">{o}</svg>'
def probability():
    rnd = _r.Random(4604); sheets = []; ans = []
    from fractions import Fraction as Fr
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    LK = [("The sun will rise tomorrow.", "certain"), ("You roll a 7 on a normal dice.", "impossible"), ("A coin lands on heads.", "even chance"), ("It will snow in the desert today.", "unlikely"), ("You will eat something today.", "likely / certain"), ("A baby is born on a Tuesday.", "unlikely"),
          ("You pick a red sock from a drawer of only red socks.", "certain"), ("A cat will start talking.", "impossible"), ("You roll an even number on a dice.", "even chance"), ("It will rain somewhere in the world today.", "certain / likely"), ("You win a big lottery prize.", "unlikely"), ("You roll a number less than 6.", "likely")]
    scale = '<div class="box" style="flex:none;margin-bottom:6pt"><svg viewBox="0 0 500 50" style="width:100%;height:42pt"><line x1="20" y1="20" x2="480" y2="20" stroke="#222" stroke-width="3"/>' + "".join(f'<line x1="{x}" y1="12" x2="{x}" y2="28" stroke="#222" stroke-width="3"/><text x="{x}" y="45" font-size="13" text-anchor="middle" font-family="sans-serif">{t}</text>' for x, t in [(20, "impossible"), (135, "unlikely"), (250, "even chance"), (365, "likely"), (480, "certain")]) + '</svg></div>'
    add("How likely?", "<b>Probability</b> is how likely something is to happen. We can describe it with words: impossible, unlikely, even chance, likely, certain.", "Write the best word for each event.", [f"{s} &nbsp; ______________" for s, _ in LK], [a for _, a in LK], fs=13.5, extra=scale)
    C_ = {"R": "#ff6b6b", "B": "#4dabf7", "G": "#69db7c", "Y": "#ffd43b"}; NM = {"R": "red", "B": "blue", "G": "green", "Y": "yellow"}
    spins = []
    for _ in range(6):
        n = rnd.choice([4, 5, 6, 8]); cs = [rnd.choice("RBGY") for _ in range(n)]
        while len(set(cs)) < 2: cs = [rnd.choice("RBGY") for _ in range(n)]
        t = rnd.choice(sorted(set(cs))); spins.append((cs, t))
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;align-items:center;gap:10pt">{_spinner([C_[c] for c in cs])}<div style="font-size:13pt;line-height:2">P({NM[t]}) = ______<br>P(not {NM[t]}) = ______<br>Most likely: ________</div></div>' for cs, t in spins) + '</div>'
    def mostl(cs):
        m = max(cs.count(x) for x in set(cs)); w = sorted(NM[x] for x in set(cs) if cs.count(x) == m); return " or ".join(w)
    sheets.append(_ws("Spinners", len(sheets) + 1, "Each spinner has equal sections. Write probabilities as fractions.", _tip("P(red) means 'the probability of red'. P = number of red sections ÷ total sections. P(not red) = 1 − P(red).") + body))
    ans.append(("Spinners", [f"P({NM[t]}) = {Fr(cs.count(t), len(cs))}, P(not) = {Fr(len(cs) - cs.count(t), len(cs))}, most likely {mostl(cs)}" for cs, t in spins]))
    D = [("a 4", "1/6"), ("an even number", "1/2"), ("a number greater than 4", "1/3"), ("a 7", "0"), ("a number less than 7", "1"), ("a multiple of 3", "1/3"), ("a prime number (2, 3, 5)", "1/2"), ("an odd number", "1/2"), ("a 1 or a 6", "1/3"), ("not a 5", "5/6")]
    CD = [("a heart", "1/4"), ("a red card", "1/2"), ("an ace", "1/13"), ("the queen of spades", "1/52"), ("a picture card (J, Q, K)", "3/13"), ("a black king", "1/26")]
    add("Dice and cards", "For a fair dice there are 6 equally likely outcomes. A normal pack has 52 cards: 4 suits of 13, two red suits and two black.", "Write each probability as a fraction in its simplest form.", [f"Roll {e}: ______" for e, _ in D] + [f"Pick {e}: ______" for e, _ in CD], [a for _, a in D + CD], cols=2, fs=13.5)
    qs = []; a = []
    for _ in range(8):
        cnt = {k: rnd.randint(0, 6) for k in "RBGY"}
        if sum(cnt.values()) < 4 or sum(1 for v in cnt.values() if v) < 2: cnt = {"R": 3, "B": 2, "G": 1, "Y": 0}
        tot = sum(cnt.values()); t = rnd.choice([k for k, v in cnt.items() if v])
        marbles = "".join(f'<span style="display:inline-block;width:12pt;height:12pt;border-radius:50%;background:{C_[k]};border:1px solid #495057;margin:1pt"></span>' for k in "RBGY" for _ in range(cnt[k]))
        qs.append(f'<span style="display:inline-block;width:200pt">{marbles}</span> P({NM[t]}) = ______ &nbsp; P(not {NM[t]}) = ______'); a.append(f"{Fr(cnt[t], tot)} and {Fr(tot - cnt[t], tot)}")
    add("Bag of marbles", "Count all the marbles first. P(blue) = blue marbles ÷ all marbles. The probabilities of all the colours add up to 1.", "One marble is picked without looking. Find each probability.", qs, a, fs=13)
    FD = [("1/2", "0.5", "50%"), ("1/4", "", ""), ("3/4", "", ""), ("1/5", "", ""), ("1/10", "", ""), ("2/5", "", ""), ("", "0.3", ""), ("", "", "70%"), ("", "0.25", ""), ("1/8", "", "")]
    full = {"1/2": ("0.5", "50%"), "1/4": ("0.25", "25%"), "3/4": ("0.75", "75%"), "1/5": ("0.2", "20%"), "1/10": ("0.1", "10%"), "2/5": ("0.4", "40%"), "3/10": ("0.3", "30%"), "7/10": ("0.7", "70%"), "1/8": ("0.125", "12.5%")}
    rows = []
    for f, d, p in FD:
        rows.append("|".join(x or " " for x in (f, d, p)))
    tb = ltbl(["Fraction", "Decimal", "Percentage"], ["33%", "33%", ""], rows, 10, True)
    pts = [("A", "1/2"), ("B", "0.9"), ("C", "10%"), ("D", "3/4"), ("E", "0"), ("F", "1"), ("G", "0.2")]
    line = '<div class="box" style="flex:none"><svg viewBox="0 0 500 40" style="width:100%;height:34pt"><line x1="20" y1="20" x2="480" y2="20" stroke="#222" stroke-width="3"/>' + "".join(f'<line x1="{20 + 46 * k}" y1="13" x2="{20 + 46 * k}" y2="27" stroke="#222" stroke-width="2"/><text x="{20 + 46 * k}" y="39" font-size="11" text-anchor="middle" font-family="sans-serif">{k / 10:g}</text>' for k in range(11)) + '</svg><div style="font-size:13pt">Mark these probabilities on the line: ' + " &nbsp; ".join(f"<b>{l}</b> = {v}" for l, v in pts) + '</div></div>'
    sheets.append(_ws("Probability as numbers", len(sheets) + 1, "Probabilities go from 0 (impossible) to 1 (certain). Fill in the table, then mark the points on the line.", _tip("You can write the same probability as a fraction, a decimal or a percentage: 1/4 = 0.25 = 25%.") + '<div style="flex:1;display:flex;flex-direction:column;gap:8pt;min-height:0">' + tb + line + '</div>'))
    ans.append(("Probability as numbers", ["Table: 1/4 = 0.25 = 25%; 3/4 = 0.75 = 75%; 1/5 = 0.2 = 20%; 1/10 = 0.1 = 10%; 2/5 = 0.4 = 40%; 3/10 = 0.3 = 30%; 7/10 = 0.7 = 70%; 1/4 = 0.25 = 25%; 1/8 = 0.125 = 12.5%", "Line: E at 0, C at 0.1, G at 0.2, A at 0.5, D at 0.75, B at 0.9, F at 1"]))
    tally = '<div style="flex:1;display:flex;flex-direction:column;gap:8pt;min-height:0"><div class="box" style="flex:none;font-size:13pt;line-height:1.8"><b>Experiment 1: flip a coin 20 times.</b> Before you start: how many heads do you expect? ______</div>' + ltbl(["Outcome", "Tally", "Total", "Fraction of 20"], ["20%", "40%", "15%", ""], ["Heads| | | ", "Tails| | | "], 2, False) + '<div class="box" style="flex:none;font-size:13pt;line-height:1.8"><b>Experiment 2: roll a dice 30 times.</b> How many of each number do you expect? ______</div>' + ltbl(["Number", "Tally", "Total", "Expected"], ["20%", "40%", "15%", ""], [f"{k}| | | " for k in range(1, 7)], 6, False) + '<div class="box" style="flex:1;font-size:13pt;line-height:2;min-height:0;overflow:hidden">Were your results close to what you expected? Why might they be different?<br>' + "______________________________________________________<br>" * 30 + '</div></div>'
    sheets.append(_ws("Experiments", len(sheets) + 1, "Do the experiments and record the results with tally marks.", _tip("The more times you repeat an experiment, the closer the results usually get to the probability. This is called <b>experimental probability</b>.") + tally))
    ans.append(("Experiments", ["Expected: about 10 heads and 10 tails; about 5 of each dice number. Real results vary, and get closer with more trials."]))
    WP = [("A bag has 5 red and 3 green sweets. What is the probability of picking green?", "3/8"), ("In a class of 30, 12 walk to school. A pupil is chosen at random. P(walks)?", "12/30 = 2/5"), ("The chance of rain tomorrow is 0.35. What is the chance it does NOT rain?", "0.65"),
          ("A spinner has 8 equal parts: 3 are blue. If you spin it 80 times, how many blues would you expect?", "30"), ("Ten tickets are numbered 1 to 10. P(a multiple of 4)?", "2/10 = 1/5"), ("Two coins are flipped. List all outcomes. P(two heads)?", "HH, HT, TH, TT; 1/4"),
          ("A dice is rolled 60 times. About how many 3s would you expect?", "10"), ("Sam says: 'I got tails 4 times in a row, so the next flip must be heads.' Is Sam right?", "No: each flip is still 1/2")]
    sheets.append(_ws("Word problems", len(sheets) + 1, "Show your working.", _wp(WP))); ans.append(("Word problems", [x for _, x in WP]))
    intro = _intro("Probability Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 8 to 12: the language of chance, spinners, dice and cards, bags of marbles, probability as fractions, decimals and percentages, hands-on coin and dice experiments, and word problems, plus answers and a certificate.",
                   ["Use real coins, dice and counters: probability makes much more sense hands-on.", "Always ask: how many outcomes are there altogether?", "Remember: the probabilities of all outcomes add up to 1."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("PROBABILITY", "Chance champion!", "for finishing all the probability sheets")]

# 5. Compound words
def compound():
    sheets = []; ans = []
    def add(t, tip, inst, qs, a, cols=1, fs=14, extra=""): sheets.append(_ws(t, len(sheets) + 1, inst, _tip(tip) + extra + _qgrid(qs, cols, fs))); ans.append((t, a))
    W1 = [("sun", "flower"), ("rain", "bow"), ("foot", "ball"), ("cup", "cake"), ("tooth", "brush"), ("star", "fish"), ("butter", "fly"), ("snow", "man"), ("bed", "room"), ("pan", "cake"), ("tree", "house"), ("lady", "bird"), ("pop", "corn"), ("water", "fall"), ("book", "shelf"), ("jelly", "fish")]
    add("Word sums", "A <b>compound word</b> is two words joined to make a new word: sun + flower = sunflower.", "Join the two words to make a compound word.", [f"{a} + {b} = ______________" for a, b in W1], [a + b for a, b in W1], cols=2, fs=15)
    L = [("rain", "coat"), ("hand", "bag"), ("fire", "work"), ("sand", "castle"), ("door", "bell"), ("note", "book"), ("pine", "apple"), ("air", "port"), ("head", "phone"), ("play", "ground"), ("tea", "pot"), ("light", "house")]
    R = [b for _, b in L]; _r.Random(4605).shuffle(R)
    body = '<div style="flex:1;display:flex;gap:30pt;justify-content:center;min-height:0"><div style="display:flex;flex-direction:column;justify-content:space-around;font-size:16pt">' + "".join(f"<div>{a} &nbsp; ●</div>" for a, _ in L) + '</div><div style="display:flex;flex-direction:column;justify-content:space-around;font-size:16pt">' + "".join(f"<div>● &nbsp; {b}</div>" for b in R) + '</div><div style="display:flex;flex-direction:column;justify-content:space-around;font-size:14pt">' + "".join("<div>= ______________</div>" for _ in L) + '</div></div>'
    sheets.append(_ws("Match and join", len(sheets) + 1, "Draw a line to join each word on the left to one on the right. Write the compound word.", _tip("Say the two words together out loud. Does it make a real word?") + body)); ans.append(("Match and join", [a + b for a, b in L]))
    S1 = ["sunshine", "bedtime", "seashell", "grandmother", "doorway", "earthquake", "toothpaste", "weekend", "keyboard", "skateboard", "moonlight", "basketball", "fingernail", "homework", "hairbrush", "snowflake"]
    def split(w):
        for a, b in [("sun", "shine"), ("bed", "time"), ("sea", "shell"), ("grand", "mother"), ("door", "way"), ("earth", "quake"), ("tooth", "paste"), ("week", "end"), ("key", "board"), ("skate", "board"), ("moon", "light"), ("basket", "ball"), ("finger", "nail"), ("home", "work"), ("hair", "brush"), ("snow", "flake")]:
            if a + b == w: return f"{a} + {b}"
    add("Split the word", "Every compound word can be split back into its two smaller words.", "Split each compound word into two words.", [f"{w} = ________ + ________" for w in S1], [split(w) for w in S1], cols=2, fs=14.5)
    MW = [("___ball", ["foot", "basket", "snow", "eye"], "football, basketball, snowball, eyeball"), ("rain___", ["bow", "coat", "drop", "fall"], "rainbow, raincoat, raindrop, rainfall"), ("___room", ["bed", "bath", "class", "mush"], "bedroom, bathroom, classroom, mushroom"),
          ("sun___", ["shine", "set", "rise", "glasses"], "sunshine, sunset, sunrise, sunglasses"), ("___fly", ["butter", "dragon", "fire", "house"], "butterfly, dragonfly, firefly, housefly"), ("tooth___", ["brush", "paste", "ache", "pick"], "toothbrush, toothpaste, toothache, toothpick"),
          ("___man", ["snow", "post", "fire", "police"], "snowman, postman, fireman, policeman"), ("every___", ["one", "thing", "where", "body"], "everyone, everything, everywhere, everybody")]
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-around;font-size:14pt"><b style="font-size:16pt;color:var(--c)">{p}</b>' + "".join("<span>______________</span>" for _ in range(4)) + '</div>' for p, _, _ in MW) + '</div>'
    sheets.append(_ws("Word families", len(sheets) + 1, "How many compound words can you make with each word? Aim for four.", _tip("Try different words in the gap: ___ball → football, snowball...") + body)); ans.append(("Word families", [f"e.g. {x}" for _, _, x in MW]))
    SE = [("We built a ______ on the beach. (sand + castle)", "sandcastle"), ("I brush my teeth with a ______. (tooth + brush)", "toothbrush"), ("The ______ flew from flower to flower. (butter + fly)", "butterfly"), ("Dad read the ______ at breakfast. (news + paper)", "newspaper"),
          ("We saw a ______ after the rain. (rain + bow)", "rainbow"), ("My ______ is next to the window. (bed + room)", "bedroom"), ("Shine the ______ at the dark path. (flash + light)", "flashlight / torch"), ("Please put your ______ in your bag. (home + work)", "homework"),
          ("A ______ landed on my nose. (snow + flake)", "snowflake"), ("We played on the ______ at lunch. (play + ground)", "playground")]
    add("Sentence fill", "Make the compound word from the two words in brackets.", "Fill each gap.", [s for s, _ in SE], [a for _, a in SE], fs=13.5)
    NC = [("butterfly", "Is it butter that flies? No: an insect!"), ("hotdog", "Is it a hot dog? No: a sausage in a bun!"), ("pineapple", "Is it an apple from a pine tree? No: a tropical fruit!"), ("ladybird", "Is it a lady bird? No: a small beetle!")]
    body = '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:8pt">' + "".join(f'<div class="box" style="display:flex;flex-direction:column;font-size:14pt"><b style="color:var(--c)">{w}</b><span class="small">{t}</span><div style="flex:1;border:1.5px dashed #adb5bd;border-radius:8pt;margin-top:6pt"></div><span class="small">Draw the silly meaning above.</span></div>' for w, t in NC) + '</div>'
    sheets.append(_ws("Silly meanings", len(sheets) + 1, "Some compound words don't mean exactly what their parts say. Draw a funny picture of what each word would mean if you took it literally!", _tip("Compound words can be silly: a butterfly isn't made of butter and a hotdog isn't a dog!") + body)); ans.append(("Silly meanings", ["Drawings will vary: have fun!"]))
    intro = _intro("Compound Words Worksheets", len(sheets), f"{len(sheets)} worksheets for ages about 5 to 8: word sums, matching and joining, splitting compound words, word families, sentence gaps and a silly-meanings drawing page, plus answers and a certificate.",
                   ["Cut the words into cards and play 'make a compound word' pairs.", "Clap the two parts of each word as you say it.", "Spot compound words in story books and on signs."], ans, rows=22)
    return [intro] + sheets + _ans_pages("Answers", ans, 5) + [cert("COMPOUND WORDS", "Word joiner!", "for finishing all the compound words sheets")]

PRODUCTS = [("Shikaku-Puzzles", "#0b7285", "#e3fafc", shikaku), ("Prefixes-Suffixes-Worksheets", "#5f3dc4", "#f3f0ff", affixes), ("Homophones-Worksheets", "#d9480f", "#fff4e6", homophones),
            ("Probability-Worksheets", "#1971c2", "#e7f5ff", probability), ("Compound-Words-Worksheets", "#2b8a3e", "#ebfbee", compound)]
