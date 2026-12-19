#!/usr/bin/env python3
r"""Auditor program, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 62 to 66 (run 289).
Written from the statements; shares no code with audit_r034_claude_sec62_66.{c,py} (pass 1) or with
the author's r424 to r426.

    python3 audit_r034_claude_sec62_66_pass2.py MODE p lam [arg]

Variables v = G p + i (G = 0, 1, 2 for y, z, w); g shifts i by (1, 1, lam).  P' = m0 is one of
y0 z0, y0 w0, z0 w0 (all three are run).  Generators: E_t = sum over m in P of [t m] (t any variable,
term absent if t divides m) and the grounds [t m0].  A row [y0 z_a w_a] is covered iff it lies in
the span.  Vectors are Python integers (bit = cubic class); grounded classes are masked out.

MODE A   R060, exact form derived by the auditor: for P of type UV (arbitrary, Tr not needed) the
         number of rows is 1 + [exactly one line L* != l(m0) carries monomials of P and
         sigma_L* is a unit of F2[x]/(x^p - 1)] (unit <=> gcd(sigma, x^p - 1) = 1).
         Exhaustive for |P| <= arg (default 3), then random P on few lines.
MODE B   data of section 66 (r426): all P of 2 or 3 sharing monomials, three-row products by kinds.
MODE C   all P of at most arg (default 3) sharing monomials: R061(a), R061(b), R062, Lemma of 66,
         and the dimension of the space of T in U \ {u0} whose combination has no U^2 W class
         (0 if Gamma_W is neither empty nor W, (p-1)/2 if Gamma_W = W, p-1 if empty); same for V.
MODE D   random large P (arg trials, default 2000) of three shapes: generic sharing monomials with
         a pair g^(+-f) m0 half of the time (r425); Gamma_W = W; Gamma_W = Delta_W = W.  Same
         assertions as MODE C; the reduction (deleting the pair does not change the rows).
"""
import sys, random
from itertools import combinations
MODE = sys.argv[1]; p = int(sys.argv[2]); lam = int(sys.argv[3]) % p
ARG = int(sys.argv[4]) if len(sys.argv) > 4 else None
assert lam not in (0, 1) and p % 2 == 1
n = 3 * p; sh = (1, 1, lam)
def tr(v, j): G, i = divmod(v, p); return G * p + (i + j * sh[G]) % p
cls = {}; prof = []
for a in range(n):
    for b in range(a + 1, n):
        for c in range(b + 1, n):
            if (a, b, c) in cls: continue
            k = len(prof); prof.append(tuple(sorted((a // p, b // p, c // p))))
            for j in range(p): cls[tuple(sorted((tr(a, j), tr(b, j), tr(c, j))))] = k
def C3(a, b, c): return cls[tuple(sorted((a, b, c)))]
ROWS = [C3(0, p + a, 2 * p + a) for a in range(p)]; assert len(set(ROWS)) == p
YZW = sum(1 << k for k in range(len(prof)) if prof[k] == (0, 1, 2))
monos = [(a, b) for a in range(n) for b in range(a + 1, n) if a // p != b // p]
ct = {m: [0 if t in m else 1 << C3(t, m[0], m[1]) for t in range(n)] for m in monos}
def mono(a, b): return (a, b) if a < b else (b, a)

def rows_of(P, m0, want_gens=False):
    """number of covered rows; grounds masked out."""
    gmask = 0
    for x in ct[m0]: gmask |= x
    keep = ~gmask
    gens = []
    for t in range(n):
        v = 0
        for m in P: v ^= ct[m][t]
        gens.append(v & keep)
    basis = {}
    for v in gens:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    cnt = 0
    for r in ROWS:
        v = (1 << r) & keep
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: break
        if not v: cnt += 1
    return (cnt, gens, keep) if want_gens else cnt

def rank(vs):
    basis = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; r += 1; break
    return r

def pgcd(a, b):
    while b:
        while a and a.bit_length() >= b.bit_length(): a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a

TYPES = [(0, 1, 2), (0, 2, 1), (1, 2, 0)]          # (U, V, W) with m0 = u0 v0

def setting(ty):
    U, V, W = ty
    u0, v0 = U * p, V * p; m0 = mono(u0, v0)
    al = [mono(u0, V * p + i) for i in range(1, p)]
    be = [mono(U * p + i, v0) for i in range(1, p)]
    ga = [mono(u0, W * p + i) for i in range(p)]
    de = [mono(v0, W * p + i) for i in range(p)]
    kind = {}
    for m in al: kind[m] = 'a'
    for m in be: kind[m] = 'b'
    for m in ga: kind[m] = 'c'
    for m in de: kind[m] = 'd'
    return U, V, W, u0, v0, m0, al, be, ga, de, kind

def profile_mask(pr): return sum(1 << k for k in range(len(prof)) if prof[k] == pr)

def check(P, S, stats, masks):
    """assertions of sections 63, 64, 66 on a sum P of sharing monomials."""
    U, V, W, u0, v0, m0, al, be, ga, de, kind = S
    r, gens, keep = rows_of(P, m0, True)
    ks = [kind[m] for m in P]
    nG, nD, nAB = ks.count('c'), ks.count('d'), ks.count('a') + ks.count('b')
    assert r >= 1                                           # d(m0)
    assert r <= 3, ('R062', P)
    if nG and nD:
        assert r <= 2, ('R061a', P); key = 'R061(a)'
        if nG == p or nD == p: assert r == 1, ('R061a full', P); key = 'R061(a) full W-set'
    elif nG == 0 and nD == 0:
        assert r <= 2, ('R060', P); key = 'R060 (sharing only)'
    else:
        k = nG + nD
        if nAB == 0:
            assert r == 1 if k >= 2 else r <= 2, ('R061b', P)   # k = 1: 2 rows unless the row of the line is grounded
            key = 'R061(b), |P| = %s' % (1 if k == 1 else '>=2')
            stats.setdefault(key, [0, 0, 0, 0])[r] += 1
        if k >= 3: assert r <= 2, ('Lemma 66', P)
        key = 'one of Gamma, Delta empty, |.| = %s' % (k if k < 3 else '>=3')
    stats.setdefault(key, [0, 0, 0, 0])[r] += 1
    # corrected "Groups U, V" criterion as a dimension count
    for grp, other, cnt in ((U, W, nG), (V, W, nD)):
        pm = masks[tuple(sorted((grp, grp, other)))]
        d = (p - 1) - rank([gens[grp * p + i] & pm for i in range(1, p)])
        assert d == (p - 1 if cnt == 0 else (p - 1) // 2 if cnt == p else 0), ('U/V criterion', P, d)
    return r

if MODE == 'A':
    K = ARG or 3; tot = 0; two = 0
    for ty in TYPES:
        U, V, W = ty; m0 = mono(U * p, V * p)
        uv = [mono(U * p + a, V * p + b) for a in range(p) for b in range(p)]
        sU, sV = sh[U], sh[V]
        def predict(P):
            lines = {}
            for m in P:
                a, b = (m[0] - U * p, m[1] - V * p) if m[0] // p == U else (m[1] - U * p, m[0] - V * p)
                key = (b * sU - a * sV) % p
                lines[key] = lines.get(key, 0) ^ (1 << a)
            lines.pop(0, None)                      # the line of m0
            assert all(lines.values())              # sigma_L != 0
            if len(lines) != 1: return 1
            (s,) = lines.values()
            return 2 if pgcd((1 << p) | 1, s) == 1 else 1
        def one(P):
            global tot, two
            r = rows_of(P, m0); assert r == predict(P), (ty, P, r); tot += 1; two += (r == 2)
        for k in range(1, K + 1):
            for P in combinations(uv, k): one(P)
        rnd = random.Random(1)
        for _ in range(3000):                       # P on one or two lines, any size
            P = set()
            for b0 in rnd.sample(range(1, p), rnd.choice((1, 1, 1, 2))):
                for a in rnd.sample(range(p), rnd.randint(1, p)):
                    P.add(mono(U * p + a, V * p + (b0 * pow(sU, p - 2, p) + a * sV * pow(sU, p - 2, p)) % p))
            if rnd.random() < .5: P |= set(mono(U * p + (f * sU) % p, V * p + (f * sV) % p) for f in rnd.sample(range(p), 2))
            one(tuple(P))
    print('MODE A p=%d lam=%d: %d sums P (three types), predicted = computed rows in all; two rows in %d' % (p, lam, tot, two))

elif MODE == 'B':
    S = setting(TYPES[0]); U, V, W, u0, v0, m0, al, be, ga, de, kind = S
    sharing = al + be + ga + de; assert len(sharing) == 4 * p - 2
    hist = {}; three = {}; ex = None
    pair3 = set()
    for P in combinations(sharing, 2):
        r = rows_of(P, m0); hist[(2, r)] = hist.get((2, r), 0) + 1
        if r == 3:
            pair3.add(P); k = ''.join(sorted(kind[m] for m in P)); three[k] = three.get(k, 0) + 1
    for P in combinations(sharing, 3):
        r = rows_of(P, m0); hist[(3, r)] = hist.get((3, r), 0) + 1
        if r == 3:
            k = ''.join(sorted(kind[m] for m in P)); three[k] = three.get(k, 0) + 1
            assert any(q in pair3 for q in combinations(P, 2)), ('three rows without a three-row pair', P)
    print('MODE B p=%d lam=%d m0=y0z0: (|P|, rows) histogram' % (p, lam), sorted(hist.items()))
    print('  three-row products by kinds (a=alpha, b=beta, c=gamma, d=delta):', sorted(three.items()))
    P = (mono(0, 2 * p + 1), mono(1, p))
    gm = 0
    for x in ct[m0]: gm |= x
    r, gens, keep = rows_of(P, m0, True)
    print('  example P = y0 w1 + y1 z0: rows', r)

elif MODE in 'CD':
    stats_all = {}
    masks = {pr: profile_mask(pr) for pr in set(prof)}
    for ty in TYPES:
        S = setting(ty); U, V, W, u0, v0, m0, al, be, ga, de, kind = S
        sharing = al + be + ga + de; stats = {}
        if MODE == 'C':
            for k in range(1, (ARG or 3) + 1):
                for P in combinations(sharing, k): check(P, S, stats, masks)
        else:
            rnd = random.Random(7 + ty[0] + 3 * ty[1])
            for it in range(ARG or 2000):
                shape = it % 4
                if shape == 0:   P = set(rnd.sample(sharing, rnd.randint(1, 15)))
                elif shape == 1: P = set(ga) | set(rnd.sample(al + be + de, rnd.randint(0, 8)))
                elif shape == 2: P = set(ga) | set(de) | set(rnd.sample(al + be, rnd.randint(0, 8)))
                else:            # one of Gamma, Delta empty, the other small
                    P = set(rnd.sample(rnd.choice((ga, de)), rnd.randint(1, 4))) | set(rnd.sample(al + be, rnd.randint(0, 10)))
                P = tuple(P); r = check(P, S, stats, masks)
                if it % 2:      # reduction (ii), (iii): a pair g^f m0, g^-f m0 changes nothing
                    f = rnd.randint(1, p - 1)
                    pr = tuple(mono(tr(u0, e), tr(v0, e)) for e in (f, -f))
                    assert rows_of(P + pr, m0) == r, ('reduction', P, f)
        for k, v in stats.items():
            w = stats_all.setdefault(k, [0, 0, 0, 0])
            for i in range(4): w[i] += v[i]
        print('  type', ty, {k: v[1:] for k, v in sorted(stats.items())}, flush=True)
    print('MODE %s p=%d lam=%d: no violation; rows 1 / 2 / 3 per case (three types together):' % (MODE, p, lam))
    for k, v in sorted(stats_all.items()): print('   %-45s %s' % (k, ' / '.join(map(str, v[1:]))))
