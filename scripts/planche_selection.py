"""Sélection dans une seule trame, tirée des annonces AliExpress lues le 31/12/2026. Repère interne."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; T=json.load(open(S+'/it1.json')); R=json.load(open(S+'/it3.json'))
P=[(T,32,'Applique orientable'),(T,29,'Applique tube'),(T,40,'Tube orientable'),(T,48,'Liseuse suspendue'),(T,0,'Applique ronde'),(T,36,'Disque mural'),
(R,20,'Grand rotin plat'),(R,31,'Cylindre rotin'),(R,23,'Cloche rotin'),(R,53,'Chapeau rotin')]
# Prix 1688 en yuans d'annonces du même type (extraits de recherche web, D-177), 1 € = 8,1 CNY
Y=[(150,170),(58,138),(150,170),(80,145),(98,158),(98,158),(273,543),(130,208),(130,208),(138,273)]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H=380,490; im=Image.new('RGB',(2*W+20,5*H+20),'#F6EDE4'); d=ImageDraw.Draw(im)
for n,(L,k,t) in enumerate(P):
    x=L[k]; u=x['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','15',u],capture_output=True).stdout)).convert('RGB').resize((360,360),Image.LANCZOS)
    X,Y0=20+n%2*W,20+n//2*H; im.paste(i,(X,Y0)); c='ABCDEFGHIJKL'[n]
    d.ellipse((X+10,Y0+10,X+62,Y0+62),fill='#4B3225'); d.text((X+36,Y0+36),c,font=f(28,1),fill='white',anchor='mm')
    d.text((X,Y0+370),t,font=f(24,1),fill='#2A1A12'); d.text((X,Y0+405),f"1688 : {Y[n][0]/8.1:.0f} à {Y[n][1]/8.1:.0f} €",font=f(24,1),fill='#5C4030')
    d.text((X,Y0+438),f"AliExpress : {x['p'][2:]} €",font=f(19),fill='#8A6A55'); print(c,t,x['p'],x['s'],x['id'])
im.save('data/planche-selection.jpg',quality=88)
