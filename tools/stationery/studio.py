# Stationery photo studio. Units are centimetres.
import bpy, bmesh, math, random, sys, os
import numpy as np
from mathutils import Vector, Matrix, noise
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art')+'/'
def lin(h):
    h=h.lstrip('#'); return tuple(((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in(0,2,4)))+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.transparent_max_bounces=12; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
def img(p,data=True):
    i=bpy.data.images.load(A+p,check_existing=True)
    if data:i.colorspace_settings.name='Non-Color'
    return i
class M:
    """tiny node helper"""
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']
    def n(s,ty,**k):
        x=s.t.nodes.new(ty); ins=k.pop('i',{})
        for a,v in k.items(): setattr(x,a,v)
        for a,v in ins.items(): s.set(x.inputs[a],v)
        return x
    def set(s,inp,v):
        if hasattr(v,'is_output'): s.t.links.new(v,inp)
        elif hasattr(v,'outputs'): s.t.links.new(v.outputs[0],inp)
        else: inp.default_value=v
    def math(s,op,a,b=0.,clamp=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=clamp); s.set(x.inputs[0],a); s.set(x.inputs[1],b); return x.outputs[0]
    def mix(s,f,a,b):
        x=s.n('ShaderNodeMix',data_type='RGBA'); s.set(x.inputs[0],f); s.set(x.inputs[6],a); s.set(x.inputs[7],b); return x.outputs[2]
    def tex(s,p,uv,ext='CLIP'):
        x=s.n('ShaderNodeTexImage',extension=ext,interpolation='Cubic'); x.image=img(p); s.t.links.new(uv,x.inputs[0]); return x.outputs[0]
    def noise(s,co,scale,detail=4,rough=.6): 
        x=s.n('ShaderNodeTexNoise',i={'Scale':scale,'Detail':detail,'Roughness':rough}); s.t.links.new(co,x.inputs['Vector']); return x.outputs[0]
    def bump(s,h,dist,prev=None,strength=1.):
        x=s.n('ShaderNodeBump',i={'Strength':strength,'Distance':dist}); s.set(x.inputs['Height'],h)
        if prev:s.t.links.new(prev,x.inputs['Normal'])
        return x.outputs[0]
    def p(s,**k):
        names={'color':'Base Color','rough':'Roughness','metal':'Metallic','normal':'Normal','sheen':'Sheen Weight','sss':'Subsurface Weight','trans':'Transmission Weight','spec':'Specular IOR Level','alpha':'Alpha','coat':'Coat Weight','coatr':'Coat Roughness','aniso':'Anisotropic','ior':'IOR','sheenr':'Sheen Roughness'}
        for a,v in k.items(): s.set(s.b.inputs[names[a]],v)
        return s.m
def paper(color,art=None,ink='#22201e',foil='#c9a873',size=(12.7,17.8),tex='cotton',relief=None,rdist=.05,edge=None,edgew=.35,pattern=None,patcol=None,patscale=1.,press=.012,round_top=False):
    """color stock + art masks (ink, foil, blind relief). UV is 0-1 over size."""
    m=M('paper'); uv=m.n('ShaderNodeTexCoord').outputs['UV']; ob=m.n('ShaderNodeTexCoord').outputs['Object']
    col=lin(color); fib=m.noise(ob,14,6,.7); big=m.noise(ob,.35,2)
    dark=tuple(c*.9 for c in col[:3])+(1,)
    c=m.mix(m.math('MULTIPLY',fib,.5),col,dark)
    if tex=='linen':
        w1=m.n('ShaderNodeTexWave',i={'Scale':5.2,'Distortion':1.2,'Detail':2,'Detail Scale':.6}); w2=m.n('ShaderNodeTexWave',bands_direction='Y',i={'Scale':5.2,'Distortion':1.2,'Detail':2,'Detail Scale':.6})
        for w in(w1,w2): m.t.links.new(ob,w.inputs[0])
        g=m.math('ADD',w1.outputs[1],w2.outputs[1]); nrm=m.bump(g,.0035)
    elif tex=='cotton': nrm=m.bump(m.noise(ob,9,5,.62),.022)
    elif tex=='felt':
        v=m.n('ShaderNodeMapping',i={'Scale':(1,.35,1)}); m.t.links.new(ob,v.inputs[0]); nrm=m.bump(m.noise(v.outputs[0],8,4,.6),.03)
    else: nrm=m.bump(m.noise(ob,16,4),.006)
    nrm=m.bump(big,.12,nrm)
    if pattern:
        mp=m.n('ShaderNodeMapping',i={'Scale':(patscale,)*3}); m.t.links.new(ob,mp.inputs[0]); q=m.tex(pattern,mp.outputs[0],'REPEAT'); c=m.mix(q,c,lin(patcol))
    if edge:
        s=m.n('ShaderNodeSeparateXYZ'); m.t.links.new(uv,s.inputs[0])
        dx=m.math('MULTIPLY',m.math('MINIMUM',s.outputs[0],m.math('SUBTRACT',1.,s.outputs[0])),size[0]); dy=m.math('MULTIPLY',m.math('MINIMUM',s.outputs[1],m.math('SUBTRACT',1.,s.outputs[1])),size[1])
        c=m.mix(m.math('LESS_THAN',m.math('MINIMUM',dx,dy),edgew),c,lin(edge))
    rough=.88; metal=0.
    if relief: nrm=m.bump(m.tex(relief,uv),rdist,nrm)
    if art and os.path.exists(A+art+'_rel.png'): nrm=m.bump(m.tex(art+'_rel.png',uv),.09,nrm)
    if art and os.path.exists(A+art+'_ink.png'):
        k=m.tex(art+'_ink.png',uv); c=m.mix(k,c,lin(ink)); nrm=m.bump(k,-press,nrm) if press else nrm
    if art and os.path.exists(A+art+'_foil.png'):
        f=m.tex(art+'_foil.png',uv); c=m.mix(f,c,lin(foil)); metal=f; rough=m.math('SUBTRACT',.88,m.math('MULTIPLY',f,.56)); nrm=m.bump(f,-press,nrm)
    return m.p(color=c,rough=rough,metal=metal,normal=nrm,spec=.3)
def vellum():
    m=M('vellum'); ob=m.n('ShaderNodeTexCoord').outputs['Object']; m.p(color=(.93,.92,.89,1),rough=.5,spec=.4,normal=m.bump(m.noise(ob,.5,3),.15))
    tr=m.n('ShaderNodeBsdfTransparent',i={'Color':(.97,.965,.95,1)}); tl=m.n('ShaderNodeBsdfTranslucent',i={'Color':(.9,.89,.86,1)}); a=m.n('ShaderNodeMixShader',i={'Fac':.4}); b=m.n('ShaderNodeMixShader',i={'Fac':.52})
    L=m.t.links; L.new(m.b.outputs[0],a.inputs[1]);L.new(tl.outputs[0],a.inputs[2]);L.new(a.outputs[0],b.inputs[1]);L.new(tr.outputs[0],b.inputs[2]);L.new(b.outputs[0],m.t.nodes['Material Output'].inputs[0]); return m.m
def simple(color,rough=.5,metal=0,sheen=0,sss=0,coat=0,trans=0,bump=None,ior=1.45):
    m=M('s'); 
    if bump: ob=m.n('ShaderNodeTexCoord').outputs['Object']; m.p(normal=m.bump(m.noise(ob,bump[0],5),bump[1]))
    m.p(color=lin(color) if isinstance(color,str) else color,rough=rough,metal=metal,sheen=sheen,sss=sss,coat=coat,trans=trans,ior=ior)
    if sss: m.b.inputs['Subsurface Radius'].default_value=(.12,.06,.04); m.b.inputs['Subsurface Scale'].default_value=1
    return m.m
def silk(color,satin=False,thin=.25):
    m=M('silk'); uv=m.n('ShaderNodeTexCoord').outputs['UV']; mp=m.n('ShaderNodeMapping',i={'Scale':(1,1,1)}); m.t.links.new(uv,mp.inputs[0])
    w=m.n('ShaderNodeTexWave',bands_direction='X',i={'Scale':9,'Distortion':.6}); w2=m.n('ShaderNodeTexWave',bands_direction='Y',i={'Scale':9,'Distortion':.6})
    m.t.links.new(uv,w.inputs[0]);m.t.links.new(uv,w2.inputs[0]); nrm=m.bump(m.math('ADD',w.outputs[1],w2.outputs[1]),.0016 if satin else .006)
    m.p(color=lin(color),rough=.4 if satin else .8,normal=nrm,sheen=.35 if satin else .5,sheenr=.4,spec=.45 if satin else .12)
    if not satin:
        tl=m.n('ShaderNodeBsdfTranslucent',i={'Color':lin(color)}); a=m.n('ShaderNodeMixShader',i={'Fac':thin}); m.t.links.new(m.b.outputs[0],a.inputs[1]);m.t.links.new(tl.outputs[0],a.inputs[2]);m.t.links.new(a.outputs[0],m.t.nodes['Material Output'].inputs[0])
    return m.m
def surface(kind,color,color2=None):
    m=M(kind); ob=m.n('ShaderNodeTexCoord').outputs['Object']; c=lin(color); d=lin(color2) if color2 else tuple(x*.72 for x in c[:3])+(1,)
    if kind=='linen':
        w1=m.n('ShaderNodeTexWave',i={'Scale':4.6,'Distortion':1.6,'Detail':3,'Detail Scale':.5}); w2=m.n('ShaderNodeTexWave',bands_direction='Y',i={'Scale':4.6,'Distortion':1.6,'Detail':3,'Detail Scale':.5})
        for w in(w1,w2): m.t.links.new(ob,w.inputs[0])
        g=m.math('MULTIPLY',m.math('ADD',w1.outputs[1],w2.outputs[1]),.5); return m.p(color=m.mix(g,d,c),rough=.95,sheen=.3,normal=m.bump(g,.02),spec=.1)
    if kind=='stone':
        n1=m.noise(ob,.12,8,.68); st=m.n('ShaderNodeMapping',i={'Scale':(.05,.35,1),'Rotation':(0,0,.5)}); m.t.links.new(ob,st.inputs[0]); n2=m.noise(st.outputs[0],1.4,7,.6)
        r=m.n('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; m.set(r.inputs[0],m.math('ADD',m.math('MULTIPLY',n1,.5),m.math('MULTIPLY',n2,.5)))
        pit=m.n('ShaderNodeValToRGB'); pit.color_ramp.elements[0].position=.29; pit.color_ramp.elements[1].position=.36; m.set(pit.inputs[0],m.noise(st.outputs[0],5,6,.7))
        cc=m.mix(r.outputs[0],d,c); cc=m.mix(pit.outputs[0],tuple(x*.55 for x in d[:3])+(1,),cc); return m.p(color=cc,rough=.6,normal=m.bump(pit.outputs[0],.06,m.bump(n1,.05)),spec=.35)
    if kind=='wood':
        mp=m.n('ShaderNodeMapping',i={'Scale':(1.1,.045,1)}); m.t.links.new(ob,mp.inputs[0]); g=m.noise(mp.outputs[0],2.2,9,.66); r=m.n('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.68; m.set(r.inputs[0],g)
        return m.p(color=m.mix(r.outputs[0],d,c),rough=m.math('ADD',.34,m.math('MULTIPLY',g,.25)),normal=m.bump(g,.05),spec=.4)
    g=m.noise(ob,.25,8,.65); return m.p(color=m.mix(m.math('MULTIPLY',g,.7),c,d),rough=.9,normal=m.bump(m.noise(ob,1.2,8,.7),.07),spec=.15)   # plaster
# ---------- geometry
def obj(me,mat,name='o'):
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); me.materials.append(mat); return o
def place(o,x=0,y=0,z=0,rot=0,rx=0,ry=0): o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y'); return o
def rect(w,h,r=.03,deckle=0,seed=1,n=6):
    pts=[]
    if deckle:
        rng=random.Random(seed); P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
        for a in range(4):
            p,q=P[a],P[(a+1)%4]; L=math.dist(p,q); k=int(L/.07); nx,ny=(q[1]-p[1])/L,-(q[0]-p[0])/L
            for i in range(k):
                t=i/k; s=t*L; e=min(1,s/.2,(L-s)/.2); o=deckle*e*(noise.noise((s*1.1+a*31,seed*3.1,0))*1.0+noise.noise((s*4.5+a*17,seed,5))*.7+noise.noise((s*13+a*7,seed,9))*.35)-deckle*.6
                pts.append((p[0]+(q[0]-p[0])*t+nx*o,p[1]+(q[1]-p[1])*t+ny*o))
        return pts
    for cx,cy,a0 in((w/2-r,-h/2+r,-90),(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180)):
        for i in range(n+1): a=math.radians(a0+90*i/n); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return pts
def ticket(w,h,r=1.1):
    pts=[]
    for cx,cy,a0 in((w/2,-h/2,180),(w/2,h/2,270),(-w/2,h/2,0),(-w/2,-h/2,90)):
        for i in range(17): a=math.radians(a0-90*i/16); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return pts
def arch(w,h,n=64):
    r=w/2; return [(-r,-h/2),(r,-h/2)]+[(r*math.cos(math.pi*i/n),h/2-r+r*math.sin(math.pi*i/n)) for i in range(n+1)]
def sheet(pts,mat,th=.05,uv=None,bev=.012,name='sheet'):
    """flat die-cut sheet, bottom at z=0"""
    bm=bmesh.new(); vs=[bm.verts.new((x,y,0)) for x,y in pts]; f=bm.faces.new(vs); f.normal_update()
    if f.normal.z<0: f.normal_flip()
    r=bmesh.ops.extrude_face_region(bm,geom=[f]); up=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.translate(bm,verts=up,vec=(0,0,th))
    if bev:
        ed=[e for e in bm.edges if all(v.co.z>th*.5 for v in e.verts)]; bmesh.ops.bevel(bm,geom=ed,offset=min(bev,th*.4),segments=2,affect='EDGES')
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; x0,x1,y0,y1=uv or(min(xs),max(xs),min(ys),max(ys)); l=bm.loops.layers.uv.new('UVMap')
    for fc in bm.faces:
        for lp in fc.loops: lp[l].uv=((lp.vert.co.x-x0)/(x1-x0),(lp.vert.co.y-y0)/(y1-y0))
    bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4])
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return obj(me,mat,name)
def grid(P,mat,th=0,name='grid',smooth=True,uv=None):
    """P: array [i][j]=(x,y,z)"""
    n,k=P.shape[:2]; v=P.reshape(-1,3); I=np.arange(n*k).reshape(n,k); f=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],f.tolist()); l=me.uv_layers.new(name='UVMap')
    U=np.stack(np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,k),indexing='ij'),-1).reshape(-1,2) if uv is None else uv.reshape(-1,2)
    l.data.foreach_set('uv',U[f.reshape(-1)].reshape(-1).astype(np.float32)); 
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    o=obj(me,mat,name)
    if th: s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; s.offset=0
    return o
