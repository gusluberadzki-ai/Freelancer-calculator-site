"""Kakurasu puzzle generator with uniqueness check. Run: python3 kakurasu_gen.py -> kakurasu_round44.json
Shade squares so each row's shaded column numbers (1..N) add to the row clue and each column's shaded row numbers add to the column clue."""
import random, json, itertools
def subsets(N, s): return [c for k in range(N + 1) for c in itertools.combinations(range(1, N + 1), k) if sum(c) == s]
def count(N, rows, cols, cap=2):
    opts = [subsets(N, s) for s in rows]; colsum = [0] * (N + 1); sols = []
    def rec(r, pick):
        if len(sols) >= cap: return
        if r == N:
            if all(colsum[c] == cols[c - 1] for c in range(1, N + 1)): sols.append(list(pick))
            return
        rem = sum(range(r + 2, N + 1))
        for o in opts[r]:
            ok = True
            for c in o: colsum[c] += r + 1
            for c in range(1, N + 1):
                if colsum[c] > cols[c - 1] or colsum[c] + rem < cols[c - 1]: ok = False; break
            if ok: rec(r + 1, pick + [o])
            for c in o: colsum[c] -= r + 1
    rec(0, [])
    return len(sols), (sols[0] if sols else None)
def make(N, rnd):
    while True:
        g = [[rnd.random() < 0.45 for _ in range(N)] for _ in range(N)]
        rows = [sum(c + 1 for c in range(N) if g[r][c]) for r in range(N)]; cols = [sum(r + 1 for r in range(N) if g[r][c]) for c in range(N)]
        if 0 in rows or 0 in cols: continue
        n, s = count(N, rows, cols)
        if n == 1: return {"N": N, "rows": rows, "cols": cols, "sol": [list(x) for x in s]}
if __name__ == "__main__":
    rnd = random.Random(44); out = [make(N, rnd) for N in [5] * 10 + [6] * 10 + [7] * 10]
    json.dump(out, open("kakurasu_round44.json", "w")); print(len(out))
