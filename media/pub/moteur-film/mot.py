import cv2,numpy as np,math
from math import pi,sin,cos,radians as rad
from scipy.optimize import minimize
cv2.setNumThreads(1);U=250. # px par unité
IM={k:cv2.imread(k+'.jpg').astype(np.float32) for k in('p0','p1','p2','p3','face')}
def polar(im,x,y,r0,r1,nr,nt=720):
  t=np.arange(nt)*2*pi/nt;r=np.linspace(r0,r1,nr);return cv2.remap(im,(x+r[:,None]*np.cos(t)).astype(np.float32),(y+r[:,None]*np.sin(t)).astype(np.float32),cv2.INTER_LINEAR)
def centre(p,x,y,r0,r1):
  g=cv2.GaussianBlur(cv2.cvtColor(IM[p],cv2.COLOR_BGR2GRAY),(0,0),1.2);f=lambda q:-np.abs(np.diff(polar(g,q[0],q[1],r0,r1,50).mean(1))).sum()
  b=min((f((x+a*2,y+c*2)),x+a*2,y+c*2) for a in range(-6,7) for c in range(-6,7));m=minimize(f,b[1:],method='Nelder-Mead',options=dict(xatol=.1));return m.x
def dents(N,rp,m,h1=.95,h2=1.15,ph=0):
  P=[]
  for i in range(N):
    for q,r in((-.30,rp-h2*m),(-.235,rp),(-.13,rp+h1*m),(.13,rp+h1*m),(.235,rp),(.30,rp-h2*m)):a=(i+q)*2*pi/N+ph;P.append((r*cos(a),r*sin(a)))
  return P
cer=lambda r,x=0,y=0,n=160:[(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n)) for i in range(n)]
def forme(R,ext,trous=(),b=5.5,bandes=()):
  """alpha + normales de chanfrein, dans le repère de la pièce. bandes : gorges circulaires (rayon, largeur, force)"""
  s=int(R*U+14);n=2*s;M=np.zeros((n*2,n*2),np.uint8);q=lambda P:[np.round((np.array(P)*U+s)*2*16).astype(np.int32)]
  for e in ext: cv2.fillPoly(M,q(e),255,cv2.LINE_AA,4)
  for t in trous: cv2.fillPoly(M,q(t),0,cv2.LINE_AA,4)
  a=cv2.resize(M,(n,n),interpolation=cv2.INTER_AREA);d=cv2.distanceTransform((a>127).astype(np.uint8),cv2.DIST_L2,5);h=np.clip(d/b,0,1);h=b*(1-(1-h)**2)
  y,x=np.mgrid[0:n,0:n];r=np.hypot(x-s,y-s)
  for r0,w,f in bandes: h=h+f*np.exp(-((r-r0*U)/w)**2)
  h=cv2.GaussianBlur(h.astype(np.float32),(0,0),1.1);gx=-cv2.Sobel(h,cv2.CV_32F,1,0,scale=.125);gy=-cv2.Sobel(h,cv2.CV_32F,0,1,scale=.125);return a.astype(np.float32)/255,gx,gy,s
def matiere(p,c,rac_ph,rac_u,s,gain=1.,seule=None):
  """texture photo : tel quel jusqu'au pied des dents, puis replié pour habiller les dents"""
  n=2*s;y,x=np.mgrid[0:n,0:n].astype(np.float32);dx,dy=x-s,y-s;r=np.hypot(dx,dy)+1e-3;ru=r/U
  k=rac_ph/rac_u;q=ru*k
  if seule: a0,a1=seule;v=(ru*k*1.0);w=np.abs(((v-a0)%(2*(a1-a0)))-(a1-a0));q=a0+(a1-a0)-w
  else: lim=rac_ph*.965;q=np.where(q>lim,lim-(q-lim)*.13,q)
  t=cv2.remap(IM[p],(c[0]+dx/r*q).astype(np.float32),(c[1]+dy/r*q).astype(np.float32),cv2.INTER_CUBIC)
  g=cv2.GaussianBlur(cv2.cvtColor(t,cv2.COLOR_BGR2GRAY),(0,0),s*.33);g=g/g[int(n*.2):int(n*.8),int(n*.2):int(n*.8)].mean();return (t/np.clip(g,.55,1.7)[...,None]*gain).clip(0,255)
