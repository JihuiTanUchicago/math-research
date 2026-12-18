#!/usr/bin/env python3
"""Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 26, 27 (line picture, star lemma,
support bound).  New implementation; exhaustive in the linear form l.

Variables: (G, i), G = 0 (y), 1 (z), 2 (w), i in F_p; g: y+1, z+1, w+lam.  A cubic orbit class is computed
DIRECTLY as the least translate of the monomial.  The lemmas predict, for l in W (supports ay, az, aw) and a
sum P of pure cross monomials, the classes of Tr(l P) through invariants:
   yzw class  <-> point (d1, d2) = (j - i, k - lam i);
   other six types <-> edge (unordered pair), see the list at the start of section 27.
Test 1 (lemmas of 26 and 27): for every l (all 2^(3p) at p = 5; random at p = 7) and random P:
   direct class set of Tr(l P) == class set predicted from the placed points phi_m(alpha^{g(m)}) and the stars.
Test 2 (criterion as restated in section 27): P' = m0 one cross monomial.  For every l and every row a:
   [Tr(l P) + T_a in span(M_0), computed directly]  ==  [conditions of the star lemma on points and edges].
   Also: the classes [t m0], t a variable not in m0, are pairwise distinct (used for "arbitrary subset").
Test 3 (support bound): for P with Tr(P m0) = 0 and m0 not in P (the two exclusions of the run 22 auditor
   remark, item 5): whenever the non-yzw conditions hold for l, and a line value s carries exactly one
   monomial m of P of a kind, then s != c(m0) when the kind is that of m0, and for both supports of that kind
   leaves(star at s) subset of (other centres of that kind) + {c(m0)},  hence |alpha| <= #centres + 1.
usage: python3 audit_r034_claude_sec26_27_pass2.py [p lam nP seed]
"""
import sys, random, itertools
p = int(sys.argv[1]) if len(sys.argv) > 1 else 5
lam = int(sys.argv[2]) if len(sys.argv) > 2 else 3
nP = int(sys.argv[3]) if len(sys.argv) > 3 else 12
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
SH = (1, 1, lam)
inv = lambda a: pow(a, -1, p)

def act(m, s): return tuple(sorted((G, (i + s * SH[G]) % p) for G, i in m))
def cls(m): return min(act(m, s) for s in range(p))

# ---- invariants (section 26, 27), written from the text ----
def invariant(m):
    """m: sorted tuple of three variables. returns (type, invariant)."""
    ty = ''.join('yzw'[G] for G, _ in m)
    ys = [i for G, i in m if G == 0]; zs = [i for G, i in m if G == 1]; ws = [i for G, i in m if G == 2]
    if ty == 'yzw': return ty, ((zs[0] - ys[0]) % p, (ws[0] - lam * ys[0]) % p)
    if ty == 'yyz': return ty, frozenset((zs[0] - i) % p for i in ys)
    if ty == 'yzz': return ty, frozenset((j - ys[0]) % p for j in zs)
    if ty == 'yyw': return ty, frozenset((ws[0] - lam * i) % p for i in ys)
    if ty == 'yww': return ty, frozenset((k - lam * ys[0]) % p for k in ws)
    if ty == 'zzw': return ty, frozenset((ws[0] - lam * j) % p for j in zs)
    if ty == 'zww': return ty, frozenset((k - lam * zs[0]) % p for k in ws)
    raise ValueError(ty)

def kind(m): return ''.join('yzw'[G] for G, _ in m)      # 'yz', 'yw', 'zw'
def centre(m):
    (G1, a), (G2, b) = m
    k = kind(m)
    if k == 'yz': return (b - a) % p
    if k == 'yw': return (b - lam * a) % p
    return (b - lam * a) % p                               # zw: k - lam j

