import sys,os; sys.argv=[sys.argv[0]]+sys.argv[1:]
from crew import *
i=int(sys.argv[1]); reset(); studio(); R=build(i); cam((0,0,H_/2-.6),W_,az=24,el=5)
n=int(sys.argv[3]) if len(sys.argv)>3 else 16
for f in range(n):
    p='mn/h%d_%02d.png'%(i,f)
    if os.path.exists(p): continue
    pose(R,i,'idle',f/16); render(p,int(sys.argv[2]),int(int(sys.argv[2])*H_/W_),18)
