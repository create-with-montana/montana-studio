import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from studio import *
S={}
def scene(f): S[f.__name__]=f; return f
IV='#f4ebda'
@scene
def ivory():
    reset(); ground(surface('linen','#cfc4b2','#a99a86'),wr=.5,seed=2)
    e=envelope(18.6,13.2,paper('#d9cdb9',tex='smooth'),paper('#efe7d8',tex='smooth',pattern='liner_leaf_l.png',patcol='#5f553f',patscale=.13),'open'); place(e,3.2,4.6,.1,17)
    place(sheet(rect(10.5,15,.03,.07,5),paper(IV,'ivoryDet',size=(10.5,15),press=.014),.06),7.1,-5.2,.35,8,0,1.2)
    c=sheet(rect(12.7,17.8,.03,.08,2),paper(IV,'ivory',relief='olive_h.png',rdist=.075,press=.016),.1); place(c,-1.8,-1.2,.55,-6,0,-.6)
    si=silk('#b9a98f'); ribbon([(-15,9,.1),(-11.5,6,.1),(-10.4,1,.1),(-12,-4,.1),(-10,-9,.1),(-11.5,-15,.1)],2.6,si,roll=lambda s:.75*math.sin(s*9+.6),wr=.09,seed=3)
    place(seal('#a08a66','sealOR_rel.png',1.5,3,metal=True),-6.2,-13.6,.1,14); gyp(13.5,14,-2.2,11,4)
    light(5,(33,-52),fill=.55,color=(1,.9,.76),gobo={'window':1,'leaves':[(-24,17,-.35,30)],'gap':19,'dx':7,'rot':8})
    cam((0,-9,78),(0,-.6,0),lens=88,roll=0); shoot('ivory',1600,2000,exposure=.45)

@scene
def oxblood():
    reset(); ground(surface('plaster','#d8cab6','#bda98f'))
    ox='#38100f'
    e=envelope(19.2,13.8,paper(ox,tex='smooth'),paper('#eadfce',tex='smooth',pattern='liner_rose_l.png',patcol='#6b2a2c',patscale=.12),'open'); place(e,-3.4,5.2,.05,-13)
    c=sheet(ticket(13,18,.95),paper(ox,'ox',foil='#d9b98c',size=(13,18),relief='rose_h.png',rdist=.16),.11); place(c,1.4,-1.6,.6,4,0,.5)
    r=ribbon([(17,9,.1),(12.4,5.5,.1),(11.4,-1,.1),(12.8,-8,.1),(9,-13.5,.1),(2,-15.6,.1),(-3,-20,.1)],2.9,silk('#54191c',thin=.35),roll=lambda s:.95*math.sin(s*13+.4),wr=.1,seed=8)
    place(seal('#b7a079','sprig_h.png',1.45,6,metal=True,sprig=True),-8.8,-10.4,.05,-20)
    gyp(-17,-14,1.15,13,11,flower='#8c4a44',stem='#6b4a3a',size=1.1)
    br=simple('#c8b796',.36,1); place(lathe([(0,.0),(3.6,.0),(3.7,.25),(3.2,.5),(2.2,.62),(1.0,.8),(.7,1.3),(.62,2.6),(1.0,3.0),(1.05,4.6),(.8,4.7),(.75,3.2),(0,3.1)],br),-10.5,14.2,0)
    light(5.4,(31,48),fill=.38,color=(1,.86,.7),fillc=(.95,.9,.9),gobo={'window':1,'gap':17,'dx':4,'rot':-9,'leaves':[(24,18,3.6,26)]})
    cam((0,-10,78),(0,-.8,0),lens=86); shoot('oxblood',1600,2000,exposure=.45)
