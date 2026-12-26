import sys
src=open('worlds.py').read().split("if __name__=='__main__'")[0]; exec(src)
crew=open('crew.py').read().split("if __name__=='__main__'")[0]; exec(crew)
def GL(c,e=3): return mat(c,.4,emit=min(e,1.7),ao=0)
O='as'; os.makedirs(O,exist_ok=True); Rn=random.Random(7)
def fresh(b=1): reset(); FOG['on']=False; studio()
def shot(name,w,h,wu,center=(0,0,0),az=0,el=0,spp=24): cam(center,wu,az,el); render(f'{O}/{name}.png',w,h,spp)
# ---------- ground textures: seamless 10x10 tiles, seen face on
def wrap(x,z,m,fn):
    for dx in (-10,0,10):
        for dz in (-10,0,10):
            if -5-m<x+dx<5+m and -5-m<z+dz<5+m: fn(x+dx,z+dz)
def tile(i):
    reset(); FOG['on']=False; ambient('#a8b0d8',.5); dirsun((-.55,-.8,.75),'#fff0d8',4.2,6); r=random.Random(i+20); s=bpy.context.scene; s.render.film_transparent=False
    st=[mat(c,.85,noise=.55,nscale=.7,bump=.5,bscale=3,moss=m) for c,m in {0:[('#7d948c','#3f8f58'),('#63807c','#3f8f58'),('#93a596','#4f9f60'),('#54706f',None)],1:[('#5a3d62',None),('#6d4a70','#5f7f36'),('#48304f',None),('#7a5a72','#6f9040')],2:[('#8fb8dc','#e8f6ff'),('#6c9ccc','#f4fbff'),('#a8d0ea',None),('#5a86bc',None)],3:[('#4c4a86',None)],4:[('#6e3a36',None),('#84483c',None),('#57282e',None),('#94573f',None)],5:[('#8c84b8',None),('#756ca4',None),('#a098c8',None),('#645a94',None)],6:[('#7a4a2e',None)],7:[('#6c5a68','#5f8040'),('#7f6b74','#6f9048'),('#574858',None),('#8c7a7c',None)]}[i]]
    back=mat({0:'#1c3336',1:'#1d0f28',2:'#1f3f78',3:'#141030',4:'#2a0a0c',5:'#2a2250',6:'#2a1812',7:'#241826'}[i],.9); box((0,2.2,0),(16,1,16),back,bevel=0)
    if i in (0,7):
        z=-5
        for h in ([1.45,1.15,1.6,1.25,1.5,1.55,1.5] if i==0 else [1.3,1.2,1.25,1.25,1.3,1.2,1.25,1.25]):
            ws=[]; 
            while sum(ws)<10: ws.append(r.uniform(1.5,3.2))
            k=10/sum(ws); x=-5+r.uniform(0,2)
            for w in ws:
                w*=k; m=r.choice(st); d=r.uniform(-.2,.25); cv=r.random(); sd=r.random()*99
                def f(X,Z,w=w,h=h,m=m,d=d,cv=cv,sd=sd):
                    g=grp((X,0,Z)); o=box((0,d+.9,0),(w-.13,2,h-.13),m,g,(0,r.uniform(-1,1),0),.17)
                    if cv<.10 and w>1.7: pts=[(math.cos(a)*a*.055,-.15+d,math.sin(a)*a*.055) for a in [q*.55 for q in range(17)]]; tube(pts,.075,mat('#d9b060' if i else '#c9d8b0',.5,.3 if i else 0),g,smooth=False)
                    elif cv>.93 and h>1.3: ball((0,d-.1,.1),(.42,.2,.40),mat('#d8ccb0',.6),g); box((0,d-.12,-.33),(.4,.24,.28),mat('#d8ccb0',.6),g,bevel=.05); [ball((q*.17,d-.27,.08),(.11,.08,.13),back,g,seg=10) for q in (-1,1)]
                wrap(x+w/2,z+h/2,2,f); x+=w
            z+=h
        if i==7:
            for q in range(2): wrap(0,-5+3.75+5*q,1,lambda X,Z:(box((X,-.45,Z),(10.01,.7,.62),mat('#a3242c',.4,0,.6,noise=.4,nscale=1.5),bevel=0.08),[cyl((X-3.75+2.5*w,-.75,Z),.17,.2,mat('#e0b050',.25,.95),None,(90,0,0)) for w in range(4)]))
    elif i in (1,2,4,5):
        pts=[]
        for k in range(900):
            x,z=r.uniform(-5,5),r.uniform(-5,5); R=r.choice((1.35,1.0,.75,.5)) if k<300 else .38
            if all(math.hypot(min(abs(x-a),10-abs(x-a)),min(abs(z-b),10-abs(z-b)))>(R+q)*.80 for a,b,q in pts): pts.append((x,z,R))
        for x,z,R in pts:
            m=r.choice(st); sd=r.random()*99; ro=(r.uniform(0,90),r.uniform(0,360),r.uniform(0,90)); 
            if i==2: wrap(x,z,2,lambda X,Z:rock((X,1.1,Z),(R*1.12,1.1,R*1.12),mat('#9fd8f8',.12,0,1,sss=.3,noise=.3,nscale=.8,col2='#5aa0e0') if sd<34 else m,None,sd,.16,.8,2,rot=ro))
            else: wrap(x,z,2,lambda X,Z:rock((X,1.1,Z),(R*1.15,1.15,R*1.1),m,None,sd,.30 if i!=5 else .24,1.2,4,smooth=i!=5,rot=ro))
        if i==1:
            for k in range(7): x,z=r.uniform(-5,5),r.uniform(-5,5); a=r.uniform(-.5,.5); wrap(x,z,4,lambda X,Z:tube([(X-3.2,.1,Z-3.2*a),(X-1,-.25,Z+.6),(X+1,-.05,Z-.5),(X+3.2,.2,Z+3.2*a)],[.06,.3,.34,.08],mat('#7a5338',.9,noise=.5,bump=.5,nscale=2)))
            for k in range(13): x,z=r.uniform(-5,5),r.uniform(-5,5); wrap(x,z,1,lambda X,Z:[ball((X+q*.32,-.1,Z+(q%2)*.2),.22-.04*q,GL('#a8f03a',1.1),seg=12) for q in range(3)])
        if i==4:
            [setattr(o,'location',o.location+Vector((0,-.25,0))) for o in s.objects if o.type=='MESH' and len(o.data.vertices)>500]; box((0,1.35,0),(16,.4,16),mat('#ff6a14',.5,emit=2.6,ao=0,noise=.8,nscale=.6,col2='#d01c06'),bevel=0); bn=mat('#e8d0a4',.6,noise=.4,nscale=2,col2='#a87850')
            for k in range(6): x,z,a=r.uniform(-5,5),r.uniform(-5,5),r.uniform(0,180); wrap(x,z,2,lambda X,Z:(lambda g:(tube([(-1,0,0),(1,0,0)],.19,bn,g,smooth=False),[ball((q*1.05,0,p*.17),.25,bn,g,seg=14) for q in (-1,1) for p in (-1,1)]))(grp((X,-.35,Z),None,(0,a,0))))
        if i==5:
            for k in range(9): x,z,a=r.uniform(-5,5),r.uniform(-5,5),r.uniform(-60,60); wrap(x,z,2,lambda X,Z:[crystal((X+q*.3,.0,Z-.4),.24,1.3-abs(q)*.4,mat(('#ff6ae0','#7ad8ff')[k%3==0],.1,0,1,emit=.8,ao=0),None,(38,a+q*24,0)) for q in (-1,0,1)])
    else:
        z=-5; pm=[mat(c,.42,.55 if i==3 else .6,.2,noise=.5,nscale=.8,col2=q,bump=.15,bscale=3) for c,q in ([('#4a4a8a','#33336a'),('#5a4f98','#3a3270'),('#3c4680','#262e5c')] if i==3 else [('#a8643a','#6a3420'),('#7d6a62','#5a3a2c'),('#8a4e30','#5a2c1c'),('#b88a3a','#7a4a20')])]; rv=mat('#b8b4d8' if i==3 else '#d8b48a',.3,.9)
        for h in (2.6,2.1,2.9,2.4):
            ws=[]
            while sum(ws)<10: ws.append(r.uniform(2,4))
            k=10/sum(ws); x=-5+r.uniform(0,2)
            for w in ws:
                w*=k; m=r.choice(pm); d=r.uniform(-.15,.2); t=r.random(); sd=r.random()
                def f(X,Z,w=w,h=h,m=m,d=d,t=t,sd=sd):
                    g=grp((X,0,Z)); box((0,d+.9,0),(w-.1,2,h-.1),m,g,bevel=.12); [ball((p*(w/2-.3),d-.12,q*(h/2-.3)),.1,rv,g,seg=10) for p in(-1,1) for q in(-1,1)]
                    if t<.28: box((0,d-.14,0),(w-1,.12,h-1),back,g,bevel=.03); [box((0,d-.24,-h/2+.75+q*.33),(w-1.2,.16,.13),m,g,(25,0,0),bevel=.03) for q in range(int((h-1.2)/.33))]
                    elif t<.42 and i==6: gear(min(w,h)*.36,mat('#c99a40',.35,.8,noise=.4),g,(0,d-.3,0),(0,sd*40,0),12,.3)
                    elif t<.50 and i==6: [box((-w/2+.5+q*.62,d-.13,0),(.3,.06,h-.6),mat('#1a1512' if q%2 else '#f0b020',.6),g,(0,24,0),bevel=0) for q in range(1,int((w-.6)/.62))]
                    elif t<.55 and i==3: box((0,d-.14,0),(w-1,.1,.3),GL(('#ff2f9a','#2fe0ff')[sd<.5],1.8),g,bevel=.05)
                wrap(x+w/2,z+h/2,2.4,f); x+=w
            z+=h
        for q,zz in enumerate((-2.1,2.9)): m=GL('#2fe0ff',1.5) if i==3 else mat('#b0703a',.35,.8,noise=.5,nscale=1.5); wrap(0,zz,1,lambda X,Z:(cyl((X-5,-.42,Z),.17 if i==3 else .33,10,m,None,(0,90,0),bevel=0),[cyl((X-4+w*2.5,-.42,Z),.3 if i==3 else .47,.4,rv,None,(0,90,0)) for w in range(4)]))
    shot(f'tile{i}',640,640,10,spp=20); s.render.film_transparent=True
