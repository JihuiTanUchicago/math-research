# Check Lemma SLS (R337): for random circuits with t negations, the slices
# m_j = [K >= j], K = 2R + f, built from the monotone formulas E_b / Term_i,
# are monotone, nested, and J mod 2 = f.
import random, itertools
def rand_circ(n,s,t,rng):
    gates=[]; negpos=sorted(rng.sample(range(2,s),t))
    for g in range(s):
        if g in negpos: gates.append(('NOT',rng.randrange(n+g)))
        else: gates.append((rng.choice(['AND','OR']),rng.randrange(n+g),rng.randrange(n+g)))
    return gates
def ev(gates,x,consts=None):
    v=list(x); ins=[]; k=0
    for gt in gates:
        if gt[0]=='NOT':
            ins.append(v[gt[1]]); val=(1-v[gt[1]]) if consts is None else consts[k]; k+=1
        elif gt[0]=='AND': val=v[gt[1]]&v[gt[2]]
        else: val=v[gt[1]]|v[gt[2]]
        v.append(val)
    return v[-1],ins
def rle(n,t,gates,x,b):  # [a*(x) <=_lex b] via monotone formula
    _,gin=ev(gates,x,b)  # gin[j] = g_j^{b_<j}(x)
    E=all(gin[j] for j in range(t) if b[j]==0)
    T=any(gin[i] and all(gin[j] for j in range(i) if b[j]==0) for i in range(t) if b[i]==1)
    return int(E or T)
rng=random.Random(1279); bad=0; cases=0
for trial in range(300):
    n=rng.randint(3,6); t=rng.randint(1,3); s=rng.randint(t+3,14)
    gates=rand_circ(n,s,t,rng)
    vecs=sorted(itertools.product([0,1],repeat=t),reverse=True) # rank r: R(x)=r iff a*=vecs[r]
    X=list(itertools.product([0,1],repeat=n)); M={}
    for x in X:
        f,ins=ev(gates,x); a=tuple(1-u for u in ins); R=vecs.index(a); K=2*R+f
        sl=[]
        for j in range(1,2**(t+1)):
            r=j//2
            if j%2==0: val=rle(n,t,gates,x,vecs[r])
            else:
                up=rle(n,t,gates,x,vecs[r+1]) if r+1<len(vecs) else 0
                val=int(up or (rle(n,t,gates,x,vecs[r]) and ev(gates,x,vecs[r])[0]))
            sl.append(val)
        M[x]=sl; cases+=1
        if sl!=[int(K>=j) for j in range(1,2**(t+1))]: bad+=1
    for x in X:
        for i in range(n):
            if x[i]==0:
                y=x[:i]+(1,)+x[i+1:]
                if any(M[x][j]>M[y][j] for j in range(len(M[x]))): bad+=1
print("circuits",300,"inputs",cases,"violations",bad)
