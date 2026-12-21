#!/usr/bin/env python3
"""Audit pass 2 of papers/quartic_strength_hardness.tex (run 339).
Executes the proof of Theorem 3 (high-rank forcing), direction (=>), on planted lifts over F_p
(p = 3, 5, 7): lifts with nonzero mixed parts gamma_j, nonzero pure-Y kernel part K, nonzero R,
in a random basis of H (Omega a general nondegenerate form).  Every displayed identity of the
proof is checked exactly, and the final formula
    Q_X = 2 sum_i A_i alpha(h'_i) + mu((alpha (x) alpha) Omega_0^{-1})
is multiplied out.  Also: Lemma 2 in the sharp form rank K#(u.u) <= rank K, the probe ranks,
and Lemma 1 (general field) by brute force over F_3.
Standard library only.  Usage: python3 audit_quartic_paper_pass2_force.py"""
import random, itertools, sys

def inv(a, p): return pow(a % p, p - 2, p)

# ---------- polynomials: dict {sorted tuple of variable indices: coefficient} ----------
def padd(f, g, p, c=1):
    h = dict(f)
    for m, v in g.items():
        w = (h.get(m, 0) + c * v) % p
        if w: h[m] = w
        else: h.pop(m, None)
    return h
def pmul(f, g, p):
    h = {}
    for m1, v1 in f.items():
        for m2, v2 in g.items():
            m = tuple(sorted(m1 + m2)); h[m] = (h.get(m, 0) + v1 * v2) % p
    return {m: v for m, v in h.items() if v}
def pscale(f, c, p): return {m: (v * c) % p for m, v in f.items() if (v * c) % p}
def lincomb(coeffs, polys, p):
    h = {}
    for c, f in zip(coeffs, polys):
        if c % p: h = padd(h, f, p, c)
    return h

# ---------- linear algebra mod p ----------
def rref(M, p, ncols=None):
    M = [r[:] for r in M]; piv = []; r = 0
    nc = len(M[0]) if M else 0
    if ncols is None: ncols = nc
    for c in range(ncols):
        s = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if s is None: continue
        M[r], M[s] = M[s], M[r]
        iv = inv(M[r][c], p); M[r] = [(x * iv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M, piv
def rank(M, p):
    if not M: return 0
    return len(rref(M, p)[1])
def solve(A, b, p):
    """one solution x of A x = b, or None"""
    if not A: return None
    n = len(A[0]); M, piv = rref([r[:] + [bb] for r, bb in zip(A, b)], p, n)
    for row in M:
        if all(x == 0 for x in row[:n]) and row[n] % p: return None
    x = [0] * n
    for i, c in enumerate(piv): x[c] = M[i][n]
    return x
def nullspace(A, n, p):
    if not A: return [[int(i == j) for j in range(n)] for i in range(n)]
    M, piv = rref(A, p); free = [c for c in range(n) if c not in piv]; out = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][f]) % p
        out.append(v)
    return out
def matinv(A, p):
    n = len(A); M, piv = rref([A[i][:] + [int(i == j) for j in range(n)] for i in range(n)], p, n)
    assert len(piv) == n
    return [r[n:] for r in M]
def matmul(A, B, p): return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A]
def transpose(A): return [list(c) for c in zip(*A)]
def qrank(q, nvars, p):
    """rank of a quadratic form (char != 2)"""
    h = inv(2, p); M = [[0] * nvars for _ in range(nvars)]
    for (a, b), v in q.items():
        if a == b: M[a][a] = v
        else: M[a][b] = M[b][a] = (v * h) % p
    return rank(M, p)

