# Audit run 215, write-up Section 22.3: the reduction "by monotonicity it suffices to treat the normal form",
# rederived by the auditor in three steps and tested step by step.
#  B: F2^n x F2^n -> F2^m symmetric bilinear (m symmetric matrices S_k), D(x) = B(x,x) = (diag S_k . x)_k, d = rank D.
#  Step 1: pi = a projection of F2^m onto im D:      Z(B) subset of Z(pi B),  diagonal of pi B is D.
#  Step 2: U = a complement of ker D in F2^n:        |Z(pi B)| / 4^n <= |Z(pi B restricted to U x U)| / 4^d.
#  Step 3: in a basis (e_i) of U and (D e_i) of im D the restriction is x o z + A(x,z), A_k alternating; |Z| <= 3^d
#          is then checked directly for d <= 3 (all normal forms were enumerated in runs 139, 207 for d <= 4).
import itertools, random, sys
def par(v): return bin(v).count("1") & 1
def rank(vs):
    b = []
    for v in vs:
        for w in b: v = min(v, v ^ w)
        if v: b.append(v)
    return len(b)
def span(vs):
    s = {0}
    for v in vs: s |= {x ^ v for x in s}
    return s
def check(n, m, S):  # S[k][a] = row a of S_k as a mask
    def Bv(x, z):  # value in F2^m as mask
        r = 0
        for k in range(m):
            t = 0
            for a in range(n):
                if x >> a & 1: t ^= par(S[k][a] & z)
            r |= t << k
        return r
    Dimg = [Bv(1 << a, 1 << a) for a in range(n)]            # D(e_a)
    d = rank(Dimg)
    val = [[Bv(x, z) for z in range(1 << n)] for x in range(1 << n)]
    for x in range(1 << n):
        dx = 0
        for a in range(n):
            if x >> a & 1: dx ^= Dimg[a]
        assert val[x][x] == dx                                  # D is additive
    Z = sum(1 for x in range(1 << n) for z in range(1 << n) if val[x][z] == 0)
    # choose U: greedy subset of coordinates vectors would not be general; take random vectors until D|U injective
    while True:
        U = []
        cand = list(range(1, 1 << n)); random.shuffle(cand)
        img = []
        for u in cand:
            du = val[u][u]
            if rank(img + [du]) > len(img): U.append(u); img.append(du)
            if len(U) == d: break
        if len(U) == d: break
    # projection onto im D along a random complement: express w = sum c_i img_i + (complement part); coordinates c
    comp = []
    cand = list(range(1, 1 << m)); random.shuffle(cand)
    for w in cand:
        if rank(img + comp + [w]) > len(img) + len(comp): comp.append(w)
    basis = img + comp
    coord = {}
    for c in range(1 << m):
        w = 0
        for i in range(m):
            if c >> i & 1: w ^= basis[i]
        coord[w] = c & ((1 << d) - 1)                           # coordinates along img only = pi(w)
    Z1 = sum(1 for x in range(1 << n) for z in range(1 << n) if coord[val[x][z]] == 0)
    Us = []
    for c in range(1 << d):
        u = 0
        for i in range(d):
            if c >> i & 1: u ^= U[i]
        Us.append(u)
    Z2 = sum(1 for x in Us for z in Us if coord[val[x][z]] == 0)
    ok1 = Z <= Z1
    ok2 = Z1 * 4 ** d <= Z2 * 4 ** n
    # step 3: normal form in coordinates: pi B(U_c, U_c') = c o c' + A(c, c') with A(c, c) = 0, A symmetric
    ok3 = True
    for c in range(1 << d):
        if coord[val[Us[c]][Us[c]]] != c: ok3 = False
    ok4 = Z2 <= 3 ** d
    return d, ok1, ok2, ok3, ok4, Z * 4 ** d == 3 ** d * 4 ** n
def symm_from_bits(n, m, bits):
    pairs = [(a, b) for a in range(n) for b in range(a, n)]
    S = []
    for k in range(m):
        rows = [0] * n
        for (a, b) in pairs:
            if bits & 1:
                rows[a] |= 1 << b; rows[b] |= 1 << a
            bits >>= 1
        S.append(rows)
    return S
random.seed(215)
for (n, m, mode, cnt) in [(2, 2, "all", 0), (2, 3, "all", 0), (3, 2, "all", 0), (3, 3, "random", 6000), (4, 3, "random", 1500), (4, 4, "random", 1500), (5, 3, "random", 300), (5, 5, "random", 300)]:
    nb = m * n * (n + 1) // 2
    it = range(1 << nb) if mode == "all" else (random.getrandbits(nb) for _ in range(cnt))
    tot = 0; bad = [0, 0, 0, 0]; eq = 0; hist = {}
    for bits in it:
        # in random mode thin out the matrices so that small rank D and large zero sets occur
        if mode == "random" and random.random() < 0.5: bits &= random.getrandbits(nb)
        d, o1, o2, o3, o4, e = check(n, m, symm_from_bits(n, m, bits))
        tot += 1; hist[d] = hist.get(d, 0) + 1; eq += e and d > 0
        for i, o in enumerate((o1, o2, o3, o4)): bad[i] += (not o) and (i < 3 or d <= 4)
    print("n=%d m=%d %s: maps %d, failures step1 %d, step2 %d, step3 %d, |Z(normal form)| > 3^d (d <= 4) %d; equality Pr[B=0] = (3/4)^d with d > 0: %d; rank D histogram %s"
          % (n, m, mode, tot, bad[0], bad[1], bad[2], bad[3], eq, sorted(hist.items())))
