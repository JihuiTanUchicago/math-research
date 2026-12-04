# Auditor tests for sections 9 to 11 of proofs/R034_GENERALIZATION_CLAUDE_01.md (run 20).
# Independent of r364.py, r366.py, r367.py, r370.py (not read). Direct expansion in the exterior algebra over F_2.
# python3 audits/scripts/audit_r034_claude_sec8_11.py
import random, itertools
def primes(lo, hi): return [q for q in range(lo, hi) if q > 1 and all(q % d for d in range(2, int(q**.5)+1))]
class Code:
    def __init__(s, p, lam): s.p, s.lam = p, lam
    # variables: ('x',a), ('y',i), ('z',i), ('w',i)
    def v(s, t, i): return (t, i % s.p)
    def g(s, var, j):
        t, i = var
        return (t, (i + j*{'x': 0, 'y': 1, 'z': 1, 'w': s.lam}[t]) % s.p)
    def orbit_sum(s, prods):
        S = set()
        for A, B in prods:
            for j in range(s.p):
                gA = [frozenset(s.g(v, j) for v in m) for m in A]; gB = [frozenset(s.g(v, j) for v in m) for m in B]
                for m in gA:
                    for k in gB:
                        if not (m & k): S ^= {m | k}
        return S
    def target(s, rows):
        return {frozenset((('x', a), ('y', b), ('z', (a+b) % s.p), ('w', (a+s.lam*b) % s.p))) for a in rows for b in range(s.p)}
    def check(s, prods, rows):
        R = s.orbit_sum(prods) ^ s.target(rows)
        return all(sum(1 for v in m if v[0] == 'x') == 2 for m in R)
def F(C, *terms):   # terms like ('x',0,'z',0)
    S = set()
    for t in terms: S ^= {frozenset((C.v(t[0], t[1]), C.v(t[2], t[3])))}
    return S
def gadget10(C, gam):
    p, lam = C.p, C.lam; inv = pow(lam, -1, p)
    c = lam-1; beta = -(lam+1)*inv; c1 = (lam*lam-1)*inv; c2 = (lam-1)**2*inv
    A1 = F(C, ('x', 0, 'z', 0), ('x', c, 'y', beta), ('y', 0, 'z', gam)); B1 = F(C, ('x', gam, 'w', gam), ('y', 0, 'w', 0))
    A2 = F(C, ('x', c, 'y', 0), ('x', lam+1, 'z', c1), ('z', c, 'w', 0))
    B2 = F(C, ('x', lam, 'y', -1), ('x', lam+1, 'z', c2), ('y', beta, 'w', 0), ('z', c, 'w', c))
    return [(A1, B1), (A2, B2)], {0, gam % p, c % p, lam % p, (lam+1) % p}
# ---- section 10: closed form, all (lambda, p, gamma) ----
n = bad = 0
for lam in range(2, 12):
    for p in primes(2, 60):
        if (lam*(lam*lam-1)) % p == 0: continue
        C = Code(p, lam)
        for gam in range(p):
            if gam in {0, (lam-1) % p, lam % p, (lam+1) % p}: continue
            pr, rows = gadget10(C, gam); n += 1
            if len(rows) != 5 or not C.check(pr, rows): bad += 1
print('section 10: triples (lambda, p, gamma) tested', n, 'failures', bad)
# lambda = 3, gamma = 1 for all primes 5 <= p < 200
bad = 0
for p in primes(5, 200):
    C = Code(p, 3); pr, rows = gadget10(C, 1); bad += not (rows == {0, 1, 2, 3, 4} and C.check(pr, rows))
print('section 10: lambda = 3, gamma = 1, primes 5..199: failures', bad)
# negative controls: perturb one index of the gadget
C = Code(13, 3); pr, rows = gadget10(C, 1); ctl = 0
for which in range(2):
    for side in range(2):
        for m in list(pr[which][side]):
            for var in m:
                if var[0] == 'x': continue
                new = set(pr[which][side]) ^ {m} ^ {frozenset((m - {var}) | {(var[0], (var[1]+1) % 13)})}
                pr2 = [list(q) for q in pr]; pr2[which][side] = new
                ctl += C.check([tuple(q) for q in pr2], rows)
