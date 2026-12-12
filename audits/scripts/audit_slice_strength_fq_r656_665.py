"""Second AI audit, run 171: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1168 to 1265
(rounds 656 to 665: F058, R141, R142, R143, round 662 addendum, R144, round 664, R145).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r656_665.py
Imports the exact subrank decision Qge of the run 170 script (same directory).
"""
import itertools, random, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_slice_strength_fq_r645_655 import Qge, is_unit, proj_points, rank_mod, unit, add, W, shift, dense

T0 = time.time()
def stamp(s): print('  [%.0fs] %s' % (time.time() - T0, s)); sys.stdout.flush()

# ---------- combinatorics of supports ----------
def graph(cells):
    n = len(cells)
    adj = [0] * n
    for i in range(n):
        for j in range(n):
            if i != j and any(cells[i][f] == cells[j][f] for f in range(3)): adj[i] |= 1 << j
    return adj
def value_degree(cells):
    return max(sum(1 for y in cells if y[f] == x[f]) for x in cells for f in range(3))
def private(cells, i):
    return [f for f in range(3) if sum(1 for y in cells if y[f] == cells[i][f]) == 1]
def centres(cells): return [i for i in range(len(cells)) if not private(cells, i)]
def indep_sets(adj):
    n = len(adj); out = []
    def rec(i, cur):
        if i == n: out.append(cur); return
        rec(i + 1, cur)
        if not adj[i] & cur: rec(i + 1, cur | 1 << i)
    rec(0, 0); return out
def alpha(cells): return max(bin(s).count('1') for s in indep_sets(graph(cells)))
def is_induced_matching(cells, s):
    I = [cells[i] for i in range(len(cells)) if s >> i & 1]
    for f in range(3):
        if len(set(x[f] for x in I)) < len(I): return False
    vals = [set(x[f] for x in I) for f in range(3)]
    for i, x in enumerate(cells):
        if not s >> i & 1 and all(x[f] in vals[f] for f in range(3)): return False
    return True
def nu_ind(cells):
    if not cells: return 0
    return max(bin(s).count('1') for s in range(1 << len(cells)) if is_induced_matching(cells, s)) if len(cells) <= 12 else \
           max(bin(s).count('1') for s in indep_sets(graph(cells)) if is_induced_matching(cells, s))
def random_support(rng, dims, k):
    allc = [(a, b, c) for a in range(dims[0]) for b in range(dims[1]) for c in range(dims[2])]
    return sorted(rng.sample(allc, k))
def compress(cells):
    maps = [{v: i for i, v in enumerate(sorted(set(x[f] for x in cells)))} for f in range(3)]
    return [tuple(maps[f][x[f]] for f in range(3)) for x in cells], tuple(len(m) for m in maps)
def Qexact(cells, coef, dims, p, hi):
    T = {x: c for x, c in zip(cells, coef)}
    q = 0
    for r in range(1, hi + 1):
        if Qge(T, dims, r, p) is None: break
        q = r
    return q

# ---------- T1: R141 (a) for q = 2, r = 2 ----------
def t1():
    print('T1 R141 (a): reduced indicator polynomial versus exact decision, q = 2, r = 2')
    def mul(P, Q):                       # multilinear polynomials over F2 = sets of bitmask monomials
        out = set()
        for a in P:
            for b in Q: out ^= {a | b}
        return out
    def poly_test(T, dims):
        r = 2; off = [0, r * dims[0], r * (dims[0] + dims[1])]
        var = lambda f, i, a: 1 << (off[f] + i * dims[f] + a)
        delta = {0}
        for i in range(r):
            for j in range(r):
                for k in range(r):
                    R = set()
                    for (a, b, c) in T: R ^= {var(0, i, a) | var(1, j, b) | var(2, k, c)}
                    fac = set(R)
                    if not (i == j == k): fac ^= {0}          # 1 - (R - [i=j=k]) over F2
                    delta = mul(delta, fac)
                    if not delta: return False
        return True
    bad = 0; pos = 0
    cellsall = list(itertools.product(range(2), repeat=3))
    for m in range(256):
        T = {c: 1 for i, c in enumerate(cellsall) if m >> i & 1}
        a = poly_test(T, (2, 2, 2)); b = Qge(T, (2, 2, 2), 2, 2) is not None if T else False
        pos += a; bad += a != b
    stamp('all 256 tensors of format 2x2x2: disagreements %d, Q >= 2 for %d' % (bad, pos))
    rng = random.Random(5); bad = 0; pos = 0
    for _ in range(12):
        dims = (3, 2, 3)
        T = {c: 1 for c in itertools.product(range(3), range(2), range(3)) if rng.random() < 0.3}
        if not T: continue
        a = poly_test(T, dims); b = Qge(T, dims, 2, 2) is not None
        pos += a; bad += a != b
    stamp('12 random tensors of format 3x2x3: disagreements %d, Q >= 2 for %d' % (bad, pos))
    assert bad == 0