def bendcard(w,h,mat,curl=.25,th=.05,sag=.0,name='card'):
    x=np.linspace(-w/2,w/2,30); y=np.linspace(-h/2,h/2,40); X,Y=np.meshgrid(x,y,indexing='ij'); Z=curl*(X/(w/2))**2+sag*(Y/(h/2))**2+th/2
    return grid(np.stack([X,Y,Z],-1),mat,th,name)
def envelope(w,h,mat,liner,flap=None,seed=0,front=True,back=True,flapmat=True):
    """back of an envelope lying face down. flap: None, 'open' or 'closed'. returns empty parent"""
    e=bpy.data.objects.new('env',None); bpy.context.collection.objects.link(e); out=[]
    fh=h*.62
    def flappts(s=1.,in_=0.):
        W=w/2-in_; tip=fh-in_*1.6; r=.9
        pts=[(-W,0),(W,0)]
        a=Vector((W,0)); t=Vector((0,-tip)); b=Vector((-W,0)); d1=(a-t).normalized(); d2=(b-t).normalized(); p1=t+d1*r*1.7; p2=t+d2*r*1.7
        q=[]; 
        a2=a+(t-a).normalized()*.5
        pts=[(-W+.06,0),(W-.06,0)]+[(a2.x,a2.y)]
        for i in range(13): k=i/12; v=p1*(1-k)**2+t*2*k*(1-k)+p2*k*k; pts.append((v.x,v.y))
        pts.append((-a2.x,a2.y)); return [(x,y*s) for x,y in pts]
    if back: out.append(sheet(rect(w,h,.25),mat if flap=='closed' else liner,.03)); 
    if front:
        for sg in(-1,1):   # side folds
            P=[(sg*w/2,-h/2),(sg*w/2,h/2)]; tip=Vector((sg*w*.03,-h*.0)); a=Vector((sg*w/2,h/2)); b=Vector((sg*w/2,-h/2))
            pts=[(b.x,b.y),(a.x,a.y-.12)]; p1=tip+(a-tip).normalized()*.6; p2=tip+(b-tip).normalized()*1.4
            for i in range(11): k=i/10; v=p1*(1-k)**2+tip*2*k*(1-k)+p2*k*k; pts.append((v.x,v.y))
            if sg>0: pts=pts
            o=sheet(pts,mat,.035); o.location.z=.045; out.append(o)
        tip=Vector((0,h*.08)); a=Vector((w/2,-h/2)); b=Vector((-w/2,-h/2)); p1=tip+(a-tip).normalized()*1.5; p2=tip+(b-tip).normalized()*1.5; pts=[(b.x+.05,b.y),(a.x-.05,a.y)]
        for i in range(13): k=i/12; v=p1*(1-k)**2+tip*2*k*(1-k)+p2*k*k; pts.append((v.x,v.y))
        o=sheet(pts,mat,.035); o.location.z=.09; out.append(o)
    if flap=='closed': o=sheet(flappts(),mat,.04); o.location=(0,h/2,.135); out.append(o)
    if flap=='open':
        o=sheet(flappts(-1),mat,.03); o.location=(0,h/2,.0); out.append(o)
        o=sheet(flappts(-1,.55),liner,.012); o.location=(0,h/2-.02,.031); out.append(o)
    for o in out: o.parent=e
    return e
