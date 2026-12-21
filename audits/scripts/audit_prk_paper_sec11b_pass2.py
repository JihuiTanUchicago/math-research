#!/usr/bin/env python3
"""Second AI audit, run 343 (2026-12-21), pass 2 of row 26c-5q:
papers/partition_rank_hardness.tex, Section 11 second half (R138, R145, R146/R147, Lemma F, R209) and the
deferred paragraphs of Section 7.  Angle of this pass: the statements are tested with EXACT subrank values
(audits/scripts/audit_subrank_decide.c, decision of Q >= r from the definition, r <= 3), which pass 1 did not have:
pass 1 tested only the combinatorial halves (nu_ind identities).
Standard library + gcc only.  Run: python3 audits/scripts/audit_prk_paper_sec11b_pass2.py
"""
import itertools, os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.environ.get("TMPDIR", "/tmp")
EXE = os.path.join(TMP, "audit_subrank_decide")
subprocess.check_call(["gcc", "-O2", "-o", EXE, os.path.join(HERE, "audit_subrank_decide.c")])
random.seed(343)

def decide(jobs):
    """jobs: (p, r, dict cell -> coeff).  Coordinates are compressed and permuted (smallest side in position 2,
    largest in position 3: cheapest order for the decider; Q is invariant).  Returns list of 0/1."""
    lines = []
    for p, r, T in jobs:
        vals = [sorted(set(c[f] for c in T)) for f in range(3)]
        if min(len(v) for v in vals) < r:
            lines.append(None); continue
        order = sorted(range(3), key=lambda f: len(vals[f]))      # small, mid, large
        perm = [order[1], order[0], order[2]]
        n = [len(vals[f]) for f in perm]
        assert max(n) <= 5 and r <= 3
        D = {}
        for c, v in T.items():
            D[tuple(vals[f].index(c[f]) for f in perm)] = v % p
        ent = [str(D.get((i, j, k), 0)) for i in range(n[0]) for j in range(n[1]) for k in range(n[2])]
        lines.append("%d %d %d %d %d %s" % (p, n[0], n[1], n[2], r, " ".join(ent)))
    real = [l for l in lines if l is not None]
    out = subprocess.run([EXE], input="\n".join(real) + "\n", capture_output=True, text=True, check=True).stdout.split() if real else []
    assert len(out) == len(real)
    it = iter(out)
    return [0 if l is None else int(next(it)) for l in lines]

def nu_ind(Z):
    Z = list(Z); S = set(Z); best = 0
    for size in range(1, len(Z) + 1):
        ok = False
        for I in itertools.combinations(Z, size):
            if any(len(set(c[f] for c in I)) < size for f in range(3)): continue
            box = [set(c[f] for c in I) for f in range(3)]
            if any(all(z[f] in box[f] for f in range(3)) for z in S - set(I)): continue
            ok = True; break
        if not ok: break
        best = size
    return best

def perfect_im(Z, f):
    """induced matching using all values of coordinate f"""
    d = len(set(c[f] for c in Z))
    return nu_ind(Z) >= d

# ---------------------------------------------------------------- T1  R138
def vec(*x): return list(x)
u, v = vec(1,0,0,0,0), vec(1,0,1,1,1)
u1, v1 = vec(0,0,1,0,1), vec(0,1,1,0,1)
w, w1 = vec(0,0,1,1,1), vec(0,1,0,1,0)
def t3(a, b, c): return {(i,j,k): a[i]*b[j]*c[k] for i in range(5) for j in range(5) for k in range(5) if a[i]*b[j]*c[k]}
def addz(*Ts):
    R = {}
    for sgn, T in Ts:
        for k_, x in T.items(): R[k_] = R.get(k_, 0) + sgn * x
    return {k_: x for k_, x in R.items() if x}
