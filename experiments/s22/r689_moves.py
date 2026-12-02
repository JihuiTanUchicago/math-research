# Round 689: zero-column moves. Start from a full F2 restriction (B, C) with genuine cancellation groups;
# a move zeroes the B-column of a cell's b-value or the C-column of its c-value, for a cell in a cancellation
# group; accept if still full (all a-group matrices diagonal, D invertible). BFS to a clean restriction.
import sys, random, time, itertools
from collections import Counter, deque
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r675_gadget import Q_format
from r676_model import Q_format_model
def rank2(M):
    M = [row[:] for row in M]; n = len(M); m = len(M[0]); r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c]: M[i] = [(a + b) % 2 for a, b in zip(M[i], M[r])]
        r += 1
    return r
def analyse(H, B, C, d):
    groups = [[x for x in H if x[0] == p] for p in range(d)]; D = []; canc = []
    for p, g in enumerate(groups):
        M = np.zeros((d, d), dtype=int)
        terms = []
        for x in g:
            t = np.outer(B[:, x[1]], C[:, x[2]]) % 2; terms.append(t); M = (M + t) % 2
        if (M - np.diag(np.diag(M))).any(): return None, None
        D.append(list(np.diag(M)))
        if len(g) == 2 and all(t.any() for t in terms) and rank2(M.tolist()) == 1: canc.append(p)
    if rank2(D) < d: return None, None
    return D, canc
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
        if not tight_lp(H): continue
        out = Q_format_model(H)
        if out is None: continue
        Hp, Bm, Cm = out; d = len(Bm); B0, C0 = np.array(Bm), np.array(Cm)
        D, canc = analyse(Hp, B0, C0, d)
        if not canc: st['clean at start'] += 1; continue
        seen = set(); Q = deque([(B0, C0, 0)]); found = None
        while Q and found is None:
            B, C, depth = Q.popleft()
            D, canc = analyse(Hp, B, C, d)
            if D is None: continue
            if not canc: found = depth; break
            if depth >= 4: continue
            for p in canc:
                for x in [y for y in Hp if y[0] == p]:
                    for which in ('B', 'C'):
                        B2, C2 = B.copy(), C.copy()
                        if which == 'B': B2[:, x[1]] = 0
                        else: C2[:, x[2]] = 0
                        key = (B2.tobytes(), C2.tobytes())
                        if key in seen: continue
                        seen.add(key); Q.append((B2, C2, depth + 1))
        st[('cancellation at start', 'reached clean by zero-column moves', found is not None)] += 1
        if found is not None: st[('depth', found)] += 1
    print('STATS', dict(st))