def seal(color,art='sealOR_rel.png',R=1.35,seed=1,metal=False,gold=None,sprig=False):
    from PIL import Image
    from scipy.ndimage import gaussian_filter,map_coordinates
    im=np.asarray(Image.open(A+art)).astype(np.float32); im=im[...,0] if im.ndim==3 else im; im/=im.max(); im=gaussian_filter(im,3.2 if not sprig else 2)
    nr,na=230,560; t=np.linspace(0,1,nr); a=np.linspace(0,2*np.pi,na); T,An=np.meshgrid(t,a,indexing='ij')
    ed=np.array([noise.noise((math.cos(q)*1.5+seed*7,math.sin(q)*1.5,seed))*.16+noise.noise((math.cos(q)*3.4+seed*3,math.sin(q)*3.4,seed+4))*.07 for q in a])
    r=T*R*(1+ed[None]*T**3)
    inner=.71; u=T
    rim=np.where(u<inner,0,np.sin(np.clip((u-inner)/(1-inner),0,1)**.62*np.pi)**.62)
    step=1/(1+np.exp(-(u-inner)*90))
    z=.13+rim*.17*step*(1+ed[None]*1.2)
    x=r*np.cos(An); y=r*np.sin(An); k=.5/(inner*R*(1.02)); px=np.clip((.5+x*k)*im.shape[1],0,im.shape[1]-1); py=np.clip((.5-y*k)*im.shape[0],0,im.shape[0]-1)
    z+=map_coordinates(im,[py,px],order=1)*(u<inner*.97)*.1
    ring=np.exp(-((u-inner*.93)/.012)**2)*.035; z+=ring
    z=np.where(u>=.995,-.02,z); z*=np.where(u>.93,np.sqrt(np.clip(1-((u-.93)/.07)**2,0,1)),1)
    ob_m=M('wax'); oc=ob_m.n('ShaderNodeTexCoord').outputs['Object']; nn=ob_m.bump(ob_m.noise(oc,1.6,3),.025)
    if metal: ob_m.p(color=lin(color),metal=.75,rough=.36,normal=nn)
    else: ob_m.p(color=lin(color),rough=.36,sss=.12,coat=.18,coatr=.25,normal=nn); ob_m.b.inputs['Subsurface Radius'].default_value=(.1,.04,.03); ob_m.b.inputs['Subsurface Scale'].default_value=1
    return grid(np.stack([x,y,z],-1),ob_m.m,name='seal')
