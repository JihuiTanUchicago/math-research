"""Round 538: checks for R094 (prk(C_k(T3)) = sr(T3)). (a) d=5 copy C_2 for n=2,3; (b) adversarial T3 = l(z) o R (Hadamard in z) plus dense n=4."""
import itertools, random, sys, time
exec(open('r537_copy.py').read().split('\nS3 =')[0])
S3 = [((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1))]
def bip(k):
    out = []
    for m in range(1, 2 ** (k - 1)):
        A = tuple(i for i in range(k) if m >> i & 1); B = tuple(i for i in range(k) if not m >> i & 1)
        out.append((A, B))
    return out
S5 = bip(5); S4 = bip(4)
rng = random.Random(int(sys.argv[1])); mode = sys.argv[2]; n = int(sys.argv[3]); trials = int(sys.argv[4]); t0 = time.time(); bad = done = 0; st = {}
while done < trials and time.time() - t0 < 520:
    if mode == 'adv':
        l = [rng.randint(0, 1) for _ in range(n)]
        T3 = {(a, b, c) for a, b, c in itertools.product(range(n), repeat=3) if l[c] and rng.random() < 0.5}
    else:
        T3 = {c for c in itertools.product(range(n), repeat=3) if rng.random() < 0.5}
    if not T3: continue
    sr, _ = rank(T3, 3, n, S3, n)
    if mode == 'd5': Tk, k, S = {(a, b, c, c, c) for a, b, c in T3}, 5, S5
    else: Tk, k, S = {(a, b, c, c) for a, b, c in T3}, 4, S4
    pr, ty = rank(Tk, k, n, S, sr); done += 1; st[(sr, pr)] = st.get((sr, pr), 0) + 1
    if pr != sr: bad += 1; print('MISMATCH', sr, pr, sorted(T3), flush=True)
print(f'mode {mode} n={n}: {done} instances, mismatches {bad}, (sr,prk) {sorted(st.items())} ({time.time()-t0:.0f}s)')
