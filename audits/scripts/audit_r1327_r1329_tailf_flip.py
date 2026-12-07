# Audit run 91: Sections 187-189 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R370 TAILF, R371 FLIP, round 1327 table).
# Independent of the author's scripts. Standard library only. Usage: python3 audit_r1327_r1329_tailf_flip.py   (about 10 s)
import math, random, itertools
rng = random.Random(91)

def moebius_tail(f, k, v0):
    # direct definition: sum over |U| >= v0 of sum_{V subset U} (-1)^{|U-V|} f(V)   (submask enumeration, no transform)
    tot = 0
    for U in range(1 << k):
        if bin(U).count('1') < v0: continue
        V = U
        while True:
            tot += (-1) ** bin(U ^ V).count('1') * f[V]
            if V == 0: break
            V = (V - 1) & U
    return tot

def tailf(f, k, v0):
    full = (1 << k) - 1
    s = f[full]
    for V in range(1 << k):
        c = bin(V).count('1')
        if c < v0 and V != full:
            s += (-1) ** (v0 - c) * math.comb(k - c - 1, v0 - c - 1) * f[V]
    return s

def B(k, v0): return 1 + sum(math.comb(k, i) * math.comb(k - i - 1, v0 - i - 1) for i in range(v0))

# (1) TAILF on random integer f, all 1 <= v0 <= k (the lemma states k > v0; k = v0 is tested too)
ok = True; okeq = True
for k in range(1, 9):
    for v0 in range(1, k + 1):
        for _ in range(5):
            f = [rng.randint(-9, 9) for _ in range(1 << k)]
            good = moebius_tail(f, k, v0) == tailf(f, k, v0)
            if v0 < k: ok &= good
            else: okeq &= good
print("(1) TAILF, k = 1..8, 1 <= v0 < k, 5 random f each:", ok, "| boundary case k = v0:", okeq)

# (2) B(k, v0) values and the bound B <= C(k, v0) 2^v0 <= (2k)^v0
print("(2) B(k,v0):", {(k, v0): B(k, v0) for v0 in (3, 5, 7) for k in (8, 16, 32, 64)})
print("    B <= C(k,v0) 2^v0 for 1 <= v0 <= k <= 80:", all(B(k, v0) <= math.comb(k, v0) * 2 ** v0 for k in range(1, 81) for v0 in range(1, k + 1)))
print("    B(k,v0) / (k^(v0-1) 2^(v0-1)/(v0-1)!) at k = 10^4:", [round(B(10**4, v0) / ((2 * 10**4) ** (v0 - 1) / math.factorial(v0 - 1)), 4) for v0 in (3, 5, 7)])

# (3) exact maximum of |Tail_{v0}| over ALL monotone Boolean f on subsets of K, k = 5 (7581 functions), and over those
#     with f = 0 on |V| <= 1 (necessary for f_W(U) = g(W + E(U)) with a flip)
def monotone(n):
    if n == 0: return [(0,), (1,)]
    prev = monotone(n - 1)
    return [a + b for a in prev for b in prev if all(x <= y for x, y in zip(a, b))]
k = 5; mono = monotone(k); print("(3) number of monotone functions on 5 points:", len(mono))
for v0 in range(1, 6):
    m_all = 0; m_gr = 0; bad = 0
    for f in mono:
        t = tailf(f, k, v0)
        if f[0] == f[-1] and t != 0: bad += 1
        m_all = max(m_all, abs(t))
        if all(f[V] == 0 for V in range(32) if bin(V).count('1') <= 1): m_gr = max(m_gr, abs(t))
    print(f"    k=5 v0={v0}: constant f with nonzero tail: {bad}; max|Tail| all monotone = {m_all}, with f=0 on |V|<=1 = {m_gr}, B = {B(k, v0)}")

