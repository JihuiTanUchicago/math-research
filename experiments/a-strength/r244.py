import itertools,collections,sys
sys.argv=['x']
src=open('r229.py').read(); head,_=src.split("if __name__=='__main__':"); exec(head)
def forced(T0,n,F):
    m=len(F); NB=complete(F,n); inv=invert(NB,n); img=[{1<<j for j in range(n) if inv[v]>>j&1} for v in range(n)]; T=set()
    for mono in T0:
        P={0}
        for v in range(n):
            if mono>>v&1: P=pm(P,img[v])
        T^=P
    Km=(1<<m)-1; C=[set() for _ in range(m)]
    for t in T:
        k=t&Km
        assert k, 'not a killer'
        if bin(k).count('1')==1: C[k.bit_length()-1].add(t&~Km)
    return C
def fo(C):
    m=len(C); idx=[(i,j) for i in range(m) for j in range(i+1,m)]
    prods=[pm(C[i],C[j]) for i,j in idx]; monos=sorted(set().union(*prods)); mi={q:k for k,q in enumerate(monos)}
    cols=[sum(1<<mi[q] for q in p) for p in prods]; basis={}; null=[]
    for k,v in enumerate(cols):
        comb=1<<k
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0]; comb^=basis[h][1]
            else: basis[h]=(v,comb); break
        if v==0: null.append(comb)
    best=0
    for c in range(1<<len(null)):
        code=0
        for k in range(len(null)):
            if c>>k&1: code^=null[k]
        M=[0]*m
        for k,(i,j) in enumerate(idx):
            if code>>k&1: M[i]|=1<<j; M[j]|=1<<i
        best=max(best,rank(M))
    return len(null),best
K3=[tuple(map(int,l.split())) for l in open('r229_det3_killers.txt').read().strip().split('\n')]
def typ(k):
    S=span(list(k)); w=sorted(bin(x).count('1') for x in S if x)
    return {(1,1,1,2,2,2,3):'i slice or iv point',}.get(tuple(w),str(w))
def ktype(k):
    S=[x for x in span(list(k)) if x]; grp=lambda x: {v//3 for v in range(9) if x>>v&1}
    if all(len(grp(x))==1 for x in S): return 'i slice'
    b=[x for x in S if bin(x).count('1')==min(bin(y).count('1') for y in S)]
    wt=bin(b[0]).count('1'); g=len(grp(b[0]))
    if wt==1: return 'iv point'
    return {2:'ii diagonal',3:'iii full diagonal'}.get(g,'iv point (general c)')
# (1) det_3 + xuv
n=12; T0=det(0)|{(1<<9)|(1<<10)|(1<<11)}; tab=collections.defaultdict(list)
for k in K3:
    for c in range(1,8):
        f=sum(1<<(9+i) for i in range(3) if c>>i&1); d,r=fo(forced(T0,n,list(k)+[f])); tab[ktype(k)].append((d,r))
print('det_3 + xuv (need max rank < 4):')
for t,v in tab.items(): print('  K1 type',t,': killers',len(v),'| solution-space dims',sorted(set(d for d,r in v)),'| max rank of admissible pi',max(r for d,r in v))
# (2) det_3 + det_3'
n=18; T0=det(0)|det(9); tab=collections.defaultdict(list)
for k1 in K3:
    for k2 in K3:
        F=list(k1)+[x<<9 for x in k2]; d,r=fo(forced(T0,n,F)); tab[tuple(sorted((ktype(k1),ktype(k2))))].append((d,r))
print("det_3 + det_3' (need max rank < 6):")
for t,v in sorted(tab.items()): print('  types',t,': killer pairs',len(v),'| solution-space dims',sorted(set(d for d,r in v)),'| max rank',max(r for d,r in v))