@scene
def forest():
    reset(); ground(surface('linen','#ddd3c3','#b9ab97'),wr=.8,seed=9)
    g='#1a2a22'
    e=envelope(20,14.2,paper(g,tex='smooth'),paper('#e6dcc9',tex='smooth',pattern='liner_leaf_l.png',patcol='#3f5546',patscale=.12),'closed'); place(e,3.4,7.6,.05,-19)
    place(seal('#b7a079','sprig_h.png',1.4,2,metal=True,sprig=True),4.35,4.6,.32,-14)
    c=sheet(arch(12.6,18.9),paper(g,'green',foil='#cfae78',size=(12.6,18.9),relief='fern_h.png',rdist=.075),.11); place(c,-2.1,-2.2,.75,5,0,-.6)
    place(sheet(rect(7,17,.03,.05,3),paper('#efe8d9','greenDate',ink='#22352b',size=(7,17)),.07),9.0,-7.2,.42,-7)
    r=ribbon([(-17,-4,.1),(-12.6,-7.5,.1),(-10,-12,.1),(-5,-13.4,.1),(-1,-17.5,.1),(3,-21,.1)],2.7,silk('#4b5f4e',thin=.35),roll=lambda s:.9*math.sin(s*10+1),wr=.1,seed=5)
    leafsprig(-16,3,1.05,13,simple('#66745f',.6,bump=(1.5,.03)),3); gyp(15,-1,1.9,10,5)
    light(5,(35,-50),fill=.5,color=(1,.9,.76),gobo={'leaves':[(-26,16,-.4,34),(-8,24,-1.2,20),(16,-18,2.4,20)],'window':1,'gap':24,'dx':3,'rot':6})
    cam((0,-10,80),(0,-1,0),lens=88); shoot('forest',1600,2000,exposure=.5)
@scene
def onyx():
    reset(); ground(surface('plaster','#cfc7ba','#b3a99a'),wr=0)
    k='#191817'; P='#efe9dd'
    place(sheet(rect(10.5,15,.05),paper(P,'onyxDay',size=(10.5,15),edge=k,edgew=.28),.12),7.8,4.4,.1,11)
    place(sheet(rect(15,10.5,.05),paper(P,'onyxR',size=(15,10.5),edge=k,edgew=.28),.12),5.2,-11.5,.1,-5)
    e=envelope(18.8,13.4,paper(k,tex='smooth'),paper(P,tex='smooth'),'closed'); place(e,-9,9.4,.02,9)
    c=sheet(rect(12.7,17.8,.05),paper(P,'onyx',size=(12.7,17.8),edge=k,edgew=.3),.16); place(c,-3.4,-1.4,.42,-5,0,-.5)
    b=bow(silk('#141313',satin=True),.62,1.0,tails=((-5.2,-3.2),(4.6,-4.4))); place(b,-7.4,-14.0,.05,8)
    light(5,(33,-46),fill=.5,color=(1,.93,.84),gobo={'window':1,'gap':15,'dx':2,'rot':14})
    cam((0,-8,80),(0,-.6,0),lens=86); shoot('onyx',1600,2000,exposure=.4)
def plate(x,y,c='#ddd5c7',R=13.5):
    m=simple(c,.32,coat=.25,bump=(1.2,.03)); place(lathe([(0,.55),(R*.62,.55),(R*.68,.75),(R*.75,1.25),(R*.96,1.85),(R,1.95),(R*.995,1.8),(R*.74,1.0),(R*.62,.2),(R*.5,0),(0,0)],m,160),x,y)
def glass(x,y,s=1.):
    g=M('g'); g.p(color=(1,.985,.96,1),rough=0,trans=1,ior=1.45); t=.07
    out=[(0,0),(3.5,.02),(3.6,.1),(2,.28),(.5,.7),(.36,1.6),(.34,8),(.6,9),(2.6,10.4),(3.9,12.6),(4.1,15),(3.7,18.4),(3.62,18.45),(3.55,18.4),(3.98,15),(3.78,12.7),(2.5,10.6),(.3,9.4),(0,9.35)]
    place(lathe([(a*s,b*s) for a,b in out],g.m,96),x,y)
