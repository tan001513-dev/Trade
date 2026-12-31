"""Les 11 appliques à faire chiffrer (D-183). Ventes AliExpress cumulées par modèle. Repère interne."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
T=json.load(open(sys.argv[1]+'/it1.json'))
P=[(29,'Tube','1 989 ventes, 9 annonces','Base'),(32,'Tête orientable','850 ventes','Base'),(40,'Tube orientable','293 ventes','Base'),(48,'Liseuse suspendue','268 ventes','Base'),
(36,'Disque lumineux','244 ventes, 3 annonces','Base'),(0,'Ronde, cœur bois','209 ventes','Base'),(25,'Cône','179 ventes','Base'),(59,'Réglette','14 ventes','Pari'),
(46,'Bandeau bois','2 ventes','Pari'),(1,'Double tube','Aucune vente affichée','Réserve'),(19,'Disque avec spot','1 vente','Réserve')]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H=380,455; im=Image.new('RGB',(2*W+20,6*H+20),'#F6EDE4'); d=ImageDraw.Draw(im)
for n,(k,t,v,g) in enumerate(P):
    u=T[k]['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','20',u],capture_output=True).stdout)).convert('RGB').resize((360,360),Image.LANCZOS)
    X,Y=20+n%2*W,20+n//2*H; im.paste(i,(X,Y)); d.ellipse((X+10,Y+10,X+62,Y+62),fill='#4B3225'); d.text((X+36,Y+36),str(n+1),font=f(26,1),fill='white',anchor='mm')
    w=d.textlength(g,font=f(19,1)); d.rounded_rectangle((X+338-w,Y+12,X+352,Y+44),8,fill='#4B3225'); d.text((X+345-w,Y+16),g,font=f(19,1),fill='white')
    d.text((X,Y+368),t,font=f(24,1),fill='#2A1A12'); d.text((X,Y+402),v,font=f(21),fill='#5C4030')
im.save('data/planche-11.jpg',quality=90)
