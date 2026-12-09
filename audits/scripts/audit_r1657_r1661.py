#!/usr/bin/env python3
"""Audit run 137: MILESTONE_B Sections 522 (R698), 523.2 (R699 (ii)), 525 (R701), 526 (R702).
Independent code (value tables, finite differences). Python 3 standard library only.
Usage: python3 audits/scripts/audit_r1657_r1661.py     (about 1 minute)

A  R698 (i): balanced iff T(x,x,y) = T(y,y,x); T_(F o A) = T_F o A.
   R698 (ii): the integration procedure run from scratch on phases whose form vanishes on a
   non-coordinate subspace V (N = 6, codim 1, 2, 3).
   R698 correction: e(W/8 + C(W,2)/4 + C(W,3)/2) has period 4 in W.
B  R699 (ii): the rule for T_H, proved by a finite check: monomial phases c x^S / 2^(5-|S|)
   (all directions, all x, N = |S|) plus additivity; then random H with integer coefficients at N = 4.
C  R702: multilinear coefficients of P P2 (the auditor's proof) and T_G = REAL(S(B, B2)) from tables, N = 4, 5, 6.
D  R701: Gowers-Hoelder on random sets (N = 3, 4), rho for n = 6, k = 4, 5.
"""
import itertools, random, math
rng = random.Random(137)
pc = lambda v: bin(v).count("1")

def rand_inv(N):
    while True:
        cols = [rng.randrange(1, 1 << N) for _ in range(N)]
        b = {}; ok = True
        for v in cols:
            while v:
                h = v.bit_length()
                if h in b: v ^= b[h]
                else: b[h] = v; break
            if not v: ok = False; break
        if ok: return cols
def apply(cols, x):
    y = 0; i = 0
    while x:
        if x & 1: y ^= cols[i]
        x >>= 1; i += 1
    return y

def diff_const(P, hs, M, N):
    """iterated additive difference of the table P (values mod M) along hs; returns the constant, or None."""
    t = P
    for h in hs: t = [(t[x ^ h] - t[x]) % M for x in range(1 << N)]
    return t[0] if len(set(t)) == 1 else None

def cubic_table(N, C, Q, L):
    """value mod 8 of C/2 + Q/4 + L/8: C set of triples, Q dict pair -> integer, L list of integers"""
    out = []
    for x in range(1 << N):
        v = 0
        for (a, b, c) in C: v += 4 * (x >> a & x >> b & x >> c & 1)
        for (a, b), q in Q.items(): v += 2 * q * (x >> a & x >> b & 1)
        for a in range(N): v += L[a] * (x >> a & 1)
        out.append(v % 8)
    return out
def T3_units(P, N):
    T = {}
    for idx in itertools.product(range(N), repeat=3):
        d = diff_const(P, [1 << i for i in idx], 8, N)
        if d not in (0, 4): return None
        T[idx] = d // 4
    return T
def ev3(T, N, x, y, z):
    return sum(T[(a, b, c)] for a in range(N) if x >> a & 1 for b in range(N) if y >> b & 1 for c in range(N) if z >> c & 1) & 1

print("== A. R698 ==")
# (i) basis-free balance, on random symmetric forms (balanced or not), N = 4
N = 4; fails = 0; nb = 0
for _ in range(300):
    T = {}
    for m in itertools.combinations_with_replacement(range(N), 3):
        v = rng.randrange(2)
        for p in set(itertools.permutations(m)): T[p] = v
    if rng.random() < 0.3:
        for a in range(N):
            for b in range(a):
                v = T[(a, a, b)]
                for p in set(itertools.permutations((b, b, a))): T[p] = v
    bal = all(T[(a, a, b)] == T[(b, b, a)] for a in range(N) for b in range(N)); nb += bal
    bf = all(ev3(T, N, x, x, y) == ev3(T, N, y, y, x) for x in range(16) for y in range(16))
    fails += bal != bf
print("(i) balanced iff T(x,x,y)=T(y,y,x): 300 random symmetric forms (%d balanced), failures %d" % (nb, fails))

