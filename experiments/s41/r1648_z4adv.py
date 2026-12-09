"""Round 1648 (R689 (iii)): exact planted-versus-null TV of Q mod 4 for structured integer quadratics on the edges
of K_n (n = 5, 6), k = 2, 3, p in {1/4, 1/2}. TV of Q mod 4 bounds the advantage of every function of Q mod 4
(i^Q included). Also reports ark of the trilinear form T_Q of R689 (i) (n = 5 only).
Q examples: P2 = number of pairs of edges sharing a vertex (paths of length 2); W2 = C(weight, 2);
S3 = pairs inside a fixed vertex 3-set; random a_ef in {0..3}."""
import itertools, math, random

def tv_mod4(n, k, p, pairs, lin):
    E = list(itertools.combinations(range(n), 2)); N = len(E)
    Ks = [set(E.index(e) for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    a = [0.0] * 4; b = [0.0] * 4
    for x in range(1 << N):
        q = sum(c for (e, f), c in pairs.items() if x >> e & 1 and x >> f & 1) + sum(c for e, c in lin.items() if x >> e & 1)
        q %= 4; wt = bin(x).count('1')
        a[q] += p ** wt * (1 - p) ** (N - wt)
        for KE in Ks:
            if all(x >> i & 1 for i in KE):
                b[q] += p ** (wt - len(KE)) * (1 - p) ** (N - len(KE) - wt + len(KE)) / len(Ks)
    return sum(abs(u - v) for u, v in zip(a, b)) / 2

def _main():
    rng = random.Random(16481); out = []
    for n in (5, 6):
        E = list(itertools.combinations(range(n), 2)); N = len(E)
        P2 = {(i, j): 1 for i in range(N) for j in range(i + 1, N) if set(E[i]) & set(E[j])}
        W2 = {(i, j): 1 for i in range(N) for j in range(i + 1, N)}
        S3 = {(i, j): 1 for i in range(N) for j in range(i + 1, N) if set(E[i]) | set(E[j]) <= {0, 1, 2}}
        R = {(i, j): rng.randrange(4) for i in range(N) for j in range(i + 1, N)}
        for name, pr in (('paths2', P2), ('C(W,2)', W2), ('fixed 3-set', S3), ('random', R)):
            for k in (2, 3):
                for p in (0.25, 0.5):
                    out.append((n, name, k, p, tv_mod4(n, k, p, pr, {})))
    for r in out: print('n', r[0], r[1], 'k', r[2], 'p', r[3], 'TV(Q mod 4) %.4f' % r[4])

if __name__ == '__main__':
    _main()
