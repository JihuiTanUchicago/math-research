"""Second AI audit, item 24c-10 (file C_10: LB32, LB33).
Written from the text of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md, without
reading experiments/exterior-lb/phase_c10/*.py, *.cpp (README and results.txt
were read).
  python3 audit_lb_phase_c_10.py           LB32 counts, symmetries, orbits,
                                           number of projected spaces, c = 0 orbit
  python3 audit_lb_phase_c_10.py brute N   completeness of the symplectic
                                           completion on N pairs by brute force
  python3 audit_lb_phase_c_10.py dump F    also writes the records for
                                           audit_lb_phase_c_10.c to the file F
Elements of the squarefree algebra on at most 9 letters: Python sets of
bitmask monomials (W coordinates) or integers over an index of monomials of
fixed degree (K coordinates 0..6 or 0..7)."""
import sys, itertools
from collections import Counter

def mul(A, B):
    r = set()
    for a in A:
        for b in B:
            if not a & b: r ^= {a | b}
    return r
def contract(lam, T):
    r = set()
    for m in T:
        for i in range(9):
            if m >> i & 1 and lam >> i & 1: r ^= {m ^ (1 << i)}
    return r
T = [set((1 << b) | (1 << (3 + (a + b) % 3)) | (1 << (6 + (a + 2*b) % 3)) for b in range(3)) for a in range(3)]
def lin(mask): return {1 << i for i in range(9) if mask >> i & 1}

def subst(E, images):
    """algebra map: letter i -> images[i] (a set of monomials, possibly empty)"""
    out = set()
    for m in E:
        cur = {0}
        for i in range(9):
            if m >> i & 1:
                cur = mul(cur, images[i])
                if not cur: break
        out ^= cur
    return out

class Kctx:
    """index of monomials of K = F_2^k (k = 7 or 8)"""
    def __init__(s, k):
        s.k = k
        s.mon = {d: [sum(1 << i for i in c) for c in itertools.combinations(range(k), d)] for d in (1, 2, 3, 4)}
        s.idx = {d: {m: j for j, m in enumerate(s.mon[d])} for d in (1, 2, 3, 4)}
        s.tab = {}
    def vec(s, E, d):
        v = 0
        for m in E: v ^= 1 << s.idx[d][m]
        return v
    def mulv(s, a, da, b, db):
        """product of vectors of degrees da, db -> degree da+db vector"""
        key = (da, db)
        if key not in s.tab:
            t = []
            for ma in s.mon[da]:
                row = []
                for mb in s.mon[db]:
                    row.append(None if ma & mb else s.idx[da + db][ma | mb])
                t.append(row)
            s.tab[key] = t
        t = s.tab[key]; r = 0
        ia = 0
        while a:
            if a & 1:
                row = t[ia]; bb = b; ib = 0
                while bb:
                    if bb & 1 and row[ib] is not None: r ^= 1 << row[ib]
                    bb >>= 1; ib += 1
            a >>= 1; ia += 1
        return r
CTX = {7: Kctx(7), 8: Kctx(8)}

