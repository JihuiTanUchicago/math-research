#!/usr/bin/env python3
"""Second AI audit, run 45: 03 sec 2, last paragraph. Template F=y0 z0, G=y0 z1+z0 w1 (t=1), rows 0,1.
Fibers {(u,v): Tr(uG+vF)=T_a} have size 16; for all 16^2 choices the x0x1-coefficient
D=Tr(u_0 v_1+u_1 v_0) is nonzero modulo span(Tr F, Tr G)."""
import itertools
from audit_r034_gen_02_03_04 import mk, mul, Trow
def run(p,lam):
    X,Y,Z,W=mk(p)
    def tr(P):
        r=set()
        for m in P:
            for b in range(p):
                mm=0
                for i in range(p,4*p):
                    if m>>i&1:
                        g=i//p; l=(i%p+(b if g<3 else lam*b))%p; mm|=1<<(g*p+l)
                r^={mm}
        return r
    F={Y(0)|Z(0)}; G={Y(0)|Z(1),Z(0)|W(1)}
    vars_=[1<<i for i in range(p,4*p)]
    gens=[(('u',m),tr(mul({m},G))) for m in vars_]+[(('v',m),tr(mul({m},F))) for m in vars_]
    idx={}
    def vec(S):
        v=0
        for m in S:
            idx.setdefault(m,len(idx)); v|=1<<idx[m]
        return v
    piv={}; ker=[]
    for i,(_,S) in enumerate(gens):
        v=vec(S); c=1<<i
        while v:
            h=v.bit_length()-1
            if h not in piv: piv[h]=(v,c); break
            v^=piv[h][0]; c^=piv[h][1]
        else: ker.append(c)
    def solve(S):
        v=vec(S); c=0
        while v:
            h=v.bit_length()-1; v^=piv[h][0]; c^=piv[h][1]
        return c
    def uv(c):
        u=set(); v=set()
        for i in range(len(gens)):
            if c>>i&1: (u if gens[i][0][0]=='u' else v).add(gens[i][0][1])
        return u,v
    s0=solve(Trow(p,lam,0)); s1=solve(Trow(p,lam,1))
    def fib(s):
        out=[]
        for bits in itertools.product((0,1),repeat=len(ker)):
            c=s
            for k,e in zip(ker,bits):
                if e: c^=k
            out.append(c)
        return out
    f0,f1=fib(s0),fib(s1)
    trF,trG=tr(F),tr(G); mods=[set(),trF,trG,trF^trG]
    bad=0
    for c0 in f0:
        u0,v0=uv(c0)
        for c1 in f1:
            u1,v1=uv(c1)
            D=tr(mul(u0,v1)^mul(u1,v0))
            if D in mods: bad+=1
    return len(ker),len(f0)*len(f1),bad
for p in (5,7,11):
    for lam in range(2,p):
        print("p=%d lambda=%d: kernel dim %d, %d choices, zero-correction (mod Tr F, Tr G) choices: %d"%((p,lam)+run(p,lam)))
