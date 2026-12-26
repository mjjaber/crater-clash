from kit import *
import json
from mathutils import noise as ns
NIGHT=False; WI=0; RN=random.Random(1)
def ic(sub):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); v=[x.co.copy() for x in bm.verts]; f=[[q.index for q in p.verts] for p in bm.faces]; bm.free(); return v,f
_ic={}
def rock(loc,size,m,par=None,seed=0,amp=.35,fr=1.3,sub=4,flat=None,strata=0,smooth=False,rot=(0,0,0)):
    if sub not in _ic: _ic[sub]=ic(sub)
    V,F=_ic[sub]; o=[]; sd=Vector((seed*7.3,seed*3.1,seed*1.7))
    for p in V:
        d=1+amp*ns.fractal(p*fr+sd,1,2,5)+amp*.6*(abs(ns.noise(p*fr*2.2+sd))-.2)
        q=p*d; z=q.z
        if strata: z=z*.6+.4*round(z*strata)/strata+.02*ns.noise(q*6)
        if flat is not None and z>flat: z=flat+(z-flat)*.12
        o.append((q.x*size[0],q.y*size[1],z*size[2]))
    return mesh(o,F,m,par,loc,rot,smooth)
def spire(loc,r,h,m,par=None,seed=0,twist=.4,seg=26,rows=26,pw=1.5,amp=.4,lean=(0,0),smooth=False):
    v=[];f=[]
    for i in range(rows+1):
        t=i/rows
        for j in range(seg):
            a=TAU*j/seg; p=Vector((math.cos(a)*1.2,math.sin(a)*1.2,t*h/r*.7+seed*5)); n=ns.fractal(p*1.3,1,2,4); rr=r*((1-t)**(1/pw)*.92+.02)*(1+amp*n+.12*ns.noise(Vector((0,seed,t*14)))); v.append((math.cos(a+twist*t)*rr+lean[0]*t*t,math.sin(a+twist*t)*rr+lean[1]*t*t,t*h))
    for i in range(rows):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    f.append(tuple(rows*seg+j for j in range(seg))); return mesh(v,f,m,par,loc,(0,0,0),smooth)
def tower(loc,r,h,m,roof=None,win=None,par=None,seed=0,sides=20,bat=True,broken=False,rh=1.3,trim=None):
    rnd=random.Random(seed); g=grp(loc,par); trim=trim or m
    cone((0,0,-8),r*1.12,h+8,m,g,r2=r*.94,seg=sides,bevel=.05)
    for z in (h*.33,h*.66): cyl((0,0,z),r*1.06,.35,trim,g,seg=sides)
    cone((0,0,h-.2),r*1.0,1.0,trim,g,r2=r*1.28,seg=sides); cyl((0,0,h+.75),r*1.28,.7,m,g,seg=sides)
    if bat:
        n=max(8,int(r*4))
        for k in range(n):
            if broken and rnd.random()<.45: continue
            a=TAU*k/n; box((math.cos(a)*r*1.16,math.sin(a)*r*1.16,h+1.95),(.5,TAU*r*1.16/n*.55,1.1),m,g,(0,0,math.degrees(a)),.08)
    if roof: cone((0,0,h+1.3),r*1.4,r*2*rh,roof,g,seg=sides); cyl((0,0,h+1.3+r*2*rh-.4),.08,1.8,trim,g,seg=8); ball((0,0,h+1.3+r*2*rh+1.3),.28,trim,g,seg=10)
    if win:
        for q in range(int(h/4.5)):
            for a in (-125,-90,-55):
                if rnd.random()<.45: continue
                a0=D(a+rnd.uniform(-8,8)); z=2.5+q*4.5; e=grp((math.cos(a0)*r*1.03,math.sin(a0)*r*1.03,z),g,(0,0,math.degrees(a0)+90)); box((0,0,0),(.95*min(1,r/2.4),.35,1.9),trim,e,bevel=.05); box((0,-.14,-.05),(.6*min(1,r/2.4),.2,1.45),win,e,bevel=.03); ball((0,-.14,.68),(.3*min(1,r/2.4),.12,.35),win,e,seg=12)
    return g
def arch(loc,w,h,d,m,par=None,rot=(0,0,0),th=1.2):
    g=grp(loc,par,rot); n=14; pts=[(-w/2-th,-8),(-w/2-th,h-w/2)]+[((w/2+th)*-math.cos(math.pi*k/n),h-w/2+(w/2+th)*math.sin(math.pi*k/n)) for k in range(1,n)]+[(w/2+th,h-w/2),(w/2+th,-8),(w/2,-8),(w/2,h-w/2)]+[(w/2*math.cos(math.pi*k/n),h-w/2+w/2*math.sin(math.pi*k/n)) for k in range(1,n)]+[(-w/2,h-w/2),(-w/2,-8)]
    plate(pts,d,m,g,bevel=.12); return g
def gear(R,m,par=None,loc=(0,0,0),rot=(0,0,0),teeth=16,th=1.2,hub=None,spokes=6):
    g=grp(loc,par,rot); pts=[]
    for k in range(teeth):
        for q,rr in ((-.32,R*.88),(-.2,R),(.2,R),(.32,R*.88)): a=TAU*(k+q)/teeth; pts.append((math.cos(a)*rr,math.sin(a)*rr))
    o=[];n=len(pts); inn=[(math.cos(TAU*k/n)*R*.66,math.sin(TAU*k/n)*R*.66) for k in range(n)]; v=[];f=[]
    for y in (-th/2,th/2): v+=[(x,y,z) for x,z in pts]+[(x,y,z) for x,z in inn]
    for k in range(n): j=(k+1)%n; f+=[(k,j,n+j,n+k),(2*n+j,2*n+k,3*n+k,3*n+j),(j,k,2*n+k,2*n+j),(n+k,n+j,3*n+j,3*n+k)]
    mesh(v,f,m,g,bevel=.1); hub=hub or m
    ring((0,-th*.5,0),R*.74,R*.03,hub,g,(90,0,0)); cyl((0,th*.7,0),R*.2,th*1.4,hub,g,(90,0,0),bevel=.12); cyl((0,-th*.6,0),R*.09,.5,m,g,(90,0,0))
    for k in range(spokes): a=360*k/spokes; e=grp((0,0,0),g,(0,a,0)); box((R*.42,0,0),(R*.55,th*.6,R*.13),m,e,bevel=.1,taper=(1,1)); ball((R*.74,-th*.55,0),R*.035,hub,e,seg=10)
    return g
def leaves(loc,c,m,par,seed):
    rnd=random.Random(seed); v=[];f=[]; n=int(150+40*c)
    for k in range(n):
        d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(.25,1))).normalized(); p=Vector((d.x*c,d.y*c*.85,d.z*c*.68))*rnd.uniform(.78,1.12)*(1+.25*ns.noise(d*2+Vector((seed,0,0)))); u=d.cross(Vector((rnd.random()-.5,rnd.random()-.5,rnd.random()))).normalized(); w=(d+Vector((0,0,-.5))).normalized().cross(u); s=c*rnd.uniform(.13,.22); b=len(v)
        v+=[tuple(p-u*s),tuple(p+w*s*.55+d*s*.25),tuple(p+u*s*1.2-d*s*.1),tuple(p-w*s*.55+d*s*.25)]; f.append((b,b+1,b+2,b+3))
    mesh(v,f,m,par,loc,smooth=False); rock(loc,(c*.86,c*.74,c*.58),m,par,seed,.3,2,3)
