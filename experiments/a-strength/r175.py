import json,sys,time,collections
exec(open('r163.py').read().split("def search(")[0])
name,cf,w,budget,mode=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
n={'prism':15,'W5':16}[name]; C=json.load(open(cf)); t0=time.time()
idx=[i for i,c in enumerate(C) if c[0]==3 and c[1]==3]
if mode=='known':
    K=[x['i'] for f in ('r174_out0.json','r174_out1.json') for x in json.load(open(f)) if x['sat']]; idx=K
elif mode.startswith('step'): idx=idx[::int(mode[4:])]
st=collections.Counter(); ks=0; done=0; sat=[]
for j,i in enumerate(idx):
    if j%2!=w: continue
    if time.time()-t0>budget: break
    d,r,forms,T=C[i]; ps=list(pairings(forms)); res=batch([(n,list(p),T) for p in ps],'r175%s%d%s'%(name,w,mode),3); st.update(res); done+=1
    if 's SATISFIABLE' in res: ks+=1; sat.append((i,[list(p) for p,x in zip(ps,res) if x=='s SATISFIABLE'][0]))
print(name,cf,mode,'worker',w,': killers done',done,'of',len(idx)//2,'| SAT killers',ks,'|',dict(st),'| first SAT',sat[:2],'%.0fs'%(time.time()-t0),flush=True)
