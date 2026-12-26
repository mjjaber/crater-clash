import bpy, math, random, sys, os
from mathutils import Vector, Matrix, Euler
D=math.radians; TAU=math.tau
def hexc(h,a=1):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in v)+(a,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=True; s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=8
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','4'))
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
    return s
def ambient(col,st):
    n=bpy.context.scene.world.node_tree.nodes; b=n.get('Background') or [x for x in n if x.type=='BACKGROUND'][0]; b.inputs[0].default_value=hexc(col); b.inputs[1].default_value=st
_m={}
FOG={'on':False}
def mat(col,rough=.45,metal=0,coat=0,emit=0,ao=.55,sss=0,noise=0,nscale=4,col2=None,bump=0,bscale=6,key=None,fog=True,grad=None,crack=None,moss=None):
    k=(col,rough,metal,coat,emit,ao,sss,noise,nscale,col2,bump,bscale,grad,crack,moss,fog and str(FOG))
    if k in _m: return _m[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links
    for n in list(N): N.remove(n)
    out=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled'); I=p.inputs
    c=hexc(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.5,.2,.1); I['Subsurface Scale'].default_value=.4
    def mix(a,b,f,mode='MIX'):
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode
        for s,v in ((x.inputs[0],f),(x.inputs[6],a),(x.inputs[7],b)):
            if hasattr(v,'is_output'): L.new(v,s)
            else: s.default_value=v
        return x.outputs[2]
    tc=N.new('ShaderNodeNewGeometry'); pos=tc.outputs['Position'] if FOG['on'] else N.new('ShaderNodeTexCoord').outputs['Object']
    def ramp(v,a,b,c0=(0,0,0,1),c1=(1,1,1,1)):
        r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=b; r.color_ramp.elements[0].color=c0; r.color_ramp.elements[1].color=c1; L.new(v,r.inputs[0]); return r.outputs[0]
    def ntex(s,det=5):
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=det; L.new(pos,n.inputs['Vector']); return n.outputs[0]
    cur=c
    if grad:                                             # (z0,z1,colour at z1)
        s=N.new('ShaderNodeSeparateXYZ'); L.new(pos,s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=grad[0]; r.inputs[2].default_value=grad[1]; L.new(s.outputs[2],r.inputs[0]); cur=mix(cur,hexc(grad[2]),r.outputs[0])
    if noise or col2: cur=mix(cur,hexc(col2) if col2 else tuple(x*.45 for x in c[:3])+(1,),ramp(ntex(nscale),.42,.62)) if not noise or noise>=1 else mix(cur,mix(cur,hexc(col2) if col2 else tuple(x*.4 for x in c[:3])+(1,),ramp(ntex(nscale),.4,.62)),noise)
    if moss:
        s=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Normal'],s.inputs[0]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY_ADD'; L.new(ntex(nscale*1.5),mm.inputs[0]); mm.inputs[1].default_value=.9; L.new(s.outputs[2],mm.inputs[2]); cur=mix(cur,hexc(moss),ramp(mm.outputs[0],.88,1.0))
    if ao:
        a=N.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value=.9 if not FOG['on'] else 4; a.samples=4; cur=mix(cur,mix(cur,(.10,.06,.16,1),.75),ramp(a.outputs['AO'],.75,.2)) if False else mix(cur,mix(cur,(.35*ao,.28*ao,.45*ao,1),1,'MULTIPLY'),ramp(a.outputs['AO'],.25,.85,(1,1,1,1),(0,0,0,1)))
    if hasattr(cur,'is_output'): L.new(cur,I['Base Color'])
    else: I['Base Color'].default_value=cur
    if bump or crack:
        b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump or .5; b.inputs['Distance'].default_value=.15 if not FOG['on'] else .6
        if crack:
            v=N.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=crack[0]; nv=N.new('ShaderNodeTexNoise'); nv.inputs['Scale'].default_value=crack[0]*2; L.new(pos,nv.inputs[0]); va=N.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; va.inputs[1].default_value=(.6/crack[0],)*3; L.new(nv.outputs[1],va.inputs[0]); L.new(pos,va.inputs[2]); L.new(va.outputs[0],v.inputs['Vector']); L.new(ramp(v.outputs[0],0,.09),b.inputs['Height'])
            if crack[1]: L.new(ramp(v.outputs[0],.012,.05,(1,1,1,1),(0,0,0,1)),I['Emission Strength']); I['Emission Color'].default_value=tuple(x*crack[2] for x in hexc(crack[1])[:3])+(1,)
        else: L.new(ntex(bscale,8),b.inputs['Height'])
        L.new(b.outputs[0],I['Normal'])
    if emit: I['Emission Color'].default_value=c; I['Emission Strength'].default_value=emit
    sh=p.outputs[0]
    if FOG['on'] and fog:
        cd=N.new('ShaderNodeCameraData'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=FOG['a']; r.inputs[2].default_value=FOG['b']; r.inputs[4].default_value=FOG['max']; L.new(cd.outputs['View Z Depth'],r.inputs[0])
        s=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Position'],s.inputs[0]); lo=N.new('ShaderNodeMapRange'); lo.inputs[1].default_value=FOG.get('z1',-20); lo.inputs[2].default_value=FOG.get('z0',-40); lo.inputs[4].default_value=FOG.get('low',.8); L.new(s.outputs[2],lo.inputs[0]); hf=N.new('ShaderNodeMapRange'); hf.inputs[1].default_value=0; hf.inputs[2].default_value=70; hf.inputs[3].default_value=1; hf.inputs[4].default_value=.55; L.new(s.outputs[2],hf.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(r.outputs[0],mu.inputs[0]); L.new(hf.outputs[0],mu.inputs[1]); mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; L.new(mu.outputs[0],mx.inputs[0]); L.new(lo.outputs[0],mx.inputs[1])
        e=N.new('ShaderNodeEmission'); hc=N.new('ShaderNodeMix'); hc.data_type='RGBA'; hc.inputs[6].default_value=hexc(FOG['col']); hc.inputs[7].default_value=hexc(FOG.get('top',FOG['col'])); hr=N.new('ShaderNodeMapRange'); hr.inputs[1].default_value=0; hr.inputs[2].default_value=60; L.new(s.outputs[2],hr.inputs[0]); L.new(hr.outputs[0],hc.inputs[0]); L.new(hc.outputs[2],e.inputs[0]); mi=N.new('ShaderNodeMixShader'); L.new(mx.outputs[0],mi.inputs[0]); L.new(sh,mi.inputs[1]); L.new(e.outputs[0],mi.inputs[2]); sh=mi.outputs[0]
    L.new(sh,out.inputs[0]); _m[k]=m; return m
def link(o,m=None,parent=None,smooth=True):
    if o.name not in bpy.context.scene.collection.all_objects: bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if parent: o.parent=parent
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def grp(loc=(0,0,0),parent=None,rot=(0,0,0)):
    e=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(e); e.location=loc; e.rotation_euler=[D(a) for a in rot]
    if parent: e.parent=parent
    e['l0']=list(loc); e['r0']=[D(a) for a in rot]; return e
def mesh(v,f,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),smooth=True,bevel=0,sub=0):
    d=bpy.data.meshes.new('m'); d.from_pydata(v,[],f); d.update(); o=bpy.data.objects.new('o',d); o.location=loc; o.rotation_euler=[D(a) for a in rot]; link(o,m,parent,smooth)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=D(30); b.harden_normals=False
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    return o
def ball(loc,r,m,parent=None,rot=(0,0,0),seg=28):
    r=(r,r,r) if not hasattr(r,'__len__') else r; v=[(0,0,1)]; f=[]; R=seg//2
    for i in range(1,R):
        a=math.pi*i/R
        for j in range(seg): b=TAU*j/seg; v.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    v.append((0,0,-1)); n=len(v)-1
    for j in range(seg):
        k=(j+1)%seg; f.append((0,1+j,1+k)); f.append((n,1+(R-2)*seg+k,1+(R-2)*seg+j))
        for i in range(R-2): f.append((1+i*seg+j,1+(i+1)*seg+j,1+(i+1)*seg+k,1+i*seg+k))
    return mesh([(x*r[0],y*r[1],z*r[2]) for x,y,z in v],f,m,parent,loc,rot)
def box(loc,size,m,parent=None,rot=(0,0,0),bevel=.12,taper=(1,1)):
    x,y,z=[s/2 for s in size]; tx,ty=taper
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*tx,-y*ty,z),(x*tx,-y*ty,z),(x*tx,y*ty,z),(-x*tx,y*ty,z)]
    return mesh(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,parent,loc,rot,False if not bevel else True,bevel)
def loft(secs,m,parent=None,loc=(0,0,0),rot=(0,0,0),seg=28,cap=True,sub=1,pw=2.0):
    """secs: (x, z, halfwidthY, halfheightZ[, y]) rings along +X; pw>2 squares them off"""
    v=[];f=[];n=len(secs)
    for s in secs:
        x,z,w,h=s[:4]; y=s[4] if len(s)>4 else 0
        for j in range(seg):
            a=TAU*j/seg; ca,sa=math.cos(a),math.sin(a); v.append((x,y+w*math.copysign(abs(ca)**(2/pw),ca),z+h*math.copysign(abs(sa)**(2/pw),sa)))
    for i in range(n-1):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    if cap: f.append(tuple(range(seg-1,-1,-1))); f.append(tuple((n-1)*seg+j for j in range(seg)))
    return mesh(v,f,m,parent,loc,rot,sub=sub)
def tube(pts,rad,m,parent=None,loc=(0,0,0),rot=(0,0,0),res=6,flat=None,smooth=True):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True; c.resolution_u=8
    s=c.splines.new('NURBS' if smooth and len(pts)>2 else 'POLY'); s.points.add(len(pts)-1); rr=rad if hasattr(rad,'__len__') else [rad]*len(pts)
    for p,q,r in zip(s.points,pts,rr): p.co=(*q,1); p.radius=max(r,.002)
    if s.type=='NURBS': s.use_endpoint_u=True; s.order_u=min(4,len(pts))
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=[D(a) for a in rot]
    if flat: o.scale=flat
    if parent: o.parent=parent
    return o
def cone(loc,r,h,m,parent=None,rot=(0,0,0),r2=0,seg=20,bevel=0):
    v=[(r*math.cos(TAU*j/seg),r*math.sin(TAU*j/seg),0) for j in range(seg)]+[(max(r2,.001)*math.cos(TAU*j/seg),max(r2,.001)*math.sin(TAU*j/seg),h) for j in range(seg)]
    f=[(j,(j+1)%seg,seg+(j+1)%seg,seg+j) for j in range(seg)]+[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))]
    o=mesh(v,f,m,parent,loc,rot,True,bevel or min(r,h,.3)*.12); return o