# (ii) integration procedure from scratch
def run_integration(N, s):
    pairs = list(itertools.combinations(range(N), 2)); trip = list(itertools.combinations(range(N), 3))
    # hidden phase in adapted coordinates: every odd coefficient meets u = coordinates 0..s-1; arbitrary degree-2 part
    C = {t for t in trip if t[0] < s and rng.random() < 0.5}
    Q = {p: (rng.randrange(4) if p[0] < s else 2 * rng.randrange(2)) for p in pairs}
    L = [(rng.randrange(8) if a < s else 2 * rng.randrange(4)) for a in range(N)]
    Fh = cubic_table(N, C, Q, L)
    M = rand_inv(N); F = [Fh[apply(M, x)] for x in range(1 << N)]          # F(x) = Fh(Mx); the auditor sees only F
    T = T3_units(F, N); assert T is not None
    # V = {x : (Mx)_a = 0 for a < s}
    V = [x for x in range(1 << N) if apply(M, x) & ((1 << s) - 1) == 0]
    assert len(V) == 1 << (N - s)
    vb = []; span = {0}
    while len(span) < len(V):                       # a random basis of V, unrelated to M
        v = rng.choice(V)
        if v not in span: vb.append(v); span |= {w ^ v for w in span}
    assert all(ev3(T, N, x, y, z) == 0 for x in vb for y in vb for z in vb)   # T = 0 on V^3
    ub = []; full = set(span)
    for e in rng.sample(range(1, 1 << N), (1 << N) - 1):                      # random complement
        if e not in full: ub.append(e); full |= {w ^ e for w in full}
        if len(ub) == s: break
    A2 = ub + vb
    G = [F[apply(A2, x)] for x in range(1 << N)]
    TG = T3_units(G, N); assert TG is not None
    ok_i = all(TG[i] == ev3(T, N, A2[i[0]], A2[i[1]], A2[i[2]]) for i in TG)   # T_(F o A) = T_F o A
    bal = all(TG[(a, a, b)] == TG[(b, b, a)] for a in range(N) for b in range(N))
    zero_v = all(TG[i] == 0 for i in TG if min(i) >= s)
    # R696 phase F0 of TG
    C0 = {t for t in trip if TG[t]}; Q0 = {p: TG[(p[0], p[0], p[1])] for p in pairs}; L0 = [TG[(a, a, a)] for a in range(N)]
    F0 = cubic_table(N, C0, Q0, L0)
    ratio = [(G[x] - F0[x]) % 8 for x in range(1 << N)]
    triv = all(diff_const(ratio, [1 << a, 1 << b, 1 << c], 8, N) == 0 for a in range(N) for b in range(a, N) for c in range(b, N))
    four = all(v % 2 == 0 for v in ratio)                                    # e(R) takes values in fourth roots of unity
    # blocks
    def blocks(x):
        u = x & ((1 << s) - 1); out = [u]
        for a in range(s):
            for b in range(a + 1, s):
                out.append(sum(TG[(a, b, c)] for c in range(s, N) if x >> c & 1) & 1)
        for a in range(s):
            out.append(sum(TG[(a, b, c)] for b in range(s, N) for c in range(b + 1, N) if x >> b & x >> c & 1) & 1)
            out.append(sum(TG[(a, a, c)] for c in range(s, N) if x >> c & 1) % 4)
        return tuple(out)
    fib = {}
    for x in range(1 << N): fib.setdefault(blocks(x), set()).add(F0[x])
    det = all(len(v) == 1 for v in fib.values())
    m = s + s * (s - 1) // 2 + 2 * s
    return ok_i and bal and zero_v and triv and four and det, len(fib), m
N = 6
for s in (1, 2, 3):
    res = [run_integration(N, s) for _ in range(8)]
    print("(ii) N = 6, codim %d: 8 phases, all steps hold: %s; fibres of the block map: %s of 64 points; m = %d"
          % (s, all(r[0] for r in res), sorted({r[1] for r in res}), res[0][2]))
