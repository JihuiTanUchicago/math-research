#!/usr/bin/env python3
"""Pass 2 audit of proofs/PROBE_GADGET.md (R029) and proofs/ADDITIVITY_HIGH_RANK.md (R028).

New angle: the proof of item 2 of R029 never uses that H' is a MINIMAL lift,
except to bound rank T, and it uses the high-rank hypothesis only through the
conclusion of Step 2 (Z cap M = 0).  So Steps 3 and 4 are executed here as an
algorithm on random, non-minimal lifts H' of Qhat in small dimension, with
"Z cap M = 0" checked directly instead of being derived from the threshold.
Cases with Z cap M != 0 serve as negative controls.  Step 1 (and Lemma K of
R028) is tested with kernel elements of rank 4 and 6 and dim Y = 10, where the
bound 2*rho is smaller than dim Y.

Exterior algebra over F2 = squarefree commutative algebra.  A 2-form is an int
bitmask over the pairs {i<j}; a quartic is a set of 4-subsets (bitmasks of
variables); an alternating tensor on E = Lambda^2 V is a symmetric zero-diagonal
matrix over F2 (list of int rows).  Standard library only.  About 1 minute.
"""
import random, itertools, sys
rnd = random.Random(20261218)

class Alg:
    def __init__(s, nx, ny):
        s.nx, s.ny, s.n = nx, ny, nx + ny
        s.pairs = list(itertools.combinations(range(s.n), 2))
        s.N = len(s.pairs)
        s.pidx = {p: i for i, p in enumerate(s.pairs)}
        s.pmask = [(1 << a) | (1 << b) for a, b in s.pairs]
        s.Xmask = sum(1 << i for i, (a, b) in enumerate(s.pairs) if b < nx)
        s.Ymask = sum(1 << i for i, (a, b) in enumerate(s.pairs) if a >= nx)
    def bits(s, F):
        i = 0
        while F:
            if F & 1: yield i
            F >>= 1; i += 1
    def mul(s, F, G):                      # product of two 2-forms: a quartic
        out = set()
        for i in s.bits(F):
            for j in s.bits(G):
                if not s.pmask[i] & s.pmask[j]:
                    out ^= {s.pmask[i] | s.pmask[j]}
        return out
    def zero(s): return [0] * s.N
    def wedge(s, H, F, G):                 # H += F ^ G in Lambda^2 E
        for i in s.bits(F): H[i] ^= G
        for j in s.bits(G): H[j] ^= F
    def mu(s, H):
        out = set()
        for i in range(s.N):
            for j in s.bits(H[i] >> (i + 1)):
                jj = j + i + 1
                if not s.pmask[i] & s.pmask[jj]:
                    out ^= {s.pmask[i] | s.pmask[jj]}
        return out
    def rank2(s, F):                       # rank of a 2-form
        rows = [0] * s.n
        for i in s.bits(F):
            a, b = s.pairs[i]; rows[a] |= 1 << b; rows[b] |= 1 << a
        return rk(rows)
    def lin(s, coeffs):                    # 1-form as bitmask of variables
        return coeffs
    def prod1(s, l, m):                    # product of two 1-forms (bitmasks): a 2-form
        F = 0
        for a in range(s.n):
            if l >> a & 1:
                for b in range(s.n):
                    if m >> b & 1 and a != b:
                        F ^= 1 << s.pidx[(min(a, b), max(a, b))]
        return F
    def rand2(s, mask, w=None):
        idx = [i for i in range(s.N) if mask >> i & 1]
        F = 0
        for i in idx:
            if rnd.random() < 0.5: F |= 1 << i
        return F

def reduce_basis(vs):
    basis = []                              # list of (pivot_bit, vec)
    for v in vs:
        for pb, b in basis:
            if v >> pb & 1: v ^= b
        if v:
            basis.append((v.bit_length() - 1, v))
    return basis
