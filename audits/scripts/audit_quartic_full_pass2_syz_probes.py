#!/usr/bin/env python3
"""Second AI audit, run 340 (2026-12-21): papers/quartic_strength_hardness_full.tex, pass 2.
Written from the statements only (Python 3 standard library).

(A) Lemma 4.2 (explicit probes): for every nonzero c in F_p^k the form sum_i c_i B_i,
    B_i = sum_{j<l'} u_j v_{j+i-1}, has rank exactly 2 l' (rank of the full symmetric matrix,
    computed by elimination, not through the block argument of the proof).
(B) Lemma 6.4 (linear syzygy), in the sharper form that its proof gives: if H_1..H_d are
    independent quadrics and sum_j H_j w_j = 0 with linear forms w_j not all 0, then some nonzero
    combination of the H_j has rank <= 2(d-1).  Exhaustive for d = 2, n = 3 over F_3 (all pairs
    with H_1 normalised), sampled for d = 2, 3 with n = 5, 6, with planted syzygies as controls.
"""
import itertools, random, sys
random.seed(340)

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
        if rk == len(rows): break
    return rk

# ---------- (A) probes
def probes_test(p, lp, k):
    nv = lp + lp + k - 1            # u_0..u_{lp-1}, v_0..v_{lp+k-2}
    inv2 = pow(2, p - 2, p)
    bad = 0; cnt = 0
    for c in itertools.product(range(p), repeat=k):
        if not any(c): continue
        M = [[0] * nv for _ in range(nv)]
        for i in range(1, k + 1):
            for j in range(lp):
                a, b = j, lp + j + i - 1
                M[a][b] = (M[a][b] + c[i - 1] * inv2) % p
                M[b][a] = (M[b][a] + c[i - 1] * inv2) % p
        cnt += 1
        if rank_mod(M, p) != 2 * lp: bad += 1
    return cnt, bad

print("(A) Lemma 4.2, rank of every nonzero combination of the probes")
for p, lp, k in [(3,1,1),(3,1,4),(3,2,3),(3,3,4),(3,4,5),(3,5,3),(5,2,3),(5,3,4),(5,4,2),(7,3,3)]:
    cnt, bad = probes_test(p, lp, k)
    print("  p=%d l'=%d k=%d: %d combinations, rank != 2l' in %d" % (p, lp, k, cnt, bad))
    assert bad == 0

# ---------- (B) linear syzygies
def monos(n, d):
    return list(itertools.combinations_with_replacement(range(n), d))

def quad_matrix(q, n, p, m2):
    inv2 = pow(2, p - 2, p)
    M = [[0] * n for _ in range(n)]
    for (a, b), c in zip(m2, q):
        if a == b: M[a][a] = c % p
        else:
            M[a][b] = M[b][a] = c * inv2 % p
    return M

def syz_dim(Hs, n, p, m2, idx3):
    # unknowns: coefficients of w_j (d*n); equations: cubic monomials
    d = len(Hs)
    rows = [[0] * (d * n) for _ in range(len(idx3))]
    for j, H in enumerate(Hs):
        for (a, b), c in zip(m2, H):
            if c % p == 0: continue
            for x in range(n):
                r = idx3[tuple(sorted((a, b, x)))]
                rows[r][j * n + x] = (rows[r][j * n + x] + c) % p
    return d * n - rank_mod(rows, p)

def min_rank_comb(Hs, n, p, m2):
    d = len(Hs); best = n + 1
    for c in itertools.product(range(p), repeat=d):
        if not any(c): continue
        q = [sum(ci * H[t] for ci, H in zip(c, Hs)) % p for t in range(len(m2))]
        if not any(q): return 0     # dependent
        best = min(best, rank_mod(quad_matrix(q, n, p, m2), p))
    return best

def lin_mul(l1, l2, n, p, m2i):
    q = [0] * len(m2i)
    for a in range(n):
        for b in range(n):
            t = m2i[tuple(sorted((a, b)))]
            q[t] = (q[t] + l1[a] * l2[b]) % p
    return q

print("(B) Lemma 6.4: a nonzero linear syzygy forces a nonzero combination of rank <= 2(d-1)")
p = 3; n = 3; d = 2
m2 = monos(n, 2); m2i = {m: i for i, m in enumerate(m2)}
idx3 = {m: i for i, m in enumerate(monos(n, 3))}
tot = withsyz = viol = 0; hist = {}
allq = list(itertools.product(range(p), repeat=len(m2)))
for H1 in allq:
    nz = next((x for x in H1 if x), None)
    if nz != 1: continue
    for H2 in allq:
        if not any(H2): continue
        mr = None
        sd = syz_dim([H1, H2], n, p, m2, idx3)
        tot += 1
        if sd > 0:
            mr = min_rank_comb([H1, H2], n, p, m2)
            if mr == 0: continue    # dependent pair: outside the hypothesis
            withsyz += 1
            hist[mr] = hist.get(mr, 0) + 1
            if mr > 2 * (d - 1): viol += 1
print("  exhaustive p=3 n=3 d=2: %d pairs (H_1 normalised), independent pairs with a syzygy: %d,"
      " min rank of a combination there: %s, violations: %d" % (tot, withsyz, sorted(hist.items()), viol))
assert viol == 0

def rand_lin(n, p): return [random.randrange(p) for _ in range(n)]
for (p, n, d, trials) in [(3, 5, 2, 400), (3, 6, 3, 200), (5, 5, 2, 200), (5, 6, 3, 100)]:
    m2 = monos(n, 2); m2i = {m: i for i, m in enumerate(m2)}
    idx3 = {m: i for i, m in enumerate(monos(n, 3))}
    # random tuples
    r_syz = r_viol = r_high = 0
    for _ in range(trials):
        Hs = [[random.randrange(p) for _ in m2] for _ in range(d)]
        mr = min_rank_comb(Hs, n, p, m2)
        if mr == 0: continue
        sd = syz_dim(Hs, n, p, m2, idx3)
        if mr > 2 * (d - 1):
            r_high += 1
            if sd > 0: r_viol += 1
        if sd > 0: r_syz += 1
    # planted: H_k = sum_m s_m l_{km}, l antisymmetric, s_1..s_d independent linear forms
    pl = pl_ok = 0
    for _ in range(trials // 4):
        s = [rand_lin(n, p) for _ in range(d)]
        if rank_mod(s, p) < d: continue
        l = [[None] * d for _ in range(d)]
        for a in range(d):
            for b in range(a + 1, d):
                l[a][b] = rand_lin(n, p); l[b][a] = [(-x) % p for x in l[a][b]]
        Hs = []
        for kk in range(d):
            q = [0] * len(m2)
            for mm in range(d):
                if mm == kk: continue
                t = lin_mul(s[mm], l[kk][mm], n, p, m2i)
                q = [(x + y) % p for x, y in zip(q, t)]
            Hs.append(q)
        mr = min_rank_comb(Hs, n, p, m2)
        if mr == 0: continue
        pl += 1
        sd = syz_dim(Hs, n, p, m2, idx3)
        if sd > 0 and mr <= 2 * (d - 1): pl_ok += 1
    print("  p=%d n=%d d=%d: random tuples with all combinations of rank > 2(d-1): %d, of these with a"
          " syzygy: %d (random tuples with a syzygy: %d); planted syzygies: %d, detected with min rank <= 2(d-1): %d"
          % (p, n, d, r_high, r_viol, r_syz, pl, pl_ok))
    assert r_viol == 0 and pl == pl_ok and pl > 0
print("ALL OK")
