# F3 check of Q(C7) = 3 for the balanced colouring (2,2,3) (one-hot SAT).
import sys
exec(open('r608_sat3.py').read().split('\nif __name__')[0])
src=open('r652_sat.py').read()
exec('def cells_from_cols'+open('r652_bal.py').read().split('def cells_from_cols')[1].split('def proper')[0])
exec('def tens'+src.split('def tens')[1].split('cases=')[0])
cols={'C7_223':(0,1,0,1,2,0,2),'C5_122':(0,1,0,1,2)}[sys.argv[1]]
H,d=tens(cols); k=len(cols)//2
print(sys.argv[1],"F3: Q>=k+1 ?",Qge_sat(d,H,k+1,3),flush=True)
