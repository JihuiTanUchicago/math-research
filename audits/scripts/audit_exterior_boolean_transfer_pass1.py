#!/usr/bin/env python3
"""Audit run 240, pass 1: proofs/HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER_CHATGPT.md (round 60).

Standard library only. Elements of the exterior algebra over F2 (= squarefree commutative algebra) and of the
Boolean ring are Python sets of bitmask monomials; addition is symmetric difference.
T1 Theorem A: random exterior circuits (n = 6); the quartic part of the output lies in the span of
   q_g * (quadratic monomials), q_g = product of the linear parts at the multiplication gates.
T2 Theorem B: (a) random Boolean circuits of AND-depth 2: quartic ANF part = sum of exterior products of the
   quadratic parts at the second layer, which lie in the span W of the first-layer quadratics;
   (b) synthesis from a random lift; (c) the 3n/4 circuit for S4 at n = 8, 12.
T3 Theorem C: f = [Ax = 0] for m = 2, 3, 4 (full ANF), m = 5 (four-column independence, rank).
T4 sigma(S4) = n/4: parity of (4j)!/(24^j j!), gamma_2(S2) = S4, gamma_2(AB) = 0, the sum rule,
   the symplectic splitting of S2 and the n/4 products.
T5 Theorem D: random circuits with M ANDs and ANF degree <= 4: Q in Lambda^4 U, dim U <= 2M.
T6 Section 6: top ANF coefficient = parity of the number of satisfying assignments = coefficient of t^n of
   p(t, ..., t).
"""
import itertools, math, random

random.seed(2401)
pc = lambda m: bin(m).count("1")


def emul(a, b):
    out = set()
    for x in a:
        for y in b:
            if x & y == 0:
                out ^= {x | y}
    return out


def bmul(a, b):
    out = set()
    for x in a:
        for y in b:
            out ^= {x | y}
    return out


def part(a, d):
    return {m for m in a if pc(m) == d}


def enc(a):
    v = 0
    for m in a:
        v |= 1 << m
    return v


