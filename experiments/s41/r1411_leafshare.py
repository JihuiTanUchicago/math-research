# Round 1411: leaf sharing. Leaf pool (l-clique ORs over random m-sets, distinct leaves on disjoint vertex
# sets as far as n allows); inner gate = AND of two leaves from the pool (leaf fan-out phi_leaf);
# h = OR of T inner gates; outer AND of two h's; output OR. 'Small' output switch (TWO-OFF sense):
# some single switching leaf, flipped alone from its X value to its Y value, turns the output on.
# Bound: 2 rho* (nu + nu_sh) ln(1/beta)/(1-m), nu, nu_sh measured conditionally on AND_j(X).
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
def run(n,k,l,NL,I,H,T,J,samples,seed=31,target=0.4):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    m=l
    while comb(m+1,l)*p**comb(l,2)<target and m+1<=n//3: m+=1
    leaves=[rnd.sample(range(n),m) for _ in range(NL)]
    inner=[tuple(rnd.sample(range(NL),2)) for _ in range(I)]
    hs=[rnd.sample(range(I),T) for _ in range(H)]
    outs=[tuple(rnd.sample(range(H),2)) for _ in range(J)]
    def evalc(L):
        iv=[L[a] and L[b] for a,b in inner]
        hv=[any(iv[t] for t in h) for h in hs]
        ov=[hv[a] and hv[b] for a,b in outs]
        return iv,hv,ov
    offX=small=large=0; fon=fsw=0; andon=[0]*J; nu_num=nu_den=0; sh_num=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        LX=[fval(U,l,adj) for U in leaves]; LY=[fval(U,l,Y) for U in leaves]
        fon+=sum(LX); fsw+=sum(1 for a,b in zip(LX,LY) if b and not a)
        ivX,hvX,ovX=evalc(LX); _,_,ovY=evalc(LY)
        for j,(a,b) in enumerate(outs):
            if ovX[j]:
                andon[j]+=1; nu_den+=1
                na=sum(ivX[t] for t in hs[a]); nb=sum(ivX[t] for t in hs[b]); nu_num+=max(na,nb)
                la={x for t in hs[a] if ivX[t] for x in inner[t]}; lb={x for t in hs[b] if ivX[t] for x in inner[t]}
                sh_num+=len(la&lb)
        outX=any(ovX); outY=any(ovY); offX+= not outX
        if outY and not outX:
            sw=[i for i in range(NL) if LY[i] and not LX[i]]
            sm=False
            for i in sw:
                L=LX[:]; L[i]=True
                if any(evalc(L)[2]): sm=True; break
            small+=sm; large+= not sm
    beta=offX/samples; q=fon/(NL*samples); rho=(fsw/(NL*samples))/max(q,1e-9)
    nu=nu_num/max(nu_den,1); nush=sh_num/max(nu_den,1); m_=max(andon)/samples
    b=2*rho*(nu+nush)*log(1/max(beta,1e-9))/(1-m_)
    return beta,small/samples,large/samples,rho,nu,nush,b
print("n k NL phi_leaf beta small large rho* nu nu_sh bound ratio")
for n,k in [(24,5),(32,5),(24,6),(32,6)]:
    for NL in (96,48,24):
        I=48;H=16;T=3;J=24
        beta,s,lg,rho,nu,nsh,b=run(n,k,3,NL,I,H,T,J,700)
        print(f"{n} {k} {NL} {2*I/NL:.0f} {beta:.3f} {s:.4f} {lg:.4f} {rho:.3f} {nu:.2f} {nsh:.2f} {b:.4f} {s/max(b,1e-9):.2f}")
        sys.stdout.flush()
