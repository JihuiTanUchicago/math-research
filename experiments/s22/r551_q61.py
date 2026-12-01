"""Round 551: search for counterexamples to Question 6.1 of arXiv:2607.21015 (does str(f_T) = prk(T) for every multilinear form T?)
over F2: random 4-tensors T in F2^{n x n x n x n}; prk by exact SAT (all 7 split types); str of the block-multilinear polynomial f_T
in the polynomial ring F2[x,y,z,w] by exact SAT (r540_str.py strength)."""
import itertools, random, sys, time
exec(open('r540_str.py').read().split('\nrng = random')[0])
S4 = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); dens = float(sys.argv[4]); t0 = time.time(); st = {}; done = 0
while done < trials and time.time() - t0 < 520:
    T = {c for c in itertools.product(range(n), repeat=4) if rng.random() < dens}
    if not T: continue
    p, _ = rank(T, 4, n, S4, 2 * n)
    F = {tuple(sorted(g * n + c[g] for g in range(4))) for c in T}
    s, dg = strength(F, 4 * n, 4, p - 1) if p > 1 else (None, None)
    done += 1; key = (p, s if s is not None else p); st[key] = st.get(key, 0) + 1
    if s is not None: print('STR < PRK', p, s, dg, sorted(T), flush=True)
    if done % 1 == 0 and n > 2: print(f"  T#{done} prk {p} str {s if s is not None else p}", flush=True)
    if done % 20 == 0: print(f'  {done} done {sorted(st.items())} ({time.time()-t0:.0f}s)', flush=True)
print(f'n={n} dens={dens}: {done} tensors; (prk, str) {sorted(st.items())} ({time.time()-t0:.0f}s)')
