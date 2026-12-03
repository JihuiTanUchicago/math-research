# Round 726b: minimal radius with the number of rank-2 groups forced to decrease
# Round 726: minimal freeing radius for pattern-level rank reduction (from r725_local.py)
# Round 725: local rank reduction at the pattern level. For random tight connected supports with a PIM, find a
# model of the reduced system (C712) with some rank-2 group (need_r2). For each rank-2 group p of that model, re-solve
# with all other groups' cases fixed and p forced to a rank-1 case: success?  Also: with only p's case freed.
import sys, random, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def connected(H):
    par = list(range(len(H)))
    def f(u):
        while par[u] != u: par[u] = par[par[u]]; u = par[u]
        return u
    for k in range(3):
        first = {}
        for i, x in enumerate(H):
            if x[k] in first: par[f(i)] = f(first[x[k]])
            else: first[x[k]] = i
    return len({f(i) for i in range(len(H))}) == 1
def rand_matching(p):
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < p:
            cand = [b for b in pts if grp(b) != grp(a)]
            if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True)
    if r is None: st['no model with a rank-2 group'] += 1; continue
    cases, opts = r
    r1 = [k for k, o in enumerate(opts) if len(o[0]) == 1]
    r2g = [p for p in range(d) if len(opts[cases[p]][0]) == 2]
    def nbr(P):
        out = set(P)
        for p in P:
            for x in H:
                if x[0] != p: continue
                for z in H:
                    if z[0] != p and (z[1] == x[1] or z[2] == x[2]): out.add(z[0])
        return out
    def try_radius(rad):
        for p in r2g:
            free = {p}
            for _ in range(rad): free = nbr(free)
            fix = {q: cases[q] for q in range(d) if q not in free}
            rr = reduced_model(H, fix=fix, force=(p, r1), maxr2=len(r2g) - 1)
            if rr is not None:
                if rad == 1 and st['shown1'] < 3:
                    st['shown1'] += 1
                    print('R1EX p', p, 'free', sorted(free), H, '\n before', [(q, sorted(opts[cases[q]][0]), opts[cases[q]][1]) for q in sorted(free)], '\n after ', [(q, sorted(opts[rr[0][q]][0]), opts[rr[0][q]][1]) for q in sorted(free)], flush=True)
                return True
        return False
    res = None
    for rad in range(0, d + 1):
        if try_radius(rad): res = rad; break
    st[('minimal radius, rank-2 count must drop', res)] += 1
    if res is not None and res >= 2 and st['shown'] < 2:
        st['shown'] += 1; print('EX radius', res, H, 'cases', [(sorted(opts[c][0]), opts[c][1]) for c in cases], flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
