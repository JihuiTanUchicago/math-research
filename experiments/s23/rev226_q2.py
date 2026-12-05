# Lighter driver: only the violation test Q >= nu+1 (and Q >= pq+1), sparse random tensors.
import sys, random, time
sys.argv = sys.argv[:1] + ['0', '0'] if len(sys.argv) < 2 else sys.argv
seed = int(sys.argv[1]); TLIM = float(sys.argv[2])
import importlib.util
spec = importlib.util.spec_from_file_location('m', '/home/claude/scratch/rev226_q_lib.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
random.seed(seed)
t0 = time.time(); st = {}; viol = 0; sat_tested = 0
while time.time() - t0 < TLIM:
    fname = random.choice(['F2', 'F2', 'F4'])
    F = m.Field(fname)
    n = random.choice([(3,3,3),(4,4,4),(4,4,5),(5,5,5)] if fname == 'F2' else [(3,3,3),(3,4,4),(4,4,4)])
    dens = random.choice([0.06, 0.1, 0.15, 0.2, 0.3])
    T = [[[(random.randrange(1, F.n) if random.random() < dens else 0) for _ in range(n[2])] for _ in range(n[1])] for _ in range(n[0])]
    v = m.nu(T, n)
    if v == 0 or v + 1 > min(n) or v > 2: continue
    p = m.pq(F, T, n)
    r = m.has_Q(fname, T, n, v + 1); sat_tested += 1
    rp = m.has_Q(fname, T, n, p + 1) if p < v else False
    k = (fname, n, v, p, r, rp); st[k] = st.get(k, 0) + 1
    if sat_tested % 20 == 0: print('progress', sat_tested, round(time.time()-t0), flush=True)
    if r is None or rp is None: continue
    if r or rp: viol += 1; print('VIOLATION', fname, n, v, p, T, flush=True)
print('seed', seed, 'time', round(time.time() - t0), 'tensors tested', sat_tested, 'violations', viol)
for k in sorted(st, key=str): print('field,format,nu,pq,SAT(Q>=nu+1),SAT(Q>=pq+1) [None=timeout]', k, st[k])
