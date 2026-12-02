# R131 checks: (1) AR is additive under direct sums and AR(<1>) = 2 - log_q(2q-1);
# (2) Markov largeness: E[bias] of a random n x n x n tensor <= 3 q^{-n} (exact enumeration, tiny n, q).
import itertools, numpy as np, math, random
exec(open('r630_gr.py').read().split('cases=[]')[0])
def AR(H,dims,p):
    cnt,N=count(H,dims,p); return N-math.log(cnt,p)
p=5
G=[(0,0,1),(1,0,2),(1,1,0)]  # small support, dims 2x2x3
a=AR(G,[2,2,3],p); u=2-math.log(2*p-1,p)
S=G+[(2,2,3),(3,3,4)]
print("AR(T)=%.4f AR(<1>)=%.4f AR(T+<2>)=%.4f  sum=%.4f"%(a,u,AR(S,[4,4,5],p),a+2*u))
for n,q in [(2,3),(2,5),(3,2)]:
    tot=0; N=0
    rng=random.Random(633)
    for _ in range(400):
        vals=[rng.randrange(q) for _ in range(n**3)]
        H=[]; # general coefficients: build count directly
        T=np.array(vals).reshape(n,n,n)
        c=0
        for x in itertools.product(range(q),repeat=n):
            M=np.einsum('a,abc->cb',np.array(x),T)%q
            # count y with M y = 0 mod q
            c+=sum(1 for y in itertools.product(range(q),repeat=n) if not ((M@np.array(y))%q).any())
        tot+=c/q**(2*n); N+=1
        if N>=400: break
    exact=((2*q**n-1)+(q**n-1)**2/q**n)/q**(2*n)
    print(f"n={n} q={q}: sampled mean bias over {N} random tensors = {tot/N:.4f}, exact expectation {exact:.4f} <= 3q^-n = {3*q**-n:.4f}")
