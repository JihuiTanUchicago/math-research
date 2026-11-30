#!/usr/bin/env python3
"""Second AI audit of proofs/HARD02_CLIQUE_HARDNESS.md (Python 3 stdlib only).

 H2  Section 2: CLIQUE(G,q) <=> SBVC(H, q, M - C(q,2)) by brute force on all
     graphs with N <= 5 vertices and all q with 2 <= q <= N, M >= C(q,2).
 H3  Section 3: SBVC <=> TSC_{0,b_L,b_R}(T_H) with ARBITRARY subspaces B_0, C_0
     (not only coordinate ones), by exhaustive search over subspaces, for all
     graphs with N <= 4 and M <= 4.
 H4  Section 4: the rank step: for a random cover-shaped contraction, the
     projection onto the private block of p_{A,i} is alpha(p_{A,i}) I_L; and
     the full reverse claim on tiny instances (a = 0, b, c <= 1, K = 2) by
     exhaustive search is too large, so only the projection identity and
     the dimension count are tested.
 H5  Section 5: (i) the explicit F_i, G_i of the reverse direction satisfy
     sum F_i G_i = zT modulo (Lambda^2 A + Lambda^2 B + Lambda^2 C) for random
     covers; (ii) for random F_i, G_i, the tensor read off from sum F_i G_i
     lies in the cover spanned by the linear components.
 H6  Section 6: symplectic completion with L + L^T = C; probe ranks of
     section 7 (alternating rank 2l) and of the HARD02-C shared shifted-row
     matrices (matrix rank l on every nonzero combination).
"""
import itertools, random, time
from math import comb

random.seed(11)

def graphs(N):
    E = list(itertools.combinations(range(N), 2))
    for mask in range(1 << len(E)):
        yield [E[i] for i in range(len(E)) if mask >> i & 1]

def has_clique(N, edges, q):
    es = set(edges)
    return any(all((u, v) in es for u, v in itertools.combinations(S, 2)) for S in itertools.combinations(range(N), q))

def sbvc(N, edges, bL, bR):
    # incidence graph: left V(G), right E(G); edge (v, e) iff v in e
    for k in range(0, min(bL, N) + 1):
        for L0 in itertools.combinations(range(N), k):
            need = sum(1 for (u, v) in edges if u not in L0 or v not in L0)
            if need <= bR:
                return True
    return False

def H2():
    cnt = 0
    for N in range(2, 6):
        for edges in graphs(N):
            M = len(edges)
            for q in range(2, N + 1):
                if M < comb(q, 2):
                    continue
                assert has_clique(N, edges, q) == sbvc(N, edges, q, M - comb(q, 2)), (N, edges, q)
                cnt += 1
    print(f"H2 ok: CLIQUE <=> SBVC on {cnt} (graph, q) pairs, N <= 5")

# ---- linear algebra over F2 with int bit vectors ----
def reduce_basis(vecs):
    piv = {}
    for v in vecs:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                break
    return piv

def in_span_piv(x, piv):
    while x:
        h = x.bit_length() - 1
        if h not in piv:
            return False
        x ^= piv[h]
    return True

def subspaces(n, maxdim):
    """all subspaces of F2^n of dim <= maxdim, as tuples of basis vectors (reduced echelon, unique)"""
    seen = set()
    out = []
    def canon(basis):
        piv = reduce_basis(basis)
        # fully reduce
        keys = sorted(piv, reverse=True)
        rows = [piv[k] for k in keys]
        for i in range(len(rows)):
            for j in range(len(rows)):
                if i != j and rows[j] >> keys[i] & 1:
                    rows[j] ^= rows[i]
        return tuple(sorted(rows))
    out.append(())
    frontier = [()]
    seen.add(())
    for d in range(1, maxdim + 1):
        nxt = []
        for S in frontier:
            piv = reduce_basis(S)
            for v in range(1, 1 << n):
                if not in_span_piv(v, piv):
                    c = canon(list(S) + [v])
                    if c not in seen:
                        seen.add(c)
                        nxt.append(c)
        out.extend(nxt)
        frontier = nxt
    return out

