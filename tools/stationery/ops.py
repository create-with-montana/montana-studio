import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from studio import *
from scenes import candle,glass
S={}
def scene(f): S[f.__name__]=f; return f
def leather(c): 
    m=M('leather'); ob=m.n('ShaderNodeTexCoord').outputs['Object']; v=m.n('ShaderNodeTexVoronoi',i={'Scale':7}); m.t.links.new(ob,v.inputs['Vector']); return m.p(color=lin(c),rough=.5,spec=.4,normal=m.bump(v.outputs[0],.012,m.bump(m.noise(ob,1.2,4),.03)))
def pages(): 
    m=M('pg'); ob=m.n('ShaderNodeTexCoord').outputs['Object']; mp=m.n('ShaderNodeMapping',i={'Scale':(.2,.2,30)}); m.t.links.new(ob,mp.inputs[0]); n=m.noise(mp.outputs[0],1,3); return m.p(color=m.mix(n,lin('#e9dfca'),lin('#c9bb9f')),rough=.9)
def par(o,x,y,z,rot,rx=0): 
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e)
    for i in o:i.parent=e
    return place(e,x,y,z,rot,rx)
def book(w,h,t,c,x,y,z,rot,band=None,foil=None):
    L=leather(c); a=sheet(rect(w,h,.35),L,.18,bev=.06); b=sheet(rect(w-.5,h-.5,.1),pages(),t-.36,bev=0); b.location=(.12,0,.18); d=sheet(rect(w,h,.35),L,.18,bev=.06); d.location.z=t-.18
    sp=sheet(rect(.5,h,.05),L,t,bev=.12); sp.location.x=-w/2+.2; o=[a,b,d,sp]
    if band: k=sheet(rect(.55,h+.06,.02),silk(band,satin=True),t+.08,bev=.02); k.location=(w/2-1.8,0,-.03); o.append(k)
    if foil:
        g=simple(foil,.28,1)
        for q in(.9,1.5): # two fine tooled frames on the cover
            for rw,rh,rx,ry in((w-2*q,.13,0,h/2-q),(w-2*q,.13,0,-h/2+q),(.13,h-2*q,w/2-q,0),(.13,h-2*q,-w/2+q,0)):
                k=sheet(rect(rw,rh,.01),g,.03,bev=0); k.location=(rx,ry,t+.01); o.append(k)
        for yy in np.linspace(-h*.3,h*.3,5): k=sheet(rect(.5,.3,.05),g,.03,bev=0); k.location=(-w/2+2.6,yy,t+.01); o.append(k)
    return par(o,x,y,z,rot)
BR=lambda:simple('#c8b796',.3,1)
def pen(x,y,z,rot,c='#1d1b1a',L=13.5):
    a=lathe([(0,0),(.12,.05),(.34,1.6),(.48,2.2),(.5,L*.55)],simple(c,.18,coat=.6),48); b=lathe([(.53,L*.55),(.54,L*.57),(.52,L*.58),(.5,L*.96),(.3,L),(0,L)],simple(c,.18,coat=.6),48); r=lathe([(.5,L*.54),(.57,L*.545),(.57,L*.575),(.5,L*.58)],BR(),48); cl=tube([(.55,0,L*.62),(.68,0,L*.7),(.66,0,L*.95),(.3,0,L*.985)],.07,BR())
    e=bpy.data.objects.new('e',None); bpy.context.collection.objects.link(e)
    for o in(a,b,r,cl): o.parent=e
    e.matrix_world=Matrix.Translation((x,y,z+.55))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(90),4,'Y'); return e
def cup(x,y,z=0,c='#e6ded0',rot=30,s=1.,full=True):
    m=simple(c,.3,coat=.3,bump=(1.5,.02)); o=[lathe([(0,.35),(2.6,.35),(3.4,.55),(6.3,1.1),(6.9,1.35),(6.95,1.22),(6.3,.85),(3.2,.12),(2.4,0),(0,0)],m)]
    o.append(lathe([(0,.62),(1.9,.62),(2.05,.45),(2.3,.5),(2.5,.9),(3.5,2.4),(3.95,4.4),(4.1,6.2),(4.02,6.28),(3.92,6.2),(3.75,4.4),(3.25,2.6),(2.2,1.2),(0,1.1)],m))
    if full:o.append(lathe([(0,5.15),(3.5,5.15),(3.84,5.18)],simple('#2a140a',.08,coat=.5)))
    o.append(tube([(3.7,0,5.2),(5.2,0,5.5),(6.0,0,4.2),(5.2,0,2.7),(3.4,0,2.6)],.36,m)); r=par(o,x,y,z,rot); r.scale=(s,)*3; return r
