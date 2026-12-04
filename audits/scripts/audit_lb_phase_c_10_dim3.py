"""Second AI audit, item 24c-10: the LB33 tests for ALL projected spaces of
dimension three (c != 0), including those missed by
experiments/exterior-lb/phase_c10 (its zero-pair test looks at 3 of the 7
planes of D only).  Written from the text of LB33.
  python3 audit_lb_phase_c_10_dim3.py"""
import itertools, sys
from collections import Counter
from audit_lb_phase_c_10 import *

def split(lam, c, E, d):
    """E in Lambda^d L (W coordinates) = E0 + c E1 in the splitting L = <c> + K'; returns vectors of E0 (degree d), E1 (degree d-1) on K"""
    k, img, p, q = project(lam, c); X = CTX[7]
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

def main():
    pairs = allowed_pairs(); syms = symmetries(); pset = set(pairs); seen = set(); reps = []
    for pc in pairs:
        if pc in seen or pc[1] == 0: continue
        orb = set((pmask(g, pc[0]), pmask(g, pc[1])) for g in syms); seen |= orb
        reps.append((min(orb), len(orb)))
    X = CTX[7]; n2 = 21
    hs = [h for h in itertools.product((0, 1), repeat=6) if (h[0] & h[5]) ^ (h[1] & h[4]) ^ (h[2] & h[3])]
    # h = (h01, h02, h03, h12, h13, h23)
    tot = Counter(); nrec = 0
    for (lam, c), n in sorted(reps):
        dimD, cls, spaces, (_, Bv) = analyse(lam, c)
        if dimD < 3: continue
        s3 = [s for s in spaces if len(s) == 3]
        if not s3: continue
        assert len(s3) == 1 and s3[0] == canon(Bv)
        nrec += 1
        k, img, p, q = project(lam, c)
        Tv = [X.vec(subst(t, img), 3) for t in T]
        # which planes of D have zero product; is the record found by the 3-plane test of the repository?
        elems = {}
        for m in range(1, 8):
            v = 0
            for i in range(3):
                if m >> i & 1: v ^= Bv[i]
            elems[m] = v
        zero_planes = sorted(set(tuple(sorted((a, b, a ^ b))) for a in range(1, 8) for b in range(1, a) if X.mulv(elems[a], 2, elems[b], 2) == 0))
        M = echelon([X.mulv(1 << j, 1, u, 2) for j in range(7) for u in Bv])      # K . Ubar
        res = [nf(M, t) for t in Tv]
        colsA = {}
        def cols(a):
            if a not in colsA: colsA[a] = [nf(M, X.mulv(a, 1, 1 << j, 2)) for j in range(n2)]
            return colsA[a]
        ind = []
        for i in range(3):
            ok = set()
            for a in range(128):
                if a == 0:
                    if res[i] == 0: ok.add(0)
                elif solve(cols(a), res[i])[0] is not None: ok.add(a)
            ind.append(ok)
        def joint(a3):
            # one C0' with a_i C0' = T_i' modulo K.Ubar for i = 0, 1, 2 (stack the three blocks)
            if any(a3[i] == 0 and res[i] for i in range(3)): return False
            cc = [0]*n2; tgt = 0
            for i in range(3):
                if a3[i] == 0: continue
                ci = cols(a3[i])
                for j in range(n2): cc[j] |= ci[j] << (35*i)
                tgt |= res[i] << (35*i)
            return solve(cc, tgt)[0] is not None
        # prefilter of the text: any triple of individually compatible a_i' jointly solvable?
        pre = sum(1 for a3 in itertools.product(*ind) if joint(a3)) if len(ind[0])*len(ind[1])*len(ind[2]) <= 300000 else -1
        # graph stage
        w = [split(lam, c, contract(lam, t), 2) for t in T]
        assert [x[0] for x in w] == Bv
        w = [x[1] for x in w]
        DD = {(0, 1): X.mulv(Bv[0], 2, Bv[1], 2), (0, 2): X.mulv(Bv[0], 2, Bv[2], 2), (1, 2): X.mulv(Bv[1], 2, Bv[2], 2)}
        st = Counter(); survivors = []
        for h in hs:
            h01, h02, h03, h12, h13, h23 = h
            if (DD[(0, 1)] if h01 else 0) ^ (DD[(0, 2)] if h02 else 0) ^ (DD[(1, 2)] if h12 else 0): continue
            st['h'] += 1
            # unknowns v_0..v_3 in K (28 bits); equation sum_{i<j} h_ij (v_i D_j + D_i v_j) = 0, D_3 = 0
            ccols = []
            for i in range(4):
                coef = 0                # v_i multiplies sum_j h_ij D_j
                hrow = {0: (0, h01, h02, h03), 1: (h01, 0, h12, h13), 2: (h02, h12, 0, h23), 3: (h03, h13, h23, 0)}[i]
                for j in range(3):
                    if hrow[j]: coef ^= Bv[j]
                for l in range(7): ccols.append(X.mulv(1 << l, 1, coef, 2))
            _, ker = solve(ccols, 0)
            # kernel elements with v_3 != 0, projected to (v0, v1, v2)
            proj = set(); cur = 0; weak = set()
            for g in range(1 << len(ker)):
                if g: cur ^= ker[(g & -g).bit_length() - 1]
                if cur >> 21: proj.add(cur & ((1 << 21) - 1))
                weak.add(cur & ((1 << 21) - 1))
            # weaker variant (v_3 = 0 allowed, as in the repository run): must fail as well
            for v in weak:
                a3 = tuple(((v >> (7*i)) & 127) ^ w[i] for i in range(3))
                st['weak triples'] += 1
                if all(a3[i] in ind[i] for i in range(3)):
                    st['weak individually compatible'] += 1
                    if joint(a3): st['weak jointly compatible'] += 1
            st['projected kernel dims'] = st.get('projected kernel dims', 0)
            for v in proj:
                a3 = tuple(((v >> (7*i)) & 127) ^ w[i] for i in range(3))
                st['triples'] += 1
                if all(a3[i] in ind[i] for i in range(3)):
                    st['individually compatible'] += 1
                    if joint(a3): st['jointly compatible'] += 1; survivors.append((h, a3))
        for kk in ('h', 'triples', 'individually compatible', 'jointly compatible', 'weak triples', 'weak individually compatible', 'weak jointly compatible'): tot[kk] += st[kk]
        print('record', (lam, c), 'orbit size', n, 'class', cls, 'zero planes', len(zero_planes),
              'found by the 3-plane test:', any(pl in ((1, 2, 3), (1, 4, 5), (2, 4, 6)) for pl in zero_planes), '(in the basis B_0, B_1, B_2; indicative only)',
              '| individually compatible a_i:', [len(x) for x in ind], 'joint prefilter triples:', pre,
              '| rank-four h:', st['h'], 'triples:', st['triples'], 'individually compatible:', st['individually compatible'], 'jointly compatible:', st['jointly compatible'], '| without v_3 != 0: triples', st['weak triples'], 'individually', st['weak individually compatible'], 'jointly', st['weak jointly compatible'])
        if survivors: print('   SURVIVORS', survivors[:5])
    print('dimension-three records:', nrec, dict(tot))
main()