def candle(x,y,h=20,c='#e9e0cf'):
    br=simple('#c8b796',.36,1); place(lathe([(0,0),(3.4,0),(3.5,.25),(3.0,.5),(1.4,.7),(.6,1.2),(.5,5),(.9,5.5),(1.35,5.8),(1.35,7.2),(1.2,7.25),(1.15,6),(0,5.9)],br),x,y); place(lathe([(0,6),(1.08,6),(1.02,6+h),(.8,6.25+h),(0,6.2+h)],simple(c,.45,sss=.3)),x,y)
def fold(x,y,z,w,h,rot,color,seed=1):
    m=surface('linen',color)
    for i in range(3):
        X,Y=np.meshgrid(np.linspace(-w/2,w/2,40),np.linspace(-h/2,h/2,70),indexing='ij'); Z=.22+i*.38+np.array([noise.noise((a*.25,b*.16,seed+i)) for a,b in zip(X.ravel(),Y.ravel())]).reshape(X.shape)*.28-.3*np.clip(np.abs(X)/(w/2)-.86,0,1)/.14
        o=grid(np.stack([X+i*.12,Y+i*.1,Z],-1),m,.2); place(o,x,y,z,rot)
@scene
def table():
    reset(); ground(surface('linen','#cbbfad','#a59681'),wr=.5,seed=12,size=170)
    plate(-1,0,'#e4ddcf',14.5); plate(-1,0,'#d6ccbb',0.1) if 0 else None
    fold(-1.4,-.5,1.2,11.6,27,3,'#6d4a42',4)
    c=bendcard(9.4,21.5,paper('#f0eadd','oxMenu',ink='#38100f',size=(9.4,21.5),tex='felt',edge=None),.12,.07); place(c,-1.2,.2,2.75,3)
    ribbon([(-5.52,-8.35,2.72),(-5.45,-8.35,2.95),(-4.6,-8.32,3.02),(-.8,-8.1,3.03),(3.1,-7.9,3.02),(3.9,-7.86,2.95),(3.98,-7.86,2.72)],1.5,silk('#54191c',thin=.3),wr=.025,seed=4,pinch=lambda s:.45*math.exp(-((s-.5)/.1)**2),zoff=-9,fray=False); place(seal('#5a1a1c','sealMT_rel.png',1.35,4),-.75,-8.1,3.28,6)
    n=paper('#38100f','oxName',foil='#d9b98c',size=(10,4.7)); place(sheet(rect(10,4.7,.05),n,.09),-1.2,17.2,2.0,-4,52); place(sheet(rect(10,4.7,.05),paper('#38100f'),.09),-1.0,20.3,2.0,-4,-52)
    t=paper('#461514','oxTab',foil='#d9b98c',size=(10.5,15.2)); place(sheet(rect(10.5,15.2,.05),t,.12),20,13,7.6,-24,66); br=simple('#c8b796',.36,1); place(lathe([(0,0),(3,0),(3.1,.35),(2.6,.6),(0,.62)],br),20.2,13.2)
    glass(15.5,24); candle(-15,26,17); candle(-21.5,21,12)
    si=simple('#cabb9c',.33,1)
    def strip(x,f,y0,L):
        P=np.zeros((60,9,3))
        for i in range(60):
            s=i/59; hw=f(s)
            for j in range(9): q=(j-4)/4; P[i,j]=(x+q*hw,y0+s*L,.3+.3*math.sin(s*3.1)+.12*(1-q*q))
        grid(P,si,.13)
    for x in(-18.4,-21.4):
        strip(x,lambda s:.36-.2*min(1,s*1.4)+(.95*math.sin(min(1,(s-.72)/.28)*1.57)**1.3 if s>.72 else 0),-11,15)
        for q in(-.96,-.32,.32,.96): tube([(x+q,3.7,.42),(x+q*1.02,5.5,.5),(x+q*.98,8.2,.62),(x+q*.95,9.6,.85)],.17,si,taper=lambda t:1-.45*t)
    strip(16.8,lambda s:.36-.12*min(1,s*2) if s<.42 else .28+.62*math.sin(min(1,(1-s)/.5)*1.57)**.6*min(1,(s-.42)/.05),-11,21)
    gyp(-24,4,1.2,15,6,size=1.2); leafsprig(-9,25.5,.02,18,simple('#6a735c',.6),5,1.7,2.6)
    light(5.2,(30,-56),fill=.42,fillc=(1,.96,.9),color=(1,.86,.7),gobo={'window':1,'gap':26,'dx':-3,'rot':5,'leaves':[(-30,26,-.5,36)]})
    softbox(10,-60,50,30,16000); cam((.6,-52,66),(.4,4.2,1),lens=53,f=4.5,focus=(-1,0,3)); shoot('table',2200,1500,exposure=.4)
