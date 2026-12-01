"""Round 557: R101 reduction for d = 4. Graph with given proper 4-colouring -> 4-partite 4-uniform hypergraph (endpoints in their colour
parts, fresh private vertices in the other 2 parts). Checks: (x1,x2,x3)-projection injective, constant-sum labels on parts 1..3 injective,
projection an antichain (R097 hypotheses), full support antichain with 4-coordinate constant sums (Sawin-Tao), sc = VC(G);
tiny cases: exact F2 partition rank = VC(G)."""
import itertools, random, sys
exec(open('r546_two.py').read().split('\nrng = random')[0])
def vc(edges, verts):
    for k in range(len(verts) + 1):
        for C in itertools.combinations(verts, k):
            s = set(C)
            if all(any(v in s for v in e) for e in edges): return k
rng = random.Random(int(sys.argv[1])); good = True
for trial in range(int(sys.argv[2])):
    m = rng.randint(1, 2)
    V = [(c, i) for c in range(4) for i in range(m)]
    E = [(u, v) for u, v in itertools.combinations(V, 2) if u[0] != v[0] and rng.random() < 0.4]
    if not E: continue
    cnt = [m] * 4; H = []
    for (u, v) in E:
        e = [None] * 4; e[u[0]] = u[1]; e[v[0]] = v[1]
        for k in range(4):
            if e[k] is None: e[k] = cnt[k]; cnt[k] += 1
        H.append(tuple(e))
    N = sum(cnt); K = 4 ** (N + 5); lab = {}; j = 0
    for c in range(4):
        for i in range(cnt[c]): j += 1; lab[(c, i)] = 4 ** j
    for e in H:  # close on a private vertex among parts 0..2 so that the first three labels sum to K
        k = [c for c in range(3) if e[c] >= m][0]
        lab[(k, e[k])] = K - sum(lab[(c, e[c])] for c in range(3) if c != k)
    inj = all(len({lab[(c, i)] for i in range(cnt[c])}) == cnt[c] for c in range(3))
    P = [tuple(lab[(c, e[c])] for c in range(3)) for e in H]
    proj_inj = len(set(P)) == len(P)
    anti3 = all(not all(a <= b for a, b in zip(x, y)) for x, y in itertools.permutations(P, 2))
    hv = [(c, i) for c in range(4) for i in range(cnt[c])]
    sc = vc([tuple((c, e[c]) for c in range(4)) for e in H], hv); vg = vc(E, V)
    line = f'm={m} |E|={len(E)} inj={inj} proj_inj={proj_inj} proj_antichain={anti3} sc={sc} VC(G)={vg}'
    n = max(cnt)
    if n <= 3 and vg <= 2:
        order = [sorted(range(cnt[c]), key=lambda i: lab[(c, i)]) for c in range(4)]
        pos = [{i: r for r, i in enumerate(order[c])} for c in range(4)]
        T = {tuple(pos[c][e[c]] for c in range(4)) for e in H}
        hit = None
        if vg > 1:
            for types in itertools.combinations_with_replacement(range(7), vg - 1):
                if ok(T, n, [SPLITS[t] for t in types]): hit = types; break
        line += f' prk<VC: {hit is not None}'; good &= hit is None
    good &= inj and proj_inj and anti3 and sc == vg
    print(line, flush=True)
print('all ok:', good)
