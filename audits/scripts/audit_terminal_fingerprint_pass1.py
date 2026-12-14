#!/usr/bin/env python3
# Audit run 229, pass 1 of proofs/HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md
# Standard library only. Functions on N bits are truth tables (Python ints, bit x = value at input x).
import random, itertools, math
random.seed(229)

def anf_degree(tt, N):
    a = [(tt >> x) & 1 for x in range(1 << N)]
    for i in range(N):
        for x in range(1 << N):
            if x >> i & 1: a[x] ^= a[x ^ (1 << i)]
    d = -1
    for x in range(1 << N):
        if a[x]: d = max(d, bin(x).count('1'))
    return d
def var(i, N):
    return sum(1 << x for x in range(1 << N) if x >> i & 1)
def popc(t): return bin(t).count('1')

# T1 Reed-Muller minimum weight, exhaustive N = 4
N = 4
for tt in range(1, 1 << 16):
    assert popc(tt) >= 1 << (N - anf_degree(tt, N))
print("T1 weight >= 2^(N-deg) for all 65535 nonzero functions on 4 bits")

# T2 inequality (1): every nonempty fiber of Psi has >= 2^(N - sum deg) points
def rand_poly(N, d):
    full = (1 << (1 << N)) - 1; V = [var(i, N) for i in range(N)]
    tt = full if random.random() < .5 else 0
    for _ in range(random.randint(1, 4)):
        mon = full
        for i in random.sample(range(N), random.randint(0, d)): mon &= V[i]
        tt ^= mon
    return tt
cnt = 0; tight = 0
for _ in range(1500):
    N = random.choice([5, 6, 7]); b = random.randint(1, 4)
    ps = [rand_poly(N, random.randint(0, 3)) for _ in range(b)]
    sd = sum(max(anf_degree(p, N), 0) for p in ps)
    fib = {}
    for x in range(1 << N):
        c = tuple(p >> x & 1 for p in ps); fib[c] = fib.get(c, 0) + 1
    for c, sz in fib.items():
        assert sz >= 2 ** (N - sd) or sd >= N
        if sd < N: assert sz >= 2 ** (N - sd)
        cnt += 1; tight += (sd <= N and sz == 2 ** (N - sd))
print("T2 (1): %d fibers of 1500 random maps satisfy |fiber| >= 2^(N - sum deg); equality in %d" % (cnt, tight))

# T3 multiplicative complexity: degree <= (#non-affine gates) + 1; B2 gate normal form; (2)
for g in range(16):  # g = truth table of a binary gate on (x, y)
    f = lambda x, y: g >> (x + 2 * y) & 1
    a = f(0, 0) ^ f(1, 0) ^ f(0, 1) ^ f(1, 1)
    if a:
        bb = f(1, 0) ^ f(0, 0); c = f(0, 1) ^ f(0, 0); d = f(0, 0)
        for x in (0, 1):
            for y in (0, 1): assert f(x, y) == ((x ^ c) & (y ^ bb)) ^ (bb & c) ^ d
def rand_circuit(N, G):
    full = (1 << (1 << N)) - 1
    wires = [var(i, N) for i in range(N)] + [full]; nonaff = 0; cone = [0] * (N + 1)
    for _ in range(G):
        i, j = random.randrange(len(wires)), random.randrange(len(wires))
        g = random.randrange(16); x, y = wires[i], wires[j]; out = 0
        for u in (0, 1):
            for v in (0, 1):
                if g >> (u + 2 * v) & 1: out |= (x if u else ~x & full) & (y if v else ~y & full)
        a = (g ^ (g >> 1) ^ (g >> 2) ^ (g >> 3)) & 1
        nonaff += a; wires.append(out)
    return wires, nonaff
mx = 0
for _ in range(1500):
    N = random.choice([6, 7, 8]); wires, M = rand_circuit(N, random.randint(1, 14))
    for w in wires: assert anf_degree(w, N) <= M + 1
    mx = max(mx, M)
    b = random.randint(1, 3); outs = wires[-b:]
    fib = {}
    for x in range(1 << N):
        c = tuple(p >> x & 1 for p in outs); fib[c] = fib.get(c, 0) + 1
    assert min(fib.values()) >= 2 ** (N - M - b) or M + b >= N
print("T3 B2 normal form (16 gates); degree <= M + 1 on 1500 random B2 DAGs (M up to %d); (2) fibers >= 2^(N-M-b)" % mx)
# tightness of (3): AND of all N bits has M = N - 1, support 1 = 2^(N - M - 1)

