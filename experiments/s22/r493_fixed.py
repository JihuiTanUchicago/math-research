"""Round 493: fixed-form step for 2+2 additivity. For a split dim-6 killer K and a full-rank FO solution pi, choose a symplectic basis
of K for pi (Sp(6) gauge), change coordinates and ask SAT for 3 pairs with forms fixed to that basis (then (L) is linear)."""
import json, itertools, time, sys, random
import r488
from r488 import rref, symplectic_basis
from r487 import sat_decomp, check
from r492_split6 import fo_solutions, Tb, reps
import r487
def fixed3(Sy, bits, budget=10**6):
    r488.N = 12
    g = symplectic_basis(bits, 6)
    Sz = r488.to_y(Sy, r488.coords(g))
    Tset = {frozenset(i for i in range(12) if m >> i & 1) for m in Sz}
    dec = sat_decomp(Tset, 12, 3, budget, fixed_forms=[(1, 2), (4, 8), (16, 32)])
    if dec is not None: assert check(Tset, 12, dec)
    return 'SAT' if dec else ('UNK' if r487.LAST_UNKNOWN else 'UNSAT')
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'time':
        S = Tb['166656'] | {m << 6 for m in Tb['357120']}
        K = reps['166656']['3'][0] + [k << 6 for k in reps['357120']['3'][2]]
        Sy, sols, full = fo_solutions(S, K)
        rng = random.Random(0)
        for bits in rng.sample(full, 10):
            t0 = time.time(); r = fixed3(Sy, bits); print(r, f'{time.time()-t0:.2f}s', flush=True)

def so_test(Sy, bits):
    """K-graded second-order test in symplectic coordinates z (pairs (z0,z1),(z2,z3),(z4,z5)); True = passes (not excluded)."""
    r488.N = 12
    g = symplectic_basis(bits, 6)
    Sz = r488.to_y(Sy, r488.coords(g))
    KM = 63
    C = [set() for _ in range(6)]; T2 = {}
    for m in Sz:
        k = m & KM; nk = bin(k).count('1')
        if nk == 1: C[k.bit_length() - 1].add(m >> 6)
        elif nk == 2: T2[m] = 1
    # unknown n[j][l][w]: index ((j*6)+l)*6 + w
    var = lambda j, l, w: (j * 6 + l) * 6 + w
    eqs = []                                   # (mask, rhs)
    for j, l in itertools.combinations(range(6), 2):
        for w in range(6):
            m = (1 << j) | (1 << l) | (1 << (6 + w))
            eqs.append(((1 << var(j, l, w)) | (1 << var(l, j, w)), 1 if m in T2 else 0))
    for l in range(6):
        coeff = {}                             # cubic monomial (in w) -> mask of unknowns
        for k in range(3):
            for (Cq, j) in ((C[2 * k + 1], 2 * k), (C[2 * k], 2 * k + 1)):
                for q in Cq:
                    for w in range(6):
                        if not q >> w & 1:
                            mono = q | (1 << w); coeff[mono] = coeff.get(mono, 0) ^ (1 << var(j, l, w))
        for mono, mask in coeff.items():
            eqs.append((mask, 0))
    # Gaussian elimination
    piv = {}
    for mask, rhs in eqs:
        while mask:
            p = mask.bit_length() - 1
            if p in piv: pm, pr = piv[p]; mask ^= pm; rhs ^= pr
            else: piv[p] = (mask, rhs); break
        if not mask and rhs: return False
    return True
