# Simulated annealing over F_2 for a restriction of <n,n,n> to <q> with X_i = sum_s a b^T, Z_i = sum_s c d^T,
# started from an induced matching (unit vectors) plus random extra pairs. Success iff diag products are
# independent modulo the span of off-diagonal products.
import random, sys, time, math
sys.path.insert(0,'experiments/s22')
from r885_search import rank, mat_from_terms, prod
n=int(sys.argv[1]); q=int(sys.argv[2]); s=int(sys.argv[3]); T=float(sys.argv[4]); seed=int(sys.argv[5])
random.seed(seed)
import r885_search as M; M.n=n
# induced matching triples (G, r, c) for n=4 from R213 (r873_im_n4.txt): cells ((i,j),(j,k),(k,i)) -> G=j, r=i, c=k
IM4=[((0,0),(0,2),(2,0)),((0,1),(1,0),(0,0)),((1,0),(0,3),(3,1)),((1,2),(2,0),(0,1)),((1,3),(3,1),(1,1)),((2,1),(1,3),(3,2)),((2,3),(3,2),(2,2)),((3,1),(1,1),(1,3)),((3,2),(2,2),(2,3))]
def start():
    st=[[],[]]
    for (i,j),(_,k),_ in IM4[:min(q,9)]:
        st[0].append([(1<<j,1<<i)]+[(0,0)]*(s-1)); st[1].append([(1<<j,1<<k)]+[(0,0)]*(s-1))
    while len(st[0])<q:
        st[0].append([(random.randrange(16),random.randrange(16)) for _ in range(s)]); st[1].append([(random.randrange(16),random.randrange(16)) for _ in range(s)])
    return st
def score(st):
    Xs=[mat_from_terms(t) for t in st[0]]; Zs=[mat_from_terms(t) for t in st[1]]
    off=[prod(Xs[i],Zs[j]) for i in range(q) for j in range(q) if i!=j]
    rk,basis=rank(off); rk2,_=rank(basis+[prod(Xs[i],Zs[i]) for i in range(q)])
    return (rk2-rk)*100-rk
t0=time.time(); best=-10**9; restarts=0
while time.time()-t0<T:
    st=start(); sc=score(st); temp=30.0; restarts+=1
    for it in range(20000):
        if time.time()-t0>T: break
        side=random.randrange(2); i=random.randrange(q); k=random.randrange(s); w=random.randrange(2)
        old=st[side][i][k]; new=list(old); new[w]=random.randrange(16); st[side][i][k]=tuple(new)
        sc2=score(st)
        if sc2>=sc or random.random()<math.exp((sc2-sc)/temp): sc=sc2
        else: st[side][i][k]=old
        temp=max(0.5,temp*0.9997)
        if sc>best:
            best=sc; print(f"t={time.time()-t0:.0f}s restart {restarts} best rank-gap {sc//100 if sc>=0 else (sc+99)//100} (score {sc})",flush=True)
        if sc>=q*100-16: 
            if (sc+16)//100>=q: print("FOUND",st,flush=True); sys.exit(0)
print("final best score",best,"restarts",restarts)
