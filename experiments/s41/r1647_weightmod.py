"""Round 1647 (R688): WEIGHT-MOD lemma, exact computations.
Edge variables of K_n, N = C(n,2), null: Bernoulli(p) edges; planted: a k-clique forced to 1, other edges
Bernoulli(p) (by symmetry the weight law does not depend on K). W = number of edges present.
Lemma: for every g: Z/2^j -> {-1, 1}, abs(E_null g(W mod 2^j) - E_planted g(W mod 2^j)) <= TV(W mod 2^j)
  <= 2^(-j) sum over t != 0 of (abs(phi_N(t)) + abs(phi_(N-m)(t))) * 2^j / 2 ... bounded by sum over t != 0 of
  abs(1 - p + p e(t/2^j))^(N - m), m = C(k,2), which is <= 2^j exp(-c p (N - m)/4^j).
(a) exact TV of W mod 2^j between the two models from the exact binomial laws (big integers / fractions);
(b) the character bound; (c) the advantage of S_d(x) = binom(W, d) mod 2 for d = 4..8 (a symmetric polynomial of
degree d, a function of W mod 2^(floor(log2 d) + 1) by Lucas), compared with (a);
(d) brute-force check of (c) for n = 5 (N = 10), k = 2, 3 against enumeration over all graphs."""
import math, itertools, cmath
from fractions import Fraction

def binom_pmf(N, p):
    return [math.comb(N, w) * p ** w * (1 - p) ** (N - w) for w in range(N + 1)]

def laws(n, k, p):
    N = n * (n - 1) // 2; m = k * (k - 1) // 2
    null = binom_pmf(N, p)
    pl = [0.0] * (N + 1)
    for w, pr in enumerate(binom_pmf(N - m, p)): pl[w + m] += pr
    return N, m, null, pl

def tv_mod(null, pl, M):
    a = [0.0] * M; b = [0.0] * M
    for w, pr in enumerate(null): a[w % M] += pr
    for w, pr in enumerate(pl): b[w % M] += pr
    return sum(abs(x - y) for x, y in zip(a, b)) / 2

def char_bound(N, m, p, M):
    return sum(abs(1 - p + p * cmath.exp(2j * math.pi * t / M)) ** (N - m) for t in range(1, M))

def adv_Sd(null, pl, d):
    f = lambda w: (-1) ** (math.comb(w, d) % 2)
    return abs(sum(pr * f(w) for w, pr in enumerate(null)) - sum(pr * f(w) for w, pr in enumerate(pl))) / 2

def brute(n, k, p, d):
    E = list(itertools.combinations(range(n), 2)); N = len(E)
    K = set(itertools.combinations(range(k), 2))
    s0 = s1 = 0.0
    for x in range(1 << N):
        w = bin(x).count('1'); val = (-1) ** (math.comb(w, d) % 2)
        pr = p ** w * (1 - p) ** (N - w); s0 += pr * val
        if all(x >> i & 1 for i, e in enumerate(E) if e in K):
            free = N - len(K); wf = w - len(K)
            s1 += p ** wf * (1 - p) ** (free - wf) * val
    return abs(s0 - s1) / 2

def residues(N, m, p, M):
    w = [cmath.exp(2j * math.pi * t / M) for t in range(M)]
    phin = [(1 - p + p * w[t]) ** N for t in range(M)]
    phip = [w[(t * m) % M] * (1 - p + p * w[t]) ** (N - m) for t in range(M)]
    a = [sum(phin[t] * w[(-t * r) % M] for t in range(M)).real / M for r in range(M)]
    b = [sum(phip[t] * w[(-t * r) % M] for t in range(M)).real / M for r in range(M)]
    return a, b

def _main():
    bad = 0
    for k in (2, 3):
        for d in (4, 5, 6):
            N, m, null, pl = laws(5, k, 0.3)
            if abs(brute(5, k, 0.3, d) - adv_Sd(null, pl, d)) > 1e-12: bad += 1
            a, b = residues(N, m, 0.3, 16)
            f = [(-1) ** (math.comb(r, d) % 2) for r in range(16)]
            if abs(abs(sum((x - y) * fr for x, y, fr in zip(a, b, f))) / 2 - adv_Sd(null, pl, d)) > 1e-12: bad += 1
    print('(d) brute force vs exact laws vs residue (DFT) computation mismatches', bad)
    bad2 = 0
    for p in (0.25, 0.5):
        for n in (20, 50, 100, 200, 400, 1000):
            k = max(2, round(n ** 0.4))
            N = n * (n - 1) // 2; m = k * (k - 1) // 2
            row = []
            for j in (2, 3, 4):
                M = 2 ** j; a, b = residues(N, m, p, M)
                tv = sum(abs(x - y) for x, y in zip(a, b)) / 2; cb = char_bound(N, m, p, M)
                if tv > cb + 1e-12: bad2 += 1
                row.append('j=%d TV %.1e bound %.1e' % (j, tv, cb))
            a, b = residues(N, m, p, 16)
            sd = max(abs(sum((x - y) * (-1) ** (math.comb(r, d) % 2) for r, (x, y) in enumerate(zip(a, b)))) / 2 for d in range(4, 9))
            print('p', p, 'n', n, 'k', k, ' | '.join(row), '| max adv S_4..S_8 %.1e' % sd)
    print('TV above character bound (beyond 1e-12 float noise):', bad2)

if __name__ == '__main__':
    _main()
