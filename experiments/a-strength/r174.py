import json,subprocess,sys,itertools,collections,time
src=open('r169.py').read(); src=src[:src.index("GR={'W5'")]
src=src.replace("        out.append((d,r,forms,sorted(T)))","        out.append((d,r,forms,sorted(T))); BAS.append((NB,XB))")
BAS=[]; exec(src)
nv,ed=6,[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)]; ne=len(ed); n=15
C=candidates(nv,ed,6); w=int(sys.argv[1]); budget=float(sys.argv[2]); t0=time.time(); out=[]
def feat(kb):
    ech=[]
    for b in sorted(kb,reverse=True):
        for e in ech:
            if b^e<b: b^=e
        ech.append(b); ech.sort(reverse=True)
    def red(x):
        for e in ech:
            if x^e<x: x^=e
        return x
    img=[red(1<<v) for v in range(nv)]
    nz=sorted(set(i for i in img if i))
    fold=len(span(nz))==1<<len(nz)          # distinct nonzero images independent: a genuine vertex partition
    dead=[e for e in ed if img[e[0]]==0 or img[e[1]]==0 or img[e[0]]==img[e[1]]]
    match=len({v for e in dead for v in e})==2*len(dead)
    classes=sorted(sorted(v for v in range(nv) if img[v]==i) for i in set(img))
    zero=[v for v in range(nv) if img[v]==0]
    live=collections.Counter(tuple(sorted((img[a],img[b]))) for a,b in ed if (a,b) not in dead)
    return fold,len(dead),match,classes,zero,sorted(live.values())
k=0
for i,(d,r,forms,T) in enumerate(C):
    if (d,r)!=(3,3): continue
    k+=1
    if k%2!=w: continue
    if time.time()-t0>budget: break
    ps=list(pairings(forms)); res=batch([(n,list(p),T) for p in ps],'r174_%d'%w,3)
    sat=[p for p,x in zip(ps,res) if x=='s SATISFIABLE']
    f=feat(BAS[i][0][:3]); out.append({'i':i,'sat':len(sat),'pair':[list(p) for p in sat[:2]],'fold':f[0],'ndead':f[1],'match':f[2],'classes':f[3],'zero':f[4],'mult':f[5]})
json.dump(out,open('r174_out%d.json'%w,'w')); print('worker',w,'done',len(out),'of type (3,3), last index',out[-1]['i'] if out else None)