# ---------- T2: hyperdeterminant criterion over F_q, q odd ----------
def t2():
    print('T2 R141 remark: 2x2x2 over F_p (p odd) is equivalent to <2> iff Det is a nonzero square')
    for p, sample in ((3, None), (5, 20000), (7, 20000)):
        pts = proj_points(2, p); sq = {x * x % p for x in range(1, p)}
        rng = random.Random(p); bad = 0; cnt = 0; yes = 0
        it = itertools.product(range(p), repeat=8) if sample is None else (tuple(rng.randrange(p) for _ in range(8)) for _ in range(sample))
        for t in it:
            A0 = (t[0], t[1], t[2], t[3]); A1 = (t[4], t[5], t[6], t[7])
            a = A0[0] * A0[3] - A0[1] * A0[2]; c = A1[0] * A1[3] - A1[1] * A1[2]
            b = A0[0] * A1[3] + A1[0] * A0[3] - A0[1] * A1[2] - A1[1] * A0[2]
            det = (b * b - 4 * a * c) % p
            T = [[[A0[0], A0[1]], [A0[2], A0[3]]], [[A1[0], A1[1]], [A1[2], A1[3]]]]
            u = is_unit(T, 2, p, pts)
            cnt += 1; yes += u; bad += u != (det in sq)
        stamp('p = %d: %d tensors, %d equivalent to <2>, disagreements %d' % (p, cnt, yes, bad))
        assert bad == 0

# ---------- T3: R142 ----------
def t3():
    print('T3 R142: stars')
    # (a) exhaustive: <2> is not a single star over F2, F3
    for p in (2, 3):
        vecs = list(itertools.product(range(p), repeat=2)); hit = 0
        for u in vecs:
            for v in vecs:
                for u1 in vecs:
                    for v1 in vecs:
                        for w in vecs:
                            for w1 in vecs:
                                ok = True
                                for i in range(2):
                                    for j in range(2):
                                        for k in range(2):
                                            s = (u[i] * u1[j] * w[k] + u[i] * v1[j] * w1[k] + v[i] * u1[j] * w1[k]) % p
                                            if s != (i == j == k): ok = False; break
                                        if not ok: break
                                    if not ok: break
                                hit += ok
        stamp('p = %d: stars in F^2 equal to <2>: %d (of %d)' % (p, hit, len(vecs) ** 6))
        assert hit == 0
    # (b) exact Q(W (+) W) over F2, F3
    WW = add(W, shift(W, (2, 2, 2)))
    for p in (2, 3):
        a = Qge(WW, (4, 4, 4), 2, p) is not None; b = Qge(WW, (4, 4, 4), 3, p) is not None
        stamp('p = %d: Q(W+W) >= 2: %s, >= 3: %s' % (p, a, b)); assert a and not b
    # (c) the substitution step on random sums of stars
    rng = random.Random(7); n = 0
    for p in (2, 3, 5, 7):
        for _ in range(300):
            r = rng.choice((3, 4)); m = rng.choice((2, 3, 4))
            stars = [[[rng.randrange(p) for _ in range(r)] for _ in range(6)] for _ in range(m)]   # u, v, u', v', w, w'
            def val(S, i, j, k): u, v, u1, v1, w, w1 = S; return (u[i] * u1[j] * w[k] + u[i] * v1[j] * w1[k] + v[i] * u1[j] * w1[k]) % p
            cand = [S for S in stars if val(S, 0, 0, 0)]
            if not cand: continue
            S = cand[0]; u, v, u1, v1, w, w1 = S
            pair = [(a, b) for a, b in ((0, 1), (0, 2), (1, 2)) if (u, u1, w1)[a][0] and (u, u1, w1)[b][0]]
            assert pair, 'two of u_1, u\'_1, w\'_1 must be nonzero'
            kill = {pair[0][0]: (u, u1, w1)[pair[0][0]], pair[0][1]: (u, u1, w1)[pair[0][1]]}
            def fmap(f, x):            # factor f: x in F^r -> F^(r-1)
                if f in kill:
                    z = kill[f]; inv = pow(z[0], p - 2, p)
                    return [(x[l] - z[l] * inv * x[0]) % p for l in range(1, r)]
                return [x[l] for l in range(1, r)]
            def image(S):
                u, v, u1, v1, w, w1 = S
                return [fmap(0, u), fmap(0, v), fmap(1, u1), fmap(1, v1), fmap(2, w), fmap(2, w1)]
            def val2(S, i, j, k): u, v, u1, v1, w, w1 = S; return (u[i] * u1[j] * w[k] + u[i] * v1[j] * w1[k] + v[i] * u1[j] * w1[k]) % p
            im = image(S)
            assert all(val2(im, i, j, k) == 0 for i in range(r - 1) for j in range(r - 1) for k in range(r - 1))
            E = [[int(i == l) for i in range(r)] for l in range(r)]
            for i in range(r - 1):
                for j in range(r - 1):
                    for k in range(r - 1):
                        s = sum(fmap(0, E[l])[i] * fmap(1, E[l])[j] * fmap(2, E[l])[k] for l in range(r)) % p
                        assert s == (i == j == k)
            n += 1
    stamp('substitution step verified on %d random stars with nonzero (1,1,1) entry (F2, F3, F5, F7; r = 3, 4)' % n)

