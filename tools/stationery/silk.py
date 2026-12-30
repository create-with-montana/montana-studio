import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from studio import *
reset()
n=620; m=420; x=np.linspace(-75,75,n); y=np.linspace(-50,50,m); X,Y=np.meshgrid(x,y,indexing='ij')
rng=np.random.default_rng(4)
# long diagonal folds that swell, narrow and wander
u=X*.80+Y*.60; v=-X*.60+Y*.80
w=v+4.5*np.sin(u/24+.6)+1.6*np.sin(u/11+v/16)+.5*np.sin(u/6+v/9+2)
r=lambda t,k:1-2*np.abs(np.sin(t))**k
Z=1.5*r(w/3.9,1.25)*(.7+.3*np.sin(u/21))+.75*np.sin(w/1.45+1.1*np.sin(u/18)+1)*(.55+.45*np.sin(u/15+w/9))+.3*np.sin(w/.72+1.6*np.sin(u/14))*(.5+.5*np.sin(u/12-w/5))**2+1.2*np.sin(w/13+u/40)
o=grid(np.stack([X,Y,Z],-1),silk('#7d6e60',satin=True),.03)
light(2.6,(38,-35),soft=14,fill=.45,color=(1,.92,.82),fillc=(1,.93,.86))
cam((0,-28,95),(0,-1,0),lens=50,f=8,focus=(0,0,0)); shoot('silk',2400,1600,40,exposure=.1)
