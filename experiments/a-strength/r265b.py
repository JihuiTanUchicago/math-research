import sys,json,time,os
MYARGV=list(sys.argv)
exec(open('r265.py').read().split("\nif __name__=='__main__'")[0])
ri=int(MYARGV[1]); budget=float(MYARGV[2])
k3=reps[ri]; fn='r265_rep%d.json'%ri
if os.path.exists(fn): st=json.load(open(fn))
else:
    # orbit representatives via r264 machinery
    src=open('r264.py').read()
    pre=src.split("k3=reps[0]; A1=stab_image(k3); A2=stab_image(K2)")[0].split("\nif __name__=='__main__'")[-1] if False else None
    t0=time.time(); exec(src.split("t0=time.time()")[1].split("k3=reps[0];")[0])
    A1=stab_image(k3); A2=stab_image(K2); adm,total=admissible(k3,K2,maxpi=10**6)
    exec("def canon"+src.split("def canon")[1].split("items={}")[0])
    exec("def act"+src.split("def act")[1].split("mats=")[0])
    items={}; raw=[]
    for (u,cb,M) in adm:
        B=[0]*7
        for a in range(6):
            for b in range(a+1,6):
                if M[a]>>b&1:
                    x,y_=cb[a],cb[b]
                    for k in range(7):
                        if x>>k&1:
                            for l in range(7):
                                if y_>>l&1 and k!=l: B[k]^=1<<l; B[l]^=1<<k
        items[canon(u,B)]=len(raw); raw.append((u,cb,M))
    mats=[tuple(list(a)+[8,16,32,64]) for a in A1]+[tuple([1,2,4]+[x<<3 for x in b]) for b in A2]
    parent=list(range(len(raw)))
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for A in mats:
        for key,i in list(items.items()):
            j=items[act(A,*key)]; a,b=find(i),find(j)
            if a!=b: parent[max(a,b)]=min(a,b)
    repsidx=sorted({find(i) for i in range(len(raw))})
    st={'adm':len(raw),'orbits':[raw[i] for i in repsidx],'done':0,'fail':0,'other':[]}
t0=time.time()
while st['done']<len(st['orbits']) and time.time()-t0<budget:
    u,cb,M=st['orbits'][st['done']]
    n_,slots,T=instance(k3,K2,u,cb,M); r=joint(set(T))
    if r[0]=='FAIL': st['fail']+=1
    else: st['other'].append((st['done'],r[0]))
    st['done']+=1
json.dump(st,open(fn,'w'))
print('rep',ri,'admissible',st['adm'],'orbits',len(st['orbits']),'done',st['done'],'FAIL',st['fail'],'not excluded',len(st['other']),st['other'][:5],'| %.2f s per case'%((time.time()-t0)/max(1,st['done'])))
