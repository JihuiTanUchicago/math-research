#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/FPT_STEP1_CLUSTERING.md (R008, steps 1 and 2).
New angles (pass 1: random dense instances, n <= 20, where distinct L-values are always far apart):
 F0  the formula  c_p = iota_b iota_a Q = L_p + E_p,
       L_p = sum_i A_i(p) B_i + B_i(p) A_i,
       E_p = sum_i (iota_a A_i)(iota_b B_i) + (iota_b A_i)(iota_a B_i)
     checked against the contraction of the expanded quartic (n <= 9), so that large n can be run
     without expanding Q.
 F1  ADVERSARIAL instances: factors that differ by low-rank forms, linearly dependent factors,
     repeated factors, so that U contains low-rank elements, distinct L-values are close, dim U < 2t and
     the greedy procedure merges several L-values into one center.  Proposition 1 (1), (2), (3) checked
     for three random processing orders; U is computed as the support of the lift H (rank of the
     alternating matrix of H in a basis of span{A_i, B_i}) and compared with span{L_p}.
 F2  larger sizes: t = 2 with n = 36, t = 3 with n = 44 (threshold 8t = 24 < n/2).
 F3  Proposition 2, soundness: for random tuples F_j (dependent ones included) and alternating G,
     the lift sum G_jk F_j ^ F_k has even rank <= m and the quartic is a sum of rank/2 products
     (explicit symplectic reduction, products multiplied out, n = 7).
