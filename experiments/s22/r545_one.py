"""Round 545: one-split case. Rank using only slice terms (types 0-3) and (2,2) terms of split {1,2}|{3,4} (type 4).
Claim (R096): if the (1,2)-projection of the support is injective and the support is an antichain for (lex order on (x1,x2), <=, <=),
this restricted rank equals the slice cover. Test claim instances, plus plain-antichain (non-lex) pair-injective instances for comparison."""
import itertools, random, sys, time
exec(open('r537_pi.py').read().split('\nrng = random')[0])
def lex_antichain(T):
    for s in T:
        for t in T:
            if t != s and (t[0], t[1]) >= (s[0], s[1]) and t[2] >= s[2] and t[3] >= s[3]: return False
    return True
def inj12(T): return len({(c[0], c[1]) for c in T}) == len(T)
def restricted_lt_cover(T, n, sc):
    if sc <= 1: return None
    for types in itertools.combinations_with_replacement(range(5), sc - 1):
        if ok(T, n, [SPLITS[t] for t in types]): return types
    return None
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); mode = sys.argv[4]; t0 = time.time()
cells = list(itertools.product(range(n), repeat=4)); done = bad = 0; st = {}
while done < trials and time.time() - t0 < 520:
    T = set(); order = cells[:]; rng.shuffle(order); size = rng.randint(3, 2 * n + 2)
    for c in order:
        if len(T) >= size: break
        U = T | {c}
        good = (inj12(U) or mode == 'lexnoinj') and (lex_antichain(U) if mode in ('lex', 'lexnoinj') else antichain(U))
        if good: T = U
    if mode == 'plain' and lex_antichain(T): continue
    if mode == 'lexnoinj' and inj12(T): continue
    sc = slice_cover(T, n); hit = restricted_lt_cover(T, n, sc); done += 1
    st[(sc, hit is None)] = st.get((sc, hit is None), 0) + 1
    if hit is not None: bad += 1; print('BELOW COVER', mode, sc, hit, sorted(T), flush=True)
print(f'mode {mode} n={n}: {done} supports, restricted rank < cover in {bad}; (cover, equal) {sorted(st.items())} ({time.time()-t0:.0f}s)')
