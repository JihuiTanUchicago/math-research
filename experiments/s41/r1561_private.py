"""Round 1561: R604 PRIVATE-PAIR-RANK exact checks and the C1440 joint distribution.

V(P, S) = E_{h subset S} 2^(-rank M_h[S,S]/2), M_h[u][v] = sum_{g in h} P_guv.
PRIVATE-PAIR-RANK: s disjoint pairs {u_i, v_i} in S with distinct private witnesses
g_i in S - U (g_i u_i v_i in P, and g_i x y not in P for other pairs {x,y} in U)
give V(P, S) <= (3/4)^s.
"""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1560_adversarial import triples, nu_ind, rank_rows

def slices(P, N):
    Ba = [[0] * N for _ in range(N)]
    for m in P:
        v = [i for i in range(N) if m >> i & 1]
        for a in v:
            b, c = [x for x in v if x != a]
            Ba[a][b] ^= 1 << c
            Ba[a][c] ^= 1 << b
    return Ba

def V(P, N, S):
    Ba = slices(P, N)
    Sl = [i for i in range(N) if S >> i & 1]
    tot = 0.0
    for r in range(len(Sl) + 1):
        for hs in itertools.combinations(Sl, r):
            rows = []
            for u in Sl:
                x = 0
                for g in hs:
                    x ^= Ba[g][u]
                rows.append(x & S)
            tot += 2.0 ** (-rank_rows(rows) / 2)
    return tot / 2 ** len(Sl)

def ubias(P, N):
    s = 0
    for x in range(1 << N):
        par = 0
        for m in P:
            if x & m == m:
                par ^= 1
        s += 1 - 2 * par
    return s / 2 ** N

def private_pairs(P, N, S, rng, tries=30):
    Pset = set(P)
    best = 0
    L = [m for m in P if m & ~S == 0]
    for _ in range(tries):
        rng.shuffle(L)
        pairs, wit, U, used = [], [], 0, 0
        for m in L:
            if m & used:
                continue
            v = [i for i in range(N) if m >> i & 1]
            rng.shuffle(v)
            g, u, w = v
            U2 = U | (1 << u) | (1 << w)
            cand = pairs + [(u, w)]
            wit2 = wit + [g]
            ok = all(not (U2 >> gg & 1) for gg in wit2)
            if ok:
                Ul = [i for i in range(N) if U2 >> i & 1]
                for gg, (a, b) in zip(wit2, cand):
                    for x, y in itertools.combinations(Ul, 2):
                        if {x, y} != {a, b} and ((1 << gg) | (1 << x) | (1 << y)) in Pset:
                            ok = False; break
                    if not ok:
                        break
            if ok:
                pairs, wit, U, used = cand, wit2, U2, used | m
        best = max(best, len(pairs))
    return best

def _main():
    rng = random.Random(1561)
    full = lambda N: (1 << N) - 1
    print('Part 1: pendant family P = T(U) + sum g_i u_i v_i (T random dense on U)')
    for s in (3, 4):
        N = 3 * s
        U = list(range(2 * s))
        for rep in range(3):
            T = [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(U, 3) if rng.random() < 0.5]
            P = T + [(1 << (2 * s + i)) | (1 << (2 * i)) | (1 << (2 * i + 1)) for i in range(s)]
            v = V(P, N, full(N)); b = ubias(P, N)
            print(' s=%d nu_ind=%d V=%.4f (3/4)^s=%.4f bias^2=%.4f ok=%s' % (s, nu_ind(P, 9), v, 0.75 ** s, b * b, v <= 0.75 ** s + 1e-12 and b * b <= v + 1e-12))
    print('Part 2: random cubics, greedy private pairs s vs V (S = all)')
    bad = 0
    for N in (7, 8, 9):
        T = triples(N)
        for dens in (0.05, 0.1, 0.2, 0.4):
            for _ in range(5):
                P = [m for m in T if rng.random() < dens]
                if not P:
                    continue
                s = private_pairs(P, N, full(N), rng)
                v = V(P, N, full(N))
                if v > 0.75 ** s + 1e-12:
                    bad += 1; print('FAIL', N, dens, s, v)
    print(' PRIVATE-PAIR-RANK failures:', bad)
    print('Part 3: joint distribution at N = 9, q = 1/2 (exact over S)')
    N = 9; T = triples(N); q = 0.5
    rows = []
    for dens in (0.05, 0.15, 0.3, 0.5):
        for _ in range(3):
            P = [m for m in T if rng.random() < dens]
            EV = 0.0
            for S in range(1 << N):
                k = bin(S).count('1')
                EV += q ** k * (1 - q) ** (N - k) * V(P, N, S)
            rows.append((dens, nu_ind(P, 9), EV))
            print(' dens=%.2f nu_ind=%d E_S V=%.4f' % rows[-1]); sys.stdout.flush()


if __name__ == '__main__':
    _main()
