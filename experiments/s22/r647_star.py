# Key lemma test: for every 'star' S = u(x)u'(x)w + u(x)v'(x)w' + v(x)u'(x)w' in F^r (x) F^r (x) F^r,
# is Q(<r> - S) >= r - 1 ?  (Implies Q(W (+) A) <= Q(A) + 1, hence Q(W^{(+)k}) = k.)
import random, itertools, sys
exec(open('r608_sat3.py').read().split('\nif __name__')[0])
def star_minus(r,p,vecs):
    u,v,up,vp,w,wp=vecs
    T={}
    for i in range(r): T[(i,i,i)]=1
    def add(x,y,z,s):
        for i in range(r):
            for j in range(r):
                for k in range(r):
                    val=x[i]*y[j]*z[k]%p
                    if val: T[(i,j,k)]=(T.get((i,j,k),0)-s*val)%p
    add(u,up,w,1); add(u,vp,wp,1); add(v,up,wp,1)
    return {k:v for k,v in T.items() if v%p}
def Qge_coef(r,T,q,p):
    # expand coefficients as repeated cells is not valid mod p in general; encode coefficient c by c copies (c < p)
    cells=[]
    for k,c in T.items(): cells+= [k]*c
    return Qge_sat([r,r,r],cells,q,p)
p=int(sys.argv[1]); r=int(sys.argv[2]); N=int(sys.argv[3]); rng=random.Random(p*100+r)
bad=0
for t in range(N):
    vecs=[[rng.randrange(p) for _ in range(r)] for _ in range(6)]
    T=star_minus(r,p,vecs)
    ok=Qge_coef(r,T,r-1,p)
    if not ok: bad+=1; print("COUNTEREXAMPLE",vecs,flush=True)
print(f"p={p} r={r}: Q(<r>-S) >= r-1 failed {bad}/{N}")
