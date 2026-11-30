# r343.py: case (5,4), filter on Lam = span(l_0,l_1,l_2): reduce modulo Lam; then sum_a x_a (T_a mod Lam) on the 9 variables
# X + W/Lam must be a sum of 2 products modulo xi*Lambda^2 (xi in Lambda^2 X).  Here: test with xi = 0 and with xi free (B_1 free).
import sys,time,random
from itertools import combinations
import pycryptosat
from r342 import Tslices
def reduce_space(basis):
    # Gaussian elimination: returns substitution dict k -> set of other variables (w_k = sum of them mod Lam), and kept variables
    rows=[]
    for v in basis:
        for r in rows:
            if v>>((r&-r).bit_length()-1)&1: v^=r
        if v:
            p=(v&-v).bit_length()-1
            rows=[r^v if r>>p&1 else r for r in rows]+[v]
    sub={}
    for r in rows:
        p=(r&-r).bit_length()-1; sub[p]=[j for j in range(9) if r>>j&1 and j!=p]
    return sub
def reduce_cubic(cubic,sub):
    cur={frozenset(m) for m in cubic}
    for k,oth in sub.items():
        nxt=set()
        for mon in cur:
            if k in mon:
                rest=mon-{k}
                for j in oth:
                    if j not in rest: nxt^={rest|{j}}
            else: nxt^={mon}
        cur=nxt
    return cur
def decide(basis,mode,TL=30,t=2):
    sub=reduce_space(basis)
    if len(sub)!=3: return 'dep',0
    keep=[j for j in range(9) if j not in sub]; vid={j:3+i for i,j in enumerate(keep)}
    Q=set()
    for a in range(3):
        for mon in reduce_cubic(Tslices()[a],sub): Q^={frozenset([a]+[vid[j] for j in mon])}
    n=9; pairs=list(combinations(range(n),2)); pix={q:i for i,q in enumerate(pairs)}; m=len(pairs)
    S=pycryptosat.Solver(threads=1,time_limit=TL); nv=[0]
    def new(): nv[0]+=1; return nv[0]
    A=[[new() for _ in range(m)] for _ in range(t)]; B=[[new() for _ in range(m)] for _ in range(t)]
    cache={}
    def AND(x,y):
        kk=(min(x,y),max(x,y))
        if kk not in cache:
            z=new(); S.add_clause([-z,x]); S.add_clause([-z,y]); S.add_clause([z,-x,-y]); cache[kk]=z
        return cache[kk]
    # mode: xi as a 3-bit mask over pairs (0,1),(0,2),(1,2); extra product xi * B1 with B1 free (linear unknowns)
    xi=[pix[q] for i,q in enumerate([(0,1),(0,2),(1,2)]) if mode>>i&1]
    B1=[new() for _ in range(m)] if xi else None
    for Tm in combinations(range(n),4):
        a,b,c,d=Tm; ts=[]
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for q in range(t): ts.append(AND(A[q][i],B[q][j])); ts.append(AND(A[q][j],B[q][i]))
            if xi:
                if i in xi: ts.append(B1[j])
                if j in xi: ts.append(B1[i])
        S.add_xor_clause(ts,frozenset(Tm) in Q)
    sat,sol=S.solve()
    return sat,len(Q)
if __name__=='__main__':
    ARGV343=sys.argv[1:]
    N=int(ARGV343[0]); rnd=random.Random(int(ARGV343[1])); cnt={}
    t0=time.time()
    for _ in range(N):
        basis=[rnd.randrange(1,512) for _ in range(3)]
        for mode in (0,1,7):
            r,nm=decide(basis,mode,TL=20)
            cnt[(mode,r)]=cnt.get((mode,r),0)+1
    print(cnt,'%.0fs'%(time.time()-t0))
