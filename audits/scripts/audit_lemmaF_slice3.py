#!/usr/bin/env python3
"""Audit run 43: Appendix B of papers/subrank_complexity.tex, slice 3 (Section B.5, lines 377-397 at blob ed6c55d):
B-jcell (j-cell protection), B-cycles (owner cycles), B-G1 (2-cycles with children).
Imports the enumerator of audit_lemmaF_slice1.py (same directory).
Usage: python3 audit_lemmaF_slice3.py D nsupports [patterns_per_support [rk2]]
  D <= 3: the first nsupports of the shuffled list of all connected linear supports with two cells per group;
  D >= 4: nsupports random connected supports (arbitrary partial matchings), at most patterns_per_support patterns
  each (0 = all).  'rk2': only patterns in which EVERY group has rank 2 (then every component of the owner graph
  contains an owner cycle; this is what reaches 2-cycles with children and 3-cycles with a child at D = 4).
  'mixNN' instead of 'rk2': all rank-2 group patterns plus a random NN per mille of the rank-1 ones (a biased sample that
  reaches killers and walks (W2) at D = 4).
Added for pass 4a (slice 30d-1): many_a (every free typed walk between values of two rank-2 groups is (W1), (W2), (W3) or
  (W3') with the stated supports, p'' off the cycles), killer_group (the killer pick is the j-cell; no sibling has a killer;
  no cross contact of o with a killer group; the killer pick shares no value with a possibly picked rank-2 cell, is not on
  the edge of o, has no typed cell forced toward it and no cross contact).
Assertions on every pattern and every SDR (tight or not, unless said otherwise):
  s13     : (S3); AUDITOR REMARK: a rank-2 group has an i-cell iff it has a j-cell (by (S1)).
  jpart   : p off the cycles with rank-2 owner r, x its j-cell: rank-2 partners of x are the i-cell of r or j-cells of
            siblings; if p has no j-cell it has no rank-2 partner at all.
  cyc_a   : cycle groups: rank-2 partners on a cycle are on the same cycle; (per type choice) no cross contact, no
            typed group forced toward a cycle value, no free typed group joining a cycle value to a rank-2 value.
  cyc_b   : cycle of length >= 3: a value shared with the owner joins the j-cell to the owner's i-cell; with a child
            or predecessor: the i-cell to that group's j-cell; with a sibling: two j-cells; nothing else.
  g1      : 2-cycle {p, p'}: a child's j-cell meets the pair only in the i-cell of its owner and the j-cell of the
            other group; a 2-cycle without admissible choice (picks share no value, no child's j-cell loses both
            values to the picks) occurs only on NON-tight supports.
  jsafe   : (per type choice) B-jcell: with the picks of the rule, the j-cell x of p (r not on a 2-cycle) does not have
            both values covered, where a value is covered by a possibly picked rank-2 cell or through an exceptional walk
            (one free group, which must be o_r, vector exactly e_{i_r}, landing on a possibly picked cell of r).
  rule_all: patterns without typed groups: EVERY choice allowed by (R1), B-cycles(b) and the admissible choices of
            2-cycles is a perfect induced matching.
  rule_ex : patterns with typed groups, tight supports: SOME such choice with admissible typed cells is one."""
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
    fc = {'c': 1, 'b': 2}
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
            if len(a) > 1 or len(b) > 1 or (a and a == b): fail("S3", *ctx0)
            if bool(a) != bool(b): fail("i-cell without j-cell", *ctx0)
            ic[g] = a[0] if a else None; jc[g] = b[0] if b else None
            if a and mate[a[0]] != b[0]: fail("i-cell and j-cell are not mates", *ctx0)
            bump("s13")
        # ---- partner structure
        for p in rk2:
            r = own[p]
            if cl[p] == 0 and r in rk2:
                for a in by[p]:
                    for f in (1, 2):
                        z = part[a, f]
                        if z is None or grp[z] not in rk2: continue
                        q = grp[z]
                        if jc[p] is None: fail("jpart: no j-cell but a rank-2 partner", *ctx0)
                        if a == jc[p]:
                            if not ((q == r and z == ic[r]) or (own[q] == r and z == jc[q])): fail("jpart: partner of x", *ctx0)
                            bump("jpart")
            if cl[p] >= 1:
                for a in by[p]:
                    for f in (1, 2):
                        z = part[a, f]
                        if z is None or grp[z] not in rk2: continue
                        q = grp[z]
                        if cl[q] and not any(h == q for h in chain(own, p, d)): fail("cyc_a: two cycles share a value", *ctx0)
                        if cl[p] >= 3:
                            if q == r: ok = a == jc[p] and z == ic[q]
                            elif own[q] == p: ok = a == ic[p] and z == jc[q]
                            elif own[q] == r: ok = a == jc[p] and z == jc[q] and cl[q] == 0
                            else: ok = False
                            if not ok: fail("cyc_b: partner structure", *ctx0)
                            bump("cyc_b")
            if cl[p] == 2:
                p2 = r
                for q in rk2:
                    if own[q] != p or q == p2 or jc[q] is None: continue
                    for f in (1, 2):
                        z = part[jc[q], f]
                        if z is not None and grp[z] in (p, p2) and z not in (ic[p], jc[p2]): fail("g1: child meets another cell", *ctx0)
                    bump("g1_child")
        # ---- picks of the rule for rank-2 groups (type independent part; killers are added per type choice)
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
        if two:
            for p, p2 in two:
                good = False
                for a in by[p]:
                    for b in by[p2]:
                        if cells[a][1] == cells[b][1] or cells[a][2] == cells[b][2]: continue
                        if any(own[q] in (p, p2) and q not in (p, p2) and jc[q] is not None and
                               all(part[jc[q], f] in (a, b) for f in (1, 2)) for q in rk2): continue
                        good = True
                if not good:
                    if is_tight: fail("g1: 2-cycle without admissible choice on a TIGHT support", *ctx0)
                    bump("g1_no_admissible_nontight")
                else: bump("g1_admissible")
        if not typed:
            for ch in itertools.product(*[base_picks(g) for g in range(d)]):
                if not admissible(ch): continue
                if not is_pim(ch): fail("rule_all: an allowed choice is not a perfect induced matching", ch, is_tight, *ctx0)
                bump("rule_all")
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
            # killers (definition of B.0)
            kp = {}
            for p in rk2:
                o = own[p]
                if o not in ty: continue
                f = fc[ty[o]]; g_ = 3 - f; ends = {cells[c][f] for c in by[o]}
                for r in rk2:
                    if own[r] != p or jc[r] is None: continue
                    xr = jc[r]
                    for wc in by[p]:
                        if cells[wc][g_] == cells[xr][g_] and ends == {cells[wc][f], cells[xr][f]} and free[o]:
                            if wc != ic[p]: fail("killer is not the i-cell", *ctx)
                            kp[p] = mate[wc]
            def picks(g):
                return [kp[g]] if g in kp else base_picks(g)
            # ---- (added for pass 4a) B-many(a): classification of free typed walks between rank-2 values;
            #      B-killsib(a),(d) and the exclusions of B-cons(b) for killers
            for p in rk2:
                I, J = 1 << ig[p], 1 << jg[p]; o = own[p]
                for u in by[p]:
                    for f in (1, 2):
                        w = vecf[f]; groups = []; cur = u; mids = []
                        while True:
                            z = part[cur, f]
                            if z is None: end = None; break
                            h = grp[z]
                            if h in ty and fc[ty[h]] == f and free[h] and h not in groups:
                                groups.append(h); cur = mate[z]; mids.append(w[cur]); continue
                            end = z; break
                        if end is None or not groups or grp[end] not in rk2 or grp[end] == p: continue
                        p2 = grp[end]; I2, J2 = 1 << ig[p2], 1 << jg[p2]; o2 = own[p2]
                        if cl[p2]: fail("many(a): p'' on an owner cycle", *ctx)
                        if groups == [o] and o2 == o and w[u] == J and w[end] == J: kind = "W1"
                        elif groups == [o2, o] and o != o2 and w[u] == J and mids[0] == (J | J2) and w[end] == J2: kind = "W2"
                        elif groups == [o] and o2 == p and w[u] == (I | J) and w[end] == I and end == jc[p2]: kind = "W3"
                        elif groups == [o2] and o == p2 and w[u] == I2 and u == jc[p] and w[end] == (I2 | J2): kind = "W3p"
                        else: fail("many(a): walk of no type W1, W2, W3, W3'", *ctx)
                        bump("many_a_" + kind)
                if p in kp:
                    if kp[p] != jc[p]: fail("cons(b): killer pick is not the j-cell", *ctx)
                    if any(q != p and own[q] == o for q in kp): fail("killsib(a): two siblings with killers", *ctx)
                    fo = fc[ty[o]]; g_ = 3 - fo
                    for a in by[p]:
                        z = part[a, g_]
                        if z is not None and grp[z] == o and not van[z]: fail("cons(b): killer together with cross contact", *ctx)
                    for f in (1, 2):
                        z = part[kp[p], f]
                        if z is None: continue
                        q = grp[z]
                        if q in rk2 and z in picks(q): fail("killsib(d): killer pick shares a value with a picked rank-2 cell", *ctx)
                        if q in ty and fc[ty[q]] == f:
                            if q == o: fail("killsib(d): the j-cell of the killer group is on the edge of o", *ctx)
                            if not free[q] and adm[q] == [z]: fail("killer(c): forced toward the killer pick", *ctx)
                        if q in ty and fc[ty[q]] != f and not van[z]: fail("killer(c): cross contact at the killer pick", *ctx)
                    bump("killer_group")
            # ---- cyc_a (typed part) and jsafe
            for p in rk2:
                r = own[p]
                for a in by[p]:
                    for f in (1, 2):
                        z = part[a, f]
                        if z is None or grp[z] not in ty: continue
                        g = grp[z]; same = fc[ty[g]] == f
                        if cl[p] >= 1:
                            if not same: fail("cyc_a: cross contact with a cycle value", *ctx)
                            # walk through free groups
                            cur = z
                            while True:
                                h = grp[cur]
                                if not free[h]:
                                    if adm[h] == [cur]: fail("cyc_a: forced toward a cycle value", *ctx)
                                    break
                                nx = part[mate[cur], f]
                                if nx is None: break
                                if grp[nx] in rk2: fail("cyc_a: free walk from a cycle value to a rank-2 value", *ctx)
                                if ty[grp[nx]] != ty[h]: break
                                cur = nx
                            bump("cyc_a_typed")
                if cl[p] == 0 and r in rk2 and jc[p] is not None and cl[r] != 2:
                    x = jc[p]; cov = 0; nexc = 0
                    for f in (1, 2):
                        z = part[x, f]
                        if z is None: continue
                        q = grp[z]
                        if q in rk2:
                            if z in picks(q): cov += 1
                            continue
                        if fc[ty[q]] != f: fail("jsafe: cross contact although the owner has rank 2", *ctx)
                        if not free[q]:
                            if adm[q] == [z]: fail("jsafe: forced toward a value of x", *ctx)
                            continue
                        z2 = part[mate[z], f]
                        if z2 is not None and grp[z2] in rk2:
                            nexc += 1
                            if not (q == own[r] and grp[z2] == r and vecf[f][x] == 1 << ig[r]): fail("jsafe: exceptional walk of the wrong shape", *ctx)
                            if z2 in picks(r): cov += 1
                            other = part[x, 3 - f]
                            if z2 == jc[r] and other is not None and other == ic[r]: fail("jsafe: walk lands on w-bar while alpha is shared with w", *ctx)
                            bump("jsafe_exceptional")
                    if nexc == 2: fail("jsafe: two exceptional values", *ctx)
                    if cov == 2: fail("jsafe: both values of the j-cell covered", *ctx)
                    bump("jsafe")
            if typed:
                found = False
                for ch in itertools.product(*[adm[g] if g in ty else picks(g) for g in range(d)]):
                    if admissible(ch) and is_pim(ch): found = True; break
                if is_tight:
                    if not found: fail("rule_ex: no allowed choice is a perfect induced matching on a TIGHT support", *ctx)
                    bump("rule_ex_tight")
                else: bump("rule_ex_nontight_ok" if found else "rule_ex_nontight_fail")

def chain(own, p, d):
    h = p
    for _ in range(d + 1):
        h = own.get(h)
        if h is None: return
        yield h

def main():
    d = int(sys.argv[1]); cap = int(sys.argv[2]); pcap = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rk2only = len(sys.argv) > 4
    V2 = s1.pair_tuples(d, False)
    rnd = random.Random(13)
    if rk2only and sys.argv[4] == 'rk2': V2 = [t for t in V2 if bin(t[4]).count('1') == 2]
    elif rk2only:      # 'mixNN': all rank-2 group patterns plus a random NN per mille of the rank-1 ones (biased SAMPLE)
        frac = int(sys.argv[4][3:]) / 1000.0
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
    print("d", d, "supports", len(sup), "tight", nt, "patterns", npat, "rk2only", rk2only)
    print("checks", sorted(stats.items()))
    print("SLICE3 OK")

if __name__ == "__main__":
    main()
