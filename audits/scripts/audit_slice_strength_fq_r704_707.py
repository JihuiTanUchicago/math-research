#!/usr/bin/env python3
"""Second AI audit, run 174: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 704 to 707 (R152 to R155), own implementation.
t1: census of the d = 3 obstructions (round 694 / 705): all-pairs 6-cell linear supports, tight, no PIM, dims >= 3.
t2: R155 propagation certificate, ALL case assignments (no symmetry reduction), on the census of t1.
t3: soundness controls: (i) supports with a PIM keep a surviving case; (ii) on sampled full restrictions over
    F2, F3, F5 the actual case survives and every status forced by the propagation agrees with the restriction.
t4: d = 4: counts of round 705 (connected linear labellings, no PIM, tight) and the propagation certificate on
    every 250th tight obstruction, cases reduced by the sound normalisation 'index q represents group q'.
t5: d = 4 complete: tight count, isomorphism classes (b, c roles kept), propagation on one representative per class.
Usage: python3 -u audit_slice_strength_fq_r704_707.py t1|t2|t3|t4|t5"""
import itertools, os, random, sys, time
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
from audit_slice_strength_fq_r691_696 import compress, groups, is_pim, selections, sample_restriction, supp, vdeg, random_tight
from audit_slice_strength_fq_r666_672 import tight
def is_tight(Z):
    t = tight(Z); return t[0] if isinstance(t, tuple) else bool(t)

