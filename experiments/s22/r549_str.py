"""Round 549: strength over F2 (polynomial ring, products of homogeneous forms of positive degree) of set-multilinear forms
with antichain support (d = 3) and with R097-type support (d = 4), versus slice cover. Exact SAT (r540_str.py strength)."""
import itertools, random, sys, time
exec(open('r540_str.py').read().split('\nrng = random')[0])
def anti(P): return all(not (p != q and all(a <= b for a, b in zip(p, q))) for p in P for q in P)
def cover(T, n, d):
    sl = [(i, a) for i in range(d) for a in range(n)]
    for k in range(0, len(sl) + 1):
        for C in itertools.combinations(sl, k):
            if all(any(c[i] == a for i, a in C) for c in T): return k
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); d = int(sys.argv[3]); trials = int(sys.argv[4]); t0 = time.time(); st = {}; bad = 0; done = 0
while done < trials and time.time() - t0 < 500:
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order); size = rng.randint(2, 2 * n + 1)
    for p in order:
        if len(P) >= size: break
        if anti(P + [p]): P.append(p)
    T = set(P) if d == 3 else {p + (rng.randrange(n),) for p in P}
    sc = cover(T, n, d)
    F = {tuple(sorted(g * n + t[g] for g in range(d))) for t in T}
    s, degs = strength(F, d * n, d, sc - 1) if sc > 1 else (None, None)
    val = s if s is not None else sc
    done += 1; st[(sc, val)] = st.get((sc, val), 0) + 1
    if s is not None: bad += 1; print('STR < COVER', d, sc, s, degs, sorted(T), flush=True)
print(f'd={d} n={n}: {done} supports; str < cover in {bad}; (cover, str) {sorted(st.items())} ({time.time()-t0:.0f}s)')
