import sys,json,time,os,itertools,collections,random
MYARGV=list(sys.argv)
exec(open('r266.py').read().split("\nif __name__=='__main__'")[0])
IDX=[(k,l) for k in range(7) for l in range(k+1,7)]
def b2m(code):
    B=[0]*7
    for i,(k,l) in enumerate(IDX):
        if code>>i&1: B[k]|=1<<l; B[l]|=1<<k
    return B
def m2b(B): return sum(1<<i for i,(k,l) in enumerate(IDX) if B[k]>>l&1)
def canonB(u,B):
    p=(u&-u).bit_length()-1; B=list(B)
    for l in range(7):
        if l!=p and B[p]>>l&1:
            for k in range(7):
                if u>>k&1 and k!=l: B[k]^=1<<l; B[l]^=1<<k
    return B
class Gen(Pair):
    def __init__(s,g=None,T=None):
        if T is None:
            NB=complete(g,20); inv=invert(NB,20); img=[{1<<j for j in range(20) if inv[w]>>j&1} for w in range(20)]; T=set()
            for mono in T20:
                P={0}
                for w in range(20):
                    if mono>>w&1: P=pm(P,img[w])
                T^=P
        assert all(t&127 for t in T), 'not a killer'
        s.C=[{t&~127 for t in T if t&127==1<<k} for k in range(7)]
        s.T2=[t for t in T if bin(t&127).count('1')==2]
        s.m4={}; s.ucache={}
        s.CC={(k,l):s.e4(pm(s.C[k],s.C[l])) for (k,l) in IDX}
        s.Cq=[[s.e4(pm(s.C[k],{q})) for q in Q0] for k in range(7)]
    def first(s,u,cap=16):
        cols=[s.CC[kl] for kl in IDX]
        for qi in range(len(Q0)):
            v=0
            for k in range(7):
                if u>>k&1: v^=s.Cq[k][qi]
            cols.append(v)
        basis={}; nullB=[]
        for i,v in enumerate(cols):
            comb=1<<i
            while v:
                h=v.bit_length()-1; b=basis.get(h)
                if b is None: basis[h]=(v,comb); break
                v^=b[0]; comb^=b[1]
            else: nullB.append(comb&((1<<21)-1))
        # reduce modulo u ^ D via canon (linear), independent set
        red={}; ind=[]
        for code in nullB:
            c=m2b(canonB(u,b2m(code)))
            while c:
                h=c.bit_length()-1
                if h in red: c^=red[h]
                else: red[h]=c; ind.append(c); break
        if len(ind)<3: return [],len(ind)
        if len(ind)>cap: return None,len(ind)
        out=[]
        for c in range(1,1<<len(ind)):
            code=0
            for k in range(len(ind)):
                if c>>k&1: code^=ind[k]
            B=b2m(code)
            if rank(B)==6: out.append(B)
        return out,len(ind)
    def run(s):
        nadm=0; res=collections.Counter(); passing=[]; big=0
        for u in range(1,128):
            sols,d=s.first(u)
            if sols is None: big+=1; continue
            for B in sols:
                nadm+=1; r=s.test(u,B); res[r]+=1
                if r=='pass' and len(passing)<5: passing.append((u,B))
        return nadm,dict(res),passing,big
if __name__=='__main__':
    t0=time.time()
    # validation 1: split case of round 266
    G=Gen(list(reps[0])+[x<<10 for x in K2]); print('validation split case (expect 21504, all FAIL):',G.run()[:2],'| t=%.0f'%(time.time()-t0),flush=True)
    # validation 2: planted control
    y=lambda i:1<<i
    Q=[{y(7)|y(8),y(2)|y(7)},{y(7)|y(10)},{y(11)|y(12)},{y(11)|y(13),y(0)|y(11)},{y(14)|y(15)},{y(14)|y(16)},{y(17)|y(18)}]
    Tc=set()
    for j in range(7): Tc^=pm({1<<j},Q[j])
    Gc=Gen(T=Tc); sols,d=Gc.first(1<<6); Bt=b2m(m2b([2,1,8,4,32,16,0]))
    print('validation control: true arrangement among first-order solutions:',canonB(1<<6,Bt) in sols,'| joint test:',Gc.test(1<<6,Bt),flush=True)
    # sample NS1
    K3=rd('r242_C5_k3.txt'); random.seed(269); hist=collections.Counter(); tot=collections.Counter(); npass=0; nk=0; bigs=0; t1=time.time()
    while time.time()-t0<400 and nk<200:
        k1=random.choice(K3); k2=random.choice(K3); S1=set(span(list(k1))); S2=set(span(list(k2)))
        x=random.choice([z for z in range(1,1024) if z not in S1]); yv=random.choice([z for z in range(1,1024) if z not in S2])
        g=list(k1)+[z<<10 for z in k2]+[x|(yv<<10)]
        nadm,res,passing,big=Gen(g).run(); nk+=1; hist[nadm]+=1; bigs+=big
        for k,vv in res.items(): tot[k]+=vv
        if passing: npass+=1; print('   PASSING arrangement: killer',g,'(u,B)',passing[0],flush=True)
    print('NS1 sample: killers',nk,'| %.2f s per killer'%((time.time()-t1)/max(1,nk)),'| admissible-count histogram',sorted(hist.items()),'| second-order verdicts',dict(tot),'| killers with a passing arrangement',npass,'| u too big',bigs)
