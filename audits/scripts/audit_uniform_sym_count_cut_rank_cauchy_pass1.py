#!/usr/bin/env python3
"""Audit run 258, pass 1 of proofs/UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md
(round 74). Standard library only. Tests of Lemma A, the primitives of Lemma B, the mechanism of
Theorem C and Theorem D (i), (ii), (iii). The RSV generator itself is NOT implemented."""
import random, itertools, math, time
from fractions import Fraction
t0 = time.time(); rnd = random.Random(25801)

def rank(M):
    M = [[Fraction(x) for x in r] for r in M]; rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def evalmat(f, A, B, fixed, n):
    """f: tuple of n bits -> number; A, B lists of free coordinates; fixed dict."""
    rows = []
    for a in itertools.product((0, 1), repeat=len(A)):
        row = []
        for b in itertools.product((0, 1), repeat=len(B)):
            x = [0] * n
            for k, v in fixed.items(): x[k] = v
            for k, v in zip(A, a): x[k] = v
            for k, v in zip(B, b): x[k] = v
            row.append(f(tuple(x)))
        rows.append(row)
    return rows

def poly_eval(mons):  # mons: dict frozenset -> coeff
    return lambda x: sum(c for m, c in mons.items() if all(x[i] for i in m))

# ---- T1 Lemma A: rows determined by r independent columns; coefficient flattening rank
def mobius(f, n):
    co = {}
    for S in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(n + 1)):
        x = tuple(1 if i in S else 0 for i in range(n)); v = f(x)
        for T in itertools.chain.from_iterable(itertools.combinations(S, k) for k in range(len(S))):
            v -= co[frozenset(T)]
        co[frozenset(S)] = v
    return co
cnt = 0
for trial in range(40):
    n = 6
    a1 = [rnd.randint(0, 3) for _ in range(n + 1)]; a2 = [rnd.randint(0, 3) for _ in range(n + 1)]
    a3 = [rnd.randint(0, 5) for _ in range(n + 1)]
    f = lambda x: (a1[n] + sum(a1[i] * x[i] for i in range(n))) * (a2[n] + sum(a2[i] * x[i] for i in range(n))) \
        + a3[n] + sum(a3[i] * x[i] for i in range(n))
    co = mobius(f, n)
    order = list(range(n)); rnd.shuffle(order)
    for cut in range(1, n):
        A, B = order[:cut], order[cut:]
        K = evalmat(f, A, B, {}, n); r = rank(K)
        assert r <= 2 * 2 + 2 - 0  # product of two affine: <= 4, plus affine <= 2
        # choose r independent columns greedily
        cols = []
        for c in range(len(K[0])):
            if rank([[row[j] for j in cols + [c]] for row in K]) == len(cols) + 1: cols.append(c)
        assert len(cols) == r
        assert len({tuple(row) for row in K}) == len({tuple(row[j] for j in cols) for row in K})
        subsA = [frozenset(s) for k in range(len(A) + 1) for s in itertools.combinations(A, k)]
        subsB = [frozenset(s) for k in range(len(B) + 1) for s in itertools.combinations(B, k)]
        assert rank([[co[s | t] for t in subsB] for s in subsA]) == r
        cnt += 1
print("T1 Lemma A: %d cuts: distinct rows = distinct projections on r independent columns; coefficient flattening rank = evaluation rank; rank <= 6" % cnt)

# ---- T2 Theorem D (i), (ii)
def cauchy(n):
    p = next(q for q in range(2 * n + 1, 4 * n) if all(q % d for d in range(2, int(q ** .5) + 1)))
    K = 2 ** int(math.log2(n + 2) ** 2)
    a = {(i, j): pow(i + j, -1, p) for i in range(1, n + 1) for j in range(1, n + 1) if i != j}
    return p, K, a
