#!/usr/bin/env python3
"""Second AI audit, item 24c-5 (part 2): the hand part of LB23 (exceptional
plane J0 = span(f_0, f_1)) and LB24 of
proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md.  Standard library only; written
without reading phase_c6_*.py or pilot.py.
Elements of the exterior algebra over F_2 = sets of variable bitmasks.
Variables: x0 x1 x2 y0 y1 y2 z0 z1 z2 w0 w1 w2 = bits 0..11."""
import itertools
N = ["x0","x1","x2","y0","y1","y2","z0","z1","z2","w0","w1","w2"]
PAIRS = [(1<<i)|(1<<j) for i in range(12) for j in range(i+1,12)]
MASKS = [13918220, 818701580, 35184506306580, 9077567999967512, 2199291691032,
         2305843558969770508, 9126805516, 576460769483818004]
f = [frozenset(PAIRS[k] for k in range(66) if m>>k&1) for m in MASKS]
def mul(a,b):
    r=set()
    for s in a:
        for t in b:
            if not s&t: r ^= {s|t}
    return frozenset(r)
def show(a): return " + ".join("".join(N[i] for i in range(12) if m>>i&1) for m in sorted(a)) or "0"
Q = frozenset((1<<a)|(1<<(3+b))|(1<<(6+(a+b)%3))|(1<<(9+(a+2*b)%3)) for a in range(3) for b in range(3))
def subst(a, lin):
    """lin: dict variable index -> set of variable indices (image linear form); others fixed"""
    r=set()
    for m in a:
        t={0}
        for i in range(12):
            if m>>i&1:
                img=lin.get(i,{i}); t2=set()
                for s in t:
                    for j in img:
                        if not s>>j&1: t2 ^= {s|(1<<j)}
                t=t2
        r ^= t
    return frozenset(r)
# --- LB23, exceptional plane
xg = 0b111
print("f0, f1 only x-cross terms:", all(bin(m&xg).count("1")==1 for m in f[0]|f[1]))
kill = {1:set(), 2:set()}
A1, B1, Q1 = subst(f[0],kill), subst(f[1],kill), subst(Q,kill)
print("A' =", show(A1)); print("B' =", show(B1)); print("Q' =", show(Q1)); print("A'B' =", show(mul(A1,B1)))
q2 = dict(kill); q2[4]={3}; q2[11]={9}      # y1 -> y0, w2 -> w0
A2, B2, Q2 = subst(f[0],q2), subst(f[1],q2), subst(Q,q2)
print("A'' =", show(A2), "; B'' =", show(B2)); print("Q'' =", show(Q2))
T2 = frozenset(m & ~1 for m in Q2); assert all(m&1 for m in Q2)
def gamma(T, j):
    r=set()
    for c in itertools.combinations(sorted(T), j):
        u=0; ok=True
        for m in c:
            if u&m: ok=False; break
            u|=m
        if ok: r ^= {u}
    return frozenset(r)
print("gamma_2 of the cubic of Q'' =", show(gamma(T2,2)))
T1 = frozenset(m & ~1 for m in Q1); print("gamma_3 of the cubic of Q' =", show(gamma(T1,3)))
# --- LB24: all 28 projections
good=[]
for g in range(4):
    for c in range(1,8):
        keep = min(i for i in range(3) if c>>i&1)
        lin = {3*g+i: ({3*g+keep} if c>>i&1 else set()) for i in range(3)}
        Qp = subst(Q, lin); z = 1<<(3*g+keep)
        assert all(m&z for m in Qp)
        T = frozenset(m & ~z for m in Qp)
        g3 = gamma(T,3)
        odd = bin(c).count("1")%2==1
        assert (len(g3)==1) == odd and (len(g3)==0) == (not odd), (g,c,g3)
        if odd: good.append((g,c,lin))
print("projections with gamma_3 = top monomial:", len(good), "of 28; exactly those with wt(c) odd: True")
killed={}
for a in range(1,256):
    e=frozenset()
    for i in range(8):
        if a>>i&1: e ^= f[i]
    for (g,c,lin) in good:
        if not subst(e,lin): killed.setdefault(a,[]).append((g,c))
print("nonzero elements of U killed by one of the 16 projections:", killed)
