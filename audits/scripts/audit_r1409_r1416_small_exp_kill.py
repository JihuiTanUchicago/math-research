#!/usr/bin/env python3
"""Audit run 103: Sections 270 to 277 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R452 D3, R453 SHARE, R456 NU/INF, R458 EXP, R459 KILL).  Exact enumeration, stdlib only.
Abstract leaf model: leaves independent, on in X with prob q; an off leaf switches with prob r
(rho = r(1-q)/q).  Graph model: G(n,p) on the listed edges, K a uniform k-set."""
import itertools, math, random
from math import comb, log
random.seed(103)

# ---------- circuits: ('L',i) | ('A',[..]) | ('O',[..]) ----------
def ev(g, X):
    if g[0] == 'L': return X[g[1]]
    if g[0] == 'A': return all(ev(c, X) for c in g[1])
    return any(ev(c, X) for c in g[1])

def typ(g, v):
    """v[i] in {0 off, 1 off and switching, 2 on}. returns (x, y, type) with type 'S'/'L'/None (Section 270)."""
    if g[0] == 'L':
        return (v[g[1]] == 2, v[g[1]] >= 1, 'S' if v[g[1]] == 1 else None)
    ch = [typ(c, v) for c in g[1]]
    if g[0] == 'A':
        x = all(c[0] for c in ch); y = all(c[1] for c in ch)
        if x or not y: return (x, y, None)
        off = [c for c in ch if not c[0]]
        return (x, y, off[0][2] if len(off) == 1 else 'L')
    x = any(c[0] for c in ch); y = any(c[1] for c in ch)
    if x or not y: return (x, y, None)
    return (x, y, 'S' if any(c[2] == 'S' for c in ch if (not c[0]) and c[1]) else 'L')

def states(q, r):
    n = len(q)
    for v in itertools.product((0, 1, 2), repeat=n):
        w = 1.0
        for i, a in enumerate(v):
            w *= q[i] if a == 2 else (1 - q[i]) * (r[i] if a == 1 else 1 - r[i])
        yield v, w

def probX(g, q):
    n = len(q); s = 0.0
    for X in itertools.product((False, True), repeat=n):
        if ev(g, X):
            w = 1.0
            for i, a in enumerate(X): w *= q[i] if a else 1 - q[i]
            s += w
    return s

def small_only(C, q, r):
    return sum(w for v, w in states(q, r) if typ(C, v)[2] == 'S')

# ---------- Test 1: SHARE (iii) constant, graph model, 4 disjoint edges on 8 vertices ----------
print("Test 1: C = AND(AND(e1,e2),AND(e3,e4)), disjoint edges, n = 8 (graph model, exact)")
n = 8; edges = [(0, 1), (2, 3), (4, 5), (6, 7)]
C = ('A', [('A', [('L', 0), ('L', 1)]), ('A', [('L', 2), ('L', 3)])])
for k, p in ((3, 0.3), (4, 0.2), (5, 0.5)):
    so = 0.0; nK = comb(n, k)
    for K in itertools.combinations(range(n), k):
        Ks = set(K)
        for X in itertools.product((0, 1), repeat=4):
            w = 1.0
            for a in X: w *= p if a else 1 - p
            v = tuple(2 if X[i] else (1 if edges[i][0] in Ks and edges[i][1] in Ks else 0) for i in range(4))
            if typ(C, v)[2] == 'S': so += w / nK
    rho = (1 - p) * (k * (k - 1) / (n * (n - 1))) / p
    beta = 1 - p ** 4; m = p * p
    b2 = 2 * rho * log(1 / beta) / (1 - m); b4 = 4 * rho * log(1 / beta)
    print("  k=%d p=%.1f small-only=%.6f  SHARE(iii) 2 rho nu ln(1/beta)/(1-m)=%.6f (ratio %.2f)  4 rho ln(1/beta)=%.6f (ratio %.3f)"
          % (k, p, so, b2, so / b2, b4, so / b4))

# ---------- Test 2: D3 sharpened (read-once, no (1-m) factors), abstract model ----------
print("Test 2: read-once depth 3, random q, r: small-only against 4 rho* ln(1/beta) and the stated bound")
worst = 0; worst_stated = 0
for trial in range(60):
    shape = random.choice([(2, 1), (1, 2), (2, 2)])  # (J, T) ; leaves = 4 J T <= 16 -> keep <= 8
    J, T = shape
    if 4 * J * T > 8: J, T = 1, 2
    L = 4 * J * T; it = iter(range(L))
    q = [random.uniform(0.05, 0.9) for _ in range(L)]
    r = [random.uniform(0.01, 0.5) for _ in range(L)]
    h = lambda: ('O', [('A', [('L', next(it)), ('L', next(it))]) for _ in range(T)])
    C = ('O', [('A', [h(), h()]) for _ in range(J)])
    so = small_only(C, q, r)
    rho = max(r[i] * (1 - q[i]) / q[i] for i in range(L))
    beta = 1 - probX(C, q)
    worst = max(worst, so / (4 * rho * log(1 / beta)))
