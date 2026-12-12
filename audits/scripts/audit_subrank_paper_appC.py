# Audit run 180 (second AI audit): independent re-implementation of the census described in the Remark after
# Lemma F and in Appendix C of papers/subrank_complexity.tex. Standard library only, NO SAT solver:
# the zero-pattern test is a constraint search over supports of vectors (bitmasks), written from the rules
# (Z)(D)(O)(S) of the paper text, not from experiments/s22/r722_sat.py.
#
# Usage:
#   audit_subrank_paper_appC.py orbits D            number of matchings, orbits of S_2 wr S_D, group order
#   audit_subrank_paper_appC.py filters D           counts 'connected linear' and 'no PIM' per orbit and in total
#   audit_subrank_paper_appC.py census D [strong|literal] [limit_seconds]
#                                                  full pattern census (filters + pattern search), resumable per orbit
#   audit_subrank_paper_appC.py outputs D          aggregates the DONE / PATTERN lines of experiments/s22/r72{2,3}_out,
#                                                  checks coverage, re-tests every PATTERN support (pattern search,
#                                                  PIM, exact tightness over Q with fractions)
#   audit_subrank_paper_appC.py sample D N seed    N random no-PIM supports from the orbit representatives: pattern search
# 'strong' = rules as encoded by r722_sat.py (rank-2 groups: four nonzero vectors, the two b's (c's) not on one
# line); 'literal' = (Z)(D)(O)(S) exactly as printed (weaker, so literal-UNSAT implies strong-UNSAT).
import sys, os, itertools, time, ast, glob, random
from fractions import Fraction
from collections import Counter
from multiprocessing import Pool

def matchings(pts):
    if not pts:
        yield (); return
    a, rest = pts[0], pts[1:]
    for m in matchings(rest): yield m
    for i, b in enumerate(rest):
        if a // 2 != b // 2:
            for m in matchings(rest[:i] + rest[i + 1:]): yield ((a, b),) + m

def all_matchings(D):
    return [frozenset(frozenset(e) for e in m) for m in matchings(tuple(range(2 * D)))]

