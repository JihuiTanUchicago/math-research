import sys,json,time,os,collections,subprocess,itertools
exec(open('r284.py').read().split("\nif __name__=='__main__'")[0])
N13=13; T13=set(T0)|{7<<10}
X_,U_,V_=1<<10,1<<11,1<<12
def line13(g):
    T=conv(T13,N13,list(g)); C=[[] for _ in range(6)]; T2=[]
    for t in T:
        K=t&63; c=bin(K).count('1'); assert c>=1, 'not a killer'
        if c==1: C[K.bit_length()-1].append(t>>6)
        elif c==2:
            ks=[k for k in range(6) if K>>k&1]; fr=t>>6; assert bin(fr).count('1')==1; T2+=[ks[0],ks[1],fr.bit_length()-1]
    return ' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
def so6(lines,allc=False):
    env=dict(os.environ)
    if allc: env['SO8ALL']='1'
    o=subprocess.run(['sat/so6'],input='\n'.join(lines)+'\n',capture_output=True,text=True,env=env).stdout.split('\n')
    return [list(map(int,l.split())) for l in o if l.strip()]
def classes(K):
    Sp=set(span(list(K))); return sorted(set(min(z^s for s in Sp) for z in range(1,1024))-{0})
if __name__=='__main__':
    t0=time.time()
    # control
    y=lambda i:1<<i
    Q=[{y(6)|y(7),y(2)|y(6)},{y(6)|y(8)},{y(9)|y(10)},{y(9)|y(11),y(0)|y(9)},{y(12)|y(7)},{y(12)|y(8)}]
    assert not (pm(Q[0],Q[1])^pm(Q[2],Q[3])^pm(Q[4],Q[5]))
    Tc=set()
    for j in range(6): Tc^=pm({1<<j},Q[j])
    C=[[t>>6 for t in Tc if t&63==1<<k] for k in range(6)]; T2=[]
    for t in Tc:
        if bin(t&63).count('1')==2: ks=[k for k in range(6) if t>>k&1]; T2+=[ks[0],ks[1],(t>>6).bit_length()-1]
    cl=' '.join('%d '%len(c)+' '.join(map(str,c)) for c in C)+' %d '%(len(T2)//3)+' '.join(map(str,T2))
    print('control (planted 3-pair decomposition): [kdim, zdim, classes, rank-6 classes, passes, first]',so6([cl])[0],flush=True)
    R3=[[v(0),v(7),v(9)],[v(0,5),v(7),v(9)],[v(0,5,6),v(7),v(9)],[v(5),v(6),v(8)],[v(5),v(6,7),v(8)]]
    S4=json.load(open('r273_side4.json')); reps4=json.load(open('r274_reps.json')); reps5=json.load(open('r278_reps5.json'))
    K3all=rd('r242_C5_k3.txt'); L3=rd('r283_ess3.txt')
    def gen():
        for K in K3all: yield '(3,3,0)',list(K)+[X_,U_,V_]
        for i in reps4: yield '(4,2,0)',list(S4[i]['k'])+[X_,U_]
        for K in reps5: yield '(5,1,0)',list(K)+[X_]
        for K in R3:
            for x1 in classes(K): yield '(3,2,1)',list(K)+[X_,U_,x1|V_]
        for i in reps4:
            K=S4[i]['k']
            for x1 in classes(K): yield '(4,1,1)',list(K)+[X_,x1|U_]
        for K in R3:
            cl=classes(K); Sp=set(span(list(K))); red=lambda z: min(z^s for s in Sp); seen=set()
            for a in cl:
                for b in cl:
                    if a<b:
                        key=tuple(sorted((a,b,red(a^b))))
                        if key in seen: continue
                        seen.add(key); yield '(3,1,2)',list(K)+[X_,a|U_,b|V_]
        # (3,0,3): dihedral reps of the 4285
        eidx={frozenset(e):k for k,e in enumerate(C5)}; tabs=[]
        for sg in (1,-1):
            for t in range(5):
                pv=[(sg*i+t)%5 for i in range(5)]; p=[0]*10
                for k,(a,b) in enumerate(C5): p[k]=eidx[frozenset((pv[a],pv[b]))]
                for i in range(5): p[5+i]=5+pv[i]
                tabs.append([sum(1<<p[w] for w in range(10) if x>>w&1) for x in range(1024)])
        seen=set()
        for K in L3:
            Sp=span(list(K)); key=min(tuple(sorted(tb[z] for z in Sp)) for tb in tabs)
            if key in seen: continue
            seen.add(key); b,_=essbasis(K); yield '(3,0,3)',list(K)+[b[0]|X_,b[1]|U_,b[2]|V_]
    stats=collections.defaultdict(lambda: {'killers':0,'kdim':collections.Counter(),'rank6':0,'pass':0,'flags':0}); passing=[]; buf=[]
    def flush():
        global buf
        if not buf: return
        out=so6([line13(g) for _,g in buf],True)
        for (cls,g),o in zip(buf,out):
            s=stats[cls]; s['killers']+=1; s['kdim'][o[0]]+=1
            if o[2]<0: s['flags']+=1; continue
            s['rank6']+=o[3]; s['pass']+=o[4]
            for c in o[6:]: passing.append([g,c])
        buf=[]
    for item in gen():
        buf.append(item)
        if len(buf)>=2000: flush()
        if time.time()-t0>430: break
    flush()
    for cls,s in stats.items(): print(cls,'killers',s['killers'],'| kernel dims',sorted(s['kdim'].items()),'| rank-6 classes',s['rank6'],'| second-order passes',s['pass'],'| flags',s['flags'],flush=True)
    json.dump(passing,open('r294_list.json','w')); print('passing arrangements listed:',len(passing),'| t=%.0f'%(time.time()-t0))
