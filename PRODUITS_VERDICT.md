# Produits avec verdict — recherche du 17/12/2026 (version corrigée)

Mission demandée : « 20 produits où le verdict est bon ». **Résultat corrigé : 0 GO robuste, 6 conditionnels, 14 NON** sur 20 produits chiffrés (prix usine + prix de vente FR). Une trentaine d'autres ont été éliminés plus tôt : panier trop bas, saisonnalité, encombrement, marque incontournable.

## 0. Correction du 17/12 : biais d'ancrage

La première version annonçait **2 GO** (extracteur de jus, détecteur de métaux). C'était faux, à cause d'un biais de méthode :
- pour les produits que j'éliminais, je prenais comme prix de vente celui des **génériques** déjà en vente ;
- pour mes deux favoris, je prenais un prix calé sous la **marque** (Nokta ≈ 250 €, Hurom ≈ 299 €), soit P = 130 € et 180 €.

Relevé web des génériques réellement en vente en France :
- **Détecteur débutant :** 55–65 € (Cdiscount 57,99 / 64,99 €, Meterk MK-14 55,99 €, Buki ≈ 62 €).
- **Extracteur vis lente :** Amzchef 59,99 €, Fretta 79,99 €, Kotezu 86,99 €, Kenwood KAX720 109,90 €.

