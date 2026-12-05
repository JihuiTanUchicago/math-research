# Referee check: Q(T) <= nu(supp T) over F2 and F4 via SAT; also the sharper bound
# Q(T) <= pq(T) := max{q : P(T[J1,J2,J3]) != 0 for some q-subsets} that the R226 proof actually gives.
import itertools, random, sys, time
from pysat.solvers import Cadical153
sys.path.insert(0, '/home/claude/scratch')
from rev226_cb import Field, P, F4M


SATLIM = 25
class Enc:
    def __init__(self):
        self.nv = 0; self.cl = []; self.andc = {}
    def new(self):
        self.nv += 1; return self.nv
    def mono(self, m):  # m: frozenset of vars -> var equal to AND
        if len(m) == 1: return next(iter(m))
        if m in self.andc: return self.andc[m]
        y = self.new()
        for v in m: self.cl.append([-y, v])
        self.cl.append([y] + [-v for v in m])
        self.andc[m] = y; return y
    def xor_eq(self, poly, rhs):
        # poly: set of monomials (frozensets; empty frozenset = constant 1)
        const = 0; lits = []
        for m in poly:
            if len(m) == 0: const ^= 1
            else: lits.append(self.mono(m))
        rhs ^= const
        if not lits:
            if rhs: self.cl.append([])  # contradiction
            return
        acc = lits[0]
        for l in lits[1:]:
            z = self.new()
            self.cl += [[-z, acc, l], [-z, -acc, -l], [z, -acc, l], [z, acc, -l]]
            acc = z
        self.cl.append([acc] if rhs else [-acc])

def padd(p, q): return p ^ q
def pmul(p, q):
    r = set()
    for a in p:
        for b in q:
            m = a | b
            r ^= {m}
    return r
ONE = {frozenset()}

# field elements as tuples of GF(2)-polynomials: F2 -> (p,), F4 -> (p0, p1) meaning p0 + p1 w, w^2 = w+1
def fmul(fname, x, y):
    if fname == 'F2': return (pmul(x[0], y[0]),)
    a0, a1 = x; b0, b1 = y
    return (padd(pmul(a0, b0), pmul(a1, b1)), padd(padd(pmul(a0, b1), pmul(a1, b0)), pmul(a1, b1)))
def fconst(fname, c):
    if fname == 'F2': return (set(ONE) if c else set(),)
    return (set(ONE) if c & 1 else set(), set(ONE) if c >> 1 else set())
def fadd(x, y): return tuple(a ^ b for a, b in zip(x, y))

def has_Q(fname, T, n, q):
    E = Enc(); d = 1 if fname == 'F2' else 2
    def var(): return tuple({frozenset([E.new()])} for _ in range(d))
    A = [[var() for _ in range(n[0])] for _ in range(q)]
    B = [[var() for _ in range(n[1])] for _ in range(q)]
    C = [[var() for _ in range(n[2])] for _ in range(q)]
    supp = [(i, j, k) for i in range(n[0]) for j in range(n[1]) for k in range(n[2]) if T[i][j][k]]
    for a in range(q):
        for b in range(q):
            AB = {}
            for (i, j, k) in supp:
                if (i, j) not in AB: AB[(i, j)] = fmul(fname, A[a][i], B[b][j])
            for c in range(q):
                tot = tuple(set() for _ in range(d))
                for (i, j, k) in supp:
                    term = fmul(fname, fmul(fname, AB[(i, j)], C[c][k]), fconst(fname, T[i][j][k]))
                    tot = fadd(tot, term)
                target = 1 if a == b == c else 0
                E.xor_eq(tot[0], target)
                if d == 2: E.xor_eq(tot[1], 0)
    from pysat.solvers import Glucose4
    import threading
    s = Glucose4(bootstrap_with=E.cl)
    tm = threading.Timer(SATLIM, lambda: s.interrupt()); tm.start()
    r = s.solve_limited(expect_interrupt=True); tm.cancel(); s.delete(); return r

def nu(T, n):
    supp = [(i, j, k) for i in range(n[0]) for j in range(n[1]) for k in range(n[2]) if T[i][j][k]]
    best = 0
    def rec(start, used, cnt):
        nonlocal best
        best = max(best, cnt)
        for idx in range(start, len(supp)):
            c = supp[idx]
            if c[0] in used[0] or c[1] in used[1] or c[2] in used[2]: continue
            used[0].add(c[0]); used[1].add(c[1]); used[2].add(c[2])
            rec(idx + 1, used, cnt + 1)
            used[0].discard(c[0]); used[1].discard(c[1]); used[2].discard(c[2])
    rec(0, [set(), set(), set()], 0)
    return best

def pq(F, T, n):
    best = 0
    for q in range(1, min(n) + 1):
        found = False
        for J1 in itertools.combinations(range(n[0]), q):
            for J2 in itertools.combinations(range(n[1]), q):
                for J3 in itertools.combinations(range(n[2]), q):
                    sub = [[[T[a][b][c] for c in J3] for b in J2] for a in J1]
                    if P(F, sub, q): found = True; break
                if found: break
            if found: break
        if found: best = q
    return best

def Qexact(fname, T, n, lo=0):
    q = lo
    while q < min(n) and has_Q(fname, T, n, q + 1): q += 1
    return q

