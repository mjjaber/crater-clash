import sys
from kit import *
W,H,spp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
reset(); ambient('#7f86c8',.6)
dirsun((-.3,-.8,.9),'#fff4e0',3.2,12); dirsun((.9,-.3,-.35),'#ff5a3a',2.4,20); dirsun((-.9,-.2,.2),'#59b8ff',1.8,16)
fn=bpy.data.fonts.load('mn/russo.ttf')
def text(s,loc,size,m,ext,bev,off=0,y=0,side=None):
    c=bpy.data.curves.new('T','FONT'); c.body=s; c.font=fn; c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=3; c.offset=off; c.align_x='CENTER'; c.space_character=1.02; c.shear=.18
    o=bpy.data.objects.new('T',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.rotation_euler=(D(90),0,0); o.location=(loc[0],y,loc[1]); return o
def grad(a,b,z0,z1,r=.22,me=.55,em=0):
    m=mat(a,r,me,1,emit=em,ao=0,grad=(z0,z1,b)); t=m.node_tree
    for l in list(t.links):
        if l.from_node.type=='SEPXYZ': n,to=l.from_node,l.to_socket; t.links.remove(l); t.links.new(n.outputs[1],to)
    p=[n for n in t.nodes if n.type=='BSDF_PRINCIPLED'][0]; c=p.inputs['Base Color'].links[0].from_socket; t.links.new(c,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.38
    return m
G=[('CRATER',(-.25,2.02),3.15,grad('#4d6fd6','#ffffff',.2,1.9,.2,.25)),('CLASH',(.35,-.72),3.75,grad('#e8102c','#ffd23a',.2,2.3,.22,.1))]
for s,l,z,m in G:
    text(s,l,z,m,.22,.07,-.01,-.45)
    text(s,l,z,mat('#1a0f26',.3,.6,.6,ao=0),.55,.10,.13,.35)               # dark metal body
    text(s,l,z,mat('#f0a63a',.25,.9,.5,ao=0),.14,.05,.23,.75)              # gold rim
    text(s,l,z,mat('#0a0612',.6,0,0,ao=0),.3,.06,.32,1.3)
rnd=random.Random(4)                                                          # shrapnel knocked off the letters
for k in range(16):
    a=rnd.uniform(0,TAU); x=math.cos(a)*rnd.uniform(6.2,7.0); z=2.0+math.sin(a)*3.0
    if abs(x)<6.6: continue
    r=rnd.uniform(.07,.2); box((x,-.4,z),(r*2,r*1.4,r*1.6),mat('#ffb43a' if k%2 else '#8fa4e0',.3,.6,.5,ao=0),None,(rnd.uniform(0,90),rnd.uniform(0,90),20),.03)
cam((0,0,1.95),15.2,az=0,el=-9); render('mn/logo.png',W,H,spp)