def spec(x,y,z,rot):
    m=simple('#2a1c12',.2,coat=.5); g=M('g'); g.p(color=(1,1,1,1),rough=0,trans=1,ior=1.05); o=[]
    for sg in(-1,1):
        P=[(sg*3.3+2.55*math.cos(a),0,2.3+2.15*math.sin(a)) for a in np.linspace(0,2*math.pi,25)[:-1]]; o.append(tube(P,.17,m,cyc=True)); o.append(tube([(sg*5.8,0,3.0),(sg*6.5,-.4,3.0),(sg*6.5,-6,2.9),(sg*6.3,-11,2.4),(sg*6.0,-13.5,.8)],.15,m))
    o.append(tube([(-.85,0,2.9),(0,0,3.3),(.85,0,2.9)],.16,m)); return par(o,x,y,z,rot)
def key(x,y,z,rot,s=1.):
    b=BR(); o=[tube([(1.35*math.cos(a)*(1+.18*math.cos(3*a)),1.35*math.sin(a)*(1+.18*math.cos(3*a)),.2) for a in np.linspace(0,2*math.pi,37)[:-1]],.2,b,cyc=True)]
    sh=lathe([(0,0),(.3,0),(.42,.15),(.3,.35),(.26,.6),(.24,5.6),(.32,5.8),(.2,6.2),(0,6.25)],b,40); sh.matrix_world=Matrix.Translation((1.4,0,.3))@Matrix.Rotation(math.pi/2,4,'Y'); o.append(sh)
    for px,l in((5.6,1.5),(6.35,1.15),(7.0,1.5)): k=sheet(rect(.42,l,.04),b,.3,bev=.05); k.location=(px,-l/2,.16); o.append(k)
    r=par(o,x,y,z,rot); r.scale=(s,)*3; return r
def crumple(x,y,r,seed):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=r)
    for v in bm.verts: n=v.co.normalized(); v.co=n*r*(.72+.62*abs(noise.noise(n*1.5+Vector((seed,0,0))))+.2*abs(noise.noise(n*3+Vector((seed,3,0)))))
    me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free(); return place(obj(me,paper('#efe8da',tex='smooth')),x,y,r*.8,seed*40)
def vase(x,y,z=0,h=15,c='#cfc3b0',seed=1,br=5):
    place(lathe([(0,0),(3.4,0),(5.4,2.6),(5.9,5.4),(4.9,9),(2.3,11.4),(1.9,12.6),(2.4,13.6),(2.2,13.7),(1.6,12.6),(1.9,11.3),(0,10)],simple(c,.75,bump=(.9,.12))),x,y,z)
    rng=random.Random(seed); lm=simple('#5f6a4d',.55); st=simple('#5b4a34',.8)
    for b in range(br):
        az=b*2*math.pi/br+rng.uniform(-.4,.4); lean=rng.uniform(.25,.75); P=[];L=h*rng.uniform(1.1,1.7)
        for i in range(12): t=i/11; P.append(Vector((x+math.cos(az)*lean*L*t*t*.9,y+math.sin(az)*lean*L*t*t*.9,z+11+L*t*(1-.25*lean*t))))
        tube(P,.13,st,taper=lambda t:1-.6*t)
        for i in range(2,12):
            for sg in(-1,1):
                d=(P[i]-P[i-1]).normalized(); sd=d.cross(Vector((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1)))).normalized(); a=(d*.75+sd*sg).normalized(); w=a.cross(d).normalized(); ll=rng.uniform(3,4.6)*(1-.03*i); u=np.linspace(0,1,10); v=np.linspace(-1,1,5); G=np.zeros((10,5,3)); nn=a.cross(w)
                for p_,uu in enumerate(u):
                    for q_,vv in enumerate(v): hw=math.sin(math.pi*uu**.8)*.55; G[p_,q_]=P[i]+a*uu*ll+w*vv*hw+nn*(-.5*uu*uu+.15*vv*vv)
                grid(G,lm,.02)
