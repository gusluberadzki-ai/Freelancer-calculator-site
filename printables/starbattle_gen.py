"""Star Battle (1 star) generator with a uniqueness check. Run: python3 starbattle_gen.py -> starbattle_round42.json"""
import random, json, sys, time, itertools
def perms(N):
    out = []
    def rec(p, used):
        if len(p) == N: out.append(tuple(p)); return
        for c in range(N):
            if c not in used and (not p or abs(c - p[-1]) > 1): p.append(c); used.add(c); rec(p, used); p.pop(); used.discard(c)
    rec([], set()); return out
def grow(N, sol, rnd):
    reg = [[-1] * N for _ in range(N)]; fr = []
    for r, c in enumerate(sol): reg[r][c] = r; fr.append((r, c))
    left = N * N - N
    while left:
        r, c = rnd.choice(fr); k = reg[r][c]
        nb = [(r + a, c + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + a < N and 0 <= c + b < N and reg[r + a][c + b] < 0]
        if not nb: fr.remove((r, c)); continue
        a, b = rnd.choice(nb); reg[a][b] = k; fr.append((a, b)); left -= 1
    return reg
def count(N, reg, P, limit=2):
    n = 0
    for p in P:
        if len({reg[r][c] for r, c in enumerate(p)}) == N:
            n += 1
            if n >= limit: break
    return n
def make(N, rnd, P, tries=200000):
    for _ in range(tries):
        sol = rnd.choice(P); reg = grow(N, sol, rnd)
        sizes = [sum(row.count(k) for row in reg) for k in range(N)]
        if min(sizes) < 2: continue
        if count(N, reg, P) == 1: return {"N": N, "R": reg, "S": list(sol)}
    return None
if __name__ == "__main__":
    rnd = random.Random(42); out = []
    for N, n in ((6, 10), (7, 10), (8, 10)):
        P = perms(N); t0 = time.time()
        for _ in range(n): p = make(N, rnd, P); assert p, N; out.append(p)
        print(N, len(P), f"{time.time() - t0:.1f}s", file=sys.stderr)
    json.dump(out, open("starbattle_round42.json", "w"))
