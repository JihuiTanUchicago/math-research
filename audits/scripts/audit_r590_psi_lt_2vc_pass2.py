#!/usr/bin/env python3
"""Second AI audit, run 320 (pass 2 of rounds 589 to 591, checklist row 26c-21i).
R116: exact point count of V(grad f_H) over F_p on k-partite hypergraphs with psi(H) < 2 VC(H)
(the case that pass 1, run 166, exercised only through the combinatorial formula).
The gradient is taken by finite differences of f_H itself (f_H is multilinear, so
df/dt = f(t = 1) - f(t = 0)); the stratum formula of the proof is not used to compute the count.
Compared with  sum over covers S of (p-1)^(N-|S|) p^(E-c(S)).   Standard library only.
  python3 audits/scripts/audit_r590_psi_lt_2vc_pass2.py
"""
import itertools, random

def f(E, x, z, p):
    s = 0
    for i, e in enumerate(E):
        t = z[i]
        for v in e: t = t * x[v] % p
        s += t
    return s % p

def count_sing(N, E, p):
    m = len(E); cnt = 0
    for pt in itertools.product(range(p), repeat=N + m):
        x = list(pt[:N]); z = list(pt[N:]); ok = True
        for j in range(N + m):
            a = x[:] ; b = z[:]
            if j < N: a[j] = 1
            else: b[j - N] = 1
            f1 = f(E, a, b, p)
            if j < N: a[j] = 0
            else: b[j - N] = 0
            if (f1 - f(E, a, b, p)) % p: ok = False; break
        cnt += ok
    return cnt

def strata(N, E):
    out = []
    for mask in range(1 << N):
        if not all(any(mask >> v & 1 for v in e) for e in E): continue
        priv = set()
        for e in E:
            hit = [v for v in e if mask >> v & 1]
            if len(hit) == 1: priv.add(hit[0])
        out.append((bin(mask).count("1"), len(priv)))
    return out

rng = random.Random(320)
done = bad = 0; hist = {}
fixed = [(3, [2, 2, 2], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)])]
trials = 0
while done < 40 and trials < 20000:
    trials += 1
    if fixed: k, sizes, raw = fixed.pop()
    else:
        k = rng.choice([3, 3, 4]); sizes = [rng.choice([1, 2, 2]) for _ in range(k)]
        allE = list(itertools.product(*[range(s) for s in sizes]))
        raw = rng.sample(allE, min(len(allE), rng.randint(2, 5)))
    V = sorted({(i, e[i]) for e in raw for i in range(k)}); idx = {v: j for j, v in enumerate(V)}
    N = len(V); E = [tuple(idx[(i, e[i])] for i in range(k)) for e in raw]
    st = strata(N, E); vc = min(s for s, c in st); psi = min(s + c for s, c in st)
    if not psi < 2 * vc: continue
    if N + len(E) > 11: continue
    for p in (2, 3):
        if p ** (N + len(E)) > 180000: continue
        got = count_sing(N, E, p)
        want = sum((p - 1) ** (N - s) * p ** (len(E) - c) for s, c in st)
        if got != want or not (vc <= psi <= 2 * vc): bad += 1; print("MISMATCH", k, E, p, got, want)
        done += 1; hist[(vc, psi)] = hist.get((vc, psi), 0) + 1
print("R116 stratification on instances with psi < 2 VC: %d (hypergraph, p) cases, mismatches %d" % (done, bad))
print("(VC, psi) histogram:", sorted(hist.items()))
