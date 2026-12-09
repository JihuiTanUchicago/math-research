"""Round 1673 (R714): stability of the diagonal lemma. For orbit elements of the diagonal (normal forms M^(-1)((Mx) o (Mz))),
flip one alternating entry A_k[i][j] and record the drop 3^d - |Z|; d = 3, 4 over the whole orbit, d = 5 over a random sample of the orbit.
Also at d = 5: random normal forms plus hill climbing (one-entry flips) to find the largest |Z| below 3^5."""
import itertools, random
import numpy as np
from r1672_spectrum import masks, pairs_of, inv2

def orbit_code(M, d):
    P = pairs_of(d); Mi = inv2(M); code = []
    for k in range(d):
        S = np.zeros((d, d), dtype=np.int64)
        for l in range(d):
            if Mi[k, l]: S ^= np.outer(M[l], M[l])
        code.append(sum(int(S[i, j]) << t for t, (i, j) in enumerate(P)))
    return tuple(code)

def rand_gl(d, rng):
    while True:
        cols = [rng.randrange(1, 2 ** d) for _ in range(d)]
        basis = []
        for x in cols:
            for b in basis: x = min(x, x ^ b)
            if x: basis.append(x)
        if len(basis) == d:
            return np.array([[(cols[j] >> i) & 1 for j in range(d)] for i in range(d)], dtype=np.int64)

def main():
    rng = random.Random(1673)
    for d in (3, 4, 5):
        m = masks(d); e = d * (d - 1) // 2; full = 3 ** d
        size = lambda code: int(np.logical_and.reduce([m[k, code[k]] for k in range(d)]).sum())
        orb = set()
        tries = {3: 2000, 4: 40000, 5: 300}[d]
        for _ in range(tries): orb.add(orbit_code(rand_gl(d, rng), d))
        drops = {}
        for code in orb:
            assert size(code) == full
            for k in range(d):
                for t in range(e):
                    c2 = list(code); c2[k] ^= 1 << t
                    dr = full - size(c2); drops[dr] = drops.get(dr, 0) + 1
        print('d = %d: orbit elements used %d; drops after one alternating flip (drop: count):' % (d, len(orb)), dict(sorted(drops.items())))
        if d == 5:
            best = 0
            for _ in range(60):
                code = [rng.randrange(2 ** e) for _ in range(d)]; s = size(code)
                for _ in range(300):
                    k = rng.randrange(d); t = rng.randrange(e); code[k] ^= 1 << t; s2 = size(code)
                    if s2 >= s and s2 < full: s = s2
                    else: code[k] ^= 1 << t
                best = max(best, s)
            print('d = 5: largest |Z| below 243 found by hill climbing from 60 random starts:', best)

if __name__ == '__main__':
    main()
