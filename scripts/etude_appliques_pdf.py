"""PDF de l'étude des appliques en travertin. Usage : python3 scripts/etude_appliques_pdf.py DOSSIER_PHOTOS (sel_*.jpg de planche_agents_appliques.py)"""
import base64, os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def img(p): return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()
B = "https://app.brandsearch.co/brand-analysis/"
LM = "https://www.leroymerlin.fr/produits/luminaire/applique-murale/applique-murale-chambre/applique-murale-en-pierre-p.html"
LMC = "https://www.leroymerlin.fr/produits/luminaire/applique-murale/applique-murale-chambre/applique-de-chevet-p.html"
Q = "https://www.leroymerlin.fr/produits/qwinern-applique-murale-en-travertin-blanc-applique-murale-en-verre-luminaire-mural-decoratif-interieur-a-base-carree-79610679.html"
S = "https://www.leroymerlin.fr/produits/sklum-applique-mural-30-cm-en-travertin-avec-boule-en-cristal-davise-93864618.html"
def a(u, t): return f'<a href="{u}">{t}</a>'
def tab(h, rows, num=()):
    c = lambda i: ' class="n"' if i in num else ''
    return ("<table><thead><tr>" + "".join(f"<th{c(i)}>{x}</th>" for i, x in enumerate(h)) + "</tr></thead><tbody>"
        + "".join("<tr>" + "".join(f"<td{c(i)}>{x}</td>" for i, x in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table>")
lm = [
 ("Carrée, éclaire en haut et en bas", "Fengwen Sarl", "32 €", "À éviter"),
 ("Demi-lune ou ronde", "Elyosan", "35,41 €", "À éviter"),
 ("Suspendue, travertin et noyer", "non relevé", "environ 38 €", "<b>Notre liseuse : retirée</b>"),
 ("Carrée", "Shinemind", "39,99 €", "À éviter"),
 ("Carrée LED, tourne à 180°", "BPSWUG", "49,99 €", "À éviter"),
 ("Carrée LED, tourne à 180°", "shopZHOURUIPLK", "53,26 €", "À éviter"),
 ("Carrée LED, tourne à 180°", "Balala", "56,46 €", "À éviter"),
 ("Ronde, ampoule G9", "Qwinern", "58,84 €", "À éviter"),
 ("Ronde LED, 25 cm", "Qwinern", "62,25 €", "<b>Notre disque : retiré</b>"),
 ("Calix, 24,5 cm", "Danut Pressure", "67,59 €", "À éviter"),
 ("Double cylindre, travertin jaune", "non relevé", "environ 72 €", "<b>Notre double tube : retiré</b>"),
 ("Deux cubes LED (le lot)", "OMLED Lighting", "78,91 €", "À éviter"),
 (a(Q, "Base carrée et globe en verre"), "Qwinern", "85,99 €", "À éviter"),
 (a(S, "Davise, 30 cm, boule en cristal"), "Sklum", "inconnu", "À éviter"),
]
sel = [("ronde","Ronde à cœur bois","209 ventes AliExpress",a("https://neutralighting.fr/products/gionne-applique-murale-en-bois-et-travertin","Gionne, Neutralighting")+" : 180 €"),
 ("eclipse","Éclipse","ventes inconnues",a("https://www.drawer.fr/applique-murale/612375-applique-murale-bois-travertin-drawer-jay.html","Jay, Drawer")+" : prix non relevé"),
 ("bandeau","Bandeau bois","2 ventes AliExpress","Aucun modèle identique trouvé"),("reglette","Réglette orientable","14 ventes AliExpress","Aucun modèle identique trouvé"),
 ("parchemin","Parchemin","ventes inconnues","Aucun modèle identique trouvé"),("pierre","Pierre brute et globe","ventes inconnues","Nidus, Korven : prix non relevé"),
 ("tete","Tête orientable","850 ventes AliExpress",a("https://maisonalmea.com/products/applique-wabi-sabi-en-travertin-et-bois-tete-orientable","Lio, Maison Almea")+" : 117,99 €"),
 ("tube","Tube orientable","293 ventes AliExpress","Aucun prix sûr")]
cards = "<div class='ph'>" + "".join(f"<div><img src='{img(sys.argv[1]+'/sel_'+k+'.jpg')}'><b>{n}. {t}</b><br>{v}<br><span class='s'>{c}</span></div>" for n,(k,t,v,c) in enumerate(sel,1)) + "</div>"
html = f"""<!doctype html><html lang="fr"><meta charset="utf-8"><title>Étude de marché : appliques murales en travertin</title><style>
@page{{size:A4;margin:17mm 17mm 18mm}}
body{{font:10.5pt/1.5 "Liberation Sans",Arial,sans-serif;color:#2A1A12;margin:0}}
h1{{font-size:23pt;line-height:1.15;margin:0 0 2mm;color:#4B3225}} .d{{color:#6A4531;margin:0 0 6mm}}
h2{{font-size:14.5pt;color:#4B3225;margin:8mm 0 2.5mm;break-after:avoid}} p{{margin:0 0 2.5mm}}
ul,ol{{margin:0 0 3mm;padding-left:5mm}} li{{margin-bottom:1.3mm}}
.v{{background:#F6EDE4;padding:5mm 6mm;border-radius:2mm}} .v p:last-child{{margin:0}} .v b.big{{font-size:15pt}}
table{{border-collapse:collapse;width:100%;margin:2mm 0 4mm;font-size:9.6pt}} thead{{display:table-header-group}}
th{{text-align:left;background:#4B3225;color:#fff;padding:2mm 2.5mm}} td{{padding:1.8mm 2.5mm;border-bottom:.3mm solid #DCCABB}}
tr{{break-inside:avoid}} .n{{text-align:right;white-space:nowrap}} a{{color:#6A4531}} .s{{font-size:9pt;color:#5C4030}}
.ph{{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm 3mm;font-size:9pt;line-height:1.35}} .ph>div{{break-inside:avoid}} .np{{break-before:page}} .ph img{{width:100%}} .pl{{break-before:page}} .pl img{{width:100%;max-height:215mm;object-fit:contain}}
</style>
<h1>Appliques murales en travertin</h1><p class="d">Étude de marché, France, 31 décembre 2026</p>
<div class="v"><p><b class="big">Verdict : 6/10, un petit test se défend</b></p>
<p>Une boutique spécialisée récente monte vite grâce à Google. En face, des appliques en travertin se vendent entre 32 et 86 € chez Leroy Merlin. Les normes électriques sont un vrai risque.</p>
<p>La réponse : une collection de 8 modèles en travertin et bois foncé, que je n'ai pas trouvés chez Leroy Merlin.</p></div>
<h2>1. La demande</h2><ul>
<li>Volume Google de « applique murale » et « applique travertin » : <b>inconnu</b>. À lire dans Google Keyword Planner.</li>
<li>Seul chiffre disponible : « applique murale sans fil », 2 900 recherches par mois, clic à 0,14 € (Semrush, 23/12/2026).</li>
<li>Tendance 2026 annoncée surtout par {a("https://ambienthome.fr/en-eu/blogs/articles/tendances-luminaires-2026","des vendeurs de luminaires")}. Rien trouvé pour 2027.</li>
<li>Saison : pas de donnée fiable. Hypothèse : plus fort en automne et en hiver.</li></ul>
<h2>2. Les boutiques concurrentes</h2>
{tab(["Boutique","Visites par mois","Google payant","Trafic sur 90 jours"],[
(a(B+"lumeo-creative.com","Lumeo"),"147 016","19 %","+259 %"),(a(B+"neutralighting.fr","Neutralighting"),"120 411","66 %","+6 %"),
(a(B+"luminairestendance.com","Luminaires Tendance"),"43 012","23 %","+104 %"),("<b>"+a(B+"korvenstudio.com","Korven Studio")+"</b>","41 728","47 %","+214 %"),
(a(B+"cielum.fr","Cielum"),"12 375","78 %","−62 %")],(1,2,3))}
<p class="s">Estimations Brandsearch, relevées entre le 21 et le 30 décembre 2026.</p>
<p><b>Korven Studio est le modèle à étudier.</b> Boutique créée en octobre 2025, avec une collection travertin. Son trafic a quand même baissé de 17 % sur les 30 derniers jours. Plusieurs petites boutiques de travertin n'ont presque pas de trafic : Vaudrun, Helidro, Le Lumineux.</p>
<h2 class="np">3. Ce que propose Leroy Merlin</h2>
{tab(["Applique en travertin","Vendeur","Prix","Décision"],lm,(2,))}
<p class="s">Prix vus dans des extraits de recherche des pages {a(LM,"applique en pierre")} et {a(LMC,"applique de chevet")}, le 31/12/2026. Ils changent souvent. Liste non complète. Le site bloque les visites automatiques : pas de photos, comparaison faite sur les descriptions.</p>
<ul><li>Dans ces annonces, le vendeur est une boutique tierce installée sur le site. Leroy Merlin fournit la vitrine.</li>
<li><b>Le tube fixe est retiré aussi :</b> Sklum vend {a("https://www.sklum.com/fr/acheter-mur/192894-applique-murale-en-travertin-et-bois-davise.html","Davise")}, un cylindre en travertin sur base en bois.</li>
<li><b>Le disque avec spot est écarté :</b> il fait double emploi avec l'Éclipse et la tête orientable.</li></ul>
<h2 class="np">4. Ta collection : pierre claire, bois foncé</h2>
<p>Un seul style pour les 8 lampes : travertin clair, bois foncé, formes simples, lumière chaude. Les modèles 1 à 6 donnent l'identité. Les 7 et 8 ont plus de preuves de vente.</p>
{cards}
<p class="s">Photos de fournisseurs, usage interne uniquement. Prix et boutiques vus dans des extraits de recherche.</p>
<ul><li><b>Limite :</b> ce sont des modèles de catalogue. Un concurrent peut acheter les mêmes demain. Ton style viendra du choix resserré, de tes photos, des noms et de la boutique.</li>
<li>Ne pas trouver un modèle ne prouve pas qu'il est absent. Vérification simple : une recherche par photo avec Google Lens avant commande.</li>
<li>Des appliques orientables en travertin et bois existent aussi sur {a("https://www.amazon.fr/Moderne-Applique-Interieur-Int%C3%A9rieur-Travertin/dp/B0F18TSYJ2","Amazon")}, et {a("https://app.brandsearch.co/product/maisondorev.fr_15966435672412","Maison d'Orev")} en vend une à 59,99 €.</li>
<li>Parchemin : vérifier l'origine du dessin avant de le vendre.</li></ul>
<h2 class="np">5. La rentabilité</h2>
{tab(["Prix de vente","Coût livré supposé","Reste avant pub","Clics possibles par vente à 0,25 €"],[("89 €","35 €","40 €","162"),("109 €","35 €","57 €","230"),("129 €","35 €","74 €","297")],(1,2,3))}
<p>Le reste tient compte des cotisations (12,3 %) et des frais de paiement. Il est calculé avant impôt sur le revenu, casse et retours. Le coût livré est une hypothèse, pas un devis. Les prix de vente se fixent après les devis, juste sous les boutiques comparables. Au-delà du nombre de clics indiqué sans vente, la pub fait perdre de l'argent.</p>
<h2>6. Le risque des normes</h2><ul>
<li>En 2015, la répression des fraudes a analysé 38 appliques murales : {a("https://www.economie.gouv.fr/dgccrf/securite-des-luminaires","9 dangereuses et 21 non conformes")}. L'enquête est ancienne et ciblée.</li>
<li>En dropshipping depuis la Chine, le vendeur est probablement traité comme {a("https://www.victorisavocat.com/blog/dropshipping-luminaires-controle-ddpp-marquage-ce-conformite","l'importateur, donc responsable")}. C'est l'avis d'un cabinet d'avocats, pas un texte officiel.</li>
<li><b>Règle retenue :</b> pas de documents CE pour le modèle exact, pas de vente.</li></ul>
<h2>7. Les prochaines étapes</h2><ol>
<li><b>Google Keyword Planner, France :</b> applique murale, applique travertin, applique murale bois, applique chevet, liseuse murale, applique tête de lit. Bon si le total atteint 10 000 recherches par mois avec un clic à 0,25 € maximum.</li>
<li><b>Agents :</b> envoyer la planche et le message à 3 à 5 agents. Bon à 35 € livré maximum par lampe, documents CE fournis.</li>
<li><b>Si les deux sont bons :</b> commander la ronde et la tête orientable, contrôler la pierre et l'emballage, puis test pub de 150 € maximum.</li></ol>
<p>Si l'étape 1 ou 2 échoue, on arrête les appliques avant d'avoir dépensé.</p>
</html>"""
out = R + "/rapports/etude-appliques-travertin"
open(out + ".html", "w").write(html.replace(" €", "\u00a0€").replace(" :", "\u00a0:"))
subprocess.run(["node", "-e", """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),g=await b.newPage();await g.goto('file://'+process.argv[1]+'.html');
await g.pdf({path:process.argv[1]+'.pdf',preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:"<div style='font:8px Arial;width:100%;text-align:center;color:#6A4531'><span class=pageNumber></span> / <span class=totalPages></span></div>"});await b.close()})()""", out], check=True)
os.remove(out + ".html")
