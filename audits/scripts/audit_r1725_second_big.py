# Audit run 146: copy of experiments/s41/r1725_second.py with seed 146, 12 restarts x 500 steps at n = 6, n = 7 part removed.
"""Round 1725 (R765): adversarial search for a large second-order planted term.
second = sum over edge pairs of hat F(pair) Pr[pair subset E(K)] = M_adj S_adj + M_dis S_dis (R743, R764), first = rho sum_e hat F(e).
Hill climbing over monomial flips (degree <= D) maximizing abs(second)/(rho D), and separately the cancellation ratio
abs(E_K W_2(E(K))) / max_K abs(W_2(E(K))). n = 6 (k = 3, 4) and n = 7 (k = 4, short runs)."""
import itertools, random
import numpy as np
from math import comb

def setup(n):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); NN = 2 ** m; g = np.arange(NN, dtype=np.int64)
    chi1 = [1.0 - 2.0 * ((g >> i) & 1) for i in range(m)]
    pairs = list(itertools.combinations(range(m), 2))
    adj = [len(set(edges[i]) & set(edges[j])) == 1 for i, j in pairs]
    return edges, m, NN, g, chi1, pairs, adj

def evaluate(F, n, k, D, S):
    edges, m, NN, g, chi1, pairs, adj = S
    rho = comb(k, 2) / comb(n, 2); Madj = comb(n - 3, k - 3) / comb(n, k); Mdis = comb(n - 4, k - 4) / comb(n, k) if k >= 4 else 0.0
    c2 = np.array([np.dot(F, chi1[i] * chi1[j]) / NN for i, j in pairs])
    second = sum(c * (Madj if a else Mdis) for c, a in zip(c2, adj))
    eid = {e: i for i, e in enumerate(edges)}; pidx = {p: t for t, p in enumerate(pairs)}
    W = []
    for K in itertools.combinations(range(n), k):
        EK = sorted(eid[e] for e in itertools.combinations(K, 2))
        W.append(sum(c2[pidx[(a, b)]] for a, b in itertools.combinations(EK, 2)))
    W = np.array(W); canc = abs(W.mean()) / max(1e-12, np.abs(W).max())
    return abs(second) / (rho * D), canc

def climb(n, k, D, restarts, steps, rng, S, target):
    edges, m, NN, g, chi1, pairs, adj = S
    monos = [sum(1 << i for i in c) for d in range(1, D + 1) for c in itertools.combinations(range(m), d)]
    tabs = {}
    def tab(mo):
        if mo not in tabs: tabs[mo] = 1.0 - 2.0 * ((g & mo) == mo)
        return tabs[mo]
    best = 0.0
    for r in range(restarts):
        dens = [0.02, 0.1, 0.5][r % 3]
        F = np.ones(NN)
        for mo in monos:
            if rng.random() < dens: F = F * tab(mo)
        val = evaluate(F, n, k, D, S)[target]
        for s in range(steps):
            mo = rng.choice(monos); F2 = F * tab(mo); v2 = evaluate(F2, n, k, D, S)[target]
            if v2 >= val: F, val = F2, v2
        best = max(best, val)
    return best

def main():
    rng = random.Random(146)
    S6 = setup(6)
    for D in (2, 3):
        for k in (3, 4):
            a = climb(6, k, D, 12, 500, rng, S6, 0); b = climb(6, k, D, 12, 500, rng, S6, 1)
            print('n=6 D=%d k=%d: max abs(second)/(rho D) = %.4f; max cancellation ratio abs(E_K W_2)/max_K abs(W_2) = %.4f' % (D, k, a, b), flush=True)
    S7 = setup(7)
    for D in ():
        a = climb(7, 4, D, 2, 25, rng, S7, 0)
        print('n=7 D=%d k=4 (short): max abs(second)/(rho D) = %.4f' % (D, a), flush=True)

if __name__ == '__main__':
    main()
