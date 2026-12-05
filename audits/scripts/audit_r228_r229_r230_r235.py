#!/usr/bin/env python3
"""Auditor script, run 50 (2026-12-05).  Standard library only.
Modes:
  graphs  QFULL   R228 data: Q of graph tensors by the exact program audit_subrank_full_third.c (path QFULL)
  r229    QFULL   R229: Q >= 3 implies nu^(p)_f >= 3 for all f, random 4 x 4 x 3 tensors over F2, F3, F5
  nphi            R229: N(phi) divisible by prod m_j! over Z for odd d, not for even d
  r230            R230: nu, nu^(p)_f and the idempotent restriction for F_p[Z/m]
  vdm             R235: bad parameters of the family V_t[i][j] = t^(i(j-1))
  proj            R235: sequential projection lemma on planted instances over F_32003
"""
import sys, itertools, random, subprocess
sys.dont_write_bytecode = True

# ---------- graph tensors (R100 / term_rank_char2.tex section 5): edge uv -> cell (u, v, private index) ----------
def graph_tensor(colours, edges):
    idx = {1: {}, 2: {}, 3: {}}
    def ix(c, key): return idx[c].setdefault(key, len(idx[c]))
    cells = []
    for e, (u, v) in enumerate(edges):
        cu, cv = colours[u], colours[v]; assert cu != cv
        h = 6 - cu - cv
        cell = [None] * 3
        cell[cu - 1] = ix(cu, ('v', u)); cell[cv - 1] = ix(cv, ('v', v)); cell[h - 1] = ix(h, ('e', e))
        cells.append(tuple(cell))
    return cells, [len(idx[c]) for c in (1, 2, 3)]

def qfull(exe, p, cells_list, dims, q, third):
    """cells_list: list of dicts cell -> coefficient; 'third' = factor (0, 1, 2) of side q put last."""
    order = [f for f in range(3) if f != third] + [third]
    n1, n2, n3 = (dims[f] for f in order); assert n3 == q
    lines = ["%d %d %d %d %d" % (p, n1, n2, q, len(cells_list))]
    for cells in cells_list:
        T = [0] * (n1 * n2 * q)
        for cell, co in cells.items():
            a, b, c = (cell[f] for f in order); T[(a * n2 + b) * q + c] = co % p
        lines.append(" ".join(map(str, T)))
    out = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True, text=True).stdout.split()
    return [int(x) for x in out]

