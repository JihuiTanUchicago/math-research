#!/usr/bin/env python3
"""Second AI audit, checklist items 17-19: COUNTING_CUT_LIFT.md,
CNF_CUT_OVERLAP.md, CONDITIONED_CONTRACTION.md.  Standard library only.
Written independently of experiments/check_counting_cut_lift.py."""
import itertools, random
from fractions import Fraction
random.seed(20261130)

def qrank(M):
    M = [[Fraction(v) for v in row] for row in M]
    r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def f2rank(M):
    rows = [int(''.join(map(str, r)), 2) for r in M]; r = 0
    while rows:
        p = max(rows); rows.remove(p)
        if p == 0: continue
        r += 1; h = p.bit_length()-1
        rows = [x ^ p if (x >> h) & 1 else x for x in rows]
    return r

def subsets(n, lo=0):
    for k in range(lo, n+1):
        yield from itertools.combinations(range(n), k)

# ---- item 17 -------------------------------------------------------------
def test17():
    n_id = 0
    for trial in range(300):
        r = random.randint(1, 5); nx = random.randint(1, 9); ny = random.randint(1, 9)
        a = [[random.randint(0, 1) for _ in range(nx)] for _ in range(r)]
        b = [[random.randint(0, 1) for _ in range(ny)] for _ in range(r)]
        w = max(sum(a[i][x]*b[i][y] for i in range(r)) for x in range(nx) for y in range(ny))
        for x in range(nx):
            for y in range(ny):
                par = sum(a[i][x]*b[i][y] for i in range(r)) % 2
                full = 0; byp = [0]*(r+2); byw = 0
                for S in subsets(r, 1):
                    t = (-2)**(len(S)-1)
                    for i in S: t *= a[i][x]*b[i][y]
                    full += t
                    for p in range(1, r+2):
                        if len(S) <= p: byp[p] += t
                    if len(S) <= w: byw += t
                assert full == par
                for p in range(1, r+2): assert (byp[p]-par) % (2**p) == 0
                assert byw == par
                n_id += 1
    print("17a signed expansion, truncation mod 2^p (p=1..r+1), overlap truncation: %d entries OK" % n_id)
    for r in range(1, 6):
        N = 1 << r
        M = [[bin(x & y).count('1') % 2 for y in range(N)] for x in range(N)]
        print("17b inner product r=%d: F2 rank %d, rational rank %d (claimed %d)"
              % (r, f2rank(M), qrank(M), N-1))
        assert f2rank(M) == r and qrank(M) == N-1
    # the truncated count is not claimed sharp; record the actual rank mod-2 lift pieces
    # sanity: number of kept terms
    for r, p in [(4, 2), (5, 3), (6, 9)]:
        kept = sum(1 for S in subsets(r, 1) if len(S) <= p)
        import math
        assert kept == sum(math.comb(r, j) for j in range(1, min(p, r)+1))
    print("17c kept-term count formula OK")

# ---- item 18 -------------------------------------------------------------
def rand_clause(nv, k):
    vs = random.sample(range(nv), random.randint(1, min(k, nv)))
    return tuple((v, random.randint(0, 1)) for v in vs)   # (var, sign) literal true iff value==sign

def falsified(cl, asg): return all(asg[v] != s for v, s in cl)

