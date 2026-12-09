"""Round 1605 (R647) MULTIPARTITE-FLAT, exact check for s = 5.
Parts P1..P5 of size 2; free variables = all edges between distinct parts (40); edges inside parts fixed (random).
Top degree D = C(5,2) = 10, reached only by transversals. Claim: for e = (p1, p3), f = (p2, p4) with p_i in P_i,
the z_e z_f coefficient of D_h1..D_h8 P equals sum over v in P5 of det over F2 of [h_j(e_i)] (8 x 8), e_i the other
8 edges of the transversal {p1, p2, p3, p4, v}; no graph bit appears."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1591_six import det2

NZ = []
def run(seed):
    rng = random.Random(seed)
    parts = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
    part = {v: i for i, P in enumerate(parts) for v in P}
    V = list(range(10))
    free = [(u, v) for u, v in itertools.combinations(V, 2) if part[u] != part[v]]
    idx = {e: i for i, e in enumerate(free)}
    inner = {(u, v): rng.randint(0, 1) for u, v in itertools.combinations(V, 2) if part[u] == part[v]}
    fives = list(itertools.combinations(V, 5))
    def P(z):
        s = 0
        for f5 in fives:
            pr = 1
            for u, v in itertools.combinations(f5, 2):
                b = (z >> idx[(u, v)] & 1) if (u, v) in idx else inner[(u, v)]
                if not b: pr = 0; break
            s ^= pr
        return s
    hs = [rng.randrange(1 << len(free)) for _ in range(8)]
    def Q(z):
        s = 0
        for T in range(256):
            w = z
            for i in range(8):
                if T >> i & 1: w ^= hs[i]
            s ^= P(w)
        return s
    def hb(j, u, v):
        if u > v: u, v = v, u
        return hs[j] >> idx[(u, v)] & 1
    bad = 0; n = 0
    for trial in range(3):
        p1, p2, p3, p4 = (rng.choice(parts[i]) for i in range(4))
        e, f = tuple(sorted((p1, p3))), tuple(sorted((p2, p4)))
        A, B = 1 << idx[e], 1 << idx[f]
        coef = Q(A ^ B) ^ Q(A) ^ Q(B) ^ Q(0)
        want = 0
        for v in parts[4]:
            T5 = [p1, p2, p3, p4, v]
            es = [tuple(sorted(x)) for x in itertools.combinations(T5, 2) if tuple(sorted(x)) not in (e, f)]
            rows = [sum(hb(j, *es[i]) << j for j in range(8)) for i in range(8)]
            want ^= det2(rows, 8)
        n += 1; bad += coef != want; NZ.append(coef)
    return n, bad

if __name__ == '__main__':
    tot = bad = 0
    for s in range(4):
        n, b = run(1605 + s); tot += n; bad += b
    print('MULTIPARTITE-FLAT s = 5: coefficients', tot, 'failures', bad)
