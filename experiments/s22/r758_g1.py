# Round 758: G1 abstract analysis. p = group 0 (S {0,1}, sdr 0), p' = group 1 (S {0,1}, sdr 1), child r = group 2
# (S {2,0}, sdr 2, owner p). Cells: x=(0,bx,cx), xb=(0,bxb,cxb), y=(1,by,cy), yb=(1,byb,cyb), u=(2,bx,cy), ub=(2,bub,cub).
# u's vectors exactly on e_0; x's b on e_0 exactly, y's c on e_0 exactly. Enumerate further pair sharings.
import itertools
from r725_red import reduced_model
from r666_lin import tight_lp
opts = [(frozenset(s), '') for s in itertools.combinations(range(3), 2)] + [(frozenset([i]), f) for i in range(3) for f in 'bc']
kidx = lambda S, f='': next(k for k, o in enumerate(opts) if o == (frozenset(S), f))
cells = ['x', 'xb', 'y', 'yb', 'u', 'ub']; grp = {'x': 0, 'xb': 0, 'y': 1, 'yb': 1, 'u': 2, 'ub': 2}
res = []
for bs in [None, ('xb', 'y'), ('xb', 'yb')]:
    for cs in [None, ('x', 'yb'), ('xb', 'yb')]:
        if bs and cs and set(bs) == set(cs): continue
        bl = {c: k for k, c in enumerate(cells)}; cl = {c: k for k, c in enumerate(cells)}
        bl['u'] = bl['x']; cl['u'] = cl['y']
        if bs: bl[bs[1]] = bl[bs[0]]
        if cs: cl[cs[1]] = cl[cs[0]]
        # relabel to consecutive
        bv = {v: k for k, v in enumerate(sorted(set(bl.values())))}; cv = {v: k for k, v in enumerate(sorted(set(cl.values())))}
        H = [(grp[c], bv[bl[c]], cv[cl[c]]) for c in cells]
        fix = {0: kidx([0, 1]), 1: kidx([0, 1]), 2: kidx([0, 2])}
        za = {}
        for t in range(3):
            za[('b', bv[bl['x']], t)] = (t == 0); za[('c', cv[cl['y']], t)] = (t == 0)
        sol = reduced_model(H, fix=fix, zassign=za, want_z=True)
        sdr_ok = sol is not None and sol[3] == [0, 1, 2]
        if sol is not None and not sdr_ok:
            # force sdr by trying: accept any solution, record sdr
            pass
        X = {c: H[cells.index(c)] for c in cells}
        L = []
        for a in ('x', 'xb'):
            for b in ('y', 'yb'):
                A, B = X[a], X[b]
                if A[1] == B[1] or A[2] == B[2]: continue
                ua = 'xb' if a == 'x' else 'x'; ubb = 'yb' if b == 'y' else 'y'
                if any(X[w][1] in (A[1], B[1]) and X[w][2] in (A[2], B[2]) for w in (ua, ubb)): continue
                L.append((a, b))
        prot = [c for c in L if c != ('x', 'y')]
        res.append((bs, cs, sol is not None, sol[3] if sol else None, tight_lp(H), L, prot))
for r in res: print(r)
