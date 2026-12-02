# Round 675: for R136 gadgets with min format dimension = nu_ind + 1, the format SAT decides Q >= nu_ind + 1 over F2.
import random, time, sys, io, contextlib
from r675_gadget import Q_format, R
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, support, opt, sat
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = {}
while time.time() - t0 < float(sys.argv[2]):
    nvar = 3; m = rng.randint(1, 3)
    clauses = [tuple((v + 1) * rng.choice([1, -1]) for v in rng.sample(range(nvar), 3)) for _ in range(m)]
    V, E = build(nvar, clauses); H, dims = R.relabel(support(V, E)); nu = opt(V, E)
    key = (m, min(dims) - nu)
    if min(dims) == nu + 1:
        t = time.time(); q = Q_format(support(V, E)); key = key + (('Q>=nu+1', q),)
        print(m, dims, 'nu_ind', nu, 'Q >= nu+1:', q, '%.1fs' % (time.time() - t), flush=True)
    st[key] = st.get(key, 0) + 1
print('STATS (clauses, mindim - nu, result):', st)
