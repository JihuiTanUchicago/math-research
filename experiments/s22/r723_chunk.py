# Round 723: resumable d = 6 census chunk (from r722_chunk.py) for Lemma F via R155 propagation (see r721_d5.py).
# Usage: r722_chunk.py orbit start end  -> writes r723_out/o{orbit}_{start}.txt with a DONE line.
# Filters: linear, connected (union-find), no PIM (2-SAT), then the SAT zero-pattern certificate r722_sat.py
# (UNSAT => not full over any field); SAT cases are checked for tightness (Lemma F concerns tight supports).
import sys, os, itertools, time, pickle
from collections import Counter
from r723_fast import twosat_fast as twosat
from r666_lin import tight_lp
from r724_sat import sat_full_pattern_fast as sat_full_pattern
NC, D = 12, 6
grp = lambda x: x // 2
cache = 'r723_out/data.pkl'
if os.path.exists(cache):
    Ms, reps = pickle.load(open(cache, 'rb'))
else:
    def matchings(pts):
        if not pts: yield []; return
        a, rest = pts[0], pts[1:]
        for m in matchings(rest): yield m
        for i, b in enumerate(rest):
            if grp(a) != grp(b):
                for m in matchings(rest[:i] + rest[i + 1:]): yield [(a, b)] + m
    Ms = [frozenset(frozenset(e) for e in m) for m in matchings(list(range(NC)))]
    syms = [[2 * perm[x // 2] + ((x % 2) ^ sw[x // 2]) for x in range(NC)] for perm in itertools.permutations(range(D)) for sw in itertools.product((0, 1), repeat=D)]
    reps = []; seen = set()
    for m in Ms:
        if m in seen: continue
        seen |= {frozenset(frozenset(s[v] for v in e) for e in m) for s in syms}; reps.append(m)
    os.makedirs('r723_out', exist_ok=True); pickle.dump((Ms, reps), open(cache, 'wb'))
def labels(m):
    lab = {}; v = 0
    for e in m:
        a, b = tuple(e); lab[a] = lab[b] = v; v += 1
    for x in range(NC):
        if x not in lab: lab[x] = v; v += 1
    return lab
def connected(H):
    par = list(range(NC))
    def f(u):
        while par[u] != u: par[u] = par[par[u]]; u = par[u]
        return u
    for k in range(3):
        first = {}
        for i, x in enumerate(H):
            if x[k] in first: par[f(i)] = f(first[x[k]])
            else: first[x[k]] = i
    return len({f(i) for i in range(NC)}) == 1
if __name__ == '__main__':
    o, a, b = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    os.makedirs('r723_out', exist_ok=True)
    out = open('r723_out/o%d_%d.txt' % (o, a), 'w')
    mb = reps[o]; lb = labels(mb); st = Counter(); t0 = time.time()
    for ci in range(a, min(b, len(Ms))):
        mc = Ms[ci]
        if mb & mc: continue
        lc = labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(NC)]
        if not connected(H): continue
        st['connected linear'] += 1
        if twosat(H, D): continue
        st['no PIM'] += 1
        if sat_full_pattern(H):
            st['pattern SAT, no PIM'] += 1
            tg = tight_lp(H); st[('pattern SAT, no PIM, tight', tg)] += 1
            print('PATTERN', H, 'tight', tg, file=out, flush=True)
    print('DONE', o, a, b, dict(st), '%.0fs' % (time.time() - t0), file=out, flush=True)
