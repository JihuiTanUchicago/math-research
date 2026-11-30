import json, subprocess, time
GL=1
for i in range(7): GL*=(2**7-2**i)
bins=json.load(open('r103_bins.json')); tot=1; res={}
for b in bins:
    s=tuple(b['sig'])
    if not b['reps'][0]: continue
    w=min(b['reps'],key=len); t0=time.time()
    try: o=subprocess.run(['sat/stab7']+[str(m) for m in w],capture_output=True,text=True,timeout=60).stdout
    except subprocess.TimeoutExpired: print(s,'timeout'); res[str(s)]=None; continue
    so=int(o); assert GL%so==0,(s,so); orb=GL//so; tot+=orb; res[str(s)]=(so,orb)
    print(s,'stabiliser',so,'orbit',orb,'share %.5f'%(orb/2**35),'sample %.5f'%(b['freq']/4000),'%.1fs'%(time.time()-t0),flush=True)
print('sum of orbit sizes incl. zero:',tot,' 2^35 =',2**35,' missing',2**35-tot)
json.dump(res,open('r104_orbits.json','w'))