def doc(n,x,y,z,rot,c='#f2ecdf',w=21,h=27.3,curl=.3,rx=0): return place(bendcard(w,h,paper(c,n,ink='#4a443e',size=(w,h),tex='smooth',press=0),curl,.03,curl*.6),x,y,z,rot,rx)
def desk(mess):
    reset(); ground(surface('wood','#6a5240','#3a291d'),size=260); pad=sheet(rect(62,42,1.2),leather('#2a2420'),.35,bev=.08); place(pad,0,-3,0)
    cam((4,-68,66),(4,3.5,2),lens=42,f=7,focus=(2,-4,1))
    if mess:
        rng=random.Random(5); names=['docA','docB','docC','docD']
        for i,(x,y,r) in enumerate([(-30,14,24),(-22,-12,-17),(-9,9,38),(5,-15,-29),(15,10,13),(28,-10,-41),(34,16,19),(-38,-4,-52),(-2,-3,-9),(20,-22,33),(40,0,8),(8,24,-20),(-14,27,12),(26,30,-33),(-40,30,30),(-27,-27,40)]): doc(names[i%4],x,y,.5+i*.22,r,['#f2ecdf','#ece2cf','#f5f0e6'][i%3],curl=rng.uniform(.3,1.5))
        for i,(x,y,r) in enumerate([(-15,-19,2.6),(24,2,3),(-33,-17,2.4),(12,17,2.8),(43,-14,2.5)]): crumple(x,y,r,i+2)
        cup(-33,6,4,'#d9cfbf',200); cup(31,22,4.4,'#4a4038',20,full=False); 
        G='#c9a35c'
        for i,(c,bx,by,r) in enumerate([('#2c3a30',-19,-1,14),('#5f2016',-13.6,-2.4,3),('#75502f',-8.6,-.6,11),('#4a1a14',-3.4,-2.6,-2),('#23201d',1.6,-.8,8),('#6a2519',7.2,-2.6,-5)]): book(13,19,1.7,c,bx,by,3.6+i*1.72,r,None,G)
        book(15,21,2.2,'#5a3a26',27,-7,4.2,-37,'#2a1a12'); pen(-9,-19,4.5,33); pen(33,5,4.6,-25,'#5a4632'); spec(-2,16,4.4,-165)
        for i,(x,y,r) in enumerate([(3,2,14),(-25,18,-20),(19,-14,30)]): place(sheet(rect(7.6,7.6,.02),paper('#d9c48e',tex='smooth'),.03),x,y,4.6+.1*i,r)
        light(2.0,(40,-55),fill=.75,color=(1,.93,.84),fillc=(.86,.88,.92),gobo={'window':1,'gap':46,'bar':14,'dx':6}); shoot('desk-before',2400,1500,48,exposure=-.35)
    else:
        for i in range(7): doc('docA',-19.5+.05*i,-2,.4+i*.06,1.5+.2*(i%3),curl=.03)
        place(sheet(rect(23,29.6,.3),paper('#b7ac9b',tex='felt'),.12),-19.5,-2,.9,1.5)
        ribbon([(-31.3,-7.2,.7),(-31,-7.2,1.14),(-19.5,-6.9,1.16),(-8,-6.6,1.14),(-7.7,-6.6,.7)],1.8,silk('#4a3329',thin=.2),wr=.03,fray=False,seed=2,zoff=-9); place(seal('#7b5a3a','sealMT_rel.png',1.9,3,metal=True),-19.5,-6.9,1.4,8) if 0 else place(bow(silk('#4a3329',satin=True),1.5,1.7,tails=((-5.5,-6),(5,-7))),-19.5,-6.9,1.0,4)
        book(16,23,2.6,'#54291d',9,-3,.35,-4,'#b7a079'); pen(20.5,-12,.35,88); cup(30,6,0,'#e6ded0',-40); spec(6,-1,2.95,195) if 0 else None
        book(22,29,3,'#cfc3b0',-46,20,0,8); book(20,26,2.6,'#3a322b',-46,20,3,3); book(17,23,2.2,'#7a5a45',-45,20,5.6,-6)
        vase(-20,31,0,20,'#d8ccb8',4,6); spec(33,-19,0,-158); candle(24,34,15); 
        place(sheet(rect(9,5.4,.05),paper('#f2ecdf',tex='felt'),.08),42,18,0,-12)
        light(5.4,(27,-58),fill=.38,color=(1,.83,.63),fillc=(1,.93,.86),gobo={'window':1,'gap':46,'bar':5,'dx':10,'rot':3,'leaves':[(-48,40,-.4,60)]}); shoot('desk-after',2400,1500,72,exposure=.45)
