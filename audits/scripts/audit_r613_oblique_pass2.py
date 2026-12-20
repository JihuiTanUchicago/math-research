#!/usr/bin/env python3
"""Audit run 322, row 26c-21l pass 2: machine test of R124 (round 613 of
proofs/SLICE_STRENGTH_FQ_CLAUDE.md): support-level obliqueness is NP-complete.

Written from the text of the round only (no author script read).
t0: the order solver (DPLL on 'a before b' variables with transitivity)
    against brute force over all triples of permutations on random supports
    in [3]^3; and the k = 2 statement (orderable iff partial matching).
t1: the reduction: for NAE-3SAT formulas, build the support and decide
    antichain-orderability with the solver; compare with NAE-satisfiability
    by brute force. Every ordering found is re-verified from the definition.
t2: the completeness construction of the proof (positions with sum K, pair
    groups ordered by the assignment) is built explicitly for satisfiable
    formulas and verified from the definition.
Python 3 standard library only.
"""
import itertools, random, sys
sys.setrecursionlimit(100000)

def is_antichain(phi, rank):
    # rank[f][index] = position in the order of part f
    for e, g in itertools.combinations(phi, 2):
        le = all(rank[f][e[f]] <= rank[f][g[f]] for f in range(len(e)))
        ge = all(rank[f][e[f]] >= rank[f][g[f]] for f in range(len(e)))
        if le or ge:
            return False
    return True

class Solver:
    """DPLL with unit propagation; clauses are lists of nonzero ints."""
    def __init__(self, nvars, clauses, prio):
        self.n = nvars; self.cl = clauses; self.prio = prio
        self.occ = {}
        for i, c in enumerate(clauses):
            for l in c:
                self.occ.setdefault(l, []).append(i)
        self.val = [0] * (nvars + 1)
        self.trail = []
        self.nodes = 0
    def value(self, l):
        v = self.val[abs(l)]
        return v if l > 0 else -v
    def assign(self, l):
        # returns False on conflict
        queue = [l]
        while queue:
            l = queue.pop()
            v = self.value(l)
            if v == 1: continue
            if v == -1: return False
            self.val[abs(l)] = 1 if l > 0 else -1
            self.trail.append(abs(l))
            for i in self.occ.get(-l, ()):
                c = self.cl[i]
                unit = None; sat = False; cnt = 0
                for m in c:
                    w = self.value(m)
                    if w == 1: sat = True; break
                    if w == 0:
                        cnt += 1; unit = m
                        if cnt > 1: break
                if sat or cnt > 1: continue
                if cnt == 0: return False
                queue.append(unit)
        return True
    def undo(self, mark):
        while len(self.trail) > mark:
            self.val[self.trail.pop()] = 0
    def solve(self, limit=2000000):
        for c in self.cl:
            if len(c) == 0: return False
        for c in self.cl:
            if len(c) == 1 and not self.assign(c[0]): return False
        return self.rec(limit)
    def rec(self, limit):
        self.nodes += 1
        if self.nodes > limit: raise RuntimeError('node limit')
        v = next((u for u in self.prio if self.val[u] == 0), None)
        if v is None: return True
        for l in (v, -v):
            mark = len(self.trail)
            if self.assign(l) and self.rec(limit): return True
            self.undo(mark)
        return False

def orderable(phi, groups=()):
    """Decide whether some total orders of the three index sets make phi an
    antichain. Returns (True, rank) or (False, None). groups: pairs of indices
    (part, a, b) on which to branch first."""
    k = len(phi[0])
    idx = [sorted({e[f] for e in phi}) for f in range(k)]
    var = {}
    def lit(f, a, b):  # literal 'a before b' in part f
        if a < b:
            key = (f, a, b); s = 1
        else:
            key = (f, b, a); s = -1
        if key not in var: var[key] = len(var) + 1
        return s * var[key]
    clauses = []
    for e, g in itertools.combinations(phi, 2):
        d = [f for f in range(k) if e[f] != g[f]]
        clauses.append([lit(f, g[f], e[f]) for f in d])  # not e <= g
        clauses.append([lit(f, e[f], g[f]) for f in d])  # not g <= e
    for f in range(k):
        for a, b, c in itertools.combinations(idx[f], 3):
            x, y, z = lit(f, a, b), lit(f, b, c), lit(f, c, a)
            clauses.append([-x, -y, -z]); clauses.append([x, y, z])
    first = [abs(lit(f, a, b)) for (f, a, b) in groups]
    rest = [v for v in range(1, len(var) + 1) if v not in set(first)]
    S = Solver(len(var), clauses, first + rest)
    if not S.solve(): return False, None
    rank = []
    for f in range(k):
        r = {a: sum(1 for b in idx[f] if b != a and S.value(lit(f, b, a)) == 1) for a in idx[f]}
        assert sorted(r.values()) == list(range(len(idx[f])))
        rank.append(r)
    assert is_antichain(phi, rank)
    return True, rank

