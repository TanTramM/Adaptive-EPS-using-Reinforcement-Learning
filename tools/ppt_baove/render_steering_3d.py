"""Vẽ mô hình 3D hệ thống lái cho slide 2 của phần 00 bằng Blender (pip install bpy).
Dùng: VIEW="(.58,.8,.46)" MARG=1.0 python render_steering_3d.py cad out.png 1500 1140 12
Biến môi trường PART chọn cụm cần vẽ: all (mặc định, cả hệ thống lái), column (cột lái, vỏ cắt để thấy thanh xoắn),
tyre (một bánh xe), car (thân xe). Lệnh của từng ảnh trong assets/ ghi ở cuối file.
Kiểu: real, cad, line. Ảnh đang dùng: assets/he_thong_lai_3D.png (kiểu cad, bóng sàn đã làm mờ dần ở mép)."""
import bpy, math, sys, json, os
PART = os.environ.get('PART', 'all')
from mathutils import Vector as V, Matrix
from bpy_extras.object_utils import world_to_camera_view
style, out, W, H, spp = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(n, col, metal=0., rough=.5, coat=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True
    b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    return m
def flat(n, col):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1)
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); return m
if style == 'real':
    M = dict(rub=mat('rub',(.012,.012,.013),0,.75), alu=mat('alu',(.62,.63,.65),1,.32), cast=mat('cast',(.42,.43,.45),1,.5),
             steel=mat('steel',(.30,.31,.33),1,.28), blk=mat('blk',(.02,.02,.022),0,.42), motor=mat('motor',(.70,.71,.73),1,.25),
             lea=mat('lea',(.018,.018,.02),0,.5), disc=mat('disc',(.35,.35,.36),1,.35))
elif style == 'cad':
    M = dict(bar=mat('bar',(.62,.03,.05),0,.45), paint=mat('paint',(.27,.36,.48),0,.4,.3), glass=mat('glass',(.035,.045,.06),0,.25), rub=mat('rub',(.10,.105,.115),0,.8), alu=mat('alu',(.62,.65,.70),0,.5), cast=mat('cast',(.48,.52,.58),0,.55),
             steel=mat('steel',(.52,.55,.60),0,.5), blk=mat('blk',(.16,.17,.19),0,.6), motor=mat('motor',(.02,.17,.47),0,.45),
             lea=mat('lea',(.10,.105,.12),0,.6), disc=mat('disc',(.55,.57,.60),0,.5))
else:
    w = flat('w',(1,1,1)); M = {k:w for k in 'rub alu cast steel blk lea disc'.split()}; M['motor']=flat('mo',(.62,.72,.85))
def add(me, m, smooth=True):
    o = bpy.data.objects.new(me.name, me); sc.collection.objects.link(o); me.materials.append(M[m])
    if smooth:
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        me.set_sharp_from_angle(angle=math.radians(32))
    return o
def frame(p, d):
    return Matrix.Translation(V(p)) @ V(d).normalized().to_track_quat('Z','Y').to_matrix().to_4x4()
def lathe(prof, p, d, m, n=96, closed=False):
    T = frame(p, d); vs=[]; fs=[]; k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        vs += [T@V((r*math.cos(a), r*math.sin(a), z)) for r,z in prof]
    for i in range(n):
        j=(i+1)%n
        for q in range(k if closed else k-1):
            q2=(q+1)%k; fs.append((i*k+q, j*k+q, j*k+q2, i*k+q2))
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); me.validate(); me.update(); 
    o=add(me,m)
    import bmesh
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(32))
    return o
def cyl(a,b,r,m,ch=.04,n=64):
    a,b=V(a),V(b); L=(b-a).length; c=min(ch,r*.4,L*.3)
    return lathe([(0,0),(r-c,0),(r,c),(r,L-c),(r-c,L),(0,L)],a,b-a,m,n)
def cube(p,size,T,m,bev=.06):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    o.data.transform(Matrix.Diagonal((*size,1))); o.matrix_world=T@Matrix.Translation(V(p)); o.data.materials.append(M[m])
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=4; b.limit_method='ANGLE'
    o.data.polygons.foreach_set('use_smooth',[True]*6); o.data.set_sharp_from_angle(angle=math.radians(40))
    return o
def tube(pts,r,m):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for bp,p in zip(s.bezier_points,pts): bp.co=V(p); bp.handle_left_type=bp.handle_right_type='AUTO'
    s.resolution_u=24; o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); c.materials.append(M[m]); return o
