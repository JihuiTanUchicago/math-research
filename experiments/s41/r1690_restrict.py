"""Round 1690 (R730): how much does random restriction lose? For a D-linear form T on F2^N and S a q-random subset of coordinates,
R(T) = E_S bias(T restricted to S^D) versus bias(T). Exact computation (all S weighted by q^|S| (1-q)^(N-|S|)).
Families: DIAG (sum_i e_i^D): predicted bias (1 - 2^(-(D-1)))^N, restricted (1 - q 2^(-(D-1)))^N;
BLOCK (disjoint blocks of D coordinates, each the symmetrized product x_(t1) ... x_(tD) of the block coordinates): a block survives only if all its
D coordinates are in S, predicted restricted bias (1 - q^D rho)^m with rho the deficit of one block; random symmetric forms.
Fitted exponent c = log R(T) / log bias(T) (the best c with R(T) <= bias(T)^c for this T)."""
import itertools, random, math
import numpy as np

def bias_of(A, idx, D):
    n = len(idx)
    if n == 0: return 1.0
    sub = A[np.ix_(*([idx] * D))]
    X = np.array([[(h >> i) & 1 for i in range(n)] for h in range(2 ** n)], dtype=np.int64)
    if D == 2:
        M = (X @ sub) % 2
        return np.all(M == 0, axis=1).mean()
    if D == 3:
        M = np.einsum('xa,yb,abc->xyc', X, X, sub) % 2
        return np.all(M == 0, axis=2).mean()
    if D == 4:
        M = np.einsum('xa,yb,zc,abcd->xyzd', X, X, X, sub) % 2
        return np.all(M == 0, axis=3).mean()

def restricted(A, N, D, q):
    tot = 0.0
    for mask in range(2 ** N):
        idx = [i for i in range(N) if mask >> i & 1]
        w = q ** len(idx) * (1 - q) ** (N - len(idx))
        tot += w * bias_of(A, idx, D)
    return tot

def sym_block(N, D, blocks):
    A = np.zeros((N,) * D, dtype=np.int64)
    for B in blocks:
        for perm in itertools.permutations(B): A[perm] ^= 1
    return A

def main():
    rng = random.Random(1690)
    for D, N in ((2, 6), (3, 6), (4, 4)):
        for q in (0.5, 1.0):
            rows = []
            A = np.zeros((N,) * D, dtype=np.int64)
            for i in range(N): A[(i,) * D] = 1
            rows.append(('diag', A))
            m = N // D; rows.append(('block x%d' % m, sym_block(N, D, [tuple(range(t * D, t * D + D)) for t in range(m)])))
            for r in range(2):
                B = np.zeros((N,) * D, dtype=np.int64)
                for idx in itertools.combinations_with_replacement(range(N), D):
                    if rng.random() < 0.5:
                        for perm in set(itertools.permutations(idx)): B[perm] ^= 1
                rows.append(('random sym #%d' % r, B))
            for name, T in rows:
                b = bias_of(T, list(range(N)), D); R = restricted(T, N, D, q)
                c = math.log(R) / math.log(b) if b < 1 else float('nan')
                a = math.log2(1 / (1 - q / (2 * D)))
                print('D = %d N = %d q = %.1f %-14s bias %.4f restricted %.4f fitted c %.3f   q^D %.3f  a^D %.4f' % (D, N, q, name, b, R, c, q ** D, a ** D))

if __name__ == '__main__':
    main()
