import itertools
for p in [2,3,5,7]:
    found=[]
    L=list(itertools.product(range(p),repeat=3))
    for (x1,y1,z1) in L:
        for (x2,y2,z2) in L:
            # product coefficients: a^2,b^2,c^2,ab,ac,bc
            co=(x1*x2%p,y1*y2%p,z1*z2%p,(x1*y2+x2*y1)%p,(x1*z2+x2*z1)%p,(y1*z2+y2*z1)%p)
            if co==(1,0,0,0,0,1): found.append(((x1,y1,z1),(x2,y2,z2)))
    print(p,'factorisations of a^2+bc:',found)
