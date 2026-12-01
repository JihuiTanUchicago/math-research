"""Round 537: partition rank vs slice cover on pair-injective antichain supports (any two coordinates determine the cell)."""
import itertools, random, sys, time
exec(open('r536_mixed.py').read().split('\nrng = random')[0])
def pair_inj(T):
    for i, j in itertools.combinations(range(4), 2):
        if len({(c[i], c[j]) for c in T}) < len(T): return False
    return True
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); size = int(sys.argv[4])
cells = list(itertools.product(range(n), repeat=4)); t0 = time.time(); done = gaps = 0; stats = {}
while done < trials and time.time() - t0 < 520:
    T = set(); order = cells[:]; rng.shuffle(order)
    for c in order:
        if len(T) >= size: break
        U = T | {c}
        if antichain(U) and pair_inj(U): T = U
    if len(T) < size: continue
    sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); done += 1
    stats[(len(T), sc, p)] = stats.get((len(T), sc, p), 0) + 1
    if p < sc: gaps += 1; print(f'GAP n={n} cover {sc} prk {p} types {ty} T={sorted(T)}', flush=True)
print(f'n={n} size {size}: {done} instances, gaps {gaps}; (|T|,cover,prk) {sorted(stats.items())} ({time.time()-t0:.0f}s)')
