"""Auditor pass 2 (run 306) for R220 = lem:Qsr of papers/partition_rank_hardness.tex, used by R223
(proofs/SUBRANK_GAIN_CLAUDE.md).  Written from the statement of the proof, not from the pass 1 script.

Part A.  The proof of R220 is executed over F_p (default p = 3, 5; signs matter: P_i(e_j) = -G_i(e_j)):
  <r> = B + C, C a sum of s slice-rank-one terms.  The composed maps phi_i (product over the recursion
  levels of pi_K P_i) are accumulated and the END statement is checked directly:
  (phi_1 x phi_2 x phi_3) B = unit tensor on a set of size >= r - s.  Intermediate claims are also asserted.
Part B.  sr_F2(<5> - S) = 5 for the tensor S of Proposition R138 (claimed in round 951 of the proof file;
  not reproduced in pass 1): exhaustive over all triples of subspaces (W1, W2, W3) of F_2^5 with
  codimensions summing to 4; sr(T) <= 4 iff T vanishes on some W1 x W2 x W3.  Controls: S (sr 2),
  <5> minus one diagonal term (sr 4).
Usage: python3 audit_r220_pass2_fp.py [trials]
"""
import sys, random, itertools
sys.dont_write_bytecode = True

# ---------- Part A ----------
def tadd(T, key, c, p):
    v = (T.get(key, 0) + c) % p
    if v: T[key] = v
    else: T.pop(key, None)

def apply(maps, T, p):
    """maps[i]: list of column images (dict coord->coef) of basis vectors on leg i."""
    out = {}
    for (i, j, k), c in T.items():
        for a, ca in maps[0][i].items():
            for b, cb in maps[1][j].items():
                for d, cd in maps[2][k].items():
                    tadd(out, (a, b, d), c * ca * cb * cd, p)
    return out

def term(leg, v, M, p):
    out = {}
    for a, ca in v.items():
        for (x, y), c in M.items():
            t = [x, y]; t.insert(leg, a)
            tadd(out, tuple(t), ca * c, p)
    return out

def rref(vectors, r, p):
    """reduced row echelon basis: dict pivot -> vector (list of length r); pivots form an information set."""
    basis = {}
    for v in vectors:
        v = list(v)
        for q, b in basis.items():
            if v[q]:
                c = v[q]
                v = [(x - c * y) % p for x, y in zip(v, b)]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = pow(v[piv], p - 2, p)
        v = [x * inv % p for x in v]
        for q in list(basis):
            c = basis[q][piv]
            if c: basis[q] = [(x - c * y) % p for x, y in zip(basis[q], v)]
        basis[piv] = v
    return basis

def compose(new, old, p):
    """columns of new o old."""
    res = []
    for col in old:
        img = {}
        for a, ca in col.items():
            for b, cb in new[a].items():
                tadd(img, b, ca * cb, p)
        res.append(img)
    return res

def run(r, terms, p, stats):
    diag = {(k, k, k): 1 for k in range(r)}
    C = {}
    for t in terms:
        for key, c in term(*t, p).items(): tadd(C, key, c, p)
    B = dict(diag)
    for key, c in C.items(): tadd(B, key, -c, p)
    total = [[{k: 1} for k in range(r)] for _ in range(3)]
    cur_r, cur_terms, cur_B, depth = r, terms, B, 0
    s = len(terms)
    while True:
        sc = len(cur_terms)
        if sc == 0:
            break
        J, phi = [], []
        for leg in range(3):
            vecs = [[v.get(k, 0) for k in range(cur_r)] for (l, v, M) in cur_terms if l == leg]
            basis = rref(vecs, cur_r, p)
            Ji = set(basis)
            # x in L_i: x = sum_{j in J} x_j b_j, so off J: x_k = sum_j x_j b_j[k] =: G(x|J)_k
            # P(e_j) = -G(e_j) for j in J,  P(e_k) = e_k otherwise
            Pi = []
            for k in range(cur_r):
                if k in Ji: Pi.append({t: (-basis[k][t]) % p for t in range(cur_r) if t not in Ji and basis[k][t]})
                else: Pi.append({k: 1})
            for b in basis.values():           # P kills L_i
                img = {}
                for k in range(cur_r):
                    if b[k]:
                        for t, c in Pi[k].items(): tadd(img, t, b[k] * c, p)
                assert not img
            J.append(Ji); phi.append(Pi)
        assert sum(map(len, J)) <= sc
        K = [k for k in range(cur_r) if not any(k in j for j in J)]
        lab = {k: i for i, k in enumerate(K)}
        phi = [[{lab[t]: c for t, c in col.items() if t in lab} for col in Pi] for Pi in phi]
        J123 = J[0] & J[1] & J[2]
        m = len(J123)
        Bp = apply(phi, cur_B, p)
        newterms = []
        Cp = {}
        for k in sorted(J123):
            M = {}
            for b, cb in phi[1][k].items():
                for d, cd in phi[2][k].items(): tadd(M, (b, d), cb * cd, p)
            v = dict(phi[0][k])
            if v and M:
                # <K> = B' + C'' with C'' = -(image of e_k^3): put the sign on the vector
                nv = {a: (-c) % p for a, c in v.items()}
                newterms.append((0, nv, M))
                for key, c in term(0, nv, M, p).items(): tadd(Cp, key, c, p)
        chk = dict(Bp)
        for key, c in Cp.items(): tadd(chk, key, c, p)
        assert chk == {(i, i, i): 1 for i in range(len(K))}
        assert len(K) - m >= cur_r - sc and (m == 0 or 3 * m <= sc)
        total = [compose(phi[i], total[i], p) for i in range(3)]
        stats[depth] = stats.get(depth, 0) + 1
        cur_r, cur_terms, cur_B, depth = len(K), newterms, Bp, depth + 1
    # END statement, checked from the original B with the composed maps only
    assert apply(total, B, p) == {(i, i, i): 1 for i in range(cur_r)}
    assert cur_r >= r - s
    return cur_r - (r - s)

