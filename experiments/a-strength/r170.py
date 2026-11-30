import itertools,subprocess,time,collections,sys,random
exec(open('r163.py').read().split("def search(")[0])
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def span(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def subspaces(nv):
    for d in range(nv+1):
        for piv in itertools.combinations(range(nv),d):
            free=[[j for j in range(p+1,nv) if j not in piv] for p in piv]
            for choice in itertools.product(*[range(1<<len(f)) for f in free]):
                rows=[]
                for p,f,c in zip(piv,free,choice):
                    r=1<<p
                    for t,j in enumerate(f):
                        if c>>t&1: r|=1<<j
                    rows.append(r)
                yield d,span(rows)
def basis_of(S,nvar):
    b=[]
    for x in sorted(S,key=lambda x:(bin(x).count('1'),x)):
        if x and len(span(b+[x]))>len(span(b)): b.append(x)
    return b
def complete(b,nvar):
    out=list(b)
    for i in range(nvar):
        if len(span(out+[1<<i]))>len(span(out)): out.append(1<<i)
    return out
def invert(B,nvar):
    # B: list of nvar masks (new basis in old coords). return for each old unit vector i the mask over new basis positions
    rows=[(B[j],1<<j) for j in range(nvar)]; piv={}
    for v,c in rows:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=[v,c]; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and piv[g][0]>>h&1: piv[g][0]^=piv[h][0]; piv[g][1]^=piv[h][1]
    return [piv[i][1] for i in range(nvar)]
RNG=None
def rbasis(b):
    if RNG is None or len(b)<2: return b
    while True:
        nb=[]
        for _ in b:
            v=0
            for x in b:
                if RNG.random()<0.5: v^=x
            nb.append(v)
        if len(span(nb))==1<<len(b): return nb
def candidates(nv,edges,maxdim):
    ne=len(edges); out=[]
    for d,S in subspaces(nv):
        kb=rbasis(basis_of(S,nv)); NB=complete(kb,nv); inv=invert(NB,nv)       # old u_v = sum of new basis positions in inv[v]
        uform=[{1<<(ne+j) for j in range(nv) if inv[v]>>j&1} for v in range(nv)]
        Q=[pm(uform[v],uform[w]) for v,w in edges]                      # quadrics in new u variables
        dead=sum(1<<(ne+j) for j in range(d))
        Qb=[{m for m in q if not m&dead} for q in Q]
        cols=collections.defaultdict(int)
        for e,q in enumerate(Qb):
            for m in q: cols[m]^=1<<e
        ab=basis_of(span(list(cols.values())) if cols else {0},ne) if cols else []
        r=len(ab)
        if d+r>maxdim: continue
        uvar=sum(1 for x in S if bin(x).count('1')==1)==d; xvar=all(bin(a).count('1')==1 for a in ab)
        if uvar and xvar: continue
        ab=rbasis(ab); XB=complete(ab,ne); xinv=invert(XB,ne)
        T=set()
        for e in range(ne):
            xf={1<<j for j in range(ne) if xinv[e]>>j&1}
            T^=pm(xf,Q[e])
        forms=[ne+j for j in range(d)]+list(range(r)); fm=sum(1<<f for f in forms)
        assert all(t&fm for t in T),'transform check failed'
        out.append((d,r,forms,sorted(T)))
    return out
def pairings2(items):
    items=list(items)+[-1]*(4-len(items)); seen=set()
    for p in itertools.permutations(items):
        key=tuple(sorted(tuple(sorted(p[2*i:2*i+2])) for i in range(2)))
        if key not in seen: seen.add(key); yield list(p)+[-2,-2]
def run(name,nv,edges,npairs,budget,start=0,tl=3,tag='r166'):
    t0=time.time(); n=len(edges)+nv; C=candidates(nv,edges,2*npairs); st=collections.Counter(); typ=collections.Counter((d,r) for d,r,_,_ in C); sat=[]; i=start
    for i in range(start,len(C)):
        if time.time()-t0>budget: break
        d,r,forms,T=C[i]
        ps=list(pairings(forms)) if npairs==3 else list(pairings2(forms))
        res=batch([(n,list(p),T) for p in ps],tag,tl); st.update(res)
        if 's SATISFIABLE' in res: sat.append((i,d,r))
    else: i=len(C)
    print('%-5s %d pairs: non-variable split killers %d by (dim K_U, r): %s | processed %d..%d | %s | SAT on %d killers %s | %.0fs'%(name,npairs,len(C),dict(sorted(typ.items())),start,i,dict(st),len(sat),sat[:5],time.time()-t0),flush=True)
import json,os
C5=(5,[(i,(i+1)%5) for i in range(5)]); W5=(6,[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)])
if sys.argv[1]=='rctl':
    for seed in (1,2,3):
        RNG=random.Random(seed); run('C5',*C5,2,30)
    RNG=random.Random(4); run('C5',*C5,3,25)
    sys.exit()
if sys.argv[1]=='rand':
    name,seed=sys.argv[2],int(sys.argv[3]); GRr={'W5':W5,'prism':(6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)])}; nv,ed=GRr[name]
    RNG=random.Random(seed); C=candidates(nv,ed,6); json.dump(C,open('r170_%s_rand%d.json'%(name,seed),'w')); print('randomised candidates',len(C)); sys.exit()
GR={'W5':W5,'prism':(6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)])}
name=sys.argv[1]; nv,ed=GR[name]; n=nv+len(ed); CF=os.environ.get('CANDS','r169_%s_cands.json'%name); STEP=int(os.environ.get('STEP','1'))
if sys.argv[2]=='cands':
    C=candidates(nv,ed,6); json.dump(C,open(CF,'w')); print(name,'candidates',len(C),dict(sorted(collections.Counter((d,r) for d,r,_,_ in C).items())))
else:
    w=int(sys.argv[2]); budget=float(sys.argv[3]); start=int(sys.argv[4]); C=json.load(open(CF)); t0=time.time(); st=collections.Counter(); sat=[]; last=start
    for i in range(start,len(C)):
        if (i//STEP)%2!=w or i%STEP: continue
        if time.time()-t0>budget: break
        d,r,forms,T=C[i]; ps=list(pairings(forms)); res=batch([(n,list(p),T) for p in ps],'r169%s%d'%(name,w),3); st.update(res); last=i
        for p,x in zip(ps,res):
            if x=='s SATISFIABLE': sat.append((i,list(p)))
    print(name,'worker',w,'from',start,'last index',last,'of',len(C),dict(st),'SAT:',sat[:3],'%.0fs'%(time.time()-t0),flush=True)