GRAPHS = {
    'triangle': ({0: 1, 1: 2, 2: 3}, [(0, 1), (1, 2), (0, 2)]),
    'C5': ({0: 1, 1: 2, 2: 1, 3: 2, 4: 3}, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    'prism-v0': ({1: 2, 2: 3, 3: 2, 4: 3, 5: 1}, [(1, 2), (3, 4), (4, 5), (3, 5), (1, 4), (2, 5)]),
    'P3': ({0: 1, 1: 2, 2: 1}, [(0, 1), (1, 2)]),
}
def mode_graphs(exe):
    for name, (col, edges) in GRAPHS.items():
        cells, dims = graph_tensor(col, edges)
        print(name, 'format', dims, 'cells', cells)
        for q in (1, 2, 3):
            if q not in dims: continue
            third = dims.index(q)
            for p in (2, 3, 5, 7):
                r = qfull(exe, p, [{c: 1 for c in cells}], dims, q, third)[0]
                print('   F%d  Q >= %d : %s' % (p, q, bool(r)))

# ---------- R229 ----------
def nu_p(cells, f, p, target):
    """is there a set of 'target' cells pairwise distinct in the coordinates != f with every f-value <= p-1 times"""
    others = [g for g in range(3) if g != f]
    for S in itertools.combinations(cells, target):
        if all(len({c[g] for c in S}) == target for g in others):
            cnt = {}
            for c in S: cnt[c[f]] = cnt.get(c[f], 0) + 1
            if max(cnt.values()) <= p - 1: return True
    return False
def mode_r229(exe):
    rng = random.Random(229)
    dims = [4, 4, 3]; q = 3
    for p, N in ((2, 400), (3, 400), (5, 120)):
        tens = []
        for t in range(N):
            if t % 2 == 0:   # random sparse
                k = rng.randint(3, 9)
                cells = rng.sample(list(itertools.product(range(4), range(4), range(3))), k)
            else:            # three cells forming a transversal in two coordinates, plus noise, scrambled a little
                cells = [(i, i, rng.randrange(3)) for i in range(3)] + \
                        rng.sample(list(itertools.product(range(4), range(4), range(3))), rng.randint(1, 5))
                cells = list(set(cells))
            tens.append({c: rng.randrange(1, p) for c in cells})
        res = qfull(exe, p, tens, dims, q, 2)
        yes = viol = sens = 0
        for T, r in zip(tens, res):
            cells = list(T)
            nus = [nu_p(cells, f, p, 3) for f in range(3)]
            free = [nu_p(cells, f, 10 ** 9, 3) for f in range(3)]
            if all(free) and not all(nus): sens += 1
            if r:
                yes += 1
                if not all(nus): viol += 1; print('VIOLATION', p, T)
        print('F%d: %d tensors 4x4x3, Q >= 3 for %d, characteristic-sensitive (free-factor bound >= 3 for all f, '
              'nu^(p)_f < 3 for some f) %d, violations of R229: %d' % (p, N, yes, sens, viol))

def perm_sign(s):
    sg = 1; s = list(s)
    for i in range(len(s)):
        while s[i] != i:
            j = s[i]; s[i], s[j] = s[j], s[i]; sg = -sg
    return sg
def mode_nphi():
    rng = random.Random(1)
    from math import factorial
    for d in (3, 4, 5):
        for q in ((2, 3, 4) if d == 3 else (2, 3)):
            perms = list(itertools.permutations(range(q))); sgn = {s: perm_sign(s) for s in perms}
            bad = tests = nonzero = 0
            for trial in range(6 if (d, q) != (5, 3) else 2):
                X = {}
                def x(*a):
                    if a not in X: X[a] = rng.randint(-3, 3)
                    return X[a]
                for phi in itertools.product(range(q), repeat=q):
                    fib = {}
                    for i in phi: fib[i] = fib.get(i, 0) + 1
                    g = 1
                    for m in fib.values(): g *= factorial(m)
                    if g == 1: continue
                    N = 0
                    for sig in itertools.product(perms, repeat=d - 1):
                        t = 1
                        for s in sig: t *= sgn[s]
                        for i in range(q):
                            t *= x(phi[i], *[s[i] for s in sig])
                            if t == 0: break
                        N += t
                    tests += 1
                    if N % g: bad += 1
                    if N: nonzero += 1
            print('d = %d, q = %d: %d pairs (X, phi) with a repeated value, N(phi) not divisible by prod m_j!: %d; N(phi) != 0: %d'
                  % (d, q, tests, bad, nonzero))

def mode_r230():
    for p, m in ((3, 2), (5, 2), (5, 4), (7, 2), (7, 6), (13, 4), (13, 6), (7, 3), (11, 5)):
        cells = [(a, b, (a + b) % m) for a in range(m) for b in range(m)]
        # nu: largest partial transversal (sigma partial injective with distinct sums)
        best = 0
        def rec(a, usedb, useds, size):
            nonlocal best
            if size + (m - a) <= best: return
            if a == m: best = max(best, size); return
            for b in range(m):
                if not usedb >> b & 1 and not useds >> ((a + b) % m) & 1:
                    rec(a + 1, usedb | 1 << b, useds | 1 << ((a + b) % m), size + 1)
            rec(a + 1, usedb, useds, size)
        rec(0, 0, 0, 0)
        nup = []
        for f in range(3):
            # a set of m cells distinct in the other two coordinates always exists; multiplicity <= m in f
            nup.append(m if m <= p - 1 else None)
        # idempotents: needs a primitive m-th root of unity in F_p
        Q = None
        if (p - 1) % m == 0:
            w = next(x for x in range(1, p) if pow(x, m, p) == 1 and all(pow(x, k, p) != 1 for k in range(1, m)))
            # A[i][a] = w^(i a): characters; (A x A x A') T with A'[l][c] = m^-1 w^(-l c)
            minv = pow(m, p - 2, p)
            ok = True
            for i in range(m):
                for j in range(m):
                    for l in range(m):
                        s = 0
                        for a in range(m):
                            for b in range(m):
                                s += pow(w, i * a + j * b, p) * minv * pow(w, (-l * ((a + b) % m)) % m, p)
                        # sum_a,b w^(ia+jb-l(a+b)) / m = m [i = l][j = l]
                        if s % p != (m % p if i == j == l else 0): ok = False
            Q = m if ok else '?'
        print('p = %d, m = %d: nu = %d, nu^(p)_f = %s, restriction to m<m> by characters: Q = %s'
              % (p, m, best, nup[0], Q))

# ---------- R235 ----------
def rank_mod(M, p):
    M = [r[:] for r in M]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = pow(M[r][c], p - 2, p); M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
def mode_vdm():
    rng = random.Random(235)
    for p, n, m in ((101, 5, 2), (101, 5, 3), (211, 6, 3), (499, 7, 3), (499, 6, 4)):
        D = (n - 1) * m * (m + 1) // 2
        worst = 0; cnt = 0
        for trial in range(60):
            r = rng.randint(1, m)
            if trial % 3 == 0:    # coordinate subspace
                S = rng.sample(range(n), r); B = [[int(j == s) for j in range(n)] for s in S]
            elif trial % 3 == 1:  # sparse 0/1 combinations
                B = [[rng.randrange(2) for j in range(n)] for _ in range(r)]
            else:
                B = [[rng.randrange(p) for j in range(n)] for _ in range(r)]
            if rank_mod(B, p) < r: continue
            cnt += 1
            bad = 0
            for t in range(p):
                V = [[pow(t, i * j, p) for j in range(n)] for i in range(1, m + 1)]   # t^(i(j-1)), j-1 = 0..n-1
                img = [[sum(V[i][j] * b[j] for j in range(n)) % p for i in range(m)] for b in B]
                if rank_mod(img, p) < r: bad += 1
            worst = max(worst, bad)
        print('F%d, n = %d, m = %d: %d subspaces, largest number of bad t = %d, bound D = %d, D < p: %s'
              % (p, n, m, cnt, worst, D, D < p))
        assert worst <= D

def solve_mod(A, b, p):
    """one solution x of A x = b (A list of rows), or None"""
    n = len(A[0]); M = [A[i][:] + [b[i]] for i in range(len(A))]; r = 0; piv = []
    for c in range(n):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], p - 2, p); M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    if any(row[n] % p for row in M[r:]): return None
    x = [0] * n
    for i, c in enumerate(piv): x[c] = M[i][n]
    return x
