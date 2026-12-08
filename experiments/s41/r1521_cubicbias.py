"""Round 1521: exact check of Lemma CUBIC-BIAS: for a cubic Q (any lower-degree part) on N <= 12 coordinates and the
   p-biased product measure, |E[(-1)^Q]|^2 <= E_h (1 - pi_0)^(sigma_h(Q)/2), h iid Bernoulli(2p(1-p)), sigma_h(Q) = rank of
   the rows of M_h = sum_i h_i C_i indexed by supp h. Tested at p = e^(-2) and other p in (0, 1/2]."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits


def check(N, mons, quad, lin, p, rng):
    def val(x):
        v = 0
        for (i, j, k) in mons:
            v ^= (x >> i & 1) & (x >> j & 1) & (x >> k & 1)
        for (i, j) in quad:
            v ^= (x >> i & 1) & (x >> j & 1)
        for i in lin:
            v ^= x >> i & 1
        return v
    bias = 0.0
    for x in range(1 << N):
        w = bin(x).count('1')
        bias += p ** w * (1 - p) ** (N - w) * (1 - 2 * val(x))
    s = 2 * p * (1 - p)
    ps = p * p / (p * p + (1 - p) ** 2)
    pi0 = min(2 * ps * (1 - ps), 0.5)
    rhs = 0.0
    for h in range(1 << N):
        w = bin(h).count('1')
        rows = [0] * N
        for (i, j, k) in mons:
            for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
                if h >> a & 1:
                    rows[b] ^= 1 << c
                    rows[c] ^= 1 << b
        sig = rank_bits([rows[i] for i in range(N) if h >> i & 1])
        rhs += s ** w * (1 - s) ** (N - w) * (1 - pi0) ** (sig / 2)
    return bias * bias, rhs


if __name__ == "__main__":
    rng = random.Random(1521)
    worst = 0.0
    cnt = 0
    for t in range(60):
        N = rng.choice([8, 10, 12])
        mons = [tuple(sorted(rng.sample(range(N), 3))) for _ in range(rng.choice([1, 2, 4, 8, 16, 30]))]
        quad = [tuple(sorted(rng.sample(range(N), 2))) for _ in range(rng.choice([0, 2, 5]))]
        lin = rng.sample(range(N), rng.choice([0, 1, 3]))
        p = rng.choice([math.exp(-2), 0.05, 0.25, 0.5])
        lhs, rhs = check(N, mons, quad, lin, p, rng)
        cnt += 1
        worst = max(worst, lhs / rhs)
    print("cases %d; max over cases of |bias|^2 / E_h (1 - pi_0)^(sigma_h/2) = %.4f (must be <= 1)" % (cnt, worst))
