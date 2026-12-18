"""Auditor run 269: the 30 three-form and 7,291 four-form killers of T_C5 as spaces of forms (from the
output of audits/scripts/audit_2c5_data.c), dihedral representatives of the three-form killers (cover first)."""
from audit_2c5_p3_lib import *

def rref(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return sorted(piv.values())
def annih(vs, n=10):
    # all forms f (bitmask of coefficients) with <f, v> = 0 for every v
    ker = kernel([sum(((v >> i) & 1) << q for q, v in enumerate(vs)) for i in range(n)])
    return rref(ker)
def load(datafile):
    K3 = []; K4 = []
    for line in open(datafile):
        a = list(map(int, line.split()))
        if a[0] == 3 and a[1] == 0: K3.append(annih(a[2:]))
        if a[0] == 4 and a[1] == 0: K4.append(annih(a[2:]))
    assert len(K3) == 30 and len(K4) == 7291 and all(len(k) == 3 for k in K3) and all(len(k) == 4 for k in K4)
    def act(f, rot, refl):
        g = 0
        for i in range(5):
            if f >> (5 + i) & 1:
                v = (-i if refl else i) % 5; g |= 1 << (5 + (v + rot) % 5)
            if f >> i & 1:                                 # edge i = (i, i+1)
                a, b = i, (i + 1) % 5
                if refl: a, b = (-a) % 5, (-b) % 5
                a, b = (a + rot) % 5, (b + rot) % 5
                e = a if (a + 1) % 5 == b else b
                g |= 1 << e
        return g
    TC = T_C5(0)
    for rot in range(5):
        for refl in (0, 1):
            assert {act(m, rot, refl) for m in TC} == TC
    seen = set(); reps = []
    for k in K3:
        t = tuple(k)
        if t in seen: continue
        reps.append(k)
        for rot in range(5):
            for refl in (0, 1): seen.add(tuple(rref([act(f, rot, refl) for f in k])))
    assert len(reps) == 5
    cover = rref([1 << 5, 1 << 6, 1 << 8])
    reps.sort(key=lambda k: (not any(tuple(rref([act(f, r, s) for f in k])) == tuple(cover) for r in range(5) for s in (0, 1)), k))
    return reps, K4
def reps(datafile): return load(datafile)[0]
