"""Round 1657 (R698): proof checks for C1491 (integration lemma) with O(r^2) blocks of degree <= 2.
(1) Linear change of variables: for F a non-classical cubic phase and A invertible over F2, G(u) = F(A u) is a
    non-classical cubic phase with T_G(h,g,k) = T_F(Ah, Ag, Ak). Exact, N = 4.
(2) Balanced = basis-free: T symmetric with T(x,x,y) = T(y,y,x) for all x, y iff T[e][e][f] = T[f][f][e]. Exact, N = 4.
(3) Structure: if a balanced T on F2^N vanishes on V x V x V, V = {u : u_1 = .. = u_s = 0}, then the R696 phase F''
    with T_F'' = T is a function of the blocks u_a (a <= s), l_ab(v) = sum_c T[a][b][c] v_c (a < b <= s, classical),
    q_a(v) = sum_(b<c) T[a][b][c] v_b v_c (classical quadratics), W_a(v) = sum_f T[a][a][f] v_f mod 4: F''(x) = F''(y)
    whenever all block values agree. Exact, N = 5, s = 1, 2."""
import itertools, math, cmath, random, sys
sys.path.insert(0, '.')
from r1652_mixed import phase, Tf, tval

def rank_rows(rows):
    basis = []
    for v in rows:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def apply(Acols, u, N):
    x = 0
    for i in range(N):
        if u >> i & 1: x ^= Acols[i]
    return x

def third(F, N, h, g, k):
    d = 1
    for eps in range(8):
        y = 0
        if eps & 1: y ^= h
        if eps & 2: y ^= g
        if eps & 4: y ^= k
        d *= F[y] if bin(eps).count('1') % 2 == 0 else F[y].conjugate()
    return 0 if abs(d - 1) < 1e-9 else 1

def _main():
    rng = random.Random(1657); bad = [0, 0, 0]
    N = 4
    for t in range(6):
        C = set(m for m in itertools.combinations(range(N), 3) if rng.random() < 0.5)
        Q = {p: rng.randrange(4) for p in itertools.combinations(range(N), 2)}
        L = [rng.randrange(8) for _ in range(N)]
        F = [phase(C, Q, L, x, N) for x in range(1 << N)]
        T = Tf(C, Q, L, N)
        while True:
            Acols = [rng.randrange(1, 1 << N) for _ in range(N)]
            if rank_rows(Acols) == N: break
        G = [F[apply(Acols, u, N)] for u in range(1 << N)]
        for h, g, k in itertools.product(range(1 << N), repeat=3):
            if third(G, N, h, g, k) != tval(T, apply(Acols, h, N), apply(Acols, g, N), apply(Acols, k, N), list(range(N))): bad[0] += 1
        for x in range(1 << N):
            for y in range(1 << N):
                if tval(T, x, x, y, list(range(N))) != tval(T, y, y, x, list(range(N))): bad[1] += 1
    N = 5
    for t in range(10):
        s = 1 + t % 2
        T = {}
        for a, b, c in itertools.product(range(N), repeat=3): T[(a, b, c)] = 0
        for m in itertools.combinations(range(N), 3):
            if min(m) < s and rng.random() < 0.5:
                for p in itertools.permutations(m): T[p] = 1
        for e, f in itertools.combinations(range(N), 2):
            if min(e, f) < s and rng.random() < 0.5:
                for p in set(itertools.permutations((e, e, f))) | set(itertools.permutations((f, f, e))): T[p] = 1
        for e in range(s):
            T[(e, e, e)] = rng.randrange(2)
        C = set(m for m in itertools.combinations(range(N), 3) if T[m])
        Q = {(e, f): T[(e, e, f)] for e, f in itertools.combinations(range(N), 2)}
        L = [T[(e, e, e)] for e in range(N)]
        F = [phase(C, Q, L, x, N) for x in range(1 << N)]
        def blocks(x):
            u = tuple(x >> a & 1 for a in range(s))
            v = [x >> c & 1 for c in range(N)]
            lab = tuple(sum(T[(a, b, c)] * v[c] for c in range(s, N)) % 2 for a, b in itertools.combinations(range(s), 2))
            qa = tuple(sum(T[(a, b, c)] * v[b] * v[c] for b, c in itertools.combinations(range(s, N), 2)) % 2 for a in range(s))
            Wa = tuple(sum(T[(a, a, f)] * v[f] for f in range(s, N)) % 4 for a in range(s))
            return (u, lab, qa, Wa)
        seen = {}
        for x in range(1 << N):
            key = blocks(x)
            if key in seen and abs(seen[key] - F[x]) > 1e-9: bad[2] += 1
            seen.setdefault(key, F[x])
    print('(1) change-of-variables failures', bad[0], '(2) balanced basis-free failures', bad[1], '(3) structure failures', bad[2])

if __name__ == '__main__':
    _main()
