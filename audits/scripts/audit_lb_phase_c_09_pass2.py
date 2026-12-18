"""Second AI audit, item 24c-9, pass 2 (run 279).  New angles for LB29 and LB30.

Part A (LB29 WITHOUT the cited classification of pencils).  W = F_2^9.  For pencils (F, D) that are NOT taken
from the block family (all ordered independent pairs of alternating forms on the coordinate 4-space, and
random pairs on coordinate k-spaces, k = 5..9, of prescribed small ranks), solve FG + DE = 0 completely
(126 x 72 system), quotient by the trivial solutions (F,0), (0,D), (D,F), enumerate the quotient if it has
at most 2^6 elements and sample 64 elements otherwise; for every independent quadruple check
  (1) common linear support <= 8,  (2) some nonzero element of the span has rank <= 4,
  (3) LB30 with Q = 0, t = 2: the four triple products FGD, FGE, FDE, GDE vanish.
Part B (LB30, exact identity of the proof on random lifts, Q != 0): for symplectic bases of sparse random
quadrics in 12 variables, t = 3, 4, every shape (D, S_1, U) with j > t:
  prod_{D} P_i * singles = sum_{l >= j-t} gamma_l(Q) e_{d-l}(P_i : i in U) * singles.
      python3 audit_lb_phase_c_09_pass2.py
"""
import random, sys
from itertools import combinations, product
random.seed(279)
N = 9
PAIRS = list(combinations(range(N), 2)); PIDX = {p: i for i, p in enumerate(PAIRS)}
QUADS = list(combinations(range(N), 4)); QIDX = {q: i for i, q in enumerate(QUADS)}
PM = [(1 << i) | (1 << j) for i, j in PAIRS]
QM = {sum(1 << i for i in q): k for q, k in QIDX.items()}
PROD = [[QM[PM[p] | PM[q]] if not PM[p] & PM[q] else -1 for q in range(36)] for p in range(36)]
def bits(x):
    while x:
        l = x & -x; yield l.bit_length() - 1; x ^= l
def qmul(A, B):                       # quadric * quadric -> element of Lambda^4 (126 bits)
    r = 0
    for p in bits(A):
        row = PROD[p]
        for q in bits(B):
            k = row[q]
            if k >= 0: r ^= 1 << k
    return r
def rows(A):
    R = [0] * N
    for p in bits(A):
        i, j = PAIRS[p]; R[i] |= 1 << j; R[j] |= 1 << i
    return R
def rk(vs):
    vs = list(vs); r = 0
    for i in range(len(vs)):
        if not vs[i]: continue
        r += 1; l = vs[i] & -vs[i]
        for j in range(i + 1, len(vs)):
            if vs[j] & l: vs[j] ^= vs[i]
    return r
def kernel(cols):                     # kernel of the map e_k -> cols[k], as combination masks
    piv = {}; ker = []
    for k, v in enumerate(cols):
        c = 1 << k
        while v:
            h = v.bit_length() - 1
            if h not in piv: piv[h] = (v, c); break
            v ^= piv[h][0]; c ^= piv[h][1]
        if not v: ker.append(c)
    return ker
def reduce_mod(basis, v):             # full reduction modulo an echelonised list
    for b in basis:
        if v & (1 << (b.bit_length() - 1)): v ^= b
    return v
def echelon(vs):
    out = []
    for v in vs:
        v = reduce_mod(out, v)
        if v:
            out = [b ^ v if b & (1 << (v.bit_length() - 1)) else b for b in out] + [v]
            out.sort(reverse=True)
    return out
# cubic products for check (3): quadric * quadric * quadric in Lambda^6, by masks
def to_set(A): return {PM[p] for p in bits(A)}
def smul(A, B):
    r = set()
    for a in A:
        for b in B:
            if not a & b: r ^= {a | b}
    return r