@scene
def macro():
    reset(); ground(surface('plaster','#8c7a66','#6f5e4c'),size=120)
    e=envelope(19.2,13.8,paper('#efe8da',tex='cotton'),paper(IV),'closed'); place(e,0,0,.05,-14)
    si=silk('#c2b59f',thin=.3)
    r=ribbon([(-11.5,2.2,.35),(-6,.9,.36),(0,-.75,.36),(6,-2.2,.36),(11.4,-3.6,.35)],2.7,si,wr=.05,seed=6,fold=2.4,pinch=lambda s:.72*math.exp(-((s-.5)/.13)**2),zoff=.02)
    r2=ribbon([(.3,-.6,.35),(1.7,-3,.5),(1.2,-6,.45),(3,-9.4,.3),(3.4,-13,.1)],2.3,si,roll=lambda s:.5*math.sin(s*8),wr=.05,seed=7,pinch=lambda s:.7*max(0,1-s*4))
    place(seal('#571a1b','sealMT_rel.png',1.55,5),0.1,-.75,1.0,-12,3)
    gyp(-1.6,-2.5,1.9,6.2,14,z=.75,size=.8)
    softbox(-24,18,17,6,15000,(1,.86,.7)); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.8,.87,1,1); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5
    cam((3,-19,17),(.2,-.7,.6),lens=70,f=2.4,focus=(0,-1,.9)); shoot('macro',1600,2000,exposure=.2)

@scene
def dusk():
    reset(); ground(surface('plaster','#dcd5ca','#c4bbad')); du='#83898d'
    e=envelope(18.8,13.4,paper(du,tex='smooth'),paper(IV),'closed'); place(e,4.2,6.4,.03,-22); place(seal('#c9ccd0','sprig_h.png',1.35,8,metal=True,sprig=True),5.0,3.6,.28,-22)
    place(sheet(rect(12.7,17.8,.03,.07,8),paper(IV,'duskDate',ink='#3c4a57',size=(12.7,17.8)),.1),-1.6,-2.2,.55,7)
    si=silk('#a0a5a8',thin=.35)
    ribbon([(-7.72,-2.95,.5),(-7.6,-2.94,.76),(-6.6,-2.8,.8),(-1.8,-2.2,.86),(3.4,-1.6,.88),(4.78,-1.44,.86),(4.9,-1.42,.5)],2.3,si,wr=.035,fray=False,seed=3,fold=2.4,pinch=lambda s:.72*math.exp(-((s-.42)/.12)**2),zoff=.01)
    ribbon([(-2.2,-2.3,.85),(-4.2,-4.6,.95),(-6.6,-6.8,.8),(-7.6,-11,.45),(-10.6,-14,.1)],2.2,si,roll=lambda s:.6*math.sin(s*7),wr=.06,seed=9,pinch=lambda s:.72*max(0,1-s*5))
    ribbon([(-2.0,-2.3,.85),(.6,-3.7,1.0),(4.4,-4.4,.9),(7.4,-7.0,.4),(11.4,-7.6,.1)],2.2,si,roll=lambda s:.6*math.sin(s*6+2),wr=.06,seed=12,pinch=lambda s:.72*max(0,1-s*5))
    place(seal('#a9b0b6','sprig_h.png',1.4,4,metal=True,sprig=True),-2.1,-2.25,1.7,8)
    gyp(14,-15,2.2,12,21)
    light(5,(33,-50),fill=.55,color=(1,.91,.79),gobo={'window':1,'gap':20,'dx':6,'rot':5,'leaves':[(-24,-2,.3,28)]})
    cam((0,-9,78),(0,-1.4,0),lens=88); shoot('dusk',1600,2000,exposure=.4)