@scene
def before(): desk(True)
@scene
def after(): desk(False)
@scene
def estate():
    reset(); ground(surface('stone','#d2c4b0','#a8947b'),size=220); st=simple('#efe7da',.85,bump=(3,.03))
    doc('plan',-6,2,.05,9,w=44,h=57,curl=.15,c='#f3ecdd'); doc('plan',30,14,.02,-14,w=40,h=52,curl=.1,c='#e4d8c4')
    def bx(x,y,z,w,d,h): b=sheet(rect(w,d,.02),st,h,bev=.04); b.location=(x,y,z); return b
    def win(x,y,z,w,h,ax): b=sheet(rect(w,.12,.01) if ax=='y' else rect(.12,w,.01),simple('#4a4138',.4),h,bev=0); b.location=(x,y,z); return b
    H=[bx(0,0,0,30,22,.8),bx(-3.5,1.5,.8,16,13,7.5),bx(-3.5,1.5,8.3,17.2,14.2,.6),bx(8,-1,.8,9,11,4.4),bx(8,-1,5.2,10,12,.5),bx(-5,2.6,8.9,8,8,4.2),bx(-5,2.6,13.1,9,9,.5),bx(11.6,-6.6,.8,.5,.5,4.4),bx(3.2,-6.6,.8,.5,.5,4.4),bx(-3.5,-6.6,.8,4,1.2,.5)]
    for wx in(-9.4,-6.2,1.6): H.append(win(wx,-5.05,3,1.7,4,'y'))
    H.append(win(-3.0,-5.05,1.0,2.2,5.4,'y')); 
    for wx in(-7,-3.4): H.append(win(wx,-1.45,9.9,1.9,2.4,'y'))
    for wx in(5.8,8,10.2): H.append(win(wx,-6.55,2.0,1.5,2.7,'y'))
    par(H,0,8,.4,-16)
    for x,y,s in((-19,16,1.),(-16,-2,.7),(19,1,.8),(15,20,1.1)):
        rng=random.Random(int(x*7)); tube([(x,y,.3),(x,y,5*s)],.18,simple('#7a6650',.8)); bm=bmesh.new()
        for i in range(260): v=Vector((rng.gauss(0,1),rng.gauss(0,1),rng.gauss(0,1))).normalized()*rng.random()**.4*2.9*s; g=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.33*s*rng.uniform(.6,1.2)); bmesh.ops.translate(bm,verts=g['verts'],vec=v+Vector((x,y,7*s)))
        me=bpy.data.meshes.new('t');bm.to_mesh(me);bm.free();obj(me,simple('#8b8663',.9))
    key(-27,-17,.3,24,1.5); ribbon([(-28.6,-17.6,.4),(-32,-16.5,.6),(-37,-19.5,.35),(-41,-16,.3),(-47,-20,.3)],1.5,silk('#54291d',thin=.2),roll=lambda s:.7*math.sin(s*9),wr=.04,seed=3); pen(12,-23,.2,12,L=16)
    book(18,25,2.4,'#54291d',34,-15,.2,-22,'#b7a079')
    light(5.2,(26,-62),fill=.4,color=(1,.84,.65),fillc=(1,.94,.88),gobo={'window':1,'gap':60,'bar':5,'dx':22,'rot':4,'leaves':[(-60,20,-.2,55)]})
    cam((6,-74,46),(1,3,4.5),lens=50,f=5.6,focus=(0,2,5)); shoot('estate',2400,1500,64,exposure=.4)
