# Round 956: char-2 Cauchy-Binet for P(S) = sum_{sigma,tau} prod_i S[i,sigma i,tau i] (Cayley's first hyperdeterminant mod 2).
# Check P((A x B x C) T) = sum_{J1,J2,J3} det A[:,J1] det B[:,J2] det C[:,J3] P(T[J1,J2,J3]) mod 2 on random F2 data.
import sys, itertools, numpy as np
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
def P(S):
    q = S.shape[0]; perms = list(itertools.permutations(range(q)))
    return sum(int(np.prod([S[i, s[i], t[i]] for i in range(q)])) for s in perms for t in perms) % 2
def det2(M):
    M = M.copy() % 2; n = len(M); r = 0
    for c in range(n):
        p = next((i for i in range(r, n) if M[i, c]), None)
        if p is None: return 0
        M[[r, p]] = M[[p, r]]
        for i in range(n):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return 1
bad = 0
for _ in range(N):
    q = int(rng.integers(2, 4)); n = [int(rng.integers(q, q + 3)) for _ in range(3)]
    T = rng.integers(0, 2, n); A, B, C = [rng.integers(0, 2, (q, n[f])) for f in range(3)]
    S = np.einsum('abc,ia,jb,kc->ijk', T, A, B, C) % 2
    rhs = 0
    for J1 in itertools.combinations(range(n[0]), q):
        d1 = det2(A[:, J1])
        if not d1: continue
        for J2 in itertools.combinations(range(n[1]), q):
            d2 = det2(B[:, J2])
            if not d2: continue
            for J3 in itertools.combinations(range(n[2]), q):
                if det2(C[:, J3]): rhs ^= P(T[np.ix_(J1, J2, J3)])
    if rhs != P(S): bad += 1
print('samples', N, 'identity failures', bad)
