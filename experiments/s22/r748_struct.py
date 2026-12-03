# Round 747: global orientation construction for C714. In reduced solutions with exactly one rank-2 group p,
# search a PIM picking non-vanishing non-bad cells in typed (rank-1) groups and any cell of p. Classify by
# (A) some cell of q (owner of p's second index) shares a b- or c-value with a cell of p, (B) p's H_c and H_b edges.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def comp_is_cycle(edges, start):
    # edges: list of (u, v); component of start edge; cycle iff every vertex degree 2
    adj = {}
    for k, (u, v) in enumerate(edges):
        adj.setdefault(u, []).append(k); adj.setdefault(v, []).append(k)
    seen = {start}; st = [start]
    while st:
        k = st.pop()
        for w in edges[k]:
            for k2 in adj[w]:
                if k2 not in seen: seen.add(k2); st.append(k2)
    verts = {w for k in seen for w in edges[k]}
    return all(len(adj[w]) == 2 for w in verts)
st2 = Counter(); st = Counter(); t0 = time.time(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, maxr2=1, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    p = next(g for g in range(d) if len(opts[cases[g]][0]) == 2)
    S = sorted(opts[cases[p]][0]); j = [s for s in S if s != sdr[p]][0]; q = sdr.index(j)
    typ = {g: opts[cases[g]][1] for g in range(d) if g != p}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] == p: bad[x] = False; continue
        t = typ[x[0]]
        if t == 'c': bad[x] = nonvan[x] and any(y[0] != p and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] != p and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    cross = lambda y: any(x[0] == q and nonvan[x] and ((typ[q] == 'b' and x[1] == y[1]) or (typ[q] == 'c' and x[2] == y[2])) for x in H)
    cand = [[y for y in G[g] if not cross(y)] if g == p else [x for x in G[g] if nonvan[x] and not bad[x]] for g in range(d)]
    found = False
    for pick in itertools.product(*cand):
        if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        found = True; break
    A = any(x[0] == q and y[0] == p and nonvan[x] and ((typ[q] == 'b' and x[1] == y[1]) or (typ[q] == 'c' and x[2] == y[2])) for x in H for y in H)
    ec = [(G[g][0][1], G[g][1][1]) for g in range(d) if g == p or (typ[g] == 'c')]
    eb = [(G[g][0][2], G[g][1][2]) for g in range(d) if g == p or (typ[g] == 'b')]
    pc = [k for k, g in enumerate([g for g in range(d) if g == p or typ[g] == 'c']) if g == p][0]
    pb = [k for k, g in enumerate([g for g in range(d) if g == p or typ[g] == 'b']) if g == p][0]
    cyc = (comp_is_cycle(ec, pc), comp_is_cycle(eb, pb))
    if A:
        cx = [y for y in G[p] if cross(y)]; xx = cx[0]; yy = [y for y in G[p] if y != xx][0]
        if typ[q] == 'b':
            bxs = [i_ for i_ in range(d) if z[('b', xx[1], i_)]]; cys = [i_ for i_ in range(d) if z[('c', yy[2], i_)]]
            cyc_groups = None
            if cyc[1]:
                eg = [g for g in range(d) if g == p or typ[g] == 'b']
                # component of p in H_b'
                comp = {p}; ch = True
                while ch:
                    ch = False
                    for g in eg:
                        if g in comp: continue
                        if {G[g][0][2], G[g][1][2]} & {G[h][k][2] for h in comp for k in (0, 1)}: comp.add(g); ch = True
                cyc_groups = tuple(sorted(comp)) == tuple(sorted({p, q}))
            st2[('b', 'bx supp', tuple(bxs) == (j,), 'cy supp', tuple(cys) == (sdr[p],), 'Hb cycle only p,q', cyc_groups)] += 1
        else:
            cxs = [i_ for i_ in range(d) if z[('c', xx[2], i_)]]; bys = [i_ for i_ in range(d) if z[('b', yy[1], i_)]]
            st2[('c', 'cx supp', tuple(cxs) == (j,), 'by supp', tuple(bys) == (sdr[p],), 'Hc cycle', cyc[0])] += 1
    st[('qcross', A, 'cycles', cyc, 'found avoiding contact cell', found, 'contact cells', sum(cross(y) for y in G[p]))] += 1
    if not found and shown < 3:
        shown += 1; print('EXC', H, 'p', p, 'q', q, [(sorted(opts[c][0]), opts[c][1]) for c in cases], 'sdr', sdr, flush=True)
print('d', d, 'STRUCT', dict(st2)); print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