def rk(vs): return len(reduce_basis(vs))
def independent_subset(vs):
    """indices of a maximal independent prefix-greedy subset"""
    basis, keep = [], []
    for k, v in enumerate(vs):
        w = v
        for pb, b in basis:
            if w >> pb & 1: w ^= b
        if w:
            basis.append((w.bit_length() - 1, w)); keep.append(k)
    return keep
def matmul(A, B):                           # rows as ints
    out = []
    for a in A:
        r = 0; i = 0
        while a:
            if a & 1: r ^= B[i]
            a >>= 1; i += 1
        out.append(r)
    return out
def transpose(A, ncols):
    return [sum(((A[i] >> j) & 1) << i for i in range(len(A))) for j in range(ncols)]
def inverse(A):
    n = len(A)
    M = [A[i] | (1 << (n + i)) for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r] >> c & 1)
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r] >> c & 1: M[r] ^= M[c]
    return [m >> n for m in M]
def madd(A, B): return [a ^ b for a, b in zip(A, B)]

def kernel_elements(al):
    """random alternating tensors in ker mu, as lists of wedge pairs"""
    n = al.n
    def l(): return rnd.randrange(1, 1 << n)
    typ = rnd.randrange(3)
    if typ == 0:                            # (l a) ^ (l b)
        x = l(); return [(al.prod1(x, l()), al.prod1(x, l()))]
    if typ == 1:                            # (l1 l2)^(l3 l4) + (l1 l3)^(l2 l4)
        a, b, c, d = l(), l(), l(), l()
        return [(al.prod1(a, b), al.prod1(c, d)), (al.prod1(a, c), al.prod1(b, d))]
    # family of the item 12 audit: A1 = xa+yb+cd, B1 = xc+yd, A2 = xy, B2 = ad+bc+xe+yf
    x, y, a, b, c, d, e, f = [l() for _ in range(8)]
    P = al.prod1
    return [(P(x, a) ^ P(y, b) ^ P(c, d), P(x, c) ^ P(y, d)),
            (P(x, y), P(a, d) ^ P(b, c) ^ P(x, e) ^ P(y, f))]

def test_step1(trials, nx, ny):
    """Step 1 of R029 and Lemma K of R028: T with mu(T) in Lambda^4 X, rank rho;
    then rank p(T(x^y)) <= 2 rho for all x, y; if mu(T) = 0, rank T(x^y) <= 2 rho = 4r."""
    al = Alg(nx, ny)
    stats = {}
    for _ in range(trials):
        T = al.zero()
        nk = rnd.choice([1, 1, 2])
        for _k in range(nk):
            for F, G in kernel_elements(al): al.wedge(T, F, G)
        pure_kernel = rnd.random() < 0.5
        if not pure_kernel:
            for _k in range(rnd.choice([1, 2])):
                al.wedge(T, al.rand2(al.Xmask), al.rand2(al.Xmask))
        q = al.mu(T)
        assert all(m < (1 << nx) for m in q), "mu(T) not in Lambda^4 X"
        if pure_kernel: assert not q
        rho = rk(T)
        if rho == 0: continue
        best_p = best = 0
        fun = []
        for (a, b) in al.pairs: fun.append((1 << a, 1 << b))
        for _f in range(60): fun.append((rnd.randrange(1, 1 << al.n), rnd.randrange(1, 1 << al.n)))
        for x, y in fun:
            xi = al.prod1(x, y)             # coordinates of the functional x ^ y
            v = 0
            for i in al.bits(xi): v ^= T[i]
            rp = al.rank2(v & al.Ymask)
            assert rp <= 2 * rho, ("Step 1 violated", rho, rp)
            best_p = max(best_p, rp)
            if pure_kernel:
                r_ = al.rank2(v)
                assert r_ <= 2 * rho, ("Lemma K violated", rho, r_)
                best = max(best, r_)
        # elements of the support: p-rank <= 2 rho^2, and <= 8 r^2 = 2 rho^2 for kernel elements
        Sb = [b for _, b in reduce_basis(T)]
        for _e in range(40):
            v = 0
            for b in Sb:
                if rnd.random() < 0.5: v ^= b
            assert al.rank2(v & al.Ymask) <= 2 * rho * rho
        key = (rho, pure_kernel)
        o = stats.get(key, (0, 0, 0))
        stats[key] = (o[0] + 1, max(o[1], best_p), max(o[2], best))
    for (rho, pk), (cnt, bp, b) in sorted(stats.items()):
        print("   rho = %2d, %s: %4d tensors, max rank p(T(x^y)) = %2d <= %2d%s"
              % (rho, "mu(T) = 0   " if pk else "mu(T) in L4X", cnt, bp, 2 * rho,
                 (", max rank T(x^y) = %2d <= 4r = %2d" % (b, 2 * rho)) if pk else ""))