def test18():
    tot = 0
    for trial in range(400):
        nX, nY = random.randint(1, 3), random.randint(1, 3); nv = nX+nY; k = random.randint(2, 3)
        m = random.randint(1, 6)
        cls = []
        while len(cls) < m:
            c = rand_clause(nv, k)
            if any(v < nX for v, _ in c) and any(v >= nX for v, _ in c): cls.append(c)
        conflict = lambda c, d: any(v == u and s != t for v, s in c for u, t in d)
        indep = [S for S in subsets(m) if all(not conflict(cls[i], cls[j]) for i, j in itertools.combinations(S, 2))]
        # compatible == independent
        for S in subsets(m):
            comp = any(all(falsified(cls[i], asg) for i in S) for asg in itertools.product((0, 1), repeat=nv))
            assert comp == (S in indep)
        # identity entrywise, sum over independent sets only
        for asg in itertools.product((0, 1), repeat=nv):
            Mxy = int(all(not falsified(c, asg) for c in cls))
            a = lambda c: all(asg[v] != s for v, s in c if v < nX)
            b = lambda c: all(asg[v] != s for v, s in c if v >= nX)
            val = sum((-1)**len(S) * int(all(a(cls[i]) and b(cls[i]) for i in S)) for S in indep)
            assert val == Mxy
        # contraction with arbitrary weights
        f = {x: random.randint(-5, 5) for x in itertools.product((0, 1), repeat=nX)}
        g = {y: random.randint(-5, 5) for y in itertools.product((0, 1), repeat=nY)}
        direct = sum(f[x]*g[y]*int(all(not falsified(c, x+y) for c in cls)) for x in f for y in g)
        viaI = 0
        for S in indep:
            L = sum(f[x] for x in f if all(all(x[v] != s for v, s in cls[i] if v < nX) for i in S))
            R = sum(g[y] for y in g if all(all(y[v-nX] != s for v, s in cls[i] if v >= nX) for i in S))
            viaI += (-1)**len(S)*L*R
        assert direct == viaI
        w = max(sum(falsified(c, asg) for c in cls) for asg in itertools.product((0, 1), repeat=nv))
        assert w >= -(-m // 2**k) and len(indep) >= 2**w
        tot += 1
    print("18a compatible = independent; expansion; contraction; w >= ceil(m/2^k); |I| >= 2^w: %d random cuts OK" % tot)
    for m in range(1, 5):
        N = 1 << m
        M = [[int(all(((x >> i) & 1) or ((y >> i) & 1) for i in range(m))) for y in range(N)] for x in range(N)]
        assert qrank(M) == N
        print("18b clauses x_i or y_i, m=%d: rational rank %d = 2^m" % (m, qrank(M)))

# ---- item 19 -------------------------------------------------------------
def brute(nv, cls):
    return sum(all(not falsified(c, asg) for c in cls) for asg in itertools.product((0, 1), repeat=nv))

def conditioned(nv, cls, S):
    total = 0; bmax = 0
    rest = [v for v in range(nv) if v not in S]
    for vals in itertools.product((0, 1), repeat=len(S)):
        fix = dict(zip(S, vals)); res = []; dead = False
        for c in cls:
            if any(v in fix and fix[v] == s for v, s in c): continue
            d = tuple((v, s) for v, s in c if v not in fix)
            if not d: dead = True; break
            res.append(d)
        par = {v: v for v in rest}
        def find(v):
            while par[v] != v: par[v] = par[par[v]]; v = par[v]
            return v
        for d in res:
            for v, _ in d[1:]: par[find(v)] = find(d[0][0])
        comps = {}
        for v in rest: comps.setdefault(find(v), []).append(v)
        bmax = max([bmax] + [len(c) for c in comps.values()])
        if dead: continue
        prod = 1
        for root, vs in comps.items():
            loc = [d for d in res if find(d[0][0]) == root]
            cnt = 0
            for a in itertools.product((0, 1), repeat=len(vs)):
                asg = dict(zip(vs, a))
                cnt += all(any(asg[v] == s for v, s in d) for d in loc)
            prod *= cnt
        total += prod
    return total, bmax

def test19():
    for trial in range(300):
        nv = random.randint(1, 9); m = random.randint(0, 10)
        cls = [rand_clause(nv, 3) for _ in range(m)]
        S = random.sample(range(nv), random.randint(0, nv))
        assert conditioned(nv, cls, S)[0] == brute(nv, cls)
    print("19a conditioning + component product = brute force count: 300 random formulas OK (free variables, empty clauses, S empty or full included)")
    for q in (2, 3):
        for trial in range(40 if q == 2 else 12):
            idx = lambda i, j: i*q+j; z = q*q
            def two_cnf(vs):
                cl = [((vs[t], random.randint(0, 1)), (vs[t+1], random.randint(0, 1))) for t in range(q-1)]
                for _ in range(random.randint(0, q)):
                    u, v = random.sample(vs, 2); cl.append(((u, random.randint(0, 1)), (v, random.randint(0, 1))))
                return cl
            R = [two_cnf([idx(i, j) for j in range(q)]) for i in range(q)]
            C = [two_cnf([idx(i, j) for i in range(q)]) for j in range(q)]
            cls = [c + ((z, 0),) for Ri in R for c in Ri] + [c + ((z, 1),) for Cj in C for c in Cj]
            def loc(cl, vs):
                return sum(all(any(dict(zip(vs, a))[v] == s for v, s in c) for c in cl)
                           for a in itertools.product((0, 1), repeat=len(vs)))
            pr = 1
            for i in range(q): pr *= loc(R[i], [idx(i, j) for j in range(q)])
            pc = 1
            for j in range(q): pc *= loc(C[j], [idx(i, j) for i in range(q)])
            cnt, b = conditioned(q*q+1, cls, [z])
            assert cnt == pr + pc == brute(q*q+1, cls) and b == q
            # no other single variable need work, but z must be recognizable: b == q for z
        print("19b grid family q=%d: count = prod #R_i + prod #C_j = brute force; residual components have exactly q variables" % q)
    # bramble of crosses in the q x q grid: pairwise touching, connected, hitting number q
    for q in (2, 3, 4):
        cross = {(i, j): frozenset([(i, t) for t in range(q)] + [(t, j) for t in range(q)]) for i in range(q) for j in range(q)}
        assert all(A & B for A in cross.values() for B in cross.values())
        cells = [(i, j) for i in range(q) for j in range(q)]
        hit = lambda H: all(set(H) & A for A in cross.values())
        assert not any(hit(H) for H in itertools.combinations(cells, q-1))
        assert any(hit(H) for H in itertools.combinations(cells, q))
        print("19c crosses of the %dx%d grid: pairwise intersecting, least hitting set = %d" % (q, q, q))

test17(); test18(); test19()
