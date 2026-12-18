"""Auditor run 269: section 7 of proofs/DIRECT_SUM_2C5.md, shape (4,4,0). For a pair of four-form killers:
enumerate ALL nondegenerate first-order solutions B (Lemma 3.2, r = 8) and apply Lemma 3.4 (own implementation),
count the passes; compare with the number of matrices of that pair in the author's list r275_list.json
(only the pair indices and the count are read from that file)."""
import sys, json, itertools, time

from audit_2c5_p3_lib import *
KIL = {3688: [1, 32, 128, 256], 3700: [9, 32, 128, 256], 3728: [65, 32, 128, 256], 3740: [73, 32, 128, 256],
       3768: [513, 32, 128, 256], 3780: [521, 32, 128, 256], 3808: [577, 32, 128, 256], 3820: [585, 32, 128, 256],
       7260: [32, 64, 128, 256]}
T = T_C5(0) | T_C5(10)
cnt = {}
if len(sys.argv) > 2:
    from collections import Counter
    cnt = Counter((a, b) for a, b, _ in json.load(open(sys.argv[2]))['list'])
pairs = [tuple(int(x) for x in p.split(',')) for p in sys.argv[1].split(';')]
IDX = [(j, k) for j in range(8) for k in range(j + 1, 8)]
for (i, j) in pairs:
    t0 = time.time()
    forms = KIL[i] + [z << 10 for z in KIL[j]]
    Tn, kept = adapt(T, forms, 20)
    C, tau = graded(Tn, 8); free = list(range(8, 20))
    sp = Space(free)
    prods = [sp.vec(mulp(C[a], C[b])) for a, b in IDX]
    ker = kernel(prods)
    nd = []; 
    for sub in range(1, 1 << len(ker)):
        c = 0
        for q in range(len(ker)):
            if sub >> q & 1: c ^= ker[q]
        B = [0] * 8
        for q, (a, b) in enumerate(IDX):
            if c >> q & 1: B[a] |= 1 << b; B[b] |= 1 << a
        if alt_rank(B, 8) == 8: nd.append(B)
    npass = 0; classes = set(); pclasses = set()
    for B in nd:
        ok = second_order_r8(C, tau, B, free)
        npass += ok
    print("pair", (i, j), "dim ker P =", len(ker), "| rank-8 first-order solutions:", len(nd), "| pass (SO):", npass,
          "| author's list:", cnt.get((i, j), cnt.get((j, i), '?')), "| %.0f s" % (time.time() - t0), flush=True)
