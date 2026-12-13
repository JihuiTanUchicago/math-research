#!/usr/bin/env python3
"""Audit run 189: proofs/LEMMA_K_IDEAS_CLAUDE.md (K-O1 / F116, K-I1 / F117, K-I2) and
proofs/STATUS_ROUTE_B_CLAUDE.md rounds 893 to 940 (F116, F117, F123, round 931 constant 10).
Standard library only. Run: python3 audits/scripts/audit_lemma_k_ideas.py   (about 10 s)"""
import itertools, random
from fractions import Fraction

# ---------- generic support tools ----------
def is_linear(Z):
    return all(sum(x == y for x, y in zip(z, w)) <= 1 for z, w in itertools.combinations(Z, 2))

def value_degrees(Z):
    d = {}
    for z in Z:
        for t in range(3):
            d[(t, z[t])] = d.get((t, z[t]), 0) + 1
    return d

def connected(Z):
    Z = list(Z); seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for j in range(len(Z)):
            if j not in seen and any(Z[i][t] == Z[j][t] for t in range(3)):
                seen.add(j); todo.append(j)
    return len(seen) == len(Z)

def nullspace(rows, n):
    rows = [[Fraction(x) for x in r] for r in rows]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]; rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * n; v[f] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -rows[i][f]
        basis.append(v)
    return basis

def is_tight(Z):
    """exists injective u1, u2, u3 with u1(a) + u2(b) + u3(c) = 0 on Z  <=>  for every pair of
    distinct values of one coordinate the difference is not identically 0 on the solution space."""
    idx = {}
    for z in Z:
        for t in range(3): idx.setdefault((t, z[t]), len(idx))
    n = len(idx)
    rows = []
    for z in Z:
        r = [0] * n
        for t in range(3): r[idx[(t, z[t])]] = 1
        rows.append(r)
    B = nullspace(rows, n)
    for t in range(3):
        vals = [k for k in idx if k[0] == t]
        for x, y in itertools.combinations(vals, 2):
            if all(b[idx[x]] == b[idx[y]] for b in B): return False
    return True

def is_induced_matching(Z, M):
    Zs = set(Z)
    if any(len({m[t] for m in M}) < len(M) for t in range(3)): return False
    A, B, C = ({m[t] for m in M} for t in range(3))
    return all((z in M) or not (z[0] in A and z[1] in B and z[2] in C) for z in Zs)

def nu_ind(Z):
    best = 0
    for r in range(1, len(Z) + 1):
        if any(is_induced_matching(Z, M) for M in itertools.combinations(Z, r)): best = r
        else: break
    return best

# ---------- 1. K-O1 / F116: the support of <2,2,2> ----------
def E(i, j): return 2 * i + j
MM2 = [(E(i, j), E(j, k), E(k, i)) for i in range(2) for j in range(2) for k in range(2)]
deg = value_degrees(MM2)
print("1. supp <2,2,2>: cells", len(MM2), "linear", is_linear(MM2), "connected", connected(MM2),
      "tight", is_tight(MM2), "value degrees", sorted(set(deg.values())),
      "cells per first-coordinate group", sorted({deg[k] for k in deg if k[0] == 0}),
      "nu_ind", nu_ind(MM2))
# Strassen degeneration: weights a(i,j) = i^2 + 2ij - 2i, b(j,k) = j^2 + 2jk - 2j, c(k,i) = k^2 + 2ki - 2k + 1
w = {(i, j, k): (i*i + 2*i*j - 2*i) + (j*j + 2*j*k - 2*j) + (k*k + 2*k*i - 2*k + 1)
     for i in range(2) for j in range(2) for k in range(2)}
zero = [(E(i, j), E(j, k), E(k, i)) for (i, j, k), v in w.items() if v == 0]
print("   combinatorial degeneration: weights >= 0", all(v >= 0 for v in w.values()), "zero set", zero,
      "is a matching of size 3:", len(zero) == 3 and all(len({z[t] for z in zero}) == 3 for t in range(3)))
# geometric rank 3: #{(X, Y) in M_2(F_q)^2 : XY = 0} = q^4 + (q^2-1)(q+1) q^2 + (q^2-1)(q^2-q), of order q^5
for q in (2, 3, 5):
    cnt = 0
    mats = list(itertools.product(range(q), repeat=4))
    for X in mats:
        for Y in mats:
            if ((X[0]*Y[0] + X[1]*Y[2]) % q == 0 and (X[0]*Y[1] + X[1]*Y[3]) % q == 0 and
                    (X[2]*Y[0] + X[3]*Y[2]) % q == 0 and (X[2]*Y[1] + X[3]*Y[3]) % q == 0): cnt += 1
    formula = q**4 + (q*q - 1)*(q + 1)*q*q + (q*q - 1)*(q*q - q)
    print("   q =", q, "#{XY = 0} =", cnt, "formula", formula, "ratio to q^5: %.3f" % (cnt / q**5))

# ---------- 2. K-I1 / F117: monomial restrictions are exactly induced matchings ----------
rng = random.Random(189)
bad = 0; tested = 0
for trial in range(300):
    n = 3
    Z = [c for c in itertools.product(range(n), repeat=3) if rng.random() < 0.3]
    Zs = set(Z)
    for r in (2, 3):
        for a in itertools.product(range(n), repeat=r):
            for b in itertools.product(range(n), repeat=r):
                for c in itertools.product(range(n), repeat=r):
                    # rows i of A, B, C are the unit vectors e_{a_i}, e_{b_i}, e_{c_i} (scalars do not matter)
                    diag = all(((a[i], b[j], c[k]) in Zs) == (i == j == k)
                               for i in range(r) for j in range(r) for k in range(r))
                    M = [(a[i], b[i], c[i]) for i in range(r)]
                    im = all(m in Zs for m in M) and is_induced_matching(Z, M)
                    tested += 1
                    if diag != im: bad += 1
