"""Round 1661 (R702): uniform completion rule, exact check at N = 4 and N = 5.
Rule REAL(S): distinct entries S[abcd]; C_abc = S[aabc] + S[abbc] + S[abcc]; Q_ab = S[aabb]; L_a = 0.
Generators: G1 = e(q1 q2 / 2), G2 = e(qt W / 4), G3 = e(W1 W2 / 8), G4 = e((2 qt1 + W1)(2 qt2 + W2) / 8) (degree-4 pair product of two mixed P = q/2 + W/4, equal to G1 G2 G2b G3)
Control: G5 = e((2 qt1 + W1)(2 qt2 + W2) / 16) has degree 5 and is expected to FAIL (wrong normalization).."""
import itertools, random
import r1661_pairint as P

def check(N, trials, seed):
    P.N = N
    rng = random.Random(seed); bad = 0; tot = 0
    pairs = list(itertools.combinations(range(N), 2))
    alt = lambda a: [[(a[(min(i, j), max(i, j))] & 1) if i != j else 0 for j in range(N)] for i in range(N)]
    dia = lambda w: [[(w[i] & 1) if i == j else 0 for j in range(N)] for i in range(N)]
    add = lambda X, Y: [[X[i][j] ^ Y[i][j] for j in range(N)] for i in range(N)]
    for t in range(trials):
        kind = t % 4
        a1 = {p: rng.randrange(8) for p in pairs}; a2 = {p: rng.randrange(8) for p in pairs}
        w1 = [rng.randrange(16) for _ in range(N)]; w2 = [rng.randrange(16) for _ in range(N)]
        if kind == 0: val = lambda y: P.qt(y, a1) * P.qt(y, a2) / 2; B, B2 = alt(a1), alt(a2)
        elif kind == 1: val = lambda y: P.qt(y, a1) * P.lin(y, w1) / 4; B, B2 = alt(a1), dia(w1)
        elif kind == 2: val = lambda y: P.lin(y, w1) * P.lin(y, w2) / 8; B, B2 = dia(w1), dia(w2)
        else:
            val = lambda y: (2 * P.qt(y, a1) + P.lin(y, w1)) * (2 * P.qt(y, a2) + P.lin(y, w2)) / 8
            B, B2 = add(alt(a1), dia(w1)), add(alt(a2), dia(w2))
        T = P.form_of(val); S = P.Sform(B, B2)
        for idx in itertools.product(range(N), repeat=4):
            s = sorted(idx); k = len(set(idx))
            if k == 4: pred = S[idx]
            elif k == 3:
                a = [v for v in set(idx) if idx.count(v) == 2][0]; b, c = sorted(v for v in set(idx) if v != a)
                pred = S[(a, a, b, c)] ^ S[(b, b, a, c)] ^ S[(c, c, a, b)]
            elif k == 2:
                a, b = sorted(set(idx)); pred = S[(a, a, b, b)]
            else: pred = 0
            tot += 1; bad += (pred != T[idx])
    return bad, tot

if __name__ == '__main__':
    for N, tr in ((4, 40), (5, 16)):
        print('N =', N, 'mismatches / entries:', check(N, tr, 1661 + N))
