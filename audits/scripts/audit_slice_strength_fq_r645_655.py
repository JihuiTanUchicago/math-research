"""Second AI audit, run 170: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1076 to 1167
(rounds 645 to 655: R137, star lemma cases, R138 / F056, rounds 649, 650, R139, R140).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r645_655.py

Exact subrank decisions: Q(T) >= r over F_p iff for some surjections F^n_f -> F^r
(one per coordinate, up to GL_r on the target: one RREF matrix per row space) the
image r x r x r tensor is GL_r^3-equivalent to <r>.  Equivalence test: the r slices
are independent, the slice span has exactly r rank-one points (projectively) and
their sum has rank r.
"""
import itertools, math, random, sys, time

def rank_mod(M, p):
    M = [list(r) for r in M]; rk = 0
    rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = None
        for i in range(rk, rows):
            if M[i][c] % p: piv = i; break
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(rows):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
        if rk == rows: break
    return rk

def rref_surjections(n, r, p):
    """all r x n RREF matrices of rank r over F_p (one per r-dimensional row space)"""
    out = []
    for piv in itertools.combinations(range(n), r):
        free = [(i, c) for i in range(r) for c in range(piv[i] + 1, n) if c not in piv]
        for vals in itertools.product(range(p), repeat=len(free)):
            M = [[0] * n for _ in range(r)]
            for i in range(r): M[i][piv[i]] = 1
            for (i, c), v in zip(free, vals): M[i][c] = v
            out.append(M)
    return out

def proj_points(r, p):
    pts = []
    for v in itertools.product(range(p), repeat=r):
        nz = [x for x in v if x]
        if nz and nz[0] == 1: pts.append(v)
    return pts

def is_unit(T, r, p, pts):
    """T[i][j][k], r x r x r: is T equivalent to <r>?"""
    ones = []
    for v in pts:
        M = [[sum(v[i] * T[i][j][k] for i in range(r)) % p for k in range(r)] for j in range(r)]
        rk = rank_mod(M, p)
        if rk == 0: return False
        if rk == 1:
            ones.append(M)
            if len(ones) > r: return False
    if len(ones) != r: return False
    S = [[sum(M[j][k] for M in ones) % p for k in range(r)] for j in range(r)]
    return rank_mod(S, p) == r

def dense(cells, dims):
    T = [[[0] * dims[2] for _ in range(dims[1])] for _ in range(dims[0])]
    for (a, b, c), v in cells.items(): T[a][b][c] = v
    return T

def Qge(cells, dims, r, p, limit=None):
    """exact decision Q(T) >= r over F_p; returns a witness triple or None"""
    if min(dims) < r: return None
    T = dense(cells, dims)
    SA, SB, SC = (rref_surjections(n, r, p) for n in dims)
    pts = proj_points(r, p)
    na, nb, nc = dims
    for A in SA:
        TA = [[[sum(A[i][a] * T[a][b][c] for a in range(na)) % p for c in range(nc)] for b in range(nb)] for i in range(r)]
        if rank_mod([[x for row in TA[i] for x in row] for i in range(r)], p) < r: continue
        for B in SB:
            TB = [[[sum(B[j][b] * TA[i][b][c] for b in range(nb)) % p for c in range(nc)] for j in range(r)] for i in range(r)]
            if rank_mod([[TB[i][j][c] for i in range(r) for c in range(nc)] for j in range(r)], p) < r: continue
            for C in SC:
                TC = [[[sum(C[k][c] * TB[i][j][c] for c in range(nc)) % p for k in range(r)] for j in range(r)] for i in range(r)]
                if is_unit(TC, r, p, pts): return (A, B, C)
    return None

def unit(r):
    return {(i, i, i): 1 for i in range(r)}

def add(T, U, s=1):
    out = dict(T)
    for k, v in U.items():
        out[k] = out.get(k, 0) + s * v
        if out[k] == 0: del out[k]
    return out

def rank1(x, y, z):
    return {(i, j, k): x[i] * y[j] * z[k] for i in range(len(x)) for j in range(len(y)) for k in range(len(z)) if x[i] * y[j] * z[k]}

def star(u, v, u1, v1, w, w1):
    return add(add(rank1(u, u1, w), rank1(u, v1, w1)), rank1(v, u1, w1))

