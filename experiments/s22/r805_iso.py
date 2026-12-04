# Round 805: isomorphism types (permutations within legs and of legs) of the sampled supports.
import itertools
sup = [eval(l[:l.rfind(']') + 1]) for l in open('r799_supports.txt').read().splitlines() if l.strip()]
def canon(H):
    best = None
    for lp in itertools.permutations(range(3)):
        H2 = [tuple(x[lp[t]] for t in range(3)) for x in H]
        vals = [sorted(set(x[t] for x in H2)) for t in range(3)]
        for p0 in itertools.permutations(vals[0]):
            m0 = {v: i for i, v in enumerate(p0)}
            for p1 in itertools.permutations(vals[1]):
                m1 = {v: i for i, v in enumerate(p1)}
                # choose third-leg relabeling greedily canonical: try all
                for p2 in itertools.permutations(vals[2]):
                    m2 = {v: i for i, v in enumerate(p2)}
                    c = tuple(sorted((m0[x[0]], m1[x[1]], m2[x[2]]) for x in H2))
                    if best is None or c < best: best = c
    return best
segre = canon([(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)])
types = {}
for k, H in enumerate(sup, 1):
    c = canon(H); types.setdefault(c, []).append(k)
for c, ks in types.items():
    print(len(ks), 'supports', ks, 'SEGRE' if c == segre else '', c, flush=True)
