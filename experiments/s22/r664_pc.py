# Round 664: 2-subdivisions of cubic graphs K. Gamma = K with every edge replaced by a path of 3 edges
# (two internal non-centre vertices); the centres (original vertices) are pairwise non-adjacent.
# Check: nu_ind(Gamma) = |E(K)| + P(K), P(K) = max_{S indep} |S| - #(acyclic components of K - S),
# and nu_ind(Gamma) = |E| + n/4 iff K has a perfect code (efficient dominating set).
import sys, itertools, random
import networkx as nx, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def gamma(K):
    G = nx.Graph(); cen = list(K.nodes())
    for (u, v) in K.edges():
        a, b = ('s', u, v, 0), ('s', u, v, 1); nx.add_path(G, [u, a, b, v])
    return G, cen

def nuind_ilp(G, cen):
    V = list(G.nodes()); ix = {v: i for i, v in enumerate(V)}; rows = []; lo = []; hi = []
    for (u, v) in G.edges():
        r = np.zeros(len(V)); r[ix[u]] = r[ix[v]] = 1; rows.append(r); lo.append(0); hi.append(1)
    for z in cen:  # x_z - sum_{y in N(z)} x_y >= -2
        r = np.zeros(len(V)); r[ix[z]] = 1
        for y in G[z]: r[ix[y]] -= 1
        rows.append(r); lo.append(-2); hi.append(np.inf)
    res = milp(-np.ones(len(V)), constraints=LinearConstraint(np.array(rows), lo, hi), integrality=np.ones(len(V)), bounds=Bounds(0, 1))
    return round(-res.fun)

def P(K):
    n = K.number_of_nodes(); best = -10**9; nodes = list(K.nodes())
    for mask in range(1 << n):
        S = [nodes[i] for i in range(n) if mask >> i & 1]
        if any(K.has_edge(u, v) for u, v in itertools.combinations(S, 2)): continue
        R = K.subgraph([v for v in nodes if v not in S])
        trees = sum(1 for C in nx.connected_components(R) if R.subgraph(C).number_of_edges() < len(C))
        best = max(best, len(S) - trees)
    return best

def perfect_code(K):
    n = K.number_of_nodes(); nodes = list(K.nodes())
    for S in itertools.combinations(nodes, n // 4) if n % 4 == 0 else []:
        cnt = {v: 0 for v in nodes}
        for s in S:
            for w in list(K[s]) + [s]: cnt[w] += 1
        if all(c == 1 for c in cnt.values()): return True
    return False

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); stats = {}
    for t in range(int(sys.argv[2])):
        n = rng.choice([8, 12, 16]) if len(sys.argv) < 4 else int(sys.argv[3])
        K = nx.random_regular_graph(3, n, seed=rng.randrange(10**9))
        G, cen = gamma(K); nu = nuind_ilp(G, cen); p = P(K); m = K.number_of_edges(); pc = perfect_code(K)
        key = (n, nu == m + p, p == n // 4 and n % 4 == 0, pc); stats[key] = stats.get(key, 0) + 1
        print(n, 'nu_ind', nu, '|E|+P', m + p, 'P', p, 'n/4', n / 4, 'perfect_code', pc, flush=True)
    print('STATS (n, nu==|E|+P, P==n/4, perfect code):', stats)