def tree(loc,h,r,bark,leaf,par=None,seed=0,clump=3.2,n=9,lean=0,bare=False,glowm=None):
    rnd=random.Random(seed); g=grp(loc,par); p=[(0,0,-4),(rnd.uniform(-.6,.6)*r,0,h*.3),(lean*.5+rnd.uniform(-1,1)*r,0,h*.62),(lean,0,h)]; tube(p,[r*1.5,r,r*.75,r*.4],bark,g,res=5)
    for k in range(5): a=TAU*k/5+seed; tube([(0,0,1.2),(math.cos(a)*r*1.8,math.sin(a)*r*1.8,.2),(math.cos(a)*r*3.4,math.sin(a)*r*3.4,-2.4)],[r*.7,r*.45,.05],bark,g,res=4)
    for k in range(n):
        a=TAU*k/n*1.6+rnd.random(); L=h*rnd.uniform(.28,.5); s=h*rnd.uniform(.5,.95); b0=(lean*(s/h)**2,0,s); e=(b0[0]+math.cos(a)*L,math.sin(a)*L*.6,s+L*rnd.uniform(.15,.75)); tube([b0,((b0[0]+e[0])/2,e[1]/2,(b0[2]+e[2])/2+rnd.uniform(-1,1.5)),e],[r*.45,r*.28,.06],bark,g,res=4)
        if not bare:
            for q in range(3): c=clump*rnd.uniform(.55,1.05); leaves((e[0]+rnd.uniform(-1,1)*clump*.8,e[1]+rnd.uniform(-1,1)*clump*.5,e[2]+rnd.uniform(-.3,.8)*clump*.6),c,leaf[(k+q)%len(leaf)],g,seed+k*7+q)
    return g
def crystal(loc,r,h,m,par=None,rot=(0,0,0),sides=6):
    v=[(r*math.cos(TAU*j/sides)*q,r*math.sin(TAU*j/sides)*q,z) for q,z in ((.72,-h*.2),(1,h*.62)) for j in range(sides)]+[(r*.1,0,h)]; f=[(j,(j+1)%sides,sides+(j+1)%sides,sides+j) for j in range(sides)]+[(sides+j,sides+(j+1)%sides,2*sides) for j in range(sides)]
    return mesh(v,f,m,par,loc,rot,False,bevel=.04*r)
def cloud(loc,s,m,par=None,seed=0,n=11):
    rnd=random.Random(seed); g=grp(loc,par)
    for k in range(n): x=rnd.uniform(-1,1); q=(1-abs(x)*.75)*rnd.uniform(.55,.8); rock((x*s*1.5,rnd.uniform(-.3,.3)*s,q*s*.3),(q*s*.8,q*s*.6,q*s*.52),m,g,seed*9+k,.14,2.0,4,smooth=True)
    return g
def skull(loc,s,m,dk,par=None,rot=(0,0,0)):                 # long horned dragon skull, facing +X
    g=grp(loc,par,rot); g.scale=(s,s,s); loft([(-1.6,.2,.9,.8),(-.6,.35,1.25,1.1),(.5,.1,1.0,.85),(1.6,-.15,.7,.55),(2.8,-.3,.6,.42),(3.4,-.4,.35,.25)],m,g,pw=2.5); loft([(-1.2,-1.0,.8,.3),(.5,-1.15,.7,.28),(2.0,-1.15,.5,.24),(3.0,-1.05,.3,.18)],m,g,rot=(0,9,0))
    for q in (-1,1):
        ball((.35,q*.92,.35),(.5,.3,.42),dk,g); ball((2.9,q*.35,-.08),(.22,.18,.16),dk,g); tube([(-1.0,q*.8,.9),(-2.4,q*1.4,1.9),(-3.9,q*1.5,1.7),(-4.8,q*1.3,2.5)],[.42,.34,.2,.03],m,g); tube([(-1.2,q*1.0,.1),(-2.2,q*1.6,.1),(-3.0,q*1.7,.5)],[.3,.2,.03],m,g); plate([(-.4,.9),(1.1,.6),(1.0,.35),(-.3,.55)],.4,m,g,(0,q*.95,.1),bevel=.08)
        for k in range(7): cone((.7+k*.38,q*(.72-k*.055),-.42-k*.035),.12,.55-.04*k,m,g,(180,0,0),seg=8); cone((.9+k*.33,q*(.58-k*.05),-1.0),.09,.36,m,g,seg=8)
    return g
def pagoda(loc,s,tiers,wall,roof,wood,win,par=None):
    g=grp(loc,par); g.scale=(s,s,s); z=0; w=5
    box((0,0,-3),(w+3,w+3,6),wall,g,bevel=.2)
    for t in range(tiers):
        box((0,0,z+1.5),(w,w,3),wood,g,bevel=.05); box((0,-w/2-.02,z+1.5),(w*.8,.12,2.0),win,g,bevel=.02)
        for q in range(7): box((-w*.4+w*.8*q/6,-w/2-.12,z+1.5),(.16,.14,2.1),wood,g,bevel=.02)
        for q in (-1,1): cyl((q*w/2,-w/2,z),.22,3,roof,g,seg=10)
        R=w*.98; H=2.4; v=[];f=[];n=9                           # curved roof with swept corners
        for sd in range(4):
            c,s_=math.cos(TAU*sd/4),math.sin(TAU*sd/4); b=len(v)
            for i in range(6):
                u=i/5; rr=R*(1-u)+w*.26*u; zz=z+3+H*(u**1.7)
                for j in range(n): k=(j/(n-1)-.5)*2; x=k*rr; y=-rr; zc=zz+1.1*(abs(k)**3.2)*(1-u)**2; v.append((x*c-y*s_,x*s_+y*c,zc))
            f+=[(b+i*n+j,b+i*n+j+1,b+(i+1)*n+j+1,b+(i+1)*n+j) for i in range(5) for j in range(n-1)]
        o=mesh(v,f,roof,g); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.32
        for q in (-1,1):
            tube([(q*w*.26,-w*.26,z+3+H),(q*R*.66,-R*.66,z+3.7),(q*R*1.02,-R*1.02,z+4.35)],[.2,.2,.14],wood,g); ball((q*R*.98,-R*.98,z+3.3),(.28,.28,.4),win,g,seg=12)
        z+=3+H*.86; w*=.78
    cone((0,0,z),.4,3.4,win if NIGHT else roof,g); return g
