#!/usr/bin/env python3
"""Audit run 321, pass 2 of checklist rows 26c-21j, 26c-21k
(proofs/SLICE_STRENGTH_FQ_CLAUDE.md, rounds 593 to 610). Standard library only.
Run: python3 audits/scripts/audit_r596_r610_pass2.py
Tests (all written from the statements, not from the author's scripts):
 T1 Glynn's formula on the transpose (round 596), exact over Q.
 T2 R119: the expansion of Det((A_1 x ... x A_k x C) T) (round 600), exact over
    Z: direct evaluation = expansion, Det(<q>) = 1, Det = 0 whenever m(T) < q.
 T3 F048 (round 606): P(<q>) = 1 for every split, P = 0 on restrictions of T
    when no admissible configuration exists; the fully permuted sum is 0.
 T4 R121 (b): nu((H + M_m)^{x2}) = m^2 + 2 m nu(H) + nu(H x H), exact matching.
 T5 G2 of run 167: nu(H^{xn}) <= 2^{n h} and the type-class bound
    |M| >= min_f |T_f| / k for maximal matchings inside a type class.
 T6 Round 598/599 over F_3: Q(T_H) = 1 for every intersecting support H in
    [2]^3 (exhaustive through the reformulation of round 599).
 T7 Round 601/608: the 8-edge example has nu = 3 and min_f m_f = 4.
"""
import itertools, random, math
from fractions import Fraction
random.seed(321)

def perms(n):
    return list(itertools.permutations(range(n)))
def sgn(p):
    s = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]: s = -s
    return s
def det(M):
    n = len(M)
    return sum(sgn(p) * math.prod(M[p[i]][i] for i in range(n)) for p in perms(n))

# ---------- T1
def perm3(M):
    return sum(math.prod(M[p[i]][i] for i in range(3)) for p in perms(3))
ok = True
for _ in range(500):
    M = [[random.randint(-5, 5) for _ in range(3)] for _ in range(3)]
    g = Fraction(0)
    for d in itertools.product([1, -1], repeat=3):
        if d[0] != 1: continue
        g += d[0] * d[1] * d[2] * math.prod(sum(d[j] * M[j][k] for j in range(3)) for k in range(3))
    ok &= (g / 4 == perm3(M))
print("T1 Glynn on the transpose, 500 integer matrices:", "OK" if ok else "FAIL")

# ---------- T2
def restrict(T, maps, q):
    """T: dict index tuple -> coefficient; maps: list of q x n_f matrices."""
    Y = {}
    for J in itertools.product(range(q), repeat=len(maps)):
        v = 0
        for idx, c in T.items():
            v += c * math.prod(maps[f][J[f]][idx[f]] for f in range(len(maps)))
        if v: Y[J] = v
    return Y
def Det_direct(Y, k, q):
    P = perms(q); tot = 0
    for sig in itertools.product(P, repeat=k):
        s = math.prod(sgn(p) for p in sig)
        tot += s * math.prod(Y.get(tuple(sig[f][i] for f in range(k)) + (i,), 0) for i in range(q))
    return tot
def Det_expansion(T, maps, k, q):
    supp = list(T.items()); tot = 0
    for ch in itertools.product(supp, repeat=q):
        t = 1
        for f in range(k):
            t *= det([[maps[f][r][ch[i][0][f]] for i in range(q)] for r in range(q)])
            if t == 0: break
        if t == 0: continue
        t *= math.prod(maps[k][i][ch[i][0][k]] * ch[i][1] for i in range(q))
        tot += t
    return tot
def m_free(supp, k):
    """largest number of support elements pairwise distinct in coordinates 0..k-1"""
    supp = list(supp); best = 0
    def rec(i, used, size):
        nonlocal best
        best = max(best, size)
        if size + len(supp) - i <= best: return
        for j in range(i, len(supp)):
            e = supp[j]
            if all(e[f] not in used[f] for f in range(k)):
                for f in range(k): used[f].add(e[f])
                rec(j + 1, used, size + 1)
                for f in range(k): used[f].discard(e[f])
    rec(0, [set() for _ in range(k)], 0)
    return best
