# Round 767: for |K| = 2 pattern solutions (d = 4, r = 3) of r766_rule3's system, check exact feasibility (Groebner over
# Q, single Rabinowitsch variable) of (a) the circuit subsystem only and (b) the full system (all groups, all slices),
# with the solution's zero pattern. Incremental output.
import sys, random, time, itertools, signal
from collections import Counter
import sympy as sp
exec(open('r766_rule3.py').read().split('st = Counter(); t0')[0].replace("    with Minisat22(bootstrap_with=cl) as S: return S.solve()", """    with Minisat22(bootstrap_with=cl) as S:
        if not S.solve(): return None
        m = set(l_ for l_ in S.get_model() if l_ > 0)
        return {('b', v, i): int(B[v][i] in m) for v in range(nb) for i in range(r)} | {('c', u, i): int(C[u][i] in m) for u in range(nc) for i in range(r)}, idx"""))
class TOx(Exception): pass
def _hx(s, f): raise TOx()
def exact(H, q, idx, K, pat, groups_slices, tl=30):
    r = d - 1; syms = {}; nz = []
    def coord(kind, v, i):
        if not pat[(kind, v, i)]: return 0
        nm = '%s%d_%d' % (kind, v, i)
        if nm not in syms: syms[nm] = sp.Symbol(nm); nz.append(syms[nm])
        return syms[nm]
    eqs = []; Ns = {}
    for l in groups_slices:
        gs = [g for g, ll in idx.items() if ll == l]
        cells = [x for x in H if x[0] in gs]
        w = {x: 1 for x in cells}
        if l in K:
            Nl = sp.Symbol('N%d' % l); nz.append(Nl); Ns[l] = Nl
            for x in H:
                if x[0] == q: cells.append(x); w[x] = Nl
        sl = sp.Symbol('s%d' % l); nz.append(sl)
        for i in range(r):
            for j in range(r):
                e = sum(w[x] * coord('b', x[1], i) * coord('c', x[2], j) for x in cells)
                eqs.append(sp.expand(e - (sl if i == l and j == l else 0)))
    T_ = sp.Symbol('T_'); pr = sp.Integer(1)
    for z in nz: pr *= z
    eqs.append(pr * T_ - 1)
    gens = list(syms.values()) + [z for z in nz if z not in syms.values()] + [T_]
    signal.signal(signal.SIGALRM, _hx); signal.alarm(tl)
    try:
        G = sp.groebner(eqs, *gens, order='grevlex'); signal.alarm(0)
        return 'feasible' if G.exprs != [1] else 'infeasible'
    except TOx:
        return 'timeout'
st = Counter(); t0 = time.time(); seen = set(); done = 0
while time.time() - t0 < T and done < 12:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != d - 2: continue
    r = d - 1
    for q in range(d):
        for perm in itertools.permutations(range(r)):
            for K in [{0, 1}, {0, 2}, {1, 2}]:
                res = sys_sat(H, q, perm, K)
                if res is None: continue
                pat, idx = res
                a = exact(H, q, idx, K, pat, sorted(K))
                b = exact(H, q, idx, K, pat, list(range(r)))
                st[('circuit', a, 'full', b)] += 1
                print('CASE', done, H, 'q', q, 'K', sorted(K), 'circuit', a, 'full', b, round(time.time() - t0), flush=True)
                break
            else: continue
            break
        else: continue
        break
    done += 1
print('STATS', dict(st))
