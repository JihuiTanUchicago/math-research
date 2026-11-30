# r342.py: case (5,4), step (a): for a slice c in F_2^3 \ 0 and a nonzero l in W (9-bit mask over y0,y1,y2,z0,z1,z2,w0,w1,w2),
# decide whether sigma( x * (T(c) mod l) ) <= 2 on the 9 variables x + W/l.   CryptoMiniSat.
import sys,time
from itertools import combinations
import pycryptosat
def Tslices():
    return [[frozenset((b,3+(a+b)%3,6+(a+2*b)%3)) for b in range(3)] for a in range(3)]
def Tc(c):
    s=set()
    for a in range(3):
        if c>>a&1: s^=set(Tslices()[a])
    return s
def reduce_mod(cubic,l):
    # substitute w_k -> sum of the other support variables of l (k = lowest set bit); returns set of frozensets over the 8 others
    k=(l&-l).bit_length()-1; others=[j for j in range(9) if l>>j&1 and j!=k]
    out=set()
    for mon in cubic:
        if k in mon:
            rest=mon-{k}
            for j in others:
                if j not in rest: out^={rest|{j}}
        else: out^={mon}
    return out,k
def decide(cubic,l,t=2,TL=60):
    Tb,k=reduce_mod(cubic,l)
    keep=[j for j in range(9) if j!=k]          # W/l coordinates; variable ids: 0 = x, 1+index
    vid={j:1+i for i,j in enumerate(keep)}
    Q={frozenset([0]+[vid[j] for j in mon]) for mon in Tb}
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
    for Tm in combinations(range(n),4):
        a,b,c,d=Tm; ts=[]
        for P,P2 in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            i,j=pix[P],pix[P2]
            for q in range(t): ts.append(AND(A[q][i],B[q][j])); ts.append(AND(A[q][j],B[q][i]))
        S.add_xor_clause(ts,frozenset(Tm) in Q)
    for q in range(t):
        S.add_clause([-B[q][0]])
        if q: S.add_clause([-A[q][0]])
    sat,sol=S.solve()
    return sat,len(Tb)
if __name__=='__main__':
    ARGV342=sys.argv[1:]
    c=int(ARGV342[0],2) if len(ARGV342) else 1   # bit a of c = c_a ; argument written as c2c1c0
    for l in [int(x) for x in ARGV342[1:]]:
        t0=time.time(); r,nm=decide(Tc(c),l); print('c',c,'l',l,'monomials after reduction',nm,'->',r,'%.1fs'%(time.time()-t0),flush=True)