def ribbon(path,width,mat,roll=None,wr=.05,fold=2.,seed=0,zoff=.02,fray=True,pinch=None,n=420,k=44):
    """silk along a spline of (x,y,z). roll(s): lean of the cross-section in radians. pinch(s)-> 0..1 gathers the width"""
    P=np.array(path,float); 
    from scipy.interpolate import CubicSpline
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; cs=CubicSpline(d,P); s=np.linspace(0,d[-1],n); C=cs(s); T=cs(s,1); T/=np.linalg.norm(T,axis=1)[:,None]
    side=np.stack([-T[:,1],T[:,0],0*T[:,0]],1); side/=np.linalg.norm(side,axis=1)[:,None]; up=np.cross(T,side); up*=np.sign(up[:,2:3]+1e-9)
    v=np.linspace(-1,1,k); out=np.zeros((n,k,3)); rng=random.Random(seed)
    for i in range(n):
        g=pinch(s[i]/d[-1]) if pinch else 0; hw=width/2*(1-g*.72); ro=roll(s[i]/d[-1]) if roll else 0
        for j in range(k):
            q=v[j]; e=1.
            jit=(noise.noise((s[i]*5,seed+q*2,3))*.035+noise.noise((s[i]*17,seed,7))*.02)*(abs(q)>.9)
            a=q*hw+jit; amp=wr*(1+g*5.5)
            z=amp*(math.cos((q*fold*(1+g*.6)+.7*noise.noise((s[i]*.35,seed,1)))*math.pi)+.8*noise.noise((s[i]*.7,q*1.6,seed+2)))
            out[i,j]=C[i]+side[i]*(a*math.cos(ro)-z*math.sin(ro)*.5)+up[i]*(z*abs(math.cos(ro))+a*math.sin(ro))
    if roll or True:
        lo=out[...,2].min(1); base=C[:,2]; lift=np.maximum(0,base+zoff-lo); 
        from scipy.ndimage import gaussian_filter1d,maximum_filter1d
        lift=gaussian_filter1d(maximum_filter1d(lift,15),7); out[...,2]+=lift[:,None]
    L=d[-1]; uv=np.stack(np.meshgrid(np.linspace(0,L,n),np.linspace(0,width,k),indexing='ij'),-1)
    o=grid(out,mat,.012,'ribbon',uv=uv)
    if fray:   # loose threads along both raw edges and the ends
        cu=bpy.data.curves.new('fray','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0055; cu.bevel_resolution=0; cu.materials.append(mat)
        def th(p,dr,l):
            sp=cu.splines.new('POLY'); sp.points.add(3); w=Vector((rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-.2,.5)))*l*.35
            for m_ in range(4): f=m_/3; q=Vector(p)+Vector(dr)*l*f+w*f*f; sp.points[m_].co=(q.x,q.y,max(q.z,.01),1)
        for i in range(0,n):
            for j,jj in((0,1),(k-1,k-2)):
                for _ in range(5):
                    dr=out[i,j]-out[i,jj]; dr/=np.linalg.norm(dr)+1e-9; dr+=T[i]*rng.uniform(-.9,.9); f=rng.random(); a=out[i,j]*(1-f)+out[min(n-1,i+1),j]*f; th(a,dr,rng.uniform(.04,.17))
        for i,ii in((0,1),(n-1,n-2)):
            for j in range(k):
                for _ in range(5): dr=out[i,j]-out[ii,j]; dr/=np.linalg.norm(dr)+1e-9; th(out[i,j],dr,rng.uniform(.1,.4))
        co=bpy.data.objects.new('fray',cu); bpy.context.collection.objects.link(co); co.parent=o
    return o
