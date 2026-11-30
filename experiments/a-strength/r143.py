import random, itertools, time, sys, collections, json, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=11; t0=time.time(); w=int(sys.argv[2])
C=set(map(int,open('r141_house.txt').read().split()))
k4=sorted(tuple(int(x) for x in ln.split()) for ln in open('r141_k4.txt') if ln.strip()); random.Random(1).shuffle(k4)
SF='r143_state_%d.json'%w; st=json.load(open(SF)) if os.path.exists(SF) else {'done':[b for b in range(6) if b%2==w],'unsat':0,'unk':[],'sat':None}
nb=(len(k4)+39)//40
for b in range(nb):
    if b%2!=w or b in st['done']: continue
    if time.time()-t0>float(sys.argv[1]) or st['sat'] is not None: break
    i=b*40; insts=[]; idx=[]
    for j,B in enumerate(k4[i:i+40]):
        Tc,L=coordinatise(C,list(B))
        for m,M in enumerate(F28): insts.append(([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M))); idx.append((i+j,m))
    sts=bsat(insts,'r143w%d'%w,tl=5); assert len(sts)==len(insts)
    for a,s in zip(idx,sts):
        if s=='s UNSATISFIABLE': st['unsat']+=1
        elif s=='s SATISFIABLE': st['sat']=a
        else: st['unk'].append(a)
    st['done'].append(b); json.dump(st,open(SF,'w'))
    print(len(st['done']),nb,st['unsat'],len(st['unk']),st['sat'],'%.0fs'%(time.time()-t0),flush=True)
