# Round 768: corrected codimension-one pattern system (F096). d groups, r = d - 1 output indices. q = extra group,
# R = the other groups with an SDR i_p; circuit K subset of R (groups with N_p != 0; K empty = q has zero A-column).
# Non-circuit p: Lemma F rules (R154 case, carrier, pairing, diagonal outside the case support, rank-2 rules).
# Circuit p: the 4 cells of p (weight 1) and q (weight N_p) sum to a diagonal D_p: never exactly one nonzero term off the
# diagonal; carrier at i_p (D_p[i_p, i_p] != 0 via the SDR).
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
exec(open('r759_patK.py').read().split('st = Counter()')[0])
SYL = 1
def sys_sat(H, q, K):
    r = d - 1
    R = [g for g in range(d) if g != q]
    nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H)
    cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    ZB = [[new() for _ in range(r)] for _ in range(nb)]; ZC = [[new() for _ in range(r)] for _ in range(nc)]
    cl = []; T = {}
    def term(x, i, j):
        if (x, i, j) not in T:
            t = new(); b, c = ZB[x[1]][i], ZC[x[2]][j]
            cl.extend([[-t, b], [-t, c], [t, -b, -c]]); T[(x, i, j)] = t
        return T[(x, i, j)]
    def none_or_two(ts):
        for t in ts: cl.append([-t] + [s for s in ts if s != t])
    PI = {p: [new() for _ in range(r)] for p in R}
    for p in R:
        cl.append(PI[p]); cl.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
    for i in range(r): cl.extend([[-PI[p][i], -PI[pp][i]] for p, pp in itertools.combinations(R, 2)])
    qc = [x for x in H if x[0] == q]
    opts = [(frozenset(s), '') for s in itertools.combinations(range(r), 2)] + [(frozenset([i]), f) for i in range(r) for f in 'bc']
    for p in R:
        g = [x for x in H if x[0] == p]
        if p in K:
            cells = g + qc
            single = new()   # D_p supported on the SDR index only
            for i in range(r):
                for j in range(r):
                    ts = [term(x, i, j) for x in cells]
                    if i != j: none_or_two(ts)
                    else:
                        cl.append([-PI[p][i]] + ts)
                        # single and i is not the SDR index -> none or two
                        for t in ts: cl.append([-single, PI[p][i], -t] + [s_ for s_ in ts if s_ != t])
            if SYL:
                sb = new()
                for side, M_, sel in (('b', ZB, 1), ('c', ZC, 2)):
                    vals = sorted({x[sel] for x in cells})
                    lit = sb if side == 'b' else -sb
                    for l in range(r):
                        nzo = {}
                        for v in vals:
                            z = new(); nzo[v] = z
                            outs = [M_[v][i] for i in range(r) if i != l]
                            cl.append([-z] + outs)
                            for o in outs: cl.append([z, -o])
                        for u, v in itertools.combinations(vals, 2):
                            for i in range(r):
                                if i == l: continue
                                cl.append([-single, -PI[p][l], -lit, -nzo[u], -nzo[v], -M_[u][i], M_[v][i]])
                                cl.append([-single, -PI[p][l], -lit, -nzo[u], -nzo[v], M_[u][i], -M_[v][i]])
            continue
        CASE = [new() for o in opts]
        cl.append(list(CASE)); cl.extend([[-a, -b] for a, b in itertools.combinations(CASE, 2)])
        for (S, f), c in zip(opts, CASE):
            for x in g:
                for i in range(r):
                    if i in S: continue
                    if len(S) == 2 or f == 'b': cl.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cl.append([-c, -ZC[x[2]][i]])
            for i in S: cl.append([-c] + [term(x, i, i) for x in g])
            for j in range(r):
                if j in S: continue
                none_or_two([term(x, j, j) for x in g]) if len(g) == 2 else cl.append([-c, -term(g[0], j, j)])
            if len(S) == 2:
                i, j = sorted(S)
                for x in g:
                    cl.append([-c, ZB[x[1]][i], ZB[x[1]][j]]); cl.append([-c, ZC[x[2]][i], ZC[x[2]][j]])
                if len(g) == 2:
                    for l in (i, j):
                        cl.append([-c, ZB[g[0][1]][l], ZB[g[1][1]][l]]); cl.append([-c, ZC[g[0][2]][l], ZC[g[1][2]][l]])
            for i in range(r): cl.append([-PI[p][i]] + [CASE[k] for k, o in enumerate(opts) if i in o[0]])
        for j, k in itertools.permutations(range(r), 2):
            none_or_two([term(x, j, k) for x in g])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != d - 2: continue
    R_ = range(d); satK = set()
    for q in range(d):
        Rg = [g for g in range(d) if g != q]
        for m in range(0, d):
            for K in itertools.combinations(Rg, m):
                if sys_sat(H, q, set(K)): satK.add(m)
    st[('support', 'satisfiable |K| values', tuple(sorted(satK)))] += 1
    if satK and shown < 3: shown += 1; print('SAT', H, sorted(satK), flush=True)
    if sum(st.values()) % 500 == 0: print('PROGRESS', dict(st), round(time.time() - t0), flush=True)
print('d', d, 'supports', len(seen)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
