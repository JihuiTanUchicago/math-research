import time, sys
from r1112_satmin import table, exists
n = int(sys.argv[1]); s0 = int(sys.argv[2]); lim = float(sys.argv[3])
tt = table(n); print(f"n={n}: |SAT_n| = {sum(tt)}", flush=True)
t0 = time.time(); s = s0
while time.time() - t0 < lim:
    t1 = time.time(); r = exists(n, tt, s)
    print(f"  size {s}: {'SAT (circuit exists)' if r else 'UNSAT'} ({time.time()-t1:.1f}s)", flush=True)
    if r: break
    s += 1
