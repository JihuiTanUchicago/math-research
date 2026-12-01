"""Round 536e: two product blocks on different 2|2 splits (expected prk 2, U1 possibly > 2), and random NON-antichain supports: prk vs U1."""
import itertools, random, sys, time
exec(open('r536_mixed.py').read().split('\nrng = random')[0])
n = 4
B1 = {(a, b, 1-a, 1-b) for a in range(2) for b in range(2)}            # 13|24 product
B2 = {(2+a, 3-a, 2+b, 3-b) for a in range(2) for b in range(2)}        # 12|34 product
for name, T in [('two blocks', B1 | B2)]:
    sc = slice_cover(T, n); p, ty = prk_bounded(T, n, sc); print(f'{name}: antichain {antichain(T)} cover {sc} prk {p} types {ty} U1 {U1(T, n, sc)}', flush=True)
rng = random.Random(int(sys.argv[1])); m = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); bad = done = 0
cells = list(itertools.product(range(m), repeat=4))
while done < trials and time.time() - t0 < 400:
    T = set(rng.sample(cells, rng.randint(2, 3 * m))); sc = slice_cover(T, m); p, ty = prk_bounded(T, m, sc); u = U1(T, m, sc); done += 1
    if p != u: bad += 1; print(f'non-antichain: prk {p} U1 {u} cover {sc} types {ty} T={sorted(T)}', flush=True)
print(f'non-antichain m={m}: {done} instances, prk != U1 in {bad} ({time.time()-t0:.0f}s)')
