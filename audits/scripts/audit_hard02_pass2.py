#!/usr/bin/env python3
"""Audit pass 2 of proofs/HARD02_CLIQUE_HARDNESS.md, sections 6 and 7: planted test of the reverse chain of
the elementary forcing theorem, implemented from the statements with the explicit probes of section 7 at the
threshold l = 4t^2 + tp + 1 of the file.

A decomposition of Q* = Q + sum D_i P_i into t products is built that is NOT of the planted shape:
true products and the pairs (D_i, H_i + P_i), plus kernel pairs (ab, ac) and Koszul pairs (ab, cd), (ac, bd)
with random vectors of X + Y (these give mixed components gamma != 0 and a kernel bivector K_Y != 0),
then scrambled by random symplectic transvections.  The chain (S_Y, M, lambda_i, h_i, isotropy, completion,
pure-X part) is then executed and the output decomposition of Q modulo U is verified exactly.
Exterior algebra over F_2 = squarefree commutative algebra; forms are sets of bitmask monomials.
Python 3 standard library only.  Second AI audit; not a proof."""
import random, sys, time, itertools

def mul(F, G):
    out = set()
    for a in F:
        for b in G:
            if a & b == 0:
                out ^= {a | b}
    return out

def add(*Fs):
    out = set()
    for F in Fs: out ^= set(F)
    return out

def vecs_to_biv(u, v):          # product of two vectors (bitmasks)
    out = set()
    for i in bits(u):
        for j in bits(v):
            if i != j: out ^= {(1 << i) | (1 << j)}
    return out

def bits(x):
    i = 0
    while x:
        if x & 1: yield i
        x >>= 1; i += 1

def rank_biv(F, n):
    rows = [0] * n
    for m in F:
        i, j = list(bits(m)); rows[i] |= 1 << j; rows[j] |= 1 << i
    return rank(rows)

def rank(rows):
    piv = {}; r = 0
    for x in rows:
        while x:
            h = x.bit_length() - 1
            if h in piv: x ^= piv[h]
            else: piv[h] = x; r += 1; break
    return r

def solve(eqs, nvars):
    """eqs: list of (rowmask, rhs).  One solution (int) or None."""
    piv = {}
    for row, b in eqs:
        while row:
            h = row.bit_length() - 1
            if h in piv:
                pr, pb = piv[h]; row ^= pr; b ^= pb
            else: piv[h] = (row, b); break
        if row == 0 and b: return None
    x = 0
    for h in sorted(piv):
        row, b = piv[h]
        if (bin(row & x).count('1') + b) & 1: x |= 1 << h
    return x

def par(x): return bin(x).count('1') & 1

def omega(x, y, t):
    s = 0
    for j in range(t):
        s ^= ((x >> 2*j) & (y >> (2*j+1)) & 1) ^ ((x >> (2*j+1)) & (y >> 2*j) & 1)
    return s

