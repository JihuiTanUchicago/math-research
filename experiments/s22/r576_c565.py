"""Round 576: C565 outside the R107 class. Random antichain supports in [3]^3 where no cell has a private coordinate
(every used index occurs in >= 2 cells), random nonzero coefficients mod p; GR estimated from exact counts over p in (17,19,23)."""
import itertools, random, sys, math
exec(open('r565_gr.py').read().split('\nrng = random')[0])
def countZc(T, coef, n, p):
    tot = 0
    for x in itertools.product(range(p), repeat=n):
        M = [[sum(coef[(a, b, k)] * x[a] for a in range(n) if (a, b, k) in T) % p for k in range(n)] for b in range(n)]
        tot += p ** (n - rank_mod(M, p))
    return tot
rng = random.Random(int(sys.argv[1])); n = 3; res = []; tries = 0
while len(res) < int(sys.argv[2]) and tries < 5000:
    tries += 1
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
    for c in order:
        if rng.random() < 0.7 and anti(P + [c]): P.append(c)
    T = set(P)
    deg = {}
    for c in T:
        for g in range(3): deg[(g, c[g])] = deg.get((g, c[g]), 0) + 1
    if any(v < 2 for v in deg.values()) or len(T) < 3: continue
    coef = {c: rng.randint(1, 16) for c in T}
    ps = [17, 19, 23]; lx = [math.log(p) for p in ps]; ly = [math.log(countZc(T, coef, n, p)) for p in ps]
    mx, my = sum(lx) / 3, sum(ly) / 3; sl = sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)
    g = 2 * n - sl; sc = cover(T, n); res.append((sc, g))
    print(f'T={sorted(T)} cover={sc} GR~{g:.2f}', flush=True)
print('max dev', max(abs(a - b) for a, b in res) if res else None, 'count', len(res))
