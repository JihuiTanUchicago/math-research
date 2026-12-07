# One-gate step of C1306: g = [Phi_1 >= r_1] AND [Phi_2 >= r_2], Phi_i(U) = |E(U cap P_i)| (pairs, t = 2), U subset of K, |K| = k.
# Threshold distances r_i = theta_i - D_i with D_1 = A + C, D_2 = B + C, A ~ Bin(NA,1/2), B ~ Bin(NB,1/2), C ~ Bin(NC,1/2) independent
# (pairs of E(S_1) only / E(S_2) only / both, outside K). Exact signed tail sum_r w(r) Tail_{v0}(g_r) in integer arithmetic.
import itertools, math, sys
from fractions import Fraction
k=8; v0=int(sys.argv[1]) if len(sys.argv)>1 else 5
K=range(k); P1=set(range(0,7)); P2=set(range(1,8))
masks=range(1<<k)
def phi(P,U): s=[i for i in P if U>>i&1]; return len(s)*(len(s)-1)//2
F1=[phi(P1,U) for U in masks]; F2=[phi(P2,U) for U in masks]; R1=max(F1); R2=max(F2)
pc=[bin(U).count('1') for U in masks]
def tail(G):
    G=list(G)
    for i in range(k):
        for U in masks:
            if U>>i&1: G[U]-=G[U^(1<<i)]
    return sum(G[U] for U in masks if pc[U]>=v0)
T=[[tail([int(F1[U]>=a and F2[U]>=b) for U in masks]) for b in range(R2+2)] for a in range(R1+2)]
absT=[[abs(T[a][b]) for b in range(R2+2)] for a in range(R1+2)]
def binom(Nn): return [math.comb(Nn,i) for i in range(Nn+1)], 2**Nn
def run(NA,NB,NC,c0=0):
    bA,dA=binom(NA); bB,dB=binom(NB); bC,dC=binom(NC)
    th1=(NA+NC)//2+R1//2; th2=(NB+NC)//2+R2//2+c0   # distances centred in the active window
    num=0; absnum=0
    for a in range(NA+1):
        for c in range(NC+1):
            r1=th1-a-c
            if not 1<=r1<=R1: continue
            for b in range(NB+1):
                r2=th2-b-c
                if not 1<=r2<=R2: continue
                wt=bA[a]*bB[b]*bC[c]; num+=wt*T[r1][r2]; absnum+=wt*absT[r1][r2]
    d=dA*dB*dC; return Fraction(num,d), Fraction(absnum,d)
print(f"k={k} v0={v0} P1={sorted(P1)} P2={sorted(P2)}")
for M in [64,256,1024]:
    s,ab=run(M,M,M); sig=math.sqrt(M)/2
    print(f"generic  NA=NB=NC={M}: signed={float(s):.3e} abs={float(ab):.3e} ratio={float(s/ab):.3e} signed*sig^2={float(s)*sig**2:.3e}")
for M in [64,256,1024,4096]:
    s,ab=run(0,0,M); sig=math.sqrt(M)/2
    print(f"locked   NA=NB=0,NC={M}: signed={float(s):.3e} abs={float(ab):.3e} ratio={float(s/ab):.3e} signed*sig={float(s)*sig:.3e}")
for M in [256,1024,4096]:
    s,ab=run(4,4,M); sig=math.sqrt(M)/2
    print(f"near-lock NA=NB=4,NC={M}: signed={float(s):.3e} abs={float(ab):.3e} ratio={float(s/ab):.3e} signed*sig={float(s)*sig:.3e}")
