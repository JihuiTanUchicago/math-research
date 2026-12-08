"""Round 1525: exact check of Lemma DEG-D-BIAS for d = 4: |E_p[(-1)^Q]|^(2^(d-2)) = |bias|^4 <= E_(h1,h2) 2^(-rank M[U,U]/2),
   h1 iid Bernoulli(2p(1-p)); h2 given h1: Bernoulli(1/2) on supp h1, Bernoulli(2 p_*(1-p_*)) elsewhere; U = supp h1 cup supp h2;
   M = alternating matrix of D_h1 D_h2 Q (from degree-4 monomials {u,w,a,b}: entry (a,b) += h1_u h2_w + h1_w h2_u)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits


def check(N, mons4, lower, p):
    def val(x):
        v = 0
        for m in mons4 + lower:
            v ^= all(x >> i & 1 for i in m)
        return v
    bias = sum(p ** bin(x).count('1') * (1 - p) ** (N - bin(x).count('1')) * (1 - 2 * val(x)) for x in range(1 << N))
    s = 2 * p * (1 - p)
    ps = p * p / (p * p + (1 - p) ** 2)
    s2 = 2 * ps * (1 - ps)
    rhs = 0.0
    for h1 in range(1 << N):
        w1 = s ** bin(h1).count('1') * (1 - s) ** (N - bin(h1).count('1'))
        if w1 < 1e-14:
            continue
        for h2 in range(1 << N):
            on = bin(h2 & h1).count('1'); off = bin(h2 & ~h1).count('1')
            k1 = bin(h1).count('1')
            w2 = 0.5 ** k1 * s2 ** off * (1 - s2) ** (N - k1 - off)
            if w2 < 1e-14:
                continue
            rows = [0] * N
            for m in mons4:
                for a, b in itertools.combinations(m, 2):
                    u, w = [t for t in m if t not in (a, b)]
                    e = ((h1 >> u & 1) & (h2 >> w & 1)) ^ ((h1 >> w & 1) & (h2 >> u & 1))
                    if e:
                        rows[a] ^= 1 << b
                        rows[b] ^= 1 << a
            U = h1 | h2
            idx = [i for i in range(N) if U >> i & 1]
            sub = [sum(1 << t for t, j in enumerate(idx) if rows[i] >> j & 1) for i in idx]
            rhs += w1 * w2 * 2 ** (-rank_bits(sub) / 2)
    return bias ** 4, rhs


if __name__ == "__main__":
    rng = random.Random(1525)
    worst = 0
    for t in range(25):
        N = 8
        mons4 = [tuple(sorted(rng.sample(range(N), 4))) for _ in range(rng.choice([1, 2, 4, 8]))]
        lower = [tuple(sorted(rng.sample(range(N), rng.choice([1, 2, 3])))) for _ in range(rng.choice([0, 2, 4]))]
        p = rng.choice([math.exp(-2), 0.25, 0.5])
        l, r = check(N, mons4, lower, p)
        worst = max(worst, l / r)
    print("degree-4 checks: 25 cases, max |bias|^4 / E 2^(-rank M[U,U]/2) = %.4f (must be <= 1)" % worst)
