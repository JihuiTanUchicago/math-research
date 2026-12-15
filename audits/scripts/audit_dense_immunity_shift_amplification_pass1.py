#!/usr/bin/env python3
"""Second AI audit, run 245: proofs/UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md
(ChatGPT round 77).  Standard library only.  Independent of the author's checks."""
import itertools, random, math
from fractions import Fraction
from math import comb
random.seed(245)

# ---------- T1 Lemma A and the product conversion ----------
def proj_dirs(t):
    out = []
    for a in itertools.product(range(3), repeat=t):
        nz = [c for c in a if c]
        if nz and nz[0] == 1:
            out.append(a)
    return out
for t in range(1, 7):
    D = proj_dirs(t)
    assert len(D) == (3**t - 1)//2
    c = ((3**(t-1) - 1)//2) % 2
    for v in itertools.product(range(3), repeat=t):
        s = sum(1 for a in D if sum(x*y for x, y in zip(a, v)) % 3 == 0)
        assert (s + c) % 2 == (1 if not any(v) else 0)
print("T1a Lemma A holds for every v in F_3^t, t = 1..6")
# product of t indicators of quadratic polynomials on Boolean inputs
def rand_quad(n):
    return ([random.randrange(3) for _ in range(n)],
            {(i, j): random.randrange(3) for i in range(n) for j in range(i+1, n)},
            random.randrange(3))
def ev(Q, x):
    l, q, c = Q
    return (c + sum(l[i]*x[i] for i in range(len(x))) + sum(v*x[i]*x[j] for (i, j), v in q.items())) % 3
n = 6
for t in (2, 3, 4):
    D = proj_dirs(t); c = ((3**(t-1) - 1)//2) % 2
    for _ in range(20):
        Qs = [rand_quad(n) for _ in range(t)]
        for x in itertools.product(range(2), repeat=n):
            vals = [ev(Q, x) for Q in Qs]
            lhs = 1 if not any(vals) else 0
            rhs = (sum(1 for a in D if sum(ai*vi for ai, vi in zip(a, vals)) % 3 == 0) + c) % 2
            assert lhs == rhs
print("T1b product of t = 2,3,4 quadratic residue indicators = F2 sum of (3^t-1)/2 indicators (+ const), 60 random systems")
# OR identity and size bound
for t in range(1, 6):
    for S in range(1, 6):
        assert 1 + (S+1)**t * ((3**t - 1)//2 + 1) <= 1 + (S+1)**t * (3**t + 1)
print("T1c OR cost 1 + (S+1)^t ((3^t-1)/2 + 1) <= 1 + (S+1)^t (3^t+1)")

# ---------- T2 density ----------
for m in range(1, 61):
    a = Fraction(sum(comb(m, j) for j in range(0, m+1, 3)), 2**m)
    assert abs(a - Fraction(1, 3)) <= Fraction(2, 3) / 2**m
    if m >= 4:
        assert a <= Fraction(3, 8)
        dens = (1 - a*a) * Fraction(7, 8)
        assert dens >= Fraction(385, 512) > Fraction(2, 3)
a2 = Fraction(sum(comb(2, j) for j in range(0, 3, 3)), 4); a3 = Fraction(sum(comb(3, j) for j in range(0, 4, 3)), 8)
print("T2 |a_m - 1/3| <= (2/3) 2^-m for m <= 60; density >= 385/512 for 4 <= m <= 60; "
      "(m = 2: %s, m = 3: %s, both also > 2/3)" % ((1-a2*a2)*Fraction(7, 8), (1-a3*a3)*Fraction(7, 8)))

# ---------- linear algebra mod p on integer vectors ----------
def rank_mod(rows, p, ncols):
    piv = {}
    r = 0
    for row in rows:
        row = list(row)
        for c in range(ncols):
            if row[c] % p == 0: continue
            if c in piv:
                f = row[c] * pow(piv[c][c], p-2, p) % p
                pr = piv[c]
                row = [(a - f*b) % p for a, b in zip(row, pr)]
            else:
                piv[c] = row; r += 1
                break
        if r == ncols: break
    return r
def monos(nv, d):
    return [s for k in range(d+1) for s in itertools.combinations(range(nv), k)]
def evrow(x, M):
    return [int(all(x[i] for i in s)) for s in M]
def slice_pts(u, r, a):
    return [x for x in itertools.product(range(2), repeat=u) if sum(x) % r == a]

# ---------- T3 Beck-Li Theorem 5.2 on small cases (hitting + sharpness) ----------
cnt = 0
for (p, r) in [(2, 3), (3, 2), (5, 2), (7, 2), (2, 5), (5, 3), (3, 4), (5, 4), (5, 6), (7, 6)]:
    for nv in range(2, 10):
        dmin = -(-nv // r)
        P = slice_pts(nv, r, 0)
        M = monos(nv, dmin - 1)
        assert rank_mod([evrow(x, M) for x in P], p, len(M)) == len(M), (p, r, nv)
        M2 = monos(nv, dmin)
        assert rank_mod([evrow(x, M2) for x in P], p, len(M2)) < len(M2), (p, r, nv)
        cnt += 1
print("T3 %d cases (p,r) incl. composite r = 4, 6, n = 2..9: no nonzero polynomial of degree < ceil(n/r) vanishes on the zero slice, and one of degree ceil(n/r) does" % cnt)

# ---------- T4 product hitting, Theorem B on reduced blocks ----------
def prod_pts(blocks):  # list of (u, r, a)
    lists = [slice_pts(u, r, a) for (u, r, a) in blocks]
    for tup in itertools.product(*lists):
        yield tuple(itertools.chain(*tup))
for (p, r, nb, m) in [(2, 3, 2, 4), (2, 3, 2, 6), (2, 3, 2, 7), (3, 2, 3, 3), (3, 2, 3, 4), (5, 2, 3, 4), (3, 2, 3, 5)]:
    d = -(-m // r) - 1
    M = monos(nb*m, d)
    rk = rank_mod((evrow(x, M) for x in prod_pts([(m, r, 0)]*nb)), p, len(M))
    assert rk == len(M), (p, r, nb, m)
    print("T4 p=%d r=%d, %d blocks of %d bits: %d monomials of degree <= %d independent on the slice product" % (p, r, nb, m, len(M), d))
# Theorem B directly at m = 4 (n = 20): no nonzero polynomial of degree <= 1 vanishes on F = 0
m = 4
def F(x):
    A = 1 - int(sum(x[0:m]) % 3 == 0 and sum(x[m:2*m]) % 3 == 0)
    B = 1 - int(all(sum(x[(2+i)*m:(3+i)*m]) % 2 == 0 for i in range(3)))
    return A*B
zeros = []
ones = 0
for xi in range(1 << 20):
    x = [(xi >> i) & 1 for i in range(20)]
    if F(x): ones += 1
    else: zeros.append(x)
assert Fraction(ones, 1 << 20) > Fraction(2, 3)
M = monos(20, 1)
random.shuffle(zeros)
for p in (2, 3, 5, 7):
    assert rank_mod((evrow(x, M) for x in zeros), p, len(M)) == len(M)
print("T4b m = 4, n = 20: density of F = %d/2^20 = %.4f; degree <= 1 polynomials over F_2, F_3, F_5, F_7 vanishing on F = 0 are zero (bound ceil(4/3) = 2)" % (ones, ones/2**20))

# ---------- T5 Lemma C ----------
c5 = 0
for (p, r) in [(2, 3), (3, 2), (5, 2), (5, 3), (3, 4)]:
    for d in (0, 1, 2):
        u = r*d + (r-1)**2 + 1
        if u > 12: continue
        M = monos(u, d)
        for a in range(r):
            assert rank_mod([evrow(x, M) for x in slice_pts(u, r, a)], p, len(M)) == len(M), (p, r, d, a)
            c5 += 1
# the hypothesis is not sharp but something is needed: u = r d fails for the residue a = 1 (r = 3, d = 1, u = 3: x1+x2+x3+1 over F_2 vanishes on weight 1 and 4)
M = monos(3, 1)
assert rank_mod([evrow(x, M) for x in slice_pts(3, 3, 1)], 2, len(M)) < len(M)
print("T5 Lemma C: %d cases (p, r, d, a) at u = r d + (r-1)^2 + 1: full column rank on every residue slice" % c5)

# ---------- T6 leakage on the two U blocks (p = 2) ----------
m = 9; d = 1; u = 3*d + 5
nv = 2*m
free = list(range(u)) + list(range(m, m+u))
fixed = [i for i in range(nv) if i not in free]
worst = None
for trial in range(40):
    # random polynomial of degree <= 1 times a random sparse mask, to make P rarely nonzero
    if trial % 2 == 0:
        coef = [random.randrange(2) for _ in range(nv+1)]
        Pf = lambda x: (coef[0] + sum(c*xi for c, xi in zip(coef[1:], x))) % 2
    else:
        i, j = random.sample(range(nv), 2)
        Pf = lambda x, i=i: x[i]           # degree 1
    cntP = 0; cntL = 0
    for xi in range(1 << nv):
        x = [(xi >> k) & 1 for k in range(nv)]
        if Pf(x):
            cntP += 1
            if sum(x[:m]) % 3 == 0 and sum(x[m:]) % 3 == 0:
                cntL += 1
    if cntP:
        ratio = Fraction(cntL, cntP)
        assert ratio >= Fraction(1, 2**(2*u))
        worst = ratio if worst is None else min(worst, ratio)
print("T6 leakage (U blocks, m = 9, d = 1, u = 8): Pr[P != 0, A = 0]/Pr[P != 0] >= %.4f over 40 polynomials (claimed >= 2^-16)" % float(worst))

# ---------- T7 epsilon-biased shifts and the amplification inequality ----------
def gf_mul(a, b, h, poly):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> h: a ^= poly
    return r
h = 8; poly = 0x11B; n = 10
tr_mask = None
def trace(x):
    t = 0; y = x
    for _ in range(h):
        t ^= y; y = gf_mul(y, y, h, poly)
    assert t in (0, 1)
    return t
TR = [trace(x) for x in range(1 << h)]
dist = {}
for a in range(1 << h):
    for b in range(1 << h):
        w = 0; pw = 1
        for i in range(n):
            w |= TR[gf_mul(a, pw, h, poly)] << i
            pw = gf_mul(pw, b, h, poly)
        dist[w] = dist.get(w, 0) + 1
tot = 1 << (2*h)
maxbias = Fraction(0)
for c in range(1, 1 << n):
    s = sum(cnt * (1 - 2*(bin(c & w).count("1") & 1)) for w, cnt in dist.items())
    maxbias = max(maxbias, Fraction(abs(s), tot))
assert maxbias <= Fraction(n-1, 1 << h)
print("T7a GF(2^8), n = 10: max character bias of (Tr(a b^i))_i = %s <= (n-1)/2^h = %s" % (maxbias, Fraction(n-1, 1 << h)))
eps = maxbias
N = 1 << n
for delta_t in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
    for trial in range(3):
        if trial == 0:
            E = set(random.sample(range(N), int(delta_t*N)))
        elif trial == 1:   # structured: a subcube / coset
            kbits = int(math.log2(1/delta_t)); E = set(x for x in range(N) if x & ((1 << kbits)-1) == 0)
        else:              # a Hamming ball-like set
            E = set(sorted(range(N), key=lambda x: bin(x).count("1"))[:int(delta_t*N)])
        dl = Fraction(len(E), N)
        px = [Fraction(sum(cnt for w, cnt in dist.items() if (x ^ w) in E), tot) for x in range(N)]
        var = sum((q - dl)**2 for q in px) / N
        assert var <= eps*eps*dl*(1-dl)
        bad = Fraction(sum(1 for q in px if q < dl/2), N)
        assert bad <= 4*eps*eps/(dl*dl)
        for t0 in (1, 2, 5, 10, 20):
            miss = sum((1-q)**t0 for q in px) / N
            assert miss <= 4*eps*eps/(dl*dl) + (1 - dl/2)**t0
print("T7b Parseval bound, Chebyshev bound and E[missing fraction] <= 4 eps^2/delta^2 + (1-delta/2)^t0: 9 sets, t0 in {1,2,5,10,20}, exact rationals")
# heavy point transfer: if y has mass mu under A and y+t in E for a shift t in supp(T), the XOR sampler gives mass >= mu * Pr[T = t] >= mu 2^-2h
assert min(dist.values()) >= 1
print("T7c every shift in the support has probability >= 2^(-2h)")

# ---------- T8 the last remark of Section 5: seed O(log^2 n) loses a quasi-polynomial factor ----------
for k in (1, 5, 50):
    n0 = None
    for e in range(2, 400):
        nn = 2**e
        # loss 2^(-2h) with h = (log2 n)^2 against gain n^k: mass relative to uniform is n^k 2^(-2 (log n)^2)
        rel_log2 = k*e - 2*e*e
        if rel_log2 < 0 and n0 is None: n0 = e
    assert n0 is not None
    print("T8 k = %d: with h = (log2 n)^2 the guaranteed point mass n^k 2^(-2h) / 2^n is below the uniform mass 2^-n for all n >= 2^%d" % (k, n0))
# repair: delta = n^-c, eps <= delta/7 suffices
for c in (1, 2, 3):
    for e in range(4, 40):
        nn = 2**e; delta = Fraction(1, nn**c); eps = delta/7
        assert 4*eps*eps/(delta*delta) <= Fraction(1, 12)
print("T8b eps <= delta/7 gives 4 eps^2/delta^2 <= 1/12, so 2^h >= 7 n^(c+1) (seed O(c log n)) is enough for density n^-c")
print("ALL TESTS PASSED")
