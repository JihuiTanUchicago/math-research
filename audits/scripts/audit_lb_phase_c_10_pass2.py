"""Second AI audit, item 24c-10, pass 2: the graph stage of LB33 for the
projected spaces of dimension FOUR and the final degree-one systems, written
from the text of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (graph.py,
graph_cover.cpp, restore.py of the archive were not read).

  python3 audit_lb_phase_c_10_pass2.py [SURVIVORS]

The graph stage is run on ALL 30085 four-dimensional records (c != 0), with
no joint prefilter.  A jointly compatible triple of the graph stage is in
particular a jointly compatible triple of the prefilter, so the numbers of
jointly compatible triples, of records carrying one, of graph lifts and of
final systems must equal those of the archive (280, 52, 952, 7616).
SURVIVORS (optional) = the file cover-survivors.txt written by the archive
program cover.cpp on the dump of audit_lb_phase_c_10.py; if given, the
statistics are also printed restricted to these records (archive: 12790
(space, h) records, 1371136 triples, 47096 individually compatible).

Then, for every graph lift: embedding into W, assertions (U_i in Lambda^2 L,
B_i + a_i' c = U_i, sum h_ij U_i U_j = 0), and the final linear systems for
the 2^3 choices of the c-components of the a_i; planted positive controls
for the final solver."""
import sys, itertools, random
from collections import Counter
from multiprocessing import Pool
from audit_lb_phase_c_10 import *

X = CTX[7]
M12 = [[0 if X.mon[2][j] >> l & 1 else 1 << X.idx[3][X.mon[2][j] | 1 << l] for j in range(21)] for l in range(7)]
M22 = [[0 if X.mon[2][i] & X.mon[2][j] else 1 << X.idx[4][X.mon[2][i] | X.mon[2][j]] for j in range(21)] for i in range(21)]
def m12(l, u):
    r = 0; row = M12[l]; j = 0
    while u:
        if u & 1: r ^= row[j]
        u >>= 1; j += 1
    return r
def m22(u, v):
    r = 0; i = 0
    while u:
        if u & 1:
            row = M22[i]; vv = v; j = 0
            while vv:
                if vv & 1: r ^= row[j]
                vv >>= 1; j += 1
        u >>= 1; i += 1
    return r
HS = [h for h in itertools.product((0, 1), repeat=6) if (h[0] & h[5]) ^ (h[1] & h[4]) ^ (h[2] & h[3])]   # (h01,h02,h03,h12,h13,h23), pfaffian 1
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

def split(lam, c, E, d):
    """E in Lambda^d L (W coordinates) = E0 + c E1 in the splitting L = <c> + K'; vectors of E0 (degree d), E1 (degree d-1) on K"""
    k, img, p, q = project(lam, c)
    cL = c & ~(1 << p)
    rest2 = [i for i in range(9) if i != p and i != q]
    names = {i: j for j, i in enumerate(rest2)}
    img8 = []
    for i in range(9):
        if i == p: img8.append(set())
        elif i == q: img8.append({1 << 7} | {1 << names[j] for j in rest2 if cL >> j & 1})
        else: img8.append({1 << names[i]})
    S = subst(E, img8)
    return X.vec({m for m in S if not m >> 7 & 1}, d), X.vec({m & 127 for m in S if m >> 7 & 1}, d - 1)

