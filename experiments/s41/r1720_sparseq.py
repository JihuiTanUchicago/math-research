"""Round 1720 (R760): vertex tail of sparse quadratics.
Lemma: q = sum of M monomials x_e x_f depends only on E_q (at most 2M edges), so hat F(S) = 0 unless S subset E_q; with P_v <= P_3 for v >= 3,
tail = sum over abs(U) >= 3 of abs(Psi(U)) P_u <= P_3 * sum over S subset E_q with v(S) >= 3 of abs(hat F(S)) <= P_3 * L1(hat F) = P_3 2^r,
2r the symplectic rank of q (spectrum of modulus 2^(-r) on 2^(2r) points, run 142). Checks at n = 7: the bound, and a hill climb over monomial
sets (M = 2, 4, 8, k = 4) maximizing tail / (M^2 P_3)."""
import itertools, random
import numpy as np
from math import comb

n = 7; edges = list(itertools.combinations(range(n), 2)); m = len(edges); NN = 2 ** m
g = np.arange(NN, dtype=np.int64)
vs = np.zeros(NN, dtype=np.int64); pc = np.zeros(NN, dtype=np.int64)
for i, (a, b) in enumerate(edges):
    bit = (g >> i) & 1; vs |= bit * ((1 << a) | (1 << b)); pc += bit
sign = 1.0 - 2.0 * (pc & 1)
vcount = np.array([bin(int(v)).count('1') for v in range(2 ** n)])

def analyse(mons, k):
    f = np.zeros(NN, dtype=np.int8)
    for mo in mons: f ^= ((g & mo) == mo).astype(np.int8)
    a = 1.0 - 2.0 * f; h = 1
    while h < NN:
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    Fh = a / NN; Fh[0] = 0
    psi = np.bincount(vs, weights=Fh * sign, minlength=2 ** n)
    P = np.array([comb(n - u, k - u) / comb(n, k) if u <= k else 0.0 for u in range(n + 1)])
    tail = float(sum(abs(psi[U]) * P[vcount[U]] for U in range(2 ** n) if vcount[U] >= 3))
    L1 = float(np.abs(Fh).sum()) + 0.0
    nz = np.abs(Fh) > 1e-12; r2 = int(round(np.log2(nz.sum() + (1 if abs(a[0] / NN) > 1e-12 else 0)))) if nz.any() else 0
    return tail, P[3], L1

def main():
    rng = random.Random(1720)
    pairs = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2)]
    worst_bound = 0.0
    for M in (2, 4, 8):
        k = 4; best = 0.0
        for restart in range(3):
            mons = rng.sample(pairs, M)
            t, P3, L1 = analyse(mons, k); val = t / (M * M * P3)
            worst_bound = max(worst_bound, t / (P3 * (L1 + 1.0)))
            for step in range(60):
                i = rng.randrange(M); new = list(mons); new[i] = rng.choice(pairs)
                t2, _, L12 = analyse(new, k); v2 = t2 / (M * M * P3)
                worst_bound = max(worst_bound, t2 / (P3 * (L12 + 1.0)))
                if v2 >= val: mons, val = new, v2
            best = max(best, val)
        print('M=%d k=4: hill-climbed max tail/(M^2 P_3) = %.4f' % (M, best), flush=True)
    print('lemma check: max over all evaluated forms of tail / (P_3 * L1(hat F) including the constant) = %.4f (must be <= 1)' % worst_bound)

if __name__ == '__main__':
    main()