def cycle_support(colours):
    """cells 0..n-1 in a cycle, colours[i] in {0,1,2} = coordinate shared by cells i, i+1"""
    n = len(colours); nxt = [0, 0, 0]; val = [[None] * 3 for _ in range(n)]
    for i in range(n):
        f = colours[i]; j = (i + 1) % n
        assert val[i][f] is None and val[j][f] is None, 'colouring not proper'
        val[i][f] = val[j][f] = nxt[f]; nxt[f] += 1
    for i in range(n):
        for f in range(3):
            if val[i][f] is None: val[i][f] = nxt[f]; nxt[f] += 1
    return {tuple(v): 1 for v in val}, tuple(nxt)

W = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
def shift(T, s): return {(a + s[0], b + s[1], c + s[2]): v for (a, b, c), v in T.items()}

def t_controls():
    print('T0 controls for the exact decision procedure')
    assert Qge(unit(3), (3, 3, 3), 3, 2) and Qge(unit(3), (3, 3, 3), 3, 3)
    assert Qge(W, (2, 2, 2), 2, 2) is None and Qge(W, (2, 2, 2), 2, 3) is None
    # <3> hidden by random invertible changes in format 4x4x4 (plus a junk term killed by the kernel)
    rng = random.Random(1)
    for p in (2, 3):
        for _ in range(5):
            while True:
                G = [[[rng.randrange(p) for _ in range(4)] for _ in range(4)] for _ in range(3)]
                if all(rank_mod(g, p) == 4 for g in G): break
            T = {}
            base = add(unit(3), {(3, 3, 3): 1})          # <4>, so Q >= 3 and Q >= 4
            for (a, b, c), v in base.items():
                for i in range(4):
                    for j in range(4):
                        for k in range(4):
                            x = v * G[0][i][a] * G[1][j][b] * G[2][k][c] % p
                            if x: T[(i, j, k)] = (T.get((i, j, k), 0) + x) % p
            assert Qge(T, (4, 4, 4), 4, p) is not None
    # F052: e000 + e111 + e222 + e012 has Q = 2 (audited in run 168)
    F052 = add(unit(3), {(0, 1, 2): 1})
    assert Qge(F052, (3, 3, 3), 3, 2) is None and Qge(F052, (3, 3, 3), 2, 2) is not None
    print('  ok')

def t_star_cases():
    print('T1 round 647: proved cases (i), (ii) of the star lemma, explicit maps, F_2, F_3, F_5, F_7')
    rng = random.Random(2); n = 0
    for p in (2, 3, 5, 7):
        for _ in range(400):
            r = rng.randrange(2, 6)
            vec = lambda: [rng.randrange(p) for _ in range(r)]
            u, v, u1, v1, w, w1 = (vec() for _ in range(6))
            pair = rng.choice(['uu1', 'uw1', 'u1w1'])
            names = {'u': u, 'u1': u1, 'w1': w1}
            x, y = {'uu1': (u, u1), 'uw1': (u, w1), 'u1w1': (u1, w1)}[pair]
            i0 = rng.randrange(r); x[i0] = rng.randrange(1, p); y[i0] = rng.randrange(1, p)
            S = star(u, v, u1, v1, w, w1); A = add(unit(r), S, -1)
            idx = [j for j in range(r) if j != i0]
            def kill(vv):   # alpha_j = e_j^* - (vv_j / vv_i0) e_i0^*
                inv = pow(vv[i0], p - 2, p)
                return [[(1 if c == j else 0) - (vv[j] * inv if c == i0 else 0) for c in range(r)] for j in idx]
            plain = [[1 if c == j else 0 for c in range(r)] for j in idx]
            maps = {'uu1': (kill(u), kill(u1), plain), 'uw1': (kill(u), plain, kill(w1)), 'u1w1': (plain, kill(u1), kill(w1))}[pair]
            out = {}
            for (a, b, c), val in A.items():
                for i in range(r - 1):
                    if maps[0][i][a] % p == 0: continue
                    for j in range(r - 1):
                        if maps[1][j][b] % p == 0: continue
                        for k in range(r - 1):
                            t = val * maps[0][i][a] * maps[1][j][b] * maps[2][k][c] % p
                            if t: out[(i, j, k)] = (out.get((i, j, k), 0) + t) % p
            out = {k: v for k, v in out.items() if v}
            assert out == unit(r - 1), (p, r, pair)
            n += 1
    print('  %d random stars with a common support index: restriction is exactly <r-1>' % n)

U = [1, 0, 0, 0, 0]; V = [1, 0, 1, 1, 1]; U1 = [0, 0, 1, 0, 1]; V1 = [0, 1, 1, 0, 1]
Wv = [0, 0, 1, 1, 1]; W1 = [0, 1, 0, 1, 0]

