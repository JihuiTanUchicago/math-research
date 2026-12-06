# Round 1101: regular half-density version of the unbalanced Andreev projection (R245/R246 under the pequalnp promise).
# G = Lemma 5 graph (two address classes, truth table on U1-U2 edges), padded with isolated dummies to N0 = 0 mod s;
# H = make_H(G, V, s) from r1096 (signed lift, w, Z, Z' = disjoint K_s, (t-s+1)-regular circulant between). Claim:
# omega(H) >= K + s iff A = 1, with s = 3 (proof in the notes needs K >= 7).
import itertools, random, sys
import networkx as nx
sys.path.insert(0, '.')
from r1098_unbalanced import build, A
from r1096_weightedZ import make_H
def run(k1, k2, L, s, samples, seed=5):
    rnd = random.Random(seed)
    B1 = list(itertools.product((0, 1), repeat=k1)); B2 = list(itertools.product((0, 1), repeat=k2))
    T = len(B1) * len(B2); k = k1 + k2; nin = T + k * L
    allin = samples is None
    gen = itertools.product((0, 1), repeat=nin) if allin else (tuple(rnd.randint(0, 1) for _ in range(nin)) for _ in range(samples))
    res = {0: set(), 1: set()}; degbad = 0; tot = 0
    for bits in gen:
        xs = bits[:T]; x = {b1: {b2: xs[i * len(B2) + j] for j, b2 in enumerate(B2)} for i, b1 in enumerate(B1)}
        fl = bits[T:]; a = [fl[i * L:(i + 1) * L] for i in range(k)]
        G, K, NV = build(k1, k2, L, x, a)
        V = sorted(G.nodes, key=str); d = 0
        while len(V) % s: G.add_node(('dummy', d)); V.append(('dummy', d)); d += 1
        H = make_H(G, V, s); N = H.number_of_nodes()
        degbad += any(dd != (N - 1) // 2 for _, dd in H.degree())
        res[A(k1, k2, x, a)].add(max(len(c) for c in nx.find_cliques(H))); tot += 1
    sep = (max(res[0], default=-1) < K + s) and (min(res[1], default=10**9) >= K + s)
    return f"k1={k1} k2={k2} L={L} s={s}: N={N}, K={K}, K+s={K+s}, inputs={'all ' if allin else 'random '}{tot}, degree violations={degbad}, omega A=0: {sorted(res[0])}, A=1: {sorted(res[1])}, separates at K+s: {sep}"
if __name__ == '__main__':
    out = []
    for args, smp in [((1, 1, 1, 3), None), ((1, 1, 2, 3), None), ((2, 1, 1, 3), 400), ((2, 2, 1, 3), 300), ((1, 1, 2, 2), None)]:
        out.append(run(*args, smp)); print(out[-1], flush=True)
    open('r1101_out.txt', 'w').write("\n".join(out) + "\n")
