#!/usr/bin/env python3
"""Second AI audit, run 175, second item: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 714 to 729.
t1: R161 at the pattern level, own backtracking solver of the reduced system of C712 (case zeroing, diagonal
    carrier, SDR, off-diagonal pairing) restricted to all-rank-1 cases (identity SDR, all 2^d type vectors):
    on random all-pairs linear value-degree-2 supports (not necessarily tight), for up to K randomly ordered
    solutions per (support, types): the R158 rule read at the pattern level ((1) bad cells, (2) every
    admissible choice is a PIM, (3) a choice exists); and 'an all-rank-1 solution exists <=> PIM exists'.
t2: counts of rounds 721 / 723: partial matchings of 2d cells avoiding group mates (513, 6345, 93255, 1584555),
    orders of the symmetry groups, numbers of orbits (10, 16, 29 for d = 4, 5, 6).
Usage: python3 -u audit_slice_strength_fq_r714_729.py t1 [N] | t2"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim, selections
from audit_slice_strength_fq_r708_713 import random_support, has_pim, check_r158

class Pat:
    def __init__(s, d, PB, PC): s.d, s.PB, s.PC = d, PB, PC
    def b(s, x): return tuple(s.PB[(x[1], j)] for j in range(s.d))
    def c(s, x): return tuple(s.PC[(x[2], j)] for j in range(s.d))

def solutions(Z, dims, d, types, rng, K):
    """yields up to K solutions (status dict (f, value, coordinate) -> 0/1); complete search (yields nothing iff none)"""
    g = groups(Z); st = {}
    for f in (1, 2):
        for v in range(dims[f]):
            for j in range(d): st[(f, v, j)] = None
    for q, G in g.items():                                   # case zeroing
        f = 1 if types[q] == 'b' else 2
        for x in G:
            for j in range(d):
                if j != q: st[(f, x[f], j)] = 0
    cons = []                                                # (kind, [(bkey, ckey) per cell])
    for q, G in g.items():
        cons.append(('car', [((1, x[1], q), (2, x[2], q)) for x in G]))
        for j in range(d):
            for k in range(d):
                if j == k: continue
                ts = [((1, x[1], j), (2, x[2], k)) for x in G]
                if all(st[a] == 0 or st[b] == 0 for a, b in ts): continue
                cons.append(('pair', ts))
    free = [k for k, v in st.items() if v is None]; rng.shuffle(free)
    # order: variables by coordinate-and-constraint locality is not needed at this size; use most-constrained first
    occ = {k: [] for k in free}
    for c in cons:
        for a, b in c[1]:
            for k in (a, b):
                if k in occ: occ[k].append(c)
    free.sort(key=lambda k: -len(occ[k]))
    def prod(a, b):
        x, y = st[a], st[b]
        if x == 0 or y == 0: return 0
        if x == 1 and y == 1: return 1
        return None
    def ok(c):
        ps = [prod(a, b) for a, b in c[1]]
        if c[0] == 'car': return any(p != 0 for p in ps)
        return None in ps or ps[0] == ps[1]
    if not all(ok(c) for c in cons): return
    found = [0]
    def rec(i):
        if found[0] >= K: return
        if i == len(free):
            found[0] += 1; yield dict(st); return
        k = free[i]
        for v in rng.sample((0, 1), 2):
            st[k] = v
            if all(ok(c) for c in occ[k]): yield from rec(i + 1)
        st[k] = None
    yield from rec(0)

def t1(N, K=6):
    rng = random.Random(725)
    st = dict(supports=0, with_pim=0, type_vectors=0, solvable=0, solutions=0, mixed=0, uniform=0, bad_cells=0, two_bad=0,
              bad_mate_unusable=0, choices=0, choice_not_pim=0, no_choice=0, r157_choice_not_pim=0, r157_no_choice=0,
              solvable_no_pim=0, pim_not_solvable=0)
    byd = {}
    while st['supports'] < N:
        d = rng.choice((2, 3, 3, 3, 4)); Z, dims = random_support(rng, d); st['supports'] += 1; byd[d] = byd.get(d, 0) + 1
        pim = has_pim(Z, d); st['with_pim'] += pim; anys = False
        for ts in itertools.product('bc', repeat=d):
            types = dict(enumerate(ts)); st['type_vectors'] += 1; got = False
            for s in solutions(Z, dims, d, types, rng, K):
                got = True; st['solutions'] += 1
                r = Pat(d, {(v, j): s[(1, v, j)] for v in range(dims[1]) for j in range(d)}, {(v, j): s[(2, v, j)] for v in range(dims[2]) for j in range(d)})
                if len(set(ts)) == 2: st['mixed'] += 1
                check_r158(Z, r, d, None, types, st)
            st['solvable'] += got; anys |= got
        if anys and not pim: st['solvable_no_pim'] += 1
        if pim and not anys: st['pim_not_solvable'] += 1
    print('  ', st, 'supports by d:', sorted(byd.items()))

def t2():
    for d in (4, 5, 6, 7):
        n = 2 * d; pairs = [(u, v) for u, v in itertools.combinations(range(n), 2) if u // 2 != v // 2]
        def ms(i=0, used=0):
            if i == len(pairs): yield (); return
            yield from ms(i + 1, used)
            u, v = pairs[i]
            if not used >> u & 1 and not used >> v & 1:
                for m in ms(i + 1, used | 1 << u | 1 << v): yield (pairs[i],) + m
        if d == 7:
            inv = [1, 1]
            for k in range(2, 15): inv.append(inv[-1] + (k - 1) * inv[-2])
            sgn = lambda k: -1 if k % 2 else 1
            import math
            print('  d = 7: matchings by inclusion-exclusion over involution numbers:', sum(sgn(k) * math.comb(7, k) * inv[14 - 2 * k] for k in range(8)))
            continue
        M = [frozenset(m) for m in ms()]; idx = {m: i for i, m in enumerate(M)}
        gens = []
        for q in range(d):
            s = list(range(n)); s[2 * q], s[2 * q + 1] = s[2 * q + 1], s[2 * q]; gens.append(s)
        for q in range(d - 1):
            s = list(range(n)); s[2 * q], s[2 * q + 2] = s[2 * q + 2], s[2 * q]; s[2 * q + 1], s[2 * q + 3] = s[2 * q + 3], s[2 * q + 1]; gens.append(s)
        par = list(range(len(M)))
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        for m in M:
            for s in gens:
                im = frozenset(tuple(sorted((s[u], s[v]))) for u, v in m)
                a, b = find(idx[m]), find(idx[im])
                if a != b: par[a] = b
        import math
        print('  d = %d: matchings %d, symmetry group order %d, orbits %d' % (d, len(M), 2 ** d * math.factorial(d), len(set(find(i) for i in range(len(M))))))

if __name__ == '__main__':
    if sys.argv[1] == 't1': t1(int(sys.argv[2]) if len(sys.argv) > 2 else 300)
    if sys.argv[1] == 't2': t2()
