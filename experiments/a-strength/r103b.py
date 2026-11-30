import json, sys, time
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
bins=json.load(open('r103_bins.json')); which=int(sys.argv[1]); res=json.load(open('r103_res.json')) if __import__('os').path.exists('r103_res.json') else {}
t0=time.time()
for b in bins:
    s=tuple(b['sig'])
    if not b['reps'][0]: continue
    if which>=len(b['reps']): continue
    key='%s|%d'%(s,which)
    if key in res: continue
    Q={127^m for m in b['reps'][which]}
    st,dec,dt,last=sigma_sat(Q,7,1,45,'sev')
    r={'t1':st,'hg':hgamma(Q),'nmon':len(Q)}
    if st=='s UNSATISFIABLE':
        st2,dec2,dt2,_=sigma_sat(Q,7,2,30,'sev'); r['t2']=st2
    res[key]=r; json.dump(res,open('r103_res.json','w'))
    print(s,'rep',which,r,'%.0fs'%(time.time()-t0),flush=True)
    if time.time()-t0>235: break
