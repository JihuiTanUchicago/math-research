# Round 65 (b): for the second-order survivors, dimension of the affine space of degree-1
# parts, and a third-order attempt with Q^2 = 0:  sum w_ij Q_i^1 Q_j^1 = 0  on that space.
import json, itertools, time, random
exec(open('r65.py').read().split("bad=json.load")[0])
surv=json.load(open('r65_survive4.json'))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def show(v): return '+'.join(names[i] for i in range(N) if (v>>i)&1)
def showq(P): return ' + '.join('.'.join(names[i] for i in range(N) if (m>>i)&1) for m in sorted(P)) or '0'
t0=time.time(); dims={}; solved=[]; rng=random.Random(1)
for key,w in surv:
    if time.time()-t0>230: break
    ps,pm,Tn=coords(key); free=[i for i in range(N) if not (pm>>i)&1]
    C=[{m^(1<<p) for m in Tn if (m&pm)==(1<<p)} for p in ps]
    T2={m for m in Tn if pc(m&pm)==2}
    wm=[[0]*4 for _ in range(4)]
    for n,(i,j) in enumerate(pairs):
        if (w>>n)&1: wm[i][j]=wm[j][i]=1
    unk=[(j,(1<<ps[k])|(1<<f)) for j in range(4) for k in range(4) for f in free]   # 96 unknowns
    idx={}
    def vec(P,tag):
        v=0
        for m in P:
            kk=(tag,m)
            if kk not in idx: idx[kk]=len(idx)
            v^=1<<idx[kk]
        return v
    cols=[]
    for n,(j,mono) in enumerate(unk):
        v=vec(mul({1<<ps[j]},{mono}),'c')
        q=set()
        for i in range(4):
            if wm[i][j]: q^=mul(C[i],{mono})
        cols.append((v^vec(q,'q'),1<<n))
    pv={}; null=[]
    for v,c in cols:
        while v:
            h=v.bit_length()-1
            if h in pv: v^=pv[h][0]; c^=pv[h][1]
            else: pv[h]=(v,c); break
        if v==0: null.append(c)
    t=vec(T2,'c'); part=0
    while t:
        h=t.bit_length()-1; t^=pv[h][0]; part^=pv[h][1]
    d1=len(null); dims[d1]=dims.get(d1,0)+1
    def build(sol):
        Q=[set(),set(),set(),set()]
        for n,(j,mono) in enumerate(unk):
            if (sol>>n)&1: Q[j]^={mono}
        return Q
    def I2(Q):
        tot=set()
        for (i,j) in pairs:
            if wm[i][j]: tot^=mul(Q[i],Q[j])
        return tot
    # sample the affine space (exhaustive if d1 <= 12)
    tries=range(1<<d1) if d1<=12 else None
    count=0
    for it in (tries if tries is not None else range(3000)):
        sol=part
        bits=it if tries is not None else rng.getrandbits(d1)
        for b in range(d1):
            if (bits>>b)&1: sol^=null[b]
        Q=build(sol); count+=1
        if not I2(Q):
            solved.append((key,w,sol,[set(C[j])|Q[j] for j in range(4)],ps)); break
    if solved: break
print('survivors processed; distribution of dim of degree-1 solution space:',dict(sorted(dims.items())),'time %.0fs'%(time.time()-t0))
if solved:
    key,w,sol,Qs,ps=solved[0]
    print('EXACT SOLUTION with Q^2 = 0 on Lsp <',', '.join(show(x) for x in key),'> omega',bin(w))
    for j in range(4): print('   Q for r =',names[ps[j]] if True else '', ':',showq(Qs[j]))
    json.dump({'key':key,'w':w,'ps':ps,'Q':[sorted(q) for q in Qs]},open('r65_solution.json','w'))
else:
    print('no exact solution with Q^2 = 0 found in the sampled part')
