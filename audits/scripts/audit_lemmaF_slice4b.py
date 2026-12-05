#!/usr/bin/env python3
"""Audit run 44: Appendix B of papers/subrank_complexity.tex, slice 4b (item 30d-2): Lemma B-many(b0), (b1), (b2) and
the final verification.  Imports the enumerator of audit_lemmaF_slice1.py (same directory).  Own tests().
Usage: python3 audit_lemmaF_slice4b.py D nsupports [patterns_per_support [rk2|mixNN]]     (as audit_lemmaF_slice3.py)
       python3 audit_lemmaF_slice4b.py w2 nsupports patterns_per_support                    (family of audit_lemmaF_w2_target.py)
Assertions, on every pattern, every SDR and every type choice, for p of rank 2 OFF the owner cycles with TYPED owner o,
every cell u of p and both coordinates f (the part L beside p's edge starting at the value a of u in coordinate f):
  b0      : a shared with a rank-2 cell u'' of p'': u'' is not a pick of the rule, or p'' is a sibling with a killer,
            u'' its picked j-cell, u the j-cell of p, p has no killer, and f is the coordinate of the graph of o's type.
  b1      : L nonempty, all groups free, ending at a rank-2 cell u'' of p'' != p: u'' is not a pick of the rule; and in
            the shapes (W1), (W2) (u'' not the j-cell of a child of p) u is not a pick either.
  b2_first: the first forced group of L, if its admissible cell is on the side of p, is o.
  b2_pair : no two consecutive forced groups of L point at each other.
  b2_last : L ends at a rank-2 cell u'' of p'' != p and the last forced group points toward it: that group is o_p'',
            u'' is the j-cell of p'', p'' is off the cycles and has no killer (so u'' is not a pick).
  forced1 : a forced typed group has exactly one admissible cell.
  typed_safe (final verification): an inadmissible or admissible typed cell x of type t: if its own-type value is shared with
            a rank-2 cell z and x is non-vanishing, then z is the j-cell of its group, x's group is the owner, and z is not
            a pick of the rule (B-cross + B-cons(b)).
  rule_ex_all (final verification, tight supports): for EVERY combination of rank-2 picks allowed by the rule ((R1) with
            the killer exception; non-i-cells on cycles of length >= 3; admissible choices on 2-cycles; either cell
            where the rule says either) there are admissible typed cells completing it to a perfect induced matching.
            (audit_lemmaF_slice3.py asserted this for SOME combination only.)"""
import sys, itertools, random
sys.dont_write_bytecode = True
import audit_lemmaF_slice1 as s1

stats = {}
def bump(k, n=1): stats[k] = stats.get(k, 0) + n
def fail(msg, *a):
    print("FAIL", msg, *a); sys.exit(1)

