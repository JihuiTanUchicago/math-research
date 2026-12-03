# Round 746: local configuration types for C714 (exactly one rank-2 group p on {i, j}, SDR i, q owns j).
# Configuration = for each of p's four value vectors (b_x, c_x, b_y, c_y; x carries i): its status at (i, j) and the
# role of the other cell sharing that value (none / q / other group, with that group's type and whether that group's
# index is i or j). Outcome: radius-0 replacement keeping ALL statuses outside p's four vectors fixed (local), or only
# with neighbour statuses also changing (nonlocal). Count configuration types and outcomes.
import sys, random, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); conf_out = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, maxr2=1, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    p = next(q for q in range(d) if len(opts[cases[q]][0]) == 2)
    i = sdr[p]; j = next(k for k in opts[cases[p]][0] if k != i); q = sdr.index(j)
    G = [w for w in H if w[0] == p]
    car = lambda w, k: z[('b', w[1], k)] and z[('c', w[2], k)]
    xs = [w for w in G if car(w, i)]
    x = xs[0]; y = G[1] if G[0] == x else G[0]
    parts = []
    for w, f in ((x, 1), (x, 2), (y, 1), (y, 2)):
        fac = 'b' if f == 1 else 'c'
        stat = ''.join('1' if z[(fac, w[f], k)] else '0' for k in (i, j))
        o = next((u for u in H if u != w and u[f] == w[f]), None)
        if o is None: role = '-'
        else:
            g = o[0]; S, t = opts[cases[g]]
            role = ('q' if g == q else 'o') + t
        parts.append(stat + role)
    conf = tuple(parts)
    r1 = [k for k, o in enumerate(opts) if len(o[0]) == 1]
    pv = {('b', x[1]), ('c', x[2]), ('b', y[1]), ('c', y[2])}
    za = {key: val for key, val in z.items() if (key[0], key[1]) not in pv}
    loc = reduced_model(H, fix={g: cases[g] for g in range(d) if g != p}, force=(p, r1), zassign=za) is not None
    rad0 = loc or reduced_model(H, fix={g: cases[g] for g in range(d) if g != p}, force=(p, r1)) is not None
    conf_out[(conf, 'local' if loc else ('radius0-nonlocal' if rad0 else 'FAIL'))] += 1
    st[('local', loc, 'radius0', rad0)] += 1
print('d', d, 'STATS', dict(st))
print('configuration types', len({c for c, _ in conf_out}))
for (c, o), v in sorted(conf_out.items(), key=lambda kv: -kv[1])[:25]: print(v, o, c)
nl = {c for c, o in conf_out if o != 'local'}
print('types with some non-local outcome', len(nl), 'of which also seen local', len(nl & {c for c, o in conf_out if o == 'local'}))
