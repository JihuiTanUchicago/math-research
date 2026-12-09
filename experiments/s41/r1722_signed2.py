"""Round 1722 (R762, F376): signed level-2 sums via the coin problem (V. Markov bound).
For F = (-1)^f, deg f <= D, and any coordinate set A, p_A(eps) = E F(x) with the bits in A biased to P[x_i = 1] = (1 - eps)/2
equals sum over S subset A of hat F(S) eps^abs(S) (other bits uniform); it is a polynomial of degree <= D bounded by 1 on [-1, 1].
V. Markov: abs(p'(0)) <= D and abs(p''(0))/2 <= D^2/2 (Chebyshev extremal), so W_1(A) = sum over i in A of hat F(i) and
W_2(A) = sum over pairs in A of hat F satisfy abs(W_1(A)) <= D, abs(W_2(A)) <= D^2/2 (for D even; (D^2 - 1)/2 bound of T_D coefficient for D odd is 0,
so the D-1 Chebyshev value applies). Checks at n = 6, 7: W_2 for A = all edges, A = star at v (T_v), A = E(K); S_adj = sum_v T_v, S_dis;
the planted second-order term M_adj S_adj + M_dis S_dis compared with the first-order term."""
import itertools, random
import numpy as np
from math import comb

def cheb2(D):  # max abs of the eps^2 coefficient of a degree-D polynomial bounded by 1 on [-1,1]
    best = 0.0
    for dd in range(D + 1):
        c = np.polynomial.chebyshev.cheb2poly([0] * dd + [1])
        if len(c) > 2: best = max(best, abs(c[2]))
    return best

def run(n, k, D, trials, rng, label):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); NN = 2 ** m; g = np.arange(NN, dtype=np.int64)
    monos = [sum(1 << i for i in c) for d in range(1, D + 1) for c in itertools.combinations(range(m), d)]
    worst_ratio = 0.0; worst_T = 0.0; worst_all = 0.0; rows = []
    for t in range(trials):
        dens = rng.choice([0.02, 0.1, 0.5])
        chosen = [mo for mo in monos if rng.random() < dens] or [rng.choice(monos)]
        f = np.zeros(NN, dtype=np.int8)
        for mo in chosen: f ^= ((g & mo) == mo).astype(np.int8)
        a = 1.0 - 2.0 * f; h = 1
        while h < NN:
            a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
        Fh = a / NN
        coef = {}
        for i, j in itertools.combinations(range(m), 2): coef[(i, j)] = Fh[(1 << i) | (1 << j)]
        W1 = sum(Fh[1 << i] for i in range(m))
        S_adj = 0.0; S_dis = 0.0; T = [0.0] * n
        for (i, j), c in coef.items():
            e, f2 = edges[i], edges[j]; shared = set(e) & set(f2)
            if shared: S_adj += c; T[shared.pop()] += c
            else: S_dis += c
        W2all = S_adj + S_dis
        worst_T = max(worst_T, max(abs(x) for x in T)); worst_all = max(worst_all, abs(W2all))
        rho = comb(k, 2) / comb(n, 2); Madj = comb(n - 3, k - 3) / comb(n, k); Mdis = comb(n - 4, k - 4) / comb(n, k) if k >= 4 else 0.0
        second = Madj * S_adj + Mdis * S_dis; first = rho * W1
        bound2 = Madj * sum(abs(x) for x in T) + Mdis * abs(S_dis)
        if abs(first) > 1e-9: worst_ratio = max(worst_ratio, abs(second) / abs(first))
        rows.append((abs(second), bound2))
    print('%s n=%d k=%d D=%d (%d polys): max abs(T_v) %.4f, max abs(W_2(all)) %.4f, Markov bound %.4f; max abs(second)/abs(first) %.3f; max abs(second) %.5f vs max per-vertex bound %.5f' % (
        label, n, k, D, trials, worst_T, worst_all, cheb2(D), worst_ratio, max(r[0] for r in rows), max(r[1] for r in rows)), flush=True)

if __name__ == '__main__':
    rng = random.Random(1722)
    run(6, 3, 2, 60, rng, 'random')
    run(6, 4, 3, 60, rng, 'random')
    run(7, 4, 2, 20, rng, 'random')
    run(7, 4, 3, 20, rng, 'random')
