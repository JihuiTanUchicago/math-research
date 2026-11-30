# r345.py: case (5,4), branch b != 0, exploration modulo w.
# For (lambda, b, w): D-bar = span of B-bar(k), k in ker b, inside Lambda^2(H/w) (7 variables); sizes of the completion problems.
import sys,random
from itertools import combinations
def Tsl(a): return {frozenset((b,3+(a+b)%3,6+(a+2*b)%3)) for b in range(3)}
def Tc(c):
    s=set()
    for a in range(3):
        if c>>a&1: s^=Tsl(a)
    return s
def contract(poly,lam):
    out=set()
    for mon in poly:
        for j in mon:
            if lam>>j&1: out^={mon-{j}}
    return out
def substitute(poly,img):
    # img[j] = list of new variable indices (linear form) for old variable j
    out=set()
    for mon in poly:
        cur={frozenset()}
        for j in mon:
            nxt=set()
            for m in cur:
                for v in img[j]:
                    if v not in m: nxt^={m|{v}}
            cur=nxt
        out^=cur
    return out
def quotient_map(vectors,n=9):
    # linear map F_2^n -> F_2^(n-r) with kernel = span(vectors): returns img[j]
    rows=[]
    for v in vectors:
        for r in rows:
            if v>>((r&-r).bit_length()-1)&1: v^=r
        if v:
            p=(v&-v).bit_length()-1
            rows=[r^v if r>>p&1 else r for r in rows]+[v]
    piv={(r&-r).bit_length()-1:r for r in rows}
    keep=[j for j in range(n) if j not in piv]; new={j:i for i,j in enumerate(keep)}
    img={}
    for j in range(n):
        if j in piv: img[j]=[new[k] for k in range(n) if piv[j]>>k&1 and k!=j]
        else: img[j]=[new[j]]
    return img,len(keep)
def mask(poly,index): 
    m=0
    for mon in poly: m|=1<<index[mon]
    return m
def rank(vs):
    b=[]
    for v in vs:
        for w in b: v=min(v,v^w)
        if v: b.append(v)
    return len(b)
def mulp(P,Q):
    out=set()
    for a in P:
        for b in Q:
            if not a&b: out^={a|b}
    return out
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); N=int(sys.argv[2])
    m=7; I2={frozenset(q):i for i,q in enumerate(combinations(range(m),2))}; I4={frozenset(q):i for i,q in enumerate(combinations(range(m),4))}
    mons2=[frozenset(q) for q in combinations(range(m),2)]
    stats={}
    for _ in range(N):
        lam=rnd.randrange(1,512); bf=rnd.randrange(1,8)
        e=1<<((lam&-lam).bit_length()-1)
        while True:
            w=rnd.randrange(1,512)
            if bin(w&lam).count('1')%2==0: break
        ker=[c for c in range(1,8) if bin(c&bf).count('1')%2==0]
        img,_=quotient_map([e,w])
        Bb=[substitute(contract(Tc(k),lam),img) for k in ker[:2]]
        d=rank([mask(x,I2) for x in Bb])
        # isotropic completion: (R1,R2) with V1 R1 + V2 R2 = 0 ; unknowns 2*21
        cols=[mask(mulp(Bb[i],{q}),I4) for i in (0,1) for q in mons2]
        kiso=42-rank(cols)
        P=mulp(Bb[0],Bb[1])
        ann=21-rank([mask(mulp(P,{q}),{frozenset(s):i for i,s in enumerate(combinations(range(m),6))}) for q in mons2])
        key=(d,kiso,len(P)>0,ann)
        stats[key]=stats.get(key,0)+1
    for k,v in sorted(stats.items()): print('dim Dbar=%d  dim{(R1,R2): V1R1+V2R2=0}=%d  V1V2!=0:%s  dim Ann2(V1V2)=%d'%k,' x',v)
