#!/usr/bin/env python3
"""Second AI audit, run 330: pass 2 of rounds 708 to 713 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md
(R157, R158, R159, the basis-change sentence of round 713).  Angle of this pass: no sampler.  Every full
restriction over F_2 is listed by exhaustion (audit_r708_r713_rank1_pass2.c, modes 1 and 2) for
  d = 3: ALL all-pairs linear supports of value degree <= 2 (b-matching up to the symmetry of the group
         structure, every c-matching);
  d = 4: the same with nb <= NBMAX b-values (the program needs d * nb <= 24).
On every all-rank-1 full restriction and EVERY valid type assignment:
  (0) every group has a type (b or c)                                   [implicit in R158 'give each group a type']
  (1) at most one bad cell per group, the mate of a bad cell is non-vanishing
  (2) EVERY choice of one non-vanishing non-bad cell per group with distinct b- and c-values is a PIM
  (3) such a choice exists
  (R157 form) uniform type c: every choice of non-vanishing cells with distinct b-values is a PIM (dually type b)
t159: R159 on every full restriction (any ranks) of the d = 3 supports: for every index i some q has
      D[q, i] = 1 and the restriction with row i of B, C dropped is a full restriction of Z - G_q; F072 count.
tbasis: G, H in GL_r(F_2), r = 2, 3: G E_ii H^T diagonal for all i  <=>  G, H monomial (= permutation) and equal.
t4s N SEED: N random d = 4 supports with nb = nc = 6 (2^24 matrices B each, about 10 s per support plus the checks).
Usage: python3 -u audit_r708_r713_pass2.py t3 | t4 NBMAX [orbit] | t4s N SEED | t159 | tbasis     (needs /tmp/a330/full_r1)"""
import itertools, subprocess, sys
BIN = '/tmp/a330/full_r1'

def matchings(d):
    """partial matchings of the 2d cells (cell u in group u // 2) with no pair inside a group"""
    n = 2 * d; out = []
    def rec(free, cur):
        if not free: out.append(tuple(sorted(cur))); return
        u = free[0]; rest = free[1:]
        rec(rest, cur)
        for v in rest:
            if v // 2 != u // 2: rec([w for w in rest if w != v], cur + [(u, v)])
    rec(list(range(n)), []); return out

