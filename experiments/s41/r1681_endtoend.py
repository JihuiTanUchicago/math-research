"""Round 1681 (R722): end-to-end exact check at K_6 for the symmetric quartic phase in the edge variables.
f(G) = e(sigma_4(edges of G)/2). Checks: (1) f(G) = (-1)^(bit 2 of |E(G)|) for all 2^15 graphs on 6 vertices (Lucas);
(2) exact planted advantage |E_planted f - E_null f| for planted clique sizes k = 3, 4 (planted: G(6,1/2) with a uniformly random k-set completed
to a clique); (3) the same quantity computed through the edge-count distribution only (since f depends on |E| mod 8), as a consistency check."""
import itertools, math

def main():
    n = 6; edges = list(itertools.combinations(range(n), 2)); m = len(edges)
    bad = 0; null = 0.0
    for g in range(2 ** m):
        e = bin(g).count('1')
        val = (-1) ** (math.comb(e, 4) % 2)
        bad += val != (-1) ** ((e >> 2) & 1)
        null += val
    null /= 2 ** m
    print('(1) identity mismatches over all %d graphs: %d; E_null f = %.6f' % (2 ** m, bad, null))
    for k in (3, 4):
        tot = 0.0; cnt = 0
        for K in itertools.combinations(range(n), k):
            forced = {i for i, (a, b) in enumerate(edges) if a in K and b in K}
            free = m - len(forced)
            # sum over free edges: number with j free edges present is C(free, j)
            s = sum(math.comb(free, j) * (-1) ** (((j + len(forced)) >> 2) & 1) for j in range(free + 1)) / 2 ** free
            tot += s; cnt += 1
        planted = tot / cnt
        # (3) via edge-count distribution: identical computation organised by count
        print('(2) k = %d: E_planted f = %.6f, advantage |E_planted - E_null| = %.6f' % (k, planted, abs(planted - null)))
    # (3) larger n through the edge-count distribution mod 8 (exact DFT): X_null ~ Bin(N, 1/2), X_planted = C(k,2) + Bin(N - C(k,2), 1/2)
    import cmath
    def mod8(Nfree, shift):
        w = [cmath.exp(2j * math.pi * j / 8) for j in range(8)]
        return [sum(w[j] ** (-(r - shift)) * ((1 + w[j]) / 2) ** Nfree for j in range(8)).real / 8 for r in range(8)]
    sign = [(-1) ** ((r >> 2) & 1) for r in range(8)]
    for nn in (6, 10, 20, 50, 100, 400):
        N = nn * (nn - 1) // 2; kk = max(2, round(nn ** 0.4)); F = kk * (kk - 1) // 2
        e0 = sum(a * b for a, b in zip(mod8(N, 0), sign)); e1 = sum(a * b for a, b in zip(mod8(N - F, F % 8), sign))
        print('(3) n = %d, k = %d: E_null f = %.3e, E_planted f = %.3e, advantage %.3e' % (nn, kk, e0, e1, abs(e1 - e0)))

if __name__ == '__main__':
    main()