def work(arg):
    (lam, c), n = arg
    dimD, cls, spaces, (_, Bv) = analyse(lam, c)
    k, img, p, q = project(lam, c)
    Tv = [X.vec(subst(t, img), 3) for t in T]
    ws = [split(lam, c, contract(lam, t), 2) for t in T]
    assert [x[0] for x in ws] == Bv
    w = [x[1] for x in ws]
    Dp = echelon(Bv)
    out = []
    for s in spaces:
        if len(s) != 4: continue
        R = [u for u in s if reduce(Dp, u)][0]
        Dl = Bv + [R]
        M = echelon([m12(l, u) for l in range(7) for u in s])          # K . Ubar
        nfm = [nf(M, 1 << t) for t in range(35)]
        def nfl(v):
            r = 0; t = 0
            while v:
                if v & 1: r ^= nfm[t]
                v >>= 1; t += 1
            return r
        res = [nfl(t) for t in Tv]
        base = [[nfl(M12[l][j]) for j in range(21)] for l in range(7)]
        colsA = {}; pivA = {}
        def cols(a):
            if a not in colsA:
                cc = [0]*21
                for l in range(7):
                    if a >> l & 1:
                        bl = base[l]
                        for j in range(21): cc[j] ^= bl[j]
                colsA[a] = cc
            return colsA[a]
        indc = {}
        def ind(i, a):
            if (i, a) not in indc:
                if a == 0: indc[(i, a)] = (res[i] == 0)
                else:
                    if a not in pivA: pivA[a] = echelon(cols(a))
                    indc[(i, a)] = (reduce(pivA[a], res[i]) == 0)
            return indc[(i, a)]
        def joint(a3):
            if any(a3[i] == 0 and res[i] for i in range(3)): return False
            cc = [0]*21; tgt = 0
            for i in range(3):
                if a3[i] == 0: continue
                ci = cols(a3[i])
                for j in range(21): cc[j] |= ci[j] << (35*i)
                tgt |= res[i] << (35*i)
            return solve(cc, tgt)[0] is not None
        DD = [m22(Dl[i], Dl[j]) for i, j in PAIRS]
        hrec = []
        for h in HS:
            v = 0
            for t in range(6):
                if h[t]: v ^= DD[t]
            if v: continue
            hm = [[0]*4 for _ in range(4)]
            for t, (i, j) in enumerate(PAIRS): hm[i][j] = hm[j][i] = h[t]
            ccols = []
            for i in range(4):
                coef = 0
                for j in range(4):
                    if hm[i][j]: coef ^= Dl[j]
                for l in range(7): ccols.append(m12(l, coef))
            _, ker = solve(ccols, 0)
            # split the kernel: vectors with independent projections to (v0, v1, v2), and vectors with zero projection
            piv = {}; zero = []
            for kv in ker:
                v = kv
                while v & 0x1fffff:
                    hb = (v & 0x1fffff).bit_length() - 1
                    if hb in piv: v ^= piv[hb]
                    else: piv[hb] = v; break
                if not v & 0x1fffff:
                    if v: zero.append(v)
            pb = list(piv.values())
            st = [len(pb), 1 << len(pb), 0, 0]           # projected dim, triples, individually, jointly
            surv = []
            cur = 0
            for g in range(1 << len(pb)):
                if g: cur ^= pb[(g & -g).bit_length() - 1]
                a3 = tuple(((cur >> (7*i)) & 127) ^ w[i] for i in range(3))
                if ind(0, a3[0]) and ind(1, a3[1]) and ind(2, a3[2]):
                    st[2] += 1
                    if joint(a3):
                        st[3] += 1
                        lifts = [cur]
                        for z in zero: lifts += [x ^ z for x in lifts]
                        surv.append((a3, lifts))
            hrec.append((h, st, surv))
        out.append((s, Dl, hrec))
    return (lam, c, n, w, out)

# ---------------- final stage, in W coordinates (sets of 9-bit monomials) ----------------
MON3 = [m for m in range(512) if bin(m).count('1') == 3]; IDX3 = {m: j for j, m in enumerate(MON3)}
def v3(E):
    r = 0
    for m in E: r |= 1 << IDX3[m]
    return r
def final_setup(lam, c):
    k, img, p, q = project(lam, c)
    rest = [i for i in range(9) if i != p]
    rest2 = [i for i in rest if i != q]
    Lletter = {i: {1 << i} ^ ({1 << p} if lam >> i & 1 else set()) for i in rest}     # the element of L = ker(lambda) with L-coordinate i
    for i in rest: assert not contract(lam, Lletter[i])
    def emb(vec, d):
        """element of Lambda^d K (vector over X.mon[d]) -> Lambda^d K' in W, K' spanned by the L-letters other than q"""
        out = set()
        for j, m in enumerate(X.mon[d]):
            if vec >> j & 1:
                cur = {0}
                for t in range(7):
                    if m >> t & 1: cur = mul(cur, Lletter[rest2[t]])
                out ^= cur
        return out
    L2 = [mul(Lletter[i], Lletter[j]) for i in rest for j in rest if i < j]            # basis of Lambda^2 L
    return p, emb, L2
def final_consistent(Ts, a, U, p, cW, L2):
    """is there C_L in Lambda^2 L with T_i + a_i e_p c = a_i C_L modulo W.U4 for i = 0, 1, 2 ?"""
    M = echelon([v3(mul({1 << j}, u)) for j in range(9) for u in U])
    cc = [0]*len(L2); tgt = 0
    ep_c = mul({1 << p}, cW)
    for i in range(3):
        for j, b in enumerate(L2): cc[j] |= nf(M, v3(mul(a[i], b))) << (84*i)
        tgt |= nf(M, v3(Ts[i] ^ mul(a[i], ep_c))) << (84*i)
    return solve(cc, tgt)[0] is not None

