"""Appliques en travertin avec plus d'une vente affichée sur AliExpress, triées par ventes (31/12/2026). Repère interne."""
import sys,json,io,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
T=json.load(open(sys.argv[1]+'/it1.json'))
L=[(int((re.search(r'\d[\d\s.,]*',x['s']) or ['0'])[0].replace(' ','').replace('\u202f','') or 0),k,x) for k,x in enumerate(T)]
print('sans vente',sum(v==0 for v,_,_ in L),'une vente',sum(v==1 for v,_,_ in L))
L=sorted([l for l in L if l[0]>1],key=lambda l:-l[0])
def dl(l):
    u=l[2]['im']; u='https:'+u if u.startswith('//') else u
    return Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','20',u],capture_output=True).stdout)).convert('RGB').resize((270,270),Image.LANCZOS)
with ThreadPoolExecutor(8) as e: I=list(e.map(dl,L))
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H=285,335; im=Image.new('RGB',(4*W+15,-(-len(L)//4)*H+15),'#F6EDE4'); d=ImageDraw.Draw(im)
for n,((v,k,x),i) in enumerate(zip(L,I)):
    X,Y=15+n%4*W,15+n//4*H; im.paste(i,(X,Y)); d.ellipse((X+8,Y+8,X+52,Y+52),fill='#4B3225'); d.text((X+30,Y+30),str(n+1),font=f(21,1),fill='white',anchor='mm')
    d.text((X,Y+278),f'{v} ventes',font=f(23,1),fill='#2A1A12'); print(n+1,'ancien',k,v,x['p'],x['id'])
im.save('data/planche-ventes.jpg',quality=90)