def torii(loc,s,m,dk,par=None,rot=(0,0,0)):
    g=grp(loc,par,rot); g.scale=(s,s,s)
    for q in (-1,1): cone((q*4,0,-6),.75,16,m,g,r2=.6); cyl((q*4,0,-.2),.95,1,dk,g)
    tube([(-6.8,0,11.1),(-3,0,10.4),(3,0,10.4),(6.8,0,11.1)],.52,m,g,flat=(1,1.1,1)); tube([(-7.2,0,11.95),(-3,0,11.2),(3,0,11.2),(7.2,0,11.95)],.42,dk,g,flat=(1,1.6,1)); box((0,0,7.9),(10.4,.7,.8),m,g); box((0,-.1,9.4),(1.3,.6,2.0),dk,g); return g
def bld(loc,w,d,h,m,win,par=None,seed=0,neon=None):
    rnd=random.Random(seed); g=grp(loc,par); box((0,0,h/2-6),(w,d,h+12),m,g,bevel=.12); z=h
    if rnd.random()<.7: box((0,0,h+1.2),(w*.66,d*.7,2.6),m,g,bevel=.1); z=h+2.5
    if rnd.random()<.6: cyl((w*.12,0,z),.1,5+rnd.random()*4,m,g,seg=8); ball((w*.12,0,z+5),.25,win[1],g,seg=10)
    cols=max(3,int(w/1.15)); vs=[[],[],[]]
    for q in range(int(h/1.5)):
        for c in range(cols):
            if rnd.random()<(.80 if NIGHT else .88): vs[rnd.choice((0,0,0,1,2))].append((-w/2+w*(c+.5)/cols,1.2+q*1.5))
    for k,l in enumerate(vs):
        if not l: continue
        v=[];f=[]
        for x,z0 in l: b=len(v); s=w/cols*.32; v+=[(x-s,-d/2-.06,z0-.42),(x+s,-d/2-.06,z0-.42),(x+s,-d/2-.06,z0+.42),(x-s,-d/2-.06,z0+.42)]; f.append((b,b+1,b+2,b+3))
        mesh(v,f,win[k],g,smooth=False)
    if neon:
        for q in (-1,1): box((q*(w/2+.04),-d/2-.04,h/2),(.16,.16,h*.96),neon,g,bevel=0)
        box((0,-d/2-.05,h-.4),(w,.2,.25),neon,g,bevel=0)
    for z0 in (h*.35,h*.7): box((0,0,z0),(w+.35,d+.35,.45),m,g,bevel=.05)
    return g
def G(c,e): return mat(c,.5,emit=e,ao=0)
CAMZ=15; CD=110
TOPS=[('#7fb4e8','#2a4a9a'),('#7ab8a0','#3a3a90'),('#8ab4f0','#3a5ac0'),('#a88ae8','#3a2a9a'),('#c87a90','#6a2a70'),('#6a6ad8','#3a2a90'),('#c8a0b0','#5a3a80'),('#e89ab0','#6a2a80')]
def setup(fogday,fognight,a=95,b=330,mx=.9,low=.85,z0=-16,z1=6):
    f=fognight if NIGHT else fogday; FOG.update(on=True,col=f,a=a+28,b=b*1.25,max=mx*.86,low=low*.62,z0=z0-3,z1=z1-5,top=TOPS[WI][NIGHT])
def pcam(cx=0,cz=CAMZ,w=100):
    c=bpy.data.cameras.new('c'); c.lens_unit='FOV'; c.angle=2*math.atan(w/2/CD); c.clip_end=3000; o=bpy.data.objects.new('c',c); o.location=(cx,-CD,cz+4); o.rotation_euler=(Vector((0,0,-2))-Vector((0,-CD,2))+Vector((0,0,0))).to_track_quat('-Z','Y').to_euler(); o.rotation_euler=(D(90-2),0,0); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
def light(d,col,e,amb,ae,ncol='#8fb0ff',ne=1.1,namb='#3a4a90',nae=.42,rim=None):
    if NIGHT: dirsun((-.5,-.35,.8),ncol,ne,3); ambient(namb,nae)
    else: dirsun(d,col,e,3); ambient(amb,ae)
    if rim: dirsun((.8,.6,.35),rim[0],rim[1]*(.6 if NIGHT else 1),6)
def hill(y,z,m,seed,amp=6,fr=.05,w=170,dep=60):               # rolling ground sheet
    n=90;k=16;v=[];f=[]
    for j in range(k):
        for i in range(n): x=-w/2+w*i/(n-1); yy=y+dep*j/(k-1); v.append((x,yy,z+amp*ns.fractal(Vector((x*fr,yy*fr,seed)),1,2,5)+j*.25))
    for j in range(k-1):
        for i in range(n-1): f.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    return mesh(v,f,m)
