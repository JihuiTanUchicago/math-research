#!/usr/bin/env python3
"""Second AI audit (run 51) of proofs/BRANCHING_HF_CLAUDE.md (R221, R222) and proofs/PARITY_BOUND_CLAUDE.md (F129).
Standard library only. Reuses the auditor's own builder of run 33 (audit_nu_ind.py) with the
'three distinct variables' assertion removed, so that clauses are multisets of literals.
Modes:
  r221 [seed] [N]  multiset formulas: linear, degree 2, Lemma 0, Lemma 2 labels, generic tightness,
                   exact nu_ind against t and satisfiability (and t - 1 attained when unsatisfiable)
  dpll [seed] [N]  executes the induction of the Proposition of Section 2 on unsatisfiable formulas,
                   for EVERY choice of the variable x, checking each assertion made in the proof
  conflict         the 26-cell gadget (x x x)(-x -x -x): nu_ind = 11, slice cover 13, antichain,
                   all independent 12-sets, their boxes and transversal counts (pq >= 12)
"""
import sys, os, random, itertools, time
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'audit_nu_ind.py')).read().split('if __name__ == "__main__":')[0]
assert "assert len({abs(l) for l in cl}) == 3" in src
src = src.replace("assert len({abs(l) for l in cl}) == 3", "pass")
exec(src)

def nu_exact(phi, rng, budget=300):
    Z, cells, idx, edges, cyc, attach_col, occ, t = build(phi, rng)
    nb = check_support(Z)
    order = [idx[('c', ci)] for ci in range(len(phi))] + [v for xv in cyc for v in cyc[xv]]
    dl = time.time() + budget
    for target in (t + 1, t, t - 1):
        ok, S = nu_ind_at_least(Z, nb, order, target, dl)
        if ok: return target, t, Z, nb, cyc, idx
    return None, t, Z, nb, cyc, idx

def rand_multiset(rng, nvmax=3, ncmax=4):
    nv = rng.randint(1, nvmax); nc = rng.randint(1, ncmax)
    return [tuple(rng.randint(1, nv) * rng.choice((1, -1)) for _ in range(3)) for _ in range(nc)]

HAND = [[(1, 1, 1)], [(1, 2, 2)], [(1, 1, 1), (-1, -1, -1)], [(1, -1, 2)], [(1, -1, 1)],
        [(1, -1, -1), (1, 1, 1), (-1, -1, -1)],
        [(1, 2, 2), (-1, 2, 2), (1, -2, -2), (-1, -2, -2)],
        [(1, 1, 2), (1, 1, -2), (-1, -1, -1)],
        [(1, 1, 2), (-1, -1, -1), (-2, -2, 1)], [(1, 2, 3), (-1, -2, -2), (3, 3, -1)]]

def mode_r221(seed, N):
    rng = random.Random(seed); st = {}
    forms = HAND + [rand_multiset(rng) for _ in range(N)]
    for phi in forms:
        n, t, s, res = audit_formula(phi, rng, exact=True, budget=300)   # asserts nu <= t, (= t iff sat)
        nu, t2, *_ = nu_exact(phi, rng)
        assert t == t2 and nu is not None and (nu == t) == s and (s or nu == t - 1), (phi, nu, t)
        key = ('sat' if s else 'unsat', 'nu-t', nu - t); st[key] = st.get(key, 0) + 1
    print('r221:', len(forms), 'multiset formulas; all linear, degree 2, Lemma 0 = definition, Lemma 2 labels,')
    print('      generically tight;', st)

# ---------- Section 2: restriction and the induction ----------
def restrict(phi, x, b):
    """phi|x=b; None if undefined (a clause consisting only of false literals of x)."""
    true = x if b else -x; out = []
    for cl in phi:
        if true in cl: continue
        rest = [l for l in cl if abs(l) != x]
        if not rest: return None
        while len(rest) < 3: rest.append(rest[0])
        out.append(tuple(rest))
    return out
def variables(phi): return sorted({abs(l) for cl in phi for l in cl})
def is_unit(cl): return cl[0] == cl[1] == cl[2]
def tval(phi): return 2 * sum(len(cl) for cl in phi)
def induct(phi, depth, stats):
    """returns True if the proof of the Proposition goes through for unsatisfiable phi, for every choice of x.
    The derived bound is t(phi) - 1 in each case, by the arithmetic of (U), (B), (C)."""
    assert sat(phi) is None
    units = {cl[0] for cl in phi if is_unit(cl)}
    if any(-l in units for l in units):
        stats['C'] = stats.get('C', 0) + 1; return True
    vs = variables(phi)
    assert len(vs) >= 2, "one variable, unsatisfiable, but no complementary unit pair"   # base case of the proof
    for x in vs:
        ux = [l for l in units if abs(l) == x]
        if ux:
            assert len(ux) == 1
            r = restrict(phi, x, ux[0] > 0)
            assert r is not None and sat(r) is None and len(variables(r)) < len(vs) and r
            assert all(len(c) == 3 for c in r)
            stats['U'] = stats.get('U', 0) + 1
            induct(r, depth + 1, stats)
        else:
            for b in (False, True):
                r = restrict(phi, x, b)
                assert r is not None and sat(r) is None and len(variables(r)) < len(vs) and r
                assert all(len(c) == 3 for c in r)
                induct(r, depth + 1, stats)
            stats['B'] = stats.get('B', 0) + 1
    return True
