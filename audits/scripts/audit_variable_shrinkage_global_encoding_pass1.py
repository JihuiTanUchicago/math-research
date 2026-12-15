#!/usr/bin/env python3
"""Second AI audit, run 245: proofs/HARDNESS_MAGNIFICATION_VARIABLE_SHRINKAGE_GLOBAL_ENCODING_CHATGPT.md
(ChatGPT round 42).  Standard library only.  The CLY lemmas are NOT tested (cited); what is tested is the
parameter arithmetic built on them, the cost lemma (6), and the predictor/feature scheme of Section 5."""
import math, random, itertools
from fractions import Fraction
random.seed(2450)
log2 = math.log2

# ---------- S1 stage schedule of Section 2 with explicit constants ----------
# model: M' = ceil(C1 * M / k_M) with k_M = ceil((log log M)^A); stop at the first M_T <= n / L^4.
def schedule(e, A, C1):
    L = e; n = 2**e            # exact integers
    U = log2(L); V = log2(U)
    k = math.ceil(U**A)
    M = n; Ms = [M]; seed = 0
    while M * L**4 > n:
        lm = M.bit_length() - 1
        kM = math.ceil(log2(lm)**A)
        seed += kM * lm**3
        M = -(-(C1 * M) // kM)
        Ms.append(M)
    return n, L, U, V, k, Ms, seed
for A in (1, 2, 3):
    for C1 in (1, 2, 3):
        for e in (2**10, 2**14, 2**17):
            n, L, U, V, k, Ms, seed = schedule(e, A, C1)
            if k <= 2*C1: continue
            T = len(Ms) - 1
            mid = sum(Ms[1:T])                       # noninitial, nonfinal stage lengths
            # geometric bound with ratio C/k, C slightly above C1 (ceilings, k_M <= k)
            kmin = math.ceil(log2(L - 4*log2(L) - log2(4*k))**A)
            rho = Fraction(C1, kmin) * Fraction(101, 100)   # = C/k with C = 1.01 C1 k / kmin (ceilings, k_M <= k)
            assert mid * (1 - rho) <= n * rho, (A, C1, e)
            assert T <= math.ceil(4*U / log2(kmin/C1)) + 1
            assert Ms[T] * L**4 <= n and Ms[T] * (4 * k * L**4) >= n
            b = math.ceil(L*L/V)
            assert Ms[T] * b <= n // L**2 + 1 or Ms[T]*b*L*L <= 2*n
            assert seed <= (T) * (k) * L**3
            assert T * k * L**3 <= 8 * L**3 * U**(A+1)
print("S1 schedule (A in {1,2,3}, C1 in {1,2,3}, log2 n in {2^10, 2^14, 2^17}): T = O(U/V), middle stages sum to O(n/k), M_T b = O(n/L^2), seed <= T k L^3 = O(L^3 U^(A+1))")
# collision arithmetic: T * exp(-c L^2/(A V)) and the comparison with s0 = L^2/U
for e in (2**10, 2**20, 2**40):
    L = e; U = log2(L); V = log2(U)
    assert (L*L/V) / (L*L/U) == U/V or abs((L*L/V) / (L*L/U) - U/V) < 1e-9
    assert log2(4*U) < 0.001 * L*L/V
print("S1b log T = O(log U) is negligible against L^2/V; (L^2/V)/s0 = U/V -> infinity (10/3.3, 20/4.3, 40/5.3 at log2 L = 10, 20, 40: slow)")
# exponent arithmetic of Section 3: m = c L^3 U^(A+1); m^(1/3-eta) = o(L)
thr = {}
for eta in (0.01, 0.1, 0.3):
    for A in (1, 3):
        first = None
        for le in range(2, 20000):                                 # le = log2 L
            lm = math.log2(100) + 3*le + (A+1)*log2(le)            # log2 m, m = 100 L^3 U^(A+1)
            ratio_log = (1/3 - eta) * lm - le                      # log2( m^(1/3-eta) / L )
            if ratio_log < 0 and first is None: first = le
            if ratio_log >= 0: first = None
        assert first is not None and first < 10000
        thr[(eta, A)] = first
print("S1c m^(1/3 - eta) < L for all log2 L >= threshold (m = 100 L^3 U^(A+1)); thresholds (eta, A): %s (purely asymptotic for small eta)" % thr)

# ---------- S2 composition: first-collision union bound, exact on small random linear stages ----------
def rand_mat(rows, cols): return [random.getrandbits(cols) for _ in range(rows)]
def apply(Mx, x): return sum(((bin(r & x).count("1") & 1) << i) for i, r in enumerate(Mx))
dims = [8, 6, 4, 3]
fam = [[rand_mat(dims[i+1], dims[i]) for _ in range(6)] for i in range(3)]
worst = 0
for v in range(1, 1 << dims[0]):
    # exact collision probability of the composition on the difference vector v, and sum of worst-case stage bounds
    col = 0
    for g0 in fam[0]:
        for g1 in fam[1]:
            for g2 in fam[2]:
                if apply(g2, apply(g1, apply(g0, v))) == 0: col += 1
    pc = col / 216
    stage = []
    for i in range(3):
        stage.append(max(sum(1 for g in fam[i] if apply(g, w) == 0) / 6 for w in range(1, 1 << dims[i])))
    assert pc <= sum(stage) + 1e-12
print("S2 composition of 3 linear stages (6 matrices each): exact collision probability <= sum of the stage worst cases, all 255 differences")

# ---------- S3 cost lemma (6): build the block circuit, verify, count gates ----------
def block_circuit(Mat, b, d):
    """Mat: list of b row bitmasks over d inputs.  Returns (gate count, evaluator)."""
    p = max(1, math.floor(log2(d) - 2*log2(max(2.0, log2(d))))) if d >= 2 else 1
    gates = 0; plan = []
    for s in range(0, b, p):
        rows = Mat[s:s+p]
        classes = {}
        for j in range(d):
            pat = tuple((r >> j) & 1 for r in rows)
            if any(pat): classes.setdefault(pat, []).append(j)
        gates += sum(len(v) - 1 for v in classes.values())
        for i in range(len(rows)):
            cl = [pat for pat in classes if pat[i]]
            gates += max(0, len(cl) - 1)
        plan.append((rows, classes))
    def evalf(x):
        out = []
        for rows, classes in plan:
            par = {pat: sum((x >> j) & 1 for j in js) & 1 for pat, js in classes.items()}
            for i in range(len(rows)):
                out.append(sum(v for pat, v in par.items() if pat[i]) & 1)
        return out
    return gates, evalf
worstc = 0
for (b, d) in [(5, 64), (40, 64), (40, 1024), (200, 1024), (100, 4096), (400, 4096), (3, 4096), (64, 16384), (1, 100), (50, 2), (50, 1)]:
    Mat = rand_mat(b, d)
    g, evf = block_circuit(Mat, b, d)
    for _ in range(20):
        x = random.getrandbits(d)
        assert evf(x) == [bin(r & x).count("1") & 1 for r in Mat]
    bound = d * (1 + b / log2(d + 2)) + b
    worstc = max(worstc, g / bound)
    naive = sum(max(0, bin(r).count("1") - 1) for r in Mat)
    if (b, d) in [(200, 1024), (400, 4096), (64, 16384)]:
        print("S3 b=%d d=%d: block circuit %d gates, naive %d, d(1 + b/log(d+2)) + b = %d" % (b, d, g, naive, bound))
assert worstc <= 4
print("S3 block circuit correct on 11 random matrices; gates / (d(1 + b/log2(d+2)) + b) <= %.2f" % worstc)

# ---------- S4 Section 5 scheme, exact error on toys ----------
def run_scheme(n, positives, R, E, J, b, nseeds=400):
    """accept(x, h) = J(R(x)) and h(x) == h(E(R(x))).  Returns max over negatives of acceptance probability
    and max over x != x' of the collision probability of the sampled seeds."""
    hs = [rand_mat(b, n) for _ in range(nseeds)]
    for x in positives:
        y = R(x); assert E(y) == x and J(y)
    worst = 0; pairworst = 0
    for x in range(1 << n):
        if x in positives: continue
        y = R(x)
        if not J(y): continue
        c = E(y); assert c in positives and c != x
        acc = sum(1 for h in hs if apply(h, x ^ c) == 0) / nseeds
        worst = max(worst, acc)
    return worst
# (a) affine space with a hard label
n, d = 12, 5
while True:
    basis = [random.getrandbits(n) for _ in range(d)]
    # find d coordinates with invertible projection by elimination
    rows = list(basis); piv = []
    for c in range(n):
        pr = next((i for i in range(len(piv), d) if (rows[i] >> c) & 1), None)
        if pr is None: continue
        rows[len(piv)], rows[pr] = rows[pr], rows[len(piv)]
        for i in range(d):
            if i != len(piv) and (rows[i] >> c) & 1: rows[i] ^= rows[len(piv)]
        piv.append(c)
        if len(piv) == d: break
    if len(piv) == d: break
a0 = random.getrandbits(n)
label = {y: random.getrandbits(1) for y in range(1 << d)}      # arbitrary J
def proj(x): return sum((((x >> c) & 1) << i) for i, c in enumerate(piv))
def Eaff(y):
    # unique point of a0 + V with projection y: rows is reduced so that rows[i] has a 1 at piv[i] and 0 at other pivots
    t = y ^ proj(a0); v = a0
    for i in range(d):
        if (t >> i) & 1: v ^= rows[i]
    return v
pos = set(Eaff(y) for y in range(1 << d) if label[y])
assert all(proj(Eaff(y)) == y for y in range(1 << d))
w = run_scheme(n, pos, proj, Eaff, lambda y: label[y], b=6)
print("S4a affine support (n = 12, d = 5, random labels, %d positives): positives always accepted, max negative acceptance %.4f (2^-6 = %.4f, 400 random linear seeds)" % (len(pos), w, 2**-6))
# (b) systematic quadratic encoder, checked through the feature form a + M phi(y)
n, r = 12, 4
feats = [s for k in (1, 2) for s in itertools.combinations(range(r), k)]
Mcols = [random.getrandbits(n) for _ in feats]; avec = random.getrandbits(n)
# force systematic: coordinate i (i < r) returns y_i
for fi, s in enumerate(feats):
    Mcols[fi] &= ~((1 << r) - 1)
    if len(s) == 1: Mcols[fi] |= 1 << s[0]
avec &= ~((1 << r) - 1)
def phi(y): return [int(all((y >> i) & 1 for i in s)) for s in feats]
def Eq(y):
    v = avec
    for f, c in zip(phi(y), Mcols):
        if f: v ^= c
    return v
Jq = {y: random.getrandbits(1) for y in range(1 << r)}
posq = set(Eq(y) for y in range(1 << r) if Jq[y])
Rq = lambda x: x & ((1 << r) - 1)
w = run_scheme(n, posq, Rq, Eq, lambda y: Jq[y], b=6)
# identity h(E(y)) = h a + (h M) phi(y)
for _ in range(50):
    h = rand_mat(6, n); y = random.randrange(1 << r)
    hM = [apply(h, c) for c in Mcols]; rhs = apply(h, avec)
    for f, c in zip(phi(y), hM):
        if f: rhs ^= c
    assert rhs == apply(h, Eq(y))
print("S4b systematic quadratic encoder (n = 12, r = 4, d = 10 features): scheme exact; h(E(y)) = h a + (h M) phi(y); max negative acceptance %.4f" % w)
# (c) the 'equivalent' sentence: the identity f(x) = J(R(x)) and [x = E(R(x))] does not imply the second condition
f = {0: 0, 1: 0}; R1 = lambda x: 0; J1 = {0: 0, 1: 1}; E1 = lambda y: 0
assert all(f[x] == (J1[R1(x)] and x == E1(R1(x))) for x in (0, 1))
assert J1[1] == 1 and f[E1(1)] == 0
print("S4c counterexample to the converse (n = r = 1, f = 0, R = 0, J(1) = 1): identity holds, condition 'J(y) = 1 implies f(E(y)) = 1' fails")

# ---------- S5 affine special case: extra term is o(n/U) when d = o(n/log n) ----------
prev = None
for e in (2**8, 2**12, 2**16, 2**24, 2**32):
    L = e; U = log2(L); b = 10 * L*L/U
    # d = n / (L * U): log2 d = L - log2 L - log2 U
    ld = L - log2(L) - log2(U)
    # extra / (n/U) = d (1 + b/log d) U / n ; in logs
    val = (ld + log2(1 + b/ld) + log2(U)) - L
    assert prev is None or val < prev
    prev = val
    # small d = sqrt n
    val2 = (L/2 + log2(b) + log2(U)) - L
    assert val2 < -L/4
print("S5 affine case: with d = n/(L U) the ratio extra/(n/U) is O(1/U) -> 0 (log2 ratio = %.2f at log2 L = 32; it is about 10/U, not small in practice); with d = sqrt n it is 2^(-Omega(L))" % prev)

# ---------- S6 Section 4: some seed is injective ----------
for s0 in (4, 8, 16, 64):
    pairs = (2**s0) * (2**s0 - 1) // 2
    assert pairs * 2**(-3*s0) < 2**(-s0)
print("S6 union bound over pairs: fewer than 2^(2 s0 - 1) pairs times 2^(-3 s0) < 2^(-s0) < 1")
print("ALL TESTS PASSED")