cnt = {"cases": 0, "m<q": 0, "bad": 0}
for k, q, dims, nsupp, trials in [(2, 2, (3, 3, 3), 5, 60), (2, 3, (3, 3, 3), 5, 40), (3, 2, (2, 3, 2, 3), 6, 40), (3, 3, (3, 3, 3, 3), 4, 12)]:
    for _ in range(trials):
        allidx = list(itertools.product(*[range(d) for d in dims]))
        T = {idx: random.choice([1, 1, 2, -1]) for idx in random.sample(allidx, nsupp)}
        maps = [[[random.randint(-2, 2) for _ in range(dims[f])] for _ in range(q)] for f in range(k + 1)]
        Y = restrict(T, maps, q)
        a = Det_direct(Y, k, q); b = Det_expansion(T, maps, k, q)
        cnt["cases"] += 1
        if a != b: cnt["bad"] += 1
        if m_free(T.keys(), k) < q:
            cnt["m<q"] += 1
            if a != 0: cnt["bad"] += 1
unit_ok = all(Det_direct({(i,) * (k + 1): 1 for i in range(q)}, k, q) == 1 for k in (2, 3) for q in (1, 2, 3))
print("T2 R119: Det(<q>) = 1:", "OK" if unit_ok else "FAIL", "; direct = expansion on", cnt["cases"],
      "restrictions,", cnt["m<q"], "with m(T) < q (Det = 0 there); failures:", cnt["bad"])

# ---------- T3
def P_split(Y, split):
    """split: list of classes (1,2,3) for i in range(q)."""
    q = len(split)
    I = {c: [i for i in range(q) if split[i] == c] for c in (1, 2, 3)}
    dom = {c: [i for i in range(q) if split[i] != c] for c in (1, 2, 3)}
    tot = 0
    for p1 in itertools.permutations(dom[1]):
        s1 = dict(zip(dom[1], p1)); g1 = sgn([dom[1].index(x) for x in p1])
        for p2 in itertools.permutations(dom[2]):
            s2 = dict(zip(dom[2], p2)); g2 = sgn([dom[2].index(x) for x in p2])
            for p3 in itertools.permutations(dom[3]):
                s3 = dict(zip(dom[3], p3)); g3 = sgn([dom[3].index(x) for x in p3])
                t = g1 * g2 * g3
                for i in range(q):
                    J = (i if split[i] == 1 else s1[i], i if split[i] == 2 else s2[i], i if split[i] == 3 else s3[i])
                    t *= Y.get(J, 0)
                    if t == 0: break
                tot += t
    return tot
def config_exists(supp, split):
    """q support elements, element i labelled by class split[i], coordinate f pairwise
    distinct among the elements of classes != f."""
    q = len(split)
    for ch in itertools.product(supp, repeat=q):
        good = True
        for f in (1, 2, 3):
            vals = [ch[i][f - 1] for i in range(q) if split[i] != f]
            if len(set(vals)) != len(vals): good = False; break
        if good: return True
    return False
bad = 0; nvan = 0; ncase = 0
for q in (2, 3):
    for split in itertools.product((1, 2, 3), repeat=q):
        if P_split({(i, i, i): 1 for i in range(q)}, list(split)) != 1: bad += 1
    for _ in range(40):
        allidx = list(itertools.product(range(3), repeat=3))
        T = {idx: random.choice([1, 2, -1]) for idx in random.sample(allidx, random.choice([2, 3, 4]))}
        maps = [[[random.randint(-2, 2) for _ in range(3)] for _ in range(q)] for f in range(3)]
        Y = restrict(T, maps, q)
        for split in itertools.product((1, 2, 3), repeat=q):
            ncase += 1
            if not config_exists(list(T.keys()), list(split)):
                nvan += 1
                if P_split(Y, list(split)) != 0: bad += 1
full = 0
for q in (2, 3):
    for _ in range(20):
        Y = {J: random.randint(-3, 3) for J in itertools.product(range(q), repeat=3)}
        P = perms(q)
        full += abs(sum(sgn(a) * sgn(b) * sgn(c) * math.prod(Y[(a[i], b[i], c[i])] for i in range(q)) for a in P for b in P for c in P))
print("T3 F048: P(<q>) = 1 for all splits (q = 2, 3); (tensor, split) pairs:", ncase, "; without configuration:", nvan,
      "(P = 0 there); failures:", bad, "; fully permuted sum on 40 random Y: total |value| =", full)

