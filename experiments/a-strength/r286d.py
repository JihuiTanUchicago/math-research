import sys,json,time,random,subprocess,os
MYSRC=open("r274c.py").read()
exec(MYSRC.split("ps=[]")[0]); exec("def darb8"+MYSRC.split("def darb8")[1].split("random.seed(1)")[0])
import io,contextlib
exec(open('r240.py').read().split("\nif __name__=='__main__'")[0])
L=json.load(open('r275_list.json'))['list']; random.seed(2864)
for q in random.sample(range(len(L)),2):
    (nn,slots,T),F=inst(*L[q]); t0=time.time()
    try:
        res=check(nn,slots,T,'r286_%d'%q,100)
    except Exception as e:
        res=('error',repr(e)[:200])
    sz=os.path.getsize('sat/vr286_%d.cnf'%q) if os.path.exists('sat/vr286_%d.cnf'%q) else 0
    print('instance',q,'independent encoder + cdclp + rup:',res,'| cnf bytes',sz,'| %.0f s'%(time.time()-t0),flush=True)