# ---------- surface trim: overlapping clumps stamped along the top edge
def trim(i,k):
    fresh(); r=random.Random(i*9+k); W=5.6
    def blades(cols,n,h,wd,lean=.4):
        ms=[mat(c,.6,0,.2,grad=(0,h,c2)) for c,c2 in cols]
        for q in range(n): x=r.uniform(-W/2+.2,W/2-.2); y=r.uniform(-.9,.6); hh=h*r.uniform(.45,1.0); l=r.uniform(-lean,lean); tube([(0,0,-.3),(l*.3,0,hh*.55),(l,-.1,hh)],[wd,wd*.8,.01],r.choice(ms),None,(x,y,.1),flat=None,res=2)
    def lumps(m,n,rx,rz,z=0,dr=.0):
        for q in range(n): x=-W/2+.35+(W-.7)*q/(n-1); a=r.uniform(.8,1.2); ball((x,r.uniform(-.2,.2),z+r.uniform(-.08,.1)),(rx*a,1.0,rz*r.uniform(.8,1.25)),m,seg=18); dr and r.random()<dr and tube([(x,-.75,z),(x+.05,-.85,z-.5),(x,-.8,z-r.uniform(.7,1.3))],[.34,.26,.04],m)
    if i==0: lumps(mat('#3f9a4c',.9,noise=.5,nscale=2,bump=.6,bscale=9,col2='#2a6a44'),7,.62,.36,-.05,.75); blades([('#2f8a48','#a8e86a'),('#3a9a50','#d0f088')],54,.95,.075); [ball((r.uniform(-2.4,2.4),-.9,.5),(.16,.1,.16),mat(c,.5,emit=.3),seg=10) for c in ('#fff4c0','#ffd0e0')[:k%3]]
    if i==1: lumps(mat('#5a7a2c',.9,noise=.6,nscale=2,bump=.7,bscale=8,col2='#35442a'),7,.62,.36,-.05,.7); blades([('#4a6a20','#b8e03a'),('#5a3a8a','#c07aff')],46,1.05,.09,.6); [(tube([(x,-.7,0),(x+.1,-.75,h)],[.09,.07],mat('#d8c8e0',.6)),ball((x+.1,-.75,h),(.34,.3,.2),mat(c,.3,0,.8,emit=.6))) for x,h,c in ((r.uniform(-2,2),.75,'#b8f03a'),(r.uniform(-2,2),.55,'#d040ff'))[:k%3]]
    if i==2: lumps(mat('#f4faff',.75,noise=.1,nscale=1,col2='#c8def4',bump=.2,bscale=6,ao=.35),7,.66,.44,.02); [cone((r.uniform(-2.4,2.4),-.7,-.2),.13,r.uniform(.6,1.3),mat('#a8dcfa',.08,0,1,sss=.3),None,(180,0,0)) for q in range(6)]
    if i==3: box((0,0,.02),(W-.02,1.6,.55),mat('#5a58a0',.3,.6,.4,noise=.3),bevel=.08); box((0,-.84,.06),(W,.08,.16),GL(('#ff2f9a','#2fe0ff')[k%2],2.6),bevel=0); [box((-W/2+.7+q*1.4,-.8,-.16),(.6,.2,.5),mat('#2c2a5c',.4,.5),bevel=.05) for q in range(4)]; [ball((-W/2+.2+q*1.3,-.82,.24),.06,mat('#d0d0f0',.2,1),seg=8) for q in range(5)]
    if i==4: lumps(mat('#5c2a2a',.95,noise=.6,nscale=1.5,bump=.9,bscale=4,col2='#2e1216',crack=(1.1,'#ff6a14',2.2)),7,.64,.40,-.02,.3); blades([('#7a2418','#ff9a3a'),('#5a1a1a','#ffc85a')],26,.8,.08,.6); [cone((r.uniform(-2.3,2.3),-.3,.1),.2,r.uniform(.6,1.0),mat('#3a1a20',.7,bump=.5),None,(0,r.uniform(-25,25),0)) for q in range(3)]
    if i==5: lumps(mat('#c4bce8',.95,noise=.4,nscale=1.5,bump=.6,bscale=5,col2='#8a80bc'),6,.72,.34,-.05); [crystal((r.uniform(-2.3,2.3),-.5,.1),.15,r.uniform(.6,1.2),mat(('#ff6ae0','#7ad8ff')[q%2],.1,0,1,emit=1.0,ao=0),None,(0,r.uniform(-30,30),0)) for q in range(2+k%3)]; [rock((r.uniform(-2.3,2.3),-.5,.3),(.28,.26,.22),mat('#9a90c8',.9),None,q+k,.4,1,2) for q in range(4)]
    if i==6: [box((-W/2+W/5*(q+.5),0,r.uniform(-.03,.05)),(W/5-.05,1.6,.36),mat(('#9a6a40','#7a4e30','#a87a48')[(q+k)%3],.9,noise=.6,nscale=1.5,bump=.6,bscale=5),rot=(0,r.uniform(-2,2),0),bevel=.05) for q in range(5)]; cyl((-W/2,-.85,-.18),.17,W,mat('#c08a3a',.3,.85,noise=.4),None,(0,90,0),bevel=0); [cyl((-W/2+.8+q*1.9,-.85,-.18),.25,.22,mat('#7a5a4a',.4,.8),None,(0,90,0)) for q in range(3)]; [ball((-W/2+W/5*(q+.5)+p*.4,-.4,.2),.06,mat('#ffe0a8',.3,.9),seg=8) for q in range(5) for p in (-1,1)]
    if i==7: lumps(mat('#6f8f3c',.9,noise=.6,nscale=2,bump=.7,bscale=8,col2='#46602e'),7,.62,.34,-.05,.5); blades([('#5a7a30','#b8d860')],24,.6,.065); lm=[mat(c,.6,ao=.15) for c in('#e8304a','#ff7a4a','#c81a44')]; [mesh([(-.2,0,0),(0,-.05,.1),(.22,0,0),(0,-.05,-.1)],[(0,1,2,3)],r.choice(lm),None,(r.uniform(-2.6,2.6),r.uniform(-1.1,-.4),r.uniform(.05,.5)),(r.uniform(-40,40),r.uniform(0,180),r.uniform(-30,30))) for q in range(20)]
    shot(f'trim{i}_{k}',224,120,5.6,(0,0,0),el=10,spp=20)
