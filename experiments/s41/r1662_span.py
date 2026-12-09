"""Round 1662 (R703): spans of pair pieces REAL(S(B,B2)) inside the realizable coordinates (D, C, Q, L), exact over F2.
Coordinates: D_abcd (a<b<c<d), C_abc = T[aabc] with a the doubled index (3 per triple, realizable forms have them equal: one coordinate per triple), Q_ab = T[aaab], L_a = T[aaaa].
Since R702 gives T_G = REAL(S(B,B2)), the span is computed from the rule directly. Also checked: pair pieces with B = B2 (squares e(P^2)) and pieces with rank(B) = 1."""
import itertools, random

def real_vec(N, B, B2):
    def S(i, j, k, l):
        v = 0
        for (p, q), (r, s) in (((i, j), (k, l)), ((i, k), (j, l)), ((i, l), (j, k))):
            v ^= (B[p][q] & B2[r][s]) ^ (B2[p][q] & B[r][s])
        return v
    vec = []
    for a, b, c, d in itertools.combinations(range(N), 4): vec.append(S(a, b, c, d))
    for a, b, c in itertools.combinations(range(N), 3): vec.append(S(a, a, b, c) ^ S(b, b, a, c) ^ S(c, c, a, b))
    for a, b in itertools.combinations(range(N), 2): vec.append(S(a, a, b, b))
    for a in range(N): vec.append(0)
    return vec

def rank(vs):
    rows = [int(''.join(map(str, v)), 2) for v in vs]; r = 0; basis = []
    for x in rows:
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x); r += 1
    return r

def rand_sym(N, rng):
    B = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i, N): B[i][j] = B[j][i] = rng.randrange(2)
    return B

def rank1(N, rng):
    u = [rng.randrange(2) for _ in range(N)]
    return [[u[i] & u[j] for j in range(N)] for i in range(N)]

if __name__ == '__main__':
    from math import comb
    for N in (4, 5, 6):
        rng = random.Random(1662 + N)
        dims = (comb(N, 4), comb(N, 3), comb(N, 2), N)
        allv = [real_vec(N, rand_sym(N, rng), rand_sym(N, rng)) for _ in range(3000)]
        sq = []
        for _ in range(1000):
            B = rand_sym(N, rng); sq.append(real_vec(N, B, B))
        r1 = [real_vec(N, rank1(N, rng), rank1(N, rng)) for _ in range(3000)]
        nD, nC, nQ, nL = dims
        print('N =', N, 'coords D,C,Q,L =', dims, 'total', sum(dims))
        print('  span of all pair pieces:', rank(allv), ' D+C+Q =', nD + nC + nQ)
        print('  span of squares e(P^2) (B = B2):', rank(sq))
        print('  span of rank-1 pairs (B = u u^T, B2 = v v^T):', rank(r1))
        dc = [v[:nD] for v in allv]; print('  projection to D:', rank(dc), 'of', nD)
        cq = [v[nD:nD + nC + nQ] for v in r1]; print('  rank-1 pairs projected to C,Q:', rank(cq), 'of', nC + nQ)
