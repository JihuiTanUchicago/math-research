import sys,itertools,collections,time,random,subprocess,os
exec(open('r259.py').read().split("\nif __name__=='__main__'")[0])
exec(open('r217.py').read().split("def matchings")[0].split("import sys,itertools,subprocess,collections,time")[1])
v=lambda *a: sum(1<<i for i in a)
reps=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6,7),v(8)]]
K2=[v(5),v(6),v(7),v(8)]
n20=20; T20=set(T0)|{t<<10 for t in T0}
def matinv(M,k):
    A=[M[i]|(1<<(k+i)) for i in range(k)]
    for c in range(k):
        p=next(r for r in range(c,k) if A[r]>>c&1); A[c],A[p]=A[p],A[c]
        for r in range(k):
            if r!=c and A[r]>>c&1: A[r]^=A[c]
    return [a>>k for a in A]
def transp(M,k): return [sum(1<<j for j in range(k) if M[j]>>i&1) for i in range(k)]
def darb6(M):
    """vectors v_1..v_6 (masks) with v_i M v_j = J_ij"""
    def b(x,y):
        r=0
        for i in range(6):
            if x>>i&1: r^=M[i]
        return bin(r&y).count('1')&1
    vs=[]; cand=list(range(1,64))
    for _ in range(3):
        ok=[x for x in cand if all(not b(x,w) for w in vs)]
        e1=ok[0]; e2=next(y for y in ok if b(e1,y)); vs+=[e1,e2]
    return vs
def admissible(k3,k4,maxpi=64):
    C=[{t>>3 for t in c} for c in forced(T0,n,list(k3))]+[{(t>>4)<<7 for t in c} for c in forced(T0,n,list(k4))]
    def lin(code):
        s=set()
        for k in range(7):
            if code>>k&1: s^=C[k]
        return s
    out=[]; total=0
    for u in range(1,128):
        cb=[]; cur=[u]
        for k in range(7):
            if rk(cur+[1<<k])>len(cur): cur.append(1<<k); cb.append(1<<k)
        A=[lin(c) for c in cb]; U=lin(u)
        monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
        basis={}
        if U:
            for q in quads:
                w=enc(pm(U,{q}))
                while w:
                    h=w.bit_length()-1
                    if h in basis: w^=basis[h]
                    else: basis[h]=w; break
        def red(w):
            for h in sorted(basis,reverse=True):
                if w>>h&1: w^=basis[h]
            return w
        idx=[(a,b) for a in range(6) for b in range(a+1,6)]
        ok,null,_=solve_aff([red(enc(pm(A[a],A[b]))) for a,b in idx],0)
        if len(null)<3: continue
        cnt=0
        for c in range(1,1<<len(null)):
            code=0
            for k in range(len(null)):
                if c>>k&1: code^=null[k]
            M=[0]*6
            for k,(a,b) in enumerate(idx):
                if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
            if rank(M)==6:
                cnt+=1
                if cnt<=maxpi: out.append((u,cb,M))
        total+=cnt
    return out,total
def instance(k3,k4,u,cb,M):
    g=list(k3)+[x<<10 for x in k4]                 # original forms g_1..g_7 (dual basis d_k = bit k)
    V=darb6(M); Vm=[x for x in V]                   # rows v_i in cb-coordinates
    E=transp(matinv(Vm,6),6)                        # E = V^{-T}
    Dm=[]
    for i in range(6):
        d=0
        for a in range(6):
            if E[i]>>a&1: d^=cb[a]
        Dm.append(d)
    Dm.append(u)
    Fm=transp(matinv(Dm,7),7)                       # rows: forms in g-coordinates
    F=[]
    for i in range(7):
        f=0
        for k in range(7):
            if Fm[i]>>k&1: f^=g[k]
        F.append(f)
    NB=complete(F,n20); inv=invert(NB,n20); img=[{1<<j for j in range(n20) if inv[w]>>j&1} for w in range(n20)]; T=set()
    for mono in T20:
        P={0}
        for w in range(n20):
            if mono>>w&1: P=pm(P,img[w])
        T^=P
    return (n20,[0,1,2,3,4,5,6,-1],sorted(T))
if __name__=='__main__':
    t0=time.time(); allres=collections.Counter()
    for ri,k3 in enumerate(reps):
        adm,total=admissible(k3,K2)
        us=sorted(set(a[0] for a in adm))
        print('rep',ri,': admissible (u, rank-6 pi) total',total,'| distinct u',len(us),'| t=%.0f'%(time.time()-t0),flush=True)
        random.seed(ri); sample=random.sample(adm,min(5,len(adm)))
        insts=[instance(k3,K2,*a) for a in sample]
        res=batchN(insts,'r263_%d'%ri,20,8)
        print('   sample of',len(insts),'instances, 20 s each:',collections.Counter(res),flush=True)
        for r in res: allres[r]+=1
    print('TOTAL',dict(allres),'t=%.0f'%(time.time()-t0))
