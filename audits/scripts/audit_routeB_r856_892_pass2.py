#!/usr/bin/env python3
"""Audit run 347, pass 2 of row 26c-5w: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 856 to 892.
Python 3 standard library and gcc only.  Run from audits/scripts:  python3 audit_routeB_r856_892_pass2.py [n7]
(about 2 s; with the argument n7 about 40 s more).

1. R213 (round 873): nu_ind(supp <n,n,n>) decided exactly by audit_r213_n5_upper_pass2.c (normal form search, no SAT),
   in the full normal form (mode 0) and in the weakest one (mode 3: only 'a = 0 has the largest degree in I and its
   cells are (0,j,j)'); every matching found is checked here from the definition.  The upper bound for n = 5
   (no induced matching of size 13) is the item left open by pass 1.
2. Round 868: the count '38700 (B, u) pairs' = 15 * 2580, where 2580 is the number of 0/1 matrices of size 3 x 4
   of rank 3 over Q (the script uses numpy.linalg.matrix_rank); over F_2 there are 2520.
3. Rounds 872 (b), 882: det R(Phi) at singular Phi by the author's script r882_div.py for (n, r) = (4,12), (4,13),
   (3,7), (3,6); explained by rank R <= n rank(Phi) <= n(n-1).
4. Round 883, corollary of R215, Q(<n,n,n-1>) <= n(n-1) - 1: no contradiction with the support lower bound
   (audit_r215_cor_im_rect_pass2.c)."""
import subprocess, re, itertools, sys, os
from fractions import Fraction
here = os.path.dirname(os.path.abspath(__file__))
def cc(src, exe):
    subprocess.check_call(["gcc", "-O2", "-o", exe, os.path.join(here, src)])
cc("audit_r213_n5_upper_pass2.c", "/tmp/a_r213"); cc("audit_r215_cor_im_rect_pass2.c", "/tmp/a_rect")
def is_induced_matching(n, cells):
    A = {(a, b) for a, b, c in cells}; B = {(b, c) for a, b, c in cells}; C = {(c, a) for a, b, c in cells}
    if not (len(A) == len(B) == len(C) == len(cells) == len(set(cells))): return False
    S = set(cells)
    return all((x in S) for x in itertools.product(range(n), repeat=3) if (x[0], x[1]) in A and (x[1], x[2]) in B and (x[2], x[0]) in C)
def run(n, T, mode):
    out = subprocess.check_output(["/tmp/a_r213", str(n), str(T), str(mode)], timeout=500).decode()
    exists = "EXISTS" in out.splitlines()[-1]
    if exists:
        line = [l for l in out.splitlines() if "FOUND" in l][0]
        cells = [tuple(map(int, t)) for t in re.findall(r"\((\d),(\d),(\d)\)", line)]
        assert len(cells) == T and is_induced_matching(n, cells), "program output is not an induced matching"
    nodes = sum(int(x) for x in re.findall(r"nodes (\d+)", out))
    return exists, nodes
print("1. nu_ind(supp <n,n,n>)")
vals = {2: 2, 3: 6, 4: 9, 5: 12, 6: 18}
for n, v in vals.items():
    for mode in (0, 3):
        e1, n1 = run(n, v, mode); e2, n2 = run(n, v + 1, mode)
        assert e1 and not e2
        print(f"   n={n} mode={mode}: size {v} exists (checked from the definition), size {v+1} does not (nodes {n2})")
print("   R213 confirmed for n = 2..5; new: n = 6 gives 18")
if len(sys.argv) > 1 and sys.argv[1] == "n7":
    e1, _ = run(7, 22, 0); e2, n2 = run(7, 23, 0); assert e1 and not e2
    print(f"   n=7 mode=0 only: size 22 exists, size 23 does not (nodes {n2})")
# author's n = 5 matching
t = open(os.path.join(here, "../../experiments/s22/r873_im_n5.txt")).read()
cells = [(int(a), int(b), int(c)) for a, b, b2, c, c2, a2 in re.findall(r"\(\((\d), (\d)\), \((\d), (\d)\), \((\d), (\d)\)\)", t) if (a, b, c) == (a2, b2, c2)]
assert len(cells) == 12 and is_induced_matching(5, cells); print("   author's 12 cells for n = 5: induced matching, checked from the definition")
print("2. round 868 count")
def rank(M, p):
    M = [[Fraction(x) for x in r] for r in M]; rk = 0
    for c in range(4):
        piv = next((i for i in range(rk, 3) if (M[i][c] % p if p else M[i][c]) != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(3):
            if i != rk and (M[i][c] % p if p else M[i][c]) != 0:
                f = Fraction(1) if p else M[i][c] / M[rk][c]
                M[i] = [((x - f * y) % p if p else x - f * y) for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
q = f = 0
for t in itertools.product(range(2), repeat=12):
    Bm = [t[0:4], t[4:8], t[8:12]]
    q += rank(Bm, 0) == 3; f += rank(Bm, 2) == 3
assert (q, f) == (2580, 2520); print(f"   rank 3 over Q: {q} (x 15 = {15*q}); rank 3 over F_2: {f} (x 15 = {15*f})")
print("3. r882_div.py")
for n, r, want in ((4, 12, 20), (4, 13, 0), (3, 7, 0), (3, 6, 20)):
    out = subprocess.check_output([sys.executable, os.path.join(here, "../../experiments/s22/r882_div.py"), str(n), str(r), "20"]).decode().strip()
    assert out.endswith(f"{want}/20 trials"), out; print("  ", out)
print("4. support lower bound for <n,n,n-1> (exact nu_ind) against n(n-1) - 1")
for (na, nb, nc), v, ub in (((3, 3, 2), 4, 5), ((4, 4, 3), 7, 11)):
    o1 = subprocess.check_output(["/tmp/a_rect", str(na), str(nb), str(nc), str(v)]).decode()
    o2 = subprocess.check_output(["/tmp/a_rect", str(na), str(nb), str(nc), str(v + 1)]).decode()
    assert f"largest found={v}:" in o1 and f"largest found={v}:" in o2 and v <= ub
    print(f"   nu_ind(supp <{na},{nb},{nc}>) = {v} <= {ub}")
print("ALL CHECKS PASSED")
