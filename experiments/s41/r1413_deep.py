# Round 1413: deep layered shared circuits. Leaves: l-clique ORs over random m-sets (pool NL).
# Then P pairs of levels: AND level (each gate = AND of 2 random gates of the previous pool, pool size W),
# OR level (each gate = OR of T random gates of the previous pool, pool size W). Output = OR of the last pool.
# Measured: beta, adv, small (some single switching leaf, flipped alone, turns the output on), per OR level
# nu_i = E[# on children | gate on] (averaged over gates), and B = 2^A rho* ln(1/beta) prod nu_i.
import random, itertools, sys
from math import comb, log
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
    def ev(L):
        cur=L; allv=[]
        for typ,g in levels:
            nxt=[all(cur[c] for c in ch) if typ=='AND' else any(cur[c] for c in ch) for ch in g]
            allv.append((cur,nxt)); cur=nxt
        return any(cur),allv
    offX=sw=small=0; fon=fsw=0; nuacc=[[0,0] for _ in range(P)]
    pivc=[0]*NL; swc=[0]*NL; onpiv=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        LX=[fval(U,l,adj) for U in leaves]; LY=[fval(U,l,Y) for U in leaves]
        fon+=sum(LX); fsw+=sum(1 for a,b in zip(LX,LY) if b and not a)
        oX,allv=ev(LX); oY,_=ev(LY)
        for i in range(NL):
            if LY[i] and not LX[i]: swc[i]+=1
            L1=LX[:]; L1[i]=True; L0=LX[:]; L0[i]=False
            if ev(L1)[0] and not ev(L0)[0]:
                pivc[i]+=1; onpiv+=LX[i]
        for i in range(P):
            cur,nxt=allv[2*i+1]; ch=levels[2*i+1][1]
            for gi,c in enumerate(ch):
                if nxt[gi]: nuacc[i][0]+=sum(cur[x] for x in c); nuacc[i][1]+=1
        offX+= not oX
        if oY and not oX:
            sw+=1
            for i in [i for i in range(NL) if LY[i] and not LX[i]]:
                L=LX[:]; L[i]=True
                if ev(L)[0]: small+=1; break
    beta=offX/samples; rho=(fsw/(NL*samples))/max(fon/(NL*samples),1e-9)
    nus=[a/max(b,1) for a,b in nuacc]; prod=1
    for v in nus: prod*=v
    B=2**P*rho*prod*log(1/max(beta,1e-9))
    B2=sum((swc[i]/samples)*(pivc[i]/samples) for i in range(NL))
    return beta,sw/samples,small/samples,rho,nus,prod,B,B2,onpiv/samples
print("n k P(depth=2P+1) beta adv small rho* nu_per_OR_level prod_nu bound ratio")
for n,k,T in [(24,5,3),(32,5,3),(32,6,3)]:
    for P in (1,2,3,4):
        beta,adv,s,rho,nus,prod,B,B2,op=run(n,k,3,P,40,30,T,400)
        print(f"{n} {k} {P} {beta:.3f} {adv:.3f} {s:.3f} {rho:.3f} {[round(v,2) for v in nus]} {prod:.2f} {B:.3f} {s/max(B,1e-9):.2f} | INF bound {B2:.3f} ratio {s/max(B2,1e-9):.2f} E#on-piv {op:.2f} rho*E#on-piv {rho*op:.3f}")
        sys.stdout.flush()
