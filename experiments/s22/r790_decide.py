# Round 789: long exact decision of a dumped pattern (decide's own limit tl, hard kill slightly later).
import sys, pickle, time
from r789_hard import hard_call
from r788_reduce import decide
fn, tl, mode = sys.argv[1], int(sys.argv[2]), sys.argv[3]
H, q, circ, pat, sdr, r, others = pickle.load(open(fn, 'rb'))
def run(): return decide(H, q, circ, pat, sdr, r and r, others, r, indep=(mode == 'indep'), tl=tl) if False else decide(H, q, circ, pat, sdr, others, r, indep=(mode == 'indep'), tl=tl)
t0 = time.time(); v = hard_call(run, tl=tl + 60, default=('timeout (hard)',))
print('RESULT', fn, mode, v, round(time.time() - t0, 1), flush=True)
