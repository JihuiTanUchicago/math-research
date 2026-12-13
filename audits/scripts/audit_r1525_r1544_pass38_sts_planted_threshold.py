#!/usr/bin/env python3
"""Audit run 201 (pass 38). Explicit size of the planted corollary of Theorem STS-BIAS (R572, Section 394.3 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md):
  E_K |bias (P_m)_K|^2 <= (1-s)^(-C) [ (1-s)^(D_r - 1) + (1-pi_0)^(-(1+C)/2) (1 - s + s (1-pi_0)^(2^(-r-1)))^N ],
C = C(k,2), N = 2^m - 1, D_r = sum_(i <= r) C(m, i), minimized over r, in logarithms.
Prints the null bound (C = 0; compare the table of 394.4), the first m from which the planted bound is < 1 for
C = N^e, the list of smaller m where it is < 1 (expected: none), and sample values.  Standard library only."""
import math
p=math.exp(-2); s=2*p*(1-p); ps=p*p/(p*p+(1-p)**2); pi0=2*ps*(1-ps)
l1s=-math.log(1-s); lpi=-math.log(1-pi0)
def lse(a,b):
    m=max(a,b); return m+math.log(math.exp(a-m)+math.exp(b-m))
def lnC(n,k): return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
def best(m,C):
    # ln of bracket: (1-s)^(D_r-1) + (1-pi0)^(-(1+C)/2) (1-s+s(1-pi0)^(2^(-r-1)))^N ; plus C*l1s outside
    N=2.0**m-1; bestv=None
    lD=None
    for r in range(1,m):
        t=lnC(m,r); lD = t if lD is None else lse(lD,t)
        if r==1: lD=lse(lD,0.0)  # i = 0 term
        D=math.exp(lD) if lD<700 else float('inf')
        t1=-(D-1)*l1s
        x=2.0**(-r-1)
        t2=(1+C)/2*lpi + N*math.log1p(-s*(-math.expm1(-lpi*x)))
        v=C*l1s+lse(t1,t2)
        if bestv is None or v<bestv[0]: bestv=(v,r)
    return bestv
print("s=%.6f pi0=%.6f -ln(1-s)=%.4f -ln(1-pi0)=%.5f"%(s,pi0,l1s,lpi))
for m in (10,12,16,20,24,30,40): print("null m=%d: ln bound=%.4g r=%d"%((m,)+best(m,0)))
for e in (0.76,0.75,0.7,0.6,0.5):
    first=None; early=[]
    for m in range(4,1000):
        N=2.0**m-1; v,r=best(m,N**e)
        if v<0:
            # require it to stay negative for the next 20 m
            if all(best(mm,(2.0**mm-1)**e)[0]<0 for mm in range(m,min(m+40,1000))): first=(m,v,r); break
            early.append(m)
    print("C(k,2)=N^%.2f: planted bound <1 first (and for the next 40 m) at m=%s; smaller m with bound < 1: %s"%(e,first,early))
for e in (0.76,0.7):
    for m in (50,100,200,400,800):
        N=2.0**m-1; v,r=best(m,N**e); print("  e=%.2f m=%d: ln planted bound=%.4g, ln null=%.4g, loss=%.4g"%(e,m,v,best(m,0)[0],N**e*l1s))