print("  max over 60 formulas of small-only / (4 rho* ln(1/beta)) = %.4f (must be <= 1)" % worst)

# ---------- Test 3: SHARE (iv) 'nu <= 1/(1-m) by Harris' ----------
print("Test 3: read-once h = OR of T independent gates of probability m: nu = T m/(1-(1-m)^T) against 1/(1-m)")
for T, m in ((3, 0.5), (10, 0.3), (30, 0.1), (100, 0.05)):
    print("  T=%d m=%.2f nu=%.3f  1/(1-m)=%.3f  1+mu=%.3f" % (T, m, T * m / (1 - (1 - m) ** T), 1 / (1 - m), 1 + T * m))

# ---------- Test 4: SHARE with sharing above the leaves, abstract model ----------
print("Test 4: shared depth 3 (4 inner gates on 8 leaves, 3 h-gates of 2 inner gates, 3 outer gates): statement with constant 4")
worst = 0
for trial in range(150):
    L = 8
    q = [random.uniform(0.05, 0.9) for _ in range(L)]
    r = [random.uniform(0.01, 0.3) for _ in range(L)]
    inner = [('A', [('L', 2 * t), ('L', 2 * t + 1)]) for t in range(4)]
    hs = [random.sample(range(4), 2) for _ in range(3)]
    H = [('O', [inner[t] for t in ts]) for ts in hs]
    outs = [random.sample(range(3), 2) for _ in range(3)]
    C = ('O', [('A', [H[a], H[b]]) for a, b in outs])
    so = small_only(C, q, r)
    rho = max(r[i] * (1 - q[i]) / q[i] for i in range(L))
    beta = 1 - probX(C, q)
    if beta < 1e-9: continue
    # nu and m
    nu = 0; m = 0
    Pj = [0.0] * 3; EN = [[0.0, 0.0] for _ in range(3)]
    for X in itertools.product((False, True), repeat=L):
        w = 1.0
        for i, a in enumerate(X): w *= q[i] if a else 1 - q[i]
        on = [X[2 * t] and X[2 * t + 1] for t in range(4)]
        for j, (a, b) in enumerate(outs):
            Na = sum(on[t] for t in hs[a]); Nb = sum(on[t] for t in hs[b])
            if Na and Nb:
                Pj[j] += w; EN[j][0] += w * Na; EN[j][1] += w * Nb
    for j in range(3):
        nu = max(nu, EN[j][0] / Pj[j], EN[j][1] / Pj[j]); m = max(m, Pj[j])
    m = max([m] + [q[2 * t] * q[2 * t + 1] for t in range(4)])
    worst = max(worst, so / (4 * rho * nu * log(1 / beta) / (1 - m)))
print("  max over 150 circuits of small-only / (4 rho* nu ln(1/beta)/(1-m)) = %.4f" % worst)

# ---------- Test 5: KILL (i): what the re-weighted sum counts ----------
def rand_formula(leaves, depth):
    if depth == 0 or len(leaves) == 1:
        return ('L', leaves[0]) if len(leaves) == 1 else (random.choice('AO'), [('L', i) for i in leaves])
    cut = random.randint(1, len(leaves) - 1)
    return (random.choice('AO'), [rand_formula(leaves[:cut], depth - 1), rand_formula(leaves[cut:], depth - 1)])

def kill_test(C, L, q, tmax=3):
    lhs = [0.0] * (tmax + 1); piv = [0.0] * (tmax + 1); kill = [0.0] * (tmax + 1)
    W = 0; maxpiv_minus_cert = 0
    for X in itertools.product((False, True), repeat=L):
        w = 1.0
        for i, a in enumerate(X): w *= q[i] if a else 1 - q[i]
        off = [i for i in range(L) if not X[i]]; on = [i for i in range(L) if X[i]]
        def flip(S, val):
            Z = list(X)
            for i in S: Z[i] = val
            return ev(C, Z)
        cx = ev(C, X)
        # minimal jointly pivotal sets of off leaves (definition of Section 276)
        if not cx:
            for t in range(1, tmax + 1):
                for A in itertools.combinations(off, t):
                    if flip(A, True) and all(not flip(B, True) for s in range(t) for B in itertools.combinations(A, s)):
                        ww = w
                        for i in A: ww *= q[i] / (1 - q[i])
                        lhs[t] += ww
        if cx:
            P = [i for i in on if not flip([i], False)]
            mincert = min(len(S) for s in range(len(on) + 1) for S in itertools.combinations(on, s)
                          if ev(C, [i in S for i in range(L)]))
            W = max(W, mincert); maxpiv_minus_cert = max(maxpiv_minus_cert, len(P) - mincert)
            for t in range(1, tmax + 1):
                piv[t] += w * comb(len(P), t)
                for A in itertools.combinations(on, t):
                    if not flip(A, False) and all(flip(B, False) for s in range(t) for B in itertools.combinations(A, s)):
                        kill[t] += w
    return lhs, piv, kill, W, maxpiv_minus_cert