P={}                                                           # animated parts: name -> dict(root, anim, front)
def part(name,anim,front=True,**k): g=grp((0,0,0)); P[name]=dict(g=g,anim=anim,front=front,**k); return g
def w0():
    setup('#8fd6cf','#1b3a66',80,300,.92,.8,-14,2); light((-.6,-.7,.9),'#ffeec2',4.2,'#7fc8d8',.8,rim=('#ffe2a0',2.5))
    st=mat('#8c9a8e',.85,noise=.6,nscale=.35,bump=.5,bscale=1.2,crack=(.55,None,1),moss='#3f9a57'); sd=mat('#5f7673',.85,noise=.6,nscale=.3,bump=.5,crack=(.5,None,1),moss='#2f8058'); rf=mat('#2f6f78',.6,noise=.5,nscale=.6,bump=.4,bscale=2,moss='#4fae5c'); go=mat('#d9a441',.3,.9); wi=G('#ffd27a',5) if NIGHT else mat('#17323c',.2)
    for x,y,r,h,b in ((-46,60,6,30,0),(-30,95,7,44,1),(-12,120,8,58,1),(12,120,8,52,1),(33,100,7,42,1),(50,65,6,28,0),(-22,45,4,24,0),(25,48,4.4,26,1)): tower((x,y,-8),r,h,sd if y>80 else st,rf if b else None,wi,seed=int(x+99),broken=not b,trim=st,rh=1.6)
    box((0,118,14),(44,10,40),sd,bevel=.4); ring((0,112,24),6,.8,st,None,(90,0,0)); cyl((0,113.5,24),5.6,1,wi,None,(90,0,0)); [box((0,111.8,24),(.5,.5,11.4),st,None,(0,a,0)) for a in (0,45,90,135)]
    for k in range(5): arch((-39+k*15.2,30,-9),10,19-(k%2),4,st,rot=(0,0,-6)); 
    box((-9,28.6,12.1),(76,4.4,1.8),st,rot=(0,0,-6),bevel=.2); [box((-46+k*3.4,26.5+0,13.7),(1.5,.8,1.6),st,rot=(0,0,-6)) for k in range(22) if RN.random()<.7]
    g=grp((37,16,-9),None,(0,-9,-26)); g.scale=(1.25,)*3; kn=mat('#8fa096',.75,noise=.65,nscale=.5,bump=.6,bscale=1.5,moss='#4aa25a',crack=(.5,None,1)); db=mat('#16282c',.9); ey=G('#7dffe0',8 if NIGHT else 3.5)
    loft([(-4,0,7.4,7.0),(2,0,7.2,6.8),(7,0,6.8,6.4),(11,0,5.6,5.4),(13.6,0,3.4,3.2),(14.6,0,.8,.8)],kn,g,rot=(0,-90,0)); ring((0,0,3.2),7.15,.45,go,g); plate([(-5.4,9.6),(-.9,8.7),(.9,8.7),(5.4,9.6),(5.0,7.4),(1.1,7.0),(1.1,1.2),(-1.1,1.2),(-1.1,7.0),(-5.0,7.4)],6,db,g,(0,-4.35,0),bevel=.1); [ball((q*2.9,-6.35,8.2),(1.25,.4,.42),ey,g,(0,q*-10,0)) for q in (-1,1)]; [ball((q*(2.2+k*1.1),-6.6+k*.5,3.4+(k%2)*1.3),(.3,.2,.3),db,g,seg=10) for q in (-1,1) for k in range(3)]
    for q in (-1,1): tube([(q*6.3,0,9.5),(q*10,0,10.5),(q*11.6,-.5,15),(q*9.4,-1,19)],[1.7,1.5,1.0,.08],mat('#cfc4a4',.6,noise=.5,nscale=.6,bump=.4),g)
    plate([(-.6,12),(0,18),(-7,17),(-9,9)],1.0,mat('#a83a3a',.8,noise=.4,bump=.4),g,(1.5,2,1),(0,0,90),.2)
    sw=grp((15,24,-10),None,(0,7,-12)); bl=mat('#b9cdd0',.3,.85,noise=.45,nscale=.3,col2='#5f8480',bump=.2); plate([(-1.9,-6),(1.9,-6),(1.7,24),(-1.7,24)],.9,bl,sw,bevel=.3); box((0,-.3,10),(.5,.9,28),db,sw,bevel=.05); box((0,0,25),(11,2,1.7),go,sw,bevel=.4); [ball((q*5.8,0,25),1.25,go,sw) for q in (-1,1)]; cyl((0,0,25.6),.8,7,mat('#6a3a34',.8,bump=.4),sw); ball((0,0,33.4),1.7,go,sw); ball((0,-1.1,25),(.95,.6,.95),ey,sw)
    for k in range(9): rock((RN.uniform(-60,60),RN.uniform(-6,26),-12),(RN.uniform(4,9),5,RN.uniform(4,8)),st,seed=k,flat=.5)
    wt=mat('#2c9c9b' if not NIGHT else '#12406a',.08,.1,1,bump=.25,bscale=.7,ao=0); n=60; hill(-40,-9.5,wt,3,.5,.3,320,360)
    for n_,x,y,s,sd_ in (('isle1',-24,20,1,3),('isle2',8,34,.7,8)):
        g=part(n_,'bob',True,per=9+s*3,amt=1.4); e=grp((x,y,27+s*2),g); e.scale=(s,s,s); rock((0,0,-2.2),(6,4,5),st,e,sd_,.5,1.2,flat=.35); tower((-1,0,0),1.7,5,st,rf,wi,e,sd_,rh=1.5); tree((2.8,-.5,0),4.5,.35,mat('#5a4030',.9),[mat('#58b05a',.8,noise=.5,nscale=1),mat('#8fd06a',.8,noise=.4,nscale=1)],e,sd_,1.3,6)
def w1():
    setup('#a8b878','#2a1450',70,260,.93,.75,-16,2); light((.5,-.6,.9),'#fff0b0',3.8,'#a8c890',.75,'#b48cff',1.2,'#4a2a90',.5,rim=('#d8ff7a',2.5))
    bk=mat('#5a3a5c',.9,noise=.6,nscale=.6,bump=.8,bscale=2.2,moss='#6a9a3a'); b2=mat('#43304e',.9,noise=.6,nscale=.4,bump=.7,bscale=2,moss='#5f8a3a'); lf=[mat(c,.75,noise=.3,nscale=.6,ao=.12) for c in ('#5b8f3a','#3f7a4a','#8ab545','#6a4a9a')]
    for k,(x,y,h,r,l) in enumerate(((-52,70,44,3.6,6),(-26,110,58,4,-5),(8,130,64,4.4,5),(36,105,55,3.8,-6),(56,72,42,3.4,-7))): tree((x,y,-8),h,r,b2,lf,seed=k+3,clump=7,n=9,lean=l)
    for x,l,r,sd in ((-49,14,4.4,21),(50,-15,4.8,23)): tree((x,12,-10),40,r,bk,lf,seed=sd,clump=5.2,n=8,lean=l)
    cap=[mat(c,.35,0,.7,noise=.3,nscale=.6,emit=(.9 if NIGHT else .12)) for c in ('#7a2ad8','#86c81e','#c4205e')]; stl=mat('#9a8aa8',.7,noise=.3,nscale=1,bump=.2); sp=G('#f4ff9a',5 if NIGHT else 1.2)
    for k,(x,y,h,r,c) in enumerate(((-24,28,20,9,0),(-14,18,11,5,1),(20,34,25,11,1),(31,20,13,6,2),(-36,16,9,4.6,2),(9,22,8,4,0),(38,6,7,3.4,0),(2,60,24,10,2))):
        g=grp((x,y,-7),None,(0,RN.uniform(-6,6),0)); tube([(0,0,-3),(.6,0,h*.5),(0,0,h)],[r*.24,r*.16,r*.2],stl,g); v=[];f=[]
        prof=[(0,1.0),(.35,.95),(.68,.76),(.92,.42),(1.0,.08),(.93,-.06),(.5,.10),(.16,.14)]; n=32
        for a in range(n):
            for q,z in prof: v.append((math.cos(TAU*a/n)*q*r,math.sin(TAU*a/n)*q*r,h+z*r*.62))
        for a in range(n):
            for q in range(len(prof)-1): i0=a*len(prof)+q; i1=((a+1)%n)*len(prof)+q; f.append((i0,i1,i1+1,i0+1))
        mesh(v,f,cap[c],g); 
        for q in range(15): a=RN.uniform(-math.pi,.0); e=RN.uniform(.25,.88); z=[(1-e*e)*1.0][0]; ball((math.cos(a)*e*r,math.sin(a)*e*r,h+z*r*.60),(r*.08*RN.uniform(.6,1.6),r*.05,r*.075),sp,g,seg=10)
        ring((0,0,h*.80),r*.26,r*.05,stl,g)
    gd=mat('#3c3a34',.95,noise=.7,nscale=.5,bump=.8,bscale=2,moss='#5c7a34'); hill(-14,-10,gd,5,7,.06,190,150); ga=G('#c8ff3f' ,6 if NIGHT else 1.6)
    for k in range(26): x,y=RN.uniform(-58,58),RN.uniform(-8,40); ball((x,y,-7+RN.uniform(0,3)),RN.uniform(.25,.6),ga,seg=10)
    for i,(x,z) in enumerate(((-40,36),(-29,39),(24,39),(41,36),(5,41))):
        g=part('vine%d'%i,'sway',True,per=5+i*.7,amt=3.5,pivot='top'); e=grp((x,4,z),g); L=8+(i*37)%7; tube([(0,0,4),(.5,0,-L*.4),(-.2,0,-L)],[.32,.22,.1],mat('#4f7a34',.8,bump=.3),e); [ball((.35*math.sin(q),-.2,-q*L/6),(.65,.2,.34),lf[q%3],e,(0,25*(-1)**q,0)) for q in range(1,6)]; ball((-.2,0,-L-.9),(.95,.95,1.25),G(('#c8ff3f','#ff7ae0','#7affd8')[i%3],3.2 if NIGHT else 1.3),e); [tube([(-.2+.9*math.cos(a),.9*math.sin(a),-L-1.4),(-.2+.8*math.cos(a),.8*math.sin(a),-L-.3),(-.2,0,-L+.3)],[.05,.14,.16],lf[1],e) for a in [TAU*q/6 for q in range(6)]]
