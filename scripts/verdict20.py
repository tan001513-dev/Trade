"""Verdict économique homogène sur tous les produits dont on a un prix usine ET un prix de vente FR relevé (recherche web 17/12/2026).
CORRECTION 17/12 : P du détecteur et de l'extracteur aligné sur les génériques FR (même règle que les autres).
P = prix réaliste d'un générique en France, sous la marque d'entrée de gamme relevée (HYPOTHÈSE argumentée, colonne 'ancre').
Coût livré L = prix usine x FX x 1,6 à 2,0 (H5). FX : 1 $ = 0,90 € ; 1 CN¥ = 0,12 €.
Coût livré max 15 % net C(cr) = P x 0,657 - 0,25 - max(CPC;0,20)/cr.
GO : L_haut <= C(1 %). CONDITIONNEL : L_bas <= C(1 %) < L_haut. NON : L_bas > C(1 %). Colonne 'si CR 2 %' pour transparence (non retenue pour décider)."""
import csv
R = [  # produit, P, usine_bas, usine_haut, devise, cpc, volume, ancre (preuve prix)
("Détecteur de métaux (débutant)",80,120,200,"CNY",0.27,18100,"génériques FR 55–65 € (Cdiscount, Meterk, Buki) ; Nokta ≈ 250 €"),
("Extracteur de jus (vis lente)",90,23,49,"USD",0.23,49500,"génériques FR Amzchef 59,99 €, Fretta 79,99 €, Kotezu 86,99 €, Kenwood 109,90 € ; Hurom ≈ 299 €"),
("Bateau amorceur GPS",200,90,105,"USD",0.18,5400,"génériques 138–189 €, Flytec 309 €, Boatman 550–1 399 €"),
("Sécateur électrique 30 mm (pro)",150,30,63,"USD",0.25,8100,"Pellenc M32C 332 € HT ; grand public Bosch 75–80 €"),
("Poste à souder MMA 200 A",110,29,54,"USD",0.30,4400,"Awelco 200 A ≈ 139 € TTC"),
("Jumelles 10x42",110,160,185,"CNY",0.31,18100,"génériques $105–120 au détail"),
("Dashcam avant + arrière",90,29,50,"USD",0.20,27100,"70mai A500s + arrière 109,90 €"),
("Intercom moto duo",90,24,52,"USD",0.20,14800,"Cardo Spirit Duo 95,65–172 €"),
("Robot lave-vitre",110,40,55,"USD",0.32,18100,"Liectroux 56 €, Hutt 169 €, Winbot Mini 145–249 €"),
("Caméra de chasse 4G",110,37,48,"USD",0.27,4400,"Nedis 4G 89 €, Spypoint Flex-M 129 €"),
("Panneau solaire pliable 200 W",140,60,120,"USD",0.21,3600,"DUOKU 136 €, ECO-WORTHY 140 €"),
("Écran portable 15,6\"",90,43,65,"USD",0.20,1300,"Asus MB166C 109,90 €"),
("Polisseuse double action",100,45,70,"USD",0.28,6600,"Carpoint 650 W 139,99 € ; entrée 30–60 €"),
("Tondeuse à mouton",90,38.5,38.5,"USD",0.20,1600,"génériques 30–100 €, Heiniger 264 €"),
("Convertisseur pur sinus 2000 W",120,58,114,"USD",0.23,4400,"génériques Cdiscount 110–125 €"),
("Déshydrateur 10 plateaux inox",180,75,130,"USD",0.22,3600,"détail US $130–195"),
("Longue vue 20-60x80",120,550,800,"CNY",0.29,6600,"détail ~$122"),
("Mini PC N100",200,86,165,"USD",0.35,18100,"marché banalisé"),
("Visiophone 7\"",120,79,97,"USD",0.25,9900,"—"),
("Babyphone vidéo 5\"",110,415,435,"CNY",0.21,14800,"—"),
]
FX = {"USD":0.90,"CNY":0.12}
def C(P,cpc,cr): return P*0.657-0.25-max(cpc,0.20)/cr
out=[]
for p,P,lo,hi,cur,cpc,vol,anc in R:
    Lb, Lh = lo*FX[cur]*1.6, hi*FX[cur]*2.0
    c1, c05, c2 = C(P,cpc,.01), C(P,cpc,.005), C(P,cpc,.02)
    v = "GO" if Lh<=c1 else ("CONDITIONNEL" if Lb<=c1 else "NON")
    v2 = "GO" if Lh<=c2 else ("CONDITIONNEL" if Lb<=c2 else "NON")
    out.append(dict(produit=p,volume=vol,P_generique=P,ancre_prix=anc,cout_livre_est=f"{Lb:.0f}-{Lh:.0f}",
                    cmax_cr1=round(c1),cmax_cr05=round(c05),verdict_cr1=v,si_cr2=v2))
out.sort(key=lambda r:({"GO":0,"CONDITIONNEL":1,"NON":2}[r["verdict_cr1"]],-r["volume"]))
w=csv.DictWriter(open("data/verdict_produits.csv","w",encoding="utf-8",newline=""),fieldnames=list(out[0]),delimiter=";")
w.writeheader(); w.writerows(out)
for r in out: print(r["verdict_cr1"],"|",r["si_cr2"],"|",r["produit"],"| P",r["P_generique"],"| L",r["cout_livre_est"],"| Cmax",r["cmax_cr1"],"/",r["cmax_cr05"])