def t_r138():
    print('T2 round 648: R138')
    S = star(U, V, U1, V1, Wv, W1)
    A = add(unit(5), S, -1)
    print('  entries of S over Z: values', sorted(set(S.values())), ' entries of A = <5> - S over Z: values', sorted(set(A.values())))
    print('  cells of A with |entry| >= 2:', sorted((k, v) for k, v in A.items() if abs(v) >= 2))
    # supports of u, u', w' pairwise disjoint
    sup = lambda x: {i for i in range(5) if x[i]}
    assert not (sup(U) & sup(U1)) and not (sup(U) & sup(W1)) and not (sup(U1) & sup(W1))
    # W (+) A restricts to <5>: W-basis -> (u, v), (u', v'), (w', w); A -> identity
    M = [(U, V), (U1, V1), (W1, Wv)]
    img = dict(A)
    for (a, b, c), val in W.items():
        img = add(img, rank1(M[0][a], M[1][b], M[2][c]), val)
    assert img == unit(5)
    print('  image of W (+) A under (x, y) -> Mx + y equals <5> over Z: True')
    A2 = {k: v % 2 for k, v in A.items() if v % 2}
    print('  A mod 2 has %d cells' % len(A2))
    t = time.time()
    res = Qge(A2, (5, 5, 5), 4, 2)
    print('  exact decision Q_F2(A) >= 4 (31^3 kernel triples):', res is not None, ' [%.0f s]' % (time.time() - t))
    assert res is None
    # positive controls of the same size: <5> - S' with u, u' sharing a support index (star lemma case (i))
    S2 = star([1, 0, 1, 0, 0], V, U1, V1, Wv, W1)
    A3 = add(unit(5), S2, -1); A3 = {k: v % 2 for k, v in A3.items() if v % 2}
    assert Qge(A3, (5, 5, 5), 4, 2) is not None
    print('  positive control (u replaced by e0 + e2, common index with u\'): Q_F2 >= 4 found: True')
    return A

def t_ar(A):
    print('T3 round 650: analytic rank of A = <5> - S (integer tensor reduced mod p)')
    T = dense(A, (5, 5, 5))
    for p in (2, 3, 5, 7, 11):
        cnt = 0
        for x in itertools.product(range(p), repeat=5):
            Mx = [[sum(x[a] * T[a][b][c] for a in range(5)) % p for c in range(5)] for b in range(5)]
            cnt += p ** (5 - rank_mod(Mx, p))
        ar = 10 - math.log(cnt, p)
        print('  p = %2d: #{(x,y): T(x,y,.) = 0} = %d, AR = %.3f' % (p, cnt, ar))

def entropy(q):
    return -sum(x * math.log2(x) for x in q if x > 1e-300)

def marg(cells, P, f):
    m = {}
    for c, pc in zip(cells, P): m[c[f]] = m.get(c[f], 0.0) + pc
    return m

def max_theta(cells, th, iters=6000):
    n = len(cells); P = [1.0 / n] * n; eta = 0.3
    for it in range(iters):
        ms = [marg(cells, P, f) for f in range(3)]
        g = [-sum(th[f] * (math.log2(max(ms[f][c[f]], 1e-300))) for f in range(3)) for c in cells]
        mx = max(g); Wt = [pc * 2 ** (eta * (gc - mx)) for pc, gc in zip(P, g)]
        s = sum(Wt); P = [x / s for x in Wt]
    ms = [marg(cells, P, f) for f in range(3)]
    return sum(th[f] * entropy(ms[f].values()) for f in range(3)), [entropy(ms[f].values()) for f in range(3)], P

def minimax(cells, grid=20):
    best = None
    for i in range(grid + 1):
        for j in range(grid + 1 - i):
            th = (i / grid, j / grid, 1 - (i + j) / grid)
            val = max_theta(cells, th, 600)[0]
            if best is None or val < best[0]: best = (val, th)
    # local refinement
    val, th = best; step = 1.0 / grid
    while step > 2e-3:
        improved = False
        for d in ((1, -1, 0), (-1, 1, 0), (1, 0, -1), (-1, 0, 1), (0, 1, -1), (0, -1, 1)):
            t2 = tuple(th[f] + step * d[f] for f in range(3))
            if min(t2) < 0: continue
            v2 = max_theta(cells, t2, 600)[0]
            if v2 < val - 1e-9: val, th, improved = v2, t2, True
        if not improved: step /= 2
    return max_theta(cells, th, 6000)[0], th

