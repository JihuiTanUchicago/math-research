"""Round 536d: test whether on antichain supports prk(T) = U1(T) := min over slice sets C and splits S of |C| + rank_S(T minus cells covered by C)
(an upper bound: covered cells are removed by |C| slice terms, the rest by a single-split (2,2) decomposition)."""
import itertools, random, sys, time
exec(open('r536_flat.py').read().split('\nrng = random')[0])
def U1(T, n, cap):
    slices = [(i, a) for i in range(4) for a in range(n)]; best = cap
    for k in range(0, cap):
        if k >= best: break
        for C in itertools.combinations(slices, k):
            R = {c for c in T if not any(c[i] == a for i, a in C)}
            v = k + (min(flat(R, n, *S) for S in PAIRS) if R else 0)
            best = min(best, v)
    return best
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3])
cells = list(itertools.product(range(n), repeat=4)); t0 = time.time(); done = eq = 0; stats = {}
while done < trials and time.time() - t0 < 520:
    if rng.random() < 0.6:
        P = [(a, b, n-1-a, n-1-b) for a in range(n) for b in range(n)]
        T = set(rng.sample(P, rng.randint(2, len(P))))
        for c in rng.sample(cells, rng.randint(0, 4)):
            if antichain(T | {c}): T.add(c)
    else:
        T = set(); order = cells[:]; rng.shuffle(order); size = rng.randint(3, 3 * n)
        for c in order:
            if len(T) >= size: break
            if antichain(T | {c}): T.add(c)
    sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); u = U1(T, n, sc); done += 1
    key = (sc, p, u); stats[key] = stats.get(key, 0) + 1
    if p == u: eq += 1
    else: print(f'prk {p} < U1 {u} (cover {sc}) types {ty} T={sorted(T)}', flush=True)
print(f'n={n}: instances {done}, prk == U1 in {eq}; (cover, prk, U1) counts {sorted(stats.items())} ({time.time()-t0:.0f}s)')
