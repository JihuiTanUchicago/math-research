# Auditor tests for sections 5 to 7 of proofs/R034_GENERALIZATION_CLAUDE_01.md (run 20).
# python3 audits/scripts/audit_r034_claude_sec5_7.py
from itertools import product
# ---------- 1. Fourier form of Q_p in characteristic 2 (p = 5 over GF(16), p = 3 over GF(4)) ----------
def gf(mbits, poly):
    n = 1 << mbits
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if a & n: a ^= poly
            b >>= 1
        return r
    return mul
def fourier(p, mbits, poly):
    mul = gf(mbits, poly); n = 1 << mbits
    def pw(a, k):
        r = 1
        for _ in range(k): r = mul(r, a)
        return r
    z = next(a for a in range(2, n) if pw(a, p) == 1)          # primitive p-th root (p prime)
    zp = [pw(z, k) for k in range(p)]
    # y_b = sum_r z^{-rb} v_r (1/p = 1 in char 2); coefficient of x_a v_{r2} v_{r3} v_{r4} in Q_p:
    bad = 0
    X = {}
    for a, r2, r3, r4 in product(range(p), repeat=4):
        c = 0
        for b in range(p):
            c ^= zp[(-(r2*b + r3*(a+b) + r4*(a+2*b))) % p]
        if (r2 + r3 + 2*r4) % p:
            bad += c != 0
        else:
            bad += c != zp[(a*(r2+r4)) % p]                      # = z^{-a(r3+r4)}
            X[a, r2, r4] = c
    # change of basis on the a axis: Y[c] = sum_a z^{-ac} X[a]
    for c0, r2, r4 in product(range(p), repeat=3):
        y = 0
        for a in range(p): y ^= mul(zp[(-a*c0) % p], X[a, r2, r4])
        bad += y != (1 if c0 == (r2 + r4) % p else 0)
    print('1. Fourier form, p =', p, ': mismatches', bad)
fourier(3, 2, 0b111); fourier(5, 4, 0b10011)
# ---------- 2. two classes, p = 3: exhaustive minimum over F_2 and F_4 ----------
def mul4(a, b):
    r = 0
    if b & 1: r ^= a
    if b & 2: r ^= ((a << 1) & 3) ^ (3 if a & 2 else 0)
    return r
def subspaces(p, q):
    sm = (lambda a, v: tuple(a & c for c in v)) if q == 2 else (lambda a, v: tuple(mul4(a, c) for c in v))
    vs = list(product(range(q), repeat=p)); add = lambda u, v: tuple(a ^ b for a, b in zip(u, v))
    zero = (0,)*p; out = {frozenset([zero])}; frontier = [frozenset([zero])]
    while frontier:
        new = []
        for S in frontier:
            for v in vs:
                if v not in S:
                    T = frozenset(add(s, sm(a, v)) for s in S for a in range(q))
                    if T not in out: out.add(T); new.append(T)
        frontier = new
    return sorted(out, key=len), add
def two_min(p, q):
    subs, add = subspaces(p, q)
    dim = [{q**k: k for k in range(p+1)}[len(S)] for S in subs]
    e = [tuple(1 if c == i else 0 for c in range(p)) for i in range(p)]
    n = len(subs)
    ok = [[[any(add(e[k], s) in subs[V] for s in subs[U]) for k in range(p)] for V in range(n)] for U in range(n)]
    best = 10**9; nb = 0
    for U in product(range(n), repeat=p):
        tot = sum(dim[u] for u in U)
        for j in range(p):
            tot += min(dim[V] for V in range(n) if all(ok[U[i]][V][(i+j) % p] for i in range(p)))
        if tot < best: best, nb = tot, 1
        elif tot == best: nb += 1
    print('2. two classes, p =', p, 'q =', q, ': subspaces', n, 'minimum', best, '(U-tuples attaining it:', nb, ')')
two_min(3, 2); two_min(3, 4)
# the displayed solution U_i = <1 - e_{2i}>, V_j = <e_{2j}> over F_2
okd = all((1 << ((i+j) % 3)) in {7 ^ (1 << (2*i % 3)), 1 << (2*j % 3), 7 ^ (1 << (2*i % 3)) ^ (1 << (2*j % 3))}
          for i in range(3) for j in range(3))
print('   displayed solution for p = 3 valid:', okd)
# ---------- 3. re-verification of the p = 5 solutions found by the C programs ----------
p = 5
def span(g):
    S = {0}
    for v in g: S |= {s ^ v for s in S}
    return S
uB = [8, 4, 2, 1, 16]; VB = [(6, 9), (10, 17), (12, 18), (3, 20), (5, 24)]
print('3. two classes (1,2) solution valid:',
      all((1 << ((i+j) % p)) in span([uB[i], *VB[j]]) for i in range(p) for j in range(p)), 'cost', 5 + 10)
U3 = [29, 4, 2, 27, 16]; V3 = [6, 17, 18, 20, 24]; W3 = [26, 28, 19, 21, 25]
print('   three classes (1,1,1) solution valid:',
      all((1 << ((i+j) % p)) in span([U3[i], V3[j], W3[(i+2*j) % p]]) for i in range(p) for j in range(p)), 'cost 15')
# ---------- 4. the interval inequality of the Proposition on the (1,2) solution, and the rank 2m - 1 ----------
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v:
            r += 1; lb = v & -v; rows = [x ^ v if x & lb else x for x in rows]
    return r
for pp in (5, 7, 11):
    for m in range(1, (pp+1)//2 + 1):
        # third flattening of the restricted tensor: rows = pairs (i,j) in I x J, one-hot at i+j
        assert len({(i+j) % pp for i in range(m) for j in range(m)}) == 2*m - 1
dU = [1]*5; dV = [2]*5; viol = 0
for m in (1, 2, 3):
    for t in range(5):
        for t2 in range(5):
            viol += sum(dU[(t+k) % 5] for k in range(m)) + sum(dV[(t2+k) % 5] for k in range(m)) < 2*m - 1
print('4. interval inequalities violated on the (1,2) solution:', viol,
      '; bound 2p^2/(p+1) for p = 3, 5, 7:', [2*q*q/(q+1) for q in (3, 5, 7)])
# ---------- 5. heuristic constants ----------
from math import sqrt, log
print('5. d/p: %.4f %.4f ; cost/p^2: %.4f %.4f ; 1 + log_7 2 = %.4f' %
      (1 - sqrt(.5), 1 - sqrt(2/3), 2*(1 - sqrt(.5)), 3*(1 - sqrt(2/3)), 1 + log(2)/log(7)))
