#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 40 to 43
(R053 to R056: one orbit product, P' = m0 a cross monomial, |P| <= 3).
Independent of r398.py to r404.py.  Python 3 standard library only.

The row criterion is applied literally (section 1): row a is covered iff the
orbit class of y_0 z_a w_a lies in the F2-span of the vectors Tr(t m0) and
Tr(t P), t running through the 3p variables of W.  No graph criterion, no
line picture, no support lemma is used.

usage: audit_r034_claude_sec40_43.py p [lam ...] [full]
  'full': m0 runs through all 3p monomials y0 z_a, y0 w_b, z0 w_b (classes
  under g only); otherwise through y0z0, y0w0, z0w0 (classes under g and the
  row translation a -> a + s of section 14).
"""
import sys, itertools
from collections import Counter, defaultdict

def run(p, lam, full=False):
    sh = (1, 1, lam % p)
    var = lambda G, i: G * p + i % p
    def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
    cid = {}
    def canon(vs):
        best = min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
        return cid.setdefault(best, len(cid))
    monos = [(var(G, i), var(H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
    V = range(3 * p)
    cls = {m: [None if t in m else canon(m + (t,)) for t in V] for m in monos}
    rows = {canon((var(0, 0), var(1, a), var(2, a))): a for a in range(p)}
    def typ(m): return (m[0] // p, m[1] // p)
    def covered(m0, P):
        G = set(c for c in cls[m0] if c is not None)
        basis = {}
        for t in V:
            v = set()
            for m in P:
                c = cls[m][t]
                if c is not None and c not in G: v ^= {c}
            while v:
                h = min(v)
                if h in basis: v ^= basis[h]
                else: basis[h] = v; break
        out = set()
        for r, a in rows.items():
            if r in G: out.add(a); continue
            v = {r}
            while v:
                h = min(v)
                if h in basis: v ^= basis[h]
                else: break
            if not v: out.add(a)
        return frozenset(out)
    if full: reps = [(var(0, 0), var(1, a)) for a in range(p)] + [(var(0, 0), var(2, a)) for a in range(p)] + [(var(1, 0), var(2, a)) for a in range(p)]
    else: reps = [(var(0, 0), var(1, 0)), (var(0, 0), var(2, 0)), (var(1, 0), var(2, 0))]
    st = defaultdict(Counter); kindmax = defaultdict(int); other_valid = 0; hered_bad = 0; threepair_bad = 0; ex3 = None
    for m0 in reps:
        S = [m for m in monos if set(m) & set(m0)]
        qc = defaultdict(list)
        for m in monos:
            if not set(m) & set(m0): qc[canon(m + m0)].append(m)
        pairs = [pr for L in qc.values() for pr in itertools.combinations(L, 2)]
        # the validity statement of section 40: Tr(P m0) = 0 iff sharing monomials + pairs of equal quartic class
        # (three or one non-sharing monomials cannot cancel: single classes); nothing to test beyond listing.
        memo = {}
        def cov(P):
            k = frozenset(P)
            if k not in memo: memo[k] = covered(m0, P)
            return memo[k]
        u0, v0 = m0; UV = typ(m0)
        def kind(m):
            if m == m0: return '0'
            if typ(m) == UV: return 'a' if u0 in m else 'b'
            return 'c' if u0 in m else 'd'
        for m in S: st['s=1'][len(cov((m,)))] += 1
        for P in itertools.combinations(S, 2):
            n = len(cov(P)); st['s=2 share2'][n] += 1
            if n == 3 and ex3 is None: ex3 = (m0, P, sorted(cov(P)))
        for P in pairs: st['s=2 pair'][len(cov(P))] += 1
        for P in itertools.combinations(S, 3):
            R = cov(P); n = len(R); st['s=3 share3'][n] += 1
            ks = ''.join(sorted(kind(m) for m in P)); kindmax[ks] = max(kindmax[ks], n)
            if n >= 2:
                subs = [cov(Q) for k in (1, 2) for Q in itertools.combinations(P, k)]
                if not any(R <= Rs for Rs in subs): hered_bad += 1
                if n == 3 and not any(len(cov(Q)) == 3 for Q in itertools.combinations(P, 2)): threepair_bad += 1
        for m in S:
            for a, b in pairs: st['s=3 share1+pair'][len(cov((m, a, b)))] += 1
    return st, kindmax, hered_bad, threepair_bad, ex3

if __name__ == '__main__':
    args = sys.argv[1:]; full = 'full' in args; args = [a for a in args if a != 'full']
    p = int(args[0]); lams = [int(a) for a in args[1:]] or list(range(2, p))
    harm = {2 % p, (p + 1) // 2, p - 1}
    def name(v):
        G = 'yzw'[v // p]; return G + str(v % p)
    for lam in lams:
        st, km, hb, tb, ex3 = run(p, lam, full)
        print('p %d lambda %d%s%s' % (p, lam, ' (harmonic)' if lam in harm else '', ' [m0: all 3p]' if full else ''))
        for k in ('s=1', 's=2 share2', 's=2 pair', 's=3 share3', 's=3 share1+pair'):
            print('    %-16s rows -> number of products: %s' % (k, dict(sorted(st[k].items()))))
        print('    share3 maxima by kinds (a,b: type of m0 through u0 / v0; c,d: other type through u0 / v0; 0 = m0 itself):', dict(sorted(km.items())))
        print('    share3 products with >= 2 rows not hereditary:', hb, '| three-row share3 products without a three-row pair:', tb)
        if ex3: print('    example of three rows with |P| = 2: m0 =', ''.join(map(name, ex3[0])), 'P =', ' + '.join(''.join(map(name, m)) for m in ex3[1]), 'rows', ex3[2])
        mx = max(n for c in st.values() for n in c)
        assert mx <= 3 and (mx <= 2 or lam in harm), 'BOUND VIOLATED'
        assert max(st['s=3 share1+pair'] or [0]) <= 2 and max(st['s=2 pair'] or [0]) <= 1