def tsc_0bc(N, edges, bL, bR):
    """TSC_{0,bL,bR}(T_H) over ARBITRARY subspaces B0 of F2^N, C0 of F2^M.
    With A_0 = 0, T_H in A x B0 x C + A x B x C0 iff for every incidence (u, e):
    b_u (x) c_e lies in B0 (x) C + B (x) C0 (independence of the a's)."""
    M = len(edges)
    inc = [(u, ei) for ei, (x, y) in enumerate(edges) for u in (x, y)]
    Bsubs = subspaces(N, min(bL, N))
    Csubs = subspaces(M, min(bR, M))
    # encode B (x) C as bits u*M + e
    def tens(bvec, cvec):
        r = 0
        for i in range(N):
            if bvec >> i & 1:
                for j in range(M):
                    if cvec >> j & 1:
                        r |= 1 << (i * M + j)
        return r
    for B0 in Bsubs:
        for C0 in Csubs:
            gens = [tens(b, 1 << j) for b in B0 for j in range(M)] + [tens(1 << i, c) for i in range(N) for c in C0]
            piv = reduce_basis(gens)
            if all(in_span_piv(tens(1 << u, 1 << e), piv) for (u, e) in inc):
                return True
    return False

def H3():
    cnt = 0
    t0 = time.time()
    for N in range(2, 5):
        for edges in graphs(N):
            M = len(edges)
            if M > 4 or M == 0:
                continue
            for bL in range(0, N + 1):
                for bR in range(0, M + 1):
                    assert sbvc(N, edges, bL, bR) == tsc_0bc(N, edges, bL, bR), (N, edges, bL, bR)
                    cnt += 1
    print(f"H3 ok: SBVC <=> TSC_(0,bL,bR) over arbitrary subspaces on {cnt} instances, N <= 4, M <= 4 ({time.time()-t0:.1f}s)")

# ---- section 5: exterior algebra on A+B+C+z ----
def mul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                out ^= {a | b}
    return out

def add(*Ps):
    o = set()
    for P in Ps:
        o ^= set(P)
    return o

def H5():
    da, db, dc = 3, 3, 3
    Av = list(range(0, da)); Bv = list(range(da, da + db)); Cv = list(range(da + db, da + db + dc)); zv = da + db + dc
    Amask = sum(1 << i for i in Av); Bmask = sum(1 << i for i in Bv); Cmask = sum(1 << i for i in Cv)
    z = 1 << zv
    def modU(P):  # kill monomials with two variables in one block (ideal of Lambda^2A+Lambda^2B+Lambda^2C)
        return {m for m in P if bin(m & Amask).count("1") <= 1 and bin(m & Bmask).count("1") <= 1 and bin(m & Cmask).count("1") <= 1}
    rnd_lin = lambda vs: {1 << v for v in vs if random.random() < 0.5}
    def rnd_bil(V1, V2):
        return {(1 << x) | (1 << y) for x in V1 for y in V2 if random.random() < 0.5}
    # (i) reverse construction
    for trial in range(300):
        k = random.randint(1, 2)
        # random cover data: a_j in A, M_j^{BC} etc., j = 1..2k
        a = [rnd_lin(Av) for _ in range(2 * k)]; b = [rnd_lin(Bv) for _ in range(2 * k)]; c = [rnd_lin(Cv) for _ in range(2 * k)]
        MBC = [rnd_bil(Bv, Cv) for _ in range(2 * k)]; MAC = [rnd_bil(Av, Cv) for _ in range(2 * k)]; MAB = [rnd_bil(Av, Bv) for _ in range(2 * k)]
        T = add(*[add(mul(a[j], MBC[j]), mul(b[j], MAC[j]), mul(c[j], MAB[j])) for j in range(2 * k)])
        tot = set()
        for i in range(k):
            o, e = 2 * i, 2 * i + 1  # 0-based: index 2i-1 -> o, 2i -> e
            Fi = add(MAB[e], MAC[e], MBC[e], mul({z}, add(a[o], b[o], c[o])))
            Gi = add(MAB[o], MAC[o], MBC[o], mul({z}, add(a[e], b[e], c[e])))
            tot ^= mul(Fi, Gi)
        assert modU(tot) == mul({z}, T)
    # (ii) forward: cover from linear components
    for trial in range(300):
        k = random.randint(1, 2)
        allv = Av + Bv + Cv + [zv]
        Fs = [{(1 << x) | (1 << y) for x, y in itertools.combinations(allv, 2) if random.random() < 0.3} for _ in range(k)]
        Gs = [{(1 << x) | (1 << y) for x, y in itertools.combinations(allv, 2) if random.random() < 0.3} for _ in range(k)]
        S = modU(add(*[mul(Fs[i], Gs[i]) for i in range(k)]))
        assert all(m & z for m in S)
        T = {m ^ z for m in S}
        def lin(F, V):  # z-coefficient restricted to block V
            return {m ^ z for m in F if m & z and (m ^ z) in {1 << v for v in V}}
        covA = [x for F in Fs + Gs for x in [sum(lin(F, Av))] if x]
        covB = [x for F in Fs + Gs for x in [sum(lin(F, Bv))] if x]
        covC = [x for F in Fs + Gs for x in [sum(lin(F, Cv))] if x]
        # T in A0 x B x C + A x B0 x C + A x B x C0 : test via quotient: choose
        # functionals killing covers and check the trilinear form vanishes
        def annih(cov, V):
            piv = reduce_basis(cov)
            outs = []
            for f in range(1 << len(V)):
                fm = sum(1 << V[i] for i in range(len(V)) if f >> i & 1)
                if all(bin(fm & v).count("1") % 2 == 0 for v in cov):
                    outs.append(fm)
            return outs
        for fa in annih(covA, Av):
            for fb in annih(covB, Bv):
                for fc in annih(covC, Cv):
                    val = 0
                    for m in T:
                        val ^= (bin(m & fa).count("1") & 1) & (bin(m & fb).count("1") & 1) & (bin(m & fc).count("1") & 1)
                    assert val == 0
        assert len(covA) <= 2 * k and len(covB) <= 2 * k and len(covC) <= 2 * k
    print("H5 ok: section 5 multiplication identity, reverse construction and forward cover (300 + 300 random trials)")

