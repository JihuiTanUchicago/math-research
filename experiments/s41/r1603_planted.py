"""Round 1603 (R646) exact check of PLANTED-REDUCTION for the 6-clique parity.
Vertices: L = {0,1,2}, R = {3,4,5}, K = {6,7} (planted: edge 6-7 forced present, K-incident edges fixed at random).
Free variables: the 9 cross edges L x R. Claim: the quadratic coefficient of z_e z_f in D_h1..D_h7 P equals the one for
the 6-clique parity of the graph on V - K alone (6-sets meeting K have degree <= 6 in the free variables).
Also checks the degree claim directly: for every 6-set meeting K, the number of free edges inside it is <= 6."""
import itertools, random

def run(seed):
    rng = random.Random(seed)
    L, R, K = [0, 1, 2], [3, 4, 5], [6, 7]; V = L + R + K
    cross = [(u, v) for u in L for v in R]; idx = {e: i for i, e in enumerate(cross)}
    fixed = {}
    for u, v in itertools.combinations(V, 2):
        if (u, v) in idx: continue
        fixed[(u, v)] = 1 if (u in K and v in K) else rng.randint(0, 1)
    def ed(u, v, z):
        if u > v: u, v = v, u
        if (u, v) in idx: return z >> idx[(u, v)] & 1
        return fixed[(u, v)]
    def P(z, verts):
        s = 0
        for f in itertools.combinations(verts, 6):
            pr = 1
            for u, v in itertools.combinations(f, 2):
                if not ed(u, v, z): pr = 0; break
            s ^= pr
        return s
    hs = [rng.randrange(1 << 9) for _ in range(7)]
    def coef(verts, e, f):
        def Q(z):
            s = 0
            for T in range(128):
                w = z
                for i in range(7):
                    if T >> i & 1: w ^= hs[i]
                s ^= P(w, verts)
            return s
        a, b = 1 << idx[e], 1 << idx[f]
        return Q(a ^ b) ^ Q(a) ^ Q(b) ^ Q(0)
    bad = 0; n = 0
    for e, f in itertools.combinations(cross, 2):
        if rng.random() < 0.3:
            n += 1
            if coef(V, e, f) != coef(L + R, e, f): bad += 1
    deg_bad = 0
    for f6 in itertools.combinations(V, 6):
        if set(f6) & set(K):
            free = sum(1 for u, v in itertools.combinations(sorted(f6), 2) if (u, v) in idx)
            if free > 6: deg_bad += 1
    return n, bad, deg_bad

if __name__ == '__main__':
    tot = bad = db = 0
    for s in range(6):
        n, b, d = run(1603 + s); tot += n; bad += b; db += d
    print('PLANTED-REDUCTION: coefficients compared', tot, 'failures', bad, '; degree violations', db)
