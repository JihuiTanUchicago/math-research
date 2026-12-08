# Round 1531: SPARSE-VDC for triangle parity: |bias_p t|^2 <= E 2^(-rank M_h[S,S]/2), S q-random (q = 2p), h uniform subset of S.
# Monte Carlo of the full principal-block rank, against the rigorous star bound a^(-1) (1 - p + p a)^(n - k - 1), a = 1 - 2p(1 - 2^(-1/2)).
import math, random, itertools, sys
from r1528_sts import rank
p = math.exp(-2); q = 2 * p
a = 1 - 2 * p * (1 - 2 ** -0.5)
def sample(n, k, rng):
    V = list(range(n)); K = set(rng.sample(V, k)) if k else set()
    E = [e for e in itertools.combinations(V, 2) if not (e[0] in K and e[1] in K)]
    S = []; H = set()
    for e in E:
        u = rng.random()
        if u < p: S.append(e); H.add(e)
        elif u < 2 * p: S.append(e)
    idx = {e: i for i, e in enumerate(S)}; Sset = set(S)
    rows = []
    for e in S:
        x, y = e; v = 0
        for z in range(n):
            if z in (x, y): continue
            e1 = tuple(sorted((x, z))); e2 = tuple(sorted((y, z)))
            # M_h(xy, xz) = h_(yz) when the triangle xyz lies in S
            if e1 in Sset and e2 in H: v |= 1 << idx[e1]
            if e2 in Sset and e1 in H: v |= 1 << idx[e2]
        rows.append(v)
    return rank(rows)
if __name__ == "__main__":
    rng = random.Random(1531)
    print("| n | k | samples | E 2^(-rank M_h[S,S]/2) (Monte Carlo) | rigorous star bound | ln(MC)/(n - k) |")
    print("|---|---|---|---|---|---|")
    for n, k in ((12, 0), (16, 0), (20, 0), (24, 0), (28, 0), (24, 4), (28, 6)):
        T = 300; acc = sum(2 ** (-sample(n, k, rng) / 2) for _ in range(T)) / T
        star = min(1.0, (1 / a) * (1 - p + p * a) ** (n - k - 1))
        print("| %d | %d | %d | %.5f | %.5f | %.4f |" % (n, k, T, acc, star, math.log(acc) / (n - k)))
    r = -math.log(1 - p + p * a) / 2
    print("a = %.6f, base 1 - p + p a = %.6f, adv rate %.6f, prefactor %.4f" % (a, 1 - p + p * a, r, a ** -0.5))
    for eps in (0.1, 0.01):
        m = math.ceil(math.log(a ** -0.5 / eps) / r) + 1
        print("adv <= %.2f once n - k >= %d" % (eps, m))
