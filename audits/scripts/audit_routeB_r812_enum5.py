#!/usr/bin/env python3
"""Audit run 345 (pass 2 of row 26c-5u): independent reproduction of R197 (round 812): the tight connected d = 5
supports (5 groups of two cells, every b- and c-value in at most two cells, no two cells agreeing in two coordinates)
with nu_ind = 3 form exactly 10 isomorphism types (permutations of legs and of values), those of r807_types.txt.
Standard library only; no code of experiments/s22 (r812_enum5.py uses r759_patK.py, an LP tightness test and networkx).
Tightness is decided exactly: labels with a + b + c = 0 on the cells, injective on each leg, exist over Q iff no two
values of a leg have equal coordinates on the whole kernel of the incidence matrix; the kernel is computed modulo
p = 2^31 - 1, which gives the rational rank here (minors of an 0/1 matrix with three ones per row and at most 10 rows
are below 3^5 in absolute value).
Usage: python3 audits/scripts/audit_routeB_r812_enum5.py [d target]   (default 5 3; '4 2' gives the two types of round 805)
"""
import itertools, os, sys, time
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
d, target = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (5, 3)
n = 2 * d; P = 2 ** 31 - 1; grp = lambda x: x // 2
def matchings(pts):
    if not pts: yield (); return
    a, rest = pts[0], pts[1:]
    yield from matchings(rest)
    for b in rest:
        if grp(b) != grp(a):
            for m in matchings([x for x in rest if x != b]): yield ((a, b),) + m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
def connected(H):
    seen = {0}; todo = [0]
    while todo:
        i = todo.pop()
        for j in range(len(H)):
            if j not in seen and (H[i][0] == H[j][0] or H[i][1] == H[j][1] or H[i][2] == H[j][2]): seen.add(j); todo.append(j)
    return len(seen) == len(H)
def tight(H):
    cols = [(t, v) for t in range(3) for v in sorted({x[t] for x in H})]; idx = {c: k for k, c in enumerate(cols)}; m = len(cols)
    rows = [[0] * m for _ in H]
    for r, x in zip(rows, H):
        for t in range(3): r[idx[(t, x[t])]] = 1
    piv = []; rk = 0
    for c in range(m):
        s = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if s is None: continue
        rows[rk], rows[s] = rows[s], rows[rk]; inv = pow(rows[rk][c], P - 2, P); rows[rk] = [x * inv % P for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(m) if c not in piv]
    # kernel basis: for each free column f, x_f = 1, x_piv = -rows[.][f]; coordinates of column k on the basis:
    coord = {}
    for k in range(m):
        coord[k] = tuple((1 if k == f else 0) if k in free else (-rows[piv.index(k)][f]) % P for f in free)
    for t in range(3):
        vs = [idx[c] for c in cols if c[0] == t]
        if len({coord[k] for k in vs}) < len(vs): return False
    return True
def nu_ind(H):
    best = 0
    for k in range(1, d + 1):
        hit = False
        for S in itertools.combinations(H, k):
            Pj = [{x[t] for x in S} for t in range(3)]
            if any(len(q) < k for q in Pj): continue
            if all(x in S or not (x[0] in Pj[0] and x[1] in Pj[1] and x[2] in Pj[2]) for x in H): hit = True; break
        if hit: best = k
    return best
def has_ind(H, k):
    for S in itertools.combinations(H, k):
        Pj = [{x[t] for x in S} for t in range(3)]
        if any(len(q) < k for q in Pj): continue
        if all(x in S or not (x[0] in Pj[0] and x[1] in Pj[1] and x[2] in Pj[2]) for x in H): return True
    return False
def invariant(H):
    deg = lambda t, v: sum(1 for x in H if x[t] == v)
    return tuple(sorted(tuple(sorted(tuple(sorted(deg(t, x[t]) for x in H if x[s] == v)) for v in {x[s] for x in H})) for s in range(3) for t in range(3) if s != t))
def iso(H, K):
    for lp in itertools.permutations(range(3)):
        H2 = [tuple(x[lp[t]] for t in range(3)) for x in H]
        if [len({x[t] for x in H2}) for t in range(3)] != [len({x[t] for x in K}) for t in range(3)]: continue
        def ext(i, maps, used):
            if i == len(H2): return True
            for y in K:
                if y in used: continue
                new = [dict(mm) for mm in maps]; ok = True
                for t in range(3):
                    if H2[i][t] in new[t]:
                        if new[t][H2[i][t]] != y[t]: ok = False; break
                    elif y[t] in new[t].values(): ok = False; break
                    else: new[t][H2[i][t]] = y[t]
                if ok and ext(i + 1, new, used | {y}): return True
            return False
        if ext(0, [{}, {}, {}], frozenset()): return True
    return False
M = [frozenset(frozenset(p) for p in m) for m in matchings(list(range(n)))]
def work(mb):
    lb = labels([tuple(sorted(p)) for p in sorted(mb, key=sorted)]); out = {}; cnt = 0
    for mc in M:
        if mb & mc: continue
        lc = labels([tuple(sorted(p)) for p in sorted(mc, key=sorted)]); H = tuple((grp(x), lb[x], lc[x]) for x in range(n))
        if not connected(H) or not tight(H): continue
        if any(has_ind(H, k) for k in range(target + 1, d + 1)) or not has_ind(H, target): continue
        cnt += 1; iv = invariant(H); L = out.setdefault(iv, [])
        if not any(iso(H, K) for K in L): L.append(H)
    return cnt, out
if __name__ == '__main__':
    t0 = time.time(); print('d = %d, target nu_ind = %d; partial matchings without a pair inside a group: %d' % (d, target, len(M)), flush=True)
    # orbits of the b-matching under the symmetries of the groups (transpositions of groups, swap inside a group)
    gens = []
    for g in range(d - 1): gens.append({x: (x + 2 if grp(x) == g else x - 2 if grp(x) == g + 1 else x) for x in range(n)})
    for g in range(d): gens.append({x: (x ^ 1 if grp(x) == g else x) for x in range(n)})
    seen = set(); reps = []
    for m in M:
        if m in seen: continue
        reps.append(m); seen.add(m); todo = [m]
        while todo:
            y = todo.pop()
            for s in gens:
                z = frozenset(frozenset(s[a] for a in p) for p in y)
                if z not in seen: seen.add(z); todo.append(z)
    print('orbits of b-matchings: %d' % len(reps), flush=True)
    types = {}; total = 0
    with Pool(os.cpu_count()) as pool:
        for cnt, out in pool.imap_unordered(work, reps):
            total += cnt
            for iv, L in out.items():
                T = types.setdefault(iv, [])
                for H in L:
                    if not any(iso(H, K) for K in T): T.append(H)
    allt = [H for T in types.values() for H in T]
    print('supports in the class (b-matching up to group symmetry): %d ; isomorphism types: %d   (%.0f s)' % (total, len(allt), time.time() - t0))
    print('numbers of (b, c) values per type: %s' % sorted((len({x[1] for x in H}), len({x[2] for x in H})) for H in allt))
    if (d, target) == (5, 3):
        ref = [eval(l) for l in open(os.path.join(HERE, '..', '..', 'experiments', 's22', 'r807_types.txt')).read().splitlines() if l.strip()]
        match = [[k + 1 for k, R in enumerate(ref) if invariant(tuple(R)) == invariant(H) and iso(H, R)] for H in allt]
        print('matches with r807_types.txt (one list per type found): %s' % sorted(match))
        print('bijection with the ten types of r807_types.txt: %s' % (sorted(match) == [[k] for k in range(1, 11)]))