def partA(p, trials, rng):
    stats, worst = {}, None
    for trial in range(trials):
        r = rng.randint(2, 6); s = rng.randint(1, min(r, 5))
        pooled = trial % 2
        def rv():
            while True:
                v = {k: rng.randrange(1, p) for k in range(r) if rng.random() < 0.5}
                if v: return v
        pool = [rv(), rv(), {rng.randrange(r): 1}]
        terms = []
        for _ in range(s):
            leg = rng.randrange(3)
            v = dict(rng.choice(pool)) if pooled else rv()
            if pooled and rng.random() < 0.7:
                a, b = rng.choice(pool), rng.choice(pool)
                M = {(x, y): ca * cb % p for x, ca in a.items() for y, cb in b.items()}
            else:
                M = {(x, y): rng.randrange(1, p) for x in range(r) for y in range(r) if rng.random() < 0.35}
            if M: terms.append((leg, v, M))
        slack = run(r, terms, p, stats)
        worst = slack if worst is None else min(worst, slack)
    print(f"A: p = {p}: proof of R220 executed on {trials} instances (r <= 6, s <= 5); composed maps send B to a unit"
          f" tensor of size >= r - s in every case; depth histogram {dict(sorted(stats.items()))}; min slack {worst}")

# ---------- Part B ----------
def subspaces(n, d):
    """all d-dimensional subspaces of F_2^n as frozensets of their nonzero vectors... returned as basis tuples (rref)."""
    seen = set(); out = []
    def span(bs):
        S = {0}
        for b in bs: S |= {x ^ b for x in S}
        return frozenset(S)
    for bs in itertools.combinations(range(1, 1 << n), d):
        S = span(bs)
        if len(S) != 1 << d or S in seen: continue
        seen.add(S); out.append(bs)
    return out

def vanishes(T, W1, W2, W3):
    for a in W1:
        # contract leg 1
        M = {}
        for (i, j, k) in T:
            if a >> i & 1: M[(j, k)] = M.get((j, k), 0) ^ 1
        M = [key for key, c in M.items() if c]
        for b in W2:
            row = 0
            for (j, k) in M:
                if b >> j & 1: row ^= 1 << k
            for c in W3:
                if bin(row & c).count("1") & 1: return False
    return True

def sr_le(T, n, s, subs):
    for l1 in range(s + 1):
        for l2 in range(s + 1 - l1):
            l3 = s - l1 - l2
            if max(l1, l2, l3) > n: continue
            for W1 in subs[n - l1]:
                for W2 in subs[n - l2]:
                    for W3 in subs[n - l3]:
                        if vanishes(T, W1, W2, W3): return (l1, l2, l3)
    return None

def partB():
    n = 5
    def vec(t): return sum(1 << i for i, x in enumerate(t) if x)
    u, v = vec((1,0,0,0,0)), vec((1,0,1,1,1))
    u2, v2 = vec((0,0,1,0,1)), vec((0,1,1,0,1))
    w, w2 = vec((0,0,1,1,1)), vec((0,1,0,1,0))
    def r1(a, b, c):
        return {(i, j, k) for i in range(n) for j in range(n) for k in range(n) if a >> i & 1 and b >> j & 1 and c >> k & 1}
    S = r1(u, u2, w) ^ r1(u, v2, w2) ^ r1(v, u2, w2)
    diag = {(k, k, k) for k in range(n)}
    A = diag ^ S
    subs = {d: subspaces(n, d) for d in range(0, n + 1)}
    subs[0] = [()]
    print("B: subspace counts of F_2^5 by dimension:", [len(subs[d]) for d in range(n + 1)])
    def sr(T):
        for s in range(n + 1):
            if sr_le(T, n, s, subs) is not None: return s
    print("B: control sr(S) =", sr(S), " control sr(<5> - e0^3) =", sr(diag ^ {(0, 0, 0)}))
    for s in range(5):
        print(f"B: sr(<5> - S) <= {s}:", sr_le(A, n, s, subs))
    print("B: hence sr_F2(<5> - S) = 5 (it is at most 5 trivially)")

if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(306)
    for p in (3, 5, 2):
        partA(p, trials, rng)
    partB()
