import json, time, sys, random
exec(open('r83b.py').read().split("\nif __name__=='__main__':")[0])
random.seed(83)
Jm=[[0]*6 for _ in range(6)]
for i in range(3): Jm[2*i][2*i+1]=Jm[2*i+1][2*i]=1
def jform(a,b):   # a,b masks in J coordinates
    s=0
    for i in range(3):
        s^=((a>>(2*i))&1)&((b>>(2*i+1))&1); s^=((a>>(2*i+1))&1)&((b>>(2*i))&1)
    return s
def make_S_R(Tc,L,pi,R):
    # R: list of 6 masks (rows, in J coords), symplectic.  new basis rows = R * Nr
    Nr=symp_basis(pi)
    Nr2=[]
    for a in range(6):
        v=0
        for b in range(6):
            if (R[a]>>b)&1: v^=Nr[b]
        Nr2.append(v)
    Ninv=inv_T(Nr2)
    Np=[sum(((Ninv[j]>>a)&1)<<j for j in range(6)) for a in range(6)]
    Lm=sum(1<<i for i in L)
    img=[sum(1<<L[a] for a in range(6) if (Np[a]>>j)&1) for j in range(6)]
    out=set()
    for m in Tc:
        P={m&~Lm}
        for j in range(6):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    Wv=[i for i in range(N) if not (Lm>>i)&1]
    D0=[set() for _ in range(6)]; T2=set(); T3=set()
    for m in out:
        c=bin(m&Lm).count('1')
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2.add(m)
        elif c==3: T3.add(m)
    return dict(L=L,Lm=Lm,Wv=Wv,D0=D0,T2=T2,T3=T3,Tn=out,img=img)
def randR(k):
    R=[1<<i for i in range(6)]
    for _ in range(k):
        v=random.randrange(1,64)
        R=[r^(v if jform(r,v) else 0) for r in R]
    return R
def ns_of(S):
    unk,r=order1(S)
    if r is None: return None
    part,basis=r
    Amask=sum(1<<(n+1) for n,(a,c,w) in enumerate(unk) if a&1)
    sig,tau=split_basis(basis,Amask)
    return len(sig),len(tau)
if __name__=='__main__':
    d=int(sys.argv[1]); Tc,L,fo,C=info(d); t0=time.time()
    surv=[]
    for comb,pi in fo:
        S=make_S(Tc,L,pi); unk,r=order1(S)
        if r is None: continue
        r1=run2(S); 
        if r1[0]=='dead: 0=1': continue
        r2=run2(swapS(S))
        if r2[0]=='dead: 0=1': continue
        surv.append((comb,pi))
    print('survivors of both orientations:',len(surv),flush=True)
    best={}
    for comb,pi in surv[:4]:
        b=(99,None)
        for it in range(400):
            R=randR(random.randint(0,6))
            S=make_S_R(Tc,L,pi,R); z=ns_of(S)
            if z and z[0]<b[0]: b=(z[0],R,z[1],[len(x) for x in S['D0']])
        print(comb,'min ns',b[0],'nt',b[2],'D0 sizes',b[3],'R',b[1],'%.0fs'%(time.time()-t0),flush=True)
        best[comb]=b[1]
    json.dump(best,open('r83_best_%d.json'%d,'w'))
