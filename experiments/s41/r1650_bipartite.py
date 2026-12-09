"""Round 1650 (F352, R691): arank(T_Q) versus nu(G), tau(G) and rank_F2(A) (A = adjacency of the odd graph G).
(a) complete bipartite G = K_(a,a) (Q = W_L W_R mod 4): arank bounded while nu = a grows (F352);
(b) arank(T_Q) <= 3 rank_F2(A) (proof: A = sum of rank(A)/2 symmetric pieces u v^T + v u^T, each giving slice rank <= 3);
(c) ratio arank / rank_F2(A) over stars, matchings, cliques, cycles, paths, complete bipartite, random graphs, N <= 8;
(d) the sub-box bound arank(T_Q) >= log2(4/3) rank_F2(A[W, U]) for disjoint U, W (X = Y = U, Z = W), exact."""
import itertools, math, random, sys
sys.path.insert(0, '.')
from r1649_graphrank import bias_G, nu_tau, rank_rows

def adjm(edges, N):
    adj = [0] * N
    for e, f in edges: adj[e] |= 1 << f; adj[f] |= 1 << e
    return adj

def _main():
    rng = random.Random(1650); rows = []; badb = 0; badd = 0
    fam = []
    for a in (1, 2, 3, 4):
        fam.append(('K_(a,a)', 2 * a, [(i, a + j) for i in range(a) for j in range(a)]))
    for N in (4, 6, 8):
        fam.append(('star', N, [(0, j) for j in range(1, N)]))
        fam.append(('matching', N, [(2 * i, 2 * i + 1) for i in range(N // 2)]))
        fam.append(('clique', N, list(itertools.combinations(range(N), 2))))
        fam.append(('cycle', N, [(i, (i + 1) % N) for i in range(N)]))
        fam.append(('path', N, [(i, i + 1) for i in range(N - 1)]))
        for t in range(3):
            fam.append(('random', N, [e for e in itertools.combinations(range(N), 2) if rng.random() < 0.5]))
    for name, N, edges in fam:
        if not edges: continue
        adj = adjm(edges, N); b = bias_G(adj, N); ark = -math.log2(b)
        rk = rank_rows(adj); nu, tau = nu_tau(edges, N)
        if ark > 3 * rk + 1e-9: badb += 1
        best = 0
        for lab in itertools.product((0, 1, 2), repeat=N):
            U = [i for i in range(N) if lab[i] == 1]; W = [i for i in range(N) if lab[i] == 2]
            sub = [sum(((adj[w] >> u) & 1) << j for j, u in enumerate(U)) for w in W]
            best = max(best, rank_rows(sub))
        if ark < math.log2(4 / 3) * best - 1e-9: badd += 1
        rows.append((name, N, nu, tau, rk, best, round(ark, 3), round(ark / rk, 3)))
    for r in rows: print('%-9s N %d nu %d tau %d rankA %d max offblock rank %d arank %.3f arank/rankA %.3f' % r)
    print('(b) arank <= 3 rank A failures', badb, '; (d) sub-box bound failures', badd)
    print('min arank/rankA %.3f max %.3f' % (min(r[7] for r in rows), max(r[7] for r in rows)))

if __name__ == '__main__':
    _main()