def run(p, r, ktrue, n_ann, n_kos, l, rng, check_threshold=True, forced_koszul=None):
    t = ktrue + r + n_ann + 2 * n_kos
    if l is None: l = 4*t*t + t*p + 1
    dY = 2*l + r - 1; n = p + dY
    XM = (1 << p) - 1
    U0 = [1 << (p + j) for j in range(l)]; V0 = [1 << (p + l + j) for j in range(l + r - 1)]
    P = [set(U0[j] | V0[j + i] for j in range(l)) for i in range(r)]          # P_{i+1} = sum u_j v_{j+i}
    xm = [(1 << a) | (1 << b) for a in range(p) for b in range(a)]
    def rbiv(): return set(m for m in xm if rng.random() < 0.5)
    while True:
        D = [rbiv() for _ in range(r)]
        if rank([sum(1 << xm.index(m) for m in d) for d in D]) == r: break
    Fs = [(rbiv(), rbiv()) for _ in range(ktrue)]
    Hs = [rbiv() for _ in range(r)]
    Q = add(*[mul(F, G) for F, G in Fs], *[mul(D[i], Hs[i]) for i in range(r)])
    Qstar = add(Q, *[mul(D[i], P[i]) for i in range(r)])
    def rvec():
        v = 0
        for _ in range(3):                                   # half of the coordinates in X, half in Y
            v |= 1 << (rng.randrange(p) if rng.random() < 0.5 else rng.randrange(p, n))
        return v
    pairs = list(Fs) + [(D[i], add(Hs[i], P[i])) for i in range(r)]
    for _ in range(n_ann):
        a, b, c = rvec(), rvec(), rvec(); pairs.append((vecs_to_biv(a, b), vecs_to_biv(a, c)))
    for q in range(n_kos):
        a, b, c, d = forced_koszul if forced_koszul else (rvec(), rvec(), rvec(), rvec())
        pairs.append((vecs_to_biv(a, b), vecs_to_biv(c, d))); pairs.append((vecs_to_biv(a, c), vecs_to_biv(b, d)))
    assert len(pairs) == t
    Psi = [x for pr in pairs for x in pr]
    for _ in range(4 * t):                                   # random transvections h -> h + omega(h, v) v
        v = rng.randrange(1, 1 << (2*t))
        Pv = add(*[Psi[i] for i in bits(v)])
        Psi = [add(Psi[i], Pv) if omega(1 << i, v, t) else Psi[i] for i in range(2*t)]
    assert add(*[mul(Psi[2*j], Psi[2*j+1]) for j in range(t)]) == Qstar, "planted decomposition is wrong"
    # ---- the chain of section 6, from an 'arbitrary' decomposition Psi of Q* ----
    al = [set(m for m in F if m & ~XM == 0) for F in Psi]
    be = [set(m for m in F if m & XM == 0) for F in Psi]
    ga = [set(m for m in F if (m & XM) and (m & ~XM)) for F in Psi]
    ym = {}
    for a in range(p, n):
        for b in range(p, a): ym[(1 << a) | (1 << b)] = len(ym)
    N2 = len(ym)
    def vec(F): return sum(1 << ym[m] for m in F)
    bev = [vec(F) for F in be]
    def lin(arr, h):
        x = 0
        for i in bits(h): x ^= arr[i]
        return x
    assert add(*[mul(be[2*j], be[2*j+1]) for j in range(t)]) == set()          # (0,4) component
    kerb = [h for h in range(1, 1 << (2*t)) if lin(bev, h) == 0]
    SY = [lin(bev, h) for h in range(1 << (2*t)) if all(omega(h, k, t) == 0 for k in kerb)]
    dimS = rank(SY); a_ = dimS // 2
    assert dimS % 2 == 0
    # kernel bound ingredient: L(x,y) = R(x,y) has rank <= 4a for all basis pairs x, y of Y
    inv = {i: m for m, i in ym.items()}
    def unvec(x): return set(inv[i] for i in bits(x))
    maxL = 0
    if dimS:
        sample = sorted(set().union(*be))                    # L(x,y) = 0 outside the supports of the beta's
        if len(sample) > 400: sample = rng.sample(sample, 400)
        for m in sample:
            L = 0
            for j in range(t):
                if m in be[2*j]: L ^= bev[2*j+1]
                if m in be[2*j+1]: L ^= bev[2*j]
            maxL = max(maxL, rank_biv(unvec(L), n))
        assert maxL <= 4 * a_, (maxL, a_)
    # M = span of the Y-coefficients of the mixed components
    Mv = []
    for G in ga:
        for s in range(p):
            c = 0
            for m in G:
                if m >> s & 1: c ^= m & ~XM
            Mv.append(c)
    piv = {}
    for x in Mv:
        while x:
            h = x.bit_length() - 1
            if h in piv: x ^= piv[h]
            else: piv[h] = x; break
    Mb = list(piv.values())
    assert len(Mb) <= 2 * t * p
    L2M = [vec(vecs_to_biv(Mb[i], Mb[j])) for i in range(len(Mb)) for j in range(i)]
    W = [x for x in SY if x] + L2M
    Pv = [vec(Pi) for Pi in P]
    # (2,2) contribution of the mixed products lies in Lambda^2 X (x) Lambda^2 M
    R22 = add(*[mul(ga[2*j], ga[2*j+1]) for j in range(t)])
    Wr = {}
    for x in L2M:
        while x:
            h = x.bit_length() - 1
            if h in Wr: x ^= Wr[h]
            else: Wr[h] = x; break
    for mx in xm:
        x = vec(set(m & ~XM for m in R22 if m & XM == mx))
        while x:
            h = x.bit_length() - 1
            assert h in Wr, "R not in Lambda^2 X (x) Lambda^2 M"
            x ^= Wr[h]
    if check_threshold:
        thr = 8*t*t + 2*t*p
        assert 2*l > thr
        for _ in range(6):                                   # random elements of S_Y + Lambda^2 M
            x = 0
            for w in W:
                if rng.random() < 0.5: x ^= w
            assert rank_biv(unvec(x), n) <= thr
    lam = []
    for i in range(r):
        eqs = [(w, 0) for w in W] + [(Pv[j], 1 if i == j else 0) for j in range(r)]
        x = solve(eqs, N2)
        if x is None: return None                            # probe span meets S_Y + Lambda^2 M
        lam.append(x)
    h = []
    for i in range(r):
        x = 0
        for j in range(t):
            if par(lam[i] & bev[2*j+1]): x |= 1 << (2*j)
            if par(lam[i] & bev[2*j]): x |= 1 << (2*j+1)
        h.append(x)
    def A(hh): return add(*[al[i] for i in bits(hh)])
    for i in range(r):
        assert A(h[i]) == D[i], "alpha(h_i) != D_i"
        for j in range(r): assert omega(h[i], h[j], t) == 0, "h_i not isotropic"
    g = []
    for j in range(r):
        rows = []
        for i in range(r):
            row = 0                                          # omega(h_i, x) as a linear form in x
            for b in range(2*t):
                if omega(h[i], 1 << b, t): row |= 1 << b
            rows.append((row, 1 if i == j else 0))
        x = solve(rows, 2*t); assert x is not None; g.append(x)
    hp = []
    for j in range(r):
        x = g[j]
        for i in range(j):
            if omega(g[i], g[j], t): x ^= h[i]
        hp.append(x)
    for i in range(r):
        for j in range(r):
            assert omega(hp[i], hp[j], t) == 0 and omega(h[i], hp[j], t) == (1 if i == j else 0)
    comp = [x for x in range(1, 1 << (2*t)) if all(omega(x, y, t) == 0 for y in h + hp)]
    uv = []
    while comp:
        u = comp[0]; v = next(y for y in comp if omega(u, y, t))
        uv.append((u, v))
        sp = {0, u, v, u ^ v}
        new = set()
        for y in comp:
            y2 = y ^ (v if omega(y, u, t) else 0) ^ (u if omega(y, v, t) else 0)
            if y2: new.add(y2)
        comp = sorted(new)
    assert len(uv) == t - r
    Qrec = add(*[mul(D[i], A(hp[i])) for i in range(r)], *[mul(A(u), A(v)) for u, v in uv])
    assert Qrec == Q, "recovered decomposition is wrong"
    return dict(t=t, n=n, l=l, dimS=dimS, dimM=len(Mb), maxL=maxL, gamma=sum(1 for G in ga if G))

