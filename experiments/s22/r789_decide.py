# Round 789: decide dumped timeout patterns with long limits (forked child, hard kill), with and without independence.
import sys, pickle, time
from r789_hard import hard_call
from r788_reduce import decide
fn, tl = sys.argv[1], int(sys.argv[2])
H, q, circ, pat, sdr, r, others = pickle.load(open(fn, 'rb'))
print(fn, 'circ', circ, 'others', others, flush=True)
for ind in (True, False):
    t0 = time.time(); v = hard_call(decide, H, q, circ, pat, sdr, others, r, tl=tl, default=('timeout (hard)',), indep=ind)
    print('RESULT', fn, 'indep' if ind else 'no-indep', v, round(time.time() - t0, 1), flush=True)
