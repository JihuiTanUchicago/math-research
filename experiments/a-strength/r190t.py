import json,sys,time,collections,itertools
exec(open('r163.py').read().split("def search(")[0])
def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
def det3(g):
    a=[[g>>(3*i+j)&1 for j in range(3)] for i in range(3)]
    return (a[0][0]*(a[1][1]*a[2][2]^a[1][2]*a[2][1])^a[0][1]*(a[1][0]*a[2][2]^a[1][2]*a[2][0])^a[0][2]*(a[1][0]*a[2][1]^a[1][1]*a[2][0]))&1
GL3=[h for h in range(512) if det3(h)]
def resub(T,vars3,h):
    # substitute old variable vars3[j] -> sum_k h[j][k] * vars3[k]
    img={vars3[j]:{1<<vars3[k] for k in range(3) if h>>(3*j+k)&1} for j in range(3)}; vm=sum(1<<v for v in vars3); R=set()
    for mono in T:
        P={mono&~vm}
        for v in vars3:
            if mono>>v&1: P=pm(P,img[v])
        R^=P
    return sorted(R)
w=int(sys.argv[1]); budget=float(sys.argv[2]); W=int(sys.argv[3]); START=int(sys.argv[4]); t0=time.time(); n=14; ne=7
C=[c for f in ('r190_C7_cands0.json','r190_C7_cands1.json') for c in json.load(open(f)) if c[0]==3 and c[1]==3]
st=collections.Counter(); hits=[]; done=0; last=-1
for i,(d,r,forms,T) in enumerate(C):
    if i<START or i%W!=w: continue
    last=i
    if time.time()-t0>budget: break
    uv=forms[:3]; xv=forms[3:]
    insts=[(n,[uv[0],xv[0],uv[1],xv[1],uv[2],xv[2]],resub(T,uv,h)) for h in GL3]
    res=batch(insts,'r190_%d'%w,3); st.update(res); done+=1
    if 's SATISFIABLE' in res: hits.append((i,GL3[res.index('s SATISFIABLE')]))
print('C7 worker',w,': (3,3) killers WITH a vertex variable:',len(C),'| scanned',done,'with all 168 matchings |',dict(st),'| last index',last,'| hits',hits[:3],'%.0fs'%(time.time()-t0),flush=True)
