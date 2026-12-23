"""Ajoute aux JPEG créés par IA l'étiquette IPTC demandée par Google Merchant Center.
Usage : python etiqueter-ia.py image.jpg ...  (l'image elle-même n'est pas recompressée)"""
import struct, sys
XMP = b'''<?xpacket begin="\xef\xbb\xbf" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" Iptc4xmpExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"/></rdf:RDF></x:xmpmeta><?xpacket end="w"?>'''
TETE = b'http://ns.adobe.com/xap/1.0/\x00'
for f in sys.argv[1:]:
    d = open(f, 'rb').read()
    if d[:2] != b'\xff\xd8': print('pas un JPEG', f); continue
    if b'trainedAlgorithmicMedia' in d: continue
    c = TETE + XMP
    p = 2
    while d[p:p+2] in (b'\xff\xe0', b'\xff\xe1'): p += 2 + struct.unpack('>H', d[p+2:p+4])[0]
    open(f, 'wb').write(d[:p] + b'\xff\xe1' + struct.pack('>H', len(c) + 2) + c + d[p:])
