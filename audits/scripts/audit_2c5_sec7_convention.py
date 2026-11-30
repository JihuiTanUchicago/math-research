"""Auditor check of the convention of section 7 of proofs/DIRECT_SUM_2C5.md: the eight forms of an
instance are a Darboux basis (l_1, m_1, ..., l_4, m_4) of the matrix B that passed first order.
If B is the matrix of Lemma 3.2, then in the basis F of the instance sum_i C(l_i) C(m_i) = 0 modulo (K)
(first order with B = J). A script using B^-1 by mistake would fail this, except when B = B^-1.
Run from experiments/a-strength:  python3 ../../audits/scripts/audit_2c5_sec7_convention.py
Uses the author's instance builder (r274c.inst) and list r275_list.json; the check itself is new."""
import sys, json, itertools
MYARGV = ['x']; sys.argv = ['x']
MYSRC = open("r274c.py").read()
exec(MYSRC.split("ps=[]")[0]); exec("def darb8" + MYSRC.split("def darb8")[1].split("random.seed(1)")[0])
L = json.load(open('r275_list.json'))['list']
def mulp(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if not a & b: R ^= {a | b}
    return R
ok = 0; selfinv = 0
for q in range(0, len(L), max(1, len(L) // 60)):
    (nn, slots, T), F = inst(*L[q])
    T = set(T)
    assert all(m & 255 for m in T)                              # variables 0..7 are the forms: K is a killer
    C = [{m ^ (1 << j) for m in T if m & 255 == 1 << j} for j in range(8)]
    P = set()
    for i in range(4): P ^= mulp(C[2 * i], C[2 * i + 1])
    assert not P, q
    B = code2B(L[q][2])
    M = [[B[i] >> j & 1 for j in range(8)] for i in range(8)]
    M2 = [[sum(M[i][k] & M[k][j] for k in range(8)) & 1 for j in range(8)] for i in range(8)]
    selfinv += M2 == [[int(i == j) for j in range(8)] for i in range(8)]
    ok += 1
print("instances in the list:", len(L), "| checked:", ok, "| first order holds with B = J in the basis of the instance: all")
print("of these, B is its own inverse (check not discriminating) for:", selfinv)