def tube(path,r,mat,cyc=False,taper=None):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.resolution_u=10; sp=cu.splines.new('NURBS'); sp.points.add(len(path)-1); sp.use_endpoint_u=True; sp.order_u=4; sp.use_cyclic_u=cyc
    for i,p in enumerate(path): sp.points[i].co=(*p,1); sp.points[i].radius=taper(i/(len(path)-1)) if taper else 1
    cu.materials.append(mat); o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); return o
def lathe(prof,mat,n=128,name='lathe'):
    P=np.array(prof,float); from scipy.interpolate import PchipInterpolator
    a=np.linspace(0,2*np.pi,n); G=np.stack([P[:,None,0]*np.cos(a),P[:,None,0]*np.sin(a),np.repeat(P[:,None,1],n,1)],-1); o=grid(G,mat,name=name); 
    s=o.modifiers.new('s','SUBSURF'); s.levels=1; s.render_levels=2; return o
def bow(mat,w=.55,size=1.,tails=((-3.2,-6.5),(2.2,-7.2)),z=.1,seed=1):
    """small satin bow: two loops, a knot and two tails. origin at the knot"""
    e=bpy.data.objects.new('bow',None); bpy.context.collection.objects.link(e); L=[]
    for sg in(-1,1):
        p=[(0,0,z+.12),(sg*1.1*size,.75*size,z+.55),(sg*2.5*size,1.0*size,z+.75),(sg*3.0*size,.35*size,z+.5),(sg*2.2*size,-.15*size,z+.22),(sg*1.0*size,-.05*size,z+.15),(0,0,z+.1)]
        L.append(ribbon(p,w,mat,roll=lambda s,sg=sg:sg*(.25+1.15*math.sin(math.pi*min(1,max(0,s)))**1.2),wr=.012,fold=.6,fray=False,n=160,k=14,pinch=lambda s:.75*max(0,1-min(s,1-s)*7),zoff=-9))
    for i,(tx,ty) in enumerate(tails):
        p=[(0,0,z+.1),(tx*.22,ty*.12,z+.2),(tx*.75,ty*.42,z+.03),(tx*.72,ty*.72,z+.12),(tx,ty,z+.02)]
        L.append(ribbon(p,w,mat,roll=lambda s,i=i:.5*math.sin(s*5+i*2),wr=.012,fold=.6,fray=False,n=170,k=14,seed=seed+i,pinch=lambda s:.75*max(0,1-s*8),zoff=.01))
    L.append(ribbon([(-.12*size,.42*size,z+.05),(0,.27*size,z+.34),(.02,0,z+.42),(0,-.27*size,z+.34),(.06*size,-.42*size,z+.05)],w*.85,mat,wr=.015,fold=1,fray=False,n=60,k=14,zoff=-9))
    for o in L:o.parent=e
    return e