def census(ngroups):
    n = 2 * ngroups; cellsid = range(n)
    pairs = [(u, v) for u, v in itertools.combinations(cellsid, 2) if u // 2 != v // 2]
    def matchings(i=0, used=frozenset()):
        if i == len(pairs): yield (); return
        yield from matchings(i + 1, used)
        u, v = pairs[i]
        if u not in used and v not in used:
            for m in matchings(i + 1, used | {u, v}): yield (pairs[i],) + m
    ms = list(matchings())
    def labels(m):
        lab = {}; k = 0
        for u, v in m: lab[u] = lab[v] = k; k += 1
        for u in cellsid:
            if u not in lab: lab[u] = k; k += 1
        return lab
    syms = []
    for gp in itertools.permutations(range(ngroups)):
        for sw in itertools.product(range(2), repeat=ngroups):
            syms.append([2 * gp[u // 2] + (u % 2 ^ sw[u // 2]) for u in cellsid])
    def canon(bm, cm):
        best = None
        for s in syms:
            t = (tuple(sorted(tuple(sorted((s[u], s[v]))) for u, v in bm)), tuple(sorted(tuple(sorted((s[u], s[v]))) for u, v in cm)))
            if best is None or t < best: best = t
        return best
    seen = {}; st = dict(labellings=0, no_pim=0, tight_no_pim=0, small_dim=0)
    for bm in ms:
        sb = set(bm)
        for cm in ms:
            if sb & set(cm): continue
            st['labellings'] += 1
            lb, lc = labels(bm), labels(cm)
            Z = sorted((u // 2, lb[u], lc[u]) for u in cellsid)
            Zc, dims = compress(Z)
            if any(is_pim(Zc, I, list(range(ngroups))) for I in selections(Zc)): continue
            st['no_pim'] += 1
            if not is_tight(Zc): continue
            st['tight_no_pim'] += 1
            if min(dims) < ngroups: st['small_dim'] += 1; continue
            seen.setdefault(canon(bm, cm), Zc)
    return seen, st

def t1():
    seen, st = census(3)
    print('T1 census d = 3 (all-pairs, linear, not necessarily connected):', st, 'classes (b, c roles kept):', len(seen))
    return list(seen.values())

class Contra(Exception): pass
def propagate(Z, d, case):
    """case[p] = (S_p as tuple, typ) with typ in ('2', 'b', 'c'); statuses: 0 zero, 1 nonzero, absent unknown.
    Rules of R155 only. Returns the status dict, or raises Contra."""
    g = groups(Z); st = {}
    def setv(key, v):
        if key in st:
            if st[key] != v: raise Contra()
            return False
        st[key] = v; return True
    for p, (S, typ) in case.items():
        for u in g[p]:
            for i in range(d):
                if i in S: continue
                if typ in ('2', 'b'): setv((1, u[1], i), 0)
                if typ in ('2', 'c'): setv((2, u[2], i), 0)
    get = lambda f, u, i: st.get((f, u[f], i))
    changed = True
    while changed:
        changed = False
        for p, (S, typ) in case.items():
            G = g[p]
            for j in range(d):
                for k in range(d):
                    if j == k and j in S:
                        cand = [u for u in G if get(1, u, j) != 0 and get(2, u, k) != 0]
                        if not cand: raise Contra()
                        if len(cand) == 1:
                            u = cand[0]; changed |= setv((1, u[1], j), 1); changed |= setv((2, u[2], k), 1)
                    else:
                        poss = [u for u in G if get(1, u, j) != 0 and get(2, u, k) != 0]
                        if len(poss) == 1:
                            u = poss[0]; bj, ck = get(1, u, j), get(2, u, k)
                            if bj == 1 and ck == 1: raise Contra()
                            if bj == 1: changed |= setv((2, u[2], k), 0)
                            if ck == 1: changed |= setv((1, u[1], j), 0)
            if typ == '2':
                for f in (1, 2):
                    lives = []
                    for u in G:
                        live = [i for i in S if get(f, u, i) != 0]
                        if not live: raise Contra()
                        if len(live) == 1: changed |= setv((f, u[f], live[0]), 1)
                        lives.append(live)
                    if len(lives[0]) == 1 and lives[0] == lives[1]: raise Contra()
    return st
def all_cases(Z, d):
    g = sorted(groups(Z)); opts = [((i, j), '2') for i, j in itertools.combinations(range(d), 2)] + [((i,), t) for i in range(d) for t in 'bc']
    for ch in itertools.product(opts, repeat=len(g)):
        if not any(all(perm[q] in ch[q][0] for q in range(len(g))) for perm in itertools.permutations(range(d))): continue   # SDR
        yield dict(zip(g, ch))
def surviving(Z, d):
    n = s = 0
    for case in all_cases(Z, d):
        n += 1
        try: propagate(Z, d, case); s += 1
        except Contra: pass
    return n, s

def t2():
    obs = t1()
    print('T2 R155 propagation on the d = 3 census, all case assignments with an SDR')
    tot = surv = 0
    for Z in obs:
        n, s = surviving(Z, 3); tot += n; surv += s
        if s: print('   SURVIVING cases:', s, 'of', n, Z)
    print('  instances %d, cases %d, surviving %d' % (len(obs), tot, surv))
    listed = [eval(l) for l in open(os.path.join(ROOT, 'experiments/s22/r694_d3.txt')) if l.startswith('[')]
    tot = surv = 0
    for Z in listed:
        n, s = surviving(Z, 3); tot += n; surv += s
    print('  the 19 supports listed in experiments/s22/r694_d3.txt: %d instances, cases %d, surviving %d; all tight %s, none with PIM %s'
          % (len(listed), tot, surv, all(is_tight(Z) for Z in listed), not any(is_pim(Z, I, [0, 1, 2]) for Z in listed for I in selections(Z))))

def actual_case(Z, r, d):
    g = groups(Z); case = {}
    for p, G in g.items():
        m = r.M(G); S = tuple(j for j in range(d) if m[(j, j)])
        if len(S) == 2: case[p] = (S, '2')
        else:
            i = S[0]
            if all(supp(r.b(u)) <= {i} for u in G): case[p] = (S, 'b')
            elif all(supp(r.c(u)) <= {i} for u in G): case[p] = (S, 'c')
            else: return None
    return case
def t3():
    print('T3 soundness controls')
    rng = random.Random(707); n = bad = 0
    while n < 300:
        d = rng.choice((3, 3, 4)); Zl = random_tight(rng, d, rng.randint(d, 6), 2 * d)
        if vdeg(Zl) > 2: continue
        Z, dims = compress(Zl)
        if dims[0] != d or any(len(G) != 2 for G in groups(Z).values()): continue
        if not any(is_pim(Z, I, list(range(d))) for I in selections(Z)): continue
        n += 1
        if d == 3: bad += (surviving(Z, d)[1] == 0)
        else:      # d = 4: test only the monomial case of one PIM (all groups rank one)
            I = next(I for I in selections(Z) if is_pim(Z, I, list(range(d))))
            # unpicked cell: zero b-vector if its b-value is uncovered, so the group is of type b; otherwise type c
            bs = set(x[1] for x in I); case = {}
            for k, x in enumerate(sorted(I)):
                y = next(u for u in groups(Z)[x[0]] if u != x)
                case[x[0]] = ((k,), 'b' if y[1] not in bs else 'c')
            try: propagate(Z, d, case)
            except Contra: bad += 1
    print('  (i) all-pairs supports with a PIM: %d tested, %d without surviving case' % (n, bad))
    for p in (2, 3, 5):
        st = dict(restrictions=0, no_case=0, case_contradiction=0, status_disagrees=0, forced_statuses=0, rank2_groups=0)
        while st['restrictions'] < (1500 if p == 2 else 500):
            d = rng.choice((2, 3, 3, 4)) if p == 2 else rng.choice((2, 3)); Zl = random_tight(rng, d, rng.randint(d, 5), 2 * d)
            if vdeg(Zl) > 2: continue
            Z, dims = compress(Zl)
            if dims[0] != d or any(len(G) != 2 for G in groups(Z).values()) or min(dims) < d: continue
            r = sample_restriction(rng, Z, dims, d, p, tries=40)
            if r is None: continue
            st['restrictions'] += 1
            case = actual_case(Z, r, d)
            if case is None: st['no_case'] += 1; continue
            st['rank2_groups'] += sum(1 for v in case.values() if v[1] == '2')
            try: stt = propagate(Z, d, case)
            except Contra: st['case_contradiction'] += 1; continue
            for (f, val, i), v in stt.items():
                vec = r.B[val] if f == 1 else r.C[val]; st['forced_statuses'] += 1
                if (vec[i] != 0) != (v == 1): st['status_disagrees'] += 1
        print('  (ii) p = %d: %s' % (p, st))

def connected(Z):
    comp = list(range(len(Z)))
    def find(i):
        while comp[i] != i: i = comp[i]
        return i
    for i, j in itertools.combinations(range(len(Z)), 2):
        if any(Z[i][f] == Z[j][f] for f in range(3)): comp[find(i)] = find(j)
    return len(set(find(i) for i in range(len(Z)))) == 1
def id_cases(Z, d):
    g = sorted(groups(Z))
    opts = lambda q: [((q,), 'b'), ((q,), 'c')] + [(tuple(sorted((q, j))), '2') for j in range(d) if j != q]
    for ch in itertools.product(*[opts(q) for q in range(d)]): yield dict(zip(g, ch))
def t4():
    print('T4 d = 4'); T0 = time.time(); ng = 4; n = 8
    pairs = [(u, v) for u, v in itertools.combinations(range(n), 2) if u // 2 != v // 2]
    def matchings(i=0, used=frozenset()):
        if i == len(pairs): yield (); return
        yield from matchings(i + 1, used)
        u, v = pairs[i]
        if u not in used and v not in used:
            for m in matchings(i + 1, used | {u, v}): yield (pairs[i],) + m
    ms = list(matchings())
    def labels(m):
        lab = {}; k = 0
        for u, v in m: lab[u] = lab[v] = k; k += 1
        for u in range(n):
            if u not in lab: lab[u] = k; k += 1
        return lab
    st = dict(matchings=len(ms), linear_labellings=0, connected=0, no_pim=0, tight_no_pim=0, sampled=0, cases=0, surviving=0)
    for bm in ms:
        sb = set(bm); lb = labels(bm)
        for cm in ms:
            if sb & set(cm): continue
            st['linear_labellings'] += 1
            lc = labels(cm); Z = [(u // 2, lb[u], lc[u]) for u in range(n)]
            if not connected(Z): continue
            st['connected'] += 1
            if any(is_pim(Z, I, [0, 1, 2, 3]) for I in selections(Z)): continue
            st['no_pim'] += 1
            if st['no_pim'] % 250: continue          # tightness and propagation only on a sample
            Zc, dims = compress(sorted(Z))
            if not is_tight(Zc): continue
            st['tight_no_pim'] += 1; st['sampled'] += 1
            for case in id_cases(Zc, 4):
                st['cases'] += 1
                try: propagate(Zc, 4, case); st['surviving'] += 1
                except Contra: pass
    print('  %s  (%.0f s); tight_no_pim counts the SAMPLE only (every 250th support without PIM)' % (st, time.time() - T0))

def t5():
    print('T5 d = 4 complete census and R155 certificate'); T0 = time.time(); ng = 4; n = 8
    pairs = [(u, v) for u, v in itertools.combinations(range(n), 2) if u // 2 != v // 2]; pid = {pr: k for k, pr in enumerate(pairs)}
    def matchings(i=0, used=frozenset()):
        if i == len(pairs): yield (); return
        yield from matchings(i + 1, used)
        u, v = pairs[i]
        if u not in used and v not in used:
            for m in matchings(i + 1, used | {u, v}): yield (i,) + m
    ms = list(matchings())
    tabs = []
    for gp in itertools.permutations(range(ng)):
        for sw in itertools.product(range(2), repeat=ng):
            s_ = [2 * gp[u // 2] + (u % 2 ^ sw[u // 2]) for u in range(n)]
            tabs.append([pid[tuple(sorted((s_[u], s_[v])))] for u, v in pairs])
    def labels(m):
        lab = {}; k = 0
        for i in m:
            u, v = pairs[i]; lab[u] = lab[v] = k; k += 1
        for u in range(n):
            if u not in lab: lab[u] = k; k += 1
        return lab
    st = dict(connected=0, no_pim=0, tight_no_pim=0); classes = {}
    for bm in ms:
        sb = set(bm); lb = labels(bm)
        for cm in ms:
            if sb & set(cm): continue
            lc = labels(cm); Z = [(u // 2, lb[u], lc[u]) for u in range(n)]
            if not connected(Z): continue
            st['connected'] += 1
            if any(is_pim(Z, I, [0, 1, 2, 3]) for I in selections(Z)): continue
            st['no_pim'] += 1
            key = min((tuple(sorted(t[i] for i in bm)), tuple(sorted(t[i] for i in cm))) for t in tabs)
            if key in classes: st['tight_no_pim'] += classes[key][1]; continue
            Zc, dims = compress(sorted(Z)); tg = is_tight(Zc); classes[key] = (Zc, tg); st['tight_no_pim'] += tg
    reps = [v[0] for v in classes.values() if v[1]]
    print('  %s; classes without PIM %d, tight classes %d  (%.0f s)' % (st, len(classes), len(reps), time.time() - T0)); sys.stdout.flush()
    cases = surv = 0
    for Z in reps:
        for case in id_cases(Z, 4):
            cases += 1
            try: propagate(Z, 4, case); surv += 1
            except Contra: pass
    print('  propagation: %d tight classes, %d cases (identity SDR), surviving %d  (%.0f s)' % (len(reps), cases, surv, time.time() - T0))

if __name__ == '__main__':
    {'t1': t1, 't2': t2, 't3': t3, 't4': t4, 't5': t5}[sys.argv[1]]()