def w2():
    setup('#cfe8fa','#22408c',75,320,.92,.75,-14,4); light((-.7,-.5,.75),'#fff0d8',3.6,'#8fc0f0',.85,'#9fd0ff',1.3,'#3a5ab8',.5,rim=('#ffd0e8',2.2))
    ic_=mat('#8fd0f4',.12,.0,1,sss=.4,noise=.35,nscale=.4,col2='#4f94d8',bump=.25,bscale=1); rk=mat('#5a7298',.9,noise=.6,nscale=.3,bump=.8,bscale=1.2,moss='#f4faff'); sn=mat('#f2f8ff',.8,noise=.12,nscale=.3,col2='#c4dcf4',bump=.3,bscale=1.5); wi=G('#ffc86a',6) if NIGHT else mat('#2f5a94',.15,0,1)
    for k,(x,y,r,h) in enumerate(((-70,190,34,80),(-28,230,38,104),(24,215,36,92),(72,185,34,76),(0,270,50,120))): spire((x,y,-14),r,h,rk,seed=k+2,rows=44,seg=48,amp=.55,pw=1.15)
    cs=mat('#9fb8d8',.7,noise=.4,nscale=.4,bump=.4,crack=(.5,None,1),moss='#ffffff'); rf=mat('#3f74c0',.35,.1,.7,noise=.3,nscale=.5,moss='#ffffff')
    for x,y,r,h,b in ((-10,90,5,36,1),(8,96,6.4,48,1),(24,90,4.6,32,1),(-22,86,4,24,0),(37,84,3.6,22,1)): tower((x,y,0),r,h,cs,rf if b else None,wi,seed=int(x)+60,trim=ic_,rh=1.9)
    box((8,96,10),(60,7,24),cs,bevel=.3); arch((8,91,2),7,13,3,ic_); box((8,92.6,6),(7,1,10),wi)
    rock((8,96,-12),(48,22,18),rk,seed=4,flat=.55,sub=5)
    for k in range(34): x=RN.choice((-1,1))*RN.uniform(26,58); y=RN.uniform(0,50); crystal((x,y,-9),RN.uniform(1,2.8),RN.uniform(8,24)*(1-.012*y),ic_,rot=(RN.uniform(-18,18),RN.uniform(-26,26),RN.uniform(0,60)))
    arch((-33,30,-10),17,31,6,ic_,rot=(0,0,16),th=4.5)
    for k in range(12): x=RN.uniform(-58,58); y=RN.uniform(20,70); h=RN.uniform(7,13); g=grp((x,y,-8),None); cyl((0,0,0),.35,3,mat('#4a3a40',.9),g,seg=8); [cone((0,0,1.6+q*h*.22),h*(.30-.065*q),h*.38,mat('#2f6a68',.85,noise=.4,nscale=1,bump=.5,bscale=3,moss='#ffffff'),g,seg=14) for q in range(4)]
    hill(-20,-10,sn,2,6,.05,200,150)
    for n_,x,z,s,i in (('ice1',-14,33,1.0,1),('ice2',30,37,.8,2),('ice3',-44,38,.7,3)): g=part(n_,'bob',True,per=7+i*1.6,amt=1.6); e=grp((x,14,z),g); e.scale=(s,)*3; [crystal((dx,0,dz),r,h,ic_,e,rot) for dx,dz,r,h,rot in ((0,0,1.7,5.6,(0,8,0)),(0,.2,1.7,4,(180,8,20)),(-1.7,-.4,.9,3,(0,-26,0)),(1.8,-.2,1.0,3.3,(0,34,0)))]
def w3():
    setup('#e79ac4','#2a1160',80,300,.88,.8,-14,6); light((.6,-.5,.7),'#ffd2a8',2.8,'#b88ad8',.75,'#8f7aff',.9,'#4a2a9a',.45,rim=('#ff7ad0',2.4))
    ms=[mat(c,.3,.45,.5,noise=.3,nscale=.3) for c in ('#4b4a86','#3a3f78','#5a4590','#2f3566')]; e=1 if NIGHT else .55; wn=[G('#ffc46a',1.5*e),G('#4fd8f0',1.6*e),G('#ff5ac0',1.6*e)]; nn=[G('#ff2f9a',7*e),G('#2fe0ff',7*e),G('#9a5bff',7*e),G('#ffb02e',6*e)]
    k=0
    for y,n,hh in ((170,13,66),(120,11,52),(75,10,38),(36,9,25)):
        for i in range(n):
            k+=1; w=RN.uniform(6,11)*(.8+y/300); x=-(62+y*.45)+(124+y*.9)*(i+.5)/n+RN.uniform(-2,2); hx=hh*RN.uniform(.62,1.15)*(1.0 if abs(x)>14 or y>100 else .62); bld((x,y,-12),w,7,hx,ms[k%4],wn,seed=k,neon=nn[k%4] if RN.random()<.55 else None)
    hill(0,-15,mat('#241a4a',.3,.4,.5),3,.5,.2,420,300)
    g=grp((0,140,-10)); cone((0,0,0),9,74,ms[3],g,r2=3,seg=8,bevel=.2); [ring((0,0,z),r,.5,nn[q%2],g) for q,(z,r) in enumerate(((22,9.4),(38,8.0),(54,6.6)))]; ball((0,0,78),(8,8,4.6),ms[1],g); ring((0,0,78),8.3,.6,nn[1],g); cone((0,0,81),1,16,ms[1],g)
    for q in range(26): x=-62+q*5; box((x,24,3.2),(.9,1.6,20),ms[1],bevel=.1) if q%3==0 else None
    box((0,24,13),(140,3.4,1.1),ms[1]); box((0,22.2,13.2),(140,.2,.3),nn[1])
    for q,(x,z,w,h,c) in enumerate(((-31,24,7,10,0),(30,27,8,7,1),(-13,19,5,4.4,3))):
        y=30; box((x,y,z),(w,.8,h),ms[3]); box((x,y-.5,z),(w*.9,.2,h*.9),nn[c]); gg=mat('#120824',.5,ao=0)
        if q==0: ring((x,y-.75,z+1.2),2,.45,gg,None,(90,0,0)); box((x,y-.75,z-2.6),(4.4,.2,.8),gg,bevel=0)
        elif q==1: plate([(-2.5,-2),(0,2.4),(2.5,-2),(1.4,-2),(0,.6),(-1.4,-2)],.3,gg,None,(x,y-.75,z),bevel=0)
        else: [box((x-1.5+u*1.5,y-.75,z),(.7,.2,2.8-(u%2)*1.2),gg,bevel=0) for u in range(3)]
    g=part('train','cross',True,per=15,flip=False); T=mat('#e8ecff',.2,.5,1); [ (box((q*7.4,23.6,15),(7,2.8,2.7),T,g,bevel=.5),box((q*7.4,22.1,15.3),(5.8,.2,.95),G('#7ff0ff',3),g,bevel=.05),box((q*7.4,22.1,14.1),(6.8,.2,.25),nn[0],g,bevel=0)) for q in range(4)]
    for i in range(3):
        g=part('car%d'%i,'cross',i>0,per=(24,18,27)[i],flip=i==1,z=(33,38,28)[i]); s=(.6,.9,.75)[i]; q=grp((0,20,(33,38,28)[i]),g); q.scale=(s,)*3; c=paint_(('#ff4a7a','#3ad0ff','#ffc23a')[i]); loft([(-3.4,0,.9,.4),(-2,.05,1.3,.75),(1.5,0,1.3,.65),(3.4,-.15,.8,.3)],c,q,pw=2.6); loft([(-1.5,.7,.95,.5),(.2,.75,.9,.5),(1.3,.5,.6,.25)],mat('#1a1838',.05,.3,1),q); ball((3.35,-.6,-.1),(.2,.3,.16),G('#ffffff',8),q); box((-3.4,0,0),(.2,1.5,.3),G('#ff3b4e',8),q); [ball((x,-.6,-.7),(.7,.5,.2),G('#5ff0ff',7),q) for x in (-2,2)]
    g=part('holo','spinbob',True,per=11,amt=1.2); q=grp((18,60,43),g); [ring((0,0,0),r,.32,nn[c],q,rot) for r,c,rot in ((6,1,(74,0,10)),(4.4,0,(60,30,0)),(2.8,2,(85,-30,0)))]; ball((0,0,0),1.4,nn[3],q)