def gyp(x,y,ang,L,seed=1,flower='#efe6d2',stem='#8d7f5c',z=.4,size=1.):
    """dried gypsophila"""
    rng=random.Random(seed); sm=simple(stem,.8); fm=simple(flower,.8,sheen=.3); fl=[]
    def br(p,a,l,r,d):
        pts=[p];x,y,z0=p;aa=a
        for i in range(5): aa+=rng.uniform(-.13,.13); x+=math.cos(aa)*l/5; y+=math.sin(aa)*l/5; z0=max(.12,z0+rng.uniform(-.1,.16)*size); pts.append((x,y,z0))
        tube(pts,r,sm,taper=lambda t:1-.5*t)
        if d==0: fl.append(pts[-1]); return
        for i in range(2,6): 
            for sg in(-1,1):
                if rng.random()<.92: br(pts[i],aa+sg*rng.uniform(.3,.85),l*rng.uniform(.32,.55),r*.6,d-1)
    br((x,y,z),ang,L,.035*size,2)
    bm=bmesh.new()
    for p in fl:
        for i in range(15):
            v=Vector((rng.gauss(0,1),rng.gauss(0,1),abs(rng.gauss(0,1)))).normalized()*.15*size
            g=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.1*size*rng.uniform(.7,1.2)); bmesh.ops.transform(bm,matrix=Matrix.Translation(Vector(p)+v)@Matrix.Rotation(rng.random()*6,4,v)@Matrix.Diagonal((1,1,.55,1)),verts=g['verts'])
    me=bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); return obj(me,fm)