def contract(T, dims, maps, p):
    """apply maps[f] (list of rows) in factor f to T (dict)"""
    for f in range(3):
        if maps[f] is None: continue
        new = {}
        for cell, v in T.items():
            for i, row in enumerate(maps[f]):
                co = row[cell[f]]
                if co:
                    c2 = cell[:f] + (i,) + cell[f + 1:]
                    new[c2] = (new.get(c2, 0) + co * v) % p
        T = {c: v for c, v in new.items() if v}
    return T
def mode_proj():
    p = 32003; rng = random.Random(987); k = 2; m = k * k
    for family in ('random', 'vandermonde'):
        fails = notinj = 0; trials = 30
        for trial in range(trials):
            n = [rng.randint(5, 7) for _ in range(3)]
            # T = (P1 x P2 x P3)(<k> + noise in the complementary block), witness = first k rows of the inverses;
            # equivalently: T random with a planted witness W_f (k x n_f): build T0 = <k> (+) R, random invertible P_f
            T0 = {(i, i, i): 1 for i in range(k)}
            for _ in range(12):
                c = tuple(rng.randrange(k, n[f]) for f in range(3)); T0[c] = rng.randrange(1, p)
            P = []; W = []
            for f in range(3):
                while True:
                    M = [[rng.randrange(p) for _ in range(n[f])] for _ in range(n[f])]
                    if rank_mod(M, p) == n[f]: break
                P.append(M)
                # witness rows w with w P = e_i (i < k)
                Mt = [[M[r][c] for r in range(n[f])] for c in range(n[f])]
                W.append([solve_mod(Mt, [int(j == i) for j in range(n[f])], p) for i in range(k)])
            T = contract(T0, n, P, p)
            assert contract(T, n, W, p) == {(i, i, i): 1 for i in range(k)}
            # sequential projection: factor 3, then 1, then 2 (as in the proof)
            ok = True
            for f in (2, 0, 1):
                if family == 'random':
                    pi = [[rng.randrange(1, 2 * 3 * m + 1) for _ in range(n[f])] for _ in range(m)]
                else:
                    t = rng.randrange(2, 200)
                    pi = [[pow(t, i * j, p) for j in range(n[f])] for i in range(1, m + 1)]
                # vectors v = T(witness rows of the other two factors, .) in F^{n_f}
                others = [g for g in range(3) if g != f]
                maps = [None] * 3
                for g in others: maps[g] = W[g]
                V = contract(T, n, maps, p)
                vecs = {}
                for cell, v in V.items():
                    key = tuple(cell[g] for g in others); vecs.setdefault(key, [0] * n[f])[cell[f]] = v
                keys = sorted(vecs); U = [vecs[kk] for kk in keys]
                img = [[sum(row[j] * u[j] for j in range(n[f])) % p for row in pi] for u in U]
                if rank_mod(img, p) < rank_mod(U, p): notinj += 1
                # new witness rows on the projected factor: w'_l . pi(v_key) = [key = (l, l)]
                Wn = [solve_mod(img, [int(kk == (l, l)) for kk in keys], p) for l in range(k)]
                if any(w is None for w in Wn): ok = False; break
                maps = [None] * 3; maps[f] = pi
                T = contract(T, n, maps, p); n[f] = m; W[f] = Wn
            if ok: ok = contract(T, n, W, p) == {(i, i, i): 1 for i in range(k)}
            if not ok: fails += 1
        print('%s maps, k = 2, format about 6^3 -> 4 x 4 x 4 over F_%d: %d trials, non-injective steps %d, '
              'final witness check failed %d' % (family, p, trials, notinj, fails))

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'graphs': mode_graphs(sys.argv[2])
    elif mode == 'r229': mode_r229(sys.argv[2])
    elif mode == 'nphi': mode_nphi()
    elif mode == 'r230': mode_r230()
    elif mode == 'vdm': mode_vdm()
    elif mode == 'proj': mode_proj()

