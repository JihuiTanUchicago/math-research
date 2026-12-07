# Round 1415: leaf-level pivotal expansion in the layered circuits of r1413.
# For X with C(X) = 0: N_t = number of minimal jointly pivotal t-sets A of off leaves
# (C(X with A on) = 1, no proper subset suffices), t = 1, 2, 3.
# Term_t = E[ sum_A prod_(ell in A) r_ell ], r_ell = P[ell switches | ell off] (estimated per leaf).
# Measured: P[output switches with minimal switching-leaf set of size t].
import random, itertools, sys
from math import comb
sys.path.insert(0,'experiments/s41')
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def fval(U,l,adj): return any(isclq(T,adj) for T in itertools.combinations(U,l))
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def run(n,k,l,P,NL,W,T,samples,seed=43,target=0.5):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and m+1<=n//2: m+=1
    leaves=[rnd.sample(range(n),m) for _ in range(NL)]
    levels=[]; prev=NL
    for _ in range(P):
        levels.append(('AND',[rnd.sample(range(prev),2) for _ in range(W)])); prev=W
        levels.append(('OR',[rnd.sample(range(prev),T) for _ in range(W)])); prev=W
    def C(L):
        cur=L
        for typ,g in levels:
            cur=[all(cur[c] for c in ch) if typ=='AND' else any(cur[c] for c in ch) for ch in g]
        return any(cur)
    # pass 1: per-leaf switch-given-off rates
    off=[0]*NL; swc=[0]*NL; data=[]
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        LX=[fval(U,l,adj) for U in leaves]; LY=[fval(U,l,Y) for U in leaves]
        for i in range(NL):
            if not LX[i]:
                off[i]+=1; swc[i]+=LY[i]
        data.append((LX,LY))
    r=[swc[i]/max(off[i],1) for i in range(NL)]
    N=[0,0,0,0]; term=[0.0]*4; meas=[0]*5; zero=0
    for LX,LY in data:
        if C(LX): continue
        zero+=1
        offl=[i for i in range(NL) if not LX[i]]
        piv1=set()
        for i in offl:
            L=LX[:]; L[i]=True
            if C(L): piv1.add(i); N[1]+=1; term[1]+=r[i]
        piv2=set()
        for a,b in itertools.combinations([i for i in offl if i not in piv1],2):
            L=LX[:]; L[a]=L[b]=True
            if C(L): piv2.add((a,b)); N[2]+=1; term[2]+=r[a]*r[b]
        rest=[i for i in offl if i not in piv1]
        for a,b,c in itertools.combinations(rest,3):
            if (a,b) in piv2 or (a,c) in piv2 or (b,c) in piv2: continue
            L=LX[:]; L[a]=L[b]=L[c]=True
            if C(L): N[3]+=1; term[3]+=r[a]*r[b]*r[c]
        if C(LY):
            sw=[i for i in offl if LY[i]]
            t=None
            for tt in (1,2,3):
                for A in itertools.combinations(sw,tt):
                    L=LX[:]
                    for i in A: L[i]=True
                    if C(L): t=tt; break
                if t: break
            meas[t if t else 4]+=1
    S=NL+2*P*W
    return S,zero/samples,[x/samples for x in N],[x/samples for x in term],[x/samples for x in meas]
print("n k P S P[C(X)=0] E[N1] E[N2] E[N3] term1 term2 term3 | meas t=1 t=2 t=3 t>3")
for n,k in [(24,5),(32,5),(32,6)]:
    for P in (1,2,3):
        S,z,N,tm,ms=run(n,k,3,P,30,20,3,150)
        print(f"{n} {k} {P} {S} {z:.2f} {N[1]:.2f} {N[2]:.2f} {N[3]:.2f} {tm[1]:.4f} {tm[2]:.4f} {tm[3]:.4f} | {ms[1]:.4f} {ms[2]:.4f} {ms[3]:.4f} {ms[4]:.4f}")
        sys.stdout.flush()
