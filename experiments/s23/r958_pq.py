# Round 958 (item 28): parity bound pq on the R136 multiset gadgets (characteristic 2).
# pq(T) >= q iff some set S of q pairwise coordinate-disjoint support cells has a box (coordinates of S) carrying an odd
# number of transversals (perfect matchings of the support cells inside the box). Exact computation for q = t.
import sys, itertools, time
sys.path.insert(0, '../s22')
import os; os.chdir('../s22')
exec(open('r947_branch.py').read().split("if __name__=='__main__':")[0])
os.chdir('../s23')
def transversals_mod2(box_cells, q):
    # count perfect matchings (q cells, pairwise distinct in all coordinates, covering the box) mod 2
    by1 = {}
    for c in box_cells: by1.setdefault(c[0], []).append(c)
    rows = sorted(by1)
    if len(rows) != q: return 0
    memo = {}
    def rec(i, used2, used3):
        if i == q: return 1
        key = (i, used2, used3)
        if key in memo: return memo[key]
        tot = 0
        for c in by1[rows[i]]:
            if c[1] in used2 or c[2] in used3: continue
            tot ^= rec(i + 1, used2 | frozenset([c[1]]), used3 | frozenset([c[2]]))
        memo[key] = tot; return tot
    return rec(0, frozenset(), frozenset())
def pq_at_least(H, q, tlim):
    n = len(H); N = [set() for _ in range(n)]
    for i, j in itertools.combinations(range(n), 2):
        if any(H[i][f] == H[j][f] for f in range(3)): N[i].add(j); N[j].add(i)
    T0 = time.time(); count = {'indep': 0, 'odd': 0}
    def boxcount(S):
        vals = [set(H[i][f] for i in S) for f in range(3)]
        box = [c for c in H if all(c[f] in vals[f] for f in range(3))]
        return transversals_mod2(box, q)
    found = None
    def ext(S, cand):
        nonlocal found
        if found is not None or time.time() - T0 > tlim: return
        if len(S) == q:
            count['indep'] += 1
            if boxcount(S): count['odd'] += 1; found = list(S)
            return
        if len(S) + len(cand) < q: return
        c = cand[0]
        ext(S + [c], [x for x in cand[1:] if x not in N[c]])
        ext(S, cand[1:])
    ext([], list(range(n)))
    return found, count, time.time() - T0
if __name__ == '__main__':
    for s in sys.argv[1:]:
        CL = parse(s); nv = 1 + max(v for c in CL for v, _ in c); cells = build(nv, len(CL)); H, dims = relabel(cells)
        t = sum(2 * len([1 for c in CL for v, _ in c if v == x]) for x in range(nv))
        nu = nuind(H)
        f1, c1, tm1 = pq_at_least(H, t, 400)
        print(s, '| cells', len(H), 't', t, 'nu_ind', nu, '| pq >= t:', f1 is not None, c1, 'time', round(tm1, 1), flush=True)
