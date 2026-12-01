"""Round 509: 2+2 case (iii), forms of rank 4. Killers of dim 4 of T1 + T2 (lambda = 2 both sides) are split K1 + K2', dims (2,2) (SPLIT +
deficiency table); orbit reps from r492 (A: 1, B: 1). Slot maps phi: H = F2^6 -> K (rank 4) up to Sp(6): kernel N of dim 2, isotropic or
symplectic.
 * N isotropic <e1,e2>: slots l1 = l2 = 0, (m1, m2) a complement of Q2 = <l3, m3> in K; up to Stab(N): one choice per plane Q2 (35).
   Linear test (FO-type, forms independent): C_m1 b1 + C_m2 b2 + C_l3 C_m3 = 0 mod (K), b1, b2 free quadrics.
 * N symplectic <e1,f1>: pair 1 formless (A1)(B1), forms of pairs 2, 3 a basis of K; up to Sp(6): one choice per nondegenerate alternating
   form on K (28). (S) mod (K): A1 B1 + sum pi C C = 0 is bilinear -> fixed-form SAT (pair 1 forms fixed to 0).
Positive control: planted decompositions of the same two types (r509_rank4_control)."""
import itertools, sys, time
import r488
from r488 import rref, xorsum, to_y, coords
from r487 import sat_decomp, check
import r487
from r492_split6 import Tb, reps
N = 12
def forced(Sy, d):
    C = [set() for _ in range(d)]
    for m in Sy:
        k = m & ((1 << d) - 1)
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m >> d)
    return C
def prod(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if not a & b: out ^= {a | b}
    return out
def lin_solvable(gens, target):
    idx = {}
    def vec(P):
        v = 0
        for m in P: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        return v
    G = [vec(g) for g in gens]; t = vec(target)
    basis = rref(G)
    return len(rref(basis + [t])) == len(basis)
def isotropic_excluded(S, K, Q2):
    # basis: m1, m2 (complement of Q2), l3, m3 (basis of Q2)
    comp = [v for v in K if len(rref(Q2 + [v])) > len(rref(Q2))]
    m1 = comp[0]; m2 = next(v for v in comp + [a ^ b for a in K for b in K] if len(rref(Q2 + [m1, v])) == 4)
    r488.N = N
    Sy = to_y(S, coords([m1, m2, Q2[0], Q2[1]]))
    C = forced(Sy, 4); mc = N - 4
    quads = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(mc), 2)]
    gens = [prod(C[0], {q}) for q in quads] + [prod(C[1], {q}) for q in quads]
    return not lin_solvable(gens, prod(C[2], C[3]))
def planes(K):
    vs = [xorsum(K[i] for i in range(4) if c >> i & 1) for c in range(1, 16)]
    seen = set(); out = []
    for a, b in itertools.combinations(vs, 2):
        P = tuple(sorted(rref([a, b])))
        if len(P) == 2 and P not in seen: seen.add(P); out.append(list(P))
    return out
def symplectic_bases(K):
    vs = [xorsum(K[i] for i in range(4) if c >> i & 1) for c in range(1, 16)]
    # one symplectic basis per nondegenerate alternating form on K: enumerate forms by 6 bits on a fixed basis
    out = []
    pairs = list(itertools.combinations(range(4), 2))
    for bits in range(64):
        if not ((bits & 1) & (bits >> 5 & 1)) ^ ((bits >> 1 & 1) & (bits >> 4 & 1)) ^ ((bits >> 2 & 1) & (bits >> 3 & 1)): continue
        g = r488.symplectic_basis(bits, 4)        # coefficient vectors over basis K
        out.append([xorsum(K[i] for i in range(4) if c >> i & 1) for c in g])
    return out
def symplectic_sat(S, fb, budget):
    Tset = {frozenset(i for i in range(N) if m >> i & 1) for m in S}
    d = sat_decomp(Tset, N, 3, budget, fixed_forms=[(0, 0), (fb[0], fb[1]), (fb[2], fb[3])])
    if d is not None: assert check(Tset, N, d)
    return 'SAT' if d else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT')
if __name__ == '__main__':
    budget = int(float(sys.argv[1]))
    for a, b in [('166656', '166656'), ('166656', '357120'), ('357120', '357120')]:
        S = Tb[a] | {m << 6 for m in Tb[b]}
        for K1 in reps[a]['2']:
            for K2 in reps[b]['2']:
                K = sorted(rref(K1 + [k << 6 for k in K2])); t0 = time.time()
                iso_ex = sum(isotropic_excluded(S, K, Q) for Q in planes(K)); iso_tot = len(planes(K))
                res = {'UNSAT': 0, 'UNK': 0, 'SAT': 0}
                for fb in symplectic_bases(K): res[symplectic_sat(S, fb, budget)] += 1
                print(f'{a}+{b} K={K}: isotropic-type slot choices excluded {iso_ex}/{iso_tot}; symplectic-type (28 forms) SAT: {res} ({time.time()-t0:.0f}s)', flush=True)
