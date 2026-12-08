# Round 1470: cubic GF(2) forms on the 15 edge variables of K_6, product measure p = e^(-2); null X vs planted Y = X OR 1_E(K), k = 3, 4.
# Exact biases E_X, E_Y, advantage |E_Y - E_X|/2, and the R512 bound with the mean rank of M_h on supp h.
import numpy as np, itertools, math
rng=np.random.default_rng(1470)
n=6; E=list(itertools.combinations(range(n),2)); N=len(E); idx={e:i for i,e in enumerate(E)}; p=math.exp(-2); ph=2*p*(1-p)
X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int64); w=X.sum(1); mu=p**w*(1-p)**(N-w)
def gf2rank(M):
    M=M.copy()%2; r=0; R,C=M.shape
    for c in range(C):
        piv=[i for i in range(r,R) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]
        for i in range(R):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
    return r
def val(mons,Z): return sum(Z[:,a]*Z[:,b]*Z[:,c] for a,b,c in mons)%2
def biases(mons,k):
    ex=float(np.dot(mu,1-2*val(mons,X))); ey=0.0; Ks=list(itertools.combinations(range(n),k))
    for K in Ks:
        m=np.zeros(N,np.int64)
        for e in itertools.combinations(K,2): m[idx[e]]=1
        ey+=float(np.dot(mu,1-2*val(mons,X|m)))/len(Ks)
    return ex,ey
def r512(mons):
    b=0.0; rs=0.0
    for hm in range(1<<N):
        h=X[hm]; wh=ph**h.sum()*(1-ph)**(N-h.sum()); S=np.nonzero(h)[0]
        if len(S)<2: b+=wh; continue
        M=np.zeros((N,N),np.int64)
        for (i,j,kk) in mons:
            for a,bb,c in ((i,j,kk),(j,i,kk),(kk,i,j)):
                if h[a]: M[bb,c]^=1; M[c,bb]^=1
        r=gf2rank(M[np.ix_(S,S)]); b+=wh*2.0**(-r/2); rs+=wh*r
    return b,rs
tri=[tuple(sorted((idx[(a,b)],idx[(a,c)],idx[(b,c)]))) for a,b,c in itertools.combinations(range(n),3)]
forms={"triangle parity":tri,"triangles at vertex 0":[t for t,(a,b,c) in zip(tri,itertools.combinations(range(n),3)) if a==0]}
for t in range(3): forms[f"random 20 edge-triples #{t}"]=list({tuple(sorted(rng.choice(N,3,replace=False))) for _ in range(20)})
for name,mons in forms.items():
    out=[]
    for k in (3,4):
        ex,ey=biases(mons,k); out.append(f"k={k}: E_X={ex:+.4f} E_Y={ey:+.4f} adv={abs(ey-ex)/2:.4f}")
    b,rs=r512(mons)
    print(f"{name:28s} "+"; ".join(out)+f"; R512 bound on E_X^2 = {b:.4f} (E_X^2 = {ex*ex:.4f}), mean rank of M_h on supp h = {rs:.2f}")
# activation bound: adv <= P[P(Y) != P(X)] <= Act(P) = sum over monomials m of (P[m inside X or E(K)] - p^|m|)
def act(mons,k):
    Ks=list(itertools.combinations(range(n),k)); tot=0.0
    for K in Ks:
        EK={idx[e] for e in itertools.combinations(K,2)}
        for m in mons:
            out=[e for e in m if e not in EK]; tot+=(p**len(out)-p**len(m))/len(Ks)
    return tot
def flip(mons,k):
    Ks=list(itertools.combinations(range(n),k)); tot=0.0; base=val(mons,X)
    for K in Ks:
        mm=np.zeros(N,np.int64)
        for e in itertools.combinations(K,2): mm[idx[e]]=1
        tot+=float(np.dot(mu,(val(mons,X|mm)!=base)))/len(Ks)
    return tot
print("activation bound check (adv <= P[flip] <= Act):")
for name,mons in forms.items():
    print(f"   {name:28s} "+"; ".join(f"k={k}: P[flip]={flip(mons,k):.4f} Act={act(mons,k):.4f}" for k in (3,4)))
