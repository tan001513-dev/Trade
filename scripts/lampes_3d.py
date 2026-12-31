import bpy,sys,math,random
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]
which,mode,out,W,H,S=a[0],a[1],a[2],int(a[3]),int(a[4]),int(a[5])
bpy.ops.wm.read_factory_settings(use_empty=True)
import os; OFF=os.environ.get('OFF'); sc=bpy.context.scene; R=math.radians
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def ramp(N,L,src,stops):
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for i,(p,c) in enumerate(stops): e[i].position=p; e[i].color=(*c,1)
    L.new(src,r.inputs[0]); return r
def noise(N,L,co,scale,sc3,detail=6,rough=.6):
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc3; L.new(co,mp.inputs[0])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough
    L.new(mp.outputs[0],n.inputs['Vector']); return n
def stone():
    m,N,L,b=mat('stone'); co=N.new('ShaderNodeTexCoord').outputs['Object']
    band=noise(N,L,co,1.6,(.45,1,2.6),8,.62)
    col=ramp(N,L,band.outputs[0],[(.3,(.42,.30,.19)),(.45,(.60,.47,.33)),(.58,(.70,.58,.43)),(.75,(.78,.68,.54))])
    pit=noise(N,L,co,7,(.55,1,1.7),5,.55)
    p=ramp(N,L,pit.outputs[0],[(.315,(0,0,0)),(.35,(1,1,1))])
    fine=noise(N,L,co,26,(.7,1,1.3),3,.5)
    p2=ramp(N,L,fine.outputs[0],[(.29,(.2,.2,.2)),(.35,(1,1,1))])
    def mul(x,y,f):
        k=N.new('ShaderNodeMix'); k.data_type='RGBA'; k.blend_type='MULTIPLY'; k.inputs[0].default_value=f
        L.new(x,k.inputs[6]); L.new(y,k.inputs[7]); return k.outputs[2]
    h=mul(p.outputs[0],p2.outputs[0],1)
    dark=ramp(N,L,h,[(0,(.42,.32,.22)),(1,(1,1,1))])
    L.new(mul(col.outputs[0],dark.outputs[0],1),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.62
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.045
    L.new(h,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def wood(axis='x'):
    m,N,L,b=mat('wood'); co=N.new('ShaderNodeTexCoord').outputs['Object']
    s=(.22,3,3) if axis=='x' else (3,3,.22)
    g=noise(N,L,co,2.6,s,9,.62); 
    f=noise(N,L,co,14,(s[0]*.35,s[1],s[2]) if axis=='x' else (s[0],s[1],s[2]*.35),4,.6)
    k=N.new('ShaderNodeMix'); k.data_type='FLOAT'; k.inputs[0].default_value=.38
    L.new(g.outputs[0],k.inputs[2]); L.new(f.outputs[0],k.inputs[3])
    col=ramp(N,L,k.outputs[0],[(.3,(.018,.008,.004)),(.46,(.055,.023,.011)),(.58,(.095,.042,.020)),(.74,(.15,.07,.034))])
    L.new(col.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.02
    L.new(k.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def emit(st,c=(1,.72,.42)):
    st=0 if OFF else st
    m,N,L,b=mat('em'); b.inputs['Base Color'].default_value=(1,.9,.75,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=st; return m
def plain(c,r=.5,metal=0):
    m,N,L,b=mat('p'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal; return m
def fin(o,m,bev=0,smooth=True):
    o.data.materials.clear(); o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    if smooth:
        bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.shade_auto_smooth(angle=R(40))
    return o
def box(loc,dim,m,bev=.04,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=dim; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev)
def cyl(loc,r,d,m,bev=.03,rot=(R(90),0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=96); return fin(bpy.context.object,m,bev)
def sph(loc,r,m,sc3=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=96,ring_count=48); o=bpy.context.object; o.scale=sc3; return fin(o,m)
def lathe(prof,m,loc=(0,0,0),rot=(R(90),0,0),n=128):
    v=[];f=[];k=len(prof)
    for i in range(n):
        t=2*math.pi*i/n
        for r,z in prof: v.append((r*math.cos(t),r*math.sin(t),z))
    for i in range(n):
        for j in range(k): 
            q=(j+1)%k; w=(i+1)%n; f.append((i*k+j,w*k+j,w*k+q,i*k+q))
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); o=bpy.data.objects.new('l',me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT')
    return fin(o,m)
def pt(loc,e,r=.1,c=(1,.68,.36)):
    e=0 if OFF else e
    d=bpy.data.lights.new('p','POINT'); d.energy=e; d.shadow_soft_size=r; d.color=c; o=bpy.data.objects.new('p',d); o.location=loc; sc.collection.objects.link(o); return o
def area(loc,to,e,sx,c=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=c; d.size=sx
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('a',d); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
def ring(R0,r0,y,m):
    bpy.ops.mesh.primitive_torus_add(major_radius=R0,minor_radius=r0,location=(0,y,0),rotation=(R(90),0,0),major_segments=96); return fin(bpy.context.object,m)
def group(objs,rot,loc):
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e)
    for o in objs: o.parent=e
    e.rotation_euler=rot; e.location=loc
E=1.0
def ronde():
    p=[(0,.0),(1.18,.0),(1.25,.05),(1.25,.30),(1.2,.36),(1.1,.35),(.75,.24),(.4,.18),(0,.17)]
    lathe(p,stone(),(0,-.12,0)); ring(.98,.05,-.06,emit(16))
    cyl((0,-.36,0),.2,.3,plain((.05,.03,.02)))
    ring(.33,.035,-.4,emit(38)); 
    lathe([(0,0),(.46,0),(.5,.04),(.48,.16),(.38,.28),(.22,.36),(0,.39)],wood(),(0,-.5,0))
def eclipse():
    cyl((0,-.18,0),1.25,.24,stone()); cyl((0,-.40,.62),.93,.16,wood()); sph((0,-.72,0),.62,emit(5.5)); 
    pt((0,-1.5,0),14,.5)
def bandeau():
    box((0,-.42,0),(2.2,.28,1.8),stone(),.07); w=wood()
    box((0,-.70,0),(2.5,.14,.86),w,.12); box((-1.19,-.38,0),(.12,.66,.86),w,.04); box((1.19,-.38,0),(.12,.66,.86),w,.04)
    e=emit(26)
    for z in(.35,-.35): box((0,-.14,z),(1.8,.08,.06),e,0); box((0,-.605,z*.9),(2.0,.03,.05),e,0)
def reglette():
    box((0,-.25,0),(2.9,.34,.72),wood(),.03)
    s=box((0,0,0),(.62,.46,3.3),stone(),.05); e=box((-.325,-.05,0),(.05,.22,3.05),emit(24),.0)
    c=cyl((0,.28,0),.14,.2,plain((.25,.15,.06),.3,1))
    group([s,e,c],(0,R(-28),0),(0,-.72,0))
def parchemin():
    box((0,-.18,-.15),(.95,.34,1.1),wood('z'),.05)
    th=.13; pts=[]
    for i in range(12): t=i/11; pts.append((-.42,-1.15+t*1.35))
    r=.4
    for i in range(1,40):
        t=i/39*R(285); pts.append((-.42-r+r*math.cos(t),.2+r*math.sin(t)))
    pts=[(y-(z<0)*0,z) for y,z in pts]; v=[];f=[]; X=1.3; n=len(pts)
    def off(i):
        p=pts[max(i-1,0)];q=pts[min(i+1,n-1)];d=Vector((q[0]-p[0],q[1]-p[1])).normalized(); return (pts[i][0]-d[1]*-th*0+(-d[1])*th,pts[i][1]+d[0]*th)
    for x in(-X,X):
        for i in range(n): v.append((x,*pts[i])); v.append((x,*off(i)))
    k=2*n
    for i in range(n-1):
        a0=2*i; f+=[(a0,a0+2,k+a0+2,k+a0),(a0+1,k+a0+1,k+a0+3,a0+3),(a0,a0+1,a0+3,a0+2),(k+a0,k+a0+2,k+a0+3,k+a0+1)]
    f+=[(0,k,k+1,1),(k-2,k-1,2*k-1,2*k-2)]
    me=bpy.data.meshes.new('s'); me.from_pydata(v,[],f); o=bpy.data.objects.new('s',me); sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT')
    fin(o,stone(),.02); cyl((0,-.82,.2),.13,2.3,emit(30),0,(0,R(90),0))
def pierre():
    random.seed(4); m=stone(); n=46; Lx=[];Rx=[]
    def walk(seed):
        g=random.Random(seed); k=[g.uniform(-.13,.13) for _ in range(9)]; q=[g.uniform(-.04,.04) for _ in range(31)]
        def f(t):
            a=t*7.99;i=int(a);u=a-i; b=t*29.9;j=int(b);v=b-j
            return k[i]*(1-u)+k[i+1]*u+q[j]*(1-v)+q[j+1]*v
        return f
    wl,wr=walk(3),walk(8)
    for i in range(n+1):
        t=i/n; Lx.append(-.5+wl(t)); Rx.append(.5+wr(t))
    v=[];f=[]
    for i in range(n+1):
        z=-2+4*i/n; d=.045
        v+=[(Lx[i],0,z),(Lx[i]+d*random.random(),-.36,z),(Rx[i]-d*random.random(),-.36,z),(Rx[i],0,z)]
    for i in range(n):
        for j in range(4): a0=4*i+j;b0=4*i+(j+1)%4; f.append((a0,b0,b0+4,a0+4))
    f+=[(0,1,2,3),tuple(range(4*n,4*n+4))]
    me=bpy.data.meshes.new('s'); me.from_pydata(v,[],f); o=bpy.data.objects.new('s',me); sc.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT')
    fin(o,m,.02,False); o.location=(0,-.06,0)
    cyl((0,-.48,.85),.22,.2,plain((.25,.15,.06),.3,1)); sph((0,-.98,.85),.62,emit(5.5)); pt((0,-1.8,.6),14,.5)
def tete():
    box((0,-.28,0),(.78,.42,3),wood('z'),.03)
    s=lathe([(.56,-.3),(.7,-.3),(.7,.34),(.0,.34),(.0,.26),(.56,.26)],stone(),(0,0,0),(0,0,0)); e=cyl((0,0,-.24),.555,.04,emit(9),0,(0,0,0)); 
    j=cyl((0,0,.42),.12,.2,plain((.25,.15,.06),.3,1),.02,(0,0,0))
    group([s,e,j],(R(52),R(28),0),(.32,-1.02,.78)); cyl((.18,-.6,.98),.09,.5,plain((.25,.15,.06),.3,1),.02)
    d=pt((-.05,-1.4,.2),20,.35)
def tube():
    br=plain((.32,.19,.07),.28,1)
    box((.1,-.2,0),(1.15,.3,3.9),wood('z'),.1); cyl((.1,-.39,-1.3),.17,.12,br); cyl((.1,-.47,-1.3),.1,.1,br)
    s=lathe([(.3,-1.35),(.41,-1.35),(.41,1.35),(0,1.35),(0,1.2),(.3,1.2)],stone(),(0,0,0),(0,0,0)); e=cyl((0,0,-1.22),.295,.05,emit(34),0,(0,0,0))
    group([s,e],(0,R(38),0),(-.38,-.88,.35)); cyl((.1,-.55,.95),.11,.6,br)
    pt((-1.35,-.88,-1.0),16,.15)
wallc={'jour':(.46,.36,.28),'soir':(.36,.235,.165),'hero':(.36,.235,.165)}[mode]
m,N,L,b=mat('wall'); co=N.new('ShaderNodeTexCoord').outputs['Object']; n=noise(N,L,co,.5,(1,1,1),8,.6)
c=ramp(N,L,n.outputs[0],[(.3,tuple(x*.86 for x in wallc)),(.7,tuple(min(1,x*1.1) for x in wallc))]); L.new(c.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.92
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.05; n2=noise(N,L,co,2.2,(1,1,1),8,.65); L.new(n2.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
bpy.ops.mesh.primitive_plane_add(size=80,rotation=(R(90),0,0)); fin(bpy.context.object,m,0,False)
globals()[which]()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
def look(p,t,lens): co.location=p; co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.lens=lens
h={'pierre':1.12,'tube':1.1,'reglette':1.02,'tete':.95}.get(which,.86)
if mode=='jour': look((0 if which not in('parchemin','bandeau','tete') else 3.6,-15,.7),(0,-.3,0),105/h); area((-7,-9,8),(0,0,0),520,5,(1,.95,.88)); area((8,-8,1),(0,0,0),110,6,(1,.9,.8)); wst=.16
elif mode=='soir': look((-6.5,-8.2,1.0),(0,-.5,0),82/h); area((-6,-7,6),(0,0,0),260,4,(1,.86,.7)); area((7,-3,5),(0,0,0),110,3,(1,.8,.6)); wst=.05
else:
    wd=wood(); lin=plain((.55,.47,.38),.95); lin2=plain((.20,.10,.06),.95)
    P=float(a[6]) if len(a)>6 else 0; HX=float(a[7]) if len(a)>7 else 0
    # buffet bas en noyer, vase et coupe en pierre
    box((-1,-2.0,-5.6),(34,4,2.2),wd,.06)
    for x in(-13.6,-7.9,-2.2,3.5,9.2): box((x,-4.02,-5.6),(.03,.02,2.0),plain((0,0,0)),0)
    st=stone(); lathe([(0,0)]+[(.32+.62*math.sin(min(1,max(0,(i/30)))**.8*math.pi)**.9+(.25*(1-i/30)),2.1*i/30) for i in range(31)]+[(.44,2.35),(.36,2.35),(.26,2.0),(0,1.9)],st,(HX+4.6,-2,-4.5),(0,0,0))
    lathe([(0,0),(.7,0),(1.3,.35),(1.45,.55),(1.35,.55),(.7,.2),(0,.15)],lin2,(HX-4.6,-2,-4.5),(0,0,0))
    box((HX+1.2,-2.1,-4.38),(2.6,1.8,.24),lin,.04); box((HX+1.3,-2.1,-4.16),(2.3,1.6,.2),lin2,.03)
    look((P,-24,-.2 if W>H else .4),(P,0,-1.55 if W>H else .3),50 if W>H else 66); area((-12,-12,9),(0,0,-2),1500,7,(1,.86,.7)); area((9,-9,5),(3,-1,-4),420,5,(1,.85,.7)); wst=.12
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.9,.78,1); w.node_tree.nodes['Background'].inputs[1].default_value=wst
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=4
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
