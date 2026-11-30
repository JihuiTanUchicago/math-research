# Round 57(a): brute-force check of Theorem M on constructed decompositions with
# sum W_i = 0: degree of E(T) must be <= 3s, where T = sum l_i B_i + m_i A_i.
import random, itertools
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
def padd(*Ps):
    out=set()
    for P in Ps: out^=P
    return out
def E(F):
    out={0}
    for m in F: out=out^pmul(out,{m})
    return out
rng=random.Random(12)
def lin(N):
    while True:
        s={1<<i for i in range(N) if rng.random()<0.4}
        if s: return s
def tri(N):   # Lemma L piece: A = x y, B = x p + y q
    x,y,p,q=lin(N),lin(N),lin(N),lin(N)
    return [(pmul(x,y),padd(pmul(x,p),pmul(y,q)))]
def c4(N):    # pqrs = (pq)(rs) = (pr)(qs)
    p,q,r,s=lin(N),lin(N),lin(N),lin(N)
    return [(pmul(p,q),pmul(r,s)),(pmul(p,r),pmul(q,s))]
def refac(N): # A(B+C) + AB + AC = 0
    rq=lambda: {(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2) if rng.random()<0.3}
    A,B,C=rq(),rq(),rq()
    return [(A,padd(B,C)),(A,B),(A,C)]
bad=0; tot=0; stats=[]
for name,build in [('C4 pair',lambda N:c4(N)),('two triangle pieces',lambda N:tri(N)+tri(N)),
                   ('triangle + C4 pair',lambda N:tri(N)+c4(N)),('refactorisation triple',lambda N:refac(N)),
                   ('C4 pair + C4 pair',lambda N:c4(N)+c4(N))]:
    for _ in range(6):
        N=10 if name!='C4 pair + C4 pair' else 11
        pairs=build(N); s=len(pairs)
        W=set()
        for A,B in pairs: W^=pmul(A,B)
        assert not W
        T=set()
        for A,B in pairs: T^=padd(pmul(lin(N),B),pmul(lin(N),A))
        if not T: continue
        deg=max(bin(m).count('1') for m in E(T))
        tot+=1; bad+=(deg>3*s); stats.append((name,s,deg))
print('violations',bad,'/',tot)
for name in sorted(set(x[0] for x in stats)):
    print(name,'s =',[x[1] for x in stats if x[0]==name][0],' degrees of E(T):',[x[2] for x in stats if x[0]==name])
