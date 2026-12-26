from kit import *
INKY='#14131c'
def steel(c='#6d7690',r=.32): return mat(c,r,.75,noise=.35,nscale=2.2,bump=.05,bscale=9)
def paint(c,co=.8): return mat(c,.34,.12,co,noise=.18,nscale=1.6)
def cloth(c): return mat(c,.85,0,0,noise=.2,nscale=6,bump=.12,bscale=22)
def skin(c): return mat(c,.5,0,.15,sss=.25,ao=.35)
def glow(c,e=5): return mat(c,.4,emit=e,ao=0)
DARK=lambda: mat('#23242f',.5,.5,.2)
class Rig:
    def __init__(s): s.g={}
    def add(s,n,loc,par=None,rot=(0,0,0)): s.g[n]=grp(loc,s.g[par] if isinstance(par,str) else par,rot); return s.g[n]
    def set(s,n,rot=(0,0,0),loc=(0,0,0),sc=None):
        e=s.g.get(n)
        if not e: return
        e.rotation_euler=[a+D(b) for a,b in zip(e['r0'],rot)]; e.location=[a+b for a,b in zip(e['l0'],loc)]
        if sc is not None: e.scale=sc if hasattr(sc,'__len__') else (sc,)*3
def limb(R,a,b,r0,r1,m,par,bend=(0,0,0)):
    mid=[(x+y)/2+z for x,y,z in zip(a,b,bend)]; return tube([a,mid,b],[r0,(r0+r1)/2,r1],m,par)
FACE=-52                                                 # head turns toward the viewer
def eye(R,h,x,z,m,big=1,tilt=0,pupil=True,lid=None,brow=None):
    """anime eye on the front (+X) of a unit head: x = sideways (-Y is the viewer's side)"""
    a=x; px=1.40*math.cos(D(a)); py=1.40*math.sin(D(a)); g=grp((px,py,z),h,(tilt*(1 if a<0 else -1),0,a)); nm='eyeL' if a<0 else 'eyeR'; R.g[nm]=g; g['l0']=[px,py,z]; g['r0']=list(g.rotation_euler)
    ball((0,0,0),(.13,.37*big,.45*big),mat('#eef0fb',.25,0,1,ao=.3,emit=.12),g); ball((.075,.03,-.04),(.10,.30*big,.40*big),m,g); ball((.06,.03,.02),(.105,.31*big,.41*big),mat('#140a18',.5,ao=0),g,seg=20)
    ball((.105,.03,-.09),(.09,.27*big,.34*big),m,g)
    if pupil: ball((.17,.03,-.03),(.05,.11*big,.21*big),mat('#0c0814',.2,ao=0),g)
    ball((.21,-.08,.14*big),(.04,.10,.12),glow('#ffffff',2),g); ball((.2,.14,-.2*big),(.03,.05,.06),glow('#ffffff',1.2),g)
    ball((-.02,0,.33*big),(.20,.44*big,.22*big),lid,g); tube([(.06,-.47*big,.13*big),(.20,-.05,.20*big),(.10,.43*big,.24*big)],[.05,.11,.06],mat('#120c18',.6,ao=0),g)
    tube([(.04,-.45*big,.56*big),(.10,0,.70*big),(.0,.42*big,.62*big)],[.05,.12,.04],brow,g); return g