# ---------- T4, T5 helpers: matchings of k-partite hypergraphs (edges = tuples)
def nu(edges, k=3):
    return m_free(edges, k)
def kron(E1, E2):
    return [tuple((a[f], b[f]) for f in range(len(a))) for a in E1 for b in E2]
def dsum(E1, E2):
    return [tuple(("L", v) for v in a) for a in E1] + [tuple(("R", v) for v in b) for b in E2]
cube = list(itertools.product(range(2), repeat=3))
bad = 0; n4 = 0
for _ in range(25):
    H = random.sample(cube, random.choice([2, 3, 4]))
    for m in (1, 2):
        Mm = [(i, i, i) for i in range(m)]
        G = dsum(H, Mm)
        lhs = nu(kron(G, G)); rhs = m * m + 2 * m * nu(H) + nu(kron(H, H))
        n4 += 1
        if lhs != rhs: bad += 1
print("T4 R121 (b): nu((H + M_m)^{x2}) = m^2 + 2 m nu(H) + nu(H x H) on", n4, "cases; failures:", bad)

# ---------- T5
def Hent(p):
    return -sum(x * math.log2(x) for x in p if x > 0)
def minH(E, P, k=3):
    out = []
    for f in range(k):
        d = {}
        for e, p in zip(E, P): d[e[f]] = d.get(e[f], 0) + p
        out.append(Hent(d.values()))
    return min(out)
def h_lower(E, k=3, iters=4000):
    """lower estimate of h = max_P min_f H(P_f) (random local search; any value
    returned is attained by an explicit P, so it is a true lower bound)."""
    best = 0.0
    for start in range(6):
        P = [random.random() + 0.05 for _ in E]; s = sum(P); P = [x / s for x in P]
        cur = minH(E, P, k); step = 0.2
        for it in range(iters):
            i, j = random.randrange(len(E)), random.randrange(len(E))
            if i == j: continue
            d = min(P[i], step * random.random())
            Q = P[:]; Q[i] -= d; Q[j] += d
            v = minH(E, Q, k)
            if v >= cur: P, cur = Q, v
            if it % 500 == 499: step *= 0.5
        best = max(best, cur)
    return best