# --- géométrie (même calcul d'engrènement que le modèle 3D) ; y vers le bas
G={};M1=2*1.4775/27;d1=M1*18
def pose(n,N,m,x,y,men):G[n]=dict(N=N,rp=N*m/2,m=m,x=x,y=y,men=men)
pose('C',24,.13,0,0,None);pose('P',9,M1,0,0,None)
for n,a in(('T',-93),('L',-205),('R',-330)):pose(n,27,M1,d1*cos(rad(a)),d1*sin(rad(a)),'P')
def sat(n,N,men,a):
  g=G[men];d=(g['N']+N)*.13/2;pose(n,N,.13,g['x']+d*cos(rad(a)),g['y']+d*sin(rad(a)),men)
sat('UR',12,'C',-32);sat('UL',13,'C',-146);sat('B',13,'C',-272);sat('M',10,'B',-178)
def angles(w):
  A={'C':w,'P':w}
  for n,g in G.items():
    if g['men']:
      h=G[g['men']];ph=math.atan2(g['y']-h['y'],g['x']-h['x']);a=(ph-A[g['men']])*h['N']/(2*pi);A[n]=ph+pi-2*pi/g['N']*(.5-a)
  return A
L=[] # pièces : dict(nom,axe,z,ep,tex,al,gx,gy,s)
def piece(nom,axe,z,ep,sh,tex,cote=(20,34,52)): L.append(dict(nom=nom,axe=axe,z=z,ep=ep,al=sh[0],gx=sh[1],gy=sh[2],s=sh[3],tex=tex,cote=np.float32(cote)))
cC=centre('p0',1030,1018,300,372)
c1={'T':centre('p1',1010,515,190,262),'L':centre('p1',591,1233,190,262),'R':centre('p1',1467,1268,190,262)}
c3={'UL':centre('p3',546,677,140,205),'B':centre('p3',1040,1523,220,310)}
for n in 'TLR':
  g=G[n];sh=forme(g['rp']+M1*1.1,[dents(27,g['rp'],M1)],[cer(1.10)],bandes=((1.27,5,-2.),));piece(n+'a',n,75,28,sh,matiere('p3',c3['B'],100,.35,sh[3],{'T':.88,'L':.98,'R':.92}[n],seule=(264,283)))
  sh=forme(1.12,[cer(1.12)],b=2);piece(n+'v',n,52,10,sh,np.full(sh[0].shape+(3,),(15,24,36),np.float32))
sh=forme(G['P']['rp']+.3,[dents(9,G['P']['rp'],M1)]);piece('P','P',80,30,sh,matiere('p0',cC,376,1.41,sh[3]))
for n in 'TLR':
  sh=forme(1.05,[dents(46,.985,.043)],b=3.5);piece(n+'d',n,112,26,sh,matiere('p1',c1[n],240,.93,sh[3],1.08))
for n,p,c,rp,k in(('UL','p3',c3['UL'],186,1.),('UR','p3',c3['UL'],186,.92),('B','p3',c3['B'],286,.96)):
  g=G[n];sh=forme(g['rp']+.15,[dents(g['N'],g['rp'],.13)]);piece(n,n,185,32,sh,matiere(p,c,rp,g['rp']-.15,sh[3],k))
g=G['M'];cM=centre('p0',789,1534,60,95);sh=forme(g['rp']+.15,[dents(10,g['rp'],.13)]);piece('M','M',185,30,sh,matiere('p3',c3['B'],286,g['rp']-.15,sh[3],.9))
sh=forme(1.72,[dents(24,1.56,.13)],[cer(.345,.825*cos(a),.825*sin(a)) for a in [rad(-130.5+60*i) for i in range(6)]]);piece('C','C',192,38,sh,matiere('p0',cC,376,1.41,sh[3],1.05))
# --- aiguilles et capot : argent grenu
rg=np.random.default_rng(3)
def argent(n,v=1.):
  q=cv2.GaussianBlur(rg.normal(size=(n,n)).astype(np.float32),(0,0),.9)*9+cv2.GaussianBlur(rg.normal(size=(n,n)).astype(np.float32),(0,0),14)*40;return ((np.float32([126,134,138])+q[...,None])*v).clip(0,255)