def tests(cells, d, bval, cval, S, is_tight):
    n = len(cells)
    by = [[x for x in range(n) if cells[x][0] == g] for g in range(d)]
    bv = [bval[c[1]] for c in cells]; cv = [cval[c[2]] for c in cells]
    mate = {}
    for g in range(d): mate[by[g][0]] = by[g][1]; mate[by[g][1]] = by[g][0]
    part = {}
    for x in range(n):
        for f in (1, 2):
            part[x, f] = next((y for y in range(n) if y != x and cells[y][f] == cells[x][f]), None)
    grp = [c[0] for c in cells]
    rk2 = [g for g in range(d) if bin(S[g]).count('1') == 2]
    typed = [g for g in range(d) if g not in rk2]
    opts = []
    for g in typed:
        x, y = by[g]; o = []
        if not ((bv[x] | bv[y]) & ~S[g]): o.append('b')
        if not ((cv[x] | cv[y]) & ~S[g]): o.append('c')
        opts.append(o)
    van = [bv[x] == 0 or cv[x] == 0 for x in range(n)]
    fc = {'c': 1, 'b': 2}          # graph coordinate of a type: H_c lives on b-values (coordinate 1)
    vecf = {1: bv, 2: cv}
    for perm in s1.sdrs(S, d):
        ig = list(perm); owner_of_index = {ig[g]: g for g in range(d)}
        jg = {g: s1.bits(S[g] & ~(1 << ig[g]), d)[0] for g in rk2}
        own = {g: owner_of_index[jg[g]] for g in rk2}
        ctx0 = (cells, bval, cval, perm)
        def cyclen(g):
            h = g
            for k in range(1, d + 1):
                h = own.get(h)
                if h is None or h not in rk2: return 0
                if h == g: return k
            return 0
        cl = {g: cyclen(g) for g in rk2}
        ic = {}; jc = {}
        for g in rk2:
            I, J = 1 << ig[g], 1 << jg[g]
            a = [x for x in by[g] if I in (bv[x], cv[x])]; b = [x for x in by[g] if J in (bv[x], cv[x])]
            ic[g] = a[0] if a else None; jc[g] = b[0] if b else None
        def base_picks(g):
            if cl[g] >= 3: return [mate[ic[g]]] if ic[g] is not None else list(by[g])
            if cl[g] == 2: return list(by[g])
            return [mate[jc[g]]] if jc[g] is not None else list(by[g])
        two = sorted({tuple(sorted((g, own[g]))) for g in rk2 if cl[g] == 2})
        def admissible(ch):
            for p, p2 in two:
                a, b = ch[p], ch[p2]
                if cells[a][1] == cells[b][1] or cells[a][2] == cells[b][2]: return False
                for q in rk2:
                    if own[q] in (p, p2) and q not in (p, p2) and jc[q] is not None:
                        x = jc[q]
                        if all(part[x, f] in (a, b) for f in (1, 2)): return False
            return True
        def is_pim(ch):
            Bs = {cells[a][1] for a in ch}; Cs = {cells[a][2] for a in ch}
            if len(Bs) < d or len(Cs) < d: return False
            return not any(a not in ch and cells[a][1] in Bs and cells[a][2] in Cs for a in range(n))
        for tys in itertools.product(*opts):
            ty = {g: t for g, t in zip(typed, tys)}
            ctx = ctx0 + (ty,)
            def bad(x):
                g = grp[x]
                if g not in ty or van[x]: return False
                y = part[x, fc[ty[g]]]
                if y is None: return False
                h = grp[y]
                return h in ty and ty[h] != ty[g] and not van[y]
            badl = [bad(x) for x in range(n)]
            adm = {g: [x for x in by[g] if not van[x] and not badl[x]] for g in typed}
            free = {g: len(adm[g]) == 2 for g in typed}
            for g in typed:
                if len(adm[g]) == 0: fail("forced1: a typed group without admissible cell", *ctx)
                if len(adm[g]) == 1: bump("forced1")
            kp = {}
            for p in rk2:
                o = own[p]
                if o not in ty or cl[p]: continue
                f = fc[ty[o]]; g_ = 3 - f; ends = {cells[c][f] for c in by[o]}
                for r in rk2:
                    if own[r] != p or jc[r] is None: continue
                    xr = jc[r]
                    for wc in by[p]:
                        if cells[wc][g_] == cells[xr][g_] and ends == {cells[wc][f], cells[xr][f]} and free[o]:
                            kp[p] = mate[wc]
            def picks(g):
                return [kp[g]] if g in kp else base_picks(g)
            # ---------------- B-many (b0), (b1), (b2)
            for p in rk2:
                o = own[p]
                if cl[p] or o not in ty: continue
                fo = fc[ty[o]]
                for u in by[p]:
                    for f in (1, 2):
                        z = part[u, f]
                        if z is None: continue
                        if grp[z] in rk2:                                   # (b0)
                            p2 = grp[z]
                            if z not in picks(p2): bump("b0_unpicked")
                            else:
                                ok = (own[p2] == o and p2 in kp and z == jc[p2] and u == jc[p] and p not in kp and f == fo
                                      and u not in picks(p))
                                if not ok: fail("b0: picked rank-2 cell at a value of p outside the killer-sibling case", *ctx)
                                bump("b0_killer_sibling")
                            continue
                        if fc[ty[grp[z]]] != f: continue                    # cell of the other type: L empty
                        seq = []; cur = z; end = None                       # seq: (group, entry cell)
                        while True:
                            h = grp[cur]
                            if h in [s[0] for s in seq]: end = 'loop'; break
                            seq.append((h, cur))
                            nx = part[mate[cur], f]
                            if nx is None: break
                            if grp[nx] in rk2: end = nx; break
                            if fc[ty[grp[nx]]] != f: break
                            cur = nx
                        forced = [(h, c) for h, c in seq if not free[h]]
                        toward = [adm[h] == [c] for h, c in forced]        # admissible cell on the side of p
                        if forced:
                            if toward[0]:
                                if forced[0][0] != o: fail("b2: first forced group points toward p and is not o", *ctx)
                                bump("b2_first_is_o")
                            else: bump("b2_first_away")
                            for s in range(len(forced) - 1):
                                if not toward[s] and toward[s + 1]: fail("b2: two forced groups point at each other", *ctx)
                                bump("b2_pair")
                        if isinstance(end, int) and grp[end] != p:
                            p2 = grp[end]
                            if not forced:                                  # (b1)
                                if end in picks(p2): fail("b1: free part ends at a picked rank-2 cell", *ctx)
                                if not (own[p2] == p and end == jc[p2]):   # (W1), (W2)
                                    if u in picks(p): fail("b1: (W1)/(W2) with u picked", *ctx)
                                    bump("b1_W12")
                                else: bump("b1_W3")
                            elif not toward[-1]:                            # last forced group points toward a''
                                ok = (forced[-1][0] == own[p2] and end == jc[p2] and cl[p2] == 0 and p2 not in kp
                                      and end not in picks(p2))
                                if not ok: fail("b2: last forced group points toward a'' but not as stated", *ctx)
                                bump("b2_last_toward")
                            else: bump("b2_last_away")
            # ---------------- final verification: unpicked typed cells
            for g in typed:
                f = 3 - fc[ty[g]]                                           # own-type coordinate (b-value for type b)
                for x in by[g]:
                    z = part[x, f]
                    if z is None or van[x] or grp[z] not in rk2: continue
                    q = grp[z]
                    if not (own[q] == g and z == jc[q]): fail("typed_safe: cross contact not with the j-cell of a child", *ctx)
                    if cl[q] == 0 and z in picks(q): fail("typed_safe: cross-contact cell of the rank-2 group is a pick", *ctx)
                    bump("typed_safe")
            # ---------------- final verification: every allowed combination of rank-2 picks extends
            if is_tight and typed and rk2:
                for rch in itertools.product(*[picks(g) for g in rk2]):
                    full = [None] * d
                    for g, c in zip(rk2, rch): full[g] = c
                    if two and not admissible(full): continue
                    found = False
                    for tch in itertools.product(*[adm[g] for g in typed]):
                        for g, c in zip(typed, tch): full[g] = c
                        if is_pim(tuple(full)): found = True; break
                    if not found: fail("rule_ex_all: an allowed combination of rank-2 picks does not extend", rch, *ctx)
                    bump("rule_ex_all")

