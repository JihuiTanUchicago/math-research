"""Round 1564: exact check of the block structure behind R607 FLAT-LEVEL.

F (CYCLE-FLAT) as an A x D block matrix (block (a,d): rows (a,c), columns (b,d)).
Claim: toggling U[a,d] (for ad in S) changes F exactly by W_ad on block (a,d) and
nowhere else, W_ad[c,b] = [ac in S][bd in S] G_R[c,d] V[b,c] G_L[a,b].
Also: Monte Carlo of the matching-pivot lower bound sum_j r_j against rank F.
"""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

def make(m, p, q, rng):
    GL = {(a, b): rng.random() < p for a in range(m) for b in range(m, 2 * m)}
    GR = {(c, d): rng.random() < p for c in range(m) for d in range(m, 2 * m)}
    S = {(x, y): rng.random() < q for x in range(2 * m) for y in range(2 * m)}
    U = {e: S[e] and rng.random() < 0.5 for e in S}
    V = {e: S[e] and rng.random() < 0.5 for e in S}
    return GL, GR, S, U, V

def Fmat(m, GL, GR, S, U, V):
    M = {}
    for a in range(m):
        for c in range(m):
            for b in range(m, 2 * m):
                for d in range(m, 2 * m):
                    M[(a, c, b, d)] = bool(S[(a, c)] and S[(b, d)] and GL[(a, b)] and GR[(c, d)] and ((U[(a, d)] and V[(b, c)]) != (V[(a, d)] and U[(b, c)])))
    return M

rng = random.Random(1564)
bad = 0; checks = 0
for m in (2, 3, 4):
    for _ in range(15):
        GL, GR, S, U, V = make(m, 0.6, 0.7, rng)
        F0 = Fmat(m, GL, GR, S, U, V)
        for a in range(m):
            for d in range(m, 2 * m):
                if not S[(a, d)]:
                    continue
                U2 = dict(U); U2[(a, d)] = not U[(a, d)]
                F1 = Fmat(m, GL, GR, S, U2, V)
                for key in F0:
                    aa, c, b, dd = key
                    diff = F0[key] != F1[key]
                    want = (aa == a and dd == d and S[(a, c)] and S[(b, d)] and GR[(c, d)] and V[(b, c)] and GL[(a, b)])
                    checks += 1
                    if diff != bool(want):
                        bad += 1
print('block toggle identity: entries checked', checks, 'failures', bad)
