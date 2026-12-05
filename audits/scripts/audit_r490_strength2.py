"""Auditor, run 53.  s(T) >= 2 for the two strength-2 orbit representatives of R088 by Lemma FO alone (no SAT):
lambda(T) = 2, so a 1-pair decomposition has two independent forms spanning a 2-dim killer K, and (S) mod (K)
reads C_0 C_1 = 0 in the squarefree algebra on the 4 remaining variables.  Positive control: the three s = 1
representatives must pass the test on at least one killer (or have a killer of dim 1 / be a slice).
Uses helper functions of experiments/s22/r488.py (rref, coords, to_y, subspaces, is_killer); no solver."""
import sys, os, types
HERE = os.path.dirname(os.path.abspath(__file__)); S22 = os.path.join(HERE, '..', '..', 'experiments', 's22')
stub = types.ModuleType('r487'); stub.strength = stub.sat_decomp = stub.check = None; sys.modules['r487'] = stub
sys.path.insert(0, S22); import r488
r488.N = 6
def fo1(T):
    Tb = {sum(1 << a for a in m) for m in T}; V = list(range(6))
    if any(r488.is_killer(Tb, b)[0] for b in r488.subspaces(V, 1)): return 'killer of dim 1 (s <= 1 by a slice)'
    ks = [b for b in r488.subspaces(V, 2) if r488.is_killer(Tb, b)[0]]; ok = 0
    for K in ks:
        Sy = r488.to_y(Tb, r488.coords(K)); C = [set(), set()]
        for m in Sy:
            assert m & 3, 'not a killer'
            if m & 3 in (1, 2): C[(m & 3) - 1].add(m & ~3)
        pr = set()
        for a in C[0]:
            for b in C[1]:
                if not a & b: pr ^= {a | b}
        ok += not pr
    return f'{len(ks)} killers of dim 2, C_0 C_1 = 0 mod (K) on {ok} of them'
for T in ([(0,1,2)], [(0,1,4),(0,2,3)], [(0,1,5),(0,2,4),(1,2,3)], [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], [(0,4,5),(1,2,3)]):
    print(T, '->', fo1(T))
