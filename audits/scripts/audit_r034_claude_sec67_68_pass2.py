#!/usr/bin/env python3
r"""Auditor program, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 66 (data), 67, 68
(run 290).  Written from the definitions; shares no code with the earlier audit programs.

Claim tested (derived by the auditor by hand, see the audit file): P' = m0 = u0 v0, W the third
group, P = sum of (u0, v_a), a in A, (u_b, v0), b in B, (u0, w_c), c in C, where u_k = g^k u0,
v_k = g^k v0, w_k = g^k w_0, A, B inside Z_p \ {0}, C nonempty (Gamma nonempty, Delta empty).
Coordinates of a yzw class: (x, y) = [u0, v_x, w_y].  Then the covered rows are EXACTLY
  * d(m0), the row in the column x = 0;
  * nothing else if |C| >= 2;
  * if C = {c}: the rows (x, c), x != 0, with A inside {x, 2x}, B inside {x, -x} and
    (2x in A) == (-x in B);  and the row (-b, c - b) if B = {b} and A inside {b}.
The program computes the covered rows literally (span of all generators E_t and grounds) and
compares the SET of covered rows with this prediction.

    python3 audit_r034_claude_sec67_68_pass2.py MODE p lam [arg] [seed]

MODE X   exhaustive: every (A, B, C), the six ordered choices of the groups of (u0, v0).
MODE S   sparse exhaustive: all A, B with |A|, |B| <= arg (default 2), all C with |C| = 1, and
         for each (A, B) five random C with |C| >= 2 (among them C = Z_p).
MODE R   random: arg trials per type (default 3000), |A|, |B| small or uniform, |C| mixed.
Output: histogram of the number of rows by min(|C|, 3), the slope of the diagonal in the
coordinates (x, y) for each type, and the number of mismatches (must be 0).
"""
import sys, random
from itertools import combinations
MODE = sys.argv[1]; p = int(sys.argv[2]); lam = int(sys.argv[3]) % p
ARG = int(sys.argv[4]) if len(sys.argv) > 4 else None
random.seed(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
assert p % 2 == 1 and lam not in (0, 1)
SH = (1, 1, lam)
def g(v, k): return (v[0], (v[1] + k * SH[v[0]]) % p)
index = {}
def cl(a, b, c):
    key = min(tuple(sorted((g(a, k), g(b, k), g(c, k)))) for k in range(p))
    if key not in index: index[key] = len(index)
    return index[key]
VARS = [(G, i) for G in range(3) for i in range(p)]
ROWS = [cl((0, 0), (1, a), (2, a)) for a in range(p)]
assert len(set(ROWS)) == p

def run_type(U, V, instances):
    W = 3 - U - V
    u0, v0, w0 = (U, 0), (V, 0), (W, 0)
    u = [g(u0, k) for k in range(p)]; v = [g(v0, k) for k in range(p)]; w = [g(w0, k) for k in range(p)]
    coord = {}
    for x in range(p):
        for y in range(p): coord[cl(u0, v[x], w[y])] = (x, y)
    D = [coord[r] for r in ROWS]
    # slope of the diagonal (it is an affine line)
    (x1, y1), (x2, y2) = D[0], D[1]
    slope = (y2 - y1) * pow(x2 - x1, p - 2, p) % p
    assert all((y - y1 - slope * (x - x1)) % p == 0 for x, y in D)
    assert sorted(x for x, y in D) == list(range(p)) and slope not in (0, 1)
    m0 = (u0, v0)
    gmask = 0
    for t in VARS:
        if t not in m0: gmask |= 1 << cl(t, u0, v0)
    cache = {}
    def gen(m):
        if m not in cache:
            cache[m] = [0 if t in m else 1 << cl(t, m[0], m[1]) for t in VARS]
        return cache[m]
    hist = {}; bad = 0; n = 0
    for A, B, C in instances:
        P = [(u0, v[a]) for a in A] + [(u[b], v0) for b in B] + [(u0, w[c]) for c in C]
        gl = [gen(m) for m in P]
        basis = {}
        for i in range(3 * p):
            x = 0
            for L in gl: x ^= L[i]
            x &= ~gmask
            while x:
                h = x.bit_length() - 1
                if h in basis: x ^= basis[h]
                else: basis[h] = x; break
        cov = set()
        for r in ROWS:
            x = (1 << r) & ~gmask
            while x:
                h = x.bit_length() - 1
                if h in basis: x ^= basis[h]
                else: break
            if not x: cov.add(coord[r])
        pred = set(d for d in D if d[0] == 0)
        if len(C) == 1:
            c = next(iter(C)); As, Bs = set(A), set(B)
            for (x, y) in D:
                if x == 0: continue
                if y == c and As <= {x, 2 * x % p} and Bs <= {x, -x % p} and ((2 * x % p in As) == (-x % p in Bs)):
                    pred.add((x, y))
                if len(Bs) == 1:
                    b = next(iter(Bs))
                    if As <= {b} and (x, y) == (-b % p, (c - b) % p): pred.add((x, y))
        if cov != pred:
            bad += 1
            if bad <= 5: print('MISMATCH', (U, V), A, B, C, sorted(cov), sorted(pred))
        k = (min(len(C), 3), len(cov)); hist[k] = hist.get(k, 0) + 1; n += 1
    return slope, hist, bad, n

def subsets(S, kmax):
    for k in range(kmax + 1):
        for c in combinations(S, k): yield c

NZ = list(range(1, p)); ALL = list(range(p))
def instances():
    if MODE == 'X':
        for A in subsets(NZ, p):
            for B in subsets(NZ, p):
                for C in subsets(ALL, p):
                    if C: yield A, B, C
    elif MODE == 'S':
        K = ARG or 2
        for A in subsets(NZ, K):
            for B in subsets(NZ, K):
                for c in ALL: yield A, B, (c,)
                yield A, B, tuple(ALL)
                for _ in range(4):
                    yield A, B, tuple(random.sample(ALL, random.randint(2, p)))
    else:
        for _ in range(ARG or 3000):
            def rs(S):
                k = random.choice((0, 0, 1, 1, 1, 2, 2, 3, random.randint(0, len(S))))
                return tuple(random.sample(S, min(k, len(S))))
            A, B = rs(NZ), rs(NZ)
            if random.random() < 0.3 and B: A = tuple(set(A) | {B[0]})          # near the three-row family
            kc = random.choice((1, 1, 1, 2, 2, 3, random.randint(1, p), p))
            yield A, B, tuple(random.sample(ALL, kc))

tot = {}; totbad = 0; totn = 0; slopes = []
for U in range(3):
    for V in range(3):
        if U == V: continue
        slope, hist, bad, n = run_type(U, V, instances())
        slopes.append('%s%s:%d' % ('yzw'[U], 'yzw'[V], slope))
        for k, c in hist.items(): tot[k] = tot.get(k, 0) + c
        totbad += bad; totn += n
print('p=%d lam=%d mode %s: %d products, diagonal slopes %s' % (p, lam, MODE, totn, ' '.join(slopes)))
for kc in (1, 2, 3):
    print('  |C|%s%d: rows 1/2/3 = %s' % ('=' if kc < 3 else '>=', kc, ' / '.join(str(tot.get((kc, r), 0)) for r in (1, 2, 3))),
          '' if not any(tot.get((kc, r), 0) for r in range(4, p + 1)) else 'MORE THAN 3 ROWS')
print('  mismatches: %d' % totbad)