Avec **la même règle pour tous** (P = 80 € pour le détecteur, 90 € pour l'extracteur), les deux passent en **CONDITIONNEL**.

Calcul : `scripts/verdict20.py` → `data/verdict_produits.csv`. Demande et CPC : Semrush FR (lots 0 à 6 dans `data/semrush/`).

## 1. Règle appliquée (identique pour tous)

- **P** = prix auquel un générique peut se vendre en France, **au niveau des génériques déjà en vente**. La marque sert seulement de plafond.
- **Coût livré L** = prix usine × 1,6 à 2,0 (hypothèse H5 : fret, droits, TVA non récupérable, marge de l'entrepôt UE).
- **Coût max pour 15 % net** = P × 0,657 − 0,25 − CPC ÷ taux de conversion.
- **Verdicts :**
  - **GO** si même le coût livré le plus haut passe à 1 % de conversion ;
  - **CONDITIONNEL** si seul le coût le plus bas passe ;
  - **NON** sinon.
- **Qualité de l'ancre :** « mesurée » si j'ai relevé des génériques en vente en France ; « non mesurée » si P repose sur une marque ou un prix étranger. Un CONDITIONNEL à ancre non mesurée est **plus fragile** : son P est probablement trop haut.

## 2. Résultats

| Verdict | Produit | Recherches/mois | P générique | Ancre (qualité) | Coût livré est. | Coût max 15 % net (CR 1 % / 0,5 %) | Si CR 2 % |
|---|---|---|---|---|---|---|---|
| 🟠 Cond. | Extracteur de jus (vis lente) | 49 500 | 90 € | génériques FR 60–110 € (**mesurée**) | 33–88 € | 36 / 13 € | Cond. |
| 🟠 Cond. | Détecteur de métaux (débutant) | 18 100 | 80 € | génériques FR 55–65 € (**mesurée**) | 23–48 € | 25 / −2 € | Cond. |
| 🟠 Cond. | Jumelles 10x42 | 18 100 | 110 € | détail US $105–120 (non mesurée FR) | 31–44 € | 41 / 10 € | GO |
| 🟠 Cond. | Intercom moto duo | 14 800 | 90 € | Cardo duo 96–172 € (marque) | 35–94 € | 39 / 19 € | Cond. |
| 🟠 Cond.* | Sécateur électrique 30 mm (pro) | 8 100 | 150 € | Pellenc 332 € HT (marque pro) | 43–113 € | 73 / 48 € | Cond. |
| 🟠 Cond. | Poste à souder MMA 200 A | 4 400 | 110 € | Awelco ≈ 139 € (marque) | 42–97 € | 42 / 12 € | Cond. |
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

\* **Sécateur :** CONDITIONNEL seulement sur le segment pro (viticulture, 30 mm). Au prix grand public (Bosch 75–80 €), P = 80 € donne un coût max de 27 € à CR 1 %, sous le coût livré (43–113 €), donc NON. Le top 10 Google de « sécateur électrique » (Semrush, `data/semrush/organic_secateur_electrique.csv`) mélange spécialistes agricoles (agrifournitures, agrieuro, le-besson, labeche) et généralistes (Cdiscount, Darty). Les acheteurs pros veulent un SAV et une marque : risque élevé pour une boutique inconnue.

**Lecture honnête des 6 conditionnels :**
- Seuls 2 ont une ancre **mesurée** sur des génériques FR : l'extracteur et le détecteur.
  - Détecteur : il faut un coût livré ≤ 25 € pour 15 % net à CR 1 %, et c'est négatif à CR 0,5 %. Le bas de la fourchette (23 €) passe tout juste. Il n'y a aucune marge d'erreur sur la conversion.
  - Extracteur : coût livré ≤ 36 € à CR 1 % ; la fourchette basse (33 €) passe de 3 €.
- Les 4 autres reposent sur un prix de marque ou étranger. Si des génériques FR moins chers existent (probable, non vérifié), ils tombent en NON.

**Éliminés sans calcul, panier < 80 € :** écran CarPlay (29–50 €), appareil sous vide (30–70 €), hachoir à viande (Moulinex 28–50 €), centrifugeuse, blenders portables.

**Prix usine introuvable (statut inconnu) :** couveuse, poste MIG sans gaz, vision nocturne 4K, nettoyeur à ultrasons.

## 3. Contrôle « suis-je resté enfermé dans mes recherches ? »

Pour réduire ce biais, j'ai interrogé Semrush sans liste de départ :
- `phrase_fullsearch` sur « meilleur » (120 lignes) et « comparatif » (80 lignes), triés par volume, FR. Coût ≈ 4 000 u.
- Données : `data/semrush/phrase_fullsearch_meilleur.csv`, `data/semrush/phrase_fullsearch_comparatif.csv`.

Recherches produit les plus fortes, hors finance, sport et loisirs :
- aspirateur laveur (14 800) et robot aspirateur laveur (9 900) ;
- aspirateur balai (8 100) ;
- climatiseur mobile (8 100, et 6 600 « sans évacuation ») ;
- matelas (6 600, CPC 1,78 $) ;
- air fryer (5 400) ;
- parfum homme (5 400) ;
- voiture électrique (5 400).

**Tous sont dominés par des marques (Dyson, Dreame, Roborock, Ninja, Philips), encombrants, ou hors dropshipping.** Aucun nouveau candidat n'en sort. La limite : ces requêtes « meilleur/comparatif » ne montrent que la tête du marché. La longue traîne de niche reste couverte par mes lots 0–6, qui partaient de ma liste. Confiance moyenne qu'un candidat GO m'ait échappé : je n'ai pas pu explorer Google Shopping directement (bloqué par le réseau) et Brandsearch est épuisé jusqu'au ~26/12.

## 4. Conclusion structurelle (confiance moyenne-haute)

Sur Google Shopping France, les mêmes produits chinois sont déjà vendus par des vendeurs marketplace (Amazon, Cdiscount, Kaufland, VEVOR) **près de leur coût**. Un dropshipper générique paie en plus la publicité (20–30 € par vente à CR 1 %) et un coût livré plus élevé. Avec la règle appliquée de façon cohérente, **aucun produit ne passe en GO robuste** avec le modèle « dropshipping générique + Google Shopping + ~500 € ».

Ce qui ferait changer cette conclusion :
- un taux de conversion réel ≥ 2 % (inconnu ; à mesurer, voir option a) ;
- des devis fournisseurs sous le bas de mes fourchettes (inconnu ; demandes M2 et M3) ;
- un relevé Shopping montrant peu de génériques bon marché sur une requête.

### Options qui changent l'économie

| Option | Ce qui change | Inconnue | Comment la mesurer |
|---|---|---|---|
| a. Test de conversion court (≈ 150–200 € d'Ads) sur l'extracteur ou le détecteur | mesure le vrai CR au lieu de l'hypothèse 1 % | CR réel | campagne Shopping limitée, arrêt après X clics (règle à fixer à l'étape 3) |
| b. Petit stock acheté (fret maritime) | coefficient coût livré 1,6–2,0 → plus bas | coût réel DDP par 10/50 unités | devis M2/M3 en demandant DDP France 1/10/50 unités |
| c. Revendeur agréé d'une marque (ex. Nokta, Deteknix) | prix de vente à 200–300 € avec une marque connue | remise revendeur (**inconnue**) | demande de conditions revendeur (piste D1 de `fournisseurs.md`) |
| d. Revoir le modèle (canal ou type de produit) | sortir de la guerre des prix des génériques | — | décision David |

## 5. Sources des prix de vente FR relevés pendant cette recherche

**Génériques FR relevés pour la correction du 17/12 (détecteur et extracteur) :**
- Détecteur : [Cdiscount détecteur avec écran](https://www.cdiscount.com/bricolage/r-detecteur+de+metaux+or+avec+ecran.html), [Meterk MK-14 (bons-plans-malins)](https://www.bons-plans-malins.com/pas-cher-detecteur-de-metaux-meterk-mk-14-avec-ecran-lcd-simple-dutilisation/), [Buki (achatmoinscher)](https://www.achatmoinscher.com/comparateur-de-prix-Jeux-electroniques-multimedia/buki-france-detecteur-de-metaux-expert.html), [Denver MET117 (MediaMarkt BE)](https://www.mediamarkt.be/fr/product/_denver-met117-detecteur-de-metaux-159316561.html), [Futura comparatif détecteurs](https://www.futura-sciences.com/maison/comparatifs/meilleur-detecteur-de-metaux-comparatif/)
- Extracteur : [Futura Amzchef](https://www.futura-sciences.com/conso/bons-plans/guides-maison-bon-plan-extracteur-jus-amzchef-prix-casse-amazon-3980/), [Futura Fretta](https://www.futura-sciences.com/conso/bons-plans/guides-robots-cuisine-black-friday-fait-fondre-prix-extracteur-jus-fretta-50-saisir-urgence-8567/), [Futura extracteurs < 100 €](https://www.futura-sciences.com/conso/guides-achat/guides-robots-cuisine-sont-meilleurs-extracteurs-jus-moins-100-1239/), [Electroguide extracteurs Cdiscount](https://www.electroguide.com/actu/electromenager/bon-plan-les-meilleurs-extracteurs-de-jus-de-la-rentree-chez-cdiscount/), [Conforama Anybear](https://www.conforama.fr/petit-electromenager/petit-dejeuner/centrifugeuse-et-presse-agrume/extracteur-de-jus-lent-anybear-180nm-%E2%80%93-pression-a-froid-fruits-entiers-facile-a-nettoyer/p/D53014692)
- Sécateur grand public : [Cdiscount sécateur sans fil](https://www.cdiscount.com/jardin/r-secateur+electrique+sans+fil.html), [Futura bon plan sécateur Cdiscount](https://www.futura-sciences.com/conso/bons-plans/guides-jardin-ce-secateur-electrique-enchaine-coupes-broncher-cdiscount-vient-baisser-son-prix-9560/)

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

## 7. Élargissement du 17/12 (demande de David : « élargis ta vision »)

**Angle mort trouvé dans ma méthode :** 46 des 96 exclusions du TOP 100 venaient de **mes** filtres (« colis volumineux » : 37 ; « installation requise » : 9), pas des contraintes de David. Parmi eux, des produits à forte demande stable : tapis de marche 60 500/mois, rameur 22 200, banc de musculation 18 100, compresseur 27 100, table de massage 12 100.

**Nouveau lot Semrush** : 100 mots-clés jamais testés (sport, jardin, animaux, bébé, atelier, camping, beauté, musique), 1 000 u, `data/semrush/phrase_these_lot7_elargi.csv`. Au total, environ 350 produits passés au crible.

**Vérification prix usine / prix des génériques FR** (même règle, multiplicateur 1,6–2,0, **optimiste pour de l'encombrant** car le fret maritime se paie au volume) :

| Produit | Recherches/mois | Génériques FR | Prix usine | Coût livré est. | Coût max 15 % net CR 1 % / 2 % | Verdict |
|---|---|---|---|---|---|---|
| Tapis de marche | 60 500 | 110–200 € (P 150) | $53–90 | 76–162 € | 69 / 84 € | NON |
| Chaise gaming | 49 500 | 66–130 € (P 90) | $25–43 | 36–77 € | 16 / 37 € | NON |
| Banc de musculation | 18 100 | 53–100 € (P 90) | $28–40 | 40–72 € | 27 / 43 € | NON |
| Poulailler 4 poules | 60 500 | 175 € (P 175) | $146–180 | 210–324 € | 81 / 98 € | NON |
| Rameur | 22 200 | 104–170 € | inconnu | — | — | non chiffré |
| Table de massage | 12 100 | 99–148 € | inconnu (Faire $173 haut de gamme) | — | — | non chiffré |
| Cave à vin | 18 100 | Klarstein 482–806 € | — | — | — | hors fourchette 80–300 € |

**Loi observée sur ~30 produits chiffrés :** le prix des génériques en France ≈ **1,5 à 2,5 × le prix usine**. Un dropshipper a besoin d'un prix ≥ **~3 × le prix usine** pour couvrir le coût livré (×1,6–2,0) et la pub (15–30 €/vente). Le bon filtre de recherche n'est donc pas « forte demande + marge apparente », mais **« prix FR ≥ 3 × usine »**. Cela n'arrive que là où les vendeurs marketplace génériques sont absents : marque agréée, certification ou expertise qui les rebute, produit personnalisé ou assemblé (bundle), pièces et consommables de niche.

Sources des prix : voir la réponse du 17/12 et D-16.

## 8. Recherche « prix FR ≥ 3 × usine » (17/12)

Lot Semrush de 45 niches pro et passionnés (450 u, `data/semrush/phrase_these_lot8_niches_pro.csv`). 8 retenues (demande ≥ 1 000/mois, stabilité ≥ 0,4 ou forte demande) puis vérifiées sur le web :

| Niche | Recherches/mois | Prix FR relevé | Prix usine | Constat |
|---|---|---|---|---|
| Équipement snack pro (gaufrier, bain-marie, hot dog) | 1 300–5 400 | VEVOR gaufrier double 132,90 €, bubble 74,90 € ; MPM 51–69 € | $25–50 (ordre de grandeur, non relevé) | VEVOR vend déjà près du coût → même piège que les génériques |
| Salamandre pro | 4 400 | 374–1 520 € HT (marques pro) | $79–285 | Ratio ≥ 4×, mais hors fourchette 80–300 € et produit 400 V pro (SAV, installation) |
| Handpan | 18 100 | génériques VEVOR/SucceBuy 162–368 € ; marques 459–1 099 € | inconnu | Génériques déjà présents ; prix usine à obtenir |
| Urne funéraire | 5 400 (stabilité 0,66) | métal 99–130 € (Kaufland), 129–218 € (eBay) | métal inconnu (résine $2–6, non comparable) | **Seule piste où le ratio ≥ 3× est plausible** ; achat urgent → avantage au stock UE ; à confirmer par devis |

**Toujours 0 GO confirmé.** Pour l'urne funéraire (P ≈ 110 €, CPC 0,32 $), il faut un coût livré ≤ **40 €** à CR 1 % (≤ 56 € à CR 2 %).