X=V((1,0,0))
# ---- road wheels
def wheel(cx, steer):
    s = 1 if cx>0 else -1
    T=Matrix.Translation(V((cx,0,0)))@Matrix.Rotation(steer,4,'Z')
    ax=(T.to_3x3()@V((s,0,0))); c=T@V((0,0,0)); R,w=2.95,1.0
    # tyre section with four circumferential grooves; outboard is +z of the lathe frame
    tread=[]; 
    for g in (-.62,-.21,.21,.62): tread += [(R-.0-.02*abs(g),g-.055),(R-.16,g-.045),(R-.16,g+.045),(R-.02*abs(g),g+.055)]
    prof=[(1.95,-.80),(2.15,-.98),(2.5,-1.04),(2.78,-.98),(2.90,-.88)]+tread+[(2.90,.88),(2.78,.98),(2.5,1.04),(2.15,.98),(1.95,.80)]
    lathe(prof,c,ax,'rub',160,True)
    F=frame(c,ax)
    if style!='line':
        for row,(z0,wd) in enumerate(((-.78,.2),(.78,.2))):
            pass
    # rim barrel, lip, spokes, hub, disc
    lathe([(1.98,-.8),(1.98,.84),(1.90,.86),(1.84,.80),(1.74,.45),(1.70,-.6),(1.80,-.8)],c,ax,'alu',128,True)
    for i in range(5):
        for da in (-.17,.17):
            a=2*math.pi*i/5+math.pi/2
            A=F@Matrix.Rotation(a,4,'Z')
            cube((1.08,da*1.9,.55),(1.55,.20,.22),A@Matrix.Rotation(da*.35,4,'Z'),'alu',.05)
    lathe([(0,.76),(.22,.76),(.26,.72),(.62,.72),(.74,.68),(.74,.2),(0,.2)],c,ax,'alu',64)
    for i in range(5):
        a=2*math.pi*(i+.5)/5; p=F@V((.40*math.cos(a),.40*math.sin(a),.60)); cyl(p,p+ax*.18,.055,'steel',.01,6)
    lathe([(.5,-.12),(1.42,-.12),(1.42,.08),(.5,.08)],c,ax,'disc',96,True)
    cyl(c-ax*.95,c+ax*.25,.42,'cast')
    # knuckle arm to the tie rod
    k=T@V((-s*.85,-.95,-.05)); 
    tube([c-ax*.8,(c-ax*.95+k)/2+V((0,0,.05)),k],.17,'cast'); cyl(k-V((0,0,.28)),k+V((0,0,.28)),.17,'steel')
    return k