@scene
def assistant():
    reset(); ground(surface('linen','#cdbfa9','#a6947b'),size=220,wr=.5,seed=5)
    for sg,n in((-1,'planL'),(1,'planR')):
        for k in range(5):
            w,h=24,31; x=np.linspace(0,1,40); y=np.linspace(-h/2,h/2,24); X,Y=np.meshgrid(x,y,indexing='ij'); Z=.5+k*.2+1.15*np.sin(np.pi*np.clip(X*1.15,0,1)**.55)*(.55+.09*k)-.0*X; P=np.stack([sg*X*(w-k*.12),Y,Z],-1)
            uv=np.stack([X if sg>0 else 1-X,(Y+h/2)/h],-1); m=paper('#f3ecde',n if k==4 else None,ink='#4a3f36',size=(w,h),tex='smooth',press=0); o=grid(P,m,.03,uv=uv); place(o,0,1,0.3,5)
    place(sheet(rect(50,33,.6),leather('#54291d'),.35,bev=.1),0,1,.05,5)
    ribbon([(0,17,1.6),(.6,8,1.75),(-.4,-4,1.75),(.4,-13,1.75),(1.5,-16.5,1.2),(3,-22,.3),(2,-27,.3)],1.1,silk('#7a5a45',thin=.2),wr=.02,seed=4,fray=False)
    pen(9,-9,2.0,62); cup(37,10,0,'#4a4038',-30); spec(-33,-14,.1,-155)
    ph=sheet(rect(7.4,15.2,1.1),simple('#141312',.12,coat=.8),.8,bev=.12); place(ph,36,-13,.2,-14); 
    vase(-34,24,0,20,'#d8ccb8',9,6); book(17,23,2.4,'#cfc3b0',34,34,0,10); candle(8,33,14)
    light(5.2,(27,-56),fill=.42,color=(1,.85,.67),fillc=(1,.94,.88),gobo={'window':1,'gap':52,'bar':5,'dx':12,'rot':4,'leaves':[(-50,30,-.4,50)]})
    cam((5,-70,54),(2,3,1),lens=48,f=5.6,focus=(0,-4,2)); shoot('assistant',2400,1500,64,exposure=.35)
@scene
def stairs():
    # seen straight on: four limestone blocks, 24 units wide each, climbing left to right
    reset(); W=24; Hs=[16,24.5,33,41.5]; wall=grid(np.array([[(x,30,z) for z in(-5,95)] for x in(-60,160)],float),surface('plaster','#a3968a','#8d8074')); wall.rotation_euler=(0,0,0)
    fl=ground(surface('plaster','#cbbfae','#a89a86'),size=400,z=0)
    for i,h in enumerate(Hs):
        m=surface('plaster',['#ded5c6','#d9cfbf','#ddd3c3','#d7ccbb'][i],'#c2b6a4'); b=sheet(rect(W-.06,26,.1),m,h,bev=.25); b.location=(W*i+W/2,13,0)
    cup(12,12,Hs[0],'#efe6d8',-25,1.15)
    y=11; 
    for k,(c,L,yy,zz) in enumerate((('#efe6d5',19,y,1.35),('#e0d2ba',18,y+2.7,1.35),('#efe6d5',17,y+1.35,3.6))):
        o=lathe([(1.0,0),(1.3,0),(1.3,L),(1.0,L)],paper(c,tex='smooth'),64); o.matrix_world=Matrix.Translation((W*1.5-L/2,yy,Hs[1]+zz))@Matrix.Rotation(math.pi/2,4,'Y')
    book(17,20,2.7,'#54291d',W*2.5,12,Hs[2],4); book(16,19,2.4,'#cfc3b0',W*2.5+.4,12,Hs[2]+2.7,-3); book(14,18,2.2,'#3a322b',W*2.5-.3,12,Hs[2]+5.1,6); key(W*2.5-4,9,Hs[2]+7.4,-12,1.1)
    vase(W*3.5,13,Hs[3],19,'#8a6a55',4,7)
    light(5.2,(30,-140),fill=.55,color=(1,.91,.79),fillc=(1,.95,.9),gobo={'window':1,'gap':44,'bar':5,'dx':8,'rot':12,'leaves':[(-50,10,.2,60)]},gz=90)
    cam((48,-400,37),(48,0,37),ortho=96); shoot('stairs',2400,1850,64,exposure=.1)
if __name__=='__main__':
    for n in sys.argv[1:]: S[n]()