f = lambda W: (W + 2 * (W * (W - 1) // 2) + 4 * (W * (W - 1) * (W - 2) // 6)) % 8
print("correction to R697: W/8 + C(W,2)/4 + C(W,3)/2 has period 4 in W (W < 64):", all(f(W) == f(W + 4) for W in range(64)),
      "| values on W = 0..3:", [f(W) for W in range(4)])

print("== B. R699 (ii) ==")
# monomial phases: value mod 16 of c x^S / 2^(5-k) is c 2^(k-1) x^S, k = |S|, on N = k coordinates
ok = True; table = {}
for k in (1, 2, 3, 4):
    full = (1 << k) - 1
    for c in (1, 3, 5, 7, 2):
        P = [(c << (k - 1)) % 16 if x == full else 0 for x in range(1 << k)]
        for hs in itertools.product(range(1 << k), repeat=4):
            d = diff_const(P, hs, 16, k)
            # predicted: c mod 2 if every coordinate of S is covered by an h... multilinear extension of unit entries
            if d not in (0, 8): ok = False; continue
            table[(k, c, hs)] = d // 8
        # unit entries: 1 iff the multiset of directions has support exactly S (for odd c)
        for idx in itertools.product(range(k), repeat=4):
            pred = (c & 1) if len(set(idx)) == k else 0
            ok &= table[(k, c, tuple(1 << i for i in idx))] == pred
        # multilinearity in h
        for hs in itertools.product(range(1 << k), repeat=4):
            pred = sum(1 for idx in itertools.product(range(k), repeat=4)
                       if all(hs[j] >> idx[j] & 1 for j in range(4)) and len(set(idx)) == k) * c & 1
            ok &= table[(k, c, hs)] == pred
print("monomial phases c x^S / 2^(5-|S|), |S| = 1..4, c in {1,3,5,7,2}: fourth difference constant in x for ALL h,",
      "equal to c [support of the directions = S] on unit vectors, multilinear:", ok)
def quartic_table(N, D, C, Q, L):
    out = []
    for x in range(1 << N):
        v = 0
        for S, co in D.items(): v += 8 * co * all(x >> i & 1 for i in S)
        for S, co in C.items(): v += 4 * co * all(x >> i & 1 for i in S)
        for S, co in Q.items(): v += 2 * co * all(x >> i & 1 for i in S)
        for a in range(N): v += L[a] * (x >> a & 1)
        out.append(v % 16)
    return out
def T4_units(P, N, M=16):
    T = {}
    for idx in itertools.product(range(N), repeat=4):
        d = diff_const(P, [1 << i for i in idx], M, N)
        if d is None or d not in (0, M // 2): return None
        T[idx] = d // (M // 2)
    return T
N = 4; bad = 0
for _ in range(20):
    D = {S: rng.randrange(2) for S in itertools.combinations(range(N), 4)}
    C = {S: rng.randrange(4) for S in itertools.combinations(range(N), 3)}
    Q = {S: rng.randrange(8) for S in itertools.combinations(range(N), 2)}
    L = [rng.randrange(16) for _ in range(N)]
    T = T4_units(quartic_table(N, D, C, Q, L), N)
    for idx, v in T.items():
        S = tuple(sorted(set(idx)))
        pred = {4: lambda: D[S], 3: lambda: C[S], 2: lambda: Q[S], 1: lambda: L[S[0]]}[len(S)]() & 1
        bad += pred != v
print("random H = e(D/2 + C/4 + Q/8 + L/16) with integer coefficients, N = 4: 20 phases, 5120 entries, mismatches", bad)

print("== C. R702 ==")
def pair_data(N):
    pairs = list(itertools.combinations(range(N), 2))
    a1 = {p: rng.randrange(4) for p in pairs}; a2 = {p: rng.randrange(4) for p in pairs}   # integer lifts of A, A2
    w1 = [rng.randrange(8) for _ in range(N)]; w2 = [rng.randrange(8) for _ in range(N)]   # integer lifts of w, w2
    return pairs, a1, a2, w1, w2
def Pval(x, pairs, a, w, N):
    return 2 * sum(a[p] for p in pairs if x >> p[0] & x >> p[1] & 1) + sum(w[i] for i in range(N) if x >> i & 1)
def Sform(B, B2, i, j, k, l):
    v = 0
    for (p, q, r, t) in ((i, j, k, l), (i, k, j, l), (i, l, j, k)):
        v ^= (B[p][q] & B2[r][t]) ^ (B2[p][q] & B[r][t])
    return v
for N, trials in ((4, 40), (5, 16), (6, 6)):
    mism = 0; tot = 0; coef_bad = 0; ctrl = 0
    for t in range(trials):
        pairs, a1, a2, w1, w2 = pair_data(N)
        if t % 4 == 0: w1 = [0] * N; w2 = [0] * N          # e(qt qt2 / 2)
        if t % 4 == 1: w1 = [0] * N; a2 = {p: 0 for p in pairs}   # e(qt W2 / 4)
        if t % 4 == 2: a1 = {p: 0 for p in pairs}; a2 = dict(a1)  # e(W W2 / 8)
        B = [[(w1[i] & 1) if i == j else a1[(min(i, j), max(i, j))] & 1 for j in range(N)] for i in range(N)]
        B2 = [[(w2[i] & 1) if i == j else a2[(min(i, j), max(i, j))] & 1 for j in range(N)] for i in range(N)]
        vals = [Pval(x, pairs, a1, w1, N) * Pval(x, pairs, a2, w2, N) for x in range(1 << N)]
        # multilinear coefficients of P P2 by Moebius inversion (exact integers)
        m = list(vals)
        for i in range(N):
            for x in range(1 << N):
                if x >> i & 1: m[x] -= m[x ^ (1 << i)]
        for x in range(1 << N):
            S = [i for i in range(N) if x >> i & 1]; k = len(S)
            if k >= 5: coef_bad += m[x] != 0
            elif k == 4:
                a, b, c, d = S; coef_bad += m[x] % 4 != 0 or (m[x] // 4) & 1 != Sform(B, B2, a, b, c, d)
            elif k == 3:
                a, b, c = S
                coef_bad += m[x] % 2 != 0 or (m[x] // 2) & 1 != Sform(B, B2, a, a, b, c) ^ Sform(B, B2, a, b, b, c) ^ Sform(B, B2, a, b, c, c)
            elif k == 2:
                a, b = S; coef_bad += m[x] & 1 != Sform(B, B2, a, a, b, b)
        G = [2 * v % 16 for v in vals]                      # e(P P2 / 8)
        T = T4_units(G, N)
        if T is None: mism += 1; continue
        for idx, v in T.items():
            S = sorted(set(idx)); k = len(S)
            if k == 4: pred = Sform(B, B2, *idx)
            elif k == 3: a, b, c = S; pred = Sform(B, B2, a, a, b, c) ^ Sform(B, B2, a, b, b, c) ^ Sform(B, B2, a, b, c, c)
            elif k == 2: a, b = S; pred = Sform(B, B2, a, a, b, b)
            else: pred = 0
            tot += 1; mism += pred != v
        if N == 4:
            ctrl += T4_units([v % 32 for v in vals], N, 32) is None      # e(P P2 / 16): not of degree <= 4 in general
    print("N = %d: %d pairs (B, B2) with random lifts (w mod 8, A mod 4): coefficient identities failing %d;"
          " entries of T_G %d, mismatches with REAL(S) %d" % (N, trials, coef_bad, tot, mism)
          + ("; control /16: fourth difference not constant or not +-1 in %d of %d" % (ctrl, trials) if N == 4 else ""))

print("== D. R701 ==")
def wht(v):
    v = list(v); n = len(v); h = 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                v[j], v[j + h] = v[j] + v[j + h], v[j] - v[j + h]
        h *= 2
    return v
def U4_16(f, N):
    """||f||_U4^16 for real f on F2^N: E_(h1,h2) ||D_h1 D_h2 f||_U2^4, U2^4 = sum of fourth powers of Fourier coefficients"""
    n = 1 << N; tot = 0.0
    for h1 in range(n):
        g = [f[x] * f[x ^ h1] for x in range(n)]
        for h2 in range(n):
            k = [g[x] * g[x ^ h2] for x in range(n)]
            tot += sum((c / n) ** 4 for c in wht(k))
    return tot / n / n
def U4_direct(f, N):
    n = 1 << N; tot = 0
    for x in range(n):
        for hs in itertools.product(range(n), repeat=4):
            p = 1
            for sub in range(16):
                y = x
                for j in range(4):
                    if sub >> j & 1: y ^= hs[j]
                p *= f[y]
                if not p: break
            tot += p
    return tot / n ** 5
fails = 0; eq = 0; chk = []
for N in (3, 4):
    for t in range(12):
        size = 1 if t == 0 else rng.randrange(1, 1 << N)
        A = set(rng.sample(range(1 << N), size)); f = [1 if x in A else 0 for x in range(1 << N)]
        u = U4_16(f, N); bound = (size / 2 ** N) ** 5
        if N == 3 and t < 3: chk.append(abs(u - U4_direct(f, N)) < 1e-12)
        fails += u > bound + 1e-12; eq += abs(u - bound) < 1e-12 and size == 1
print("Gowers-Hoelder ||1_A||_U4^16 <= dens^5: 24 random sets (N = 3, 4), failures %d; equality for the %d singletons; "
      "recursive U4 formula against the 16-point definition (N = 3): %s" % (fails, 2, all(chk)))
n = 6; E = list(itertools.combinations(range(n), 2)); eid = {e: i for i, e in enumerate(E)}
for k in (4, 5):
    masks = [sum(1 << eid[e] for e in itertools.combinations(S, 2)) for S in itertools.combinations(range(n), k)]
    cnt = sum(1 for g in range(1 << 15) if any(g & m == m for m in masks)); rho = cnt / 2 ** 15
    print("n = 6, k = %d: graphs with a k-clique %d of 32768, rho = %.5f, rho^(5/16) = %.4f, (1 - rho)/2 = %.4f" % (k, cnt, rho, rho ** (5 / 16), (1 - rho) / 2))
