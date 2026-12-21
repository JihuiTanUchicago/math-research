#!/usr/bin/env python3
"""Second pass, papers/slice_strength_all_fields.tex (audit run 336).

Test 1 (pivot Lemma, EXACT, all subspaces): for F = F_p, q variables, degree d, every subspace K of linear
forms (all reduced echelon bases, pivot = smallest index) and every multilinear monomial a:
    does the degree-d part of the ideal (K) of the polynomial ring contain an f with coefficient 1 at a
    and coefficient 0 at every other monomial b <= a (Gale order, b a multiset)?
Linear algebra on the columns {b <= a}.  Lemma: NO whenever a contains no pivot.  Control: YES whenever a
contains a pivot (f = w_j X^(a - p_j)).

Test 2 (twin construction, d = 4, exact S_(3,1) over F_2): for graphs on 4 vertices, q = 8,
f = sum_{uv in E} X_u X_v X_(q+1-u) X_(q+1-v); S_(3,1)(f) = least dim of K with f in (K), over ALL subspaces
of F_2^8 of dimension < vc (none may contain f) -- so S_(3,1) >= vc exactly, and <= vc by the cover.
"""
import itertools, sys

def rref_spaces(q, p):
    for k in range(0, q + 1):
        for P in itertools.combinations(range(q), k):
            free = [[r for r in range(pj + 1, q) if r not in P] for pj in P]
            tot = sum(len(fr) for fr in free)
            for cs in itertools.product(range(p), repeat=tot):
                W = []; t = 0
                for pj, fr in zip(P, free):
                    w = {pj: 1}
                    for r in fr:
                        if cs[t]: w[r] = cs[t]
                        t += 1
                    W.append(w)
                yield P, W

def gale_le(b, a):
    return all(x <= y for x, y in zip(b, a))

def test_lemma(q, d, p):
    monos_d1 = list(itertools.combinations_with_replacement(range(q), d - 1))
    monos_d = list(itertools.combinations_with_replacement(range(q), d))
    multil = [a for a in monos_d if len(set(a)) == d]
    below = {a: [b for b in monos_d if b != a and gale_le(b, a)] for a in multil}
    nsp = nno = nyes = bad = 0
    for P, W in rref_spaces(q, p):
        nsp += 1
        if not W: continue
        rows = []
        for w in W:
            for m in monos_d1:
                r = {}
                for v, c in w.items():
                    key = tuple(sorted(m + (v,)))
                    r[key] = (r.get(key, 0) + c) % p
                rows.append(r)
        Pset = set(P)
        for a in multil:
            cols = below[a] + [a]
            idx = {c: i for i, c in enumerate(cols)}
            M = []
            for r in rows:
                v = [0] * len(cols); nz = False
                for key, c in r.items():
                    i = idx.get(key)
                    if i is not None and c: v[i] = c; nz = True
                if nz: M.append(v)
            # eliminate on all columns but the last
            last = len(cols) - 1; found = False
            piv_rows = []
            for v in M:
                for (pc, pr) in piv_rows:
                    if v[pc]:
                        f = v[pc]
                        v = [(x - f * y) % p for x, y in zip(v, pr)]
                lead = next((i for i in range(last) if v[i]), None)
                if lead is None:
                    if v[last]: found = True; break
                    continue
                inv = pow(v[lead], p - 2, p)
                v = [(x * inv) % p for x in v]
                piv_rows.append((lead, v))
            hit = bool(Pset & set(a))
            if hit:
                nyes += 1
                if not found: bad += 1
            else:
                nno += 1
                if found: bad += 1
    print("lemma  F_%d q=%d d=%d: subspaces %d; (K, a) with a pivot-free: %d (none realizable); with a pivot: %d (all realizable); failures %d"
          % (p, q, d, nsp, nno, nyes, bad)); sys.stdout.flush()
    return bad

def mul(P, Q):
    R = set()
    for x in P:
        for y in Q:
            if x & y == 0: R ^= {x | y}
    return R

def test_twin():
    n = 4; q = 8
    verts = range(1, n + 1)
    alle = list(itertools.combinations(verts, 2))
    # subspaces of F_2^8 of dim 1, 2 as echelon bases; f in (K) iff substitution of pivots kills f
    def subst(T, piv, form):  # x_piv -> form (set of singleton masks without piv)
        R = set()
        for mo in T:
            if mo >> piv & 1:
                R ^= mul({mo & ~(1 << piv)}, form)
            else:
                R ^= {mo}
        return R
    def lin(mask): return {1 << i for i in range(q) if mask >> i & 1}
    res = {}
    for r in range(1, len(alle) + 1):
        for E in itertools.combinations(alle, r):
            vc = min(k for k in range(n + 1) for C in itertools.combinations(verts, k)
                     if all(u in C or v in C for u, v in E))
            f = set()
            for u, v in E:   # variables 1..8 on bits 0..7
                f ^= {1 << (u - 1) | 1 << (v - 1) | 1 << (q - u) | 1 << (q - v)}
            # exact: least dim of K with f in (K), searched for dim < vc
            best = None
            if vc >= 2:
                for l in range(1, 1 << q):
                    i = (l & -l).bit_length() - 1
                    if not subst(f, i, lin(l & ~(1 << i))): best = 1; break
            if best is None and vc >= 3:
                done = False
                for l in range(1, 1 << q):
                    i = (l & -l).bit_length() - 1
                    g = subst(f, i, lin(l & ~(1 << i)))
                    for m in range(1, 1 << q):
                        j = (m & -m).bit_length() - 1
                        if j <= i or (m >> i & 1): continue   # echelon: second pivot larger; m free of x_i (WLOG mod l)
                        if not subst(g, j, lin(m & ~(1 << j))): best = 2; done = True; break
                    if done: break
            ok = best is None
            res[(vc, ok)] = res.get((vc, ok), 0) + 1
    print("twin d=4, n=4, q=8, all %d nonempty graphs: (vc, no killer of dimension < vc): %s" % (sum(res.values()), sorted(res.items())))
    return any(not k[1] for k in res)

if __name__ == "__main__":
    bad = 0
    bad += test_lemma(5, 3, 2); bad += test_lemma(6, 3, 2); bad += test_lemma(6, 4, 2)
    bad += test_lemma(4, 3, 3); bad += test_lemma(5, 3, 3); bad += test_lemma(5, 4, 3)
    bad += test_lemma(4, 3, 5)
    bad += test_twin()
    print("TOTAL FAILURES:", bad)