S = addz((1, t3(u,u1,w)), (1, t3(u,v1,w1)), (1, t3(v,u1,w1)))
unit5 = {(i,i,i): 1 for i in range(5)}
A = addz((1, unit5), (-1, S))
# W (+) A as a 7 x 7 x 7 tensor: W on indices 0,1 ; A on indices 2..6.  W = e001 + e010 + e100.
WA = {(0,0,1): 1, (0,1,0): 1, (1,0,0): 1}
for (i,j,k), x in A.items(): WA[(i+2, j+2, k+2)] = x
# maps F^7 -> F^5: columns = images of the basis vectors.  Paper: basis of each factor of W to (u,v), (u',v'), (w',w).
I5 = [[int(i == j) for j in range(5)] for i in range(5)]
M1, M2, M3 = [u, v] + I5, [u1, v1] + I5, [w1, w] + I5
img = {}
for (i,j,k), x in WA.items():
    for a in range(5):
        if not M1[i][a]: continue
        for b in range(5):
            if not M2[j][b]: continue
            for c in range(5):
                if M3[k][c]:
                    img[(a,b,c)] = img.get((a,b,c), 0) + x * M1[i][a] * M2[j][b] * M3[k][c]
img = {k_: x for k_, x in img.items() if x}
print("T1 R138: image of the 7x7x7 tensor W (+) A under the stated maps equals <5> over Z:", img == unit5)
assert img == unit5
# with the other reading (third factor basis to (w, w')) the image is not <5>: the order (w', w) matters
M3b = [w, w1] + I5
img2 = {}
for (i,j,k), x in WA.items():
    for a in range(5):
        for b in range(5):
            for c in range(5):
                y = x * M1[i][a] * M2[j][b] * M3b[k][c]
                if y: img2[(a,b,c)] = img2.get((a,b,c), 0) + y
img2 = {k_: x for k_, x in img2.items() if x}
print("T1 control: with the third basis sent to (w, w') instead of (w', w) the image is <5>:", img2 == unit5)
# Q(A) >= 4 over F_2 by the independent program of run 48 (audit_r138_subrank.c), re-run
src = os.path.join(HERE, "audit_r138_subrank.c"); exe2 = os.path.join(TMP, "audit_r138_subrank")
subprocess.check_call(["gcc", "-O2", "-o", exe2, src])
out = subprocess.run([exe2], capture_output=True, text=True, timeout=600).stdout.strip()
print("T1 audit_r138_subrank (Q(A) over F_2):", out.replace("\n", " | "))
A2 = {k_: 1 for k_, x in A.items() if x % 2}
print("T1 Q(A) >= 3 over F_2 by audit_subrank_decide:", decide([(2, 3, A2)]), "; |supp A mod 2| =", len(A2))
sys.stdout.flush()

# ---------------------------------------------------------------- T2  exact Q on tight supports of degree 2
def random_tight_deg2(dims, lab):
    while True:
        labs = [random.sample(range(-lab, lab + 1), n) for n in dims]
        Z0 = [(i,j,k) for i in range(dims[0]) for j in range(dims[1]) for k in range(dims[2])
              if labs[0][i] + labs[1][j] + labs[2][k] == 0]
        random.shuffle(Z0)
        Z = []
        for c in Z0:
            if all(sum(1 for z in Z if z[f] == c[f]) < 2 for f in range(3)) and random.random() < 0.9:
                Z.append(c)
        if len(Z) >= 3: return sorted(Z)

def exactQ(p, Ts):
    """exact Q for tensors known to have Q <= 3 (some side <= 3)"""
    jobs = [(p, r, T) for T in Ts for r in (1, 2, 3)]
    res = decide(jobs)
    return [sum(res[3*i:3*i+3]) for i in range(len(Ts))]   # decisions are monotone in r

