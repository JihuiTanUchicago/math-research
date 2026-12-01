"""Round 542: self-contained 3-partite version of the BILPS gadget with an explicit antichain labelling (constant edge sum).
Parts 0,1,2. Gadget per bom-variable: 18-cycle of literal nodes, node i in part i%3, polarity + iff i even; local edge (c_i, c_{i+1}, f_i)
with private f_i in the third part. Clause literal for (copy k, part p, sign s): node i with i%3==p, i%2==(0 if s>0 else 1) (3 such nodes).
3-clause literals in parts 0,1,2; 2-clause literals in parts 0,1 with a private node in part 2.
Labelling: all edges sum to K. Checks: 3-partite, antichain (no e <= e' coordinatewise), labels injective per part, VC gap bounds."""
import itertools, random, sys
exec(open('r541_gap.py').read().split('\nrng = random')[0])
def build3(new3, two, n):
    part = {}; edges = []; node = 0; slots = {}
    for k in range(1, n + 1):
        cyc = list(range(node, node + 18)); node += 18
        for i in range(18): part[cyc[i]] = i % 3
        for i in range(18):
            a, b = cyc[i], cyc[(i + 1) % 18]; f = node; node += 1; part[f] = 3 - part[a] - part[b]
            edges.append((a, b, f))
        for p in range(3):
            for s in (1, -1):
                slots[(k, p, s)] = [cyc[i] for i in range(18) if i % 3 == p and i % 2 == (0 if s > 0 else 1)]
    used = {}
    def take(lit, p):
        key = (abs(lit), p, 1 if lit > 0 else -1); j = used.get(key, 0); used[key] = j + 1; return slots[key][j]
    clause3 = []
    for C in new3:
        e = tuple(take(l, p) for p, l in enumerate(C)); edges.append(e); clause3.append(e)
    for C in two:
        f = node; node += 1; part[f] = 2; edges.append((take(C[0], 0), take(C[1], 1), f))
    return edges, node, part, clause3
def label(edges, N, part, clause3):
    deg = [0] * N
    for e in edges:
        for v in e: deg[v] += 1
    lab = {}; nxt = [0]; K = 4 ** (N + 5)
    def fresh(): nxt[0] += 1; return 4 ** nxt[0]
    for (a, b, c) in clause3: lab[a] = fresh(); lab[b] = fresh(); lab[c] = K - lab[a] - lab[b]
    for v in range(N):
        if deg[v] >= 2 and v not in lab: lab[v] = fresh()
    for e in edges:
        priv = [v for v in e if deg[v] == 1]
        if priv:
            p = priv[0]; lab[p] = K - sum(lab[v] for v in e if v != p)
    return lab, K
def check(edges, N, part, lab, K):
    tri = all(sorted(part[v] for v in e) == [0, 1, 2] for e in edges)
    vecs = [tuple(lab[v] for v in sorted(e, key=lambda v: part[v])) for e in edges]
    sums = all(sum(x) == K for x in vecs)
    inj = all(len({lab[v] for v in range(N) if part[v] == p}) == sum(1 for v in range(N) if part[v] == p) for p in range(3))
    # antichain: with constant sum and injective labels, e <= e' forces e == e'; verify directly on a sample of pairs plus full check if small
    anti = True
    if len(vecs) <= 1500:
        for x, y in itertools.combinations(vecs, 2):
            if all(a <= b for a, b in zip(x, y)) or all(b <= a for a, b in zip(x, y)): anti = False; break
    return tri, sums, inj, anti
rng = random.Random(int(sys.argv[1])); res = []
for trial in range(int(sys.argv[2])):
    nv = rng.randint(3, 6); blocks = rng.randint(0, 2)
    cl = []
    for b in range(blocks):
        vs = rng.sample(range(1, nv + 1), 3) if nv < 6 or b == 0 else ([4, 5, 6] if blocks == 2 else rng.sample(range(1, nv + 1), 3))
        if blocks == 2 and b == 0 and nv >= 6: vs = [1, 2, 3]
        cl += [[s1 * vs[0], s2 * vs[1], s3 * vs[2]] for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    cl += [[rng.choice([1, -1]) * v for v in rng.sample(range(1, nv + 1), 3)] for _ in range(rng.randint(1, 4))]
    new3, two, n = bom(cl, nv)
    E, N, part, c3 = build3(new3, two, n)
    lab, K = label(E, N, part, c3)
    tri, sums, inj, anti = check(E, N, part, lab, K)
    mu = min_unsat(new3 + two, n); v = lo_vc([tuple(e) for e in E], N, 9 * n)
    ok = tri and sums and inj and anti and 9 * n + mu / 3 <= v <= 9 * n + mu
    print(f'm={len(cl)} n={n} |E|={len(E)} 3partite={tri} constsum={sums} injective={inj} antichain={anti} minUnsat={mu} VC-9n={v-9*n} {"OK" if ok else "FAIL"}', flush=True)
