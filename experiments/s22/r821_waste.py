# Round 821: test of a 'wasted parts' lemma (argument K: Q(T) = q - K implies some K parts can be removed keeping Q) over F_2. Let T be a {0,1} tensor with a degree-2 tight-ish support and a
# q-part slice decomposition (each cell assigned to one of its values; q = number of slices used). If Q(T) = q - 1,
# is there a part s with Q(T - T_s) = q - 1? (If so, R199 applies to T - T_s.)
import random, sys, time
exec(open('r572_subrank.py').read().split('tests = {')[0])
import itertools
K = int(sys.argv[3]) if len(sys.argv) > 3 else 1
def Q(H):
    if not H: return 0
    vals = [sorted({h[f] for h in H}) for f in range(3)]
    mp = [{v: i for i, v in enumerate(vs)} for vs in vals]
    HH = [tuple(mp[f][h[f]] for f in range(3)) for h in H]; dims = [len(v) for v in vals]
    r = 0
    while r < min(dims) and subrank_ge(dims, HH, r + 1): r += 1
    return r
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 821)
tested = hits = fails = 0; t0 = time.time()
while time.time() - t0 < float(sys.argv[2] if len(sys.argv) > 2 else 400):
    n = rng.randint(4, 8); nv = rng.randint(3, 6); H = []; cnt = {}
    for _ in range(60):
        c = tuple(rng.randrange(nv) for _ in range(3))
        if any(cnt.get((f, c[f]), 0) >= 2 for f in range(3)) or any(sum(c[f] == d[f] for f in range(3)) >= 2 for d in H): continue
        H.append(c)
        for f in range(3): cnt[(f, c[f])] = cnt.get((f, c[f]), 0) + 1
        if len(H) == n: break
    assign = [rng.randrange(3) for _ in H]
    parts = {}
    for c, f in zip(H, assign): parts.setdefault((f, c[f]), []).append(c)
    q = len(parts); qT = Q(H); tested += 1
    if qT != q - K or qT < 1: continue
    hits += 1
    ok = any(Q([c for c in H if not any(c in P for P in PP)]) == q - K for PP in itertools.combinations(list(parts.values()), K))
    if not ok: fails += 1; print('NO WASTED PART', H, 'parts', list(parts.values()), 'Q', qT, 'q', q, flush=True)
print('K', K, 'tested', tested, 'cases with Q = q - K:', hits, 'without a wasted part:', fails, flush=True)
