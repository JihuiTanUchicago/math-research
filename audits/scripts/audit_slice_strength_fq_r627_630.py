#!/usr/bin/env python3
"""Audit run 168, second item: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 896 to 939 (rounds 627 to 630).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r627_630.py
t1: F052 tensors: labels, slice spaces, rank-one elements over F_2, F_3, F_5 (exhaustive in the slice space).
t2: round 628 exception: nu, nu_ind, tau, and an explicit restriction to <3> over F_2 with the a-functionals
    a2, a1+a3, a0+a3 (all B tried, C by linear algebra)."""
import itertools

def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def t1():
    for name, cells in (("e000+e111+e222+e102", [(0,0,0),(1,1,1),(2,2,2),(1,0,2)]),
                        ("e000+e111+e222+e012", [(0,0,0),(1,1,1),(2,2,2),(0,1,2)])):
        for p in (2, 3, 5):
            span = set()
            for co in itertools.product(range(p), repeat=3):
                M = [[0] * 3 for _ in range(3)]
                for a, b, c in cells: M[b][c] = (M[b][c] + co[a]) % p
                if rank_mod(M, p) == 1: span.add(tuple(sum(M, [])))
            rk = rank_mod([list(v) for v in span], p)
            assert rk == 2, (name, p, rk)
        print("t1 ok:", name, ": rank-one elements of the a-slice space span a plane over F_2, F_3, F_5")
    al, be, ga = (0,1,5), (10,3,6), (-10,-4,-11)
    assert all(al[a] + be[b] + ga[c] == 0 for a, b, c in [(0,0,0),(1,1,1),(2,2,2),(1,0,2)])
    print("t1 ok: labels of round 627 sum to zero on the support")

def t2():
    H = [(0,1,4),(0,2,3),(0,4,1),(1,3,1),(2,4,0),(3,0,1)]
    def matching(S): return all(len({e[f] for e in S}) == len(S) for f in range(3))
    def induced(S):
        A, B, C = ({e[f] for e in S} for f in range(3))
        return matching(S) and all(e in S for e in H if e[0] in A and e[1] in B and e[2] in C)
    nu = max(r for r in range(1, 7) for S in itertools.combinations(H, r) if matching(S))
    nui = max(r for r in range(1, 7) for S in itertools.combinations(H, r) if induced(S))
    verts = sorted({(f, e[f]) for e in H for f in range(3)})
    tau = min(r for r in range(1, 7) for S in itertools.combinations(verts, r)
              if all(any((f, e[f]) in S for f in range(3)) for e in H))
    assert (nu, nui, tau) == (3, 2, 3), (nu, nui, tau)
    # a-functionals a2, a1+a3, a0+a3: slices S_i as 5x5 bit matrices (rows b, bit c)
    funcs = [(2,), (1, 3), (0, 3)]
    S = []
    for fn in funcs:
        M = [0] * 5
        for a, b, c in H:
            if a in fn: M[b] ^= 1 << c
        S.append(M)
    found = None
    for Bbits in itertools.product(range(1, 32), repeat=3):
        # B S_i : 3 rows of c-bitmasks
        BS = []
        for M in S:
            rows = []
            for bm in Bbits:
                r = 0
                for b in range(5):
                    if bm >> b & 1: r ^= M[b]
                rows.append(r)
            BS.append(rows)
        # need c-functionals g_0, g_1, g_2 (bitmasks) with <BS[i][j], g_l> = 1 iff i = j = l
        gs = []
        for l in range(3):
            g = next((g for g in range(32) if all((bin(BS[i][j] & g).count('1') & 1) == (i == j == l)
                                                   for i in range(3) for j in range(3))), None)
            if g is None: break
            gs.append(g)
        if len(gs) == 3:
            found = (Bbits, tuple(gs)); break
    assert found
    print("t2 ok: nu = 3, nu_ind = 2, tau = 3; restriction to <3> over F_2 with a-functionals a2, a1+a3, a0+a3:",
          "b-functionals (bitmasks)", found[0], "c-functionals", found[1])

if __name__ == "__main__":
    t1(); t2()
