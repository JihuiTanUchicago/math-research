#!/usr/bin/env python3
"""Second AI audit, run 174: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 691 to 696 (R149, cancellation deletion lemma).
Independent of experiments/s22/r693_s.py: restrictions are sampled (random B, C in the null space of the
off-diagonal conditions), not taken from a SAT witness, and the induction STEP is tested universally:
for every I'' satisfying S(Z'', X'') the set I'' + x must satisfy S(Z, X).
Usage: python3 -u audit_slice_strength_fq_r691_696.py t1|t2|t3|t4 [N]"""
import itertools, random, sys, time
T0 = time.time()
def stamp(s): print('  [%.0fs] %s' % (time.time() - T0, s)); sys.stdout.flush()

def compress(cells):
    maps = [{v: k for k, v in enumerate(sorted(set(x[f] for x in cells)))} for f in range(3)]
    return sorted(tuple(maps[f][x[f]] for f in range(3)) for x in cells), [len(m) for m in maps]
def random_tight(rng, d, nb, k):
    # labels a, b, -a-b: tight by construction (sum zero, injective labels)
    As = rng.sample(range(40), d); Bs = rng.sample(range(40), nb); cells = set()
    while len(cells) < k: cells.add((rng.choice(As), rng.choice(Bs)))
    return sorted((a, b, -a - b) for a, b in cells)
def vdeg(cells): return max(sum(1 for y in cells if y[f] == x[f]) for x in cells for f in range(3))
def groups(cells):
    g = {}
    for x in cells: g.setdefault(x[0], []).append(x)
    return g
def partner(cells, y, f):
    l = [u for u in cells if u != y and u[f] == y[f]]
    assert len(l) <= 1
    return l[0] if l else None
def is_pim(cells, I, avals):
    """I uses every a-value of avals once, distinct b- and c-values, no cell outside I with b- and c-value covered"""
    if sorted(x[0] for x in I) != sorted(avals): return False
    bs = set(x[1] for x in I); cs = set(x[2] for x in I)
    if len(bs) != len(I) or len(cs) != len(I): return False
    return not any(x not in I and x[1] in bs and x[2] in cs for x in cells)
def selections(cells):
    g = groups(cells)
    return [list(S) for S in itertools.product(*[g[a] for a in sorted(g)])]

def nullspace(rows, n, p):
    M = [[x % p for x in r] for r in rows]; piv = []; rk = 0
    for c in range(n):
        pv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if pv is None: continue
        M[rk], M[pv] = M[pv], M[rk]; iv = pow(M[rk][c], p - 2, p); M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        piv.append(c); rk += 1
    basis = []
    for c in range(n):
        if c in piv: continue
        v = [0] * n; v[c] = 1
        for r, pc in enumerate(piv): v[pc] = (-M[r][c]) % p
        basis.append(v)
    return basis
def det_mod(A, p):
    n = len(A); M = [[x % p for x in r] for r in A]; det = 1
    for c in range(n):
        pv = next((i for i in range(c, n) if M[i][c]), None)
        if pv is None: return 0
        if pv != c: M[c], M[pv] = M[pv], M[c]; det = -det
        det = det * M[c][c] % p; iv = pow(M[c][c], p - 2, p)
        for i in range(c + 1, n):
            f = M[i][c] * iv % p
            if f: M[i] = [(a - f * b) % p for a, b in zip(M[i], M[c])]
    return det % p

class R:
    """restriction: B[beta], C[gamma] vectors of length d; live = set of output indices still present"""
    def __init__(s, d, B, C, live, p): s.d, s.B, s.C, s.live, s.p = d, B, C, frozenset(live), p
    def b(s, x): return tuple(s.B[x[1]][j] if j in s.live else 0 for j in range(s.d))
    def c(s, x): return tuple(s.C[x[2]][j] if j in s.live else 0 for j in range(s.d))
    def M(s, G):
        return {(j, l): sum(s.b(x)[j] * s.c(x)[l] for x in G) % s.p for j in s.live for l in s.live}
    def is_full(s, cells):
        g = groups(cells)
        if len(g) != len(s.live): return False
        Ms = {q: s.M(G) for q, G in g.items()}
        if any(v for m in Ms.values() for (j, l), v in m.items() if j != l): return False
        L = sorted(s.live)
        return det_mod([[Ms[q][(j, j)] for j in L] for q in sorted(g)], s.p) != 0
    def drop(s, i): return R(s.d, s.B, s.C, s.live - {i}, s.p)
