"""Round 547: hypothesis (A3): support antichain for (lex(x1,x2,x3), x4). Test full partition rank (all 7 types) vs slice cover."""
import itertools, random, sys, time
exec(open('r546_two.py').read().split('\nrng = random')[0])
def A3(T):
    for s in T:
        for t in T:
            if t != s and (t[0], t[1], t[2]) >= (s[0], s[1], s[2]) and t[3] >= s[3]: return False
    return True
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time()
cells = list(itertools.product(range(n), repeat=4)); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 520:
    T = set(); order = cells[:]; rng.shuffle(order)
    for c in order:
        if A3(T | {c}): T.add(c)
    T = set(rng.sample(sorted(T), rng.randint(1, len(T))))
    sc = slice_cover(T, n); hit = None
    if sc > 1:
        for types in itertools.combinations_with_replacement(range(7), sc - 1):
            if ok(T, n, [SPLITS[t] for t in types]): hit = types; break
    done += 1; st[(len(T), sc, hit is None)] = st.get((len(T), sc, hit is None), 0) + 1
    if hit is not None: bad += 1; print('GAP', sc, hit, sorted(T), flush=True)
print(f'A3 n={n}: {done} supports, prk < cover in {bad}; {sorted(st.items())} ({time.time()-t0:.0f}s)')
