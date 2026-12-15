#!/usr/bin/env python3
"""Audit run 241, pass 1: proofs/HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION_CHATGPT.md (round 34).

Standard library only; exact integers for the parameter inequalities.
G1 Sections 1, 2, 5: the parameter inequalities with exact big integers for beta = 1/100 (S = 2^(m/100)):
   K s + 3(K-1) < S; 2 D(s) + 1 < d0; ell >= 1; b <= 1/beta + 2; s + 1 + (sparse repair size) < S;
   2 d0 - 2 <= 0.87 beta S; d1 >= 0.92 beta S; first m (on a grid) from which each one holds.
G2 Section 5b: the sparse indicator circuit built gate by gate (m = 10, 12), evaluated on every address,
   gate count <= b*d - 1 + (prefix trees) + m.
G3 Sections 2, 3: the multiplexer tree and the two-block splice as truth-table identities; 3 gates per mux.
G4 Section 4: greedy code of distance >= M/4 against the volume bound (M = 8, 12); two codewords repeated
   over the suffixes differ on >= N/4 addresses; the splice h_T is uniform on the disagreement set
   (exhaustive over T for a tiny case); the rectangle argument on the equality submatrix.
G5 Section 5c: q(d) = (1 - (1-2p)^d)/2 exactly (enumeration of R for N = 8); the two limits; the number of
   repetitions given by Hoeffding.
"""
import itertools, math, random
from fractions import Fraction as F

random.seed(2412)
pc = lambda x: bin(x).count("1")


def clog2(n):  # ceil(log2 n) for a positive integer
    return (n - 1).bit_length()


def Dbits(a, m):
    """Integer upper bound for D(a) = ceil(log2((a+1)(m+a+2)(16(m+a+2)^2)^a)) (each log2 rounded up; the power
    cannot be formed for a = s). Exceeds D(a) by at most 2a + 2."""
    return clog2(a + 1) + clog2(m + a + 2) + a * (4 + 2 * clog2(m + a + 2))