def supp(v): return frozenset(j for j, x in enumerate(v) if x)

def sample_restriction(rng, cells, dims, d, p, tries=300):
    """random B; for each output index l the row C[l][.] ranges over a null space; random combination"""
    g = groups(cells); nb, nc = dims[1], dims[2]
    for _ in range(tries):
        dens = rng.choice((0.35, 0.5, 0.7))
        B = [[rng.randrange(1, p) if rng.random() < dens else 0 for _ in range(d)] for _ in range(nb)]
        Crow = []
        for l in range(d):
            rows = []
            for q, G in g.items():
                for j in range(d):
                    if j == l: continue
                    r = [0] * nc
                    for x in G: r[x[2]] = (r[x[2]] + B[x[1]][j]) % p
                    rows.append(r)
            N = nullspace(rows, nc, p)
            if not N: break
            v = [0] * nc
            for bvec in N:
                f = rng.randrange(p)
                if f: v = [(a + f * b) % p for a, b in zip(v, bvec)]
            Crow.append(v)
        else:
            C = [[Crow[l][gam] for l in range(d)] for gam in range(nc)]
            r = R(d, B, C, range(d), p)
            if r.is_full(cells): return r
    return None

def index_of(r, x):
    sb, sc = supp(r.b(x)), supp(r.c(x))
    assert len(sb) == 1 and sb == sc, 'singleton cell is not a pure diagonal cell'
    return next(iter(sb))
def avoid_ok(r, I, X, idxs, strict):
    for u in I:
        if u in X: continue
        for v in (r.b(u), r.c(u)):
            s = supp(v)
            if (len(s) == 1 and next(iter(s)) in idxs) or (strict and not s): return False
    return True
def S_solutions(cells, r, X, strict):
    avals = sorted(groups(cells)); idxs = set(index_of(r, x) for x in X)
    return [I for I in selections(cells) if all(x in I for x in X) and is_pim(cells, I, avals) and avoid_ok(r, I, X, idxs, strict)]

def step(cells, r, X, x, st):
    """one induction step of R149 with every claim asserted; returns (Z'', R'', X'')"""
    g = groups(cells); i = index_of(r, x); d0 = len(g)
    deadb = set(u[1] for u in cells if supp(r.b(u)) <= {i}); deadc = set(u[2] for u in cells if supp(r.c(u)) <= {i})
    Z2 = [u for u in cells if u[1] not in deadb and u[2] not in deadc]; r2 = r.drop(i)
    assert sorted(groups(Z2)) == sorted(a for a in g if a != x[0]), 'Z\'\' does not have the d - 1 other a-values'
    assert r2.is_full(Z2), 'R\'\' not full'
    X2 = [u for u in X if u != x]
    for u in X2: assert u in Z2 and len(groups(Z2)[u[0]]) == 1 and index_of(r2, u) == index_of(r, u)
    for f, o in ((1, 2), (2, 1)):       # f = 1: y (b-partner of x); f = 2: w (c-partner of x)
        y = partner(cells, x, f)
        if y is None: st['no_partner'] += 1; continue
        assert len(g[y[0]]) == 2, 'partner in a singleton group'
        y2 = next(u for u in g[y[0]] if u != y)
        assert y2 in Z2 and y not in Z2
        vec = (lambda rr, u, ff: rr.b(u) if ff == 1 else rr.c(u))
        pure, mixed = vec(r, y2, o), vec(r, y2, f)       # for f = 1: c_{y2} ~ e_j, b_{y2} in span(e_i, e_j)
        assert len(supp(pure)) == 1; j = next(iter(supp(pure))); assert j != i
        assert supp(mixed) <= {i, j} and mixed[j] != 0
        yo = vec(r, y, o); assert supp(yo) <= {i, j}
        t = partner(cells, y, o)
        if mixed[i] == 0:
            st['case_i'] += 1
            assert supp(yo) <= {i}; assert t is None or t not in Z2
        else:
            st['case_ii'] += 1
            assert yo[j] != 0
            assert len(groups(Z2)[y2[0]]) == 1 and index_of(r2, y2) == j
            if t is not None and t in Z2: assert supp(vec(r2, t, o)) == {j}; assert t != y2
            X2.append(y2)
    assert len(set(X2)) == len(X2) and len(set(index_of(r2, u) for u in X2)) == len(X2)
    return Z2, r2, X2

