# Second AI audit, run 212 (second unit): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 27.1 (recalled statements).
# Normal forms B(e_i,e_i) = e_i over F2.  Checked: N_1 <= d + 1 (t = 1); I = #{x : M_x invertible} is odd, hence
# N_(d-1) <= 2^d - 1 (t = d - 1); |Z| = sum_x 2^(d - rank M_x) is odd; residues of |Z| mod 4 at d = 3 (R754: 224, 288);
# rank dominance N_t <= sum_(j<=t) C(d,j) for every t.  d = 3 exhaustive, d = 4, 5, 6 random with several densities.
import random
from math import comb
random.seed(27212)
def rank(vs):
    piv={}; k=0
    for v in vs:
        while v:
            h=v.bit_length()
            if h not in piv: piv[h]=v; k+=1; break
            v^=piv[h]
    return k
def ranks(d,bee):
    out=[]
    for x in range(1<<d):
        col=[]
        for j in range(d):
            s=0
            for i in range(d):
                if x>>i&1: s^=bee[i][j]
            col.append(s)
        out.append(rank(col))
    return out
def check(d,bee,st):
    r=ranks(d,bee); st['forms']+=1
    N=[sum(1 for v in r if v<=t) for t in range(d+1)]
    if N[1]>d+1: st['t1']+=1
    I=sum(1 for v in r if v==d)
    if I%2==0: st['Ieven']+=1
    Z=sum(1<<(d-v) for v in r)
    if Z%2==0: st['Zeven']+=1
    if Z>3**d: st['diag']+=1
    if any(N[t]>sum(comb(d,j) for j in range(t+1)) for t in range(d+1)): st['dom']+=1
    if N[1]==d+1: st['eq1']+=1
    return Z
d=3; st=dict(forms=0,t1=0,Ieven=0,Zeven=0,dom=0,eq1=0,diag=0); res={}
for code in range(512):
    bee=[[0]*3 for _ in range(3)]; c=code
    for i in range(3):
        bee[i][i]=1<<i
        for j in range(i+1,3): bee[i][j]=bee[j][i]=c&7; c>>=3
    Z=check(3,bee,st); res[Z%4]=res.get(Z%4,0)+1
print('d = 3 exhaustive:',st,'|Z| mod 4:',sorted(res.items()))
for d,p,F in ((4,0.5,4000),(4,0.15,4000),(5,0.5,1500),(5,0.1,3000),(6,0.5,400),(6,0.08,1200)):
    st=dict(forms=0,t1=0,Ieven=0,Zeven=0,dom=0,eq1=0,diag=0)
    for _ in range(F):
        bee=[[0]*d for _ in range(d)]
        for i in range(d):
            bee[i][i]=1<<i
            for j in range(i+1,d):
                w=0
                for k in range(d):
                    if random.random()<p: w|=1<<k
                bee[i][j]=bee[j][i]=w
        check(d,bee,st)
    print('d =',d,'density',p,':',st)
