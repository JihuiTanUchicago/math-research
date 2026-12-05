#!/usr/bin/env python3
"""Audit run 41: Appendix B of papers/subrank_complexity.tex, slice 1 (lines 188-286 at commit 76e0943):
B-diag/rules, B-red (singletons, over F_2), B-struct, B-share(a), B-prop, B-seg, algebraic part of B-walk, B-rankone.
Independent of the author's scripts.  Usage: python3 audit_lemmaF_slice1.py pattern D [maxsupports] | field D [max]
pattern: two cells per group, all connected linear degree-two supports with D groups (not only tight ones: the
         lemmas tested do not use tightness); every zero pattern with (Z)(D)(O)(S); every type choice and SDR.
field  : supports with groups of size 1 or 2, tight; every full restriction over F_2 (M_p diagonal, D invertible);
         tests Lemma F and the statement S(Z, X) of the singleton part of B-red."""
import sys, itertools, random
from functools import lru_cache

def matchings(n, forbidden):
    # all partial matchings of range(n) avoiding forbidden pairs
    out = []
    def rec(i, used, cur):
        if i == n: out.append(tuple(cur)); return
        if i in used: rec(i + 1, used, cur); return
        rec(i + 1, used, cur)
        for j in range(i + 1, n):
            if j not in used and (i, j) not in forbidden:
                cur.append((i, j)); rec(i + 1, used | {i, j}, cur); cur.pop()
    rec(0, frozenset(), [])
    return out

def supports(sizes):
    grp = [g for g, s in enumerate(sizes) for _ in range(s)]
    n = len(grp)
    forb = {(i, j) for i in range(n) for j in range(i + 1, n) if grp[i] == grp[j]}
    ms = matchings(n, forb)
    for mb in ms:
        sb = set(mb)
        for mc in ms:
            if sb & set(mc): continue
            bv = list(range(n)); cv = list(range(n))
            for i, j in mb: bv[j] = i
            for i, j in mc: cv[j] = i
            yield [(grp[x], bv[x], cv[x]) for x in range(n)]

def connected(cells):
    n = len(cells); par = list(range(n))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a in range(n):
        for b in range(a):
            if any(cells[a][t] == cells[b][t] for t in range(3)): par[f(a)] = f(b)
    return len({f(a) for a in range(n)}) == 1

P = (1 << 61) - 1
def tight(cells):
    # exists injective u_f with u1+u2+u3 = 0 on cells  <=>  no difference u_f(a)-u_f(a') vanishes on the solution space
    names = sorted({(f, c[f]) for c in cells for f in range(3)}); idx = {nm: k for k, nm in enumerate(names)}
    m = len(names); rows = []
    for c in cells:
        r = [0] * m
        for f in range(3): r[idx[(f, c[f])]] = 1
        rows.append(r)
    piv = {}
    for r in rows:
        r = r[:]
        for pc, pr in piv.items():
            if r[pc]:
                k = r[pc]; r = [(a - k * b) % P for a, b in zip(r, pr)]
        nz = [k for k in range(m) if r[k]]
        if not nz: continue
        inv = pow(r[nz[0]], P - 2, P); r = [a * inv % P for a in r]
        for pc in list(piv):
            k = piv[pc][nz[0]]
            if k: piv[pc] = [(a - k * b) % P for a, b in zip(piv[pc], r)]
        piv[nz[0]] = r
    free = [k for k in range(m) if k not in piv]
    rnd = random.Random(1)
    for _ in range(3):
        u = [0] * m
        for k in free: u[k] = rnd.randrange(1, P)
        for pc, pr in piv.items(): u[pc] = (-sum(pr[k] * u[k] for k in free)) % P
        ok = all(u[idx[a]] != u[idx[b]] for a in names for b in names if a < b and a[0] == b[0])
        if ok: return True
    return False

def pims(cells, d):
    by = [[x for x in range(len(cells)) if cells[x][0] == g] for g in range(d)]
    res = []
    for ch in itertools.product(*by):
        B = [cells[x][1] for x in ch]; C = [cells[x][2] for x in ch]
        if len(set(B)) < d or len(set(C)) < d: continue
        if any(x not in ch and cells[x][1] in B and cells[x][2] in C for x in range(len(cells))): continue
        res.append(frozenset(ch))
    return res

def bits(m, d): return [k for k in range(d) if m >> k & 1]

