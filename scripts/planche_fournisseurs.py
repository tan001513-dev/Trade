"""Modèle voulu à gauche, annonce fournisseur à droite (31/12/2026). Repère interne, images jamais sur le site."""
import sys,json,io,subprocess
from PIL import Image,ImageDraw,ImageFont
S,B=sys.argv[1:3]
mic=json.load(open(S+'/mic.json')); it1=json.load(open(S+'/it1.json')); it3=json.load(open(S+'/it3.json'))
M=lambda a,k:mic[a][2][k]
P=[(1,'1798711962493-an3op3','Travertin et anneau bois','IDENTIQUE',M(0,21),'34 $ (31 €) dès 2 pièces','Made-in-China'),
(2,'1798711962751-ej6agq','Travertin et manche bois','TRÈS PROCHE',M(0,9),'11,62 $ (11 €) dès 200 pièces','Made-in-China'),
(3,'1798711950826-an6gu4','Disque travertin et bois','PROCHE',M(0,28),'30 à 60 $ (28 à 56 €) dès 5','Made-in-China'),
(4,'1798711271191-g2s034','Applique double tube','PROCHE',it1[1],'129,99 € la pièce','AliExpress'),
(5,'1798711260220-5ux6vg','Applique bois et travertin','IDENTIQUE',it1[32],'42,79 € la pièce, 850 vendues','AliExpress'),
(6,'1798711261343-8u6ucf','Suspension en lin','PROCHE',M(3,15),'7,28 $ (7 €) dès 500 pièces','Made-in-China'),
(7,'1798711270799-95jyqy','Rotin ovale','PROCHE',it3[5],'79,69 € la pièce','AliExpress')]
f=lambda s,b=0:ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
def sq(i,n=520):
    m=min(i.size);l,t=(i.width-m)//2,(i.height-m)//2;return i.crop((l,t,l+m,t+m)).resize((n,n),Image.LANCZOS)
H=690;im=Image.new('RGB',(1140,90+H*len(P)),'#F6EDE4');d=ImageDraw.Draw(im)
d.text((40,30),'Ton modèle',font=f(32,1),fill='#4B3225');d.text((600,30),'Trouvé chez',font=f(32,1),fill='#4B3225')
for n,(k,b,t,v,x,p,src) in enumerate(P):
    y=90+n*H; u=x['im'];u='https:'+u if u.startswith('//') else u
    r=subprocess.run(['curl','-s','-m','15',u],capture_output=True).stdout
    im.paste(sq(Image.open(f'{B}/mcp-Brandsearch-blob-{b}.webp').convert('RGB')),(40,y));im.paste(sq(Image.open(io.BytesIO(r)).convert('RGB')),(580,y))
    d.ellipse((52,y+12,116,y+76),fill='#4B3225');d.text((84,y+44),str(k),font=f(34,1),fill='white',anchor='mm')
    d.text((40,y+532),t,font=f(28,1),fill='#2A1A12');d.text((580,y+532),f'{v} · {src}',font=f(27,1),fill='#2A1A12')
    d.text((580,y+574),p,font=f(26),fill='#5C4030')
    print(k,x.get('u') or 'https://www.aliexpress.com/item/'+x['id']+'.html',x['t'][:90])
im.save('data/planche-fournisseurs.jpg',quality=88)
