exec(open('r586_wit.py').read().split('E=np.eye(3')[0])
E=np.eye(4,dtype=int)
for p1,q1,s1 in [(E[3],E[3],E[3]),(E[3],0*E[3],0*E[3]),(0*E[3],E[3],0*E[3]),(E[3]+E[0],E[3]+E[2],E[3]+E[1])]:
    T=tens(4,E[0],p1,E[1],q1,E[2],s1); cells=[tuple(int(v) for v in x) for x in zip(*np.nonzero(T))]
    print("p1,q1,s1=",p1,q1,s1,"support",cells); A,B,C=subrank_ge([4]*3,cells,3); print("  A",A,"\n  B",B,"\n  C",C)
