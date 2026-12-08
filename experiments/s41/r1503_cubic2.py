"""Round 1503: further tests of C1402 (X_T >=_st Bin(nu, s^3)) on (a) triangle parity on K_5, K_6 (variables = edges,
   monomials = triangles), (b) 60 random cubics with n = 10, (c) cubics with a quadratic part Q added (to see whether a
   perturbation-robust version could carry an induction): M_T = (Q + sum_{i in T} C_i) restricted to T."""
import itertools, random, sys
sys.path.insert(0,'experiments/s41')
from r1502_cubic import rank_rows, nu, binom_tail
def XTQ(mons,Q,n,T):
    M=[0]*n
    for (a,b) in Q:
        if T>>a&1 and T>>b&1: M[a]^=1<<b; M[b]^=1<<a
    for (i,j,k) in mons:
        for a,b,c in ((i,j,k),(j,i,k),(k,i,j)):
            if T>>a&1 and T>>b&1 and T>>c&1: M[b]^=1<<c; M[c]^=1<<b
    idx=[x for x in range(n) if T>>x&1]
    return rank_rows([sum(1<<t for t,y in enumerate(idx) if M[x]>>y&1) for x in idx],len(idx))//2
def dominates(mons,Q,n,t):
    H={}
    for T in range(1<<n):
        key=(bin(T).count('1'),XTQ(mons,Q,n,T)); H[key]=H.get(key,0)+1
    for s in [0.05*i for i in range(1,21)]:
        P=[0.0]*(n+2)
        for (sz,x),c in H.items(): P[x]+=c*s**sz*(1-s)**(n-sz)
        tails=[sum(P[j:]) for j in range(n+2)]
        if any(tails[j] < binom_tail(t,s**3,j)-1e-12 for j in range(1,t+1)): return False,s
    return True,None
if __name__ == "__main__":
    for m in (5,6):
        E=list(itertools.combinations(range(m),2)); idx={e:i for i,e in enumerate(E)}
        mons=[tuple(sorted((idx[(a,b)],idx[(a,c)],idx[(b,c)]))) for a,b,c in itertools.combinations(range(m),3)]
        v=nu(mons); ok,s=dominates(mons,[],len(E),v)
        print("triangle parity on K_%d: %d variables, %d monomials, nu = %d, domination by Bin(nu, s^3): %s"%(m,len(E),len(mons),v,ok),flush=True)
    random.seed(1503); good=0; tot=0
    for trial in range(60):
        n=10; m=random.choice([3,5,8,12,20]); mons=random.sample(list(itertools.combinations(range(n),3)),m)
        ok,_=dominates(mons,[],n,nu(mons)); good+=ok; tot+=1
    print("random cubics n = 10: C1402 holds in %d/%d"%(good,tot),flush=True)
    random.seed(15031); good=0; tot=0; ex=None
    for trial in range(60):
        n=8; m=random.choice([2,3,4,6]); mons=random.sample(list(itertools.combinations(range(n),3)),m)
        Q=random.sample(list(itertools.combinations(range(n),2)),random.choice([1,2,4]))
        ok,s=dominates(mons,Q,n,nu(mons)); good+=ok; tot+=1
        if not ok and ex is None: ex=(mons,Q,s)
    print("cubic plus quadratic part, n = 8: domination by Bin(nu(C), s^3) holds in %d/%d; first failure %s"%(good,tot,ex))