def paint_(c): return mat(c,.25,.2,1,noise=.1,nscale=1)
def w4():
    setup('#f0a868','#4a1430',70,300,.9,.75,-14,2); light((-.5,-.6,.75),'#ffe0a8',4,'#e09a80',.65,'#ff9a7a',1.0,'#6a2a5a',.5,rim=('#ff8a3a',3))
    rk=mat('#8a4a3c',.95,noise=.6,nscale=.25,bump=.8,bscale=1,col2='#4a2430'); r2=mat('#5a2c34',.95,noise=.5,nscale=.3,bump=.8,bscale=1.2,crack=(.16,'#ff6a1a',1.0)); bn=mat('#eed9b4',.6,noise=.55,nscale=.5,col2='#a87c5c',bump=.4,bscale=2); dk=mat('#2a0f14',.9); lv=mat('#ff7a1a',.4,emit=.0,ao=0,noise=1,nscale=.22,col2='#8a1206',crack=(.10,'#ff5a10',1.6)); eye_=G('#ff5a1a',9) if NIGHT else dk
    for k,(x,y,r,h) in enumerate(((-66,170,22,62),(-34,200,20,78),(38,190,22,74),(70,160,20,56),(-58,70,10,34),(60,66,11,38),(-44,34,5,20))): spire((x,y,-14),r,h,rk,seed=k+3,rows=40,seg=36,amp=.5,pw=1.7,twist=.9)
    spire((6,240,-14),70,66,rk,seed=9,rows=40,seg=48,amp=.35,pw=.9)
    skull((-20,34,14),4.5,bn,eye_,rot=(0,6,-24))
    for k in range(9): x=-32+k*8.6; R=13.5-abs(k-3)*1.15; [tube([(x,44,21.5-k*1.5),(x+1,44+s*R*.95,17-k*1.3),(x+2,44+s*R*1.05,4-k*.5),(x+3.4,44+s*R*.5,-9)],[1.35,1.2,1.0,.4],bn) for s in (-1,1)]; box((x,44,22.6-k*1.5),(5.6,3,2.6),bn,bevel=.6); cone((x,44,23.5-k*1.5),1,4.4,bn,None,(0,-22,0),seg=10)
    tube([(44,44,9),(52,40,2),(58,30,-4)],[1.6,1.2,.6],bn)
    hill(-16,-10,r2,7,6,.05,200,140); hill(-30,-9.8,lv,4,.4,.2,260,120)
    for k in range(12): rock((RN.uniform(-56,56),RN.uniform(-6,24),-10),(RN.uniform(3,7),4,RN.uniform(3,8)),r2,seed=k+40,amp=.5)
    for n_,x,z,s,i in (('rk1',14,35,1,1),('rk2',34,30,.7,2),('rk3',-46,36,.8,3)): g=part(n_,'bob',True,per=8+i,amt=1.4); e=grp((x,16,z),g); rock((0,0,0),(4.4*s,3*s,3.2*s),r2,e,seed=i+5,amp=.6)