def t1(N):
    print('T1 R149: claim S(Z, X) and the induction step, sampled full restrictions')
    for p, N_p, dmax, dimmax in ((2, N, 4, 6), (3, N // 3, 3, 5), (5, N // 6, 3, 4)):
        rng = random.Random(1740 + p)
        st = dict(supports=0, full=0, with_singleton=0, pairs_ZX=0, steps=0, no_partner=0, case_i=0, case_ii=0,
                  hyp_solutions=0, step_fail_weak=0, step_fail_strict=0, S_empty_weak=0, S_empty_strict=0,
                  hyp_empty=0, nonsparse=0)
        while st['full'] < N_p:
            d = rng.randint(2, dmax); nb = rng.randint(d, dimmax); k = rng.randint(d, 2 * d - 1) if rng.random() < 0.3 else rng.randint(max(d, 2 * d - 2), 2 * d - 1)
            Zl = random_tight(rng, d, nb, k)
            if vdeg(Zl) > 2: continue
            cells, dims = compress(Zl)
            if dims[0] != d or min(dims) < d or max(dims) > dimmax: continue
            st['supports'] += 1
            r = sample_restriction(rng, cells, dims, d, p)
            if r is None: continue
            st['full'] += 1
            if any(len(supp(r.b(u))) > 1 or len(supp(r.c(u))) > 1 for u in cells): st['nonsparse'] += 1
            g = groups(cells); sing = [G[0] for G in g.values() if len(G) == 1]
            if not sing: continue
            st['with_singleton'] += 1
            for m in range(1, len(sing) + 1):
                for X in itertools.combinations(sing, m):
                    X = list(X); st['pairs_ZX'] += 1
                    for strict in (False, True):
                        if not S_solutions(cells, r, X, strict): st['S_empty_strict' if strict else 'S_empty_weak'] += 1
                    for x in X:
                        st['steps'] += 1
                        Z2, r2, X2 = step(cells, r, X, x, st)
                        idxs = set(index_of(r, u) for u in X); av = sorted(g)
                        for strict in (False, True):
                            sols = S_solutions(Z2, r2, X2, strict)
                            if not strict:
                                st['hyp_solutions'] += len(sols)
                                if not sols: st['hyp_empty'] += 1
                            for I2 in sols:
                                I = I2 + [x]
                                if not (is_pim(cells, I, av) and avoid_ok(r, I, X, idxs, strict)):
                                    st['step_fail_strict' if strict else 'step_fail_weak'] += 1
                                    print('    STEP FAILS', p, cells, r.B, r.C, X, x, I2)
        stamp('p = %d: %s' % (p, st))

def t2(N):
    print('T2 vanishing cells (round 692) and the cancellation deletion lemma (round 695)')
    for p, N_p, dmax, dimmax in ((2, N, 4, 6), (3, N // 3, 3, 5), (5, N // 6, 3, 4)):
        rng = random.Random(1750 + p)
        st = dict(full=0, vanishing_values=0, van_not_full=0, van_avalue_lost=0, van_pims=0, van_pim_not_pim_of_Z=0,
                  canc_groups=0, canc_not_parallel_pure=0, canc_avalues_ne_dm1=0, canc_rest_not_full=0, rank0_groups=0)
        while st['full'] < N_p:
            d = rng.randint(2, dmax); nb = rng.randint(d, dimmax); k = rng.randint(d + 1, 2 * d)
            Zl = random_tight(rng, d, nb, k)
            if vdeg(Zl) > 2: continue
            cells, dims = compress(Zl)
            if dims[0] != d or min(dims) < d or max(dims) > dimmax: continue
            r = sample_restriction(rng, cells, dims, d, p)
            if r is None: continue
            st['full'] += 1; g = groups(cells); av = sorted(g)
            for f in (1, 2):
                vec = (lambda u: r.b(u)) if f == 1 else (lambda u: r.c(u))
                for val in sorted(set(u[f] for u in cells if not any(vec(u)))):
                    st['vanishing_values'] += 1
                    Z1 = [u for u in cells if u[f] != val]
                    if sorted(groups(Z1)) != av: st['van_avalue_lost'] += 1; continue
                    if not r.is_full(Z1): st['van_not_full'] += 1
                    for I in selections(Z1):
                        if is_pim(Z1, I, av):
                            st['van_pims'] += 1
                            if not is_pim(cells, I, av): st['van_pim_not_pim_of_Z'] += 1
            for q, G in g.items():
                if len(G) != 2: continue
                x, x2 = G; m = r.M(G); nzd = [j for j in range(d) if m[(j, j)]]
                if not nzd: st['rank0_groups'] += 1
                if len(nzd) != 1 or not (any(r.b(x)) and any(r.c(x)) and any(r.b(x2)) and any(r.c(x2))): continue
                st['canc_groups'] += 1; i = nzd[0]
                if not (supp(r.c(x)) == {i} == supp(r.c(x2)) or supp(r.b(x)) == {i} == supp(r.b(x2))):
                    st['canc_not_parallel_pure'] += 1; continue
                deadb = set(u[1] for u in cells if supp(r.b(u)) <= {i}); deadc = set(u[2] for u in cells if supp(r.c(u)) <= {i})
                Z2 = [u for u in cells if u[1] not in deadb and u[2] not in deadc]
                if sorted(groups(Z2)) != [a for a in av if a != q]: st['canc_avalues_ne_dm1'] += 1
                elif not r.drop(i).is_full(Z2): st['canc_rest_not_full'] += 1
        stamp('p = %d: %s' % (p, st))

def t3():
    print('T3 round 696 example and the corollary of round 693 (monomial restriction of a PIM)')
    Z = [(0,4,3),(3,0,2),(3,2,1),(0,5,2),(2,0,4),(2,5,0)]; av = [0, 2, 3]
    pims = [sorted(I) for I in selections(Z) if is_pim(Z, I, av)]
    print('  PIMs of the remainder:', pims)
    rest = [(0,4,3),(3,0,2),(0,5,2)]
    print('  PIMs of the rest:', [sorted(I) for I in selections(rest) if is_pim(rest, I, [0, 3])])
    for add in ((2,0,4), (2,5,0)):
        print('  rest PIM +', add, 'is a PIM of the remainder:', is_pim(Z, [(0,4,3),(3,0,2), add], av))
    # is there a full restriction over F2 / F3 with a genuine cancellation group at a = 2 whose pure index kills (3,2,1)?
    cells, dims = compress(Z); orig = dict(zip(cells, sorted(Z)))
    for p in (2, 3):
        rng = random.Random(96 + p); found = 0; full = 0; nonvan_full = 0; seen_types = set()
        for _ in range(4000 if p == 2 else 1500):
            r = sample_restriction(rng, cells, dims, 3, p, tries=1)
            if r is None: continue
            full += 1; g = groups(cells)
            van = any(not any(r.b(u)) or not any(r.c(u)) for u in cells); nonvan_full += (not van)
            for q, G in g.items():
                x, x2 = G; m = r.M(G); nzd = [j for j in range(3) if m[(j, j)]]
                if len(nzd) == 1 and all(any(v) for v in (r.b(x), r.c(x), r.b(x2), r.c(x2))):
                    i = nzd[0]
                    deadb = set(u[1] for u in cells if supp(r.b(u)) <= {i}); deadc = set(u[2] for u in cells if supp(r.c(u)) <= {i})
                    Z2 = tuple(sorted(orig[u] for u in cells if u[1] not in deadb and u[2] not in deadc))
                    seen_types.add((sorted(orig[u] for u in G)[0][0], Z2, van))
                    if Z2 == tuple(sorted(rest)) and orig[x][0] == 2: found += 1
        print('  p = %d: full restrictions sampled %d (without vanishing cell: %d); cancellation at a = 2 with rest as in the file: %d' % (p, full, nonvan_full, found))
        for s in sorted(seen_types): print('     cancellation group a = %d, rest %s, restriction has a vanishing cell: %s' % s)
    # corollary of 693
    rng = random.Random(693); n = bad = 0
    while n < 3000:
        d = rng.randint(2, 4); Zl = random_tight(rng, d, rng.randint(d, 6), 2 * d)
        if vdeg(Zl) > 2: continue
        cells, dims = compress(Zl)
        if dims[0] != d or any(len(G) != 2 for G in groups(cells).values()): continue
        avs = sorted(groups(cells))
        for I in selections(cells):
            if not is_pim(cells, I, avs): continue
            n += 1
            B = [[0] * d for _ in range(dims[1])]; C = [[0] * d for _ in range(dims[2])]
            for k, x in enumerate(I): B[x[1]][k] = 1; C[x[2]][k] = 1
            r = R(d, B, C, range(d), 2)
            if not r.is_full(cells) or any(any(r.b(u)) and any(r.c(u)) for u in cells if u not in I): bad += 1
            break
    print('  monomial restriction of a PIM (all-pairs supports): %d tested, %d not full or with a nonvanishing unpicked cell' % (n, bad))

def t4():
    print('T4 round 696 example: ALL full restrictions over F2 (exhaustive over B, C)')
    Z = [(0,4,3),(3,0,2),(3,2,1),(0,5,2),(2,0,4),(2,5,0)]; rest = tuple(sorted([(0,4,3),(3,0,2),(0,5,2)]))
    cells, dims = compress(Z); orig = dict(zip(cells, sorted(Z))); g = groups(cells); d = 3; nb, nc = dims[1], dims[2]
    full = nonvan = hard = as_in_file = 0; rests = {}
    for bits in itertools.product(range(2), repeat=d * nb):
        B = [list(bits[k * d:(k + 1) * d]) for k in range(nb)]
        spaces = []
        for l in range(d):
            rows = []
            for q, G in g.items():
                for j in range(d):
                    if j == l: continue
                    r_ = [0] * nc
                    for x in G: r_[x[2]] ^= B[x[1]][j]
                    rows.append(r_)
            N = nullspace(rows, nc, 2)
            vs = []
            for co in itertools.product(range(2), repeat=len(N)):
                v = [0] * nc
                for f, bv in zip(co, N):
                    if f: v = [a ^ b for a, b in zip(v, bv)]
                vs.append(v)
            spaces.append(vs)
        for Crow in itertools.product(*spaces):
            C = [[Crow[l][gam] for l in range(d)] for gam in range(nc)]
            r = R(d, B, C, range(d), 2)
            if not r.is_full(cells): continue
            full += 1
            van = any(not any(r.b(u)) or not any(r.c(u)) for u in cells)
            if van: continue
            nonvan += 1; canc = False
            for q, G in g.items():
                x, x2 = G; m = r.M(G); nzd = [j for j in range(3) if m[(j, j)]]
                if len(nzd) == 1:
                    canc = True; i = nzd[0]
                    deadb = set(u[1] for u in cells if supp(r.b(u)) <= {i}); deadc = set(u[2] for u in cells if supp(r.c(u)) <= {i})
                    Z2 = tuple(sorted(orig[u] for u in cells if u[1] not in deadb and u[2] not in deadc))
                    key = (orig[x][0], Z2); rests[key] = rests.get(key, 0) + 1
                    if key == (2, rest): as_in_file += 1
            hard += canc
    print('  full restrictions: %d; without vanishing cell: %d; of these with a genuine cancellation group: %d' % (full, nonvan, hard))
    print('  cancellation at a = 2 with rest {(0,4,3),(3,0,2),(0,5,2)} (the situation described in the file): %d' % as_in_file)
    for k in sorted(rests): print('    a = %d, rest %s: %d' % (k[0], k[1], rests[k]))

if __name__ == '__main__':
    t = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    {'t1': lambda: t1(N), 't2': lambda: t2(N), 't3': t3, 't4': t4}[t]()