# ---------- standing scenery
def prop(i,k):
    fresh(); st=mat('#8fa096',.85,noise=.6,nscale=.6,bump=.6,bscale=2.5,moss='#4a9a55',crack=(.9,None,1)); go=mat('#e0b050',.28,.95); sd=i*3+k
    ir=mat('#7a6a68',.45,.7,noise=.6,nscale=.8,col2='#8a4a2a',bump=.3,bscale=3); br=mat('#c8903c',.32,.85,noise=.4,nscale=.9,col2='#7a4218'); bn=mat('#eed9b4',.6,noise=.5,nscale=.8,col2='#a87c5c',bump=.4,bscale=3); dk=mat('#241820',.8)
    if sd==0: [cyl((0,0,z),1.0-.03*q,1.55,st,None,(0,q*1.5,0),.12) for q,z in enumerate((.3,1.9,3.5))]; box((0,0,.1),(2.9,2.4,.6),st,bevel=.12); rock((.2,0,5.1),(1.0,.9,.7),st,None,3,.5,1.4,3); box((2.2,-.5,.3),(1.6,1.2,1.0),st,rot=(10,18,20))
    if sd==1: rock((0,0,.2),(2.0,1.6,1.2),st,None,5,.35); g=grp((0,0,1),None,(0,9,0)); plate([(-.34,-1),(.34,-1),(.34,3.0),(-.34,3.0)],.2,mat('#c8d8e0',.2,.95,noise=.3),g,bevel=.08); box((0,0,3.1),(2.1,.5,.4),go,g); cyl((0,0,3.2),.17,1.3,mat('#6a2a34',.8),g); ball((0,0,4.7),.32,go,g); ball((0,-.3,3.1),.2,GL('#7dffe0',3),g)
    if sd==2: box((0,0,.4),(2.6,2,.9),st,bevel=.12); loft([(0,0,1.0,.8),(1.4,0,1.15,.85),(2.4,0,.75,.6)],st,None,(0,0,.8),(0,-90,0)); ball((0,-.1,3.9),(.95,.95,1.05),st); [tube([(q*.8,0,4.4),(q*1.5,0,4.9),(q*1.6,0,5.8)],[.24,.2,.03],st) for q in(-1,1)]; box((0,-1.0,4.0),(1.1,.2,.22),GL('#7dffe0',3)); [ball((q*1.2,0,3),(.55,.6,.5),st) for q in (-1,1)]; tube([(0,-1.1,.9),(0,-1.1,2.6)],.13,go,smooth=False)
    if i==1:
        if k==0: [(tube([(x,y,-.2),(x+l*.4,y,h*.6),(x+l,y,h)],[.3,.22,.24],mat('#cbb8d8',.7,bump=.3)),mesh(*(lambda n,pf:([(math.cos(TAU*a/n)*q*R,math.sin(TAU*a/n)*q*R,z*R) for a in range(n) for q,z in pf],[(a*len(pf)+u,((a+1)%n)*len(pf)+u,((a+1)%n)*len(pf)+u+1,a*len(pf)+u+1) for a in range(n) for u in range(len(pf)-1)]))(24,[(0,.72),(.4,.66),(.75,.46),(1,.06),(.9,-.06),(.2,.08)]),mat(c,.3,0,.8,emit=.35),None,(x+l,y,h)),[ball((x+l+math.cos(a)*R*.6,y+math.sin(a)*R*.6,h+R*.55),R*.10,GL('#f4ffb0',2),seg=10) for a in (-2.6,-1.9,-1.2,-.5)]) for x,y,h,l,R,c in ((-.6,.2,3.4,-.3,1.7,'#9a3ae8'),(1.0,-.4,2.0,.3,1.1,'#a8e02a'),(-1.8,-.6,1.2,-.2,.75,'#e0307a'))]
        if k==1: [(tube([(0,0,-.2),(math.cos(a)*1.2,math.sin(a)*.6,h*.6),(math.cos(a+.7)*2.0,math.sin(a)*.6,h)],[.36,.26,.02],mat('#4a2a5a',.6,0,.3,noise=.4,bump=.4)),[cone((math.cos(a)*1.0*t+.0,math.sin(a)*.6*t-.1,h*.6*t),.09,.5,mat('#d8f07a',.4),None,(0,q*60,0)) for t,q in ((.5,1),(.8,-1),(1.0,1))]) for a,h in ((.3,3.6),(2.4,4.4),(1.4,5.0),(3.4,2.6))]; ball((0,-.4,.6),(.8,.7,.7),GL('#b0f030',.9))
        if k==2: [(ball((x,y,z),(R,R*.9,R*1.3),mat('#7a4a9a',.3,0,.9,sss=.3,noise=.5,nscale=1.2,col2='#4a2060'),None),[tube([(x-R*.3*math.cos(a),y-R*.92,z-R*.8+R*.2*q),(x+R*.5*math.cos(a),y-R*.95,z+R*.6-R*.2*q)],.05,GL('#b8f03a',2)) for q,a in enumerate((.2,1.9))]) for x,y,z,R in ((-.9,0,1.3,1.1),(1.0,-.3,1.0,.85),(.1,.5,2.3,.9))]
    if i==2:
        im=mat('#8fd4f8',.08,0,1,sss=.35,noise=.3,nscale=.7,col2='#4f9ae0')
        if k==0: [crystal((x,y,-.2),r_,h,im,None,(0,a,20*x)) for x,y,r_,h,a in ((0,.2,.9,5.2,3),(-1.2,0,.6,3.2,-20),(1.2,-.2,.65,3.6,22),(.4,-.8,.4,1.9,10))]
        if k==1: cyl((0,0,-.2),.3,1.4,mat('#5a4038',.9)); [cone((0,0,.9+q*1.15),1.9-.4*q,1.9,mat('#2f7a72',.85,noise=.4,nscale=2,bump=.6,bscale=6,moss='#ffffff'),seg=16) for q in range(4)]
        if k==2: rock((0,.3,.5),(2.2,1.4,1.0),mat('#f2f8ff',.8),None,4,.2,1,4,smooth=True); skull((.1,-.3,2.1),.72,bn,GL('#7ad8ff',3),rot=(0,-6,-30)); [crystal((x,-.4,.2),.3,1.7,im,None,(0,a,0)) for x,a in ((-2,-24),(2.2,26))]
    if i==3:
        ms=mat('#46448c',.3,.6,.4); 
        if k==0: cyl((0,0,0),.22,5.6,ms); box((0,0,.2),(1.2,1.2,.5),ms); box((.3,-.1,4.6),(2.9,.4,2.0),ms); box((.3,-.35,4.6),(2.6,.1,1.7),GL('#ff2f9a',1.4),bevel=.03); plate([(-.7,-.5),(.1,.6),(.1,.15),(.8,.5),(0,-.6),(0,-.15)],.12,GL('#ffffff',4),None,(.3,-.45,4.6),bevel=0); box((0,-.4,3.1),(1.7,.1,.3),GL('#2fe0ff',3))
        if k==1: tube([(0,0,0),(0,0,4.3),(.2,0,5.1),(1.5,0,5.3)],[.24,.18,.16,.14],ms); box((0,0,.2),(1,1,.5),ms); box((1.7,0,5.2),(1.4,.7,.3),ms); box((1.7,0,5.0),(1.2,.55,.12),GL('#7af0ff',7)); [ring((0,0,z),.26,.07,GL('#ff2f9a',4)) for z in (1.5,2.3,3.1)]
        if k==2: [box((x,0,.7),(.5,.8,1.6),ms) for x in (-1.9,1.9)]; [box((0,-.1,z),(3.8,.22,.34),GL(c,2.4),bevel=.05) for z,c in ((.7,'#ffb02e'),(1.25,'#ff2f5a'))]; [ball((x,0,1.7),.28,GL('#ffb02e',5)) for x in (-1.9,1.9)]
    if i==4:
        if k==0: rock((0,.4,.1),(2.4,1.3,.7),mat('#5a2a2c',.95,noise=.5,bump=.7),None,2,.4); skull((.2,-.2,2.0),.85,bn,GL('#ff5a1a',4),rot=(0,-4,-24))
        if k==1: [tube([(x,.0,-.3),(x+.7,-.2,2.4*s),(x+.2,-.4,4.2*s),(x-1.0,-.6,5.2*s)],[.34,.32,.24,.03],bn) for x,s in ((-1.6,.75),(-.2,1.0),(1.3,.86))]
        if k==2: spire((0,0,-.2),1.9,3.6,mat('#5a2a2c',.95,noise=.5,bump=.8,crack=(.7,'#ff6a14',3)),None,4,.6,rows=20,seg=22,pw=.9); ball((0,0,3.35),(.36,.36,.3),GL('#ffb02e',5)); [ball((math.cos(a)*.6,-.6,2.6-q*.5),.16,GL('#ff7a1a',4),seg=10) for q,a in enumerate((-1,-2,-1.4))]
    if i==5:
        mp=mat('#ff6ae0',.06,0,1,emit=.7,ao=0); mb=mat('#7ad8ff',.06,0,1,emit=.6,ao=0); mt=mat('#d8d4f0',.3,.6,.4)
        if k==0: [crystal((x,y,-.2),r_,h,mp if q%3 else mb,None,(0,a,20*q)) for q,(x,y,r_,h,a) in enumerate(((0,.2,.8,4.8,-4),(-1.2,0,.55,3.0,-24),(1.2,-.2,.6,3.5,20),(.4,-.8,.4,1.8,8),(-.6,-.7,.35,1.5,-10)))]
        if k==1: cyl((0,0,0),.9,.5,mt); cyl((0,0,.4),.22,2.4,mt); g=grp((0,0,3.2),None,(0,40,0)); mesh([(math.cos(TAU*a/28)*q*1.9,math.sin(TAU*a/28)*q*1.9,q*q*.75) for a in range(28) for q in (0,.35,.7,1)],[(a*4+u,((a+1)%28)*4+u,((a+1)%28)*4+u+1,a*4+u+1) for a in range(28) for u in range(3)],mt,g).modifiers.new('s','SOLIDIFY').thickness=.12; tube([(0,0,0),(0,0,1.9)],.09,mt,g,smooth=False); ball((0,0,1.9),.24,GL('#ff6ae0',5),g)
        if k==2: rock((0,0,1.2),(1.9,1.4,1.9),mat('#9a90c8',.95,noise=.5,nscale=.7,col2='#5f5794',bump=.8),None,8,.45); [crystal((x,-.8,z),.28,1.4,mp,None,(30,a,0)) for x,z,a in ((-.7,1.6,-40),(.6,2.2,24),(.9,.8,50))]
    if i==6:
        if k==0: gear(1.9,br,None,(-.4,.2,1.7),(0,8,0),14,.6,ir); gear(1.2,ir,None,(1.8,-.3,1.1),(0,0,0),10,.5,br); box((0,.2,.1),(4.2,1.4,.5),ir)
        if k==1: [(loft([(0,0,.75,.75),(.3,0,.9,.9),(1.9,0,.9,.9),(2.2,0,.75,.75)],m,None,(x,y,z),ro),[ring((x,y,z+q) if ro[1]==-90 else (x+q,y,z),.93,.08,ir,None,(0,0,0) if ro[1]==-90 else (0,90,0)) for q in (.5,1.6)]) for x,y,z,m,ro in ((-1.0,.2,0,mat('#c8402a',.45,.5,noise=.5,col2='#6a3020'),(0,-90,0)),(1.0,0,0,mat('#d8a02a',.45,.5,noise=.5,col2='#7a5020'),(0,-90,0)),(0,.2,2.2,mat('#3a8a80',.45,.5,noise=.5,col2='#5a4030'),(0,-90,0)))]
        if k==2: tube([(-.5,0,-.2),(-.5,0,3.0),(0,0,4.3),(1.6,0,4.3)],.42,br); [ring(p,.52,.13,ir,None,r_) for p,r_ in (((-.5,0,.6),(0,0,0)),((-.5,0,2.4),(0,0,0)),((1.2,0,4.3),(0,90,0)))]; ring((-.5,-.8,1.6),.8,.12,mat('#d83a2a',.4,.3),None,(90,0,0)); [box((-.5,-.8,1.6),(1.5,.12,.12),mat('#d83a2a',.4,.3),rot=(0,a,0),bevel=.02) for a in (0,60,120)]; ball((1.9,0,4.25),(.3,.44,.44),GL('#ffb02e',2.5))
    if i==7:
        wl=mat('#b8a898',.85,noise=.5,nscale=.8,bump=.5,bscale=3,moss='#7a9a4a'); rd=mat('#c8242e',.35,0,.7,noise=.3)
        if k==0: cyl((0,0,0),1.3,.5,wl,bevel=.12); cone((0,0,.5),.7,2.0,wl,r2=.5); cyl((0,0,2.4),1.2,.4,wl,bevel=.1); box((0,0,3.4),(1.6,1.6,1.5),GL('#ffb84a',2.2)); [box((x,y,3.4),(.28,.28,1.6),wl) for x in(-.75,.75) for y in(-.75,.75)]; cone((0,0,4.1),1.9,1.2,wl,seg=6,r2=.3); ball((0,0,5.5),.32,wl)
        if k==1: torii((0,0,.4),.42,rd,dk)
        if k==2: tree((0,0,0),4.6,.36,mat('#3a2430',.9,bump=.6),[mat(c,.7,ao=.1) for c in('#e8304a','#ff7a5a','#c81a44')],None,4,1.25,7,lean=.9)
    shot(f'prop{i}_{k}',200,200,8,(0,0,3.6),az=12,el=8,spp=24)
