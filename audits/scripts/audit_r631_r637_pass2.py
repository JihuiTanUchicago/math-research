# Audit run 323, pass 2 of row 26c-21o: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 631 to 637.
# Written from the text only (no author script read for the tests). Standard library only.
# Run: python3 audits/scripts/audit_r631_r637_pass2.py
import itertools, random
from fractions import Fraction
rng = random.Random(323)

# ---------- t1: round 631, tau(H^2) > tau^2 with tau = nu ----------
def tau_exact(E):
    E = [tuple(e) for e in E]
    def greedy(Es):
        used = set(); m = 0
        for e in Es:
            vs = [(f, e[f]) for f in range(len(e))]
            if not any(v in used for v in vs): used.update(vs); m += 1
        return m
    def rec(Es, budget):
        if not Es: return True
        if greedy(Es) > budget: return False
        # branch on the edge whose best vertex covers most
        e = Es[0]
        opts = sorted(range(len(e)), key=lambda f: -sum(1 for g in Es if g[f] == e[f]))
        return any(rec([g for g in Es if g[f] != e[f]], budget - 1) for f in opts)
    k = greedy(E)
    while not rec(E, k): k += 1
    return k
def nu_exact(E):
    best = 0
    def rec(i, used, m):
        nonlocal best
        best = max(best, m)
        if m + len(E) - i <= best: return
        for j in range(i, len(E)):
            vs = [(f, E[j][f]) for f in range(3)]
            if not any(v in used for v in vs): rec(j + 1, used | set(vs), m + 1)
    rec(0, frozenset(), 0); return best
def square(E): return [tuple((e[f], g[f]) for f in range(3)) for e in E for g in E]
hist = {}; viol = 0; ex = None; n_inst = 0
while n_inst < 40:
    n = rng.randint(3, 4)
    E = sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(5, 7))})
    t, v = tau_exact(E), nu_exact(E)
    if not (t == v == 3): continue
    n_inst += 1
    t2 = tau_exact(square(E)); hist[t2] = hist.get(t2, 0) + 1
    if t2 < t * v: viol += 1
    if t2 >= 11 and ex is None: ex = (E, t2)
print('t1: 40 random 3-partite H with tau = nu = 3: tau(H^2) histogram', dict(sorted(hist.items())), '; below the lemma bound 9:', viol)
print('t1: example with tau = nu = 3 and tau(H^2) = %s: %s' % (ex[1], ex[0]) if ex else 't1: no example with tau(H^2) >= 11 in this sample')
# the pinned case: a minimum cover inside one part
cnt = 0
while cnt < 15:
    n = 4; E = sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(6)})
    t, v = tau_exact(E), nu_exact(E)
    if t == v and len({e[0] for e in E}) == t:
        cnt += 1; assert tau_exact(square(E)) == t * t
print('t1: 15 instances with tau = nu = number of part-0 vertices used: tau(H^2) = tau^2 on all')

# ---------- t2: R130 (a), exact count of slice rank <= 1 ----------
def sr1_count(n, q):
    vecs = [v for v in itertools.product(range(q), repeat=n) if any(v)]
    mats = [m for m in itertools.product(range(q), repeat=n*n) if any(m)]
    S = {tuple([0] * n**3)}
    for d in range(3):
        for v in vecs:
            if next(x for x in v if x) != 1: continue  # scale into the matrix
            for m in mats:
                T = [0] * n**3
                for a in range(n):
                    if not v[a]: continue
                    for i in range(n):
                        for j in range(n):
                            idx = (a, i, j) if d == 0 else (i, a, j) if d == 1 else (i, j, a)
                            T[idx[0]*n*n + idx[1]*n + idx[2]] = v[a] * m[i*n + j] % q
                S.add(tuple(T))
    return len(S)
for n, q in [(2, 2), (2, 3), (3, 2)]:
    c = sr1_count(n, q)
    print('t2: n = %d, q = %d: tensors of slice rank <= 1: %d of %d; bound 3 q^(n + n^2) = %d' % (n, q, c, q**(n**3), 3 * q**(n + n*n)))

# ---------- t3: R131 (a), exact E[bias] at n = 2, q = 3 over all 6561 tensors ----------
n, q = 2, 3
xy = [(x, y) for x in itertools.product(range(q), repeat=n) for y in itertools.product(range(q), repeat=n)]
tot = 0
for T in itertools.product(range(q), repeat=n**3):
    for x, y in xy:
        if all(sum(T[a*4 + b*2 + c] * x[a] * y[b] for a in range(2) for b in range(2)) % q == 0 for c in range(2)): tot += 1
E = Fraction(tot, q**(n**3) * q**(2*n)); closed = Fraction((2*q**n - 1) * q**n + (q**n - 1)**2, q**(3*n))
print('t3: n = 2, q = 3: E[bias] = %s over all tensors, closed form %s, bound 3 q^-n = %s: %s' % (E, closed, Fraction(3, q**n), E == closed <= Fraction(3, q**n)))
# AR(<1>) and the error window of R131 (b)
import math
worst_lo = 0; worst_hi = 0
for n12 in range(1, 40):
    for m in range(0, 40):
        s = 4 * (n12 + m); qq = 2**s
        lo = -(n12) * math.log(2, qq) + m * (1 - math.log(2*qq - 1, qq)); hi = -n12 * math.log(1 - 1/qq, qq)
        worst_lo = min(worst_lo, lo); worst_hi = max(worst_hi, hi)
