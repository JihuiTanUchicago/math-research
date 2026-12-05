# Round 970: characteristic-p first-factor identity for Cayley's first hyperdeterminant (odd d = 3).
# Claim: Det((A x I x I) X) = sum over phi: [q] -> [n] with all fibres of size < p of prod_i A[i,phi(i)] N(phi) (mod p),
# because the group prod_fibres S_m acts freely on (sigma_2, sigma_3) preserving products with sign^(d-1) = 1, so each
# orbit contributes |G_phi| = prod m_j! times a term, which is 0 mod p iff some fibre has size >= p.
import sys, itertools, numpy as np
from math import prod
rng = np.random.default_rng(int(sys.argv[1])); p = int(sys.argv[2]); N = int(sys.argv[3])
def sgn(s):
    s = list(s); c = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[i] > s[j]: c += 1
    return -1 if c % 2 else 1
def Det(S):
    q = S.shape[0]; P = list(itertools.permutations(range(q)))
    return sum(sgn(a) * sgn(b) * prod(int(S[i, a[i], b[i]]) for i in range(q)) for a in P for b in P) % p
bad = 0
for _ in range(N):
    q = int(rng.integers(2, 4)); n = int(rng.integers(q, q + 3))
    X = rng.integers(0, p, (n, q, q)); A = rng.integers(0, p, (q, n))
    lhs = Det(np.einsum('ia,ajk->ijk', A, X) % p)
    P = list(itertools.permutations(range(q))); rhs = 0
    for phi in itertools.product(range(n), repeat=q):
        if max(phi.count(v) for v in set(phi)) >= p: continue
        Nphi = sum(sgn(a) * sgn(b) * prod(int(X[phi[i], a[i], b[i]]) for i in range(q)) for a in P for b in P)
        rhs += prod(int(A[i, phi[i]]) for i in range(q)) * Nphi
    if (rhs - lhs) % p: bad += 1
print('p', p, 'samples', N, 'mismatches', bad)
