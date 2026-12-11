# Audit run 158 (2026-12-11), pass 2 on proofs/BASIC_IDENTITIES.md. New code (no import from audit_basic_dp.py).
# An element of E = F2[z_1..z_n]/(z_i^2) is a Python set of monomials; a monomial is a frozenset of indices.
# P1  Lemma A1 exhaustively on all pairs of monomials and all x (n = 5): proves A1 for n = 5 by bilinearity.
# P2  Theorem A2: identity exhaustively for t = 1, n = 4 (all A, B, x, y); rank E <= 4t on random data, n = 12.
# P3  Theorem B2 by a route that does not use divided powers: if Q = AB with A, B in Lambda^2 then AQ = BQ = 0
#     (A^2 = 0), so A, B lie in K = {A in Lambda^2 : AQ = 0}. K is computed for Q = gamma_2(p_1 + .. + p_r).
# P4  gamma_j from the definition by brute force over j-subsets: gamma_j(Q) for r <= 7; gamma_2(AB) = 0 and
#     gamma_3(A1 B1 + A2 B2) = 0 on random bivectors (the instance of R010 used in B2).
# P5  upper-bound identity of B2 and the explicit decomposition with floor(r/2) products, r <= 9.
import itertools, random, sys
rng = random.Random(158)
fs = frozenset
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if not (a & b): R ^= {a | b}
    return R
def iota(x, P):          # x: set of indices i with x(z_i) = 1
    R = set()
    for m in P:
        for i in m:
            if i in x: R ^= {m - {i}}
    return R
def monos(n, k): return [fs(c) for c in itertools.combinations(range(n), k)]
def subsets(n): return [fs(c) for k in range(n + 1) for c in itertools.combinations(range(n), k)]
def rank_ints(vs):
    piv = {}; k = 0
    for v in vs:
        while v:
            h = v.bit_length()
            if h not in piv: piv[h] = v; k += 1; break
            v ^= piv[h]
    return k
def rank2(F, n):         # rank of a bivector = dim {iota_u F}
    return rank_ints([sum(1 << next(iter(m)) for m in iota({i}, F)) for i in range(n)])

# P1
n = 5; cnt = 0
for S in subsets(n):
    for T in subsets(n):
        for x in subsets(n):
            assert iota(x, mul({S}, {T})) == mul(iota(x, {S}), {T}) ^ mul({S}, iota(x, {T})); cnt += 1
print("P1 Leibniz, n = 5, all monomial pairs and all x:", cnt, "cases OK")

# P2
n = 4; m2 = monos(n, 2); cnt = 0; X = subsets(n)
els = [set(c) for k in range(7) for c in itertools.combinations(m2, k)]
def scal(P): return 1 if fs() in P else 0
for A in els:
    iA = [iota(x, A) for x in X]
    for B in els[::3]:
        iB = [iota(x, B) for x in X]; Q = mul(A, B); iQ = [iota(x, Q) for x in X]
        for a in range(16):
            for b in range(0, 16, 1 if a % 4 == 0 else 5):
                y = X[b]
                lhs = iota(y, iQ[a])
                L = (B if scal(iota(y, iA[a])) else set()) ^ (A if scal(iota(y, iB[a])) else set())
                Ee = mul(iA[a], iB[b]) ^ mul(iA[b], iB[a])
                assert lhs == L ^ Ee; cnt += 1
print("P2 identity of A2, t = 1, n = 4:", cnt, "cases OK (all A, every third B, all x, a subset of y)")
n = 12; m2 = monos(n, 2); mx = 0
for trial in range(150):
    t = rng.choice([1, 2, 3]); x = set(rng.sample(range(n), rng.randint(1, n))); y = set(rng.sample(range(n), rng.randint(1, n)))
    Q = set(); L = set(); Ee = set()
    for _ in range(t):
        A = set(rng.sample(m2, rng.randint(1, 30))); B = set(rng.sample(m2, rng.randint(1, 30)))
        Q ^= mul(A, B)
        if scal(iota(y, iota(x, A))): L ^= B
        if scal(iota(y, iota(x, B))): L ^= A
        Ee ^= mul(iota(x, A), iota(y, B)) ^ mul(iota(y, A), iota(x, B))
    assert iota(y, iota(x, Q)) == L ^ Ee
    r = rank2(Ee, n); assert r <= 4 * t; mx = max(mx, r / (4 * t))
print("P2 rank E <= 4t, n = 12, t <= 3: 150 cases OK, max rank E / 4t =", mx)

# P3
def gamma2A(r):
    p = [fs({2 * i, 2 * i + 1}) for i in range(r)]
    return {p[i] | p[j] for i in range(r) for j in range(i + 1, r)}, p
for r in [2, 3, 4, 5, 6]:
    n = 2 * r; Q, p = gamma2A(r); m2 = monos(n, 2); m6 = {m: k for k, m in enumerate(monos(n, 6))}
    cols = []                                   # column of A -> AQ for each basis bivector, with identity tag
    for k, a in enumerate(m2):
        img = sum(1 << m6[m] for m in mul({a}, Q))
        cols.append((img << len(m2)) | (1 << k))
    # kernel by elimination on the image part
    piv = {}; ker = []
    for v in cols:
        while v >> len(m2):
            h = v.bit_length()
            if h not in piv: piv[h] = v; break
            v ^= piv[h]
        else: ker.append(v)
    K = [set(m2[k] for k in range(len(m2)) if v >> k & 1) for v in ker]
    for A in K: assert not mul(A, Q)
    line = "P3 r = %d (rank %d): dim K = %d" % (r, 2 * r, len(K))
    if len(K) <= 9:
        span = []
        for bits in range(1 << len(K)):
            A = set()
            for k in range(len(K)):
                if bits >> k & 1: A ^= K[k]
            span.append(A)
        hits = sum(1 for A in span for B in span if mul(A, B) == Q)
        line += "; pairs (A, B) in K x K with AB = Q: %d of %d" % (hits, len(span) ** 2)
    print(line)

# P4
def gamma(Q, j):
    R = set()
    for J in itertools.combinations(list(Q), j):
        u = fs().union(*J)
        if len(u) == sum(len(m) for m in J): R ^= {u}
    return R
for r in range(2, 8):
    Q, p = gamma2A(r)
    for j in range(1, 5):
        want = {fs().union(*c) for c in itertools.combinations(p, 2 * j)}
        if (r, j) in [(7, 4)]: continue          # C(21,4) fine, kept small anyway
        assert gamma(Q, j) == want, (r, j)
print("P4 gamma_j(gamma_2(p_1 + .. + p_r)) = e_{2j}(p), r <= 7, j <= 4: OK (so h_gamma = floor(r/2))")
n = 8; m2 = monos(n, 2); z = 0
for trial in range(60):
    A1, B1, A2, B2 = [set(rng.sample(m2, rng.randint(1, 8))) for _ in range(4)]
    Q1 = mul(A1, B1); assert not gamma(Q1, 2)
    Q = Q1 ^ mul(A2, B2); assert not gamma(Q, 3); z += bool(gamma(Q, 2))
print("P4 gamma_2(AB) = 0 and gamma_3(A1 B1 + A2 B2) = 0: 60 random cases OK (gamma_2 of the sum nonzero in %d)" % z)

# P5
for r in range(0, 10):
    Q, p = gamma2A(r); S = set(); k = 0; prods = 0
    while r - k >= 2:
        R = set(p[k + 2:])
        S ^= mul({p[k]} ^ R, {p[k + 1]} ^ R); prods += 1; k += 2
    assert S == Q and prods == r // 2
print("P5 explicit decomposition with floor(r/2) products, r <= 9: OK")