def reduce_basis(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return basis


def in_span(vs, t):
    basis = reduce_basis(vs)
    for b in sorted(basis, reverse=True):
        t = min(t, t ^ b)
    return t == 0


def rnd_lin(n, const=False):
    s = {1 << i for i in range(n) if random.random() < 0.5}
    if const and random.random() < 0.5:
        s ^= {0}
    return s


def monos(n, d):
    return [sum(1 << i for i in c) for c in itertools.combinations(range(n), d)]


# ---------------------------------------------------------------- T1
n = 6
M2 = monos(n, 2)
cnt = 0
nonzero = 0
for trial in range(400):
    wires = [{0}] + [{1 << i} for i in range(n)]
    qs = []
    for step in range(random.randint(6, 12)):
        u, v = random.choice(wires[-6:]), random.choice(wires[-6:])
        if random.random() < 0.6 and len(qs) < 5:
            qs.append(emul(part(u, 1), part(v, 1)))
            wires.append(emul(u, v))
        else:
            wires.append(u ^ v ^ rnd_lin(n))
    out = wires[-1]
    gens = [enc(emul(q, {m})) for q in qs for m in M2]
    for w in wires:
        assert in_span(gens, enc(part(w, 4)))
        assert in_span([enc(q) for q in qs], enc(part(w, 2)))
        for d in (3, 5, 6):
            g = [enc(emul(q, {m})) for q in qs for m in monos(n, d - 2)]
            assert in_span(g, enc(part(w, d)))
    cnt += 1
    nonzero += bool(part(out, 4))
print("T1 Theorem A: %d random exterior circuits, every wire, degrees 2..6 in the ideal (output quartic nonzero in %d)" % (cnt, nonzero))

# ---------------------------------------------------------------- T2
def aff_comb(pool):
    s = set()
    for w in pool:
        if random.random() < 0.5:
            s ^= w
    return s


cnt = 0
nz = 0
for trial in range(400):
    a, b = random.randint(1, 5), random.randint(1, 3)
    base = [{0}] + [{1 << i} for i in range(n)]
    first, qs = [], []
    for i in range(a):
        l1, l2 = aff_comb(base), aff_comb(base)
        first.append(bmul(l1, l2))
        qs.append(emul(part(l1, 1), part(l2, 1)))
        assert part(first[-1], 2) == qs[-1]
    second, tops = [], []
    for g in range(b):
        u, v = aff_comb(base + first), aff_comb(base + first)
        for w in (u, v):
            assert max([pc(m) for m in w] + [0]) <= 2
            assert in_span([enc(q) for q in qs], enc(part(w, 2)))
        second.append(bmul(u, v))
        tops.append(emul(part(u, 2), part(v, 2)))
        assert part(second[-1], 4) == tops[-1]
    sel = [random.random() < 0.6 for _ in second]
    out = aff_comb(base + first)
    Q = set()
    for s, w, t in zip(sel, second, tops):
        if s:
            out ^= w
            Q ^= t
    assert part(out, 4) == Q
    cnt += 1
    nz += bool(Q)
print("T2a Theorem B lower-bound mechanism: %d circuits of AND-depth 2 (quartic part nonzero in %d)" % (cnt, nz))

for trial in range(100):
    r = random.randint(1, 3)
    first = {m: bmul({m & -m}, {m & (m - 1)}) for m in M2}
    out, Q = set(), set()
    for j in range(r):
        A = {m for m in M2 if random.random() < 0.4}
        B = {m for m in M2 if random.random() < 0.4}
        u, v = set(), set()
        for m in A:
            u ^= first[m]
        for m in B:
            v ^= first[m]
        out ^= bmul(u, v)
        Q ^= emul(A, B)
    assert part(out, 4) == Q
print("T2b synthesis from a lift: 100 lifts, quartic part of the circuit = mu(T)")


def symplectic(omega, n):
    """omega: set of pair masks; returns list of (a, b), linear forms as sets of single-bit masks, sum a^b = omega"""
    omega = set(omega)
    pairs = []
    while omega:
        m = min(omega)
        i, j = m & -m, m & (m - 1)
        L = {x ^ i for x in omega if x & i and not x & j}     # x_i * L
        Lp = {x ^ j for x in omega if x & j and not x & i}    # x_j * L'
        rest = {x for x in omega if not x & (i | j)}
        pairs.append(({i} ^ Lp, {j} ^ L))
        omega = rest ^ emul(Lp, L)
    return pairs


def s4_products(n):
    S2 = set(monos(n, 2))
    pairs = symplectic(S2, n)
    assert len(pairs) == n // 2
    P = [emul(a, b) for a, b in pairs]
    tot = set()
    for p in P:
        tot ^= p
    assert tot == S2
    prods = []
    while len(P) > 2:
        R = set()
        for p in P[2:]:
            R ^= p
        prods.append((P[0] ^ R, P[1] ^ R))
        P = P[2:]
    prods.append((P[0], P[1]))
    return pairs, prods


for nn in (8, 12):
    pairs, prods = s4_products(nn)
    first = [bmul(a, b) for a, b in pairs]            # Boolean ANDs of linear forms
    quad = [emul(a, b) for a, b in pairs]
    for f1, q in zip(first, quad):
        assert part(f1, 2) == q
    out = set()
    for A, B in prods:
        # A, B are sums of the p_i: recover which ones by solving in the span of quad
        def lift(X):
            # express X as a sum of the p_i (they are independent): greedy search by brute force over subsets
            for mask in range(1 << len(quad)):
                s = set()
                for i in range(len(quad)):
                    if mask >> i & 1:
                        s ^= quad[i]
                if s == X:
                    u = set()
                    for i in range(len(quad)):
                        if mask >> i & 1:
                            u ^= first[i]
                    return u
            raise AssertionError
        out ^= bmul(lift(A), lift(B))
    assert part(out, 4) == set(monos(nn, 4))
    print("T2c S4 at n = %d: %d first-layer + %d second-layer ANDs = %d = 3n/4, quartic part = S4" % (nn, len(first), len(prods), len(first) + len(prods)))

# ---------------------------------------------------------------- T3
MOD = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}


def fmul(a, b, m):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> m & 1:
            a ^= MOD[m]
    return r


def rank(vs):
    return len(reduce_basis(vs))


for m in (2, 3, 4, 5):
    nn = 1 << m
    cols = []
    for t in range(nn):
        t2 = fmul(t, t, m)
        t3 = fmul(t2, t, m)
        cols.append(1 | t << m | t2 << 2 * m | t3 << 3 * m)
    rk = rank(cols)
    rk_no_sq = rank([c & ~(((1 << m) - 1) << 2 * m) for c in cols])
    four = 0
    for S in itertools.combinations(range(nn), 4):
        z = 0
        for R in range(16):
            x = 0
            for i in range(4):
                if R >> i & 1:
                    x ^= cols[S[i]]
            z += x == 0
        assert z == 1
        four += 1
    five_ok = all(rank([cols[i] for i in S]) == 5 for S in itertools.combinations(range(nn), 5)) if 5 <= nn <= 16 else None
    line = "T3 m = %d, n = %d: rank(A) = %d (without the t^2 block: %d; 2m+1 = %d), %d four-sets each with exactly one zero subset sum" % (m, nn, rk, rk_no_sq, 2 * m + 1, four)
    if five_ok is not None:
        line += ", every 5 columns independent: %s" % five_ok
    if m <= 4:
        tt = [0] * (1 << nn)
        for x in range(1 << nn):
            s = 0
            y = x
            while y:
                lb = y & -y
                s ^= cols[lb.bit_length() - 1]
                y ^= lb
            tt[x] = int(s == 0)
        for i in range(nn):          # Moebius transform
            bit = 1 << i
            for x in range(1 << nn):
                if x & bit:
                    tt[x] ^= tt[x ^ bit]
        deg = max(pc(x) for x in range(1 << nn) if tt[x])
        assert all(tt[x] == 1 for x in range(1 << nn) if pc(x) == 4)
        assert deg == rk
        bad = 0
        for x in range(1 << nn):
            if pc(x) <= 7:
                ind = rank([cols[i] for i in range(nn) if x >> i & 1]) == pc(x)
                bad += (tt[x] == 1) != ind
        assert bad == 0
        line += "; ANF: quartic part = S4, degree = %d = rank(A), coefficient = [columns independent] on all supports of size <= 7" % deg
    print(line)

