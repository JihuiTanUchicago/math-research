"""Round 1724 (R764): mixture identity for the second-order planted term.
second = sum over edge pairs {e,f} of hat F({e,f}) Pr[{e,f} subset E(K)] = E_K W_2(E(K)), W_2(A) = sum over pairs inside A of hat F.
Each W_2(E(K)) is bounded by 2 floor(D/2)^2 (R762, R763) but carries no factor rho. Exact check at n = 7, k = 3, 4 for random polynomials of degree <= 3."""
import itertools, random
import numpy as np
from math import comb

def main():
    rng = random.Random(1724); n = 7
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); NN = 2 ** m; g = np.arange(NN, dtype=np.int64); eid = {e: i for i, e in enumerate(edges)}
    for D in (2, 3):
        monos = [sum(1 << i for i in c) for d in range(1, D + 1) for c in itertools.combinations(range(m), d)]
        for k in (3, 4):
            Ks = [[eid[e] for e in itertools.combinations(K, 2)] for K in itertools.combinations(range(n), k)]
            rho = comb(k, 2) / comb(n, 2); worst_id = 0.0; rows = []
            for t in range(8):
                dens = rng.choice([0.03, 0.1, 0.5])
                f = np.zeros(NN, dtype=np.int8)
                for mo in monos:
                    if rng.random() < dens: f ^= ((g & mo) == mo).astype(np.int8)
                a = 1.0 - 2.0 * f; h = 1
                while h < NN:
                    a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
                Fh = a / NN
                W2K = [sum(Fh[(1 << i) | (1 << j)] for i, j in itertools.combinations(EK, 2)) for EK in Ks]
                direct = 0.0
                for i, j in itertools.combinations(range(m), 2):
                    vs = set(edges[i]) | set(edges[j]); u = len(vs)
                    direct += Fh[(1 << i) | (1 << j)] * (comb(n - u, k - u) / comb(n, k) if u <= k else 0.0)
                worst_id = max(worst_id, abs(direct - np.mean(W2K)))
                first = rho * sum(Fh[1 << i] for i in range(m))
                rows.append((abs(np.mean(W2K)), max(abs(w) for w in W2K), abs(first)))
            print('n=7 D=%d k=%d: identity error %.1e; max abs(second) %.4f; max_K abs(W_2(E(K))) %.4f (bound %d); max abs(first) %.4f; rho D = %.4f' % (
                D, k, worst_id, max(r[0] for r in rows), max(r[1] for r in rows), 2 * (D // 2) ** 2, max(r[2] for r in rows), rho * D), flush=True)

if __name__ == '__main__':
    main()
