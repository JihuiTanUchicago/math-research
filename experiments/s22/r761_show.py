# Round 760: codimension-one pattern system with case structure. Choose q (extra group), k, and a bijection of the other
# groups to indices 0..r-1 (p_k gets k). Rules: for l != k, M_{p_l} = E_ll: R154 rank-1 case (type b: both b-vectors
# supported in {l}; type c dually), carrier at (l,l), pairing on all other entries. For the merged pair (p_k, q):
# M_{p_k} + M_q = E_kk (up to nonzero scalars): carrier at (k,k) among the 4 cells, "never exactly one nonzero" on all
# other entries. Question: tight support, nu_ind = r - 1 < r = d - 1  =>  system unsatisfiable?
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
exec(open('r759_patK.py').read().split('st = Counter()')[0])
def sys_sat(H, q, perm, k):
    r = d - 1
    nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H)
    cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    B = [[new() for _ in range(r)] for _ in range(nb)]; C = [[new() for _ in range(r)] for _ in range(nc)]
    cl = []; T = {}
    def term(x, i, j):
        if (x, i, j) not in T:
            t = new(); cl.extend([[-t, B[x[1]][i]], [-t, C[x[2]][j]], [t, -B[x[1]][i], -C[x[2]][j]]]); T[(x, i, j)] = t
        return T[(x, i, j)]
    idx = {g: perm[t] for t, g in enumerate([g for g in range(d) if g != q])}
    pk = [g for g, l in idx.items() if l == k][0]
    for g in range(d):
        if g == q or g == pk: continue
        l = idx[g]; cells = [x for x in H if x[0] == g]
        ty = new()   # true: type b, false: type c
        for x in cells:
            for i in range(r):
                if i != l: cl.append([-ty, -B[x[1]][i]]); cl.append([ty, -C[x[2]][i]])
        for i in range(r):
            for j in range(r):
                ts = [term(x, i, j) for x in cells]
                if i == l and j == l: cl.append(ts)
                else:
                    for t in ts: cl.append([-t] + [s for s in ts if s != t])
    cells = [x for x in H if x[0] in (q, pk)]
    for i in range(r):
        for j in range(r):
            ts = [term(x, i, j) for x in cells]
            if i == k and j == k: cl.append(ts)
            else:
                for t in ts: cl.append([-t] + [s for s in ts if s != t])
    with Minisat22(bootstrap_with=cl) as S:
        if not S.solve(): return None
        m = set(l for l in S.get_model() if l > 0)
        return {x: ([i for i in range(r) if B[x[1]][i] in m], [j for j in range(r) if C[x[2]][j] in m]) for x in H}, idx, pk
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    nu = nu_ind(H)
    if nu != d - 2: continue
    r = d - 1
    s = None
    for q in range(d):
        for perm in itertools.permutations(range(r)):
            for k in range(r):
                if s is None:
                    res = sys_sat(H, q, perm, k)
                    if res: s = (res, q, k)
    if s and shown < 4:
        (pat, idx, pk), q, k = s
        print('SUPPORT', H, 'q', q, 'p_k', pk, 'k', k, 'idx', idx, flush=True)
        for x in H: print('   ', x, 'b-supp', pat[x][0], 'c-supp', pat[x][1], flush=True)
    s = bool(s)
    st[('nu_ind = d-2', 'codim-1 system satisfiable', s)] += 1
    if s and shown < 3: shown += 1; print('SAT', H, flush=True)
print('d', d, 'supports', len(seen)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
