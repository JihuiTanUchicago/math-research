import itertools,subprocess,collections,time
t0=time.time()
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def rk(rows):
    piv={};r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; r+=1; break
    return r
def check_split(name,nv,edges,dims):
    ne=len(edges); n=ne+nv; T=sorted((1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(edges)); xm=(1<<ne)-1
    for d in dims:
        out=subprocess.run(['sat/kind3',str(n),str(d),'1','0']+list(map(str,T)),capture_output=True,text=True).stdout
        kill={span([int(x) for x in l.split()]) for l in out.strip().split('\n') if l.strip()}
        bad=0; nsplit=0
        for K in kill:
            KU=[x for x in K if x and not x&xm]; PX=[x&xm for x in K if x&xm]
            S=span(KU+PX)
            if len(S)!=len(K) or S not in kill: bad+=1
            if S==K: nsplit+=1
        print('%-6s dim %d: killers %d, already split %d, splitting lemma violations %d'%(name,d,len(kill),nsplit,bad),flush=True)
check_split('K3',3,[(0,1),(1,2),(0,2)],[2,3]); check_split('K3+K2',5,[(0,1),(1,2),(0,2),(3,4)],[3]); check_split('C5',5,[(i,(i+1)%5) for i in range(5)],[3,4])
# formula: lambda = min over K_U of dim K_U + rank of edge 2-forms in the quotient
def subspaces(nv):
    seen=set()
    for d in range(nv+1):
        for B in itertools.combinations(range(1,1<<nv),d):
            S=span(B)
            if len(S)==1<<d and S not in seen: seen.add(S); yield d,S
def lam_formula(nv,edges,SUBS):
    best=99; tab=collections.Counter()
    for d,S in SUBS:
        # quotient map: linear functionals vanishing on S... we need images of basis vectors e_v in F2^nv / S: use a complement via reduction
        basis=[]; 
        for x in sorted(S):
            if x and len(span(basis+[x]))>len(span(basis)): basis.append(x)
        piv=[b.bit_length()-1 for b in basis]
        # reduce basis to echelon
        ech=[]
        for b in sorted(basis,reverse=True):
            for e in ech:
                if b^e<b: b^=e
            ech.append(b); ech.sort(reverse=True)
        def red(x):
            for e in ech:
                if x^e<x: x^=e
            return x
        img=[red(1<<v) for v in range(nv)]
        rows=[]
        for v,w in edges:
            a,b=img[v],img[w]; val=0
            for i in range(nv):
                for j in range(i+1,nv):
                    if ((a>>i&1)&(b>>j&1))^((a>>j&1)&(b>>i&1)): val|=1<<(i*nv+j)
            # wedge in quotient: coordinates on reduced representatives are well defined because reduced vectors avoid pivot bits
            rows.append(val)
        r=rk(rows); tab[(d,r)]+=1; best=min(best,d+r)
    return best,tab
SUBS5=list(subspaces(5))
print('subspaces of F2^5:',len(SUBS5))
b,tab=lam_formula(5,[(i,(i+1)%5) for i in range(5)],SUBS5)
print('C5: formula minimum',b,'| (dim K_U, rank): count with total 3:',{k:v for k,v in sorted(tab.items()) if sum(k)==3},'| total 4:',{k:v for k,v in sorted(tab.items()) if sum(k)==4})
# compare with vc on all graphs on 5 vertices
E=list(itertools.combinations(range(5),2)); diff=collections.Counter(); ex=None; seen=set()
for g in range(1,1<<10):
    es=[E[i] for i in range(10) if g>>i&1]
    deg=tuple(sorted(sum(1 for e in es if v in e) for v in range(5)))
    key=(len(es),deg,tuple(sorted(tuple(sorted(sum(1 for f in es if w in f) for w in e)) for e in es)))
    if key in seen: continue
    seen.add(key)
    vc=min(len(c) for r in range(6) for c in itertools.combinations(range(5),r) if all(v in c or w in c for v,w in es))
    lam,_=lam_formula(5,es,SUBS5); diff[vc-lam]+=1
    if vc!=lam and ex is None: ex=(es,vc,lam)
print('graphs on 5 vertices (by invariant classes):',len(seen),'| vc - lambda distribution:',dict(diff),'| first example with lambda < vc:',ex,'%.0fs'%(time.time()-t0))
