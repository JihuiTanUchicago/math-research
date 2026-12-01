"""Round 536b: search antichain supports (rectangles allowed) for gaps partition rank < slice cover; for each gap report
the largest all-ones combinatorial rectangle a x b across each 2|2 split."""
import itertools, random, sys, time
exec(open('r536_rf.py').read().split('\nrng = random')[0])
def max_rect(T, S1, S2):
    rows = {}
    for c in T: rows.setdefault(tuple(c[i] for i in S1), set()).add(tuple(c[i] for i in S2))
    best = 0; R = list(rows.values())
    for k in range(2, len(R) + 1):
        for C in itertools.combinations(R, k):
            m = len(set.intersection(*C))
            if m >= 2: best = max(best, k * 100 + m)
    return best
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); size = int(sys.argv[4]); mode = sys.argv[5]
cells = list(itertools.product(range(n), repeat=4)); t0 = time.time(); done = gaps = 0
while done < trials and time.time() - t0 < 520:
    if mode == 'prod':  # random sub-support of a product antichain plus noise
        P = [(a, b, n-1-a, n-1-b) for a in range(n) for b in range(n)]
        T = set(rng.sample(P, size))
        for c in rng.sample(cells, 3):
            if antichain(T | {c}): T.add(c)
    else:
        T = set(); order = cells[:]; rng.shuffle(order)
        for c in order:
            if len(T) >= size: break
            if antichain(T | {c}): T.add(c)
    if not antichain(T): continue
    sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); done += 1
    if p < sc:
        gaps += 1
        print(f'GAP n={n} |T|={len(T)} cover {sc} prk {p} types {ty} maxrect(rows*100+cols) {[max_rect(T,*S) for S in PAIRS]} T={sorted(T)}', flush=True)
print(f'mode {mode} n={n} size {size}: done {done} gaps {gaps} ({time.time()-t0:.0f}s)')