def pilot(R,i,root):
    b=R.add('body',(-1.55,0,4.0),root); 
    sk=skin(['#f0b48c','#ffd9bd','#a86a42','#f1e2ff'][i]); C=['#d61f36','#1fa2ea','#ff9c1a','#7b3bd6'][i]; acc=['#ff5a3c','#46e6ff','#c8ff3f','#ff4fd8'][i]
    jac=cloth(['#2a2733','#20304e','#3b2a22','#241436'][i]); trim=paint(C)
    loft([(-.0,0,0.78,.62),(.55,0,.92,.70),(1.15,0,.86,.62),(1.65,0,.52,.42)],jac,b,rot=(0,-90,0))
    pad=paint(['#8e1526','#24487e','#b8621a','#4d2396'][i]); pl=cloth(['#4a3a40','#35507a','#6d4028','#43265e'][i])
    loft([(.30,0,.965,.745),(.46,0,.975,.755)],mat('#15141c',.6),b,rot=(0,-90,0)); ball((.70,-.32,.38),(.12,.2,.17),mat('#ffd27a',.2,1),b)
    tube([(.55,-.55,1.55),(.84,-.38,1.0),(.80,-.10,.5)],.13,pad,b); tube([(.45,.5,1.55),(.84,.25,1.0),(.80,.0,.5)],.13,pad,b); ball((.86,-.17,.98),(.1,.2,.2),glow(acc,3),b)
    for q in (-1,1): ball((-.02,q*.98,1.32),(.50,.42,.40),pad,b); ring((-.02,q*1.0,1.2),.47,.06,trim,b)
    cyl((0,0,-.75),.95,.85,mat('#1b1a24',.6),b,bevel=.15); box((-.95,0,.35),(.5,1.5,1.9),pl,b,(0,-8,0),.2)
    ring((0,0,1.55),.5,.17,trim,b)
    h=R.add('head',(.1,0,1.75),b); hd=R.add('hd',(0,0,1.25),h,(0,0,FACE))
    ball((0,0,0),(1.42,1.36,1.38),sk,hd); ball((1.36,0,-.32),(.13,.12,.1),sk,hd)
    for s in (-1,1): ball((-.05,s*1.33,-.12),(.28,.16,.36),sk,hd)
    # arms
    for s,n in ((-1,'armL'),(1,'armR')):
        a=R.add(n,(.05,s*.85,1.15),b); ball((0,0,0),.42,jac if i!=2 else sk,a); limb(R,(0,0,0),(.95,s*.12,-.62),.34,.27,jac if i!=2 else sk,a,(-.1,s*.3,-.25)); cyl((.72,s*.13,-.5),.33,.22,trim,a,(0,118,0)); ball((1.12,s*.08,-.7),(.4,.33,.33),mat('#1b1a24',.55,ao=.5),a)
        for k in (-1,0,1): ball((1.36,s*.08+k*.17,-.72),(.17,.1,.14),mat('#2c2a38',.5),a,seg=12)
    if i==0:                                              # Vex: hood, bandana, ember eyes, long scarf
        red=cloth('#d3192f'); dk=cloth('#7e0c20'); im=mat('#ffb52e',.2,emit=1.6,ao=0)
        eye(R,hd,-27,.12,im,1.12,-15,lid=sk,brow=mat('#1a1218',.7,ao=0)); eye(R,hd,27,.12,im,1.12,-15,lid=sk,brow=mat('#1a1218',.7,ao=0))
        for y,l in ((-.95,.95),(-.55,.62),(-.12,.78),(.35,.55),(.8,.85)): tube([(.75,y*.7,1.30),(1.28-abs(y)*.16,y*.95,1.0),(1.42-abs(y)*.3,y*1.02+.12,1.0-l)],[.32,.27,.02],mat('#2a1b22',.35,0,.5),hd)
        # hood: an open shell round the head, with a rolled rim
        v=[];f=[];U=26;V=15
        for a in range(U+1):
            for q in range(V+1):
                th=D(58)+D(244)*a/U; ph=D(4+150*q/V); r=1.72+.10*math.sin(a*1.3)*math.sin(q*.7); x=math.cos(th)*math.sin(ph)*r; y=math.sin(th)*math.sin(ph)*r; z=math.cos(ph)*r*1.02+(.35 if x<-.6 and ph<1.2 else 0)*min(1,(-x-.6))
                v.append((x-.05,y,z))
        for a in range(U):
            for q in range(V): k=a*(V+1)+q; f.append((k,k+1,k+V+2,k+V+1))
        o=mesh(v,f,red,hd); s=o.modifiers.new('t','SOLIDIFY'); s.thickness=.2; s.offset=0
        rim=[(1.62*math.cos(D(t))*.62+.52*1,1.70*math.sin(D(t)),1.62*math.cos(D(t))*1) for t in range(-140,141,20)]
        rim=[(.98-.25*abs(math.sin(D(t))),1.50*math.sin(D(t)),1.60*math.cos(D(t))-.02) for t in range(-138,139,23)]; tube(rim,[.2]*len(rim),dk,hd)
        tube([(-1.1,0,1.25),(-1.9,0,1.3),(-2.35,0,.85)],[.6,.34,.04],red,hd)
        loft([(-.62,0,1.2,1.1),(-.2,0,1.42,1.38),(.12,0,1.46,1.44)],mat('#1d1b26',.8,bump=.2,bscale=20),hd,(.10,0,-.52),(0,-90,0)); 
        for k in (-1,0,1): box((1.52,k*.32,-.62),(.05,.13,.34),glow('#ff5a3c',2.5),hd,(0,0,k*12),.02)
        for s,n in ((-1,'sc1'),(1,'sc2')):
            g=R.add(n,(-.55,s*.3,1.55),b); tube([(0,0,0),(-.8,0,.12),(-1.6,s*.1,-.25),(-2.5,s*.2,-.02)],[.32,.4,.42,.12],red if s<0 else dk,g,flat=(1,.35,1))
    if i==1:                                              # Kai: white spikes, headset, LED mask
        hair=mat('#eef4ff',.42,0,.4,col2='#b7cdf2',nscale=1.4); im=mat('#28d4ff',.2,emit=1.5,ao=0); eye(R,hd,-27,.2,im,1.15,-11,lid=sk,brow=mat('#c9d6ee',.6,ao=0)); eye(R,hd,27,.2,im,1.15,-11,lid=sk,brow=mat('#c9d6ee',.6,ao=0))
        hg=R.add('hair',(0,0,.2),hd); ball((-.22,0,.32),(1.42,1.44,1.24),hair,hg); rnd=random.Random(5)
        for a,e,l,r in [(20,34,1.5,.5),(-22,30,1.55,.5),(-52,32,1.4,.46),(55,32,1.35,.45),(0,62,1.7,.55),(-35,66,1.6,.5),(40,66,1.6,.5),(100,45,1.7,.55),(-100,45,1.7,.55),(150,50,2.0,.6),(-150,50,2.0,.6),(180,25,2.1,.6),(140,10,1.9,.5),(-140,10,1.9,.5),(180,75,2.0,.6),(-75,14,1.25,.4),(75,14,1.25,.4)]:
            d=Vector((math.cos(D(a))*math.cos(D(e)),math.sin(D(a))*math.cos(D(e)),math.sin(D(e)))); q=d*1.02; t=d*(1.02+l*.72)+Vector((-.28,0,.34 if e>25 else -.1)); f=-1 if abs(a)<60 and e<40 else 1
            tube([q*.8,(q+t)/2+Vector((.0,0,.16)),t+Vector((.55 if f<0 else 0,0,-.62 if f<0 else 0))],[r,r*.72,.02],hair,hg)
        for s in (-1,1): cyl((-.1,s*1.36,-.05),.56,.34,paint('#1c2740'),hd,(-90*s,0,0)); ring((-.1,s*1.72,-.05),.36,.075,glow('#46e6ff',4),hd,(90,0,0)); ball((-.1,s*1.7,-.05),(.2,.08,.2),steel(),hd)
        ring((-.1,0,-.05),1.66,.13,paint('#1c2740'),hd,(0,90,90),.5)
        loft([(-.72,0,1.02,.95),(-.3,0,1.40,1.36),(-.02,0,1.43,1.42)],mat('#161a28',.35,.2,.6),hd,(.13,0,-.42),(0,-90,0)); z=[(-.55,-.1),(-.35,.12),(-.12,-.14),(.12,.14),(.35,-.12),(.55,.1)]; tube([(1.60-abs(y)**2*.42,y,-.72+q) for y,q in z],.055,glow('#46e6ff',5),hd,smooth=False)
        tube([(.2,-1.6,-.25),(.9,-1.75,-.55),(1.5,-1.25,-.62)],.05,DARK(),hd)
    if i==2:                                              # Riot: flame mohawk, goggles, grin, spikes
        for k,(x,z,l,w) in enumerate([(1.02,.98,1.5,.42),(.62,1.24,2.0,.5),(.1,1.36,2.35,.55),(-.45,1.3,2.3,.55),(-.95,1.02,2.0,.5),(-1.3,.55,1.6,.44),(-1.42,.0,1.2,.36)]):
            g=R.add('mo%d'%k,(x*.9,0,z*.9),hd); d=Vector((x,0,z)).normalized(); tube([(0,0,0),d*l*.55+Vector((-.05,0,.12)),d*l+Vector((-.42,0,.22))],[w,w*.85,.03],mat('#ff8a14',.4,0,.4,emit=.12,grad=(.2,2.0,'#ffe04a')),g,flat=(1,.62,1))
        ball((-.16,0,.13),(1.405,1.385,1.36),mat('#4a2716',.95,noise=.3,nscale=14),hd)
        for s in (-1,1): ring((-.05,s*1.5,-.55),.16,.05,mat('#ffd35a',.2,1),hd,(90,0,0))
        lens=mat('#ff7a1a',.08,.1,1,emit=.7,ao=0,grad=(-.3,.4,'#ffe14a'))
        for s in (-1,1): g=grp((1.18,s*.55,.22),hd,(0,90,s*24)); cyl((0,0,-.1),.56,.34,DARK(),g); cyl((0,0,.2),.43,.09,lens,g); ball((-.18,-.14,.30),(.13,.1,.03),glow('#ffffff',2),g)
        ring((-.05,0,.24),1.42,.12,cloth('#2a2020'),hd); box((1.42,0,.24),(.2,.3,.2),steel(),hd)
        for s in (-1,1): tube([(1.24,s*.16,.93),(1.18,s*.6,.95),(.9,s*.95,.80)],[.1,.12,.05],mat('#3a1d10',.8),hd,rot=(s*-6,0,0))
        pts=[(1.36-.30*abs(math.sin(a))**1.5*1.1,.78*math.sin(a),-.62+.30*abs(math.sin(a))**2) for a in [D(t) for t in range(-75,76,15)]]
        tube(pts,[.09]+[.2]*9+[.09],mat('#2a0a10',.5,ao=0),hd); tube([(p[0]+.085,p[1]*.92,p[2]) for p in pts],[.03]+[.145]*9+[.03],mat('#fffdf2',.2,0,1,ao=0,emit=.3),hd)
        for q in range(-3,4): a=D(q*18); box((1.36-.30*abs(math.sin(a))**1.5*1.1+.22,.74*math.sin(a),-.62+.30*math.sin(a)**2),(.03,.022,.26),mat('#8a7f70',.5,ao=0),hd,bevel=0)
        for s in (-1,1):
            ball((0,s*1.02,1.28),(.62,.5,.42),steel('#4c4654'),b)
            for a in (-35,0,35): cone((math.sin(D(a))*.42,s*1.05,1.52),.13,.55,steel('#d8d2c4'),b,(s*-14,a,0))
    if i==3:                                              # Nyx: horns, long violet hair, fang
        hair=mat('#6a2fd0',.32,0,.6,col2='#8d4dff',nscale=1.0); dkh=mat('#43189a',.4,0,.4); im=mat('#ff4fd8',.2,emit=1.5,ao=0); eye(R,hd,-27,.02,im,1.2,-12,lid=mat('#c9a4ee',.5,ao=.2),brow=mat('#43189a',.6,ao=0)); eye(R,hd,27,.02,im,1.2,-12,lid=mat('#c9a4ee',.5,ao=.2),brow=mat('#43189a',.6,ao=0))
        hg=R.add('hair',(0,0,0),hd); ball((-.2,0,.22),(1.52,1.52,1.42),hair,hg)
        for k,(y,l) in enumerate([(-1.05,1.35),(-.66,.92),(-.24,.70),(.2,.78),(.62,.95),(1.05,1.35)]): tube([(.45,y*.75,1.45),(1.36-abs(y)*.18,y*.98,.95),(1.5-abs(y)*.32,y*1.03,.98-l)],[.36,.34,.03],hair if k%2 else mat('#7c3ce6',.32,0,.6),hg)
        for n,(y,x) in enumerate([(-1.28,.1),(-1.2,-.6),(1.28,.1),(1.2,-.6),(-.5,-1.3),(.5,-1.3)]):
            g=R.add('lk%d'%n,(x,y,.2),hd); s=1 if y>0 else -1; tube([(0,0,0),(-.1,s*.18,-1.0),(-.05,s*.12,-1.9),(.25,s*.02,-2.75-(n%3)*.2)],[.45,.52,.40,.03],hair if n%2 else dkh,g)
        hm=mat('#2b2433',.3,.2,.7,grad=(.6,2.6,'#ff4fd8'),noise=.3,nscale=3)
        for s in (-1,1): tube([(-.05,s*.75,1.15),(-.1,s*1.35,1.6),(-.05,s*1.62,2.3),(.35,s*1.25,3.0)],[.40,.36,.25,.03],hm,hd); [ring((-.08,s*(1.02+k*.2),1.42+k*.23),.36-.035*k,.05,mat('#514366',.4,.3),hd,(s*(48-k*14),0,0)) for k in range(3)]
        tube([(1.32,-.32,-.70),(1.41,-.05,-.76),(1.35,.26,-.62)],[.03,.05,.03],mat('#5a1030',.5,ao=0),hd); cone((1.38,-.18,-.74),.055,.17,mat('#ffffff',.2,ao=0),hd,(180,0,0))
        for s in (-1,1): ball((1.13,s*.78,-.40),(.05,.24,.12),mat('#ff9adf',.6,ao=0),hd,(0,0,s*32))
        ring((0,0,1.75),.42,.09,mat('#ff4fd8',.3,emit=.8),b); tube([(-.3,0,1.9),(-1.0,0,1.4),(-1.2,0,.2)],[.9,1.0,.5],cloth('#1d0f33'),b,flat=(1,1.05,1))
    return b