# ---------- ammunition: nose along +X, 3.6 units across
def ammo(n):
    fresh(); ir=steel('#6a6f86'); C=(0,0,0)
    if n=='ram': loft([(-1.0,0,.42,.42),(.3,0,.44,.44),(.9,0,.26,.26),(1.3,0,.04,.04)],mat('#d8dcea',.2,.95),None); loft([(-1.05,0,.50,.50),(-.2,0,.50,.50)],paint('#d61f36')); [ring((x,0,0),.5,.07,GL('#ff5a3c',4),None,(0,90,0)) for x in(-.75,-.4)]
    if n in('spine','swarm'): m=mat('#1787d8',.25,.1,.9,grad=(-.3,.3,'#0f5fb0')); loft([(-1.0,0,.12,.14),(-.6,0,.36,.38),(.3,0,.44,.46),(.9,0,.28,.28),(1.25,0,.05,.05)],m); plate([(-.8,0),(-1.4,.6),(-1.15,0),(-1.4,-.6)],.12,m); plate([(.1,.35),(-.35,.85),(-.4,.35)],.1,m); [ball((.62,s*.33,.12),.1,GL('#ff4d5e' if n=='swarm' else '#ffffff',4),seg=10) for s in(-1,1)]; [cone((.45+q*.17,-.36+q*.05,-.1),.05,.16,mat('#ffffff',.3,ao=0),None,(180,0,0),seg=6) for q in range(4)]; ring((-.62,0,0),.37,.05,GL('#46e6ff',4),None,(0,90,0))
    if n=='goo': rock(C,(.95,.9,.9),mat('#8ae01c',.05,0,1,sss=.4,emit=.35,ao=.2),None,3,.16,1.2,4,smooth=True); [ball((x,-.75,z),r,mat('#eaff9a',.05,0,1,emit=.8,ao=0)) for x,z,r in((-.3,.35,.2),(.35,.0,.13),(-.1,-.35,.1))]; [ball((x,0,z),r,mat('#8ae01c',.05,0,1,emit=.35,ao=.2)) for x,z,r in((-1.1,.4,.25),(-1.35,-.2,.16))]
    if n=='tad': tube([(-1.2,0,-.45),(-.3,0,.15),(.6,0,.2),(1.3,0,-.15)],[.38,.36,.22,.02],mat('#d8b0ff',.15,.2,1,emit=.4)); ring((-.95,0,-.28),.42,.1,GL('#ff4fd8',3),None,(0,68,0))
    if n in('banana','nana'):
        ye=mat('#ffd01e',.35,0,.6,grad=(-.8,.9,'#ffe860'),noise=.15,col2='#9a6a10',nscale=2); f=lambda dy,rt:tube([(-1.15,dy,.55),(-.75,dy,-.45),(.2,dy,-.7),(1.0,dy,.1),(1.1,dy,.75)],[.12,.38,.44,.34,.1],ye,None,(0,0,0),(rt,0,0)); f(0,0); n=='banana' and (f(.45,16),f(-.4,-16)); cyl((1.02,0,.65),.16,.3,mat('#5a3a1a',.8)); tube([(1.1,0,.85),(1.2,0,1.05),(1.05,0,1.25)],.05,mat('#3a2a20',.8)); ball((1.05,0,1.3),.17,GL('#ff9a2a',8)); 
        if n=='banana': tube([(-.35,-.95,-.5),(-.2,-.9,.1)],.02,ir); [ball((x,-.86,-.35),(.12,.06,.16),mat('#1a1210',.5,ao=0)) for x in(-.35,.15)]; [box((x,-.84,-.12),(.3,.06,.07),mat('#1a1210',.5,ao=0),rot=(0,a,0),bevel=.01) for x,a in((-.35,22),(.15,-22))]
    if n=='bouncer': ball(C,.78,ir); [cone((0,0,0),.24,1.3,mat('#e8ecf6',.15,.95),grp((0,0,0),None,(a,b,0)),seg=12) for a,b in((0,0),(180,0),(0,90),(0,-90),(90,0),(0,45),(0,-45),(0,135),(0,-135),(45,0),(135,0))]; ring(C,.8,.1,GL('#ff7a2a',3),None,(70,20,0))
    if n=='mole': loft([(-1.1,0,.45,.45),(.1,0,.5,.5)],paint('#d0561e')); cone((.1,0,0),.62,1.25,mat('#d8dcea',.2,.95),None,(0,90,0)); [ring((.25+q*.27,0,0),.53-.13*q,.07,ir,None,(0,82,0)) for q in range(4)]; [box((-1.0,0,0),(.6,.12,1.7),ir,rot=(a,0,0),bevel=.04) for a in(0,90)]; box((-.5,-.48,0),(.8,.08,.2),mat('#1a1512',.6),bevel=.02); cone((-1.1,0,0),.3,.5,GL('#ffb02e',7),None,(0,-90,0))
    if n=='cluster': loft([(-.95,0,.4,.4),(-.6,0,.75,.75),(.6,0,.75,.75),(.95,0,.4,.4)],paint('#1f8a7c')); [ring((x,0,0),.77,.08,ir,None,(0,90,0)) for x in(-.55,0,.55)]; [ball((x,-.68*math.cos(a),.68*math.sin(a)),.2,GL('#a8ffe8',2),seg=12) for x in(-.28,.28) for a in(-.5,.5)]; cyl((.9,0,0),.2,.3,ir,None,(0,90,0))
    if n=='bomblet': ball(C,.72,paint('#1f8a7c')); ring(C,.73,.1,ir,None,(80,0,0)); ball((0,-.62,.25),.2,GL('#a8ffe8',3)); cyl((0,0,.65),.18,.25,ir)
    if n=='breaker': loft([(-1.0,0,.6,.6),(-.5,0,.75,.72),(.5,0,.62,.55),(1.1,0,.3,.3)],paint('#c8182f'),pw=2.6); [tube([(.5,s*.45,-.2),(1.1,s*.6,-.1),(1.5,s*.45,.5)],[.2,.17,.02],mat('#fff0cf',.3,0,.6)) for s in(-1,1)]; [ball((.62,s*.52,.25),(.18,.1,.12),GL('#ffb52e',6)) for s in(-1,1)]; [cone((-.7+q*.32,0,.62),.13,.42,mat('#2a2030',.5),None,(0,-30,0)) for q in range(3)]; cone((-1.0,0,0),.45,.6,GL('#ff6a1a',6),None,(0,-90,0))
    if n=='sting': loft([(-1.0,0,.25,.25),(-.5,0,.6,.6),(.2,0,.55,.55),(.6,0,.2,.2)],mat('#f59a17',.3,.1,.85)); cone((.5,0,0),.2,.95,mat('#2a140a',.2,.4,1),None,(0,90,0)); ball((-.35,-.42,.1),(.3,.25,.28),GL('#c8ff3f',4)); [tube([(-.3,s*.4,-.2),(.0,s*.9,-.5),(.4,s*.8,-.8)],[.09,.07,.01],mat('#5b2a10',.5)) for s in(-1,1)]
    if n.startswith('brood'):
        f=int(n[5:]); ball((-.4,0,.1),(.72,.62,.6),mat('#5a22b8',.2,.2,1)); ball((.45,0,0),(.42,.42,.38),mat('#1f1233',.3,.4,.6)); [ball((.72,s*.18,.1),.12,GL('#ff4fd8',5),seg=10) for s in(-1,1)]; plate([(-.2,.25),(.2,.25),(-.2,-.25),(.2,-.25)],.05,GL('#ff4fd8',4),None,(-.4,-.63,.1),bevel=0)
        for s in(-1,1):
            for q in range(4): a=(-50+34*q)+16*math.sin(TAU*f/4+q*2+s); d=(math.sin(D(a)),s*math.cos(D(a))); tube([(.1,s*.3,0),(.1+d[0]*.8,d[1]*.7,.75),(.1+d[0]*1.5,d[1]*1.0,-.72)],[.11,.09,.01],mat('#1f1233',.3,.4,.6))
    if n=='meteor': rock(C,(.95,.85,.85),mat('#5a3028',.9,noise=.6,bump=.8,crack=(1.3,'#ff7a1a',6)),None,6,.4,1.4,4)
    if n=='tele': rock(C,(.8,.8,.8),mat('#1a5a90',.2,.4,1),None,1,0,1,1); [ring(C,1.05,.08,GL('#5ff0ff',4),None,r_) for r_ in((70,0,20),(70,60,-20))]; [ball((0,-.62,0),.26,GL('#d8ffff',5))]; [box((0,0,z),(.5,.5,.25),ir) for z in(-.75,.75)]
    if n=='glove': [ring((-1.45+q*.2,0,0),.24,.055,mat('#d8dcea',.2,.95),None,(0,80,0)) for q in range(5)]; cyl((-.5,0,0),.52,.4,mat('#f4f0e8',.6),None,(0,90,0)); loft([(-.15,0,.55,.6),(.4,.05,.72,.78),(1.0,.05,.66,.72),(1.35,.02,.3,.4)],mat('#d81a34',.25,0,1),pw=2.3); ball((.55,-.6,-.25),(.48,.26,.28),mat('#d81a34',.25,0,1),None,(0,-14,0)); [ball((1.18,-.2+q*.0,-.4+q*.27),(.28,.5,.15),mat('#b8142c',.25,0,1),seg=14) for q in range(4)]; box((.4,-.72,.35),(.5,.05,.22),mat('#ffd35a',.3,.6),bevel=.02)
    if n=='flare': rock(C,(.6,.6,.6),GL('#ffffff',4),None,1,0,1,2); [cone((0,0,0),.26,1.6,GL('#ffe8a0',2.2),grp((0,0,0),None,(0,a,0)),seg=4) for a in(0,90,180,270)]; [cone((0,0,0),.18,.95,GL('#ffc040',2.2),grp((0,0,0),None,(0,a,0)),seg=4) for a in(45,135,225,315)]
    shot(f'am_{n}',128,128,3.6,az=14 if n not in('goo','flare','tele','bouncer') else 0,el=10,spp=24)
