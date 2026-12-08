"""Round 1572: planted versions (R615) exact checks.
(1) PRIVATE-PAIR monotonicity: a private configuration (pairs {u_i,v_i}, witnesses g_i) stays
    private after removing the triples meeting a deleted coordinate set E, and then
    E_h 2^(-rank M_h[S1,S1]/2) <= (3/4)^(s1) with S1 = S - E (exact over h).
(2) Planted CYCLE-FLAT: with a planted vertex set K (edges inside K forced present, cross edges
    inside K removed from the free set S), the submatrix of F on rows (a,c), columns (b,d)
    with a, b, c, d not in K is identical to the null matrix built from the same randomness.
"""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1561_private import slices

def V(P, N, Sl):
    Ba = slices(P, N)
    Smask = sum(1 << i for i in Sl)
    tot = 0.0
    for r in range(len(Sl) + 1):
        for hs in itertools.combinations(Sl, r):
            rows = []
            for u in Sl:
                x = 0
                for g in hs:
                    x ^= Ba[g][u]
                rows.append(x & Smask)
            tot += 2.0 ** (-rank_big(rows) / 2)
    return tot / 2 ** len(Sl)

rng = random.Random(1572)
bad1 = 0; n1 = 0
for _ in range(40):
    s = rng.randint(2, 3); extra = rng.randint(0, 2)
    N = 3 * s + extra
    # private configuration: g_i = 3i, u_i = 3i+1, v_i = 3i+2; dense part on U allowed
    U = [3 * i + 1 for i in range(s)] + [3 * i + 2 for i in range(s)]
    P = set()
    for a, b, c in itertools.combinations(U + list(range(3 * s, N)), 3):
        if rng.random() < 0.4:
            P.add((1 << a) | (1 << b) | (1 << c))
    for i in range(s):
        P.add((1 << (3 * i)) | (1 << (3 * i + 1)) | (1 << (3 * i + 2)))
    P = sorted(P)
    E = set(rng.sample(range(N), rng.randint(0, 2)))
    S1 = [v for v in range(N) if v not in E]
    keep = [i for i in range(s) if not ({3 * i, 3 * i + 1, 3 * i + 2} & E)]
    # privacy check of kept configuration inside S1
    U1 = [x for i in keep for x in (3 * i + 1, 3 * i + 2)]
    Pset = set(P)
    priv = True
    for i in keep:
        g = 3 * i
        for x, y in itertools.combinations(U1, 2):
            if {x, y} != {3 * i + 1, 3 * i + 2} and ((1 << g) | (1 << x) | (1 << y)) in Pset:
                priv = False
    n1 += 1
    v = V(P, N, S1)
    if not priv or v > 0.75 ** len(keep) + 1e-12:
        bad1 += 1; print('FAIL1', priv, v, len(keep))
print('(1) planted PRIVATE-PAIR: %d instances, failures %d' % (n1, bad1))

def build(m, p, q, seed, K):
    r = random.Random(seed)
    GL = {(a, b): r.random() < p for a in range(m) for b in range(m, 2 * m)}
    GR = {(c, d): r.random() < p for c in range(m) for d in range(m, 2 * m)}
    S = {(x, y): r.random() < q for x in range(2 * m) for y in range(2 * m)}
    U = {e: S[e] and r.random() < 0.5 for e in S}
    V = {e: S[e] and r.random() < 0.5 for e in S}
    if K is not None:
        KL, KR = K
        for a in range(m):
            for b in range(m, 2 * m):
                if a in KL and b in KL: GL[(a, b)] = True
        for c in range(m):
            for d in range(m, 2 * m):
                if c in KR and d in KR: GR[(c, d)] = True
        for x in range(2 * m):
            for y in range(2 * m):
                if x in KL and y in KR:
                    S[(x, y)] = False; U[(x, y)] = False; V[(x, y)] = False
    F = {}
    for a in range(m):
        for c in range(m):
            for b in range(m, 2 * m):
                for d in range(m, 2 * m):
                    F[(a, c, b, d)] = bool(S[(a, c)] and S[(b, d)] and GL[(a, b)] and GR[(c, d)] and ((U[(a, d)] and V[(b, c)]) != (V[(a, d)] and U[(b, c)])))
    return F

bad2 = 0; n2 = 0
for _ in range(20):
    m = rng.randint(3, 5)
    KL = set(rng.sample(range(2 * m), rng.randint(1, 3)))   # planted vertices on the L side (A u B)
    KR = set(rng.sample(range(2 * m), rng.randint(1, 3)))   # on the R side (C u D)
    seed = rng.randrange(10 ** 9)
    F0 = build(m, 0.6, 0.7, seed, None)
    F1 = build(m, 0.6, 0.7, seed, (KL, KR))
    for (a, c, b, d), val in F1.items():
        if a in KL or b in KL or c in KR or d in KR:
            continue
        n2 += 1
        if val != F0[(a, c, b, d)]:
            bad2 += 1
print('(2) planted CYCLE-FLAT: %d surviving entries compared, failures %d' % (n2, bad2))
