#!/usr/bin/env python3
"""Second AI audit: independent implementation of the algorithm of
proofs/RANK_GAP_DECODING.md (R005), run literally on planted instances with
t = 1 (n = 26, random forms) and t = 2 (n = 82, forms from the field with
2^41 elements, then a random change of basis).  The algorithm sees only Q.
2-forms are n x n alternating matrices stored as lists of row bitmasks.
Standard library only.  Seeded.  About 2 minutes."""
import random, itertools, sys, time
rnd = random.Random(2026113005)
T0 = time.time()

def rank(rows):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)
def madd(A, B): return [a ^ b for a, b in zip(A, B)]
def mono(A, n): return [(a, b) for a in range(n) for b in range(a + 1, n) if A[a] >> b & 1]
def mul(A, B, n):
    """product of two 2-forms as a set of 4-bit masks"""
    R = set(); MB = [((1 << c) | (1 << d)) for c, d in mono(B, n)]
    for a, b in mono(A, n):
        m = (1 << a) | (1 << b)
        for m2 in MB:
            if not m & m2: R ^= {m | m2}
    return R
def bits(m):
    out = []
    while m:
        i = m & -m; out.append(i.bit_length() - 1); m ^= i
    return out

def planted(t, n):
    if t == 1:
        while True:
            fs = []
            for _ in range(2):
                A = [0] * n
                for a in range(n):
                    for b in range(a + 1, n):
                        if rnd.random() < 0.5: A[a] |= 1 << b; A[b] |= 1 << a
                fs.append(A)
            if all(rank(X) == n for X in (fs[0], fs[1], madd(fs[0], fs[1]))): return fs
    # t = 2: n = 2k, blocks [[0, M],[M^T, 0]] with M multiplication matrices
    k = n // 2; poly = (1 << 41) | (1 << 3) | 1; assert k == 41
    def fmul(x, y):
        r = 0
        while y:
            if y & 1: r ^= x
            y >>= 1; x <<= 1
            if x >> k & 1: x ^= poly
        return r
    while True:
        el = [rnd.randrange(1, 1 << k) for _ in range(4)]
        if rank(el) == 4: break
    while True:
        g = [rnd.randrange(1, 1 << n) for _ in range(n)]
        if rank(g) == n: break
    fs = []
    for e in el:
        A = [[0] * n for _ in range(n)]
        for j in range(k):
            col = fmul(e, 1 << j)
            for i in range(k):
                if col >> i & 1: A[i][k + j] = A[k + j][i] = 1
        # change of basis: A' = g A g^T
        Arows = [sum(A[i][j] << j for j in range(n)) for i in range(n)]
        gA = []
        for i in range(n):
            v = 0
            for j in bits(g[i]): v ^= Arows[j]
            gA.append(v)                     # row i of g A
        out = [0] * n
        for i in range(n):
            for j in range(n):
                if bin(gA[i] & g[j]).count('1') & 1: out[i] |= 1 << j
        assert all(out[i] >> i & 1 == 0 for i in range(n))
        assert all((out[i] >> j & 1) == (out[j] >> i & 1) for i in range(n) for j in range(n))
        fs.append(out)
    return fs

