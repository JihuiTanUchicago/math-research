import random, itertools, time, sys, collections, subprocess
src=open('r113b.py').read().split("\nif __name__=='__main__':")[0].replace("f.write('8 '+","f.write('%d '%NVc+")
exec(src); NVc=12
tri=[(0,1),(1,2),(0,2)]
K3=sorted((1<<k)|(1<<(3+v))|(1<<(3+w)) for k,(v,w) in enumerate(tri))
out=subprocess.run(['sat/kind3','6','2','1','0']+list(map(str,K3)),capture_output=True,text=True).stdout
k2=[[int(x) for x in l.split()] for l in out.strip().split('\n')]
def mp(m,eo,vo): return ((m&7)<<eo)|((m>>3)<<vo)
C={mp(m,0,6) for m in K3}|{mp(m,3,9) for m in K3}
rng=random.Random(144); st=collections.Counter(); insts=[]
for _ in range(40):
    a,b=rng.choice(k2),rng.choice(k2); B=[mp(a[0],0,6),mp(a[1],0,6),mp(b[0],3,9),mp(b[1],3,9)]
    Tc,L=coordinatise(C,B); insts+=[([L[0],L[1],L[2],L[3],-2,-2],recoordk(Tc,L,M)) for M in F28]
st.update(bsat(insts,'r144',tl=5)); print('2K3 control, 40 product killers x 28 classes:',dict(st))
