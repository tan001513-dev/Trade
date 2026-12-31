"""Planche envoyée aux agents : 10 appliques, en anglais, sans prix ni ventes (D-189)."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
T=json.load(open(sys.argv[1]+'/it1.json'))
P=[(29,'Tube','round version'),(32,'Rotating head','with wood base'),(40,'Rotating tube','with switch'),(48,'Hanging bedside lamp','wall arm + cable'),(36,'Glowing disc','backlit'),
(0,'Round, wood centre','backlit'),(59,'Rotating bar','LED, 20 cm'),(46,'Square with wood band','up and down light'),(1,'Double tube','wood base'),(19,'Disc with spotlight','glass globe + spot')]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
W,H,TOP=520,610,110; im=Image.new('RGB',(2*W+20,TOP+5*H),'white'); d=ImageDraw.Draw(im)
d.text((20,22),'10 travertine wall lamps to quote',font=f(38,1),fill='#2A1A12'); d.text((20,70),'Same model or very similar. Real travertine + wood, 230 V.',font=f(23),fill='#5C4030')
for n,(k,t,v) in enumerate(P):
    u=T[k]['im']; u='https:'+u if u.startswith('//') else u
    i=Image.open(io.BytesIO(subprocess.run(['curl','-s','-m','20',u],capture_output=True).stdout)).convert('RGB').resize((500,500),Image.LANCZOS)
    X,Y=20+n%2*W,TOP+n//2*H; im.paste(i,(X,Y)); d.ellipse((X+10,Y+10,X+80,Y+80),fill='#4B3225'); d.text((X+45,Y+45),str(n+1),font=f(34,1),fill='white',anchor='mm')
    d.text((X,Y+508),t,font=f(30,1),fill='#2A1A12'); d.text((X,Y+548),v,font=f(24),fill='#5C4030')
im.save('data/wall-lamps-to-quote.jpg',quality=92)
