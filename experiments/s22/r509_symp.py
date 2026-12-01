"""Round 509: rank-4, symplectic-kernel type: pair 1 formless (A1)(B1); FO with independent forms gives (S) mod (K): A1 B1 + sum_{pairs} C C = 0.
So W := C_l2 C_m2 + C_l3 C_m3 (in symplectic coordinates z; forced quadrics C in the 8 complement variables) must be a product of two quadrics
mod (K). Decided by a small SAT (8 variables: is W = A B with A, B quadrics?)."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r488
from r488 import rref, to_y, coords
from r509_rank4 import symplectic_bases, prod, forced, N
from r492_split6 import Tb, reps
def is_product(W, n):
    pool = IDPool(); cl = []
    pairs = list(itertools.combinations(range(n), 2))
    A = {p: pool.id(('A', p)) for p in pairs}; B = {p: pool.id(('B', p)) for p in pairs}
    def AND(x, y):
        v = pool.id(('and', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); return v
    def XOR_EQ(lits, rhs):
        if not lits: 
            if rhs: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if rhs else [-cur])
    for c in itertools.combinations(range(n), 4):
        lits = []
        for p in itertools.combinations(c, 2):
            q = tuple(sorted(set(c) - set(p))); lits.append(AND(A[p], B[q]))
        XOR_EQ(lits, 1 if sum(1 << i for i in c) in W else 0)
    s = Cadical153(bootstrap_with=cl); ok = s.solve(); s.delete(); return ok
if __name__ == '__main__':
    for a, b in [('166656', '166656'), ('166656', '357120'), ('357120', '357120')]:
        S = Tb[a] | {m << 6 for m in Tb[b]}
        K = sorted(rref(reps[a]['2'][0] + [k << 6 for k in reps[b]['2'][0]]))
        t0 = time.time(); stat = {'product': 0, 'not product (excluded)': 0, 'W=0': 0}
        for fb in symplectic_bases(K):
            r488.N = N; Sy = to_y(S, coords(fb)); C = forced(Sy, 4)
            W = prod(C[0], C[1]) ^ prod(C[2], C[3])
            if not W: stat['W=0'] += 1
            elif is_product(W, N - 4): stat['product'] += 1
            else: stat['not product (excluded)'] += 1
        print(f'{a}+{b} K={K}: 28 symplectic forms: {stat} ({time.time()-t0:.0f}s)', flush=True)
