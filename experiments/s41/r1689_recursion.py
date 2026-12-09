"""Round 1689 (F366): admissible degree of the R728 induction under hypothetical structure bounds.
Model of the chain (natural logs avoided; all in bits):
  large rank (R686): |bias|^(2^(D-1)) <= 2^(-a^D arank), a = log2(1/(1 - q/(2D))), so the arank threshold needed for tolerance eps is
      G_D(eps) = 2^(D-1) log2(1/eps) / a^D ;
  small rank: U^D level delta0 = 2^(-G_D / 2^D); structure size K_D = K(delta0) under hypothesis H: K = (log2(1/delta0))^c (polylog, optimistic)
      or H': K = log2(1/delta0) (linear, the natural lower bound for sums of independent pieces);
  tolerance passed down: eps_(D-1) = eps_D * 2^(-(D-1) K_D - D);
  base: s_1(n) = n^(-(2 - 4 delta)), need s_1 <= eps_1.
For q = 1 (p = 1/2), delta = 0.25, eps = 0.1, compute the largest D for which log2(1/eps_1) <= (2 - 4 delta) log2 n, for n = 2^10 .. 2^(10^6)."""
import math

def logtol(D, q, eps, K):
    L = math.log2(1 / eps)          # log2(1/eps_D)
    for j in range(D, 1, -1):
        a = math.log2(1 / (1 - q / (2 * j)))
        aj = a ** j
        if aj < 1e-250: return float('inf')
        G = 2 ** (j - 1) * L / aj
        logdelta0 = G / 2 ** j
        Kj = K(logdelta0)
        L = L + (j - 1) * Kj + j
        if L > 1e300: return float('inf')
    return L

def main():
    q, delta, eps = 1.0, 0.25, 0.1
    for name, K in (('linear K = log(1/delta0)', lambda x: x), ('polylog K = log(1/delta0)^2', lambda x: x ** 2), ('constant K = 1 (unrealistic)', lambda x: 1.0)):
        row = []
        for lg in (10, 100, 10 ** 3, 10 ** 4, 10 ** 6):
            budget = (2 - 4 * delta) * lg
            D = 1
            while D < 200 and logtol(D + 1, q, eps, K) <= budget: D += 1
            row.append((lg, D))
        print('%-32s' % name, ' '.join('log2 n = %g: D_max = %d;' % (lg, D) for lg, D in row))
    print('large-rank factor a^(-D) for q = 1:', [round((1 / math.log2(1 / (1 - 1 / (2 * D)))) ** D, 1) for D in (2, 3, 4, 5, 6, 8)])

if __name__ == '__main__':
    main()