def main():
    filt = None
    if len(sys.argv) > 1:
        filt = set()
        for line in open(sys.argv[1]):
            f = list(map(int, line.split()))
            if f[4] == 4: filt.add((f[0], f[1], tuple(f[5:9])))
    pairs = allowed_pairs(); syms = symmetries(); seen = set(); reps = []
    for pc in pairs:
        if pc in seen or pc[1] == 0: continue
        orb = set((pmask(g, pc[0]), pmask(g, pc[1])) for g in syms); seen |= orb
        rep = min(orb)
        dimD, cls, _, _ = analyse(rep[0], rep[1], want_spaces=False)
        if dimD == 3 and cls != 'excluded': reps.append((rep, len(orb)))
    print('orbits with dim D = 3 surviving LB32, c != 0:', len(reps), 'pairs', sum(n for _, n in reps))
    with Pool(2) as pool: results = pool.map(work, sorted(reps), chunksize=1)
    tot = Counter(); totf = Counter(); dims = Counter(); dimsf = Counter(); hc = Counter(); hcf = Counter()
    survivors = []; orbs = {}
    for lam, c, n, w, out in results:
        for s, Dl, hrec in out:
            tot['spaces'] += 1
            inf = filt is not None and (lam, c, s) in filt
            if inf: totf['spaces'] += 1; hcf[len(hrec)] += 1
            hc[len(hrec)] += 1
            got = False
            for h, st, surv in hrec:
                tot['(space, h)'] += 1; tot['triples'] += st[1]; tot['individually compatible'] += st[2]; tot['jointly compatible'] += st[3]; dims[st[0]] += 1
                if inf:
                    totf['(space, h)'] += 1; totf['triples'] += st[1]; totf['individually compatible'] += st[2]; totf['jointly compatible'] += st[3]; dimsf[st[0]] += 1
                for a3, lifts in surv:
                    got = True
                    survivors.append((lam, c, n, w, s, Dl, h, a3, lifts))
            if got:
                tot['spaces with a jointly compatible triple'] += 1; orbs[(lam, c)] = n
                if filt is not None and not inf: tot['SURVIVING SPACE OUTSIDE THE PREFILTER SET'] += 1
    print('all four-dimensional records:', dict(tot))
    print('   projected kernel dimensions:', sorted(dims.items()), ' number of h per space:', sorted(hc.items()))
    if filt is not None:
        print('restricted to the', len(filt), 'records of SURVIVORS:', dict(totf))
        print('   projected kernel dimensions:', sorted(dimsf.items()), ' number of h per space:', sorted(hcf.items()))
    print('orbits with a jointly compatible triple:', len(orbs), sorted(orbs.items()), 'pairs', sum(orbs.values()))
    # final stage
    nl = 0; nsys = 0; ncons = 0; nctl = 0; rnd = random.Random(2026)
    setups = {}
    for lam, c, n, w, s, Dl, h, a3, lifts in survivors:
        if (lam, c) not in setups: setups[(lam, c)] = final_setup(lam, c)
        p, emb, L2 = setups[(lam, c)]
        cW = lin(c); assert not contract(lam, cW)
        hm = [[0]*4 for _ in range(4)]
        for t, (i, j) in enumerate(PAIRS): hm[i][j] = hm[j][i] = h[t]
        BW = [contract(lam, t) for t in T]
        for i in range(3): assert BW[i] == emb(Dl[i], 2) ^ mul(cW, emb(w[i], 1))          # B_i = D_i + c w_i
        for lf in lifts:
            nl += 1
            v = [(lf >> (7*i)) & 127 for i in range(4)]
            assert tuple(v[i] ^ w[i] for i in range(3)) == a3
            U = [emb(Dl[i], 2) ^ mul(cW, emb(v[i], 1)) for i in range(4)]
            for u in U: assert not contract(lam, u)
            H = set()
            for i in range(4):
                for j in range(i):
                    if hm[i][j]: H ^= mul(U[i], U[j])
            assert not H                                                                   # rank-four kernel relation in W
            for i in range(3): assert BW[i] ^ mul(emb(a3[i], 1), cW) == U[i]               # V_i = B_i + a_i c = U_i
            for eps in range(8):
                a = [emb(a3[i], 1) ^ (cW if eps >> i & 1 else set()) for i in range(3)]
                nsys += 1
                ncons += final_consistent(T, a, U, p, cW, L2)
                if nl % 16 == 1 and eps in (0, 5):
                    # planted positive control: same a_i, U, c; targets a_i (e_p c + C*) + random element of W.U4
                    Cs = set()
                    for b in L2:
                        if rnd.random() < .5: Cs ^= b
                    C0 = mul({1 << p}, cW) ^ Cs
                    Tp = []
                    for i in range(3):
                        t = mul(a[i], C0)
                        for j in range(9):
                            for u in U:
                                if rnd.random() < .5: t ^= mul({1 << j}, u)
                        Tp.append(t)
                    assert final_consistent(Tp, a, U, p, cW, L2); nctl += 1
    print('distinct (space, h) with a jointly compatible triple:', len(set((x[0], x[1], x[4], x[6]) for x in survivors)))
    print('jointly compatible (space, h, triple):', len(survivors), ' graph lifts:', nl, ' final systems:', nsys, ' consistent:', ncons)
    print('planted positive controls of the final solver (all consistent):', nctl)

if __name__ == '__main__': main()