def cannon(i):
    fresh(); C=['#c8182f','#1787d8','#f59a17','#5a22b8'][i]; g=['#ff5a3c','#46e6ff','#c8ff3f','#ff4fd8'][i]; ir=steel('#5a607a'); p=paint(C)
    if i==0: loft([(-.4,0,.62,.62),(0,0,.85,.85),(1.2,0,.82,.82),(1.5,0,.66,.66)],p); loft([(1.4,0,.52,.52),(3.0,0,.5,.5)],ir); loft([(2.85,0,.78,.78),(3.7,0,.86,.86)],mat('#2a2030',.35,.7)); [ring((x,0,0),.60,.09,ir,None,(0,90,0)) for x in(1.75,2.1,2.45)]; ring((3.72,0,0),.62,.12,GL(g,5),None,(0,90,0)); [cone((.2+q*.45,-.2,.72),.14,.42,mat('#fff0cf',.4),None,(0,-20,0)) for q in range(3)]
    if i==1: [ (loft([(0,0,.40,.40),(3.3,0,.36,.36)],ir,None,(0,0,z)),loft([(2.9,0,.46,.46),(3.6,0,.46,.46)],p,None,(0,0,z)),ring((3.62,0,z),.33,.09,GL(g,5),None,(0,90,0))) for z in(-.48,.48)]; box((.9,0,0),(1.7,1.3,1.9),p,bevel=.25); box((.95,-.68,0),(1.1,.08,.28),GL(g,4),bevel=.03); box((2.35,0,0),(.3,.9,1.7),ir,bevel=.08)
    if i==2: loft([(-.4,0,.6,.6),(.2,0,.82,.82),(1.3,0,.66,.66),(2.2,0,.56,.56),(3.1,0,.92,.92),(3.7,0,1.1,1.1)],mat('#5b2a10',.4,.3,.6)); loft([(.55,0,.86,.86),(1.05,0,.82,.82)],p); [ring((x,0,0),r,.1,p,None,(0,90,0)) for x,r in((1.7,.66),(2.4,.66),(3.0,.92))]; ball((3.68,0,0),(.12,.9,.9),GL(g,3)); ball((1.4,-.55,.35),(.36,.3,.34),GL(g,2.5)); tube([(1.3,-.6,.3),(2.0,-.95,-.2),(2.8,-.75,-.1)],.1,GL(g,2))
    if i==3: loft([(-.4,0,.6,.6),(.2,0,.8,.8),(1.3,0,.6,.6)],p); [tube([(.6,0,z*.4),(2.0,0,z*.95),(3.2,0,z*.75),(3.95,0,z*.28)],[.36,.32,.22,.03],mat('#1f1233',.3,.4,.8)) for z in(-1,1)]; [tube([(1.0,-.28,z*.55),(2.0,-.32,z*.95),(3.1,-.22,z*.76)],.07,GL(g,4)) for z in(-1,1)]; ball((2.3,0,0),.42,GL(g,4)); ring((2.3,0,0),.62,.06,ir,None,(0,90,0))
    shot(f'gun{i}',288,204,4.8,(1.9,0,0),el=12,spp=24)
