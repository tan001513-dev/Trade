# Produits avec verdict — recherche du 17/12/2026

Mission demandée : « 20 produits où le verdict est bon ». **Résultat honnête : 2 GO, 4 conditionnels, 14 NON** sur les 20 produits dont j'ai pu relever à la fois un prix usine et un prix de vente en France. Une trentaine d'autres ont été éliminés plus tôt : panier trop bas, recherches trop saisonnières, colis encombrant, marque incontournable.
Je ne gonfle pas la liste à 20. Un « GO » non justifié te ferait perdre ton budget publicitaire.

Calcul : `scripts/verdict20.py` → `data/verdict_produits.csv`. Demande et CPC : Semrush FR (lots 0 à 6 dans `data/semrush/`).

## 1. Règle appliquée (identique pour tous)

- **P** = prix auquel un générique peut se vendre en France : **sous** la marque d'entrée de gamme et **au niveau** des génériques déjà en vente (relevés web, colonne « ancre »).
- **Coût livré L** = prix usine × 1,6 à 2,0. C'est l'hypothèse H5 : fret, droits, TVA non récupérable, marge de l'entrepôt UE.
- **Coût max pour 15 % net** = P × 0,657 − 0,25 − CPC ÷ taux de conversion.
- **Verdicts :**
  - **GO** si même le coût livré le plus haut passe à 1 % de conversion ;
  - **CONDITIONNEL** si seul le coût le plus bas passe ;
  - **NON** sinon.

## 2. Résultats

| Verdict | Produit | Recherches/mois | P générique | Ancre de prix relevée | Coût livré est. | Coût max 15 % net (CR 1 % / 0,5 %) | Si CR 2 % |
|---|---|---|---|---|---|---|---|
| ✅ **GO** | **Extracteur de jus (vis lente)** | 49 500 | 180 € | Hurom H310A ≈ 299 € | 33–88 € | 95 / 72 € | GO |
| ✅ **GO** | **Détecteur de métaux (débutant)** | 18 100 | 130 € | Nokta Simplex Lite ≈ 250 € | 23–48 € | 58 / 31 € | GO |
| 🟠 Cond. | Jumelles 10x42 | 18 100 | 110 € | génériques $105–120 | 31–44 € | 41 / 10 € | GO |
| 🟠 Cond. | Sécateur électrique 30 mm (pro) | 8 100 | 150 € | Pellenc M32C 332 € HT | 43–113 € | 73 / 48 € | Cond. |
| 🟠 Cond. | Poste à souder MMA 200 A | 4 400 | 110 € | Awelco ≈ 139 € | 42–97 € | 42 / 12 € | Cond. |
| 🟠 Cond. | Intercom moto duo | 14 800 | 90 € | Cardo duo 96–172 € | 35–94 € | 39 / 19 € | Cond. |
| ❌ | Dashcam avant + arrière | 27 100 | 90 € | 70mai kit 109,90 € | 42–90 € | 39 / 19 € | Cond. |
| ❌ | Caméra de chasse 4G | 4 400 | 110 € | Nedis 89 €, Spypoint 129 € | 53–86 € | 45 / 18 € | Cond. |
| ❌ | Robot lave-vitre | 18 100 | 110 € | Liectroux 56 €, Hutt 169 € | 58–99 € | 40 / 8 € | NON |
| ❌ | Bateau amorceur GPS | 5 400 | 200 € | génériques 138–189 € | 130–189 € | 111 / 91 € | NON |
| ❌ | Panneau solaire 200 W | 3 600 | 140 € | DUOKU 136 € | 86–216 € | 71 / 50 € | NON |
| ❌ | Convertisseur pur sinus 2000 W | 4 400 | 120 € | génériques 110–125 € | 84–205 € | 56 / 33 € | NON |
| ❌ | Déshydrateur 10 plateaux inox | 3 600 | 180 € | détail US $130–195 | 108–234 € | 96 / 74 € | NON |
| ❌ | Polisseuse double action | 6 600 | 100 € | entrée 30–60 € | 65–126 € | 37 / 9 € | NON |
| ❌ | Tondeuse à mouton | 1 600 | 90 € | génériques 30–100 € | 55–69 € | 39 / 19 € | NON |
| ❌ | Écran portable 15,6" | 1 300 | 90 € | Asus MB166C 109,90 € | 62–117 € | 39 / 19 € | NON |
| ❌ | Longue vue, mini PC, visiophone, babyphone | — | — | voir `TOP100.md` §3 | — | — | NON |

