#!/usr/bin/env python3
"""Second AI audit, run 313 (pass 2, rounds 500 to 519): the symplectic half of rank 4 (round 509),
completed for ALL pairs of 2-dimensional killers and all 28 nondegenerate alternating forms, with
no cap on the annihilator dimension (pass 1 stopped at dimension 10). Standard library and gcc.
Reuses the data generation of audit_r500_r512_twoplustwo.py (auditor code, pass 1); the product
test is new (audit_r509_symp_pass2.c) and is cross-checked against the Python test of pass 1.

  python3 audit_r509_symp_pass2.py control   planted products / known non-products / agreement with pass 1
  python3 audit_r509_symp_pass2.py run       all data of A+A, A+B, B+B
"""
import sys, os, subprocess, itertools, random, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_r500_r512_twoplustwo as P1
from audit_r500_r512_twoplustwo import poly, pmul, vec, nullspace, bits, QUAD8, A6, B6, killers2, relabel

FOUR = [m for m in range(256) if bin(m).count("1") == 4]
FIDX = {m: i for i, m in enumerate(FOUR)}


def build():
    exe = os.path.join(tempfile.mkdtemp(), "audit_r509_symp_pass2.bin")
    subprocess.check_call(["gcc", "-O2", "-o", exe, os.path.join(HERE, "audit_r509_symp_pass2.c")])
    return exe


def datum(W):
    prods = [vec(pmul({q}, W)) for q in QUAD8]
    ns = nullspace(prods)
    w = 0
    for m in W:
        w |= 1 << FIDX[m]
    return "%d %x %x %s" % (len(ns), w & (2**64 - 1), w >> 64, " ".join("%x" % (n & (2**28 - 1)) for n in ns)), len(ns)


def decide(exe, Ws):
    lines = [datum(W)[0] for W in Ws]
    out = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True, text=True, check=True).stdout.split()
    assert len(out) == len(Ws)
    return [int(x) for x in out]


def control(exe):
    rnd = random.Random(5)
    Ws = []
    for _ in range(200):
        dens = rnd.choice([0.1, 0.3, 0.5])
        Aq = {q for q in QUAD8 if rnd.random() < dens}
        Bq = {q for q in QUAD8 if rnd.random() < dens}
        W = pmul(Aq, Bq)
        if W:
            Ws.append(W)
    res = decide(exe, Ws)
    print("planted products recognised: %d of %d" % (sum(res), len(Ws)))
    assert all(res)
    neg = [poly([(0, 1, 2, 3), (4, 5, 6, 7)]),                      # strength 2
           poly([(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 4, 5)]),
           poly([(0, 1, 2, 3), (0, 1, 4, 5), (2, 3, 4, 5)])]        # q1q2+q1q3+q2q3 on 6 variables
    dn = [datum(W)[1] for W in neg]
    res = decide(exe, neg)
    print("non-product controls: annihilator dimensions %s, C says %s" % (dn, res))
    assert res[0] == 0
    # agreement with the Python test of pass 1 on random W with a small annihilator
    Ws = []
    while len(Ws) < 60:
        k = rnd.choice([2, 3])
        W = set()
        for _ in range(k):
            a = [rnd.sample(range(8), 2) for _ in range(2)]
            Aq = {q for q in QUAD8 if rnd.random() < 0.15}
            Bq = {q for q in QUAD8 if rnd.random() < 0.15}
            W ^= pmul(Aq, Bq)
        if W and datum(W)[1] <= 8:
            Ws.append(W)
    res = decide(exe, Ws)
    py = [P1.is_product(W)[0] for W in Ws]
    print("agreement with the Python test of pass 1 on %d random W (annihilator <= 8): %s; products among them: %d"
          % (len(Ws), all(bool(a) == bool(b) for a, b in zip(res, py)), sum(res)))
    assert all(bool(a) == bool(b) for a, b in zip(res, py))


def run(exe):
    kA = killers2(poly(A6))
    kB = killers2(poly(B6))
    pairs = list(itertools.combinations(range(4), 2))
    alt = []
    for w in range(1, 64):
        g = dict(zip(pairs, [(w >> i) & 1 for i in range(6)]))
        if (g[(0, 1)] & g[(2, 3)]) ^ (g[(0, 2)] & g[(1, 3)]) ^ (g[(0, 3)] & g[(1, 2)]):
            alt.append(g)
    assert len(alt) == 28
    for n1, L1, n2, L2 in (("A", kA, "A", kA), ("A", kA, "B", kB), ("B", kB, "B", kB)):
        Ws = []
        npairs = 0
        seen = {}
        for (B1, piv1, C1, _) in L1:
            v1 = [i for i in range(6) if not piv1 >> i & 1]
            c1 = [relabel(c, v1, 0) for c in C1]
            for (B2, piv2, C2, _) in L2:
                v2 = [i for i in range(6) if not piv2 >> i & 1]
                c2 = [relabel(c, v2, 4) for c in C2]
                npairs += 1
                C = c1 + c2
                for g in alt:
                    W = set()
                    for (j, k), bit in g.items():
                        if bit:
                            W ^= pmul(C[j], C[k])
                    key = frozenset(W)
                    seen[key] = seen.get(key, 0) + 1
        Ws = [set(k) for k in seen]
        zero = sum(1 for W in Ws if not W)
        Wn = [W for W in Ws if W]
        dims = {}
        for W in Wn:
            d = datum(W)[1]
            dims[d] = dims.get(d, 0) + 1
        res = decide(exe, Wn)
        print("%s+%s: %d killer pairs x 28 forms = %d data, %d distinct W; W = 0: %d; annihilator dimensions %s; "
              "W a product of two quadrics: %d of %d"
              % (n1, n2, npairs, 28 * npairs, len(Ws), zero, dict(sorted(dims.items())), sum(res), len(Wn)))


if __name__ == "__main__":
    exe = build()
    if sys.argv[1:] == ["control"]:
        control(exe)
    else:
        run(exe)
