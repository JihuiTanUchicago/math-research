"""Auditor test of R220 (lem:Qsr of papers/partition_rank_hardness.tex), used by R223
(proofs/SUBRANK_GAIN_CLAUDE.md): if <r> = B + C with sr(C) <= s then <r-s> <= B.
The script EXECUTES the proof over F2 (information sets J_i, maps P_i, projection to K,
leftover rank-one terms on J_1 & J_2 & J_3, induction) on random and on adversarial
(shared leg vectors) inputs and checks every intermediate assertion of the proof.
Tensors: sets of index triples.  Usage: python3 audit_r220_r223.py [trials]
"""
import sys, random
sys.dont_write_bytecode = True

def bits(v):
    i = 0
    while v:
        if v & 1: yield i
        v >>= 1; i += 1

def apply(maps, T):
    out = set()
    for (i, j, k) in T:
        for a in bits(maps[0][i]):
            for b in bits(maps[1][j]):
                for c in bits(maps[2][k]):
                    out ^= {(a, b, c)}
    return out

def term(leg, v, M):
    """slice-rank-one tensor: vector v on the given leg, matrix M (set of pairs) on the other two."""
    out = set()
    for a in bits(v):
        for (p, q) in M:
            t = [p, q]; t.insert(leg, a)
            out ^= {tuple(t)}
    return out

def echelon(vectors):
    """reduced basis {pivot: vector}, pivot = lowest set bit, pivots are an information set."""
    basis = {}
    for v in vectors:
        for p, b in basis.items():
            if v >> p & 1: v ^= b
        if v:
            p = (v & -v).bit_length() - 1
            for q in list(basis):
                if basis[q] >> p & 1: basis[q] ^= v
            basis[p] = v
    return basis

def step(r, B, terms, depth, stats):
    """terms: list of (leg, v, M) with sum = C and <r> = B + C.  Returns (size, composed check)."""
    s = len(terms)
    C = set()
    for t in terms: C ^= term(*t)
    diag = {(k, k, k) for k in range(r)}
    assert B ^ C == diag
    if s == 0:
        return r
    J, P = [], []
    for leg in range(3):
        basis = echelon([v for (l, v, M) in terms if l == leg])
        Ji = set(basis)
        offJ = sum(1 << k for k in range(r) if k not in Ji)
        # P_i(e_k) = e_k (k not in J_i),  P_i(e_j) = -G_i(e_j) = (b_j restricted off J_i)
        Pi = [(basis[k] & offJ) if k in Ji else (1 << k) for k in range(r)]
        for v in basis.values():      # P_i kills L_i
            img = 0
            for k in bits(v): img ^= Pi[k]
            assert img == 0
        J.append(Ji); P.append(Pi)
    assert sum(len(j) for j in J) <= s
    K = [k for k in range(r) if not any(k in j for j in J)]
    maskK = sum(1 << k for k in K)
    phi = [[x & maskK for x in Pi] for Pi in P]
    assert not apply(phi, C)                         # image of C is zero
    J123 = J[0] & J[1] & J[2]
    m = len(J123)
    for k in range(r):                                # fate of e_k^{(x)3}
        img = apply(phi, {(k, k, k)})
        inJ = sum(k in j for j in J)
        if inJ == 0: assert img == {(k, k, k)}
        elif inJ < 3: assert not img
    Bp = apply(phi, B)
    newterms = [(0, phi[0][k], {(p, q) for p in bits(phi[1][k]) for q in bits(phi[2][k])}) for k in sorted(J123)]
    Cp = set()
    for t in newterms: Cp ^= term(*t)
    assert Bp ^ Cp == {(k, k, k) for k in K}          # <K> = B' + (-C')
    assert m <= min(len(j) for j in J) and (m == 0 or 3 * m <= s)
    pair = len(J[0] & J[1]) + len(J[0] & J[2]) + len(J[1] & J[2])
    assert len(K) - m == r - sum(len(j) for j in J) + pair - 2 * m >= r - s
    stats[depth] = stats.get(depth, 0) + 1
    if m == 0:
        return len(K)
    # relabel K to 0..|K|-1 and recurse with s' = m
    lab = {k: i for i, k in enumerate(K)}
    rel = lambda T: {tuple(lab[a] for a in t) for t in T}
    relv = lambda v: sum(1 << lab[a] for a in bits(v))
    nt = [(l, relv(v), {(lab[p], lab[q]) for (p, q) in M}) for (l, v, M) in newterms]
    size = step(len(K), rel(Bp), nt, depth + 1, stats)
    assert size >= len(K) - m
    return size

def main(trials):
    rng = random.Random(220)
    stats = {}
    worst = None
    for trial in range(trials):
        r = rng.randint(2, 7)
        s = rng.randint(1, min(r, 5))
        pooled = trial % 2
        pool = [rng.randrange(1, 1 << r) for _ in range(2)] + [1 << rng.randrange(r)]
        terms = []
        for _ in range(s):
            leg = rng.randrange(3)
            v = rng.choice(pool) if pooled else rng.randrange(1, 1 << r)
            if pooled and rng.random() < 0.7:
                # rank-one matrix built from pool vectors: makes J_1, J_2, J_3 overlap
                a, b = rng.choice(pool), rng.choice(pool)
                M = {(p, q) for p in bits(a) for q in bits(b)}
            else:
                M = {(p, q) for p in range(r) for q in range(r) if rng.random() < 0.4}
            terms.append((leg, v, M))
        C = set()
        for t in terms: C ^= term(*t)
        B = {(k, k, k) for k in range(r)} ^ C
        size = step(r, B, terms, 0, stats)
        assert size >= r - s, (r, s, size)
        if worst is None or size - (r - s) < worst: worst = size - (r - s)
    print(f"R220 proof executed on {trials} instances over F2 (r <= 7, s <= 5): every assertion of the proof holds;")
    print(f"  recursion depth histogram {dict(sorted(stats.items()))}; min of (size found) - (r - s) = {worst}")

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4000)