print("2. monomial restriction to <r> <=> induced matching of size r: tested", tested, "mismatches", bad)

# ---------- 3. K-I2: minors of the slice pencil S(Phi) ----------
def padd(p, q, s=1):
    out = dict(p)
    for m, c in q.items():
        out[m] = out.get(m, 0) + s * c
        if out[m] == 0: del out[m]
    return out

def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(sorted(m1 + m2)); out[m] = out.get(m, 0) + c1 * c2
            if out[m] == 0: del out[m]
    return out

def pdet(Mx):
    n = len(Mx)
    if n == 0: return {(): 1}
    out = {}
    for j in range(n):
        if not Mx[0][j]: continue
        sub = [row[:j] + row[j+1:] for row in Mx[1:]]
        out = padd(out, pmul(Mx[0][j], pdet(sub)), -1 if j % 2 else 1)
    return out

def pencil(Z):
    V = sorted({z[1] for z in Z}); U = sorted({z[2] for z in Z})
    S = [[{} for _ in U] for _ in V]
    for (p, v, u) in Z:
        S[V.index(v)][U.index(u)] = padd(S[V.index(v)][U.index(u)], {(p,): 1})
    return S, V, U

def has_cycle(Z):
    par = {}
    def find(x):
        while par.setdefault(x, x) != x: x = par[x]
        return x
    for (p, v, u) in Z:
        a, b = find(('v', v)), find(('u', u))
        if a == b: return True
        par[a] = b
    return False

def minor_stats(Z):
    S, V, U = pencil(Z)
    worst = 0; coefs = set()
    for r in range(1, min(len(V), len(U)) + 1):
        for I in itertools.combinations(range(len(V)), r):
            for J in itertools.combinations(range(len(U)), r):
                d = pdet([[S[i][j] for j in J] for i in I])
                worst = max(worst, len(d)); coefs |= {abs(c) for c in d.values()}
    return worst, coefs

def random_support(n, rng):
    cells = list(itertools.product(range(n), repeat=3)); rng.shuffle(cells)
    Z = []; deg = {}
    for z in cells:
        if any(deg.get((t, z[t]), 0) >= 2 for t in range(3)): continue
        if any(sum(x == y for x, y in zip(z, w)) >= 2 for w in Z): continue
        Z.append(z)
        for t in range(3): deg[(t, z[t])] = deg.get((t, z[t]), 0) + 1
    return Z

acyc = cyc = 0; acyc_bad = 0; cyc_max = 0; cyc_coefs = set()
for trial in range(400):
    n = rng.choice((3, 4))
    Z = random_support(n, rng)
    k = rng.randrange(3, len(Z) + 1); Z = Z[:k]
    worst, coefs = minor_stats(Z)
    if has_cycle(Z):
        cyc += 1; cyc_max = max(cyc_max, worst); cyc_coefs |= coefs
    else:
        acyc += 1
        if worst > 1 or not coefs <= {1}: acyc_bad += 1
print("3. random linear value-degree-<=2 supports: acyclic", acyc, "with a minor that is not 0 or +-monomial:",
      acyc_bad, "| cyclic", cyc, "max number of monomials in a minor", cyc_max, "abs coefficients seen", sorted(cyc_coefs))

def cycle_support(labels):
    """2m-cycle v0 u0 v1 u1 ... ; edge 2i = (v_i, u_i), edge 2i+1 = (v_{i+1}, u_i); first coordinate = label."""
    m = len(labels) // 2
    Z = []
    for i in range(m):
        Z.append((labels[2*i], i, i)); Z.append((labels[2*i + 1], (i + 1) % m, i))
    return Z

for name, labels in (("6-cycle p r q p r q", "prqprq"), ("8-cycle p q r s q p s r", "pqrsqpsr"),
                     ("4-cycle p q p q", "pqpq"), ("6-cycle with six groups", "abcdef")):
    Z = cycle_support(labels)
    S, V, U = pencil(Z)
    d = pdet(S)
    deg = value_degrees(Z)
    print("   %-26s linear %s tight %s value degrees %s nu_ind %d full minor %s" %
          (name, is_linear(Z), is_tight(Z), sorted(set(deg.values())), nu_ind(Z),
           {"".join(m): c for m, c in d.items()}))

# ---------- 4. round 931: Q <= 10 nu_ind on value-degree-two supports (greedy) ----------
worst = 0
for trial in range(300):
    Z = random_support(rng.choice((3, 4)), rng)
    worst = max(worst, len(Z) / nu_ind(Z))
print("4. max of |Z| / nu_ind over 300 random linear value-degree-<=2 supports: %.2f (greedy bound 10)" % worst)

# ---------- 5. F123: triangle ----------
print("5. W tensor: #{(x, y) in F_q^2 x F_q^2 : W(x, y, .) = 0}:", end=" ")
for q in (2, 3, 5):
    cnt = sum(1 for x0 in range(q) for x1 in range(q) for y0 in range(q) for y1 in range(q)
              if (x0*y0) % q == 0 and (x0*y1 + x1*y0) % q == 0)
    print("q=%d: %d (q^2 = %d)" % (q, cnt, q*q), end="; ")
print()
