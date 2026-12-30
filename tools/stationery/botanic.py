# Original botanical artwork: stems, leaves, blossoms -> relief (height) and line masks
import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
class Sheet:
    def __init__(s,w,h): s.w,s.h=w,h; s.z=np.zeros((h,w),np.float32); s.line=Image.new('L',(w*2,h*2),0); s.d=ImageDraw.Draw(s.line); s.fill=Image.new('L',(w,h),0); s.fd=ImageDraw.Draw(s.fill)
    def leaf(s,x,y,ang,L,W,bend=.15,veins=6,lift=1.,tip=1.):
        """leaf from base (x,y) in direction ang; u along, v across"""
        R=int(L*1.25)+4; x0,x1=max(0,int(x-R)),min(s.w,int(x+R)); y0,y1=max(0,int(y-R)),min(s.h,int(y+R))
        prof=lambda u: np.sin(np.pi*np.clip(u,0,1)**(.72*tip))**.95
        if x1>x0 and y1>y0:
            Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); X-=x; Y-=y
            c,sn=math.cos(ang),math.sin(ang); u=(X*c+Y*sn)/L; v=(-X*sn+Y*c)-bend*L*np.sin(np.pi*np.clip(u,0,1))
            hw=W/2*prof(u)+1e-3; t=np.abs(v)/hw; ins=(t<1)&(u>0)&(u<1)
            dome=np.sqrt(np.clip(1-t*t,0,1))*(.55+.45*np.sin(np.pi*np.clip(u,0,1)))
            mid=np.exp(-(v/(W*.035+.8))**2)*.5
            vein=(.5+.5*np.cos((u*L-np.abs(v)*.9)/L*veins*2*np.pi))**10*.16
            z=np.where(ins,lift*(.35+.65*dome-mid*.75-vein),0)
            sub=s.z[y0:y1,x0:x1]; edge=gaussian_filter(ins.astype(np.float32),2.2)
            s.z[y0:y1,x0:x1]=np.where(ins,np.maximum(z,sub*.35+z*.75),sub*(1-.55*edge))
        pts=[];pts2=[];mids=[]
        for i in range(31):
            u=i/30; hw=W/2*float(prof(np.array(u))); b=bend*L*math.sin(math.pi*u)
            for sgn,arr in((1,pts),(-1,pts2),(0,mids)):
                v=b+sgn*hw; arr.append((2*(x+u*L*math.cos(ang)-v*math.sin(ang)),2*(y+u*L*math.sin(ang)+v*math.cos(ang))))
        poly=pts+pts2[::-1]; s.d.polygon(poly,fill=0); lw=max(2,int(L*.022)); s.d.line(poly+[poly[0]],fill=255,width=lw,joint='curve'); s.d.line(mids[:27],fill=255,width=lw)
        for i in range(5,26,3):
            for arr in(pts,pts2):
                a=mids[i];b=arr[min(30,i+4)]; s.d.line([a,(a[0]+(b[0]-a[0])*.8,a[1]+(b[1]-a[1])*.8)],fill=170,width=max(1,lw//2))
        s.fd.polygon([(a/2,b/2) for a,b in poly],fill=255)
    def stem(s,pts,w0,w1):
        n=len(pts)
        im=Image.new('L',(s.w,s.h),0);d=ImageDraw.Draw(im)
        for i in range(n-1):
            w=w0+(w1-w0)*i/n; d.line([pts[i],pts[i+1]],fill=255,width=max(1,round(w)));r=w/2;x,y=pts[i];d.ellipse([x-r,y-r,x+r,y+r],fill=255)
            s.d.line([(2*pts[i][0],2*pts[i][1]),(2*pts[i+1][0],2*pts[i+1][1])],fill=255,width=max(3,round(w)));s.fd.line([pts[i],pts[i+1]],fill=255,width=max(1,round(w)))
        a=gaussian_filter(np.asarray(im,np.float32)/255,max(1,w0*.22)); s.z=np.maximum(s.z,a*.7)
    def bloom(s,x,y,R,rng,layers=3):
        for k in range(layers):
            r=R*(1-.27*k); n=[6,5,5,4][k]; off=rng.random()*6
            for i in range(n):
                a=off+i*2*math.pi/n+rng.uniform(-.12,.12); s.leaf(x+math.cos(a)*r*.06,y+math.sin(a)*r*.06,a,r*rng.uniform(.92,1.06),r*.98,rng.uniform(-.06,.06),veins=3,lift=.75+.18*k,tip=1.75)
        for i in range(26):
            a=rng.random()*6.3;q=R*.17*math.sqrt(rng.random());X,Y=x+math.cos(a)*q,y+math.sin(a)*q;s.dot(X,Y,R*.035)
    def dot(s,x,y,r,l=1.1):
        R=int(r*1.5)+2;x0,x1,y0,y1=max(0,int(x-R)),min(s.w,int(x+R)),max(0,int(y-R)),min(s.h,int(y+R))
        if x1<=x0 or y1<=y0:return
        Y,X=np.mgrid[y0:y1,x0:x1];q=((X-x)**2+(Y-y)**2)/(r*r);z=l*np.sqrt(np.clip(1-q,0,1));s.z[y0:y1,x0:x1]=np.where(q<1,np.maximum(z,s.z[y0:y1,x0:x1]*.6),s.z[y0:y1,x0:x1])
        s.d.ellipse([2*(x-r),2*(y-r),2*(x+r),2*(y+r)],outline=255,fill=0,width=3);s.fd.ellipse([x-r,y-r,x+r,y+r],fill=255)
    def branch(s,x,y,ang,length,rng,leafL=150,leafW=46,curve=.6,gap=.052,w=9,berries=False,sub=0,taper=.55):
        pts=[];n=70;a=ang
        for i in range(n+1):
            pts.append((x,y)); a+=curve/n+rng.uniform(-.012,.012); x+=math.cos(a)*length/n; y+=math.sin(a)*length/n
        if sub:
            for q in range(sub):
                i=int(n*(.18+.55*q/max(1,sub))); sg=1 if q%2 else -1; aa=math.atan2(pts[i+1][1]-pts[i][1],pts[i+1][0]-pts[i][0])
                s.branch(*pts[i],aa+sg*.6,length*rng.uniform(.34,.48),rng,leafL*.8,leafW*.8,-sg*.5,gap*1.9,w*.55,berries,0,taper)
        s.stem(pts,w,w*.3)
        t=.1;side=1
        while t<1:
            i=min(n-1,int(t*n)); aa=math.atan2(pts[i+1][1]-pts[i][1],pts[i+1][0]-pts[i][0]); k=1-taper*t
            s.leaf(*pts[i],aa+side*rng.uniform(.55,.85),leafL*k*rng.uniform(.88,1.1),leafW*k,side*-.1)
            if berries and rng.random()<.5:
                b=aa-side*.9;q=leafL*.28;bx,by=pts[i][0]+math.cos(b)*q,pts[i][1]+math.sin(b)*q;s.stem([pts[i],(bx,by)],w*.3,w*.3);s.dot(bx,by,leafL*.085)
            side=-side;t+=gap*rng.uniform(.85,1.15)
        s.leaf(*pts[-1],a,leafL*.55,leafW*.6,0)
    def save(s,name,blur=1.1):
        z=gaussian_filter(s.z,blur); z=np.clip(z/1.25,0,1); Image.fromarray((z*65535).astype(np.uint16)).save(name+'_h.png')
        s.line.resize((s.w,s.h),Image.LANCZOS).save(name+'_l.png'); s.fill.filter(ImageFilter.GaussianBlur(.6)).save(name+'_f.png')
if __name__=='__main__':
    W,H=1500,2100
    r=random.Random(4); s=Sheet(W,H)            # ivory: olive branches rising from the foot of the card
    s.branch(1560,2160,-2.25,1500,r,250,62,.75,.043,13,True,4); s.branch(300,2200,-.95,820,r,210,54,-.55,.055,10,True,2); s.save('olive')
    r=random.Random(9); s=Sheet(W,H)            # oxblood: garden roses at two opposite corners
    for (x,y,a,c) in((60,60,.5,.4),(40,40,1.15,-.5),(1440,2040,3.65,.4),(1460,2060,4.3,-.5)): s.branch(x,y,a,760,r,170,72,c,.075,8,False,2)
    for (x,y,R) in((120,120,235),(400,95,125),(95,430,135),(1385,1985,235),(1100,2010,125),(1410,1670,135)): s.bloom(x,y,R,r)
    s.save('rose')
    r=random.Random(2); s=Sheet(W,H)            # forest: fern
    for (x,y,a,L,c) in((750,2140,-1.57,900,.12),(640,2140,-1.95,760,-.35),(860,2140,-1.19,760,.35),(520,2150,-2.3,560,-.3),(980,2150,-.84,560,.3)):
        s.branch(x,y,a,L,r,150,26,c,.026,6,False,0,.75)
    s.save('fern')
    for nm,seed,bl in(('liner_rose',5,True),('liner_leaf',8,False)):   # repeating envelope liner
        r=random.Random(seed); s=Sheet(2000,2000)
        for j in range(9):
            for i in range(8):
                x=i*300+(j%2)*150-60;y=j*250+40;s.branch(x,y+130,-1.57+r.uniform(-.7,.7),300,r,84,32,r.uniform(-1.2,1.2),.085,5,True,1)
                if bl:s.bloom(x+20,y,72,r)
        s.save(nm)
    s=Sheet(1000,1000);r=random.Random(3)       # sprig for the wax seal
    s.branch(500,860,-1.57,560,r,190,62,.0,.11,14,False,0,.45);s.save('sprig',2.5)
