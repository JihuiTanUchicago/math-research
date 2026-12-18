"""Auditor run 269: row (3,4,0) of the case table (section 6.2 of proofs/DIRECT_SUM_2C5.md), first order only, from the
statements: K = K_1 + K_2, K_1 a three-form killer of copy 1 (dihedral representative number REP), K_2 any of the 7,291
four-form killers of copy 2; for all 127 directions u the number of rank-6 bivectors B on K^*/<u> with P(B) in C(u) E_2.
usage: python3 audit_2c5_p3_fo340.py data.txt REP [start step]   (data.txt from audits/scripts/audit_2c5_data.c)"""
import sys, time, json
from audit_2c5_p3_lib import *
from audit_2c5_p3_fo223 import first_order_r7
import audit_2c5_p3_killers
reps, K4 = audit_2c5_p3_killers.load(sys.argv[1])
REP = int(sys.argv[2]); start = int(sys.argv[3]) if len(sys.argv) > 3 else 0; step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
K1 = reps[REP]; T = T_C5(0) | T_C5(10); t0 = time.time()
tot = 0; npairs = 0; withsol = 0; zeroC = 0; zeroC_B = 0; fourv = 0; rec = []
for q in range(start, len(K4), step):
    K2 = K4[q]
    forms = list(K1) + [z << 10 for z in K2]
    Tn, kept = adapt(T, forms, 20); C, tau = graded(Tn, 7)
    res = first_order_r7(C, list(range(7, 20)))
    npairs += 1
    if res:
        withsol += 1; s = sum(c for u, c in res); tot += s
        for u, c in res:
            Cu = set()
            for j in range(7):
                if u >> j & 1: Cu ^= C[j]
            if not Cu: zeroC += 1; zeroC_B += c
        rec.append((q, K2, res))
print("rep", REP, K1, "| pairs:", npairs, "| pairs with admissible (u, B):", withsol, "| admissible (u, B) in total:", tot,
      "| of these with C(u) = 0: %d directions, %d pairs (u, B)" % (zeroC, zeroC_B), "| %.0f s" % (time.time() - t0))
json.dump(rec, open("audit_2c5_p3_fo340_rep%d.json" % REP, "w"))
