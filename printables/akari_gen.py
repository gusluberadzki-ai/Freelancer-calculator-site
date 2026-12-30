"""Light Up (Akari) puzzle generator with uniqueness check. Run: python3 akari_gen.py -> akari_round45.json"""
import random, json, sys
def build(N, black):
    W = [(r, c) for r in range(N) for c in range(N) if (r, c) not in black]
    vis = {}
    for (r, c) in W:
        s = set()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            rr, cc = r + dr, c + dc
            while 0 <= rr < N and 0 <= cc < N and (rr, cc) not in black: s.add((rr, cc)); rr += dr; cc += dc
        vis[(r, c)] = s
    return W, vis
def adj(N, r, c): return [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + dr < N and 0 <= c + dc < N]
def count(N, black, clues, cap=2):
    W, vis = build(N, black); res = [0]; nadj = {k: [a for a in adj(N, *k) if a not in black] for k in clues}
    def ok(L, F, lit):
        for k, n in clues.items():
            have = sum(1 for a in nadj[k] if a in L); avail = sum(1 for a in nadj[k] if a not in L and a not in F and a not in lit)
            if have > n or have + avail < n: return False
        return True
    def rec(L, F, lit):
        if res[0] >= cap: return
        if not ok(L, F, lit): return
        un = [w for w in W if w not in lit]
        if not un: res[0] += 1; return
        best = None
        for u in un:
            cand = [x for x in [u] + list(vis[u]) if x not in lit and x not in F]
            if best is None or len(cand) < len(best[1]): best = (u, cand)
            if len(cand) <= 1: break
        u, cand = best
        F2 = set(F)
        for x in cand:
            rec(L | {x}, F2, lit | {x} | vis[x]); F2 = F2 | {x}
    rec(frozenset(), frozenset(), frozenset()); return res[0]
def make(N, rnd, dens):
    while True:
        black = set()
        for r in range(N):
            for c in range(N):
                if rnd.random() < dens: black.add((r, c)); black.add((N - 1 - r, N - 1 - c))
        W, vis = build(N, black)
        if not W: continue
        L = set(); lit = set(); order = W[:]; rnd.shuffle(order)
        for w in order:
            if w not in lit: L.add(w); lit |= {w} | vis[w]
        clues = {b: sum(1 for a in adj(N, *b) if a in L) for b in black}
        if count(N, black, clues) != 1: continue
        ks = list(clues); rnd.shuffle(ks)
        for k in ks:
            t = dict(clues); del t[k]
            if count(N, black, t) == 1: clues = t
        if len(clues) < 3: continue
        return {"N": N, "black": sorted(map(list, black)), "clues": [[r, c, n] for (r, c), n in sorted(clues.items())], "lights": sorted(map(list, L))}
if __name__ == "__main__":
    rnd = random.Random(45); out = []
    for N, k, d in ((7, 10, .11), (8, 10, .1), (10, 10, .09)):
        for _ in range(k): out.append(make(N, rnd, d)); print(N, len(out), file=sys.stderr)
    json.dump(out, open("akari_round45.json", "w"))