WX=6.6
if PART=='all': kL=wheel(-WX,math.radians(-16)); kR=wheel(WX,math.radians(-16))
elif PART=='tyre': wheel(-WX,0)
if PART in ('all','column'):
    # ---- rack and pinion, y=-0.95
    ry=-.95; rz=-.05
    cyl((-2.7,ry,rz),(2.7,ry,rz),.36,'cast')
    for s,k in(((-1,kL),(1,kR)) if PART=='all' else ()):
        cyl((s*2.62,ry,rz),(s*2.85,ry,rz),.45,'cast')
        p=[(.30,0)]; n=9; L=1.35
        for i in range(n):
            r=.46-.022*i; z=L*i/n; p+=[(r,z+.03),(r,z+.07),(r-.12,z+L/n-.03)]
        p+=[(.13,L),(0,L)]
        e=k-V((s*2.85,ry,rz)); lathe(p,(s*2.85,ry,rz),e,'blk',64)
        cyl(V((s*2.85,ry,rz))+e.normalized()*1.2,k,.10,'steel'); cyl(k-e.normalized()*.75,k,.17,'steel')
    for s in(-1,1): # mounts
        cyl((s*1.9,ry-.0,rz-.42),(s*1.9,ry,rz+.42),.3,'cast'); cube((s*1.9,ry-.35,rz),(.5,.7,.3),Matrix(),'cast')
    px=-1.0
    P0=V((px,ry-.05,rz)); up=V((0,-.30,1)).normalized()
    cyl(P0-up*.62,P0+up*.75,.46,'cast'); cyl(P0+up*.75,P0+up*.95,.34,'cast'); cyl(P0+up*.9,P0+up*1.45,.13,'steel')
    # ---- shafts, joints, column
    A=P0+up*1.6; B=V((px,-3.0,3.9)); cd=V((0,-.86,.51)).normalized()
    def joint(c,d1,d2):
        for d,s in((d1,-1),(d2,1)):
            d=V(d).normalized(); side=X if s<0 else d.cross(X).normalized()
            T=Matrix.Translation(c)@Matrix((side,d.cross(side),d)).transposed().to_4x4()
            for q in(-1,1): cube((q*.21,0,s*.13),(.09,.3,.42),T,'steel',.03)
            cube((0,0,s*.36),(.51,.3,.1),T,'steel',.03); cyl(c+d*s*.36,c+d*s*.62,.18,'steel')
            cyl(c-side*.29,c+side*.29,.075,'alu')
    im=(B-A).normalized()
    joint(A,up,im); joint(B,im,cd)
    cyl(A+im*.5,B-im*.5,.12,'steel'); cyl(A+im*1.0,B-im*.9,.19,'cast')
    C=lambda t:B+cd*t
    if PART=='column':   # cutaway: upper shaft, torsion bar, lower shaft
        cyl(C(4.25),C(6.1),.20,'steel'); cyl(C(3.05),C(4.35),.085,'bar'); cyl(C(.5),C(3.15),.20,'steel')
        cyl(C(4.15),C(4.40),.34,'alu'); cyl(C(3.0),C(3.25),.34,'alu')
    else:
        cyl(C(.5),C(6.1),.12,'steel'); cyl(C(2.35),C(5.0),.30,'alu'); cyl(C(4.85),C(5.25),.40,'blk')
    # ---- gearbox and motor
    upn=cd.cross(X).normalized(); upn = upn if upn.z>0 else -upn
    G=C(1.75)
    lathe([(0,-.40),(.5,-.40),(.62,-.32),(.92,-.30),(.98,-.24),(.98,.24),(.92,.30),(.55,.34),(.46,.62),(0,.62)],G,cd,'cast',96)
    for i in range(6):
        a=math.pi*i/3+.3; q=X*math.cos(a)*.86+upn*math.sin(a)*.86; cyl(G+q+cd*.28,G+q+cd*.40,.08,'steel',.01,6)
    wm=G-upn*.80
    cyl(wm-X*1.0,wm+X*1.05,.36,'cast')
    cyl(wm+X*1.0,wm+X*1.2,.66,'cast'); 
    lathe([(0,0),(.62,0),(.66,.05),(.66,1.75),(.60,1.86),(.30,1.88),(.28,1.98),(0,1.98)],wm+X*1.2,X,'motor',96)
    for i in range(3):
        a=2*math.pi*i/3+.5; q=(cd*math.cos(a)+upn*math.sin(a))*.70; cyl(wm+q+X*1.0,wm+q+X*1.26,.1,'steel',.01,6)
    TT=Matrix.Translation(wm+X*2.0)@Matrix((X,cd,-upn)).transposed().to_4x4()
    cube((0,0,.62),(1.0,.8,.35),TT,'blk',.05) # connector / ECU
    if PART!='column':   # column bracket
        BT=Matrix.Translation(C(3.6))@Matrix((X,upn.cross(X),upn)).transposed().to_4x4()
        cube((0,0,.36),(1.7,.75,.12),BT,'steel',.03); 
        for q in(-1,1): cube((q*.36,0,.05),(.1,.6,.7),BT,'steel',.03)
    # ---- steering wheel
    S=C(6.1); R=1.95
    import itertools
    prof=[(R+.17*math.cos(2*math.pi*i/20),.45+.17*math.sin(2*math.pi*i/20)*1.0) for i in range(20)]
    lathe(prof,S,cd,'lea',160,True)
    ST=Matrix.Translation(S)@Matrix((X,upn,cd)).transposed().to_4x4()@Matrix.Rotation(math.radians(-20),4,'Z')
    for a in(0,180,270):
        A_=ST@Matrix.Rotation(math.radians(a),4,'Z')
        cube((1.2,0,.40),(1.35,.34,.10),A_,'alu' if style!='line' else 'lea',.04)
    lathe([(0,-.1),(.30,-.1),(.55,.12),(.74,.28),(.74,.46),(.62,.56),(0,.62)],S,cd,'lea',64)