def main():
    rnd = random.Random(17)
    if sys.argv[1] == 'w2':
        d = 4
        bs = [1, 4, 3, 5, 2, 3, 1, 2]
        ms = s1.matchings(8, {(2 * g, 2 * g + 1) for g in range(d)})
        bpairs = {(0, 6), (2, 5), (4, 7)}
        sup = []
        for mc in ms:
            if set(mc) & bpairs: continue
            c = list(range(8))
            for i, j in mc: c[j] = i
            cells = [(x // 2, bs[x], c[x]) for x in range(8)]
            if s1.connected(cells): sup.append(cells)
        rnd.shuffle(sup); sup = sup[:int(sys.argv[2])]; pcap = int(sys.argv[3])
        V = s1.pair_tuples(d, False)
        V2 = [t for t in V if bin(t[4]).count('1') == 2]
        V1 = [t for t in V if bin(t[4]).count('1') == 1 and t[0] and t[1] and t[2] and t[3] and not ((t[2] | t[3]) & ~t[4])]   # free-looking type c, as in audit_lemmaF_w2_target.py (the unrestricted list does not finish)
        npat = 0
        for cells in sup:
            tg = s1.tight(cells); k = 0
            rnd.shuffle(V2); rnd.shuffle(V1)
            for bval, cval, S in s1.solutions(cells, d, V2 + V1, False):
                if next(s1.sdrs(S, d), None) is None: continue
                if bin(S[0]).count('1') != 2 or bin(S[1]).count('1') != 2 or bin(S[2]).count('1') != 1 or bin(S[3]).count('1') != 1: continue
                npat += 1; k += 1; tests(cells, d, bval, cval, S, tg)
                if k >= pcap: break
        print("w2 family: supports", len(sup), "patterns", npat)
        print("checks", sorted(stats.items())); print("SLICE4B OK"); return
    d = int(sys.argv[1]); cap = int(sys.argv[2]); pcap = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    mode = sys.argv[4] if len(sys.argv) > 4 else ''
    V2 = s1.pair_tuples(d, False)
    if mode == 'rk2': V2 = [t for t in V2 if bin(t[4]).count('1') == 2]
    elif mode.startswith('mix'):
        frac = int(mode[3:]) / 1000.0
        V2 = [t for t in V2 if bin(t[4]).count('1') == 2 or rnd.random() < frac]
    if d <= 3:
        sup = [c for c in s1.supports([2] * d) if s1.connected(c)]; rnd.shuffle(sup); sup = sup[:cap]
    else:
        sup = []; ms = s1.matchings(2 * d, {(2 * g, 2 * g + 1) for g in range(d)})
        while len(sup) < cap:
            mb, mc = rnd.choice(ms), rnd.choice(ms)
            if set(mb) & set(mc): continue
            b = list(range(2 * d)); c = list(range(2 * d))
            for i, j in mb: b[j] = i
            for i, j in mc: c[j] = i
            cells = [(x // 2, b[x], c[x]) for x in range(2 * d)]
            if s1.connected(cells): sup.append(cells)
    npat = 0; nt = 0
    for cells in sup:
        tg = s1.tight(cells); nt += tg
        if pcap: rnd.shuffle(V2)
        k = 0
        for bval, cval, S in s1.solutions(cells, d, V2, False):
            if next(s1.sdrs(S, d), None) is None: continue
            npat += 1; k += 1; tests(cells, d, bval, cval, S, tg)
            if pcap and k >= pcap: break
    print("d", d, "supports", len(sup), "tight", nt, "patterns", npat, "mode", mode)
    print("checks", sorted(stats.items()))
    print("SLICE4B OK")

if __name__ == "__main__":
    main()
