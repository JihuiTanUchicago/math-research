# Round 1097: edge-partitioned projection of IP_m(x, y) = sum_i x_i y_i mod 2 into K-Clique.
# Classes: V_i = {v(i,s)} (i = 0..m; V_0 = {v(0,0)}, V_m = {v(m,1)}), M_i = {mid(i,s,c)} (i = 0..m-1, s, c in {0,1}).
# Edges: v(i,s) - mid(i,s',c): literal [x_i = c] if s' = s, else 0  (Alice: x only)
#        mid(i,s,c) - v(i+1,t): c = 0: [t = s]; c = 1: literal [t = s xor y_i]  (Bob: y only)
#        all other pairs across classes: 1; inside a class: 0.   K = number of classes = 2m + 1.
import itertools, sys
import networkx as nx
sys.path.insert(0, '.')
def build(m, x, y):
    classes = []
    for i in range(m + 1):
        classes.append([('v', i, s) for s in ((0,) if i == 0 else (1,) if i == m else (0, 1))])
        if i < m: classes.append([('mid', i, s, c) for s in (0, 1) for c in (0, 1)])
    V = [v for c in classes for v in c]; cls = {v: ci for ci, c in enumerate(classes) for v in c}
    G = nx.Graph(); G.add_nodes_from(V); owner = {}
    for p, q in itertools.combinations(V, 2):
        if cls[p] == cls[q]: continue
        a, b = sorted((p, q), key=lambda u: (u[1], 0 if u[0] == 'v' else 1))
        e = True
        if a[0] == 'v' and b[0] == 'mid' and a[1] == b[1]:
            e = (a[2] == b[2]) and (x[a[1]] == b[3]); owner[(p, q)] = 'A'
        elif a[0] == 'mid' and b[0] == 'v' and b[1] == a[1] + 1:
            i, s, c = a[1], a[2], a[3]; t = b[2]
            e = (t == s) if c == 0 else (t == s ^ y[i]); owner[(p, q)] = 'B'
        if e: G.add_edge(p, q)
    return G, len(classes), len(V)
def main():
    out = []
    for m in range(1, 5):
        bad = 0
        for x in itertools.product((0, 1), repeat=m):
            for y in itertools.product((0, 1), repeat=m):
                G, K, NV = build(m, x, y)
                w = max(len(c) for c in nx.find_cliques(G))
                bad += ((w >= K) != (sum(a * b for a, b in zip(x, y)) % 2 == 1))
        out.append(f"m={m}: N={NV}, K={K}, inputs={4**m}, mismatches={bad}"); print(out[-1], flush=True)
    # regularised version (R242 padding, s = 2)
    from r1096_weightedZ import make_H
    for m in (2, 3):
        res = {0: set(), 1: set()}; degbad = 0
        for x in itertools.product((0, 1), repeat=m):
            for y in itertools.product((0, 1), repeat=m):
                G, K, NV = build(m, x, y); V = sorted(G.nodes, key=str)
                if len(V) % 2: G.add_node('dummy'); V = V + ['dummy']
                H = make_H(G, V, 2); N = H.number_of_nodes()
                degbad += any(d != (N - 1) // 2 for _, d in H.degree())
                res[sum(a * b for a, b in zip(x, y)) % 2].add(max(len(c) for c in nx.find_cliques(H)))
        out.append(f"regular m={m}: N={N}, K+2={K+2}, degree violations={degbad}, omega IP=0: {sorted(res[0])}, IP=1: {sorted(res[1])}")
        print(out[-1], flush=True)
    open('r1097_out.txt', 'w').write("\n".join(out) + "\n")
if __name__ == '__main__':
    main()
