# Round 1112: the SAT language of pequalnp (encodeCNF) at small even lengths n, and exact minimum circuit size over
# {AND2, OR2, NOT} with NOT counted (circuit existence encoded in CNF, solved with pysat/CaDiCaL).
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc
def decode(bits):
    # returns CNF (list of clauses, clause = list of (var, pol)) or None if bits is not encodeCNF of a formula
    if len(bits) % 2: return None
    pairs = [(bits[i], bits[i + 1]) for i in range(0, len(bits), 2)]
    cnf = []; clause = []; lit = []  # lit: digits read so far for the current literal
    for a, b in pairs:
        if a == 1: lit.append(b)
        elif b == 1:  # end of literal
            if not lit: return None
            pol, digs = lit[0], lit[1:]
            if digs and digs[-1] != 1: return None  # leading zero (most significant digit last) not allowed
            var = sum(d << i for i, d in enumerate(digs)); clause.append((var, pol)); lit = []
        else:  # end of clause
            if lit: return None
            cnf.append(clause); clause = []
    if lit or clause: return None
    return cnf
def satisfiable(cnf):
    vs = sorted({v for c in cnf for v, _ in c})
    for asg in itertools.product((0, 1), repeat=len(vs)):
        a = dict(zip(vs, asg))
        if all(any(a[v] == p for v, p in c) for c in cnf): return True
    return False
def table(n):
    return [1 if (lambda c: c is not None and satisfiable(c))(decode(x)) else 0 for x in itertools.product((0, 1), repeat=n)]
def exists(n, tt, s):
    R = len(tt); cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    val = {}
    for i in range(n):
        for r in range(R): val[(i, r)] = None  # constants: handled by literal
    clauses = []
    def V(node, r):
        if node < n:
            bit = (r >> (n - 1 - node)) & 1
            return 'T' if bit else 'F'
        return val[(node, r)]
    for g in range(n, n + s):
        for r in range(R): val[(g, r)] = new()
    def lit_eq(x, node, r):  # clauses for x <-> V(node, r) under selector sel: returns list of (clause_without_sel)
        v = V(node, r)
        if v == 'T': return [[x]]
        if v == 'F': return [[-x]]
        return [[-x, v], [x, -v]]
    for g in range(n, n + s):
        tAND, tOR, tNOT = new(), new(), new()
        clauses += [[tAND, tOR, tNOT], [-tAND, -tOR], [-tAND, -tNOT], [-tOR, -tNOT]]
        preds = list(range(g))
        sa = [new() for _ in preds]; sb = [new() for _ in preds]
        clauses.append(sa[:]); clauses.append(sb[:])
        for i in range(len(preds)):
            for j in range(i + 1, len(preds)):
                clauses.append([-sa[i], -sa[j]]); clauses.append([-sb[i], -sb[j]])
        # symmetry: for binary gates require a < b
        for i in range(len(preds)):
            for j in range(i + 1):
                clauses.append([-sa[i], -sb[j], tNOT])
        for r in range(R):
            va, vb, vg = new(), new(), val[(g, r)]
            for i, p in enumerate(preds):
                for c in lit_eq(va, p, r): clauses.append([-sa[i]] + c)
                for c in lit_eq(vb, p, r): clauses.append([-sb[i]] + c)
            clauses += [[-tAND, -vg, va], [-tAND, -vg, vb], [-tAND, vg, -va, -vb]]
            clauses += [[-tOR, vg, -va], [-tOR, vg, -vb], [-tOR, -vg, va, vb]]
            clauses += [[-tNOT, vg, va], [-tNOT, -vg, -va]]
    out = n + s - 1
    for r in range(R): clauses.append([val[(out, r)]] if tt[r] else [-val[(out, r)]])
    with Cadical153(bootstrap_with=clauses) as S:
        return S.solve()
if __name__ == '__main__':
    out = []
    for n in (2, 4, 6, 8):
        tt = table(n); ones = sum(tt)
        deps = [i for i in range(n) if any(tt[r] != tt[r ^ (1 << (n - 1 - i))] for r in range(2 ** n))]
        line = f"n={n}: |SAT_n| = {ones} of {2**n}, depends on {len(deps)} bits"
        print(line, flush=True)
        if ones in (0, 2 ** n): out.append(line + ", constant"); continue
        t0 = time.time(); s = 1; found = None
        while s <= 16 and time.time() - t0 < 400:
            if exists(n, tt, s): found = s; break
            s += 1
        out.append(line + f", minimum circuit size = {found if found else '>' + str(s - 1)} ({time.time()-t0:.1f}s), ratio = {found / n if found else 'n/a'}")
        print(out[-1], flush=True)
    open('r1112_out.txt', 'w').write("\n".join(out) + "\n")
