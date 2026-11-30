# Positive control for the order-by-order pipeline: a tensor T' WITH a known 2-product
# decomposition with genuine cancellation (pqrs = (pq)(rs) = (pr)(qs)) must pass every test.
import json, itertools, re
def lin(*idx): return {1<<i for i in idx}
def pm_(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
p=lin(4,0); q=lin(5); r=lin(6,1); s=lin(7,8)
A1=pm_(p,q); B1=pm_(r,s); A2=pm_(p,r); B2=pm_(q,s)
assert pm_(A1,B1)==pm_(A2,B2) and pm_(A1,B1)
Tp=pm_(lin(0),B1)^pm_(lin(1),A1)^pm_(lin(2),B2)^pm_(lin(3),A2)
key=[1,2,4,8]; w=33
src65=open('r65.py').read().split("bad=json.load")[0]
g={}
exec(src65,g); g['T0']=Tp
# order one and two for (key, w), copied logic
coords=g['coords']; mul=g['mul']; pc=g['pc']; pairs=g['pairs']; N=g['N']
ps,pmask,Tn=coords(key); free=[i for i in range(N) if not (pmask>>i)&1]
assert all(m&pmask for m in Tn)
C=[{m^(1<<pp) for m in Tn if (m&pmask)==(1<<pp)} for pp in ps]
T2={m for m in Tn if pc(m&pmask)==2}
tot=set()
for n,pq in enumerate(pairs):
    if (w>>n)&1: tot^=mul(C[pq[0]],C[pq[1]])
print('control order one passes:',not tot)
wm=[[0]*4 for _ in range(4)]
for n,(i,j) in enumerate(pairs):
    if (w>>n)&1: wm[i][j]=wm[j][i]=1
idx={}
def vec(P,tag):
    v=0
    for m in P:
        k=(tag,m)
        if k not in idx: idx[k]=len(idx)
        v^=1<<idx[k]
    return v
pv={}
for j in range(4):
    for k in range(4):
        for f in free:
            mono=(1<<ps[k])|(1<<f)
            v=vec(mul({1<<ps[j]},{mono}),'c'); qq=set()
            for i in range(4):
                if wm[i][j]: qq^=mul(C[i],{mono})
            v^=vec(qq,'q')
            while v:
                h=v.bit_length()-1
                if h in pv: v^=pv[h]
                else: pv[h]=v; break
t=vec(T2,'c'); ok=True
while t:
    h=t.bit_length()-1
    if h not in pv: ok=False; break
    t^=pv[h]
print('control order two passes:',ok)
# third stage: run r67b on this single survivor with T0 replaced
json.dump([[key,w]],open('ctl_survive.json','w'))
s66=open('r66.py').read().replace("exec(open('r65.py').read().split(\"bad=json.load\")[0])","exec(open('r65.py').read().split(\"bad=json.load\")[0]); T0=TPRIME").replace("r65_survive4.json","ctl_survive.json")
open('ctl_r66.py','w').write(s66)
s67=open('r67b.py').read().replace("open('r66.py')","open('ctl_r66.py')").replace("r67b_report.json","ctl_report.json")
g2={'TPRIME':Tp}
exec(compile(s67,'ctl_r67b','exec'),g2)