stats = {}
def study(F, D, tag):
    if not F or not D or F == D: return
    cols = [qmul(F, 1 << p) for p in range(36)] + [qmul(D, 1 << p) for p in range(36)]
    ker = kernel(cols)
    triv = echelon([F, D << 36, D | (F << 36)])
    quo = []
    for v in ker:
        v = reduce_mod(triv + quo, v)
        if v:
            quo = echelon(quo + [v])
    q = len(quo)
    st = stats.setdefault(tag, dict(pencils=0, with_rel=0, quads=0, maxsup=0, minr={}, qdim={}, sup={}))
    st['pencils'] += 1; st['qdim'][q] = st['qdim'].get(q, 0) + 1
    if q == 0: return
    cands = range(1, 1 << q) if q <= 6 else [random.getrandbits(q) | 1 << random.randrange(q) for _ in range(64)]
    any_rel = False
    for m in cands:
        v = 0
        for i in range(q):
            if m >> i & 1: v ^= quo[i]
        G, E = v & (1 << 36) - 1, v >> 36
        assert qmul(F, G) ^ qmul(D, E) == 0
        if rk([F, D, G, E]) < 4: continue
        any_rel = True; st['quads'] += 1
        sup = rk(rows(F) + rows(D) + rows(G) + rows(E))
        ranks = []
        for co in range(1, 16):
            x = (F if co & 1 else 0) ^ (G if co & 2 else 0) ^ (D if co & 4 else 0) ^ (E if co & 8 else 0)
            ranks.append(rk(rows(x)))
        mr = min(ranks)
        st['maxsup'] = max(st['maxsup'], sup); st['minr'][mr] = st['minr'].get(mr, 0) + 1
        st['sup'][sup] = st['sup'].get(sup, 0) + 1
        assert sup <= 8, ("LB29 support", F, D, G, E)
        assert mr <= 4, ("LB29 minrank", F, D, G, E)
        if st['quads'] % 37 == 0:     # LB30, Q = 0, t = 2: triple products vanish (set arithmetic, 1 in 37)
            S = [to_set(x) for x in (F, G, D, E)]
            for tr in combinations(range(4), 3):
                assert not smul(smul(S[tr[0]], S[tr[1]]), S[tr[2]]), ("LB30 triple", F, D, G, E)
            st['triples'] = st.get('triples', 0) + 1
    st['with_rel'] += any_rel
def rand_form(k, r):                  # sum of r random decomposables u ^ v on the coordinate k-space
    A = 0
    for _ in range(r):
        u = random.randrange(1, 1 << k); v = random.randrange(1, 1 << k)
        for i in bits(u):
            for j in bits(v):
                if i != j: A ^= 1 << PIDX[(min(i, j), max(i, j))]
    return A
part = sys.argv[1] if len(sys.argv) > 1 else 'all'
if part in ('all', 'A'):
    p4 = [PIDX[p] for p in combinations(range(4), 2)]
    forms4 = [sum(1 << p4[i] for i in range(6) if m >> i & 1) for m in range(64)]
    for F, D in product(forms4, forms4): study(F, D, 'all pairs on a 4-space')
    for k in range(5, 10):
        for _ in range(700):
            study(rand_form(k, random.choice((1, 2, 2, 3))), rand_form(k, random.choice((1, 2, 2, 3))), 'random, support in %d coords' % k)
    for _ in range(400):              # pencils with a planted relation: F G = D E with shared linear factors
        a, b, c, d = (rand_form(9, 1) for _ in range(4))
        study(a ^ b, c ^ d, 'random rank <= 4 pairs in 9 coords')
    for tag, st in stats.items():
        print("A:", tag, {k: (dict(sorted(v.items())) if isinstance(v, dict) else v) for k, v in st.items()})
if part in ('all', 'B'):
    n = 12
    def gam(Q, L):                     # gamma_0..gamma_L from the definition, by a layer recursion
        g = [set() for _ in range(L + 1)]; g[0] = {0}
        for m in Q:
            for l in range(L, 0, -1):
                g[l] ^= {m | x for x in g[l - 1] if not m & x}
        return g
    def rq(terms):
        Q = set()
        while len(Q) < terms:
            i, j = random.sample(range(n), 2); Q ^= {(1 << i) | (1 << j)}
        return Q
    checked = nonzero = 0
    for t, reps in ((3, 12), (4, 4)):
        for _ in range(reps):
            A = [rq(3) for _ in range(t)]; B = [rq(3) for _ in range(t)]
            P = [smul(A[i], B[i]) for i in range(t)]
            Q = set()
            for p in P: Q ^= p
            g = gam(Q, t)
            for shape in product(range(4), repeat=t):      # 0 unused, 1 single A, 2 single B, 3 double
                Dd = [i for i in range(t) if shape[i] == 3]; U = [i for i in range(t) if shape[i] == 0]
                S1 = [i for i in range(t) if shape[i] in (1, 2)]
                d, s, u = len(Dd), len(S1), len(U); j = 2 * d + s
                if j <= t: continue
                sing = {0}
                for i in S1: sing = smul(sing, A[i] if shape[i] == 1 else B[i])
                lhs = sing
                for i in Dd: lhs = smul(lhs, P[i])
                rhs = set()
                for l in range(j - t, d + 1):
                    e = set()
                    for J in combinations(U, d - l):
                        x = {0}
                        for i in J: x = smul(x, P[i])
                        e ^= x
                    rhs ^= smul(smul(g[l], e), sing)
                assert lhs == rhs, ("LB30", shape)
                checked += 1; nonzero += bool(lhs)
    print("B: LB30 identity: shapes checked", checked, "with nonzero product", nonzero, "(t = 3: 12 lifts, t = 4: 4 lifts, n = 12)")