# ---------------------------------------------------------------- G1
def params(m, binv=100):
    assert m % binv == 0
    S = 2 ** (m // binv)  # ceil(N^beta), exact
    s = S // (10 * m)
    K = 1 << ((5 * m).bit_length() - 1)
    d0 = -(-43 * S // (100 * binv))
    d1 = 93 * S // (100 * binv)
    out = {}
    out["K in (5m/2, 5m]"] = 2 * K > 5 * m >= K
    out["K s + 3(K-1) < S"] = K * s + 3 * (K - 1) < S
    Ds = Dbits(s, m)
    out["5 D(s) <= beta S"] = 5 * Ds * binv <= S
    out["2 D(s) + 1 < d0"] = 2 * Ds + 1 < d0
    ell = (d1.bit_length() - 1) - 2 * clog2(m) if d1 > 0 else 0
    ok_ell = ell >= 1
    out["ell >= 1"] = ok_ell
    if ok_ell:
        b = -(-m // ell)
        out["b <= 1/beta + 2"] = b <= binv + 2
        repair = b * d1 - 1 + b * 2 ** (ell + 1) + m  # explicit count of G2
        out["2^ell <= d1/m^2"] = 2 ** ell * m * m <= d1
        out["s + 1 + repair < S"] = s + 1 + repair < S
        out["repair < 0.95 S"] = 100 * repair < 95 * S
    else:
        for key in ("b <= 1/beta + 2", "2^ell <= d1/m^2", "s + 1 + repair < S", "repair < 0.95 S"):
            out[key] = False
    out["2 d0 - 2 <= 0.87 beta S"] = (2 * d0 - 2) * 100 * binv <= 87 * S
    out["d1 + 1 >= 0.92 beta S"] = (d1 + 1) * 100 * binv >= 92 * S
    out["p = 1/(beta S) <= 1/2"] = S >= 2 * binv
    return out


grid = [100 * j for j in (5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200, 300, 500, 1000, 1500, 2000, 2500, 3000, 4000, 6000, 10000)]
first = {}
table = {m: params(m) for m in grid}
for key in table[grid[0]]:
    good = None
    for m in reversed(grid):
        if table[m][key]:
            good = m
        else:
            break
    first[key] = good
    print("G1  %-26s holds on the grid from m = %s" % (key, good))
assert all(v is not None for v in first.values())
assert all(table[grid[-1]].values())
print("G1 ok: all inequalities hold at m = %d (beta = 1/100, S = 2^%d); the last to hold: %s"
      % (grid[-1], grid[-1] // 100, max(first, key=lambda k_: first[k_])))
# D(S) = (2 beta + o(1)) S m and D(S) + 2M < N/4 trivially: compare exponents
m = 2000
S = 2 ** 20
assert Dbits(S, m) < 3 * S * m // 100 * 2 and Dbits(S, m).bit_length() < m - 10
print("G1 ok: D(S) = %d < 2^%d << N/4 = 2^%d at m = 2000" % (Dbits(S, m), Dbits(S, m).bit_length(), m - 2))


# ---------------------------------------------------------------- G2
def sparse_circuit(m, ell, support):
    """Returns (gate count, function as a python callable) for the indicator of `support` (set of m-bit ints)."""
    gates = m  # input complements
    blocks = [list(range(i, min(i + ell, m))) for i in range(0, m, ell)]
    b = len(blocks)
    for blk in blocks:
        # prefix tree: indicators of length-j prefixes, j >= 2 cost one AND each
        for j in range(2, len(blk) + 1):
            gates += 2 ** j
    d = len(support)
    if d == 0:
        return 0, (lambda x: 0), b
    gates += d * (b - 1) + (d - 1)

    def ev(x):
        res = 0
        for a in support:
            term = 1
            for blk in blocks:
                mask = sum(1 << i for i in blk)
                term &= int((x & mask) == (a & mask))  # the block equality indicator
            res |= term
        return res

    return gates, ev, b


for m, ell, d in ((10, 3, 20), (10, 2, 7), (12, 4, 50), (12, 5, 1), (9, 3, 0)):
    supp = set(random.sample(range(1 << m), d))
    gates, ev, b = sparse_circuit(m, ell, supp)
    assert b == -(-m // ell)
    assert all(ev(x) == (x in supp) for x in range(1 << m))
    assert gates <= b * d + b * 2 ** (ell + 1) + m
    print("G2  m = %d, ell = %d, b = %d, support %d: %d gates <= b*d - 1 + b*2^(ell+1) + m = %d"
          % (m, ell, b, d, gates, b * d - 1 + b * 2 ** (ell + 1) + m))
print("G2 ok: sparse indicator circuit correct on every address, leading coefficient b on the support size")

# ---------------------------------------------------------------- G3
mux = lambda c, x, y: (c & x) | ((1 ^ c) & y)  # gates: c AND x, (NOT c) AND y, OR  = 3 B2 gates
for c, x, y in itertools.product((0, 1), repeat=3):
    assert mux(c, x, y) == (x if c else y)
m, d = 6, 2
for _ in range(200):
    f = [random.randint(0, 1) for _ in range(1 << m)]
    for x in range(1 << m):
        pre, suf = x >> (m - d), x & ((1 << (m - d)) - 1)
        vals = [f[(a << (m - d)) | suf] for a in range(1 << d)]  # the K restrictions at the suffix
        # binary tree of K - 1 multiplexers on the prefix bits
        layer, bit = vals, 0
        nmux = 0
        while len(layer) > 1:
            cbit = pre >> bit & 1
            layer = [mux(cbit, layer[2 * i + 1], layer[2 * i]) for i in range(len(layer) // 2)]
            nmux += len(layer)
            bit += 1
        assert layer[0] == f[x] and nmux == (1 << d) - 1
    T = [random.randint(0, 1) for _ in range(1 << m)]
    hA = [f[x] if T[x] else random.randint(0, 1) for x in range(1 << m)]
    hB = [random.randint(0, 1) if T[x] else f[x] for x in range(1 << m)]
    assert all(mux(T[x], hA[x], hB[x]) == f[x] for x in range(1 << m))
print("G3 ok: mux tree with K - 1 multiplexers reproduces f; two-block splice mux(a, h_A, h_B) = f")

# ---------------------------------------------------------------- G4
for M in (8, 12):
    code = []
    alive = set(range(1 << M))
    while alive:
        c = min(alive)
        code.append(c)
        alive = {x for x in alive if pc(x ^ c) >= M / 4}
    vol = sum(math.comb(M, i) for i in range(0, M + 1) if i < M / 4)
    assert len(code) * vol >= 1 << M
    assert all(pc(a ^ b) >= M / 4 for a, b in itertools.combinations(code, 2))
    print("G4  M = %d: greedy code of size %d >= 2^M / V = %.1f; (1 - H_2(1/4)) M = %.2f bits"
          % (M, len(code), (1 << M) / vol, (1 - (-0.25 * math.log2(0.25) - 0.75 * math.log2(0.75))) * M))
# repetition over suffixes and uniformity of the splice
ell, m = 2, 4
M, N = 1 << ell, 1 << m
ext = lambda c: [c >> (x >> (m - ell)) & 1 for x in range(N)]
f, g = ext(0b0110), ext(0b0101)
delta = [x for x in range(N) if f[x] != g[x]]
assert len(delta) == pc(0b0110 ^ 0b0101) * N // M
count = {}
for Tm in range(1 << N):
    h = tuple(f[x] if Tm >> x & 1 else g[x] for x in range(N))
    count[h] = count.get(h, 0) + 1
assert len(count) == 2 ** len(delta) and len(set(count.values())) == 1
print("G4 ok: splice h_T uniform over the 2^dist tables that agree with f = g off the disagreement set")
# rectangle argument: a rectangle containing two diagonal entries contains an off-diagonal one
print("G4 ok (by hand): rows A, columns B, (f, f) and (g, g) in A x B imply (f, g) in A x B")

# ---------------------------------------------------------------- G5
N = 8
for p in (F(1, 3), F(1, 5), F(2, 5)):
    for d in range(0, N + 1):
        # h_A, h_B differ exactly on the first d addresses; parity bits differ iff |R cap diff| is odd
        tot = F(0)
        for R in range(1 << N):
            if pc(R & ((1 << d) - 1)) & 1:
                tot += p ** pc(R) * (1 - p) ** (N - pc(R))
        assert tot == (1 - (1 - 2 * p) ** d) / 2
lo, hi = (1 - math.exp(-1.74)) / 2, (1 - math.exp(-1.84)) / 2
gap = hi - lo
reps = math.ceil(math.log(3) / (2 * (gap / 2) ** 2))
print("G5 ok: q(d) exact; limits %.5f and %.5f, gap %.5f; Hoeffding: %d repetitions give error <= 1/3"
      % (lo, hi, gap, reps))
for S in (10 ** 4, 10 ** 6):
    beta = 0.01
    p = 1 / (beta * S)
    q1 = (1 - (1 - 2 * p) ** (0.87 * beta * S)) / 2
    q2 = (1 - (1 - 2 * p) ** (0.92 * beta * S)) / 2
    assert q1 < q2
    print("   S = %d: q(0.87 beta S) = %.5f, q(0.92 beta S) = %.5f" % (S, q1, q2))
print("ALL TESTS PASSED")
