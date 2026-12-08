# Round 1529: STS-BIAS bound |bias P_m|^2 <= (1-s)^(D_r - 1) + (1-pi0)^(-1/2) (1 - s + s (1-pi0)^(2^-(r+1)))^N,
# D_r = sum_(i<=r) C(m, i); optimized over r. Also checks the coset-block lemma numerically.
import math, random
from r1528_sts import sigma, s, pi0, rank
def bound(m):
    N = 2**m - 1; best = None
    for r in range(1, m):
        D = sum(math.comb(m, i) for i in range(r + 1))
        a = (D - 1) * math.log(1 - s)
        b = -0.5 * math.log(1 - pi0) + N * math.log(1 - s + s * (1 - pi0) ** (2.0 ** -(r + 1)))
        v = max(a, b) + math.log(2)
        if best is None or v < best[0]: best = (v, r, a, b)
    return N, best
def max_odd_coset_bound(m, S):
    # largest |S cap (c + H0)| over subgroups H0 of codim 1, 2 having some odd coset; returns (codim, value)
    G = 1 << m; out = {}
    for r in (1, 2):
        best = -1
        if r == 1:
            for phi in range(1, G):
                cnt = [0, 0]
                for x in S: cnt[bin(x & phi).count('1') & 1] += 1
                if cnt[0] % 2 or cnt[1] % 2: best = max(best, max(cnt))
        else:
            for p1 in range(1, G):
                for p2 in range(p1 + 1, G):
                    cnt = [0] * 4
                    for x in S: cnt[(bin(x & p1).count('1') & 1) * 2 + (bin(x & p2).count('1') & 1)] += 1
                    if any(c % 2 for c in cnt): best = max(best, max(cnt))
        out[r] = best
    return out
if __name__ == "__main__":
    print("| m | N | best r | log2 term 1 | log2 term 2 | log |bias|^2 <= | ratio to N | ratio to N^0.77 |")
    print("|---|---|---|---|---|---|---|---|")
    for m in (8, 10, 12, 16, 20, 24, 30, 40):
        N, (v, r, a, b) = bound(m)
        print("| %d | %d | %d | %.1f | %.1f | %.4g | %.5f | %.4f |" % (m, N, r, a / math.log(2), b / math.log(2), v, v / N, v / N ** 0.77))
    random.seed(1529); viol = 0; cases = 0
    for m in (5, 6, 7):
        for _ in range(60):
            h = [0] + [1 if random.random() < s else 0 for _ in range(2**m - 1)]
            S = [j for j in range(1, 2**m) if h[j]]
            if len(S) % 2 or not S: continue
            a, sg = sigma(m, h)
            ob = max_odd_coset_bound(m, S)
            for r in (1, 2):
                if ob[r] >= 0:
                    cases += 1
                    if sg < ob[r] - 1: viol += 1
    print("coset-block lemma check (even |S|, codim 1 and 2): %d cases, %d violations" % (cases, viol))
