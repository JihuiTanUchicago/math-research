# Strength recovery without the N >= 8s restriction.
# T_alpha is a totally isotropic subspace of the 3-form C_alpha = i_alpha Q (codimension <= 2s):
#   Q(alpha, b, b', b'') = 0 for b, b', b'' in T_alpha.
# Grow a member list B; L(B) = {beta : C_alpha(beta, b, b') = 0 for all b, b' in B} always contains T_alpha
# when B is inside T_alpha, so a candidate is rejected as soon as dim L drops below N - 2s.
import random, itertools, time
from dc import rank_basis, pc
import r31
from r31 import pair_tables, wedge
def find_T(G,N,s,al,rng,restarts=40):
    target=N-2*s
    def val_vec(b1,b2):
        v=0
        for j in range(N):
            Gj=G[j]; r=0; x=b1; i=0
            while x:
                if x&1: r^=Gj[i]
                x>>=1; i+=1
            if pc(r&b2)&1: v|=1<<j
        return v
    def nullsp(cons):
        piv={}
        for c in cons:
            while c:
                h=c.bit_length()-1
                if h in piv: c^=piv[h]
                else: piv[h]=c; break
        hs=sorted(piv,reverse=True)
        for h in hs:
            for h2 in hs:
                if h2!=h and piv[h2]>>h&1: piv[h2]^=piv[h]
        out=[]
        for f in range(N):
            if f in piv: continue
            v=1<<f
            for h,r in piv.items():
                if r>>f&1: v|=1<<h
            out.append(v)
        return out
    for rs in range(restarts):
        B=[al]; cons=[]; L=[1<<i for i in range(N)]; stall=0
        while stall<60:
            if len(L)==target:
                # verify isotropy of L for C_alpha
                ok=True
                for a,b in itertools.combinations(L,2):
                    v=val_vec(a,b)
                    if any(pc(v&c)&1 for c in L): ok=False;break
                if ok: return L
                break
            # random element of L outside span(B)
            be=0
            for v in L:
                if rng.random()<0.5: be^=v
            if be==0 or len(rank_basis(B+[be]))==len(B): stall+=1; continue
            new=[val_vec(be,b) for b in B]
            L2=nullsp(cons+new)
            if len(L2)<target: stall+=1; continue
            # be itself must stay in L2 and all members too (automatic for members by alternation)
            B.append(be); cons+=new; L=L2; stall=0
    return None
def recover_P2(Q,N,s,rng,extra=4):
    D=pair_tables(Q,N); Z=[0]*N
    def Dm(a,b):
        if a==b: return Z
        return D.get((min(a,b),max(a,b)),Z)
    alphas=[1<<a for a in range(N)]+[rng.randrange(1,1<<N) for _ in range(extra)]
    eqs=[]
    for al in alphas:
        abits=[a for a in range(N) if al>>a&1]
        G=[]
        for j in range(N):
            M=[0]*N
            for a in abits:
                Mj=Dm(a,j)
                for i in range(N): M[i]^=Mj[i]
            G.append(M)
        T=find_T(G,N,s,al,rng)
        if T is None: return None
        for be in T: eqs.append((al,be))
    return eqs
def decompose2(Q,N,s,rng):
    eqs=recover_P2(Q,N,s,rng)
    if eqs is None: return None
    # reuse the linear-algebra tail of r31 by monkeypatching recover_P to return the solution space from eqs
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
    rng=random.Random(35)
    for N,s,reps in [(10,1,3),(8,1,3),(14,2,3),(12,2,3),(20,3,2),(16,3,2),(24,4,1)]:
        for _ in range(reps):
            mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
            As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
            Q=set()
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            Om={m for m in mon2 if rng.random()<0.5}
            t0=time.time(); r=decompose2(Q,N,s,rng); dt=time.time()-t0
            if r is None or r[0] is None: print("N",N,"s",s,"FAILED",None if r is None else r[1],"%.1fs"%dt,flush=True); continue
            A2,B2=r[0]; z=eval_strength(Om,A2,B2,N)
            ref=brute(Om,Q,N) if N<=16 else eval_strength(Om,As,Bs,N)
            print("N",N,"s",s,"recovered length",len(A2),"%.1fs"%dt,"Z",z,"reference",ref,"OK" if z==ref else "MISMATCH",flush=True)
