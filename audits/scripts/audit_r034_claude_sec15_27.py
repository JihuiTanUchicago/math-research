# Auditor tests for sections 15 to 27 of proofs/R034_GENERALIZATION_CLAUDE_01.md (run 22).
# Written without the repository scripts r377 to r388 except where stated (the enumeration conventions of
# r384.py and r386.py were read in order to compare counts).  Python 3 standard library only.
#   python3 audits/scripts/audit_r034_claude_sec15_27.py MODE [args]
# MODES: prop15 | gadget16 | enum16 P LAM | witness22 | lines26 | enum25 P LAM | diag23 P LAM | diag24 P LAM
import sys, random, itertools, json, os
def primes(lo, hi): return [q for q in range(lo, hi) if q > 1 and all(q % d for d in range(2, int(q**.5)+1))]

class XFix:
    """x-fixing shift g on W = y,z,w (groups 0,1,2; variable = G*p+i); cubic orbit classes; criterion of section 1."""
    def __init__(s, p, lam):
        s.p, s.lam, s.sh = p, lam % p, (1, 1, lam % p); s.n = 3*p; s.cc = {}; s.ids = {}
    def tr(s, v, j): G = v // s.p; return G*s.p + (v % s.p + j*s.sh[G]) % s.p
    def canon(s, mon):
        mon = tuple(sorted(mon)); c = s.cc.get(mon)
        if c is None:
            T = [tuple(sorted(s.tr(v, j) for v in mon)) for j in range(s.p)]; c = min(T)
            for t in T: s.cc[t] = c
        return c
    def cid(s, mon):
        c = s.canon(mon)
        return s.ids.setdefault(c, len(s.ids))
    def gens(s, P):
        out = []
        for v in range(s.n):
            x = 0
            for (a, b) in P:
                if v != a and v != b: x ^= 1 << s.cid((v, a, b))
            if x: out.append(x)
        return out
    def rows(s, pures):
        basis = {}
        def red(x):
            while x:
                h = x.bit_length() - 1
                if h not in basis: return x
                x ^= basis[h]
            return 0
        for P in pures:
            for x in s.gens(P):
                x = red(x)
                if x: basis[x.bit_length() - 1] = x
        p = s.p
        return [a for a in range(p) if red(1 << s.cid((0, p + a, 2*p + a))) == 0]
    def trace_zero(s, pairs):
        """pairs: list of (P, P'); True iff Tr(sum P P') = 0."""
        par = {}
        for P, Pp in pairs:
            for m in P:
                for k in Pp:
                    if set(m) & set(k): continue
                    c = s.canon(m + k); par[c] = par.get(c, 0) ^ 1
        return not any(par.values())
    def row_of(s, m):
        """row of a cross-type pure monomial (section 15); None for a same-group monomial."""
        p, lam = s.p, s.lam; a, b = sorted(m); Ga, Gb = a // p, b // p; i, j = a % p, b % p
        if Ga == Gb: return None
        if (Ga, Gb) == (0, 1): return (j - i) % p
        if (Ga, Gb) == (0, 2): return (j - lam*i) % p
        return ((lam*i - j) * pow(lam - 1, -1, p)) % p
    def cross(s): return [(u, v) for u in range(s.n) for v in range(u + 1, s.n) if u // s.p != v // s.p]

def prop15():
    random.seed(15); tot = 0; bad = 0; hist = {}
    for p in (5, 7, 11):
        for lam in (2, 3, 4):
            if lam % p in (0, 1): continue
            C = XFix(p, lam); allp = [(u, v) for u in range(C.n) for v in range(u + 1, C.n)]
            for _ in range(400):
                k = random.randint(1, 3); pures = [random.sample(allp, random.randint(1, 4)) for _ in range(2*k)]
                R = C.rows(pures); allowed = {C.row_of(m) for P in pures for m in P}
                tot += 1; hist[len(R)] = hist.get(len(R), 0) + 1
                if not set(R) <= allowed: bad += 1
            # structured positive control: LB34-type gadget for lam = 2 (section 25): P' = y0z0, P = y0z1 + z0w1
            if lam == 2:
                R = C.rows([[(0, p), ], [(0, p + 1), (p, 2*p + 1)]]); print('   control p', p, "lam 2: P' = y0z0, P = y0z1 + z0w1 rows", R)
    print('prop15: random instances', tot, 'violations of "covered rows are rows of pure monomials":', bad, '| histogram of covered rows', dict(sorted(hist.items())))

def gadget(C, c, e, g):
    p, lam = C.p, C.lam; y = lambda i: i % p; z = lambda i: p + i % p; w = lambda i: 2*p + i % p
    P1 = [(z(0), w(0))]; P1p = [(y(c), w(-lam)), (z(0), w(e))]; P2 = [(z(1), w(0))]; P2p = [(y(g), w(0)), (y(c + 1), w(lam))]
    return P1, P1p, P2, P2p

def gadget16():
    res = {}
    for p in primes(7, 200):
        C = XFix(p, 3); inv = lambda a, b: (a * pow(b, -1, p)) % p
        c, g, e = inv(1, 2), p - 1, inv(17, 4)
        P1, P1p, P2, P2p = gadget(C, c, e, g)
        assert C.trace_zero([(P1, P1p), (P2, P2p)]) and not C.trace_zero([(P1, P1p)])
        R = set(C.rows([P1, P1p, P2, P2p]))
        claimed = [0, 3, inv(3, 2), inv(-3, 2), inv(-9, 2), inv(-17, 8)]
        assert sorted({C.row_of(m) for P in (P1, P1p, P2, P2p) for m in P}) == sorted(set(claimed))
        four = set(claimed[:4])
        res.setdefault((len(R), R == four if len(R) == 4 else None, len(set(claimed))), []).append(p)
    for k, v in sorted(res.items(), key=lambda t: -t[0][0]): print('gadget16: rows covered %d (equal to {0,3,3/2,-3/2}: %s; distinct claimed rows %d): primes' % k, v)

def enum16(p, lam):
    C = XFix(p, lam); hist = {}; six = []
    for c in range(p):
        for e in range(1, p):
            for g in range(p):
                P1, P1p, P2, P2p = gadget(C, c, e, g)
                if not C.trace_zero([(P1, P1p), (P2, P2p)]): hist['invalid'] = hist.get('invalid', 0) + 1; continue
                R = C.rows([P1, P1p, P2, P2p]); hist[len(R)] = hist.get(len(R), 0) + 1
                if len(R) >= 6: six.append((c, e, g))
    print('enum16: p', p, 'lambda', lam, 'triples (c,e,g), e != 0:', p*p*(p-1), 'histogram', hist, 'six rows at', six,
          '| closed form (1/2, 17/4, -1) =', ((pow(2, -1, p)), (17*pow(4, -1, p)) % p, p - 1))

def witness22():
    p, lam = 5, 2
    f = os.path.join(os.path.dirname(__file__), '..', '..', 'experiments', 'a-strength', 'witness_r383_L26_lam2_p5_s11_15.json')
    W = json.load(open(f)); G = 'xyzw'
    def mon(s): return frozenset(((G.index(s[0]), int(s[1])), (G.index(s[2]), int(s[3]))))
    S = set(); nmon = 0
    for A, B in W['products']:
        for a in A:
            for b in B:
                ma, mb = mon(a), mon(b)
                if not (ma & mb): S ^= {ma | mb}
    Q = {frozenset(((0, a), (1, b), (2, (a+b) % p), (3, (a+lam*b) % p))) for a in range(p) for b in range(p)}
    print('witness22: products', len(W['products']), 'sum equals Q_5:', S == Q)
    # the three displayed products and the shift h: x+1, y+1, z+2, w+3
    sh = (1, 1, 2, 3)
    prods = [(['y3w0'], ['x4z2']), (['x1z3', 'z4w0'], ['x1w0', 'x3y1', 'y2w0']), (['x3z3', 'z2w3'], ['x1y1', 'y0w3'])]
    S2 = set(); single = []
    for A, B in prods:
        T = set()
        for a in A:
            for b in B:
                ma, mb = mon(a), mon(b)
                if not (ma & mb): T ^= {ma | mb}
        single.append(sorted(''.join(G[v[0]] + str(v[1]) for v in sorted(m)) + ('' if m in Q else '(junk)') for m in T))
        for j in range(p): S2 ^= {frozenset((v[0], (v[1] + j*sh[v[0]]) % p) for v in m) for m in T}
    print('   displayed three products, orbit sum under h equals Q_5:', S2 == Q, '| monomials of the three products:', single)
    mono = sum(len(A) + len(B) for A, B in prods); print('   monomials in the six factors:', mono)

def lines26():
    for p in (5, 7, 11):
        for lam in (2, 3):
            C = XFix(p, lam); inv = {}; ok = True; edges = {}
            for mon in itertools.combinations(range(C.n), 3):
                typ = tuple(v // p for v in mon); idx = [v % p for v in mon]
                if typ == (0, 1, 2): key = ('yzw', ((idx[1] - idx[0]) % p, (idx[2] - lam*idx[0]) % p))
                elif typ == (0, 0, 1): key = ('yyz', frozenset(((idx[2] - idx[0]) % p, (idx[2] - idx[1]) % p)))
                elif typ == (0, 1, 1): key = ('yzz', frozenset(((idx[1] - idx[0]) % p, (idx[2] - idx[0]) % p)))
                elif typ == (0, 0, 2): key = ('yyw', frozenset(((idx[2] - lam*idx[0]) % p, (idx[2] - lam*idx[1]) % p)))
                elif typ == (0, 2, 2): key = ('yww', frozenset(((idx[1] - lam*idx[0]) % p, (idx[2] - lam*idx[0]) % p)))
                elif typ == (1, 1, 2): key = ('zzw', frozenset(((idx[2] - lam*idx[0]) % p, (idx[2] - lam*idx[1]) % p)))
                elif typ == (1, 2, 2): key = ('zww', frozenset(((idx[1] - lam*idx[0]) % p, (idx[2] - lam*idx[0]) % p)))
                else: continue
                c = C.canon(mon)
                if inv.setdefault(c, key) != key: ok = False
                edges.setdefault(key[0], set()).add(key[1])
            inj = len(set(inv.values())) == len(inv)
            cnt = {t: len(e) for t, e in edges.items()}
            good = cnt['yzw'] == p*p and all(cnt[t] == p*(p-1)//2 for t in cnt if t != 'yzw') and all(len(e) == 2 for t in cnt if t != 'yzw' for e in edges[t])
            # rows are the diagonal points
            diag = all(inv[C.canon((0, p + a, 2*p + a))] == ('yzw', (a, a)) for a in range(p))
            # lines of pure monomials meet the diagonal at row_of(m)
            lineok = True
            for m in C.cross():
                pts = {inv[C.canon(tuple(sorted(m + (t,))))][1] for t in range(C.n) if t // p not in (m[0] // p, m[1] // p)}
                d = [a for a in range(p) if (a, a) in pts]
                if len(pts) != p or d != [C.row_of(m)]: lineok = False
            print('lines26: p', p, 'lambda', lam, '| invariants constant on orbits:', ok, '| injective on classes:', inj, '| counts p^2 and p(p-1)/2:', good,
                  '| rows = diagonal:', diag, '| each line has p points and meets the diagonal exactly at row(m):', lineok)
    # star lemma, support bound (section 27): exhaustive small test of the consequence for P = one monomial, P' = m0
    for p, lam in ((5, 2), (5, 3), (7, 3)):
        C = XFix(p, lam); cross = C.cross(); worst = 0; cases = 0
        m0 = (0, p)  # y0 z0
        for m in cross:
            if m == m0 or not C.trace_zero([([m], [m0])]): continue
            # all l with Tr(l m) in span Tr(W m0): solve by brute force over single supports is exponential; test the star criterion instead
            G0 = C.gens([m0]); basis = {}
            def red(x):
                while x:
                    h = x.bit_length() - 1
                    if h not in basis: return x
                    x ^= basis[h]
                return 0
            for x in G0:
                x = red(x)
                if x: basis[x.bit_length() - 1] = x
            # variables v such that Tr(v m) alone is absorbed by M_0: these are the only possible elements of a support of size one;
            # dimension of {l : Tr(l m) in span(M_0)} gives the largest support
            vecs = []
            for v in range(C.n):
                x = 0 if v in m else 1 << C.cid((v,) + m)
                vecs.append(x)
            # kernel dimension of v -> Tr(v m) modulo span(M_0), restricted to the y-group (alpha^y), z-group, w-group
            for G in range(3):
                b2 = dict(basis); free = 0
                for v in range(G*p, G*p + p):
                    x = vecs[v]
                    while x:
                        h = x.bit_length() - 1
                        if h not in b2: break
                        x ^= b2[h]
                    if x: b2[x.bit_length() - 1] = x
                    else: free += 1
                # centres of the relevant type: one (the monomial m itself) -> bound |alpha| <= 2 when G is a group of m
                if G in (m[0] // p, m[1] // p):
                    cases += 1; worst = max(worst, free)
        print('star27: p', p, 'lambda', lam, "P = one monomial m, P' = y0z0: largest subspace of a group of m absorbed by M_0 has dimension", worst, '(bound of section 27: support <= 2) over', cases, 'cases')

def enum25(p, lam):
    C = XFix(p, lam); cross = C.cross(); byvar = {}
    for m in cross:
        for v in m: byvar.setdefault(v, []).append(m)
    def rep(m):
        return min(C.canon(tuple(sorted((v // p)*p + (v % p * t) % p for v in m))) for t in range(1, p))
    reps = sorted({rep(m) for m in cross})
    full = {}; auth = {}; nfull = nauth = 0; ex = {}; gated = {}
    for m0 in reps:
        g0 = C.gens([m0]); cls0 = {}
        for m in cross:
            if not (set(m) & set(m0)): cls0[m] = C.canon(m + m0)
        level = {frozenset()}
        for size in range(1, 5):
            nxt = set()
            for S in level:
                vs = set(m0)
                for m in S: vs |= set(m)
                for v in vs:
                    for m in byvar[v]:
                        if m != m0 and m not in S: nxt.add(S | {m})
            level = nxt
            for S in level:
                par = {}
                for m in S:
                    c = cls0.get(m)
                    if c is not None: par[c] = par.get(c, 0) ^ 1
                if any(par.values()): continue
                r = len(C.rows([[m0], list(S)])); nfull += 1; full[r] = full.get(r, 0) + 1
                if r >= 3 and len(ex) < 3: ex[(m0, tuple(sorted(S)))] = r
                # convention of r386.py: sorted order is a connected build order
                L = sorted(S); vs = set(m0); okb = True
                for m in L:
                    if not (set(m) & vs): okb = False; break
                    vs |= set(m)
                if okb:
                    nauth += 1; auth[r] = auth.get(r, 0) + 1
                    if len(L) == 4:   # r386.py reaches a fourth monomial only when the first three already have trace zero
                        par = {}
                        for m in L[:3]:
                            c = cls0.get(m)
                            if c is not None: par[c] = par.get(c, 0) ^ 1
                        if any(par.values()): gated[r] = gated.get(r, 0) + 1
    nm = lambda i: 'yzw'[i // p] + str(i % p)
    print('enum25: p', p, 'lambda', lam, 'representatives of m0:', [nm(a) + nm(b) for a, b in reps])
    print('   convention of r386.py (increasing order is a connected build order): products', nauth, 'rows histogram', dict(sorted(auth.items())))
    print('   of these, four-monomial products whose three smallest monomials do not have trace zero (never reached by r386.py):', sum(gated.values()), 'rows histogram', dict(sorted(gated.items())))
    print('   ALL connected configurations with 1..4 monomials:                    products', nfull, 'rows histogram', dict(sorted(full.items())))
    print('   examples with >= 3 rows:', [(nm(k[0][0]) + nm(k[0][1]), [nm(a) + nm(b) for a, b in k[1]], v) for k, v in ex.items()])

class Diag:
    """shift h = (1,1,2,1+lam) on x,y,z,w (groups 0..3), quartic classes, diagonals a - b."""
    def __init__(s, p, lam):
        s.p, s.lam, s.sh = p, lam, (1, 1, 2, (1 + lam) % p); s.cc = {}
        s.cross = [(u, v) for u in range(4*p) for v in range(u + 1, 4*p) if u // p != v // p]
        s.diag = {}
        for a in range(p):
            for b in range(p): s.diag[s.cls((a, p + b, 2*p + (a + b) % p, 3*p + (a + lam*b) % p))] = (a - b) % p
    def cls(s, q):
        q = tuple(sorted(q)); c = s.cc.get(q)
        if c is None:
            p = s.p; T = [tuple(sorted((v // p)*p + (v % p + j*s.sh[v // p]) % p for v in q)) for j in range(p)]; c = min(T)
            for t in T: s.cc[t] = c
        return c
    def classes(s, A, B):
        par = {}
        for x in A:
            for y in B:
                if set(x) & set(y): continue
                c = s.cls(x + y); par[c] = par.get(c, 0) ^ 1
        S = [c for c, v in par.items() if v]; nq = sum(1 for c in S if c in s.diag)
        return nq, len(S) - nq

def diag23(p, lam):
    D = Diag(p, lam); assert len(D.diag) == p and len(set(D.diag.values())) == p
    stats = {}; n = 0
    for c in D.diag:
        a, b, cc, d = c
        for (m1, m3) in (((a, b), (cc, d)), ((a, cc), (b, d)), ((a, d), (b, cc))):
            for m2 in D.cross:
                if m2 == m1: continue
                for m4 in D.cross:
                    if m4 == m3: continue
                    k = D.classes((m1, m2), (m3, m4)); stats[k] = stats.get(k, 0) + 1; n += 1
    print('diag23: p', p, 'lambda', lam, 'products', n, '(diagonals, junk) histogram', dict(sorted(stats.items())))
    print('   max diagonals', max(k[0] for k in stats), '| two diagonals without junk:', stats.get((2, 0), 0))

def diag24(p, lam):
    # designed products (m1+m2+m3)(n1+n2+n3), each m_i n_i a monomial of Q_p, first pair up to h; pairs unordered, distinct
    D = Diag(p, lam); Qm = [(a, p + b, 2*p + (a + b) % p, 3*p + (a + lam*b) % p) for a in range(p) for b in range(p)]
    spl = []
    for (a, b, c, d) in Qm:
        for (u, v) in (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))): spl.append((u, v)); spl.append((v, u))
    first = []
    for c in D.diag:
        a, b, cc, d = c
        for (u, v) in (((a, b), (cc, d)), ((a, cc), (b, d)), ((a, d), (b, cc))): first.append((u, v))
    stats = {}; n = 0
    for (m1, n1) in first:
        for i2 in range(len(spl)):
            m2, n2 = spl[i2]
            if m2 == m1 or n2 == n1: continue
            for i3 in range(i2 + 1, len(spl)):
                m3, n3 = spl[i3]
                if m3 in (m1, m2) or n3 in (n1, n2): continue
                k = D.classes((m1, m2, m3), (n1, n2, n3)); stats[k] = stats.get(k, 0) + 1; n += 1
    low = {k: v for k, v in stats.items() if k[1] <= 2}
    print('diag24 (auditor convention): p', p, 'lambda', lam, 'products', n, '| max diagonals overall', max(k[0] for k in stats),
          '| with junk <= 2:', dict(sorted(low.items())), '| min junk when 3 diagonals:', min([k[1] for k in stats if k[0] == 3] + [99]),
          '| min junk when 2 diagonals:', min([k[1] for k in stats if k[0] == 2] + [99]))

if __name__ == '__main__':
    mode = sys.argv[1]; a = [int(t) for t in sys.argv[2:]]
    {'prop15': prop15, 'gadget16': gadget16, 'enum16': enum16, 'witness22': witness22, 'lines26': lines26, 'enum25': enum25, 'diag23': diag23, 'diag24': diag24}[mode](*a)
