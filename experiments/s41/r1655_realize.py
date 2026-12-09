"""Round 1655 (R696): which symmetric trilinear forms are third derivatives of non-classical cubic phases over F2.
Claim: a symmetric trilinear form T on F2^N equals T_F for some F = e(C/2 + Q/4 + L/8) iff T[e][e][f] = T[f][f][e]
for all e != f (call such T balanced). Construction: C = {abc distinct : T[a][b][c] = 1}, Q_ef = T[e][e][f],
L_e = T[e][e][e]. Checks: (1) for random balanced T the constructed F has Delta^3 F = (-1)^T (all h, g, k, x);
(2) T_F is balanced for random F (by the formula of R693 and directly);
(3) the symmetric rank-one form sym(l x B) is balanced iff l_f B_ee = l_e B_ff for all e != f: count how often a
random rank-one piece is unbalanced (obstruction to integrating a symmetric slice decomposition piece by piece)."""
import itertools, random, sys
sys.path.insert(0, '.')
from r1652_mixed import phase, Tf, tval

def balanced_random(N, rng):
    T = {}
    for a, b, c in itertools.product(range(N), repeat=3): T[(a, b, c)] = 0
    for m in itertools.combinations(range(N), 3):
        v = rng.randrange(2)
        for p in itertools.permutations(m): T[p] = v
    for e, f in itertools.combinations(range(N), 2):
        v = rng.randrange(2)
        for p in set(itertools.permutations((e, e, f))) | set(itertools.permutations((f, f, e))): T[p] = v
    for e in range(N): T[(e, e, e)] = rng.randrange(2)
    return T

def _main():
    rng = random.Random(1655); bad1 = bad2 = 0
    for trial in range(8):
        N = rng.choice((3, 4))
        T = balanced_random(N, rng)
        C = set(m for m in itertools.combinations(range(N), 3) if T[m])
        Q = {(e, f): T[(e, e, f)] for e, f in itertools.combinations(range(N), 2)}
        L = [T[(e, e, e)] for e in range(N)]
        F = [phase(C, Q, L, x, N) for x in range(1 << N)]
        for h, g, k in itertools.product(range(1 << N), repeat=3):
            want = (-1) ** tval(T, h, g, k, list(range(N)))
            for x in range(1 << N):
                d = 1
                for eps in range(8):
                    y = x
                    if eps & 1: y ^= h
                    if eps & 2: y ^= g
                    if eps & 4: y ^= k
                    d *= F[y] if bin(eps).count('1') % 2 == 0 else F[y].conjugate()
                if abs(d - want) > 1e-9: bad1 += 1; break
        C2 = set(m for m in itertools.combinations(range(N), 3) if rng.random() < 0.5)
        Q2 = {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}
        T2 = Tf(C2, Q2, [rng.randrange(8) for _ in range(N)], N)
        if any(T2[(e, e, f)] != T2[(f, f, e)] for e in range(N) for f in range(N) if e != f): bad2 += 1
    unbal = 0; tot = 0
    for _ in range(2000):
        N = 5; l = [rng.randrange(2) for _ in range(N)]
        B = [[0] * N for _ in range(N)]
        for e in range(N):
            for f in range(e, N):
                B[e][f] = B[f][e] = rng.randrange(2)
        tot += 1
        if any((l[f] & B[e][e]) != (l[e] & B[f][f]) for e in range(N) for f in range(N) if e != f): unbal += 1
    print('(1) realization failures', bad1, '(2) T_F not balanced', bad2, '(3) unbalanced random rank-one pieces', unbal, 'of', tot)

if __name__ == '__main__':
    _main()