# ---- car body, metres * K, front towards +x
if PART=='car':
    K=3.5
    def cage(rings,m,sub=3,cap=True):
        n=len(rings[0]); vs=[V(p)*K for g in rings for p in g]; fs=[]
        for i in range(len(rings)-1):
            for j in range(n): fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        if cap: fs+=[tuple(range(n))[::-1],tuple(range((len(rings)-1)*n,len(rings)*n))]
        me=bpy.data.meshes.new('c'); me.from_pydata(vs,[],fs); me.update()
        import bmesh
        bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        o=bpy.data.objects.new('c',me); sc.collection.objects.link(o); me.materials.append(M[m])
        q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=sub
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return o
    def ring(x,w,zb,zt):
        h=[(w*.80,zb),(w*.98,zb+.05),(w,zb+.30*(zt-zb)),(w,zb+.62*(zt-zb)),(w*.97,zt-.05),(w*.84,zt),(w*.40,zt+.025)]
        return [(x,y,z) for y,z in h]+[(x,-y,z) for y,z in h[::-1]]
    st=[(2.30,.62,.32,.60),(2.27,.74,.25,.66),(2.12,.84,.20,.72),(1.6,.89,.18,.82),(1.0,.90,.18,.91),(.2,.90,.18,.93),(-.9,.90,.18,.95),
        (-1.6,.89,.18,.98),(-2.05,.85,.22,.99),(-2.24,.78,.28,.94),(-2.28,.66,.36,.86)]
    bo=cage([ring(*q) for q in st],'paint')
    for x in(1.36,-1.34):
        for s in(-1,1):
            c=cyl(V((x,s*.66,.33))*K,V((x,s*1.2,.33))*K,.375*K,'blk'); c.hide_render=True; c.hide_viewport=False
            q=bo.modifiers.new('b','BOOLEAN'); q.object=c; q.operation='DIFFERENCE'; q.solver='EXACT'
            p=V((x,s*.70,.33))*K; ax=V((0,s,0))
            lathe([(.20*K,-.10*K),(.30*K,-.10*K),(.33*K,-.07*K),(.33*K,.14*K),(.30*K,.17*K),(.20*K,.17*K)],p,ax,'rub',96,True)
            lathe([(0,.12*K),(.05*K,.12*K),(.07*K,.09*K),(.18*K,.13*K),(.205*K,.15*K),(.205*K,.0)],p,ax,'alu',64)
            for i in range(5):
                a=2*math.pi*i/5; F=frame(p,ax)@Matrix.Rotation(a,4,'Z'); cube((.125*K,0,.125*K),(.14*K,.045*K,.03*K),F,'steel',.03)
    def green(x0,x1,w0,w1,z,r=.16):
        o=[]
        for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1)):
            x=x1 if sx>0 else x0; w=w1 if sx>0 else w0
            q=[(x,sy*(w-r),z),(x-sx*r,sy*w,z)]; o+=q if sx*sy>0 else q[::-1]
        return o
    gl=cage([green(-1.80,1.10,.78,.82,.88),green(-1.74,1.02,.77,.81,.94),green(-1.36,.64,.68,.71,1.18),green(-1.02,.26,.60,.62,1.37),
             green(-.97,.19,.55,.57,1.425),green(-.70,-.05,.35,.36,1.45)],'glass',6)
    bpy.context.view_layer.update()   # bake the subdivision, then paint roof and pillars
    me=bpy.data.meshes.new_from_object(gl.evaluated_get(bpy.context.evaluated_depsgraph_get())); gl.modifiers.clear(); gl.data=me
    me.materials.clear(); me.materials.append(M['glass']); me.materials.append(M['paint'])
    for f in me.polygons:
        x,y,z=f.center/K; ang=math.degrees(math.atan2(abs(f.normal.y),abs(f.normal.x)))
        if z>1.375 or z<.965 or 28<ang<66 or (ang>=66 and abs(x+.42)<.035): f.material_index=1
    for s in(-1,1):
        cube((2.20,s*.60,.62),(.16,.26,.09),Matrix.Diagonal((K,K,K,1)),'alu',.03)
        cube((-2.22,s*.60,.84),(.12,.26,.09),Matrix.Diagonal((K,K,K,1)),'bar',.03)
        cube((.80,s*.86,.96),(.10,.26,.11),Matrix.Diagonal((K,K,K,1)),'paint',.03)
# ---- camera
ev=lambda k,d: eval(os.environ.get(k,d))
ctr=V(ev('CTR','(0,-2.6,1.6)')); view=ev('VIEW','(.6,-1,.5)'); OS=ev('OS','17.5')
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
d=V(view).normalized(); 
cam.location=ctr+d*42; cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
cam.data.lens=85
if style!='real': cam.data.type='ORTHO'; cam.data.ortho_scale=OS
else: cam.data.sensor_width=36; cam.data.lens=36*42/OS
# auto fit
bpy.context.view_layer.update()
Mi=cam.rotation_euler.to_matrix().transposed(); P=[]
for o in sc.objects:
    if o.type in('MESH','CURVE') and not o.hide_render: P+=[Mi@((o.matrix_world@V(c))-ctr) for c in o.bound_box]
