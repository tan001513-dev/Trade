"""Planche envoyée aux agents : 8 appliques, en anglais, sans prix ni ventes (D-191)."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
T=json.load(open(sys.argv[1]+'/it1.json'))
M=json.load(open(sys.argv[1]+'/mic.json'))[2][2]
P=[(T[0],'Round, wood centre','backlit'),(M[20],'Eclipse','stone disc + wood disc + globe'),(T[46],'Square with wood band','up and down light'),(T[59],'Rotating bar','LED, 20 cm'),
(M[23],'Scroll','curved stone, wood base'),(M[5],'Raw stone and globe','rough edge'),(T[32],'Rotating head','with wood base'),(T[40],'Rotating tube','with switch')]
NOMS=['ronde','eclipse','bandeau','reglette','parchemin','pierre','tete','tube']
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H,TOP=520,610,110; im=Image.new('RGB',(2*W+20,TOP+4*H),'white'); d=ImageDraw.Draw(im)
d.text((20,22),'8 travertine wall lamps to quote',font=f(38,1),fill='#2A1A12'); d.text((20,70),'Same model or very similar. Real travertine + wood, 230 V.',font=f(23),fill='#5C4030')
for n,(k,t,v) in enumerate(P):
    u=k['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','20',u],capture_output=True).stdout)).convert('RGB').resize((500,500),Image.LANCZOS)
    i.save(f'{sys.argv[1]}/sel_{NOMS[n]}.jpg',quality=88)
    X,Y=20+n%2*W,TOP+n//2*H; im.paste(i,(X,Y)); d.ellipse((X+10,Y+10,X+80,Y+80),fill='#4B3225'); d.text((X+45,Y+45),str(n+1),font=f(34,1),fill='white',anchor='mm')
    d.text((X,Y+508),t,font=f(30,1),fill='#2A1A12'); d.text((X,Y+548),v,font=f(24),fill='#5C4030')
im.save('data/wall-lamps-to-quote.jpg',quality=92)
