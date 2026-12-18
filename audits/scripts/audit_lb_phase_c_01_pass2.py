#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md.
  1. LB11, lift part (untested in pass 1): random G-invariant lifts H of Q_p in
     Lambda^2(Lambda^2 V), p = 3, 5, 7.  H = one of the three monomial lifts
     + orbit sums of random elements of ker(mu).  Checked on each H:
     mu(H) = Q_p, g.H = H for both generators of G, the three cross blocks
     T_12, T_13, T_14 sum to Q_p, r_12 + r_13 + r_14 >= p^2, each r <= rank(H),
     3 rank(H) >= p^2.  Control of the checker only (non-invariant lifts are detected).
  2. LB08: the three flattening ranks for m = 18, 24 (pass 1: m = 6, 12).
Run: python3 audits/scripts/audit_lb_phase_c_01_pass2.py      (about 1 min)
"""
import random, itertools
random.seed(275)

def rank(rows):
    piv = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r

def lb11(p, trials):
    nv = 4 * p
    var = lambda g, u: g * p + u % p
    grp = lambda v: v // p
    pair = lambda u, v: (min(u, v), max(u, v))          # basis element of E = Lambda^2 V
    def hp(e, f):                                       # basis element e ^ f of Lambda^2 E
        return (min(e, f), max(e, f))
    code = [(a, b, (a + b) % p, (a + 2 * b) % p) for a in range(p) for b in range(p)]
    Q = {frozenset(var(g, c[g]) for g in range(4)) for c in code}
    def act(c, H):
        sh = lambda v: var(grp(v), v % p + c[grp(v)])
        R = set()
        for e, f in H:
            R ^= {hp(pair(sh(e[0]), sh(e[1])), pair(sh(f[0]), sh(f[1])))}
        return R
    def mu(H):
        R = set()
        for e, f in H:
            if not set(e) & set(f): R ^= {frozenset(e + f)}
        return R
    def orbit_sum(K):
        R = set()
        for c in code: R ^= act(c, K)
        return R
    def base(kind):                                     # the three monomial lifts
        H = set()
        for c in code:
            v = [var(g, c[g]) for g in range(4)]
            i, j = kind
            k, l = [g for g in range(4) if g not in kind]
            H ^= {hp(pair(v[i], v[j]), pair(v[k], v[l]))}
        return H
    def rand_kernel():
        r = random.random()
        if r < 0.5:      # one variable in each group, two pairings of the same monomial
            v = [var(g, random.randrange(p)) for g in range(4)]
        elif r < 0.8:    # any four distinct variables
            v = random.sample(range(nv), 4)
        else:            # a product that vanishes: common variable
            a, b, c = random.sample(range(nv), 3)
            return {hp(pair(a, b), pair(a, c))}
        prs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
        (s, t), (s2, t2) = random.sample(prs, 2)
        return {hp(pair(v[s[0]], v[s[1]]), pair(v[t[0]], v[t[1]]))} ^ {hp(pair(v[s2[0]], v[s2[1]]), pair(v[t2[0]], v[t2[1]]))}
    E = [pair(u, v) for u in range(nv) for v in range(u + 1, nv)]
    ie = {e: i for i, e in enumerate(E)}
    def rankH(H):
        rows = [0] * len(E)
        for e, f in H:
            rows[ie[e]] ^= 1 << ie[f]; rows[ie[f]] ^= 1 << ie[e]
        return rank(rows)
    def blocks(H):
        """T_12, T_13, T_14 as dicts row -> column bitmask, plus their sum as a set of monomials."""
        res = []; tot = set()
        for k in (1, 2, 3):
            rows = {}
            for e, f in H:
                ge, gf = tuple(map(grp, e)), tuple(map(grp, f))
                if gf == (0, k): e, f, ge, gf = f, e, gf, ge
                if ge == (0, k) and len(set(ge + gf)) == 4:
                    rows[e] = rows.get(e, 0) ^ (1 << ie[f]); tot ^= {frozenset(e + f)}
            res.append(rank(rows.values()))
        return res, tot
    gens = [code[1], code[p]]                            # (0,1,1,2) and (1,0,1,1)
    stats = []; ok = True
    for tr in range(trials):
        H = base([(0, 1), (0, 2), (0, 3)][tr % 3])
        for _ in range(random.randrange(0, 7)):
            H ^= orbit_sum(rand_kernel())
        inv = all(act(c, H) == H for c in gens)
        r, tot = blocks(H); rH = rankH(H)
        good = mu(H) == Q and inv and tot == Q and sum(r) >= p * p and max(r) <= rH and 3 * rH >= p * p
        ok &= good
        stats.append((sum(r), rH))
    print(f"LB11 lift part, p = {p}: {sum(1 for _ in stats)} random invariant lifts, all checks {'pass' if ok else 'FAIL'}; "
          f"block rank sum min {min(s for s, _ in stats)} max {max(s for s, _ in stats)} (bound p^2 = {p*p}); "
          f"rank(H) min {min(h for _, h in stats)} max {max(h for _, h in stats)} (bound p^2/3 = {p*p/3:.2f})")
    # control of the checker only: a lift with one kernel element that is NOT orbit-summed must be
    # reported as non-invariant.  (No control with block rank sum < p^2 is available: for arbitrary
    # lifts that would be a statement about unrestricted balanced partition rank, which is open.)
    det = 0
    for _ in range(20):
        K = rand_kernel()
        if orbit_sum(K) != K and not all(act(c, K) == K for c in gens):
            det += not all(act(c, base((0, 1)) ^ K) == base((0, 1)) ^ K for c in gens)
        else: det += 1
    print(f"   checker control: non-invariant lifts detected {det} of 20")
    return ok and det == 20

def lb08(m):
    blk = [[0, 0, 1], [1, 0, 1], [0, 1, 0]]
    M = [[blk[i % 3][j % 3] if i // 3 == j // 3 else 0 for j in range(m)] for i in range(m)]
    T = lambda i, j, k, l: (i == j and k == l) ^ (i == k and M[j][l])
    R = range(m)
    r1 = rank([sum(1 << (k * m + l) for k in R for l in R if T(i, j, k, l)) for i in R for j in R])
    r2 = rank([sum(1 << (j * m + l) for j in R for l in R if T(i, j, k, l)) for i in R for k in R])
    r3 = rank([sum(1 << (j * m + k) for j in R for k in R if T(i, j, k, l)) for i in R for l in R])
    print(f"LB08, m = {m}: flattening ranks ({r1}, {r2}, {r3}), m^2 = {m*m}")
    return r1 == r2 == r3 == m * m

ok = lb11(3, 300)
ok &= lb11(5, 120)
ok &= lb11(7, 30)
ok &= lb08(18)
ok &= lb08(24)
print("ALL PASS" if ok else "FAILURE")
