"""Planche des 8 luminaires candidats (31/12/2026). Photos de boutiques concurrentes : repère interne et devis seulement, jamais sur le site."""
import sys
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
P = [('1798711962493-an3op3','Suspension travertin et anneau bois','Travertine pendant with wood ring','Vue à 140 €','47 €'),
 ('1798711962751-ej6agq','Suspension travertin et manche bois','Travertine pendant with wood stem','Vue à 139 €','47 €'),
 ('1798711950826-an6gu4','Suspension disque travertin et bois','Travertine disc pendant with wood','Vue de 110 à 210 €','47 €, si vendue 139 €'),
 ('1798711271191-g2s034','Applique travertin double tube','Travertine double tube wall lamp','Vue à 179 €','68 €'),
 ('1798711260220-5ux6vg','Applique bois et travertin','Wood and travertine wall lamp','Vue à 60 €, à vendre par 2','35 € les 2, à 119 €'),
 ('1798711261343-8u6ucf','Suspension en lin','Linen pendant','Vue à 150 €','52 €'),
 ('1798711270799-95jyqy','Suspension rotin ovale','Oval rattan pendant','Vue à 199 €','79 €'),
 ('1798711261778-s51imn','Suspension tube en bois','Walnut tube pendant','Vue à 59 €, à vendre par 2','35 € les 2, à 119 €')]
f = lambda s, b=0: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf", s)
C, G, H = 560, 40, 560
def planche(en):
    T = 60 if en else 150; W = 4*C + 5*G; h = 130 + 2*(H + T + G) + 20
    im = Image.new('RGB', (W, h), '#F6EDE4'); d = ImageDraw.Draw(im)
    d.text((G, 38), '8 lamps to quote' if en else 'Les 8 luminaires candidats', font=f(46, 1), fill='#2A1A12')
    for i, (k, fr, a, prix, mx) in enumerate(P):
        x, y = G + (i % 4)*(C + G), 130 + (i//4)*(H + T + G)
        s = Image.open(f'{D}/mcp-Brandsearch-blob-{k}.webp').convert('RGB')
        m = min(s.size)
        if 'rope pendant' in a:
            q = Image.new('RGB', (max(s.size),)*2, 'white'); q.paste(s, ((q.width - s.width)//2, (q.height - s.height)//2)); s = q
        else:
            l, t = (s.width - m)//2, (s.height - m)//2; s = s.crop((l, t, l + m, t + m))
        im.paste(s.resize((C, H), Image.LANCZOS), (x, y))
        d.ellipse((x + 14, y + 14, x + 84, y + 84), fill='#4B3225'); d.text((x + 49, y + 49), str(i + 1), font=f(38, 1), fill='white', anchor='mm')
        d.text((x, y + H + 12), a if en else fr, font=f(27, 1), fill='#2A1A12')
        if not en:
            d.text((x, y + H + 54), prix, font=f(24), fill='#5C4030'); d.text((x, y + H + 90), f'Livré max : {mx}', font=f(24), fill='#5C4030')
    im.save(f"{OUT}/{'lamps-to-quote.jpg' if en else 'planche-luminaires.jpg'}", quality=88)
planche(0); planche(1)
