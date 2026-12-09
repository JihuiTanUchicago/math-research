"""Round 1640 (R681): C1482 via the U3 norm, exact checks.
(a) For a cubic P over F2 with symmetric trilinear form T: ||(-1)^P||_(U3)^8 = bias(T) = 2^(-arank(T))
    (direct 8-point definition of the U3 norm, full enumeration, N = 3, 4, 5).
(b) For every quadratic q (all of them, N = 3, 4, 5): |E (-1)^(P + q)| <= ||(-1)^P||_(U3) (U3 is invariant under
    adding a quadratic phase, and |E f| <= ||f||_(U3)); report max_q |E (-1)^(P+q)| next to the U3 norm."""
import random, itertools, math, sys
sys.path.insert(0, '.')
from r1638_onemode import bias
from r1639_cubicbias import cubic, tform

def evalp(mons, x):
    v = 0
    for m in mons:
        if all(x >> i & 1 for i in m): v ^= 1
    return v

def _main():
    rng = random.Random(1640); badA = badB = 0; rows = []
    for N in (3, 4, 5):
        for t in range(10 if N < 5 else 4):
            mons, low = cubic(N, rng, [0.25, 0.5, 0.8][t % 3], 0.4)
            if not mons: continue
            f = [(-1) ** evalp(mons + low, x) for x in range(1 << N)]
            tot = 0
            for w in range(1 << N):
                for a in range(1 << N):
                    for b in range(1 << N):
                        for c in range(1 << N):
                            pr = 1
                            for e in range(8):
                                v = w
                                if e & 1: v ^= a
                                if e & 2: v ^= b
                                if e & 4: v ^= c
                                pr *= f[v]
                            tot += pr
            u8 = tot / (1 << (4 * N))
            T = tform(mons, N); full = list(range(N)); bt = bias(T, full, full, full)
            if abs(u8 - bt) > 1e-12: badA += 1
            u3 = u8 ** 0.125
            quads = [m for k in (0, 1, 2) for m in itertools.combinations(range(N), k)]
            best = 0.0
            for sel in range(1 << len(quads)):
                qm = [quads[i] for i in range(len(quads)) if sel >> i & 1]
                e = sum(f[x] * (-1) ** evalp(qm, x) for x in range(1 << N)) / (1 << N)
                if abs(e) > u3 + 1e-12: badB += 1
                best = max(best, abs(e))
            rows.append((N, len(mons), round(-math.log2(bt), 3), round(u3, 3), round(best, 3)))
    for r in rows: print('N', r[0], 'cubic monomials', r[1], 'arank', r[2], 'U3', r[3], 'max quadratic correlation', r[4])
    print('(a) U3^8 = bias(T) failures', badA)
    print('(b) correlation <= U3 failures', badB)

if __name__ == '__main__':
    _main()