def orbit_reps(d, ms):
    seen = set(); reps = []
    syms = []
    for perm in itertools.permutations(range(d)):
        for sw in itertools.product((0, 1), repeat=d):
            syms.append([2 * perm[u // 2] + ((u % 2) ^ sw[u // 2]) for u in range(2 * d)])
    for m in ms:
        if m in seen: continue
        reps.append(m)
        for s in syms: seen.add(tuple(sorted(tuple(sorted((s[u], s[v]))) for u, v in m)))
    return reps

def labels(d, m):
    lab = {}; k = 0
    for u, v in m: lab[u] = lab[v] = k; k += 1
    for u in range(2 * d):
        if u not in lab: lab[u] = k; k += 1
    return lab, k

def support(d, mb, mc):
    if set(mb) & set(mc): return None          # two cells sharing b and c: not linear
    lb, nb = labels(d, mb); lc, nc = labels(d, mc)
    return [(u // 2, lb[u], lc[u]) for u in range(2 * d)], nb, nc

def run(mode, d, Z, nb, nc):
    inp = '%d %d %d %d %d\n' % (mode, d, nb, nc, len(Z)) + ''.join('%d %d %d\n' % z for z in Z)
    out = subprocess.run([BIN], input=inp, capture_output=True, text=True).stdout.split('\n')
    res = []; tot = None
    for line in out:
        if line.startswith('R'):
            l, r = line[1:].split('|'); res.append(([int(t) for t in l.split()], [int(t) for t in r.split()]))
        elif line.startswith('E'): tot = [int(t) for t in line.split()[1:]]
    return res, tot

def is_pim(Z, pick):
    bs = [z[1] for z in pick]; cs = [z[2] for z in pick]
    if len(set(bs)) < len(bs) or len(set(cs)) < len(cs): return False
    sb, sc, sp = set(bs), set(cs), set(pick)
    return not any(z not in sp and z[1] in sb and z[2] in sc for z in Z)

def vectors(d, nc, bv, rows):
    """b-vectors as d-bit masks, c-vectors as d-bit masks (bit l of c_u = bit u of row l of C)"""
    cv = [sum(((rows[l] >> u) & 1) << l for l in range(d)) for u in range(nc)]
    return bv, cv

def check_rank1(d, Z, bv, cv, st):
    G = [[z for z in Z if z[0] == p] for p in range(d)]
    idx = []
    for p in range(d):
        M = [[sum((bv[b] >> i & 1) * (cv[c] >> j & 1) for (_, b, c) in G[p]) % 2 for j in range(d)] for i in range(d)]
        assert all(M[i][j] == 0 for i in range(d) for j in range(d) if i != j)
        dg = [i for i in range(d) if M[i][i]]; assert len(dg) == 1; idx.append(dg[0])
    assert len(set(idx)) == d
    nonvan = {z: bv[z[1]] != 0 and cv[z[2]] != 0 for z in Z}
    tys = []
    for p in range(d):
        e = 1 << idx[p]; t = []
        if all(bv[b] in (0, e) for (_, b, c) in G[p]): t.append('b')
        if all(cv[c] in (0, e) for (_, b, c) in G[p]): t.append('c')
        if not t: st['no_type'] += 1; return
        tys.append(t)
    choices_all = [pk for pk in itertools.product(*G)]
    for ty in itertools.product(*tys):
        st['type_assignments'] += 1
        if len(set(ty)) == 2: st['mixed'] += 1
        def bad(x):
            if not nonvan[x]: return False
            f = 1 if ty[x[0]] == 'c' else 2; other = 'b' if ty[x[0]] == 'c' else 'c'
            return any(y != x and y[f] == x[f] and nonvan[y] and ty[y[0]] == other for y in Z)
        nbad = 0
        for p in range(d):
            bd = [x for x in G[p] if bad(x)]; nbad += len(bd)
            if len(bd) > 1: st['two_bad'] += 1
            for x in bd:
                mate = [y for y in G[p] if y != x][0]
                if not nonvan[mate]: st['bad_mate_vanishing'] += 1
        st['bad_cells'] += nbad
        if nbad: st['assignments_with_bad'] += 1
        found = 0
        for pk in choices_all:
            if not all(nonvan[x] and not bad(x) for x in pk): continue
            if len(set(x[1] for x in pk)) < d or len(set(x[2] for x in pk)) < d: continue
            found += 1; st['choices'] += 1
            if not is_pim(Z, pk): st['choice_not_pim'] += 1
        if not found: st['no_choice'] += 1
        if len(set(ty)) == 1:                       # R157 form
            f = 1 if ty[0] == 'c' else 2; found = 0; st['uniform'] += 1
            for pk in choices_all:
                if not all(nonvan[x] for x in pk): continue
                if len(set(x[f] for x in pk)) < d: continue
                found += 1; st['r157_choices'] += 1
                if not is_pim(Z, pk): st['r157_choice_not_pim'] += 1
            if not found: st['r157_no_choice'] += 1

KEYS = ['supports', 'supports_full', 'supports_with_rank1', 'supports_full_no_pim', 'full', 'rank1', 'no_type', 'type_assignments', 'mixed', 'uniform',
        'bad_cells', 'assignments_with_bad', 'two_bad', 'bad_mate_vanishing', 'choices', 'choice_not_pim', 'no_choice',
        'r157_choices', 'r157_choice_not_pim', 'r157_no_choice']

def sweep(d, nbmax, orbit=None):
    ms = matchings(d); reps = orbit_reps(d, ms)
    print('d = %d: %d partial matchings, %d b-orbits' % (d, len(ms), len(reps)), flush=True)
    tot = dict.fromkeys(KEYS, 0)
    for o, mb in enumerate(reps):
        if orbit is not None and o != orbit: continue
        st = dict.fromkeys(KEYS, 0)
        for mc in ms:
            s = support(d, mb, mc)
            if s is None: continue
            Z, nb, nc = s
            if nb > nbmax: continue
            st['supports'] += 1
            res, cnt = run(2, d, Z, nb, nc)
            st['full'] += cnt[0]; st['rank1'] += cnt[1]
            if cnt[0]:
                st['supports_full'] += 1
                if not any(is_pim(Z, pk) for pk in itertools.product(*[[z for z in Z if z[0] == p] for p in range(d)])):
                    st['supports_full_no_pim'] += 1
            if cnt[1]: st['supports_with_rank1'] += 1
            for bv, rows in res:
                bv, cv = vectors(d, nc, bv, rows); check_rank1(d, Z, bv, cv, st)
        print('orbit %d (nb = %d): %s' % (o, 2 * d - len(mb), ' '.join('%s=%d' % (k, st[k]) for k in KEYS if st[k])), flush=True)
        for k in KEYS: tot[k] += st[k]
    print('TOTAL d = %d: %s' % (d, ' '.join('%s=%d' % (k, tot[k]) for k in KEYS)), flush=True)

def t159():
    d = 3; ms = matchings(d); reps = orbit_reps(d, ms)
    st = dict.fromkeys(['supports', 'full', 'index_checks', 'no_q', 'q_with_D_nonzero', 'q_minor_ok', 'q_ok_but_not_full', 'q_claimed_fail',
                        'valid_pairs', 'pairs_with_nonextending_pim'], 0)
    for mb in reps:
        for mc in ms:
            s = support(d, mb, mc)
            if s is None: continue
            Z, nb, nc = s; st['supports'] += 1
            res, cnt = run(1, d, Z, nb, nc)
            G = [[z for z in Z if z[0] == p] for p in range(d)]
            pairs_seen = set()
            for bv, rows in res:
                st['full'] += 1; bv, cv = vectors(d, nc, bv, rows)
                D = [[sum((bv[b] >> i & 1) * (cv[c] >> i & 1) for (_, b, c) in G[p]) % 2 for i in range(d)] for p in range(d)]
                for i in range(d):
                    st['index_checks'] += 1; good = False
                    for q in range(d):
                        if not D[q][i]: continue
                        st['q_with_D_nonzero'] += 1
                        rws = [p for p in range(d) if p != q]; cls = [j for j in range(d) if j != i]
                        det = (D[rws[0]][cls[0]] * D[rws[1]][cls[1]] + D[rws[0]][cls[1]] * D[rws[1]][cls[0]]) % 2
                        if not det: continue
                        st['q_minor_ok'] += 1; good = True; pairs_seen.add((i, q))
                        # direct verification that (B, C) without row i is a full restriction of Z - G_q
                        ok = True; Dm = []
                        for p in rws:
                            M = [[sum((bv[b] >> a & 1) * (cv[c] >> e & 1) for (_, b, c) in G[p]) % 2 for e in cls] for a in cls]
                            if M[0][1] or M[1][0]: ok = False
                            Dm.append([M[0][0], M[1][1]])
                        if (Dm[0][0] * Dm[1][1] + Dm[0][1] * Dm[1][0]) % 2 == 0: ok = False
                        if not ok: st['q_ok_but_not_full'] += 1
                    if not good: st['no_q'] += 1
            for (i, q) in pairs_seen:               # F072: a PIM of Z - G_q that does not extend to a PIM of Z
                st['valid_pairs'] += 1
                Zr = [z for z in Z if z[0] != q]; ext_fail = False
                for pk in itertools.product(*[G[p] for p in range(d) if p != q]):
                    if is_pim(Zr, pk) and not any(is_pim(Z, pk + (x,)) for x in G[q]): ext_fail = True
                if ext_fail: st['pairs_with_nonextending_pim'] += 1
    print('t159 d = 3:', ' '.join('%s=%d' % kv for kv in st.items()))

def tbasis():
    for r in (2, 3):
        mats = []
        for rows in itertools.product(range(1, 1 << r), repeat=r):
            bas = set([0]); ok = True
            for x in rows:
                if x in bas: ok = False; break
                bas |= {x ^ y for y in bas}
            if ok: mats.append(rows)
        def col(Gm, i): return sum(((Gm[a] >> i) & 1) << a for a in range(r))
        perm = lambda Gm: all(bin(x).count('1') == 1 for x in Gm)
        yes = bad = 0
        for Gm in mats:
            for Hm in mats:
                diag = True
                for i in range(r):
                    g, h = col(Gm, i), col(Hm, i)        # G E_ii H^T = (G e_i)(H e_i)^T
                    if not (g == h and bin(g).count('1') == 1): diag = False; break
                if diag:
                    yes += 1
                    if not (perm(Gm) and Gm == Hm): bad += 1
        print('tbasis r = %d: |GL_r| = %d, pairs with G E_ii H^T diagonal for all i: %d (expected r! = %d), not monomial: %d'
              % (r, len(mats), yes, [0, 1, 2, 6][r], bad))

if __name__ == '__main__':
    t = sys.argv[1]
    if t == 't3': sweep(3, 6)
    elif t == 't4': sweep(4, int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else None)
    elif t == 't4s':                                 # sample with nb = 6 and nc >= 6 (not reached by t4 5 and the b/c swap)
        import random
        rng = random.Random(int(sys.argv[3])); d = 4; ms = matchings(d); reps = [m for m in orbit_reps(d, ms) if len(m) == 2]
        st = dict.fromkeys(KEYS, 0); n = 0
        while n < int(sys.argv[2]):
            mb = rng.choice(reps); mc = rng.choice([m for m in ms if len(m) == 2])
            s = support(d, mb, mc)
            if s is None: continue
            Z, nb, nc = s; n += 1; st['supports'] += 1
            res, cnt = run(2, d, Z, nb, nc); st['full'] += cnt[0]; st['rank1'] += cnt[1]
            if cnt[0]: st['supports_full'] += 1
            if cnt[1]: st['supports_with_rank1'] += 1
            for bv, rows in res:
                bv, cv = vectors(d, nc, bv, rows); check_rank1(d, Z, bv, cv, st)
        print('t4s (d = 4, nb = nc = 6, %d random supports): %s' % (n, ' '.join('%s=%d' % (k, st[k]) for k in KEYS)), flush=True)
    elif t == 't159': t159()
    elif t == 'tbasis': tbasis()
