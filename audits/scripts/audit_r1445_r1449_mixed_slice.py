#!/usr/bin/env python3
# Second AI audit, run 109, second unit: Sections 306 to 310 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
# (R488 MIXED-RATIO, R489 MIXED-OVERLAP, R490 CORE-COND, R491 MIXED-JANSON, R492 PER-GATE-CAP). Standard library only.
import itertools, random, math
from fractions import Fraction as Fr
from math import comb, exp, log, sqrt
def ff(x,a):
    r=1
    for i in range(a): r*=(x-i)
    return r

print("A. R488 (i): closed forms against brute force (n = 6, k = 3, m = 5)")
n,k,m=6,3,5; V=range(n); E=list(itertools.combinations(V,2)); M=len(E); K2=comb(k,2)
Ks=[frozenset(itertools.combinations(K,2)) for K in itertools.combinations(V,k)]
Xs=[frozenset(c) for c in itertools.combinations(E,m)]
def PX(F,N): return Fr(sum(1 for g in Xs if F<=g and not (N&g)),len(Xs))
def PY(F,N):
    tot=Fr(0)
    for EK in Ks:
        rest=[e for e in E if e not in EK]; c=0; t=0
        for add in itertools.combinations(rest,m-K2):
            g=EK|frozenset(add); t+=1
            if F<=g and not (N&g): c+=1
        tot+=Fr(c,t)
    return tot/len(Ks)
def PXf(f,nu): return Fr(ff(m,f)*ff(M-m,nu),ff(M,f+nu))
def PYf(F,N):
    tot=Fr(0)
    for EK in Ks:
        if N&EK: continue
        f1=len(F-EK); tot+=Fr(ff(m-K2,f1)*ff(M-m,len(N)),ff(M-K2,f1+len(N)))
    return tot/len(Ks)
random.seed(3); bad=0
for t in range(40):
    F=frozenset(random.sample(E,random.randint(0,3))); N=frozenset(random.sample([e for e in E if e not in F],random.randint(0,4)))
    if PX(F,N)!=PXf(len(F),len(N)) or PY(F,N)!=PYf(F,N): bad+=1
print(" 40 random (F, N): mismatches",bad)

print("B. R488 (ii): R(F,N) <= R(F,empty) exp(nu K2/(M - f - K2)) ?  F empty, N = all pairs not inside a w-set W")
def Rempty(n,k,w):
    M=comb(n,2); K2=comb(k,2); nu=M-comb(w,2)
    R=Fr(comb(w,k),comb(n,k))*Fr(ff(M,nu),ff(M-K2,nu))
    return nu,float(R),exp(nu*K2/(M-K2)),exp(nu*K2/(M-K2-nu+1)) if M-K2-nu+1>0 else float('inf')
for (n_,k_,w_) in ((6,3,3),(6,3,4),(12,4,6),(12,4,8),(12,4,10),(14,5,7)):
    nu,R,b,b2=Rempty(n_,k_,w_)
    print("  n=%d k=%d w=%d nu=%d: R=%.4g  stated bound=%.4g %s | corrected bound exp(nu K2/(M-f-K2-nu+1))=%.4g %s"%(n_,k_,w_,nu,R,b,"VIOLATED" if R>b else "ok",b2,"ok" if R<=b2 else "VIOLATED"))
# brute-force confirmation of the first row: g = 'X is the triangle on W' at m = 3
n,k,m=6,3,3; E=list(itertools.combinations(range(6),2)); W=frozenset(itertools.combinations((0,1,2),2))
print("  brute force n=6,k=3,m=3,N=complement of a triangle: P_X=1/%d, P_Y=1/%d, R=%.2f, stated bound exp(12*3/12)=%.2f"%(comb(15,3),comb(6,3),comb(15,3)/comb(6,3),exp(3)))
print("  per-K factor [M-f]_nu/[M-f-K2]_nu against ((M-f)/(M-f-K2))^nu at n=12,k=4,f=0:")
M=66;K2=6
for nu in (1,5,20,40):
    print("   nu=%d: exact %.4f  ((M)/(M-K2))^nu %.4f"%(nu,ff(M,nu)/ff(M-K2,nu),(M/(M-K2))**nu))
print("  global certificate (v) at p=e^-2: log R_max ~ (2 - k/(K2)) K2 > (1-p) K2 = exponent of (ii) at nu = M - m")

print("C. R489 (iv): is the planted/null ratio of a clique piece at most N*_u ?  n=12,k=4,m=20, F a triangle, N empty")
n,k,m=12,4,20; M=comb(n,2); K2=comb(k,2)
PXt=Fr(ff(m,3),ff(M,3)); tot=Fr(0)
for j in range(0,4):   # j = |K cap V(F)|
    cnt=comb(3,j)*comb(n-3,k-j); f1=3-comb(j,2)
    tot+=cnt*Fr(ff(m-K2,f1),ff(M-K2,f1))