@scene
def rosewood():
    reset(); ground(surface('linen','#d9cbbd','#b7a493'),wr=.6,seed=31); ro='#96756b'
    c=sheet(rect(18.6,13.2,.1),paper(ro,'roseEnv',ink='#f4e8da',size=(18.6,13.2),tex='smooth'),.12); place(c,-1.6,5.8,.12,-7)
    st=paper('#f1e6d5',None,size=(2.6,3.2)); pts=[]
    for a,(p,q) in enumerate([((-1.3,-1.6),(1.3,-1.6)),((1.3,-1.6),(1.3,1.6)),((1.3,1.6),(-1.3,1.6)),((-1.3,1.6),(-1.3,-1.6))]):
        L=math.dist(p,q); k=int(L/.26)
        for i in range(k*8): t=i/(k*8); o=-.055*abs(math.sin(t*k*math.pi)); nx,ny=(q[1]-p[1])/L,-(q[0]-p[0])/L; pts.append((p[0]+(q[0]-p[0])*t+nx*o,p[1]+(q[1]-p[1])*t+ny*o))
    place(sheet(pts,paper('#f1e6d5',tex='smooth',size=(2.6,3.2),relief='sprig_h.png',rdist=.05),.02,bev=.004),6.4,8.6,.25,-7)
    pl=sheet(rect(2.1,2.7,.02),paper('#8a4f47',tex='smooth',size=(2.1,2.7),pattern='liner_rose_l.png',patcol='#f1e6d5',patscale=.3),.004,bev=0); place(pl,6.4,8.6,.272,-7)
    place(sheet(rect(16.5,11.8,.03,.07,14),paper(IV,'roseR',ink='#5c342f',size=(16.5,11.8)),.1),1.0,-6.6,.42,5)
    ribbon([(-17,1,.1),(-12.6,-1.5,.1),(-10.6,-6,.1),(-12,-11,.1),(-8,-15,.1),(-6,-20,.1)],2.6,silk('#a98a7f',thin=.4),roll=lambda s:.85*math.sin(s*11),wr=.1,seed=15)
    place(seal('#5f3730','sprig_h.png',1.4,7,sprig=True),9.0,-14.8,.1,20); gyp(16,-4,2.5,7,33,flower='#e9d3c6')
    light(5,(34,-50),fill=.5,color=(1,.9,.77),gobo={'window':1,'gap':18,'dx':1,'rot':9})
    cam((0,-9,78),(0,-1.2,0),lens=88); shoot('rosewood',1600,2000,exposure=.4)
TRY={'ivory':(IV,'#d9cdb9',IV,'#b9a98f','#a08a66',True,'olive_h.png',.07,'#d3c8b6'),'rosewood':(IV,'#96756b','#f1e6d5','#a98a7f','#5f3730',False,'rose_h.png',.08,'#dccfc2'),'oxblood':('#38100f','#38100f','#eadfce','#54191c','#b7a079',True,'rose_h.png',.16,'#d8cab6'),
 'forest':('#1a2a22','#1a2a22','#e6dcc9','#5a6f5c','#b7a079',True,'fern_h.png',.09,'#d9cfbf'),'dusk':(IV,'#83898d','#ece6da','#a0a5a8','#a9b0b6',True,'fern_h.png',.075,'#d9d2c6'),'onyx':('#191817','#e8dfcf','#191817','#2b2826','#b9a98f',True,'olive_h.png',.09,'#cfc7ba')}
