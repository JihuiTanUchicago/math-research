"""Round 544: adversarial search for C543 counterexamples. Pair-injective antichain supports from codes (a,b,a+u b,a+v b) mod p,
taking maximal antichains (greedy, several random orders, prefer large), test only s = cover - 1 (zero terms allowed, so this decides prk < cover)."""
import itertools, random, sys, time
exec(open('r537_pi.py').read().split('\nrng = random')[0])
rng = random.Random(int(sys.argv[1])); p = int(sys.argv[2]); u = int(sys.argv[3]); v = int(sys.argv[4]); trials = int(sys.argv[5]); t0 = time.time()
code = [(a, b, (a + u * b) % p, (a + v * b) % p) for a in range(p) for b in range(p)]
assert pair_inj(set(code)), 'not pair-injective'
gaps = done = 0; st = {}
while done < trials and time.time() - t0 < 520:
    best = set()
    for _ in range(30):
        order = code[:]; rng.shuffle(order); T = set()
        for c in order:
            if antichain(T | {c}): T.add(c)
        if len(T) > len(best): best = T
    sc = slice_cover(best, p)
    hit = None
    for types in itertools.combinations_with_replacement(range(7), sc - 1):
        if ok(best, p, [SPLITS[t] for t in types]): hit = types; break
    done += 1; st[(len(best), sc, hit is not None)] = st.get((len(best), sc, hit is not None), 0) + 1
    if hit: gaps += 1; print('GAP', sc, hit, sorted(best), flush=True)
    print(f'  |T|={len(best)} cover={sc} prk<cover: {hit is not None} ({time.time()-t0:.0f}s)', flush=True)
print(f'p={p} code (a,b,a+{u}b,a+{v}b): {done} maximal antichain supports, gaps {gaps}; {sorted(st.items())}')