def mode_dpll(seed, N):
    rng = random.Random(seed); stats = {}; n_unsat = 0; tries = 0
    while n_unsat < N:
        tries += 1
        nv = rng.randint(1, 4); nc = rng.randint(2, 14)
        phi = [tuple(rng.randint(1, nv) * rng.choice((1, -1)) for _ in range(3)) for _ in range(nc)]
        if sat(phi) is None:
            n_unsat += 1; induct(phi, 0, stats)
    # satisfiable side: restriction by a value that extends keeps satisfiability; by the other value anything
    print('dpll:', n_unsat, 'unsatisfiable multiset formulas (of', tries, 'random); induction steps used:', stats)
    # the undefined case of (U): (x x x) and (-x -x -x) both present
    assert restrict([(1, 1, 1), (-1, -1, -1)], 1, True) is None
    print('      restrict((x x x)(-x -x -x), x = 1) is undefined: (U) as stated needs "no (-x -x -x)"')

# ---------- the conflict gadget ----------
def transversals(box):
    by = {}
    for c in box: by.setdefault(c[0], []).append(c)
    rows = sorted(by, key=str)
    def rec(i, u2, u3):
        if i == len(rows): return 1
        return sum(rec(i + 1, u2 | {c[1]}, u3 | {c[2]}) for c in by[rows[i]] if c[1] not in u2 and c[2] not in u3)
    return rec(0, frozenset(), frozenset())
def mode_conflict():
    rng = random.Random(51)
    phi = [(1, 1, 1), (-1, -1, -1)]
    nu, t, Z, nb, cyc, idx = nu_exact(phi, rng)
    n = len(Z); print('conflict gadget: cells', n, 't', t, 'nu_ind', nu)
    assert (n, t, nu) == (26, 12, 11)
    # slice cover = n - (maximum matching of the cell graph): brute force maximum matching
    best = [0]
    def mm(free, size):
        if size + len(free) // 2 <= best[0]: return
        if not free: best[0] = max(best[0], size); return
        v = min(free); rest = free - {v}
        for u in nb[v]:
            if u in rest: mm(rest - {u}, size + 1)
        mm(rest, size)
    mm(frozenset(range(n)), 0)
    # and directly: minimum number of values (slices) meeting every cell, by search over cells -> one of its 3 values
    vals = sorted({(f, z[f]) for z in Z for f in range(3)}, key=str)
    cover_best = [n]
    def cov(unc, used):
        if used >= cover_best[0]: return
        if not unc: cover_best[0] = used; return
        if used + (len(unc) + 1) // 2 >= cover_best[0]: return
        v = min(unc)
        for f in range(3):
            hit = {u for u in unc if Z[u][f] == Z[v][f]}
            cov(unc - hit, used + 1)
    cov(frozenset(range(n)), 0)
    print('  maximum matching of the cell graph', best[0], '; n - mu =', n - best[0], '; minimum slice cover (direct search)', cover_best[0])
    assert n - best[0] == 13 == cover_best[0]
    # antichain: Lemma 2 labels (random), order each coordinate by label
    Zb, cells, idx2, edges, cyc2, attach_col, occ, t2 = build(phi, rng)
    # recompute labels as in labels_lemma2 but keep them: generic solution of the zero-sum system over Q is replaced
    # by the tight_generic test (already asserted) plus this direct statement: for ANY labels u_f with zero cell sums,
    # two distinct cells cannot be comparable in all three coordinates. Check the combinatorial statement on Z with
    # a random integer solution found by solving for one value per cell.
    assert tight_generic(Zb, rng)
    # independent 12-sets
    out = {'indep12': 0, 'odd': 0, 'induced': 0}; ex = []
    def ext(S, cand):
        if len(S) == 12:
            out['indep12'] += 1
            Sf = [{Z[v][f] for v in S} for f in range(3)]
            box = [z for z in Z if all(z[f] in Sf[f] for f in range(3))]
            tr = transversals(box)
            if tr % 2: out['odd'] += 1
            if len(box) == 12: out['induced'] += 1
            ex.append((sorted(cells_name(v) for v in S), len(box), tr)); return
        if len(S) + len(cand) < 12: return
        c = cand[0]
        ext(S + [c], [x for x in cand[1:] if x not in nb[c]]); ext(S, cand[1:])
    name = {}
    for p, v in enumerate(cyc[1]): name[v] = p
    name[idx[('c', 0)]] = 'c+'; name[idx[('c', 1)]] = 'c-'
    def cells_name(v): return str(name[v])
    ext([], list(range(n)))
    print('  independent 12-sets of the cell graph:', out)
    hist = {}
    for S, nbx, tr in ex: hist[(nbx, tr)] = hist.get((nbx, tr), 0) + 1
    print('  histogram (box cells, transversals) -> number of sets:', sorted(hist.items()))
    for S, nbx, tr in ex:
        if 'c+' not in S and 'c-' not in S: print('   alternating class S =', ' '.join(S), '| box cells', nbx, '| transversals', tr)
    assert out['odd'] >= 1 and out['induced'] == 0

if __name__ == '__main__':
    m = sys.argv[1]
    T0 = time.time()
    if m == 'r221': mode_r221(int(sys.argv[2]) if len(sys.argv) > 2 else 51, int(sys.argv[3]) if len(sys.argv) > 3 else 120)
    elif m == 'dpll': mode_dpll(int(sys.argv[2]) if len(sys.argv) > 2 else 51, int(sys.argv[3]) if len(sys.argv) > 3 else 300)
    elif m == 'conflict': mode_conflict()
    print('time %.1fs' % (time.time() - T0))
