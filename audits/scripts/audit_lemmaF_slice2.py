#!/usr/bin/env python3
"""Audit run 42: Appendix B of papers/subrank_complexity.tex, slice 2 (Section B.4, lines 288-374 at commit b844278):
B-toggle (free cycles), structural part of B-onepath, algebraic part of B-cross, B-killer (a)(b)(c) algebra, B-G4
(shape of the walk), plus an end-to-end test of the rule (R1) on tight supports.
Imports the enumerator of audit_lemmaF_slice1.py (same directory).
Usage: python3 audit_lemmaF_slice2.py D nsupports [patterns_per_support [any]]   (any: D >= 4 supports from arbitrary partial matchings instead of near-perfect ones)
  D = 3: the first nsupports of the shuffled list of all connected linear supports with two cells per group;
  D >= 4: nsupports random connected supports; at most patterns_per_support patterns each (random order of the
  group patterns), so D >= 4 is a SAMPLE, not an enumeration.
Tests on every pattern, every SDR, every type choice (tight or not, except R1 which is asserted on tight supports):
  toggle : cycle of H_t' through p's edge with typed edges: o typed of that type and on C; free => C = {p, o};
           forced groups all point the same way, the last one toward p is o, adjacent to p, shared value exactly e_j.
  onepath: path case, parts = maximal typed paths beside p's values: not both parts contain a group forced toward p;
           the nearest such group is o; AUDITOR ADDITION: it is adjacent to p, its other cell is vanishing and the
           value of p there is exactly on e_j (so one-sidedness forces the non-j-cell, in agreement with (R1)).
  cross  : non-vanishing cross contact at x: vector on e_j, other vector of y on e_i, c_x[j] != 0, b_y[i] != 0.
  killer : the configuration 'edge of o joins a value of w-bar to a value of x_r while w shares the other' occurs
           only with the cell of o at the value of x_r vanishing or bad (never picked); in the killer configuration o is free, w is the i-cell, w-bar has own-coordinate vector exactly e_j
           and the other vector with support {i, j}.
  g4     : free typed walk between values of p != p'' with typed owners: one group o = o'' with both vectors exactly
           e_j, or two groups in the crossed order with middle support {j_p, j_p''}.
  R1     : on TIGHT supports: there is a perfect induced matching in which typed groups take admissible cells and every
           rank-2 group off the owner cycles follows (R1) (non-j-cell; j-cell if its owner is typed and its i-cell is
           a killer); cycle groups are unconstrained.  On non-tight supports failures are only counted."""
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
    for perm in s1.sdrs(S, d):
        ig = list(perm); owner_of_index = {ig[g]: g for g in range(d)}
        jg = {g: s1.bits(S[g] & ~(1 << ig[g]), d)[0] for g in rk2}
        own = {g: owner_of_index[jg[g]] for g in rk2}
        def oncycle(g):
            h = g
            for _ in range(d + 1):
                h = own.get(h)
                if h is None: return False
                if h == g: return True
            return False
        for tys in itertools.product(*opts):
            ty = {g: t for g, t in zip(typed, tys)}
            vec = {'c': bv, 'b': cv}; ovec = {'c': cv, 'b': bv}
            def bad(x):
                g = cells[x][0]
                if g not in ty or van[x]: return False
                y = part[x, fc[ty[g]]]
                if y is None: return False
                h = cells[y][0]
                return h in ty and ty[h] != ty[g] and not van[y]
            badl = [bad(x) for x in range(n)]
            adm = {g: [x for x in by[g] if not van[x] and not badl[x]] for g in typed}
            free = {g: len(adm[g]) == 2 for g in typed}
            ctx = (cells, bval, cval, perm, ty)
            killer_pick = {}
            for p in rk2:
                x, y = by[p]; I, J = 1 << ig[p], 1 << jg[p]; o = own[p]
                for t in ('c', 'b'):
                    f = fc[t]; w = vec[t]
                    def typed_part(start):
                        L = []; cur = start
                        while True:
                            z = part[cur, f]
                            if z is None: return L, None
                            h = cells[z][0]
                            if h == p: return L, 'cycle'
                            if h in ty and ty[h] == t: L.append((h, z, mate[z])); cur = mate[z]; continue
                            return L, z
                    Lx, ex = typed_part(x)
                    if ex == 'cycle':
                        # ---- toggle
                        if o in rk2: fail("toggle: cycle with rank-2 owner", *ctx)
                        if ty[o] != t or o not in [h for h, _, _ in Lx]: fail("toggle: o not on C", *ctx)
                        forced = [(k, h, adm[h] == [far]) for k, (h, near, far) in enumerate(Lx) if not free[h]]
                        if not forced:
                            if [h for h, _, _ in Lx] != [o]: fail("toggle: free cycle is not {p,o}", *ctx)
                            bump("toggle_free")
                        else:
                            dirs = {fw for _, _, fw in forced}
                            if len(dirs) != 1: fail("toggle: forced groups point both ways", *ctx)
                            if dirs == {True}:
                                k, h, _ = forced[-1]
                                if h != o or k != len(Lx) - 1 or w[y] != J: fail("toggle: forward", *ctx)
                            else:
                                k, h, _ = forced[0]
                                if h != o or k != 0 or w[x] != J: fail("toggle: backward", *ctx)
                            bump("toggle_forced"); bump("toggle_forced_extra", len(forced) - 1)
                    else:
                        # ---- one path (structural part)
                        Ly, ey = typed_part(y)
                        near = []
                        for z, L in ((x, Lx), (y, Ly)):
                            hit = next(((k, h, nr, fr) for k, (h, nr, fr) in enumerate(L) if not free[h] and adm[h] == [nr]), None)
                            if hit: near.append((z, hit))
                        if len(near) == 2: fail("onepath: both parts forced toward p", *ctx)
                        if near:
                            z, (k, h, nr, fr) = near[0]
                            if h != o or ty[o] != t: fail("onepath: forcing group is not o", *ctx)
                            if k != 0 or w[z] != J or not van[fr]: fail("onepath (auditor addition): not adjacent / not e_j / not vanishing", *ctx)
                            bump("onepath_onesided")
                        bump("onepath")
                # ---- cross contact, algebraic part
                if o in ty:
                    t = ty[o]; g_ = 3 - fc[t]           # coordinate of cross contact: type b <-> b-values (1)
                    A = ovec[t]; B = vec[t]            # A: vectors in the cross coordinate, B: in o's walk coordinate
                    for a in (x, y):
                        z = part[a, g_]; a2 = mate[a]
                        if z is not None and cells[z][0] == o and not van[z]:
                            if A[a] != J or B[a2] != I or not (B[a] & J) or not (A[a2] & I): fail("cross algebra", *ctx)
                            z2 = part[a2, g_]
                            if z2 is not None and cells[z2][0] == o: fail("cross: y has cross contact too", *ctx)
                            bump("cross")
                    # ---- killers
                    f = fc[t]; ends = {cells[c][f] for c in by[o]}
                    for r in rk2:
                        if own[r] != p: continue
                        for xr in by[r]:
                            if I not in (bv[xr], cv[xr]): continue          # x_r = the j-cell of r (j_r = i_p)
                            for wc in (x, y):
                                wb = mate[wc]
                                if cells[wc][g_] != cells[xr][g_]: continue
                                if ends == {cells[wb][f], cells[xr][f]}:
                                    # (a): excluded as a walk of free groups; it does occur when the cell of o at the
                                    # value of x_r is vanishing or bad (never picked, so harmless): only then.
                                    mo = next(c for c in by[o] if cells[c][f] == cells[xr][f])
                                    if mo in adm[o]: fail("killer (a): route from w-bar with an admissible cell of o at x_r", *ctx)
                                    bump("killer_a_harmless")
                                if ends == {cells[wc][f], cells[xr][f]}:
                                    if not free[o]: fail("killer (b): o not free", *ctx)
                                    if A[wc] != I: fail("killer: w is not the i-cell", *ctx)
                                    if B[wb] != J or A[wb] != (I | J): fail("killer (c) algebra", *ctx)
                                    if B[xr] != I or B[wc] != (I | J): fail("killer: route supports", *ctx)
                                    if killer_pick.get(p, wb) != wb: fail("killer (b): two killers", *ctx)
                                    killer_pick[p] = wb; bump("killer")
                # ---- G4
                if o in ty:
                    for t in ('c', 'b'):
                        f = fc[t]; w = vec[t]
                        for u in (x, y):
                            groups = []; cur = u; mids = []
                            while True:
                                z = part[cur, f]
                                if z is None: end = None; break
                                h = cells[z][0]
                                if h in ty and ty[h] == t and free[h] and h not in groups:
                                    groups.append(h); cur = mate[z]; mids.append(w[cur]); continue
                                end = z; break
                            if end is None or not groups: continue
                            p2 = cells[end][0]
                            if p2 == p or p2 not in rk2 or own[p2] not in ty: continue
                            J2 = 1 << jg[p2]; o2 = own[p2]
                            if len(groups) == 1:
                                if not (o == o2 == groups[0] and w[u] == J and w[end] == J2): fail("G4 one group", *ctx)
                            elif len(groups) == 2:
                                if not (groups == [o2, o] and w[u] == J and w[end] == J2 and mids[0] == (J | J2)): fail("G4 two groups", *ctx)
                            else: fail("G4 length", *ctx)
                            bump("g4_%d" % len(groups))
            # ---- end to end: (R1) plus admissible typed cells admit a perfect induced matching
            choices = []
            for g in range(d):
                if g in ty: choices.append(adm[g]); continue
                x, y = by[g]; J = 1 << jg[g]
                if oncycle(g): choices.append([x, y]); continue
                if g in killer_pick: choices.append([killer_pick[g]]); continue
                jc = [a for a in (x, y) if J in (bv[a], cv[a])]
                choices.append([mate[jc[0]]] if jc else [x, y])
            ok = False
            for ch in itertools.product(*choices):
                Bs = {cells[a][1] for a in ch}; Cs = {cells[a][2] for a in ch}
                if len(Bs) < d or len(Cs) < d: continue
                if any(a not in ch and cells[a][1] in Bs and cells[a][2] in Cs for a in range(n)): continue
                ok = True; break
            if is_tight:
                if not ok: fail("R1: no perfect induced matching follows the rule on a TIGHT support", *ctx)
                bump("R1_tight")
            else: bump("R1_nontight_ok" if ok else "R1_nontight_fail")

def main():
    d = int(sys.argv[1]); cap = int(sys.argv[2]); pcap = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    V2 = s1.pair_tuples(d, False)
    rnd = random.Random(11)
    if d <= 3:
        sup = [c for c in s1.supports([2] * d) if s1.connected(c)]; rnd.shuffle(sup); sup = sup[:cap]
    else:
        sup = []; ms = s1.matchings(2 * d, {(2 * g, 2 * g + 1) for g in range(d)})
        big = ms if len(sys.argv) > 4 else [m for m in ms if len(m) >= d - 1]   # 5th argument: all matchings
        while len(sup) < cap:
            mb, mc = rnd.choice(big), rnd.choice(big)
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
    print("d", d, "supports", len(sup), "tight", nt, "patterns", npat)
    print("checks", sorted(stats.items()))
    print("SLICE2 OK")

if __name__ == "__main__":
    main()
