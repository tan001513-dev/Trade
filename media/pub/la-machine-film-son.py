import numpy as np,wave
sr=48000;D=21.5;N=int(D*sr);t=np.arange(N)/sr;r=np.random.default_rng(11)
def bp(x,a,b):
  X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(a/np.maximum(f,1))**4)/(1+(f/b)**4),len(x))
B={k:np.zeros((N,2)) for k in('clic','clicr','mus','musr')}
def add(b,s,at,g=1,pan=0):
  i=int(at*sr);s=s[:max(0,N-i)];B[b][i:i+len(s),0]+=s*g*np.sqrt((1-pan)/2);B[b][i:i+len(s),1]+=s*g*np.sqrt((1+pan)/2)
# un clic d'échappement = trois petits chocs de métal très rapprochés
def choc(p,dur=.09,sec=1):
  n=int(dur*sr);u=np.arange(n)/sr;s=np.zeros(n)
  for f,a,d in((2130,.55,95),(3420,.6,130),(4870,.45,170),(6900,.3,240),(980,.35,80),(260,.55,60)): s+=a*np.sin(2*np.pi*f*p*(1+r.normal()*.006)*u+r.random()*6)*np.exp(-u*d*sec)
  return s+1.3*bp(r.normal(size=n),2500,11000)*np.exp(-u*900)
def clic(p):
  n=int(.16*sr);o=np.zeros(n)
  for dt,g,q in((0,.35,1.25),(.011,1,1),(.027,.28,1.4)):
    c=choc(p*q);i=int(dt*sr);o[i:i+len(c)]+=c*g
  return o/np.abs(o).max()
T=np.arange(.4,16.45,.5)
for k,at in enumerate(T):
  g=np.interp(at,[0,4.4,8.4,12.4,16.4],[.62,.55,.72,.62,.9]);tac=k%2
  s=clic(.82 if tac else 1.);add('clic',s,at,g*(.8 if tac else 1),.28 if tac else -.28);add('clicr',s,at,g*.16)
# cliquetis fin des engrenages : plans 1 et 3, rapprochés
for a,b,g in((1.0,4.5,.07),(8.3,12.5,.10),(12.6,16.3,.05)):
  x=a
  while x<b:
    s=choc(1.55+r.normal()*.05,.03,3);e=np.sin(np.pi*(x-a)/(b-a))**.6;add('clic',s/np.abs(s).max(),x,g*e*(.7+.6*r.random()),r.uniform(-.6,.6));x+=.125*(1+r.normal()*.04)
# le dernier clic, seul dans le silence
s=clic(.9);add('clic',s,17.4,1.0);add('clicr',s,17.4,.7)
# grave qui bat lentement
def nappe(f,d,at,a,rel,g):
  n=int(d*sr);u=np.arange(n)/sr;s=sum(np.sin(2*np.pi*f*q*u+c)*w for q,w,c in((1,1,0),(1.006,.8,1),(2.003,.35,2),(3.01,.14,3),(1.498,.2,4)));s*=np.clip(u/a,0,1)**1.5*np.clip((d-u)/rel,0,1);add('mus',s,at,g);add('musr',s,at,g*.6)
nappe(55,8.6,0,2.5,1.2,.10);nappe(58.27,4.6,8.2,.8,.8,.11);nappe(51.91,4.6,12.2,.8,.35,.13);nappe(55,4.0,17.4,.01,3.4,.17)
# boîte à musique lointaine : peu de notes, un demi-ton qui dérange
def boite(f,d=2.6):
  n=int(d*sr);u=np.arange(n)/sr;return sum(a*np.sin(2*np.pi*f*h*u)*np.exp(-u*k) for h,a,k in((1,1,1.9),(2.0,.3,3),(3.93,.22,6),(6.8,.08,14)))*np.minimum(1,u/.002)
A4=440;st=lambda k:A4*2**(k/12)
for at,k,g in((2.4,0,.7),(3.4,3,.6),(4.4,2,.8),(5.9,-1,.6),(6.4,0,.7),(7.9,7,.45),(8.4,8,.7),(9.4,7,.5),(9.9,3,.5),(10.9,2,.6),(11.9,1,.6),(12.4,0,.8),(13.4,3,.6),(13.9,2,.6),(14.4,8,.7),(15.4,7,.6),(15.9,1,.7),(17.4,0,.8),(17.9,3,.5),(18.4,7,.5)):
  s=boite(st(k));add('mus',s,at,.045*g,r.uniform(-.5,.5));add('musr',s,at,.15*g,r.uniform(-.7,.7))
# aspiration avant chaque coupe
for c,d in((4.4,1.1),(8.4,1.1),(12.4,1.1),(16.9,1.9)):
  n=int(d*sr);u=np.arange(n)/n;s=bp(r.normal(size=n),500,3000)*u**4*np.clip((1-u)/.02,0,1);add('musr',s,c-d,.13)
def rev(x,T60,hi,seed):
  q=np.random.default_rng(seed);n=int(T60*1.2*sr);u=np.arange(n)/sr;L=N+n;o=np.zeros_like(x)
  for c in(0,1):
    ir=bp(q.normal(size=n),180,hi)*np.exp(-6.9*u/T60);ir/=np.sqrt((ir**2).sum());o[:,c]=np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:N]
  return o
C=B['clic']+rev(B['clicr'],1.1,7000,1);M=B['mus']+rev(B['musr'],4.2,4500,2)
M*=(1-.93*np.clip((t-16.5)/.4,0,1)*(t<17.4))[:,None]           # silence avant le dernier clic
env=np.ones(N)
for at in T: # la musique s'efface un instant sous chaque clic
  i=int((at-.01)*sr);n=int(.16*sr);env[i:i+n]=np.minimum(env[i:i+n],np.interp(np.arange(n)/n,[0,.08,.5,1],[1,.45,.6,1]))
M*=env[:,None]*.34;o=C*.62+M;o*=np.clip((D-t)/1.2,0,1)[:,None]
p=np.abs(o).max();o=np.tanh(o/p*2.4)/np.tanh(2.4)*.84
def e(x,a,b): return np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())
print('clic / musique (dB) :',[round(20*np.log10(e(C*.62,a,a+.04)/e(M,a,a+.04)),1) for a in(2.4,6.4,10.4,14.4)],'silence avant dernier clic (dB vs clic):',round(20*np.log10(e(o,17.1,17.38)/e(o,17.4,17.44)),1))
w=wave.open('b.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
