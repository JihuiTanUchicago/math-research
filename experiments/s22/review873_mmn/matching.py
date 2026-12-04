import itertools
n=3
supp=[((i,j),(j,k),(k,i)) for i in range(n) for j in range(n) for k in range(n)]
ijk=[(0,0,0),(0,1,1),(1,0,2),(1,2,1),(2,1,2),(2,2,0)]
cells=[((i,j),(j,k),(k,i)) for (i,j,k) in ijk]
print("cells:",[''.join(map(str,a))+','+''.join(map(str,b))+','+''.join(map(str,c)) for a,b,c in cells])
claimed=[("00","00","00"),("01","11","10"),("10","02","21"),("12","21","11"),("21","12","22"),("22","20","02")]
s=lambda p:''.join(map(str,p))
print("match claimed list:",[tuple(map(s,c)) for c in cells]==claimed)
print("all in support:",all(c in supp for c in cells))
for t in range(3):
    print("coord",t,"distinct:",len({c[t] for c in cells})==6)
used=[{c[t] for c in cells} for t in range(3)]
inside=[c for c in supp if all(c[t] in used[t] for t in range(3))]
print("support cells inside used^3:",len(inside),"equal to matching:",set(inside)==set(cells))
print("remaining triples checked:",len(supp)-6)
# restriction gives <6>: the restricted tensor's support is exactly the 6 cells, each coeff 1
import numpy as np
T=np.zeros((9,9,9),dtype=int)
for (a,b,c) in supp: T[a[0]*3+a[1],b[0]*3+b[1],c[0]*3+c[1]]=1
I=[sorted(a[0]*3+a[1] for a in used[t]) for t in range(3)]
# order by matching
idx=[[c[t][0]*3+c[t][1] for c in cells] for t in range(3)]
S=T[np.ix_(idx[0],idx[1],idx[2])]
D=np.zeros((6,6,6),dtype=int)
for i in range(6): D[i,i,i]=1
print("restricted tensor == unit tensor <6> (integer entries 0/1, so over every field):",(S==D).all())