def pair_tuples(d, field):
    V = []; R = range(1 << d)
    for bx in R:
        for cx in R:
            for by in R:
                for cy in R:
                    ok = True; S = 0
                    for k in range(d):
                        for l in range(d):
                            px = (bx >> k & 1) & (cx >> l & 1); py = (by >> k & 1) & (cy >> l & 1)
                            if k != l:
                                if px != py: ok = False; break
                            elif (px ^ py) if field else (px | py): S |= 1 << k
                        if not ok: break
                    if not ok or S == 0: continue
                    if not field:
                        n = bin(S).count('1')
                        if n > 2: continue
                        if n == 2 and ((bx | by | cx | cy) & ~S): continue
                        if n == 1 and ((bx | by) & ~S) and ((cx | cy) & ~S): continue
                    V.append((bx, by, cx, cy, S))
    return V

def solutions(cells, d, V2, field):
    by = [[x for x in range(len(cells)) if cells[x][0] == g] for g in range(d)]
    order = sorted(range(d), key=lambda g: -len(by[g]))
    idx = {}
    def cand(g, bval, cval):
        cs = by[g]
        if len(cs) == 1:
            x = cs[0]
            for i in range(d):
                e = 1 << i
                if bval.get(cells[x][1], e) == e and cval.get(cells[x][2], e) == e: yield ((e,), (e,), e)
            return
        x, y = cs
        key = (bval.get(cells[x][1]), bval.get(cells[y][1]), cval.get(cells[x][2]), cval.get(cells[y][2]))
        mask = tuple(k is not None for k in key)
        if mask not in idx:
            dd = {}
            for t in V2:
                dd.setdefault(tuple(t[i] for i in range(4) if mask[i]), []).append(t)
            idx[mask] = dd
        for t in idx[mask].get(tuple(k for k in key if k is not None), ()):
            yield ((t[0], t[1]), (t[2], t[3]), t[4])
    def rec(n, bval, cval, S):
        if n == d: yield dict(bval), dict(cval), dict(S); return
        g = order[n]
        for bs, cs_, s in cand(g, bval, cval):
            nb = dict(bval); nc = dict(cval)
            for x, b, c in zip(by[g], bs, cs_): nb[cells[x][1]] = b; nc[cells[x][2]] = c
            S[g] = s
            yield from rec(n + 1, nb, nc, S)
        S.pop(g, None)
    yield from rec(0, {}, {}, {})

def sdrs(S, d):
    for perm in itertools.permutations(range(d)):
        if all(S[g] >> perm[g] & 1 for g in range(d)): yield perm