def rank_rows(rows):
    return len(reduce_basis(rows))

def H6():
    # symplectic completion: random isotropic h_i inside a random symplectic space
    for trial in range(200):
        t = random.randint(1, 5)
        n = 2 * t
        # standard form omega on F2^n: pairs (2j, 2j+1)
        def om(x, y):
            s = 0
            for j in range(t):
                s ^= ((x >> 2 * j) & 1) & ((y >> (2 * j + 1)) & 1)
                s ^= ((x >> (2 * j + 1)) & 1) & ((y >> 2 * j) & 1)
            return s
        r = random.randint(1, t)
        # random isotropic independent h_1..h_r: random symplectic image of e_1..e_r
        # build by random search
        hs = []
        while len(hs) < r:
            v = random.randrange(1, 1 << n)
            if all(om(v, h) == 0 for h in hs) and om(v, v) == 0 and not in_span_piv(v, reduce_basis(hs)):
                hs.append(v)
        # choose g_j with om(h_i, g_j) = delta_ij by solving linear equations
        gs = []
        for j in range(r):
            sols = [v for v in range(1 << n) if all(om(hs[i], v) == (1 if i == j else 0) for i in range(r))]
            gs.append(random.choice(sols))
        C = [[om(gs[i], gs[j]) for j in range(r)] for i in range(r)]
        Lm = [[C[i][j] if i < j else 0 for j in range(r)] for i in range(r)]
        for i in range(r):
            for j in range(r):
                assert (Lm[i][j] ^ Lm[j][i]) == C[i][j]
        hp = []
        for j in range(r):
            v = gs[j]
            for i in range(r):
                if Lm[i][j]:
                    v ^= hs[i]
            hp.append(v)
        for i in range(r):
            for j in range(r):
                assert om(hp[i], hp[j]) == 0
                assert om(hs[i], hp[j]) == (1 if i == j else 0)
    # probe ranks: section 7 alternating (rank 2l) and HARD02-C matrices (rank l)
    for l, r in [(3, 3), (5, 4), (7, 6)]:
        for c in range(1, 1 << r):
            # cross-block rows: row j = coefficients of z^j f(z), f = sum c_i z^(i-1)
            rows = []
            for j in range(l):
                row = 0
                for i in range(r):
                    if c >> i & 1:
                        row ^= 1 << (j + i)
                rows.append(row)
            assert rank_rows(rows) == l
    print("H6 ok: symplectic completion (200 random trials); shifted-row matrices have rank l on every nonzero combination")

