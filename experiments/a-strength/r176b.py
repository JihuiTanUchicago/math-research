import json,sys,time,collections
exec(open('r163.py').read().split("def search(")[0])
w=int(sys.argv[1]); C=json.load(open('r176_C7_cands%d.json'%w)); t0=time.time(); st=collections.Counter(); sat=[]
for i,(d,r,forms,T) in enumerate(C):
    if time.time()-t0>float(sys.argv[2]): break
    ps=list(pairings(forms)); res=batch([(14,list(p),T) for p in ps],'r176w%d'%w,3); st.update(res)
    if 's SATISFIABLE' in res: sat.append((i,d,r,[list(p) for p,x in zip(ps,res) if x=='s SATISFIABLE'][0]))
print('C7 list',w,'processed',i+1,'of',len(C),dict(st),'SAT killers',len(sat),sat[:3],'%.0fs'%(time.time()-t0))
