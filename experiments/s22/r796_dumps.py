# Round 794: decide every dumped pattern (R183 first, then the exact check with independence), cached in r796_dumps.txt.
import glob, pickle, time, os
from r792_split import rule
from r788_reduce import decide
from r789_hard import hard_call
done = set(l.split()[0] for l in open('r796_dumps.txt')) if os.path.exists('r796_dumps.txt') else set()
for fn in sorted(glob.glob('r796_dump_*.pkl')):
    if fn in done: continue
    H, q, circ, pat, sdr, r, others = pickle.load(open(fn, 'rb'))
    t0 = time.time(); f, i = hard_call(rule, H, q, circ, pat, sdr, others, r, tl=300, default=(False, ('timeout',)))
    v = 'infeasible-R183' if f else None
    if not f:
        d = hard_call(decide, H, q, circ, pat, sdr, others, r, tl=600, default=('timeout',), indep=True)[0]
        v = 'infeasible-GB' if d.startswith('infeasible') else d
    line = '%s %s %.1f circ=%s' % (fn, v, time.time() - t0, circ)
    print(line, flush=True); open('r796_dumps.txt', 'a').write(line + '\n')