# ---------------------------------------------------------------- T4
for j in range(1, 80):
    c = math.factorial(4 * j) // (24 ** j * math.factorial(j))
    assert c * 24 ** j * math.factorial(j) == math.factorial(4 * j) and c % 2 == 1
print("T4 (4j)!/(24^j j!) is an odd integer for j = 1..79")


def gamma2(H):
    H = sorted(H)
    out = set()
    for i in range(len(H)):
        for k in range(i + 1, len(H)):
            if H[i] & H[k] == 0:
                out ^= {H[i] | H[k]}
    return out


for nn in (4, 6, 8, 10):
    assert gamma2(monos(nn, 2)) == set(monos(nn, 4))
assert gamma2(monos(8, 4)) == {255}
for trial in range(200):
    A = {m for m in monos(8, 2) if random.random() < 0.5}
    B = {m for m in monos(8, 2) if random.random() < 0.5}
    assert gamma2(emul(A, B)) == set()
    H = {m for m in monos(8, 4) if random.random() < 0.3}
    K = {m for m in monos(8, 4) if random.random() < 0.3}
    assert gamma2(H ^ K) == gamma2(H) ^ gamma2(K) ^ emul(H, K)
    assert emul(A, A) == set()
print("T4 gamma_2(S2) = S4 (n = 4..10), gamma_2(S4) = x1...x8 at n = 8, gamma_2(AB) = 0 and the sum rule on 200 random pairs")
for nn in (4, 8, 12, 16):
    if nn == 4:
        pairs = symplectic(set(monos(4, 2)), 4)
        prods = [(emul(*pairs[0]), emul(*pairs[1]))]
    else:
        pairs, prods = s4_products(nn)
    tot = set()
    for A, B in prods:
        tot ^= emul(A, B)
    assert tot == set(monos(nn, 4)) and len(prods) == nn // 4
    print("T4 n = %d: S2 = sum of %d disjoint-pair wedges, S4 = sum of %d products" % (nn, len(pairs), len(prods)))

# ---------------------------------------------------------------- T5
n = 7
tested = {2: 0, 3: 0, 4: 0}
high = 0
high_out = 0
maxdim = 0
for trial in range(6000):
    Mg = random.choice((2, 3, 4))
    ands, forms = [], []
    for g in range(Mg):
        ins = []
        for side in range(2):
            lin = {1 << i for i in range(n) if random.random() < 0.3}
            forms.append(enc(lin) if False else sum(lin))
            w = set(lin)
            if random.random() < 0.5:
                w ^= {0}
            for h in ands:
                if random.random() < 0.4:
                    w ^= h
            ins.append(w)
        ands.append(bmul(ins[0], ins[1]))
    out = rnd_lin(n, True)
    for h in ands:
        if random.random() < 0.7:
            out ^= h
    deg = max([pc(m) for m in out] + [0])
    U = reduce_basis(forms)          # linear forms as bitmasks of variables
    wed = []
    for c in itertools.combinations(U, 4):
        w = {0}
        for l in c:
            w = emul(w, {1 << i for i in range(n) if l >> i & 1})
        wed.append(enc(w))
    inside = in_span(wed, enc(part(out, 4)))
    if deg <= 4:
        assert inside and len(U) <= min(n, 2 * Mg)
        if part(out, 4):
            tested[Mg] += 1
            maxdim = max(maxdim, len(U))
    else:
        high += 1
        high_out += not inside
print("T5 Theorem D: circuits with degree <= 4 and nonzero quartic part: %s (M: count), Q in Lambda^4 U in all; degree > 4: %d circuits, quartic part outside Lambda^4 U in %d" % (tested, high, high_out))
for d in range(4, 9):
    assert math.comb(d, 2) // 2 <= d * (d - 1) / 4

# ---------------------------------------------------------------- T6
for trial in range(200):
    nn = 5
    tt = [random.randint(0, 1) for _ in range(1 << nn)]
    par = sum(tt) % 2
    for i in range(nn):
        for x in range(1 << nn):
            if x >> i & 1:
                tt[x] ^= tt[x ^ (1 << i)]
    coeff = [0] * (nn + 1)
    for x in range(1 << nn):
        coeff[pc(x)] ^= tt[x]
    assert coeff[nn] == tt[-1] == par
print("T6 top ANF coefficient = parity of #f^-1(1) = coefficient of t^n in p(t,...,t): 200 random functions")
print("ALL TESTS PASSED")
