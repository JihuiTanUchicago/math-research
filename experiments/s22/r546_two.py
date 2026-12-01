"""Round 546: two splits {1,2}|{3,4} and {1,3}|{2,4} plus slices (types 0..5). Supports: lex-antichain for (lex(x1,x2),x3,x4) and
for (lex(x1,x3),x2,x4); mode 'inj' additionally requires injective (1,3) and (2,4) projections. Compare restricted rank with cover."""
import itertools, random, sys, time
exec(open('r545_one.py').read().split('\nrng = random')[0])
def lexA(T, i, j, k, l):
    for s in T:
        for t in T:
            if t != s and (t[i], t[j]) >= (s[i], s[j]) and t[k] >= s[k] and t[l] >= s[l]: return False
    return True
def injp(T, i, j): return len({(c[i], c[j]) for c in T}) == len(T)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); mode = sys.argv[4]; t0 = time.time()
cells = list(itertools.product(range(n), repeat=4)); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 520:
    T = set(); order = cells[:]; rng.shuffle(order); size = rng.randint(3, 2 * n + 2)
    for c in order:
        if len(T) >= size: break
        U = T | {c}
        g = lexA(U, 0, 1, 2, 3) and lexA(U, 0, 2, 1, 3)
        if mode == 'inj': g = g and injp(U, 0, 2) and injp(U, 1, 3)
        if g: T = U
    sc = slice_cover(T, n)
    hit = None
    if sc > 1:
        for types in itertools.combinations_with_replacement(range(6), sc - 1):
            if ok(T, n, [SPLITS[t] for t in types]): hit = types; break
    done += 1; st[(sc, hit is None)] = st.get((sc, hit is None), 0) + 1
    if hit is not None: bad += 1; print('BELOW', mode, sc, hit, sorted(T), flush=True)
print(f'mode {mode} n={n}: {done} supports, rank(slices+12|34+13|24) < cover in {bad}; {sorted(st.items())} ({time.time()-t0:.0f}s)')
