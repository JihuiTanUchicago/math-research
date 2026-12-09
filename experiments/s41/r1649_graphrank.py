"""Round 1649 (R690): analytic rank of T_Q in terms of the odd graph G, exact computations.
G = pairs {e, f} with a_ef odd, A its adjacency matrix over F2 (on the N coordinates).
(a) bias(T_Q) = P_(h,g)(A(h*g) + h*(Ag) + g*(Ah) = 0), * = coordinatewise product (checked against the general
    trilinear bias of r1648 for N = 4, 5);
(b) arank(T_Q) <= 3 tau(G) (tau = vertex cover number; proof: every term contains a coordinate of the cover);
(c) arank(T_Q) versus nu(G) (matching number) for stars, matchings, cliques, paths, cycles and random graphs,
    N <= 9: the ratio arank/nu (conjecture C1488: arank >= c nu);
(d) degree-2 non-classical phases: abs(E_x i^(L(x)) (-1)^(B(x)))^2 <= 2^(-rank_F2(A_B + diag(c mod 2))) for
    L = sum c_e x_e (integers), B a classical quadratic with alternating matrix A_B; exact for N <= 7."""
import itertools, math, random, sys
sys.path.insert(0, '.')

def bias_G(adj, N):
    cnt = 0
    for h in range(1 << N):
        Ah = 0
        for i in range(N):
            if h >> i & 1: Ah ^= adj[i]
        for g in range(1 << N):
            Ag = 0
            for i in range(N):
                if g >> i & 1: Ag ^= adj[i]
            u = h & g; Au = 0
            for i in range(N):
                if u >> i & 1: Au ^= adj[i]
            if (Au ^ (h & Ag) ^ (g & Ah)) == 0: cnt += 1
    return cnt / 4 ** N

def nu_tau(edges, N):
    def mm(es):
        if not es: return 0
        e = es[0]; rest = es[1:]
        best = mm(rest)
        rest2 = [f for f in rest if not (set(f) & set(e))]
        return max(best, 1 + mm(rest2))
    nu = mm(list(edges))
    tau = N
    for r in range(0, N + 1):
        if any(all(e[0] in C or e[1] in C for e in edges) for C in map(set, itertools.combinations(range(N), r))):
            tau = r; break
    return nu, tau

def rank_rows(rows):
    basis = []
    for v in rows:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def _main():
    rng = random.Random(1649)
    from r1648_z4quad import Tform, tval
    bad_a = 0
    for N in (4, 5):
        for _ in range(4):
            a = {(e, f): rng.randrange(4) for e in range(N) for f in range(e + 1, N)}
            adj = [0] * N
            for (e, f), c in a.items():
                if c & 1: adj[e] |= 1 << f; adj[f] |= 1 << e
            T = Tform(a, N)
            bt = sum((-1) ** tval(T, h, g, k, N) for h in range(1 << N) for g in range(1 << N) for k in range(1 << N)) / 8 ** N
            if abs(bt - bias_G(adj, N)) > 1e-12: bad_a += 1
    print('(a) formula versus trilinear bias mismatches', bad_a)
    rows = []; bad_b = 0
    fam = []
    for N in (4, 6, 8):
        fam.append(('star', N, [(0, j) for j in range(1, N)]))
        fam.append(('matching', N, [(2 * i, 2 * i + 1) for i in range(N // 2)]))
        fam.append(('clique', N, list(itertools.combinations(range(N), 2))))
        fam.append(('path', N, [(i, i + 1) for i in range(N - 1)]))
        fam.append(('cycle', N, [(i, (i + 1) % N) for i in range(N)]))
        for t in range(3):
            fam.append(('random', N, [e for e in itertools.combinations(range(N), 2) if rng.random() < 0.4]))
    fam.append(('matching', 9, [(2 * i, 2 * i + 1) for i in range(4)]))
    fam.append(('clique', 9, list(itertools.combinations(range(9), 2))))
    for name, N, edges in fam:
        if not edges: continue
        adj = [0] * N
        for e, f in edges: adj[e] |= 1 << f; adj[f] |= 1 << e
        ark = -math.log2(bias_G(adj, N)); nu, tau = nu_tau(edges, N)
        if ark > 3 * tau + 1e-9: bad_b += 1
        rows.append((name, N, len(edges), nu, tau, round(ark, 3), round(ark / nu, 3)))
    for r in rows: print('%-8s N %d |G| %2d nu %d tau %d arank %.3f arank/nu %.3f' % r)
    print('(b) arank <= 3 tau failures', bad_b, '; (c) min arank/nu %.3f' % min(r[6] for r in rows))
    bad_d = 0
    for N in (3, 5, 7):
        for _ in range(6):
            c = [rng.randrange(4) for _ in range(N)]
            B = [(e, f) for e in range(N) for f in range(e + 1, N) if rng.random() < 0.4]
            s = 0
            for x in range(1 << N):
                L = sum(c[i] for i in range(N) if x >> i & 1)
                bq = sum(1 for e, f in B if x >> e & 1 and x >> f & 1) & 1
                s += (1j) ** L * (-1) ** bq
            val = abs(s / (1 << N)) ** 2
            rows_ = [0] * N
            for e, f in B: rows_[e] ^= 1 << f; rows_[f] ^= 1 << e
            for i in range(N):
                if c[i] & 1: rows_[i] ^= 1 << i
            if val > 2.0 ** (-rank_rows(rows_)) + 1e-12: bad_d += 1
    print('(d) degree-2 non-classical vdC bound failures', bad_d)

if __name__ == '__main__':
    _main()