PYt=tot/comb(n,k)
p=m/M
print("  R(F,empty)=%.4f ; N*_3 = [k]_3/([n]_3 p^3) = %.4f (p = m/M) ; slice form P_K[V(F) in K]/P_X[F] = %.4f ; R - 1 = %.4f"%(float(PYt/PXt),ff(k,3)/(ff(n,3)*p**3),float(Fr(ff(k,3),ff(n,3))/PXt),float(PYt/PXt)-1))

print("D. R490 (ii): C_X for two disjoint triangles sharing all s non-edges, n=200, p=e^-2 (exact slice formula of R489 (i))")
n=200; M=comb(n,2); m=int(exp(-2)*M)
def lff(x,a): return math.lgamma(x+1)-math.lgamma(x-a+1)
for s in (0,10,50,200,1000):
    lc=lff(m,6)+lff(M-m,s)+2*lff(M,3+s)-lff(M,6+s)-2*lff(m,3)-2*lff(M-m,s)
    M2=M-s
    lcc=lff(m,6)+2*lff(M2,3)-lff(M2,6)-2*lff(m,3)
    print("  s=%d: C_X=%.3g  ((1-p)^-s=%.3g)  after conditioning on the core: %.5f"%(s,exp(lc),(1-m/M)**(-s),exp(lcc)))

print("E. R491 (i): P[no B_i] <= exp(-mu + Delta/(1-mu)) in the product space, incompatible meeting pairs included (exact, 10 pairs)")
random.seed(5); worst=0; tests=0; npairs=10
for trial in range(3000):
    p=random.choice((exp(-2),0.3,0.5)); S=random.randint(2,7); fam=[]
    for i in range(S):
        sz=random.randint(2,5); pr=random.sample(range(npairs),sz); f=random.randint(0,sz)
        fam.append((frozenset(pr[:f]),frozenset(pr[f:])))
    def P(F,N): return p**len(F)*(1-p)**len(N)
    mu=sum(P(F,N) for F,N in fam)
    if mu>=0.9: continue
    Delta=0
    for i in range(S):
        for j in range(i+1,S):
            Fi,Ni=fam[i];Fj,Nj=fam[j]
            if (Fi|Ni)&(Fj|Nj) and not (Fi&Nj) and not (Fj&Ni): Delta+=P(Fi|Fj,Ni|Nj)
    none=0.0
    for x in range(1<<npairs):
        ok=True
        for F,N in fam:
            if all(x>>e&1 for e in F) and not any(x>>e&1 for e in N): ok=False;break
        if ok:
            w=bin(x).count("1"); none+=p**w*(1-p)**(npairs-w)
    b=exp(-mu+Delta/(1-mu)); tests+=1; worst=max(worst,none/b)
    assert none<=b*(1+1e-12)
print("  %d families, no violation, max P[none]/bound = %.4f"%(tests,worst))
p=exp(-2)
print(" (v) near-duplicate family: Delta over i<j gives Lambda = (S-1)(1-p)^2/2:",[round((S-1)*(1-p)**2/2,2) for S in (10,100,1000)],"; the section's values are (S-1)(1-p)^2:",[round((S-1)*(1-p)**2,1) for S in (10,100,1000)])

print("F. R492 (i): exact mean shift of the triangle count on the slice and delta")
for n in (10**3,10**6,10**12):
    k=int(round(log(n))); M=n*(n-1)//2; p=exp(-2); m=int(p*M); K2=k*(k-1)//2
    q=lambda j: float(Fr(ff(m-K2,j),ff(M-K2,j)))
    EX=Fr(comb(n,3)*ff(m,3),ff(M,3))
    # exact rational arithmetic for the difference
    EY=comb(k,3)+Fr(K2*(n-k)*ff(m-K2,2),ff(M-K2,2))+Fr((k*comb(n-k,2)+comb(n-k,3))*ff(m-K2,3),ff(M-K2,3))
    shift=float(EY-EX); pred=comb(k,3)*(1-p**3)
    var_up=comb(n,3)*p**3*(1-p**3); var_h=comb(n,3)*p**3*(1-p)**2*(1+2*p)
    print("  n=%g k=%d: exact shift %.3f, C(k,3)(1-p^3) = %.3f; delta (section) = %.2e = n^%.2f; with the Hoeffding slice variance C(n,3)p^3(1-p)^2(1+2p): %.2e"%(n,k,shift,pred,pred/sqrt(var_up),log(pred/sqrt(var_up))/log(n),shift/sqrt(var_h)))
# exact slice variance of T at small n by enumeration, against the two expressions
n=6; E=list(itertools.combinations(range(n),2)); M=15
tri=[frozenset(itertools.combinations(t,2)) for t in itertools.combinations(range(n),3)]
for m in (5,7,9):
    vals=[sum(1 for t in tri if t<=frozenset(g)) for g in itertools.combinations(E,m)]
    mean=sum(vals)/len(vals); var=sum((v-mean)**2 for v in vals)/len(vals); p=m/M
    print("  n=6 m=%d: exact slice Var T = %.4f ; C(n,3)p^3(1-p^3) = %.4f ; G(n,p) Var = %.4f"%(m,var,20*p**3*(1-p**3),20*p**3*(1-p**3)+20*9*(p**5-p**6)))
