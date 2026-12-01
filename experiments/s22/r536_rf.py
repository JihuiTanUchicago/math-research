"""Round 536: partition rank vs slice cover on antichain supports that are rectangle-free across all three 2|2 splits
(no two distinct pair-rows sharing two distinct pair-columns in the support). Exact SAT via r535_prk.ok."""
import itertools, random, sys, time
src = open('r535_prk.py').read().split('rng = random')[0]; exec(src)
PAIRS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
def rect_free(T):
    for S1, S2 in PAIRS:
        rows = {}
        for c in T: rows.setdefault(tuple(c[i] for i in S1), set()).add(tuple(c[i] for i in S2))
        R = list(rows.values())
        for i in range(len(R)):
            for j in range(i + 1, len(R)):
                if len(R[i] & R[j]) >= 2: return False
    return True
def prk_bounded(T, n, smax):
    for s in range(1, smax + 1):
        for types in itertools.combinations_with_replacement(range(7), s):
            if ok(T, n, [SPLITS[t] for t in types]): return s, types
    return None, None
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); size = int(sys.argv[4])
cells = list(itertools.product(range(n), repeat=4)); t0 = time.time(); done = 0; gaps = 0
while done < trials and time.time() - t0 < 520:
    T = set()
    order = cells[:]; rng.shuffle(order)
    for c in order:
        if len(T) >= size: break
        U = T | {c}
        if antichain(U) and rect_free(U): T = U
    if len(T) < size: continue
    sc = slice_cover(T, n)
    p, ty = prk_bounded(T, n, sc)
    done += 1; gaps += (p is not None and p < sc)
    print(f'n={n} |T|={len(T)} slice cover {sc} partition rank {p} types {ty} {"GAP" if p < sc else ""} ({time.time()-t0:.0f}s)', flush=True)
print(f'done {done} gaps {gaps}')
