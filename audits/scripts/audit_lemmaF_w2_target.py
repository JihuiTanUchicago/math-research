#!/usr/bin/env python3
"""Audit run 43: targeted supports for the walk (W2) of Lemma B-many(a) / B-G4 (two rank-2 groups 0, 1 whose b-values are
joined by the groups 3, 2 in this order in H_c).  All c-matchings on the fixed b-pattern; group patterns: all rank-2 ones
for groups 0, 1 plus all rank-1 ones (the enumerator prunes).  Runs the assertions of audit_lemmaF_slice3.tests.
Usage: python3 audit_lemmaF_w2_target.py nsupports patterns_per_support"""
import sys, random
sys.dont_write_bytecode = True
import audit_lemmaF_slice1 as s1, audit_lemmaF_slice3 as s3
d = 4; rnd = random.Random(5)
bs = [1, 4, 3, 5, 2, 3, 1, 2]                      # cells 2g, 2g+1 of group g
ms = s1.matchings(8, {(2 * g, 2 * g + 1) for g in range(d)})
bpairs = {(0, 6), (2, 5), (4, 7)}
sup = []
for mc in ms:
    if set(mc) & bpairs: continue
    c = list(range(8))
    for i, j in mc: c[j] = i
    cells = [(x // 2, bs[x], c[x]) for x in range(8)]
    if s1.connected(cells): sup.append(cells)
rnd.shuffle(sup); sup = sup[:int(sys.argv[1])]; pcap = int(sys.argv[2])
V = s1.pair_tuples(d, False)
V2 = [t for t in V if bin(t[4]).count('1') == 2]
V1 = [t for t in V if bin(t[4]).count('1') == 1 and t[0] and t[1] and t[2] and t[3] and not ((t[2] | t[3]) & ~t[4])]   # free-looking type c
npat = 0
orig = s1.solutions
for cells in sup:
    tg = s1.tight(cells); k = 0
    rnd.shuffle(V2); rnd.shuffle(V1)
    for bval, cval, S in s1.solutions(cells, d, V2 + V1, False):
        if next(s1.sdrs(S, d), None) is None: continue
        if bin(S[0]).count('1') != 2 or bin(S[1]).count('1') != 2 or bin(S[2]).count('1') != 1 or bin(S[3]).count('1') != 1: continue
        npat += 1; k += 1; s3.tests(cells, d, bval, cval, S, tg)
        if k >= pcap: break
print("supports", len(sup), "patterns", npat); print("checks", sorted(s3.stats.items())); print("W2 TARGET OK")
