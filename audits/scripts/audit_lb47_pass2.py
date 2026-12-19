#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 305) of proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md (LB47).

Mode pencil: classification of pencils <C, D> in Lambda^2 F2^n with C D = 0.
  n = 5, 6: every nonzero C, every D in the annihilator outside <C>.
  n = 7, 8: C a Darboux representative of each rank, every D in the annihilator.
  Claim tested: either all three members have rank 2 and a common linear divisor, or the ranks are (2,4,4)
  and the joint support has dimension 4 (then the pencil is <ab, ac+bd> by the count of pass 1 in dimension 4).
Mode punct: the punctured matching lemma as an abstract statement, with ARBITRARY invertible M.
  Coordinates A (m), B (m), V (v). Row 0 = sum_i a_i b_i v_i. Row 1 = sum_j g_j b_j e_j (g a permutation of A,
  e an injection into V). Unknown quadrics F_1..F_m. System: sum_i a_i F_i = row 0 and
  sum_j b_j sum_i M_ji F_i = row 1. Prediction of the proof: solvable iff M = identity and g = identity.
Standard library only.
"""
import sys, itertools, random

def pairs(n): return list(itertools.combinations(range(n), 2))

def rank_and_rowspace(C, n, P):
    rows = [0]*n
    for k, (i, j) in enumerate(P):
        if C >> k & 1:
            rows[i] |= 1 << j; rows[j] |= 1 << i
    basis = []
    for r in rows:
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis), basis

def span_dim(vs):
    basis = []
    for r in vs:
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r)
    return len(basis)

def kernel(cols):
    """cols: list of ints (images of basis vectors). Returns basis of {x : sum x_k cols[k] = 0} as bitmasks."""
    piv = {}; ker = []
    for k, c in enumerate(cols):
        tag = 1 << k
        while c:
            h = c.bit_length() - 1
            if h in piv:
                pc, pt = piv[h]; c ^= pc; tag ^= pt
            else:
                piv[h] = (c, tag); break
        if not c: ker.append(tag)
    return ker

def pencil_mode():
    for n in (5, 6, 7, 8):
        P = pairs(n); idx4 = {q: k for k, q in enumerate(itertools.combinations(range(n), 4))}
        mul = {}
        for k1, (i, j) in enumerate(P):
            for k2, (k, l) in enumerate(P):
                if len({i, j, k, l}) == 4:
                    mul[k1, k2] = 1 << idx4[tuple(sorted((i, j, k, l)))]
        def times(C):
            cols = []
            for k2 in range(len(P)):
                v = 0
                for k1 in range(len(P)):
                    if C >> k1 & 1 and (k1, k2) in mul: v ^= mul[k1, k2]
                cols.append(v)
            return cols
        if n <= 6:
            Cs = range(1, 1 << len(P)); label = "all nonzero C"
        else:
            Cs = []
            for r in range(1, n//2 + 1):
                Cs.append(sum(1 << P.index((2*t, 2*t+1)) for t in range(r)))
            label = "Darboux representatives of each rank"
        stats = {}; kd = {}; bad = 0
        for C in Cs:
            rC, sC = rank_and_rowspace(C, n, P)
            ker = kernel(times(C))
            kd.setdefault(rC, set()).add(len(ker))
            for t in range(1, 1 << len(ker)):
                D = 0
                for b in range(len(ker)):
                    if t >> b & 1: D ^= ker[b]
                if D == C: continue
                rD, sD = rank_and_rowspace(D, n, P); rE, sE = rank_and_rowspace(C ^ D, n, P)
                ranks = tuple(sorted((rC, rD, rE)))
                supp = span_dim(sC + sD)
                if ranks == (2, 2, 2):
                    common = (2 + 2 - span_dim(sC + sD)) >= 1 and (2 + 2 - span_dim(sC + sE)) >= 1
                    # common divisor of the whole pencil: the three planes share a vector; C = u c, D = u d
                    key = ("2,2,2", "common divisor" if common and supp == 3 else "NO common divisor")
                    if not (common and supp == 3): bad += 1
                elif ranks == (2, 4, 4):
                    key = ("2,4,4", "support dim %d" % supp)
                    if supp != 4: bad += 1
                else:
                    key = (str(ranks), "support dim %d" % supp); bad += 1
                stats[key] = stats.get(key, 0) + 1
        print("pencil n=%d (%s): annihilator dimensions by rank of C: %s" % (n, label, {r: sorted(s) for r, s in sorted(kd.items())}))
        print("   ordered pairs (C, D), D outside <C>, C D = 0, by type: %s ; violations of the claim: %d" % (dict(sorted(stats.items())), bad))

def invertible(m):
    out = []
    for rows in itertools.product(range(1, 1 << m), repeat=m):
        if span_dim(list(rows)) == m: out.append(rows)
    return out

def punct_setup(m, v):
    n = 2*m + v
    P2 = {q: k for k, q in enumerate(itertools.combinations(range(n), 2))}
    T3 = list(itertools.combinations(range(n), 3)); e3 = {q: k for k, q in enumerate(T3)}
    return n, P2, T3, e3

def left_kernel(M, m, v, setup):
    n, P2, T3, e3 = setup; np2 = len(P2); ne = len(T3)
    # equation vectors over unknowns (i, pair); rows: 0..ne-1 row 0, ne..2ne-1 row 1
    eqs = []
    for mu in T3:
        vec = 0
        for c in mu:
            if c < m:
                rest = tuple(x for x in mu if x != c); vec ^= 1 << (c*np2 + P2[rest])
        eqs.append(vec)
    for mu in T3:
        vec = 0
        for c in mu:
            if m <= c < 2*m:
                j = c - m; rest = tuple(x for x in mu if x != c)
                for i in range(m):
                    if M[j] >> i & 1: vec ^= 1 << (i*np2 + P2[rest])
        eqs.append(vec)
    return kernel(eqs)   # combinations of equations with zero left side

def punct_mode(m, v, sample=None, seed=1):
    setup = punct_setup(m, v); n, P2, T3, e3 = setup; ne = len(T3)
    rhs0 = 0
    for i in range(m): rhs0 ^= 1 << e3[(i, m + i, 2*m + i)]
    Ms = invertible(m)
    rng = random.Random(seed)
    ident = tuple(1 << i for i in range(m))
    if sample:
        perms = [tuple(1 << s[i] for i in range(m)) for s in itertools.permutations(range(m))]
        Ms = perms + rng.sample(Ms, sample)
    configs = [(g, e) for g in itertools.permutations(range(m)) for e in itertools.permutations(range(v), m)]
    solv = 0; solv_expected = 0; other = []
    for M in Ms:
        lk = left_kernel(M, m, v, setup)
        k0 = [bin(k & rhs0).count("1") & 1 for k in lk]
        for (g, e) in configs:
            bits = [ne + e3[tuple(sorted((g[j], m + j, 2*m + e[j])))] for j in range(m)]
            ok = True
            for k, p0 in zip(lk, k0):
                p = p0
                for b in bits: p ^= k >> b & 1
                if p: ok = False; break
            if ok:
                solv += 1
                if M == ident and g == tuple(range(m)): solv_expected += 1
                else: other.append((M, g, e))
    print("punct m=%d v=%d: %d matrices M (%s) x %d row-1 configurations; solvable: %d; of these with M = I and g = id: %d; predicted number: %d; other solvable: %d"
          % (m, v, len(Ms), "all invertible" if not sample else "all permutations + %d random invertible" % sample,
             len(configs), solv, solv_expected, len(list(itertools.permutations(range(v), m))), len(other)))
    if other: print("   UNEXPECTED:", other[:5])

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "pencil": pencil_mode()
    elif mode == "punct":
        punct_mode(1, 2); punct_mode(2, 3); punct_mode(2, 4); punct_mode(3, 4); punct_mode(3, 5)
    elif mode == "punct4":
        punct_mode(4, 6, sample=int(sys.argv[2]) if len(sys.argv) > 2 else 60)