# ---------- controls for audit_subrank_full_third.c ----------
def brute_q2(T, dims, p):
    """Q >= 2 for a tensor of format n1 x n2 x 2 by enumeration of all A1, A2 (2 x n) and the criterion
    'both M_c diagonal and D invertible' evaluated directly (no projective reduction, no Rado)."""
    n1, n2, _ = dims
    rows1 = list(itertools.product(range(p), repeat=n1)); rows2 = list(itertools.product(range(p), repeat=n2))
    # UT[u][c][b]
    def ut(u): return [[sum(u[a] * T.get((a, b, c), 0) for a in range(n1)) % p for b in range(n2)] for c in range(2)]
    UT = {u: ut(u) for u in rows1}
    def dot(x, y): return sum(a * b for a, b in zip(x, y)) % p
    for u0 in rows1:
        for u1 in rows1:
            # a0 must kill u1 T_c, a1 must kill u0 T_c
            c0 = [a for a in rows2 if dot(UT[u1][0], a) == 0 and dot(UT[u1][1], a) == 0]
            c1 = [a for a in rows2 if dot(UT[u0][0], a) == 0 and dot(UT[u0][1], a) == 0]
            d0 = {(dot(UT[u0][0], a), dot(UT[u0][1], a)) for a in c0}
            d1 = {(dot(UT[u1][0], a), dot(UT[u1][1], a)) for a in c1}
            for x in d0:
                for y in d1:
                    if (x[0] * y[1] - x[1] * y[0]) % p: return 1
    return 0
