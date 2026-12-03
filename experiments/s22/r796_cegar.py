from r792_split import rule as split790
from r789_hard import hard_call
from r788_reduce import decide as decide785, safe_call as _safe
import faulthandler, signal as _sg; faulthandler.register(_sg.SIGUSR1)
from r788_reduce import safe_rule as subst783
from r781_binom import rule as binom780
from r778_rule import rule as rule778
import pickle as _pk, sys as _sys
DUMPN = [0]; UNDEC = [0]; INDEP = [True]; TAG = '_'.join(_sys.argv[1:3])
import time as _tm
# Round 768: corrected codimension-one pattern system (F096). d groups, r = d - 1 output indices. q = extra group,
# R = the other groups with an SDR i_p; circuit K subset of R (groups with N_p != 0; K empty = q has zero A-column).
# Non-circuit p: Lemma F rules (R154 case, carrier, pairing, diagonal outside the case support, rank-2 rules).
# Circuit p: the 4 cells of p (weight 1) and q (weight N_p) sum to a diagonal D_p: never exactly one nonzero term off the
# diagonal; carrier at i_p (D_p[i_p, i_p] != 0 via the SDR).
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
exec(open('r759_patK.py').read().split('st = Counter()')[0])
import sympy as sp, signal
from r772_pair import pair_core
vcache = {}
pcache = {}
PSTAT = {'pair checks': 0, 'pair cores': 0}
class TOc(BaseException): pass
def _hc(a, b): raise TOc()
def circuit_exact(H, q, circ, pat, sdr, r, tl=None, others=None):
    if tl is None: tl = 300 if others is not None else 120
    syms = {}; nz = []
    def co(kind, v, i):
        if not pat[(kind, v, i)]: return 0
        nm = '%s%d_%d' % (kind, v, i)
        if nm not in syms: syms[nm] = sp.Symbol(nm); nz.append(syms[nm])
        return syms[nm]
    eqs = []; dvecs = []
    qc = [x for x in H if x[0] == q]
    for p in circ:
        Np = sp.Symbol('N%d' % p); nz.append(Np); sp_ = sp.Symbol('s%d' % p); nz.append(sp_)
        cells = [(x, 1) for x in H if x[0] == p] + [(x, Np) for x in qc]
        for i in range(r):
            for j in range(r):
                e = sum(w * co('b', x[1], i) * co('c', x[2], j) for x, w in cells)
                if i != j: eqs.append(sp.expand(e))
                elif i == sdr[p]: eqs.append(sp.expand(e - sp_))
        dvecs.append([sp.expand(sum(w * co('b', x[1], i) * co('c', x[2], i) for x, w in cells)) for i in range(r)])
    for g, ig in (others or {}).items():
        sg = sp.Symbol('sg%d' % g); nz.append(sg)
        cells = [x for x in H if x[0] == g]
        for i in range(r):
            for j in range(r):
                e = sum(co('b', x[1], i) * co('c', x[2], j) for x in cells)
                if i != j: eqs.append(sp.expand(e))
                elif i == ig: eqs.append(sp.expand(e - sg))
        dvecs.append([sp.expand(sum(co('b', x[1], i) * co('c', x[2], i) for x in cells)) for i in range(r)])
    T_ = sp.Symbol('T_'); pr = sp.Integer(1)
    for z in nz: pr *= z
    if others is not None and INDEP[0] and len(dvecs) == r:   # true problem: the diagonals D_p, M_g are independent
        pr *= sp.expand(sp.Matrix(dvecs).det())
    eqs.append(pr * T_ - 1)
    gens = list(dict.fromkeys(nz)) + [T_]
    signal.signal(signal.SIGALRM, _hc); signal.alarm(tl)
    try:
        G = sp.groebner(eqs, *gens, order='grevlex'); signal.alarm(0)
        return 'feasible' if G.exprs != [1] else 'infeasible'
    except TOc:
        return 'timeout'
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
            for i in range(r):
                for j in range(r):
                    ts = [term(x, i, j) for x in cells]
                    if i != j: none_or_two(ts)
                    else: cl.append([-PI[p][i]] + ts)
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
    circ = [p for p in R if p in K]
    if not circ:
        with Minisat22(bootstrap_with=cl) as S: return 'sat' if S.solve() else 'unsat'
    ccells = qc + [x for x in H if x[0] in circ]
    with Minisat22(bootstrap_with=cl) as S:
        for it in range(20000):
            print('STAGE sat', flush=True)
            if not S.solve(): return 'unsat' if UNDEC[0] == 0 else 'unsat-mod-%d' % UNDEC[0]
            m = set(l_ for l_ in S.get_model() if l_ > 0)
            pat = {}
            for x in ccells:
                for i in range(r):
                    pat[('b', x[1], i)] = int(ZB[x[1]][i] in m); pat[('c', x[2], i)] = int(ZC[x[2]][i] in m)
            sdr = {p: next(i for i in range(r) if PI[p][i] in m) for p in circ}
            if it % 100 == 0: print('ITER', it, PSTAT, flush=True)
            blocked = False
            if len(circ) == len(R):   # R185: full circuit, every group is a valid anchor
                for g, h in itertools.permutations([q] + list(circ), 2):
                    if h == q: continue
                    gc = [x for x in H if x[0] == g]; hc = [x for x in H if x[0] == h]
                    lits = {}
                    for x in gc + hc:
                        for i in range(r):
                            lits[('b', x[1], i)] = int(ZB[x[1]][i] in m); lits[('c', x[2], i)] = int(ZC[x[2]][i] in m)
                    pk = ('anchor', tuple(gc), tuple(hc), tuple(sorted(lits.items())))
                    if pk not in pcache:
                        _bf, _bc = _safe(binom780, gc + hc, h, [g], lits, {g: None}, {}, r)
                        if not _bf:
                            _sf3, _si3 = hard_call(subst783, gc + hc, h, [g], lits, {g: None}, {}, r, tl=30, default=(False, ('timeout',)))
                            if _sf3: _bf, _bc = True, _si3[2]
                        pcache[pk] = (False, _bc) if _bf else (None, None)
                        if _bf: PSTAT['anchor blocks'] = PSTAT.get('anchor blocks', 0) + 1
                    feas, core = pcache[pk]
                    if feas is False:
                        clause = []
                        for (kind, val, i), bit in core.items():
                            var = ZB[val][i] if kind == 'b' else ZC[val][i]
                            clause.append(-var if bit else var)
                        S.add_clause(clause); blocked = True; break
                if blocked: continue
            patR = {}
            for x in H:
                for i in range(r):
                    patR[('b', x[1], i)] = int(ZB[x[1]][i] in m); patR[('c', x[2], i)] = int(ZC[x[2]][i] in m)
            othR = {g: next(i for i in range(r) if PI[g][i] in m) for g in R if g not in circ}
            print('STAGE r176', tuple(circ), flush=True); _fired, _core = rule778(H, q, circ, patR, sdr, othR, r)
            if not _fired:
                print('STAGE r179', flush=True); _bf, _bc = _safe(binom780, H, q, circ, patR, sdr, othR, r)
                if _bf: _fired, _core = True, _bc; PSTAT['binom'] = PSTAT.get('binom', 0) + 1
            if _fired:
                PSTAT['rule'] = PSTAT.get('rule', 0) + 1
                print('RULE fired', tuple(circ), 'core', len(_core), 'of', len(patR), flush=True)
                lits = [ZB[v][i] if k == 'b' else ZC[v][i] for (k, v, i), bit in _core.items() if bit] + \
                       [-(ZB[v][i] if k == 'b' else ZC[v][i]) for (k, v, i), bit in _core.items() if not bit]
                lits += [PI[g][sdr[g]] for g in circ] + [PI[g][i] for g, i in othR.items()]
                S.add_clause([-l_ for l_ in set(lits)]); continue
            blocked = False
            for p in circ:
                pc = [x for x in H if x[0] == p]
                lits = {}
                for x in pc + qc:
                    for i in range(r):
                        lits[('b', x[1], i)] = int(ZB[x[1]][i] in m); lits[('c', x[2], i)] = int(ZC[x[2]][i] in m)
                pk = (tuple(pc), tuple(qc), tuple(sorted(lits.items())), sdr[p])
                if pk not in pcache:
                    _bf, _bc = _safe(binom780, pc + qc, q, [p], lits, {p: sdr[p]}, {}, r)
                    if not _bf:
                        _sf2, _si2 = hard_call(subst783, pc + qc, q, [p], lits, {p: sdr[p]}, {}, r, tl=30, default=(False, ('timeout',)))
                        if _sf2: _bf, _bc = True, _si2[2]; PSTAT['pair subst'] = PSTAT.get('pair subst', 0) + 1
                    if _bf:
                        PSTAT['pair binom'] = PSTAT.get('pair binom', 0) + 1
                        pcache[pk] = (False, _bc)
                    else:
                        PSTAT['pair checks'] += 1; _t0 = _tm.time()
                        _d = 'skipped' if len(circ) >= 3 else hard_call(decide785, pc + qc, q, [p], lits, {p: sdr[p]}, {}, r, tl=10, default=('timeout',), indep=False)[0]
                        pcache[pk] = (False, dict(lits)) if _d.startswith('infeasible') else (None, None)
                        print('PAIR', p, pcache[pk][0], round(_tm.time() - _t0, 1), flush=True)
                feas, core = pcache[pk]
                if feas is False:
                    PSTAT['pair cores'] += 1
                    clause = [-PI[p][sdr[p]]]
                    for (kind, val, i), bit in core.items():
                        var = ZB[val][i] if kind == 'b' else ZC[val][i]
                        clause.append(-var if bit else var)
                    S.add_clause(clause); blocked = True; break
            if blocked: continue
            for p1, p2 in (itertools.combinations(circ, 2) if len(circ) < 3 else []):
                c1 = [x for x in H if x[0] == p1]; c2 = [x for x in H if x[0] == p2]
                lits = {}
                for x in c1 + c2:
                    for i in range(r):
                        lits[('b', x[1], i)] = int(ZB[x[1]][i] in m); lits[('c', x[2], i)] = int(ZC[x[2]][i] in m)
                pk = ('v', tuple(c1), tuple(c2), tuple(sorted(lits.items())))
                if pk not in pcache:
                    PSTAT['virtual checks'] = PSTAT.get('virtual checks', 0) + 1; pcache[pk] = (None, None)
                feas, core = pcache[pk]
                if feas is False:
                    PSTAT['virtual cores'] = PSTAT.get('virtual cores', 0) + 1
                    clause = []
                    for (kind, val, i), bit in core.items():
                        var = ZB[val][i] if kind == 'b' else ZC[val][i]
                        clause.append(-var if bit else var)
                    S.add_clause(clause); blocked = True; break
            if blocked: continue
            key = (tuple(sorted(pat.items())), tuple(sorted(sdr.items())), q, tuple(circ))
            print('STAGE r181', flush=True); _sf, _sr = hard_call(subst783, H, q, circ, patR, sdr, othR, r, tl=30, default=(False, ('timeout',)))
            if not _sf:
                print('STAGE split', flush=True)
                _f2, _i2 = hard_call(split790, H, q, circ, patR, sdr, othR, r, tl=120, default=(False, None))
                if _f2: _sf, _sr = True, ('split', [], _i2[2]); PSTAT['split'] = PSTAT.get('split', 0) + 1; print('STAGE r181 done', flush=True)
            if _sf:
                PSTAT['subst'] = PSTAT.get('subst', 0) + 1; print('SUBST fired', tuple(circ), _sr[0], 'core', len(_sr[2]), flush=True)
                lits = [ZB[v][i] if k == 'b' else ZC[v][i] for (k, v, i), bit in _sr[2].items() if bit] + \
                       [-(ZB[v][i] if k == 'b' else ZC[v][i]) for (k, v, i), bit in _sr[2].items() if not bit]
                lits += [PI[g][sdr[g]] for g in circ] + [PI[g][i] for g, i in othR.items()]
                S.add_clause([-l_ for l_ in set(lits)]); continue
            if key not in vcache:
                _t0 = _tm.time(); vcache[key] = 'skipped'
                print('CIRC', vcache[key], round(_tm.time() - _t0, 1), flush=True)
            v = vcache[key]
            if v != 'infeasible':
                # full check: all values' patterns and SDR of all groups of R
                patall = {}
                for x in H:
                    for i in range(r):
                        patall[('b', x[1], i)] = int(ZB[x[1]][i] in m); patall[('c', x[2], i)] = int(ZC[x[2]][i] in m)
                others = {g: next(i for i in range(r) if PI[g][i] in m) for g in R if g not in circ}
                fk = (tuple(sorted(patall.items())), tuple(sorted(sdr.items())), tuple(sorted(others.items())), q, tuple(circ))
                if fk not in vcache:
                    print('STAGE full', flush=True); _t0 = _tm.time(); _d = hard_call(decide785, H, q, circ, patall, sdr, others, r, tl=300, default=('timeout',), indep=True)[0]; vcache[fk] = 'infeasible' if _d.startswith('infeasible') else _d
                    print('FULLT', vcache[fk], round(_tm.time() - _t0, 1), flush=True)
                PSTAT['full checks'] = PSTAT.get('full checks', 0) + 1
                v2 = vcache[fk]
                print('FULL', v, v2, flush=True)
                if v2 != 'infeasible':
                    if v2 != 'feasible':
                        DUMPN[0] += 1; fn = 'r796_dump_%s_%d.pkl' % (TAG, DUMPN[0])
                        _pk.dump((H, q, circ, patall, sdr, r, others), open(fn, 'wb')); print('DUMP', fn, flush=True)
                    if v2 == 'feasible': return 'sat'
                    UNDEC[0] += 1
                lits = []
                for (kind, val, i), bit in patall.items():
                    var = ZB[val][i] if kind == 'b' else ZC[val][i]
                    lits.append(var if bit else -var)
                for g in circ: lits.append(PI[g][sdr[g]])
                for g, ig in others.items(): lits.append(PI[g][ig])
                S.add_clause([-l_ for l_ in set(lits)])
                continue
            lits = []
            for (kind, val, i), bit in pat.items():
                var = ZB[val][i] if kind == 'b' else ZC[val][i]
                lits.append(var if bit else -var)
            for p in circ: lits.append(PI[p][sdr[p]])
            S.add_clause([-l_ for l_ in set(lits)])
        return 'cap'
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
                if K and q > min(K): continue   # R184: the circuit {q} u K can be anchored at any member; use q = min
                _t = time.time(); UNDEC[0] = 0; o = sys_sat(H, q, set(K))
                print('SYS', q, K, o, round(time.time() - _t, 1), PSTAT, 'vcache', len(vcache), flush=True)
                if o != 'unsat': satK.add((m, o))
    st[('support', 'satisfiable |K| values', tuple(sorted(satK)))] += 1
    if satK and shown < 3: shown += 1; print('SAT', H, sorted(satK), flush=True)
    if True: print('PROGRESS', dict(st), 'vcache', len(vcache), round(time.time() - t0), flush=True)
print('d', d, 'supports', len(seen)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
