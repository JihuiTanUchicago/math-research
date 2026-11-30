import sys,json,time,os,itertools,collections,random,subprocess
MYARGV=list(sys.argv)
exec(open('r273.py').read().split("\nif __name__=='__main__'")[0])
def soline(P):
    t2=[]
    for t in P.T2:
        ks=[k for k in range(8) if t>>k&1]; m=(t>>8).bit_length()-1
        assert bin(t>>8).count('1')==1
        t2+= [ks[0],ks[1],m]
    return P.line()+' %d '%len(P.T2)+' '.join(map(str,t2))
def so8(lines):
    o=subprocess.run(['sat/so8'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
if __name__=='__main__':
    t0=time.time(); mode=MYARGV[1]
    S=side4()
    if mode=='validate':
        y=lambda i:1<<i
        Q=[{y(8)|y(9),y(2)|y(8)},{y(8)|y(10)},{y(11)|y(12)},{y(11)|y(13),y(0)|y(11)},{y(14)|y(15)},{y(14)|y(16)},{y(17)|y(18)},{y(17)|y(19),y(5)|y(17)}]
        Tc=set()
        for j in range(8): Tc^=pm({1<<j},Q[j])
        Pc=P8([{t&~255 for t in Tc if t&255==1<<k} for k in range(8)],[t for t in Tc if bin(t&255).count('1')==2])
        print('control (kdim zdim classes rank8classes npass first):',so8([soline(Pc)])[0],flush=True)
        random.seed(274); dep=[x for x in S if x['cls'][0]>0]; prs=[]
        while len(prs)<30:
            a=random.choice(dep); b=random.choice(S)
            if a['cls'][1]+b['cls'][1]<=a['cls'][0]+b['cls'][0]: prs.append((a,b))
        Ps=[pair(a,b) for a,b in prs]; t1=time.time(); out=so8([soline(P) for P in Ps]); t2=time.time()
        print('so8 on 30 residue pairs: %.4f s per pair | total rank-8 classes %d | passing %d'%((t2-t1)/30,sum(o[3] for o in out),sum(o[4] for o in out)))
        # cross-check with python on listed codes from fo8
        ref=fo8([P.line() for P in Ps],200); agree=0
        for P,r,o in zip(Ps,ref,out):
            pyp=sum(1 for c in r[2:] if P.test(code2B(c))=='pass'); agree+=((pyp>0)==(o[4]>0))
        print('python cross-check (any pass among first 200 B) agrees on',agree,'of 30 | sample rows',out[:4])