def run(t, n):
    R = 16 * t * t + 8 * t
    fs = planted(t, n)                      # A_1, B_1, ..., A_t, B_t
    # promise: every nonzero element of U has rank > R
    minrk = n
    for lam in range(1, 1 << (2 * t)):
        X = [0] * n
        for i in range(2 * t):
            if lam >> i & 1: X = madd(X, fs[i])
        minrk = min(minrk, rank(X))
    assert minrk > R, (minrk, R)
    Q = set()
    for i in range(t): Q ^= mul(fs[2 * i], fs[2 * i + 1], n)
    print(f"t={t} n={n} R={R}: planted U, minimum nonzero rank {minrk}; |Q| = {len(Q)} monomials  [{time.time()-T0:.0f}s]")
    # ---- from here on only Q is used -------------------------------------
    P = [(a, b) for a in range(n) for b in range(a + 1, n)]
    c = {p: [0] * n for p in P}
    for m in Q:
        ix = bits(m)
        for u in range(4):
            for v in range(u + 1, 4):
                rest = [ix[w] for w in range(4) if w != u and w != v]
                M = c[(ix[u], ix[v])]
                M[rest[0]] ^= 1 << rest[1]; M[rest[1]] ^= 1 << rest[0]
    # step 1
    basis = []; examined = 0
    for p in P:
        if len(basis) == 2 * t: break
        examined += 1
        cand = basis + [p]; bad = False
        for lam in range(1, 1 << len(cand)):
            X = [0] * n
            for i, q in enumerate(cand):
                if lam >> i & 1: X = madd(X, c[q])
            if rank(X) <= 4 * t * len(cand): bad = True; break
        if not bad: basis.append(p)
    assert len(basis) == 2 * t
    print(f"  step 1: basis pairs {basis} after examining {examined} pairs")
    # step 2
    combos = []
    for lam in range(1 << (2 * t)):
        X = [0] * n
        for i in range(2 * t):
            if lam >> i & 1: X = madd(X, c[basis[i]])
        combos.append(X)
    thr = 8 * t * t + 4 * t
    lam_of = {}; maxgood = 0; minbad = n
    for p in P:
        good = []
        for lam in range(1 << (2 * t)):
            rk = rank(madd(c[p], combos[lam]))
            if rk <= thr: good.append(lam); maxgood = max(maxgood, rk)
            else: minbad = min(minbad, rk)
        assert len(good) == 1, (p, good)
        lam_of[p] = good[0]
    print(f"  step 2: unique coordinate vector for all {len(P)} pairs; threshold {thr}; "
          f"largest accepted rank {maxgood}, smallest rejected rank {minbad}  [{time.time()-T0:.0f}s]")
    # step 3
    D = []
    for k in range(2 * t):
        X = [0] * n
        for (a, b) in P:
            if lam_of[(a, b)] >> k & 1: X[a] |= 1 << b; X[b] |= 1 << a
        D.append(X)
    # step 4: solve sum G_jk D_j D_k = Q
    jk = [(j, k) for j in range(2 * t) for k in range(j + 1, 2 * t)]
    prods = [mul(D[j], D[k], n) for j, k in jk]
    # Gaussian elimination on sets of monomials (pivot = smallest monomial)
    piv = []                                   # (pivot monomial, set, tag)
    for i, S in enumerate(prods):
        S = set(S); tag = 1 << i
        for pm, PS, ptag in piv:
            if pm in S: S ^= PS; tag ^= ptag
        assert S, "products D_j D_k dependent"   # mu injective on Lambda^2 <D>
        piv.append((min(S), S, tag))
    S = set(Q); tag = 0
    for pm, PS, ptag in piv:
        if pm in S: S ^= PS; tag ^= ptag
    assert not S, "Q not in the span of the D_j D_k"
    sols = [tag]                               # unique by independence
    G = [[0] * (2 * t) for _ in range(2 * t)]
    for i, (j, k) in enumerate(jk):
        if sols[0] >> i & 1: G[j][k] = G[k][j] = 1
    print(f"  step 4: products D_j D_k independent; unique solution G = {G}  [{time.time()-T0:.0f}s]")
    # step 5: symplectic normal form of sum G_jk D_j ^ D_k
    vecs = [list(d) for d in D]; Gm = [row[:] for row in G]; out = []
    alive = list(range(2 * t))
    while alive:
        j = alive[0]
        k = next(k for k in alive if Gm[j][k])       # exists iff G invertible
        # T = D_j ^ B + D_k ^ C + (rest), B = sum_l G_jl D_l = D_k + B',
        # C = sum_{m in rest} G_km D_m; so T = (D_j + C) ^ B + B' ^ C + (rest)
        rest = [l for l in alive if l not in (j, k)]
        Bnew = [0] * n
        for l in alive:
            if Gm[j][l]: Bnew = madd(Bnew, vecs[l])
        Anew = vecs[j]
        for l in rest:
            if Gm[k][l]: Anew = madd(Anew, vecs[l])
        # new G on rest: G_lm + G_jl G_km + G_jm G_kl
        newG = {(l, m): Gm[l][m] ^ (Gm[j][l] & Gm[k][m]) ^ (Gm[j][m] & Gm[k][l]) for l in rest for m in rest}
        for (l, m), v in newG.items(): Gm[l][m] = v
        out.append((Anew, Bnew)); alive = rest
    assert len(out) == t
    Q2 = set()
    for A, B in out: Q2 ^= mul(A, B, n)
    assert Q2 == Q
    print(f"  step 5: recovered {t} products with sum exactly Q")
    # ---- comparison with the hidden data (not available to the algorithm) -
    def Ltrue(p):
        a, b = p; X = [0] * n
        for i in range(t):
            A, B = fs[2 * i], fs[2 * i + 1]
            if A[a] >> b & 1: X = madd(X, B)
            if B[a] >> b & 1: X = madd(X, A)
        return X
    flat = lambda X: sum(X[i] << (n * i) for i in range(n))
    assert rank([flat(Ltrue(p)) for p in basis]) == 2 * t                      # Claim 1
    for p in rnd.sample(P, min(len(P), 400)):                                  # Claim 2
        X = Ltrue(p)
        for k in range(2 * t):
            if lam_of[p] >> k & 1: X = madd(X, Ltrue(basis[k]))
        assert not any(X)
    assert rank([flat(X) for X in fs]) == 2 * t
    assert rank([flat(X) for X in fs] + [flat(X) for X in D]) == 2 * t and rank([flat(X) for X in D]) == 2 * t   # Claim 3
    # the recovered lift equals the planted lift H (uniqueness, R004): compare as tensors
    def lift(prs):
        tens = {}
        for A, B in prs:
            fa, fb = mono(A, n), mono(B, n)
            for x in fa:
                for y in fb:
                    if x != y:
                        key = (min(x, y), max(x, y)); tens[key] = tens.get(key, 0) ^ 1
        return {k for k, v in tens.items() if v}
    if t == 1 or n <= 30:
        assert lift(out) == lift([(fs[2 * i], fs[2 * i + 1]) for i in range(t)])
        print("  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift")
    else:
        print("  hidden-data comparison: basis independent, coordinates true (400 sampled pairs), <D> = U")

for seed_run in range(3): run(1, 26)
run(2, 82)
print(f"ALL CHECKS PASSED  [{time.time()-T0:.0f}s]")
