#!/usr/bin/env python3
"""Audit pass 2 of proofs/R007_LINEAR_HARDNESS.md (second AI audit, run 272).

New angle: the ideal I_4(U) of Section 3 is computed EXACTLY (Gaussian
elimination on all products generator x quadratic monomial) for the real
relative construction with s = 2 (one clause), the anchor space Z replaced
by a stand-in Z' of dimension 4 (the ideal-structure claims of Section 3 do
not involve P_i, R_i).  Checked on two one-clause formulas:

 I1  monomial criterion: every element of I_4(U) is supported on the
     pattern monomials (y- or z-anchor pair, two outputs, a listed monomial).
 I2  step 2: the (3 anchor, 1 local x) part of the ideal is zero for x != y,z.
 I3  step 3: the (2 anchor, 2 local, no y, no z) part equals U_0 (x) Lambda^2 Z'.
 I4  step 4 table: membership of y p' q' x, y r s x, z r' s' x, z p q x
     (x any output) and of y r' s' x, z p' q' x, decided exactly.
 I5  step 5: in the algebra on outputs, y, z the (2 outputs, y, z) part of
     the ideal of D is exactly yz D.
 R1  reduced reverse model, exhaustive slice: for all 256 choices
     u_i in <c_i,d_i>, v'_i in <a_i,b_i> (u' = v = 0, alpha = beta = 0) the
     anchor-free difference E lies in the ideal iff sum u_i v'_i in C_0 + D.
 R2  reduced reverse model, sampled: 4000 tuples (u, u', v, v', alpha, beta)
     with arbitrary linear forms in all 24 local variables, obtained by
     perturbing valid tuples in at most 3 coefficients; whenever E lies in
     the ideal, the conclusions of steps 4 and 5 hold.
"""
import itertools, random, sys
random.seed(272)

S = 2
names = []
for i in range(S):
    names += [f"{v}{i}" for v in ("a","b","c","d","p","q","p'","q'","r","s","r'","s'")]
names += ["y", "z"] + [f"Z{j}" for j in range(4)]
ix = {n: k for k, n in enumerate(names)}
NV = len(names)
def m(*vs):
    r = 0
    for v in vs:
        assert not r >> ix[v] & 1
        r |= 1 << ix[v]
    return r
OUT = [m(f"{v}{i}") for i in range(S) for v in "abcd"]
ANCH = [m(f"Z{j}") for j in range(4)]
OUTMASK = sum(OUT); ANCHMASK = sum(ANCH); Y = m("y"); Zv = m("z")
LOCAL = [1 << k for k in range(NV) if not (1 << k) & (ANCHMASK | Y | Zv)]

def mul(A, B):
    out = set()
    for x in A:
        for w in B:
            if not x & w: out ^= {x | w}
    return out

quads = [sum(1 << i for i in c) for c in itertools.combinations(range(NV), 4)]
qi = {q: k for k, q in enumerate(quads)}
pairs = [sum(1 << i for i in c) for c in itertools.combinations(range(NV), 2)]
def vec(E):
    v = 0
    for x in E: v |= 1 << qi[x]
    return v

class Span:
    def __init__(self): self.piv = {}
    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            p = self.piv.get(h)
            if p is None: return v
            v ^= p
        return 0
    def add(self, v):
        v = self.reduce(v)
        if v: self.piv[v.bit_length() - 1] = v
        return bool(v)
    def __contains__(self, v): return self.reduce(v) == 0
    def dim(self): return len(self.piv)

def instance(kind):
    """Section 2 for one clause; matrices M1=(1 al; be w), M2=(1 w; ga 0);
    C_i identified with Mat_2 by rows (a_i,b_i), columns (c_i,d_i)."""
    def E(i, r, c): return m("ab"[r] + str(i), "cd"[c] + str(i))
    if kind == "x1 v x2 v x3":      # al=1+x1, be=1+x2, ga=1+x3
        C0 = {E(0,0,0), E(0,0,1), E(0,1,0), E(1,0,0), E(1,1,0)}
        D = [{E(0,0,1)}, {E(0,1,0)}, {E(1,1,0)}, {E(0,1,1), E(1,0,1)}]
        nsat = 7
    else:                           # "x1 v x1 v x2": al=be=1+x1, ga=1+x2
        C0 = {E(0,0,0), E(0,0,1), E(0,1,0), E(1,0,0), E(1,1,0)}
        D = [{E(0,0,1), E(0,1,0)}, {E(1,1,0)}, {E(0,1,1), E(1,0,1)}]
        nsat = 3
    return C0, D, nsat

