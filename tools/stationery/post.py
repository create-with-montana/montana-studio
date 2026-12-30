# grade + export renders for the web; bakes soft shadows into cut-out layers
import sys,os,re
import numpy as np
from PIL import Image,ImageFilter
D='/home/user/montana-studio/images/wedding/'; os.makedirs(D,exist_ok=True)
def grade(i):
    a=np.asarray(i.convert('RGB')).astype(np.float32)/255; l=a.mean(2,keepdims=True)
    a=a*np.array([1.012,1.0,.974]); a=np.clip(a,0,1); a=a+(a*a*(3-2*a)-a)*.22
    g=np.random.default_rng(1).normal(0,.0075,a.shape[:2])[...,None]; return Image.fromarray((np.clip(a+g,0,1)*255).astype(np.uint8))
size={}
def save(i,n,w,q=80):
    i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS); i.save(D+n+'.webp',quality=q,method=6); size[n]=i.size
def go(n):
    i=Image.open(f'out/{n}.png')
    if n.startswith('h-') and n!='h-linen':
        i=i.convert('RGBA'); al=i.getchannel('A'); c=grade(i); 
        env=n in('h-back','h-front','h-flapout','h-flapin'); W=i.width; p=round(W*.05); cv=(W+2*p,i.height+2*p)
        A=Image.new('L',cv,0); A.paste(al,(p,p)); sh=np.zeros((cv[1],cv[0]),np.float32)
        for dx,dy,b,o in((.002,.004,.003,.34),(.006,.012,.013,.26)): sh=np.maximum(sh,0)+np.roll(np.asarray(A.filter(ImageFilter.GaussianBlur(W*b)),np.float32)/255*o,(round(W*dy),round(W*dx)),(0,1))
        a=np.asarray(A,np.float32)/255; out=a+(1-a)*np.clip(sh,0,.6)
        rgb=Image.new('RGB',cv,(38,28,20)); rgb.paste(c,(p,p)); r=np.asarray(rgb,np.float32); sc=np.array([38,28,20]); col=np.where(out[...,None]>0,(r*a[...,None]+sc*(1-a[...,None])*np.clip(sh,0,.6)[...,None])/np.maximum(out,1e-4)[...,None],0)
        o=Image.fromarray(np.dstack([np.clip(col,0,255),out*255]).astype(np.uint8),'RGBA'); save(o,n,{'h-card':1000,'h-date':520,'h-rsvp':900,'h-place':700}.get(n,1200),84)
    elif n=='table': save(grade(i),n,2200,78)
    elif n=='silk': save(grade(i),n,2000,72)
    elif n=='h-linen': save(grade(i),n,2000,60)
    elif n in('desk-before','desk-after','estate','assistant','stairs'):
        i=grade(i).resize((2000,round(i.height*2000/i.width)),Image.LANCZOS); os.makedirs(D+'../operations',exist_ok=True); i.save(D+'../operations/'+n+'.webp',quality=76,method=6); i.resize((1000,i.height//2),Image.LANCZOS).save(D+'../operations/'+n+'-s.webp',quality=74,method=6)
    elif n.startswith('try'): save(grade(i),n,1400,78)
    else:
        save(grade(i),n,1280,78)
        if n=='ivory': g=grade(i); w=g.width; h=round(w*630/1200); g.crop((0,round(g.height*.25),w,round(g.height*.25)+h)).resize((1200,630),Image.LANCZOS).save(D+'og.jpg',quality=84)
if __name__=='__main__':
    for n in(sys.argv[1:] or [f[:-4] for f in os.listdir('out') if f.endswith('.png') and f!='c.png']): go(n)
    H='/home/user/montana-studio/'
    for f in('wedding-stationery/index.html','index.html'):
        s=open(H+f).read()
        s=re.sub(r'(<img[^>]*?/images/wedding/([\w-]+)\.webp"[^>]*?)width="\d+" height="\d+"',lambda m:m[1]+('width="%d" height="%d"'%size[m[2]] if m[2] in size else m[0][len(m[1]):]),s); open(H+f,'w').write(s)
