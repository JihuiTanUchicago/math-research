#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/HALF_DIMENSION.md (R004).  New angles:

Part A (logical core of H4 (ii) to (iv), without any rank threshold).
  For T in ker mu of rank 2r and ANY r-dimensional U'' in the support S, the
  proof of H4 shows that the two statements
     (a) (S_x + S_x') cap U'' = 0 for all good x, x'   (good: K_x cap U'' = 0)
     (b) the good x span V^*
  cannot both hold.  This is tested exhaustively over all r-dimensional
  subspaces U'' of S (Lagrangian or not) for kernel elements T with n = 6,
  together with the dualities dim S_x = 2r - dim K_x and
  dim(K_x cap K_x') = 2r - dim(S_x + S_x') used in H1 and H4 (ii).

Part B (the non-Lagrangian configuration, r = 2, and R004 for t = 1).
  If c3 c4 = c1 c2 =: Q then c3 Q = c4 Q = 0.  So if the kernel of
  c -> c Q on Lambda^2 V is exactly <c1, c2>, then every (c3, c4) with
  c3 c4 = Q spans <c1, c2>, i.e. c3 ^ c4 = c1 ^ c2: no kernel element
  c1 ^ c2 + c3 ^ c4 of rank 4 (H4, r = 2, U'' = <c1, c2> non-Lagrangian) and
  no second lift of rank 2 (R004, t = 1).  Tested for n = 10, 11, 12 with all
  nonzero elements of <c1, c2> of rank > 8.  If the kernel is larger, all
  pairs inside it are enumerated.
  Control derived by hand before running: c1 = z0z1 + z2z3, c2 = z4z5 + z6z7
  (ranks 4, n = 8), Q = c1 c2: every monomial of Q contains z0z1 or z2z3,
  and z0z1 contains z0, z2z3 contains z2, so z0 z2 Q = 0 and the kernel is strictly larger than <c1, c2>.  The control asserts only
  kernel dimension > 2.

Standard library only.  Seeded."""
import random, itertools, time
rnd = random.Random(2026121801)
T0 = time.time()

def rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)

def span_basis(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return list(piv.values())

def kernel(cols):
    """all lambda (bitmask over cols) with XOR of selected cols = 0: basis"""
    piv = {}; ker = []
    for i, v in enumerate(cols):
        tag = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; tag ^= piv[h][1]
            else: piv[h] = (v, tag); break
        if not v: ker.append(tag)
    return ker

def bits(m):
    out = []
    while m:
        i = m & -m; out.append(i.bit_length() - 1); m ^= i
    return out

# ---------------------------------------------------------------- Part A
def partA(n, d, samples):
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    N = len(pairs)
    quads = {frozenset(q): i for i, q in enumerate(itertools.combinations(range(n), 4))}
    def mul2(A, B):                       # product of 2-forms (masks over pairs) -> mask over quads
        r = 0
        for i in bits(A):
            for j in bits(B):
                s = frozenset(pairs[i] + pairs[j])
                if len(s) == 4: r ^= 1 << quads[s]
        return r
    def form_rank(C):                     # rank of the alternating matrix of C
        rows = [0] * n
        for i in bits(C):
            a, b = pairs[i]; rows[a] |= 1 << b; rows[b] |= 1 << a
        return rank(rows)
    def iota(x, C):                       # iota_x C in V (mask over z's)
        v = 0
        for i in bits(C):
            a, b = pairs[i]
            if x >> a & 1: v ^= 1 << b
            if x >> b & 1: v ^= 1 << a
        return v
    def functional(x, y):                 # x ^ y as a mask over pairs: C -> C(x, y) = parity(mask & C)
        m = 0
        for i, (a, b) in enumerate(pairs):
            if ((x >> a) & (y >> b) ^ (x >> b) & (y >> a)) & 1: m |= 1 << i
        return m
    par = lambda v: bin(v).count('1') & 1
    stats = {}
    done = 0
    while done < samples:
        while True:
            W = [rnd.randrange(1, 1 << N) for _ in range(d)]
            if rank(W) == d: break
        ij = [(i, j) for i in range(d) for j in range(i + 1, d)]
        ker = kernel([mul2(W[i], W[j]) for i, j in ij])
        if not ker: continue
        g = 0
        for k in ker:
            if rnd.random() < 0.5: g ^= k
        if not g: continue
        G = [0] * d
        for t, (i, j) in enumerate(ij):
            if g >> t & 1: G[i] |= 1 << j; G[j] |= 1 << i
        r2 = rank(G)
        r = r2 // 2
        if r < 1 or r > 3: continue
        # T(phi) = sum_ij G_ij phi(w_i) w_j
        def Tmap(phi):
            v = 0
            for i in range(d):
                if par(phi & W[i]):
                    for j in bits(G[i]): v ^= W[j]
            return v
        # check mu(T) = 0 directly
        acc = 0
        for t, (i, j) in enumerate(ij):
            if g >> t & 1: acc ^= mul2(W[i], W[j])
        assert acc == 0
        Sb = []
        for i in range(d):
            v = 0
            for j in bits(G[i]): v ^= W[j]
            Sb.append(v)
        Sb = span_basis(Sb); assert len(Sb) == 2 * r
        Sel = []                           # all elements of S with coordinates
        for lam in range(1 << (2 * r)):
            v = 0
            for k in bits(lam): v ^= Sb[k]
            Sel.append(v)
        X = range(1 << n)
        Kx = {}; Sx = {}
        for x in X:
            Kx[x] = [C for C in Sel if C and iota(x, C) == 0]          # nonzero elements of K_x
            Sx[x] = span_basis([Tmap(functional(x, 1 << b)) for b in range(n)])
            dK = len(Kx[x]).bit_length()                               # 2^dK - 1 nonzero elements
            assert len(Kx[x]) == (1 << dK) - 1
            assert len(Sx[x]) == 2 * r - dK                            # H1
            assert rank(Sx[x] + Sb) == 2 * r                           # S_x inside S
            for C in Sx[x]: assert form_rank(C) <= min(4 * r, 2 * len(Sx[x]))   # H1, H1'
        # duality of H4 (ii) on a sample of pairs
        for _ in range(60):
            x, x2 = rnd.randrange(1 << n), rnd.randrange(1 << n)
            inter = len(set(Kx[x]) & set(Kx[x2])) + 1
            assert inter == 1 << (2 * r - rank(Sx[x] + Sx[x2]))
        # all r-dimensional subspaces U'' of S
        seen = set(); nsub = 0; both = 0; a_only = 0; b_only = 0; neither = 0; nonlag = 0
        nz = Sel[1:]
        for combo in itertools.combinations(nz, r):
            if rank(list(combo)) < r: continue
            els = set()
            for lam in range(1, 1 << r):
                v = 0
                for k in bits(lam): v ^= combo[k]
                els.add(v)
            key = frozenset(els)
            if key in seen: continue
            seen.add(key); nsub += 1
            good = [x for x in X if not (set(Kx[x]) & els)]
            b = rank(good) == n
            a = True
            # (S_x + S_x') cap U'' = 0  for good x, x'
            Ub = list(combo)
            sums = {}
            for x in good:
                for x2 in good:
                    if x2 < x: continue
                    sp = span_basis(Sx[x] + Sx[x2])
                    if rank(sp + Ub) < len(sp) + r: a = False; break
                if not a: break
            if a and b: both += 1
            elif a: a_only += 1
            elif b: b_only += 1
            else: neither += 1
        assert both == 0, "core of H4 violated"
        key = (r,)
        s = stats.setdefault(key, [0, 0, 0, 0, 0])
        s[0] += 1; s[1] += nsub; s[2] += a_only; s[3] += b_only; s[4] += neither
        done += 1
    for (r,), s in sorted(stats.items()):
        print(f"A: n={n} d={d} r={r}: {s[0]} kernel elements, {s[1]} subspaces U'' of dimension r: "
              f"(a) and (b) never both; (a) only {s[2]}, (b) only {s[3]}, neither {s[4]}  [{time.time()-T0:.0f}s]")

# ---------------------------------------------------------------- Part B
def partB(n, trials, minrank, fixed=None):
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    def rows_of(Cset):
        rows = [0] * n
        for m in Cset:
            a, b = bits(m); rows[a] |= 1 << b; rows[b] |= 1 << a
        return rows
    def mul(A, B):
        R = set()
        for a in A:
            for b in B:
                if not a & b: R ^= {a | b}
        return R
    res = []
    for _ in range(trials):
        if fixed: c1, c2 = fixed
        else:
            while True:
                c1 = {(1 << a) | (1 << b) for a, b in pairs if rnd.random() < 0.5}
                c2 = {(1 << a) | (1 << b) for a, b in pairs if rnd.random() < 0.5}
                if min(rank(rows_of(c)) for c in (c1, c2, c1 ^ c2)) >= minrank: break
        Q = mul(c1, c2)
        idx = {}
        cols = []
        for a, b in pairs:
            P = mul({(1 << a) | (1 << b)}, Q); v = 0
            for m in P: v |= 1 << idx.setdefault(m, len(idx))
            cols.append(v)
        ker = kernel(cols)
        kforms = [{(1 << pairs[i][0]) | (1 << pairs[i][1]) for i in bits(k)} for k in ker]
        code = lambda C: sum(1 << pairs.index(tuple(bits(m))) for m in C)
        U = [code(c1), code(c2)]
        assert rank(U + [code(k) for k in kforms]) == len(ker)       # <c1, c2> inside the kernel
        extra = 0
        if len(ker) > 2 and len(ker) <= 9:
            els = []
            for lam in range(1, 1 << len(ker)):
                C = set()
                for k in bits(lam): C ^= kforms[k]
                els.append(C)
            for i in range(len(els)):
                for j in range(i + 1, len(els)):
                    if mul(els[i], els[j]) == Q and rank(U + [code(els[i]), code(els[j])]) > 2: extra += 1
        res.append((len(ker), extra))
    return res

if __name__ == "__main__":
    partA(6, 6, 40)
    partA(6, 8, 40)
    for n, tr in ((10, 12), (11, 6), (12, 4)):
        res = partB(n, tr, 10)
        assert all(k == 2 and e == 0 for k, e in res), res
        print(f"B: n={n}: {tr} random pencils <c1, c2> with all nonzero ranks >= 10: kernel of c -> c*c1*c2 on Lambda^2 V "
              f"has dimension exactly 2 in all; so c3 c4 = c1 c2 forces <c3, c4> = <c1, c2>  [{time.time()-T0:.0f}s]")
    z = lambda a, b: (1 << a) | (1 << b)
    res = partB(8, 1, 0, fixed=({z(0, 1), z(2, 3)}, {z(4, 5), z(6, 7)}))
    assert res[0][0] > 2
    print(f"B control (ranks 4, n=8): kernel dimension {res[0][0]} > 2; pairs (c3, c4) in the kernel with c3 c4 = Q and span != <c1, c2>: "
          f"{res[0][1] if res[0][0] <= 9 else 'not enumerated'}")
    print(f"ALL CHECKS PASSED  [{time.time()-T0:.0f}s]")
