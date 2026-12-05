# Round 930: combined test: r928 merged-group pattern system plus forest rank constraints
# |union of diagonal supports of a set S of groups| <= matching number of the (b,c)-graph on the cells of S
# (all group matrices of the merged full restriction are diagonal; a generic combination has rank = |union|).
# Round 928: r853_merged.py with the statistics split by acyclicity of the (b,c)-graph.
# Round 853: pattern test of (F4) / K1. For tight connected two-cell-group supports Z with d groups and nu_ind <= d - 2
# (so K1 predicts Q <= d - 2), and every pair {g, h} of groups merged into one four-cell group W, decide by SAT whether
# the pattern system of R208 is satisfiable on r = d - 1 coordinates:
#   unmerged groups: Lemma F rules (Z), (D), (O) as in r724_sat.py (cases: plane {i,j} or rank-1 type b/c at {i});
#   merged group W: support variables SW[i]; (D4) i in S_W => some cell of W has b[i]c[i] != 0; diagonal i not in S_W
#   and every off-diagonal (k, l): the number of cells of W with b[k]c[l] != 0 is not exactly 1 (O4);
#   (S) a bijection of the d - 1 groups to the r coordinates with index in the group's support.
# SAT = pattern-level counterexample to the merged-group route. Usage: python3 r853_merged.py d seed T
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from r666_lin import tight_lp
d = int(sys.argv[1]); seed = int(sys.argv[2]); T = float(sys.argv[3])
src = open('r725_local.py').read().split('st = Counter()')[0]
src = src.replace("d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d", "rng = random.Random(seed); n = 2 * d")
exec(src.split('from r725_red import reduced_model')[1])
def merged_sat(H, gm, hm):
    r = d - 1
    groups = [g for g in range(d) if g != hm]          # W takes the label gm
    G = {g: [x for x in H if x[0] == g] for g in groups}
    G[gm] = [x for x in H if x[0] in (gm, hm)]
    nb = 1 + max(x[1] for x in H); ncv = 1 + max(x[2] for x in H)
    cnt = [0]
    def new():
        cnt[0] += 1; return cnt[0]
    ZB = [[new() for i in range(r)] for v in range(nb)]; ZC = [[new() for i in range(r)] for u in range(ncv)]
    cl = []; Tm = {}
    def term(x, j, k):
        key = (x, j, k)
        if key not in Tm:
            t = new(); b, c = ZB[x[1]][j], ZC[x[2]][k]
            cl.extend([[-t, b], [-t, c], [t, -b, -c]]); Tm[key] = t
        return Tm[key]
    opts = [(frozenset(s), '') for s in itertools.combinations(range(r), 2)] + [(frozenset([i]), f) for i in range(r) for f in 'bc']
    SUP = {}
    for p in groups:
        g = G[p]
        if p == gm:
            SW = [new() for i in range(r)]; SUP[p] = SW
            for i in range(r):
                ts = [term(x, i, i) for x in g]
                cl.append([-SW[i]] + ts)                      # D4
                for t in ts: cl.append([SW[i], -t] + [u for u in ts if u != t])   # not exactly one when i not in S
            for j, k in itertools.permutations(range(r), 2):
                ts = [term(x, j, k) for x in g]
                for t in ts: cl.append([-t] + [u for u in ts if u != t])          # O4
            continue
        CASE = [new() for o in opts]; cl.append(list(CASE)); cl.extend([[-a, -b] for a, b in itertools.combinations(CASE, 2)])
        sv = [new() for i in range(r)]; SUP[p] = sv
        for (S, f), c in zip(opts, CASE):
            for i in range(r): cl.append([-c, sv[i]] if i in S else [-c, -sv[i]])
            for x in g:
                for i in range(r):
                    if i in S: continue
                    if len(S) == 2 or f == 'b': cl.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cl.append([-c, -ZC[x[2]][i]])
            for i in S: cl.append([-c] + [term(x, i, i) for x in g])
            for j in range(r):
                if j in S: continue
                cl.extend([[-c, -term(g[0], j, j), term(g[1], j, j)], [-c, term(g[0], j, j), -term(g[1], j, j)]])
            if len(S) == 2:
                i, j = sorted(S)
                for x in g: cl.append([-c, ZB[x[1]][i], ZB[x[1]][j]]); cl.append([-c, ZC[x[2]][i], ZC[x[2]][j]])
                for l in (i, j): cl.append([-c, ZB[g[0][1]][l], ZB[g[1][1]][l]]); cl.append([-c, ZC[g[0][2]][l], ZC[g[1][2]][l]])
        for j, k in itertools.permutations(range(r), 2):
            cl.extend([[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]])
    if RANK:
        def mt(cells):
            adj={}
            for c in cells: adj.setdefault(c[1],[]).append(c[2])
            mtc={}
            def aug(u,vis):
                for v in adj.get(u,[]):
                    if v in vis: continue
                    vis.add(v)
                    if v not in mtc or aug(mtc[v],vis): mtc[v]=u; return True
                return False
            return sum(aug(u,set()) for u in adj)
        for k in range(2, len(groups)+1):
            for Sg in itertools.combinations(groups, k):
                m = mt([x for p in Sg for x in G[p]])
                if m >= r: continue
                U = [new() for i in range(r)]
                for i in range(r):
                    cl.append([-U[i]] + [SUP[p][i] for p in Sg])
                    for p in Sg: cl.append([U[i], -SUP[p][i]])
                enc = CardEnc.atmost(lits=U, bound=m, top_id=cnt[0], encoding=EncType.seqcounter)
                cnt[0] = max(cnt[0], enc.nv); cl.extend(enc.clauses)
    PI = {p: [new() for i in range(r)] for p in groups}
    for p in groups:
        cl.append(list(PI[p])); cl.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
        for i in range(r): cl.append([-PI[p][i], SUP[p][i]])
    for i in range(r): cl.extend([[-PI[p][i], -PI[q][i]] for p, q in itertools.combinations(groups, 2)])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
def nu_ind(H):
    best = 0
    G = [[x for x in H if x[0] == g] for g in range(d)]
    for k in range(d, 0, -1):
        for gs in itertools.combinations(range(d), k):
            for pick in itertools.product(*[G[g] for g in gs]):
                if len({x[1] for x in pick}) < k or len({x[2] for x in pick}) < k: continue
                Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick); A_ = set(gs)
                if any(x not in P and x[0] in A_ and x[1] in Bs and x[2] in Cs for x in H): continue
                return k
    return 0
def acyclic(cells):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
RANK = True
st = Counter(); seen = set(); t0 = time.time(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.8), rand_matching(0.8)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H): continue
    seen.add(key)
    nu = nu_ind(H)
    if nu > d - 2 or not acyclic(H) or not tight_lp(H): continue
    res = [(g, h) for g, h in itertools.permutations(range(d), 2) if merged_sat(H, g, h)]
    st[('acyclic', acyclic(H), 'nu', nu, 'merged pattern SAT for some pair', bool(res))] += 1
    if res and acyclic(H) and shown < 3: shown += 1; print('PATTERN COUNTEREXAMPLE', H, res[:4], flush=True)
print('d', d, 'supports seen', len(seen), round(time.time() - t0)); [print(v, k) for k, v in sorted(st.items(), key=str)]
