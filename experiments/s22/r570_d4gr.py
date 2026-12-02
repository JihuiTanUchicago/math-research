"""Round 570: geometric rank of R101-type 4-tensors (4-coloured graph, two private vertices per edge) versus VC(G).
Z = {(x1,x2,x3): T(x1,x2,x3,.) = 0}; dim estimated from exact counts over F_p (p = 5, 7, 11)."""
import itertools, random, sys, math
def vc(edges, verts):
    for k in range(len(verts) + 1):
        for C in itertools.combinations(verts, k):
            s = set(C)
            if all(u in s or v in s for u, v in edges): return k
rng = random.Random(int(sys.argv[1])); res = []
for t in range(int(sys.argv[2])):
    V = [(c, 0) for c in range(4)]
    E = [(u, v) for u, v in itertools.combinations(V, 2) if rng.random() < 0.5]
    if not E: continue
    coords = [[], [], [], []]; cells = []
    for (u, v) in E:
        e = []
        for c in range(4):
            if u[0] == c: e.append(('v', u))
            elif v[0] == c: e.append(('v', v))
            else: e.append(('p', u, v, c))
        for c in range(4):
            if e[c] not in coords[c]: coords[c].append(e[c])
        cells.append(tuple(e))
    nvars = sum(len(coords[c]) for c in range(3))
    if nvars > 6: continue
    def count(p):
        idx = [(c, k) for c in range(3) for k in coords[c]]; tot = 0
        lastz = coords[3]
        for vals in itertools.product(range(p), repeat=len(idx)):
            val = dict(zip(idx, vals))
            ok = True
            for z in lastz:
                s = sum(val[(0, e[0])] * val[(1, e[1])] * val[(2, e[2])] for e in cells if e[3] == z) % p
                if s: ok = False; break
            tot += ok
        return tot
    ps = [5, 7, 11]; xs = [math.log(p) for p in ps]; ys = [math.log(count(p)) for p in ps]
    mx, my = sum(xs) / 3, sum(ys) / 3; slope = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
    gr = nvars - slope; v = vc(E, V); res.append((v, gr))
    print(f'|E|={len(E)} vars={nvars} VC={v} GR~{gr:.2f}', flush=True)
print('max dev', max(abs(a - b) for a, b in res) if res else None)
