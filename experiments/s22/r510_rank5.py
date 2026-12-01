"""Round 510: 2+2 case (iii), forms of rank 5. Slot kernel N = <e1> (Sp(6) is transitive on nonzero vectors): l1 = 0; (m1; P) with P a
hyperplane of K carrying the forms of pairs 2, 3 and m1 outside P (adding elements of P to m1 is a gauge move). With independent forms (FO):
  (S) mod (K):  C_m1 b0 + sum_{j<k in P} pi_jk C_j C_k = 0,  linear in (pi, b0) (b0 free quadric in the 7 complement variables);
pi must be nondegenerate on P. Survivors: fixed-form SAT with forms [(0, m1), symplectic basis of P for pi].
Killers of dim 5: split (2,3), (3,2) (r492 reps); superspaces of the split (2,2) base by one vector (all 255, non-split ones);
B+B (1,1) + G_theta (r508 structure, c = 3)."""
import itertools, sys, time, json, os
import r488
from r488 import rref, xorsum, to_y, coords, symplectic_basis, is_killer
from r487 import sat_decomp, check
import r487
from r492_split6 import Tb, reps
from r509_rank4 import prod, forced
from r511_so5 import so5_passes
N = 12
def fo5(S, K, P):
    m1 = next(v for v in K if len(rref(P + [v])) == 5)
    r488.N = N
    Sy = to_y(S, coords([m1] + P)); C = forced(Sy, 5); mc = N - 5
    quads = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(mc), 2)]
    pairs = list(itertools.combinations(range(1, 5), 2))
    gens = [prod(C[j], C[k]) for j, k in pairs] + [prod(C[0], {q}) for q in quads]
    idx = {}
    def vec(Pq):
        v = 0
        for m in Pq: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        return v
    G = [vec(g) for g in gens]
    # null space of G (columns = unknowns): find all combinations summing to zero, restricted to the pi part
    basis = []; kern = []
    for i, v in enumerate(G):
        tag = 1 << i
        for bv, bt in basis:
            if v >> (bv.bit_length() - 1) & 1: v ^= bv; tag ^= bt
        if v: basis.append((v, tag)); basis.sort(key=lambda z: -z[0])
        else: kern.append(tag)
    pis = set()
    for c in range(1 << len(kern)):
        t = 0
        for i in range(len(kern)):
            if c >> i & 1: t ^= kern[i]
        pis.add(t & 63)
        if len(pis) == 64: break
    good = []
    for bits in pis:
        if (bits & 1) & (bits >> 5 & 1) ^ (bits >> 1 & 1) & (bits >> 4 & 1) ^ (bits >> 2 & 1) & (bits >> 3 & 1): good.append(bits)
    return m1, good
def sat5(S, m1, P, bits, budget):
    g = symplectic_basis(bits, 4)
    F = [xorsum(P[i] for i in range(4) if c >> i & 1) for c in g]
    Tset = {frozenset(i for i in range(N) if m >> i & 1) for m in S}
    d = sat_decomp(Tset, N, 3, budget, fixed_forms=[(0, m1), (F[0], F[1]), (F[2], F[3])])
    if d is not None: assert check(Tset, N, d)
    return 'SAT' if d else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT')
def hyperplanes(K):
    out = set()
    for c in range(1, 32):
        # hyperplane = kernel of functional c on coordinates of K
        H = [xorsum(K[i] for i in range(5) if v >> i & 1) for v in range(1, 32) if bin(v & c).count('1') % 2 == 0]
        out.add(tuple(sorted(rref(H))))
    return [list(h) for h in out]
def process(S, K, budget, stats):
    for P in hyperplanes(K):
        m1, good = fo5(S, K, P)
        if not good: stats['fo5_excl'] += 1; continue
        good2 = []
        for bits in good:
            p = so5_passes(S, m1, P, bits)
            if p is False: stats['so5_excl'] = stats.get('so5_excl', 0) + 1
            else: good2.append(bits)
        for bits in good2:
            r = sat5(S, m1, P, bits, budget); stats['sat_calls'] += 1; stats[r] += 1
            if r == 'SAT': print('SAT FOUND', K, P, bits, flush=True); return
def killers5(a, b):
    out = set()
    for d1, d2 in ((2, 3), (3, 2)):
        for K1 in reps[a][str(d1)]:
            for K2 in reps[b][str(d2)]: out.add(tuple(sorted(rref(K1 + [k << 6 for k in K2]))))
    base = rref(reps[a]['2'][0] + [k << 6 for k in reps[b]['2'][0]])
    S = Tb[a] | {m << 6 for m in Tb[b]}
    r488.N = N
    for w in range(1, 1 << N):
        K = rref(base + [w])
        if len(K) == 5 and is_killer(S, K)[0]: out.add(tuple(sorted(K)))
    return [list(k) for k in out]
if __name__ == '__main__':
    a, b, budget = sys.argv[1], sys.argv[2], int(float(sys.argv[3]))
    S = Tb[a] | {m << 6 for m in Tb[b]}
    Ks = killers5(a, b)
    if a == b == '357120':
        import r508_graphs as g
        R = json.load(open('r508_reps.json'))
        r488.N = 6
        e = g.ess_basis(g.reduce(g.TB['B'], R['B1'][0])); f = g.ess_basis(g.reduce(g.TB['B'], R['B1'][0]))
        P1 = R['B1'][0]; P2 = R['B1'][0]
        for fb in itertools.permutations([xorsum(f[i] for i in range(3) if c >> i & 1) for c in range(1, 8)], 3):
            if len(rref(list(fb))) < 3: continue
            K = rref(P1 + [x << 6 for x in P2] + [e[i] | (fb[i] << 6) for i in range(3)])
            r488.N = N
            if len(K) == 5 and is_killer(S, K)[0]: Ks.append(sorted(K))
    t0 = time.time(); stats = dict(killers=len(Ks), fo5_excl=0, so5_excl=0, sat_calls=0, SAT=0, UNSAT=0, UNK=0)
    print(f'{a}+{b}: {len(Ks)} rank-5 killers', flush=True)
    START = int(os.environ.get('START', 0)); STEP = int(os.environ.get('STEP', 1))
    import glob
    SKIPSET = set()
    for fn in glob.glob(os.environ.get('SKIPGLOB', '/nonexistent')):
        for l in open(fn):
            if l[:1].isdigit() and '{' in l: SKIPSET.add(int(l.split()[0]))
    REMAIN = [i for i in range(len(Ks)) if i not in SKIPSET]
    PARTK, PARTN = map(int, os.environ.get('PART', '0/1').split('/'))
    print('skip', len(SKIPSET), 'remaining', len(REMAIN), flush=True)
    for ki, K in enumerate(Ks):
        if ki < START or (ki - START) % STEP: continue
        if ki in SKIPSET: continue
        if PARTN > 1 and REMAIN.index(ki) % PARTN != PARTK: continue
        before = dict(stats); process(S, K, budget, stats)
        print(ki, K, {k: stats[k] - before[k] for k in stats if k != 'killers'}, f'{time.time()-t0:.0f}s', flush=True)
    print(f'{a}+{b} rank 5: {stats} (hyperplane choices counted in fo5_excl) ({time.time()-t0:.0f}s)', flush=True)
