"""Hitori puzzle generator with a uniqueness check. Run: python3 hitori_gen.py -> hitori_round41.json"""
import random, json, sys, time
def latin(N, rnd):
    base = [[(r + c) % N + 1 for c in range(N)] for r in range(N)]
    rows = list(range(N)); cols = list(range(N)); syms = list(range(1, N + 1)); rnd.shuffle(rows); rnd.shuffle(cols); rnd.shuffle(syms)
    return [[syms[base[rows[r]][cols[c]] - 1] for c in range(N)] for r in range(N)]
def connected(N, sh):
    cells = [(r, c) for r in range(N) for c in range(N) if not sh[r][c]]
    if not cells: return False
    seen = {cells[0]}; st = [cells[0]]
    while st:
        r, c = st.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = r + dr, c + dc
            if 0 <= a < N and 0 <= b < N and not sh[a][b] and (a, b) not in seen: seen.add((a, b)); st.append((a, b))
    return len(seen) == len(cells)
def solve(G, limit=2):
    N = len(G); sh = [[None] * N for _ in range(N)]; sols = []
    order = [(r, c) for r in range(N) for c in range(N)]
    dup = [[sum(G[r][k] == G[r][c] for k in range(N)) > 1 or sum(G[k][c] == G[r][c] for k in range(N)) > 1 for c in range(N)] for r in range(N)]
    def ok_unshade(r, c):
        v = G[r][c]
        for k in range(N):
            if k != c and sh[r][k] is False and G[r][k] == v: return False
            if k != r and sh[k][c] is False and G[k][c] == v: return False
        return True
    def ok_shade(r, c):
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = r + dr, c + dc
            if 0 <= a < N and 0 <= b < N and sh[a][b] is True: return False
        return True
    def partial_conn():
        # undecided cells count as unshaded; shaded cells must not split the board
        t = [[sh[r][c] is True for c in range(N)] for r in range(N)]; return connected(N, t)
    def rec(i):
        if len(sols) >= limit: return
        if i == len(order):
            if connected(N, sh): sols.append([[1 if sh[r][c] else 0 for c in range(N)] for r in range(N)])
            return
        r, c = order[i]
        if ok_unshade(r, c):
            sh[r][c] = False; rec(i + 1); sh[r][c] = None
        if dup[r][c] and ok_shade(r, c):
            sh[r][c] = True
            if partial_conn(): rec(i + 1)
            sh[r][c] = None
    rec(0); return sols
def make(N, rnd, tries=4000):
    for _ in range(tries):
        L = latin(N, rnd); sh = [[False] * N for _ in range(N)]; cells = [(r, c) for r in range(N) for c in range(N)]; rnd.shuffle(cells); target = int(N * N * rnd.uniform(0.26, 0.32)); k = 0
        for r, c in cells:
            if k >= target: break
            if any(0 <= r + a < N and 0 <= c + b < N and sh[r + a][c + b] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): continue
            sh[r][c] = True
            if connected(N, sh): k += 1
            else: sh[r][c] = False
        G = [row[:] for row in L]
        for r in range(N):
            for c in range(N):
                if sh[r][c]:
                    opts = [G[r][k] for k in range(N) if not sh[r][k]] + [G[k][c] for k in range(N) if not sh[k][c]]
                    G[r][c] = rnd.choice(opts)
        s = solve(G)
        if len(s) == 1 and s[0] == [[1 if x else 0 for x in row] for row in sh]: return {"N": N, "G": G, "S": s[0]}
    return None
if __name__ == "__main__":
    rnd = random.Random(41); out = []
    for N, n in ((6, 10), (7, 10), (8, 10)):
        t0 = time.time()
        for _ in range(n):
            p = make(N, rnd); assert p, N; out.append(p)
        print(N, n, f"{time.time() - t0:.1f}s", file=sys.stderr)
    json.dump(out, open("hitori_round41.json", "w"))
