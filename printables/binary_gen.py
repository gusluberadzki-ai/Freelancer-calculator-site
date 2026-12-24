"""Generate binary (Takuzu) puzzles with unique solutions. python3 binary_gen.py N COUNT SEED KEEP OUT.json"""
import random, sys, json
def lines(n):
    L = [[r * n + c for c in range(n)] for r in range(n)] + [[r * n + c for r in range(n)] for c in range(n)]
    return L
def prop(g, n, L):
    h = n // 2; ch = True
    while ch:
        ch = False
        for ln in L:
            v = [g[i] for i in ln]
            if v.count(0) > h or v.count(1) > h: return False
            for k in range(n - 2):
                a, b, c = v[k], v[k + 1], v[k + 2]
                if a == b == c != -1: return False
                for x, y, z in ((k, k + 1, k + 2), (k + 1, k + 2, k), (k, k + 2, k + 1)):
                    if v[x] != -1 and v[x] == v[y] and v[z] == -1:
                        g[ln[z]] = 1 - v[x]; v[z] = 1 - v[x]; ch = True
            for d in (0, 1):
                if v.count(d) == h and -1 in v:
                    for k in range(n):
                        if v[k] == -1: g[ln[k]] = 1 - d; v[k] = 1 - d
                    ch = True
    for grp in (L[:n], L[n:]):
        full = [tuple(g[i] for i in ln) for ln in grp if all(g[i] != -1 for i in ln)]
        if len(full) != len(set(full)): return False
    return True
def count(g, n, L, lim=2):
    g = g[:]
    if not prop(g, n, L): return 0
    try: i = g.index(-1)
    except ValueError: return 1
    t = 0
    for d in (0, 1):
        h = g[:]; h[i] = d; t += count(h, n, L, lim - t)
        if t >= lim: return t
    return t
def solve_rand(n, L, rnd):
    def rec(g):
        if not prop(g, n, L): return None
        if -1 not in g: return g
        i = g.index(-1)
        for d in rnd.sample([0, 1], 2):
            h = g[:]; h[i] = d; r = rec(h)
            if r: return r
        return None
    return rec([-1] * n * n)
def make(n, rnd, keep):
    L = lines(n); sol = solve_rand(n, L, rnd); g = sol[:]
    order = list(range(n * n)); rnd.shuffle(order)
    for i in order:
        if sum(x != -1 for x in g) <= keep * n * n: break
        v = g[i]; g[i] = -1
        if count(g, n, L) != 1: g[i] = v
    return {"N": n, "P": "".join("." if x == -1 else str(x) for x in g), "S": "".join(map(str, sol))}
if __name__ == "__main__":
    n, cnt, seed, keep, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    rnd = random.Random(seed); res = [make(n, rnd, keep) for _ in range(cnt)]
    json.dump(res, open(out, "w"))