def rank2(rows):
    rows = list(rows); r = 0
    for bit in range(64):
        p = next((k for k in range(r, len(rows)) if rows[k] >> bit & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for k in range(len(rows)):
            if k != r and rows[k] >> bit & 1: rows[k] ^= rows[r]
        r += 1
    return r

# ---------------------------------------------------------------- pattern tests
stats = {}
def bump(k): stats[k] = stats.get(k, 0) + 1
def fail(msg, *a):
    print("FAIL", msg, *a); sys.exit(1)

def pattern_tests(cells, d, bval, cval, S):
    n = len(cells)
    by = [[x for x in range(n) if cells[x][0] == g] for g in range(d)]
    bv = [bval[c[1]] for c in cells]; cv = [cval[c[2]] for c in cells]
    mate = {}
    for g in range(d): mate[by[g][0]] = by[g][1]; mate[by[g][1]] = by[g][0]
    def partner(x, f):
        for y in range(n):
            if y != x and cells[y][f] == cells[x][f]: return y
        return None
    rk2 = [g for g in range(d) if bin(S[g]).count('1') == 2]
    typed = [g for g in range(d) if g not in rk2]
    opts = []
    for g in typed:
        x, y = by[g]; o = []
        if not ((bv[x] | bv[y]) & ~S[g]): o.append('b')
        if not ((cv[x] | cv[y]) & ~S[g]): o.append('c')
        opts.append(o)
    for perm in sdrs(S, d):
        ig = list(perm); owner_of_index = {ig[g]: g for g in range(d)}
        jg = {g: bits(S[g] & ~(1 << ig[g]), d)[0] for g in rk2}
        own = {g: owner_of_index[jg[g]] for g in rk2}
        # B-struct
        for g in rk2:
            x, y = by[g]; i, j = 1 << ig[g], 1 << jg[g]
            if 0 in (bv[x], bv[y], cv[x], cv[y]): fail("struct nonvanishing", cells, bval, cval)
            for (a, b_) in ((x, y), (y, x)):
                for (I, J) in ((i, j), (j, i)):
                    if bv[a] == I and cv[b_] != J: fail("S1", cells, bval, cval)
                    if cv[a] == I and bv[b_] != J: fail("S1'", cells, bval, cval)
                    if bv[a] == I and cv[a] == J: fail("S2", cells, bval, cval)
            icells = [a for a in (x, y) if i in (bv[a], cv[a])]; jcells = [a for a in (x, y) if j in (bv[a], cv[a])]
            if len(icells) > 1 or len(jcells) > 1 or (icells and icells == jcells): fail("S3", cells, bval, cval)
            bump("struct")
        for tys in itertools.product(*opts):
            ty = {g: t for g, t in zip(typed, tys)}
            vec = {'c': bv, 'b': cv}      # walk coordinate: type-c groups walk on b-values
            own_vec = {'c': cv, 'b': bv}
            fcoord = {'c': 1, 'b': 2}
            van = [bv[x] == 0 or cv[x] == 0 for x in range(n)]
            def bad(x):
                g = cells[x][0]
                if g not in ty or van[x]: return False
                y = partner(x, fcoord[ty[g]])
                if y is None: return False
                h = cells[y][0]
                return h in ty and ty[h] != ty[g] and not van[y]
            badl = [bad(x) for x in range(n)]
            adm = {g: [x for x in by[g] if not van[x] and not badl[x]] for g in typed}
            free = {g: len(adm[g]) == 2 for g in typed}
            # share (a)
            for x in range(n):
                g = cells[x][0]
                if g in ty:
                    f = 1 if ty[g] == 'b' else 2
                    y = partner(x, f)
                    if y is not None and cells[y][0] in rk2:
                        if own[cells[y][0]] != g: fail("share(a)", cells, bval, cval, perm, ty)
                        bump("share_a")
            # prop / forced
            for g in typed:
                x, y = by[g]; w = vec[ty[g]]; I = 1 << ig[g]
                if len(adm[g]) == 0: fail("no admissible cell", cells, bval, cval, perm, ty)
                if not van[x] and not van[y]:
                    if (w[x] & ~I) != (w[y] & ~I) or not ((w[x] | w[y]) & I): fail("prop", cells, bval, cval)
                for a, b_ in ((x, y), (y, x)):
                    if van[a] and w[b_] != I: fail("prop vanishing", cells, bval, cval, perm, ty)
                    if badl[a]:
                        l = 1 << ig[cells[partner(a, fcoord[ty[g]])][0]]
                        if w[b_] != (I | l): fail("prop bad", cells, bval, cval, perm, ty)
                bump("prop")
            # walks
            for t in ('c', 'b'):
                f = fcoord[t]; w = vec[t]
                for x0 in range(n):
                    # walk from the value of x0 in coordinate f, leaving through the other cell at that value
                    Sigma = w[x0]; groups = []; cur = x0; start_g = cells[x0][0]
                    while True:
                        y = partner(cur, f)
                        if y is None: endcell = None; break
                        h = cells[y][0]
                        if h in ty and ty[h] == t and free[h] and h not in groups and h != start_g:
                            groups.append(h); cur = mate[y]; continue
                        endcell = y; break
                    k = len(groups)
                    # forced source statement of B-prop: a forced group pointing into the walk puts its index into every vector
                    if endcell is not None:
                        h = cells[endcell][0]
                        if h in ty and ty[h] == t and not free[h] and adm[h] == [endcell]:
                            if not (Sigma >> ig[h] & 1): fail("prop forced source", cells, bval, cval, perm, ty)
                            bump("forced_source")
                    # segment lemma
                    if start_g in rk2 and endcell is not None and cells[endcell][0] in rk2 and k >= 1:
                        if not set(groups) <= {own[start_g], own[cells[endcell][0]]}: fail("seg", cells, bval, cval, perm, ty)
                        bump("seg")
                    # walk lemma, algebraic part
                    if not any(Sigma >> ig[h] & 1 for h in typed if ty[h] == t):
                        if endcell is not None:
                            h = cells[endcell][0]
                            if h in ty and ty[h] == t and not free[h] and adm[h] == [endcell] and h not in groups and h != start_g:
                                fail("walk: forced points toward gamma", cells, bval, cval, perm, ty)
                            if h in rk2 and k >= 1:
                                if not (Sigma == 1 << ig[h] and k == 1 and groups[0] == own[h]): fail("walk exceptional", cells, bval, cval, perm, ty)
                                bump("walk_exc")
                        bump("walk")
            # rank-one case
            if not rk2:
                good = 0
                for ch in itertools.product(*[adm[g] for g in range(d)]):
                    B = [cells[x][1] for x in ch]; C = [cells[x][2] for x in ch]
                    if len(set(B)) < d or len(set(C)) < d: continue
                    if any(x not in ch and cells[x][1] in B and cells[x][2] in C for x in range(n)):
                        fail("rankone (2)", cells, bval, cval, perm, ty)
                    good += 1
                if not good: fail("rankone (3)", cells, bval, cval, perm, ty)
                bump("rankone")

def run_pattern(d, cap):
    V2 = pair_tuples(d, False); print("pair tuples", len(V2))
    ns = 0; npat = 0
    allsup = [c for c in supports([2] * d) if connected(c)] if d <= 3 else None
    if allsup is None:   # d >= 4: random supports from random matchings
        rnd = random.Random(7); allsup = []
        ms = matchings(2 * d, {(2 * g, 2 * g + 1) for g in range(d)})
        while len(allsup) < cap:
            mb, mc = rnd.choice(ms), rnd.choice(ms)
            if set(mb) & set(mc): continue
            bv = list(range(2 * d)); cv = list(range(2 * d))
            for i, j in mb: bv[j] = i
            for i, j in mc: cv[j] = i
            c = [(x // 2, bv[x], cv[x]) for x in range(2 * d)]
            if connected(c): allsup.append(c)
    else:
        print("all connected supports:", len(allsup)); random.Random(7).shuffle(allsup)
    for cells in allsup:
        ns += 1
        if cap and ns > cap: break
        for bval, cval, S in solutions(cells, d, V2, False):
            if next(sdrs(S, d), None) is None: continue
            npat += 1; pattern_tests(cells, d, bval, cval, S)
    print("d", d, "connected supports", ns - (1 if cap and ns > cap else 0), "patterns", npat, "checks", sorted(stats.items()))
    print("PATTERN OK")

def run_field(d, cap):
    V2 = pair_tuples(d, True); print("pair tuples F_2", len(V2))
    tot = dict(supports=0, full=0, sols=0, S_tests=0, noPIM=0)
    for sizes in itertools.product((1, 2), repeat=d):
        if list(sizes) != sorted(sizes) or 1 not in sizes: continue
        for cells in supports(sizes):
            if not tight(cells): continue
            tot['supports'] += 1
            if cap and tot['supports'] % cap: continue   # with a cap: every cap-th tight support
            n = len(cells); pm = None; any_full = False
            singles = [x for x in range(n) if sizes[cells[x][0]] == 1]
            for bval, cval, S in solutions(cells, d, V2, True):
                if rank2([S[g] for g in range(d)]) < d: continue
                any_full = True; tot['sols'] += 1
                if pm is None: pm = pims(cells, d)
                if not pm: fail("Lemma F over F_2", cells, bval, cval)
                for r in range(1, len(singles) + 1):
                    for X in itertools.combinations(singles, r):
                        idxs = {bval[cells[x][1]] for x in X}
                        # strongest reading: 'proportional' includes the zero vector
                        ok = any(set(X) <= I and all(bval[cells[y][1]] not in idxs and cval[cells[y][2]] not in idxs
                                                      and bval[cells[y][1]] and cval[cells[y][2]] for y in I if y not in X) for I in pm)
                        if not ok:
                            ok2 = any(set(X) <= I and all(bval[cells[y][1]] not in idxs and cval[cells[y][2]] not in idxs for y in I if y not in X) for I in pm)
                            fail("S(Z,X)" + (" (only with zero included)" if ok2 else ""), cells, bval, cval, X)
                        tot['S_tests'] += 1
            tot['full'] += any_full
    print("d", d, tot); print("FIELD OK")

if __name__ == "__main__":
    mode, d = sys.argv[1], int(sys.argv[2]); cap = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    (run_pattern if mode == "pattern" else run_field)(d, cap)
