"""Collection resserrée d'appliques en travertin (D-178). Prix 1688 = annonces du même type, hors transport. Repère interne."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; T=json.load(open(S+'/it1.json'))
P=[(29,'Tube',58,138),(32,'Tête orientable',150,170),(40,'Tube orientable',150,170),(48,'Liseuse suspendue',80,145),(0,'Ronde, cœur bois',98,158),(36,'Disque',98,158),(42,'Demi-lune',59,59),(20,'Barre',0,0)]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H=380,490; im=Image.new('RGB',(2*W+20,4*H+20),'#F6EDE4'); d=ImageDraw.Draw(im)
for n,(k,t,a,b) in enumerate(P):
    x=T[k]; u=x['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','15',u],capture_output=True).stdout)).convert('RGB').resize((360,360),Image.LANCZOS)
    X,Y=20+n%2*W,20+n//2*H; im.paste(i,(X,Y)); d.ellipse((X+10,Y+10,X+62,Y+62),fill='#4B3225'); d.text((X+36,Y+36),str(n+1),font=f(28,1),fill='white',anchor='mm')
    p='inconnu' if not a else f'environ {a/8.1:.0f} €' if a==b else f'{a/8.1:.0f} à {b/8.1:.0f} €'
    d.text((X,Y+370),t,font=f(24,1),fill='#2A1A12'); d.text((X,Y+405),'1688 : '+p,font=f(24,1),fill='#5C4030'); d.text((X,Y+438),f"AliExpress : {x['p'][2:]} €, {x['s']}",font=f(19),fill='#8A6A55')
im.save('data/planche-appliques.jpg',quality=88)