# ---------- the experiment ----------
def run(p, nx, ell, k, r0, extra_y, rng):
    ny = ell + (ell + k - 1) + extra_y; n = nx + ny
    U = [nx + j for j in range(ell)]; Vv = [nx + ell + j for j in range(ell + k - 1)]
    monX = [(a, b) for a in range(nx) for b in range(a, nx)]
    monY = [(a, b) for a in range(nx, n) for b in range(a, n)]
    iY = {m: i for i, m in enumerate(monY)}; iX = {m: i for i, m in enumerate(monX)}
    randq = lambda mons: {m: c for m in mons for c in [rng.randrange(p)] if c}
    A = []
    while True:
        A = [randq(monX) for _ in range(k)]
        if rank([[a.get(m, 0) for m in monX] for a in A], p) == k: break
    B = [{tuple(sorted((U[j], Vv[j + i]))): 1 for j in range(ell)} for i in range(k)]
    # probe ranks: every nonzero combination has rank 2 ell (checked on all combinations when few)
    combos = itertools.product(range(p), repeat=k) if p ** k <= 400 else [[rng.randrange(p) for _ in range(k)] for _ in range(200)]
    for g in combos:
        if any(g): assert qrank(lincomb(g, B, p), n, p) == 2 * ell
    Phi = [randq(monX) for _ in range(r0)]; cPhi = [rng.randrange(1, p) for _ in range(r0)]
    Hs = [randq(monX) for _ in range(k)]
    QX = {}
    for c, f in zip(cPhi, Phi): QX = padd(QX, pmul(f, f, p), p, c)
    for a, h in zip(A, Hs): QX = padd(QX, pmul(a, h, p), p, -1)
    Qhat = dict(QX)
    for a, b in zip(A, B): Qhat = padd(Qhat, pmul(a, b, p), p)
    # lift: T_0, the k products A_i (B_i - H_i), a kernel element with mixed parts, a pure-Y kernel element
    half = inv(2, p)
    psi = list(Phi); blocks = [[[c]] for c in cPhi]
    for a, b, h in zip(A, B, Hs):
        psi += [a, padd(b, h, p, -1)]; blocks.append([[0, half], [half, 0]])
    ya, yb = rng.sample(range(nx, n), 2); x0, x1 = rng.sample(range(nx), 2)
    m = lambda *v: tuple(sorted(v))
    g1 = {m(x0, ya): 1, m(x1, yb): 1}; g2 = {m(x0, ya): 1, m(x1, yb): p - 1}
    a1 = {m(x0, x1): 1, m(ya, yb): 1}; b1 = {m(x0, x1): 1, m(ya, yb): p - 1}
    psi += [g1, g2, a1, b1]; blocks += [[[1]], [[p - 1]], [[p - 1]], [[1]]]
    y = rng.sample(range(nx, n), 4)
    psi += [{m(y[0], y[1]): 1, m(y[2], y[3]): 1}, {m(y[0], y[1]): 1, m(y[2], y[3]): p - 1},
            {m(y[0], y[2]): 1, m(y[1], y[3]): 1}, {m(y[0], y[2]): 1, m(y[1], y[3]): p - 1}]
    blocks += [[[1]], [[p - 1]], [[p - 1]], [[1]]]
    rho = len(psi); C = [[0] * rho for _ in range(rho)]; pos = 0
    for bl in blocks:
        for i in range(len(bl)):
            for j in range(len(bl)): C[pos + i][pos + j] = bl[i][j]
        pos += len(bl)
    # random change of basis of H: psi' = G psi, C' = G^{-T} C G^{-1}
    while True:
        G = [[rng.randrange(p) for _ in range(rho)] for _ in range(rho)]
        if rank(G, p) == rho: break
    Gi = matinv(G, p)
    psi = [lincomb(G[j], psi, p) for j in range(rho)]
    C = matmul(matmul(transpose(Gi), C, p), Gi, p)
    mu = {}
    prods = {}
    for j in range(rho):
        for l in range(rho):
            if C[j][l]: mu = padd(mu, pmul(psi[j], psi[l], p), p, C[j][l])
    assert mu == Qhat, "planted T is not a lift"
    # ---- the proof ----
    al = [{mm: v for mm, v in f.items() if mm[1] < nx} for f in psi]
    be = [{mm: v for mm, v in f.items() if mm[0] >= nx} for f in psi]
    ga = [{mm: v for mm, v in f.items() if mm[0] < nx <= mm[1]} for f in psi]
    Am = [[f.get(mm, 0) for mm in monX] for f in al]; Bm = [[f.get(mm, 0) for mm in monY] for f in be]
    # pure-Y part: K in ker mu
    muK = {}; gg = {}
    for j in range(rho):
        for l in range(rho):
            if C[j][l]:
                muK = padd(muK, pmul(be[j], be[l], p), p, C[j][l])
                gg = padd(gg, pmul(ga[j], ga[l], p), p, C[j][l])
    assert muK == {}
    Kmat = matmul(matmul(transpose(Bm), C, p), Bm, p)
    rK = rank(Kmat, p)
    Dsp = [r for r in rref(Kmat, p)[0] if any(r)]
    # Lemma 2, sharp form: K#(u.u) = sum C_jl beta_j(u) beta_l has rank <= rank K
    worst = 0
    for _ in range(6):
        u = [0] * nx + [rng.randrange(p) for _ in range(ny)]
        ev = [sum(v * u[a] * u[b] for (a, b), v in f.items()) % p for f in be]
        w = [sum(C[j][l] * ev[j] for j in range(rho)) % p for l in range(rho)]
        q = lincomb(w, be, p); rq = qrank(q, n, p); assert rq <= rK; worst = max(worst, rq)
    # (2,2) part as a tensor in S^2X (x) S^2Y
    Rm = [[0] * len(monY) for _ in monX]
    for mm, v in gg.items():
        Rm[iX[mm[:2]]][iY[mm[2:]]] = v
    lhs = [[0] * len(monY) for _ in monX]
    for a, b in zip(A, B):
        for m1, v1 in a.items():
            for m2, v2 in b.items(): lhs[iX[m1]][iY[m2]] = (lhs[iX[m1]][iY[m2]] + v1 * v2) % p
    AB = matmul(matmul(transpose(Am), C, p), Bm, p)
    assert all((lhs[i][j] - 2 * AB[i][j] - Rm[i][j]) % p == 0 for i in range(len(monX)) for j in range(len(monY)))
    Msp = [r for r in rref(Rm, p)[0] if any(r)]
    # R lies in W (x) S^2Y with W = span(A_i) + span(alpha_j)
    Wm = [[a.get(mm, 0) for mm in monX] for a in A] + Am
    assert rank(Wm + transpose(Rm), p) == rank(Wm, p)
    Bc = [[b.get(mm, 0) for mm in monY] for b in B]
    lam = []
    for i in range(k):
        x = solve(Dsp + Msp + Bc, [0] * (len(Dsp) + len(Msp)) + [int(i == l) for l in range(k)], p)
        if x is None: return ('hyp', rK, len(Msp))
        lam.append(x)
    lb = [[sum(a * b for a, b in zip(l_, row)) % p for row in Bm] for l_ in lam]   # lambda_i(beta_j)
    h = [[2 * sum(C[j][l] * lb[i][l] for l in range(rho)) % p for j in range(rho)] for i in range(k)]
    for i in range(k):
        assert lincomb(h[i], al, p) == A[i], "A_i != alpha(h_i)"
    Om = matinv(C, p)
    form = lambda u, v: sum(u[a] * Om[a][b] * v[b] for a in range(rho) for b in range(rho)) % p
    assert all(form(h[i], h[l]) == 0 for i in range(k) for l in range(k)), "h not isotropic"
    # hyperbolic partners
    hp = []
    Oh = [[sum(Om[a][b] * h[l][b] for b in range(rho)) % p for a in range(rho)] for l in range(k)]
    for i in range(k):
        g = solve(Oh, [int(i == l) for l in range(k)], p); assert g is not None
        v = g[:]
        for l in range(i):
            c = form(g, hp[l]); v = [(x - c * yv) % p for x, yv in zip(v, h[l])]
        c = form(g, g) * half % p; v = [(x - c * yv) % p for x, yv in zip(v, h[i])]
        hp.append(v)
    assert all(form(h[i], hp[l]) == int(i == l) and form(hp[i], hp[l]) == 0 for i in range(k) for l in range(k))
    cons = [[sum(Om[a][b] * w[b] for b in range(rho)) % p for a in range(rho)] for w in h + hp]
    H0 = nullspace(cons, rho, p); assert len(H0) == rho - 2 * k
    Gram = [[form(u, v) for v in H0] for u in H0]; Gi0 = matinv(Gram, p)
    rhs = {}
    for i in range(k): rhs = padd(rhs, pmul(A[i], lincomb(hp[i], al, p), p), p, 2)
    af = [lincomb(f, al, p) for f in H0]
    for a in range(len(H0)):
        for b in range(len(H0)):
            if Gi0[a][b]: rhs = padd(rhs, pmul(af[a], af[b], p), p, Gi0[a][b])
    assert rhs == QX, "final formula of Theorem 3 fails"
    return ('ok', rK, len(Msp), worst, rho)

