import sys,subprocess as sp,time
from mot import *
W,H=1920,1080;X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));VG=np.clip(1.08-.5*(((X-W/2)/W)**2+((Y-H/2)/H)**2)*2,0,1)
def cran(t):
  x=(t-.4)/.5;q=math.floor(x+1e-6);u=(x-q)*.5
  return q+(min(1,u/.035)-1)+(.22*math.exp(-(u-.035)*24)*math.sin((u-.035)*80) if u>.035 else 0)
def etat(t):
  A=angles(rad(7*t));m=(cran(t)-32)*1.5;A['Mi']=rad(-30+m);A['H']=rad(-145+m/12);return A
mix=lambda a,b,q:[x+(y-x)*q for x,y in zip(a,b)]
def lisse(q):return q*q*(3-2*q)
def grade(im,g):
  im=np.clip(im*(g*VG)[...,None]/255,0,None);im=im*np.float32([1.02,1.0,1.03]);im=im**1.18;return np.where(im>.75,.75+(1-np.exp(-(im-.75)*3))*.25/1.,im)*255
def sweep(pos,larg,bas,haut):d=(X+Y*.45-pos-H*.22)/(W*larg);return bas+haut*np.exp(-d*d)
if 'D' in sys.argv[1]:
  DN=cv2.imread('../Dn.jpg').astype(np.float32);DC=(1373.,768.);K=.4395;DR=None
def image(k,q,t):
  global DR
  A=etat(t)
  if k=='A':
    P=projection(mix((-560,1500,1000),(-330,1540,960),q),mix((-250,150,150),(-130,130,150),q),2500,-4);l=mix((-.9,-.35),(-.5,-.85),q);im=rendu(P,A,l,aiguilles=False)
    wx,wy=profondeur(P);d=np.abs(wy-230)/300;im=flou(im,np.clip((d-.4)*7,0,13)+max(0,1-q*2.6)*9);return grade(im,sweep((-.3+1.6*q)*W,.26,.80,1.0))
  if k=='C':
    P=projection(mix((-260,1330,1500),(-60,1230,1420),q),mix((190,-60,200),(230,-80,200),q),1900,-7);l=mix((-.8,-.6),(-.2,-.98),q);im=rendu(P,A,l)
    wx,wy=profondeur(P);d=np.abs(wy+60)/420;im=flou(im,np.clip((d-.55)*6,0,13));return grade(im,sweep((.1+1.0*q)*W,.30,.92,.85))
  # D : photo d'ensemble, puits remplacé par le mécanisme
  z=1.015*(1+.09*q);sc=z*W/DN.shape[1];cx,cy=W/2+sc*(DC[0]-1376),H/2+sc*(DC[1]-768);f=sc*K
  P=np.array([[f*4000,0,cx,0],[0,f*4000,cy,0],[0,0,1.,0]]);P=np.array([[f,0,-cx/4000,cx],[0,f,-cy/4000,cy],[0,0,-1/4000,1.]])
  T=np.float32([[sc,0,cx-sc*DC[0]],[0,sc,cy-sc*DC[1]]]);ph=cv2.warpAffine(DN,T,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
  im=rendu(P,A,(-.75,-.65),decor=False);m=np.clip((925*f-np.hypot(X-cx,Y-cy))/1.5,0,1)[...,None]
  if DR is None: # lumière de la photo reportée sur le mécanisme
    s=95*f*2;w=m[...,0];b=lambda a:cv2.GaussianBlur(a*w,(0,0),s)/np.maximum(cv2.GaussianBlur(w,(0,0),s),1e-3);g=lambda a:cv2.cvtColor(a.astype(np.float32),cv2.COLOR_BGR2GRAY);DR=(np.nan_to_num(np.clip(b(g(ph))/np.maximum(b(g(im)),1e-3),.2,1.6),nan=1.),f,cx,cy)
  gr=cv2.warpAffine(DR[0],np.float32([[f/DR[1],0,cx-DR[2]*f/DR[1]],[0,f/DR[1],cy-DR[3]*f/DR[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE);bord=np.clip((925*f-np.hypot(X-cx,Y-cy))/(26*f),.25,1)
  im=im*(gr*bord)[...,None]*1.12;im=ph*(1-m)+im*m;d=(X+Y*.45-(-.35+1.7*q)*W-H*.22)/(W*.2);return im*((.62+.45*min(1,q*1.4)+.42*np.exp(-d*d))*VG)[...,None]
DUR={'A':(0,4.6),'C':(8,4.6),'D':(12,5.0)}
if sys.argv[1]=='essai' or sys.argv[1].startswith('essai'):
  k=sys.argv[1][-1];o=[]
  for q in(.15,.75):
    t0,d=DUR[k];x=time.time();o.append(image(k,q,t0+.4+q*d));print(k,round(time.time()-x,1),'s',flush=True)
  cv2.imwrite(f'e{k}.jpg',np.hstack([cv2.resize(i,(1100,619),interpolation=cv2.INTER_AREA) for i in o]).clip(0,255).astype(np.uint8));sys.exit()
k,part,nb=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);t0,d=DUR[k];n=int(d*24)+1;r=np.random.default_rng(ord(k));N=46;px=r.uniform(0,W,N);py=r.uniform(0,H,N);vx=r.normal(5,5,N);vy=r.normal(-4,4,N);sz=r.uniform(.7,2.6,N);ph_=r.uniform(0,6,N);br=r.uniform(8,42,N)
if k=='D': image('D',0,t0+.4)
import os;os.makedirs('f',exist_ok=True)
for i in range(part,n,nb):
  q=i/(n-1);t=t0+.4+i/24;fr=image(k,q,t);du=np.zeros((H,W),np.float32)
  for j in range(N): cv2.circle(du,(int((px[j]+vx[j]*q*9)*16)%(W*16),int((py[j]+vy[j]*q*9)*16)%(H*16)),int(sz[j]*16),float(br[j]*(.55+.45*math.sin(ph_[j]+t*1.7))),-1,cv2.LINE_AA,4)
  fr=fr+cv2.GaussianBlur(du,(0,0),1.5)[...,None]*np.float32([.55,.78,1]);cv2.imwrite(f'f/{k}{i:04d}.jpg',(fr+np.random.default_rng(i).random((H,W,1),dtype=np.float32)*2.2-.6).clip(0,255).astype(np.uint8),[1,96])
