# Round 956: full case in characteristic 2. For random invertible A, B, C over F2, T = (A x B x C)<n> must have
# n support cells pairwise distinct in all coordinates; also check the char-2 identity P(T) = det A det B det C,
# P(T) = sum_{sigma,tau} prod_i T[i, sigma(i), tau(i)] mod 2.
import sys, itertools, numpy as np
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2])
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
def inv(n):
    while True:
        M = rng.integers(0, 2, (n, n))
        if det2(M): return M
for n in (2, 3, 4, 5):
    perms = list(itertools.permutations(range(n))); bad = 0; badP = 0
    for _ in range(N):
        A, B, C = inv(n), inv(n), inv(n)
        T = np.einsum('il,jl,kl->ijk', A, B, C) % 2
        P = sum(int(all(T[i, s[i], t[i]] for i in range(n))) for s in perms for t in perms) % 2
        if P != 1: badP += 1
        if P == 0 and not any(all(T[i, s[i], t[i]] for i in range(n)) for s in perms for t in perms): bad += 1
    print('n', n, 'samples', N, 'P != 1:', badP, 'no transversal:', bad, flush=True)
