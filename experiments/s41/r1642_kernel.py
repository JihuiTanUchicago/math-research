"""Round 1642 (R683): small-kernel argument for C1484 / C1483, exact check.
For a set R of edge coordinates: on the event E(K) meet R empty, R lies in U_K, so by monotonicity
bias(T; U_K, U_K, U_K) <= bias(T; R, R, R); hence
  E_K bias(T; U_K^3) <= bias(T; R^3) + P_K(E(K) meets R).   (*)
Check (*) exactly (all k-sets K) for every R of size <= 4 maximizing arank(T_R) among sets of that size,
n = 5, 6, k = 2, 3, cubics as in r1641; report the best kernel bound per size."""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1641_planted import edges, tform_from, bias_U

def _main():
    rng = random.Random(1642); bad = 0; out = []
    for n, k in ((5, 2), (6, 2), (6, 3)):
        E = edges(n); N = len(E); eid = {e: i for i, e in enumerate(E)}
        tri = [tuple(sorted((eid[(a, b)], eid[(a, c)], eid[(b, c)]))) for a, b, c in itertools.combinations(range(n), 3)]
        cubics = [('triangles', tri), ('random 0.10', [m for m in itertools.combinations(range(N), 3) if rng.random() < 0.1])]
        Ks = list(itertools.combinations(range(n), k))
        EKs = [set(eid[e] for e in itertools.combinations(K, 2)) for K in Ks]
        for name, mons in cubics:
            T = tform_from(mons, N); full = list(range(N))
            lhs = sum(bias_U(T, N, [i for i in full if i not in S]) for S in EKs) / len(Ks)
            for size in (3, 4):
                best = None
                for R in itertools.combinations(full, size):
                    b = bias_U(T, N, list(R))
                    if best is None or b < best[0]: best = (b, R)
                b, R = best
                hit = sum(1 for S in EKs if S & set(R)) / len(Ks)
                if lhs > b + hit + 1e-12: bad += 1
                out.append((n, k, name, size, round(-math.log2(b), 3), round(hit, 3), round(lhs, 4), round(b + hit, 4)))
    for r in out: print('n', r[0], 'k', r[1], r[2], '|R|', r[3], 'arank(T_R)', r[4], 'P(hit)', r[5], 'E_K bias', r[6], 'bound', r[7])
    print('(*) failures', bad)

if __name__ == '__main__':
    _main()