print("Test 5: KILL (i). lhs_t = sum_A P[A minimal jointly pivotal] prod q/(1-q);  piv_t = E[C(#on pivotal leaves, t)];  kill_t = E[# minimal kill sets of size t]")
C = ('A', [('L', 0), ('L', 1)]); q = [0.3, 0.6]
lhs, piv, kill, W, _ = kill_test(C, 2, q, 2)
print("  AND(a,b), q=(0.3,0.6): lhs_2=%.4f piv_2=%.4f kill_2=%.4f   (lhs_1=%.4f piv_1=%.4f kill_1=%.4f)" % (lhs[2], piv[2], kill[2], lhs[1], piv[1], kill[1]))
C = ('O', [('L', 0), ('L', 1)])
lhs, piv, kill, W, _ = kill_test(C, 2, q, 2)
print("  OR(a,b),  q=(0.3,0.6): lhs_2=%.4f piv_2=%.4f kill_2=%.4f" % (lhs[2], piv[2], kill[2]))
bad_piv = 0; bad_kill = 0; bad_term = 0; bad_W = 0
for trial in range(200):
    L = random.randint(3, 7); q = [random.uniform(0.1, 0.9) for _ in range(L)]
    C = rand_formula(list(range(L)), 3)
    lhs, piv, kill, W, d = kill_test(C, L, q)
    if any(abs(lhs[t] - piv[t]) > 1e-12 for t in (1, 2, 3)): bad_piv += 1
    if any(abs(lhs[t] - kill[t]) > 1e-9 for t in (1, 2, 3)): bad_kill += 1
    if any(lhs[t] > kill[t] + 1e-12 for t in (1, 2, 3)): bad_term += 1
    if d > 0: bad_W += 1
print("  200 random read-once formulas (3 to 7 leaves): lhs != piv in %d; lhs != kill in %d; lhs_t > kill_t (the inequality used in KILL (i)) in %d; #pivotal > smallest certificate in %d"
      % (bad_piv, bad_kill, bad_term, bad_W))

# ---------- Test 6: EXP and the corrected KILL bound, abstract model ----------
print("Test 6: adv <= sum_t (EXP terms) <= (1-beta)((1+rho*)^W - 1), abstract model, random formulas")
bad = 0; worst = 0
for trial in range(100):
    L = random.randint(3, 6); q = [random.uniform(0.1, 0.9) for _ in range(L)]
    r = [random.uniform(0.01, 0.6) for _ in range(L)]
    C = rand_formula(list(range(L)), 3)
    adv = sum(w for v, w in states(q, r) if (not ev(C, [a == 2 for a in v])) and ev(C, [a >= 1 for a in v]))
    rho = max(r[i] * (1 - q[i]) / q[i] for i in range(L))
    lhs, piv, kill, W, _ = kill_test(C, L, q, L)
    beta = 1 - probX(C, q)
    exp_terms = 0.0
    for X in itertools.product((False, True), repeat=L):
        if ev(C, X): continue
        w = 1.0
        for i, a in enumerate(X): w *= q[i] if a else 1 - q[i]
        off = [i for i in range(L) if not X[i]]
        for t in range(1, len(off) + 1):
            for A in itertools.combinations(off, t):
                Z = list(X)
                for i in A: Z[i] = True
                if ev(C, Z) and all(not ev(C, [X[i] or (i in A and i != a) for i in range(L)]) for a in A):
                    ww = w
                    for i in A: ww *= r[i]
                    exp_terms += ww
    bound = (1 - beta) * ((1 + rho) ** W - 1)
    if adv > exp_terms + 1e-12 or exp_terms > bound + 1e-12: bad += 1
    worst = max(worst, adv / bound)
print("  violations: %d of 100; max adv/bound = %.3f" % (bad, worst))

# ---------- Test 7: EXP (ii) negative association step, graph model ----------
print("Test 7: two leaves = OR of the 3 edges of vertex-disjoint triangles sets {0,1,2}, {3,4,5}, n = 8: P[both off, both switch] against P[both off] r_1 r_2")
n = 8; U = [(0, 1, 2), (3, 4, 5)]
for k, p in ((3, 0.3), (4, 0.3), (5, 0.5), (6, 0.2)):
    nK = comb(n, k); joint = 0.0; single = 0.0
    for K in itertools.combinations(range(n), k):
        s = []
        for u in U:
            c = len(set(K) & set(u))       # leaf (all 3 edges absent, prob (1-p)^3) switches iff c >= 2
            s.append(1.0 if c >= 2 else 0.0)
        joint += s[0] * s[1] / nK; single += s[0] / nK
    off2 = (1 - p) ** 6
    print("  k=%d p=%.1f  P[both off, both switch]=%.5f  P[both off] r1 r2=%.5f  ok=%s" % (k, p, off2 * joint, off2 * single * single, joint <= single * single + 1e-12))