def aig(Lo,pos,larg):
  P=[(0,.085),(Lo*.30,.055),(Lo*.31,.10),(Lo*.328,.10),(Lo*.338,.05),(pos,.05)]
  for i in range(1,31):
    q=i/30;P.append((pos+(Lo-pos)*q,max(larg*(sin(pi*min(1,q/.34)/2) if q<.34 else (1-(q-.34)/.66)**1.35),.007)))
  return P+[(x,-y) for x,y in reversed(P)]
for n,a,z in(('H',aig(3.05,1.25,.29),262),('Mi',aig(3.62,2.25,.23),282)): sh=forme(3.75,[a],b=4);piece(n,n,z,7,sh,argent(2*sh[3]),(38,42,46))
sh=forme(.36,[cer(.34)],b=6,bandes=((.13,3,2.),));piece('cap','fixe',296,12,sh,argent(2*sh[3],.96),(38,42,46));sh=forme(.13,[cer(.105)],b=8);piece('vis','fixe',310,12,sh,argent(2*sh[3],1.05),(38,42,46))
# --- décor fixe : fond, anneau, cadran
cR=(1033.,1009.)
def fixe(ph,cx,cy,k,R):
  s=int(R);y,x=np.mgrid[0:2*s,0:2*s].astype(np.float32);return cv2.remap(IM[ph],cx+(x-s)*k,cy+(y-s)*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).clip(0,255),s,np.hypot(x-s,y-s)
FOND=fixe('p2',*cR,1.,1000);CAD=fixe('face',803,793,1/2.52,1900);_w=np.clip((CAD[2]-1600)/8,0,1)[...,None];CAD=(CAD[0]*(1-_w)+np.float32([9,14,21])*_w,CAD[1],CAD[2])
def projection(cam,cib,foc,roul=0,W=1920,H=1080):
  """caméra en unités px plateau (x droite, y bas, z vers la caméra)"""
  C=np.array(cam,float);F=np.array(cib,float)-C;F/=np.linalg.norm(F);up=np.array([sin(rad(roul)),-cos(rad(roul)),0.]);X=np.cross(F,up);X/=np.linalg.norm(X);Y=np.cross(F,X)
  if X[0]<0 and abs(roul)<90:X=-X;Y=-Y
  if Y@np.array([0,1,0])<0:Y=-Y
  R=np.stack([X,Y,F]);K=np.array([[foc,0,W/2],[0,foc,H/2],[0,0,1.]]);return K@np.c_[R,-R@C]
