"""Round 1561: exact check of RANK-SPAN.
U, W disjoint; L = span{Q_g[U,U] : g in W}, w = dim L, r = min rank of nonzero element.
Claim: E_{h subset [N]} 2^(-rank M_h[U,U]/2) <= 2^(-w) + 2^(-r/4).
"""
import itertools, random, sys
sys.path.insert(0, '.')
from r1560_adversarial import triples, rank_rows
from r1561_private import slices

rng = random.Random(15611)
bad = 0; n = 0
for N, u in ((8, 5), (9, 6), (10, 6), (10, 7)):
    T = triples(N)
    Umask = (1 << u) - 1
    for dens in (0.1, 0.3, 0.5, 0.7):
        for _ in range(6):
            P = [m for m in T if rng.random() < dens]
            Ba = slices(P, N)
            W = list(range(u, N))
            mats = [[Ba[g][i] & Umask for i in range(u)] for g in W]
            span = {}
            for c in itertools.product((0, 1), repeat=len(W)):
                M = [0] * u
                for ci, Mg in zip(c, mats):
                    if ci:
                        M = [a ^ b for a, b in zip(M, Mg)]
                span[tuple(M)] = rank_rows(M)
            w = (len(span)).bit_length() - 1
            nz = [r for k, r in span.items() if any(k)]
            r = min(nz) if nz else 0
            tot = 0.0
            for h in range(1 << N):
                M = [0] * u
                for g in range(N):
                    if h >> g & 1:
                        M = [a ^ (Ba[g][i] & Umask) for i, a in enumerate(M)]
                tot += 2.0 ** (-rank_rows(M) / 2)
            E = tot / 2 ** N
            n += 1
            if E > 2.0 ** (-w) + 2.0 ** (-r / 4) + 1e-12:
                bad += 1; print('FAIL', N, u, dens, w, r, E)
print('RANK-SPAN checked', n, 'cubics; failures', bad)
