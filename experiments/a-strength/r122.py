import random, itertools, time, sys, collections, json, subprocess, os
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=9; t0=time.time()
C=set(json.load(open('r117_C.json'))); k4=killers(C,4); random.Random(1).shuffle(k4)
unk=[tuple(x) for x in json.load(open('r118_state.json'))['unk']]
SF='r122_state.json'; st=json.load(open(SF)) if os.path.exists(SF) else {}
tl=int(sys.argv[2])
for (ki,m) in unk:
    key='%d,%d'%(ki,m)
    if st.get(key) in ('s UNSATISFIABLE','s SATISFIABLE'): continue
    if time.time()-t0>float(sys.argv[1]): break
    Tc,L=coordinatise(C,k4[ki]); t1=time.time()
    r=bsat([([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,F28[m]))],'r122',tl=tl)
    st[key]=r[0] if r else 'none'; json.dump(st,open(SF,'w')); print(key,st[key],'%.1fs'%(time.time()-t1),flush=True)
print(len(unk),collections.Counter(st.values()))
