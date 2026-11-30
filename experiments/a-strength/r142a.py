import itertools,collections,time
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=11
C=set(map(int,open('r141_house.txt').read().split())); t0=time.time(); st=collections.Counter()
for ln in open('r141_k3.txt'):
    B=[int(x) for x in ln.split()]
    if not B: continue
    Tc,L=coordinatise(C,B); insts=[]
    for rows in itertools.permutations(range(1,8),3):
        if rows[0]^rows[1]==rows[2]: continue
        insts.append(([L[0],L[1],L[2],-1,-2,-2],recoordk(Tc,L,list(rows))))
    st.update(bsat(insts,'r142'))
print('rank-3 structures on 19 killers:',dict(st),'%.0fs'%(time.time()-t0))
