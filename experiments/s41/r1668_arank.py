"""Round 1668 (R709 / F356): analytic ranks of realizable 4-forms T and of their halvings Phi(T)(x,y,z) = T(x,x,y,z), exact at N <= 6.
bias(T) = Pr_{x,y,z}[T(x,y,z,.) = 0], arank(T) = -log2 bias(T); bias(Phi) = Pr_{x,y}[Phi(x,y,.) = 0].
Families: k random pair pieces REAL(S(B,B2)), k slice pieces T(e(lt P3)), k linear quartics l^4, mixtures, and fully random realizable forms
(random coefficients on the indicator basis E_V). Reports max arank(Phi)/arank(T) and max arank(Phi) - arank(T)."""
import itertools, math, random
import numpy as np
import r1661_pairint as P
from r1664_slicefit import realS
from r1666_basisfree import rand_poly, ev

def to_arr(T, N):
    A = np.zeros((N,) * 4, dtype=np.int64)
    for idx, v in T.items(): A[idx] = v
    return A

def vecs(N):
    return np.array([[(h >> i) & 1 for i in range(N)] for h in range(2 ** N)], dtype=np.int64)

def arank4(A, N, X):
    M = np.einsum('xa,yb,zc,abcd->xyzd', X, X, X, A) % 2
    z = np.all(M == 0, axis=3).mean()
    return -math.log2(z)

def arank3(A, N, X):
    Phi = np.einsum('aabc->abc', A) % 2
    M = np.einsum('xa,yb,abc->xyc', X, X, Phi) % 2
    return -math.log2(np.all(M == 0, axis=2).mean())

def rand_sym(N, rng):
    B = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i, N): B[i][j] = B[j][i] = rng.randrange(2)
    return B

def piece(kind, N, rng):
    if kind == 'pair':
        return realS(N, rand_sym(N, rng), rand_sym(N, rng))
    l = [rng.randrange(2) for _ in range(N)]
    if not any(l): l[0] = 1
    if kind == 'lin4':
        return {idx: l[idx[0]] & l[idx[1]] & l[idx[2]] & l[idx[3]] for idx in itertools.product(range(N), repeat=4)}
    if kind == 'slice':
        P.N = N; P3 = rand_poly(N, 3, rng)
        lt = lambda y: sum(l[i] for i in range(N) if y >> i & 1) % 2
        return P.form_of(lambda y: lt(y) * ev(P3, y))
    if kind == 'random':
        cV = {V: rng.randrange(2) for k in range(1, 5) for V in itertools.combinations(range(N), k)}
        return {idx: cV[tuple(sorted(set(idx)))] for idx in itertools.product(range(N), repeat=4)}

def main():
    rng = random.Random(1668)
    for N in (5, 6):
        X = vecs(N); rows = []
        for kinds in (['pair'], ['pair', 'pair'], ['pair'] * 3, ['slice'], ['slice', 'slice'], ['lin4', 'pair'], ['slice', 'pair'], ['slice', 'pair', 'lin4'], ['random']):
            reps = 4 if 'slice' in kinds else 8
            worst = (0, None)
            for _ in range(reps):
                A = np.zeros((N,) * 4, dtype=np.int64)
                for k in kinds: A ^= to_arr(piece(k, N, rng), N)
                a4 = arank4(A, N, X); a3 = arank3(A, N, X)
                rows.append(('+'.join(kinds), a4, a3))
                if a3 - a4 > worst[0]: worst = (a3 - a4, (round(a4, 3), round(a3, 3)))
            sel = [r for r in rows if r[0] == '+'.join(kinds)]
            print('N =', N, '+'.join(kinds).ljust(18), 'max arank(T) %.3f' % max(r[1] for r in sel), 'max arank(Phi) %.3f' % max(r[2] for r in sel), 'max (arank Phi - arank T)', worst)
        ratios = [r[2] / r[1] for r in rows if r[1] > 1e-9]
        print('N =', N, 'max ratio arank(Phi)/arank(T) over nonzero T:', round(max(ratios), 3), '; cases with arank(T) = 0 but arank(Phi) > 0:', sum(1 for r in rows if r[1] < 1e-9 and r[2] > 1e-9))

if __name__ == '__main__':
    main()
