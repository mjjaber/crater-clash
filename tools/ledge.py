import sys
from worlds import *
W,H,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); reset(); random.seed(3)
ambient('#6a62b8',.5); dirsun((-.7,-.6,.8),'#ffb27a',3.2,10); dirsun((.9,.5,.5),'#ff5a7a',3.0,10); dirsun((-.2,-.9,-.3),'#5a6cff',.7,20)
top=mat('#4b3a5e',.85,noise=.6,nscale=1.4,col2='#2c2340',bump=.5,bscale=3); lava=mat('#241a30',.8,noise=.5,nscale=1.2,col2='#3d2c4c',bump=.4,bscale=2,crack=(.22,'#ff5a1e',4))
rock((-14,1,-6.4),(12,5.2,6.6),lava,None,6,.16,1.1,5,flat=.86); rock((17,1,-6.4),(12,5.2,6.8),lava,None,8,.16,1.1,5,flat=.86); rock((1.5,0,-6.1),(15.5,5.2,7.0),top,None,3,.16,1.1,6,flat=.86)
for k,(x,z,s) in enumerate([(-17,-2.8,3.4),(-13.2,-3.0,3.0),(-9,-3.4,3.2),(-3.5,-4.2,3.4),(3,-4.4,3.8),(9.5,-3.6,3.6),(14.5,-2.9,3.0),(18.5,-2.4,3.4)]): rock((x,-3.6,z),(s,2.2,s*.8),top if k%2 else lava,None,k+9,.3,1.3,5,flat=.8)
for k,(x,h) in enumerate([(-17.6,3.4),(-16.2,1.8),(17.4,5.2),(15.9,3.0),(19,3.6)]): spire((x,1.5,-1.4),.9,h+1,top,None,k,.5,14,14,1.5,.3)
for k,(x,h,c) in enumerate([(-11.8,1.5,0),(-11.1,.9,1),(12.6,1.9,0),(11.9,1.0,1),(-1,.7,0)]): cone((x,-3.4,-.9),.32,h,glow_:=mat('#ff7a2a' if c else '#ffb04a',.2,0,1,emit=1.6,ao=0),None,(rnd:=(k*37%40)-20,12,0),.02,6)
for k in range(26): x=RN.uniform(-14,15); rock((x,RN.uniform(-3.5,1),-.35),(RN.uniform(.12,.4),)*3,top,None,k,.3,1.5,2)
cam((1.2,0,-2.2),36,az=0,el=9); render('mn/ledge.png',W,H,spp)