if __name__ == "__main__":
    rng = random.Random(20261218); t0 = time.time()
    stats = []
    cfgs = [(4, 1, 0, 1, 0, 200), (4, 1, 1, 0, 0, 50), (4, 2, 0, 0, 1, 100), (5, 1, 0, 0, 1, 100),
            (4, 1, 1, 1, 0, 100), (5, 2, 1, 1, 0, 60), (4, 1, 0, 1, 1, 60), (6, 3, 1, 0, 1, 20)]
    if len(sys.argv) > 1 and sys.argv[1] == "quick": cfgs = [(c[0], c[1], c[2], c[3], c[4], 2) for c in cfgs[:5]]
    for (p, r, kt, na, nk, reps) in cfgs:
        agg = dict(n=0, S=0, M=0, g=0, L=0)
        for _ in range(reps):
            s = run(p, r, kt, na, nk, None, rng)
            assert s is not None, "lambda_i do not exist although the threshold holds"
            agg['n'] = s['n']; agg['S'] = max(agg['S'], s['dimS']); agg['M'] = max(agg['M'], s['dimM'])
            agg['g'] += (s['gamma'] > 0); agg['L'] = max(agg['L'], s['maxL']); tt = s['t']; ll = s['l']
        print("p=%d r=%d true=%d ann=%d koszul=%d: t=%d l=%d n=%d, %d instances ok (gamma != 0 in %d, max dim S_Y %d, "
              "max dim M %d, max rank L(x,y) %d)  [%.0fs]" % (p, r, kt, na, nk, tt, ll, agg['n'], reps, agg['g'],
              agg['S'], agg['M'], agg['L'], time.time() - t0))
        sys.stdout.flush()
    # kernel bound at a = 1, exhaustive up to GL(W): F G = 0 with F, G independent forces rank <= 4 on F, G, F + G
    for dW in (6, 7, 8):
        mons = [(1 << a) | (1 << b) for a in range(dW) for b in range(a)]
        q4 = {}
        tot = 0
        for rk2 in range(1, dW // 2 + 1):
            F = set((1 << (2*i)) | (1 << (2*i+1)) for i in range(rk2))
            piv = {}                                         # kernel of G -> F G by elimination with combinations
            ker = []
            for idx, m in enumerate(mons):
                x = 0
                for mm in mul(F, {m}): x |= 1 << q4.setdefault(mm, len(q4))
                c = 1 << idx
                while x:
                    hh = x.bit_length() - 1
                    if hh in piv: x ^= piv[hh][0]; c ^= piv[hh][1]
                    else: piv[hh] = (x, c); break
                if x == 0: ker.append(c)
            Fv = sum(1 << mons.index(m) for m in F)
            for sel in range(1, 1 << len(ker)):
                gv = 0
                for i in bits(sel): gv ^= ker[i]
                if gv == Fv: continue
                tot += 1
                for cand in (Fv, gv, Fv ^ gv):
                    assert rank_biv(set(mons[i] for i in bits(cand)), dW) <= 4, (dW, rk2)
        print("kernel bound a = 1 in dimension %d: %d pairs (F, G) with F G = 0, F in normal form: all of F, G, F + G have rank <= 4" % (dW, tot))
        sys.stdout.flush()
    # control: weak probe (l = 1, P = u_0 v_0 of rank 2) and a Koszul pair built on u_0, v_0: lambda must not exist
    p = 4; u0 = 1 << p; v0 = 1 << (p + 1)
    fails = 0
    for _ in range(20):
        s = run(4, 1, 0, 0, 1, 1, rng, check_threshold=False, forced_koszul=(1, 2, u0, v0))
        fails += (s is None)
    print("control (probe of rank 2, Koszul pair (x1 x2)(u0 v0) + (x1 u0)(x2 v0)): lambda_1 does not exist in %d / 20" % fails)
    assert fails == 20
    print("all tests passed in %.0fs" % (time.time() - t0))