# ---------- T4: R143 ----------
def t4():
    print('T4 R143: Q = alpha on supports of value degree <= 2 with a private value in every cell; variants')
    rng = random.Random(11)
    stats = {}
    seen = set()
    tries = 0
    budget = {('H', 2): 90, ('H', 3): 25, ('D', 2): 60, ('V', 2): 60}
    while any(budget.values()) and tries < 400000:
        tries += 1
        k = rng.randint(3, 7)
        cells, dims = compress(random_support(rng, (4, 4, 4), k))
        if max(dims) > 4: continue
        adj = graph(cells)
        maxdeg = max(bin(a).count('1') for a in adj)
        vd = value_degree(cells); cen = centres(cells)
        if vd <= 2 and not cen: kind = 'H'               # hypothesis of R143
        elif maxdeg <= 2: kind = 'D'                      # cell graph of maximum degree <= 2 only
        elif vd <= 2: kind = 'V'                          # value degree <= 2 with centres (C642 territory)
        else: continue
        for p in (2, 3):
            if budget.get((kind, p), 0) <= 0: continue
            key = (tuple(cells), p)
            if key in seen: continue
            seen.add(key)
            budget[(kind, p)] -= 1
            coef = [rng.randrange(1, p) for _ in cells]
            al = alpha(cells); ni = nu_ind(cells)
            q = Qexact(cells, coef, dims, p, min(min(dims), al + 1))
            s = stats.setdefault((kind, p), [0, 0, 0, []])
            s[0] += 1; s[1] += q == al; s[2] += q == ni
            if kind == 'H': assert q == al == ni, (cells, p, q, al, ni)
            elif q != al or q != ni:
                if len(s[3]) < 3: s[3].append((cells, q, al, ni))
    for (kind, p), s in sorted(stats.items()):
        stamp('class %s, F%d: %d supports, Q = alpha in %d, Q = nu_ind in %d; examples of failure (cells, Q, alpha, nu_ind): %s' % (kind, p, s[0], s[1], s[2], s[3][:2]))
    # the two explicit small examples of the audit file
    for cells in ([(0, 0, 0), (0, 1, 1), (0, 2, 2)], [(0, 0, 0), (0, 0, 1), (1, 1, 0)]):
        c, d = compress(cells)
        stamp('example %s: max degree %d, value degree %d, centres %s, alpha %d, nu_ind %d, Q_F2 %d' % (cells, max(bin(a).count('1') for a in graph(c)), value_degree(c), centres(c), alpha(c), nu_ind(c), Qexact(c, [1] * len(c), d, 2, min(d))))

