#!/usr/bin/env python3
"""Audit run 130: independent checks for proofs/S6_CHAIN_CLAUDE.md (Sections 5 to 9) and
MILESTONE_B_FILTERS_CLAUDE.md Sections 462 to 464.  Python 3 standard library only.
Reusable: det6(rows) determinant over F2 of six 6-bit rows; rank(rows); E[i] = unit vectors;
mu(i,k1,j,k,v,w); selection_bound(n,beta,p)."""
import random, itertools, math
random.seed(130)
E = [1 << i for i in range(6)]
S5MASK = 0b111110

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def det6(rows):
    return 1 if rank(rows) == 6 else 0

def dot(a, b):
    return bin(a & b).count('1') & 1

# A1: composed Laplace expansion 6.1 to 6.4
bad = nz = 0
for _ in range(300):
    had, hag, hbc, hbg, v, w = [random.randrange(64) for _ in range(6)]
    lhs = det6([had, hag, hbc, hbg, v, w])
    rhs = 0
    for k in range(6):
        if not hbg >> k & 1: continue
        for k1 in range(6):
            if not hag >> k1 & 1: continue
            for j in range(6):
                if not hbc >> j & 1: continue
                for i in range(6):
                    if had >> i & 1:
                        rhs ^= det6([E[i], E[k1], E[j], E[k], v, w])
    bad += lhs != rhs; nz += lhs
print("A1 composed Laplace (6.1-6.4): 300 random, mismatches", bad, "; nonzero K:", nz)

# A2: TYPE lemma, exhaustive; and the scope of 'dropping' indices outside C1
bad = 0; cnt_pos = 0
for v in range(64):
    for w in range(64):
        vs, ws = v & S5MASK, w & S5MASK
        indep = vs != 0 and ws != 0 and vs != ws
        some = any(det6([E[i], E[k1], E[j], E[0], v, w])
                   for i in range(6) for k1 in range(6) for j in range(6))
        if some != indep: bad += 1
        cnt_pos += some
        # for each k1 the matrix M_vw[j,i]; existence of k1 with M != 0 is 'some'
print("A2 TYPE lemma (k = 0): 4096 pairs, mismatches", bad, "; pairs with a nonzero mu:", cnt_pos, "(expected 64*... = 4*31*30 =", 4*31*30, ")")
ex = None
for k in range(1, 6):
    for v in (0, 1):   # v restricted to S5 is zero
        for w in range(64):
            for i, k1, j in itertools.product(range(6), repeat=3):
                if det6([E[i], E[k1], E[j], E[k], v, w]):
                    ex = (k, v, w, i, k1, j); break
            if ex: break
        if ex: break
    if ex: break
print("A2b cofactor with k != 0 and v|S5 = 0 that is nonzero (k, v, w, i, k1, j):", ex)
z = sum(det6([random.randrange(64), E[k1], random.randrange(64), E[0], v, random.randrange(64)])
        for v in (0, 1) for k1 in range(6) for _ in range(500))
print("A2c omega_(0,k1) with v|S5 = 0: 6000 random, nonzero:", z)

# A3: Kronecker block: rank Theta_a^{k1} >= rank G_R[I_a, J]
bad = 0; tot = 0; minr = 99
for _ in range(200):
    nc = nd = 6
    types = random.sample(range(1, 32), 2)
    v0, w0 = (types[0] << 1) | random.randrange(2), (types[1] << 1) | random.randrange(2)
    vc = [v0 if c < 4 else random.randrange(64) for c in range(nc)]
    wd = [w0 if d < 4 else random.randrange(64) for d in range(nd)]
    G = [[random.randrange(2) for _ in range(nd)] for _ in range(nc)]
    x = [random.randrange(2) for _ in range(nc)]
    k1s = [k1 for k1 in range(6) if any(det6([E[i], E[k1], E[j], E[0], v0, w0]) for i in range(6) for j in range(6))]
    k1 = k1s[0]
    rows = []
    for c in range(nc):
        for j in range(6):
            r = 0
            for d in range(nd):
                for i in range(6):
                    if x[c] and G[c][d] and det6([E[i], E[k1], E[j], E[0], vc[c], wd[d]]):
                        r |= 1 << (6 * d + i)
            rows.append(r)
    I = [c for c in range(4) if x[c]]
    sub = [sum(G[c][d] << d for d in range(4)) for c in I]
    rs = rank(sub); rt = rank(rows)
    bad += rt < rs; tot += rs > 0; minr = min(minr, rt - rs)
    # also: row (a,k1) as a function of h(a,.) is Theta h
    h = [random.randrange(64) for _ in range(nd)]
    hv = sum(h[d] << (6 * d) for d in range(nd))
    for c in range(nc):
        for j in range(6):
            direct = 0
            for d in range(nd):
                if x[c] and G[c][d]:
                    direct ^= det6([h[d], E[k1], E[j], E[0], vc[c], wd[d]])
            if direct != dot(rows[6 * c + j], hv): bad += 1