def plan(P,z):return P@np.array([[1,0,0],[0,1,0],[0,0,z],[0,0,1.]])
def rendu(P,A,lum,W=1920,H=1080,decor=True,aiguilles=True,amb=.80):
  """lum = direction 2D de la lumière rasante"""
  im=np.zeros((H,W,3),np.float32);wp=lambda a,m,f=cv2.INTER_LINEAR:cv2.warpPerspective(a,m,(W,H),flags=f)
  sc=abs(np.linalg.det((plan(P,0)/(plan(P,0)@np.array([0,0,1.]))[2])[:2,:2]))**.5
  T=lambda s:np.array([[1,0,-s],[0,1,-s],[0,0,1.]]);lu=np.array(lum)/np.hypot(*lum)
  t,s,r=FOND;im[:]=wp(t,plan(P,0)@T(s))*.72
  C=-np.linalg.inv(P[:,:3])@P[:,3];yy,xx=np.mgrid[0:2*s,0:2*s];pres=((xx-s)*C[0]+(yy-s)*C[1]>0)
  couronne=((r>922)&(r<990))
  def paroi(im,cote):
    w=(couronne&(pres==cote)).astype(np.float32)
    for i in range(12):
      z=i*300/12;q=wp(w,plan(P,z)@T(s))[...,None];im=im*(1-q)+np.float32([9,13,19])*(.6+.6*i/12)*q
    return im
  if decor: im=paroi(im,False)
  for o in L:
    if not aiguilles and o['nom'] in('H','Mi','cap','vis'):continue
    a=A.get(o['axe'],0.);g=G.get(o['axe'],dict(x=0,y=0));c_,s_=cos(a),sin(a);B=np.array([[c_,-s_,g['x']*U],[s_,c_,g['y']*U],[0,0,1.]])@T(o['s'])
    dz=26 if o['z']<240 else 60;mt=plan(P,o['z'])@B;mo=plan(P,max(2,o['z']-o['ep']-dz))@np.array([[1,0,-lu[0]*dz*.75],[0,1,-lu[1]*dz*.75],[0,0,1.]])@B;mb=plan(P,o['z']-o['ep'])@B
    e=2*o['s'];Q=np.concatenate([(m@np.array([[0,e,0,e],[0,0,e,e],[1,1,1,1.]])) for m in(mt,mo,mb)],1);sg=max(1,dz*.33*sc);v=int(3*sg)+2
    if (Q[2]<=0).any(): x0,y0,x1,y1=0,0,W,H
    else: q=Q[:2]/Q[2];x0,y0=np.floor(q.min(1)-v).astype(int);x1,y1=np.ceil(q.max(1)+v).astype(int);x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<2 or y1-y0<2: continue
    D=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]]);wl=lambda a,m:cv2.warpPerspective(a,D@m,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);im_=im[y0:y1,x0:x1]
    im_=im_*(1-.72*cv2.GaussianBlur(wl(o['al'],mo),(0,0),sg))[...,None]
    if o['ep']>9:
      n=max(2,int(o['ep']*sc/2.4))
      for i in range(n):
        q=wl(o['al'],plan(P,o['z']-o['ep']*(1-i/n))@B)[...,None];im_=im_*(1-q)+o['cote']*(.55+.75*i/n)*q
    al=wl(o['al'],mt)[...,None];nx,ny=wl(o['gx'],mt),wl(o['gy'],mt);k=(nx*c_-ny*s_)*lu[0]+(nx*s_+ny*c_)*lu[1]
    te=wl(o['tex'],mt);ar=o['nom'] in('H','Mi','cap','vis');sh=te*(amb+.75*np.clip(k,-.85,1))[...,None]+(np.clip(k,0,1.2)**2)[...,None]*np.float32([62,104,140] if not ar else [90,100,108])
    im[y0:y1,x0:x1]=im_*(1-al)+sh*al
  if decor:
    t,s,r=FOND
    im=paroi(im,True)
    tc,sc_,rc=CAD;w=np.clip((rc-955)/3,0,1).astype(np.float32);q=wp(w,plan(P,290)@T(sc_))[...,None];im=im*(1-q)+wp(tc,plan(P,290)@T(sc_))*.86*q
    w=(np.clip((r-918)/3,0,1)*np.clip((988-r)/3,0,1)).astype(np.float32);om=cv2.GaussianBlur(wp(w,plan(P,292)@np.array([[1,0,-lu[0]*22],[0,1,-lu[1]*22],[0,0,1.]])@T(s)),(0,0),max(1,9*sc));im*=(1-.6*om)[...,None]
    for i in range(6):q=wp(w,plan(P,300+i*6)@T(s))[...,None];im=im*(1-q)+np.float32([16,28,42])*q
    q=wp(w,plan(P,336)@T(s))[...,None];im=im*(1-q)+wp(t,plan(P,336)@T(s))*q
  return im
def profondeur(P,z=190,W=1920,H=1080):
  Q=np.linalg.inv(plan(P,z));y,x=np.mgrid[0:H,0:W].astype(np.float32);w=Q[2,0]*x+Q[2,1]*y+Q[2,2];return (Q[0,0]*x+Q[0,1]*y+Q[0,2])/w,(Q[1,0]*x+Q[1,1]*y+Q[1,2])/w
def flou(im,m):
  """m : rayon de flou voulu par pixel"""
  o=im;prev=0
  for s in(1.5,3.5,7,13):
    b=cv2.GaussianBlur(im,(0,0),s);q=np.clip((m-prev)/(s-prev),0,1)[...,None];o=o*(1-q)+b*q;prev=s
  return o
