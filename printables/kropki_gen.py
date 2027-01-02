"""Kropki generator with uniqueness check. Run: python3 kropki_gen.py -> kropki_round48.json
Latin square N x N (1..N once per row/column). White dot: the two numbers differ by 1. Black dot: one is double the other
(between 1 and 2 the dot is always black). No dot: neither. All dots are shown; a few givens make the answer unique."""
import random, json, sys
def latin(N, rnd):
    """random Latin square by randomized backtracking (not just a shuffled cyclic square)"""
    while True:
        G = [[0] * N for _ in range(N)]; n = [0]
        def rec(i):
            n[0] += 1
            if n[0] > 20000: return False
            if i == N * N: return True
            r, c = divmod(i, N); vs = list(range(1, N + 1)); rnd.shuffle(vs)
            for v in vs:
                if v not in G[r] and all(G[k][c] != v for k in range(r)):
                    G[r][c] = v
                    if rec(i + 1): return True
                    G[r][c] = 0
            return False
        if rec(0): return G
def rel(a, b):
    if a == 2 * b or b == 2 * a: return "B"
    if abs(a - b) == 1: return "W"
    return "."
def dots(S):
    N = len(S); H = [[rel(S[r][c], S[r][c + 1]) for c in range(N - 1)] for r in range(N)]; V = [[rel(S[r][c], S[r + 1][c]) for c in range(N)] for r in range(N - 1)]
    return H, V
def count(N, H, V, given, cap=2, nodes=200000):
    G = [row[:] for row in given]; res = [0]; cnt = [0]
    rowu = [set(x for x in G[r] if x) for r in range(N)]; colu = [set(G[r][c] for r in range(N) if G[r][c]) for c in range(N)]
    def ok(r, c, v):
        if c > 0 and G[r][c - 1] and rel(G[r][c - 1], v) != H[r][c - 1]: return False
        if c < N - 1 and G[r][c + 1] and rel(v, G[r][c + 1]) != H[r][c]: return False
        if r > 0 and G[r - 1][c] and rel(G[r - 1][c], v) != V[r - 1][c]: return False
        if r < N - 1 and G[r + 1][c] and rel(v, G[r + 1][c]) != V[r][c]: return False
        return True
    def rec():
        cnt[0] += 1
        if res[0] >= cap or cnt[0] > nodes: return
        best = None; bc = None
        for r in range(N):
            for c in range(N):
                if not G[r][c]:
                    s = [v for v in range(1, N + 1) if v not in rowu[r] and v not in colu[c] and ok(r, c, v)]
                    if not s: return
                    if bc is None or len(s) < len(bc): best, bc = (r, c), s
        if best is None: res[0] += 1; return
        r, c = best
        for v in bc:
            G[r][c] = v; rowu[r].add(v); colu[c].add(v); rec(); rowu[r].discard(v); colu[c].discard(v); G[r][c] = 0
            if res[0] >= cap: return
    rec()
    if cnt[0] > nodes: return cap
    return res[0]
def make(N, rnd):
    S = latin(N, rnd)
    # shuffle more: random permutation of rows/cols already; also transpose sometimes
    if rnd.random() < .5: S = [list(x) for x in zip(*S)]
    H, V = dots(S); given = [[0] * N for _ in range(N)]
    cells = [(r, c) for r in range(N) for c in range(N)]; rnd.shuffle(cells)
    while count(N, H, V, given) != 1:
        r, c = cells.pop(); given[r][c] = S[r][c]
    # remove redundant givens
    for r in range(N):
        for c in range(N):
            if given[r][c]:
                v = given[r][c]; given[r][c] = 0
                if count(N, H, V, given) != 1: given[r][c] = v
    return {"N": N, "H": H, "V": V, "given": given, "solution": S}
if __name__ == "__main__":
    rnd = random.Random(48); out = []
    for N in [6] * 16 + [7] * 14:
        out.append(make(N, rnd)); print(N, len(out), sum(1 for row in out[-1]["given"] for x in row if x), file=sys.stderr)
    json.dump(out, open("kropki_round48.json", "w"))