def run_T2(p, ncases, dimchoices, lab):
    seen = set(); supports = []
    tries = 0
    while len(supports) < ncases and tries < 200000:
        tries += 1
        Z = random_tight_deg2(random.choice(dimchoices), lab)
        key = tuple(Z)
        if key in seen: continue
        if min(len(set(c[f] for c in Z)) for f in range(3)) > 3: continue      # need Q <= 3 for exactness
        seen.add(key); supports.append(Z)
    coeffs = [{z: (1 if p == 2 else random.choice([1, 2])) for z in Z} for Z in supports]
    # all sub-tensors needed
    need = {}
    def reg(T):
        key = tuple(sorted(T.items()))
        need.setdefault(key, T); return key
    plan = []
    for Z, T in zip(supports, coeffs):
        k0 = reg(T)
        groups = {}
        for f in range(3):
            for val in set(c[f] for c in Z):
                G = [c for c in Z if c[f] == val]
                rest = {c: x for c, x in T.items() if c not in G}
                groups[(f, val)] = reg(rest) if rest else None
        # L*: centres with a non-centre neighbour
        deg = lambda c, ZZ: sum(1 for f in range(3) if sum(1 for z in ZZ if z[f] == c[f]) == 2)
        nbrs = lambda c: [z for z in Z if z != c and any(z[f] == c[f] for f in range(3))]
        centres = [c for c in Z if deg(c, Z) == 3]
        lst = []
        for z in centres:
            N = nbrs(z)
            if all(y in centres for y in N): continue
            ys = []
            for y in N:
                rem = {y, z} if y in centres else {y}
                rest = {c: x for c, x in T.items() if c not in rem}
                ys.append(reg(rest) if rest else None)
            lst.append(ys)
        plan.append((Z, k0, groups, lst, len(centres)))
    keys = list(need)
    Q = dict(zip(keys, exactQ(p, [need[k_] for k_ in keys])))
    Q[None] = 0
    st = dict(n=0, Qeq=0, Qhist={}, F_app=0, F_bad=0, K_app=0, K_bad=0, K_app_big=0, L_app=0, L_bad=0, mono_bad=0, withcentre=0)
    bad_examples = []
    for Z, k0, groups, lst, nc in plan:
        q = Q[k0]; nu = nu_ind(Z)
        st["n"] += 1; st["Qeq"] += (q == nu); st["Qhist"][q] = st["Qhist"].get(q, 0) + 1
        st["withcentre"] += nc > 0
        if q != nu: bad_examples.append(("Q != nu_ind", Z, q, nu))
        for f in range(3):
            vals = sorted(set(c[f] for c in Z)); d = len(vals)
            if q == d:
                st["F_app"] += 1
                if nu < d: st["F_bad"] += 1; bad_examples.append(("Lemma F", Z, f))
            else:
                assert q < d
                st["K_app"] += 1; st["K_app_big"] += d >= 4
                if not any(Q[groups[(f, val)]] == q for val in vals):
                    st["K_bad"] += 1; bad_examples.append(("Lemma K", Z, f, q))
            for val in vals:           # R209: nu(Z - G) <= nu(Z)
                rest = [c for c in Z if c[f] != val]
                if nu_ind(rest) > nu: st["mono_bad"] += 1
        for ys in lst:
            st["L_app"] += 1
            if q > max(Q[y] for y in ys): st["L_bad"] += 1; bad_examples.append(("L*", Z))
    print("T2 over F_%d: %d distinct tight supports of degree 2 with a side <= 3 (cells %d..%d; %d with a centre), %d sub-tensors decided exactly"
          % (p, st["n"], min(len(Z) for Z in supports), max(len(Z) for Z in supports), st["withcentre"], len(keys)))
    print("   Q histogram:", dict(sorted(st["Qhist"].items())), "; Q = nu_ind in %d of %d" % (st["Qeq"], st["n"]))
    print("   Lemma F (Q = d_f => perfect induced matching), all three coordinates: %d applicable, %d failures" % (st["F_app"], st["F_bad"]))
    print("   Lemma K (Q < d_f => some group of coordinate f deletable with the same Q): %d applicable (%d with d_f >= 4), %d failures"
          % (st["K_app"], st["K_app_big"], st["K_bad"]))
    print("   L* (centre with a non-centre neighbour): %d applicable, %d failures ; nu(Z - G) > nu(Z): %d" % (st["L_app"], st["L_bad"], st["mono_bad"]))
    for b in bad_examples[:5]: print("   EXAMPLE", b)
    sys.stdout.flush()
    return st, bad_examples