def cyl(loc,r,h,m,parent=None,rot=(0,0,0),bevel=.06,seg=28): return cone(loc,r,h,m,parent,rot,r,seg,bevel)
def ring(loc,R,r,m,parent=None,rot=(0,0,0),arc=1,seg=40):
    n=int(seg*arc); pts=[(R*math.cos(TAU*arc*i/n),R*math.sin(TAU*arc*i/n),0) for i in range(n+(0 if arc==1 else 1))]
    o=tube(pts,r,m,parent,loc,rot,smooth=False)
    if arc==1: o.data.splines[0].use_cyclic_u=True
    return o
def plate(pts,th,m,parent=None,loc=(0,0,0),rot=(0,0,0),bevel=.05):
    """flat outline in XZ, extruded along Y"""
    n=len(pts); v=[(x,-th/2,z) for x,z in pts]+[(x,th/2,z) for x,z in pts]
    ar=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); idx=list(range(n)) if ar>0 else list(range(n-1,-1,-1))
    f=[tuple(idx),tuple(n+i for i in reversed(idx))]+[(idx[(i+1)%n],idx[i],n+idx[i],n+idx[(i+1)%n]) for i in range(n)]
    return mesh(v,f,m,parent,loc,rot,False,bevel)
def rivets(pts,r,m,parent): 
    for p in pts: ball(p,r,m,parent,seg=10)
def sun(rot,col,e,ang=8):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=hexc(col)[:3]; l.angle=D(ang); o=bpy.data.objects.new('s',l); o.rotation_euler=[D(a) for a in rot]; bpy.context.scene.collection.objects.link(o); return o
def dirsun(d,col,e,ang=8):
    o=sun((0,0,0),col,e,ang); o.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler(); return o
def cam(center,width,az=0,el=0,dist=60):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=width; c.clip_end=2000; o=bpy.data.objects.new('c',c); d=Vector((math.sin(D(az))*math.cos(D(el)),-math.cos(D(az))*math.cos(D(el)),math.sin(D(el)))); ce=Vector(center); o.location=ce+d*dist; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; return o
def render(path,w,h,spp=24):
    s=bpy.context.scene; s.cycles.samples=spp; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def studio():
    ambient('#8fa0d8',.55); dirsun((.5,-.75,.9),'#fff1da',3.4,14); dirsun((-.9,.55,.5),'#6fc4ff',4.2,10); dirsun((.9,.7,.15),'#ff9ad0',1.8,10); dirsun((-.4,-.9,-.1),'#a0a8ff',.5,20)
