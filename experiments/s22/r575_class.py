"""Round 575: R107 check. Random 3-partite 3-uniform hypergraphs where every edge has a private vertex or lies in a matching M,
random nonzero coefficients; GR estimated from exact counts |Z(F_p)| (p = 5, 7, 11) versus VC(H)."""
import itertools, random, sys, math
def vc(E, V):
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            s = set(C)
            if all(any(x in s for x in e) for e in E): return k
rng = random.Random(int(sys.argv[1])); res = []
for t in range(int(sys.argv[2])):
    base = [[('b', c, i) for i in range(2)] for c in range(3)]
    E = []; used = set()
    # one matching edge
    if rng.random() < 0.8:
        e = tuple(base[c][0] for c in range(3)); E.append(e); used.update(e)
    for _ in range(rng.randint(1, 3)):
        k = rng.randrange(3); e = [None] * 3
        for c in range(3):
            e[c] = ('p', len(E), c) if c == k else rng.choice(base[c])
        E.append(tuple(e))
    V = sorted({x for e in E for x in e})
    xs = sorted({e[0] for e in E}); ys = sorted({e[1] for e in E}); zs = sorted({e[2] for e in E})
    if len(xs) + len(ys) > 6: continue
    coef = {e: rng.randint(1, 4) for e in E}
    def count(p):
        tot = 0
        for xv in itertools.product(range(p), repeat=len(xs)):
            X = dict(zip(xs, xv))
            for yv in itertools.product(range(p), repeat=len(ys)):
                Y = dict(zip(ys, yv))
                if all(sum(coef[e] * X[e[0]] * Y[e[1]] for e in E if e[2] == z) % p == 0 for z in zs): tot += 1
        return tot
    ps = [5, 7, 11]; lx = [math.log(p) for p in ps]; ly = [math.log(count(p)) for p in ps]
    mx, my = sum(lx) / 3, sum(ly) / 3; sl = sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
    g = len(xs) + len(ys) - sl; v = vc(E, V); res.append((v, g))
    print(f'|E|={len(E)} coords={len(xs)+len(ys)} VC={v} GR~{g:.2f}', flush=True)
print('max dev', max(abs(a - b) for a, b in res))