def t_r139():
    print('T4 round 652: R139')
    for k in range(1, 7):
        col = [0, 1] * k + [2]
        cells, dims = cycle_support(col)
        assert dims == (k + 1, k + 1, 2 * k)
        cl = list(cells)   # insertion order = cycle order x_0 .. x_2k
        P = [1.0 / (k + 1) if i % 2 == 0 else 0.0 for i in range(2 * k + 1)]
        H = [entropy(marg(cl, P, f).values()) for f in range(3)]
        assert abs(H[0] - math.log2(k + 1)) < 1e-12 and abs(H[1] - math.log2(k + 1)) < 1e-12
        assert abs(H[2] - (math.log2(k + 1) - 2.0 / (k + 1))) < 1e-12
    print('  k = 1..6: format (k+1, k+1, 2k); at the forced point H_1 = H_2 = log(k+1), H_3 = log(k+1) - 2/(k+1): ok')
    for k in (1, 2, 3, 4):
        cells, dims = cycle_support([0, 1] * k + [2])
        val, th = minimax(list(cells), 8)
        print('  k = %d: min over theta of max_P sum theta_f H(P_f) ~ %.4f bits, 2^ = %.3f (k + 1 = %d), theta ~ (%.3f, %.3f, %.3f)' % (k, val, 2 ** val, k + 1, th[0], th[1], th[2]))
    for name, col in (('C7 counts (2,2,3)', [0, 2, 1, 0, 2, 1, 2]), ('C9 counts (3,3,3)', [0, 1, 2] * 3), ('C3 + C3', None)):
        if col is None:
            cells = list(add(W, shift(W, (2, 2, 2))))
        else:
            cells = list(cycle_support(col)[0])
        val, th = minimax(cells, 8)
        print('  %s: 2^minimax ~ %.3f' % (name, 2 ** val))
    print('  exact decisions for odd cycles (this audit, kernel enumeration):')
    for name, col, r, ps in (('C5 (1,2,2)', [0, 1, 0, 1, 2], 3, (2, 3)), ('C5 (2,2,1) other order', [0, 1, 2, 0, 1], 3, (2, 3)),
                             ('C7 (3,3,1)', [0, 1] * 3 + [2], 4, (2,)), ('C7 (2,2,3)', [0, 2, 1, 0, 2, 1, 2], 4, (2,))):
        cells, dims = cycle_support(col)
        for p in ps:
            t = time.time()
            res = Qge(cells, dims, r, p)
            low = Qge(cells, dims, r - 1, p) if r - 1 <= 3 and max(dims) <= 4 else 'skipped (alpha is a lower bound by hand)'
            print('    %s format %s: Q_F%d >= %d: %s; Q >= %d: %s [%.0f s]' % (name, dims, p, r, res is not None, r - 1, low if isinstance(low, str) else (low is not None), time.time() - t))
            assert res is None

def t_r140():
    print('T5 rounds 646, 655: Q(W (+) W) = 2')
    WW = add(W, shift(W, (2, 2, 2)))
    for p in (2, 3):
        t = time.time()
        r3 = Qge(WW, (4, 4, 4), 3, p)
        r2 = Qge(WW, (4, 4, 4), 2, p) if p <= 3 else 'skipped'
        print('  F_%d: Q >= 3: %s; Q >= 2: %s [%.0f s]' % (p, r3 is not None, r2 if isinstance(r2, str) else (r2 is not None), time.time() - t))
        assert r3 is None
    # the linear algebra facts used in the proof, symbolic in s1, t1, s2, t2 over F_p samples
    rng = random.Random(5)
    for p in (2, 3, 5, 7):
        for _ in range(300):
            s1, t1, s2, t2 = (rng.randrange(p) for _ in range(4))
            Mx = [[s1, t1, 0, 0], [t1, 0, 0, 0], [0, 0, s2, t2], [0, 0, t2, 0]]
            rk = rank_mod(Mx, p)
            assert rk == (2 if t1 else (1 if s1 else 0)) + (2 if t2 else (1 if s2 else 0))
            assert (rk <= 3) == (t1 * t2 % p == 0)
            assert Mx[1][1] == Mx[1][3] == Mx[3][3] == 0 and [Mx[i][1] for i in range(4)] == [t1, 0, 0, 0]
    print('  rank of diag(N1, N2) = rank N1 + rank N2, rank <= 3 iff t1 t2 = 0, zero pattern: ok')

if __name__ == '__main__':
    t_controls(); t_star_cases(); A = t_r138(); t_ar(A); t_r139(); t_r140()
    print('ALL TESTS PASSED')