def leafsprig(x,y,ang,L,mat,seed=1,lw=1.5,ll=2.3,z=.5,n=9,stem='#5d5a43'):
    rng=random.Random(seed); pts=[];a=ang
    for i in range(n+2): pts.append((x,y,z+.3*math.sin(i*.6))); a+=rng.uniform(-.1,.12); x+=math.cos(a)*L/n; y+=math.sin(a)*L/n
    tube(pts,.07,simple(stem,.7),taper=lambda t:1-.6*t)
    for i in range(1,n+1):
        for sg in(-1,1):
            k=1-.5*i/n; aa=ang+sg*rng.uniform(.7,1.2); u=np.linspace(0,1,14); v=np.linspace(-1,1,9); U,V=np.meshgrid(u,v,indexing='ij'); hw=np.sin(np.pi*U**.75)**.7*lw/2*k; X=U*ll*k; Y=V*hw; Z=.22*np.abs(V)*hw+rng.uniform(-.1,.45)*U*U*ll*.5
            c,s=math.cos(aa),math.sin(aa); grid(np.stack([pts[i][0]+X*c-Y*s,pts[i][1]+X*s+Y*c,np.maximum(pts[i][2]+Z,.06)],-1),mat,.02)
# ---------- light and camera
def light(sun=4.2,ang=(52,-38),color=(1,.93,.83),soft=1.2,fill=.55,fillc=(.86,.9,1),gobo=None,gz=60,seed=3):
    s=bpy.context.scene; s.world.node_tree.nodes['Background'].inputs[0].default_value=(*fillc,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=fill
    l=bpy.data.lights.new('sun','SUN'); l.energy=sun; l.color=color; l.angle=math.radians(soft); o=bpy.data.objects.new('sun',l); bpy.context.collection.objects.link(o); el,az=math.radians(ang[0]),math.radians(ang[1])
    d=Vector((math.cos(el)*math.sin(az),math.cos(el)*math.cos(az),math.sin(el))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    if gobo:
        m=simple('#000000',1); c=d*(gz/d.z); q=d.to_track_quat('Z','Y').to_matrix().to_4x4()
        def slab(x,y,w,h,r=0):
            o=sheet(rect(w,h),m,.1,bev=0); o.matrix_world=Matrix.Translation(c)@q@Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(r),4,'Z'); o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
        if 'window' in gobo:
            for i in range(-4,5): slab(i*gobo.get('gap',13)+gobo.get('dx',0),0,gobo.get('bar',1.6),200,gobo.get('rot',0))
            for i in range(-3,4): slab(0,i*24+gobo.get('dy',0),200,1.4,gobo.get('rot',0))
        for (x,y,w,h,r) in gobo.get('slabs',[]): slab(x,y,w,h,r)
        if 'leaves' in gobo:
            rng=random.Random(seed); bm=bmesh.new()
            for (bx,by,ba,bl) in gobo['leaves']:
                x,y,a=bx,by,ba
                for i in range(26):
                    x+=math.cos(a)*bl/26;y+=math.sin(a)*bl/26;a+=rng.uniform(-.1,.1);aa=a+rng.choice((-1,1))*rng.uniform(.5,1.2);l=rng.uniform(2.2,4.5);w=l*.22;c_,s_=math.cos(aa),math.sin(aa)
                    bm.faces.new([bm.verts.new((x+u*l*c_-v*w*s_,y+u*l*s_+v*w*c_,0)) for u,v in((0,0),(.3,.9),(.65,.8),(1,0),(.65,-.8),(.3,-.9))])
            me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();o=obj(me,m);o.matrix_world=Matrix.Translation(c)@q;o.visible_camera=False;o.visible_diffuse=False;o.visible_glossy=False
def softbox(x,y,z,size,power,color=(1,.96,.9),target=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.size=size;l.color=color;o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector((x,y,z))-Vector(target)).to_track_quat('Z','Y').to_euler();return o
def cam(loc,target=(0,0,0),lens=85,ortho=None,roll=0,f=None,focus=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);bpy.context.scene.camera=o;c.clip_end=2000
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    c.lens=lens;o.location=loc;q=(Vector(loc)-Vector(target)).to_track_quat('Z','Y');o.rotation_euler=(q.to_matrix().to_4x4()@Matrix.Rotation(math.radians(roll),4,'Z')).to_euler()
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(loc)-Vector(focus or target)).length
def ground(mat,size=140,wr=0,seed=0,z=0):
    if not wr:return sheet(rect(size,size),mat,.01,bev=0)
    n=260;x=np.linspace(-size/2,size/2,n);X,Y=np.meshgrid(x,x,indexing='ij');Z=np.array([noise.fractal((a*.045+seed,b*.028+a*.02,seed),1,2,4) for a,b in zip(X.ravel(),Y.ravel())]).reshape(n,n);Z=-np.abs(Z)*wr
    return grid(np.stack([X,Y,Z],-1),mat)
def shoot(name,w,h,samples=128,exposure=0,transparent=False,scale=None):
    s=bpy.context.scene; dr=os.environ.get('DRAFT'); k=(float(dr) if dr else 1)*100
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=int(k);s.cycles.samples=24 if dr else samples;s.view_settings.exposure=exposure;s.render.film_transparent=transparent
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB';s.render.filepath=os.path.join(os.path.dirname(A[:-1]),'out',name+'.png');bpy.ops.render.render(write_still=True)
