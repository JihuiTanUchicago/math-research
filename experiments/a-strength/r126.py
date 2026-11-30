import json,subprocess,sys,time
exec(open('r113b.py').read().split("\nif __name__=='__main__':")[0]); NVc=9
def sp(B):
    S={0}
    for b in B: S|={s^b for s in S}
    return frozenset(S)
def chk(C,name):
    for k in (1,2,3,4):
        t=time.time(); p=subprocess.run(['sat/kind','9',str(k)]+[str(m) for m in sorted(C)],capture_output=True,text=True)
        new={sp([int(x) for x in l.split()]) for l in p.stdout.strip().split('\n') if l.strip()}
        old={sp(B) for B in killers(C,k)}
        print(name,'dim',k,p.stderr.strip(),'| kgen',len(old),'| symmetric difference',len(new^old),'%.0fs'%(time.time()-t),flush=True)
chk(set(json.load(open('r117_C.json'))),'r117_C')
chk(set(json.load(open('r125_control.json'))['C2']),'control')
