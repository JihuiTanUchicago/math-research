# Round 663: claw deletion lemma test.
# Supports with every coordinate value in <= 2 cells and at least one degree-3 cell.
# Check over F2: Q(Z) <= max_{y in N(z)} Q(Z - y) for every degree-3 cell z, and Q(Z) = nu_ind(Z).
import random, itertools, sys, time, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from r572_subrank import subrank_ge
from collections import Counter

def relabel(H):
    maps = [{v: i for i, v in enumerate(sorted({e[f] for e in H}))} for f in range(3)]
    return [tuple(maps[f][e[f]] for f in range(3)) for e in H], [len(m) for m in maps]

def Qge(H, r):
    if r <= 0: return True
    if len(H) < r: return False
    H2, d = relabel(H); return subrank_ge(d, H2, r)

def Q(H, lo=1):
    if not H: return 0
    H2, d = relabel(H); q = lo
    while q < len(H2) and subrank_ge(d, H2, q + 1): q += 1
    return q

def nbrs(H):
    N = {x: set() for x in H}
    for x in H:
        for y in H:
            if x != y and any(x[f] == y[f] for f in range(3)): N[x].add(y)
    return N

def nuind(H):
    S = set(H)
    for k in range(len(H), 0, -1):
        for I in itertools.combinations(H, k):
            vals = [set(e[f] for e in I) for f in range(3)]
            if any(len(vals[f]) < k for f in range(3)): continue
            if all(x in I or not all(x[f] in vals[f] for f in range(3)) for x in H): return k
    return 0

TIGHT = False
def gen(rng, n, m):
    for _ in range(10000):
        H = set()
        if TIGHT:
            while len(H) < m:
                a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        else:
            while len(H) < m:
                H.add(tuple(rng.randrange(n) for _ in range(3)))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        N = nbrs(H)
        if any(len(N[x]) == 3 for x in H): return H, N
    return None, None

if __name__ == '__main__':
    TIGHT = len(sys.argv) > 3 and sys.argv[3] == 'tight'
    rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2]); t0 = time.time()
    st = Counter(); bad = []
    while time.time() - t0 < T:
        n = rng.randint(4, 7); m = rng.randint(5, min(8, 2 * n))
        H, N = gen(rng, n, m)
        if H is None: continue
        vi = nuind(H); q = Q(H, vi)
        st['cases'] += 1; st['Q==nuind'] += (q == vi)
        for z in H:
            if len(N[z]) == 3:
                ok = any(Qge([x for x in H if x != y], q) for y in N[z])
                st['claws'] += 1
                print('claw', z, 'lemma_ok', ok, flush=True)
                if not ok:
                    st['lemma_fail'] += 1
                    if len(bad) < 5: bad.append((H, z, q))
        print('case', m, 'Q', q, 'nu_ind', vi, H if q != vi else '', flush=True)
    print('STATS', dict(st)); print('BAD', bad)