def mode_controls(exe):
    rng = random.Random(50)
    # (a) planted positives and near-negatives in format 4 x 4 x 3
    for p in (2, 3, 5, 7):
        tens = []; expect = []
        for trial in range(20):
            base = {(i, i, i): 1 for i in range(3)}
            if trial % 2: del base[(2, 2, 2)]; base[(3, 3, 2)] = 0   # Q = 2 < 3 (flattening rank 2)
            n = [4, 4, 3]; P = []
            for f in range(3):
                while True:
                    M = [[rng.randrange(p) for _ in range(n[f])] for _ in range(n[f])]
                    if rank_mod(M, p) == n[f]: break
                P.append(M)
            tens.append(contract({c: v for c, v in base.items() if v}, n, P, p)); expect.append(1 - trial % 2)
        res = qfull(exe, p, tens, [4, 4, 3], 3, 2)
        print('F%d planted controls 4x4x3: agree with expectation on %d of %d' %
              (p, sum(a == b for a, b in zip(res, expect)), len(res)))
    # (b) comparison with direct enumeration, format 3 x 3 x 2, q = 2
    for p, N in ((2, 300), (3, 12)):
        tens = []
        for _ in range(N):
            cells = rng.sample(list(itertools.product(range(3), range(3), range(2))), rng.randint(2, 7))
            tens.append({c: rng.randrange(1, p) for c in cells})
        res = qfull(exe, p, tens, [3, 3, 2], 2, 2)
        br = [brute_q2(T, [3, 3, 2], p) for T in tens]
        print('F%d, 3x3x2, q = 2: %d tensors, C program = direct enumeration on %d, Q >= 2 for %d'
              % (p, N, sum(a == b for a, b in zip(res, br)), sum(br)))
if __name__ == '__main__' and sys.argv[1] == 'controls': mode_controls(sys.argv[2])

def mode_r229b(exe):
    """targeted family for p = 3: one third-direction slice carries a transversal pattern, the other two slices
    carry one cell each; keep supports with nu^(3)_3 < 3 (every admissible triple is monochromatic in f = 3)."""
    rng = random.Random(2290)
    sup = []
    while len(sup) < 150:
        s0 = [(a, b, 0) for a in range(3) for b in range(3) if rng.random() < 0.6]
        cells = list(set(s0 + [(rng.randrange(3), rng.randrange(3), 1), (rng.randrange(3), rng.randrange(3), 2)]))
        if nu_p(cells, 2, 10 ** 9, 3) and not nu_p(cells, 2, 3, 3): sup.append(cells)
    for p in (3, 5, 7):
        tens = [{c: rng.randrange(1, p) for c in cells} for cells in sup for _ in range(3)]
        res = qfull(exe, p, tens, [3, 3, 3], 3, 2)
        print('F%d: %d tensors on %d supports with nu^(3)_3 = 2 < free-factor bound 3: Q >= 3 for %d'
              % (p, len(tens), len(sup), sum(res)))
        if p != 3 and sum(res):
            i = res.index(1); print('   example with Q = 3 over F%d:' % p, sorted(tens[i].items()))
if __name__ == '__main__' and sys.argv[1] == 'r229b': mode_r229b(sys.argv[2])
