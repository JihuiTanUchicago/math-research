"""Round 498: solver-free (pure F2 linear algebra) re-derivation of s(xuv + x'u'v' + x''u''v'') >= 3.
Candidate killers of dim <= 4 come from the r488 enumeration (Lemma SPLIT shapes incl. non-split, round 496). For each 4-dim killer:
FO (linear in pi), then for every full-rank FO solution the K-graded second-order test SO (linear). For 3-dim killers: FO3 (linear).
If every case is excluded by FO/SO/FO3, no SAT solver is involved."""
import itertools, time
import r488
USE_SO3 = True
from r499_so3 import so3_passes
from r488 import rref, symplectic_basis, fo_test, to_y, coords, forms_for_rank, fo3_excluded
def so_test_gen(Sy, bits, d, N):
    r488.N = N
    g = symplectic_basis(bits, d)
    Sz = to_y(Sy, coords(g))
    KM = (1 << d) - 1; m_c = N - d
    C = [set() for _ in range(d)]; T2 = set()
    for m in Sz:
        k = m & KM; nk = bin(k).count('1')
        if nk == 1: C[k.bit_length() - 1].add(m >> d)
        elif nk == 2: T2.add(m)
    var = lambda j, l, w: (j * d + l) * m_c + w
    eqs = []
    for j, l in itertools.combinations(range(d), 2):
        for w in range(m_c):
            mono = (1 << j) | (1 << l) | (1 << (d + w))
            eqs.append(((1 << var(j, l, w)) | (1 << var(l, j, w)), 1 if mono in T2 else 0))
    for l in range(d):
        coeff = {}
        for k in range(d // 2):
            for (Cq, j) in ((C[2 * k + 1], 2 * k), (C[2 * k], 2 * k + 1)):
                for q in Cq:
                    for w in range(m_c):
                        if not q >> w & 1:
                            mono = q | (1 << w); coeff[mono] = coeff.get(mono, 0) ^ (1 << var(j, l, w))
        for mono, mask in coeff.items(): eqs.append((mask, 0))
    piv = {}
    for mask, rhs in eqs:
        while mask:
            p = mask.bit_length() - 1
            if p in piv: pm, pr = piv[p]; mask ^= pm; rhs ^= pr
            else: piv[p] = (mask, rhs); break
        if not mask and rhs: return False
    return True
def candidates(S, T, V1, V2):
    # reuse r488.decide's enumeration by running it in a mode that only returns the candidate sets
    captured = {}
    orig_fo = r488.fo_test
    def grab(Sy, d):
        raise StopIteration
    K4, Ksmall = set(), set()
    return K4, Ksmall
def run(T, n1):
    N = n1 + 3; r488.N = N; S = T | {7 << n1}
    # candidate killers: replicate r488.decide's enumeration exactly (copied logic, split + non-split + graph)
    V1, V2 = list(range(n1)), [n1, n1 + 1, n1 + 2]
    kill_T = {d: [b for b in r488.subspaces(V1, d) if r488.is_killer(T, b)[0]] for d in range(1, 5)}
    K4, Ksmall = set(), set()
    for d1 in range(1, 4):
        for K1 in kill_T[d1]:
            for d2 in range(1, 5 - d1):
                for K2 in ([[1 << n1]] if d2 == 1 else [[1 << n1, 1 << (n1 + 1)]] if d2 == 2 else [[1 << v for v in V2]]):
                    K = tuple(sorted(rref(K1 + K2))); (K4 if len(K) == 4 else Ksmall).add(K)
    for K1 in kill_T[2]:
        base = rref(K1 + [1 << n1])
        for w in range(1, 1 << N):
            if len(rref(base + [w])) == 4: K4.add(tuple(sorted(rref(base + [w]))))
    for f in [b[0] for b in r488.subspaces(V1, 1)]:
        img = [1 << i for i in range(N)]; p = f.bit_length() - 1; img[p] = f ^ (1 << p)
        Tb = r488.substitute(T, img)
        if Tb and r488.ess_dim(Tb) <= 3:
            for D1 in r488.subspaces([i for i in V1 if i != p], 3):
                for perm in itertools.permutations(range(1, 8), 3):
                    B = [D1[i] | sum(1 << (n1 + j) for j in range(3) if perm[i] >> j & 1) for i in range(3)]
                    if len(rref([b >> n1 for b in B])) < 3: continue
                    K = [f] + B
                    if len(rref(K)) == 4 and r488.is_killer(S, K)[0]: K4.add(tuple(sorted(rref(K))))
    t0 = time.time(); fo_ex = so_ex = 0; surv = []
    for K in K4:
        Sy = to_y(S, coords(list(K))); good = fo_test(Sy, 4)
        if not good: fo_ex += 1; continue
        left = [b for b in good if so_test_gen(Sy, b, 4, N)]
        if not left: so_ex += 1
        else: surv.append((K, len(left)))
    print(f'rank-4 killers {len(K4)}: FO excludes {fo_ex}, SO excludes {so_ex}, survivors {len(surv)} ({time.time()-t0:.1f}s)', flush=True)
    f3 = 0; s3 = 0; so3 = 0
    for K in Ksmall:
        for slots in forms_for_rank(list(K)):
            if len(K) == 3 and fo3_excluded(S, slots): f3 += 1
            elif USE_SO3 and len(K) == 3 and so3_passes(S, slots) is False: so3 += 1
            else: s3 += 1
    print(f'rank<=3 killers {len(Ksmall)}: slot choices excluded by FO3 {f3}, by SO3 {so3}, not excluded {s3}', flush=True)
    print('survivors sample:', surv[:5], flush=True)
    return len(surv), s3

if __name__ == '__main__':
    import sys, ast
    if sys.argv[1] == 'R088':
        for T in ([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], [(0,4,5),(1,2,3)]):
            print('R088 T =', T, flush=True); run({sum(1 << a for a in m) for m in T}, 6)
    else:
        lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
        for i in map(int, sys.argv[2:]):
            T = ast.literal_eval(lines[i][lines[i].index('['):lines[i].index(']') + 1])
            print('R089 class', i, 'T =', T, flush=True); run({sum(1 << a for a in m) for m in T}, 7)