# ---------- T5: nu_ind facts of R144, R145 ----------
def t5():
    print('T5 R144 / R145: combinatorial facts about nu_ind (value degree <= 2)')
    rng = random.Random(13); n = 0; ncen = 0; cc = 0
    while n < 4000:
        k = rng.randint(4, 10)
        cells = random_support(rng, (5, 5, 5), k)
        if value_degree(cells) > 2: continue
        cen = centres(cells)
        if not cen: continue
        n += 1
        adj = graph(cells); N = len(cells)
        # induced matchings = independent sets surrounding no centre
        for s in range(1 << N):
            ind = all(not (adj[i] & s) for i in range(N) if s >> i & 1)
            vals = [set(cells[i][f] for i in range(N) if s >> i & 1) for f in range(3)]
            sur = any(not s >> c & 1 and all(cells[c][f] in vals[f] for f in range(3)) for c in cen)
            assert is_induced_matching(cells, s) == (ind and not sur)
        nu = nu_ind(cells)
        for z in cen:
            ncen += 1
            nb = [y for y in range(N) if adj[z] >> y & 1]
            assert nb
            # R144 (=>)
            assert nu <= max(nu_ind([c for i, c in enumerate(cells) if i != y]) for y in nb)
            # R145 (a), (b)
            vals = []
            for y in nb:
                Zy = [c for i, c in enumerate(cells) if i != y and not (y in cen and i == z)]
                v = nu_ind(Zy); assert v <= nu, (cells, z, y); vals.append(v)
                cc += y in cen
            if any(y not in cen for y in nb): assert nu <= max(vals)
        for y in range(N):
            if y not in cen: assert nu_ind([c for i, c in enumerate(cells) if i != y]) <= nu
    stamp('%d random supports with centres (%d centres, %d centre-centre neighbour pairs): all facts hold' % (n, ncen, cc))