def predicted(P, al):
    """al = (ay, az, aw) supports.  returns dict type -> set (XOR) of invariants, from the lemma texts."""
    out = {t: set() for t in ('yzw', 'yyz', 'yzz', 'yyw', 'yww', 'zzw', 'zww')}
    for m in P:
        (G1, a), (G2, b) = m; k = kind(m); c = centre(m)
        if k == 'yz':
            i, j = a, b
            out['yzw'] ^= {((j - i) % p, (kk - lam * i) % p) for kk in al[2]}
            out['yyz'] ^= {frozenset((c, (j - t) % p)) for t in al[0] if t != i}
            out['yzz'] ^= {frozenset((c, (t - i) % p)) for t in al[1] if t != j}
        elif k == 'yw':
            i, kk = a, b
            out['yzw'] ^= {((j - i) % p, (kk - lam * i) % p) for j in al[1]}
            out['yyw'] ^= {frozenset((c, (kk - lam * t) % p)) for t in al[0] if t != i}
            out['yww'] ^= {frozenset((c, (t - lam * i) % p)) for t in al[2] if t != kk}
        else:
            j, kk = a, b
            out['yzw'] ^= {((j - i) % p, (kk - lam * i) % p) for i in al[0]}
            out['zzw'] ^= {frozenset((c, (kk - lam * t) % p)) for t in al[1] if t != j}
            out['zww'] ^= {frozenset((c, (t - lam * j) % p)) for t in al[2] if t != kk}
    return out

def direct(P, al):
    tot = set()
    for m in P:
        for G in range(3):
            for t in al[G]:
                v = (G, t)
                if v in m: continue
                tot ^= {cls(tuple(sorted(m + (v,))))}
    return tot

ALLV = [(G, i) for G in range(3) for i in range(p)]
CROSS = [tuple(sorted((u, v))) for u in ALLV for v in ALLV if u[0] < v[0]]
def supports(bits):
    return tuple([i for i in range(p) if bits >> (G * p + i) & 1] for G in range(3))

def all_l():
    if 3 * p <= 15: return range(1 << (3 * p))
    return [random.getrandbits(3 * p) for _ in range(4000)]

# sanity of the invariants: constant on orbits, bijective on classes of each type
classes = {}
for tri in itertools.combinations(ALLV, 3):
    if len({G for G, _ in tri}) == 1: continue
    t, iv = invariant(tri)
    c = cls(tri)
    assert classes.setdefault(c, (t, iv)) == (t, iv)
