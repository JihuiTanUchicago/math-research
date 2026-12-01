"""Round 555: R100 reduction. 3-partite graph G (parts = colour classes) -> 3-partite 3-uniform hypergraph H with one private vertex per edge
in the third part -> constant-sum labelled antichain tensor. Check: antichain, VC(H) = VC(G); tiny cases: slice rank (exact SAT, F2) = VC."""
import itertools, random, sys
exec(open('r537_copy.py').read().split('\nS3 =')[0])
S3 = [((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]
def vc(edges, verts):
    for k in range(len(verts) + 1):
        for C in itertools.combinations(verts, k):
            s = set(C)
            if all(any(v in s for v in e) for e in edges): return k
rng = random.Random(1); ok_all = True
for trial in range(40):
    m = rng.randint(2, 4)  # vertices per colour class
    V = [(c, i) for c in range(3) for i in range(m)]
    E = [(u, v) for u, v in itertools.combinations(V, 2) if u[0] != v[0] and rng.random() < 0.35]
    if not E: continue
    # hypergraph: coordinates (part 0 index, part 1 index, part 2 index); private vertex gets fresh index in third part
    cnt = [m, m, m]; H = []
    for (u, v) in E:
        k = 3 - u[0] - v[0]; p = cnt[k]; cnt[k] += 1
        e = [None] * 3; e[u[0]] = u[1]; e[v[0]] = v[1]; e[k] = p; H.append(tuple(e))
    # constant-sum labelling: non-private vertices fresh powers of 4, private = K - others
    N = sum(cnt); K = 4 ** (N + 5); lab = {}; j = 0
    for c in range(3):
        for i in range(m): j += 1; lab[(c, i)] = 4 ** j
    for e in H:
        k = [c for c in range(3) if e[c] >= m][0]
        lab[(k, e[k])] = K - sum(lab[(c, e[c])] for c in range(3) if c != k)
    vec = [tuple(lab[(c, e[c])] for c in range(3)) for e in H]
    anti = all(not all(a <= b for a, b in zip(x, y)) for x, y in itertools.permutations(vec, 2))
    inj = all(len({lab[(c, i)] for i in range(cnt[c])}) == cnt[c] for c in range(3))
    hv = [(c, i) for c in range(3) for i in range(cnt[c])]
    vH = vc([tuple((c, e[c]) for c in range(3)) for e in H], hv); vG = vc(E, V)
    line = f'm={m} |E|={len(E)} antichain={anti} injective={inj} VC(H)={vH} VC(G)={vG}'
    if max(cnt) <= 5 and vG <= 3:
        # relabel coordinates by label order to get the tensor on [n]^3 and compute slice rank
        n = max(cnt); order = [sorted(range(cnt[c]), key=lambda i: lab[(c, i)]) for c in range(3)]
        pos = [{i: r for r, i in enumerate(order[c])} for c in range(3)]
        T = {tuple(pos[c][e[c]] for c in range(3)) for e in H}
        sr, _ = rank(T, 3, n, S3, vG + 1); line += f' sr={sr}'
        ok_all &= sr == vG
    ok_all &= anti and inj and vH == vG
    print(line, flush=True)
print('all checks ok:', ok_all)