def echelon(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return piv
def reduce(piv, v):
    while v:
        h = v.bit_length() - 1
        if h in piv: v ^= piv[h]
        else: return v
    return 0
def nf(piv, v):
    """normal form of v modulo the span of an echelon system (reduce() only tests membership)"""
    for h in sorted(piv, reverse=True):
        if v >> h & 1: v ^= piv[h]
    return v
def canon(vs):
    """reduced echelon basis as a sorted tuple (canonical name of a subspace)"""
    piv = echelon(vs)
    hs = sorted(piv)
    for h in hs:                      # back substitution
        for g in hs:
            if g > h and piv[g] >> h & 1: piv[g] ^= piv[h]
    return tuple(piv[h] for h in hs)
def solve(cols, target):
    """one solution x (bitmask over cols) of sum x_j cols[j] = target, and a basis of the kernel; None if inconsistent"""
    piv = {}; ker = []
    for j, v in enumerate(cols):
        tag = 1 << j
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; tag ^= piv[h][1]
            else: piv[h] = (v, tag); break
        if not v: ker.append(tag)
    x = 0; v = target
    while v:
        h = v.bit_length() - 1
        if h not in piv: return None, ker
        v ^= piv[h][0]; x ^= piv[h][1]
    return x, ker

def project(lam, c):
    """returns (k, images) : the algebra map Lambda W -> Lambda K of the text
    (kill e_p, p the lowest letter of lambda; then kill c through its lowest letter q)"""
    p = (lam & -lam).bit_length() - 1
    rest = [i for i in range(9) if i != p]
    cL = c & ~(1 << p)                 # c in the coordinates of L (drop e_p)
    if c == 0:
        names = {i: j for j, i in enumerate(rest)}
        return 8, [set() if i == p else {1 << names[i]} for i in range(9)], p, None
    q = (cL & -cL).bit_length() - 1
    rest2 = [i for i in rest if i != q]
    names = {i: j for j, i in enumerate(rest2)}
    img = []
    for i in range(9):
        if i == p: img.append(set())
        elif i == q: img.append({1 << names[j] for j in rest2 if cL >> j & 1})
        else: img.append({1 << names[i]})
    return 7, img, p, q

def allowed_pairs():
    out = []
    for lam in range(1, 512):
        B = [contract(lam, t) for t in T]
        P = mul(mul(B[0], B[1]), B[2])
        for c in range(512):
            if bin(c & lam).count('1') & 1: continue      # c in ker lambda
            if c == 0:
                if not P: out.append((lam, 0))
            elif not mul(lin(c), P): out.append((lam, c))
    return out

def symmetries():
    syms = []
    Tset = set(frozenset(t) for t in T)
    for g in itertools.permutations(range(3)):
        for s0 in itertools.permutations(range(3)):
            for s1 in itertools.permutations(range(3)):
                for s2 in itertools.permutations(range(3)):
                    ss = (s0, s1, s2)
                    perm = [3*g[i//3] + ss[i//3][i % 3] for i in range(9)]
                    def pm(m): return sum(1 << perm[i] for i in range(9) if m >> i & 1)
                    if set(frozenset(pm(m) for m in t) for t in T) == Tset: syms.append(perm)
    return syms
def pmask(perm, m): return sum(1 << perm[i] for i in range(9) if m >> i & 1)

def analyse(lam, c, want_spaces=True):
    """classification of LB32 and the list of all projected spaces (canonical bases in Lambda^2 K)"""
    k, img, p, q = project(lam, c)
    X = CTX[k]
    Bv = [X.vec(subst(contract(lam, t), img), 2) for t in T]
    Dp = echelon(Bv); dimD = len(Dp)
    if dimD < 3: return dimD, 'lowdim', [], (X, Bv)
    elems = [0]
    for b in Bv: elems += [e ^ b for e in elems]
    elems = elems[1:]
    zero_pair = any(X.mulv(elems[i], 2, elems[j], 2) == 0 for i in range(7) for j in range(i))
    spaces = set()
    if zero_pair: spaces.add(canon(Bv))
    n2 = len(X.mon[2])
    for r in elems:
        comp = [b for b in Bv]
        # complete r to a basis of D: pick A', B' among B_i such that (r, A', B') is independent
        for i in range(3):
            for j in range(i):
                if len(echelon([r, Bv[i], Bv[j]])) == 3: A_, B_ = Bv[i], Bv[j]
        cols = [X.mulv(r, 2, 1 << j, 2) for j in range(n2)]
        x, ker = solve(cols, X.mulv(A_, 2, B_, 2))
        if x is None: continue
        # all solutions R = x + kernel; spaces D + <R>, R not in D
        kred = []; pv = dict(Dp)
        for kv in ker:                 # kernel modulo D
            v = reduce(pv, kv)
            if v: pv[v.bit_length() - 1] = v; kred.append(kv)
        cur = x
        for g in range(1 << len(kred)):
            if g: cur ^= kred[(g & -g).bit_length() - 1]
            if reduce(Dp, cur):
                spaces.add(canon(Bv + [cur]))
                if not want_spaces: break
    has4 = any(len(s) == 4 for s in spaces)
    cls = 'zero_pair' if zero_pair else ('extend' if has4 else 'excluded')
    return dimD, cls, sorted(spaces), (X, Bv)

def brute_spaces(lam, c):
    """all 4-dimensional spaces D + <R> in Lambda^2 K carrying a rank-four alternating h with zero product, by brute force over R"""
    k, img, p, q = project(lam, c); X = CTX[k]
    Bv = [X.vec(subst(contract(lam, t), img), 2) for t in T]
    Dp = echelon(Bv); n2 = len(X.mon[2])
    comp = [1 << j for j in range(n2) if True]
    pv = dict(Dp); free = []
    for j in range(n2):
        v = reduce(pv, 1 << j)
        if v: pv[v.bit_length() - 1] = v; free.append(1 << j)
    DD = {(i, j): X.mulv(Bv[i], 2, Bv[j], 2) for i in range(3) for j in range(i)}
    DR = [[X.mulv(Bv[i], 2, f, 2) for f in free] for i in range(3)]
    # rank-four alternating 4x4 matrices: pfaffian h01 h23 + h02 h13 + h03 h12 = 1
    hs = [h for h in itertools.product((0, 1), repeat=6) if (h[0] & h[5]) ^ (h[1] & h[4]) ^ (h[2] & h[3])]
    # h = (h01,h02,h03,h12,h13,h23), index 3 = R
    out = set(); cur = 0; pr = [0, 0, 0]
    for g in range(1, 1 << len(free)):
        b = (g & -g).bit_length() - 1
        cur ^= free[b]
        for i in range(3): pr[i] ^= DR[i][b]
        for h in hs:
            v = 0
            if h[0]: v ^= DD[(1, 0)]
            if h[1]: v ^= DD[(2, 0)]
            if h[3]: v ^= DD[(2, 1)]
            if h[2]: v ^= pr[0]
            if h[4]: v ^= pr[1]
            if h[5]: v ^= pr[2]
            if v == 0: out.add(canon(Bv + [cur])); break
    return out

if __name__ == '__main__':
    pairs = allowed_pairs()
    print('allowed (lambda, c) at b = 0:', len(pairs), ' with c = 0:', sum(1 for l, c in pairs if c == 0))
    if len(sys.argv) > 2 and sys.argv[1] == 'brute':
        import random
        random.seed(int(sys.argv[2]))
        cand = [pc for pc in pairs if pc[1]]
        for lam, c in random.sample(cand, int(sys.argv[2])):
            dimD, cls, spaces, _ = analyse(lam, c)
            if dimD < 3: print((lam, c), 'dim D =', dimD, '(skipped)'); continue
            s4 = set(s for s in spaces if len(s) == 4)
            bs = brute_spaces(lam, c)
            print((lam, c), cls, 'four-dimensional spaces: completion', len(s4), 'brute force', len(bs), 'equal', s4 == bs)
            assert s4 == bs
        sys.exit()
    syms = symmetries(); print('symmetries', len(syms))
    pset = set(pairs)
    orbit = {}
    for pc in pairs:
        if pc in orbit: continue
        orb = set((pmask(g, pc[0]), pmask(g, pc[1])) for g in syms)
        assert orb <= pset
        rep = min(orb)
        for o in orb: orbit[o] = (rep, len(orb))
    cls_hist = Counter(); info = {}
    for lam, c in pairs:
        dimD, cls, _, _ = analyse(lam, c, want_spaces=False)
        cls_hist[(c != 0, dimD, cls)] += 1; info[(lam, c)] = (dimD, cls)
    print('LB32 histogram (c != 0, dim D, class):', sorted(cls_hist.items()))
    for rep in set(orbit.values()):   # classification is constant on orbits
        pass
    for pc in pairs: assert info[pc][0] == info[orbit[pc][0]][0] and (info[pc][1] == 'excluded') == (info[orbit[pc][0]][1] == 'excluded')
    reps = sorted(set(orbit.values()))
    low = [(r, n) for r, n in reps if info[r][0] == 2]
    print('dim D = 2 orbits:', len(low), [(r[0], r[1], n) for r, n in low])
    surv = [(r, n) for r, n in reps if info[r][0] == 3 and info[r][1] != 'excluded']
    print('surviving dim D = 3: orbits', len(surv), 'pairs', sum(n for r, n in surv))
    dump = open(sys.argv[2], 'w') if len(sys.argv) > 2 and sys.argv[1] == 'dump' else None
    total = 0; dimh = Counter()
    for (lam, c), n in surv:
        dimD, cls, spaces, (X, Bv) = analyse(lam, c)
        total += len(spaces)
        for s in spaces: dimh[(c != 0, len(s))] += 1
        k, img, p, q = project(lam, c)
        Tv = [X.vec(subst(t, img), 3) for t in T]
        if c == 0:
            # individual test of LB33 in the c = 0 orbit (K = L of dimension 8)
            ok_any = 0
            for s in spaces:
                M = echelon([X.mulv(1 << j, 1, u, 2) for j in range(X.k) for u in s])
                good = True
                for t in Tv:
                    res = nf(M, t); found = (res == 0)
                    if not found:
                        for a in range(1, 1 << X.k):
                            cols = [nf(M, X.mulv(a, 1, 1 << j, 2)) for j in range(len(X.mon[2]))]
                            if solve(cols, res)[0] is not None: found = True; break
                    if not found: good = False; break
                ok_any += good
            print('c = 0 orbit', (lam, c), 'size', n, 'projected spaces', len(spaces), 'passing the three individual tests:', ok_any)
        elif dump:
            for s in spaces:
                dump.write('%d %d %d %d %s %s %s\n' % (lam, c, n, len(s), ' '.join(map(str, s)), ' '.join(map(str, Tv)), ' '.join(map(str, Bv))))
    print('projected spaces over the orbit representatives:', total, 'by (c != 0, dimension):', sorted(dimh.items()))
