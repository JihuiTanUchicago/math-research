"""Auditor, run 53 (2026-12-05).  Hostile test of the killer enumeration of experiments/s22/r488.py (decide), the place
where round 496 found a gap.  For S = T + xuv the script lists candidate killers of dim <= 4 from Lemma SPLIT
(split shapes with one K2 per dimension, superspaces of K1 + <x>, graph shapes).  Here ALL killers of S of dim <= 4
are listed by brute force (audit_killers_bf.c: every subspace U of the dual on which the alternating form S
vanishes; K = U^perp), and we check
  (1) the candidate sets built exactly as in r488.decide have the archived sizes (k4, k_small of r496_recheck.txt);
  (2) every candidate is a killer;
  (3) every brute-force killer of dim 3 or 4 is mapped INTO the candidate set by some g in GL_3(F_2) acting on
      <x,u,v> (this is the symmetry the script uses), and there is no killer of dim <= 2.
r488.py is imported with a stub for r487 (pysat is absent); only its helper functions are used, no SAT call.
usage: python3 audit_r488_killers.py            (about a minute)"""
import sys, os, types, itertools, subprocess, tempfile, ast
HERE = os.path.dirname(os.path.abspath(__file__)); S22 = os.path.join(HERE, '..', '..', 'experiments', 's22')
stub = types.ModuleType('r487'); stub.strength = stub.sat_decomp = stub.check = None; sys.modules['r487'] = stub
sys.path.insert(0, S22); import r488
tmp = tempfile.mkdtemp(); BF = os.path.join(tmp, 'bf')
subprocess.check_call(['gcc', '-O2', '-o', BF, os.path.join(HERE, 'audit_killers_bf.c')])

def nullspace(rows, n):              # forms f with <f,u> = 0 for all u in rows (independent of r488)
    piv = {}; 
    for r in rows:
        for p, q in piv.items():
            if r >> p & 1: r ^= q
        if r:
            p = r.bit_length() - 1
            for k in piv:
                if piv[k] >> p & 1: piv[k] ^= r
            piv[p] = r
    out = []
    for f in range(n):
        if f in piv: continue
        v = 1 << f
        for p, q in piv.items():
            if q >> f & 1: v |= 1 << p
        out.append(v)
    return out
def brute(S, n, d):                  # all killers of S of dimension d, as canonical tuples
    out = subprocess.run([BF, str(n), str(n - d)] + [str(m) for m in S], capture_output=True, text=True).stdout
    res = set()
    for line in out.splitlines():
        K = nullspace([int(x) for x in line.split()], n)
        assert len(K) == d
        res.add(tuple(sorted(r488.rref(K))))
    return res
def candidates(S, T, V1, V2):        # copy of the candidate generation in r488.decide (INCLUDE_NONSPLIT on)
    N = r488.N; rref, subspaces, is_killer = r488.rref, r488.subspaces, r488.is_killer
    K4, Ksmall = set(), set(); graph = 0
    kill_T = {d: [b for b in subspaces(V1, d) if is_killer(T, b)[0]] for d in range(1, 5)}
    for d1 in range(1, 4):
        for K1 in kill_T[d1]:
            for d2 in range(1, 5 - d1):
                for K2 in ([[1 << V2[0]]] if d2 == 1 else [[1 << V2[0], 1 << V2[1]]] if d2 == 2 else [[1 << v for v in V2]]):
                    K = tuple(sorted(rref(K1 + K2))); (K4 if len(K) == 4 else Ksmall).add(K)
    for K1 in kill_T[2]:
        base = rref(K1 + [1 << V2[0]])
        for w in range(1, 1 << N):
            if len(rref(base + [w])) == 4: K4.add(tuple(sorted(rref(base + [w]))))
    for f in [b[0] for b in subspaces(V1, 1)]:
        img = [1 << i for i in range(N)]; p = f.bit_length() - 1; img[p] = f ^ (1 << p)
        Tb = r488.substitute(T, img)
        if Tb and r488.ess_dim(Tb) <= 3:
            for D1 in subspaces([i for i in V1 if i != p], 3):
                for perm in itertools.permutations(range(1, 8), 3):
                    B = [D1[i] | sum(1 << (V2[0] + j) for j in range(3) if perm[i] >> j & 1) for i in range(3)]
                    if len(rref([b >> V2[0] for b in B])) < 3: continue
                    K = [f] + B
                    if len(rref(K)) == 4 and is_killer(S, K)[0]:
                        k = tuple(sorted(rref(K)))
                        if k not in K4: graph += 1
                        K4.add(k)
    return K4, Ksmall, {d: len(kill_T[d]) for d in kill_T}, graph
GL3 = []
for cols in itertools.permutations(range(1, 8), 3):
    if len(r488.rref(list(cols))) == 3:
        GL3.append([0] + [ (cols[0] if c & 1 else 0) ^ (cols[1] if c & 2 else 0) ^ (cols[2] if c & 4 else 0) for c in range(1, 8)])
assert len(GL3) == 168
def act(g, K, s):                    # g acts on the three bits s, s+1, s+2
    low = (1 << s) - 1
    return tuple(sorted(r488.rref([(v & low) | (g[v >> s] << s) for v in K])))
def case(name, T, n1, expect):
    n = n1 + 3; r488.N = n; V1 = list(range(n1)); V2 = [n1, n1 + 1, n1 + 2]
    Tb = {sum(1 << a for a in m) for m in T}; S = Tb | {7 << n1}
    K4, Ks, kt, graph = candidates(S, Tb, V1, V2)
    bf = {d: brute(S, n, d) for d in (1, 2, 3, 4)}
    assert not bf[1] and not bf[2], 'killer of dim <= 2'
    assert K4 <= bf[4] and Ks <= bf[3], 'a candidate is not a killer'
    miss = 0
    for d, cand in ((3, Ks), (4, K4)):
        for K in bf[d]:
            if K in cand: continue
            if not any(act(g, K, n1) in cand for g in GL3): miss += 1
    print(f'{name}: killers of T by dim {kt}; candidates k4={len(K4)} k_small={len(Ks)} (archived {expect}); '
          f'graph-only candidates {graph}; brute force: dim3={len(bf[3])} dim4={len(bf[4])}; '
          f'brute-force killers NOT covered up to GL3: {miss}', flush=True)
    assert (len(K4), len(Ks)) == expect and miss == 0
case('R088 orbit 166656', [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], 6, (1683, 21))
case('R088 orbit 357120', [(0,4,5),(1,2,3)], 6, (5411, 49))
lines = [l for l in open(os.path.join(S22, 'r491_orbits7.txt')) if l[0].isdigit() and '[' in l]
for i, exp in ((3, (2595, 13)), (6, (1059, 3)), (7, (1611, 7)), (9, (651, 0)), (10, (627, 1))):
    case(f'R089 class {i}', ast.literal_eval(lines[i][lines[i].index('['):lines[i].index(']') + 1]), 7, exp)
print('ALL OK')
