# Evaluation by strength: Q = sum_{i<=s} A_i B_i (2-forms over F2), Z = top coefficient of E(Omega) E(Q).
# E(Q) = prod_i (1 + A_i B_i), and top(E(Omega) prod_{v in T} F_v) = multilinear coefficient of Pf(Omega + sum x_v F_v).
# Cost: 4^s Pfaffian polynomials.
import numpy as np, itertools, random, time, math
from r20 import gdet_batch
from r11 import EXP, LOG, interp_low
def form_matrix(F,N):
    M=np.zeros((N,N),dtype=np.int16)
    for m in F:
        i=(m&-m).bit_length()-1; j=m.bit_length()-1
        M[i,j]^=1; M[j,i]^=1
    return M
def eval_strength(Om,As,Bs,N):
    s=len(As); Fs=[]
    for A,B in zip(As,Bs): Fs+= [form_matrix(A,N),form_matrix(B,N)]
    O=form_matrix(Om,N); D=N//2; pts=list(range(1,D+2)); P=len(pts)
    pa=np.array(pts,dtype=np.int16)
    z=0
    for p in range(1<<(2*s)):
        G=np.zeros((N,N),dtype=np.int16); q=0
        for v in range(2*s):
            if p>>v&1: G^=Fs[v]
        for i in range(s):
            if (p>>(2*i))&3: q+=1
        # M(a) = Omega + a*G over GF(256): entry = O ^ (a if G else 0)
        M=np.where(G[None,:,:]==1,pa[:,None,None],0).astype(np.int16)^O[None,:,:]
        det=gdet_batch(M)
        ys=[0 if x==0 else int(EXP[(int(LOG[x])*128)%255]) for x in det.tolist()]
        co=interp_low(pts,ys,D)
        assert all(c in (0,1) for c in co)
        for m in range(q,s+1):
            if 2*m<len(co) and co[2*m]:
                # binomial(s-q, m-q) mod 2
                if ((s-q)&(m-q))==(m-q): z^=1
    return z
def wedge(A,B):
    out=set()
    for a in A:
        for b in B:
            if a&b==0: out^={a|b}
    return out
if __name__=="__main__":
    from grassmann import brute
    from r12b import flattening
    rng=random.Random(31)
    ok=tot=nz=0
    for _ in range(40):
        N=rng.choice([8,10,12]); s=rng.choice([1,2,3])
        mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
        As=[{m for m in mon2 if rng.random()<0.4} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.4} for _ in range(s)]
        Q=set()
        for A,B in zip(As,Bs): Q^=wedge(A,B)
        Om={m for m in mon2 if rng.random()<0.5}
        z=eval_strength(Om,As,Bs,N); zb=brute(Om,Q,N); tot+=1; ok+=z==zb; nz+=zb
    print("evaluation by strength == brute force:",ok,"/",tot,"nonzero",nz,flush=True)
    for N,s in [(24,3),(32,4),(40,4),(40,5),(50,5),(60,5)]:
        mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
        As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
        Om={m for m in mon2 if rng.random()<0.5}
        t0=time.time(); z1=eval_strength(Om,As,Bs,N); t1=time.time()
        # a different decomposition of the same Q: (A1+A2) B1 + A2 (B2+B1) + rest, and B_last -> B_last + A_last
        A2=[set(x) for x in As]; B2=[set(x) for x in Bs]
        A2[0]=As[0]^As[1]; B2[1]=Bs[1]^Bs[0]; B2[-1]=B2[-1]^A2[-1]
        z2=eval_strength(Om,A2,B2,N)
        line="N %d strength %d: Z %d, via a different decomposition %d, %.1fs"%(N,s,z1,z2,t1-t0)
        if N<=40:
            Q=set()
            for A,B in zip(As,Bs): Q^=wedge(A,B)
            _,_,rank=flattening(Q,N); line+="  | |Q| %d, flattening rank %d => any cover has dimension >= %d"%(len(Q),rank,math.ceil(rank/(N-1)))
        print(line,flush=True)
