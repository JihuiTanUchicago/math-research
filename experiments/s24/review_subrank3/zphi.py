import itertools, random, sys
from fractions import Fraction
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType

def build(clauses, seed=0):
    # clauses: list of tuples of literals (var, sign) ; sign True = positive
    rng = random.Random(seed)
    occ = {}  # var -> list of (clause idx, literal idx, sign)
    for c, cl in enumerate(clauses):
        for i, (x, s) in enumerate(cl):
            occ.setdefault(x, []).append((c, i, s))
    verts = []  # ('cyc',x,pos) or ('cl',c)
    edges = []  # (u,v,colour)
    att = {}  # (c,i) -> vertex
    for x, L in occ.items():
        k = len(L); n = 4*k
        pres = {}
        for j, (c, i, s) in enumerate(L):
            pos = 4*j+1 if s else 4*j
            att[(c, i)] = ('cyc', x, pos)
            pres[pos] = i+1
        # colour cycle edges e_p = (v_p, v_{p+1}) by backtracking
        cols = [None]*n
        def ok(p, col):
            # edges at vertex p+1: e_p, e_{p+1}; at vertex p: e_{p-1}, e_p
            for vtx in (p, (p+1) % n):
                if vtx in pres and pres[vtx] == col: return False
            if cols[(p-1) % n] == col or cols[(p+1) % n] == col: return False
            return True
        order = list(range(n))
        def bt(idx):
            if idx == n: return True
            p = order[idx]
            cs = [1, 2, 3]; rng.shuffle(cs)
            for col in cs:
                if ok(p, col):
                    cols[p] = col
                    if bt(idx+1): return True
                    cols[p] = None
            return False
        assert bt(0)
        for p in range(n):
            verts.append(('cyc', x, p))
            edges.append((('cyc', x, p), ('cyc', x, (p+1) % n), cols[p]))
    for c, cl in enumerate(clauses):
        verts.append(('cl', c))
        for i in range(3):
            edges.append((('cl', c), att[(c, i)], i+1))
    # cells
    cells = {}
    for v in verts:
        cells[v] = [None, None, None]
    for eid, (u, v, col) in enumerate(edges):
        for w in (u, v):
            assert cells[w][col-1] is None, (w, col)
            cells[w][col-1] = ('e', eid)
    for v in verts:
        for f in range(3):
            if cells[v][f] is None: cells[v][f] = ('priv', v, f)
    Z = [tuple(cells[v]) for v in verts]
    t = sum(2*len(L) for L in occ.values())
    return Z, t

def check_struct(Z):
    for f in range(3):
        cnt = {}
        for z in Z: cnt[z[f]] = cnt.get(z[f], 0)+1
        assert max(cnt.values()) <= 2
    for a, b in itertools.combinations(Z, 2):
        assert sum(a[f] == b[f] for f in range(3)) <= 1

def tight(Z):
    # solve u_f(values) with sum zero on cells, generic solution injective?
    vals = sorted({(f, z[f]) for z in Z for f in range(3)}, key=str)
    idx = {v: i for i, v in enumerate(vals)}
    import sympy
    M = sympy.zeros(len(Z), len(vals))
    for r, z in enumerate(Z):
        for f in range(3): M[r, idx[(f, z[f])]] = 1
    ns = M.nullspace()
    rng = random.Random(1)
    u = sum((rng.randint(-10**6, 10**6)*v for v in ns), sympy.zeros(len(vals), 1))
    for f in range(3):
        us = [u[idx[v]] for v in vals if v[0] == f]
        if len(set(us)) != len(us): return False
    return True

def nu_ind_ge(Z, k):
    vals = sorted({(f, z[f]) for z in Z for f in range(3)}, key=str)
    n = len(Z); vid = {v: n+1+i for i, v in enumerate(vals)}
    s = Glucose4(); top = n+len(vals)
    has = {v: [] for v in vals}
    for i, z in enumerate(Z):
        for f in range(3): has[(f, z[f])].append(i+1)
    for v, L in has.items():
        for a, b in itertools.combinations(L, 2): s.add_clause([-a, -b])
        s.add_clause([-vid[v]] + L)
        for a in L: s.add_clause([-a, vid[v]])
    for i, z in enumerate(Z):
        s.add_clause([i+1] + [-vid[(f, z[f])] for f in range(3)])
    enc = CardEnc.atleast(list(range(1, n+1)), bound=k, top_id=top, encoding=EncType.seqcounter)
    for c in enc.clauses: s.add_clause(c)
    return s.solve()

def nu_ind(Z):
    k = 0
    while nu_ind_ge(Z, k+1): k += 1
    return k

def nu_all(Z):
    # matching number (distinct in all coords)
    vals = sorted({(f, z[f]) for z in Z for f in range(3)}, key=str)
    n = len(Z)
    def ge(k):
        s = Glucose4(); has = {}
        for i, z in enumerate(Z):
            for f in range(3): has.setdefault((f, z[f]), []).append(i+1)
        for L in has.values():
            for a, b in itertools.combinations(L, 2): s.add_clause([-a, -b])
        enc = CardEnc.atleast(list(range(1, n+1)), bound=k, top_id=n, encoding=EncType.seqcounter)
        for c in enc.clauses: s.add_clause(c)
        return s.solve()
    k = 0
    while ge(k+1): k += 1
    return k

if __name__ == '__main__':
    X = [((0, True),)*3, ((0, False),)*3]
    for seed in range(3):
        Z, t = build(X, seed)
        check_struct(Z)
        print('26-cell:', len(Z), 't', t, 'tight', tight(Z), 'nu_ind', nu_ind(Z), 'matching nu', nu_all(Z))
    # random multiset formulas: nu_ind == t iff satisfiable
    rng = random.Random(5); bad = 0; tot = 0
    for trial in range(300):
        nv = rng.randint(1, 3); m = rng.randint(1, 4)
        cls = [tuple((rng.randrange(nv), rng.random() < .5) for _ in range(3)) for _ in range(m)]
        Z, t = build(cls, trial); check_struct(Z)
        used = sorted({x for cl in cls for x, _ in cl})
        sat = any(all(any(a[used.index(x)] == s for x, s in cl) for cl in cls) for a in itertools.product([False, True], repeat=len(used)))
        r = nu_ind_ge(Z, t); r1 = nu_ind_ge(Z, t+1)
        ti = tight(Z) if trial % 10 == 0 else True
        tot += 1
        if r != sat or r1 or not ti: bad += 1; print('BAD', cls, sat, r, r1, ti)
    print('random multiset tests', tot, 'bad', bad)