N2 = int(sys.argv[1]) if len(sys.argv) > 1 else 300
N3 = int(sys.argv[2]) if len(sys.argv) > 2 else 40
run_T2(2, N2, [(3,4,4), (3,5,5), (3,4,5), (4,3,5), (5,5,3), (3,3,3), (3,3,5)], 6)
run_T2(3, N3, [(3,3,3), (3,3,4), (3,4,3)], 4)

# ---------------------------------------------------------------- T3  the 5-cell tensor X of the one-clause gadget
# z = (e12,e13,e14), c4 = (e4,e7,p4), c5 = (e4,e13,e5), c6 = (e6,p6,e5), c7 = (e6,e7,p7)   (proofs/CLAUSE_GADGET_CLAUDE.md)
X = [(12,13,14), (4,7,104), (4,13,5), (6,106,5), (6,7,107)]
jobs = [(2, 3, {c: 1 for c in X}), (2, 2, {c: 1 for c in X}), (3, 3, {c: 1 for c in X}), (3, 2, {c: 1 for c in X})]
for _ in range(3):
    jobs.append((3, 3, {c: random.choice([1, 2]) for c in X}))
print("T3 X (5 cells, sides %s): [Q>=3 F2, Q>=2 F2, Q>=3 F3, Q>=2 F3, Q>=3 F3 with 3 random sign patterns] = %s ; nu_ind(X) = %d"
      % ([len(set(c[f] for c in X)) for f in range(3)], decide(jobs), nu_ind(X)))
# Wagner support (open problems): linear, not tight, nu_ind = 2, Q >= 3 over F_2
W8 = [(3,1,3), (0,0,0), (1,3,1), (0,2,3), (1,2,2), (2,1,2), (3,0,1), (2,3,0)]
print("T3 Wagner support W8: nu_ind =", nu_ind(W8), "; Q >= 3 over F_2:", decide([(2, 3, {c: 1 for c in W8})]))

# ---------------------------------------------------------------- T4  data sentence after R138: analytic rank of A over F_17
# bias = P_{x,y}[A(x,y,.) = 0] = 17^-10 * sum_x 17^(5 - rank M(x)),  M(x)[j][k] = sum_i x_i A[i][j][k];  AR = -log_17 bias.
import math
P = 17
def rank_mod(Mx):
    Mx = [row[:] for row in Mx]; rk = 0
    for c in range(5):
        piv = next((i for i in range(rk, 5) if Mx[i][c] % P), None)
        if piv is None: continue
        Mx[rk], Mx[piv] = Mx[piv], Mx[rk]
        inv = pow(Mx[rk][c], P - 2, P)
        for i in range(rk + 1, 5):
            if Mx[i][c] % P:
                fct = Mx[i][c] * inv % P
                Mx[i] = [(a - fct * b) % P for a, b in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk
Ad = [[[A.get((i,j,k), 0) for k in range(5)] for j in range(5)] for i in range(5)]
hist = {}
for lead in range(5):                       # projective points: first nonzero coordinate equal to 1
    for tail in itertools.product(range(P), repeat=4 - lead):
        x = [0] * lead + [1] + list(tail)
        Mx = [[sum(x[i] * Ad[i][j][k] for i in range(lead, 5)) % P for k in range(5)] for j in range(5)]
        r_ = rank_mod(Mx); hist[r_] = hist.get(r_, 0) + 1
total = P ** 5 + sum((P - 1) * cnt * P ** (5 - r_) for r_, cnt in hist.items())
print("T4 A over F_17: projective rank histogram of M(x):", dict(sorted(hist.items())),
      "; analytic rank = %.4f" % (10 - math.log(total) / math.log(P)))
