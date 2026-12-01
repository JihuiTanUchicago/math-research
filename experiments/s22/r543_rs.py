"""Round 543b: pair-injective supports from Reed-Solomon type codes {(a, b, a+b, a+2b) mod p}: maximal antichain subsets
(greedy in random order), compare prk with slice cover (exact SAT, r535 helpers)."""
import itertools, random, sys, time
exec(open('r537_pi.py').read().split('\nrng = random')[0])
rng = random.Random(int(sys.argv[1])); p = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); gaps = 0; st = {}
code = [(a, b, (a + b) % p, (a + 2 * b) % p) for a in range(p) for b in range(p)]
assert pair_inj(set(code))
done = 0
while done < trials and time.time() - t0 < 520:
    order = code[:]; rng.shuffle(order); T = set()
    for c in order:
        if antichain(T | {c}): T.add(c)
    sz = rng.randint(max(1, len(T) // 2), len(T)); T = set(rng.sample(sorted(T), sz))
    sc = slice_cover(T, p); pr, ty = prk_bounded(T, p, sc); done += 1
    st[(len(T), sc, pr)] = st.get((len(T), sc, pr), 0) + 1
    if pr < sc: gaps += 1; print('GAP', sc, pr, ty, sorted(T), flush=True)
print(f'p={p}: {done} RS-antichain supports, gaps {gaps}; (|T|,cover,prk) {sorted(st.items())} ({time.time()-t0:.0f}s)')