def turret(R,root,c):
    g=R.add('mount',(0,-.95,3.4),root); cyl((0,.55,0),1.05,.55,steel('#4a5068'),g,(90,0,0)); ring((0,-.02,0),.80,.12,paint(c),g,(90,0,0)); rivets([(math.cos(a)*.52,-.05,math.sin(a)*.52) for a in [TAU*k/6 for k in range(6)]],.09,steel('#c4cada'),g); return g
def treads(R,root,y,L,H,col,z=1.05):
    n=17; per=2*(L-H)+math.pi*H; g=R.add('tr%d'%(y>0),(0,y,z),root); rub=mat('#24242e',.75,.2,bump=.1); pads=[]
    for k in range(n): o=box((0,0,0),(per/n*.86,1.2,.22),rub,g,bevel=.05); box((0,0,.14),(.16,1.15,.13),steel('#4b4d5c'),o,bevel=.03); pads.append(o)
    R.pads=getattr(R,'pads',[])+[(pads,L,H,per)]
    st=(L-H)/2; q=H/2-.10; plate([(st+math.sin(a)*q,math.cos(a)*q) for a in [math.pi*k/10 for k in range(11)]]+[(-st-math.sin(a)*q,-math.cos(a)*q) for a in [math.pi*k/10 for k in range(11)]],1.0,mat('#17171f',.8),g,bevel=.04)
    box((0,-.40,0),(L-H,.3,H*.62),steel('#3a3d4e'),g,bevel=.1); R.wheels=getattr(R,'wheels',[])
    for k in range(4):
        w=grp((-(L-H)/2+(L-H)*k/3,-.60,-.0),g); cyl((0,.12,0),.80 if k in(0,3) else .60,.36,steel('#59607a'),w,(90,0,0)); ring((0,-.26,0),.4,.07,paint(col),w,(90,0,0)); [ball((math.cos(TAU*j/5)*.24,-.27,math.sin(TAU*j/5)*.24),.07,steel('#d0d5e4'),w,seg=8) for j in range(5)]; R.wheels.append(w)
