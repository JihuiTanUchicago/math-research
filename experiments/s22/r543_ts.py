"""Round 543: exact check of Sawin-Tao (sr = slice cover for antichain support) on random subsets of planes x+y+z = k
(the constant-sum situation of the R095 labelling), random nonzero coefficients over F2 (all ones) — slice rank by SAT."""
import itertools, random, sys, time
exec(open('r537_copy.py').read().split('\nS3 =')[0])
S3 = [((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]
def cover(T, n):
    sl = [(i, a) for i in range(3) for a in range(n)]
    for k in range(0, 3 * n + 1):
        for C in itertools.combinations(sl, k):
            if all(any(c[i] == a for i, a in C) for c in T): return k
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); st = {}; bad = 0
for _ in range(trials):
    k = rng.randint(n - 1, 2 * n - 1)
    P = [c for c in itertools.product(range(n), repeat=3) if sum(c) == k]
    T = set(rng.sample(P, rng.randint(1, len(P))))
    sc = cover(T, n); sr, _ = rank(T, 3, n, S3, n); st[(sc, sr)] = st.get((sc, sr), 0) + 1; bad += sc != sr
print(f'n={n}: {trials} plane-supported tensors, sr != cover in {bad}; (cover, sr) {sorted(st.items())} ({time.time()-t0:.0f}s)')