def brute(phi, sizes):
    for perms in itertools.product(*[itertools.permutations(range(s)) for s in sizes]):
        if is_antichain(phi, [dict(enumerate(p)) for p in perms]): return True
    return False

def t0():
    rnd = random.Random(1)
    n = 0; yes = 0
    for _ in range(150):
        cells = list(itertools.product(range(3), repeat=3))
        phi = rnd.sample(cells, rnd.randint(2, 7))
        a = brute(phi, (3, 3, 3)); b, _ = orderable(phi)
        assert a == b, phi
        n += 1; yes += a
    # k = 2: orderable iff partial matching
    m = 0
    for _ in range(300):
        cells = list(itertools.product(range(4), repeat=2))
        phi = rnd.sample(cells, rnd.randint(2, 5))
        pm = len({e[0] for e in phi}) == len(phi) and len({e[1] for e in phi}) == len(phi)
        assert brute(phi, (4, 4)) == pm
        m += 1
    print('t0 ok: solver = brute force on %d supports in [3]^3 (%d orderable); k = 2: orderable iff partial matching on %d supports in [4]^2' % (n, yes, m))

def build(formula):
    """formula: list of clauses, clause = 3 literals (variable, sign), the
    literal at position f lives in part f. Returns (phi, groups, triples) with
    groups: list of (part, idx0, idx1, variable) meaning variable true iff
    idx0 before idx1; triples: list of (list of 3 'slots', elements) for t2."""
    cnt = [0, 0, 0]
    def fresh(f):
        cnt[f] += 1; return cnt[f] - 1
    groups = []   # (part, i0, i1, var)
    phi = []; triples = []
    occ = {}
    def newgroup(f, v):
        g = (f, fresh(f), fresh(f), v); groups.append(g); return len(groups) - 1
    for cl in formula:
        gs = [newgroup(f, cl[f][0]) for f in range(3)]
        e1 = []; e2 = []
        for f in range(3):
            _, i0, i1, _ = groups[gs[f]]
            if cl[f][1]: e1.append(i0); e2.append(i1)
            else: e1.append(i1); e2.append(i0)
        phi += [tuple(e1), tuple(e2)]
        triples.append([('g', gs[0]), ('g', gs[1]), ('g', gs[2])])
        for f in range(3): occ.setdefault(cl[f][0], []).append(gs[f])
    singles = []
    def copy(A, B):
        fa, a0, a1, _ = groups[A]; fb, b0, b1, _ = groups[B]
        assert fa != fb
        fc = 3 - fa - fb; c = fresh(fc); singles.append((fc, c))
        e1 = [None] * 3; e2 = [None] * 3
        e1[fa] = a0; e1[fb] = b1; e1[fc] = c
        e2[fa] = a1; e2[fb] = b0; e2[fc] = c
        phi.extend([tuple(e1), tuple(e2)])
        t = [None] * 3; t[fa] = ('g', A); t[fb] = ('g', B); t[fc] = ('s', len(singles) - 1)
        triples.append(t)
    for v, gl in occ.items():
        for A, B in zip(gl, gl[1:]):
            if groups[A][0] != groups[B][0]: copy(A, B)
            else:
                I = newgroup((groups[A][0] + 1) % 3, v)
                copy(A, I); copy(I, B)
    assert len(set(phi)) == len(phi)
    return phi, groups, singles, triples