print('t3: error window of R131 (b) at q = 2^(4(n12 + m)), n12, m < 40: [%.4f, %.6f] inside [-1/2, 1/4] (in fact inside [-1/4, 1/4])' % (worst_lo, worst_hi))

# ---------- t4: R134 at toy size n = 4, eps = 1/2 (r0 = 2, l = 2): the bad event of (*) over the closure ----------
def padd(a, b, p): 
    L = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(L)]
def pmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return r
def pneg(a, p): return [(-x) % p for x in a]
def trim(a):
    a = a[:]
    while a and a[-1] == 0: a.pop()
    return a
def pmod(a, b, p):
    a = trim(a); b = trim(b); iv = pow(b[-1], p - 2, p)
    while len(a) >= len(b):
        f = a[-1] * iv % p; sh = len(a) - len(b)
        for i, y in enumerate(b): a[i + sh] = (a[i + sh] - f * y) % p
        a = trim(a)
    return a
def pgcd(a, b, p):
    a = trim(a); b = trim(b)
    while b: a, b = b, pmod(a, b, p)
    return a
def det3(M, p):
    (a, b, c), (d, e, f), (g, h, i) = M
    t1 = pmul(a, padd(pmul(e, i, p), pneg(pmul(f, h, p), p), p), p)
    t2 = pmul(b, padd(pmul(d, i, p), pneg(pmul(f, g, p), p), p), p)
    t3 = pmul(c, padd(pmul(d, h, p), pneg(pmul(e, g, p), p), p), p)
    return padd(padd(t1, pneg(t2, p), p), t3, p)
def rank_mod(M, p):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        pv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pv is None: continue
        M[r], M[pv] = M[pv], M[r]; iv = pow(M[r][c], p - 2, p)
        for i in range(r + 1, len(M)):
            f = M[i][c] * iv % p
            if f: M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def bad(T1, T2, p):
    # exists (s : t) in P^1 over the algebraic closure with rank(s T1 + t T2) <= 2
    if rank_mod(T2, p) <= 2: return True
    g = []
    for R in itertools.combinations(range(4), 3):
        for C in itertools.combinations(range(4), 3):
            d = trim(det3([[[T1[i][j], T2[i][j]] for j in C] for i in R], p))   # entries T1 + t T2
            g = pgcd(g, d, p) if g else d
            if g and len(g) == 1: return False
    return True  # all minors zero, or a common factor of positive degree
def rnd(p): return [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
for p, N in [(2, 4000), (3, 4000), (5, 4000), (7, 4000), (11, 4000)]:
    b = sum(bad(rnd(p), rnd(p), p) for _ in range(N))
    print('t4: p = %2d: bad event of (*) on %d of %d random pencils of 4 x 4 matrices (rate %.4f, rate * p^3 = %.2f)' % (p, b, N, b / N, b / N * p**3))
# cross-check of the gcd test against direct search over F_p, F_{p^2} is replaced by a planted control:
# three slices supported on two rows span a 3-space of matrices of rank <= 2; after a random change of basis of x,
# every 2-plane of slices meets it, so the bad event must hold.
ok = 0
for _ in range(300):
    p = rng.choice([3, 5, 7])
    S = [rnd(p)] + [[[rng.randrange(p) for _ in range(4)] if i < 2 else [0] * 4 for i in range(4)] for _ in range(3)]
    while True:
        G = rnd(p)
        if rank_mod(G, p) == 4: break
    Tn = [[[sum(G[k][a] * S[a][i][j] for a in range(4)) % p for j in range(4)] for i in range(4)] for k in range(2)]
    ok += bad(Tn[0], Tn[1], p)
print('t4: planted control (dim X_2 = 3 > n - l): bad event detected on %d of 300' % ok)
# n = 3, eps = 1/3 (r0 = 2, l = 2 > (n - r0)^2 = 1): the bad set is everything (det of a pencil is a binary cubic)
def bad3(T1, T2, p):
    if rank_mod(T2, p) <= 2: return True
    d = trim(det3([[[T1[i][j], T2[i][j]] for j in range(3)] for i in range(3)], p))
    return len(d) != 1
print('t4: n = 3, eps = 1/3: bad on %d of 500 random pencils (the hypothesis n >= n0(eps) is needed)' % sum(
    bad3([r[:3] for r in rnd(5)[:3]], [r[:3] for r in rnd(5)[:3]], 5) for _ in range(500)))
for eps in [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(1, 10), Fraction(9, 10)]:
    last_bad = 0
    for n in range(1, 3000):
        l = n - (eps * n).__floor__(); r0 = ((1 - eps) * n).__floor__()
        if l > (n - r0)**2: last_bad = n
    print('t4: eps = %s: l <= (n - r0)^2 for all n >= %d (1 / eps^2 = %s)' % (eps, last_bad + 1, 1 / eps**2), end='; ')
print()
