"""Round 1615 (R657) checks for C1477 (multipartite route with S-masks, q = 2p < 1).
(1) MASKED SMALL BALL (exact, exhaustive): X uniform on the coordinates in T meet S, S a q-random set
    independent of X's law on T; for every subspace V of F2^n (n <= 5, all V given by random bases),
    P(X in V) <= E_S 2^(dim V - |T meet S|) and E_S 2^(-|T meet S|) = (1 - q/2)^|T|.
(2) Monte Carlo of the masked s = 4 flattening: rows p1p3 in S, columns p2p4 in S, entries det[u,v,w,z] with each
    direction vector set to 0 off S; rank F / (number of S-rows) for q = 1, 0.5, 0.3."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1594_apexfactor import rank2

def span(basis, n):
    out = {0}
    for b in basis:
        out |= {x ^ b for x in out}
    return out

def check1(rng):
    bad = 0; cases = 0
    for _ in range(200):
        n = rng.randint(2, 5); T = [i for i in range(n) if rng.random() < 0.8]
        V = span([rng.randrange(1 << n) for _ in range(rng.randint(0, n - 1))], n)
        dimV = len(V).bit_length() - 1
        for q in (0.3, 0.6):
            P = 0.0; bound = 0.0
            for Smask in range(1 << n):
                pS = 1.0
                for i in range(n): pS *= q if Smask >> i & 1 else 1 - q
                coords = [i for i in T if Smask >> i & 1]
                inV = 0
                for bits in range(1 << len(coords)):
                    x = 0
                    for t, i in enumerate(coords):
                        if bits >> t & 1: x |= 1 << i
                    inV += x in V
                P += pS * inV / (1 << len(coords))
                bound += pS * min(1.0, 2.0 ** (dimV - len(coords)))
            cases += 1
            if P > bound + 1e-12: bad += 1
    return bad, cases

def mc(m, q, seed):
    rng = random.Random(seed)
    def hv(): return rng.randrange(16) if rng.random() < q else 0
    u = [[hv() for _ in range(m)] for _ in range(m)]; v = [[hv() for _ in range(m)] for _ in range(m)]
    w = [[hv() for _ in range(m)] for _ in range(m)]; z = [[hv() for _ in range(m)] for _ in range(m)]
    Srow = [[rng.random() < q for _ in range(m)] for _ in range(m)]   # p1p3 in S
    Scol = [[rng.random() < q for _ in range(m)] for _ in range(m)]   # p2p4 in S
    rows = []
    for p1 in range(m):
        for p3 in range(m):
            if not Srow[p1][p3]: continue
            r = 0
            for p2 in range(m):
                for p4 in range(m):
                    if Scol[p2][p4] and det2([u[p1][p2], v[p1][p4], w[p3][p2], z[p3][p4]], 4):
                        r |= 1 << (p2 * m + p4)
            rows.append(r)
    return rank2(rows, m * m), len(rows)

def _main():
    rng = random.Random(1615)
    b, c = check1(rng)
    print('(1) masked small ball violations', b, 'of', c)
    for q in (1.0, 0.5, 0.3):
        for m in (6, 10, 14):
            out = [mc(m, q, 31 * m + s) for s in range(2)]
            print('(2) q', q, 'm', m, 'rank / #S-rows', [round(r / max(n, 1), 3) for r, n in out], 'rank / (q m)^2', [round(r / (q * m) ** 2, 3) for r, n in out])

if __name__ == '__main__':
    _main()
