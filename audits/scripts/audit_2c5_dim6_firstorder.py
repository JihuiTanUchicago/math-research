"""Auditor re-computation of the first-order claims of section 6.1 of proofs/DIRECT_SUM_2C5.md
(shape (3,3,0), dimension 6), written from the statement of Lemma 3.2 only.
 (i)  radical 0: the 15 products C_j C_k of the six forced quadrics are linearly independent
      for every pair of killers (checked for all 15 unordered pairs of dihedral representatives);
 (ii) radical 2: for every 2-dim U in K^* (651) and every alternating B of rank 4 on K^*/U,
      is P(B) in C(U) E_2 ?  Author: solutions only for (cover, cover), U and B unique.
Usage: python3 audit_2c5_dim6_firstorder.py <file written by audit_2c5_data>"""
import sys, itertools
N = 10
def rref(vs):
    piv = {}
    for v in vs:
        for p, b in piv.items():
            if v >> p & 1: v ^= b
        if v:
            p = (v & -v).bit_length() - 1
            for q in list(piv):
                if piv[q] >> p & 1: piv[q] ^= v
            piv[p] = v
    return tuple(sorted(piv.values()))
def annih(basis):
    R = rref(basis); res = []
    pivs = [(b & -b).bit_length() - 1 for b in R]
    for f in range(N):
        if f in pivs: continue
        v = 1 << f
        for p, b in zip(pivs, R):
            if b >> f & 1: v |= 1 << p
        res.append(v)
    return rref(res)
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if not a & b: R ^= {a | b}
    return R
T = {1 << e | 1 << (5 + e) | 1 << (5 + (e + 1) % 5) for e in range(5)}
def perm(g, v): return sum(1 << g[i] for i in range(N) if v >> i & 1)
D = [[(e + s) % 5 for e in range(5)] + [5 + (i + s) % 5 for i in range(5)] for s in range(5)] + \
    [[(-e - 1 + s) % 5 for e in range(5)] + [5 + (-i + s) % 5 for i in range(5)] for s in range(5)]
killers = [annih(list(map(int, l.split()))[2:]) for l in open(sys.argv[1]) if l.startswith("3 0 ")]
seen = set(); reps = []
for K in killers:
    if K in seen: continue
    reps.append(K); seen |= {rref([perm(g, v) for v in K]) for g in D}
def forced(K, shift):
    """forced quadrics of T_C5 on K: K in RREF, f_j = z_{p_j} + tail_j; substitute z_{p_j} = f_j + tail_j,
    where f_j keeps the name of the variable p_j. Returns the three C_j (sets of monomials, shifted)."""
    pivs = [(b & -b).bit_length() - 1 for b in K]
    sub = [{1 << i} for i in range(N)]
    for p, b in zip(pivs, K): sub[p] = {1 << i for i in range(N) if b >> i & 1}
    Tn = set()
    for m in T:
        t = {0}
        for i in range(N):
            if m >> i & 1: t = mul(t, sub[i])
        Tn ^= t
    km = sum(1 << p for p in pivs)
    assert all(m & km for m in Tn), "not a killer"
    return [{(m ^ (1 << p)) << shift for m in Tn if m & km == 1 << p} for p in pivs], [i + shift for i in range(N) if i not in pivs]
cover = lambda K: all(bin(v).count("1") == 1 and v >= 32 for v in K)
alt4 = []
for bits in range(1, 64):
    M = [[0] * 4 for _ in range(4)]
    for t, (i, j) in enumerate(itertools.combinations(range(4), 2)):
        if bits >> t & 1: M[i][j] = M[j][i] = 1
    pf = (M[0][1] & M[2][3]) ^ (M[0][2] & M[1][3]) ^ (M[0][3] & M[1][2])
    alt4.append((bits, pf))
subspaces = set()
for a in range(1, 64):
    for b in range(a + 1, 64): subspaces.add(tuple(sorted((a, b, a ^ b))))
assert len(subspaces) == 651
total_sol = 0
for i1, i2 in itertools.combinations_with_replacement(range(5), 2):
    C1, fr1 = forced(reps[i1], 0); C2, fr2 = forced(reps[i2], 10); C = C1 + C2; free = fr1 + fr2
    monos = {}
    enc = lambda s: sum(1 << monos.setdefault(q, len(monos)) for q in s)
    quads = [1 << a | 1 << b for a, b in itertools.combinations(free, 2)]
    prod = {(j, k): enc(mul(C[j], C[k])) for j, k in itertools.combinations(range(6), 2)}
    # (i)
    basis = {}; rk = 0
    for v in prod.values():
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; rk += 1; break
    Cq = [[enc(mul(C[j], {q})) for q in quads] for j in range(6)]
    def P(wa, wb):
        v = 0
        for j in range(6):
            for k in range(6):
                if j != k and wa >> j & 1 and wb >> k & 1: v ^= prod[(min(j, k), max(j, k))]
        return v
    sols = []
    for U in subspaces:
        basis = {}
        for uvec in U[:2]:
            for qi in range(len(quads)):
                v = 0
                for j in range(6):
                    if uvec >> j & 1: v ^= Cq[j][qi]
                while v:
                    h = v.bit_length() - 1
                    if h in basis: v ^= basis[h]
                    else: basis[h] = v; break
        def red(v):
            while v:
                h = v.bit_length() - 1
                if h in basis: v ^= basis[h]
                else: return v
            return 0
        # complement of U: greedy among unit vectors
        comp = []; span = set(U) | {0}
        for j in range(6):
            if 1 << j not in span:
                comp.append(1 << j); span |= {s ^ (1 << j) for s in span}
        assert len(comp) == 4
        pr = [red(P(comp[a], comp[b])) for a, b in itertools.combinations(range(4), 2)]
        for bits, pf in alt4:
            if not pf: continue                      # rank 4 only
            v = 0
            for t in range(6):
                if bits >> t & 1: v ^= pr[t]
            if red(v) == 0: sols.append((U, comp, bits))
    total_sol += len(sols)
    print("reps (%d,%d) covers (%s,%s): rank of the 15 products = %d; rank-4 first-order solutions (U, B): %d %s" % (
        i1, i2, cover(reps[i1]), cover(reps[i2]), rk, len(sols),
        "".join("  U=%s comp=%s B=%s" % (s[0], s[1], bin(s[2])) for s in sols[:3])), flush=True)
print("total number of (pair, U, B) solutions:", total_sol)
