"""Auditor run 269: the pair (7260, 7260) of section 7 (both killers four-vertex, dim ker P = 24). (SO) depends on B only
through D = B C (note after Lemma 3.4), so: classes of ker P modulo Z = {B in ker P : B C = 0}; (SO) once per class; for the
passing classes all members are enumerated and those of rank 8 counted. Expected (author's list): 252 matrices."""
import sys, time
from audit_2c5_p3_lib import *
K = [32, 64, 128, 256]; T = T_C5(0) | T_C5(10); t0 = time.time()
Tn, kept = adapt(T, K + [z << 10 for z in K], 20); C, tau = graded(Tn, 8); free = list(range(8, 20))
IDX = [(j, k) for j in range(8) for k in range(j + 1, 8)]
sp = Space(free); ker = kernel([sp.vec(mulp(C[a], C[b])) for a, b in IDX])
def mat(c):
    B = [0] * 8
    for q, (a, b) in enumerate(IDX):
        if c >> q & 1: B[a] |= 1 << b; B[b] |= 1 << a
    return B
sq = Space(free)
def Dvec(c):
    B = mat(c); v = 0
    for k in range(8):
        d = set()
        for j in range(8):
            if B[j] >> k & 1: d ^= C[j]
        v |= sq.vec(d) << (66 * k)
    return v
dv = [Dvec(c) for c in ker]
zk = kernel(dv)                                   # combinations of ker with D = 0
Z = []
for m in zk:
    c = 0
    for i in range(len(ker)):
        if m >> i & 1: c ^= ker[i]
    Z.append(c)
# complement of Z in ker P: kernel vectors whose D-vectors are independent
comp = []; piv = {}
for c, v in zip(ker, dv):
    while v:
        h = v.bit_length() - 1
        if h in piv: v ^= piv[h]
        else: piv[h] = v; comp.append(c); break
print("dim ker P =", len(ker), "| dim Z =", len(Z), "| classes:", 1 << len(comp), flush=True)
npass_cls = 0; total = 0; nd_total = 0
for sub in range(1 << len(comp)):
    c = 0
    for q in range(len(comp)):
        if sub >> q & 1: c ^= comp[q]
    if not second_order_r8(C, tau, mat(c), free): continue
    npass_cls += 1; cur = c; cnt = alt_rank(mat(cur), 8) == 8
    for g in range(1, 1 << len(Z)):
        cur ^= Z[(g & -g).bit_length() - 1]
        cnt += alt_rank(mat(cur), 8) == 8
    total += cnt
print("classes passing (SO):", npass_cls, "| rank-8 matrices in them:", total, "| author's list: 252 | %.0f s" % (time.time() - t0))
