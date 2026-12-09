"""Round 1671: non-inductive attempts at |Z| <= 3^d, Z = {(x,z) : x o z = A(x,z)}, A_k alternating (normal form of C1496).
(1) Compression: does every nonzero A admit a single entry deletion (A_k[i][j] = A_k[j][i] = 1 -> 0) that does not decrease |Z|?
    If yes for all A, repeated deletion reaches A = 0 and proves |Z(A)| <= |Z(0)| = 3^d.
(2) 3-tensor form: with M_x = sum_i x_i M_i, (M_i)[k][j] = delta(k,i) delta(i,j) + A_k[i][j], |Z| = sum_x |ker M_x|; record the
    distribution of rank M_x versus |x| (does rank M_x >= |x| hold on average in the sense sum_x 2^(-rank M_x) <= sum_x 2^(-|x|)?).
(3) Entropy chain: for uniform (X,Z) on Z, the per-coordinate pair (X_k, Z_k) takes the value (1,1) with probability q_k; report max_k q_k."""
import itertools, random
import numpy as np
from r1669_step import alt

def Zsize(A, d):
    X = np.array([[(h >> i) & 1 for i in range(d)] for h in range(2 ** d)], dtype=np.int64)
    val = np.zeros((2 ** d, 2 ** d, d), dtype=np.int64)
    for k in range(d):
        val[:, :, k] = (np.outer(X[:, k], X[:, k]) + X @ A[k] @ X.T) % 2
    Zm = np.all(val == 0, axis=2)
    return int(Zm.sum()), Zm, X

def main():
    rng = random.Random(1671)
    for d in (3, 4):
        e = d * (d - 1) // 2
        cases = itertools.product(range(2 ** e), repeat=d) if d == 3 else ([rng.randrange(2 ** e) for _ in range(d)] for _ in range(2000))
        n = stuck = 0; q11 = 0.0
        for bits in cases:
            A = [alt(d, b) for b in bits]
            s, Zm, X = Zsize(A, d)
            pairs = np.argwhere(Zm)
            for k in range(d):
                q = np.mean([X[a, k] & X[b, k] for a, b in pairs]); q11 = max(q11, q)
            if all(b == 0 for b in bits): continue
            n += 1; ok = False
            for k in range(d):
                for i in range(d):
                    for j in range(i + 1, d):
                        if A[k][i, j]:
                            A2 = [M.copy() for M in A]; A2[k][i, j] = A2[k][j, i] = 0
                            if Zsize(A2, d)[0] >= s: ok = True
            stuck += not ok
        print('d = %d: nonzero A tested %d, with no non-decreasing single deletion: %d; max_k Pr[(X_k,Z_k) = (1,1)] on Z: %.4f' % (d, n, stuck, q11))

if __name__ == '__main__':
    main()
