# Round 732: pattern-level Laplace induction. From a reduced solution (cases, z, sdr) delete index j and its SDR
# owner q: the restriction is a reduced solution of Z - G_q (R162; checked here by SAT with all statuses fixed).
# If it is all-rank-1, enumerate the R161/R158 read-off choices (non-vanishing, non-bad, value-distinct) and test
# whether EVERY such choice extends by a cell of G_q to a PIM of Z; record per j and per solution (some j good).
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
from r708_rule import is_pim
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def readoff(Hs, groups, cases, opts, z, idx):   # idx: remaining output indices
    Gs = {p: [x for x in Hs if x[0] == p] for p in groups}
    nzb = lambda x: any(z[('b', x[1], i)] for i in idx); nzc = lambda x: any(z[('c', x[2], i)] for i in idx)
    nv = lambda x: nzb(x) and nzc(x)
    ty = {p: opts[cases[p]][1] for p in groups}
    def bad(x):
        f = 1 if ty[x[0]] == 'c' else 2
        return any(w[0] != x[0] and w[f] == x[f] and ty[w[0]] != ty[x[0]] and nv(w) for w in Hs)
    allowed = [[x for x in Gs[p] if nv(x) and not bad(x)] for p in groups]
    k = len(groups)
    return [list(I) for I in itertools.product(*allowed) if len({x[1] for x in I}) == k and len({x[2] for x in I}) == k]
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    good_j = []
    for j in range(d):
        q = sdr.index(j); groups = [p for p in range(d) if p != q]; idx = [i for i in range(d) if i != j]
        newcase = {}
        for p in groups:
            S, f = opts[cases[p]]
            S2 = S - {j}
            if len(S2) == 1 and len(S) == 2: f = 'b'   # both types valid after deleting j
            newcase[p] = (S2, f)
        if any(len(newcase[p][0]) == 2 for p in groups): st['rest has rank-2 groups'] += 1; continue
        # R161 read-off on the rest (indices other than j), with the restricted pattern
        cs = {p: next(k for k, o in enumerate(opts) if o == newcase[p]) for p in groups}
        ch = readoff([x for x in H if x[0] != q], groups, cs, opts, z, idx)
        st[('read-off choices exist', bool(ch))] += 1; st['_tmp_tested'] += 1
        if not ch: continue
        ev = all(any(is_pim(H, I + [x]) for x in H if x[0] == q) for I in ch)
        st[('j: every read-off PIM of the rest extends', ev)] += 1
        if ev: good_j.append(j)
    st[('solution: some j with every read-off extending', bool(good_j))] += 1
    tested = st['_tmp_tested']; st['_tmp_tested'] = 0
    if tested: st[('solution with some all-rank-1 deletion: some j good', bool(good_j))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