2-forms: tuples of n row bitmasks (alternating matrices).  Standard library only.
Usage: python3 audit_fpt_step1_pass2.py        (about 1 to 2 minutes)
"""
import random, itertools
rnd = random.Random(31415)

def zero(n): return [0] * n
def add(A, B): return [x ^ y for x, y in zip(A, B)]
def rank(A):
    rows = [r for r in A if r]; r = 0
    while rows:
        p = rows.pop(); r += 1
        low = p & -p
        rows = [x ^ p if x & low else x for x in rows]
        rows = [x for x in rows if x]
    return r
def wedge(u, v, n):
    """u ^ v for vectors (bitmasks) as alternating matrix"""
    M = [0] * n
    for i in range(n):
        if u >> i & 1: M[i] ^= v
        if v >> i & 1: M[i] ^= u
    return M        # diagonal: u_i v_i + v_i u_i = 0
def rand_form(n, dens):
    M = [0] * n
    for i in range(n):
        for j in range(i):
            if rnd.random() < dens: M[i] ^= 1 << j; M[j] ^= 1 << i
    return M
def low_rank(n, r):
    M = zero(n)
    for _ in range(r // 2): M = add(M, wedge(rnd.randrange(1, 1 << n), rnd.randrange(1, 1 << n), n))
    return M
def key(A): return tuple(A)

# ---------- F0: formula against the expanded quartic
def F0():
    def toset(A, n): return frozenset((1 << i) | (1 << j) for i in range(n) for j in range(i) if A[i] >> j & 1)
    def mul(P, Q):
        R = set()
        for a in P:
            for b in Q:
                if a & b == 0: R ^= {a | b}
        return R
    def io(i, P): return frozenset(m ^ (1 << i) for m in P if m >> i & 1)
    c = 0
    for _ in range(40):
        n = rnd.randint(5, 9); t = rnd.randint(1, 3)
        AB = [(rand_form(n, .5), rand_form(n, .5)) for _ in range(t)]
        Q = set()
        for A, B in AB: Q ^= mul(toset(A, n), toset(B, n))
        for a in range(n):
            for b in range(a):
                L, E = LE(AB, a, b, n)
                assert toset(add(L, E), n) == io(b, io(a, frozenset(Q)))
                assert rank(E) <= 4 * t
                c += 1
    print("F0 c_p = L_p + E_p against the expanded quartic: %d pairs OK" % c)

def LE(AB, a, b, n):
    L = zero(n); E = zero(n)
    for A, B in AB:
        if A[a] >> b & 1: L = add(L, B)
        if B[a] >> b & 1: L = add(L, A)
        E = add(E, add(wedge(A[a], B[b], n), wedge(A[b], B[a], n)))
    return L, E

def span_dim(vecs):
    """dimension of the span of forms; forms flattened to ints"""
    basis = []
    for v in vecs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis), basis
def flat(A, n):
    x = 0
    for i, r in enumerate(A): x |= r << (i * n)
    return x

def lift_support_dim(AB, n):
    """rank of H = sum A_i ^ B_i in Lambda^2 E, computed in a basis of span{A_i, B_i}"""
    vs = [flat(X, n) for AB_ in AB for X in AB_]
    d, basis = span_dim(vs)
    # coordinates of each vector in an echelon basis
    ech = []
    for v in vs:
        w = v; comb = 0
        for (b, cb) in ech:
            if w ^ b < w: w ^= b; comb ^= cb
        if w: ech.append((w, 1 << len(ech))); ech.sort(reverse=True)
    def coords(v):
        comb = 0
        for (b, cb) in ech:
            if v ^ b < v: v ^= b; comb ^= cb
        assert v == 0
        return comb
    k = len(ech); Hm = [0] * k
    for i in range(0, len(vs), 2):
        x = coords(vs[i]); y = coords(vs[i + 1])
        for j in range(k):
            if x >> j & 1: Hm[j] ^= y
            if y >> j & 1: Hm[j] ^= x
    return rank(Hm)

def check_instance(AB, n, t, orders=3):
    pairs = [(a, b) for a in range(n) for b in range(a)]
    c = {}; L = {}
    for (a, b) in pairs:
        l, e = LE(AB, a, b, n)
        assert rank(e) <= 4 * t
        L[a, b] = l; c[a, b] = add(l, e)
    dimU, _ = span_dim([flat(L[p], n) for p in pairs])
    assert dimU == lift_support_dim(AB, n) <= 2 * t          # "the L_p span U", U = support of H
    Lvals = {key(L[p]) for p in pairs}
    out = []
    for o in range(orders):
        order = pairs[:]
        if o: rnd.shuffle(order)
        centers = []
        for p in order:
            if all(rank(add(c[p], c[q])) > 8 * t for q in centers): centers.append(p)
        assert len({key(L[p]) for p in centers}) == len(centers) <= 2 ** dimU      # item 1
        near = {}
        for p in pairs:                                                              # item 2
            near[p] = next(q for q in centers if rank(add(c[p], c[q])) <= 8 * t)
        basis = []; bs = []
        for p in order:                                                              # item 3
            v = flat(L[p], n)
            for x in bs: v = min(v, v ^ x)
            if v: bs.append(v); basis.append(p)
        assert len(basis) == dimU
        for p in basis: assert rank(add(L[p], c[near[p]])) <= 12 * t
        # worst case over ALL pairs, not only the basis: error rank of L_p against its center
        worst = max(rank(add(L[p], c[near[p]])) for p in pairs)
        assert worst <= 12 * t
        own = {key(L[p]) for p in centers}
        out.append((len(centers), len(Lvals), dimU, worst))
    return out

def family(kind, n, t):
    if kind == "dense":
        return [(rand_form(n, .5), rand_form(n, .5)) for _ in range(t)]
    if kind == "close":          # all factors = one of two base forms + low rank
        R1, R2 = rand_form(n, .5), rand_form(n, .5)
        return [(add(R1, low_rank(n, rnd.choice([0, 2, 4]))), add(R2, low_rank(n, rnd.choice([2, 4]))))
                for _ in range(t)]
    if kind == "lowrankU":       # U contains many low-rank elements: all factors low rank except one pair
        AB = [(rand_form(n, .5), rand_form(n, .5))]
        AB += [(low_rank(n, rnd.choice([2, 4, 6])), low_rank(n, rnd.choice([2, 4, 6]))) for _ in range(t - 1)]
        return AB
    if kind == "dependent":      # A_2 = A_1, B_3 = B_1 + B_2 ...: dim U < 2t
        A, B, C = rand_form(n, .5), rand_form(n, .5), rand_form(n, .5)
        AB = [(A, B), (A, C)]
        if t >= 3: AB.append((add(B, C), add(A, low_rank(n, 2))))
        return AB[:t] if t >= 2 else [(A, B)]
    if kind == "alllow":         # every factor of rank <= 6: every c_p has rank <= 6 + 4t; one center may serve all
        return [(low_rank(n, rnd.choice([2, 4, 6])), low_rank(n, rnd.choice([2, 4, 6]))) for _ in range(t)]

def F1F2():
    plan = [("dense", 28, 2, 2), ("close", 28, 2, 4), ("lowrankU", 28, 2, 4), ("dependent", 28, 2, 3),
            ("alllow", 28, 2, 4), ("close", 20, 1, 6), ("alllow", 20, 1, 6),
            ("dense", 36, 2, 1), ("close", 36, 2, 2), ("dependent", 44, 3, 1), ("close", 44, 3, 1),
            ("lowrankU", 44, 3, 1)]
    for kind, n, t, reps in plan:
        seen = set()
        for _ in range(reps):
            for o in check_instance(family(kind, n, t), n, t): seen.add(o)
        print("F1/F2 %-9s n=%d t=%d (8t=%d): %d instances x 3 orders OK; (centers, distinct L-values, dim U, "
              "max rank(L_p + center) over all pairs) seen: %s" % (kind, n, t, 8 * t, reps, sorted(seen)))

def F3():
    n = 7
    def toset(A): return frozenset((1 << i) | (1 << j) for i in range(n) for j in range(i) if A[i] >> j & 1)
    def mul(P, Q):
        R = set()
        for a in P:
            for b in Q:
                if a & b == 0: R ^= {a | b}
        return frozenset(R)
    def sadd(P, Q): return frozenset(set(P) ^ set(Q))
    cnt = 0; hist = {}
    for _ in range(400):
        m = rnd.randint(2, 6)
        F = [toset(rand_form(n, .4)) for _ in range(m)]
        if rnd.random() < .5: F[-1] = sadd(F[0], F[1])           # dependent tuple
        if rnd.random() < .2: F[1] = F[0]
        G = [[0] * m for _ in range(m)]
        for j in range(m):
            for k in range(j):
                G[j][k] = G[k][j] = rnd.randint(0, 1)
        Q = frozenset()
        for j in range(m):
            for k in range(j):
                if G[j][k]: Q = sadd(Q, mul(F[j], F[k]))
        # symplectic reduction of sum G_jk F_j ^ F_k, carried out on the tuple itself
        F = list(F); G = [r[:] for r in G]; prods = []
        alive = list(range(m))
        while True:
            pr = next(((j, k) for j in alive for k in alive if j < k and G[j][k]), None)
            if pr is None: break
            j, k = pr
            # H = F_j ^ (sum_l G_jl F_l) + ... : standard step  A = F_j + sum_{l != j,k} G_kl F_l , B = sum_l G_jl F_l
            A = F[j]; B = frozenset()
            for l in alive:
                if l != j and G[j][l]: B = sadd(B, F[l])
                if l != j and l != k and G[k][l]: A = sadd(A, F[l])
            prods.append((A, B))
            rest = [l for l in alive if l not in (j, k)]
            for a in rest:
                for b in rest:
                    if a < b and G[j][a] * G[k][b] ^ G[j][b] * G[k][a]:
                        G[a][b] ^= 1; G[b][a] ^= 1
            alive = rest
        R = frozenset()
        for A, B in prods: R = sadd(R, mul(A, B))
        assert R == Q and len(prods) <= m // 2
        hist[(m, len(prods))] = hist.get((m, len(prods)), 0) + 1; cnt += 1
    print("F3 Proposition 2 soundness: explicit decomposition into <= floor(m/2) products, %d tuples OK; "
          "(m, products) seen: %s" % (cnt, sorted(hist)))

if __name__ == "__main__":
    F0(); F3(); F1F2()
    print("ALL CHECKS PASSED")
