# Auditor tests for sections 12 to 14 of proofs/R034_GENERALIZATION_CLAUDE_01.md (run 21).
# Independent of r371.py ... r376.py (not read; only their result files and the witness JSON files are used as data).
# Exterior algebra over F_2 = squarefree commutative algebra; a monomial is a sorted tuple of variable ids.
#   python3 audits/scripts/audit_r034_claude_sec12_14.py witness     (verify the stored witness files)
#   python3 audits/scripts/audit_r034_claude_sec12_14.py pack        (maximum packings, exact)
#   python3 audits/scripts/audit_r034_claude_sec12_14.py build [lam] (auditor's own decompositions, sections 12 and 13)
#   python3 audits/scripts/audit_r034_claude_sec12_14.py tiles       (section 14)
# build takes further arguments: number of tries, then primes; FULL=1 forces the literal expansion for p > 23;
# WIT='dir/witness_lam%d_p%d_%d.json' writes the decomposition in the format of the repository witness files.
import sys, re, json, random, os, itertools
sys.setrecursionlimit(100000)
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(HERE, '..', '..', 'experiments', 'a-strength')
def primes(lo, hi): return [q for q in range(lo, hi) if q > 1 and all(q % d for d in range(2, int(q**.5)+1))]

class Code:
    def __init__(s, p, lam):
        s.p, s.lam = p, lam; s.step = [0, 1, 1, lam % p]
    def v(s, t, i): return 'xyzw'.index(t)*s.p + i % s.p
    def g(s, m, j):
        p = s.p
        return tuple(sorted((u//p)*p + (u % p + j*s.step[u//p]) % p for u in m))
    def Q(s):
        p = s.p
        return {tuple(sorted((a, p+b, 2*p+(a+b) % p, 3*p+(a+s.lam*b) % p))) for a in range(p) for b in range(p)}
    def rows(s, R):
        p = s.p
        return {tuple(sorted((a % p, p+b, 2*p+(a+b) % p, 3*p+(a+s.lam*b) % p))) for a in R for b in range(p)}
    def F(s, *terms):
        S = set()
        for t in terms: S ^= {tuple(sorted((s.v(t[0], t[1]), s.v(t[2], t[3]))))}
        return S
def mul(A, B, S):
    for m in A:
        sm = set(m)
        for k in B:
            if sm.isdisjoint(k): S ^= {tuple(sorted(m+k))}
def expand(prods):
    S = set()
    for A, B in prods: mul(A, B, S)
    return S

# ---------------------------------------------------------------- witness files
def parse(mon, p):
    out = []
    for t, i in re.findall(r'([xyzw])(\d+)', mon): out.append('xyzw'.index(t)*p + int(i))
    assert ''.join(t+i for t, i in re.findall(r'([xyzw])(\d+)', mon)) == mon and len(set(out)) == len(out)
    return tuple(sorted(out))
def witness():
    claimed = {'witness_lam3_p11.json': 57, 'witness_lam3_p17.json': 121, 'witness_lam3_p31.json': 405,
               'witness2_lam3_p13.json': 77, 'witness2_lam3_p19.json': 152, 'witness2_lam3_p23.json': 228}
    W = os.path.join(HERE, '..', 'witnesses')     # decompositions written by this script (build with WIT=...)
    for f in sorted(os.listdir(W)) if os.path.isdir(W) else []: claimed[os.path.join(W, f)] = int(f.split('_')[-1].split('.')[0])
    for f, tot in claimed.items():
        d = json.load(open(os.path.join(EXP, f))); f = os.path.basename(f); p, lam = d['p'], d['lambda']; C = Code(p, lam)
        prods = []
        for P in d['products']:
            assert len(P) == 2
            fac = []
            for side in P:
                ms = [parse(m, p) for m in side]
                assert len(set(ms)) == len(ms) and all(len(m) == 2 for m in ms) and ms
                fac.append(set(ms))
            prods.append(fac)
        ok = expand(prods) == C.Q()
        # negative control: drop the last product
        ctl = expand(prods[:-1]) == C.Q()
        assert len(prods) == tot
        print('%-26s p %2d lambda %d products %4d (claimed %4d) all factors homogeneous quadrics; sum equals Q_p: %s ; control (one product dropped) equals Q_p: %s'
              % (f, p, lam, len(prods), tot, ok, ctl))

# ---------------------------------------------------------------- packings
def triples(N, lam):
    out = {}
    for u in range(1, N):
        for kind, tr in (('S', ((lam-1)*u % N, lam*u % N, (lam+1)*u % N)), ('Z', (lam*u % N, (1-lam)*u % N, -lam*u % N))):
            if len(set(tr)) == 3: out.setdefault(frozenset(tr), (kind, u))
    return out
def best_packing(N, lam, gam, skip, rnd=None, limit=10**7):
    """Disjoint spoke triples inside Z_N minus {0, gam} leaving at most `skip` elements uncovered.
    Exhaustive depth-first search (fewest-candidates branching). Returns list of (kind,u), None (none exists), or 'limit'."""
    T = triples(N, lam); by = {a: [] for a in range(N)}
    for tr in T:
        if 0 in tr or gam in tr: continue
        for a in tr: by[a].append(tr)
    nodes = [0]
    def rec(free, skip):
        if not free: return []
        nodes[0] += 1
        if nodes[0] > limit: raise TimeoutError
        best = None
        for a in free:
            c = [tr for tr in by[a] if tr <= free]
            if best is None or len(c) < len(best[1]): best = (a, c)
            if not c: break
        a, c = best
        if rnd: rnd.shuffle(c)
        for tr in c:
            r = rec(free - tr, skip)
            if r is not None: return [T[tr]] + r
        if skip > 0:
            r = rec(free - {a}, skip-1)
            if r is not None: return r
        return None
    try: return rec(frozenset(range(N)) - {0, gam}, skip)
    except TimeoutError: return 'limit'
def pack():
    # multiplication by a unit of F_p permutes the spoke triples, so gamma = 1 is no restriction for a prime modulus
    table = {7: 1, 11: 3, 13: 3, 17: 5, 19: 5, 23: 6, 29: 8, 31: 9, 37: 11, 41: 12, 43: 13, 47: 14, 53: 16, 59: 19, 61: 19}
    for p, k in table.items():
        left = p-2-3*k
        r = best_packing(p, 3, 1, left); more = best_packing(p, 3, 1, left-3) if left >= 3 else None
        print('p %2d lambda 3: packing with %2d triples: %s ; with %2d triples: %s' % (p, k, 'found' if isinstance(r, list) else r, k+1,
              'impossible (size)' if left < 3 else ('none (exhaustive)' if more is None else ('limit' if more == 'limit' else 'FOUND'))))

# ---------------------------------------------------------------- constructions
def hub_spokes(C, gam, spokes, shift=0):
    """Hub (rows 0, gam) and spokes [(kind,u)], all rows translated by `shift` (x, z, w indices + shift)."""
    p, lam = C.p, C.lam; inv = pow(lam, -1, p); s = shift
    def F(*terms): return C.F(*[(a, i + (s if a in 'xzw' else 0), b, j + (s if b in 'xzw' else 0)) for a, i, b, j in terms])
    A0 = F(('x', 0, 'z', 0), ('y', 0, 'z', gam)); B0 = F(('x', gam, 'w', gam), ('y', 0, 'w', 0))
    prods = []; rows = [s, gam+s]
    c = lam-1; beta = -(lam+1)*inv; c1 = (lam*lam-1)*inv; c2 = (lam-1)**2*inv
    for kind, u in spokes:
        if kind == 'Z':
            v = u
            A = F(('x', -lam*v, 'w', 0), ('x', lam*v, 'w', lam*v), ('y', 0, 'z', (1-lam)*v))
            B = F(('x', (1-lam)*v, 'w', (1-lam)*v), ('y', 0, 'z', lam*v), ('y', v, 'z', (1-lam)*v))
            A0 ^= F(('x', -lam*v, 'z', lam*v), ('x', lam*v, 'z', -lam*v)); rows += [lam*v+s, (1-lam)*v+s, -lam*v+s]
        else:
            t = u
            A = F(('x', c*t, 'y', 0), ('x', (lam+1)*t, 'z', c1*t), ('z', c*t, 'w', 0))
            B = F(('x', lam*t, 'y', -t), ('x', (lam+1)*t, 'z', c2*t), ('y', beta*t, 'w', 0), ('z', c*t, 'w', c*t))
            A0 ^= F(('x', c*t, 'y', beta*t)); rows += [c*t+s, lam*t+s, (lam+1)*t+s]
        prods.append((A, B))
    return [(A0, B0)] + prods, [a % p for a in rows]
def extra_hub(C, s, s2):   # section 13 (a)
    return (C.F(('x', s, 'z', s), ('y', 0, 'z', s2)), C.F(('x', s2, 'w', s2), ('y', 0, 'w', s)))
def orbit(C, prods):
    return [({C.g(m, j) for m in A}, {C.g(m, j) for m in B}) for A, B in prods for j in range(C.p)]
def corrections(C, R):
    """R: set of monomials x_a x_a' u v (u, v pure). Returns (rank, list of (xi, E)) with sum xi*E = R, E invariant."""
    p = C.p; cls = {}; members = {}; M = {}
    def cid(m):
        if m not in cls:
            orb = [C.g(m, j) for j in range(p)]; k = len(members); members[k] = set(orb)
            for o in orb: cls[o] = k
        return cls[m]
    cnt = {}
    for m in R:
        assert m[1] < p <= m[2], 'residual term not of x-degree two'
        k = cid(m[2:]); cnt[(m[:2], k)] = cnt.get((m[:2], k), 0) + 1
    for (pair, k), n in cnt.items():
        assert n == len(members[k]), 'residual not invariant'
        M[pair] = M.get(pair, 0) ^ (1 << k)
    basis = []; tags = {}
    for pair, row in M.items():
        tag = 0
        for i, (piv, b) in enumerate(basis):
            if row >> piv & 1: row ^= b; tag |= 1 << i
        if row: tag |= 1 << len(basis); basis.append((row.bit_length()-1, row))
        tags[pair] = tag
    # matrix-level check: every row is the sum of the tagged basis vectors
    for pair, row in M.items():
        x = 0
        for i, (piv, b) in enumerate(basis):
            if tags[pair] >> i & 1: x ^= b
        assert x == row
    prods = []
    for i, (piv, b) in enumerate(basis):
        xi = {pair for pair in M if tags[pair] >> i & 1}; E = set()
        for k in members:
            if b >> k & 1: E |= members[k]
        prods.append((xi, E))
    return len(basis), prods
def decomposition(C, gam, spokes, full, rnd=None):
    """Section 12/13 construction. Returns (number of products, verified)."""
    p = C.p; prods, rows = hub_spokes(C, gam, spokes); assert len(set(rows)) == len(rows)
    left = sorted(set(range(p)) - set(rows)); mono = []
    if rnd: rnd.shuffle(left)     # which leftover rows are paired by an extra hub, and in which order
    while len(left) >= 2: prods.append(extra_hub(C, left[0], left[1])); left = left[2:]
    covered = set(range(p)) - set(left)
    allp = orbit(C, prods); S = expand(allp) ^ C.rows(covered)
    rk, corr = corrections(C, S)
    for a in left:
        for b in range(p): mono.append(({(a, p+b)}, {(2*p+(a+b) % p, 3*p+(a+C.lam*b) % p)}))
    total = len(allp) + rk + len(mono)
    ok = None
    if full:   # literal expansion of every product, one sum
        every = allp + corr + mono; assert len(every) == total
        ok = expand(every) == C.Q()
        if os.environ.get('WIT'):
            name = lambda m: ''.join('xyzw'[u//p] + str(u % p) for u in m)
            json.dump({'p': p, 'lambda': C.lam, 'products': [[sorted(name(m) for m in A), sorted(name(m) for m in B)] for A, B in every]},
                      open(os.environ['WIT'] % (C.lam, p, total), 'w'))
    return total, rk, ok
def build(lam):
    random.seed(1)
    s12 = {7: 32, 11: 57, 13: 90, 17: 121, 19: 172, 23: 254, 29: 380, 31: 405, 37: 563, 41: 702, 43: 736}
    s13 = {7: 25, 11: 57, 13: 77, 17: 121, 19: 152, 23: 228, 29: 347, 31: 369, 37: 519, 41: 658, 43: 691} if lam == 3 else \
          {7: 26, 11: 56, 13: 77, 17: 134, 19: 151, 23: 228}
    tries = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    only = [int(a) for a in sys.argv[4:]]
    for p in s13:
        if only and p not in only: continue
        C = Code(p, lam); best = None; b12 = None; kmax = None
        for k in range((p-2)//3, 0, -1):
            if isinstance(best_packing(p, lam, 1, p-2-3*k, limit=300000), list): kmax = k; break
        for it in range(tries):
            gam = random.Random(1000*p+it).randrange(1, p)     # deterministic per prime
            k = kmax - 1 if (p-2-3*kmax == 3 and it % 3 == 2) else kmax    # one spoke less and three extra hubs: same count
            sp = best_packing(p, lam, gam, p-2-3*k, random.Random(it), limit=300000)
            if not isinstance(sp, list): continue
            tot, rk, ok = decomposition(C, gam, sp, False, random.Random(it))
            if best is None or tot < best[0]: best = (tot, rk, gam, sp, it)
            if k == kmax:   # section 12 variant: maximum packing, leftover rows monomial, no extra hub
                prods, rows = hub_spokes(C, gam, sp); S = expand(orbit(C, prods)) ^ C.rows(rows); r12 = corrections(C, S)[0]
                t12 = len(prods)*p + r12 + (p-len(rows))*p
                if b12 is None or t12 < b12[0]: b12 = (t12, r12)
        tot, rk, gam, sp, it = best
        tot2, rk2, ok = decomposition(C, gam, sp, p <= 23 or bool(os.environ.get('FULL')), random.Random(it)); assert tot2 == tot
        t12, r12 = b12
        print('lambda %d p %2d: %2d spokes, gamma %2d: section 13 construction: corrections %2d total %4d (claimed %s)%s | section 12 construction (best over the same tries): corrections %2d total %4d (claimed %s) | literal expansion of all products of the section 13 decomposition equals Q_p: %s'
              % (lam, p, len(sp), gam, rk, tot, s13[p], ' REPRODUCED OR BETTER' if tot <= s13[p] else ' not reached', r12, t12,
                 s12.get(p) if lam == 3 else '-', ok if ok is not None else 'matrix level only'))

# ---------------------------------------------------------------- tiles
def tiles():
    lam = 3
    listed = {}
    for line in open(os.path.join(EXP, 'r375_l3.txt')):
        w = line.split()
        if 'PERFECT' in w: listed[int(w[3])] = (int(w[w.index('gamma')+1]), [(s[0], int(s[1:])) for s in w[w.index('spokes')+1:]])
    print('tiles listed for lambda = 3 in r375_l3.txt: N =', sorted(listed))
    for N, (gam, sp) in sorted(listed.items()):
        R = [0, gam]
        for kind, u in sp: R += [2*u, 3*u, 4*u] if kind == 'S' else [3*u, -2*u, -3*u]
        m = len(sp)
        print('  N %2d m %2d: N = 2 + 3m: %s ; R distinct mod N: %s ; range hi - lo = %d' % (N, m, N == 2+3*m, len({a % N for a in R}) == N == len(R), max(R)-min(R)))
    # existence / non-existence by exhaustive search (auditor's own), all gamma
    for N in range(5, 45, 3):
        res = None
        for gam in range(1, N):
            r = best_packing(N, lam, gam, 0, limit=2*10**6)
            if isinstance(r, list): res = (gam, r); break
            if r == 'limit': res = 'limit'
        print('  exhaustive search, N %2d: %s' % (N, 'tile exists (gamma %d)' % res[0] if isinstance(res, tuple) else ('no tile for any gamma' if res is None else 'search limit reached')))
    # Proposition R044 on instances: translated copies, direct expansion
    for N, p in ((8, 61), (11, 101), (20, 197), (68, 0)):
        gam, sp = listed[N]
        # integer representatives of small absolute value
        sp = [(k, u if u <= N//2 else u-N) for k, u in sp]
        best = None
        for g2 in (gam, gam-N):
            R = [0, g2]
            for kind, u in sp: R += [2*u, 3*u, 4*u] if kind == 'S' else [3*u, -2*u, -3*u]
            if best is None or max(R)-min(R) < best[0]: best = (max(R)-min(R), g2, min(R), max(R))
        rng, g2, lo, hi = best
        if p == 0: p = min(q for q in primes(rng+1, rng+400) if q > rng + N)   # room for two copies
        C = Code(p, lam); J = (p-1-hi+lo)//N + 1; prods = []; rows = []
        for j in range(J):
            pr, rw = hub_spokes(C, g2, sp, shift=-lo+j*N); prods += pr; rows += rw
        assert len(set(rows)) == J*N and -lo+(J-1)*N+hi <= p-1
        S = expand(orbit(C, prods)) ^ C.rows(rows)
        ok = all(m[1] < p <= m[2] for m in S)
        rk = corrections(C, S)[0] if p < 250 else None
        print('  tile N %2d (range %3d) at p = %3d: %d copies, %d rows, %d orbit products; x-linear part equals the rows, rest of x-degree two: %s ; corrections rank %s ; uncovered rows %d <= N + hi - lo = %d'
              % (N, rng, p, J, J*N, len(prods)*p, ok, rk, p-J*N, N+rng))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'witness'
    if mode == 'witness': witness()
    elif mode == 'pack': pack()
    elif mode == 'build': build(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    elif mode == 'tiles': tiles()
