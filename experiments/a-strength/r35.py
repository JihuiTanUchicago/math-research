# Strength recovery with a consistency filter: hits (rank <= 4s) are collected in excess, then candidates that violate
# the isotropy relation Q(alpha, b, b', b'') = 0 against the others are discarded, worst first.
import random, itertools, time
from dc import rank_basis, pc
import r31
from r31 import pair_tables, wedge, rank_rows
def recover_eqs(Q,N,s,rng,extra=4,margin=10):
    D=pair_tables(Q,N); Z=[0]*N
    def Dm(a,b):
        if a==b: return Z
        return D.get((min(a,b),max(a,b)),Z)
    alphas=[1<<a for a in range(N)]+[rng.randrange(1,1<<N) for _ in range(extra)]
    eqs=[]; thr=4*s; target=N-2*s
    for al in alphas:
        abits=[a for a in range(N) if al>>a&1]
        G=[]
        for j in range(N):
            M=[0]*N
            for a in abits:
                Mj=Dm(a,j)
                for i in range(N): M[i]^=Mj[i]
            G.append(M)
        hits=[]; seen=set(); tries=0; lim=400*(4**s)*N; need=target+margin; T=None
        while tries<lim:
            tries+=1; be=rng.randrange(1,1<<N)
            if tries>60*(4**s) and not hits: return None      # no low-rank locus at all: not of strength s
            if be in seen: continue
            R=[0]*N
            for j in range(N):
                if be>>j&1:
                    Gj=G[j]
                    for i in range(N): R[i]^=Gj[i]
            if rank_rows(R)<=thr:
                seen.add(be); hits.append((be,R))
                if len(hits)>=need:
                    alive=list(range(len(hits)))
                    def viol():
                        V={}
                        for x in alive:
                            be_,R_=hits[x]; cnt=0
                            for y in alive:
                                if y==x: continue
                                by=hits[y][0]; r=0; t=by; i=0
                                while t:
                                    if t&1: r^=R_[i]
                                    t>>=1; i+=1
                                for zc in alive:
                                    if zc<=y or zc==x: continue
                                    if pc(r&hits[zc][0])&1: cnt+=1
                            V[x]=cnt
                        return V
                    while len(alive)>=3:
                        V=viol(); worst=max(alive,key=lambda x:V[x])
                        if V[worst]==0: break
                        alive.remove(worst)
                    cand=rank_basis([hits[x][0] for x in alive])
                    if len(cand)>=target: T=cand; break
                    need=len(hits)+6
                    if len(hits)>target+60: break
        if T is None: return None
        for be in T: eqs.append((al,be))
    return eqs
def decompose3(Q,N,s,rng):
    eqs=recover_eqs(Q,N,s,rng)
    if eqs is None: return None,None
    pairs=[(a,b) for a in range(N) for b in range(a)]; idx={p:i for i,p in enumerate(pairs)}
    piv={}
    for al,be in eqs:
        v=0
        for (a,b) in pairs:
            if ((al>>a&1)&(be>>b&1))^((al>>b&1)&(be>>a&1)): v|=1<<idx[(a,b)]
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    hs=sorted(piv,reverse=True)
    for h in hs:
        for h2 in hs:
            if h2!=h and piv[h2]>>h&1: piv[h2]^=piv[h]
    sols=[]
    for f in range(len(pairs)):
        if f in piv: continue
        v=1<<f
        for h,r in piv.items():
            if r>>f&1: v|=1<<h
        sols.append({(1<<pairs[i][0])|(1<<pairs[i][1]) for i in range(len(pairs)) if v>>i&1})
    orig=r31.recover_P
    r31.recover_P=lambda Q_,N_,s_,rng_,extra=4,max_samples=None:(sols,0)
    try: dec,_,dimP=r31.decompose(Q,N,s,rng)
    finally: r31.recover_P=orig
    return dec,dimP
if __name__=="__main__":
    from grassmann import brute
    from r30 import eval_strength
    rng=random.Random(41)
    print("N s 4s N-2 | result")
    for N,s,reps in [(10,1,3),(8,1,3),(14,2,4),(12,2,3),(20,3,3),(18,3,2),(16,3,2),(24,4,1)]:
        for _ in range(reps):
            mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
            As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
            Q=set()
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            Om={m for m in mon2 if rng.random()<0.5}
            t0=time.time(); dec,dimP=decompose3(Q,N,s,rng); dt=time.time()-t0
            if dec is None: print(N,s,4*s,N-2,"| FAILED, solution space dim",dimP,"%.1fs"%dt,flush=True); continue
            z=eval_strength(Om,dec[0],dec[1],N)
            ref=brute(Om,Q,N) if N<=16 else eval_strength(Om,As,Bs,N)
            print(N,s,4*s,N-2,"| recovered length",len(dec[0]),"%.1fs"%dt,"Z",z,"ref",ref,"OK" if z==ref else "MISMATCH",flush=True)
