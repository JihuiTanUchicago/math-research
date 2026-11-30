import json, time
exec(open('r78f.py').read().split("\nif __name__=='__main__':")[0])
cands=json.load(open('r76_pass1.json')); t0=time.time(); stats={}; alive=[]
for f,comb in cands:
    r=run2(setup(f,comb))
    key=(f,)+((r,) if isinstance(r,str) else (r[0],r[1],r[2])+((r[-1]>0,) if r[0]=='enumerated' else ()))
    stats[key]=stats.get(key,0)+1
    if not isinstance(r,str) and r[0]!='dead: 0=1': alive.append((f,comb,r))
    if time.time()-t0>270: print('TIME'); break
for k in sorted(stats): print(k,stats[k])
json.dump(alive,open('r78_alive.json','w')); print('not dead at 0=1:',len(alive),'%.0fs'%(time.time()-t0))
