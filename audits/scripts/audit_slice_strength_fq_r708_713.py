#!/usr/bin/env python3
"""Second AI audit, run 175: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 708 to 713 (F070, F071, R156 to R159).
Own implementation; reuses only cell utilities and the R155 propagation of earlier audit scripts.
t1: F071 example over Z (exact integers): full restriction, carriers, all perfect induced matchings (PIMs).
t2: R157 / R158 on directly constructed all-rank-1 full restrictions with prescribed types over F2, F3, F5, F7:
    supports are random all-pairs linear value-degree-2 supports (not necessarily tight or connected);
    for EVERY valid type assignment of the sampled restriction: (1) at most one bad cell per group and the mate
    of a bad cell is non-vanishing; (2) EVERY choice of non-vanishing non-bad cells with distinct b- and
    c-values is a PIM; (3) such a choice exists. For uniform type assignments additionally the R157 form
    (non-vanishing cells, distinct b-values only (type c) or distinct c-values only (type b)).
t3: R156 at the propagation level: all consistent all-rank-1 cases (identity SDR and all SDRs for d = 3) of
    random supports: (i), (ii), and 'consistent all-rank-1 case exists => PIM'.
t4: R159 Laplace deletion on sampled full restrictions (any ranks) over F2, F3, F5; and F072-type failure exists.
t5: exhaustive d = 2 over F2 and F3: every all-pairs linear support with 4 cells, every full restriction.
Usage: python3 -u audit_slice_strength_fq_r708_713.py t1|t2|t3|t4|t5"""
import itertools, random, sys
from fractions import Fraction
from audit_slice_strength_fq_r691_696 import compress, groups, is_pim, selections, sample_restriction, nullspace, det_mod, R, vdeg
from audit_slice_strength_fq_r704_707 import propagate, Contra