print('section 10: negative controls (one index shifted, p = 13) accepted:', ctl, '(expected 0)')
# section 9: the explicit factors printed for p = 7
C = Code(7, 3)
A1 = F(C, ('x',0,'z',0), ('x',2,'y',1), ('y',0,'z',1)); B1 = F(C, ('x',1,'w',1), ('y',0,'w',0))
A2 = F(C, ('x',2,'y',0), ('x',4,'z',5), ('z',2,'w',0)); B2 = F(C, ('x',3,'y',6), ('x',4,'z',6), ('y',1,'w',0), ('z',2,'w',2))
print('section 9: printed factors at p = 7 give rows 0..4:', C.check([(A1, B1), (A2, B2)], range(5)),
      '; equal to the closed form:', [(A1, B1), (A2, B2)] == gadget10(C, 1)[0])
# ---- section 9: criterion for k products (which rows are covered, exactly) ----
def rows_by_criterion(C, pures):
    """pures: list of sets of pure pair monomials. Rows a with T_a in sum Tr(W.P)."""
    p = C.p
    def canon(m): return min(tuple(sorted(C.g(v, j) for v in m)) for j in range(p))
    ids = {}
    def cid(m): return ids.setdefault(canon(m), len(ids))
    W = [(t, i) for t in 'yzw' for i in range(p)]
    basis = {}
    def red(x):
        while x:
            h = x.bit_length()-1
            if h not in basis: return x
            x ^= basis[h]
        return 0
    for P in pures:
        for v in W:
            x = 0
            for m in P:
                if v not in m: x ^= 1 << cid(m | {v})
            x = red(x)
            if x: basis[x.bit_length()-1] = x
    return [a for a in range(p) if red(1 << cid(frozenset((('y', 0), ('z', a), ('w', a))))) == 0]
ex = []
for p in primes(7, 200):
    C = Code(p, 3); beta = (-4*pow(3, -1, p)) % p
    P1 = F(C, ('y',0,'w',0)); P1p = F(C, ('y',0,'z',1)); P2 = F(C, ('y',beta,'w',0), ('z',2,'w',2)); P2p = F(C, ('z',2,'w',0))
    r12 = rows_by_criterion(C, [P1, P1p, P2, P2p]); r1 = rows_by_criterion(C, [P1, P1p]); r2 = rows_by_criterion(C, [P2, P2p])
    if not (r12 == [0, 1, 2, 3, 4] and len(r1) == 2 and len(r2) == 2): ex.append((p, r12, r1, r2))
