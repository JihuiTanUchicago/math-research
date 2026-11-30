# Round 66: exhaustive third-order test with Q^2 = 0 on second-order survivors.
import json, itertools, time, sys
exec(open('r65.py').read().split("bad=json.load")[0]); T0=TPRIME
surv=json.load(open('ctl_survive.json'))
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
def setup(key,w):
    ps,pm,Tn=coords(key); free=[i for i in range(N) if not (pm>>i)&1]
    C=[{m^(1<<p) for m in Tn if (m&pm)==(1<<p)} for p in ps]
    T2={m for m in Tn if pc(m&pm)==2}
    wm=[[0]*4 for _ in range(4)]
    for n,(i,j) in enumerate(pairs):
        if (w>>n)&1: wm[i][j]=wm[j][i]=1
    unk=[(j,(1<<ps[k])|(1<<f)) for j in range(4) for k in range(4) for f in free]
    idx={}
    def vec(P,tag):
        v=0
        for m in P:
            kk=(tag,m)
            if kk not in idx: idx[kk]=len(idx)
            v^=1<<idx[kk]
        return v
    pv={}; null=[]
    for n,(j,mono) in enumerate(unk):
        v=vec(mul({1<<ps[j]},{mono}),'c'); q=set()
        for i in range(4):
            if wm[i][j]: q^=mul(C[i],{mono})
        v^=vec(q,'q'); c=1<<n
        while v:
            h=v.bit_length()-1
            if h in pv: v^=pv[h][0]; c^=pv[h][1]
            else: pv[h]=(v,c); break
        if v==0: null.append(c)
    t=vec(T2,'c'); part=0
    while t:
        h=t.bit_length()-1; t^=pv[h][0]; part^=pv[h][1]
    def build(sol):
        Q=[set(),set(),set(),set()]
        for n,(j,mono) in enumerate(unk):
            if (sol>>n)&1: Q[j]^={mono}
        return Q
    qi={}
    def qv(P):
        v=0
        for m in P:
            if m not in qi: qi[m]=len(qi)
            v^=1<<qi[m]
        return v
    def q(X):
        tot=set()
        for (i,j) in pairs:
            if wm[i][j]: tot^=mul(X[i],X[j])
        return qv(tot)
    def P(X,Y):
        tot=set()
        for (i,j) in pairs:
            if wm[i][j]: tot^=mul(X[i],Y[j]); tot^=mul(Y[i],X[j])
        return qv(tot)
    return ps,C,part,null,build,q,P
t0=time.time(); done={18:0,22:0,35:0}; total={18:0,22:0,35:0}; found=None; points=0
order=[]
for key,w in surv:
    order.append((key,w))
res=[]
for key,w in order:
    ps,C,part,null,build,q,P=setup(key,w)
    d=len(null); total[d]+=1
    res.append((d,key,w))
res.sort(key=lambda x:x[0])
for d,key,w in res:
    if time.time()-t0>245: break
    ps,C,part,null,build,q,P=setup(key,w)
    Xp=build(part); Ns=[build(n) for n in null]
    base=q(Xp)
    lin=[P(Xp,Nb)^q(Nb) for Nb in Ns]
    bil=[[P(Ns[b],Ns[c]) if b!=c else 0 for c in range(d)] for b in range(d)]
    # drop directions that never change the value
    act=[b for b in range(d) if lin[b] or any(bil[b])]
    da=len(act)
    if da>24:
        continue
    g=[lin[b] for b in act]; B=[[bil[b][c] for c in act] for b in act]
    val=base; cur=0
    if val==0: found=(key,w,part); break
    hit=False
    for step in range(1,1<<da):
        b=(step&-step).bit_length()-1
        val^=g[b]; cur^=1<<b
        row=B[b]
        for c in range(da):
            if row[c]: g[c]^=row[c]
        if val==0:
            sol=part
            for i in range(da):
                if (cur>>i)&1: sol^=null[act[i]]
            found=(key,w,sol); hit=True; break
        if (step&0xFFFF)==0 and time.time()-t0>245: break
    else:
        done[d]+=1; points+=1<<da; continue
    if hit: break
    break
print('survivors by dimension',total,'; exhausted',done,'; points enumerated',points,'time %.0fs'%(time.time()-t0))
if found:
    key,w,sol=found
    ps,C,part,null,build,q,P=setup(key,w)
    Q1=build(sol); Qs=[set(C[j])|Q1[j] for j in range(4)]
    print('ZERO FOUND on Lsp',[names[p] for p in ps] if all(k==(1<<p) for k,p in zip(sorted(key),sorted(ps))) else key,'omega',bin(w))
    json.dump({'key':key,'w':w,'ps':ps,'Q':[sorted(x) for x in Qs]},open('r66_solution.json','w'))
    def showq(Pp): return ' + '.join('.'.join(names[i] for i in range(N) if (m>>i)&1) for m in sorted(Pp)) or '0'
    for j in range(4): print('  Q[%d] (coefficient of r_%d, pivot %s) = %s'%(j,j,names[ps[j]],showq(Qs[j])))
else:
    print('no zero found in the part covered')
