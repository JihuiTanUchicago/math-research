"""Round 547b: R097 check. Supports Z in [n]^4 whose projection to (x1,x2,x3) is injective and an antichain in [n]^3 (x4 arbitrary).
Claim: prk(T) = slice cover of Z (all 7 term types). Exact SAT over F2, deciding prk <= cover - 1."""
import itertools, random, sys, time
exec(open('r546_two.py').read().split('\nrng = random')[0])
def anti3(P):
    return all(not (p != q and all(a <= b for a, b in zip(p, q))) for p in P for q in P)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time()
trip = list(itertools.product(range(n), repeat=3)); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 520:
    P = []; order = trip[:]; rng.shuffle(order); size = rng.randint(2, 3 * n)
    for p in order:
        if len(P) >= size: break
        if anti3(P + [p]): P.append(p)
    T = {p + (rng.randrange(n),) for p in P}
    sc = slice_cover(T, n); hit = None
    if sc > 1:
        for types in itertools.combinations_with_replacement(range(7), sc - 1):
            if ok(T, n, [SPLITS[t] for t in types]): hit = types; break
    done += 1; st[(sc, hit is None)] = st.get((sc, hit is None), 0) + 1
    if hit is not None: bad += 1; print('GAP', sc, hit, sorted(T), flush=True)
print(f'n={n}: {done} supports with injective antichain (x1,x2,x3)-projection; prk < cover in {bad}; {sorted(st.items())} ({time.time()-t0:.0f}s)')