def set_treads(R,ph):
    for pads,L,H,per in getattr(R,'pads',[]):
        st=L-H; r=H/2
        for k,o in enumerate(pads):
            d=((k/len(pads)+ph)%1)*per
            if d<st: p=(-st/2+d,0,r,0)
            elif d<st+math.pi*r: a=(d-st)/r; p=(st/2+math.sin(a)*r,0,math.cos(a)*r,a)
            elif d<2*st+math.pi*r: p=(st/2-(d-st-math.pi*r),0,-r,math.pi)
            else: a=(d-2*st-math.pi*r)/r; p=(-st/2-math.sin(a)*r,0,-math.cos(a)*r,math.pi+a)
            o.location=p[:3]; o.rotation_euler=(0,p[3],0)
    for w in getattr(R,'wheels',[]): w.rotation_euler=(0,ph*TAU,0)
def vehicle(R,i,root):
    if i==0:                                              # Razorback: armoured war boar on tracks
        red=paint('#c8182f'); dk=paint('#6e0f22'); hide=mat('#4a2430',.7,noise=.4,bump=.25,bscale=10); iv=mat('#fff0cf',.3,0,.6,noise=.25,col2='#d6a86a'); 
        treads(R,root,-1.35,7.3,2.1,'#ff5a3c'); treads(R,root,1.5,7.3,2.1,'#ff5a3c')
        b=R.add('hull',(0,0,0),root); loft([(-3.3,2.9,.9,.7),(-2.9,3.0,1.5,1.25),(-1.4,3.05,1.85,1.35),(.5,2.95,1.85,1.35),(1.9,2.8,1.5,1.2)],red,b,pw=2.8)
        loft([(-.62,2.98,1.90,1.40),(-.50,2.98,1.90,1.40)],mat('#2a0710',.6),b,pw=2.8); loft([(.95,2.92,1.80,1.36),(1.35,2.88,1.74,1.32)],mat('#f4e6cf',.4,0,.6),b,pw=2.8)
        g=grp((.18,-1.93,3.05),b); ball((0,0,.08),(.40,.10,.36),mat('#f4e6cf',.4,ao=.2),g); box((0,0,-.26),(.36,.14,.26),mat('#f4e6cf',.4,ao=.2),g,bevel=.04); [ball((q*.16,-.09,.05),(.11,.06,.13),mat('#2a0710',.6,ao=0),g,seg=12) for q in (-1,1)]
        for x in (-2.6,-1.5): plate([(x-.6,4.0),(x+.55,4.35),(x+.75,2.4),(x-.35,2.2)],.18,dk,b,(0,-1.92,-.1),bevel=.07); rivets([(x-.25,-2.05,3.75),(x+.4,-2.05,3.95),(x+.48,-2.05,2.6),(x-.18,-2.05,2.45)],.09,steel('#e0c9a0'),b)
        for k in range(5): cone((-3.0+k*.42,-.1,4.05+k*.06),.26,1.0-.08*k,mat('#2a2030',.4,.4,.4),b,(0,-42+k*6,0))
        for s in (-1,1): tube([(-2.6,s*1.35,3.2),(-3.6,s*1.5,3.4),(-3.9,s*1.5,4.3)],.24,steel('#7d8296'),b); ring((-3.9,s*1.5,4.36),.24,.07,steel('#c9b38a'),b); ball((-3.9,s*1.5,4.28),(.19,.19,.08),glow('#ff7a2a',3),b)
        h=R.add('snout',(1.9,0,2.85),b); loft([(-.5,.05,1.35,1.2),(.4,.05,1.38,1.22),(1.15,-.1,1.05,.95),(1.75,-.25,.78,.70),(2.05,-.28,.74,.66)],hide,h,pw=2.4)
        plate([(-.5,1.0),(.7,1.18),(1.7,.52),(1.6,.18),(.5,.62),(-.5,.45)],2.2,red,h,bevel=.12); loft([(2.0,-.28,.80,.70),(2.24,-.28,.78,.68)],mat('#e8737f',.45,0,.5),h)
        for s in (-1,1):
            ball((2.28,s*.28,-.22),(.08,.13,.2),mat('#3a0d18',.6),h); tube([(1.2,s*.95,-.55),(1.9,s*1.35,-.5),(2.35,s*1.4,.35),(2.2,s*1.28,1.0)],[.27,.25,.17,.03],iv,h); ring((1.55,s*1.17,-.54),.27,.07,mat('#ffc24a',.25,1),h,(0,90,s*30))
            e=grp((.82,s*1.06,.45),h,(0,0,s*18)); ball((0,0,0),(.34,.16,.22),glow('#ffb52e',4),e); plate([(-.5,.32),(.5,.05),(.5,.3),(-.45,.55)],.3,dk,e,bevel=.04)
            ea=R.add('ear%d'%(s>0),(-.2,s*.95,1.0),h); tube([(0,0,0),(-.15,s*.3,.6),(-.5,s*.45,1.05)],[.36,.34,.03],hide,ea,flat=(1,.6,1))
        ring((2.32,0,-.62),.34,.075,mat('#ffc24a',.2,1),h,(0,90,0))
        j=R.add('jaw',(.9,0,-.72),h); loft([(-.4,0,.9,.35),(.5,-.02,.72,.3),(.95,0,.5,.2)],hide,j); [cone((.3+k*.22,s*.52,.18),.09,.24,iv,j) for k in range(3) for s in (-1,1)]
        turret(R,root,'#ffb52e')
    if i==1:                                              # Hammerhead: hovering shark gunship
        bl=mat('#1787d8',.28,.15,.9,noise=.15,grad=(1.4,3.2,'#0f63b8')); wh=mat('#e9f5ff',.35,0,.6); dk=paint('#16264a'); b=R.add('hull',(0,0,.55),root)
        loft([(-3.0,2.75,.34,.42),(-2.4,2.75,.75,.8),(-1.2,2.6,1.35,1.25),(.3,2.5,1.62,1.45),(1.7,2.45,1.45,1.25),(2.8,2.5,1.05,.85),(3.55,2.55,.55,.42),(3.8,2.55,.2,.16)],bl,b)
        loft([(-2.2,2.45,.6,.6),(-1.0,2.2,1.2,1.05),(.3,2.08,1.48,1.2),(1.7,2.08,1.3,1.02),(2.8,2.2,.92,.66),(3.35,2.35,.5,.36)],wh,b)
        for s in (-1,1):
            tube([(1.15,s*1.42,2.0),(2.2,s*1.27,1.86),(3.05,s*.82,2.02),(3.48,0,2.18)],.13,mat('#4a0c1c',.6,ao=0),b)
            for k in range(9): t=k/8; x=1.25+2.05*t; y=s*(1.45-.72*t**2.1); z=2.02-.12*math.sin(t*3)+.1*t; cone((x,y,z),.14,.36,mat('#ffffff',.25,0,.6,ao=.2),b,(180,0,0),seg=8)
            e=grp((2.35,s*1.14,2.95),b,(0,0,s*20)); ball((0,0,0),(.36,.17,.23),glow('#ff3b4e',4),e); plate([(-.55,.38),(.5,.04),(.5,.3),(-.5,.62)],.3,bl,e,bevel=.05)
            for k in range(3): tube([(.55-k*.38,s*1.60,3.0),(.45-k*.38,s*1.70,2.55),(.55-k*.38,s*1.62,2.1)],.075,glow('#46e6ff',3),b)
            f=R.add('fin%d'%(s>0),(.2,s*1.4,1.8),b); v=[(.9,0),(-.6,0),(-1.7,-1.25),(-.8,-1.1)]; plate(v,.24,bl,f,rot=(s*38,0,0),bevel=.09)
            jt=grp((-1.2,s*1.15,1.2),b); cyl((0,0,-.5),.6,.75,dk,jt,bevel=.12); ring((0,0,-.5),.52,.1,steel('#aeb9d6'),jt); ball((0,0,-.55),(.45,.45,.22),glow('#7af0ff',7),jt); R.g['jet%d'%(s>0)]=grp((0,0,-.55),jt); R.g['jet%d'%(s>0)]['l0']=[0,0,-.55]; R.g['jet%d'%(s>0)]['r0']=[0,0,0]; cone((0,0,0),.36,1.2,glow('#46e6ff',3),R.g['jet%d'%(s>0)],(180,0,0),.03)
            jt=grp((1.5,s*.95,1.1),b); cyl((0,0,-.35),.45,.55,dk,jt,bevel=.1); ball((0,0,-.36),(.33,.33,.2),glow('#7af0ff',7),jt)
        t=R.add('tail',(-2.75,0,2.75),b); loft([(.3,0,.45,.55),(-.5,.05,.28,.38),(-1.0,.1,.16,.26)],bl,t); plate([(-.55,.05),(-1.9,1.95),(-1.45,.45),(-1.75,-1.15),(-.7,-.2)],.24,bl,t,bevel=.1); tube([(-.85,-.15,.4),(-1.45,-.15,1.25)],.05,glow('#46e6ff',3),t,smooth=False)
        plate([(-1.0,.2),(.9,0),(-1.25,1.55),(-1.6,1.35)],.26,bl,b,(-1.0,1.15,3.6),bevel=.1)
        for x,w,h in ((-1.62,1.17,1.10),(-.02,1.62,1.45),(1.5,1.52,1.32)): loft([(x-.03,2.55,w+.012,h+.012),(x+.03,2.55,w+.012,h+.012)],mat('#0a2f5c',.5),b)
        for k in range(3): tube([(-1.15-k*.0+k*.33,-1.40-k*.06,3.05),(-1.3+k*.33,-1.30-k*.06,3.45)],.09,mat('#e9f5ff',.4),b,smooth=False)
        for x,z in ((-1.6,3.3),(-.6,3.55),(.9,3.35)): rivets([(x,-1.12-(x>-1)*.22,z-.25)],.09,steel('#cfe0ff'),b)
        turret(R,root,'#46e6ff')
    if i==2:                                              # Stinger: scorpion walker
        sh=mat('#f59a17',.3,.1,.85,noise=.2,col2='#c65f0c'); dk=mat('#5b2a10',.45,.2,.5,noise=.3); ac=glow('#c8ff3f',4); b=R.add('hull',(0,0,.35),root)
        for k,(x,w,h) in enumerate([(-2.5,1.0,.75),(-1.75,1.35,1.0),(-.9,1.6,1.15),(0,1.7,1.2),(.95,1.65,1.15)]): loft([(-.62,0,w*.82,h*.8),(-.35,0,w,h),(.3,0,w*.97,h*.97),(.55,0,w*.8,h*.78)],sh if k%2==0 else dk,b,(x,0,2.35))
        h=R.add('snout',(1.7,0,2.35),b); loft([(-.5,0,1.35,1.0),(.2,0,1.4,1.05),(.95,-.1,1.05,.75),(1.35,-.2,.6,.4)],sh,h,pw=2.5)
        for s in (-1,1):
            e=grp((.75,s*.92,.42),h,(0,0,s*26)); ball((0,0,0),(.3,.16,.24),ac,e); plate([(-.45,.32),(.42,.04),(.42,.26),(-.4,.5)],.26,dk,e,bevel=.04); ball((1.12,s*.42,.18),.12,ac,h,seg=12)
            m=R.add('jaw%d'%(s>0),(1.15,s*.38,-.3),h); tube([(0,0,0),(.45,s*.22,-.05),(.72,-s*.05,-.12)],[.2,.17,.02],dk,m)
            c=R.add('claw%d'%(s>0),(1.35,s*1.25,2.2),b); tube([(0,0,0),(.55,s*.65,.3),(1.35,s*.7,.0)],[.42,.34,.36],dk,c); q=grp((1.55,s*.7,.05),c,(0,0,s*-8)); ball((.35,0,.05),(.85,.56,.62),sh,q); tube([(.75,0,.3),(1.5,0,.62),(2.15,0,.12)],[.42,.32,.02],sh,q); p=R.add('pin%d'%(s>0),(.8,0,-.18),q); tube([(0,0,0),(.6,0,-.42),(1.25,0,-.05)],[.3,.23,.02],dk,p); rivets([(.2,-.55,.2),(.55,-.52,.1)],.08,steel('#ffe2a8'),q)
            for k,x in enumerate((-1.7,-.6,.55)):
                l=R.add('leg%d%d'%(s>0,k),(x,s*1.35,2.0),b); a=(-25+25*k)/40; tube([(0,0,0),(a*.5,s*.7,.75),(a*.9,s*1.15,.2)],[.3,.27,.23],sh,l); tube([(a*.9,s*1.15,.25),(a*1.3,s*1.35,-1.0),(a*1.7,s*1.25,-2.32)],[.26,.2,.03],dk,l); ball((a*.9,s*1.15,.22),.28,steel('#6b5a4a'),l)
        p=b; loc=(-2.9,0,2.6); rot=(0,48,0)
        for k in range(6):                                # tail: a chain of plates that curls over the pilot
            g=R.add('tl%d'%k,loc,p,rot); r=.66-.055*k; loft([(-.52,0,r*.7,r*.7),(-.2,0,r,r),(.35,0,r*.95,r*.95),(.6,0,r*.65,r*.65)],sh if k%2 else dk,g,rot=(0,180,0)); ring((-.55,0,0),r*.62,.08,ac if k>3 else steel('#6b5a4a'),g,(0,90,0)); p=g; loc=(-1.0+.03*k,0,0); rot=(0,[0,10,13,17,24,30][k],0)
        g=R.add('tl6',loc,p,(0,34,0)); ball((-.35,0,0),(.72,.6,.62),sh,g); ball((-.3,-.36,.1),(.32,.3,.28),ac,g); tube([(-.8,0,.1),(-1.45,0,-.02),(-1.75,0,-.6)],[.3,.19,.015],mat('#2a140a',.2,.3,1),g)
        turret(R,root,'#c8ff3f')
    if i==3:                                              # Widow: spider mech
        sh=mat('#5a22b8',.26,.25,.95,noise=.15,col2='#7a35e0'); dk=mat('#1f1233',.35,.4,.6); ac=glow('#ff4fd8',4); b=R.add('hull',(0,0,.3),root)
        a=R.add('abd',(-1.9,0,2.9),b); ball((-.6,0,.15),(1.75,1.55,1.45),sh,a,(0,18,0)); 
        for s in (-1,1): plate([(-.45,.62),(.45,.62),(0,0),(.45,-.62),(-.45,-.62),(0,0)],.12,ac,a,(-.75,s*1.5,.12),(0,18,0),.02); tube([(.5,s*1.2,1.0),(-.6,s*1.1,1.32),(-1.7,s*.75,.9)],.06,ac,a)
        ring((-.6,0,.15),1.62,.09,dk,a,(0,72,0)); cone((-2.1,0,-.35),.3,.6,dk,a,(0,-115,0))
        loft([(-1.2,2.3,.9,.7),(-.4,2.35,1.4,1.0),(.8,2.35,1.45,1.05),(1.6,2.3,1.0,.8)],dk,b,pw=2.5); h=R.add('snout',(1.7,0,2.45),b); loft([(-.4,0,1.15,.95),(.35,.02,1.3,1.02),(1.05,-.1,1.0,.76),(1.5,-.15,.55,.42)],sh,h,pw=2.3)
        for s in (-1,1):
            for x,y,z,r in ((1.12,.55,.35,.27),(.72,.98,.42,.21),(.35,1.18,.30,.15),(1.02,.22,.68,.15)): ball((x,s*y,z),r,mat('#ff4fd8',.08,0,1,emit=2.2,ao=0),h,seg=16); ball((x+r*.6,s*y-.08,z+r*.55),r*.25,glow('#ffffff',3),h,seg=8)
            m=R.add('jaw%d'%(s>0),(1.25,s*.42,-.35),h); tube([(0,0,0),(.45,s*.12,-.35),(.32,-s*.05,-1.0)],[.26,.2,.02],dk,m); ball((.05,0,-.02),.27,sh,m)
            for k,(x,ax) in enumerate(((1.1,1.35),(.45,.55),(-.3,-.55),(-.95,-1.5))):
                l=R.add('leg%d%d'%(s>0,k),(x,s*1.05,2.4),b); y=s*(1.0+.25*(k in(1,2))); up=1.75 if k in (0,3) else 1.5; kn=(ax*.75,y,up); ft=(ax*1.75,y*1.35,-2.66)
                tube([(0,0,0),(ax*.4,y*.6,up*.8),kn],[.3,.26,.22],sh,l); ball(kn,.29,dk,l); ring(kn,.26,.05,ac,l,(90,0,0)); tube([kn,(ax*1.35,y*1.35,.2),ft],[.25,.21,.02],dk,l)
        turret(R,root,'#ff4fd8')