def dragon(b,f):
    reset(); FOG['on']=False; hi,bd,co=dict(fire=('#ff4a1a','#b8181c','#ffd35a'),ice=('#35b8ff','#2a6ac0','#e2fbff'),acid=('#5fd81f','#3a8a2a','#e6ff9a'),volt=('#ff2fb0','#a0208a','#ffc4f0'),void=('#8a4bff','#4a2aa0','#e6d2ff'))[b]
    ambient('#8090d0',.6); dirsun((.3,-.8,.8),'#fff0e0',3.4,10); dirsun((-.6,.6,.5),'#9ab8ff',3.5,8); dirsun((.4,-.3,-.9),hi,1.6,20)
    B=mat(bd,.42,.1,.6,noise=.35,nscale=.8,bump=.5,bscale=3.5,grad=(-1.4,1.2,'#1c1420')); L=mat('#e8c890',.6,noise=.3,bump=.2); hn=mat('#efe2c8',.35,0,.6,noise=.3,col2='#8a6a5a'); t=f/12; F=math.sin(TAU*t); root=grp((0,0,-.35*math.cos(TAU*t)*1.2),None,(0,-2+3*math.cos(TAU*t),0)); E_=GL(co,7)
    w=lambda x:.28*math.sin(TAU*(t-.25)+x*.45)*min(1,abs(x)/6)
    P=[(x,0,z+w(x)) for x,z in((-13.5,-.2),(-11,.0),(-8.5,.1),(-6,.1),(-3.5,.0),(-1,-.1),(1.5,.1),(3.8,.9),(5.4,2.3),(6.8,3.2),(8.2,3.4))]; tube(P,[.05,.22,.42,.68,1.0,1.38,1.5,1.12,.82,.72,.66],B,root,res=8)
    tube([(x,-.1,z-.42*r) for (x,_,z),r in zip(P[3:10],(.7,1.0,1.38,1.5,1.12,.82,.7))],[.35,.62,.98,1.1,.78,.55,.4],L,root,res=6)
    for k in range(20): u=k/19; q=u*9.2; j=int(q); fr=q-j; a,c=P[1+j if j<9 else 9],P[min(10,2+j)]; r=[.22,.42,.68,1.0,1.38,1.5,1.12,.82,.72,.66][min(9,j)]; s=.25+.55*math.sin(math.pi*min(1,u*1.05)); cone((a[0]+(c[0]-a[0])*fr,0,a[2]+(c[2]-a[2])*fr+r*.78),.2+.12*s,.45+.75*s,hn,root,(0,-38,0),seg=8)
    plate([(-13.2,-.1),(-15.2,1.3),(-14.6,0),(-15.4,-1.4)],.12,mat(hi,.5,emit=.3),root,(0,0,w(-13.5)))
    h=grp((8.5,0,3.45+w(8.5)),root,(0,8,0)); loft([(-.8,.1,.6,.62),(0,.15,.86,.8),(.9,0,.72,.58),(2.0,-.15,.5,.38),(2.7,-.2,.36,.26)],B,h,pw=2.4); jw=grp((-.1,0,-.35),h,(0,20 if f<0 else 13,0)); loft([(0,0,.62,.24),(1.2,-.02,.5,.2),(2.5,.0,.26,.14)],B,jw); ball((1.0,0,-.38),(1.2,.4,.12),GL(hi,3),h)
    for s in(-1,1):
        ball((.62,s*.66,.42),(.24,.12,.13),E_,h,(0,14,0)); ball((2.6,s*.2,0),(.1,.07,.07),mat('#120810'),h); tube([(-.4,s*.5,.6),(-1.6,s*.9,1.3),(-3.0,s*1.0,1.3),(-3.9,s*.9,1.9)],[.3,.24,.15,.02],hn,h); tube([(-.3,s*.75,.1),(-1.2,s*1.2,.1),(-2.0,s*1.3,.5)],[.2,.15,.02],hn,h); [cone((.7+q*.36,s*(.56-.05*q),-.32),.075,.3,hn,h,(180,0,0),seg=6) for q in range(6)]; [cone((.8+q*.32,s*.4,.12),.06,.24,hn,jw,seg=6) for q in range(5)]
        for x,z in((2.2,-1.0),(-3.4,-.9)): tube([(x,s*.8,z+w(x)),(x-.9,s*1.1,z-1.1),(x-2.0,s*1.1,z-1.3)],[.5,.3,.2],B,root); [tube([(x-2.0,s*1.1,z-1.3),(x-2.4,s*1.1+o,z-1.6),(x-2.3,s*1.1+o,z-2.0)],[.14,.12,.01],hn,root) for o in(-.25,0,.25)]
        # wing: arm, wrist, four fingers, membrane
        a1=D(30+34*F); a2=D(30+34*math.sin(TAU*t-.75)); sh=Vector((1.5,s*.9,.9)); fw=lambda out,x,a:Vector((x,s*math.cos(a)*out,math.sin(a)*out)); el=sh+fw(3.4,-.6,a1); wr=el+fw(3.4,1.3,a2+.1); tips=[wr+fw(o,x,a2+d) for o,x,d in((6.4,-1.8,.0),(5.0,-4.8,-.05),(2.6,-6.8,-.1))]; rb=Vector((-3.2,s*.6,.4))
        tube([tuple(sh),tuple(el),tuple(wr)],[.42,.32,.24],B,root,smooth=False); [tube([tuple(wr),tuple((wr+q)/2+Vector((0,0,.4))),tuple(q)],[.2,.14,.03],B,root) for q in tips]; cone(tuple(wr),.16,.8,hn,root,(0,30,0),seg=8)
        chain=[wr]; out=[tips[0],(tips[0]+tips[1])/2+(wr-(tips[0]+tips[1])/2)*.24,tips[1],(tips[1]+tips[2])/2+(wr-(tips[1]+tips[2])/2)*.24,tips[2],(tips[2]+rb)/2+(el-(tips[2]+rb)/2)*.3,rb]
        v=[];fc=[]; hub=[wr,wr,wr,wr,wr,el,sh]; N=7
        for q in range(len(out)-1):
            for u in range(N):
                for y in range(N): A=hub[q].lerp(hub[q+1],u/(N-1)); Bp=out[q].lerp(out[q+1],u/(N-1)); p=A.lerp(Bp,y/(N-1)); p.z+=.55*math.sin(math.pi*y/(N-1)*.9); v.append(tuple(p))
            b0=q*N*N; fc+=[(b0+u*N+y,b0+u*N+y+1,b0+(u+1)*N+y+1,b0+(u+1)*N+y) for u in range(N-1) for y in range(N-1)]
        mesh(v,fc,mat(hi,.55,0,.2,noise=.5,nscale=.45,col2='#3a0c1c' if b=='fire' else '#1a1238',emit=.16,bump=.3,bscale=1.2),root)
    shot(f'dr_{b}{f:02d}',440,330,29,(-2.6,0,4.0),az=14,el=24,spp=14)
