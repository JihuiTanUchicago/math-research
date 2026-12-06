# Round 1093: exhaustive decision of a size-R witness in A = F_4^m (or general product) over F_2 with orbit pruning.
# Group G: unit scaling (x, y) -> (u x, v y), permutations of equal factors, Frobenius on each factor.
# For size R > (n+1)/2 only zero-divisor pairs occur (unit lemma). Orbit pruning: process orbit representatives p in
# order; search sets containing p; afterwards delete p's whole orbit from the pool (any set meeting that orbit is
# G-equivalent to a set containing p).
import sys, time, itertools
from r1091_etale import build, ok, fmul
def main(ks, R, tlimit):
    n, N, M, unit = build(ks)
    offs = [sum(ks[:i]) for i in range(len(ks))]
    def comp(e): return [(e >> offs[i]) & ((1 << ks[i]) - 1) for i in range(len(ks))]
    def mk(c): return sum(c[i] << offs[i] for i in range(len(ks)))
    def frob(a, k):  # a^2 in F_{2^k}
        return fmul(a, a, k)
    maps = []
    perms = [p for p in itertools.permutations(range(len(ks))) if all(ks[p[i]] == ks[i] for i in range(len(ks)))]
    for p in perms:
        for fr in itertools.product(*[range(k) for k in ks]):
            def f(e, p=p, fr=fr):
                c = comp(e); d = [0]*len(ks)
                for i in range(len(ks)):
                    a = c[p[i]]
                    for _ in range(fr[i]): a = frob(a, ks[i])
                    d[i] = a
                return mk(d)
            maps.append(f)
    units = [u for u in range(1, N) if unit[u]]
    pool = [(x, y) for x in range(1, N) for y in range(1, N) if M[x][y] and (R <= (n+1)//2 or (not unit[x] and not unit[y]))]
    poolset = set(pool)
    t0 = time.time(); nodes = [0]
    def orbit(p):
        out = set()
        for f in maps:
            fx, fy = f(p[0]), f(p[1])
            for u in units:
                ux = M[u][fx]
                for v in units:
                    out.add((ux, M[v][fy]))
        return out
    def rec(cur, cand, s):
        nodes[0] += 1
        if len(cur) == R: return list(cur)
        if time.time() - t0 > tlimit: raise TimeoutError
        for i in range(s, len(cand)):
            cur.append(cand[i])
            if ok(M, cur):
                w = rec(cur, cand, i + 1)
                if w: return w
            cur.pop()
        return None
    reps = 0
    while poolset:
        p = min(poolset); reps += 1
        cand = sorted(q for q in poolset if q != p)
        w = rec([p], cand, 0)
        if w: return n, True, w, reps, nodes[0], time.time() - t0
        poolset -= orbit(p)
    return n, False, None, reps, nodes[0], time.time() - t0
ks = [int(a) for a in sys.argv[1].split(',')]; R = int(sys.argv[2]); tl = float(sys.argv[3])
try:
    n, ex, w, reps, nd, dt = main(ks, R, tl)
    print(f"A = {' x '.join('F_2^'+str(k) for k in ks)}: n = {n}, size-{R} witness exists: {ex}; orbits processed {reps}, nodes {nd}, {dt:.1f}s {w if w else ''}", flush=True)
except TimeoutError:
    print(f"A = {ks}: size {R}: TIMEOUT", flush=True)
