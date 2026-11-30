import random, itertools, time, sys, collections, json, subprocess, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9; t0=time.time()
C=set(json.load(open('r117_C.json'))); k4=killers(C,4); random.Random(1).shuffle(k4)
SF='r123_state.json'; st=json.load(open(SF)) if os.path.exists(SF) else {'next':0,'unsat':0,'other':[]}
while st['next']<680 and time.time()-t0<float(sys.argv[1]):
    i=st['next']; insts=[]; idx=[]
    for j,B in enumerate(k4[i:i+40]):
        Tc,L=coordinatise(C,B)
        for m,M in enumerate(F28): insts.append(([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M))); idx.append((i+j,m))
    sts=bsat(insts,'r123',tl=30); assert len(sts)==len(insts)
    for a,s in zip(idx,sts):
        if s=='s UNSATISFIABLE': st['unsat']+=1
        else: st['other'].append([a[0],a[1],s])
    st['next']=i+40; json.dump(st,open(SF,'w')); print(st['next'],st['unsat'],st['other'],'%.0fs'%(time.time()-t0),flush=True)