bad = 0; n5 = 0; tightcount = 0
fams = [random.sample(cube, s) for s in (2, 3, 3, 4, 4, 5, 5, 6)] + [[(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]]
c3 = list(itertools.product(range(3), repeat=3))
fams += [random.sample(c3, 4) for _ in range(4)]
for H in fams:
    h = h_lower(H); n1 = nu(H); n2 = nu(kron(H, H))
    n5 += 1
    if n1 > 2 ** h * (1 + 1e-6) or n2 > 2 ** (2 * h) * (1 + 1e-6): bad += 1   # would contradict the upper bound
    if abs(n2 - 2 ** (2 * h)) < 1e-3: tightcount += 1
P4 = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
print("T5a G2 upper bound nu(H^{xn}) <= 2^{nh} for n = 1, 2 on", n5, "hypergraphs; violations:", bad,
      "; equality at n = 2 in", tightcount, "; parity configuration: nu(HxH) =", nu(kron(P4, P4)), ", h >=", round(h_lower(P4), 4))
# type class bound: H, type with counts c_e (n = sum c_e); random greedy maximal matchings inside T
def type_class(E, counts):
    seq = [i for i, c in enumerate(counts) for _ in range(c)]
    return sorted(set(itertools.permutations(seq)))
bad = 0; n5b = 0; minratio = 99.0
for H, counts in [(P4, (1, 1, 1, 1)), (P4, (2, 1, 1, 0)), (P4, (2, 2, 0, 0)), (cube[:5], (1, 1, 1, 1, 1)), (cube[:5], (2, 1, 0, 1, 1)),
                  ([(0, 0, 0), (1, 1, 0), (2, 0, 1), (0, 2, 2)], (2, 1, 1, 1)), ([(0, 0, 0), (1, 1, 1), (0, 1, 2), (2, 0, 1)], (2, 2, 1, 1))]:
    Tc = type_class(H, counts)
    proj = [[tuple(H[i][f] for i in s) for s in Tc] for f in range(3)]
    Tf = [len(set(proj[f])) for f in range(3)]
    # equal fibres
    for f in range(3):
        fib = {}
        for x in proj[f]: fib[x] = fib.get(x, 0) + 1
        if len(set(fib.values())) != 1: bad += 1
    for rep in range(30):
        order = list(range(len(Tc))); random.shuffle(order)
        used = [set(), set(), set()]; M = 0
        for t in order:
            if all(proj[f][t] not in used[f] for f in range(3)):
                for f in range(3): used[f].add(proj[f][t])
                M += 1
        n5b += 1
        minratio = min(minratio, M * 3 / min(Tf))
        if M * 3 < min(Tf): bad += 1
print("T5b G2 type classes: fibres of equal size and |M| >= min_f |T_f| / k on", n5b, "random maximal matchings; failures:", bad,
      "; smallest k |M| / min_f |T_f| =", round(minratio, 3))

# ---------- T6: F_3, all 16 maximal intersecting supports of [2]^3 (every intersecting support lies in one)
def rank_mod3(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % 3), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = rows[rk][c] % 3  # 1 or 2, self-inverse
        rows[rk] = [(x * inv) % 3 for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % 3:
                m = rows[i][c]
                rows[i] = [(x - m * y) % 3 for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
vecs = [(0, 0), (1, 0), (0, 1), (1, 1), (1, 2)]   # F_3^2 up to sign (sign does not change the span)
def ten(a, b, c):
    return [a[i] * b[j] * c[l] % 3 for i in range(2) for j in range(2) for l in range(2)]
e1 = ten((1, 0), (1, 0), (1, 0)); e2 = ten((0, 1), (0, 1), (0, 1))
maxfams = []
for ch in itertools.product((0, 1), repeat=4):
    fam = []
    for t, x in enumerate([(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1)]):
        fam.append(x if ch[t] == 0 else tuple(1 - y for y in x))
    assert all(any(a[f] == b[f] for f in range(3)) for a in fam for b in fam)
    maxfams.append(fam)
found = 0; tested = 0
cache = {}
for u in itertools.product(vecs, repeat=6):
    for fam in maxfams:
        rows = [ten(u[e[0]], u[2 + e[1]], u[4 + e[2]]) for e in fam]
        r0 = rank_mod3(rows)
        tested += 1
        if r0 >= 2 and rank_mod3(rows + [e1]) == r0 and rank_mod3(rows + [e2]) == r0: found += 1
print("T6 F_3: (vectors u, maximal intersecting support) pairs tested:", tested, "; with e_1^{x3} and e_2^{x3} both in the span:", found,
      "(0 means Q_{F_3}(T_H) = 1 for all intersecting H in [2]^3)")

# ---------- T7
edges = [(0, 2), (1, 2), (1, 3), (0, 4), (1, 5), (2, 5), (3, 4), (3, 5)]
part = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 2}
supp = []
for n_, (u, v) in enumerate(edges):
    idx = [None, None, None]
    idx[part[u]] = u; idx[part[v]] = v
    idx[idx.index(None)] = "p%d" % n_
    supp.append(tuple(idx))
def graph_nu(E):
    best = 0
    for r in range(len(E), 0, -1):
        for S in itertools.combinations(E, r):
            vs = [x for e in S for x in e]
            if len(set(vs)) == len(vs): return r
    return 0
mf = []
for free in range(3):
    others = [f for f in range(3) if f != free]
    mf.append(m_free([tuple(s[f] for f in others) for s in supp], 2))
print("T7 8-edge example: nu(G) =", graph_nu(edges), "; m_f for free factor X, Y, Z:", mf, "; min =", min(mf))

# ---------- controls (the tests above can fail)
ctrl = 0
for u in itertools.product(vecs, repeat=6):
    rows = [ten(u[e[0]], u[2 + e[1]], u[4 + e[2]]) for e in [(0, 0, 0), (1, 1, 1)]]
    r0 = rank_mod3(rows)
    if rank_mod3(rows + [e1]) == r0 and rank_mod3(rows + [e2]) == r0: ctrl += 1
T = {(0, 0, 0): 1, (1, 1, 1): 1}
Y = restrict(T, [[[1, 0], [0, 1]]] * 3, 2)
print("controls: T6 routine on the support {000, 111} (nu = 2) finds", ctrl, "solutions (> 0 expected);",
      "T2 Det on <2> itself (m = 2 = q):", Det_direct(Y, 2, 2), "(1 expected)")
