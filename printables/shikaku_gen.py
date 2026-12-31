"""Shikaku (rectangles) generator with uniqueness check. Run: python3 shikaku_gen.py -> shikaku_round46.json"""
import random, json, sys
def cands(N, clues):
    pos = {(r, c) for r, c, _ in clues}; out = []
    for (r, c, a) in clues:
        L = []
        for h in range(1, a + 1):
            if a % h: continue
            w = a // h
            if h > N or w > N: continue
            for r0 in range(r - h + 1, r + 1):
                for c0 in range(c - w + 1, c + 1):
                    if r0 < 0 or c0 < 0 or r0 + h > N or c0 + w > N: continue
                    cells = frozenset((rr, cc) for rr in range(r0, r0 + h) for cc in range(c0, c0 + w))
                    if len(cells & pos) == 1: L.append((r0, c0, h, w, cells))
        out.append(L)
    return out
def count(N, clues, cap=2):
    C = cands(N, clues); res = [0]; sol = [None]
    cover = {}
    for i, L in enumerate(C):
        for k, x in enumerate(L):
            for cell in x[4]: cover.setdefault(cell, []).append((i, k))
    def rec(used, chosen, lefti):
        if res[0] >= cap: return
        if not lefti:
            if len(used) == N * N: res[0] += 1; sol[0] = dict(chosen)
            return
        # pick uncovered cell with fewest options
        best = None
        for cell in ((r, c) for r in range(N) for c in range(N)):
            if cell in used: continue
            opts = [(i, k) for i, k in cover.get(cell, []) if i in lefti and not (C[i][k][4] & used)]
            if best is None or len(opts) < len(best): best = opts
            if len(best) <= 1: break
        if best is None: return
        for i, k in best:
            chosen[i] = C[i][k][:4]; rec(used | C[i][k][4], chosen, lefti - {i}); del chosen[i]
    rec(frozenset(), {}, frozenset(range(len(clues))))
    return res[0], sol[0]
def make(N, rnd, maxa):
    while True:
        grid = [[-1] * N for _ in range(N)]; rects = []
        for r in range(N):
            for c in range(N):
                if grid[r][c] >= 0: continue
                opts = []
                for h in range(1, N - r + 1):
                    for w in range(1, N - c + 1):
                        if h * w > maxa: break
                        if all(grid[rr][cc] < 0 for rr in range(r, r + h) for cc in range(c, c + w)): opts.append((h, w))
                        else: break
                big = [o for o in opts if o[0] * o[1] >= 2] or opts
                h, w = rnd.choice(big)
                for rr in range(r, r + h):
                    for cc in range(c, c + w): grid[rr][cc] = len(rects)
                rects.append((r, c, h, w))
        if sum(1 for _, _, h, w in rects if h * w == 1) > 1: continue
        clues = []
        for (r, c, h, w) in rects: clues.append((r + rnd.randrange(h), c + rnd.randrange(w), h * w))
        n, s = count(N, clues)
        if n == 1: return {"N": N, "clues": [list(x) for x in clues], "rects": [list(s[i]) for i in range(len(clues))]}
if __name__ == "__main__":
    rnd = random.Random(46); out = []
    for N, k, ma in ((7, 10, 8), (9, 10, 10), (11, 10, 12)):
        for _ in range(k): out.append(make(N, rnd, ma)); print(N, len(out), file=sys.stderr)
    json.dump(out, open("shikaku_round46.json", "w"))
