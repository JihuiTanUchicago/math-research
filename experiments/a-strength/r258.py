import sys,time,random,collections,itertools
exec(open('r257.py').read().split("\nif __name__=='__main__'")[0])
def annbasis(cols):
    basis={}; null=[]
    for k,v in enumerate(cols):
        comb=1<<k
        while v:
            h=v.bit_length()-1
            b=basis.get(h)
            if b is None: basis[h]=(v,comb); break
            v^=b[0]; comb^=b[1]
        else: null.append(comb)
    return null
def factor(P,null):
    """P set of quartic monomials; null = basis of Ann_2 as masks over qm. returns (R1,R2) or None"""
    d=len(null)
    if d<2: return None
    els=[]
    for c in range(1,1<<d):
        code=0
        for k in range(d):
            if c>>k&1: code^=null[k]
        els.append({qm[k] for k in range(91) if code>>k&1})
    for a in range(len(els)):
        for b in range(a+1,len(els)):
            if pm(els[a],els[b])==P: return els[a],els[b]
    return None
def annP(P):
    monos={}; enc=lambda s: sum(1<<monos.setdefault(q,len(monos)) for q in s)
    return annbasis([enc(pm(P,{m})) for m in qm])
# positive control
random.seed(258)
for t in range(3):
    R1={m for m in qm if random.random()<0.15}; R2={m for m in qm if random.random()<0.15}; P=pm(R1,R2)
    nb=annP(P); f=factor(P,nb) if len(nb)<=8 else 'skip'
    print('control: |P| =',len(P),'dim Ann_2 =',len(nb),'factorization recovered:',f not in (None,) )
# all nondegenerate pi
PIS=[]
for code in range(1,1<<15):
    M=[0]*6
    for k,(a,b) in enumerate(idx):
        if code>>k&1: M[a]|=1<<b; M[b]|=1<<a
    if rank(M)==6: PIS.append(code)
print('nondegenerate pi:',len(PIS))
order=[(3,3),(0,3),(1,3),(2,3),(3,4),(0,0),(0,1),(0,2),(0,4),(1,1),(1,2),(1,4),(2,2),(2,4),(4,4)]
t0=time.time()
for (i,j) in order:
    C=CR[i]+[{q<<7 for q in c} for c in CR[j]]
    prods=[pm(C[a],C[b]) for a,b in idx]
    m4={}; e4=lambda s: sum(1<<m4.setdefault(q,len(m4)) for q in s)
    indep=len(annbasis([e4(p) for p in prods]))==0
    m6={}; e6=lambda s: sum(1<<m6.setdefault(q,len(m6)) for q in s)
    vec=[[e6(pm(p,{m})) for m in qm] for p in prods]
    hist=collections.Counter(); hits=0; big=0
    for code in PIS:
        sup=[k for k in range(15) if code>>k&1]
        cols=[0]*91
        for k in sup:
            vk=vec[k]
            for m in range(91): cols[m]^=vk[m]
        nb=annbasis(cols); d=len(nb); hist[d]+=1
        if d>=2:
            if d>8: big+=1; continue
            P=set()
            for k in sup: P^=prods[k]
            if factor(P,nb): hits+=1; print('   SURVIVOR pair',i,j,'pi code',code,flush=True)
    print('pair',(i,j),'products independent:',indep,'| dim Ann_2 histogram',sorted(hist.items()),'| factorizations',hits,'| too big',big,'| t=%.0f'%(time.time()-t0),flush=True)
    if time.time()-t0>470: break