# ---------- T6: round 664 ----------
def t6():
    print('T6 round 664: subdivided cubic graphs')
    K4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    PR = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]
    CUBE = [(i, i ^ (1 << b)) for i in range(8) for b in range(3) if i < i ^ (1 << b)]
    def trees(n, E, S):
        comp = {v: v for v in range(n) if v not in S}
        def find(x):
            while comp[x] != x: x = comp[x]
            return x
        ecount = {}
        EE = [(u, w) for u, w in E if u not in S and w not in S]
        for u, w in EE: comp[find(u)] = find(w)
        cnt = {}
        for v in comp: cnt.setdefault(find(v), [0, 0])[0] += 1
        for u, w in EE: cnt[find(u)][1] += 1
        return sum(1 for a, b in cnt.values() if b == a - 1)
    def formulas(n, E):
        lit = ind = pen = -99
        for S in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(n + 1)):
            S = set(S); eS = sum(1 for u, w in E if u in S and w in S)
            v = len(S) - trees(n, E, S)
            lit = max(lit, v); pen = max(pen, v - eS)
            if eS == 0: ind = max(ind, v)
        return lit, ind, pen
    def brute(n, E, m):
        """exact nu_ind of the cell graph: centres 0..n-1, edge e subdivided by m[e] cells; enumerate S and
        an independent subset of every path, check adjacency to S and that no centre outside S is surrounded"""
        best = -1
        opts = {}
        for mm in set(m):
            o = []
            for s in range(1 << mm):
                if s & (s >> 1): continue
                o.append((bin(s).count('1'), s & 1, s >> (mm - 1) & 1))     # size, first cell used, last cell used
            opts[mm] = sorted(set(o), reverse=True)
        for Sm in range(1 << n):
            # per edge: admissible (size, uses first, uses last); a used end cell must not touch S
            per = []
            for (u, w), mm in zip(E, m):
                per.append([(sz, a, b) for sz, a, b in opts[mm] if not (a and Sm >> u & 1) and not (b and Sm >> w & 1)])
            for ch in itertools.product(*per):
                tot = bin(Sm).count('1') + sum(c[0] for c in ch)
                if tot <= best: continue
                cov = [0] * n
                for (u, w), c in zip(E, ch): cov[u] += c[1]; cov[w] += c[2]
                if any(cov[v] == 3 and not Sm >> v & 1 for v in range(n)): continue
                best = tot
        return best
    for name, n, E in (('K4', 4, K4), ('K33', 6, K33), ('prism', 6, PR)):
        lit, ind, pen = formulas(n, E)
        b = brute(n, E, [2] * len(E))
        stamp('%s, m = 2: exact nu_ind = %d; |E| + P with all S (text, literal) = %d; S independent in K = %d; with - e(S) = %d' % (name, b, len(E) + lit, len(E) + ind, len(E) + pen))
        assert b == len(E) + ind == len(E) + pen
    lit, ind, pen = formulas(8, CUBE)
    stamp('cube (formulas only): literal P = %d, independent S: P = %d = n/4, with - e(S): %d' % (lit, ind, pen))
    rng = random.Random(3)
    for name, n, E in (('K4', 4, K4), ('K33', 6, K33), ('prism', 6, PR)):
        res = []
        for t in range(4):
            m = [1] * len(E) if t == 0 else [3] * len(E) if t == 1 else [rng.choice((1, 3)) for _ in E]
            if name != 'K4' and t >= 1 and sum(m) > 15: m = [1 if i % 3 else 3 for i in range(len(E))]
            b = brute(n, E, m); res.append((b, n + sum(1 for x in m if x == 3)))
            assert b == n + sum(1 for x in m if x == 3)
        stamp('%s, m in {1, 3}: (exact nu_ind, n + #{e: m_e = 3}) = %s' % (name, res))
    # a real support for K4 with m = 2: nu_ind by the box definition
    col = {(0, 1): 0, (2, 3): 0, (0, 2): 1, (1, 3): 1, (0, 3): 2, (1, 2): 2}
    names = list(range(4)); gedges = []
    for (u, w), c in col.items():
        a = len(names); names += [a, a + 1]
        gedges += [(u, a, c), (a, a + 1, (c + 1) % 3), (a + 1, w, c)]
    val = [[None] * 3 for _ in names]; nxt = [0, 0, 0]
    for x, y, f in gedges:
        assert val[x][f] is None and val[y][f] is None
        val[x][f] = val[y][f] = nxt[f]; nxt[f] += 1
    for x in names:
        for f in range(3):
            if val[x][f] is None: val[x][f] = nxt[f]; nxt[f] += 1
    cells = [tuple(v) for v in val]
    assert value_degree(cells) == 2 and centres(cells) == [0, 1, 2, 3]
    stamp('K4, m = 2 as a support in format %s with 16 cells: nu_ind by the box definition = %d' % (tuple(nxt), nu_ind(cells)))

# ---------- T7: claw; T8: F058 ----------
def t7():
    print('T7 round 662 addendum: Q(claw) = 2 with arbitrary nonzero coefficients')
    cells = [(0, 0, 0), (1, 1, 1), (2, 2, 2), (1, 0, 2)]
    rng = random.Random(2); n = 0
    for p in (2, 3, 5):
        for coef in itertools.product(range(1, p), repeat=4) if p < 5 else [tuple(rng.randrange(1, 5) for _ in range(4)) for _ in range(6)]:
            T = dict(zip(cells, coef))
            assert Qge(T, (3, 3, 3), 2, p) is not None and Qge(T, (3, 3, 3), 3, p) is None; n += 1
    stamp('%d coefficient choices over F2, F3, F5: Q = 2' % n)
def t8():
    print('T8 F058: symmetric slices vanishing on Z x Z, n = 4, d = 2, three slices, F2')
    rng = random.Random(4); viol = 0; N = 300; ex = None
    for _ in range(N):
        T = {}
        for s in range(3):
            for i in range(4):
                for j in range(i, 4):
                    if i >= 2 and j >= 2: continue
                    if rng.random() < 0.5: T[(s, i, j)] = 1; T[(s, j, i)] = 1
        if T and Qge(T, (3, 4, 4), 3, 2) is not None:
            viol += 1
            if ex is None: ex = sorted(T)
    stamp('%d random instances: Q >= 3 > n - d = 2 in %d; first: %s' % (N, viol, ex))
    assert viol > 0

if __name__ == '__main__':
    for t in (t1, t2, t3, t5, t6, t7, t8, t4): t()
    print('all tests done')
