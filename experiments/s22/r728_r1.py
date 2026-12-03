# Round 728b: print radius-1 exchanges (no radius-0 move exists) with full patterns before and after, d = 4.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def show(H, cases, opts, z, sdr, groups):
    for p in groups:
        S, f = opts[cases[p]]
        cells = [x for x in H if x[0] == p]
        desc = []
        for x in cells:
            b = ''.join('1' if z[('b', x[1], i)] else '.' for i in range(d)); c = ''.join('1' if z[('c', x[2], i)] else '.' for i in range(d))
            desc.append('%s b%d=%s c%d=%s' % (x, x[1], b, x[2], c))
        print('   group', p, 'S', sorted(S), f or 'r2', 'sdr', sdr[p], ' | '.join(desc))
shown = 0; t0 = time.time()
while time.time() - t0 < T and shown < 3:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    r1 = [k for k, o in enumerate(opts) if len(o[0]) == 1]
    r2g = [p for p in range(d) if len(opts[cases[p]][0]) == 2]
    if any(reduced_model(H, fix={q: cases[q] for q in range(d) if q != p}, force=(p, r1)) is not None for p in r2g): continue
    for p in r2g:
        free = {p} | {z2[0] for x in H if x[0] == p for z2 in H if z2[0] != p and (z2[1] == x[1] or z2[2] == x[2])}
        rr = reduced_model(H, fix={q: cases[q] for q in range(d) if q not in free}, force=(p, r1), maxr2=len(r2g) - 1, want_z=True)
        if rr is None: continue
        shown += 1
        print('EXAMPLE', shown, 'support', H, 'p', p, 'free', sorted(free)); print('  before'); show(H, cases, opts, z, sdr, sorted(free))
        print('  after'); show(H, rr[0], rr[1], rr[2], rr[3], sorted(free)); break
