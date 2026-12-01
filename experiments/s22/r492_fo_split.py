"""Round 492: 2+2 additivity, first-order (FO) analysis on SPLIT killers of dim 6 of S = T1(V1) + T2(V2), |V_i| = 6.
Lemma FO-SPLIT (ADDITIVITY.md, round 249): on K = K1 + K2 with forced quadrics of T_i linearly independent mod (K_i) (i = 1, 2), every
first-order solution pi is block diagonal; so dim K_i must be even and T_i must pass FO on K_i with dim K_i / 2 pairs.
Per side we compute, for each killer K_i of T_i of dim 2, 3, 4: FQI (forced quadrics independent) and FO pass with dim/2 pairs."""
import itertools, time, sys, json
import r488
r488.N = 6
from r488 import subspaces, is_killer, to_y, coords, fo_test, rref

def forced(Ty, d):
    Kmask = (1 << d) - 1; C = [set() for _ in range(d)]
    for m in Ty:
        k = m & Kmask
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m & ~Kmask)
    return C
def independent(C):
    idx = {}; vecs = []
    for P in C:
        v = 0
        for m in P:
            idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        vecs.append(v)
    return len(rref(vecs)) == len(C)
def side_profile(T):
    prof = {}
    for d in (2, 3, 4):
        rows = []
        for K in subspaces(list(range(6)), d):
            if not is_killer(T, K)[0]: continue
            Ty = to_y(T, coords(K)); C = forced(Ty, d)
            fqi = independent(C)
            if d == 2:
                pr = set()
                for a in C[0]:
                    for b in C[1]:
                        if not a & b: pr ^= {a | b}
                fo = not pr
            elif d == 4:
                fo = bool(fo_test(Ty, 4))
            else:
                fo = None
            rows.append((fqi, fo))
        prof[d] = rows
    return prof
REPS = {'166656': [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], '357120': [(0,4,5),(1,2,3)]}
out = {}
for name, T in REPS.items():
    t0 = time.time(); Tb = {sum(1 << a for a in m) for m in T}
    p = side_profile(Tb); out[name] = p
    summ = {d: dict(n=len(r), fqi=sum(f for f, _ in r), nonfqi=sum(1 for f, _ in r if not f),
                    fo_pass_fqi=sum(1 for f, o in r if f and o)) for d, r in p.items()}
    print(name, summ, f'{time.time()-t0:.1f}s', flush=True)
# combine for unordered pairs
names = list(REPS)
for i in range(2):
    for j in range(i, 2):
        A, B = out[names[i]], out[names[j]]
        nonblock = 0; excluded = 0; survive = 0
        for (da, db) in ((2, 4), (3, 3), (4, 2)):
            for fa, oa in A[da]:
                for fb, ob in B[db]:
                    if not (fa and fb): nonblock += 1; continue
                    if da == 3: excluded += 1; continue
                    if oa and ob: survive += 1
                    else: excluded += 1
        print(f'pair {names[i]} + {names[j]}: split dim-6 killers: FO-SPLIT applies & excluded {excluded}, FO survivors {survive}, FQI fails (not settled) {nonblock}', flush=True)