# T4 oracle circuits, inequality (4), by direct simulation
def run_oracle_circuit(N, gates, x, frozen=None):
    # gates: ('g', i, j, tt) ordinary binary gate; ('o', [inputs], table) oracle gate. returns wire values, oracle io
    w = [x >> i & 1 for i in range(N)] + [1]; rec = []; k = 0
    for gt in gates:
        if gt[0] == 'g':
            w.append(gt[3] >> (w[gt[1]] + 2 * w[gt[2]]) & 1)
        else:
            inp = tuple(w[i] for i in gt[1])
            if frozen is None: out = gt[2][inp]
            else: out = frozen[k][1]
            rec.append((inp, out)); k += 1; w.append(out)
    return w[-1], rec
tests = 0; minratio = None
for _ in range(400):
    N = random.choice([6, 7, 8]); gates = []; nw = N + 1; M = 0; sb = 0
    for _ in range(random.randint(3, 12)):
        if random.random() < .25:
            ar = random.randint(1, 3); ins = [random.randrange(nw) for _ in range(ar)]
            tab = {t: random.randint(0, 1) for t in itertools.product((0, 1), repeat=ar)}
            gates.append(('o', ins, tab)); sb += ar
        else:
            g = random.randrange(16); gates.append(('g', random.randrange(nw), random.randrange(nw), g))
            M += (g ^ (g >> 1) ^ (g >> 2) ^ (g >> 3)) & 1
        nw += 1
    res = [run_oracle_circuit(N, gates, x) for x in range(1 << N)]
    acc = [x for x in range(1 << N) if res[x][0] == 1]
    for y in acc[:6]:
        rec = res[y][1]
        S = [x for x in range(1 << N) if (lambda r: r[0] == 1 and all(a[0] == b_[0] for a, b_ in zip(r[1], rec)))(run_oracle_circuit(N, gates, x, frozen=rec))]
        assert y in S and all(res[x][0] == 1 for x in S)       # support inside the accepted set of the ORIGINAL circuit
        assert len(S) >= 2 ** (N - M - sb - 1) or M + sb + 1 >= N
        tests += 1
print("T4 (4): %d frozen-transcript indicators: support inside the accepted set, size >= 2^(N - M - sum b_j - 1)" % tests)

# T5 fingerprint over GF(2^k)
def pmulmod(a, b, f, k):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> k & 1: a ^= f
    return r
def pmod(a, f):
    df = f.bit_length()
    while a.bit_length() >= df: a ^= f << (a.bit_length() - df)
    return a
def pgcd(a, b):
    while b: a, b = b, pmod(a, b)
    return a
