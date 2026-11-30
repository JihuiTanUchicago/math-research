import itertools,subprocess,collections,time,sys
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src)
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def kl(n,d,T):
    out=subprocess.run(['sat/kind3',str(n),str(d),'1','0']+[str(m) for m in sorted(T)],capture_output=True,text=True).stdout
    return [[int(x) for x in l.split()] for l in out.strip().split('\n') if l.strip()]
def dec_set(n,T,d,structs,tag):
    global NVc
    NVc=n; DEC=set(); ALL=set(); Ks=kl(n,d,T); insts=[]; owner=[]
    for B in Ks:
        Tc,L=coordinatise(set(T),B); ALL.add(span(B))
        for slots_fn,M in structs:
            insts.append((slots_fn(L),recoordk(Tc,L,M))); owner.append(span(B))
    sts=[]
    for i in range(0,len(insts),2000): sts+=bsat(insts[i:i+2000],tag,tl=5)
    assert len(sts)==len(insts)
    unk=0
    for o,s in zip(owner,sts):
        if s=='s SATISFIABLE': DEC.add(o)
        elif s!='s UNSATISFIABLE': unk+=1
    return ALL,DEC,unk
S1=[(lambda L:[L[0],L[1],-2,-2,-2,-2],M) for M in ([1,2],[2,1],[1,3],[3,1],[2,3],[3,2])]
S3=[(lambda L:[L[0],L[1],L[2],-1,-2,-2],list(r)) for r in itertools.permutations(range(1,8),3) if r[0]^r[1]!=r[2]]
S3r=[]
for a,b in itertools.combinations(range(1,8),2):
    if a<b<(a^b):   # each 2-dim subspace {a,b,a^b} once; SL2 on the pair (P,Q) -> (P+Q,Q) preserves PQ since Q^2 = 0
        for c in range(1,8):
            if c not in (a,b,a^b): S3r.append((lambda L:[L[0],L[1],L[2],-1,-2,-2],[a,b,c]))
assert len(S3r)==28
S4=[(lambda L:[L[0],L[1],L[2],L[3],-2,-2],M) for M in F28]
def testP(name,nv,edges,dims):
    ne=len(edges); n=ne+nv; T={(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges)}; xm=(1<<ne)-1
    for d,S in dims:
        t0=time.time(); ALL,DEC,unk=dec_set(n,T,d,S,'r157')
        typ=collections.Counter(); fail=0; ex=None
        for K in DEC:
            KU=[x for x in K if x and not x&xm]; PX=[x&xm for x in K if x&xm]; Kp=span(KU+PX)
            du=len(span(KU)).bit_length()-1; typ[(du,d-du,'split' if Kp==K else 'mixed')]+=1
            if Kp not in DEC: fail+=1; ex=(sorted(K),sorted(Kp))
        print('%-5s dim %d: killers %d, decomposable %d, unknown %d | P failures %d | types (dim K∩U, dim pi_X, split?): %s  %.0fs'%(name,d,len(ALL),len(DEC),unk,fail,dict(sorted(typ.items())),time.time()-t0),flush=True)
        if ex: print('   example failure K, K\':',ex)
tri=[(0,1),(1,2),(0,2)]

testP('2K2',4,[(0,1),(2,3)],[(3,S3r),(4,S4)])
testP('P4',4,[(0,1),(1,2),(2,3)],[(3,S3r),(4,S4)])

def val():
    global NVc
    NVc=6; T={1|4|8,2|16|32}; Ks=kl(6,3,T)[:30]; agree=0
    for B in Ks:
        Tc,L=coordinatise(set(T),B)
        r1='s SATISFIABLE' in bsat([(f(L),recoordk(Tc,L,M)) for f,M in S3],'r158v')
        r2='s SATISFIABLE' in bsat([(f(L),recoordk(Tc,L,M)) for f,M in S3r],'r158v')
        agree+=(r1==r2)
    print('validation of the 28-structure reduction on 30 killers of 2K2: agree',agree,'of 30')
val()
