import sys
exec(open('r297b.py').read().split("insts=[(20,SL")[0])
import json
import os
done=json.load(open('r298a_done.json')) if os.path.exists('r298a_done.json') else {}; t0=time.time()
items=[('L%d'%l,forms(l)) for l in range(256)]+[('R%d%d'%(a,b),[rot(f,a,b) for f in forms()]) for a in range(5) for b in range(5)]
for name,F in items:
    if name in done: continue
    done[name]=list(check(20,SL,sorted(build(F)),'r298a',100))
    if len(done)%10==0: json.dump(done,open('r298a_done.json','w'))
json.dump(done,open('r298a_done.json','w'))
print(len(done),dict(collections.Counter((r[0],r[1]) for r in done.values())),'t=%.0f'%(time.time()-t0))