**Éliminés sans calcul, panier < 80 € :**
- écran CarPlay (29–50 €) ;
- appareil sous vide (30–70 €) ;
- hachoir à viande (Moulinex 28–50 €) ;
- centrifugeuse ;
- blenders portables.

**Prix usine introuvable (statut inconnu) :** couveuse, poste MIG sans gaz, vision nocturne 4K, nettoyeur à ultrasons.

## 3. Pourquoi si peu de GO (cause de fond)

Sur Google Shopping France, les mêmes produits chinois sont déjà vendus par des vendeurs marketplace (Amazon, Cdiscount, Kaufland, VEVOR) **près de leur coût**. Un dropshipper paie en plus la publicité (20–30 €/vente) et un coût livré plus élevé. Il ne gagne que là où **deux conditions** sont réunies :
1. une **marque reconnue chère** sert d'ancre de prix ;
2. **peu de génériques bon marché** sont déjà en ligne.

Seuls le détecteur de métaux et l'extracteur de jus réunissent les deux dans les données.

## 4. Comment transformer ça en catalogue (sans inventer de gagnants)

Ton budget permet de tester **1 à 2 produits** (D-05) : 20 produits ne serviraient à rien au lancement. La bonne structure est **une niche, 4 à 8 références**, autour du GO choisi :
- **Niche détection :** détecteur débutant (~130 €) ; détecteur intermédiaire étanche ; pack enfant ; pinpointer et accessoires (pelle, sac, casque) en vente additionnelle. Demande liée mesurée : « détecteur de métaux or » 1 000/mois, « enfant » 590/mois, « pinpointer » 720/mois.
- **Niche jus :** extracteur vertical ; extracteur horizontal ; modèle grande goulotte ; pièces et accessoires (tamis, joints).

Chaque référence doit repasser la même règle une fois les devis reçus.

## 5. Sources des prix de vente FR relevés pendant cette recherche

