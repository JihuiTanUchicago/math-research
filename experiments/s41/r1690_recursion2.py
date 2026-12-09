"""Round 1690: the R729 recursion with the uniform (p = 1/2) large-rank bound |E e(P)| <= bias(T)^(1/2^D) (Gowers-Cauchy-Schwarz),
i.e. arank threshold G_D = 2^D log2(1/eps) instead of 2^(D-1) log2(1/eps)/a^D. Same base and tolerance passing as r1689_recursion.py."""
import math

def logtol(D, eps, K):
    L = math.log2(1 / eps)
    for j in range(D, 1, -1):
        G = 2 ** j * L
        Kj = K(G / 2 ** j)
        L = L + (j - 1) * Kj + j
        if L > 1e300: return float('inf')
    return L

def main():
    delta, eps = 0.25, 0.1
    for name, K in (('linear K = log(1/delta0)', lambda x: x), ('polylog K = log(1/delta0)^2', lambda x: x ** 2), ('constant K = 1', lambda x: 1.0)):
        row = []
        for lg in (10, 100, 10 ** 3, 10 ** 4, 10 ** 6):
            budget = (2 - 4 * delta) * lg; D = 1
            while D < 2000 and logtol(D + 1, eps, K) <= budget: D += 1
            row.append((lg, D))
        print('%-30s' % name, ' '.join('log2 n = %g: D_max = %d;' % (lg, D) for lg, D in row))

if __name__ == '__main__':
    main()
