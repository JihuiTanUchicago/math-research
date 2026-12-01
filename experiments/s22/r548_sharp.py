"""Round 548: sharpness of R097 hypotheses (d = 4, exact F2 SAT, prk vs slice cover).
mode noinj: (x1,x2,x3)-projection an antichain but NOT injective (several x4 per triple).
mode inj_supp: projection injective, support antichain in [n]^4, projection NOT an antichain."""
import itertools, random, sys, time
exec(open('r547_proj.py').read().split('\nrng = random')[0])
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); mode = sys.argv[4]; t0 = time.time()
trip = list(itertools.product(range(n), repeat=3)); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 500:
    if mode == 'noinj':
        P = []; order = trip[:]; rng.shuffle(order)
        for p in order:
            if len(P) >= rng.randint(2, 2 * n): break
            if anti3(P + [p]): P.append(p)
        T = set()
        for p in P:
            for d in rng.sample(range(n), rng.randint(1, n)): T.add(p + (d,))
        if len({t[:3] for t in T}) == len(T): continue
    else:
        T = set(); order = list(itertools.product(range(n), repeat=4)); rng.shuffle(order); size = rng.randint(3, 3 * n)
        for c in order:
            if len(T) >= size: break
            U = T | {c}
            if len({t[:3] for t in U}) == len(U) and antichain(U): T = U
        if anti3([t[:3] for t in T]): continue
    sc = slice_cover(T, n); hit = None
    if sc > 1:
        for types in itertools.combinations_with_replacement(range(7), sc - 1):
            if ok(T, n, [SPLITS[t] for t in types]): hit = types; break
    done += 1; st[(sc, hit is None)] = st.get((sc, hit is None), 0) + 1
    if hit is not None:
        bad += 1
        if bad <= 3: print('GAP', mode, sc, hit, sorted(T), flush=True)
print(f'mode {mode} n={n}: {done} supports, prk < cover in {bad}; {sorted(st.items())} ({time.time()-t0:.0f}s)')