def tryit(k):
    card,env,lin_,rib,sl,met,rel,rd,gr=TRY[k]; reset(); ground(surface('linen',gr),wr=.5,seed=4)
    pat='liner_rose_l.png' if 'rose' in rel else 'liner_leaf_l.png'; e=envelope(19.4,14,paper(env,tex='smooth'),paper(lin_,tex='smooth',pattern=pat,patcol='#5f553f' if k!='onyx' else '#b9a98f',patscale=.12),'open'); place(e,2.2,4.6,.05,-16)
    place(sheet(rect(12.7,17.8,.03,.05,5),paper(card,None,size=(12.7,17.8),relief=rel,rdist=rd),.1),0,0,.5,4)
    si=silk(rib,thin=.35)
    ribbon([(-15,-8.6,.1),(-11.4,-6.2,.1),(-12.2,-1,.1),(-10.4,4,.1),(-13.5,9,.1),(-12.5,19,.1)],2.6,si,roll=lambda s:.85*math.sin(s*10+1),wr=.09,seed=5)
    place(seal(sl,'sprig_h.png',1.45,3,metal=met,sprig=True),9.6,-10.6,.05,12); gyp(13.5,-8.5,1.9,9,7)
    light(4.6,(35,-50),fill=.6,color=(1,.91,.79),gobo={'window':1,'gap':30,'dx':13,'rot':6}); cam((0,0,80),(0,0,0),ortho=30,roll=180); shoot('try-'+k,1500,1500,96,exposure=.4)
for k in TRY: S['try-'+k]=(lambda k=k:tryit(k))
def flat(name,build,w,h):
    if os.environ.get('ONLY') and name not in os.environ['ONLY'].split(','): return
    reset(); build(); light(4.4,(38,-50),fill=.75,color=(1,.93,.84)); cam((0,0,50),(0,0,0),ortho=max(w,h),roll=180); shoot('h-'+name,round(1500*w/max(w,h)),round(1500*h/max(w,h)),96,exposure=.35,transparent=True)
EW,EH=18.6,13.4
def hero():
    en=lambda:paper('#43372e',tex='smooth'); li=lambda:paper('#e9dfcd',tex='smooth',pattern='liner_leaf_l.png',patcol='#4f4330',patscale=.12)
    flat('back',lambda:sheet(rect(EW,EH,.25),li(),.03),EW,EH)
    flat('front',lambda:envelope(EW,EH,en(),li(),None,back=False),EW,EH)
    fh=EH*.62+1.6
    def out(): e=envelope(EW,EH,en(),li(),'closed',front=False,back=False); e.location=(0,-EH/2+fh/2,0); place(seal('#b29a72','sealOR_rel.png',1.75,3,metal=True),0,fh/2-EH*.62+.75,.18,4)
    flat('flapout',out,EW,fh)
    def inn(): e=envelope(EW,EH,en(),li(),'open',front=False,back=False); e.location=(0,-EH/2-fh/2,0)
    flat('flapin',inn,EW,fh)
    flat('card',lambda:sheet(rect(12.7,17.8,.03,.05,2),paper(IV,'ivory',size=(12.7,17.8),relief='olive_h.png',rdist=.075,press=.016),.1),12.7,17.8)
    flat('date',lambda:sheet(rect(8,17,.03,.05,4),paper(IV,'ivoryDate',size=(8,17)),.08),8,17)
    flat('rsvp',lambda:sheet(rect(15,10.5,.03,.05,6),paper(IV,'ivory2',size=(15,10.5)),.08),15,10.5)
    flat('place',lambda:sheet(rect(10,4.7,.03,.05,7),paper('#43372e','oxNameI',foil='#d9c4a0',size=(10,4.7)),.08),10,4.7)
    if os.environ.get('ONLY'): return
    reset(); ground(surface('linen','#c9bba6','#a39178'),wr=.7,seed=22); light(4,(30,-50),fill=.6,color=(1,.92,.82)); cam((0,0,80),(0,0,0),ortho=70,roll=180); shoot('h-linen',2400,1500,64,exposure=.3)
S['hero']=hero
if __name__=='__main__':
    for n in sys.argv[1:]: S[n]()