def run(kind):
    C0, D, nsat = instance(kind)
    mono = []
    for i in range(S):
        mono += [m(f"p{i}",f"a{i}"), m(f"p{i}",f"b{i}"), m(f"r{i}",f"c{i}"), m(f"r{i}",f"d{i}")]
    U0 = D + [{x} for x in mono]
    extra = [{m("y", f"r'{i}")} for i in range(S)] + [{m("z", f"p'{i}")} for i in range(S)]
    extra += [{Y | a} for a in ANCH] + [{Zv | a} for a in ANCH]
    U = U0 + extra
    ideal = Span()
    for g in U:
        for p in pairs:
            pr = mul(g, {p})
            if pr: ideal.add(vec(pr))
    print(f"[{kind}] dim U = {len(U)}, {NV} variables, dim I_4(U) = {ideal.dim()} of {len(quads)}")
    ok = True
    # I1
    def pattern(q):
        if q & Y and q & ANCHMASK: return True
        if q & Zv and q & ANCHMASK: return True
        if bin(q & OUTMASK).count("1") >= 2: return True
        for x in mono:
            if q & x == x: return True
        for i in range(S):
            if q & m("y", f"r'{i}") == m("y", f"r'{i}"): return True
            if q & m("z", f"p'{i}") == m("z", f"p'{i}"): return True
        return False
    bad = 0
    for q in quads:
        if not pattern(q): bad |= 1 << qi[q]
    i1 = all(not (v & bad) for v in ideal.piv.values())
    # the criterion is stated as necessary only; count pattern monomials outside the ideal
    npat = sum(1 for q in quads if pattern(q)); nin = sum(1 for q in quads if pattern(q) and (1 << qi[q]) in ideal)
    print(f"  I1 criterion (support on pattern monomials): {i1}; pattern monomials {npat}, of which in the ideal {nin}")
    ok &= i1
    # I2: (3 anchor, 1 local x != y,z) part: ideal is multigraded (generators are homogeneous
    # for anchor degree, y degree, z degree and each single local variable? no: D is not
    # homogeneous per variable) -> test by projection of the echelon basis is not valid in
    # general; instead use that the ideal is homogeneous for (anchor deg, y deg, z deg) and
    # compute the component from generator products of that multidegree.
    def comp_span(pred):
        sp = Span()
        for g in U:
            for p in pairs:
                pr = mul(g, {p})
                if pr and all(pred(x) for x in pr): sp.add(vec(pr))
                elif pr: assert not any(pred(x) for x in pr), "not multihomogeneous"
        return sp
    def deg(x): return (bin(x & ANCHMASK).count("1"), 1 if x & Y else 0, 1 if x & Zv else 0)
    sp31 = comp_span(lambda x: deg(x) == (3, 0, 0))
    print(f"  I2 (3 anchor, 1 local not y,z) part of the ideal has dimension {sp31.dim()} (claim 0)")
    ok &= sp31.dim() == 0
    sp22 = comp_span(lambda x: deg(x) == (2, 0, 0))
    ref = Span()
    apairs = [a | b for a, b in itertools.combinations(ANCH, 2)]
    for g in U0:
        for p in apairs: ref.add(vec(mul(g, {p})))
    i3 = sp22.dim() == ref.dim() == len(U0) * len(apairs) and all(v in ref for v in sp22.piv.values())
    print(f"  I3 (2 anchor, 2 local, no y,z) part: dim {sp22.dim()}, U_0 (x) Lambda^2 Z' has dim {ref.dim()}, equal: {i3}")
    ok &= i3
    # I4
    def isin(*vs): return (1 << qi[m(*vs)]) in ideal
    i4 = True
    for i in range(S):
        for xo in [f"{v}{j}" for j in range(S) for v in "abcd"]:
            i4 &= isin("y", f"p'{i}", f"q'{i}", xo) is False
            i4 &= isin("y", f"r{i}", f"s{i}", xo) == (xo in (f"c{i}", f"d{i}"))
            i4 &= isin("z", f"r'{i}", f"s'{i}", xo) is False
            i4 &= isin("z", f"p{i}", f"q{i}", xo) == (xo in (f"a{i}", f"b{i}"))
            i4 &= isin("y", f"r'{i}", f"s'{i}", xo) and isin("z", f"p'{i}", f"q'{i}", xo)
    print(f"  I4 table of step 4, all {S*4*S} (block, output) pairs, exact membership as claimed: {i4}")
    ok &= i4
    # I5: ideal of D in the algebra on outputs, y, z
    keep = OUTMASK | Y | Zv
    sub = Span(); cnt = Span()
    opairs = [p for p in pairs if p & ~keep == 0]
    for g in D:
        for p in opairs:
            pr = mul(g, {p})
            if pr and all(x & Y and x & Zv for x in pr): sub.add(vec(pr))
            elif pr: assert not any(x & Y and x & Zv for x in pr)
    for g in D: cnt.add(vec(mul(g, {Y | Zv})))
    i5 = sub.dim() == cnt.dim() == len(D) and all(v in cnt for v in sub.piv.values())
    print(f"  I5 (2 outputs, y, z) part of the ideal of D: dim {sub.dim()}, yz D has dim {cnt.dim()}, equal: {i5}")
    ok &= i5
    # reduced reverse model
    A = [{m(f"p{i}",f"q{i}"), m(f"p'{i}",f"q'{i}")} for i in range(S)]
    B = [{m(f"r{i}",f"s{i}"), m(f"r'{i}",f"s'{i}")} for i in range(S)]
    Dspan = Span()
    pidx = {p: k for k, p in enumerate(pairs)}
    def v2(E):
        v = 0
        for x in E: v |= 1 << pidx[x]
        return v
    for g in D: Dspan.add(v2(g))
    def diffE(u, u1, v, v1, al, be):
        """anchor-free part of Q_* + sum F_i G_i, F_i = A_i + y u_i + z u'_i + al yz, G_i likewise"""
        E = mul({Y | Zv}, C0)
        for i in range(S):
            F = set(A[i]) ^ mul({Y}, u[i]) ^ mul({Zv}, u1[i]) ^ ({Y | Zv} if al[i] else set())
            G = set(B[i]) ^ mul({Y}, v[i]) ^ mul({Zv}, v1[i]) ^ ({Y | Zv} if be[i] else set())
            E ^= mul(F, G) ^ mul(A[i], B[i])
        return E
    def conclusions(u, u1, v, v1):
        tot = set(C0)
        for i in range(S):
            if any(x & OUTMASK for x in v[i]) or any(x & OUTMASK for x in u1[i]): return False
            uo = {x for x in u[i] if x & OUTMASK}; vo = {x for x in v1[i] if x & OUTMASK}
            if not uo <= {m(f"c{i}"), m(f"d{i}")}: return False
            if not vo <= {m(f"a{i}"), m(f"b{i}")}: return False
            tot ^= mul(uo, vo)
        return v2(tot) in Dspan
    def subsets(xs):
        for r in range(len(xs) + 1):
            for c in itertools.combinations(xs, r): yield set(c)
    valid = []; r1 = True; nin = 0
    cd = [list(subsets([m(f"c{i}"), m(f"d{i}")])) for i in range(S)]
    ab = [list(subsets([m(f"a{i}"), m(f"b{i}")])) for i in range(S)]
    empty = [set() for _ in range(S)]
    for u in itertools.product(*cd):
        for v1 in itertools.product(*ab):
            E = diffE(u, empty, empty, v1, [0]*S, [0]*S)
            inI = vec(E) in ideal
            tot = set(C0)
            for i in range(S): tot ^= mul(u[i], v1[i])
            inA = v2(tot) in Dspan
            r1 &= inI == inA
            if inI: nin += 1; valid.append((u, v1))
    print(f"  R1 exhaustive slice: 256 tuples, membership in the ideal iff sum u_i v'_i in C_0 + D: {r1}; "
          f"{nin} tuples in the ideal (satisfying assignments of the clause: {nsat})")
    ok &= r1 and nin > 0
    inside = 0; r2 = True; trials = 4000
    for _ in range(trials):
        u0, v10 = random.choice(valid)
        forms = [[set(x) for x in u0], [set() for _ in range(S)], [set() for _ in range(S)], [set(x) for x in v10]]
        # guard parts that keep the tuple valid are possible; perturb up to 3 coefficients anywhere
        al = [0]*S; be = [0]*S
        for _ in range(random.randint(0, 3)):
            w = random.randrange(10)
            if w == 0: al[random.randrange(S)] ^= 1
            elif w == 1: be[random.randrange(S)] ^= 1
            else: forms[random.randrange(4)][random.randrange(S)] ^= {random.choice(LOCAL)}
        E = diffE(forms[0], forms[1], forms[2], forms[3], al, be)
        if vec(E) in ideal:
            inside += 1
            r2 &= conclusions(forms[0], forms[1], forms[2], forms[3])
    print(f"  R2 sampled general tuples: {trials} trials, {inside} with E in the ideal, conclusions of steps 4, 5 hold in all of them: {r2}")
    ok &= r2 and inside > 0
    return ok

if __name__ == "__main__":
    res = [run("x1 v x2 v x3"), run("x1 v x1 v x2")]
    print("ALL OK" if all(res) else "FAILURE"); sys.exit(0 if all(res) else 1)
