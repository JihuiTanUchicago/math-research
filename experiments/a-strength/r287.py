import sys,json,time,random,subprocess,os,collections
MYARGV=list(sys.argv); MYSRC=open("r274c.py").read()
exec(MYSRC.split("ps=[]")[0]); exec("def darb8"+MYSRC.split("def darb8")[1].split("random.seed(1)")[0])
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
shard=int(MYARGV[1]); budget=float(MYARGV[2]); t0=time.time()
L=json.load(open('r275_list.json'))['list']; fn='r287_done_%d.json'%shard
done=json.load(open(fn)) if os.path.exists(fn) else {}
for q in range(shard,len(L),2):
    if str(q) in done: continue
    if time.time()-t0>budget: break
    (nn,slots,T),F=inst(*L[q]); res=check(nn,slots,T,'r287_%d'%shard,100); done[str(q)]=list(res)
    if len(done)%20==0: json.dump(done,open(fn,'w'))
json.dump(done,open(fn,'w'))
c=collections.Counter((r[0],r[1]) for r in done.values())
print('shard',shard,'done',len(done),'of',len(range(shard,len(L),2)),dict(c),'| t=%.0f'%(time.time()-t0))
