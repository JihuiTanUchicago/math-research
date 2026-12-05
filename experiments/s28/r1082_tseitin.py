# Round 1082: DT depth vs PDT depth for small Tseitin formulas and their XOR-lifts (x_e -> y_e XOR z_e).
import sys, time
sys.path.insert(0, "experiments/s28")
from r1080_pdt import run
from itertools import product
def tseitin(edges, nv, charge):
    # variables: edges 1..m; vertex v: XOR of incident edges = charge[v]; CNF: forbid each wrong-parity assignment
    m = len(edges); cls = []
    for v in range(nv):
        inc = [i+1 for i, (a, b) in enumerate(edges) if v in (a, b)]
        for bits in product([0, 1], repeat=len(inc)):
            if sum(bits) % 2 != charge[v]:
                cls.append(tuple(e if b == 0 else -e for e, b in zip(inc, bits)))  # clause falsified exactly at bits
    return m, cls
def xor_lift(m, cls):
    # x_e -> y_e XOR z_e with y_e = e, z_e = m + e; expand each clause literal by both parities
    out = []
    for c in cls:
        opts = []
        for l in c:
            e = abs(l); want_false = 0 if l > 0 else 1   # literal l false means x_e = want_false
            # x_e = y XOR z = want_false: pairs (y,z)
            opts.append([(e, y, m+e, y ^ want_false) for y in (0, 1)])
        for choice in product(*opts):
            # clause falsified exactly when all chosen (y,z) values hold
            lits = []
            for (ye, yv, ze, zv) in choice:
                lits.append(ye if yv == 0 else -ye); lits.append(ze if zv == 0 else -ze)
            out.append(tuple(lits))
    return 2*m, out
cases = {
  "triangle": ([(0,1),(1,2),(0,2)], 3, [1,0,0]),
  "C4": ([(0,1),(1,2),(2,3),(3,0)], 4, [1,0,0,0]),
  "K4": ([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)], 4, [1,0,0,0]),
  "K23": ([(0,2),(0,3),(0,4),(1,2),(1,3),(1,4)], 5, [1,0,0,0,0]),
}
for name, (E, nv, ch) in cases.items():
    n, cls = tseitin(E, nv, ch)
    t = time.time()
    print(f"Tseitin {name}: n={n}, DT {run(n, cls, False)}, PDT {run(n, cls, True)} ({time.time()-t:.1f}s)", flush=True)
for name in ["triangle", "C4"]:
    E, nv, ch = cases[name]
    n, cls = xor_lift(*tseitin(E, nv, ch))
    t = time.time()
    print(f"XOR-lifted Tseitin {name}: n={n}, DT {run(n, cls, False)}, PDT {run(n, cls, True)} ({time.time()-t:.1f}s)", flush=True)