def boom(b,f):
    reset(); FOG['on']=False; ambient('#8090c0',.5); dirsun((.4,-.8,.9),'#fff0e0',2.6,10); c=dict(fire=('#fff6c8','#ffb01e','#f0420c','#3a2a30'),ice=('#ffffff','#a0ecff','#2a90f0','#3a4a70'),acid=('#f8ffc8','#c8f03a','#3f9a14','#26341e'),volt=('#ffffff','#ff9ae8','#e01890','#3a1c40'),void=('#f4e0ff','#c08aff','#5a1ad0','#1c1030'))[b]
    t=(f+.6)/14; r=random.Random(5)
    for k in range(26):
        d=Vector((r.gauss(0,1),r.gauss(0,.6),r.gauss(.1,1))).normalized(); dl=r.uniform(0,.22); u=max(0,min(1,(t-dl)/(1-dl))); 
        if u<=0: continue
        e=1-(1-u)**3; R=r.uniform(.8,1.25)*(.45+1.0*math.sin(math.pi*min(1,u*.62+.16)))*(1-max(0,(u-.62)/.38)**1.4); ps=d*(.35+2.05*e*r.uniform(.6,1)); ps.z+=.8*u*u
        if R<.06: continue
        heat=max(0,1-u*1.65+r.uniform(-.12,.12)); m=bpy.data.materials.new('b'); m.use_nodes=True; N=m.node_tree.nodes; L_=m.node_tree.links; p=[x for x in N if x.type=='BSDF_PRINCIPLED'][0]; p.inputs['Roughness'].default_value=.9; p.inputs['Base Color'].default_value=hexc(c[3])
        tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=4; L_.new(tc.outputs['Object'],n.inputs[0]); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.4; a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; L_.new(n.outputs[0],a.inputs[0]); L_.new(lw.outputs[1],a.inputs[1]); a2=N.new('ShaderNodeMath'); a2.operation='ADD'; L_.new(a.outputs[0],a2.inputs[0]); a2.inputs[1].default_value=heat*1.25-.42
        rp=N.new('ShaderNodeValToRGB'); q=rp.color_ramp; q.elements[0].position=.08; q.elements[0].color=(0,0,0,1); q.elements[1].position=.85; q.elements[1].color=hexc(c[0]); x=q.elements.new(.32); x.color=hexc(c[2]); x=q.elements.new(.58); x.color=hexc(c[1]); L_.new(a2.outputs[0],rp.inputs[0]); L_.new(rp.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=1.25
        rock(tuple(ps),(R,R,R),m,None,k,.26,1.7,3,smooth=True)
    shot(f'bm_{b}{f:02d}',224,224,8.4,(0,0,.3),spp=12)
def misc(n):
    fresh(); ir=steel('#5a607a'); go=mat('#e8b84a',.25,.95,noise=.2)
    if n.startswith('cloud'): reset(); FOG['on']=False; ngt=n[6]=='n'; k=int(n[5]); ambient('#4a5aa8' if ngt else '#c8dcff',.35 if ngt else .75); dirsun((-.5,-.5,.9),'#9ab0ff' if ngt else '#fff4e0',1.0 if ngt else 2.6,20); cloud((0,0,0),3.0,mat('#ffffff',.95,ao=0,sss=.4),seed=k+2,n=26); return shot(n,480,240,10,(0,0,.9),spp=20)
    if n.startswith('bust'): i=int(n[4]); R=build(i); pose(R,i,'idle',.1); R.set('head',(0,2,-6)); [setattr(o,'hide_render',True) for o in kids(R.g['hull'])+kids(R.g['mount'])+[q for k_,v_ in R.g.items() if k_.startswith('tr') for q in kids(v_)]]; return shot(n,520,520,[4.7,5.0,5.6,5.8][i],(-1.55,0,[7.1,7.7,7.9,7.7][i]),az=24,el=5,spp=40)
    if n.startswith('crate'):
        c=dict(crate0='#ffc02e',crate1='#3dff8a',crate2='#ff5a3a')[n]; wd=mat('#8a5a34',.8,noise=.5,nscale=1.2,bump=.4,bscale=4); box((0,0,1.25),(2.9,2.2,2.3),wd,bevel=.1); [box((x,-.02,1.25),(.32,2.4,2.5),ir,bevel=.06) for x in(-1.3,1.3)]; [box((0,-.02,z),(3.1,2.4,.3),ir,bevel=.06) for z in(.2,2.35)]; [ball((x,-1.24,z),.09,go,seg=8) for x in(-1.3,1.3) for z in(.2,1.25,2.35)]; g=grp((0,-1.2,1.28)); cyl((0,.1,0),.72,.22,mat('#1a1c28',.4,.5),g,(90,0,0)); m=GL(c,2.6)
        if n=='crate1': box((0,-.18,0),(.95,.12,.3),m,g,bevel=.02); box((0,-.18,0),(.3,.12,.95),m,g,bevel=.02)
        elif n=='crate2': plate([(.15,.55),(-.4,-.1),(0,-.05),(-.15,-.55),(.4,.1),(0,.05)],.12,m,g,(0,-.18,0),bevel=0)
        else: plate([(0,.52),(.5,0),(.2,0),(.2,-.45),(-.2,-.45),(-.2,0),(-.5,0)],.12,m,g,(0,-.18,0),bevel=0)
        return shot(n,160,160,4.6,(0,0,1.6),az=16,el=12)
    if n=='chute': 
        v=[];f=[];N_=32
        for a in range(N_+1):
            for q in range(9): th=TAU*a/N_; ph=D(90*q/8); rr=2.9*math.sin(ph)*(1+.05*math.cos(th*8)*q/8); v.append((math.cos(th)*rr,math.sin(th)*rr,1.9*math.cos(ph)+.16*math.cos(th*8)*(q/8)**2))
        for k in range(8): fs=[(a*9+q,a*9+q+1,(a+1)*9+q+1,(a+1)*9+q) for a in range(k*4,k*4+4) for q in range(8)]; o=mesh(v,fs,cloth('#c8182f' if k%2 else '#e8e4dc'),None,(0,0,4.6)); o.modifiers.new('s','SOLIDIFY').thickness=.08
        [tube([(math.cos(TAU*q/8)*2.85,math.sin(TAU*q/8)*2.85,4.6),(math.cos(TAU*q/8)*.6,math.sin(TAU*q/8)*.5,0)],.035,mat('#e8e0d0',.8),smooth=False) for q in range(8)]; return shot(n,192,216,6.6,(0,0,3.6),el=6)
    if n.startswith('boar'):
        t=int(n[4])/6; hd=mat('#a8182a',.45,0,.5,noise=.4,bump=.4,bscale=3); fl=[mat(c,.5,emit=e,ao=0) for c,e in(('#ff5a10',1.6),('#ffb01e',1.8),('#ffec9a',2))]; r=grp((0,0,.5*abs(math.sin(TAU*t))),None,(0,8*math.sin(TAU*t),0)); iv=mat('#fff0cf',.3,0,.6); loft([(-4,3.6,.6,.8),(-3,3.7,1.6,1.7),(-.5,4.0,2.1,2.2),(1.6,3.8,1.9,1.9),(3,3.2,1.4,1.35),(4.3,2.7,.9,.85),(5,2.6,.75,.7)],hd,r)
        for k in range(16): u=k/15; x=2.6-u*7; tube([(0,0,0),(-.7,0,1.0),(-2.0-.5*math.sin(TAU*t+k),0,1.5+1.0*math.sin(TAU*t*2+k*1.7))],[.55,.42,.02],fl[k%3],r,(x,Rn.uniform(-.7,.7),5.5-1.4*u))
        for s in(-1,1):
            tube([(3.8,s*.8,2.2),(4.9,s*1.4,2.2),(5.5,s*1.4,3.3),(5.2,s*1.3,4.4)],[.35,.3,.2,.02],iv,r); ball((3.2,s*1.12,3.9),(.38,.18,.22),GL('#fff27a',7),r); ball((5.05,s*.3,2.65),(.1,.14,.2),mat('#2a0510'),r)
            for x,p in((1.8,0),(-2.6,.5)): a=TAU*(t+p+(.12 if s>0 else 0)); fx=1.9*math.cos(a); fz=.8*max(0,math.sin(a)); tube([(x,s*1.2,3),(x+fx*.4+.3,s*1.3,1.7+fz*.5),(x+fx,s*1.3,.1+fz)],[.75,.45,.3],hd,r); ball((x+fx+.1,s*1.3,fz),(.42,.34,.28),mat('#1a0a10',.5),r)
        return shot(n,320,256,13.6,(-.2,0,3.7),az=20,el=6,spp=18)
    if n.startswith('bird'):
        t=int(n[4])/8; F=math.sin(TAU*t); m=mat('#f4f6ff',.7); g=mat('#3a4058',.7); loft([(-1.6,0,.1,.08),(-.6,0,.34,.3),(.5,0,.36,.34),(1.1,.05,.24,.24),(1.4,.05,.1,.1)],m); cone((1.35,0,.04),.1,.45,mat('#ffb02e',.5),None,(0,90,0),seg=8); plate([(-1.3,0),(-2.3,.3),(-2.3,-.25)],.4,g)
        for s in(-1,1): a=D(18+38*F); a2=D(-6+30*math.sin(TAU*t-.9)); p=[Vector((.5,s*.2,.1)),Vector((.7,s*(.2+1.5*math.cos(a)),.1+1.5*math.sin(a)))]; p.append(p[1]+Vector((-.5,s*1.8*math.cos(a2),1.8*math.sin(a2)))); v=[tuple(p[0]),tuple(p[1]),tuple(p[2]),tuple(p[1]+Vector((-1.0,0,0))),tuple(p[0]+Vector((-1.1,0,0)))]; mesh(v,[(0,1,3,4),(1,2,3)],m,smooth=False); mesh([tuple(Vector(v[2])*1.0),tuple(Vector(v[2])*.7+Vector(v[1])*.3),tuple(Vector(v[2])*.7+Vector(v[3])*.3)],[(0,1,2)],g,None,(0,0,.02),smooth=False)
        return shot(n,96,80,6,(-.3,0,.1),az=22,el=14,spp=12)
    if n=='mega':
        m=mat('#1f86d0',.25,.05,.9,noise=.3,grad=(0,6,'#0f5aa8'),bump=.15); wh=mat('#eaf6ff',.35,0,.6); gm=mat('#c8344a',.35,0,.8); dk=mat('#3a0614',.6)
        v=[];f=[];N_=40; pf=[(0,3.4),(2,3.55),(4,3.6),(6,3.5),(8,3.2),(9.4,2.9)]
        for z,rr in pf:
            for a in range(N_): th=TAU*a/N_; v.append((math.cos(th)*rr,math.sin(th)*rr*.8,z+(1.5*abs(math.cos(th))**2.2*(z/9.4)**2)))
        fr=[];wf=[]
        for q in range(5):
            for a in range(N_): th=TAU*(a+.5)/N_; (wf if math.sin(th)<-.55 else fr).append((q*N_+a,q*N_+(a+1)%N_,(q+1)*N_+(a+1)%N_,(q+1)*N_+a))
        mesh(v,fr,m,sub=1); mesh(v,wf,wh,sub=1); ball((0,0,8.9),(2.75,2.1,2.6),dk); lip=[(math.cos(TAU*a/24)*2.95,math.sin(TAU*a/24)*2.36,9.45+1.5*abs(math.cos(TAU*a/24))**2.2) for a in range(25)]; tube(lip,.42,gm)
        for a in range(24): th=TAU*(a+.5)/24; [cone((math.cos(th)*q_,math.sin(th)*q_*.8,9.5+1.5*abs(math.cos(th))**2.2-(.1 if o else 0)),.33-o*.05,1.25-o*.25,mat('#ffffff',.18,0,.8,ao=.2),None,(math.sin(th)*(28+o*14),-math.cos(th)*(28+o*14),0),seg=8) for q_,o in((2.95,0),(2.5,1))]
        for s in(-1,1): ball((s*2.75,-1.35,6.6),(.42,.3,.5),GL('#ff3b4e',4)); tube([(s*3.3,-.9,7.5),(s*2.4,-1.9,7.3)],[.2,.12],m); [tube([(s*(3.1-q*.05),-1.35-.12*q,4.4-q*.7),(s*2.5,-2.1-.1*q,4.2-q*.7)],.1,GL('#46e6ff',3)) for q in range(3)]; plate([(0,0),(3.0,-1.6),(1.0,-2.4),(0,-2)],.35,m,None,(s*3.0,0,3.4),(0,0,0 if s>0 else 180),bevel=.12)
        [tube([(1.4*q,-2.55+abs(q)*.4,2.4),(1.0*q,-2.65+abs(q)*.3,5.6)],.05,mat('#8fb0d0',.6)) for q in(-1,0,1)]; return shot(n,560,600,12.6,(0,0,5.6),el=16,spp=30)
    # ----- interface hardware
    if n=='wind':
        dr=mat('#23283e',.35,.8,.5,noise=.3); cyl((0,.3,0),3.5,.6,dr,None,(90,0,0),bevel=.2); ring((0,-.3,0),3.5,.34,go,None,(90,0,0)); ring((0,-.42,0),3.02,.12,ir,None,(90,0,0)); cyl((0,-.32,0),2.95,.1,mat('#0c1430',.15,.2,1),None,(90,0,0))
        for k in range(32): a=TAU*k/32; box((math.cos(a)*2.62,-.46,math.sin(a)*2.62),(.36 if k%8==0 else .2,.06,.09),GL('#7ae8ff',2.2 if k%8==0 else .9),rot=(0,-math.degrees(a),0),bevel=0)
        for s in(-1,1): 
            for q in range(3): plate([(0,.42-q*.12),(2.5-q*.45,1.0-q*.75),(1.9-q*.35,.35-q*.62),(0,-.25-q*.1)] if s>0 else [(0,.42-q*.12),(-2.5+q*.45,1.0-q*.75),(-1.9+q*.35,.35-q*.62),(0,-.25-q*.1)],.26,go if q%2==0 else mat('#b06a24',.3,.95),None,(s*3.55,.1+q*.12,-.1-q*.3),bevel=.07)
        ball((0,-.2,3.6),(.5,.4,.5),mat('#ff3b4e',.1,0,1,emit=.7)); ring((0,-.3,3.6),.55,.13,go,None,(90,0,0)); [ball((math.cos(a)*3.5,-.62,math.sin(a)*3.5),.14,ir,seg=10) for a in(.5,1.1,2.04,2.64,3.64,4.2,5.2,5.78)]; return shot(n,384,256,12.6,(0,0,.1),el=6,spp=40)
    if n=='needle': plate([(-2.3,.5),(-1.7,0),(-2.3,-.5),(-1.3,-.30),(.9,-.24),(.75,-.72),(2.35,0),(.75,.72),(.9,.24),(-1.3,.30)],.3,mat('#ff4a3a',.2,.1,1,emit=.5,grad=(-.6,.6,'#ffb02e')),bevel=.08); cyl((0,-.1,0),.42,.3,go,None,(90,0,0)); return shot(n,192,96,5.2,spp=30)
    if n.startswith('fire'):
        k=int(n[4]); c=['#e0182c','#4a4c5c','#ff9a10','#1fa0c8'][k]; cyl((0,.6,0),3.0,.8,mat('#23283e',.35,.8,.5),None,(90,0,0),bevel=.25); ring((0,-.15,0),2.85,.3,go if k!=1 else ir,None,(90,0,0)); [ball((math.cos(a)*2.85,-.45,math.sin(a)*2.85),.12,ir,seg=8) for a in[TAU*q/12 for q in range(12)]]; g=grp((0,-.1,0)); loft([(0,0,2.45,2.45),(.35,0,2.4,2.4),(.7,0,2.1,2.1),(.85,0,1.4,1.4),(.9,0,.2,.2)],mat(c,.16,.1,1,emit=.18 if k!=1 else 0,grad=(-2.4,2.4,['#ff6a4a','#6a6c80','#ffe060','#7ae8ff'][k])),g,rot=(0,0,-90)); return shot(n,240,240,6.6,el=8,spp=40)
    if n=='key': loft([(0,0,2.7,2.7),(.4,0,2.7,2.7),(.8,0,2.4,2.4),(.9,0,1.2,1.2)],mat('#2f3654',.3,.55,.8,grad=(-2.6,2.6,'#5a6492')),rot=(0,0,-90),pw=5); return shot(n,128,128,5.8,el=6,spp=40)
    if n=='panel':                                         # 9-slice frame: bevelled plate, gold corners
        box((0,.5,0),(9.8,1,9.8),mat('#1a1e30',.4,.75,.3,noise=.35,nscale=.8,bump=.08,bscale=8),bevel=.5); box((0,.1,0),(8.3,.6,8.3),mat('#0c0e1a',.6,.3),bevel=.1); [tube([(sx*4.65,-.05,sz*2.6),(sx*4.65,-.05,sz*4.65),(sx*2.6,-.05,sz*4.65)],.22,go,smooth=False) for sx in(-1,1) for sz in(-1,1)]; [ball((sx*4.3,-.1,sz*4.3),.22,ir,seg=12) for sx in(-1,1) for sz in(-1,1)]; return shot(n,192,192,10,spp=40)
    if n=='deck':                                          # console strip, tiles sideways
        m=mat('#2a3048',.38,.75,.3,noise=.4,nscale=.5,bump=.08,bscale=6); cyl((-11,1.0,0),2.6,22,m,None,(0,90,0),bevel=0); box((0,-3,1.8),(22,.8,.30),go,bevel=.08); box((0,-3,1.52),(22,.5,.12),GL('#ff6a2a',1.4),bevel=0); [ball((-9+q*2,-1.45,-1.3),.13,ir,seg=10) for q in range(10)]; [box((-10+q*4,-1.35,-.1),(.08,.3,3),mat('#0c0e1a',.8),bevel=0) for q in range(6)]; return shot(n,512,128,16,(0,0,0),el=0,spp=40)
if __name__=='__main__':
    for j in sys.argv[1:]:
        k,*a=j.split(':'); a=[int(x) if x.isdigit() else x for x in a]; dict(tile=tile,trim=trim,prop=prop,ammo=ammo,cannon=cannon,dragon=dragon,boom=boom,misc=misc)[k](*a)
