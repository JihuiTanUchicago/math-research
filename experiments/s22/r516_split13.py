"""Round 516: 2+2 with T1 = R089 class 9 (7 variables, s = 2, lambda = 3) and T2 = A (6 variables): split rank-6 killers K1 + K2'
(shapes (3,3), (4,2)); FO (null space, full-rank pi) and SO counts. Generic n1, N = n1 + 6."""
import itertools, time, sys, ast
import r488
from r488 import rref, subspaces, is_killer, to_y, coords, symplectic_basis
from r492_split6 import reps
from r498_linear import so_test_gen
lines = [l for l in open('r491_orbits7.txt') if l[0].isdigit() and '[' in l]
ci = int(sys.argv[1]) if len(sys.argv) > 1 else 9
T1l = ast.literal_eval(lines[ci][lines[ci].index('['):lines[ci].index(']') + 1])
T1 = {sum(1 << a for a in m) for m in T1l}
T2N = sys.argv[2] if len(sys.argv) > 2 else '166656'
A = {sum(1 << a for a in m) for m in ([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)] if T2N == '166656' else [(0,4,5),(1,2,3)])}
n1 = 7; N = n1 + 6; S = T1 | {m << n1 for m in A}
def fo_full(S, K):
    r488.N = N
    Sy = to_y(S, coords(K)); d = 6
    C = [set() for _ in range(d)]
    for m in Sy:
        k = m & 63
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m >> 6)
    pairs = list(itertools.combinations(range(6), 2)); idx = {}; vecs = []
    for j, k in pairs:
        pr = set()
        for a in C[j]:
            for b in C[k]:
                if not a & b: pr ^= {a | b}
        v = 0
        for m in pr: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        vecs.append(v)
    basis = []; kern = []
    for i, v in enumerate(vecs):
        tag = 1 << i
        for bv, bt in basis:
            if v >> (bv.bit_length() - 1) & 1: v ^= bv; tag ^= bt
        if v: basis.append((v, tag)); basis.sort(key=lambda z: -z[0])
        else: kern.append(tag)
    full = []
    for c in range(1 << len(kern)):
        bits = 0
        for i in range(len(kern)):
            if c >> i & 1: bits ^= kern[i]
        rows = [0] * 6
        for i, (j, k) in enumerate(pairs):
            if bits >> i & 1: rows[j] |= 1 << k; rows[k] |= 1 << j
        if len(rref(rows)) == 6: full.append(bits)
    return Sy, full
t0 = time.time()
r488.N = n1
kill = {d: [K for K in subspaces(list(range(n1)), d) if is_killer(T1, K)[0]] for d in (2, 3, 4)}
print(f'class {ci}: killers by dim', {d: len(v) for d, v in kill.items()}, f'{time.time()-t0:.0f}s', flush=True)
for d1, d2 in ((3, 3), (4, 2), (2, 4)):
    st = dict(K=0, fo=0, so=0, surv=0, surv_pi=0)
    for K1 in kill[d1]:
        for K2 in reps[T2N][str(d2)]:
            K = sorted(rref(K1 + [k << n1 for k in K2])); st['K'] += 1
            Sy, full = fo_full(S, K)
            if not full: st['fo'] += 1; continue
            sp = [x for x in full if so_test_gen(Sy, x, 6, N)]
            if not sp: st['so'] += 1; continue
            st['surv'] += 1; st['surv_pi'] += len(sp)
    print(f'shape ({d1},{d2}): {st} ({time.time()-t0:.0f}s)', flush=True)
