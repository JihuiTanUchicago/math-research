# Auditor script (run 111): Sections 319-323 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R501-R503).
# python3 audit_r1458_r1462_checks.py      (about 1 minute)
import itertools, math, random
from fractions import Fraction as Fr
p=math.exp(-2); q=1-2*p
# --- R501 (i): exact Delta(S) by enumeration of K, against 2 min(P[a>=1], q^(s-C(k,2))) and 2 s k(k-1)/(n(n-1))
def delta(n,k,S):
    tot=0.0; Ks=list(itertools.combinations(range(n),k))
    for K in Ks:
        Kset=set(K); a=sum(1 for (u,v) in S if u in Kset and v in Kset)
        tot+=(-1)**a*q**(len(S)-a)
    return tot/len(Ks)-q**len(S)
def pa1(n,k,S):
    Ks=list(itertools.combinations(range(n),k))
    return sum(1 for K in Ks if any(u in K and v in K for (u,v) in S))/len(Ks)
random.seed(1); worst=0
for (n,k) in [(7,3),(8,3),(9,4)]:
    E=list(itertools.combinations(range(n),2))
    for trial in range(300):
        s=random.randint(1,len(E)); S=random.sample(E,s)
        d=abs(delta(n,k,S)); b1=2*min(pa1(n,k,S),q**(s-k*(k-1)//2)); b2=2*s*k*(k-1)/(n*(n-1))
        assert d<=b1+1e-12, (n,k,S,d,b1)
        assert d<=max(b2, 2*q**(s-k*(k-1)//2))+1e-12
        worst=max(worst,d/b1)
print("R501(i): 900 random S, |Delta| <= 2 min(P[a>=1], q^(s-C(k,2))) holds; max ratio %.3f"%worst)
for (n,k) in [(10**4,16),(10**6,63),(10**6,501)]:
    print("  single edge |Delta| = 2(1-p)k(k-1)/(n(n-1)) = %.3e"%(2*(1-p)*k*(k-1)/(n*(n-1))))
# --- R501 (iii)-(iv): l1 norm of (-1)^P for quadratic P equals 2^r (so 2^(r+1/2) is a valid bound)
def wht(v):
    v=v[:]; h=1; N=len(v)
    while h<N:
        for i in range(0,N,2*h):
            for j in range(i,i+h): v[j],v[j+h]=v[j]+v[j+h],v[j]-v[j+h]
        h*=2
    return v
def rank2(rows):
    rows=rows[:]; r=0
    for c in range(16):
        pv=next((i for i in range(r,len(rows)) if rows[i]>>c&1),None)
        if pv is None: continue
        rows[r],rows[pv]=rows[pv],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>c&1: rows[i]^=rows[r]
        r+=1
    return r
def evalP(quad,lin,x,N):
    v=bin(lin&x).count("1")&1
    for (i,j) in quad:
        v^=(x>>i&1)&(x>>j&1)
    return v
N=6; pairs=list(itertools.combinations(range(N),2)); ok=True
for trial in range(200):
    quad=[e for e in pairs if random.random()<random.choice([.15,.3,.5])]; lin=random.randrange(1<<N)
    rows=[0]*N
    for (i,j) in quad: rows[i]|=1<<j; rows[j]|=1<<i
    r=rank2(rows)//2
    l1=sum(abs(c) for c in wht([(-1)**evalP(quad,lin,x,N) for x in range(1<<N)]))/2**N
    ok&=abs(l1-2**r)<1e-9
print("R501(iii)/(iv): Fourier l1 norm of (-1)^P equals 2^r on 200 random quadratic forms (N=6):",ok)
# --- R502 (i)
for pp in [0.01,0.1,p,0.3,0.5]:
    g=[1-2*pp*pp,1-2*pp+2*pp*pp,1-4*pp+2*pp*pp]
    # brute force
    def gb(al,be): return sum((-1)**((u&v)^(al&u)^(be&v))*(pp if u else 1-pp)*(pp if v else 1-pp) for u in (0,1) for v in (0,1))
    assert abs(gb(0,0)-g[0])<1e-12 and abs(gb(1,0)-g[1])<1e-12 and abs(gb(1,1)-g[2])<1e-12 and max(map(abs,g))<=g[0]+1e-15
print("R502(i): pair values confirmed; (1-2p^2) at p=e^-2 = %.5f, -ln = %.5f, 1/that = %.2f"%(1-2*p*p,-math.log(1-2*p*p),-1/math.log(1-2*p*p)))
# --- C1376 directly, ALL quadratic forms with all linear parts on N<=5 variables, several p (independent of the coupling)
def biased_bias(tab,N,pp):
    w=[1.0]
    for i in range(N): w=w+[x*pp/(1-pp) for x in w]   # weight ratio by bit i
    Z=(1-pp)**N
    return sum(((-1)**tab[x])*w[x] for x in range(1<<N))*Z
for N in (3,4,5):
    pairs=list(itertools.combinations(range(N),2)); worst=0; cnt=0
    for qm in range(1<<len(pairs)):
        quad=[pairs[i] for i in range(len(pairs)) if qm>>i&1]
        rows=[0]*N
        for (i,j) in quad: rows[i]|=1<<j; rows[j]|=1<<i
        r=rank2(rows)//2
        qt=[evalP(quad,0,x,N) for x in range(1<<N)]
        for lin in range(1<<N):
            tab=[qt[x]^(bin(lin&x).count("1")&1) for x in range(1<<N)]
            for pp in (0.05,p,0.25,0.4,0.5):
                b=abs(biased_bias(tab,N,pp)); t=(1-2*pp*pp)**r; cnt+=1
                assert b<=t+1e-12,(N,quad,lin,pp,b,t)
                worst=max(worst,b/t)
    print("C1376 direct: N=%d, %d (form, linear part, p) triples, no violation, max ratio %.6f"%(N,cnt,worst))
# --- R503 (iii): paths: exact biased bias equals coupling value f(A); K8
def f_of(rows,N,qq):
    tot=0
    for S in range(1<<N):
        sub=[rows[i]&S for i in range(N) if S>>i&1]; s=bin(S).count("1")
        tot+=qq**s*(1-qq)**(N-s)*2**(-rank2(sub)/2)
    return tot
for name,N,quad in [("P4",4,[(0,1),(1,2),(2,3)]),("P6",6,[(i,i+1) for i in range(5)]),("IP4",8,[(2*i,2*i+1) for i in range(4)]),("K8",8,list(itertools.combinations(range(8),2)))]:
    rows=[0]*N
    for (i,j) in quad: rows[i]|=1<<j; rows[j]|=1<<i
    ex=max(abs(biased_bias([evalP(quad,lin,x,N) for x in range(1<<N)],N,p)) for lin in ([0] if N==8 else range(1<<N)))
    print("R503(iii) %s: exact |E_p| (max over linear parts if N<8) = %.5f, coupling f(A) = %.5f, target = %.5f"%(name,ex,f_of(rows,N,2*p),(1-2*p*p)**(rank2(rows)/2)))