print('section 9: criterion, primes 7..199 (%d primes): exceptions to "rows exactly 0..4, each product alone two rows":' % len(primes(7, 200)), ex)
C = Code(7, 3); P1 = F(C, ('y',0,'w',0)); P1p = F(C, ('y',0,'z',1)); P2 = F(C, ('y',1,'w',0), ('z',2,'w',2)); P2p = F(C, ('z',2,'w',0))
print('   p = 7: product 1 alone', rows_by_criterion(C, [P1, P1p]), 'product 2 alone', rows_by_criterion(C, [P2, P2p]))
# numbers of R040
def r040(p): return 2*p*(p//5) + (p % 5)*p + (9*p-3)//2
print('section 9: R040 bound below (p^2+1)/2 exactly for the primes', [p for p in primes(7, 200) if r040(p) < (p*p+1)//2][:3], '...; all primes >= 67:',
      all(r040(p) < (p*p+1)//2 for p in primes(67, 200)), '; none <= 59:', not any(r040(p) < (p*p+1)//2 for p in primes(7, 60)),
      '; values p = 61, 199:', r040(61), r040(199), '; p = 11, 17, 23:', r040(11), r040(17), r040(23))
# ---- section 11: hub and spokes ----
def hub_spokes(C, gam, V, T):
    p, lam = C.p, C.lam; inv = pow(lam, -1, p)
    A0 = F(C, ('x', 0, 'z', 0), ('y', 0, 'z', gam)); B0 = F(C, ('x', gam, 'w', gam), ('y', 0, 'w', 0))
    prods = []; rows = [0, gam % p]
    for v in V:
        A = F(C, ('x', -lam*v, 'w', 0), ('x', lam*v, 'w', lam*v), ('y', 0, 'z', (1-lam)*v))
        B = F(C, ('x', (1-lam)*v, 'w', (1-lam)*v), ('y', 0, 'z', lam*v), ('y', v, 'z', (1-lam)*v))
        A0 ^= F(C, ('x', -lam*v, 'z', lam*v), ('x', lam*v, 'z', -lam*v))
        prods.append((A, B)); rows += [(lam*v) % p, ((1-lam)*v) % p, (-lam*v) % p]
    c = lam-1; beta = -(lam+1)*inv; c1 = (lam*lam-1)*inv; c2 = (lam-1)**2*inv
    for t in T:
        A = F(C, ('x', c*t, 'y', 0), ('x', (lam+1)*t, 'z', c1*t), ('z', c*t, 'w', 0))
        B = F(C, ('x', lam*t, 'y', -t), ('x', (lam+1)*t, 'z', c2*t), ('y', beta*t, 'w', 0), ('z', c*t, 'w', c*t))
        A0 ^= F(C, ('x', c*t, 'y', beta*t))
        prods.append((A, B)); rows += [(c*t) % p, (lam*t) % p, ((lam+1)*t) % p]
    return [(A0, B0)] + prods, rows
random.seed(7); n = bad = 0; mmax = 0
for lam in (2, 3, 4, 5):
    for p in primes(7, 114):
        if (lam*(lam*lam-1)) % p == 0: continue
        C = Code(p, lam)
        for rep in range(2):
            gam = random.randrange(1, p); used = {0, gam}; V = []; T = []
            cand = [('Z', v) for v in range(1, p)] + [('S', t) for t in range(1, p)]; random.shuffle(cand)
            for kind, u in cand:
                tr = {(lam*u) % p, ((1-lam)*u) % p, (-lam*u) % p} if kind == 'Z' else {((lam-1)*u) % p, (lam*u) % p, ((lam+1)*u) % p}
                if len(tr) == 3 and not (tr & used): used |= tr; (V if kind == 'Z' else T).append(u)
            pr, rows = hub_spokes(C, gam, V, T); n += 1; mmax = max(mmax, len(V)+len(T))
            if len(set(rows)) != 2+3*(len(V)+len(T)) or not C.check(pr, rows): bad += 1
print('section 11: random hub-and-spoke instances', n, 'failures', bad, '(largest number of spokes', mmax, ')')
# is the distinctness hypothesis needed? spokes v and -v share rows and their hub additions cancel
C = Code(13, 3); pr, rows = hub_spokes(C, 1, [2, 11], [])
print('section 11: Z spokes v and -v together (rows not distinct): identity holds for the row set mod 2?',
      C.check(pr, [a for a in set(rows) if rows.count(a) % 2]))
# perfect packings for lambda = 3
def perfect(p, lam):
    for gam in range(1, p):
        triples = []
        for u in range(1, p):
            for tr in ({(lam*u) % p, ((1-lam)*u) % p, (-lam*u) % p}, {((lam-1)*u) % p, (lam*u) % p, ((lam+1)*u) % p}):
                if len(tr) == 3 and not (tr & {0, gam}) and tr not in triples: triples.append(tr)
        def rec(free):
            if not free: return True
            a = min(free)
            return any(rec(free - tr) for tr in triples if a in tr and tr <= free)
        if rec(frozenset(range(p)) - {0, gam}): return gam
    return None
for p in (11, 17, 23, 29):
    gam = perfect(p, 3)
    print('section 11: lambda = 3, p =', p, ': perfect packing of Z_p minus {0, gamma} by spoke triples:',
          'none for any gamma' if gam is None else 'exists for gamma = %d, count %d' % (gam, ((p-2)//3+1)*p + (9*p-3)//2))