def random_support(rng, d):
    """all-pairs, linear, value degree <= 2: random partial matchings of the 2d cells for b and for c"""
    n = 2 * d
    while True:
        lab = []
        for f in range(2):
            cellsid = list(range(n)); rng.shuffle(cellsid); l = {}; k = 0; density = rng.choice((0.4, 0.7, 1.0))
            while cellsid:
                u = cellsid.pop()
                cand = [v for v in cellsid if v // 2 != u // 2]
                if cand and rng.random() < density:
                    v = rng.choice(cand); cellsid.remove(v); l[u] = l[v] = k
                else: l[u] = k
                k += 1
            lab.append(l)
        Z = [(u // 2, lab[0][u], lab[1][u]) for u in range(n)]
        if len(set(Z)) < n: continue
        if any(sum(1 for f in (1, 2) if x[f] == y[f]) == 2 for x, y in itertools.combinations(Z, 2)): continue
        Zc, dims = compress(Z)
        return Zc, dims

def has_pim(Z, d): return any(is_pim(Z, I, list(range(d))) for I in selections(Z))

def construct(rng, Z, dims, d, p, types):
    """all-rank-1 full restriction with M_q = delta_q E_qq, group q of type types[q]; None if the draw fails.
    Pinned vectors get random scalars (zero allowed); free b-vectors solve a linear system (type-c groups),
    free c-vectors likewise (type-b groups)."""
    g = groups(Z); nb, nc = dims[1], dims[2]
    def side(f, pin_type):
        nv = dims[f]; pinned = {}
        for q, G in g.items():
            if types[q] == pin_type:
                for x in G:
                    if x[f] in pinned and pinned[x[f]][0] != q: pinned[x[f]] = (q, 0)       # two unit vectors: zero
                    elif x[f] not in pinned: pinned[x[f]] = (q, rng.randrange(p) if rng.random() < 0.85 else 0)
        return pinned
    pb, pc = side(1, 'b'), side(2, 'c')
    vec = {1: {}, 2: {}}
    for f, pin in ((1, pb), (2, pc)):
        for v, (q, s) in pin.items(): vec[f][v] = [s if j == q else 0 for j in range(d)]
    for f, pin, other, otype in ((1, pb, pc, 'c'), (2, pc, pb, 'b')):
        free = [v for v in range(dims[f]) if v not in pin]; idx = {(v, j): k for k, (v, j) in enumerate((v, j) for v in free for j in range(d))}
        # groups of type otype have the other side pinned to e_q with scalars; unknown: free vectors of side f.
        # equations: for coordinates j != q: sum over cells of scalar * vec_f(cell)[j] = 0
        rows = []; n = len(idx)
        for q, G in g.items():
            if types[q] != otype: continue
            g2 = 3 - f
            for j in range(d):
                if j == q: continue
                row = [0] * (n + 1)
                for x in G:
                    s = vec[g2][x[g2]][q]
                    if x[f] in pin: row[n] = (row[n] + s * vec[f][x[f]][j]) % p
                    else: row[idx[(x[f], j)]] = (row[idx[(x[f], j)]] + s) % p
                rows.append(row)
        N = [v for v in nullspace(rows, n + 1, p)]
        hom = [v for v in N if v[n] == 0]; inh = [v for v in N if v[n] != 0]
        if any(r[n] for r in rows) and not inh: return None
        sol = [0] * (n + 1)
        if inh:
            v = rng.choice(inh); iv = pow(v[n], p - 2, p); sol = [a * iv % p for a in v]
        else: sol[n] = 1
        for v in hom:
            c = rng.randrange(p)
            if c: sol = [(a + c * b) % p for a, b in zip(sol, v)]
        assert sol[n] == 1
        for v in free: vec[f][v] = [sol[idx[(v, j)]] for j in range(d)]
    r = R(d, [vec[1][v] for v in range(nb)], [vec[2][v] for v in range(nc)], range(d), p)
    return r if r.is_full(Z) else None

def analyse(Z, r, d):
    """returns per group: index i_p and the set of valid types; None if some group is not rank one"""
    g = groups(Z); info = {}
    for q, G in g.items():
        m = r.M(G)
        assert all(v == 0 for (j, l), v in m.items() if j != l)
        S = [j for j in range(d) if m[(j, j)]]
        if len(S) != 1: return None
        i = S[0]; ts = ''
        if all(set(k for k in range(d) if r.b(u)[k]) <= {i} for u in G): ts += 'b'
        if all(set(k for k in range(d) if r.c(u)[k]) <= {i} for u in G): ts += 'c'
        assert ts, 'two-cell group lemma violated'
        info[q] = (i, ts)
    assert len(set(i for i, _ in info.values())) == d
    return info

def check_r158(Z, r, d, info, types, st):
    g = groups(Z)
    nonvan = lambda x: any(r.b(x)) and any(r.c(x))
    def bad(x):
        if not nonvan(x): return False
        f = 1 if types[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and types[y[0]] == other and nonvan(y) for y in Z)
    usable = {}
    for q, G in g.items():
        bads = [x for x in G if bad(x)]
        if len(bads) > 1: st['two_bad'] += 1
        for x in bads:
            st['bad_cells'] += 1
            y = next(u for u in G if u != x)
            if not nonvan(y) or bad(y): st['bad_mate_unusable'] += 1
        usable[q] = [x for x in G if nonvan(x) and not bad(x)]
    found = False
    for I in itertools.product(*[usable[q] for q in sorted(g)]):
        if len(set(x[1] for x in I)) < d or len(set(x[2] for x in I)) < d: continue
        found = True; st['choices'] += 1
        if not is_pim(Z, list(I), list(range(d))): st['choice_not_pim'] += 1
    if not found: st['no_choice'] += 1
    uni = set(types.values())
    if len(uni) == 1:                       # R157 form: non-vanishing cells, distinct values on the free side only
        f = 1 if uni == {'c'} else 2; st['uniform'] += 1; ok = False
        for I in itertools.product(*[[x for x in g[q] if nonvan(x)] for q in sorted(g)]):
            if len(set(x[f] for x in I)) < d: continue
            ok = True
            if not is_pim(Z, list(I), list(range(d))): st['r157_choice_not_pim'] += 1
        if not ok: st['r157_no_choice'] += 1

def t1():
    Z = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 2, 3)]
    B = {0: (1, 1), 1: (0, -1), 2: (-1, 0)}; C = {0: (1, 0), 1: (1, 0), 2: (0, 1), 3: (0, 1)}
    for q in (0, 1):
        M = [[sum(B[x[1]][j] * C[x[2]][k] for x in Z if x[0] == q) for k in range(2)] for j in range(2)]
        print('  M_%d =' % q, M)
    carr = [[x for x in Z if x[0] == q and B[x[1]][q] * C[x[2]][q] != 0] for q in (0, 1)]
    print('  carriers:', carr)
    print('  non-vanishing cells:', [x for x in Z if any(B[x[1]]) and any(C[x[2]])])
    print('  all PIMs:', [I for I in selections(Z) if is_pim(Z, I, [0, 1])])

def t2(N):
    rng = random.Random(708)
    for p in (2, 3, 5, 7):
        st = dict(supports_tried=0, restrictions=0, type_assignments=0, mixed=0, uniform=0, bad_cells=0, two_bad=0, bad_mate_unusable=0,
                  choices=0, choice_not_pim=0, no_choice=0, r157_choice_not_pim=0, r157_no_choice=0, ambiguous_groups=0, no_pim=0)
        byd = {}
        while st['restrictions'] < N:
            d = rng.choice((2, 3, 3, 4, 4, 5) if len(sys.argv) < 4 else (4, 5)); Z, dims = random_support(rng, d); st["supports_tried"] += 1
            types = {q: rng.choice('bc') for q in range(d)}
            if rng.random() < 0.15: types = {q: 'c' for q in range(d)}
            r = None
            for _ in range(6):
                r = construct(rng, Z, dims, d, p, types)
                if r is not None: break
            if r is None: continue
            # random monomial change of output indices is not needed: construct uses i_q = q; analyse recomputes
            info = analyse(Z, r, d)
            assert info is not None and all(types[q] in info[q][1] for q in range(d))
            st['restrictions'] += 1; byd[d] = byd.get(d, 0) + 1
            if not has_pim(Z, d): st['no_pim'] += 1
            st['ambiguous_groups'] += sum(1 for q in info if len(info[q][1]) == 2)
            for ch in itertools.product(*[info[q][1] for q in range(d)]):
                ty = dict(enumerate(ch)); st['type_assignments'] += 1
                if len(set(ch)) == 2: st['mixed'] += 1
                check_r158(Z, r, d, info, ty, st)
        print('  p = %d: %s by d: %s' % (p, st, sorted(byd.items())))

def t3(N):
    rng = random.Random(710); st = dict(supports=0, with_pim=0, cases=0, consistent=0, b_share_bad=0, c_share_bad=0, surround=0,
                                         consistent_no_pim=0, pim_no_consistent=0, no_possible_cell=0)
    while st['supports'] < N:
        d = rng.choice((2, 3, 3, 4)); Z, dims = random_support(rng, d); st['supports'] += 1
        g = groups(Z); pim = has_pim(Z, d); st['with_pim'] += pim; anyc = False
        perms = itertools.permutations(range(d)) if d <= 3 else [tuple(range(d))]
        for perm in perms:
            for ts in itertools.product('bc', repeat=d):
                case = {q: ((perm[q],), ts[q]) for q in range(d)}; st['cases'] += 1
                try: s = propagate(Z, d, case)
                except Contra: continue
                st['consistent'] += 1; anyc = True
                poss = [x for x in Z if s.get((1, x[1], perm[x[0]])) != 0 and s.get((2, x[2], perm[x[0]])) != 0]
                if any(not [x for x in poss if x[0] == q] for q in range(d)): st['no_possible_cell'] += 1
                for x, z in itertools.combinations(poss, 2):
                    if x[0] == z[0]: continue
                    if x[1] == z[1] and not (ts[x[0]] == 'c' and ts[z[0]] == 'c'): st['b_share_bad'] += 1
                    if x[2] == z[2] and not (ts[x[0]] == 'b' and ts[z[0]] == 'b'): st['c_share_bad'] += 1
                for y in Z:
                    if any(x != y and x[1] == y[1] for x in poss) and any(z != y and z[2] == y[2] for z in poss): st['surround'] += 1
        if anyc and not pim: st['consistent_no_pim'] += 1
        if pim and not anyc: st['pim_no_consistent'] += 1
    print('  ', st)

def t4(N):
    rng = random.Random(713)
    for p in (2, 3, 5):
        st = dict(restrictions=0, index_checks=0, no_q=0, q_fail=0, pim_of_rest_not_extending=0, pairs=0)
        while st['restrictions'] < N:
            d = rng.choice((2, 3, 3, 4)); Z, dims = random_support(rng, d)
            if min(dims) < d: continue
            r = sample_restriction(rng, Z, dims, d, p, tries=20)
            if r is None: continue
            st['restrictions'] += 1; g = groups(Z)
            D = [[r.M(g[q])[(j, j)] for j in range(d)] for q in range(d)]
            for i in range(d):
                st['index_checks'] += 1; good = []
                for q in range(d):
                    minor = [[D[a][j] for j in range(d) if j != i] for a in range(d) if a != q]
                    if D[q][i] and (det_mod(minor, p) if d > 1 else 1): good.append(q)
                if not good: st['no_q'] += 1
                for q in good:
                    rest = [x for x in Z if x[0] != q]; st['pairs'] += 1
                    if not r.drop(i).is_full(rest): st['q_fail'] += 1
                    avs = [a for a in range(d) if a != q]
                    for I in itertools.product(*[g[a] for a in avs]):
                        if is_pim(rest, list(I), avs) and not any(is_pim(Z, list(I) + [x], list(range(d))) for x in g[q]):
                            st['pim_of_rest_not_extending'] += 1; break
        print('  p = %d: %s' % (p, st))

def t5():
    for p in (2, 3):
        st = dict(supports=0, full_restrictions=0, rank1=0, type_assignments=0, bad_cells=0, two_bad=0, bad_mate_unusable=0, choices=0,
                  choice_not_pim=0, no_choice=0, uniform=0, r157_choice_not_pim=0, r157_no_choice=0, full_no_pim=0)
        seen = set(); vecs = list(itertools.product(range(p), repeat=2))
        cells4 = range(4); pairs = [(u, v) for u in (0, 1) for v in (2, 3)]
        ms = [()] + [(q,) for q in pairs] + [(a, b) for a, b in itertools.combinations(pairs, 2) if not set(a) & set(b)]
        for bm in ms:
            for cm in ms:
                if set(bm) & set(cm): continue
                lab = []
                for m in (bm, cm):
                    l = {}; k = 0
                    for u, v in m: l[u] = l[v] = k; k += 1
                    for u in cells4:
                        if u not in l: l[u] = k; k += 1
                    lab.append(l)
                Z, dims = compress([(u // 2, lab[0][u], lab[1][u]) for u in cells4])
                if tuple(Z) in seen: continue
                seen.add(tuple(Z)); st['supports'] += 1; pim = has_pim(Z, 2); full = False
                if p == 3 and dims[1] + dims[2] > 6: continue          # 3^(2*8) too slow in Python: F3 only for <= 6 values
                for Bv in itertools.product(vecs, repeat=dims[1]):
                    for Cv in itertools.product(vecs, repeat=dims[2]):
                        r = R(2, [list(v) for v in Bv], [list(v) for v in Cv], range(2), p)
                        if not r.is_full(Z): continue
                        st['full_restrictions'] += 1; full = True
                        info = analyse(Z, r, 2)
                        if info is None: continue
                        st['rank1'] += 1
                        for ch in itertools.product(*[info[q][1] for q in range(2)]):
                            st['type_assignments'] += 1; check_r158(Z, r, 2, info, dict(enumerate(ch)), st)
                if full and not pim: st['full_no_pim'] += 1
        print('  p = %d: %s' % (p, st))

if __name__ == '__main__':
    t = sys.argv[1]
    if t == 't1': t1()
    if t == 't2': t2(int(sys.argv[2]) if len(sys.argv) > 2 else 1500)
    if t == 't3': t3(int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    if t == 't4': t4(int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    if t == 't5': t5()