def orbit_reps(D, Ms):
    syms = [[2 * perm[x // 2] + ((x % 2) ^ sw[x // 2]) for x in range(2 * D)]
            for perm in itertools.permutations(range(D)) for sw in itertools.product((0, 1), repeat=D)]
    reps, seen = [], set()
    for m in Ms:
        if m in seen: continue
        orb = {frozenset(frozenset(s[v] for v in e) for e in m) for s in syms}
        seen |= orb; reps.append((m, len(orb)))
    return reps, len(syms)

def support(D, mb, mc):
    lb = list(range(2 * D)); lc = list(range(2 * D))
    for e in mb:
        a, b = sorted(e); lb[b] = lb[a]
    for e in mc:
        a, b = sorted(e); lc[b] = lc[a]
    return [(x // 2, lb[x], lc[x]) for x in range(2 * D)]

def connected(H):
    n = len(H); seen = {0}; st = [0]
    while st:
        i = st.pop()
        for j in range(n):
            if j not in seen and any(H[i][f] == H[j][f] for f in range(3)):
                seen.add(j); st.append(j)
    return len(seen) == n

def has_pim(H, D):
    # definition of the paper (line 140): D cells pairwise distinct in every coordinate, no other cell in the box
    for ch in itertools.product((0, 1), repeat=D):
        S = [H[2 * p + ch[p]] for p in range(D)]
        B = {s[1] for s in S}; C = {s[2] for s in S}
        if len(B) < D or len(C) < D: continue
        if all(H[2 * p + 1 - ch[p]][1] not in B or H[2 * p + 1 - ch[p]][2] not in C for p in range(D)): return True
    return False

def tight_exact(H):
    idx = {}
    for e in H:
        for f in range(3): idx.setdefault((f, e[f]), len(idx))
    n = len(idx)
    rows = [[Fraction(0)] * n for _ in H]
    for r, e in zip(rows, H):
        for f in range(3): r[idx[(f, e[f])]] = Fraction(1)
    piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        inv = 1 / rows[rk][c]; rows[rk] = [v * inv for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                t = rows[i][c]; rows[i] = [a - t * b for a, b in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        v = [Fraction(0)] * n; v[fcol] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -rows[i][fcol]
        assert all(sum(v[idx[(f, e[f])]] for f in range(3)) == 0 for e in H)
        basis.append(v)
    for f in range(3):
        vals = [k for k in idx if k[0] == f]
        for a, b in itertools.combinations(vals, 2):
            if all(v[idx[a]] == v[idx[b]] for v in basis): return False
    return True

_LOC = {}
def local_solutions(D, p, strong):
    # all quadruples (beta_x, gamma_x, beta_y, gamma_y) of supports for a two-cell group with i_p = p
    key = (D, p, strong)
    if key in _LOC: return _LOC[key]
    full = (1 << D) - 1; out = set()
    def O_ok(bx, cx, by, cy):
        return all(((bx >> k) & (cx >> l) & 1) == ((by >> k) & (cy >> l) & 1) for k in range(D) for l in range(D) if k != l)
    for j in range(D):
        if j == p: continue
        S = (1 << p) | (1 << j); subs = [0, 1 << p, 1 << j, S]
        for bx, cx, by, cy in itertools.product(subs, repeat=4):
            diag = (bx & cx) | (by & cy)
            if diag != S: continue                                  # (D) at both indices
            if strong and (0 in (bx, cx, by, cy) or bx | by != S or cx | cy != S): continue
            if O_ok(bx, cx, by, cy): out.add((bx, cx, by, cy))
    P = 1 << p
    for bx, by in itertools.product((0, P), repeat=2):
        for cx in range(full + 1):
            for cy in range(full + 1):
                if not ((bx & cx) | (by & cy)) & P: continue          # (D)
                if O_ok(bx, cx, by, cy):
                    out.add((bx, cx, by, cy))                         # type b
                    out.add((cx, bx, cy, by))                         # type c (transpose)
    _LOC[key] = sorted(out); return _LOC[key]

def pattern_search(H, D, strong=True):
    # groups p = cells 2p, 2p+1; slot (cell, 0) = b-support, (cell, 1) = c-support. WLOG (S) with i_p = p:
    # the rules are invariant under permutations of the D output coordinates.
    edges = []
    for f in (1, 2):
        first = {}
        for x, e in enumerate(H):
            if e[f] in first: edges.append((first[e[f]], x, f - 1))
            else: first[e[f]] = x
    dom = [local_solutions(D, p, strong) for p in range(D)]
    pos = lambda x, s: 2 * (x % 2) + s
    def propagate(dom):
        ch = True
        while ch:
            ch = False
            for a, b, s in edges:
                pa, pb = pos(a, s), pos(b, s); ga, gb = a // 2, b // 2
                A = {q[pa] for q in dom[ga]}; B = {q[pb] for q in dom[gb]}; I = A & B
                if not I: return None
                if len(I) < len(A): dom[ga] = [q for q in dom[ga] if q[pa] in I]; ch = True
                if len(I) < len(B): dom[gb] = [q for q in dom[gb] if q[pb] in I]; ch = True
        return dom
    def rec(dom):
        dom = propagate(list(dom))
        if dom is None: return None
        g = min((p for p in range(D) if len(dom[p]) > 1), key=lambda p: len(dom[p]), default=None)
        if g is None: return [d[0] for d in dom]
        for q in dom[g]:
            nd = list(dom); nd[g] = [q]
            r = rec(nd)
            if r is not None: return r
        return None
    sol = rec(dom)
    if sol is not None: check_model(H, D, sol, strong)
    return sol

def check_model(H, D, sol, strong):
    # direct check of (Z)(D)(O)(S) with i_p = p on the returned supports, and of consistency at shared values
    bsup = {}; csup = {}
    for x, e in enumerate(H):
        q = sol[x // 2]; b, c = q[2 * (x % 2)], q[2 * (x % 2) + 1]
        assert bsup.setdefault(e[1], b) == b and csup.setdefault(e[2], c) == c
    for p in range(D):
        bx, cx, by, cy = sol[p]
        diag = (bx & cx) | (by & cy); assert diag >> p & 1
        for k in range(D):
            for l in range(D):
                if k != l: assert ((bx >> k) & (cx >> l) & 1) == ((by >> k) & (cy >> l) & 1)
        n = bin(diag).count('1'); assert n in (1, 2)
        if n == 2: assert (bx | by | cx | cy) == diag
        else: assert (bx | by) == diag or (cx | cy) == diag or (bx | by | cx | cy) & ~diag == 0

def orbit_job(args):
    D, o, mb, Ms, mode, strong = args
    st = Counter(); pats = []
    for mc in Ms:
        if mb & mc: continue
        H = support(D, mb, mc)
        if not connected(H): continue
        st['connected linear'] += 1
        if has_pim(H, D): continue
        st['no PIM'] += 1
        if mode == 'dump': pats.append(' '.join('%d %d' % (e[1], e[2]) for e in H))
        if mode == 'census' and pattern_search(H, D, strong) is not None:
            st['pattern'] += 1; tg = tight_exact(H); st['pattern tight'] += tg; pats.append((H, tg))
    return o, dict(st), pats

def read_outputs(D):
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'experiments', 's22', 'r722_out' if D == 5 else 'r723_out')
    done = []; pats = []
    for f in sorted(glob.glob(os.path.join(d, 'o*.txt'))):
        for l in open(f):
            if l.startswith('DONE'):
                w = l.split(None, 4); o, a, b = int(w[1]), int(w[2]), int(w[3])
                dic = ast.literal_eval(w[4][:w[4].rindex('}') + 1]); done.append((o, a, b, dic, os.path.basename(f)))
            elif l.startswith('PATTERN'):
                H = ast.literal_eval(l[len('PATTERN '):l.rindex(' tight')]); pats.append((H, l.strip().endswith('True'), os.path.basename(f)))
    return done, pats

if __name__ == '__main__':
    cmd, D = sys.argv[1], int(sys.argv[2]); t0 = time.time()
    Ms = all_matchings(D)
    if cmd == 'orbits':
        reps, order = orbit_reps(D, Ms)
        print('D', D, 'matchings', len(Ms), 'group order', order, 'orbits', len(reps), 'orbit sizes sum', sum(s for _, s in reps), '%.0fs' % (time.time() - t0))
    elif cmd == 'dump':
        # writes every connected linear support without PIM (orbit representative x all second matchings) to the
        # file given as third argument, one per line, for audit_subrank_paper_appC_search.c
        reps, order = orbit_reps(D, Ms); tot = Counter(); out = open(sys.argv[3], 'w')
        with Pool(2) as P:
            for o, st, lines in P.imap_unordered(orbit_job, [(D, o, m, Ms, cmd, True) for o, (m, _) in enumerate(reps)]):
                tot.update(st)
                for l in lines: print(l, file=out)
        out.close(); print('TOTAL D', D, 'dump', dict(tot), '%.0fs' % (time.time() - t0))
    elif cmd == 'checksat':
        # re-checks the 'SAT' lines printed by the C search: model check, PIM, exact tightness
        res = Counter()
        for l in open(sys.argv[3]):
            if not l.startswith('SAT'): continue
            a, b = l[4:].split('|'); v = list(map(int, a.split())); w = list(map(int, b.split()))
            H = [(x // 2, v[2 * x], v[2 * x + 1]) for x in range(2 * D)]; sol = [tuple(w[4 * p:4 * p + 4]) for p in range(D)]
            check_model(H, D, sol, False); res['model ok'] += 1; res['connected'] += connected(H)
            res['no PIM'] += not has_pim(H, D); res['tight (exact)'] += tight_exact(H)
        print('D', D, 'checksat', sys.argv[3], dict(res))
    elif cmd in ('filters', 'census'):
        strong = not (len(sys.argv) > 3 and sys.argv[3] == 'literal')
        reps, order = orbit_reps(D, Ms)
        tot = Counter(); per = []
        with Pool(2) as P:
            for o, st, pats in P.imap_unordered(orbit_job, [(D, o, m, Ms, cmd, strong) for o, (m, _) in enumerate(reps)]):
                tot.update(st); per.append((st.get('connected linear', 0), st.get('no PIM', 0), st.get('pattern', 0)))
                print('orbit', o, st, '%.0fs' % (time.time() - t0), flush=True)
                for H, tg in pats: print('PATTERN', H, 'tight', tg, flush=True)
        print('TOTAL D', D, cmd, 'strong' if strong else 'literal', dict(tot), 'per-orbit multiset', sorted(per), '%.0fs' % (time.time() - t0))
    elif cmd == 'outputs':
        done, pats = read_outputs(D)
        tot = Counter(); cov = {}; per = Counter()
        for o, a, b, dic, f in done:
            cov.setdefault(o, []).append((a, min(b, len(Ms)), f))
            for k, v in dic.items(): tot[k] += v; per[(o, k)] += v
        bad = []
        for o in sorted(cov):
            iv = sorted(cov[o]); e = 0
            for a, b, f in iv:
                if a != e: bad.append((o, a, e, f))
                e = max(e, b)
            if e != len(Ms): bad.append((o, 'end', e))
        print('D', D, 'matchings', len(Ms), 'orbits with output', len(cov), 'DONE lines', len(done), 'coverage problems (gap or overlap)', bad)
        print('totals of DONE lines', dict(tot))
        print('per-orbit multiset', sorted((per[(o, 'connected linear')], per[(o, 'no PIM')], per[(o, 'pattern SAT, no PIM')]) for o in cov))
        print('PATTERN lines', len(pats), 'distinct', len({tuple(H) for H, _, _ in pats}), 'reported tight', sum(t for _, t, _ in pats))
        res = Counter()
        for H, t, f in pats:
            res['linear'] += all(sum(x[k] == y[k] for k in range(3)) <= 1 for x, y in itertools.combinations(H, 2))
            res['connected'] += connected(H); res['no PIM'] += not has_pim(H, D)
            res['pattern (strong) found by audit search'] += pattern_search(H, D, True) is not None
            res['pattern (literal) found by audit search'] += pattern_search(H, D, False) is not None
            res['tight (exact, fractions)'] += tight_exact(H)
        print('re-test of PATTERN supports', dict(res), '%.0fs' % (time.time() - t0))
    elif cmd == 'sample':
        N, seed = int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed)
        reps, order = orbit_reps(D, Ms); st = Counter()
        while st['no PIM'] < N:
            mb = rng.choice(reps)[0]; mc = rng.choice(Ms)
            if mb & mc: continue
            H = support(D, mb, mc)
            if not connected(H) or has_pim(H, D): continue
            st['no PIM'] += 1
            s = pattern_search(H, D, True) is not None; l = pattern_search(H, D, False) is not None
            st['strong pattern'] += s; st['literal pattern'] += l
            if s or l: st['of these tight'] += tight_exact(H)
        print('D', D, 'sample', dict(st), '%.0fs' % (time.time() - t0))