**Soudure :**
- [Auchan Proweltek](https://www.auchan.fr/proweltek-poste-a-souder-a-l-arc-200-a-pw200-inverter-numerique-mallette-luxe-proweltek/pr-e7f908a0-447e-4b29-8347-8f12418de07e)
- [Hellopro inverter](https://www.hellopro.fr/fa/poste-a-souder-inverter-47432.html)
- [Bricocash GYS Easymig](https://www.bricocash.fr/p/poste-de-soudure-inverter-semi-automatique-mig/mag-160-a-gys-032255/3154020032255)
- [Meilleurtest MIG sans gaz](https://meilleurtest.fr/comparatif-poste-a-souder-mig-sans-gaz/)

**Jardin et élevage :**
- Sécateur : [Castorama Bosch EasyPrune](https://www.castorama.fr/secateur-sans-fil-sur-batterie-bosch-easyprune/4059952647401_CAFR.prd), [Réussir — sécateurs viticoles](https://www.reussir.fr/secateur-electrique-viticole-le-marche-se-diversifie)
- Tondeuse à mouton : [Decathlon Heiniger](https://www.decathlon.fr/brands/heiniger)
- Couveuse : [Mr Bricolage Borotto](https://www.mr-bricolage.fr/couveuse-automatique-lumia-16-oeufs-borotto.html), [Truffaut Covatutto](https://www.truffaut.com/couveuse-automatique-novital-covatutto-16l-pro.html)

**Pêche :**
- Bateau amorceur : [Decathlon Boatman](https://www.decathlon.fr/brands/boatman), [Kaufland FlytecRC V080](https://www.kaufland.fr/product/567978264/)

**Énergie et camping :**
- Panneau solaire : [Cdiscount 200 W](https://www.cdiscount.com/bricolage/r-panneau+solaire+souple+200w.html), [Leroy Merlin FOSSiBOT](https://www.leroymerlin.fr/produits/panneau-solaire-pliable-fossibot-sp200-200w-efficacite-23-4-revetement-etfe-pieds-reglables-vert-98678734.html)
- Convertisseur : [Cdiscount pur sinus](https://www.cdiscount.com/auto/r-1500w+convertisseur+pur+sinus+12v+220v+onduleur+transformateur.html), [Renogy 2000 W](https://fr.renogy.com/en/products/2000w-12v-pure-sine-wave-inverter-with-ups-function)

**Maison et cuisine :**
- Robot lave-vitre : [LeDénicheur](https://ledenicheur.fr/s/robots-vitres/), [Ecovacs Winbot Mini](https://www.ecovacs.com/fr/winbot-window-cleaning-robot/winbot-mini)
- Sous vide : [Klarna](https://www.klarna.com/fr/shopping/cl/cl10021/Machines-sous-vide/)
- Hachoir : [LeDénicheur](https://ledenicheur.fr/s/hachoirs/)

**Auto et vision :**
- Caméra de chasse 4G : [LeDénicheur](https://ledenicheur.fr/s/camera-de-chasse-4g/)
- Écran CarPlay : [Carter-Cash](https://www.carter-cash.com/accessoires/p/ecran-7-tactil-full-hd-compatible-carplay-et-android-28991120), [Powerplanet SWM](https://www.powerplanetonline.com/fr/swm-b600w-7-pouces-carplay-android-auto-sans-fil-noir)
- Écran portable : [Grosbill Asus MB166C](https://www.grosbill.com/asus-zenscreen-mb166c-115603)
- Vision nocturne : [Futura](https://www.futura-sciences.com/conso/comparatifs/meilleure-jumelles-de-vision-nocturne-comparatif/)
- Polisseuse : [Gamma Carpoint](https://www.gamma.be/fr/assortiment/polisseuse-a-double-action-carpoint-650-w/p/B295962)

## 6. Sources des prix usine (annonces publiques, pas des devis)

- Poste MMA : [Alibaba Lingba](https://www.alibaba.com/product-detail/Lingba-Cheap-price-MMA-welders-arc_1600690103784.html)
- Sécateur : [Alibaba 30 mm](https://www.alibaba.com/product-detail/Rechargeable-Cordless-Electric-Tree-Pruning-Scissor_1600251837497.html)
- Bateau amorceur : [Alibaba V802 Pro](https://www.alibaba.fr/product-detail/Newest-V802-Pro-160-Positions-GPS_1601418023578.html)
- Panneau solaire : [guide Alibaba 200 W](https://electronics.alibaba.com/buyingguides/200w-foldable-solar-panel-buying-guide-2026)
- Robot lave-vitre : [Global Sources](https://www.globalsources.com/Robotic-window/Window-Cleaner-1212753690p.htm)
- Caméra de chasse 4G : [Alibaba SECTEC](https://www.alibaba.com/product-introduction/SECTEC-GPS-4G-LTE-Cellular-Trail_1601239956789.html)
- Écran portable : [Alibaba portable monitors](https://electronics.alibaba.com/product/portable-monitors)
- Écran CarPlay : [Alibaba 7"](https://www.alibaba.com/product-introduction/7-inch-portable-Linux-Carplay-android_1600441180952.html)
- Polisseuse : [Made-in-China Car Shield](https://m.made-in-china.com/company-carshield/)
- Déshydrateur : [HKTDC](https://sourcing.hktdc.com/en/Product-Detail/10-Tray-Stainless-Steel-Food-Dehydrator-1Z03FGUP3)
- Tondeuse à mouton : [Alibaba](https://wocg.en.alibaba.com/product/62571919292-814721534/Factory_Sale_Sheep_Shears_Wool_Cutting_Machine_For_Sale.html)
- Convertisseur : [Alibaba UK HOULI](https://www.alibaba.co.uk/product-detail/HOULI-2000W-Pure-Sine-Wave-Inverter_10000040558540.html)
- Les autres produits sont sourcés dans `TOP100.md` §3.