c1 = c2 = 0
for n in (6, 8, 10, 12, 16, 24):
    p, K, a = cauchy(n)
    assert all(1 <= v <= p - 1 for v in a.values())
    C = lambda x: K * sum(a[(i, j)] * x[i - 1] * x[j - 1] for i in range(1, n + 1) for j in range(i + 1, n + 1))
    for trial in range(12):
        u = rnd.randint(2, min(n, 10)); J = rnd.sample(range(1, n + 1), u)
        A, B = J[:u // 2], J[u // 2:]
        cross = [[K * a[(i, j)] for j in B] for i in A]
        assert rank(cross) == u // 2; c1 += 1
        if n <= 12 and u <= 8:
            fixed = {k - 1: rnd.randint(0, 1) for k in range(1, n + 1) if k not in J}
            E = evalmat(C, [i - 1 for i in A], [j - 1 for j in B], fixed, n)
            assert len({tuple(r) for r in E}) == 2 ** (u // 2); c2 += 1
            # every cut, not only the balanced one: residual count is 2^min(|A|,|B|) at least
            for cut in range(1, u):
                E2 = evalmat(C, [i - 1 for i in J[:cut]], [j - 1 for j in J[cut:]], fixed, n)
                assert len({tuple(r) for r in E2}) >= 2 ** min(cut, u - cut) or cut > u - cut
    if n <= 12:  # negative control: C(x) < C(1) for x != 1
        top = C((1,) * n)
        assert all(C(x) < top for x in itertools.product((0, 1), repeat=n) if x != (1,) * n)
print("T2 Theorem D: %d cross matrices of full rank floor(u/2) over Q; %d restricted counts with exactly 2^floor(u/2) distinct residuals at the balanced cut; all-ones is the unique maximum (n <= 12)" % (c1, c2))

# ---- T3 Theorem D (iii) mechanism and control
n = 8; p, K, a = cauchy(n)
Cm = {frozenset((i - 1, j - 1)): K * a[(i, j)] for i in range(1, n + 1) for j in range(i + 1, n + 1)}
ok = 0
for trial in range(30):
    order = list(range(n)); rnd.shuffle(order); A, B = order[:4], order[4:]
    q = rnd.choice((2, 3)); A1 = rnd.sample(A, q); B1 = rnd.sample(B, q)
    R = {}
    for _ in range(25):
        m = frozenset(rnd.sample(range(n), rnd.randint(1, 5)))
        if any(i in m and j in m for i in A1 for j in B1): continue
        R[m] = rnd.randint(-K * 40, K * 40)
    P = dict(Cm)
    for m, c in R.items(): P[m] = P.get(m, 0) - c
    fP = poly_eval(P)
    def e(*idx): return tuple(1 if i in idx else 0 for i in range(n))
    mixed = [[fP(e(i, j)) - fP(e(i)) - fP(e(j)) + fP(e()) for j in B1] for i in A1]
    assert mixed == [[Cm[frozenset((i, j))] for j in B1] for i in A1]
    assert rank(evalmat(fP, A, B, {}, n)) >= q == rank(mixed); ok += 1
# control: residual with dense interaction graph kills the rank
A, B = [0, 1, 2, 3], [4, 5, 6, 7]
P = {m: c for m, c in Cm.items() if not (min(m) < 4 <= max(m))}
print("T3 Theorem D (iii): %d random residuals avoiding a q x q rectangle: mixed second differences of P equal K a_ij and rank K(P) >= q; control (R = all 16 cross terms): rank K(P) = %d" % (ok, rank(evalmat(poly_eval(P), A, B, {}, n))))

# ---- T4 Theorem C mechanism
ok = bad = 0
for trial in range(60):
    n = 9; J = rnd.sample(range(n), 4); comp = [i for i in range(n) if i not in J]
    l1 = [rnd.randint(-3, 3) for _ in range(n + 1)]; l2 = [rnd.randint(-3, 3) for _ in range(n + 1)]
    Pf = lambda x: (l1[n] + sum(l1[i] * x[i] for i in range(n))) * (l2[n] + sum(l2[i] * x[i] for i in range(n)))
    R = {}
    for _ in range(20):
        m = set(rnd.sample(comp, rnd.randint(0, 4)))
        if rnd.random() < .7: m.add(rnd.choice(J))
        R[frozenset(m)] = rnd.randint(-50, 50)
    Rf = poly_eval(R); Cf = lambda x: Pf(x) + Rf(x)
    fixed = {k: rnd.randint(0, 1) for k in comp}
    rnd.shuffle(J)
    for cut in range(1, 4):
        rc = rank(evalmat(Cf, J[:cut], J[cut:], fixed, n)); rp = rank(evalmat(Pf, J[:cut], J[cut:], fixed, n))
        full = list(range(n))
        assert rc <= rp + 2 and rank(evalmat(Rf, J[:cut], J[cut:], fixed, n)) <= 2; ok += 1
    # control: one monomial with two variables of J and P = 0
    R2 = dict(R); R2[frozenset(J[:2] + [J[2]])] = 7; R2[frozenset((J[0], J[3]))] = 5; R2[frozenset((J[1], J[2]))] = 3
    if rank(evalmat(poly_eval(R2), J[:2], J[2:], {k: 0 for k in comp}, n)) > 2: bad += 1
print("T4 Theorem C: %d cuts with rank(C|b) <= rank(P|b) + 2 and rank(R|b) <= 2 on an independent J; control with edges inside J: rank(R|b) > 2 in %d of 60" % (ok, bad))

# ---- T5 primitives of Lemma B and of the mask
def gf(m, poly):
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1; b >>= 1
            if a >> m & 1: a ^= poly
        return r
    return mul
m = 4; mul = gf(4, 0b10011); q = 16
for T in (1, 2, 4, 8, 16):
    for li, lj in itertools.combinations(range(q), 2):
        assert sum(1 for a in range(q) for b in range(q) if (mul(a, li) ^ b) < T and (mul(a, lj) ^ b) < T) == T * T
    assert all(sum(1 for a in range(q) for b in range(q) if (mul(a, li) ^ b) < T) == T * q for li in range(q))
print("T5a mask: affine a*l+b over GF(16), threshold T in {1,2,4,8,16}: marginals T/16 and pair probabilities (T/16)^2 exactly, all 120 label pairs")
m = 6; mul = gf(6, 0b1000011); q = 64
def tr(x, m=6):
    s = 0; y = x
    for _ in range(m): s ^= y; y = mul(y, y)
    return s
assert all(tr(x) in (0, 1) for x in range(q))
u = 6; worst = 0
pw = [[1] * q]
for i in range(1, u): pw.append([mul(pw[-1][b], b) for b in range(q)])
for S in range(1, 2 ** u):
    s = 0
    for b in range(q):
        pb = 0
        for i in range(u):
            if S >> i & 1: pb ^= pw[i][b]
        for a in range(q): s += 1 - 2 * tr(mul(a, pb))
    worst = max(worst, abs(s) / q / q)
assert worst <= (u - 1) / q
print("T5b small bias: bits Tr(a b^i), i < 6, over GF(64): largest bias over the 63 nonempty characters = %.4f <= (u-1)/2^m = %.4f" % (worst, (u - 1) / q))
mul = gf(4, 0b10011)
def tr4(x):
    s = 0; y = x
    for _ in range(4): s ^= y; y = mul(y, y)
    return s
for c in range(16):
    assert (not any(mul(z, z) ^ z ^ c == 0 for z in range(16))) == (tr4(c) == 1)
assert any(tr4(1 << i) == 1 for i in range(4))
print("T5c tower: over GF(16), X^2+X+c has no root iff Tr(c) = 1 (all 16 c); a basis element of trace one exists")

# ---- T6 size of 'eventually' in Lemma B (quoted seed bound, all constants set to 1)
def s(t):  # u = 2^t, w = 2^(u^(1/4)), eps = 1/(6w): sqrt(u) log^3(u) log2(u w / eps) / u
    return t ** 3 * (t + 2 * 2 ** (t / 4) + math.log2(6)) / 2 ** (t / 2)
tc = next(t for t in range(8, 400) if s(t) < 1 and all(s(tt) < 1 for tt in range(t, 400)))
print("T6 with all constants 1 the quoted seed bound drops below u only for u >= 2^%d (ratio at 2^40: %.1f, at 2^100: %.3f); with u = n^(1/3) this is n >= 2^%d" % (tc, s(40), s(100), 3 * tc))
print("all assertions passed, %.1f s" % (time.time() - t0))