x0,x1=min(p.x for p in P),max(p.x for p in P); y0,y1=min(p.y for p in P),max(p.y for p in P)
OS=max(x1-x0,(y1-y0)*W/H)*ev('MARG','1.02')
cam.location=ctr+d*42+Mi.transposed()@V(((x0+x1)/2,(y0+y1)/2,0))
if style!='real': cam.data.ortho_scale=OS
else: cam.data.lens=36*42/OS
bpy.context.view_layer.update()
# ---- light, floor
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True
bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground')
bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value={'real':1.0,'cad':.62,'line':1}[style]
def area(p,size,e):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; o=bpy.data.objects.new('a',l); sc.collection.objects.link(o)
    o.location=p; o.rotation_euler=(V((0,-2,1))-V(p)).to_track_quat('-Z','Y').to_euler()
if style!='line':
    area((-12,-14,18),14,4200); area((16,-10,10),10,1800); area((4,14,14),12,2200)
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,0 if PART=='car' else -2.96)); bpy.context.object.is_shadow_catcher=True
    if os.environ.get('ALPHA'): bpy.data.objects.remove(bpy.context.object)
r=sc.render; r.engine='CYCLES'; r.film_transparent=True; r.resolution_x=W; r.resolution_y=H
cy=sc.cycles; cy.samples=spp; cy.use_denoising=True; cy.max_bounces=6; cy.device='CPU'
sc.view_settings.view_transform='AgX' if style=='real' else 'Standard'
if style!='real' and not os.environ.get('NOFS'):
    r.use_freestyle=True; vl=bpy.context.view_layer; vl.use_freestyle=True; fs=vl.freestyle_settings; fs.crease_angle=math.radians(140)
    ls=fs.linesets[0] if fs.linesets else fs.linesets.new('l')
    ls.select_silhouette=ls.select_border=ls.select_crease=True
    if ls.linestyle is None: ls.linestyle=bpy.data.linestyles.new('s')
    ls.linestyle.thickness=(1.5 if style=='cad' else 2.2)*W/1400; ls.linestyle.color=(.03,.04,.06)
r.filepath=out; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
bpy.ops.render.render(write_still=True)
if style!='line':   # fade the floor shadow before the picture edge
    import numpy as np
    im=bpy.data.images.load(os.path.abspath(out)); a=np.empty(W*H*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(H,W,4)
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); f=np.clip(np.minimum(np.minimum(xx,W-1-xx)/(W*.16),np.minimum(yy,H-1-yy)/(H*.12)),0,1)
    al=a[...,3]; a[...,3]=np.where(al<.98,al*f*f*(3-2*f)*.8,al)
    a[...,3]*=float(os.environ.get('ALPHA','1'))   # ghosted picture to draw on
    im.pixels.foreach_set(a.ravel()); im.filepath_raw=os.path.abspath(out); im.file_format='PNG'; im.save()
pts={}
if PART in ('all','column'):
    pts=dict(volang=S+upn*1.95+cd*.45,cot=C(4.2),dongco=wm+X*2.6,hop=G,trung=(A+B)/2,rack=V((1.0,ry,rz)),banh=V((-WX,0,0)),banhP=V((WX,0,0)),
             thanh=C(3.7),tren=C(5.2),duoi=C(2.75),truc=C(.7))
print('PTS',json.dumps({k:[round(q,4) for q in world_to_camera_view(sc,cam,V(v))[:2]] for k,v in pts.items()}))
# assets/he_thong_lai_3D.png : VIEW="(.58,.8,.46)" MARG=1.0 ... cad out.png 1500 1140 12
# assets/cot_lai_3D.png      : PART=column VIEW="(1,.55,.35)" MARG=1.05 ... cad out.png 1000 1000 12
# assets/banh_xe_3D.png      : PART=tyre VIEW="(-1,-.6,.35)" MARG=1.15 ... cad out.png 560 560 12
# assets/than_xe_3D.png      : PART=car VIEW="(.75,-1,.6)" MARG=1.12 ... cad out.png 960 600 12
# assets/than_xe_tren.png    : PART=car VIEW="(0,.0001,1)" MARG=1.02 ALPHA=.4 ... cad out.png 1300 600 12