def test_steps34(trials, nx, ny, s, r, zeroA=False):
    al = Alg(nx, ny); N = al.N; k = 2 * s + r
    ok = skipped = bad_ctrl = ctrl = 0; r0hist = {}
    while ok < trials:
        # independent probes in Lambda^2 Y
        while True:
            B = [al.rand2(al.Ymask) for _ in range(k)]
            if rk(B) == k: break
        plant = None
        if (r > 0 or zeroA) and rnd.random() < 0.25:      # planted control: an element of M inside supp T
            yl = lambda: rnd.randrange(1, 1 << ny) << nx
            l_, a_, b_ = yl(), yl(), yl()
            Bn = B[:-1] + [al.prod1(l_, a_)]
            if rk(Bn) == k and al.prod1(l_, b_):
                B = Bn; plant = (al.prod1(l_, a_), al.prod1(l_, b_))
        if zeroA: A = [0] * k
        else:
            A = [al.rand2(al.Xmask) for _ in range(k)]
            if r >= 2 and rnd.random() < 0.4: A[-1] = A[-2] if rnd.random() < 0.5 else 0
        # T: random lift of some element of Lambda^4 X (X part + kernel elements over V)
        T = al.zero()
        for _k in range(rnd.choice([0, 1, 2])):
            al.wedge(T, al.rand2(al.Xmask), al.rand2(al.Xmask))
        for _k in range(rnd.choice([0, 1, 1, 2])):
            for F, G in kernel_elements(al): al.wedge(T, F, G)
        if plant: al.wedge(T, plant[0], plant[1])         # (l a) ^ (l b) lies in ker mu
        Qres = al.mu(T)
        assert all(m < (1 << nx) for m in Qres)
        QX = set(Qres)
        for j in range(s): QX ^= al.mul(A[2 * j], A[2 * j + 1])
        Qhat = set(QX)
        for i in range(k): Qhat ^= al.mul(A[i], B[i])
        for j in range(s): Qhat ^= al.mul(B[2 * j], B[2 * j + 1])
        # m_i and H_0
        m = [0] * k
        for j in range(s):
            m[2 * j] = A[2 * j + 1] ^ B[2 * j]; m[2 * j + 1] = A[2 * j] ^ B[2 * j + 1]
        for i in range(2 * s, k): m[i] = B[i]
        H0 = al.zero()
        for j in range(s): al.wedge(H0, m[2 * j], m[2 * j + 1])
        for i in range(2 * s, k): al.wedge(H0, A[i], B[i])
        Hp = madd(T, H0)
        assert al.mu(Hp) == Qhat, "H' is not a lift of Qhat"       # identity (1)
        assert rk(m) == k
        Sb = [b for _, b in reduce_basis(T)]
        Urad = [A[i] for i in range(2 * s, k)]
        keep = independent_subset(Urad)
        a = [Urad[i] for i in keep]; r0 = len(a)
        # c: A_i = sum_l c_il a_l ; m'_l = sum_i c_il m_i
        Zb_all = a + Sb
        kz = independent_subset(Zb_all)
        Zp = [Zb_all[i] for i in kz if i >= r0]          # complement Z' of U_rad in Z
        dimZ = len(kz)
        indep = (rk(a + Zp + m) == dimZ + k)             # Z cap M = 0 ?
        unit = [1 << i for i in range(N)]
        full = Zp + a + unit
        kb = independent_subset(full)
        Bm = [full[i] for i in kb]; assert len(Bm) == N
        Binv = inverse(Bm)
        def coords(Mat):                                  # N' with Mat = B^T N' B
            BinvT = transpose(Binv, N)
            return matmul(matmul(BinvT, Mat), Binv)
        NT = coords(T)
        zmask = (1 << dimZ) - 1
        assert all(NT[u] >> dimZ == 0 for u in range(dimZ)) and all(NT[u] == 0 for u in range(dimZ, N)), "T not in Lambda^2 Z"
        nzp = len(Zp)
        N0 = [NT[u] & ((1 << nzp) - 1) if u < nzp else 0 for u in range(N)]
        W0 = matmul(matmul(transpose(Bm, N), N0), Bm)
        d = []
        for l in range(r0):
            row = NT[nzp + l]; v = 0
            for u in range(nzp):
                if row >> u & 1: v ^= Zp[u]
            for l2 in range(l + 1, r0):
                if row >> (nzp + l2) & 1: v ^= a[l2]
            d.append(v)
        chk = [w for w in W0]
        for l in range(r0): al.wedge(chk, a[l], d[l])
        assert chk == T, "T != W_0 + sum a_l ^ d_l"
        formula = rk(W0) + 2 * r0 + 2 * s
        if not indep:
            ctrl += 1
            if rk(Hp) != formula: bad_ctrl += 1
            continue
        assert rk(Hp) == formula, ("rank formula of Step 3 fails", rk(Hp), formula)
        # Step 4
        Wr = [(W0[i] & al.Xmask) if al.Xmask >> i & 1 else 0 for i in range(N)]
        rhs = set(Qres)
        for l in range(r0): rhs ^= al.mul(a[l], d[l] & al.Xmask)
        assert al.mu(Wr) == rhs, "Step 4 identity fails"
        assert rk(Wr) <= rk(W0)
        # item 1 conversely: the decomposition has rank(Wr)/2 + r0 + s products, at most rank(H')/2
        assert rk(Wr) // 2 + r0 + s <= rk(Hp) // 2
        if zeroA:                                         # R028: H_1 = T is a lift of Q_X, rank H' = rank H_1 + 2s
            assert r0 == 0 and rk(Hp) == rk(T) + 2 * s and Qres == QX
        ok += 1; r0hist[r0] = r0hist.get(r0, 0) + 1
    print("   %d lifts with Z cap M = 0: rank H' = rank W_0 + 2 r_0 + 2 s and the Step 4 identity hold (r_0 histogram %s)"
          % (ok, dict(sorted(r0hist.items()))))
    print("   negative control, Z cap M != 0: %d lifts, rank formula fails in %d" % (ctrl, bad_ctrl))

if __name__ == "__main__":
    print("(1) Step 1 of R029 / Lemma K of R028, dim X = 4, dim Y = 10:")
    test_step1(400, 4, 10)
    print("(2) Steps 3, 4 of R029 on random non-minimal lifts, dim X = 5, dim Y = 5, s = 1, r = 2:")
    test_steps34(1500, 5, 5, 1, 2)
    print("(3) same with s = 0, r = 3 (radical-only case used by R007 and GRAPH_STRENGTH_MOD_IDEAL):")
    test_steps34(1000, 5, 5, 0, 3)
    print("(4) R028 (A_i = 0, r = 0, s = 2): rank H' = rank H_1 + 2s when supp(H_1) cap B = 0:")
    test_steps34(1000, 5, 5, 2, 0, zeroA=True)
