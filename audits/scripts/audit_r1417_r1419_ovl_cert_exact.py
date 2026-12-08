#!/usr/bin/env python3
"""Second AI audit, run 104: Sections 278 (OVL, R460), 279 (CERT, R461), 280 (EXACT, R462).
Python 3 standard library only. Run: python3 audits/scripts/audit_r1417_r1419_ovl_cert_exact.py
A: bound on R(a_1..a_t; v) (OVL (ii)).  B: exact gamma_A for stars of leaves sharing one vertex (C1344 (a)).
C: P[no k-clique] at the sizes of r1418 (CERT (ii) 'about 1 - e^(-1)').
D: exact terms of EXACT (ii) at k = ln n (EXACT (iii)).  E: Monte Carlo, cover detector, t = 1 switches."""
import math, random, itertools
from math import comb, log, exp, lgamma
random.seed(20261208)

def ff(k, v):  # falling factorial [k]_v
    r = 1.0
    for j in range(v): r *= (k - j)
    return r

# ---------- A
def testA():
    worst_sharp = 0.0; viol_author = 0; cases = 0; applic = 0
    for _ in range(40000):
        l = random.randint(2, 5); k = random.randint(l + 1, 14); n = random.randint(k + 1, 60)
        t = random.randint(2, 4)
        sets = [frozenset(random.sample(range(k), random.randint(2, l))) for _ in range(t)]
        v = len(frozenset().union(*sets)); o = sum(len(s) for s in sets) - v
        R = ff(k, v) / ff(n, v)
        for s in sets: R /= ff(k, len(s)) / ff(n, len(s))
        sharp = ((n - l + 1) / (k - l + 1)) ** o
        worst_sharp = max(worst_sharp, R / sharp); cases += 1
        if k > t * l:
            applic += 1
            if R > (n / (k - t * l)) ** o * (1 + 1e-12): viol_author += 1
    print("A: %d tuples; max R / ((n-l+1)/(k-l+1))^o = %.4f (must be <= 1); author bound (n/(k-tl))^o applicable in %d, violated in %d"
          % (cases, worst_sharp, applic, viol_author))

