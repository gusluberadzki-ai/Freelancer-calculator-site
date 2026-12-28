"""Tents puzzle generator with a uniqueness check. Run: python3 tents_gen.py -> tents_round43.json
Rules: each tree has one tent next to it (up/down/left/right), tents never touch (not even diagonally), row/column clues count tents."""
import random, json, time, sys
from multiprocessing import Pool
def nb4(N, r, c): return [(r + a, c + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + a < N and 0 <= c + b < N]
def matching(trees, tents, N):
    tl = list(tents); adj = {t: [x for x in nb4(N, *t) if x in trees] for t in tl}; m = {}
    def aug(t, seen):
        for x in adj[t]:
            if x in seen: continue
            seen.add(x)
            if x not in m or aug(m[x], seen): m[x] = t; return True
        return False
    return all(aug(t, set()) for t in tl)
def count(N, trees, rows, cols, cap=2):
    cand = {(r, c) for (tr, tc) in trees for (r, c) in nb4(N, tr, tc) if (r, c) not in trees}
    rowc = [[c for c in range(N) if (r, c) in cand] for r in range(N)]
    sols = []; colc = [0] * N
    from itertools import combinations
    def ok_tree_done(r, T):
        # trees in row r-1 must have a tent neighbour once rows up to r are fixed
        for (tr, tc) in trees:
            if tr == r - 1 and not any(x in T for x in nb4(N, tr, tc)): return False
        return True
    def rec(r, T, prev):
        if len(sols) >= cap: return
        if r == N:
            if ok_tree_done(N, T) and all(colc[c] == cols[c] for c in range(N)) and matching(trees, T, N): sols.append(set(T))
            return
        for comb in combinations(rowc[r], rows[r]):
            if any(b - a < 2 for a, b in zip(comb, comb[1:])): continue
            if any(abs(c - p) <= 1 for c in comb for p in prev): continue
            if any(colc[c] + 1 > cols[c] for c in comb): continue
            for c in comb: colc[c] += 1
            Tn = T | {(r, c) for c in comb}
            remaining_ok = all(cols[c] - colc[c] <= (N - 1 - r + 1) // 2 + 1 for c in range(N))
            if remaining_ok and ok_tree_done(r, Tn): rec(r + 1, Tn, comb)
            for c in comb: colc[c] -= 1
            if len(sols) >= cap: return
    rec(0, set(), ())
    return len(sols), (sols[0] if sols else None)
def make(args):
    N, seed = args; rnd = random.Random(seed); t0 = time.time()
    target = {6: 7, 7: 9, 8: 12}[N]
    while time.time() - t0 < 60:
        tents = set(); cells = [(r, c) for r in range(N) for c in range(N)]; rnd.shuffle(cells)
        for (r, c) in cells:
            if len(tents) >= target: break
            if all(abs(r - a) > 1 or abs(c - b) > 1 for a, b in tents): tents.add((r, c))
        if len(tents) < target: continue
        trees = set(); okk = True
        for t in sorted(tents, key=lambda _: rnd.random()):
            opts = [x for x in nb4(N, *t) if x not in tents and x not in trees]
            if not opts: okk = False; break
            trees.add(rnd.choice(opts))
        if not okk: continue
        rows = [sum(1 for t in tents if t[0] == r) for r in range(N)]; cols = [sum(1 for t in tents if t[1] == c) for c in range(N)]
        n, s = count(N, trees, rows, cols)
        if n == 1: return {"N": N, "trees": sorted(trees), "tents": sorted(s), "rows": rows, "cols": cols}
    return None
if __name__ == "__main__":
    jobs = [(6, 4300 + i) for i in range(14)] + [(7, 5300 + i) for i in range(14)] + [(8, 6300 + i) for i in range(16)]
    t0 = time.time()
    with Pool(4) as p: res = p.map(make, jobs)
    out = []
    for N in (6, 7, 8): out += [x for x in res if x and x["N"] == N][:10]
    print({N: sum(1 for x in out if x["N"] == N) for N in (6, 7, 8)}, round(time.time() - t0, 1))
    json.dump(out, open("tents_round43.json", "w"))
