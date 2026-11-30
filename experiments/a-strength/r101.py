import json, os, subprocess, time, sys
def cnt(p):
    s=0
    for q in range(p+1,13):
        for r in range(q+1,13): s+=2**(q-1)*2**(r-2)
    return 2**p*s
C=[cnt(p) for p in range(11)]
tot=sum(C)
jobs=[]
for p in range(11):
    m=1
    while C[p]/m>2.2e8 and m<2**p: m*=2
    for r in range(m): jobs.append((p,m,r,C[p]//m))
if __name__=='__main__':
    print('total predicted',tot,'jobs',len(jobs),'max job',max(j[3] for j in jobs))
    sf='r101_parts.json'; done=json.load(open(sf)) if os.path.exists(sf) else {}
    budget=float(sys.argv[1]); t0=time.time()
    todo=[j for j in sorted(jobs,key=lambda j:-j[3]) if '%d_%d_%d'%j[:3] not in done]
    running=[]
    while (todo or running) and True:
        while todo and len(running)<2 and time.time()-t0<budget-65:
            j=todo.pop(0); pr=subprocess.Popen(['sat/killers3','13','3','0','/dev/null',str(j[0]),str(j[1]),str(j[2])],stdout=subprocess.PIPE,text=True); running.append((j,pr))
        if not running: break
        for j,pr in list(running):
            if pr.poll() is not None:
                o=pr.stdout.read().split(); done['%d_%d_%d'%j[:3]]=(int(o[o.index('subspaces')+1]),int(o[o.index('hits')+1])); running.remove((j,pr))
                json.dump(done,open(sf,'w'))
        time.sleep(1)
        if time.time()-t0>budget+20:
            for j,pr in running: pr.kill()
            break
    print('jobs done',len(done),'of',len(jobs),' subspaces',sum(v[0] for v in done.values()),'of',tot,' hits',sum(v[1] for v in done.values()),'%.0fs'%(time.time()-t0))
