import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv); MYSRC=open("r274c.py").read()
exec(MYSRC.split("ps=[]")[0]); exec("def darb8"+MYSRC.split("def darb8")[1].split("random.seed(1)")[0])
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
st=json.load(open('r275_list.json')); L=st['list']; fn='r276_done_%d.json'%shard
done=json.load(open(fn)) if os.path.exists(fn) else {}
todo=[q for q in range(st['done'],len(L)) if q%2==shard and str(q) not in done]
while todo and time.time()-t0<budget:
    chunk=todo[:6]; todo=todo[6:]
    res=batchN([inst(*L[q])[0] for q in chunk],'r276_%d'%shard,30,8)
    assert len(res)==len(chunk)
    for q,r in zip(chunk,res): done[str(q)]=r
    json.dump(done,open(fn,'w'))
print('shard',shard,'done',len(done),'remaining',len(todo),dict(collections.Counter(done.values())),'non-UNSAT:',[q for q,r in done.items() if r!='s UNSATISFIABLE'][:10],'| t=%.0f'%(time.time()-t0))