def lemma1_bruteforce():
    """Lemma 1, general field, over F_3: for every subspace W of S^2V of dimension d every functional
    on W has an extension of rank <= d.  Dually: for every d functionals on S_n (independent) every
    value vector in F_3^d is attained on a symmetric matrix of rank <= d.  n = 3: all pairs (d = 2);
    n = 4: random triples and pairs."""
    p = 3; out = []
    for n, d, samples in ((3, 2, None), (4, 2, 150), (4, 3, 150)):
        pos = [(a, b) for a in range(n) for b in range(a, n)]; N = len(pos)
        mats = []
        for v in itertools.product(range(p), repeat=N):
            M = [[0] * n for _ in range(n)]
            for (a, b), c in zip(pos, v): M[a][b] = M[b][a] = c
            if rank(M, p) <= d: mats.append(v)
        rng = random.Random(5)
        if samples is None:
            fam = []
            seen = set()
            vecs = [v for v in itertools.product(range(p), repeat=N) if any(v)]
            norm = [v for v in vecs if v[next(i for i in range(N) if v[i])] == 1]
            for f1, f2 in itertools.combinations(norm, 2): fam.append((f1, f2))
        else:
            fam = []
            while len(fam) < samples:
                fs = [[rng.randrange(p) for _ in range(N)] for _ in range(d)]
                if rank(fs, p) == d: fam.append(tuple(map(tuple, fs)))
        bad = 0
        for fs in fam:
            vals = set()
            for v in mats:
                vals.add(tuple(sum(a * b for a, b in zip(f, v)) % p for f in fs))
                if len(vals) == p ** d: break
            if len(vals) < p ** d: bad += 1
        out.append((n, d, len(fam), len(mats), bad))
    return out

if __name__ == '__main__':
    rng = random.Random(339)
    tot = {}
    for p in (3, 5, 7):
        for (nx, ell, k, r0, ey) in ((4, 3, 2, 1, 0), (4, 3, 2, 2, 3), (5, 4, 3, 2, 2), (4, 2, 1, 3, 4)):
            res = [run(p, nx, ell, k, r0, ey, rng) for _ in range(12)]
            ok = [r for r in res if r[0] == 'ok']
            print('p=%d nx=%d ell=%d k=%d r0=%d extraY=%d: executed %d of %d (hypothesis span(B) cap (D+M) = 0 fails in %d); rho=%s rank K in %s, dim M in %s, max rank K#(u.u)=%s'
                  % (p, nx, ell, k, r0, ey, len(ok), len(res), len(res) - len(ok), ok[0][4] if ok else '-',
                     sorted(set(r[1] for r in res)), sorted(set(r[2] for r in res)), max([r[3] for r in ok] or [0])))
            sys.stdout.flush()
    for row in lemma1_bruteforce():
        print('Lemma 1 over F_3: n=%d d=%d, %d families of functionals, %d matrices of rank <= d, failures %d' % row)