# (4) Lemma FLIP on genuine graph functions: n = 7 vertices, g = [number of satisfied random 'terms' >= theta] (monotone),
#     W random, K random of size 4..6; direct Moebius tail of f_W against the lemma
n = 7; pairs = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(pairs)}
viol = 0; nonflip_nonzero = 0; flips = 0; trials = 0; worst = 0.0
for _ in range(400):
    terms = [sum(1 << idx[e] for e in rng.sample(pairs, rng.randint(1, 4))) for _ in range(rng.randint(2, 8))]
    theta = rng.randint(1, len(terms))
    g = lambda X: int(sum(1 for T in terms if X & T == T) >= theta)
    W = sum(1 << i for i in range(len(pairs)) if rng.random() < 0.5)
    k = rng.randint(4, 6); K = rng.sample(range(n), k)
    f = []
    for U in range(1 << k):
        vs = [K[i] for i in range(k) if U >> i & 1]
        EU = sum(1 << idx[tuple(sorted(e))] for e in itertools.combinations(vs, 2))
        f.append(g(W | EU))
    for v0 in range(1, k + 1):
        t = moebius_tail(f, k, v0); trials += 1
        if f[0] == f[-1]:
            if t != 0: nonflip_nonzero += 1
        else:
            flips += 1; worst = max(worst, abs(t) / B(k, v0))
            if abs(t) > B(k, v0): viol += 1
print(f"(4) FLIP on graph functions: {trials} (g, W, K, v0) cases, {flips} with a flip; nonzero tail without flip: {nonflip_nonzero}; |Tail| > B: {viol}; max |Tail|/B = {worst:.3f}")

# (5) Round 1327 table: j = 0 tails of psi = max(min(Phi_1, Phi_2 - c), 0), |K| = 8
k = 8
def phi(P, U): s = sum(1 for i in P if U >> i & 1); return s * (s - 1) // 2
cases = [("7-sets", range(7), range(1, 8)), ("6-sets", range(6), range(2, 8)), ("halves", range(4), range(4, 8)), ("K,K", range(8), range(8))]
nz = 0; tot = 0; c0 = []
for v0 in (5, 7):
    for name, P1, P2 in cases:
        for c in (0, 2, 5):
            psi = [max(min(phi(P1, U), phi(P2, U) - c), 0) for U in range(1 << k)]
            t = tailf(psi, k, v0); tot += 1; nz += (t != 0)
            if c == 0: c0.append((v0, name, t))
print(f"(5) min(Phi_1, Phi_2 - c): j = 0 tail nonzero in {nz} of {tot} cases; the c = 0 cases:", c0)
# Moebius degree of min(Phi_1, Phi_2) (c = 0) in each configuration
for name, P1, P2 in cases:
    G = [min(phi(P1, U), phi(P2, U)) for U in range(1 << k)]
    for i in range(k):
        for U in range(1 << k):
            if U >> i & 1: G[U] -= G[U ^ (1 << i)]
    print(f"    Moebius degree of min(Phi_1, Phi_2), {name}:", max(bin(U).count('1') for U in range(1 << k) if G[U] != 0))
# (6) true growth order of the tail: with psi(V) bounded on |V| < v0, Tail = psi(K) + O(k^(v0-1)), not k^v0
for kk in (16, 64, 256, 1024):
    print(f"    sum_(i<7) C(k,i) C(k-i-1, 6-i) / k^6 at k={kk}: {(B(kk, 7) - 1) / kk**6:.4f}   (limit 2^6/6! = {64/720:.4f})")

# (7) the large-|K| remainder of Lemma FLIP: E[B(|K|, v0) 1{|K| >= T}], T = ceil(max(e^2 kappa, 5 ln n)), |K| ~ Bin(n, kappa/n),
#     against the stated n^(-5) (exact binomial weights in floats via logs)
def rem(n, kappa, v0):
    T = math.ceil(max(math.e ** 2 * kappa, 5 * math.log(n))); p = kappa / n; s = 0.0; pr = 0.0
    for j in range(T, T + 400):
        lw = math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log1p(-p)
        w = math.exp(lw); pr += w; s += w * B(j, v0)
    return T, pr, s
for n in (10**3, 10**4, 10**6):
    for cc in (1, 3):
        for v0 in (5, 7):
            T, pr, s = rem(n, cc * math.log(n), v0)
            print(f"(7) n={n:.0e} kappa={cc} ln n v0={v0}: T={T}, Pr[|K|>=T] n^5 = {pr * n**5:.3g}, E[B 1{{|K|>=T}}] n^5 = {s * n**5:.3g}")
