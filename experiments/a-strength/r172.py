import json,subprocess,sys,itertools,collections
src=open('r169.py').read(); src=src[:src.index("GR={'W5'")]
src=src.replace("        out.append((d,r,forms,sorted(T)))","        out.append((d,r,forms,sorted(T))); BAS.append((NB,XB))")
BAS=[]; exec(src)
nv,ed=6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; ne=len(ed); n=15
C=candidates(nv,ed,6); cached=json.load(open('r169_prism_cands.json'))
idx=144; d,r,forms,T=C[idx]; assert [d,r,forms,T]==cached[idx],'candidate list not reproducible'
NB,XB=BAS[idx]; slots=[9,2,10,0,11,1]
open('sat/r172.q','w').write('%d '%n+' '.join(map(str,slots))+' %d '%len(T)+' '.join(map(str,T))+'\n')
o=subprocess.run(['sat/cdcl4','-q','sat/r172.q','60'],capture_output=True,text=True).stdout
print([l for l in o.split('\n') if l.startswith('s ')])
vl=' '.join(l[1:] for l in o.split('\n') if l.startswith('v'))
bits=vl.split(); 
quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i+1,n)]; nq=len(quad)
if len(bits)==1 and set(bits[0])<={'0','1'}: val=[c=='1' for c in bits[0]]
else: val=[False]*(6*nq+1); [val.__setitem__(abs(int(b))-1,int(b)>0) for b in bits if b not in ('0',) and abs(int(b))<=6*nq]
Qd=[{quad[k] for k in range(nq) if val[nq*i+k]} for i in range(6)]
# check in transformed coordinates
L=set()
for i in range(6): L^=pm({1<<slots[i]},Qd[i])
S=set()
for i in range(3): S^=pm(Qd[2*i],Qd[2*i+1])
print('transformed coords: (L) holds',L==set(T),'| (S) holds',not S)
# map back to original coordinates: new x-variable j = form XB[j] (mask over edges), new u-variable ne+j = form NB[j] (mask over vertices, shifted by ne)
def form_of(var): return {1<<e for e in range(ne) if XB[var]>>e&1} if var<ne else {1<<(ne+v) for v in range(nv) if NB[var-ne]>>v&1}
def back(P):
    R=set()
    for mono in P:
        prod={0}
        for i in range(n):
            if mono>>i&1: prod=pm(prod,form_of(i))
        R^=prod
    return R
T0={(1<<k)|(1<<(ne+v))|(1<<(ne+w)) for k,(v,w) in enumerate(ed)}
print('back-transformed T equals T_prism:',back(set(T))==T0)
lf=[form_of(s) for s in slots]; Qo=[back(q) for q in Qd]
a=1<<n; rhs=set()
for i in range(3): rhs^=pm(pm({a},lf[2*i])^Qo[2*i+1], pm({a},lf[2*i+1])^Qo[2*i])
print('ORIGINAL coordinates: a*T_prism == sum of 3 pairs:',rhs==pm({a},T0))
nm=lambda m:''.join(['x%d%d'%ed[i] for i in range(ne) if m>>i&1]+['u%d'%v for v in range(nv) if m>>(ne+v)&1])
fm=lambda P:' + '.join(nm(m) for m in sorted(P)) or '0'
for i in range(3): print('pair %d: (a*(%s) + [%s]) * (a*(%s) + [%s])'%(i+1,fm(lf[2*i]),fm(Qo[2*i+1]),fm(lf[2*i+1]),fm(Qo[2*i])))
json.dump({'forms':[sorted(f) for f in lf],'quads':[sorted(q) for q in Qo]},open('r172_prism_decomp.json','w'))