def w5():
    setup('#8a7ad0','#1a1048',90,380,.8,.8,-16,0); light((-.8,-.5,.6),'#ffe8ff',4,'#6a5ac0',.65,'#b0a0ff',1.5,'#3a2a88',.5,rim=('#ff7ae0',3))
    mr=mat('#a79fd0',.95,noise=.5,nscale=.25,col2='#5f5794',bump=.7,bscale=.9); md=mat('#675c9c',.95,noise=.5,nscale=.3,bump=.8,bscale=1.2); cr=mat('#ff6ae0',.08,0,1,emit=2.4 if NIGHT else 1.0,ao=0); c2=mat('#7ad8ff',.08,0,1,emit=2.0 if NIGHT else .8,ao=0); core=mat('#ff8a3a',.5,emit=1.1,ao=0,noise=.7,nscale=.2,col2='#ff3a9a')
    # shattered planet: a big ball with a wedge blown out
    V,F=ic(6); c=Vector((26,230,52)); R=46; v=[]
    for p in V:
        cut=(p.x*.75-p.y*.45+p.z*.55)+.13*ns.fractal(p*3,1,2,4); q=p*R*(1+.018*ns.fractal(p*5,1,2,5)); 
        if cut>.42: q*=max(.42,1-(cut-.42)*2.2)
        v.append(tuple(c+q))
    mesh(v,F,mr,smooth=False); ball(tuple(c),R*.60,core)
    for k in range(20):
        a=RN.uniform(-.2,1.3); d=RN.uniform(44,74); s=RN.uniform(1.5,7); rock((c.x+math.cos(a)*d,c.y-30+RN.uniform(-20,20),c.z+math.sin(a)*d*.8),(s,s*.8,s*.8),mr,seed=k+5,amp=.5)
    st=mat('#d8d4f0',.35,.5,.4,noise=.2,nscale=.5); wi=G('#ffd98a',6 if NIGHT else 1.5)
    rock((-34,70,-10),(26,16,16),md,seed=3,flat=.5,sub=5); ob=grp((-34,66,0)); cyl((0,0,-4),7.5,9,st,ob); cyl((0,0,5),8,.8,md,ob); ball((0,0,5.6),(7.2,7.2,7.2),st,ob); [ring((0,0,5.6),7.25,.16,md,ob,(90,0,a)) for a in range(0,180,30)]; tube([(1,-3,8),(8,-9,17)],[1.8,1.5],st,ob,smooth=False); tube([(7.4,-8.6,16.2),(8.6,-9.7,17.9)],[1.9,1.9],c2,ob,smooth=False); [box((x,-7.4,1),(1.3,.4,2.4),wi,ob) for x in (-3.5,0,3.5)]
    for x,h in ((-52,18),(-18,13)): cyl((x,62,-6),.5,h,st); ball((x,62,h-5),1.3,cr)
    for k in range(40): x=RN.choice((-1,1,1))*RN.uniform(12,58); crystal((x,RN.uniform(0,44),-9),RN.uniform(.8,2.6),RN.uniform(5,19),cr if k%3 else c2,rot=(RN.uniform(-14,14),RN.uniform(-26,26),RN.uniform(0,60)))
    hill(-16,-11,md,6,7,.045,200,120)
    for n_,x,z,s,i in (('m1',-8,34,1,1),('m2',10,27,.6,2),('m3',-26,39,.8,3),('m4',44,33,.9,4)): g=part(n_,'bob',True,per=8+i*1.3,amt=1.8); e=grp((x,20,z),g); rock((0,0,-1),(5*s,3.4*s,3.4*s),mr,e,seed=i+15,amp=.5,flat=.4); [crystal((dx*s,-.6,.6*s),.6*s,h*s,cr,e,(0,a,0)) for dx,h,a in ((-1,3.4,-14),(.6,4.6,6),(2,2.8,24))]
def w6():
    setup('#f0c890','#3a2440',70,290,.92,.75,-14,4); light((.55,-.6,.8),'#ffe2ae',4,'#d0a890',.7,'#a8a0ff',1.1,'#4a3a78',.5,rim=('#ffb050',2.8))
    br=mat('#c58a3a',.35,.75,.2,noise=.45,nscale=.5,col2='#7a4218',bump=.2,bscale=2); ir=mat('#6a5a5c',.5,.6,noise=.6,nscale=.4,col2='#8a4526',bump=.35,bscale=1.6); wd=mat('#8f5f38',.9,noise=.5,nscale=.6,bump=.5,bscale=2.5); cl=mat('#b06a48',.9,noise=.5,nscale=.25,col2='#7a4038',bump=.6,bscale=.8); wi=G('#ffc25a',6 if NIGHT else 2.2); gl=mat('#7ac8c0',.1,.2,1)
    for k,(x,y,r,h) in enumerate(((-64,150,20,60),(-30,190,18,72),(34,180,20,76),(68,140,18,58))): spire((x,y,-14),r,h,cl,seed=k+8,rows=36,seg=40,amp=.45,pw=2.2)
    # the engine house
    g=grp((4,60,-8)); lofts=[(-2,0,17,13),(6,0,19,14),(14,0,16,12),(20,0,9,8)]; loft(lofts,ir,g,rot=(0,-90,0),pw=3.2); [loft([(z,0,w,h),(z+1.1,0,w,h)],br,g,rot=(0,-90,0),pw=3.2) for z,w,h in ((5.6,19.7,14.7),(13.6,16.8,12.8),(19.4,10,8.8))]
    cyl((0,0,20),7.4,12,wd,g); [cyl((0,0,z),7.8,.8,br,g) for z in (21,26,31)]; cone((0,0,32),9,7,br,g,r2=3); cyl((0,0,38.6),2.6,4,ir,g)
    for x in (-10,-3.4,3.4,10): cyl((x,-13.6,8.6),2.1,1.2,br,g,(90,0,0)); cyl((x,-14.4,8.6),1.6,.6,wi,g,(90,0,0)); [box((x,-15,8.6),(.24,.2,3.2),br,g,(0,a,0)) for a in (0,90)]
    for x in (-5,0,5): box((x,-7.2,26),(2.4,1,4),br,g); box((x,-7.6,26),(1.7,.6,3.2),wi,g)
    for q,(x,h) in enumerate(((-24,30),(-29,24),(27,34),(33,26))): cone((x,66,-10),3,h+10,ir,None,r2=2.1); [cyl((x,66,h*f),2.9-f*.5,.9,br) for f in (.3,.6,.95)]; cone((x,66,h),2,2,br,None,r2=3)
    for p,r in (([(-18,48,-6),(-22,46,8),(-14,46,15),(-8,50,16)],1.5),([(22,48,-8),(27,46,6),(20,44,12),(12,48,12)],1.7),([(-46,50,-8),(-44,50,14),(-30,54,16),(-24,60,10)],1.2)): tube(p,r,br); [ring(q,r*1.2,.35,ir,None,(90 if i else 0,0,0)) for i,q in enumerate(p[1:3])]
    bal=grp((47,44,-10)); loft([(0,0,7,7),(4,0,8.4,8.4),(14,0,8.4,8.4),(18,0,6,6)],br,bal,rot=(0,-90,0)); [ring((0,0,z),8.6,.45,ir,bal) for z in (4,9,14)]; [cyl((math.cos(a)*7.8,math.sin(a)*7.8,-4),.6,8,ir,bal) for a in (-2.4,-1.57,-.7)]
    hill(-16,-10.5,mat('#9a6238',.95,noise=.6,nscale=.4,bump=.8,bscale=1.4,col2='#5c3626'),4,5,.05,200,120)
    for k in range(16): x=RN.choice((-1,1))*RN.uniform(16,56); y=RN.uniform(4,34); t=k%3; (gear(RN.uniform(3,5.5),ir if k%2 else br,loc=(x,y,-5),rot=(RN.uniform(-30,10),RN.uniform(0,40),RN.uniform(-30,30)),teeth=12) if t==0 else box((x,y,-7),(6,5,RN.uniform(3,8)),ir if k%2 else wd,rot=(RN.uniform(-12,12),RN.uniform(-14,14),RN.uniform(0,60)),bevel=.3) if t==1 else ring((x,y,-6),2.6,1.0,mat('#2a2428',.9,bump=.4),None,(RN.uniform(40,90),0,RN.uniform(-40,40))))
    for n_,x,y,z,R,per,m_,t in (('gA',-33,40,24,10,46,br,18),('gB',-17.6,40,33.4,6.6,-30.6,ir,12),('gC',30,40,26,8.4,-38,ir,16),('gD',42.4,40,35,5.8,26,br,11)): g=part(n_,'spin',True,per=per); gear(R,m_,g,(x,y,z),teeth=t,hub=br if m_ is ir else ir,th=1.8)
