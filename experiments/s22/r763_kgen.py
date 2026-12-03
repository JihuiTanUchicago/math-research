# Round 762: CEGAR for the codimension-one pattern system (r760_pat1.py). After each pattern solution, check the merged
# pair (p_k, q) exactly: variables = coordinates of its distinct b- and c-value vectors (zero where the pattern says 0,
# nonzero enforced by inverses), N nonzero; equations: entries of M_{p_k} + N M_q = E_kk (the (k,k) entry equal to a
# nonzero scalar s, also a variable with inverse). Feasibility via Groebner basis over Q and over GF(p), p in PRIMES.
# Infeasible over all checked fields -> block the local pattern.
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
import sympy as sp, signal
class TO(Exception): pass
def _h(sig, frm): raise TO()
signal.signal(signal.SIGALRM, _h)
exec(open('r759_patK.py').read().split('st = Counter()')[0])
PRIMES = []   # round 763: Q only during the search; primes checked afterwards on the blocked table
cache = {}
def local_feasible(qcells, pk_cells, r):
    # pk_cells: dict l -> (cells of p_l, pattern dict); qcells with pattern; equations M_{p_l} + N_l M_q = s_l E_ll
    allc = list(qcells[0]) + [x for l in sorted(pk_cells) for x in pk_cells[l][0]]
    pat = dict(qcells[1]);
    for l in pk_cells: pat.update(pk_cells[l][1])
    bl = []; cl_ = []
    for x in allc:
        if x[1] not in bl: bl.append(x[1])
        if x[2] not in cl_: cl_.append(x[2])
    key = (tuple(sorted(pk_cells)), tuple((bl.index(x[1]), cl_.index(x[2]), tuple(pat[x][0]), tuple(pat[x][1])) for x in allc))
    if key in cache: return cache[key]
    syms = {}; eqs = []
    def var(name):
        if name not in syms:
            syms[name] = sp.Symbol(name); t = sp.Symbol('t_' + name); eqs.append(syms[name] * t - 1)
        return syms[name]
    bvec = {}; cvec = {}
    for x in allc:
        bvec[x[1]] = [var('b%d_%d' % (x[1], i)) if i in pat[x][0] else 0 for i in range(r)]
        cvec[x[2]] = [var('c%d_%d' % (x[2], i)) if i in pat[x][1] else 0 for i in range(r)]
    for l in sorted(pk_cells):
        N = var('N%d' % l); s_ = var('s%d' % l)
        cells = list(pk_cells[l][0]) + list(qcells[0])
        for i in range(r):
            for j in range(r):
                e = sum((1 if x in pk_cells[l][0] else N) * bvec[x[1]][i] * cvec[x[2]][j] for x in cells)
                eqs.append(sp.expand(e - (s_ if i == l and j == l else 0)))
    gens = list(syms.values()) + [sp.Symbol('t_' + n) for n in syms]
    try:
        signal.alarm(20)
        G = sp.groebner(eqs, *gens, order='grevlex')
        signal.alarm(0)
        v = not (len(G.exprs) == 1 and G.exprs[0] == 1)
    except TO:
        v = 'timeout'
    cache[key] = v
    return v
def solve_system(H, q, perm, Kset, stats):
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
    pks = {l: [g for g, ll in idx.items() if ll == l][0] for l in Kset}
    for g in range(d):
        if g == q or g in pks.values(): continue
        l = idx[g]; cells = [x for x in H if x[0] == g]
        ty = new()
        for x in cells:
            for i in range(r):
                if i != l: cl.append([-ty, -B[x[1]][i]]); cl.append([ty, -C[x[2]][i]])
        for i in range(r):
            for j in range(r):
                ts = [term(x, i, j) for x in cells]
                if i == l and j == l: cl.append(ts)
                else:
                    for t in ts: cl.append([-t] + [s for s in ts if s != t])
    qc = [x for x in H if x[0] == q]
    mcells = list(qc)
    for l, pk in pks.items():
        cells = [x for x in H if x[0] == pk] + qc; mcells += [x for x in H if x[0] == pk]
        for i in range(r):
            for j in range(r):
                ts = [term(x, i, j) for x in cells]
                if i == l and j == l: cl.append(ts)
                else:
                    for t in ts: cl.append([-t] + [s for s in ts if s != t])
    with Minisat22(bootstrap_with=cl) as S:
        for it in range(60):
            if not S.solve(): return 'unsat'
            m = set(l for l in S.get_model() if l > 0)
            pat = {x: ([i for i in range(r) if B[x[1]][i] in m], [j for j in range(r) if C[x[2]][j] in m]) for x in mcells}
            v = local_feasible((qc, {x: pat[x] for x in qc}), {l: ([x for x in H if x[0] == pk], {x: pat[x] for x in H if x[0] == pk}) for l, pk in pks.items()}, r)
            if v is not False:
                stats[('local verdict', str(v))] += 1
                return 'sat' if v is True else 'timeout'
            lits = []
            for x in mcells:
                for i in range(r):
                    lits.append(B[x[1]][i] if B[x[1]][i] in m else -B[x[1]][i])
                    lits.append(C[x[2]][i] if C[x[2]][i] in m else -C[x[2]][i])
            S.add_clause([-l for l in set(lits)])
        return 'cap'
import pickle, os
CF = 'r763k_cache_%s.pkl' % sys.argv[2]
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != d - 2: continue
    r = d - 1; res = 'unsat'
    for q in range(d):
        for perm in itertools.permutations(range(r)):
            for k in [Ks for m in range(1, r + 1) for Ks in itertools.combinations(range(r), m)]:
                o = solve_system(H, q, perm, k, st)
                if o != 'unsat': res = o; break
            if res != 'unsat': break
        if res != 'unsat': break
    st[('support verdict', res)] += 1
    print('PROGRESS', len(seen), dict(st), 'cache', len(cache), round(time.time() - t0), flush=True)
    pickle.dump(cache, open(CF, 'wb'))
    if res != 'unsat' and shown < 3: shown += 1; print(res.upper(), H, flush=True)
print('d', d, 'supports', len(seen), 'cache', len(cache)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
