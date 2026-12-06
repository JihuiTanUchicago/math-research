# Round 1094: projection of Andreev's function A(x, a) = x_{(par(a_1),...,par(a_k))} into K-Clique.
# Vertex classes (independent sets): address class {u_b : b in {0,1}^k}; for each block i and layer j = 0..L a class
# {v(i,j,s)} (layer 0 only state 0). Edges: v(i,j,s)-v(i,j+1,t) iff t = s xor a_{i,j+1} (a literal);
# u_b - v(i,L,s) iff s = b_i (constant); u_b - v(0,0,0) is the literal x_b; all other cross-class pairs constant 1.
# K = number of classes = 1 + k (L + 1). Check: K-clique exists iff A(x, a) = 1, for all inputs.
import itertools, sys
import networkx as nx
def build(k, L, x, a):
    G = nx.Graph(); classes = []
    U = [('u', b) for b in itertools.product((0, 1), repeat=k)]; classes.append(U)
    for i in range(k):
        for j in range(L + 1):
            classes.append([('v', i, j, s) for s in ((0,) if j == 0 else (0, 1))])
    V = [v for c in classes for v in c]; cls = {v: ci for ci, c in enumerate(classes) for v in c}
    G.add_nodes_from(V)
    def edge(p, q):
        if cls[p] == cls[q]: return False
        if p[0] == 'u' or q[0] == 'u':
            u, v = (p, q) if p[0] == 'u' else (q, p)
            b = u[1]; _, i, j, s = v
            if j == L and s != b[i]: return False
            if (i, j, s) == (0, 0, 0):
                return bool(x[int(''.join(map(str, b)), 2)])
            return True
        _, i, j, s = p; _, i2, j2, t = q
        if i == i2 and abs(j - j2) == 1:
            if j > j2: (j, s), (j2, t) = (j2, t), (j, s)
            return t == s ^ a[i][j2 - 1]
        return True
    for p, q in itertools.combinations(V, 2):
        if edge(p, q): G.add_edge(p, q)
    return G, len(classes), len(V)
def andreev(k, x, a):
    b = tuple(sum(r) % 2 for r in a)
    return x[int(''.join(map(str, b)), 2)]
def _main():
  res = []
  for k, L in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    bad = 0; tot = 0
    for x in itertools.product((0, 1), repeat=2 ** k):
        for flat in itertools.product((0, 1), repeat=k * L):
            a = [flat[i * L:(i + 1) * L] for i in range(k)]
            G, K, NV = build(k, L, x, a)
            has = max(len(c) for c in nx.find_cliques(G)) >= K
            tot += 1; bad += (has != bool(andreev(k, x, a)))
    res.append(f"k={k} L={L}: vertices={NV}, K={K}, inputs checked={tot}, mismatches={bad}")
    print(res[-1], flush=True)
  open('r1094_out.txt', 'w').write("\n".join(res) + "\n")
if __name__ == '__main__':
    _main()