def nae_sat(formula, nv):
    for a in itertools.product((0, 1), repeat=nv):
        if all(len({a[v] ^ (not s) for v, s in cl}) == 2 for cl in formula):
            return a
    return None

def completeness(formula, nv, a, rnd):
    """The ordering of the proof: positions with sum K on every triple."""
    phi, groups, singles, triples = build(formula)
    K = 10 ** 9
    pos = {}
    # last slot of every triple is determined: choose which slot is 'dependent':
    # clause triple: its third group; copy triple: its singleton (both are in no
    # other triple before being fixed? a clause's third group can be in copy
    # triples, where the singleton is the dependent slot: fine).
    for i in range(len(groups)): pos[('g', i)] = None
    order = []
    ncl = len(formula)
    for j, t in enumerate(triples):
        dep = t[2] if j < ncl else next(s for s in t if s[0] == 's')
        for s in t:
            if s != dep and pos.get(s) is None: pos[s] = rnd.randrange(10 ** 6, 10 ** 8)
        pos[dep] = K - sum(pos[s] for s in t if s != dep)
    rank = [dict(), dict(), dict()]
    keyed = [[], [], []]
    for i, (f, i0, i1, v) in enumerate(groups):
        p = pos[('g', i)]
        first, second = (i0, i1) if a[v] else (i1, i0)
        keyed[f] += [((p, 0), first), ((p, 1), second)]
    for i, (f, c) in enumerate(singles):
        keyed[f].append(((pos[('s', i)], 0), c))
    for f in range(3):
        ps = [k[0][0] for k in keyed[f]]
        # positions injective per part (pair groups count once)
        assert len(set(ps)) == len(ps) - sum(1 for g in groups if g[0] == f)
        for r, (_, ix) in enumerate(sorted(keyed[f])): rank[f][ix] = r
    return is_antichain(phi, rank), len(phi)

def t1_t2():
    rnd = random.Random(2)
    forms = []
    # all formulas with 3 variables, clauses on (x, y, z) in this order: unsat iff all 4 sign classes
    base = [[(0, 1), (1, 1), (2, 1)], [(0, 1), (1, 1), (2, 0)], [(0, 1), (1, 0), (2, 1)], [(0, 0), (1, 1), (2, 1)]]
    forms.append((base, 3))
    for drop in range(4): forms.append((base[:drop] + base[drop + 1:], 3))
    for _ in range(45):
        nv = rnd.randint(3, 4); m = rnd.randint(2, 6)
        f = []
        for _ in range(m):
            vs = rnd.sample(range(nv), 3)
            f.append([(v, rnd.randint(0, 1)) for v in vs])
        forms.append((f, nv))
    for _ in range(40):   # dense formulas on 3 variables: many are not NAE-satisfiable
        m = rnd.randint(4, 7)
        f = [[(v, rnd.randint(0, 1)) for v in rnd.sample(range(3), 3)] for _ in range(m)]
        forms.append((f, 3))
    sat = unsat = 0; maxel = 0; t2n = 0
    for f, nv in forms:
        a = nae_sat(f, nv)
        phi, groups, singles, triples = build(f)
        maxel = max(maxel, len(phi))
        ok, rank = orderable(phi, [(g[0], g[1], g[2]) for g in groups])
        assert ok == (a is not None), (f, ok, a)
        if ok:
            sat += 1
            # soundness direction on the ordering found: read off an assignment
            b = {}
            for (pf, i0, i1, v) in groups:
                val = rank[pf][i0] < rank[pf][i1]
                assert b.setdefault(v, val) == val     # copies force equality
            assert all(len({b[v] ^ (not s) for v, s in cl}) == 2 for cl in f)
            good, _ = completeness(f, nv, a, rnd); assert good; t2n += 1
        else: unsat += 1
    print('t1 ok: support antichain-orderable iff formula NAE-satisfiable on %d formulas (%d satisfiable, %d not); up to %d support elements; assignment read off every ordering found' % (len(forms), sat, unsat, maxel))
    print('t2 ok: the position-sum ordering of the completeness proof is an antichain ordering on %d satisfiable formulas' % t2n)

if __name__ == '__main__':
    t0(); t1_t2()
