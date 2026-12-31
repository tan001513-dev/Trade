"""Modèles originaux travertin et bois (D-179). Prix usine Made-in-China ou AliExpress, hors transport. Repère interne."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; M=json.load(open(S+'/mic.json')); T=json.load(open(S+'/it1.json'))
P=[(M[2][2][23],'Parchemin','Usine : 19 à 47 €, dès 5'),(T[46],'Bandeau bois','AliExpress : 116,69 €'),
(T[59],'Réglette orientable','AliExpress : 54,99 €'),(M[0][2][18],'Suspension soucoupe','Usine : 31 €, dès 2'),
(M[2][2][5],'Pierre brute et globe','Usine : 19 à 47 €, dès 5'),(M[2][2][20],'Éclipse','Usine : 19 €, dès 2')]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H=380,460; im=Image.new('RGB',(2*W+20,3*H+20),'#F6EDE4'); d=ImageDraw.Draw(im)
for n,(x,t,p) in enumerate(P):
    u=x['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','15',u],capture_output=True).stdout)).convert('RGB').resize((360,360),Image.LANCZOS)
    X,Y=20+n%2*W,20+n//2*H; im.paste(i,(X,Y)); d.ellipse((X+10,Y+10,X+62,Y+62),fill='#4B3225'); d.text((X+36,Y+36),str(n+1),font=f(28,1),fill='white',anchor='mm')
    d.text((X,Y+370),t,font=f(24,1),fill='#2A1A12'); d.text((X,Y+405),p,font=f(21),fill='#5C4030')
im.save('data/planche-originaux.jpg',quality=88)