print("A3 Kronecker block (7.5): 200 instances, violations", bad, "; instances with rank G[I,J] > 0:", tot, "; min(rank Theta - rank G[I,J]) =", minr)

# A4: RANK-CODE SELECTION with Bernoulli(p), exhaustive over outcomes, n = 8
def selection_bound(n, beta, p):
    mx = max(p, 1 - p)
    return sum(math.comb(n, j) * mx ** (n - j) for j in range(n) if j < beta * n)
viol = 0; active = 0
for _ in range(60):
    n = 8
    fam = [[random.randrange(64) if random.random() < 0.6 else 0 for _ in range(6)] for _ in range(n)]
    rk = {}
    for g in range(1 << n):
        rows = [0] * 6
        for c in range(n):
            if g >> c & 1:
                rows = [a ^ b for a, b in zip(rows, fam[c])]
        rk[g] = rank(rows)
    for beta in (0.25, 0.375, 0.45):
        for r in (1, 2, 3):
            if all(rk[g] >= 2 * r for g in range(1 << n) if bin(g).count('1') >= beta * n):
                for p in (0.5, 0.3, 0.1):
                    pl = sum(p ** bin(g).count('1') * (1 - p) ** (n - bin(g).count('1')) for g in range(1 << n) if rk[g] < r)
                    active += 1
                    if pl > selection_bound(n, beta, p) + 1e-12: viol += 1
print("A4 RANK-CODE SELECTION (462.1), Bernoulli(p): cases with the code property:", active, "; violations of the bound:", viol)

# A5: constants of Section 9
H = lambda t: 0 if t in (0, 1) else -t * math.log2(t) - (1 - t) * math.log2(1 - t)
rho = 1 / 8
for eps in (rho / 24.001, rho / 30, rho / 40, rho / 60):
    print("A5 rho = 1/8, eps = rho/%.0f: H(2 eps) + 12 eps = %.4f  (needs < rho = %.4f): %s"
          % (rho / eps, H(2 * eps) + 12 * eps, rho, "ok" if H(2 * eps) + 12 * eps < rho else "FAILS"))
for rho in (1e-2, 1e-3, 1e-4, 1e-5):
    eps = rho / 24
    while H(2 * eps) + 12 * eps >= rho: eps /= 1.01
    print("A5 rho = %g: largest admissible eps about rho/%.0f" % (rho, rho / eps))
print("A5 H(0.15) - 0.85 = %.4f ; H(0.1) - 0.9 = %.4f ; H(0.07) - 0.93 = %.4f" % (H(.15) - .85, H(.1) - .9, H(.07) - .93))
print("A5 type margin, delta typical (|D1 and delta| ~ |D1|/2): 0.15/2 - 1.1/62 = %.4f ; delta only non-light (|D1|/4): 0.15/4 - 1.1/31 = %.4f"
      % (0.15 / 2 - 1.1 / 62, 0.15 / 4 - 1.1 / 31))
print("A5 0.07: 0.07/2 - 1.1/62 = %.4f (F334: with half of D1 the value 0.07 leaves %.4f, positive but against 2(1.1)/31 = %.4f)" % (0.07/2 - 1.1/62, 0.07/2 - 1.1/62, 2.2/31))
