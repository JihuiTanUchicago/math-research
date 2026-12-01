"""Round 547c: R097 for d = 5 (n = 2, 3): support with injective antichain (x1,x2,x3)-projection, x4, x5 arbitrary; prk vs slice cover."""
import itertools, random, sys, time
exec(open('r538_check.py').read().split('\nrng = random')[0])
def anti3(P): return all(not (p != q and all(a <= b for a, b in zip(p, q))) for p in P for q in P)
def cover(T, n, d):
    sl = [(i, a) for i in range(d) for a in range(n)]
    for k in range(0, len(sl) + 1):
        for C in itertools.combinations(sl, k):
            if all(any(c[i] == a for i, a in C) for c in T): return k
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); bad = 0; st = {}; t0 = time.time()
for _ in range(trials):
    P = []; order = list(itertools.product(range(n), repeat=3)); rng.shuffle(order)
    for p in order:
        if anti3(P + [p]) and rng.random() < 0.7: P.append(p)
    if not P: continue
    T = {p + (rng.randrange(n), rng.randrange(n)) for p in P}
    sc = cover(T, n, 5); pr, ty = rank(T, 5, n, S5, sc)
    st[(sc, pr)] = st.get((sc, pr), 0) + 1; bad += pr != sc
print(f'd=5 n={n}: prk != cover in {bad}; (cover, prk) {sorted(st.items())} ({time.time()-t0:.0f}s)')
