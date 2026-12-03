# Round 750: feasible set F of choices z (one cell per rank-2 group) for which the plain selection rule (non-vanishing
# non-bad cell in typed groups) gives a PIM. Tests: (i) F nonempty; (ii) F equals the set cut out by its 2-projections
# (2-SAT definable); (iii) every pair (p, p') whose 2-projection is not a product is R166-local (connected by sharing
# values through groups in {q_p, q_p'} only).
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
MAXR2 = int(sys.argv[4]) if len(sys.argv) > 4 else 3
st = Counter(); t0 = time.time(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, maxr2=MAXR2, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
    if len(R2) < 2: continue
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] in R2: bad[x] = False; continue
        if typ[x[0]] == 'c': bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    base = [None if g in R2 else [x for x in G[g] if nonvan[x] and not bad[x]] for g in range(d)]
    def ok(zz):
        cand = [[G[g][zz[R2.index(g)]]] if g in R2 else base[g] for g in range(d)]
        for pick in itertools.product(*cand):
            if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
            Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
            if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
            return True
        return False
    F = {zz for zz in itertools.product((0, 1), repeat=len(R2)) if ok(zz)}
    m = len(R2)
    st[('rank-2', m, 'F nonempty', bool(F))] += 1
    if not F: continue
    proj = {(a, b): {(zz[a], zz[b]) for zz in F} for a, b in itertools.combinations(range(m), 2)}
    single = [{zz[a] for zz in F} for a in range(m)]
    closure = {zz for zz in itertools.product((0, 1), repeat=m) if all((zz[a], zz[b]) in proj[(a, b)] for a, b in proj)}
    st[('rank-2', m, '2-SAT definable', closure == F)] += 1
    st[('rank-2', m, 'F is product', F == set(itertools.product(*[sorted(x) for x in single])), 'free groups', sum(len(x) == 2 for x in single))] += 1
    own = {}
    for p in R2:
        jp = [s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]; own[p] = sdr.index(jp)
    share = lambda g, h: any(x[1] == y[1] or x[2] == y[2] for x in G[g] for y in G[h])
    for (a, b), pr in proj.items():
        inter = pr != {(u, v) for u in single[a] for v in single[b]}
        if not inter: continue
        p, pp = R2[a], R2[b]; allowed = {own[p], own[pp]} - {p, pp}
        seen = {p}; frontier = [p]; loc = False
        while frontier:
            g = frontier.pop()
            for h in range(d):
                if h in seen or not share(g, h): continue
                if h == pp: loc = True
                elif h in allowed: seen.add(h); frontier.append(h)
        st[('interacting pair local', loc)] += 1
        cfg = ('q_p is p\'', own[p] == pp, 'q_p\' is p', own[pp] == p, 'same owner', own[p] == own[pp], 'share', share(p, pp), 'proj', tuple(sorted(pr)))
        st[('INTER', cfg)] += 1
        if shown < 4: shown += 1; print('INTER', H, 'R2', R2, 'own', own, 'cases', [(sorted(opts[c][0]), opts[c][1]) for c in cases], 'sdr', sdr, 'F', sorted(F), flush=True)
print('d', d, 'STATS'); [print(v, k) for k, v in sorted(st.items(), key=str)]
