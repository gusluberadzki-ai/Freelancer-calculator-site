"""Generate math cage puzzles (Latin square + arithmetic cages) with unique solutions. python3 cage_gen.py N COUNT SEED OUT.json"""
import random, sys, json, itertools, math
def latin(n, rnd):
    base = [[(r + c) % n + 1 for c in range(n)] for r in range(n)]
    rnd.shuffle(base); cols = list(range(n)); rnd.shuffle(cols); sym = list(range(1, n + 1)); rnd.shuffle(sym)
    return [[sym[base[r][c] - 1] for c in cols] for r in range(n)]
def cages(n, rnd, maxs):
    left = {(r, c) for r in range(n) for c in range(n)}; out = []
    while left:
        cell = min(left); grp = [cell]; left.remove(cell); size = rnd.choices([1, 2, 3, 4], [1, 5, 4, 1 if maxs >= 4 else 0])[0]
        while len(grp) < size:
            nb = [(r + dr, c + dc) for r, c in grp for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)) if (r + dr, c + dc) in left]
            if not nb: break
            x = rnd.choice(nb); grp.append(x); left.remove(x)
        out.append(grp)
    return out
def op_for(vals, rnd):
    if len(vals) == 1: return ("", vals[0])
    if len(vals) == 2:
        a, b = max(vals), min(vals); opts = ["+", "−", "×"] + (["÷", "÷"] if a % b == 0 else [])
        o = rnd.choice(opts); return (o, {"+": a + b, "−": a - b, "×": a * b, "÷": a // b}[o])
    o = rnd.choice(["+", "×"]); return (o, sum(vals) if o == "+" else math.prod(vals))
def ok(o, t, vals):
    if o == "": return vals[0] == t
    if o == "+": return sum(vals) == t
    if o == "×": return math.prod(vals) == t
    a, b = max(vals), min(vals)
    return a - b == t if o == "−" else a == b * t
def count(n, cg, lim=2):
    cell_cage = {}
    for k, (cells, o, t) in enumerate(cg):
        for x in cells: cell_cage[x] = k
    cells = sorted(cell_cage, key=lambda x: (len(cg[cell_cage[x]][0]), x)); g = {}; res = [0]
    def partial(k):
        cs, o, t = cg[k]; vs = [g[x] for x in cs if x in g]
        if len(vs) < len(cs):
            if o == "+": return sum(vs) < t
            if o == "×": return t % math.prod(vs) == 0
            return True
        return ok(o, t, vs)
    order = [(r, c) for r in range(n) for c in range(n)]
    def rec(i):
        if res[0] >= lim: return
        if i == len(order): res[0] += 1; return
        r, c = order[i]
        used = {g.get((r, k)) for k in range(n)} | {g.get((k, c)) for k in range(n)}
        for v in range(1, n + 1):
            if v in used: continue
            g[(r, c)] = v
            if partial(cell_cage[(r, c)]): rec(i + 1)
            del g[(r, c)]
    rec(0); return res[0]
def make(n, rnd):
    while True:
        L = latin(n, rnd); cs = cages(n, rnd, 4 if n >= 6 else 3); cg = []
        for grp in cs:
            o, t = op_for([L[r][c] for r, c in grp], rnd); cg.append((grp, o, t))
        if count(n, cg) == 1:
            return {"N": n, "S": L, "C": [[[list(x) for x in grp], o, t] for grp, o, t in cg]}
if __name__ == "__main__":
    n, cnt, seed, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rnd = random.Random(seed); json.dump([make(n, rnd) for _ in range(cnt)], open(out, "w"))
