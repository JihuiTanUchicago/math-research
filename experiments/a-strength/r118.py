import random, itertools, time, sys, collections, json, subprocess, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9; t0=time.time()
C=set(json.load(open('r117_C.json'))); k4=killers(C,4); random.Random(1).shuffle(k4); assert len(k4)==3247
SF='r118_state.json'
st=json.load(open(SF)) if os.path.exists(SF) else {'next':680,'unsat':19032,'unk_old':8,'unk':[],'sat':None}
while st['next']<len(k4) and time.time()-t0<float(sys.argv[1]) and st['sat'] is None:
    i=st['next']; insts=[]; idx=[]
    for j,B in enumerate(k4[i:i+40]):
        Tc,L=coordinatise(C,B)
        for m,M in enumerate(F28): insts.append(([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M))); idx.append((i+j,m))
    sts=bsat(insts,'r118',tl=5); assert len(sts)==len(insts),(len(sts),len(insts))
    for (a,s) in zip(idx,sts):
        if s=='s UNSATISFIABLE': st['unsat']+=1
        elif s=='s SATISFIABLE': st['sat']=a
        else: st['unk'].append(a)
    st['next']=min(i+40,len(k4)); json.dump(st,open(SF,'w'))
    print(st['next'],st['unsat'],len(st['unk']),st['sat'],'%.0fs'%(time.time()-t0),flush=True)