def build(i):
    R=Rig(); root=R.add('root',(0,0,0)); vehicle(R,i,root); pilot(R,i,root); return R
def S(t,k=1,p=0): return math.sin(TAU*(t*k+p))
def pose(R,i,an,t):
    """t in 0..1; every clip loops or settles back to idle"""
    br=S(t); m=dict(by=0,bz=.05*br,bp=1.2*br,hy=0,hp=2*S(t,1,.12),hr=0,hz=.05*S(t,1,.1),al=2*br,ar=-2*br,hull=.05*S(t,1,.3),hullp=.5*S(t,1,.2),eye=1.0,sway=S(t),walk=None,jaw=max(0,S(t,1,.4))*4,tw=0)
    if an=='idle': m['hy']=5*S(t); m['eye']=.08 if .46<t<.53 else 1
    if an=='look':                                        # fidget: looks round, taps, cracks the neck
        e=lambda a,b: max(0,min(1,(t-a)/(b-a))); s=lambda x:x*x*(3-2*x); w=s(e(.05,.2))-s(e(.38,.5)); u=s(e(.5,.62))-s(e(.86,.98)); m['hy']=-42*w+48*u; m['hr']=8*w-9*u; m['hp']+=-6*w+3*u; m['eye']=.08 if .02<t<.07 or .47<t<.53 else 1; m['al']=-28*u*abs(S(t,6))-4; m['tw']=1; m['jaw']=12*w*abs(S(t,4))
    if an=='move': m.update(walk=t,bz=.12*abs(S(t,1)),bp=6,hp=5+4*S(t,1,.2),hull=.13*abs(S(t,1)),hullp=1.6*S(t),sway=S(t,1)*1.6,al=6*S(t),ar=-6*S(t))
    if an=='fire': k=math.exp(-t*5)*math.cos(t*9); m.update(bp=-20*k,hp=-16*k,hz=.1*k,hull=-.28*k,hullp=-9*k,al=-32*k,ar=-24*k,eye=.35 if t<.45 else 1,sway=2.5*k,jaw=26*max(0,k))
    if an=='hurt': k=1-t; m.update(bp=-17*k+4*S(t,3)*k,hr=22*S(t,2)*k,hp=-14*k,hy=16*S(t,2,.3)*k,hz=.12*k,hull=-.15*k*abs(S(t,2)),hullp=7*S(t,2)*k,al=-60*k,ar=-75*k,eye=.12 if t<.8 else 1,sway=2.6*S(t,2)*k,jaw=30*k)
    if an=='joy': j=abs(S(t,1)); m.update(bz=.62*j,bp=-4+7*S(t),hp=-9*j,hr=9*S(t),hz=.12*j,al=-105-22*S(t,2),ar=-112+22*S(t,2),hull=.16*j,hullp=2.5*S(t),eye=.22 if t>.2 and t<.8 else 1,sway=2*S(t),jaw=20*j)
    q=m['sway']; R.set('body',(0,m['bp'],0),(0,0,m['bz']+m['hull']),(1+.012*br,1+.012*br,1-.012*br)); R.set('head',(m['hr'],m['hp'],m['hy']),(0,0,m['hz']))
    R.set('armL',(0,m['al'],0)); R.set('armR',(0,m['ar'],0)); 
    for n in ('eyeL','eyeR'): R.set(n,sc=(1,1,max(.08,m['eye'])))
    R.set('hull',(0,m['hullp'],0),(0,0,m['hull']+(.16*S(t,1,.25) if i==1 else 0))); R.set('mount',(0,0,0),(0,0,m['hull']*.5)); R.set('snout',(0,-2.2*S(t,1,.45)-m['hullp']*.8-(6*m['tw']*S(t,2)),5*m['tw']*S(t,1))); R.set('jaw',(0,m['jaw'],0))
    for s in (0,1):
        z=1 if s else -1; R.set('ear%d'%s,(0,14*max(0,S(t,2,.1+.3*s))+(-16*q if an!='idle' else 0),0)); R.set('fin%d'%s,(z*7*S(t,1,.1),0,0)); R.set('jaw%d'%s,(0,0,z*(4+m['jaw']))); R.set('claw%d'%s,(0,5*S(t,1,.2+.5*s)-(26 if an=='joy' else 0)-m['jaw']*.6,z*4*S(t,1,.3))); R.set('pin%d'%s,(0,12+14*S(t,2 if an!='idle' else 1,.25*s)+m['jaw'],0)); R.set('jet%d'%s,sc=(1+.12*S(t,3,.2*s),1+.12*S(t,3,.2*s),.85+.3*S(t,4,.3*s)))
        for k in range(4):
            if m['walk'] is None: R.set('leg%d%d'%(s,k),(z*-1.5*S(t,1,.13*k),0,0),(0,0,-m['hull']*.0))
            else: a=t+(.5 if (k+s)%2 else 0); R.set('leg%d%d'%(s,k),(z*-15*max(0,S(a)),0,0),(0,0,0)); R.g.get('leg%d%d'%(s,k)) and R.set('leg%d%d'%(s,k),(z*-15*max(0,S(a)),16*math.cos(TAU*a),0))
    R.set('tail',(0,0,16*S(t,1,.1)+12*q)); R.set('abd',(0,2.5*S(t,1,.2)+3*q,0),sc=1+.018*S(t,1,.1))
    for k in range(7): R.set('tl%d'%k,(0,(2.4*S(t,1,-.08*k)-2*q*.5-(5 if an=='fire' else 0)*math.exp(-t*4)*0),2.2*S(t,1,.2-.07*k)))
    fl=1.8 if an in('move','joy') else 1; R.set('sc1',(0,9*S(t,1,.1)*fl,10*S(t,1)*fl)); R.set('sc2',(0,8*S(t,1,.35)*fl,9*S(t,1,.6)*fl)); R.set('hair',(1.2*S(t,1,.2)*fl,1.5*S(t,1,-.1)*fl,0))
    for k in range(7): R.set('mo%d'%k,(3*S(t,1,.06*k),4*S(t,1,-.09*k)*fl+m['hp']*.3,0))
    for k in range(6): R.set('lk%d'%k,(4*S(t,1,.07*k)*fl,5*S(t,1,-.1-.07*k)*fl+m['bp']*.5,0))
    set_treads(R,(t/17*2 if an=='move' else 0))
CLIPS={'idle':(24,12),'look':(36,12),'move':(10,16),'fire':(8,14),'hurt':(9,14),'joy':(14,15)}
W_,H_=14.4,12.6
def camera(): cam((0,0,H_/2-.6),W_,az=24,el=9)
if __name__=='__main__':
    i=int(sys.argv[1]); mode=sys.argv[2]; reset(); studio(); R=build(i); camera()
    if mode=='test': pose(R,i,sys.argv[3] if len(sys.argv)>3 else 'idle',float(sys.argv[4]) if len(sys.argv)>4 else .1); render('/tmp/ch%d.png'%i,864,756,32)
    else:
        os.makedirs(f'fr/{i}',exist_ok=True); sh,of=int(sys.argv[3]),int(sys.argv[4]); n=0
        for an,(c,_) in CLIPS.items():
            for f in range(c):
                n+=1
                if n%sh!=of: continue
                pose(R,i,an,f/c); render(f'fr/{i}/{an}_{f:02d}.png',432,378,14)
