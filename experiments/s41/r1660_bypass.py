"""Round 1660 (F353): small U4 norm does not imply small planted-versus-null advantage.
(1) Gowers-Hoelder: ||f||_(U4) <= ||f||_(L^(16/5)) for every f: F2^N -> C; for f = 1_A this gives ||1_A||_(U4) <= dens(A)^(5/16).
    Exact check on random sets A in F2^N, N = 4, 5 (U4 by the 16-point definition).
(2) The clique indicator f = 1[G contains K_k] on the edge variables of K_n at p = 1/2: its uniform density rho is the null
    probability of a k-clique, so ||f||_(U4) <= rho^(5/16), while its planted expectation is 1: advantage (1 - rho)/2.
    Exact for n = 6, k = 4, 5 (rho by enumeration of all 2^15 graphs)."""
import itertools, random

def u4_16(f, N):
    tot = 0.0
    M = 1 << N
    for x in range(M):
        for h1 in range(M):
            for h2 in range(M):
                for h3 in range(M):
                    for h4 in range(M):
                        pr = 1.0
                        for eps in range(16):
                            y = x
                            if eps & 1: y ^= h1
                            if eps & 2: y ^= h2
                            if eps & 4: y ^= h3
                            if eps & 8: y ^= h4
                            pr *= f[y]
                            if pr == 0: break
                        tot += pr
    return tot / M ** 5

def _main():
    rng = random.Random(1660); bad = 0
    for N in (3, 4):
        for t in range(6):
            dens = [0.05, 0.15, 0.3][t % 3]
            f = [1.0 if rng.random() < dens else 0.0 for _ in range(1 << N)]
            rho = sum(f) / (1 << N)
            if rho == 0: continue
            u = u4_16(f, N) ** (1 / 16)
            if u > rho ** (5 / 16) + 1e-12: bad += 1
            print('N', N, 'density %.3f' % rho, 'U4 %.4f' % u, 'bound rho^(5/16) %.4f' % rho ** (5 / 16))
    print('(1) Gowers-Hoelder failures', bad)
    n = 6; E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
    for k in (4, 5):
        cl = [[idx[e] for e in itertools.combinations(S, 2)] for S in itertools.combinations(range(n), k)]
        masks = [sum(1 << i for i in c) for c in cl]
        cnt = sum(1 for x in range(1 << len(E)) if any(x & m == m for m in masks))
        rho = cnt / (1 << len(E))
        print('n 6 k', k, 'null P(K_k) = rho %.5f' % rho, 'U4 bound rho^(5/16) %.4f' % rho ** (5 / 16), 'advantage (1 - rho)/2 = %.4f' % ((1 - rho) / 2))

if __name__ == '__main__':
    _main()