def rabin(f, k):
    # f monic of degree k: x^(2^k) = x mod f and gcd(x^(2^(k/p)) - x, f) = 1 for primes p | k
    primes = [p for p in range(2, k + 1) if k % p == 0 and all(p % q for q in range(2, p))]
    def xpow2(e):
        t = pmod(2, f)
        for _ in range(e): t = pmulmod(t, t, f, k)
        return t
    if xpow2(k) != pmod(2, f): return False
    return all(pgcd(f, xpow2(k // p) ^ 2) == 1 for p in primes)
def brute_irred(f, k):
    return all(pmod(f, g) != 0 for g in range(2, 1 << (k // 2 + 1)))
for k in range(1, 11):
    irr = [f for f in range(1 << k, 1 << (k + 1)) if brute_irred(f, k)]
    assert all(rabin(f, k) == (f in set(irr)) for f in range(1 << k, 1 << (k + 1)))
    assert len(irr) * 2 * k >= 2 ** k
def mobius(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    return -r if n > 1 else r
for k in range(1, 201):
    cntk = sum(mobius(k // d) * 2 ** d for d in range(1, k + 1) if k % d == 0) // k
    assert cntk * 2 * k >= 2 ** k
print("T5 Rabin test = brute force for all monic polynomials of degree <= 10; #irreducibles >= 2^k/(2k) for ALL 1 <= k <= 200")
k = 6; f = next(f for f in range(1 << k, 1 << (k + 1)) if brute_irred(f, k)); N = 8
def H(x, al):
    h = 0
    for i in range(N): h = pmulmod(h, al, f, k) ^ (x >> i & 1)   # Horner, x_i read in order
    return h
Htab = [[H(x, al) for x in range(1 << N)] for al in range(1 << k)]
# Horner equals sum x_i alpha^(N-1-i), and bit j is a parity over addresses
def powf(al, e):
    r = 1
    for _ in range(e): r = pmulmod(r, al, f, k)
    return r
for al in range(1 << k):
    pw = [powf(al, N - 1 - i) for i in range(N)]
    for x in random.sample(range(1 << N), 20):
        s = 0
        for i in range(N):
            if x >> i & 1: s ^= pw[i]
        assert s == Htab[al][x]
        for j in range(k):
            assert (s >> j & 1) == sum((x >> i & 1) & (pw[i] >> j & 1) for i in range(N)) % 2
worst = 0
for x in range(1 << N):
    for y in range(x):
        c = sum(Htab[al][x] == Htab[al][y] for al in range(1 << k)); worst = max(worst, c)
assert worst <= N - 1
print("   GF(64), N = 8: Horner = sum x_i alpha^(N-1-i); coordinate bits are parities; max collisions over all pairs = %d <= N - 1" % worst)
worstp = 0
for _ in range(200):
    E = random.sample(range(1 << N), random.randint(1, 4)); Es = set(E)
    for x in range(1 << N):
        if x in Es: continue
        bad = sum(any(Htab[al][x] == Htab[al][e] for e in E) for al in range(1 << k))
        assert bad <= len(E) * (N - 1); worstp = max(worstp, bad / (len(E) * (N - 1)))
    for e in E: assert all(any(Htab[al][e] == Htab[al][e2] for e2 in E) for al in range(1 << k))
print("   one-sided test with arbitrary YES sets E: exact false-accept count <= |E|(N-1) for every non-member (worst ratio %.2f); members always pass" % worstp)
for D, m, eps in [(10, 3, .25), (100, 10, .01), (5000, 49, 1e-6)]:
    kk = D + m + math.ceil(math.log2(2 / eps)) + 2
    assert 2 ** D * (2 ** m - 1) / 2 ** kk <= eps / 8
    t = math.ceil(2 * kk * math.log(2 / eps)); assert (1 - 1 / (2 * kk)) ** t <= eps / 2
print("   k = D_s + m + ceil(log2(2/eps)) + 2 gives false accept <= eps/8; 2k ln(2/eps) samples give setup failure <= eps/2")

# T6 Section 5: every image vector of a rank-r map has a preimage of weight <= r
for _ in range(300):
    N = random.randint(4, 10); b = random.randint(1, 6)
    r0 = random.randint(0, min(b, N)); basis = [random.getrandbits(b) for _ in range(r0)]
    cols = []
    for _ in range(N):
        c = 0
        for v in basis:
            if random.random() < .5: c ^= v
        cols.append(c)
    best = {}
    for x in range(1 << N):
        img = 0
        for i in range(N):
            if x >> i & 1: img ^= cols[i]
        w = popc(x)
        if w < best.get(img, 99): best[img] = w
    r = len(best).bit_length() - 1; assert len(best) == 1 << r
    assert max(best.values()) <= r
print("T6 300 random linear maps (N <= 10): every image vector has a preimage of Hamming weight <= rank")
print("   h = c s log2(s)/m at s = 2^sqrt(m): log2(h)/log2(s) (c = 1):", [round((math.sqrt(m) + math.log2(math.sqrt(m) / m)) / math.sqrt(m), 3) for m in (100, 400, 1600, 10 ** 4, 10 ** 6)])
for lm in (20, 1000, 10 ** 6):   # control: s = m log2 m, m = 2^lm, in log scale
    ls = lm + math.log2(lm); lh = math.log2(lm) + math.log2(ls)   # h = s log2(s)/m = log2(m) log2(s)
    print("   control s = m log2 m, m = 2^%d: h m/log2 h = %.1f c s (unbounded: s/m -> infinity alone is not enough)" % (lm, ls / lh))

# T7 Section 6: splices of periodic tables and the block comparison
def block_test(x, P):
    first = x[:P]
    return all(x[i] == first[i % P] for i in range(len(x)))   # compares block by block, last block may be partial
tot = 0; neg = 0
for N, P in [(16, 4), (16, 5), (32, 3), (20, 6)]:
    pats = list(itertools.product((0, 1), repeat=P))
    for fpat in pats:
        f_ = [fpat[i % P] for i in range(N)]
        assert block_test(f_, P)
        for gpat in pats:
            if gpat == fpat: continue
            g_ = [gpat[i % P] for i in range(N)]
            for a in range(1, N):
                x = f_[:a] + g_[a:]
                ok = block_test(x, P)
                if P <= a <= N - P: assert not ok; tot += 1
                elif ok: neg += 1
print("T7 %d splices at cuts in [P, N-P] of distinct period-P tables: none repeats its first block; outside the range %d splices do (range needed)" % (tot, neg))
print("all tests passed")
