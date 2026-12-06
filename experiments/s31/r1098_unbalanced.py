# Round 1098: unbalanced Andreev (truth table T = 2^(k1+k2) on EDGES between two address classes) as a projection of
# K-Clique on N = 2^k1 + 2^k2 + k(2L+1) - k vertices: T can be Theta(N^2) while the parity part kL is O(N).
# A(x, a) = x[b1, b2], b1 = parities of blocks 1..k1, b2 = parities of blocks k1+1..k1+k2.
import itertools, random, sys
import networkx as nx
def build(k1, k2, L, x, a):
    k = k1 + k2; classes = []
    U1 = [('u1', b) for b in itertools.product((0, 1), repeat=k1)]
    U2 = [('u2', b) for b in itertools.product((0, 1), repeat=k2)]
    classes += [U1, U2]
    for i in range(k):
        for j in range(L + 1):
            classes.append([('v', i, j, s) for s in ((0,) if j == 0 else (0, 1))])
    V = [v for c in classes for v in c]; cls = {v: ci for ci, c in enumerate(classes) for v in c}
    G = nx.Graph(); G.add_nodes_from(V)
    def edge(p, q):
        if cls[p] == cls[q]: return False
        if p[0] in ('u1', 'u2') and q[0] in ('u1', 'u2'):
            u1, u2 = (p, q) if p[0] == 'u1' else (q, p)
            return bool(x[u1[1]][u2[1]])
        if p[0] in ('u1', 'u2') or q[0] in ('u1', 'u2'):
            u, v = (p, q) if p[0] in ('u1', 'u2') else (q, p)
            _, i, j, s = v
            if j != L: return True
            if u[0] == 'u1' and i < k1: return s == u[1][i]
            if u[0] == 'u2' and i >= k1: return s == u[1][i - k1]
            return True
        _, i, j, s = p; _, i2, j2, t = q
        if i == i2 and abs(j - j2) == 1:
            if j > j2: (j, s), (j2, t) = (j2, t), (j, s)
            return t == s ^ a[i][j2 - 1]
        return True
    for p, q in itertools.combinations(V, 2):
        if edge(p, q): G.add_edge(p, q)
    return G, len(classes), len(V)
def A(k1, k2, x, a):
    b1 = tuple(sum(a[i]) % 2 for i in range(k1)); b2 = tuple(sum(a[i]) % 2 for i in range(k1, k1 + k2))
    return x[b1][b2]
def run(k1, k2, L, samples=None, seed=1):
    rnd = random.Random(seed)
    B1 = list(itertools.product((0, 1), repeat=k1)); B2 = list(itertools.product((0, 1), repeat=k2))
    T = len(B1) * len(B2); k = k1 + k2; nin = T + k * L
    def inputs():
        if samples is None:
            for bits in itertools.product((0, 1), repeat=nin): yield bits
        else:
            for _ in range(samples): yield tuple(rnd.randint(0, 1) for _ in range(nin))
    bad = tot = 0
    for bits in inputs():
        xs = bits[:T]; x = {b1: {b2: xs[i * len(B2) + j] for j, b2 in enumerate(B2)} for i, b1 in enumerate(B1)}
        fl = bits[T:]; a = [fl[i * L:(i + 1) * L] for i in range(k)]
        G, K, NV = build(k1, k2, L, x, a)
        w = max(len(c) for c in nx.find_cliques(G))
        bad += ((w >= K) != bool(A(k1, k2, x, a))); tot += 1
    return f"k1={k1} k2={k2} L={L}: T={T}, parity part={k*L}, N={NV}, K={K}, inputs={'all ' if samples is None else 'random '}{tot}, mismatches={bad}"
if __name__ == '__main__':
    out = []
    for args, smp in [((1, 1, 1), None), ((1, 1, 2), None), ((2, 1, 1), None), ((2, 2, 1), 3000), ((2, 2, 2), 2000), ((3, 3, 1), 600)]:
        out.append(run(*args, samples=smp)); print(out[-1], flush=True)
    open('r1098_out.txt', 'w').write("\n".join(out) + "\n")
