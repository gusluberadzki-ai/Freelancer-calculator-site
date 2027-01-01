"""Suguru generator with uniqueness check. Run: python3 suguru_gen.py -> suguru_round47.json
Rules: each region of n cells holds 1..n; equal numbers never touch, not even diagonally."""
import random, json, sys
def nb8(N, r, c):
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if (dr or dc) and 0 <= r + dr < N and 0 <= c + dc < N: yield r + dr, c + dc
def partition(N, rnd):
    reg = [[-1] * N for _ in range(N)]; k = 0
    cells = [(r, c) for r in range(N) for c in range(N)]; rnd.shuffle(cells)
    for (r, c) in cells:
        if reg[r][c] >= 0: continue
        target = rnd.choice([2, 3, 4, 4, 5, 5]); grp = [(r, c)]; reg[r][c] = k
        while len(grp) < target:
            fr = [(a, b) for (x, y) in grp for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= a < N and 0 <= b < N and reg[a][b] < 0]
            if not fr: break
            a, b = rnd.choice(fr); reg[a][b] = k; grp.append((a, b))
        k += 1
    # merge singletons into a neighbour region if it stays <= 5
    sizes = {}
    for r in range(N):
        for c in range(N): sizes[reg[r][c]] = sizes.get(reg[r][c], 0) + 1
    for r in range(N):
        for c in range(N):
            if sizes[reg[r][c]] == 1:
                for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= a < N and 0 <= b < N and sizes[reg[a][b]] < 5:
                        sizes[reg[r][c]] -= 1; reg[r][c] = reg[a][b]; sizes[reg[a][b]] += 1; break
    ids = {}; 
    for r in range(N):
        for c in range(N): reg[r][c] = ids.setdefault(reg[r][c], len(ids))
    return reg
def solve(N, reg, given, cap=2, rnd=None, nodes=10**9):
    size = {}
    for r in range(N):
        for c in range(N): size[reg[r][c]] = size.get(reg[r][c], 0) + 1
    G = [row[:] for row in given]; used = {}
    for r in range(N):
        for c in range(N):
            if G[r][c]: used.setdefault(reg[r][c], set()).add(G[r][c])
    res = [0]; sol = [None]; cnt = [0]
    def cand(r, c):
        s = set(range(1, size[reg[r][c]] + 1)) - used.get(reg[r][c], set())
        for a, b in nb8(N, r, c): s.discard(G[a][b])
        return s
    def rec():
        cnt[0] += 1
        if res[0] >= cap or cnt[0] > nodes: return
        best = None; bc = None
        for r in range(N):
            for c in range(N):
                if not G[r][c]:
                    s = cand(r, c)
                    if not s: return
                    if best is None or len(s) < len(bc): best, bc = (r, c), s
                    if len(bc) == 1: break
            if bc is not None and len(bc) == 1: break
        if best is None: res[0] += 1; sol[0] = [row[:] for row in G]; return
        r, c = best; L = list(bc)
        if rnd: rnd.shuffle(L)
        for v in L:
            G[r][c] = v; used.setdefault(reg[r][c], set()).add(v); rec(); used[reg[r][c]].discard(v); G[r][c] = 0
            if res[0] >= cap: return
    rec()
    if cnt[0] > nodes: return (0 if res[0] == 0 else cap), sol[0]  # truncated: not proven
    return res[0], sol[0]
def make(N, rnd):
    while True:
        reg = partition(N, rnd)
        n, full = solve(N, reg, [[0] * N for _ in range(N)], 1, rnd, 3000)
        if n: break
    given = [row[:] for row in full]; cells = [(r, c) for r in range(N) for c in range(N)]; rnd.shuffle(cells)
    for (r, c) in cells:
        v = given[r][c]; given[r][c] = 0
        if solve(N, reg, given, 2, None, 200000)[0] != 1: given[r][c] = v
    return {"N": N, "regions": reg, "given": given, "solution": full}
if __name__ == "__main__":
    rnd = random.Random(47); out = []
    for N in [6] * 10 + [7] * 10 + [8] * 10:
        out.append(make(N, rnd)); print(N, len(out), sum(x > 0 for row in out[-1]["given"] for x in row), file=sys.stderr)
    json.dump(out, open("suguru_round47.json", "w"))