def w7():
    setup('#ffc7a0','#3a1238',75,300,.92,.75,-14,2); light((.6,-.55,.65),'#ffdca0',4,'#e8a8a8',.7,'#c09aff',1.1,'#5a2a70',.5,rim=('#ff9a6a',2.8))
    rk=mat('#7a6474',.9,noise=.6,nscale=.3,bump=.8,bscale=1.2,moss='#7a9a4a'); rd=mat('#c4202c',.35,0,.7,noise=.3,nscale=.6,bump=.1); rf=mat('#3a2c4c',.4,.1,.6,noise=.3,nscale=1,bump=.5,bscale=3); wd=mat('#8a2a2a',.6,noise=.3,nscale=.8); wl=mat('#b8a898',.85,noise=.5,nscale=.4,bump=.4); dk=mat('#221626',.4,.1,.6); wi=G('#ffc05a',5.5 if NIGHT else 1.8)
    for k,(x,y,r,h) in enumerate(((-72,180,24,66),(-36,220,24,88),(20,240,30,98),(66,190,26,72))): spire((x,y,-14),r,h,rk,seed=k+12,rows=40,seg=40,amp=.4,pw=2.0)
    rock((-27,74,-8),(24,14,22),rk,seed=2,flat=.5,sub=5); pagoda((-27,68,4),1.75,4,wl,rf,wd,wi); rock((34,96,-6),(22,14,24),rk,seed=6,flat=.6,sub=5); pagoda((34,92,9),1.45,5,wl,rf,wd,wi); pagoda((8,130,2),1.8,3,wl,rf,wd,wi)
    torii((7,26,-6),2.15,rd,dk,rot=(0,0,-10)); torii((3,60,-2),1.5,rd,dk,rot=(0,0,-10)); 
    lf=[mat(c,.7,noise=.2,nscale=.8,ao=.1) for c in ('#e0304a','#ff6a5a','#c21a44','#ff9a6a')]; bk=mat('#3a2430',.9,bump=.6,bscale=2)
    for x,y,h,l,sd in ((-50,16,25,8,2),(50,14,27,-9,5),(-10,50,15,-3,7),(24,54,16,4,9),(58,56,24,-5,11),(-60,56,26,5,13)): tree((x,y,-9),h,1.5*h/26,bk,lf,seed=sd,clump=h*.17,n=9,lean=l)
    for k in range(11): z=-10+k*.95; box((7-k*1.0,22+k*4,z),(17-k*.4,4.4,1.5),wl,rot=(0,0,-10),bevel=.12)
    for x,y in ((-10,16),(23,14),(-13,32),(21,34)): g=grp((x,y,-8)); cyl((0,0,0),1.2,1,wl,g); cyl((0,0,.6),.5,4,wl,g); box((0,0,5.4),(1.9,1.9,1.7),wi,g); cone((0,0,6.2),2.1,1.5,wl,g,seg=6)
    hill(-16,-10.5,rk,8,5,.05,200,130)
    for i,(x,z,s) in enumerate(((-37,40,1.1),(-19,42,.85),(28,42,.9),(43,40,1.15))):
        g=part('lan%d'%i,'sway',True,per=4.6+i*.8,amt=4.5,pivot='top'); e=grp((x,2,z),g); e.scale=(s,)*3; cyl((0,0,-5),.07,9,dk,e,seg=6); L=mat('#ff4a2a',.6,emit=2.6 if NIGHT else .9,ao=0); loft([(-9.4,0,.9,.9),(-8.8,0,1.6,1.6),(-7.2,0,2.0,2.0),(-5.6,0,1.6,1.6),(-5,0,.9,.9)],L,e,rot=(0,-90,0)); [ring((0,0,-9.1+q*.62),[1.25,1.72,1.93,2.02,1.93,1.72,1.25][q],.05,dk,e) for q in range(7)]; [cyl((0,0,z_),.95,.4,mat('#ffc24a',.3,.9),e) for z_ in (-9.8,-5)]; [tube([(q*.2,0,-9.8),(q*.24,0,-12)],.06,rd,e,smooth=False) for q in (-1,0,1)]
WS=[w0,w1,w2,w3,w4,w5,w6,w7]
def bbox(objs):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    s=bpy.context.scene; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); X=[];Y=[]
    for o in objs:
        if o.type=='EMPTY': continue
        e=o.evaluated_get(dg)
        for c in e.bound_box: p=w2c(s,s.camera,e.matrix_world@Vector(c)); X.append(p.x); Y.append(1-p.y)
    return max(-.3,min(X)-.004),max(-.3,min(Y)-.006),min(1.3,max(X)+.004),min(1.3,max(Y)+.006)
def kids(o): 
    r=[o]
    for c in o.children: r+=kids(c)
    return r
if __name__=='__main__':
    i=int(sys.argv[1]); mode=sys.argv[2]; NIGHT=sys.argv[3]=='n'; W=int(sys.argv[4]) if len(sys.argv)>4 else 640; H=round(W/2.05); spp=int(sys.argv[5]) if len(sys.argv)>5 else 10; RN=random.Random(i+1); WI=i
    reset(); s=bpy.context.scene; s.cycles.max_bounces=3; pcam(); WS[i](); allp=[o for p in P.values() for o in kids(p['g'])]; tag='n' if NIGHT else 'd'; out=f'wr/{i}'; os.makedirs(out,exist_ok=True)
    if mode!='parts':
        for o in allp: o.hide_render=mode!='test'
        render(f'{out}/scene_{tag}.png',W,H,spp)
    if mode!='test':
        meta={}
        for o in s.objects: o.hide_render=o.type in('MESH','CURVE')
        for n,p in P.items():
            os_=kids(p['g']); c=s.camera
            s.render.resolution_x,s.render.resolution_y=W,H; s.camera.data.sensor_fit='HORIZONTAL'
            if p['anim']=='cross':
                x0,y0,x1,y1=bbox(os_); xs=[o for o in p['g'].children]; 
                for o in xs: o.location.x-=((x0+x1)/2-.5)*100*1.2
            x0,y0,x1,y1=bbox(os_); w,h=x1-x0,y1-y0; s.camera.data.shift_x=((x0+x1)/2-.5)/w; s.camera.data.shift_y=-((y0+y1)/2-.5)*(H/W)/w; a=s.camera.data.angle; s.camera.data.angle=2*math.atan(math.tan(a/2)*w)
            for o in os_: o.hide_render=False
            render(f'{out}/{n}_{tag}.png',max(24,round(W*w)),max(24,round(H*h)),spp)
            for o in os_: o.hide_render=o.type in('MESH','CURVE')
            s.camera.data.angle=a; s.camera.data.shift_x=s.camera.data.shift_y=0; meta[n]=dict(x=x0,y=y0,w=w,h=h,**{k:v for k,v in p.items() if k!='g'})
        json.dump(meta,open(f'{out}/parts.json','w'))