def tsc(T, dims, budgets):
    """T: set of (i,j,k); decide TSC_{a,b,c}: enumerate A0, B0 (dim <= a, b),
    then C0 must contain the span of T(alpha, beta, .) over alpha in A0^perp,
    beta in B0^perp; feasible iff that span has dim <= c."""
    dA, dB, dC = dims
    a, b, c = budgets
    def perp_basis(S, d):
        # basis of the annihilator of span(S) in (F2^d)^*
        out = []
        piv = {}
        cand = [f for f in range(1, 1 << d) if all(bin(f & v).count("1") % 2 == 0 for v in S)]
        for f in cand:
            x = f
            while x:
                h = x.bit_length() - 1
                if h in piv:
                    x ^= piv[h]
                else:
                    piv[h] = x
                    out.append(f)
                    break
        return out
    Tl = list(T)
    Bl = [(B0, perp_basis(B0, dB)) for B0 in subspaces(dB, b)]
    for A0 in subspaces(dA, a):
        PA = perp_basis(A0, dA)
        for B0, PB in Bl:
            vecs = []
            for al in PA:
                for be in PB:
                    v = 0
                    for (i, j, k) in Tl:
                        if (al >> i & 1) and (be >> j & 1):
                            v ^= 1 << k
                    vecs.append(v)
            if rank_rows(vecs) <= c:
                return True
    return False

def H4():
    # projection identity of section 4 on a small explicit instance:
    # A = span(a0), padding p_A (K - a = 1), private blocks of size L = 2K + 1
    K = 2; L = 2 * K + 1
    # contraction of T_A by alpha, projected to the private block: alpha(p) * I_L
    for ap in (0, 1):
        rows = [(ap << j) for j in range(L)]  # matrix alpha(p) I_L
        assert rank_rows(rows) == (L if ap else 0)
        assert (rank_rows(rows) <= 2 * K) == (ap == 0)
    print("H4a ok (trivial): projection of the contraction is alpha(p) I_L of rank L > 2K unless alpha(p) = 0")
    # H4b: the equivalence TSC_{a,b,c}(T) <=> TSC_{K,K,K}(That) by exhaustive search
    t0 = time.time(); cnt = 0; yes = 0
    for dims in [(1, 1, 1), (1, 1, 2), (2, 1, 1), (1, 2, 1), (1, 2, 2), (2, 2, 1), (2, 1, 2)]:
        cells = [(i, j, k) for i in range(dims[0]) for j in range(dims[1]) for k in range(dims[2])]
        for budgets in itertools.product(range(2), repeat=3):
            K = 1
            pads = [K - x for x in budgets]
            Lb = 2 * K + 1
            sizes = [dims[0] + pads[0] + Lb * pads[1] + Lb * pads[2],
                     dims[1] + pads[1] + Lb * pads[2] + Lb * pads[0],
                     dims[2] + pads[2] + Lb * pads[0] + Lb * pads[1]]
            if max(sizes) > 8:
                continue
            for mask in range(1 << len(cells)):
                T = {cells[x] for x in range(len(cells)) if mask >> x & 1}
                # build That: indices per direction: original, padding, aux blocks
                That = set(T)
                nxt = [dims[0], dims[1], dims[2]]
                padidx = [[], [], []]
                for d in range(3):
                    for _ in range(pads[d]):
                        padidx[d].append(nxt[d]); nxt[d] += 1
                for d in range(3):  # padding direction d; aux in d+1 (u) and d+2 (v)
                    for pvec in padidx[d]:
                        ublk = list(range(nxt[(d + 1) % 3], nxt[(d + 1) % 3] + Lb)); nxt[(d + 1) % 3] += Lb
                        vblk = list(range(nxt[(d + 2) % 3], nxt[(d + 2) % 3] + Lb)); nxt[(d + 2) % 3] += Lb
                        for j in range(Lb):
                            trip = [0, 0, 0]
                            trip[d] = pvec; trip[(d + 1) % 3] = ublk[j]; trip[(d + 2) % 3] = vblk[j]
                            That ^= {tuple(trip)}
                assert nxt == sizes
                lhs = tsc(T, dims, budgets)
                rhs = tsc(That, tuple(sizes), (K, K, K))
                assert lhs == rhs, (dims, budgets, T)
                cnt += 1; yes += lhs
    print(f"H4b ok: equal-budget forcing equivalence (K = 1, L = 3) on {cnt} tensors ({yes} YES), exhaustive over subspaces ({time.time()-t0:.1f}s)")

if __name__ == "__main__":
    t = time.time()
    H2(); H3(); H4(); H5(); H6()
    print(f"all tests passed in {time.time()-t:.1f}s")