# ---------- B
def leaf_s(m, p):
    """s[j] = P_X[leaf (triangle-OR on m vertices) off in X and on after adding the clique on a j-subset]."""
    E = list(itertools.combinations(range(m), 2)); idx = {e: i for i, e in enumerate(E)}
    tri = [sum(1 << idx[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(m), 3)]
    s = [0.0] * (m + 1)
    cl = [sum(1 << idx[e] for e in itertools.combinations(range(j), 2)) for j in range(m + 1)]
    for g in range(1 << len(E)):
        if any(g & T == T for T in tri): continue
        w = p ** bin(g).count("1") * (1 - p) ** (len(E) - bin(g).count("1"))
        for j in range(m + 1):
            h = g | cl[j]
            if any(h & T == T for T in tri): s[j] += w
    return s

def lhyp(n, k, parts):  # log C(n,k)-normalised weight helper
    return None

def star_gamma(n, k, m, t, p, shared=1):
    s = leaf_s(m, p)
    priv = m - shared
    rest = n - shared - t * priv
    # single-leaf P[off and switch]
    single = sum(comb(m, j) * comb(n - m, k - j) / comb(n, k) * s[j] for j in range(0, min(m, k) + 1))
    joint = 0.0
    for b in range(shared + 1):
        for js in itertools.product(range(priv + 1), repeat=t):
            tot = b + sum(js)
            if tot > k or k - tot > rest: continue
            w = comb(shared, b) * comb(rest, k - tot)
            for j in js: w *= comb(priv, j)
            pr = w / comb(n, k)
            for j in js: pr *= s[b + j]
            joint += pr
    return single, joint, joint / single ** t

def thr(n, k):
    return exp(-(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / comb(k, 2))

def testB():
    print("B: exact gamma_A, t leaves sharing exactly one vertex (pairwise edge-disjoint), l = 3")
    print("   n k m t  p      P[sw&off]  gamma_A   gamma^(1/t)  (2/m)(n/k)")
    for (n, k, m, t) in [(24, 5, 4, 2), (32, 5, 5, 2), (32, 6, 4, 2), (24, 5, 4, 3), (32, 6, 4, 3),
                         (1000, 7, 3, 2), (1000, 7, 3, 3), (1000, 7, 3, 4), (1000, 7, 4, 3),
                         (100000, 12, 3, 2), (100000, 12, 3, 4), (100000, 12, 3, 6), (100000, 12, 4, 4),
                         (10**7, 16, 3, 4), (10**7, 16, 3, 8)]:
        p = thr(n, k)
        single, joint, g = star_gamma(n, k, m, t, p)
        print("   %d %d %d %d  %.4f %.3e  %.4g  %.4g  %.4g" % (n, k, m, t, p, single, g, g ** (1.0 / t), 2.0 / m * n / k))
    # table rows of r1417 with s = 0 (disjoint) and s = 2 (shared edge is outside the lemma; not computed)
    for (n, k, m) in [(24, 5, 4), (32, 5, 5), (32, 6, 4)]:
        p = thr(n, k); single, joint, g = star_gamma(n, k, m, 2, p, shared=0)
        print("   disjoint: n=%d k=%d m=%d t=2: P[sw&off]=%.4f joint=%.5f gamma=%.3f" % (n, k, m, single, joint, g))

# ---------- C
def has_kclique(adj, n, k):
    def ext(cand, depth):
        if depth == k: return True
        while cand:
            v = cand.bit_length() - 1; cand &= ~(1 << v)
            if bin(cand & adj[v]).count("1") >= k - depth - 1 and ext(cand & adj[v], depth + 1): return True
        return False
    return ext((1 << n) - 1, 0)

def gnp(n, p):
    adj = [0] * n
    for i in range(n):
        for j in range(i):
            if random.random() < p: adj[i] |= 1 << j; adj[j] |= 1 << i
    return adj

def testC():
    for (n, k, p) in [(16, 5, 0.432), (24, 5, 0.344), (24, 6, 0.455)]:
        N = 3000; z = sum(1 for _ in range(N) if not has_kclique(gnp(n, p), n, k))
        print("C: n=%d k=%d p=%.3f: P[no k-clique in X] = %.3f (= adv of the trivial detector); e^-1 = 0.368, 1 - e^-1 = 0.632" % (n, k, p, z / N))

# ---------- D
def lbin_tail_le(N, q, m):  # log P[Bin(N, q) <= m]
    if m >= N: return 0.0
    tot = 0.0
    for i in range(0, m + 1):
        tot += exp(lgamma(N + 1) - lgamma(i + 1) - lgamma(N - i + 1) + i * log(q) + (N - i) * log(1 - q))
    return log(tot) if tot > 0 else -1e300

def testD():
    print("D: terms of EXACT (ii), l = 3, t0 = floor(k/2), threshold p; exponents log_n(term)")
    for (n, k) in [(22026, 10), (1202604, 14), (485165195, 20)]:
        p = thr(n, k); t0 = k // 2; m = 3 * t0
        out = []
        for j in range(2, k + 1):
            lt = math.lgamma(k + 1) - math.lgamma(j + 1) - math.lgamma(k - j + 1)
            lt += lgamma(n - k + 1) - lgamma(k - j + 1) - lgamma(n - 2 * k + j + 1)   # C(n-k, k-j) exactly
            lt += (comb(k, 2) - comb(j, 2)) * log(p) + lbin_tail_le(comb(j, 2), 1 - p, m)
            out.append((j, lt / log(n)))
        print("   n=%d k=%d p=%.4f: " % (n, k, p) + ", ".join("j=%d: %.2f" % x for x in out))
        print("      V = K term exponent %.2f; largest overlap term j=%d exponent %.2f" % ((out[-1][1],) + max(out[:-1], key=lambda x: x[1])))

# ---------- E
COVER5 = [(0, 1, 2), (0, 3, 4), (1, 3, 4), (2, 3, 4)]  # triangle cover of K5; edge (3,4) lies in three triangles
def testE(n=100, k=5, N=6000):
    p = thr(n, k); cnt0 = 0; cnt1 = 0
    for _ in range(N):
        adj = gnp(n, p)
        if has_kclique(adj, n, k): continue
        cnt0 += 1
        K = random.sample(range(n), k); hit = False
        for u, v in itertools.combinations(K, 2):
            if adj[u] >> v & 1: continue
            c = adj[u] & adj[v]; cl = [x for x in range(n) if c >> x & 1]
            for a, b, d in itertools.combinations(cl, 3):
                if adj[a] >> b & 1 and adj[a] >> d & 1 and adj[b] >> d & 1:
                    V = sorted([u, v, a, b, d]); iu, iv = V.index(u), V.index(v)
                    if sum(1 for T in COVER5 if iu in T and iv in T) == 1: hit = True; break
            if hit: break
        cnt1 += hit
    vk = exp(lbin_tail_le(comb(k, 2), 1 - p, 3))
    print("E: cover detector, n=%d k=%d p=%.4f, %d samples: P[C(X)=0] = %.3f; P[C(X)=0 and a t = 1 switch through a k-set V with one X-missing edge, lying in K] = %.4f (%d events)"
          % (n, k, p, N, cnt0 / N, cnt1 / N, cnt1))
    print("   V = K term of EXACT (ii) at t0 = 1: P[Bin(%d, 1-p) <= 3] = %.2e; first-moment j = 2 term: %.4f"
          % (comb(k, 2), vk, comb(k, 2) * comb(n - k, k - 2) * p ** (comb(k, 2) - 1)))

if __name__ == "__main__":
    testA(); testB(); testC(); testD(); testE()