byinv = {}
for c, ti in classes.items(): assert byinv.setdefault(ti, c) == c
cnt = {}
for t, iv in byinv: cnt[t] = cnt.get(t, 0) + 1
assert cnt['yzw'] == p * p and all(cnt[t] == p * (p - 1) // 2 for t in cnt if t != 'yzw')
print('p', p, 'lambda', lam, ': invariants constant on orbits and bijective; classes per type:', cnt['yzw'], 'and', p * (p - 1) // 2)

n1 = n2 = n3 = n3b = nabs = nvalid = 0; maxslack = None; covered_hist = {}
for trial in range(nP):
    m0 = random.choice(CROSS)
    size = random.choice((1, 2, 2, 3, 3, 4))
    P = []
    mode = trial % 3      # 0: arbitrary P (validity not imposed); 1, 2: Tr(P m0) = 0 by construction
    while len(P) < size:
        if mode == 0: cand = [random.choice(CROSS)]
        elif random.random() < 0.75 or len(P) + 2 > size:
            cand = [random.choice([m for m in CROSS if set(m) & set(m0) and m != m0])]
        else:
            j = random.randrange(1, p); cand = [act(m0, j), act(m0, -j)]
        for m in cand:
            if m not in P: P.append(m)
    # validity Tr(P m0) = 0, directly
    q = set()
    for m in P:
        if not set(m) & set(m0): q ^= {min(act(tuple(sorted(m + m0)), sft) for sft in range(p))}
    valid = (not q) and (m0 not in P)
    assert valid or mode == 0
    # M_0, directly
    M0 = [cls(tuple(sorted(m0 + (v,)))) for v in ALLV if v not in m0]
    assert len(set(M0)) == len(M0) == 3 * p - 2
    M0 = set(M0); c0 = centre(m0); k0 = kind(m0)
    own = {'yz': ('yyz', 'yzz'), 'yw': ('yyw', 'yww'), 'zw': ('zzw', 'zww')}
    cents = {}
    for m in P: cents.setdefault(kind(m), []).append(centre(m))
    rows = set(); nvalid += valid
    for bits in all_l():
        al = supports(bits)
        D = direct(P, al); Pr = predicted(P, al)
        Dp = {byinv[(t, iv)] for t in Pr for iv in Pr[t]}
        assert D == Dp, ('lemma fails', P, al)
        n1 += 1
        # criterion, directly: D + T_a subset of M0
        rest = D - M0
        nonyzw_ok = all(invariant(c)[0] == 'yzw' for c in rest)
        # star-lemma conditions
        cond_edges = all((all(c0 in e for e in Pr[t]) if t in own[k0] else not Pr[t]) for t in Pr if t != 'yzw')
        assert cond_edges == nonyzw_ok, ('edge conditions', P, m0, al)
        for a in range(p):
            Ta = cls(((0, 0), (1, a), (2, a)))
            dirc = (D ^ {Ta}) <= M0
            # points off the line L(m0) must be exactly {(a,a)} (or empty if (a,a) is on L(m0) ... then XOR)
            pts = set(Pr['yzw']) ^ {(a, a)}
            def online(pt):
                d1, d2 = pt
                if k0 == 'yz': return d1 == c0
                if k0 == 'yw': return d2 == c0
                return (d2 - lam * d1) % p == c0
            lem = cond_edges and all(online(pt) for pt in pts)
            assert dirc == lem, ('criterion', P, m0, al, a)
            n2 += 1
            if dirc: rows.add(a)
        if cond_edges:
            for kd, (tA, tB) in own.items():
                cs = cents.get(kd, [])
                for m in P:
                    if kind(m) != kd or cs.count(centre(m)) != 1: continue
                    s = centre(m)
                    if kd == k0 and s == c0:
                        # star at c(m0) is absorbed completely: must not occur for valid P with m0 not in P
                        assert not valid, ('singly occupied line at c(m0) with valid P', P, m0)
                        nabs += 1; continue
                    if not valid: continue
                    for t, sup_idx in ((tA, None), (tB, None)):
                        leaves = {next(iter(e - {s})) for e in predicted([m], al)[t]}
                        allowed = (set(cs) - {s}) | ({c0} if kd == k0 else set())
                        assert leaves <= allowed, ('support bound', P, m0, al, t)
                        n3 += 1
                    # the inequality of the text, for the two supports of the kind
                    Ga, Gb = {'yz': (0, 1), 'yw': (0, 2), 'zw': (1, 2)}[kd]
                    for G in (Ga, Gb):
                        assert len(al[G]) <= len(set(cs)) + 1
                        n3b += 1
                        sl = len(set(cs)) + 1 - len(al[G])
                        maxslack = sl if maxslack is None else min(maxslack, sl)
    covered_hist[len(rows)] = covered_hist.get(len(rows), 0) + 1
    assert len(rows) <= len(P) + 1          # rows <= monomials (section 15), P' = m0 counts as one
print('  test 1 (line picture + stars == direct classes): (P, l) pairs', n1, 'failures 0')
print('  test 2 (criterion == star-lemma conditions): (P, m0, l, a) cases', n2, 'failures 0; rows covered per (P, m0):', dict(sorted(covered_hist.items())))
print('  test 3 (support bound, only for P with Tr(P m0) = 0 and m0 not in P:', nvalid, 'of', nP, 'configurations): leaf inclusions checked', n3,
      ', inequalities', n3b, ', failures 0; least slack', maxslack)
print('         invalid P with a singly occupied line at c(m0) of the kind of m0 (star absorbed, no bound):', nabs, '(P, l) cases; valid P: 0')
