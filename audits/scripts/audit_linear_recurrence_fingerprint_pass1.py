#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_LINEAR_RECURRENCE_FINGERPRINT_TRADEOFF_CHATGPT.md.
T1 Section 1: parameter arithmetic of the contiguous easy subspace (eta = 0) and the addressing of the guarded
   multiplexer on a toy size (support = last tQ coordinates, every pattern realized).
T2 Section 2: Krylov statement (last r columns span everything), time-invariant and periodic; negative control
   for a time-varying recurrence.
T3 Section 3: common-kernel bound (1) on toy families; Horner fingerprint collision count over GF(64);
   exact binomial tail for the seed-list upper bound.
T4 Section 4: a bilinear B with B(a_i,a_j) = delta_ij a_i exists iff the nonzero columns are independent
   (exhaustive over all b x N matrices for small b, N).
Standard library only. Vectors over F2 are Python ints."""
import random, math, itertools
from fractions import Fraction
random.seed(37)

def rank(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)
def matvec(cols, x):  # cols[j] = image of e_j
    r = 0; j = 0
    while x:
        if x & 1: r ^= cols[j]
        x >>= 1; j += 1
    return r

# ---------------- T1
print("T1 L, k, t/L^3, D/(s log2 s), P/(tQ):")
for L in (16, 32, 64, 128, 256, 1024, 4096):
    s = 2 ** L; k = math.floor(L - 2 * math.log2(L)); Q = 2 ** k; t = s * k // Q
    P = 2 ** math.ceil(math.log2(t)) * Q; D = t * Q
    assert t * Q <= P < 2 * t * Q and D <= s * k
    print("  ", L, k, round(t / L ** 3, 3), round(D / (s * L), 4), round(P / (t * Q), 3))
for (m, k, t) in ((6, 2, 3), (7, 2, 5), (8, 3, 4), (8, 1, 7)):
    N = 2 ** m; Q = 2 ** k; c = math.ceil(math.log2(t)); nb = 2 ** c
    for trial in range(20):
        blocks = [[random.randint(0, 1) for _ in range(Q)] for _ in range(t)]
        table = []
        for a in range(N):
            guard = (a >> (k + c)) == (N >> (k + c)) - 1
            bi = (a >> k) & (nb - 1)
            val = blocks[bi - (nb - t)][a & (Q - 1)] if bi >= nb - t else 0
            table.append(val if guard else 0)
        flat = [x for bl in blocks for x in bl]
        assert table[:N - t * Q] == [0] * (N - t * Q) and table[N - t * Q:] == flat
print("   toy guarded multiplexer: table = arbitrary bits on the last tQ coordinates, zero elsewhere")

# ---------------- T2
def columns_invariant(T, v, N):
    cols = [0] * N; w = v
    for i in range(N - 1, -1, -1):
        cols[i] = w; w = matvec(T, w)
    return cols
cnt = 0
for trial in range(3000):
    b = random.randint(1, 8); N = random.randint(1, 40)
    kind = trial % 4
    T = [random.getrandbits(b) for _ in range(b)]
    if kind == 1: T = [1 << j for j in range(b)]
    if kind == 2: T = [(1 << (j + 1)) if j + 1 < b else 0 for j in range(b)]
    v = random.getrandbits(b) if trial % 7 else 0
    cols = columns_invariant(T, v, N); r = rank(cols)
    assert r <= min(b, N) and rank(cols[N - r:]) == r
    if r <= 10:
        full = {matvec(cols, x) for x in range(2 ** min(N, 12))} if N <= 12 else None
        last = {matvec(cols[N - r:], x) for x in range(2 ** r)}
        assert len(last) == 2 ** r and (full is None or full == last)
    cnt += 1
print("T2 time-invariant: last r columns span the reachable space, %d random recurrences (incl. identity, nilpotent, v = 0)" % cnt)
cnt = 0
for trial in range(2000):
    b = random.randint(1, 6); p = random.randint(1, 4); nblk = random.randint(1, 10); N = p * nblk
    Ts = [[random.getrandbits(b) for _ in range(b)] for _ in range(p)]
    vs = [random.getrandbits(b) for _ in range(p)]
    cols = [0] * N
    for i in range(N):
        w = vs[i % p]
        for step in range(i + 1, N): w = matvec(Ts[step % p], w)
        cols[i] = w
    keep = min(b, nblk) * p
    assert rank(cols[N - keep:]) == rank(cols); cnt += 1
print("   periodic (period p | N): last min(b, N/p) blocks span everything, %d random recurrences" % cnt)
# negative control: b = 1, z_{i+1} = z_i + x_i v_i with v_0 = 1, v_i = 0 otherwise
N = 8; cols = [1] + [0] * (N - 1)
assert rank(cols) == 1 and rank(cols[N - 1:]) == 0
print("   negative control (time-varying, b = 1): last coordinate spans nothing, reachable space has dimension 1")

# ---------------- T3
cnt = 0
for trial in range(400):
    N = random.randint(6, 11); b = random.randint(1, 3); R = random.randint(1, 8)
    sizeE = random.randint(1, 2 ** (N - 3)); eS = math.log2(sizeE)
    E = set(random.sample(range(1, 2 ** N), sizeE - 1)) | {0}
    l = min(R, math.floor((N - eS - 1) / b))
    if l < 1: continue
    maps = [[random.getrandbits(b) for _ in range(N)] for _ in range(R)]
    chosen = random.sample(range(R), l)
    ker = [x for x in range(2 ** N) if all(matvec(maps[j], x) == 0 for j in chosen)]
    assert len(ker) >= 2 ** (N - l * b) > len(E) and any(x not in E for x in ker); cnt += 1
print("T3 bound (1): common kernel of l stacked maps contains a table outside E_S, %d toy families" % cnt)
def gfmul(a, c, e=6, poly=0b1000011):
    r = 0
    while c:
        if c & 1: r ^= a
        c >>= 1; a <<= 1
        if a >> e: a ^= poly
    return r
N = 8; worst = 0
def horner(x, al):
    z = 0
    for i in range(N): z = gfmul(z, al) ^ ((x >> i) & 1)
    return z
fp = [[horner(x, al) for al in range(64)] for x in range(2 ** N)]
for trial in range(30):
    E = {0} | set(random.sample(range(1, 2 ** N), 2))
    for x in range(2 ** N):
        if x in E: continue
        bad = sum(1 for al in range(64) if any(fp[x][al] == fp[y][al] for y in E))
        assert bad <= len(E) * (N - 1); worst = max(worst, bad)
print("   Horner fingerprint over GF(64), N = 8: colliding alphas <= |E|(N-1) = 21 for every non-YES table; worst seen", worst)
for (N, lam, eps) in ((32, 8, Fraction(1, 4)), (64, 8, Fraction(1, 4)), (64, 20, Fraction(1, 10)), (128, 6, Fraction(1, 3)), (200, 40, Fraction(1, 2))):
    assert lam * eps >= 2
    R = math.ceil(Fraction(4 * (N + 1)) / (lam * eps)); th = math.ceil(eps * R); p = Fraction(1, 2 ** lam)
    tail = sum(math.comb(R, j) * p ** j * (1 - p) ** (R - j) for j in range(th, R + 1))
    assert tail <= Fraction(2 ** R, 2 ** (lam * th)) and 2 ** N * tail < 1 and th - 1 < eps * R
print("   seed list: exact tail of Bin(R, 2^-lambda) at ceil(eps R) times 2^N < 1 for R = ceil(4(N+1)/(lambda eps)), 5 parameter sets")
for u in range(1, 40):
    for l in range(1, 40):
        for en in range(2, 9):
            eps = Fraction(1, en)
            if u < l / eps:  # support smaller than l/eps: the l largest of u equal weights exceed eps
                assert Fraction(min(l, u), u) > eps
print("   support bound: u < l/eps implies the l largest weights exceed eps (uniform weights are the extremal case)")

# ---------------- T4
def solvable(rows):  # rows: (mask of unknowns, rhs)
    piv = {}
    for mask, rhs in rows:
        while mask:
            h = mask.bit_length() - 1
            if h in piv:
                pm, pr = piv[h]; mask ^= pm; rhs ^= pr
            else:
                piv[h] = (mask, rhs); break
        else:
            if rhs: return False
    return True
tot = agree = 0
for (b, N) in ((1, 3), (2, 3), (2, 4), (3, 3), (3, 4), (2, 5)):
    for A in itertools.product(range(2 ** b), repeat=N):
        ok = True
        for kk in range(b):
            rows = []
            for i in range(N):
                for j in range(N):
                    mask = 0
                    for u in range(b):
                        for w in range(b):
                            if (A[i] >> u) & 1 and (A[j] >> w) & 1: mask |= 1 << (u * b + w)
                    rows.append((mask, (A[i] >> kk) & 1 if i == j else 0))
            if not solvable(rows): ok = False; break
        nz = [a for a in A if a]
        crit = rank(nz) == len(nz)
        tot += 1; agree += (ok == crit)
assert tot == agree
print("T4 bilinear obstruction: B exists iff the nonzero columns are linearly independent, all %d matrices (b <= 3, N <= 5)" % tot)
print("all tests passed")
