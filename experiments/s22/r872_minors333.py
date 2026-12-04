import itertools, random
from sympy import Matrix, zeros
random.seed(1)
def blockdiag(P):
    M=zeros(9,9)
    for g in range(3):
        for a in range(3):
            for b in range(3): M[3*g+a,3*g+b]=P[a,b]
    return M
bad=0; tot=0
for trial in range(3):
    while True:
        P=Matrix(3,3,lambda i,j: random.randint(-3,3))
        P[2,:]=P[0,:]*random.randint(-2,2)+P[1,:]*random.randint(-2,2)
        if P.rank()==2: break
    M=blockdiag(P)
    for I in itertools.combinations(range(9),7):
        for J in itertools.combinations(range(9),7):
            tot+=1
            if M.extract(list(I),list(J)).det()!=0: bad+=1
print('singular Phi trials 3, 7x7 minors checked',tot,'nonzero',bad)
