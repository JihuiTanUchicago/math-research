"""Round 536c: does a gap prk < slice cover on antichain supports only occur when some 2|2 flattening has F2-rank < slice cover?
Records (cover, prk, flattening ranks) for random antichain supports and product-derived supports."""
import itertools, random, sys, time
exec(open('r536_rf.py').read().split('\nrng = random')[0])
def f2rank(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]; r = 0
    while rows:
        p = max(rows)
        if p == 0: break
        rows.remove(p); hb = p.bit_length() - 1
        rows = [x ^ p if x >> hb & 1 else x for x in rows]; r += 1
    return r
def flat(T, n, S1, S2):
    R = list(itertools.product(range(n), repeat=2))
    return f2rank([[1 if tuple(sorted(zip(S1 + S2, r + c)))  and tuple(v for _, v in sorted(zip(S1 + S2, r + c))) in T else 0 for c in R] for r in R])
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3])
cells = list(itertools.product(range(n), repeat=4)); t0 = time.time(); done = gaps = viol = 0
while done < trials and time.time() - t0 < 520:
    if rng.random() < 0.5:
        P = [(a, b, n-1-a, n-1-b) for a in range(n) for b in range(n)]
        T = set(rng.sample(P, rng.randint(2, len(P))))
        for c in rng.sample(cells, 2):
            if antichain(T | {c}): T.add(c)
    else:
        T = set(); order = cells[:]; rng.shuffle(order); size = rng.randint(3, 3 * n)
        for c in order:
            if len(T) >= size: break
            if antichain(T | {c}): T.add(c)
    sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); fr = [flat(T, n, *S) for S in PAIRS]; done += 1
    if p < sc:
        gaps += 1
        if min(fr) >= sc: viol += 1; print(f'GAP with all flattenings >= cover: cover {sc} prk {p} types {ty} flat {fr} T={sorted(T)}', flush=True)
print(f'n={n}: instances {done}, gaps {gaps}, gaps with min flattening >= cover {viol} ({time.time()-t0:.0f}s)')
