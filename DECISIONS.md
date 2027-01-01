# DÉCISIONS & CHIFFRES

Règle : chaque chiffre cite sa source. Une donnée absente s'écrit « inconnu », avec le moyen de l'obtenir. Les exemples illustratifs sont signalés comme tels : ce ne sont pas des données.

---

## D-01 · Données d'entrée (fournies par David, 2026-12-17)
Source : Semrush, base FR, moyenne 12 mois, CPC en USD (annonces Search).
Filtres : volume ≥ 5 000/mois, stabilité (mois min ÷ mois max) ≥ 40 %, CPC ≤ 0,80 $ ; 100 produits sur 11 catégories.

| Produit | Volume/mois | CPC | Stabilité | Statut |
|---|---|---|---|---|
| Détecteur de métaux | 18 100 | 0,27 $ | 54 % | candidat |
| Niveau laser | 22 200 | 0,35 $ | 54 % | candidat |
| Robot lave-vitre | 18 100 | 0,32 $ | 44 % | candidat |
| Intercom moto | 14 800 | 0,14 $ | inconnu | réserve |
| Dashcam | 27 100 | 0,15 $ | inconnu | réserve |
| Pistolet de massage | 14 800 | 0,65 $ | inconnu | réserve |

Inconnus : concurrence Shopping, CPC Shopping, coût fournisseur, taux de conversion, taux de retour.

## D-02 · Accès aux sources depuis l'environnement
- Semrush : connecté. Prix lus le 2026-12-17 : `phrase_this`/`phrase_these`/`phrase_organic` 10 u/ligne, `phrase_fullsearch`/`phrase_adwords` 20 u/ligne, `phrase_related` 40 u/ligne, `phrase_kdi` 50 u/ligne.
- Google Shopping et Google Trends : **inaccessibles** (`www.google.fr` refusé par le réseau de l'environnement, test du 2026-12-17). David fait le relevé manuel (PLAN 1.B et 1.C).
- Brandsearch : connecté. Ses données portent surtout sur les publicités Meta/TikTok, sans intérêt pour un modèle Google seul ; seule l'estimation de coût fournisseur peut servir.

## D-03 · Modèle économique (formules ; valeurs à remplir en 1.F)
Notations : P = prix de vente TTC payé par le client · C = coût livré (produit + port France + frais agent).

| Poste | Formule | Hypothèse | Source / confiance |
|---|---|---|---|
| Frais de paiement | 1,9 % × P + 0,25 € | Shopify Payments, carte UE | à vérifier sur la page tarifs Shopify (confiance moyenne) |
| Cotisations micro-entreprise | 12,4 % × P | 12,3 % vente de marchandises + 0,1 % CFP | URSSAF, taux 2025 ; taux 2026 à vérifier (confiance moyenne) |
| TVA | 0 si franchise en base | seuil et réforme 2025-2026 à vérifier | impots.gouv / service-public (confiance faible sur le seuil en vigueur) |
| Provision retours/SAV | r × P | r = 5 % par défaut | hypothèse, **inconnu** tant qu'aucune vente n'a eu lieu |

- **Contribution avant pub** : M = P − C − (0,019P + 0,25) − 0,124P − rP
- **CPA seuil** = M · **ROAS seuil** = P / M
- Coûts fixes hors calcul unitaire : Shopify, domaine, échantillon.

Exemple **illustratif** (C = 40 € inventé, r = 5 %) :
| Prix P | Coeff. P/C | M | CPA seuil | ROAS seuil |
|---|---|---|---|---|
| 120 € | 3,0 | 56,6 € | 56,6 € | 2,12 |
| 90 € | 2,25 | 32,4 € | 32,4 € | 2,78 |

À retenir : les cotisations (~12 %) pèsent autant qu'un tiers de la marge dans le second cas. Le brief ne les comptait pas.

## D-04 · Incohérence des règles de marge (proposition, à valider par David)
- « Prix ≥ 3 × C » ⇔ marge brute ≥ 66,7 %. « Marge ≥ 40 % » ⇔ P ≥ 1,67 × C. Les deux règles ne disent pas la même chose.
- Proposition : un produit est **GO** si (a) M ≥ 1,5 × CPA estimé, où CPA estimé = CPC Shopping estimé ÷ taux de conversion supposé de 1,5 % (hypothèse, à remplacer par les données réelles), **et** (b) P ≤ 1,15 × prix médian de la 1re page Shopping pour un article comparable. Le coefficient 3× reste un objectif, plus un filtre éliminatoire.
- Statut : **en attente de validation**.

## D-05 · Capacité statistique du budget
Avec 400–550 € de pub et un CPA de 30–60 € → 7 à 18 ventes au maximum (calcul : 400/60 ≈ 7 ; 550/30 ≈ 18). Le seuil de ~30 conversions pour Performance Max n'est pas atteignable sur le budget initial. Conséquence pour l'étape 3 : règle d'arrêt fondée sur la dépense (couper un produit sans vente après 2 × CPA seuil dépensé), qui sera chiffrée après 1.F.

## D-06 · GTIN et marque
Si l'article porte un GTIN fabricant, Merchant Center l'exige. L'offre est alors regroupée avec celles des autres vendeurs (comparaison directe des prix). Déclarer « sans GTIN » ou une marque générique pour un article qui en a un relève de la fausse déclaration (risque de suspension). Il faut demander GTIN et marque à chaque fournisseur.

## D-07 · Prérequis administratifs (action David, gratuits)
SIRET (micro-entreprise, compatible avec le statut étudiant), adresse de contact affichable, compte bancaire pour les versements, identifiant REP pour la DEEE et les piles (via le fournisseur ou une éco-organisation ; responsabilité exacte d'un revendeur en dropshipping UE → France : **confiance moyenne**, à vérifier).

## D-08 · Catalogue minimal
Une boutique mono-niche avec 5 à 15 références réduit le risque Merchant Center et augmente le panier moyen. C'est un critère du score (10 %).

---

## D-09 · Résultats Semrush du 2026-12-17 (10 rapports, ~3 400 unités consommées, 45 600 restantes)
Source : Semrush base FR. `phrase_fullsearch` donne le top 25 par volume pour 6 mots-clés têtes. `phrase_organic` donne le top 10 organique pour 4 mots-clés. Données brutes dans `data/semrush/`. Segmentation produite par `scripts/segmente.py` à partir de règles lexicales explicites, résultat dans `data/segmentation.csv`.
Limite : les volumes de variantes proches se recoupent en partie. Ce sont des ordres de grandeur, pas des sommes exactes.

### Où va la demande (top 25, hors mot-clé tête)
| Produit | Tête | Générique hors tête | Marque/enseigne | Avis/tests | Part marque/enseigne hors tête |
|---|---|---|---|---|---|
| Dashcam | 27 100 | 30 890 | 6 140 | 1 310 | 15 % |
| Robot lave-vitre | 18 100 | 13 780 | 6 380 | **19 200** | 16 % |
| Intercom moto | 14 800 | 8 860 | 1 870 | 1 730 | 15 % |
| Détecteur de métaux | 18 100 | 8 390 | 1 400 | 580 | 12 % |
| Niveau laser | 22 200 | 8 070 | **16 020** | 0 | **63 %** |
| Pistolet de massage | 14 800 | 1 350 | 3 110 | 1 270 | **50 %** |

### Qui occupe le top 10 organique
- Détecteur de métaux : 6 boutiques spécialisées sur 10 (maisondeladetection, detecteurs.fr, loisirs-detections, hyperprotec, mr-detecteur, inventumdetector), plus Cdiscount et Leroy Merlin. Marché d'experts, déjà tenu par des spécialistes.
- Niveau laser : Leroy Merlin (×2) et 5 distributeurs d'outillage professionnel (btpmat, maxoutil, legallais, master-outillage, faucheux). Acheteurs fidèles aux marques et aux enseignes.
- Robot lave-vitre : Boulanger, Ecovacs, 60 Millions (test publié le 2026-09-30) et **2 boutiques mono-niche (v3clean.fr #2, zenvitre.fr #7)**. Le modèle « petite boutique spécialisée » existe et se classe ; il y a donc aussi déjà des concurrents de ce type.
- Intercom moto : enseignes moto (Dafy, Motoshopping, Motoblouz, Teamaxe, Packmoto, RAD), **une fiche Amazon d'intercom générique en #3**. Le produit sans marque est accepté par l'acheteur.

### Signaux par produit
- **Niveau laser : éliminé provisoirement.** 63 % de la demande hors tête vise une marque ou une enseigne (Bosch 3 490, Leroy Merlin 3 780, Lidl/Parkside 3 200, Brico Dépôt 2 050). Le top 10 est tenu par des enseignes et des distributeurs pro. Seul segment générique : 360°, rotatif, extérieur (~3 670/mois).
- **Pistolet de massage : éliminé.** CPC le plus élevé (0,65–0,91 $), demande ancrée sur Decathlon, Action et Lidl (bas prix), peu de longue traîne générique (1 350).
- **Robot lave-vitre :** prix naturellement dans la fourchette 80–300 € (à confirmer par le relevé Shopping). Un tiers du volume total relevé (19 200) porte sur des avis ou tests (UFC, 60 Millions, « meilleur »). L'acheteur compare avant d'acheter, la preuve de qualité est donc décisive. Segment « sans fil » : 5 200/mois.
- **Intercom moto :** CPC le plus bas (0,13–0,20 $). Segment « duo » de 1 510/mois : un pack de 2 permet de monter le panier dans la fourchette 80–300 €. Le Code de la route interdit les écouteurs en conduite mais tolère les systèmes intégrés au casque (décret 2015-743 ; confiance moyenne, à vérifier sur Légifrance).
- **Détecteur de métaux :** demande « prix » d'environ 1 220/mois (intention transactionnelle selon Semrush), segment enfant de 590 avec un pic en décembre. Concurrence d'experts. Mention légale dans la publicité : non confirmée (voir D-10).
- **Dashcam :** plus gros volume générique (30 890 hors tête) et CPC très bas (0,15 $). Mais le prix courant est probablement < 80 € (**inconnu** : à vérifier par le relevé Shopping). Seuls les segments haut de gamme (360°, avant/arrière, moto 1 900/mois) entrent dans le cahier des charges.

### Classement provisoire (avant relevé Shopping et devis ; confiance **faible à moyenne**)
1. Robot lave-vitre · 2. Intercom moto (pack duo) · 3. Détecteur de métaux · 4. Dashcam haut de gamme · éliminés : niveau laser, pistolet de massage.
Ce qui ferait changer le classement : un prix médian Shopping < 80 € ou une majorité d'offres Amazon/enseignes sur la 1re page ; un coût fournisseur UE qui ne laisse pas une contribution ≥ 1,5 × CPA estimé.

### Remarques de méthode
- L'intention calculée par Semrush classe « niveau laser » et « robot lave vitre » en *informationnel*. C'est un classement automatique : à ne pas prendre au pied de la lettre pour des requêtes de produit.
- Les codes de fonctionnalités SERP renvoyés (3, 5, 7, 9, 13, 20, 21, 34, 36, 52…) n'ont pas été interprétés, faute de légende fiable. La présence d'un bloc Shopping reste à constater dans le relevé manuel.
- Les mêmes chiffres d'unités figuraient dans les 6 réponses lancées en parallèle (3 000 consommées, 46 000 restantes). C'était donc le total du lot. Total cumulé : 49 000 → 45 600.

---

## D-10 · Approvisionnement et réglementation (recherche web du 2026-12-17)
Détail et sources dans `fournisseurs.md`.
- **Aucun fournisseur trouvé ne publie à la fois stock UE, prix de gros et dropshipping** pour les 3 finalistes. Le coût livré reste **inconnu** pour les 3 produits jusqu'aux devis.
- BigBuy : abonnement non publié ; montants contradictoires selon des sources tierces (69 à 120 €/mois + 89 à 90 € d'entrée). Exclu sauf accord explicite de David.
- CJdropshipping : entrepôts UE annoncés, mais le stock UE est à vérifier par SKU ; aucun robot lave-vitre en stock UE confirmé.
- Signal prix : un intercom Freedconn est vendu 40,10 € au détail (OX.ee, Estonie). Un intercom générique seul ne tiendrait pas le plancher de 80 € : il faut un pack duo ou un modèle haut de gamme. **À confirmer par le relevé Shopping.**
- Option hybride : quelques unités achetées sur Faire (Eziclean y est), paiement possible à 60 jours selon l'éligibilité du compte, expédition par David. Elle respecte « stock UE, ≤ 5 j » et produit des photos maison ; coût en temps d'environ 15 min/commande.

### Réglementation
- **GPSR (règlement UE 2023/988, applicable depuis le 13/12/2024)** : la fiche en ligne doit identifier le fabricant et, pour un produit hors UE, une personne responsable établie dans l'UE ; elle doit aussi porter les avertissements de sécurité. Confiance haute sur l'obligation. À exiger du fournisseur (question 4 des messages).
- **Détecteur de métaux** : utiliser un détecteur pour rechercher des objets archéologiques sans autorisation préfectorale est interdit (Code du patrimoine L542-1, source ministère de la Culture). **Correction :** j'avais affirmé une obligation de mention dans la publicité (L542-2) avec une confiance haute. La recherche ne l'a pas confirmée : confiance abaissée à moyenne, à lire sur Légifrance avant toute fiche produit.
- **Intercom moto** : le décret 2015-743 (art. R412-6-1 du Code de la route) interdit tout dispositif émettant un son porté à l'oreille. Selon des sources secondaires (LegiPermis), les systèmes intégrés au casque restent autorisés. Confiance moyenne, texte consolidé à lire sur Légifrance. La fiche produit devra le dire sans exagérer.
- Produits radio (intercom) : la conformité relève de la directive RED en plus du marquage CE.

---

## D-11 · Top 20 élargi (2026-12-17) – détail dans `TOP20.md`
- Brandsearch : 2 requêtes restantes sur 5 000 ce mois-ci, dépassement désactivé, renouvellement vers le 26/12. **Non utilisé.** Ses données portent surtout sur les pubs Meta/TikTok, à réserver à la vérification des finalistes (prix, saturation, coût fournisseur).
- Semrush : `phrase_these` sur 100 mots-clés (1 000 u) + `phrase_organic` top 10 sur 25 mots-clés (2 500 u). Restant : 42 100 u. Total de la session ≈ 6 900 u.
- Score : 6 critères, dont 4 mesurés (demande, CPC, stabilité, boutiques spécialisées en top 10 = 65 % du poids) et 2 estimés (prix naturel, risque = 35 %). Test de sensibilité sur les seuls critères mesurés : noyau stable = détecteur de métaux, extracteur de jus, pressothérapie, intercom moto, babyphone, dashcam.
- **Correction :** le robot lave-vitre passe du n°1 provisoire (D-09) au rang 13 (16 en mesuré seul).
- Finalistes à vérifier (relevé Shopping + devis) : extracteur de jus, détecteur de métaux, pressothérapie, intercom moto (pack duo), babyphone.
- Limite : aucune donnée de marge ; le top 10 organique sert d'indicateur pour Shopping, sans le mesurer.

---

## D-12 · TOP 100 et contrôle des coûts (2026-12-17) – détail dans `TOP100.md`
- Périmètre : 206 mots-clés produits (Semrush FR `phrase_these`, 5 lots), 96 éliminés (37 volumineux, 24 demande < 1 000, 12 ultra saisonniers, 10 panier < 90 €, 9 installation, 2 panier > 300 €, 1 B2B, 1 intention applications), 110 classés.
- Nouveau critère « économie » (30 % du score) : coût livré maximal pour garder 15 % net = P × (1 − 19,3 %) − 0,25 − CPA − 15 % × P, avec CPA = CPC / CR (1 %, pessimiste 0,5 %). P est **estimé**.
- Top 10 du score : détecteur de métaux 88, extracteur de jus 86, dashcam 86, intercom moto 85, jumelles 83, longue vue 81, mini PC 79, micro cravate 79, visiophone 78, babyphone 77.
- Contrôle des prix usine (annonces publiques, pas des devis ; H5 : coût livré UE = usine × 1,6 à 2,0 ; H6 : 1 $ = 0,90 €, 1 CN¥ = 0,12 €) :
  - tiennent si le prix Shopping est atteint : détecteur (prix minimal viable 77–115 € à CR 1 %), extracteur (86–170 €), intercom paire (83–173 €), dashcam entrée (94–168 €), jumelles (94–115 €) ;
  - cassent : longue vue (205–337 €), mini PC (242–506 €), visiophone (212–304 €), babyphone (154–191 €, une seule source).
- **Corrections :**
  - les prix de vente estimés pour l'optique générique sont probablement trop hauts d'environ 40 % (détail US $105–122) ; jumelles et longue vue sont surévaluées dans le score ;
  - la pressothérapie, finaliste en D-11, tombe au rang 54 (score 66) : son CPC (0,77 $) donne un CPA estimé de 77 € à CR 1 %.
- Décision proposée (en attente de David) : relevé Shopping sur détecteur, extracteur, intercom duo, dashcam, jumelles, puis règle GO si prix médian ≥ prix minimal viable à CR 0,5 %.
- Semrush : ≈ 4 100 u pour ce tour ; ≈ 39 000 u restantes au dernier relevé. Brandsearch non utilisé (quota épuisé).

---

## D-13 · Concurrence des 5 finalistes (2026-12-17) – détail dans `CONCURRENCE.md`
- Semrush : `domain_rank` sur 24 concurrents du top 10 organique (≈ 1 850 u), `domain_shopping` sur 10 domaines (≈ 2 760 u ; 7 sans données), `phrase_adwords` sur 5 mots-clés (sans données). Total ≈ 4 600 u. Solde réel relevé ensuite : 38 000 u (mon estimation de 35 000–37 700 était trop basse).
- Taille des concurrents (trafic organique max / médiane) : détecteur 35,6 k / 6 k (1 seul annonceur Ads, 68 $/mois) ; extracteur 170 k / 45 k (mathon.fr 2 386 $/mois d'Ads) ; intercom 436 k / 42 k (Dafy, Motoblouz) ; dashcam 36,5 k / 5,3 k ; jumelles 140 k / 61 k (knivesandtools 760 $/mois).
- Critère ajouté, le **parapluie de prix** : prix d'entrée de la marque la moins chère comparé au coût livré du générique.
  - Détecteur : Nokta Simplex Lite ≈ 248–253 € ; spécialistes en Shopping sur Minelab, XP, Garrett à 398–9 999 €.
  - Extracteur : Hurom H310A ≈ 299 €.
  - Intercom : Cardo Spirit Duo 172 € (Dafy), 95,65 € (Kaufland, à vérifier).
  - Dashcam : 70mai avant + arrière 110–120 €.
  - Jumelles : marque d'entrée inconnue.
- **Correction de classement :** l'intercom moto (n°4 du TOP 100) et la dashcam (n°3) sont rétrogradés. Une marque reconnue y est vendue à un prix qui ne laisse pas de marge à un générique (coût livré max à P = 90 € : 39 € à CR 1 %, 19 € à CR 0,5 %, pour un coût estimé de 35–94 €). Les jumelles sont rétrogradées aussi (concurrence forte, marge tendue).
- Classement après concurrence : 1. détecteur de métaux, 2. extracteur de jus. Confiance moyenne : le relevé Shopping (part d'offres génériques) peut le renverser.
- Ajouts : 10 % des recherches « détecteur » portent sur la location (à exclure en mots-clés négatifs) ; parts de recherches de marque : détecteur 15 %, intercom 15 %, dashcam 23 %.

---

## D-14 · Recherche « 20 produits GO » (2026-12-17) – détail dans `PRODUITS_VERDICT.md`
- Semrush : 2 lots de 30 mots-clés de niche + contrôle centrifugeuse (≈ 620 u). Solde : 37 420 u. Recherche web : prix usine et prix FR pour ~25 produits.
- Règle unique (`scripts/verdict20.py`) : P du générique placé sous la marque d'entrée de gamme relevée ; coût livré = usine × 1,6–2,0 ; GO si le coût livré haut ≤ coût max 15 % net à CR 1 %.
- **Résultat : 2 GO** (extracteur de jus à vis lente, détecteur de métaux débutant), **4 conditionnels** (jumelles, sécateur électrique pro, poste à souder MMA, intercom duo), 14 NON. Une trentaine de produits éliminés en amont (panier, saisonnalité, encombrement, marque).
- Je n'ai pas complété artificiellement la liste à 20. Cause de fond : des génériques sont déjà vendus près de leur coût par des vendeurs marketplace ; seuls gagnent les produits avec une marque chère comme ancre et peu de génériques en ligne.
- Recommandation : un mono-niche de 4–8 références autour d'un GO (détection ou jus), validé par le relevé Shopping et les devis.

---

## D-15 · Correction d'objectivité : 0 GO robuste (2026-12-17) – remplace le résultat de D-14
- Déclencheur : David signale que je semble « limité à mes recherches précédentes ». Vérification faite : **il avait raison sur un point précis.**
- **Biais trouvé :** pour les produits éliminés, P = prix des génériques en vente ; pour mes deux favoris, P calé sous la marque (détecteur 130 € vs Nokta ≈ 250 € ; extracteur 180 € vs Hurom ≈ 299 €). La règle n'était pas appliquée de la même façon à tous.
- **Mesure (recherche web) :** génériques FR en vente :
  - détecteur 55–65 € (Cdiscount 57,99/64,99 €, Meterk MK-14 55,99 €, Buki ≈ 62 €) ;
  - extracteur Amzchef 59,99 €, Fretta 79,99 €, Kotezu 86,99 €, Kenwood KAX720 109,90 €.
  - Sources dans `PRODUITS_VERDICT.md` §5.
- **Recalcul** (`scripts/verdict20.py`, P détecteur 80 €, P extracteur 90 €) :
  - détecteur : coût max 25 € à CR 1 % (−2 € à CR 0,5 %) pour un coût livré estimé 23–48 € → CONDITIONNEL ;
  - extracteur : coût max 36 € (13 €) pour 33–88 € → CONDITIONNEL ;
  - **Résultat : 0 GO, 6 CONDITIONNELS** (extracteur, détecteur, jumelles, intercom, sécateur pro, poste MMA), 14 NON.
  - Sur les 6, seuls détecteur et extracteur ont une ancre mesurée sur des génériques FR. Les 4 autres reposent sur un prix de marque ou étranger, donc probablement surévalués.
- **Sécateur :** CONDITIONNEL seulement au prix pro (150 €). Au prix grand public (80 €), il est NON. Top 10 Google mixte : spécialistes agricoles + Cdiscount/Darty (`phrase_organic`, 100 u).
- **Contrôle d'exploration sans liste de départ :** `phrase_fullsearch` « meilleur » (120 l.) et « comparatif » (80 l.), ≈ 4 000 u. Les requêtes produit les plus fortes sont aspirateur laveur/robot, aspirateur balai, climatiseur mobile, matelas, air fryer : marques dominantes ou encombrant. Aucun nouveau candidat. Limite : ne couvre que la tête du marché.
- **Conclusion (confiance moyenne-haute) :** avec la règle appliquée de façon cohérente, le modèle « dropshipping générique + Google Shopping + ~500 € » n'a **aucun GO robuste** sur les données actuelles. Ce qui ferait changer la conclusion : CR réel ≥ 2 %, devis sous le bas des fourchettes, ou relevé Shopping montrant peu de génériques bon marché.
- **Options à trancher par David :**
  - a. test de CR court ;
  - b. petit stock en fret maritime ;
  - c. revendeur agréé d'une marque (remise inconnue) ;
  - d. revoir le modèle.
- Semrush : ≈ 4 100 u ce tour ; **solde 33 320 u**.

---

## D-16 · Élargissement (2026-12-17)
- Angle mort corrigé : 46 exclusions venaient de mes filtres « volumineux / installation ». Réévalués.
- Nouveau lot Semrush de 100 mots-clés (1 000 u). **Solde 32 320 u.**
- Tapis de marche, chaise gaming, banc de musculation et poulailler sont **NON**, même avec un multiplicateur de coût optimiste. Rameur et table de massage : prix usine inconnu.
- Loi observée : prix générique FR ≈ 1,5–2,5 × prix usine ; il faudrait ≥ 3 ×. **Toujours 0 GO.** Confiance haute sur le motif, moyenne sur l'exhaustivité (pas d'accès direct à Google Shopping).
- Prochain filtre proposé : chercher les produits où prix FR ≥ 3 × prix usine (marque agréée, certification, bundle/personnalisation, pièces de niche).

---

## D-17 · Recherche ciblée « prix FR ≥ 3 × usine » (2026-12-17)
- Semrush : 45 niches pro et passionnés (450 u). **Solde 31 870 u.**
- Équipement snack pro : VEVOR y vend déjà près du coût. Salamandre : hors fourchette de prix. Handpan : génériques présents.
- Urne funéraire (5 400/mois, très stable) : seule piste où le ratio est plausible. Seuil : coût livré ≤ 40 € à CR 1 %. Prix usine du métal inconnu → devis nécessaire.
- Toujours 0 GO confirmé : le verdict « oui » dépend désormais d'un devis fournisseur, pas d'une recherche de plus.

## D-18 · Boutique d'aperçu « Signal Terre » (2026-12-20)
- **Décision David** : reproduire la méthode de la vidéo analysée (niche → produit → marque → boutique) avec la niche détection ; nom choisi : « Signal Terre ».
- **Fait** (Shopify, boutique d'aperçu non sauvegardée) :
  - 6 produits actifs : Pack Découverte 109 €, détecteur débutant 79 €, détecteur étanche 179 €, pinpointer 34 €, pelle 19 €, sac 14 €.
  - Thème : palette sable/vert forêt/cuivre, titres en Archivo gras, texte en Work Sans, accroche en français.
- **Les prix sont des cibles provisoires.** Seuils de coût livré max à CR 1 % (D-17) : pack 38 €. Aucun devis reçu → verdict toujours CONDITIONNEL ; STOP 1 non atteint.
- **Manque** :
  - aucune photo, en attente des fiches fournisseur ;
  - caractéristiques techniques « à compléter » ;
  - langue principale de la boutique en anglais (boutons « Add to cart », « Products ») : à passer en français dans l'admin après la sauvegarde ;
  - aucun compte Google Ads ni Merchant Center créé ;
  - rien payé, rien publié.

## D-19 · Détecteur « expert » : pas maintenant (2026-12-20, proposition, en attente de David)
- Demande (Semrush, fichiers data/semrush) : « détecteur de métaux professionnel » 1 000/mois (CPC 0,45 $), « professionnels » 480, « détecteurs … professionnel » 390, « garrett » 260, « profondeur 10m » 320.
- Offre : les vrais modèles experts sont des marques (Minelab Vanquish 398–628 €, XP, Garrett ; Semrush `domain_shopping`). Ils sortent de la fourchette 80–300 € et exigent le statut de revendeur. Seul modèle de marque dans la fourchette : Nokta Simplex Lite ≈ 248–253 € (CONCURRENCE.md).
- Calcul à P = 249 €, CPC 0,41 €, CR 1 % : coût livré max **≈ 123 €** (≈ 49 % du prix public). Remise revendeur : **inconnue**. Il faut demander les conditions revendeur à Nokta / Deteknix (piste D1).
- Vendre un générique sous le nom « expert » ou « profondeur 10 m » : refusé (allégation trompeuse, règle de David).
- Règle : on ajoute le modèle seulement si coût livré ≤ 123 €, en dropshipping ou sans minimum de commande qui mangerait le budget.

## D-20 · Gamme réduite + fournisseurs (2026-12-20)
- **Décision David :** retirer le détecteur étanche intermédiaire. Produit archivé dans Shopify (réversible). La gamme compte désormais 5 produits.
- **Fournisseurs** (détail dans `fournisseurs.md`, section 2026-12-20) :
  - contact 1 : Tianxun (fabricant, Alibaba, message M4) ;
  - contact 2 : Nokta (programme revendeur) ;
  - écartés : vidaXL, VEVOR, BigBuy (abonnement ou marge impossible).
- Aucun fournisseur trouvé ne publie à la fois un stock UE, un prix et du dropshipping pour un détecteur de sol. Option réaliste : petit stock en France, ce qui coûte du budget avant la pub.

## D-21 · Nom et persona (2026-12-20, proposition)
- Persona : `PERSONA.md`. Cible n° 1 : débutant prudent (≈ 20 760 recherches larges + 1 800 prix/comparatif + 1 140 ancrées enseigne). Cible n° 2 : cadeau enfant (590, CPC 0 $). Hors cible : location, or, « pro ».
- Noms proposés par David :
  - « Metal Slayer » déconseillé : SLAYER est une marque du groupe, 8 dépôts USPTO (statut UE inconnu), et le ton agressif ne colle pas au persona.
  - « Metal Hunter » : aucune marque trouvée en recherche web rapide, mais nom générique, proche de Bounty Hunter (marque de détecteurs) et de « Treasure Hunter » (générique MD4030 vendu sur Shein).
  - Recommandation : garder Signal Terre.
  - Vérification à faire dans tous les cas : bases INPI et EUIPO, classes 9 et 35, plus disponibilité du domaine.
- Semrush : le compte n'a plus d'unités API (réponse `no_api_units` du 2026-12-20). Aucune nouvelle requête possible sans recharge.

## D-22 · Site « Le Kit » construit (2026-12-20)
- **Choix délégué par David :** nom Signal Terre, direction « Le Kit » avec le guide de la direction « Carnet de terrain ».
- **Accueil, de haut en bas :**
  - héros vert forêt mettant en avant le pack ;
  - « Quatre pièces, un seul colis », avec la comparaison « acheté séparément 146 € / pack 109 € » calculée sur les prix réels, sans prix barré (règles françaises sur le prix de référence) ;
  - guide en 4 étapes (ancre #guide) ;
  - FAQ légale citant L542-1 et L531-14 du Code du patrimoine, plus le droit de rétractation de 14 jours (ancre #faq) ;
  - catalogue.
- **Fiche produit :**
  - réassurance sous le bouton : rétractation 14 j, paiement sécurisé, lien vers le guide ;
  - lien « Où a-t-on le droit de chercher ? ».
- **Langue :** la langue principale de la boutique est l'anglais et ne peut pas être changée depuis l'API. Les textes du thème ont donc été mis en français dans `en.default.json`. Menus renommés : Accueil, Boutique, Contact, Recherche.
- **Restent en anglais :** « Privacy policy » (titre de la politique, à rédiger en français dans l'admin) et « Powered by Shopify ».
- **Volontairement absent :**
  - délai de livraison (non confirmé par un fournisseur) ;
  - avis clients (aucune vente) ;
  - photos (en attente du fournisseur).

## D-23 · Détecteur « un peu plus haut de gamme » (2026-12-20)
- Demande de David : ajouter un détecteur au-dessus du débutant (équivalent de l'intermédiaire archivé en D-20).
- Générique milieu de gamme (étanche, LCD, discrimination) : prix affiché 120–160 $ (Cheebo, extrait de recherche, non vérifié). Coût livré ≈ 173–288 € (× 0,9 × 1,6–2,0). Même à 299 €, le plafond à CR 1 % est ≈ 176 € : ne passe qu'au prix de 50 pièces (≈ 6 000 $). **NON.**
- Seule option crédible : Nokta Simplex Lite via le programme revendeur (D-19 : coût livré ≤ 123 € pour 249 €). Option secondaire : demander à Tianxun le prix de son modèle supérieur (MD-6350 / T11) dans le message M4.
- Le produit « Détecteur étanche intermédiaire » reste archivé tant qu'aucun devis ne le rend rentable.

## D-24 — Guide débutant et obligation L542-2 (2026-12-20)
- Le guide est publié et le fichier source est dans guide/.
- **Constat juridique** : l'article L542-2 du Code du patrimoine impose que la publicité ou la notice des détecteurs rappelle L542-1, les sanctions encourues et les motifs de la règle. Cela concerne les fiches produit et la publicité Signal Terre.
  - Confiance élevée sur l'existence de l'obligation.
  - Confiance moyenne sur la façon de l'appliquer à une annonce Shopping courte (un lien vers le rappel est probablement nécessaire) ; à valider.
- Relevé Shopping (CONCURRENCE.md) : le pack à 109 € se trouve entre VEVOR à 69 € et les premières marques à 149–198 €. Le pack reste CONDITIONNEL.

## D-25 — Méthode de la vidéo appliquée à un autre produit (2026-12-20)
Relu la transcription complète de la vidéo.

**Méthode de la vidéo :**
1. Choisir des produits « autour de soi » : maison, cuisine, salle de bain.
2. Lister 20 best-sellers Amazon et Google dans une niche, hors alimentation.
3. Valider par le volume Semrush.
4. Prendre le best-seller AliExpress « même s'il coûte cher ».
5. Faire une boutique mono-produit.
6. Faire la DA à partir des concurrents.
7. Faire le CRO, puis Google Ads.

L'auteur dit lui-même qu'il saute la veille concurrentielle, le CPC, la validation et le vrai sourcing (renvoyés à « la prochaine vidéo »), et qu'en lançant tel quel on peut perdre de l'argent.

**Test des meilleurs produits maison de nos données Semrush :**
- **Extracteur de jus** (49 500/mois) : AliExpress 78,25 € (BlitzHome) à 130,56 €, VEVOR 123,63 € (recherche web du 20/12) ; génériques FR 59,99 € (Amzchef) à 109,90 €. Prix d'achat ≥ prix de vente → **NON** en sourcing AliExpress.
- **Nettoyeur vapeur** (60 500/mois) : génériques FR 25–43 € (vapeur à main, eBay) et 70–110 € (Sencor 69,99 €, Redroad 109,99 €). Le prix AliExpress n'a pas été trouvé ; le cas probable est le même que l'extracteur (non vérifié).
- **Purificateur d'air** (33 100/mois) : Levoit 50–130 € en France, Xiaomi 3C 49 € sur AliExpress (promo). **NON** probable.

**Constat :** les produits du quotidien sont la zone où Amazon et les marques chinoises vendent déjà en France près du prix chinois. Le conseil « produits autour de toi » y mène tout droit.

La seule façon de garder la méthode est un sourcing au prix usine via un agent (CJ ou un agent privé), avec la règle : prix Shopping FR médian ≥ ~3 × coût d'achat.

## D-26 — Option B : tri des produits maison (2026-12-20)
- **Règle :** coût livré max = P × 0,657 − 0,25 − CPC ÷ CR, avec CR = 1 %.
- **Coût livré :** usine $ × 0,9 × 1,6–2,0.
- **Sources :** volumes et CPC Semrush FR (data/top100_scores.csv) ; prix FR et usine relevés par recherche web le 20/12.

| Produit | Vol. | CPC $ | Prix génériques FR | P retenu | Coût max CR 1 % / 0,5 % | Usine | Coût livré | Verdict |
|---|---|---|---|---|---|---|---|---|
| Platine vinyle | 40 500 | 0,20 | 59,98–135,99 € (FYDEE, Metronic, Muse, Lenco) | 90 € | 38,9 / 18,9 € | $19–37 (MOQ 100–500) | 27–67 € | CONDITIONNEL (pic à Noël, stab. 29 %) |
| Pressothérapie | 22 200 | 0,77 | 99,99 € (Decathlon) à 189,99 € (Prime Fit King) | 140 € | 14,7 / négatif | $69–110 (1 pc), $76–89 en volume | 99–198 € | NON (et allégations santé risquées) |
| Cadre photo numérique | 12 100 | 0,18 | 69,95–110 € | 80 € | 32,3 / 12,3 € | inconnu | inconnu | NON probable (stab. 16 %, Noël) |
| Humidificateur | 33 100 | 0 | 26,90–26,99 € (Cecotec, Deerma), 110–120 € (Dreo, Solnan) | < 80 € | — | — | — | NON (panier trop bas) |
| Brosse soufflante | 33 100 | 0,21 | Babyliss, Philips 42–55 € | < 80 € | — | — | — | NON (panier trop bas, marques) |
| Interphone / visiophone sans fil | 8 100 | 0,17 | 39,90–109,90 € | 80 € | — | $71–87 (visiophone, D-15) | 114–175 € | NON |
| Extracteur, nettoyeur vapeur, purificateur | — | — | voir D-25 | — | — | — | — | NON |

- **Non chiffrés, NON probable (non vérifié) :**
  - colis lourds : mini four, machine à pain ;
  - panier < 80 € probable : cuiseur vapeur, machine sous vide, moulin à café, plaque induction.
- **Bilan B : 0 GO, 1 CONDITIONNEL** (platine vinyle). Son profil est le même que celui du pack détecteur : génériques Amazon à 60–90 € avec avis, et le bas de la fourchette de coût passe tout juste.
- **Décision proposée :** rester sur Signal Terre (le site est déjà prêt) en attendant le devis Tianxun ; la platine vinyle sert de réserve.

## D-27 — Niches peu couvertes par les génériques Amazon (2026-12-20)
- **Méthode :**
  - candidats tirés de nos lots Semrush déjà payés (lots 5, 6, 7, 8) ;
  - filtres : demande ≥ 3 000/mois, stabilité ≥ 40 %, panier 80–300 € ;
  - vérification web : qui vend en ligne (spécialistes ou marketplaces), prix FR, prix usine.
  - Semrush est sans unités : le nombre de spécialistes dans le top 10 n'a pas été mesuré pour ces mots-clés.

| Niche | Vol. | CPC $ | Stab. | Qui vend (web 20/12) | Prix FR | P | Coût max CR 1 % / 0,5 % | Usine | Statut |
|---|---|---|---|---|---|---|---|---|---|
| Handpan | 18 100 | 0,39 | 54 % | spécialistes (Thomann, Bax, Instruments du Monde, Kirstein) ; générique VEVOR 164,90 € (Kaufland) | 165 € puis rien jusqu'à 459–498 € (Startone), 749 € (Sela) | 279 € | 144 / 105 € | inconnu : « entrée de gamme usine $200–500 » (blog vendeur Alibaba), détail eBay $129–199 | À CHIFFRER : passe si l'usine est ≤ ~$100 avec un accordage correct |
| Urne funéraire | 5 400 | 0,32 | 66 % | marketplaces (Kaufland, eBay), pas d'Amazon visible dans les résultats | mini céramique 35–42 €, métal 99–109 €, bois 149 € | 99 € | 32,8 / 0,8 € | Inde, laiton $12–35 (IndiaMART, TradeIndia MOQ 12) | CONDITIONNEL (129 € → 52,5 / 20,5 €) |
| Salamandre (pro CHR) | 4 400 | 0,65 | 66 % | non vérifié (probablement Expondo/VEVOR) | — | — | — | — | non traité |
| Valise diagnostic auto | 5 400 | 0,33 | 67 % | marques Autel/Launch | — | — | — | — | non traité (marques) |

- **Écartés (stabilité < 40 % ou génériques bon marché) :** couteau japonais (30 %), tongue drum, bol tibétain, tour de potier, fumoir, terrarium, machine à glace italienne.
- **Lecture :** le handpan est la seule niche où l'on voit un vrai trou de prix entre le générique (165 €) et le spécialiste (≥ 459 €). Son risque : la qualité d'accordage, donc les retours, et un gros colis.

## D-28 — Recherche élargie, niches peu couvertes par Amazon, suite (2026-12-20)
- **Semrush :** appel phrase_these (45 mots-clés) refusé, no_api_units. Volumes inconnus pour les nouveaux candidats.
- **Reddit :** la recherche web ne remonte rien d'exploitable. Amazon : pas d'accès direct aux pages ; présence jugée via les résultats web.

| Candidat | Qui vend | Prix FR | P | Coût max CR 1 % (CPC supposé) | Usine | Coût livré | Statut |
|---|---|---|---|---|---|---|---|
| Loupe électronique (basse vision) | spécialistes basse vision, Kaufland (VEVOR 5" 258,99 €), marques 400–1 080 € | ≥ 259 € (générique) | 199 € | ~100 € (CPC 0,30 supposé) | inconnu (détail US ViSee 4,3" $149–161) | inconnu | À CHIFFRER, meilleur potentiel. Statut dispositif médical (CE/MDR) à vérifier. |
| Porte poulailler automatique | animaleries (Zooplus, Zoomalia), Kerbl 94,90–197,59 € ; générique dès 39,99 € | 40–200 € | 99 € | ~40 € (CPC 0,25 supposé) | $6–7 (bas de gamme), $38–40, alu $56–70 | 55–72 € (milieu de gamme) | NON |
| Extracteur de miel électrique 4 cadres | VEVOR 218,99–368,99 €, Lyson 549,90 € | 219–550 € | 279 € | 127 € (CPC 0,56 mesuré) | $114–149 | 164–268 € | NON (et colis encombrant) |

## D-29 — Angles « chien » (2026-12-20)
Recherche web du 20/12. Volumes Semrush seulement quand ils sont déjà en base ; sinon « inconnu » (compte sans unités).

| Angle | Prix FR relevés | Qui vend | Verdict |
|---|---|---|---|
| **Chien de chasse : gilet anti-sanglier** | Decathlon Supertrack 99,99 € (113 avis) ; Canihunt 130–310 € ; Amazon : gilets néoprène ou fluo 8–22 € seulement, sans protection | Decathlon marketplace (Canihunt), Browning, armureries | **EXPLOITABLE, à chiffrer.** Usine inconnue. Marché : ~1 M chasseurs (OPCOEP 2025), 1 015 429 sangliers prélevés en 2025-26 (La France Agricole). Risques : saison sept.–fév. ; responsabilité (ne rien promettre au-delà des tests) ; marque Canihunt forte. |
| Chien senior : chariot roulant | SucceBuy 45,99–47,99 € (Kaufland), VEVOR 117,99 €, Zolia 80–180 €, Walkin' Pets | VEVOR, marketplaces, animaleries | NON (génériques à 46 €) |
| Toilettage à domicile : pulseur | générique 78,99 € (Amazon), VidaXL 115,99 € ; pros Phoenix/Pegase | Amazon, Zooplus | NON |
| Lanceur de balle auto | Petopia 87,33 €, PetSafe 211,99 € | Zooplus, ManoMano | NON |
| Clôture anti-fugue / GPS | Decathlon 135–200 €, PetSafe 508,99 €, Tractive (abonnement) | marques | NON (marques, abonnement, débat sur le collier électrique) |
| Collier GPS chien | vol. 5 400, CPC 1,77 $ (Semrush) | Tractive, Garmin | NON (CPC, abonnement) |
| Niche, cage, parc chiot | vol. 4 400 / 6 600 / 2 400 | — | NON (encombrant) |
| Tondeuse chien pro | vol. 1 000, CPC 0,30 $ | Moser, Andis + génériques | NON probable (non vérifié) |
| Éleveurs (mise bas, couveuse chiot) | non relevé | spécialistes | non vérifié ; petit marché pro |
| Canicross / cani-VTT (barre vélo) | non relevé | spécialistes | non vérifié ; panier souvent < 80 € |
| Caisse transport alu voiture | — | — | NON (lourd, encombrant) |

## D-30 — « Ce qui marche le mieux chez les chiens » : ventes réelles vs exploitable (2026-12-20)
Sources : classements Amazon.fr best-sellers (animalerie), comparatif-animal.fr, Zooplus, Zoomalia, Pearl, Touslesprix, Dealabs (recherche web du 20/12). Volumes Semrush : inconnus (compte sans unités).

**1. Les meilleures ventes en volume (Amazon.fr)** : collier de dressage à télécommande (n° 1, dès 29,99 €), harnais (Rabbitgoo, 195 800+ avis), gamelle double (Pecute, 17 000+ avis), sacs à crottes et alèses (Amazon Basics), balle interactive USB, gants de toilettage, clickers.
→ Panier < 40 €, vendus par Amazon ou des marques chinoises déjà au prix usine. Hors contrainte 80–300 €. **NON.**

**2. Ce qui se vend en milieu de gamme (80–300 €)** :

| Produit | Prix FR relevés | Qui vend | Coût max à P (CR 1 % / 0,5 %, CPC ≤ 0,20 supposé) | Verdict |
|---|---|---|---|---|
| Kit toilettage aspirateur | Neakasa P0 Pro 89,99 € (Amazon), Oneisall LM2 69,90 € (deal juin 2026), Oneisall S1 99,99 €, Trixie 99,99 € | marques chinoises en direct | P 129 € → 64,5 / 44,5 € | NON : la marque d'origine vend déjà à 70–100 € |
| Caméra distributeur de friandises | Closer Pets 93 €, Petcube Bites 2 Lite 129 €, Furbo ≥ 150 € (2021) | marques + application | — | NON : dépend d'une appli et d'un cloud, SAV lourd |
| Lit orthopédique grand chien | Best For Pets 49–105 €, Ferplast Memor-One 195,99 € | animaleries | — | NON : génériques dès 49 €, colis volumineux |
| Collier GPS | CPC 1,77 $ (Semrush, D-29) | Tractive, Garmin | — | NON (déjà D-29) |

**3. Constat** : ce qui se vend le plus chez les chiens est exactement ce qu'Amazon vend déjà moins cher. Volume et exploitabilité vont en sens inverse. Le seul angle chien où un trou de prix est observé reste le **gilet anti-sanglier** (D-29) : Amazon 8–22 € sans protection, Decathlon 99,99 €, Canihunt 130–310 €.
- À P 149 € : coût livré max 77,6 € (CR 1 %) / 57,6 € (CR 0,5 %).
- Condition GO : devis M7 ≤ ~55 € livré FR, délai ≤ 5 j (stock UE), tissu anti-coupure certifié.
- Confiance : ~65 % que ce soit le meilleur angle chien ; ~0 % de pouvoir le valider sans devis.

## D-31 — Choix monoproduit animaux (2026-12-20)
- **Urne animal, revue à la baisse.** Génériques déjà présents à 32–50 € : urnes bois gravables 32–41 € (Touslesprix), urne chat bronze avec plaque 49,95 € (Kaufland). Le haut de gamme gravé existe (Art-Dog 132,30 €, Kaufland). Pour vendre ~99 €, il faudrait de la gravure personnalisée et un stock UE, donc un fournisseur complexe. Confiance ramenée à ~30 %. Bon complément plus tard, mauvais monoproduit de départ.
- **Monoproduit retenu (conditionnel) : gilet de protection anti-sanglier pour chien de chasse**, P 149 €, déclinaisons par taille.
  - Aucun générique protecteur sur Amazon (8–22 € sans protection). Decathlon à 99,99 €, Canihunt 130–310 €.
  - Coût livré max : 77,6 € (CR 1 %) / 57,6 € (CR 0,5 %).
- **Conditions d'arrêt** (une seule suffit) :
  - outil de mots-clés Google Ads < ~1 000 recherches / mois cumulées, ou CPC > 0,40 € ;
  - devis livré FR > 65 € ;
  - délai > 5 j ;
  - pas de fiche technique du tissu anti-coupure.
- **Calendrier :** échantillons en janvier, test 150 € de pub en février, pause de mars à juillet, relance fin août.

## D-32 — Angle « poils » (2026-12-20)
| Sous-angle | Prix relevés | Verdict |
|---|---|---|
| Enlever les poils d'animaux (rouleaux, brosses) | rouleau silicone Clio 7,19–7,50 € (Zoomalia) | NON (petit panier) |
| Toilettage anti-mue | kit aspirateur Neakasa 89,99 €, Oneisall 69,90 € ; pulseur générique 78,99 € (D-29, D-30) | NON |
| Purificateur / robot spécial animaux | — | NON (D-26, marques) |
| Épilation IPL (poils humains) | Ulike Me 219 € (promo Amazon, prix habituel 299,99 €) ; Philips Lumea 8000 269–299,99 € ; Philips et Braun dominent à 400–500 € | NON : marques qui bradent au Black Friday, sujet beauté et santé (allégations encadrées), retours élevés probables, CPC inconnu mais concurrence forte |

## D-33 — Angle « transport du chien » (2026-12-20)
| Sous-angle | Prix relevés | Verdict |
|---|---|---|
| Harnais voiture crash-testé | CarSafe 35,49–41,49 € (Zoomalia), Kurgo Tru-Fit 35,90–87,87 € (Truffaut), Thule Cappy 89,95 € | NON : génériques ~35 € ; l'allégation « crash-testé » exige une vraie certification (TCS 2018 : la plupart des harnais testés présentaient des points faibles) |
| Remorque vélo chien | vidaXL 68–115,99 € (Zooplus), Wiltec 115,99 €, Costway 133,99 €, PawHut 153,90 € | NON : génériques et colis encombrant |
| Caisse voiture crash-testée | Thule Allax M 649,99 €, XXL Compact 839,95 € ; Schmidt CHF 640 ; Decathlon Roony L CHF 160 (TCS 2025 : Cadoca et Roony non convaincants) | NON : lourd, responsabilité, certification impossible à garantir via un fournisseur dropshipping |
| Housse / hamac de banquette, barrière de coffre | non relevé | Hypothèse : < 50 €, saturé |
| Sac cabine avion | non relevé | Hypothèse : < 60 € |
| Sac moto pour chien | aucun résultat | Inconnu : à vérifier sur Google Shopping |

## D-34 — Suppression du plancher de 80 € (demande David, 2026-12-20)
Le plancher de 80 € est remplacé par une règle de calcul, produit par produit.
**Règle :** coût livré max = P × 0,657 − 0,25 − CPC / CR (CPC 0,20 € supposé) ; il doit dépasser le coût livré réel d'au moins 20 %.

| P | CR 0,5 % | CR 1 % | CR 2 % | CR 3 % |
|---|---|---|---|---|
| 20 € | −27,1 | −7,1 | 2,9 | 6,2 |
| 30 € | −20,5 | −0,5 | 9,5 | 12,8 |
| 40 € | −14,0 | 6,0 | 16,0 | 19,4 |
| 50 € | −7,4 | 12,6 | 22,6 | 25,9 |
| 60 € | −0,8 | 19,2 | 29,2 | 32,5 |
| 80 € | 12,3 | 32,3 | 42,3 | 45,6 |

- **Conséquence :** sous ~60 €, le produit n'est rentable que si le CR atteint 2 % ou plus (inconnu tant qu'on n'a pas testé), ou si le panier moyen remonte (lot de 2, kit) au-dessus de ~60 €.
- **Points de rupture :** le seuil de rentabilité à coût produit nul est de 30,8 € (CR 1 %) et 61,3 € (CR 0,5 %).

## D-35 — Volumes Semrush chien (capture de David, 2026-12-20)
**Source :** capture Semrush, analyse groupée de 20 mots-clés, base FR, mise à jour 3 à 4 semaines ou 1 mois.

| Mot-clé | Volume / mois | KD % | CPC € |
|---|---|---|---|
| harnais chien | 22 200 | 21 | 0,00 (non renseigné) |
| panier chien | 14 800 | 17 | 0,32 |
| laisse chien | 5 400 | 14 | 0,42 |
| canicross | 4 400 | 42 | 0,54 |
| gamelle chien | 4 400 | 17 | 0,00 (non renseigné) |
| manteau chien | 4 400 | 13 | 0,18 |
| jouet chien | 3 600 | 19 | 0,27 |
| collier dressage chien | 2 400 | 20 | 0,27 |
| rampe chien | 2 400 | 28 | 0,15 |
| tapis de fouille chien | 2 400 | 19 | 0,16 |
| brosse chien | 1 900 | 15 | 0,20 |
| caisse transport chien | 1 900 | 23 | 0,14 |
| urne chien | 1 900 | 13 | 0,23 |
| harnais voiture chien | 880 | 14 | 0,16 |
| lit orthopédique chien | 590 | 14 | 0,52 |
| jouet d'occupation chien | 480 | 12 | 0,16 |
| fontaine chien | 390 | 16 | 0,27 |
| kit chiot | 260 | 18 | 0,59 |
| gilet protection chien chasse | 210 | 10 | 0,14 |
| aspirateur toilettage chien | 110 | 20 | 0,13 |

**Verdicts :**
- **Gilet anti-sanglier : ABANDONNÉ.** 210 recherches / mois, sous le seuil de 1 000. David avait raison sur la demande.
- **Rampe chien : NON.** Génériques vidaXL 57,99 €, Trixie 59,99 € (Zoomalia), Zolux 97,90 € ; PetSafe 165,99–202,99 € ; colis de 160 cm.
- **Top volume (harnais, panier, laisse, gamelle, jouet, manteau, collier) : NON.** Amazon et génériques à 10–30 €.
- **Canicross : NON probable.** KD 42, CPC 0,54, intention surtout informationnelle (le sport).
- **Caisse transport, lit orthopédique : NON** (encombrant, D-30 / D-33).
- **Tapis de fouille : NON** seul (panier < 30 €), possible seulement dans un kit.
- **URNE CHIEN : CANDIDAT N° 1.**
  - Demande : 1 900 / mois, KD 13 (concurrence SEO faible), CPC 0,23 €, pas de saison ; variantes « urne chat » / « urne animal » non mesurées, en plus.
  - Coût livré max (CPC 0,23 €) :

    | P | CR 0,5 % | CR 1 % | CR 2 % |
    |---|---|---|---|
    | 59 € | −7,5 | 15,5 | 27,0 |
    | 69 € | −0,9 | 22,1 | 33,6 |
    | 79 € | 5,7 | 28,7 | 40,2 |
    | 99 € | 18,8 | 41,8 | 53,3 |
  - Concurrence prix : urnes bois 32–41 €, urne chat bronze 49,95 €, Art-Dog gravée 132,30 €.
  - Positionnement visé : urne métal ou laiton gravée au nom de l'animal, 69–79 €.
  - Risques : délai (fabrication Inde ou Chine, stock UE inconnu), gravure à organiser, ton de la communication (deuil).
  - Confiance : ~50 %.

## D-36 — Angle « repas du chien » (2026-12-20)
**Prémisse testée :** « ce n'est saturé qu'avec le mauvais angle ».
- Vrai pour Meta : l'angle crée la demande.
- Sur Google Shopping, l'angle doit correspondre à un mot-clé cherché, et le prix s'affiche à côté des concurrents. L'angle améliore la conversion de la page, pas la comparaison de prix.

| Sous-angle | Prix relevés | Verdict |
|---|---|---|
| Gamelle anti-glouton | Trixie 2,79 €, Zolia inox 6,69 €, grands modèles 16–19,99 € | NON |
| Gamelle surélevée / porte-gamelles | 15,14–36,90 € | NON |
| Distributeur automatique de croquettes | génériques Zolia 51,99–52,99 € ; Petlibro 72,99–169,99 € | NON (marque en direct + génériques) |
| Distributeur ou gamelle à puce (multi-animaux, régime) | SureFeed 80,99 € ; Petlibro One RFID 144,99 € | À MESURER : seul angle « problème » en milieu de gamme ; marques présentes |
| Tapis de léchage, conteneur croquettes, gamelles race (bouledogue, oreilles longues) | non relevé | Hypothèse : < 30 € |
| Volume connu | « gamelle chien » 4 400, CPC 0,00 non renseigné ; « fontaine chien » 390 (D-35) | — |

## D-37 — Urne refusée par David (2026-12-20)
- L'urne est écartée par choix de David.
- Niche chien : aucun candidat restant ne combine demande ≥ 1 000 / mois et absence de générique moins cher. Seul « distributeur à puce » reste à mesurer (D-36).
- Candidats hors chien encore ouverts :
  - Signal Terre / pack détecteur : boutique déjà construite, bloqué sur devis ≤ 38 € livré ;
  - handpan : ≤ 144 €, D-27 ;
  - loupe électronique : D-28 ;
  - platine vinyle : D-26, CONDITIONNEL.

## D-38 — Vague 2 chien : volumes Semrush (capture de David, 2026-12-20)
**Source :** analyse groupée de 45 mots-clés, base FR. Volumes ≥ 1 000 :
- tapis rafraichissant chien : 14 800 (CPC 0,27) ;
- piscine pour chien : 9 900 (0,11) ;
- longe chien : 4 400 (0,13) ;
- collier chien personnalisé : 3 600 (0,41) ;
- parc chiot : 2 400 (0,13) ;
- brosse a dent chien : 1 300 (0,25) ;
- gilet rafraichissant chien : 1 300 (0,22) ;
- médaille chien gravée : 1 300 (0,44) ;
- lit de camp chien : 1 000 (0,16).

**Sous 1 000 :** baignoire, chaussures, déguisement (880) ; anniversaire, casque anti-bruit, couche incontinent, souffleur (590) ; barre cani vtt, tente (480) ; rampe piscine, tapis de course (390) ; barrière escalier, porte, portrait personnalisé (320) ; escalier lit, panier vélo, pull de noël, sifflet (260) ; canitrottinette, collier gps chasse, gamelle puce (170) ; sac à dos randonnée (140) ; chien peur orage (110). Les autres (halo aveugle, trottinette chien, toilettes balcon, distributeur croquettes puce…) sont sous 110 ou non affichés.

**Verdicts :**
- **Piscine chien : NON.** Action 14,95 € (120 cm), Zoomalia 19,99 €, Pearl 19,95 € ; Zooplus 51,59–81,43 €.
- **Tapis rafraîchissant : NON.** Kaufland 16,99–20,99 € (note 2,6/5), Pearl 14,95 €. Avec P 30 €, CPC 0,15 € et CR 1 %, le coût max n'est que de 4,2 €.
- **Collier personnalisé / médaille gravée : NON.** Prix observés 6–31 € ; CPC 0,41–0,44 €, soit 41–44 € de pub par vente à CR 1 %.
- **Gilet rafraîchissant : NON probable.** Prix non trouvé ; saison d'été ; même famille que le tapis.
- **Longe, parc chiot, brosse à dents, lit de camp : NON** (petit panier ou encombrant).
- **Bilan :** ~90 sous-niches chien mesurées ou relevées sur deux vagues. Aucune ne combine demande ≥ 1 000, absence de générique moins cher et marge D-34. L'urne, seule à passer, est refusée par David (D-37). **Recommandation : sortir de la niche chien.**

## D-39 — Nouveau critère de David : au moins 10 concurrents qui marchent (2026-12-20)
- **Autocritique :** le filtre « un générique Amazon moins cher existe, donc NON » était trop strict. Il supposait que l'acheteur Google Shopping choisit sur le prix seul. Or des boutiques indépendantes vendent 2–3 × plus cher qu'Amazon et tiennent dans la durée (présentation, confiance, livraison). Je ne l'ai pas mesuré ; c'est une hypothèse à tester, pas un fait.
- **Nouvelle règle (empirique)** : un produit est validé côté demande et prix si, sur Google Shopping FR, on compte au moins 10 vendeurs hors Amazon / Cdiscount au prix visé P ou plus, avec des signes qu'ils vendent : avis, note, présence durable.
- **Ensuite seulement :** coût livré ≤ coût max D-34 (CPC Semrush du mot-clé).
- **Candidats à recompter** (volume Semrush ≥ 2 400) : harnais chien 22 200, panier chien 14 800, tapis rafraîchissant 14 800, piscine chien 9 900, laisse 5 400, manteau chien 4 400 (CPC 0,18, saison en cours), gamelle 4 400, jouet 3 600, collier personnalisé 3 600, collier dressage 2 400, tapis de fouille 2 400, parc chiot 2 400.

## D-40 — Comptage des concurrents indépendants (critère D-39, 2026-12-20)
**Méthode :**
- Google Shopping inaccessible : captcha « trafic exceptionnel » sur l'IP du serveur, malgré l'ajout de www.google.fr, consent.google.fr et www.google.com. Pas de contournement.
- À la place : une recherche web par mot-clé, en excluant Amazon, Cdiscount, Kaufland, ManoMano, Etsy, eBay, AliExpress, Temu, Auchan, Carrefour, Action.
- Limite : environ 10 résultats par requête, donc « ≥ 10 » n'est pas pleinement vérifiable. Les avis affichés sur les sites marchands ne sont pas tous fiables : mêmes noms d'avis sur Bon Chiot et Bonheur de chien.

| Mot-clé (vol.) | Vendeurs indépendants vus | Avec signe « qui marche » | Prix observés |
|---|---|---|---|
| manteau chien (4 400) | 10 | ≥ 4 (Zooplus 813 avis, La Ferme, Gueule d'Amour, Dandy's Dog) | 16–27 € (Pepere), 27,99–74,99 € (Animalis), 78–123 € (Dandy's Dog) |
| harnais chien (22 200) | 9 | 5 (Harnéo 112 avis, Catedogshop 109, Polytrans, Maxizoo, Place du Petit Chien) | 24,90–35,90 € (Catedogshop), 39,99–53,99 € (Harnéo) |
| panier chien (14 800) | 8 | 5 (Dandy's 4,8, Boutique du Chien 113 avis, Mon Coussin 26 avis, Zooplus, Animimi) | 42,95–52,95 €, 115,99 €, 136 € |
| collier chien personnalisé (3 600) | 8 | 6 | 14,95–69,90 € (Bande de Canailles 21 €, Royalesse 39,90 €, Doggy'z 69,90 €) |
| laisse chien (5 400) | 8 | 6 (Lovely Truffe 674 avis, Wanimalz 750+, Morin 37…) | 15,90–39 € |
| tapis de fouille chien (2 400) | 8 | 6 | 14,99–29,99 € (XXL 85 €) |
| gamelle chien (4 400) | 8 | faible (avis suspects) | 24,99–149 € |
| collier dressage chien (2 400) | 7 | 2 (Decathlon 29 avis, ShopValley 13) | 49,99–489 € |
| jouet chien (3 600) | 6 | 4 | 5–45 € |
| parc chiot (2 400) | 4 | 3 | 56–324 € |
| tapis rafraîchissant chien (14 800) | 3–4 | 1 (Patoulina 213 avis, 39,99–59,99 €) | 14–60 € |
| piscine pour chien (9 900) | 2 | 2 | 27,99 € ; Canidefit 420 € |

**Constat :** des boutiques françaises indépendantes vendent 2 à 3 × le prix Amazon et ont des avis (Harnéo, Lovely Truffe, Dandy's Dog). Le critère de David est en partie confirmé.

**Marge (D-34, coût livré max, CR 1 % / 2 %) :**
- Manteau (CPC 0,18 €) : P 49 → 13,9 / 22,9 € ; P 59 → 20,5 / 29,5 € ; P 69 → 27,1 / 36,1 €.
- Harnais (CPC Semrush non renseigné, 0,25 € supposé) : P 49 → 6,9 / 19,4 € ; P 54 → 10,2 / 22,7 €.
- Panier (CPC 0,32 €) : P 59 → 6,5 / 22,5 €, encombrant.

**Classement :**
1. **Manteau chien** : 10 vendeurs vus, prix 30–120 €, CPC bas. Saison oct.–fév. ; risque de retours pour taille.
2. **Harnais anti-traction** : 22 200 recherches, toute l'année, Harnéo prouve un modèle à 40–54 €. CPC à mesurer.

**À mesurer dans Semrush :** harnais anti traction chien, harnais chien qui tire, harnais chien grande taille, manteau chien grande taille, manteau chien imperméable, manteau chien hiver.

## D-41 — Idée « Home Air Fresh » : fraîcheur d'été, humains + chiens, lancement mai (2026-12-20)
**Côté humains :**
- **Climatiseur mobile : NON.** 25–35 kg, gaz réfrigérant (transport, SAV), marques et grandes surfaces, retours coûteux.
- **« Mini clim » / rafraîchisseur d'air évaporatif : NON.** Les vendre comme « clim » est une allégation trompeuse ; règle de David : pas d'allégations trompeuses.
- **Ventilateurs : NON probable** (saturé ; non mesuré).
- **Literie rafraîchissante** (oreiller, drap, surmatelas) : À MESURER.

**Côté chiens (Semrush D-38, CPC) :**
- tapis rafraichissant 14 800 (0,27) ;
- piscine pour chien 9 900 (0,11) ;
- gilet rafraichissant 1 300 (0,22).
- Vendeurs indépendants peu nombreux (D-40 : 3–4 pour le tapis, Patoulina 39,99–59,99 € avec 213 avis).

**Coût livré max (CR 1 % / 2 %) :**

| Produit | P | CPC | CR 1 % | CR 2 % |
|---|---|---|---|---|
| tapis | 39,99 € | 0,27 | −1,0 | 12,5 |
| tapis | 49 € | 0,27 | 4,9 | 18,4 |
| gilet | 49 € | 0,22 | 9,9 | 20,9 |
| kit tapis + gilet | 69 € | 0,25 supposé | 20,1 | 32,6 |
| kit tapis + gilet | 79 € | 0,25 supposé | 26,7 | 39,2 |

**Risques :**
- saison courte (mai–août) ;
- dépendance à la météo (un été frais tue la demande) ;
- volumes Semrush = moyennes annuelles, pic d'été inconnu (voir la courbe de tendance) ;
- deux publics (humains, chiens) sous un nom « Home Air » qui évoque plutôt le purificateur ou le désodorisant.

**Contre-proposition :** une boutique « confort du chien selon la météo » :
- été : tapis, gilet, kit fraîcheur ;
- hiver : manteaux (D-40).
- Ventes sur deux saisons, une seule cible, un seul fournisseur textile possible.

**Calendrier si GO :** devis + échantillons fév.–mars, boutique avril, Shopping mi-mai.

## D-42 — Gamme de mai validée (2026-12-20)
- **Retenus :** tapis rafraîchissant (S–XXL), gilet rafraîchissant, kit fraîcheur, piscine pliable XL, bandana, gourde, jouet à congeler.
- **Élargissement aux chats :** oui.
- **Refusés :** lit surélevé, protège-coussinets, abri d'ombre.
- **Conséquences :**
  - nom de boutique « animal » (chien + chat) ;
  - M8 à recentrer sur l'été (sans manteau) et à étendre à la piscine XL, au bandana, à la gourde, au jouet à congeler.

## D-43 — Giga-liste validée (2026-12-20)
- 17 produits + 5 kits validés par David (détail dans GAMME-CHIEN-METEO.md).
- **Recommandation :** lancement en 2 vagues (mi-mai, puis mi-juin), pour limiter les échantillons et ne pas disperser un budget pub de ~400–550 € sur 22 fiches.
- **Ventilateur de caisse :** aucune allégation de refroidissement (règle de David).
- **Guide coup de chaleur :** à rédiger avec des sources vétérinaires et un renvoi au vétérinaire ; aucun conseil médical présenté comme un diagnostic.

## D-44 — Volumes Semrush giga-liste fraîcheur (capture de David, 21:56, 2026-12-20)
| Mot-clé | Vol. | KD | CPC € | Verdict |
|---|---|---|---|---|
| tapis rafraichissant chat | 14 800 | 22 | 0,22 | GARDÉ. Volume identique à « tapis rafraichissant chien » : Semrush regroupe peut-être les variantes, chiffre à prendre avec prudence |
| fontaine à eau chat | 6 600 | 26 | 0,21 | GARDÉ (concurrence génériques à vérifier) |
| sac de transport chat | 4 400 | 17 | 0,16 | à discuter : demande toute l'année, hors thème fraîcheur sauf version ventilée |
| coup de chaleur chien | 1 600 | 24 | 0,02 | GARDÉ comme contenu (guide gratuit, intention informationnelle) |
| tapis de léchage chien | 1 000 | 12 | 0,15 | GARDÉ |
| coup de chaleur chat | 590 | 19 | 0,05 | contenu (guide) |
| harnais rafraichissant chien | 170 | 9 | 0,15 | complément de kit seulement |
| gamelle voyage chien | 90 | 9 | 0,16 | complément seulement |
| moule glace chien, ventilateur cage chien | 50 | — | — | RETIRÉS |
| plaque rafraichissante chat | 30 | — | — | RETIRÉE comme fiche (variante possible de la fiche tapis chat) |
| lit rafraichissant chien | 20 | — | — | RETIRÉ |
| tapis rafraichissant voiture chien, gamelle réfrigérante chien | pas de données | — | — | RETIRÉS |

## D-45 — Volumes lots A et B (captures de David, 21:58, 2026-12-20)
**Lot A (variantes) :**
- glace pour chien 2 400 (0,21) : intention « aliment / recette », hors règle (pas d'alimentation) → contenu seulement.
- filtre fontaine chat 880 (0,19).
- tapis rafraîchissant, variantes : meilleur tapis rafraichissant chien 590 (0,27), matelas rafraichissant chien 390, coussin rafraichissant chat 320, coussin rafraichissant chien 320, tapis froid chien 210, tapis refroidissant chien 210, tapis rafraichissant animaux 170, tapis rafraichissant chien xxl 140.
- fontaines : fontaine eau chien 320, fontaine chat sans fil 260, fontaine à eau chat inox 170.
- léchage et eau : tapis de léchage chat 260, lickimat 170, pataugeoire chien 170.
- petits volumes : collier rafraichissant chien 140, bandana rafraichissant chien 70, tapis rafraichissant sans gel 70, piscine pliable chien 50, tapis rafraichissant gel 40, gilet refroidissant chien 0, jouet congelable / kong congeler : pas de données.

**Lot B (idées été) :**
- hamac chat 3 600 (0,12) ;
- gourde chien 2 400 (0,12, courbe montante l'été) ;
- sac transport chien 2 400 (0,17) ;
- cage transport chat 1 900 (0,11) ;
- distributeur eau chat 1 300 (0,16) ;
- informationnel (CPC ≤ 0,03) : chat canicule 720, chien canicule 720, comment rafraichir son chat 720, chat chaleur 590, comment rafraichir son chien 260 ;
- autres : sac à dos chat 720 ; niche isolée chien 480 ; abreuvoir automatique chien 390 ; distributeur eau chien 320 ; protection coussinet chien 320 (CPC 0,52) ; lunettes chien 260 ; ventilateur pour chien 210 ; brumisateur chien 110 ; bouteille eau chien 50 ; chaussures chien été 40 ; lit surélevé chat 30 ; climatiseur chien 20 ; bol rafraichissant chat 0.

**Clusters (somme des volumes mesurés) :**
- Tapis rafraîchissant chien + chat : 14 800 + 14 800 (doublon possible) + variantes ~2 400.
- **Hydratation : ~11 000 / mois, toute l'année.** fontaine à eau chat 6 600, distributeur eau chat 1 300, filtre fontaine chat 880, abreuvoir auto chien 390, fontaine eau chien 320, distributeur eau chien 320, fontaine sans fil 260, inox 170.
- Piscine : 9 900 sur le terme principal seulement (variantes ≤ 170).
- Gourde chien : 2 400.
- Tapis de léchage : 1 000 + 260 + 170.
- Contenu chaleur (guide, articles) : ~5 400, CPC quasi nul.
- Hors thème mais forte demande : transport (sac transport chat 4 400, sac transport chien 2 400, cage transport chat 1 900, sac à dos chat 720) ; hamac chat 3 600 (refusé par David en D-43).

**Retirés comme fiches** (complément de kit au mieux) : bandana, collier, harnais, gilet refroidissant (le mot « gilet rafraichissant » garde 1 300), jouet congelable, moule, ventilateur, brumisateur, lunettes, chaussures, lit surélevé chat.

**Conséquence clé :** l'hydratation (fontaine + filtres) se vend toute l'année et les filtres se rachètent. Elle corrige le principal défaut de la boutique (saison courte).

**Marge fontaine** (CPC 0,21 €, coût livré max) :
- seule à 39,99 € : 5,0 € (CR 1 %) / 15,5 € (CR 2 %) ;
- pack fontaine + 3 filtres à 49 € : 10,9 € / 21,4 €.
- Le rachat de filtres par e-mail se fait sans coût de pub.

## D-46 — Volumes lots C à G (5 captures de David, 21:59–22:00, 2026-12-20)
Source : Semrush, analyse groupée, base France. Règle de tri : ≥ 1 000 = fiche ; 300–1 000 = complément / variante ; < 300 = retiré.

**Lot C (hydratation) :**
- fontaine chat 3 600 (KD 27, CPC 0,24) ; fontaine à eau chien 590 (0,12) ; gamelle eau chat 390 (0,19) ; gamelle pliable chien 390 (0,15) ; fontaine chat céramique 210 (0,37) ; fontaine eau animaux 110 (0,13).
- < 100 : gamelle anti renversement chien 70, abreuvoir chien extérieur 40, distributeur eau chien automatique 30, abreuvoir automatique chat 20, gourde chien randonnée 20, meilleure fontaine chat 20, filtre fontaine chien 0, fontaine chat capteur 0.
- pas de données : fontaine chien grand chien, fontaine chat filtre charbon, bol eau voiture chien. 18e ligne hors capture (inconnue).

**Lot D (chat en été) :**
- harnais chat 9 900 (CPC 0,00) ; enclos chat extérieur 1 900 (0,16) ; poussette chat 1 300 (0,08) ; panier chat osier 1 000 (0,18) ; filet protection chat balcon 590 (0,20) ; tente chat 590 (0,14) ; hamac chat fenêtre 390 (0,12).
- < 300 : chat qui a chaud 140, grille fenêtre chat 140, panier chat rotin 90, tapis frais chat 90, moustiquaire chat fenêtre 70, sac à dos chat hublot 20 ; lit frais chat et lit chat surélevé : pas de données.

**Lot E (autres animaux) :**
- abreuvoir poule 6 600 (0,24, intention transactionnelle) ; bain oiseau 1 300 (0,16) ; refroidisseur aquarium 320 ; tapis rafraichissant lapin 320 (0,11) ; lapin chaleur 260 ; ventilateur aquarium 260 ; plaque rafraichissante lapin 110 ; poule chaleur 90 ; rafraichir lapin 50 ; hamster chaleur 20 ; cobaye chaleur, plaque céramique hamster, rongeur chaleur : pas de données.

**Lot F (requêtes problème) :**
- température chien 2 900 (0,21) ; chien boit beaucoup 1 000 (0,02) ; chat déshydraté 390 (0,49) ; chien déshydraté 170 ; chien qui a chaud 170 ; chien halète 140 ; coup de soleil chien 110 ; chien voiture chaleur 40 ; chien bitume chaud 10 ; chien a chaud la nuit et chien tondu été : pas de données.

**Lot G (synonymes) :**
- tapis fraicheur chien 720 (0,14) ; tapis fraicheur chat 590 (0,10) ; glaçon chien 70 ; tapis eau chien 70 ; gilet froid chien 20 ; cooling mat chien 10 ; tapis gel froid 10 ; tapis glace chien 10 ; ice pad chien, coussin eau chien, tapis aluminium chat, plaque froide chat : pas de données.

**Verdicts :**
- Tapis : + 1 310 via « tapis fraîcheur ». Titres et annonces : « tapis rafraîchissant » + « tapis fraîcheur ». Les termes anglais (cooling mat, ice pad) sont à zéro : aucun mot anglais dans les titres.
- **Hydratation : ~15 100 / mois** en somme de mots-clés (D-45 + fontaine chat 3 600 + fontaine à eau chien 590 + gamelle eau chat 390 + céramique 210 + eau animaux 110). Somme de requêtes, pas de personnes uniques. Elle dépasse désormais le cluster tapis hors doublon.
- Fontaine céramique (210, CPC 0,37) : variante haut de gamme de la fiche fontaine, pas de fiche dédiée.
- « filtre fontaine chien » = 0 : les filtres se vendent côté chat (880).
- Gamelle pliable chien (390) : complément du kit balade été (avec la gourde).
- Lapin (tapis 320 + plaque 110 + lapin chaleur 260 + rafraichir 50 = 740) : mêmes tapis en petite taille → collection « lapins et rongeurs » + un article, sans nouveau produit.
- Retirés (hors cible chiens / chats ou trop technique) : abreuvoir poule (6 600, public basse-cour, produit encombrant et bon marché), bain oiseau, aquarium (refroidisseur, ventilateur).
- Lot F : chat déshydraté (390, CPC 0,49) et chien déshydraté → article relié à la fontaine. Température chien (2 900) et chien boit beaucoup (1 000) ont une intention médicale (fièvre, symptôme de maladie) : pas de ciblage pub ; article seulement avec renvoi au vétérinaire, sans diagnostic.
- Lot D hors thème : harnais chat 9 900, enclos extérieur 1 900, poussette 1 300, panier osier 1 000, filet balcon 590, tente 590. Pas dans la boutique fraîcheur (mono-niche). Ce bloc « chat dehors / balcon sécurisé » (~15 000 en somme) est noté comme piste d'une autre boutique, non vérifiée (concurrents et prix inconnus ; CPC 0,00 sur harnais chat = peu d'annonceurs ou donnée absente).
- Hamac chat fenêtre 390 : s'ajoute à la décision hamac chat (3 600) toujours en attente.

**Conformité à vérifier avant la fontaine (confiance ~80 %) :** une fontaine à pompe est un équipement électrique. Vendue à des particuliers en France, elle relève de la filière REP DEEE (adhésion à un éco-organisme, identifiant unique ADEME) et doit avoir la documentation CE (basse tension / CEM, RoHS). Une version « sans fil » ajoute la filière piles et batteries. Vérification : demander les certificats au fournisseur (M9) et consulter les obligations REP sur le site de l'ADEME (SYDEREP) avant de vendre.

**Non fait :** le comptage D-39 (≥ 10 vendeurs indépendants) pour la fontaine. À faire avant le GO fontaine.

## D-47 — Gamme retenue + transport validé + M9 v2 (2026-12-20)
- David : « ok M9 et transport ». Transport = OUI. Hamac chat : pas de réponse → reste exclu (refus D-43) jusqu'à nouvel avis.
- Transport intégré sous l'angle « balade et voyage » : sacs respirants (filet), pas d'allégation « rafraîchissant ». La cage rigide (1 900) est mise en attente : encombrante, coût de livraison inconnu.
- M9 réécrit (v2) : fontaine + filtres, céramique, gamelle pliable, tapis de léchage, sacs de transport, certificats CE / RoHS / contact alimentaire, poids et cartons. Toujours non envoyé.

**Coût livré maximum** (formule D-34 : P × 0,657 − 0,25 − CPC / CR). Les prix de vente sont des hypothèses, à confirmer par les prix des concurrents :
| Offre | Prix | CPC (Semrush) | CR 1 % | CR 2 % | Rôle pub |
|---|---|---|---|---|---|
| Kit fraîcheur (tapis + gilet + bandana) | 69 € | 0,25 (hyp.) | 20,1 € | 32,6 € | pub |
| Pack fontaine + 3 filtres | 49 € | 0,21 | 10,9 € | 21,4 € | pub |
| Piscine chien 120 / 160 cm | 49,99 € | 0,11 | 21,6 € | 27,1 € | pub |
| Sac transport chien | 49,99 € | 0,17 | 15,6 € | 24,1 € | pub |
| Sac transport chat | 39,99 € | 0,16 | 10,0 € | 18,0 € | pub |
| Tapis seul (L–XXL) | 39,99 € | 0,22 | 4,0 € | 15,0 € | pub seulement si CR ≥ 2 % |
| Gilet seul | 39,99 € | 0,22 | 4,0 € | 15,0 € | idem |
| Gourde | 19,99 € | 0,12 | 0,9 € | 6,9 € | pas de pub seule : ajout au panier / kit |
| Tapis de léchage | 14,99 € | 0,15 | négatif | 2,1 € | pas de pub seule : ajout au panier / kit |

## D-48 — Comptage concurrents + prix usine estimés (recherche web autonome, 2026-12-20)
Méthode : recherche web en excluant les marketplaces (Amazon, Cdiscount, Fnac, eBay, AliExpress, Temu, Rakuten, ManoMano). Google Shopping et CJ bloqués par captcha : non contournés. Comptage non exhaustif (confiance ~65 %) ; Google Shopping en direct trouverait probablement davantage de vendeurs.

**Vendeurs indépendants trouvés (règle D-39 : ≥ 10) :**
| Produit | Indépendants | Exemples (prix, avis) | Verdict |
|---|---|---|---|
| Fontaine chat | 10 | Miaustore 4,7/527 avis ; Câlins et Ronrons 4,7/300+ ; CatPur 4,5/58 ; Happyminet céramique dès 49,90 € ; Amour de Chat 59,90–74,90 € ; Griffe d'Amour 94,99 € ; Cosyfur, La Fontaine Chat, Pour Toi Mon Chat (144,90 €), Fontaine Backes. Filtres : 19,90 € les 6 (OPurr) | ✅ |
| Tapis rafraîchissant | ~9 + enseignes | Kanivora 4,6/687 avis ; Toutou-Poutou XL 44,90 € / 2XL 49,90 € ; Climsom XL 84 € ; La Toutounière 4,6/18 ; Freshdog ; Un chien sur la toile ; Canisessence ; P'tit Père. Enseignes : Zoomalia 4,5/203, Animalis, Gamm Vert, Jardiland | ✅ (au seuil) |
| Piscine chien 160 cm | 7 + enseignes | Noble Truffe 62,90 € ; Jardinao 63,99 € ; Truffaut 52,99 € ; Kokoon ; Dandy's Dog ; Gros-Chien 213,90 € ; La Boutique des Animaux | ✅ (au seuil) ; prix de marché 53–64 € → viser 59,90 € |
| Sac transport chat | ~7 | Petits Compagnons 4,79 ; Cat-Trotter ; La Boutique du Maine Coon ; Chatounette ; Sacs Transport (59–109 €, peu d'avis) ; Boutique-chats (avis d'arnaque) ; La Ferme des Animaux. Pression prix : Zoomalia Zolia 19,99–39,99 €, 4,9/107 avis | ⚠️ sous le seuil, concurrence enseigne à bas prix |
| Sac transport chien | 4 | Oscar et Plume 114 €, 4,8/560 ; Sacs Transport ; Boutique-chien.net ; Place du Petit Chien | ⛔ en attente (preuve insuffisante) |

**Prix usine trouvés (source : listings B2B, souvent avec quantité minimale, à confirmer par devis) → coût livré estimé (× 0,9 × 1,6–2,0) :**
- Fontaine plastique 2,5 L : 4,99–5,94 $ (MOQ 48, Alibaba) → 7,2–10,7 €.
- Fontaine type céramique : 10,67–12,19 $ → 15,4–21,9 €.
- Tapis gel (taille moyenne) : 3,16–4,60 $ (MOQ 500, Global Sources) → 4,5–8,3 €. Tapis XL tissu glacé jusqu'à 13,78 $ (CJ, variante non vérifiée) → 19,8–24,8 €.
- Sac transport chat filet : 3,88–5,05 $ (Tradewheel) → 5,6–9,1 €.
- Gilet rafraîchissant : 6,33–8,33 $ (200–500 pcs, UCHANGE) → 9,1–15,0 €.
- Piscine 160 cm : **inconnu** (aucun prix de gros trouvé ; produit lourd, livraison à chiffrer).

**Test marge (coût livré × 1,2 ≤ coût max D-47) :**
| Offre | Prix | Max CR 1 % / 2 % | Livré × 1,2 | Verdict |
|---|---|---|---|---|
| Pack fontaine plastique + 3 filtres | 49 € | 10,9 / 21,4 | 8,6–12,8 (+ filtres inconnus) | GO à CR 2 %, limite à 1 % |
| Fontaine céramique | 59,90 € | 18,1 / 28,6 | 18,5–26,3 | GO à CR 2 % seulement |
| Sac transport chat | 39,99 € | 10,0 / 18,0 | 6,7–10,9 | GO (le meilleur ratio) |
| Kit fraîcheur (tapis M + gilet + bandana) | 69 € | 20,1 / 32,6 | 17,5–30,4 | GO à CR 2 % ; à 79 € : max 26,7 / 39,2 |
| Tapis M seul | 34,90 € | 0,7 / 11,7 | 5,4–10,0 | CR 2 % seulement : pas de pub en tête |
| Tapis XL seul | 44,90 € | 7,2 / 18,3 | 23,8–29,8 | NON en vente seule |
| Gilet seul | 39,99 € | 4,0 / 15,0 | 10,9–18,0 | NON en tête de pub |
| Piscine 160 | 59,90 € | 28,1 / 33,6 | inconnu | GO si coût livré ≤ 23 € |

**Conclusion :** produits d'appel pub = pack fontaine, sac transport chat, kit fraîcheur, piscine (si devis ≤ 23 €). Tapis et gilet seuls : fiches présentes pour le référencement et les achats directs, pas de budget pub dédié. Sac chien : en attente.

## D-49 — Boutique « épurée » montée sur la prévisualisation Shopify (2026-12-20)

**Demande David :** « f moi une boutique épuré vrmt visé au propriétaire de chat et de chiens », avec le plus d'agents possible.

**Nom de travail : Clapotis** (BRAND.md, n°2 « Sous le Saule »). Non vérifié à l'INPI : recherche à faire sur data.inpi.fr avant tout dépôt ou achat de domaine. Le nom n'apparaît que dans le thème (réglage « Nom affiché de la boutique »), modifiable en un clic.

**Direction visuelle :** fond blanc cassé froid #FBFBF9, encre #1F2A2E, bleu lac #2D6B7F (boutons, texte blanc dessus : contraste 5,96:1), gris-vert clair #EEF3F2 pour les bandes. Titres Fraunces, texte Nunito Sans. Boutons en pilule, cartes arrondies. Vouvoiement.

**Accueil (6 blocs) :** accroche « De l'eau claire, à hauteur de truffe. » + 2 boutons Chat / Chien ; tuiles Chat / Chien ; Eau / Fraîcheur / Balade ; « Nos essentiels » (pack fontaine, kit fraîcheur, sac chat, piscine) ; entretien des filtres ; promesses (prix honnêtes, avis réels, conseils prudents, 14 jours) ; bandeau guide canicule. Barre d'annonce : « Retours sous 14 jours · Paiement sécurisé » (délai de livraison omis tant qu'il n'est pas confirmé par devis).

**Volontairement absent :** faux prix barrés, faux avis, compte à rebours, « livraison gratuite » ou délai non confirmé, allégations santé (la fontaine « peut aider certains chats à boire davantage », pas plus : Robbins 2018 ne trouve pas d'effet moyen).

**Contenu boutique :** 13 produits (prix D-47), 8 collections, menus Chat · Chien · Eau · Fraîcheur · Balade · Kits · Filtres. Pages légales (PAGES-LEGALES.md, champs [ENTRE CROCHETS] à remplir), blog « Conseils » (CONTENU-BLOG.md, 5 articles ; sources citées à ouvrir une par une avant mise en ligne publique : les agents n'ont pu lire que des extraits de recherche).

**Manque :** photos produits (attendre visuels fournisseur ou échantillons), photos d'ambiance (agent images libres), mentions d'identité (SIRET, adresse…), format de prix « 49,00 € » (réglage boutique dans l'admin Shopify après sauvegarde).

### D-49 bis — Fiches produits : retrait de tout ce qui n'est pas confirmé (2026-12-21, demande David « retire les tous »)
Retiré des fiches en ligne (et des titres/descriptions SEO) faute de fiche technique fournisseur :
- tapis de léchage : congélateur, ventouses, lave-vaisselle ;
- sac chat : coussin amovible, ouverture dessus + côté, fermetures éclair, poids max ;
- gourde : utilisation d'une main, légèreté, fermeture anti-fuite, contenance, lave-vaisselle, retour de l'eau non bue ;
- gamelle pliable : mousqueton, lave-vaisselle, eau chaude ;
- gilet : sac étanche, lavage à la main, durée d'humidité ;
- tapis rafraîchissant : se plie / se roule ;
- piscine : poids max par diamètre, épaisseur PVC, kit de réparation ;
- fontaine céramique : compatibilité des filtres ;
- kits : tailles du bandana, poids pour le tapis M, dimensions du tapis S, emballage cadeau, « guide des tailles ».
Ces points sont autant de questions à ajouter au message fournisseur M9 : chaque réponse confirmée pourra être remise dans la fiche. FICHES-PRODUITS.md reste le brouillon d'origine ; la version en ligne fait foi.

### D-49 ter — Images d'ambiance générées avec Kie AI (2026-12-21)
- Connexion Kie AI par clé (proxy) ; solde avant 263,97 crédits, après 191,97 : **72 crédits pour 4 images** (18 / image, modèle nano-banana-pro, 2K). Source du tarif annoncé : page kie.ai/pricing + revue Bitdoze ; coût réel mesuré par le solde.
- Images placées sur l'accueil (réglages thème : image principale, tuiles chat / chien, entretien). Les photos Commons restent dans les fichiers, non affichées.
- Règle : IA uniquement pour l'ambiance. Aucune photo produit générée (Merchant Center : représentation trompeuse). Page « Crédits photos » : mention que ces images sont créées par IA et ne montrent pas les produits.
- Possible ensuite : mise en scène des vraies photos fournisseur (image de référence), produit vérifié identique à l'objet livré.
- Refaits à la demande de David : tuile chat (chat allongé), tuile chien (chien seul, cadré serré), bloc entretien (chat devant sa gamelle, eau versée). 3 × 18 = 54 crédits. Solde Kie : 137,97 crédits. Total images : 126 crédits.
- Image principale refaite : chat + chien qui boivent ensemble à une gamelle blanche (cible les deux publics dès le premier écran). 18 crédits. Solde Kie : 119,97. Total images accueil : 144 crédits.
- Bandeau canicule : il n'avait pas d'image (aplat bleu). Ajout d'une image (chien couché à l'ombre d'un arbre, tiers droit) avec dégradé bleu à gauche pour la lisibilité du texte ; réglage thème « Image du bandeau canicule ». 18 crédits. Solde Kie : 101,97. Total images accueil : 162 crédits. Page « Crédits photos » mise à jour.

### D-50 — Angle hydratation + fraîcheur, prix +5 €, gamelle voiture (2026-12-21)
- Angle retenu par David : **hydratation et fraîcheur**. Lit surélevé écarté. Tapis de léchage conservé (décision David).
- **Prix : +5 € sur les 13 produits (31 variantes)**, à la demande de David. Aucun prix barré. Nouveaux prix : fontaine 2,5 L 54,00 ; fontaine céramique 64,90 ; filtres x6 19,90 ; tapis rafraîchissant 29,90 / 39,90 / 44,90 / 49,90 / 54,90 ; gilet 44,90 ; piscine 54,90 / 64,90 ; sac transport 44,90 / 49,90 ; gourde 24,90 ; gamelle pliable 14,90 ; tapis de léchage 19,90 ; kit fraîcheur chien 74,00 ; kit chat 69,90 ; kit balade 34,90.
- Risque : +5 € pèse proportionnellement plus sur les petits articles (gamelle pliable +50 %, tapis de léchage +34 %, filtres +34 %) ; prix Shopping moins compétitifs sur ces références. Marge D-34 toujours **non vérifiée** (prix CJ inconnus, connexion David requise).
- Fiche « Kit chat fraîcheur » mise à jour : 69,90 € contre 83,90 € séparément (54,00 + 29,90) ; filtres 19,90 €.
- Page Retours : la note interne « Note pour David … (à ne pas publier) » était affichée publiquement ; retirée de la page en ligne (elle reste dans PAGES-LEGALES.md).
- **Gamelle anti-éclaboussures pour la voiture** créée en **BROUILLON** (invisible, prix 0,00 non défini), collections chien / eau / balade. Demande Google : **inconnue** (Semrush : plus d'unités API). Prix d'achat et stock UE : **inconnus** (CJ derrière connexion). À activer seulement après : modèle CJ choisi en entrepôt UE, prix d'achat + port, calcul D-34, photos fournisseur, fiche ajustée au modèle réel.
- **Gamelle voiture supprimée** (décision David, 2026-12-21) : « gamelle anti renversement chien » 70/mois, « bol eau voiture chien » sans données (Semrush, D-46). Brouillon supprimé de la boutique.

## D-51 — Volumes des produits de la boutique (capture de David, 03:56, 2026-12-21)
Source : Semrush, analyse groupée de 40 mots-clés, base France. 26 lignes avec données ; 14 sans métriques (« pour afficher les métriques ») : gamelle voiture chien, gamelle flottante chien, gamelle eau voiture chien, bol anti eclaboussure chien, fontaine eau chat 2l, et (hors capture, probablement idem) recharge filtre, gilet grande taille, sac transport chat respirant / ventilé, gamelle silicone pliable, kit été chien, kit fraîcheur chien, kit chat été, accessoire été chien. Absence de la base = volume très faible probable (confiance ~70 %).

| Mot-clé | Vol. | KD | CPC € |
|---|---|---|---|
| piscine chien | 5 400 | 22 | 0,14 |
| fontaine a eau pour chat | 2 900 | 20 | 0,22 |
| gourde pour chien | 2 400 | 18 | 0,00 |
| fontaine ceramique chat | 720 | 16 | 0,33 |
| filtre fontaine a eau chat | 590 | 21 | 0,21 |
| gamelle anti eclaboussure | 590 | 20 | 0,10 |
| manteau rafraichissant chien | 480 | 13 | 0,20 |
| bassin pour chien | 210 | 17 | 0,10 |
| gamelle anti debordement chien | 170 | 18 | 0,10 |
| gamelle anti eclaboussure chien | 170 | 19 | 0,18 |
| gamelle anti renversement | 140 | 12 | 0,13 |
| gamelle de voyage chien | 110 | 11 | 0,21 |
| piscine pour chien rigide | 90 | 15 | 0,10 |
| gamelle pliable | 70 | 11 | 0,13 |
| tapis rafraichissant chien xl | 40 | — | 0,00 |
| fontaine chat silencieuse | 30 | — | 0,31 |
| tapis rafraichissant chien grande taille | 30 | — | 0,00 |
| filtre charbon / fontaine avec filtre / fontaine chat chien / gamelle chien voiture / gourde portable / piscine 160 cm | 20 chacun | — | — |
| gourde chien balade | 10 | — | — |
| abreuvoir voiture chien, gilet refroidissant chien | 0 | — | — |

**Clusters par produit (sommes de mots-clés, recouvrements possibles) avec D-35 à D-46 :**
- Tapis rafraîchissant ≈ 14 800–29 600 + 1 310 ; piscine ≈ 15 500 ; fontaine 2,5 L ≈ 13 100 ; sac transport chat 4 400 ; gourde 2 400 (×2 si « gourde pour chien » ≠ « gourde chien ») ; gilet 1 300 + manteau 480 = 1 780 ; filtres 880 + 590 = 1 470 ; tapis de léchage ≈ 1 430 ; **fontaine céramique 210 + 720 = 930 (limite)** ; **gamelle pliable / voyage ≈ 660 (complément)** ; kits : pas de données.
- **Gamelle anti-éclaboussures (usage maison) ≈ 1 140** (590 + 170 + 170 + 140 + 70) alors que l'angle voiture est nul (≤ 20). Le produit supprimé à 12 h passe donc le seuil sous l'angle « maison ». Prix d'achat et marge D-34 : inconnus.
- Termes de longue traîne (silencieuse, XL, grande taille, avec filtre, 160 cm) ≤ 40 : inutiles dans les titres.
- **Suite D-51 (accord David)** : « Gamelle anti-éclaboussures pour chien » recréée en **BROUILLON** (angle maison d'abord, voiture en bonus), handle gamelle-anti-eclaboussures-chien, collections chien / eau / balade, prix 0,00 non défini. À activer après prix CJ UE + calcul D-34 + photos fournisseur + fiche ajustée au modèle réel.
- Gilet : titre et description SEO enrichis avec « manteau rafraîchissant » (480/mois).

### D-52 — Sac de transport chat retiré (décision David, 2026-12-21)
- Produit **archivé** (pas supprimé : données gardées, invisible en boutique, réactivable). Raison : hors de l'angle hydratation + fraîcheur.
- Tuile « Chat » de l'accueil : « Fontaines, tapis frais, sac de transport » → « Fontaines, filtres, tapis frais ».
- Boutique : 12 produits actifs + 1 brouillon (gamelle anti-éclaboussures).
- Question de David : boutique « transport » à la place ? Données déjà payées (Semrush FR, sommes de mots-clés) : sac de transport chat 4 400, sac transport chien 2 400, cage transport chat 1 900, caisse transport chien 1 900, poussette chat 1 300, harnais voiture chien 880, sac à dos chat 720 ≈ 13 500/mois, CPC 0,11–0,17 €. Concurrence, prix de vente et prix CJ : **inconnus**. Avis : ne pas changer maintenant (voir réponse du 21/12).

### D-53 — Lancement sur l'hydratation : campagne Shopping préparée (décision David, 2026-12-21)
- Plan complet : CAMPAGNE-SHOPPING.md. Rien de créé ni payé.
- Shopping standard, CPC manuel (eCPC retiré du Shopping en 2023, source Google Ads Developer Blog), 10 €/jour, test 4 semaines ≈ 280 € max.
- Dans la pub : fontaine 2,5 L (principal), céramique, kit chat fraîcheur, gourde (test). Exclus : filtres et gamelle pliable (D-34 impossible à CR 1 %), produits fraîcheur jusqu'en mai.
- Seuils coût livré réel (avec marge de 20 %) à CR 1 % / 2 % : fontaine 11,02 / 20,19 € ; céramique 7,82 / 21,57 € ; kit chat 19,73 / 28,90 € ; gourde 3,42 / 8,42 €.
- Arrêt : groupe à 2 × M dépensés sans vente ; campagne à 150 € sans vente.
- Bloquant : prix CJ, SIRET, boutique sauvegardée, pages légales, photos fournisseur, app Google & YouTube, Merchant Center.
- Gourde renommée « Gourde pour chien avec bol intégré » (accord David) : « gourde pour chien » 2 400/mois contre « gourde chien balade » 10 (D-51). Titre SEO aligné ; adresse de la fiche inchangée (/products/gourde-chien-balade) pour ne casser aucun lien ; lien du kit balade mis à jour.

## D-54 — Prix du marché des fontaines filtrantes (recherche web, 2026-12-21)
Méthode : recherche web (sites des boutiques inaccessibles depuis la session : prix lus dans les extraits de recherche). Prix indicatifs, datés du relevé. Trafic des concurrents : inconnu (Semrush sans unités).
- **Génériques plastique 2–2,5 L :** 18,99–23,99 € (Amazon), 19,99 € (Cdiscount, Leroy Merlin), 27,90 € (Terranimo).
- **Marque Catit Pixi 2,5 L (plastique + inox) :** 30,99 € Zooplus, 33,99 € Zoomalia, 28,99 € Animalis, 39,90 € La Compagnie des Animaux (prix conseillé 56,99–59,99 €).
- **Inox / sans fil :** Catit Flower inox 3 L 35,99 € ; UAMLY 3 L 45,59 € ; inox 3,2 L 55,59 € ; PetSafe 360° inox 3,8 L 59,99–72,99 € ; Bandit sans fil 79,95–79,99 €.
- **Céramique :** Trixie Vital Flow dès 39,99 € ; Catit Pixi céramique 76,99 € ; PetSafe Avalon 2 L 87,99 € (4,5/83 avis).
- **Boutiques indépendantes :** CatPur dès 44,99 € (livraison 7–12 j) ; Heureux Minous 2,5 L 49,90 € (épuisé) ; Happyminet céramique dès 49,90 € ; Amour de Chat 59,90–74,90 € ; Maxinimals inox 2,2 L 79,99 € (5–10 j ouvrés) ; Oscar et Plume céramique 94 € ; Griffe d'Amour 94,99 € ; Pour Toi Mon Chat 144,90 € ; avis (D-48) Miaustore 4,7/527, Câlins et Ronrons 4,7/300+.
- **Filtres :** 2–4 € le filtre ; lot de 6 Catit Pixi 19,99 € (prix conseillé), OPurr 19,90 € ; lot de 3 ≈ 13–15 €.
- **Conséquence :** notre fontaine plastique 2,5 L à 54,00 € est ~1,7 × le prix de la Catit Pixi de marque (30,99 €) et ~2,7 × les génériques : position faible sur Google Shopping, où les prix sont côte à côte. Les indépendants qui vendent cher vendent de l'inox ou de la céramique. Notre céramique à 64,90 € est dans la fourchette (49,90–94,99 €). Filtres à 19,90 € : alignés. Délai ≤ 5 j (UE) : avantage face aux boutiques à 7–12 j.

## D-55 — Fontaine inox Alibaba + idée gamme repas (captures de David, 2026-12-22)
- Zhongshan Juyang Pump (CN, 4 ans, boutique 4,8/5 sur 1 749 avis ; produit 5,0 sur 3 avis seulement, 10 951 vendus) : fontaine inox 3,2 L USB, 9,87 € (1–499 pièces), échantillon affiché gratuit, port offert plafonné à 20 € sur la 1re commande, livraison 31/12–18/01, frais de dédouanement possibles.
- Avec TVA import 20 % : 11,84 € hors port, droits et envoi au client (inconnus). Départ Chine : incompatible avec la règle stock UE / ≤ 5 jours en envoi direct ; possible seulement avec un petit stock en France/UE. Non décidé.
- Seuils coût livré réel (CPC 0,22 €, marge 20 %) CR 1 % / 2 % : 59,90 € → 14,25 / 23,42 € ; 69,90 € → 19,73 / 28,90 €.
- Idée David : gamelles anti-glouton et distributeur automatique, même style inox. Demande non mesurée. Avis : anti-glouton d'abord, distributeur plus tard (SAV, panne = animal non nourri).

### D-56 — Délai assoupli, dropshipping pur (décision David, 2026-12-22)
- La règle « stock UE, ≤ 5 jours » est remplacée par **~8 jours acceptés**, en dropshipping (option DSers vue par David sur Alibaba). Pas de stock chez David.
- Écart constaté : la fiche Alibaba annonce 31/12–18/01 pour une commande du 22/12, soit **9 à 27 jours**. Le délai de 8 jours n'est pas confirmé.
- À confirmer avant GO : port à l'unité hors 1re commande, TVA/droits payés d'avance (DDP), délai réel, responsable UE (GPSR), certificats CE.
- CAMPAGNE-SHOPPING.md : la mention « ≤ 5 jours » est caduque ; afficher le délai réel une fois mesuré.

## D-57 — Volumes repas + inox (capture de David, 05:04, 2026-12-22)
Source : Semrush, analyse groupée de 13 mots-clés, base France. Volume (CPC €) :
- gamelle anti glouton 8 100 (0,14) ; … chat 5 400 (0,12) ; … chien 2 900 (0,13) ; … inox 110 (0,15) → **somme 16 510**
- distributeur croquettes chat 5 400 (0,20) ; distributeur automatique croquettes chat 2 900 (0,21) ; distributeur croquettes chien 590 (0,14) → **somme 8 890**
- fontaine a eau chat inox 590 (0,25) ; fontaine chat inox 260 (0,26) ; fontaine a eau chien inox 10 → somme 860
- tapis gamelle chien 720 (0,15) ; gamelle inox chien 320 (0,18) ; gamelle inox chat 260 (0,16)
- Tendances stables sur l'année (lecture visuelle). Sommes de mots-clés, recouvrements possibles.
- Avis : anti-glouton entre dans la gamme (demande > fontaine), vendue surtout en lot car petit panier ; « inox » n'est pas un mot recherché pour elle. Distributeur : demande réelle, après la fontaine.

## D-58 — Sourcing gamme repas (recherche web, 2026-12-22)
Prix fournisseurs lus dans des extraits de recherche, hors port/TVA/droits, souvent avec minimum de commande. Prix à l'unité livré France : **inconnu** partout. Aucun stock UE trouvé.
- Gamelle inox anti-glouton : 1,50–1,70 $ (100 pièces, Hangzhou Angel Home). Insert silicone seul : 2,24 $ dès 2 pièces (Shenzhen Jyc).
- Filtres 3,2 L : lot 16 filtres + 16 mousses 4,33 $ (AliExpress, 3 000+ vendus) ; compatibilité avec la fontaine choisie à vérifier.
- Gamelle inox flottante anti-éclaboussures 3 L : 5,60 $ dès 20 pièces (Chaozhou Nicety, annonce ancienne) ; AliExpress à l'unité ~12,49 $.
- Tapis silicone à rebord : 0,55–1,20 $ (50 pièces) ; 24 × 16 pouces 6,50–10 $ (500 pièces).
- Distributeur 3,5–4 L bol inox : 23–33 $ hors port, contre Zolia 39,99 € en France → NON.
- Prix FR gamelle inox anti-glouton : Zolia 6,69 € (Zoomalia), Pet Planet 23,99 € (Zooplus).
- **Correction D-57 :** lot fontaine + gamelle à 79,90 € trop cher (équivalent ~62 € ailleurs : 55,59 + 6,69). Viser 69,90 € : coût livré max 17,23 / 27,64 € (CR 1 % / 2 %, CPC 0,25). Gamelle seule : pas de pub.

### D-59 — Produits refusés par David (2026-12-22)
- Refusés : gamelle anti-éclaboussures (brouillon à supprimer de la boutique), insert silicone, gamelle anti-glouton (lecture de son message, à confirmer pour la gamelle inox). Distributeur déjà écarté (D-58).
- Gamme restante : fontaine inox, filtres compatibles, tapis de gamelle. Lot envisagé : fontaine + filtres + tapis à 69,90 €.

## D-60 — Boutique réduite à 3 produits (décision David, 2026-12-22)
- Gamme : fontaine, filtres, distributeur automatique de croquettes. Le tapis de gamelle et le lot de D-59 sont abandonnés.
- Archivés (récupérables) : céramique, tapis rafraîchissant, gilet, piscine, gourde, gamelle pliable, tapis de léchage, 3 kits.
- Fontaine 2,5 L plastique → **inox 3,2 L, 59,90 €** (handle fontaine-eau-chat-chien-inox, redirection depuis l'ancien). Contenu : seulement les données de la fiche Alibaba. Filtres : 19,90 €, texte adapté ; compatibilité à confirmer.
- Distributeur : créé en **brouillon** (gid 16188490580351, prix 0) faute de modèle et de prix fournisseur. Remplace le NON de D-58.
  Coût livré réel max (CPC 0,20, CR 1 % / 2 %) : 49,90 € → 10,45 / 18,78 € ; 79,90 € → 26,87 / 35,20 €. Achat relevé 23–33 $ hors port.
- Menu : Fontaine, Filtres, Conseils. Accueil : bloc Eau/Fraîcheur/Balade retiré, bandeau canicule → guide déshydratation du chat.
- Redirections vers /collections/all pour tapis, gourde, piscine (liens des 4 articles chaleur).
- À corriger avant ouverture : pages Livraison, CGV, Confidentialité annoncent un entrepôt UE et (Livraison) 5 jours max.
- CAMPAGNE-SHOPPING.md est périmé : à refaire avec le coût réel de la fontaine.

## D-61 — Boutique centrée sur la fontaine (décision David, 2026-12-22)
- La fontaine inox est le produit principal ; filtres (et distributeur plus tard) autour. Même boutique transformée, pas de seconde boutique.
- Accueil réécrit : achat direct de la fontaine en haut, texte adressé au propriétaire, chat / chien, 4 faits, filtres, questions. Fiche fontaine : rappel des filtres.
- Automatique : la 1re photo de la fiche remplace l'image d'ambiance en haut de l'accueil ; un produit actif ajouté à « Nos essentiels » apparaît dans « Autour de la fontaine ».
- À vérifier sur l'échantillon : bruit, reste d'eau en cas de coupure, filtre fourni, entretien (textes de la FAQ).

## D-62 — Nom et modèle de fontaine (2026-12-22)
- Hydracat : écarté. Produit homonyme chez petzeal.fr, voisins HydroCat / HydraFély ; hydracat.fr (enregistré le 03/12/2026) et .com pris (RDAP).
- Lapéo : écarté. lapeo.fr (depuis 2020) et .com pris (RDAP) ; proche de LABÉO (laboratoire de santé animale) et de la marque CLAPEO (INPI FR4268427, classes non lues).
- Clapotis : clapotis.fr et .com pris (RDAP).
- Candidat : **Moustao** (moustache + eau), .fr et .com libres au 22/12 (RDAP 404). Réserve : Gouttelo, .fr et .com libres. INPI non vérifié (le site bloque l'accès automatique) : à faire par David.
- Modèle recommandé : fontaine inox ovale, un seul bec, fenêtre ronde de niveau d'eau (capture de David, 3e ligne, 3e vignette ; référence à relever). Un seul modèle au lancement.

## D-63 — Nom Goutello et logo (choix de David, 2026-12-22)
- Nom : **Goutello** (orthographe de David). goutello.fr et .com libres au 22/12 (RDAP 404) ; gouttelo.* et gouttello.* aussi ; goutelo.fr/.com pris. Aucune boutique ni marque trouvée en recherche web ; homonyme proche : organisation « La Goutelo » (Auzat). INPI à vérifier par David.
- Logo : goutte avec museau, texte en Fraunces, bleu #2D6B7F. Fichiers dans `logo/` (SVG, blanc, icône, PNG). En place sur le thème (en-tête, icône d'onglet).
- Fontaine : fenêtre de niveau d'eau obligatoire (David). Modèle pas encore choisi ; 4 options proposées, préférence pour la ronde à fenêtre verticale (ligne 1, vignette 2).

## D-64 — Boutique 100 % chat, nouvelle accroche, animation d'accueil (David, 2026-12-22)
- **Cible : propriétaires de chat uniquement.** Appui chiffré (Semrush France, D-45 et suivantes) : « fontaine à eau chat » 6 600 et « fontaine chat » 3 600 contre « fontaine à eau chien » 590, « fontaine eau chien » 320.
- Nom **Goutello** confirmé par David. Recherche web : aucune marque ni boutique trouvée. INPI (403) et TMview (requête refusée) bloquent l'accès automatisé : recherche de marque **non faite**, à faire par David. goutelo.fr déposé le 2026-06-10 par un tiers.
- Accroche : « Fermez le robinet. Il a sa fontaine. »
- Animation : 5 s en boucle, chat au robinet, Kling 2.5 Turbo via Kie AI, 63 crédits (solde 38,97). Fichiers dans `media/`. En ligne en WebP animé (1,6 Mo) car une boutique non enregistrée refuse les vidéos ; à remplacer par le MP4 (0,9 Mo) après enregistrement (réglage « Vidéo principale de l'accueil »).
- Fiche fontaine : titre et adresse sans « chien » (fontaine-eau-chat-inox, redirection). Articles chien, lapin et guide canicule dépubliés, redirigés.
- Correction : le distributeur était resté ACTIF à 0 € depuis sa création ; repassé en brouillon.

## D-65 — Accueil plus vivant : calculateur, entretien, filtre, études (David, 2026-12-22)
- Animation du chat au robinet retirée (David n'aime pas). Prochaine vidéo : chat de dos ou de profil buvant à la fontaine **choisie**. Bloqué par le choix du modèle. Coût attendu : image 18 + vidéo 63 = 81 crédits Kie ; solde 38,97.
- Calculateur « Combien doit-il boire ? » : 52 ml/kg = 4 onces pour 5 livres de poids de forme (Cornell Feline Health Center, page Hydration).
- Études affichées telles quelles : Robbins 2019 (PMC10814304), 14 chats, pas de différence moyenne entre bol et fontaine, 3 chats avec une préférence ; Cornell (Chronic Kidney Disease). Grant 2010 : pas d'effet net non plus. **Interdit d'écrire « fait boire plus » ou « prévient les calculs ».**
- Filtre : seulement poils, miettes, poussières. Chlore, goût, calcaire : à n'écrire qu'après composition confirmée par le fournisseur (le charbon réduit chlore et goût, il ne retire pas les bactéries : CDC).
- Lave-vaisselle : l'inox le supporte sur plusieurs modèles concurrents (cuve oui, pompe et filtre non). Pour notre modèle : **inconnu**, à demander au fournisseur (fenêtre, joint, LED).
- Fréquence du filtre « 2 à 4 semaines » : provisoire, à aligner sur la notice (une marque concurrente dit 1 à 2 semaines).

## D-66 — Microplastiques : pas d'allégation sur le filtre (2026-12-22)
- Des filtres de cuisine testés en laboratoire en retiennent (Cherian 2023, PMC10054062 : 78–86 % des fragments de PVC, 94–100 % de PET pour les modèles à membrane ; particules de 30 à 1 000 µm). Aucun test trouvé sur un filtre de fontaine pour animaux.
- Sur le site : « L'eau repose dans du métal » (cuve inox). « Élimine les microplastiques » seulement avec un rapport de laboratoire sur NOTRE filtre.

## D-67 — Modèle de fontaine choisi : n° 25 (David, 2026-12-22)
- Ronde, inox, **fleur** au centre, **fenêtre verticale** en façade. Ligne 4, vignette 9 de la liste Alibaba (Zhongshan Juyang Pump). Image : `fontaines/choix-25.jpg` (capture floue).
- À confirmer pour CE modèle : référence, 3,2 L, prix livré en France taxes comprises, composition et format du filtre, lave-vaisselle, fenêtre transparente, matière de la fleur (inox ou plastique), notice, CE, photos HD avec accord écrit.
- Points faibles : pétales plus longs à nettoyer qu'un robinet.
- Image d'accueil : chat de profil à la fontaine fleur (`media/chat-fontaine-fleur.jpg`, nano-banana-pro, 18 crédits, solde Kie 20,97), faite d'après la vignette floue. Écarts vus : finition brossée au lieu de polie, rebord plus plat, fleur simplifiée. Illustration provisoire, à refaire d'après les photos HD avant l'ouverture. Vidéo : 63 crédits, manque 42.
- Bandeau d'accueil paysage 21:9 : le chat marche vers la fontaine (`media/bandeau-chat-fontaine.jpg`, 18 crédits, solde Kie 2,97). Sert aussi de première image pour la future vidéo en boucle (63 crédits pour 5 s).

## D-68 — Accueil plus vivant et plus émotionnel (David, 2026-12-22)
- Vidéo en boucle (4,5 s) : le chat entre, laisse derrière lui l'écho gris de sa silhouette, boit. Kling 2.5 turbo ; effet ajouté par nous (pas de particules, demande de David) ; `media/chat-marche-fontaine.mp4/.webp`.
- Textes qui touchent le propriétaire (attente, eau stagnante, absence), sans allégation de santé (D-65 maintenu).
- Image des filtres remplacée par un schéma animé : la forme réelle du filtre est inconnue. Photo réelle à mettre quand le fournisseur l'envoie.

## D-69 — Pack fontaine + 6 filtres, livraison offerte (David, 2026-12-22)
- Pack = les deux articles ajoutés ensemble, 79,80 €. Livraison gratuite dès 65 € déjà réglée dans Shopify (sinon 7,99 €) : fontaine seule 59,90 € payante, pack gratuit. Si un prix ou le seuil change, revoir les textes (`pack.*`, page Livraison).
- « Retours 14 jours » retiré du bandeau et de l'accueil. Conservé sur Retours et CGV : information obligatoire (droit de rétractation, Code de la consommation L221-5 et L221-18).
- Page Livraison : fausse mention « entrepôt UE, aucun frais de douane » retirée, à compléter avec le fournisseur. Tarif « Express » 10,99 € actif dans Shopify : à supprimer si le fournisseur n'a pas d'envoi rapide.

## D-70 — Filtre et impuretés : ce que disent les sources (recherche web, 2026-12-22)
- Composition de NOTRE filtre : inconnue (aucune fiche trouvée pour Zhongshan Juyang Pump). Fontaines inox 3,2 L comparables vendues avec charbon actif et mousse ; Catit : maille + charbon + résine. Charbon probable, à confirmer.
- Charbon actif : réduit chlore, goûts et odeurs (Univ. du Nebraska G1489). Résine : calcium et magnésium (selon Catit).
- Microplastiques : charbon + résine sans membrane nettement moins efficaces qu'avec membrane (Cherian 2023, PMC10054062). Aucun test trouvé sur un filtre de fontaine pour animaux. Pas d'allégation.
- Microplastiques chez le chat : particules suspectes chez 18 chats sur 24, effet inconnu (PMC9367336).
- Eau dure et calculs : pas de preuve. Eau du robinet potable = convient au chat. Ne pas écrire que l'eau non filtrée rend malade.
- Section « Ce qu'il y a vraiment dans son eau » ajoutée à l'accueil. Charbon à ajouter dès confirmation écrite.

## D-71 — Prix : fontaine 50 €, filtres x6 15 € (David, 2026-12-22)
- Pack = 65,00 €, pile au seuil de livraison offerte (65 €). Un prix en 49,90 / 14,90 (64,80 €) ferait perdre la gratuité. Aucun prix barré.
- Coût livré réel max (D-34, CPC 0,25 €, marge 20 %), CR 1 % / 2 % : fontaine seule 6,33 / 16,75 € (avant 11,75 / 22,17) ; pack 14,55 / 24,96 € (avant 22,65 / 33,07). Port de 7,99 € payé par le client sur la fontaine seule non compté.
- Coût fournisseur livré en France : inconnu. À demander avant toute pub.

## D-72 — Prix 49,90 / 14,90 €, seuil 60 €, photos produit JS-36 (David, 2026-12-22)
- Remplace les prix de D-71. Pack 64,80 €. Livraison : 7,99 € jusqu'à 59,99 €, offerte dès 60 €. Coût livré réel max CR 1 % / 2 % : seule 6,28 / 16,70 € ; pack 14,44 / 24,85 €.
- À VÉRIFIER : Shopify avertit que la boutique peut utiliser les tarifs réglés par « Marchés » ; accès refusé d'ici. Tester le pack au paiement une fois la boutique enregistrée.
- Modèle = **JS-36 Argent**, prise Euro, 9,87 € pièce de 1 à 499 (capture David, promo -13 % jusqu'au 31/12, prix normal 11,34 €). Transport et taxes en plus : inconnus.
- 4 photos produit faites par IA d'après la photo du fournisseur (`fontaines/js36.jpg`, fichiers `media/produit-*.jpg`). À remplacer ou à vérifier avec l'échantillon. Google Merchant Center demande de garder la métadonnée signalant une image créée par IA.
- La fleur des images du chat (accueil) vient de l'ancienne vignette floue : à refaire avec la vraie fleur.
- Vue démontée : pas publiée, la vignette du fournisseur est trop petite pour connaître les pièces internes.

## D-73 — Fiche fabricant JS (captures David, 2026-12-22)
- Annonce Alibaba 1601725949330 (gamme JS, photos du modèle à robinet) : inox 304, 3,2 L, 22,5 × 10,5 cm, 0,8 kg, boîte 23 × 23 × 13 cm, moins de 25 dB, CE/FCC/RoHS annoncés, « dishwasher safe ». Fourni : fontaine, chargeur, 1 filtre, pompe, notice. Boîte neutre en anglais.
- Filtre : tampon oblong **au charbon actif** (« remove bad taste and odor, filter hair and dirt ») + mousse autour de la pompe. Textes du site mis à jour, attribués au fabricant pour le bruit et le lave-vaisselle. Toujours rien sur les microplastiques.
- À CONFIRMER pour le JS-36 : même filtre et où il se loge (le modèle à robinet a une fente dans le plateau, invisible sur la photo du JS-36) ; matière de la fleur ; nombre de filtres (tableau 1, photo 3) ; certificats CE/RoHS en PDF ; notice en français.
- ALERTE délai : livraison standard Alibaba affichée **du 31 déc. au 18 janv.**, soit 9 à 27 jours, contre 7–8 acceptés par David.
- Images : vue démontée légendée et lot de 6 filtres. Le plateau à trou central est déduit de la photo JS-36.

## D-74 — Page produit réorganisée, vraie fleur sur les images du chat (22/12)
- David trouve la page produit trop vide. Désormais : une grande photo qui défile (flèches + miniatures), achat et points clés à côté, le reste en pleine largeur dessous.
- Chat couché refait avec la JS-36 et en ligne. Vidéo du haut de page : en cours de calcul chez Kie.

## D-75 — Couleurs du site (22/12)
- David trouve le site trop blanc, et refuse le beige. Fond bleu d'eau #E6F0F3, zones #C8DEE4, encadrés blancs, pied de page #173F4C.

## D-76 — Vidéo du haut de page : ancienne vidéo, vraie fleur (22/12)
- David préfère l'ancien chat à une nouvelle vidéo générée. Seule la fleur est remplacée, image par image, par celle de la JS-36. Fichiers : media/chat-fleur-boucle.webp, .mp4, chat-fleur-affiche.jpg.

## D-77 — Mise en avant du modèle, sans « inédit » (22/12)
- David veut insister sur un modèle inédit. Faux et risqué (catalogue Alibaba, revendable par tous) : remplacé par ce qui se voit et se prouve, la fleur et la fenêtre sur la même fontaine. Grande section sur l'accueil et accroche de la fiche.
- Prix au format « 49,90 € » dans le thème ; lien de confidentialité vers la page française.

## D-78 — Boutique enregistrée sur le compte de David (22/12)
- Connexion Shopify passée de Signal Terre à Goutello. Forfait affiché : Basic. Boutique sans mot de passe au moment du contrôle.
- Le port vient du marché France, pas du profil d'expédition. Son seuil gratuit était resté à 65 € : le pack (64,80 €) payait 7,99 €. Passé à 60 €.
- Français ajouté ; l'anglais reste la langue par défaut, à changer dans l'administration.

## D-79 — Demande vérifiée sur Semrush (captures de David, France, 22/12)
- Fontaine : « fontaine a eau chat » 27 100/mois, « fontaine à eau pour chat » 8 100, « fontaine à eau chat » 6 600 (CPC 0,21 €), « fontaine chat » 3 600 (0,24 €), « fontaine a eau pour chat » 2 900 (0,22 €). Variantes possibles des mêmes recherches : ne pas additionner.
- Précis : « fontaine chat inox » 260 (0,26 €), « fontaine à eau chat inox » 170 (0,24 €), « silencieuse » 210 (0,19 €), « céramique » 1 000. « Fleur » absent des lignes visibles (tri par volume, coupé à 90).
- Filtres : 880 et 260. Distributeur : « distributeur de croquettes pour chat » 9 900, « distributeur croquettes chat » 5 400 (0,20 €).
- Densité de concurrence publicitaire 1,00 (maximum). Pic saisonnier net au 8e mois affiché sur 12 (été probable).
- Conclusion : demande validée ; rentabilité non validée (coût livré inconnu).

## D-80 — Enchères Google Ads au lancement (22/12)
- Shopping standard, CPC manuel, 10 €/jour. 50 €/jour pendant 7 jours = 350 €, soit 50 à 70 % du budget total (500–700 €) : refusé au départ.
- Repère au CPC de 0,25 € : 10 €/jour ≈ 40 clics/jour. Arrêt et diagnostic à 150 € sans vente (≈ 600 clics).
- Hausse du budget seulement si le coût pub par vente reste sous la marge par vente. Pas de lancement avant coût livré, échantillon et paiement en place.

## D-81 — SEO de base (22/12)
- Guide publié : /blogs/conseils/choisir-fontaine-a-eau-chat. Catégories Shopify renseignées (fontaine : Fontaines d'eau ; filtres : Gamelles, mangeoires et abreuvoirs). Méta-descriptions de Livraison, Retours, Contact.
- Thème : titre et description Google de l'accueil, nom Goutello à la place de « My Store », lien vers le guide. En attente de publication.
- Reste : domaine propre, Search Console, français par défaut, marque produit encore « My Store ».

## D-82 — Fontaine mise en pause, nouvelle recherche produit (David, 22/12)
- Déclencheur : deux boutiques similaires à 0 de trafic (Source Féline, 2 semaines ; Chat d'Honneur, 3 semaines). Signal trop jeune pour conclure sur la demande ; il montre surtout que le concept se copie vite.
- Goutello reste en l'état, rien de supprimé. 100 nouvelles pistes, jamais mesurées, dans LISTE-100-PISTES.md.
- Tri prévu : volume ≥ 2 000, CPC ≤ 0,35 €, puis prix de vente face aux génériques, coût livré, concurrents de plus d'un an.

## D-83 — Critères de David pour le nouveau tri (22/12)
- Volume ≥ 10 000/mois ; CPC ≤ 0,70 ; demande stable ou pic à venir. Remplace le tri de D-82.
- Condition de prix ajoutée (règle D-34, coût livré = 25 % du prix) : prix minimum à 1 % / 2 % de conversion = 57/29 € (CPC 0,20), 99/50 € (0,35), 141/71 € (0,50), 197/99 € (0,70).
- 108 mots-clés déjà mesurés passent volume + CPC ; la plupart restent écartés (lourds, marques, saisonniers). À revoir au prix réel : sac de couchage, handpan, couteau japonais, massicot, casque anti-bruit, lampe frontale.

## D-84 — Précision de David sur le volume (22/12)
- Le seuil de 10 000/mois s'entend déclinaisons comprises (somme des requêtes du même produit), pas sur un seul mot-clé. Corrige D-83.
- Comptage : même produit et intention d'achat seulement ; hors marques, notices, « gratuit », DIY ; variantes d'accent ou d'ordre des mots comptées une fois (la plus forte).
- Premier passage : mot principal ≥ 2 000, puis relevé des déclinaisons. LISTE-100-PISTES.md redevient utilisable.

## D-85 — Tri des 100 pistes (captures Semrush de David, 23/12)
- 40 pistes ≥ 2 000/mois avec CPC ≤ 0,70 (data/semrush/capture_100_pistes_2026-12-23.csv). 8 dépassent 10 000 sur le seul mot principal.
- Prix relevés par recherche web (indicatifs). Éliminés : applique sans fil (Action 5,95 €), brise-vue (Truffaut 11,23 €). Rideau thermique tendu (32,99–52,40 € pour un minimum de 33 à 65 €).
- Restent 3 : sacoche vélo (5 400 ; 0,11 €), table puzzle + tapis (4 400 + 2 900 ; 0,09 €), horloge murale (14 800 ; 0,18 €).
- Coût livré max (D-34, conversion 1 %) : sacoche à 59,90 € → 23,4 € ; table puzzle à 89,90 € → 41,5 € ; horloge à 49,90 € → 12,1 €.
- Prochaine étape : déclinaisons dans Keyword Magic Tool, puis concurrents et prix fournisseur livré.

## D-86 — Horloge murale passe devant la sacoche vélo (23/12)
- Demande (captures David) : horloge 14 800 + « design » 3 600 + « grande » 2 400, CPC 0,18, creux ≈ 55 % du pic. Sacoche 5 400 + guidon 1 900 (hors doublons et Decathlon), CPC 0,11, saison de mai à octobre environ. Totaux bruts Semrush (148 200 et 72 700) non retenus : doublons, marques, hors sujet.
- Grand format 60 cm métal vendu 79,99–89,99 € (Vente-unique, Kaufland). Prix visé 79,90 € → coût livré max 28,5 € à 1 % de conversion, 36,0 € à 2 %.
- Boutiques spécialisées trouvées : murs-du-temps.com, horlogedesign.fr, horlogerducoin.com, cotehorloge.com, ma-petite-horlogerie.com. Âge et revenu inconnus : à vérifier sur Brandsearch.
- Inconnu : prix usine d'une 60 cm métal, transport d'un colis encombrant, casse.

## D-87 — Boutiques d'horloges : best-sellers relevés (23/12)
- Brandsearch (estimations, 2 crédits, quota épuisé jusqu'au 26/12) : murs-du-temps.com, créée vers 02/2023, 8 915 visites/mois, 17,7–32,1 k€/mois, +93 % sur 90 j, 41 % recherche naturelle, 15 % recherche payante. horlogedesign.fr, créée vers 03/2025, 4 508 visites, 10,9–19,8 k€/mois, −59 % sur 90 j, 31 % recherche payante. Aucune pub Meta active.
- Critère « 2 boutiques de plus d'un an avec revenu » : rempli sur estimations. Il s'agit de chiffre d'affaires, pas de bénéfice, et la fourchette paraît haute : 8 915 visites × 1 % × 80 € ≈ 7,1 k€.
- Tri popularité Ma Petite Horlogerie : 1 autocollante 44,90 ; 2 et 3 modèles 3D ; 6 zodiacale 114,90 ; 8 vintage à engrenages 89,90–109,90.
- Meilleures ventes déclarées : Murs du Temps (coucou, engrenages dorés, 3D), Horloge Design (engrenages métalliques 40 cm 119,90). Pages non lues en direct : contrôle anti-robot, non contourné ; source = extraits de recherche.
- Choix à chiffrer : horloge à engrenages, 89,90 € → coût livré max 34,0 € à 1 % de conversion, CPC 0,18. Autocollante 44,90 € → 9,4 €.

## D-88 — Sous-niches d'horloges mesurées (Semrush France, captures du 23/12)
- Déco mur (design 3 600, grande 2 400, vintage 1 900, industrielle 880, murale industrielle 720, engrenage 390, géante 260, salon 260, murale engrenage 90, chiffre romain 70) = 10 570 ; CPC 0,15–0,30. Seul usage au-dessus de 10 000, de peu.
- Coucou 4 400 + moderne 1 900 + suisse 1 000 = 7 300. Numérique 5 400 + 1 600 + led 320 = 7 320. Seniors 880 + 480 + 210 = 1 570. Engrenage seul 480. Cuisine 880, enfant 880, salle de bain 590.
- Correction de D-87 : l'engrenage est un modèle parmi d'autres, trop petit pour porter la boutique. Angle retenu : grande horloge déco, plusieurs styles.
- Repère : 10 €/jour à 0,19 € ≈ 1 580 clics/mois, soit 15 % des 10 570 recherches ou 6 % avec « horloge murale » (14 800). Le mot général est nécessaire, avec une clientèle qui compare à des modèles de 22–48 €.

## D-89 — Niche horloge : grande horloge déco de salon, 60 cm et plus (23/12)
- Prix fournisseurs relevés par recherche web (extraits, dates incertaines, à confirmer dans un panier livré en France) : AliExpress FR 60 cm métal 26,08–29,47 €, 40,73 €, jusqu'à 60,44 € ; prix d'appel 15,19 € ; port parfois 4,45–5,10 € ; 80 cm 47,58–60,56 € ; délai de 15 jours sur certaines annonces.
- Alibaba 60 cm engrenages : 8,06–8,58 € pièce (min. 2) mais 69,41 € de port par pièce, soit environ 78 € : trop cher à l'unité.
- Plafond 34,0 € pour 89,90 € (1 % de conversion). Le 60 cm AliExpress passe de justesse avec port ; le 80 cm demande un prix de vente d'au moins 115 €.
- CJdropshipping : vérification humaine, non contournée.
- À confirmer : prix final, taxes d'import, délai, emballage.

## D-90 — Horloge à chiffres romains : premier modèle candidat (photos David, 23/12)
- Google, produits sponsorisés : Murs du Temps « Grande Horloge Chiffre Romain noir / 40 cm » 199 €, port gratuit, retours 30 j ; modèle proche chez Leroy Merlin 256,99 €.
- AliExpress, modèle visuellement identique : 29,99 € TVA incluse, droits de douane en plus, 4,9/5, 9 avis fournisseur, 96 ventes environ, 0 avis français. Taille, port et délai non visibles.
- 199 € est un prix affiché, sans preuve de volume vendu. Repère inverse : 60 cm métal à 79,99–89,99 € chez Vente-unique.
- Hypothèse livrée 33 € (3 € de droits supposés), CPC 0,18, 1 % de conversion : reste par vente 7,8 € à 89,90 ; 14,4 € à 99,90 ; 27,5 € à 119,90.

## D-91 — Horloge éducative : NON (Semrush France, capture du 23/12)
- Pédagogique 210 + montessori 170 + apprendre l'heure 140 + éducative 110 = 630 ; avec horloge enfant 880 = 1 510 ; avec réveils enfant 720 + 170 = 2 400. « Time timer » 3 600 = marque, exclue.
- Prix vus 15–39 € : coût livré max 6,6 € à 39,90 € (CPC 0,18, 1 %). Demande et marge insuffisantes.

## D-92 — Regroupement des best-sellers de 8 boutiques d'horloges (23/12)
- Méthode : top 100 par popularité de ma-petite-horlogerie.com lu en direct (96 horloges murales, classées par mots du titre) ; 7 autres boutiques via extraits de recherche de leur page « meilleures ventes » ou accueil (listes partielles, choisies par le vendeur).
- Ma Petite Horlogerie : bois/nordique 20 (médiane 79,90), numérique 14 (69,90), sticker/miroir/3D 10 dont 9 dans le top 40 (44,90), industriel/engrenage/romain 10 (76,90), cuisine/salle de bain 10 (54,90), coucou 2. Biais : le nombre dépend aussi de la taille du catalogue.
- Présence en meilleures ventes : industriel/engrenages chez 5 (Murs du Temps, Horloge Design, Ma Petite Horlogerie, La Belle Horloge, Mon Horloge Murale) ; bois/scandinave chez 5 (Mon Horloge Murale, Horloge Design, Temps des Horloges, Côté Horloge, Ma Petite Horlogerie).
- Proposition : regrouper les deux en « loft : métal noir et bois », 60 cm. Inconnu : volumes « horloge murale bois » et « scandinave ».

## D-93 — Style loft (métal noir + bois) : demande validée (Semrush France, captures du 23/12)
- Bois : horloge bois 1 600 (0,25) + murale bois 1 300 (0,22) + scandinave 210 + murale scandinave 210 + grande murale bois 110 = 3 430 (seuil fixé : 3 000). Variantes « en bois » et pluriels non comptées.
- Style complet : industriel/vintage 4 050 + bois 3 430 + noire 480 + loft 20 + bois et métal 10 = 7 990. Avec grande 2 400, géante 260, salon 260 = 10 910, sans « design » (3 600) ni « moderne » (590).
- « loft » n'est pas un mot recherché : ambiance seulement, titres en bois / vintage / industrielle.
- CPC retenu 0,22 : coût livré max 36,2 € à 99,90 et 47,1 € à 119,90 (1 %).
- Reste à valider : 3 modèles sous ces plafonds.

## D-94 — Aperçu boutique loft (23/12)
- Image d'ambiance générée (`media/horloges/hero-loft.jpg`), 18 crédits Kie, solde 327,97. Elle montre une horloge inventée, trop grande pour une 60 cm (environ 120 cm face au canapé) : à refaire avec le vrai produit avant publication.
- Aperçu et planche envoyés à David, non publiés : les photos produits viennent d'un concurrent et servent au choix seulement.

## D-95 — N° 6 engrenages : modèle trouvé sur Alibaba (capture David, 23/12)
- Fuzhou Bolide Home Accessories : 7,50–18,81 €, min. 2 pièces, 4,9/5 (16 avis), 3 ans, −20 € sur l'expédition. Variante cuivrée 7,34–18,43 €.
- Fuzhou Farway : 5,58–7,19 €, min. 2, « livré avant le 25 mars » (trop long). Heze Forward 12,10–18,81 €, min. 10. Farway 58 cm « MDF bois » 12,47 €, min. 100.
- Annonces en bois / MDF : ne pas écrire « métal » avant confirmation de la matière.
- Port, taxes, taille correspondant au prix : inconnus. À 18,81 € l'horloge, port + taxes ≤ 17,4 € pour tenir 36,2 €. Port vu avant sur Alibaba pour une 60 cm : 69,41 € pièce.

## D-96 — Sourcing Europe : vidaXL a une gamme loft, mais vendue moins cher partout (23/12)
- vidaxl.fr, prix publics lus le 23/12, en stock, port offert dès 100 € : engrenages 58 cm 47,99 (métal + MDF) ; lignes noires 60 cm 49,99 ; romaine noire 60 cm 58,99 ; romaine bois 60 cm 65,99 ; romaine 80 cm 89,99.
- Les mêmes articles sont chez Auchan (60,99), Conforama, Truffaut (62,99), Showroomprivé (89,99) : extraits de recherche.
- Programme revendeur dropXL (sources tierces + page tarifs) : 30 €/mois, remise maximale 16 à 30 % selon pays, port inclus sur la plupart des marchés, emballage vidaXL. Taux France et base de la remise inconnus. Connecteur Shopify environ 29 $/mois.
- Coût estimé TTC si la remise s'applique au prix public : engrenages 33,6 à 40,3 ; lignes 35 à 42 ; romaine noire 41,3 à 49,6 ; bois 46,2 à 55,4.
- Alerte : à prix de marché (60 à 70 €), coût max D-34 à 1 % = 14,3 à 19,7 €. Le loft ne tient que si le client accepte 99,90 € et plus pour un produit visible à 48–66 €. Estimation de rentabilité ramenée d'une chance sur trois à une sur cinq environ (jugement).
- Sunsky (58 cm bois 13,62 $, 2,31 kg, carton 63 × 6 × 60 ; 60 cm fer 15,33 $) et BigBuy : vérification anti-robot, non contournée. Port Sunsky inconnu.

## D-97 — 1688 / Taobao : horloge peu chère, port décisif (recherche web, 23/12)
- Modèle 60 cm métal, 2 coloris, https://detail.1688.com/offer/605721945036.html : 78 ¥ (2–9 pièces), 75 (10–29), 72 (30+), envoi à l'unité annoncé, colis 62,5 × 6,3 × 64 cm, 2,8 kg. Lu dans un extrait de recherche, pas sur la page. Environ 9,6 € (à 8,1 ¥/€).
- Port agent vers l'UE, droits inclus, un seul prestataire (BuyChinaMade) : 8,4–11,6 $/kg par avion ; mer dès 2,8 $/kg à partir de 21 kg.
- Coût livré estimé (0,87 €/$ et 2 € de frais agent supposés) : 32–40 € au poids réel (2,8 kg), 42–54 € au volume (4,2 kg, diviseur 6000). Plafond 36,2 € à 99,90 et 47,1 € à 119,90.
- Comparaison : AliExpress 60 cm métal relevé à 26–29,50 €, parfois + 4,45–5,10 € de port (D-89). À l'unité, AliExpress reste moins cher.
- Hors lot de 5+ par mer (environ 20 €, 35–50 jours), 1688 ne règle pas le coût ; stock refusé (D-56).
- Douane : 3 € par catégorie d'article (≤ 150 €) depuis le 01/07/2026, frais de traitement 2 € depuis le 01/11/2026, TVA en plus.
- Horloge démontable en petit carton : aucune trouvée.

## D-98 — Tri direct sur 1688 : 4 modèles métal + bois retenus (23/12)
- 492 annonces lues, 252 horloges gardées après filtre (`data/horloges_1688_2026-12-23.json` : lien, nom, prix ¥, photo).
- Retenus : 1 planche de bois 69 ¥ (offer/1053645396297) ; 2 bois ondulé 78 ¥ (1061266837748) ; 3 carte du monde 43,7 ¥ (1106660294682) ; 4 romaine bois clair 49 ¥ (738910707367). Prix affichés = souvent la plus petite taille. Taille, poids et matière exacts inconnus : fiches 1688 derrière connexion.
- Prix France de produits proches (recherche web) : métal + bois 60 cm 119,90 et 167 (1001pendules), 254,07 (ReCollection), 199,90 en 48 cm (Horloge Avenue), mais 64,99 chez Cdiscount. Carte du monde 60 cm : 79,99 (Paris Prix), 80,90 (DCasa), 139–139,90 (Murs du Temps, Horloge Design). Bois ondulé et planche 12/9 : aucun équivalent trouvé (recherche texte seulement).
- Correction D-97 : l'annonce 605721945036 (78 ¥) n'existe plus (redirection 404 sur m.1688.com).
- Correction D-97 : AliExpress réglé sur la France affiche surtout 52,69–79,69 € pour une 60 cm métal ; les moins chères 37,79 et 40,59 € (prix d'appel, port non lu). La fourchette 26–35 € était trop optimiste. 1688 + agent (32–40 € au poids réel) redevient compétitif.
- Accès : AliExpress a demandé une vérification sur 5 pages sur 6 ensuite ; arrêt, non contourné.

## D-99 — Ligne loft confirmée, 3 modèles (23/12)
- 1 Engrenages noirs 55 ¥ (1688 offer/582088756646 ; titre : grande taille, métal, LOFT industriel, envoi à l'unité) ; 2 planche de bois 69 ¥ (1053645396297) ; 3 romaine bois clair 49 ¥ (738910707367).
- Écartés : bois ondulé (style nature/bohème), carte du monde (concurrencée).
- Agent privé : option ouverte. Même devis à demander à CJ et à 2 agents ; aucun paiement avant devis écrit et échantillon. Délais annoncés par un blog commercial : 20–45 jours en standard, à faire confirmer (limite David : 7–8 jours).

## D-100 — Catalogue loft de 10 modèles (23/12)
Métal et bois : La Planche 1053645396297, La Romaine claire 738910707367, La Romaine foncée 866369968833, L'Horizon 745887320074, Le Chevron 1054898643325. Engrenages : L'Atelier 582088756646, L'Atelier laiton 684817130346. Métal noir : La Gare 612437633235 (60 cm au titre), La Verrière 611067327567, L'Éolienne 830250061225. (Numéros d'annonces 1688.)
- Prix visé 99,90 € (coût livré max 36 €), sauf L'Horizon et L'Éolienne 119,90 € (47 €).
- Test pub avec 3 modèles : La Planche, La Romaine claire, L'Atelier. PDF envoyé à David, non versé au dépôt (photos fournisseurs).

## D-101 — Ajout de 5 vintage industriels au catalogue (15 modèles, 23/12)
La Manufacture 607380781917 (60 cm au titre, 62 ¥), Le Mécanicien 1003209286558 (98 ¥, visé 119,90 €), La Roue dentée 970287212983 (54 ¥), L'Entrepôt 671489077431 (18 pouces ≈ 46 cm, envoi à l'unité annoncé, 75 ¥, visé 89,90 €, livré max 30,7 €), La Grange 668241061365 (32 ¥). (Annonces 1688.)
- Le test pub reste à 3 modèles ; La Manufacture ressemble au modèle déjà vendu 89,90–109,90 € par Ma Petite Horlogerie.

## D-102 — Catalogue refait : 15 modèles, remplace D-100 et D-101 (23/12)
- Nouveau critère lu sur les pages catalogue 1688 : quantité minimum. 14 modèles sur 15 à 1 pièce ; La Verrière à 2.
- Retirés : La Roue dentée (min 35), L'Horizon (2), La Grange (2), ancienne Manufacture 607380781917 (2). Bois ondulé écarté aussi (10).
- Trio pub : 1 La Planche 1053645396297, 2 La Romaine claire 738910707367, 3 Le Mécanicien 1003209286558.
- Autres : 4 L'Atelier 582088756646 ; 5 La Manufacture 560505172289 (58 cm, MDF au titre) ; 6 L'Atelier laiton 684817130346 ; 7 La Machine 985786200462 (18 pouces, 100+ vendues) ; 8 L'Entrepôt 671489077431 ; 9 Le Bronze 671622544540 ; 10 La Romaine foncée 866369968833 ; 11 La Vieille Ville 1016298791074 ; 12 Le Chevron 1054898643325 ; 13 La Gare 612437633235 (60 cm) ; 14 L'Éolienne 830250061225 ; 15 La Verrière 611067327567.
- Ventes : affichées pour La Machine seulement ; les autres inconnues. Classement = minimum, style, variété, concurrence vue ; pas une preuve de ventes.

## D-103 — Préférence David : agent privé (23/12)
- À consulter : HyperSKU (Trustpilot ~283 avis, note ~4,8 à confirmer ; fiche Shopify : pas de minimum ; page FR : 5–12 jours ; un avis tiers contredit : 500 pièces) et FFOrder (Trustpilot 4,8, ~87 avis ; délais France non documentés). CJ gardé comme prix de comparaison.
- En réserve : Wiio (~4,5, 462 avis) et SourcinBox (4,5, 149 avis), avis partagés.
- Limite : chiffres issus d'extraits de recherche, pages non ouvertes (hôtes bloqués) ; Trustpilot à revérifier par David.
- Portefeuille prépayé : recharger seulement le montant d'une commande.

## D-104 — Catalogue élargi à 40 modèles, remplace D-102 (23/12)
- Décision David : pas de limite à 15, tous les bons modèles. Retenu : 40 sur 252, tri visuel (style loft), minimum ≤ 2 pièces ou inconnu (4 modèles : La Scierie, La Roue dentée, La Turbine, La Sangle), sans doublon évident.
- Écartés aussi : copies visibles de marques ou designs connus (cadran type Rolex, Bape, horloges type Nelson et Nomon).
- Liste et liens : `data/devis-agent-horloges.xlsx`, à remplir par l'agent.
- Agent : David cherche sur Fiverr. Paiement dans Fiverr seulement.
- Un modèle entre en boutique si son coût livré respecte la règle D-34. Pub : même budget (150 € d'arrêt), jugée au niveau de la boutique ; 3 à 5 modèles poussés, le reste à enchère plus basse.

## D-105 — Mots précis d'horloges : trop petits ; base « horloge murale » (Semrush France, capture partielle du 23/12)
- 55 mots demandés, 17 lignes visibles (bas du tri par volume). À 20/mois : murale campagne, carte du monde, fer forgé, gare, mécanisme apparent, soleil, steampunk, style ancien, rondin de bois, style ancien (sans murale), style usine. À 10 : métal noir, murale métal noir. À 0 : métal et bois (2 formes). Sans donnée : grande chiffres romains, géométrique. Haut du tableau non vu.
- Décision : tous les titres commencent par « Horloge murale », puis style recherché (grande, vintage, industrielle, bois, noire), puis détail et taille confirmée. Pas de campagne par forme.
- « horloge murale » (14 800, CPC 0,18) = clientèle large, comparaison à 22–48 € ; mots de style = 10 910. Suivre les deux séparément dans les termes de recherche.

## D-106 — Mots précis d'horloges, haut du tableau (Semrush France, 23/12)
- Relevé : `data/semrush/horloges_precis_2026-12-23.csv`. Principaux : murale originale 1 900 (0,22), silencieuse 480 + 390, de gare 480, tailles 50/60/80 cm 630, dorée 260, steampunk 260, bois et noir 210 + 70.
- Correction D-105 : « horloge steampunk » 260 et « horloge de gare » 480 ; seules les formes avec « murale » sont à 20.
- Hors silencieuse, gare, ancienne, atelier et campagne (intention floue) : 5 080 recherches en plus des 10 910 de style, soit près de 16 000, au niveau de « horloge murale » (14 800). Recouvrement possible entre variantes proches.
- 5 modèles à pousser : 1, 2, 17, 19, 25 (numéros D-104), sous réserve du coût livré. « Silencieuse » dans les titres seulement si l'agent confirme.

## D-107 — Horloge Avenue et Côté Horloge (captures Brandsearch de David, 23/12)
- Horloge Avenue : 8 mois, 39 produits, 1,3 k visites/mois, 3,8–6,9 k$/mois estimés, pic à 19,6 k$ cet été, −56 % sur 1 mois, projection ≈ 3,3 k$. Balises Google Ads et Bing, 0 pub Meta. Top 8 : géométrique métal bois 169,90 ; vintage Paris 44,90 ; organique bleue 39,90 ; rectangulaire bois 129,90 ; ronde bois + cercle noir 159,99 ; métal noir pendule 214,90 ; rétroéclairée 59,90 ; géométrique colorée 199,90.
- Côté Horloge : 6 mois, 99 produits, 4,9 k visites/mois, 4,6–8,4 k$/mois estimés, trafic +14 % en novembre, pubs Google 4 → 6 (12/10), 0 pub Meta. Top 8 : carrée vintage 49,90 ; japandi 54,90 ; six modèles à 34,90 (Provence, bois marqueté, Batignolles, chats, bois bleu, enfant).
- Revenus sans doute surestimés : 1,3 k visites × 1 % × 130 € ≈ 1,7 k€ ; 4,9 k × 1 % × 40 € ≈ 2,0 k€. Sources de trafic non visibles.
- Aucun engrenage dans les deux top 8. Cercle noir + bois présent à 159,99 (proche de La Planche et du Rondin).
- Vintage imprimé présent chez les deux (34,90–44,90) : coût livré max D-34 à CPC 0,22 et 1 % = 0,6 € à 34,90 et 6,0 € à 44,90. Refusé.
- Pub : L'Atelier laiton (19) remplacé par Le Rondin (6). À pousser : 1, 2, 6, 17, 25. Prix de La Planche et du Rondin : tester 119,90 si la taille est de 58–60 cm.

## D-108 — Ma Petite Horlogerie (captures Brandsearch de David, 23/12)
- 4 ans, WooCommerce, 947 produits, 9,1 k visites/mois (+41 % en novembre), 17,2–31,2 k$/mois estimés, pubs Google 2 → 4 (31/08), 0 pub Meta. Contrôle : 9,1 k × 1 % × 40 € ≈ 3,6 k€.
- 8 produits en « Bestsellers », sans rang affiché (fiabilité faible) : 4 horloges enfant 27,90–43,90 ; 2 minuteurs visuels 28,90–39,90 ; réveil laser 77,90 ; horloge voiture 22,90. Aucun métal + bois ni engrenage. Contredit le tri popularité du site (D-87).
- Bilan 3 boutiques, 24 best-sellers : 3 proches du loft (tous Horloge Avenue, 159,99–214,90), 0 engrenage. La vente du loft reste non prouvée ; appuis = volumes de recherche et prix affichés.
- Horloge enfant : toujours NON (D-91) ; coût livré max 1,1 € à 35,90 et 5,5 € à 43,90 (CPC 0,22, 1 %).
- Chance de rentabilité estimée : environ 1 sur 5 (jugement). Suite : devis, échantillon, test pub plafonné à 150 €.
- Sources de trafic introuvables par David : à lire le 27/12 (tâche programmée).

## D-109 — Boutique élargie à 4 rayons, catalogue à 52 (23/12)
- Idée David. Positionnement : grandes horloges murales déco. Rayons : Bois et métal ; Industriel ; Design moderne ; Vintage et rétro.
- Appuis : design 3 600 + moderne 590 + grande design 170 + minimaliste 140 = 4 500 ; modèles modernes d'Horloge Avenue 169,90–214,90. Rétro seul : 190, donc regroupé avec vintage (1 900).
- Ajouts, numéros 1 à 40 inchangés : 41 à 48 design moderne, 49 à 52 rétro. Tableau agent mis à jour. Écartés : quatre horloges à pendule de type « espagnol » (proches de designs de marque).
- L'Éclat (48, lumineuse) : alimentation et marquage CE à vérifier avant vente.
- Exclus : enfant, numérique, coucou, cuisine, stickers.
- Devis prioritaire : 1, 2, 6, 17, 25 et 41 L'Orbite. Pub toujours limitée à 5 modèles et 150 €.

## D-110 — Catalogue final : 16 modèles, 4 par rayon, remplace D-104 et D-109 (23/12)
- Bois et métal : 1 La Planche, 2 La Romaine claire, 3 Le Rondin, 4 Le Chevron. Industriel : 5 Le Mécanicien, 6 La Machine, 7 L'Atelier, 8 La Manufacture. Design moderne : 9 L'Orbite, 10 Le Grand Douze, 11 La Palme, 12 Le Croissant. Vintage et rétro : 13 L'Entrepôt, 14 La Vieille Ville, 15 Le Bronze, 16 Les Feuilles.
- Nouvelle numérotation. Tous à 1 pièce minimum (page catalogue 1688). Liens : `data/devis-agent-16-horloges.xlsx`.
- Choix = minimum 1, variété, style, prix concurrents ; ventes non prouvées.
- Pub : 1, 2, 3, 5, 9 en premier, selon coût livré.

## D-111 — 5e rayon « À poser », catalogue à 20 (Semrush, capture David, 23/12)
- Volumes : à poser 720 (CPC 0,13), de table 390 (0,24), de cheminée 170 (0,16) = 1 280, CPC pondéré 0,17. Seuil fixé avant lecture (1 000, CPC < 0,25) : passé.
- Refusés : balancier 320 + 50 + 30 = 400 ; extérieur 260 + 40 + 40 = 340 ; miroir 170 + 70 = 240. Mon hypothèse « balancier prometteur » était fausse.
- Coût livré max (CPC 0,17, 1 %) : 59,90 → 18,4 € ; 69,90 → 23,9 ; 79,90 → 29,4.
- Prix vus (recherche web) : simples 22,99–39,90 ; bois et béton 59. Prix d'une horloge à poser à engrenages : inconnu.
- Numéros 1 à 16 inchangés. Ajouts : 17 Le Bistrot doré (78 ¥, min 2), 18 Le Guéridon (98 ¥, min 2), 19 Le Cadre (101 ¥, min 1), 20 La Malle (81 ¥, min 1). Quatre modèles à engrenages écartés (minimum 5 ou 6). Taille et poids inconnus.
- Pub : rayon hors premier test sauf si coût livré sous le plafond. Tableau : `data/devis-agent-20-horloges.xlsx`.

## D-112 — Boutique 100 % horloges murales (décision David, 23/12)
- Rayon « À poser » (17 à 20) retiré, D-111 annulée. Retour à D-110 : 16 modèles, 4 rayons, mêmes numéros.
- Fichiers valables : catalogue-16-horloges.pdf et `data/devis-agent-16-horloges.xlsx`.

## D-113 — Sections transversales proposées, sans nouveau produit (23/12)
- Aucun 5e style mural au-dessus de 1 000 recherches hors catalogue. Scandinave 420, dorée 260, miroir 240 : trop petits.
- Entrées de menu à créer avec les 16 modèles : Originales (1 900, CPC 0,22) ; Grandes horloges (environ 3 000) si 58-60 cm confirmés ; Silencieuses (870) si l'agent confirme par modèle.
- Un même modèle peut être dans plusieurs sections.

## D-114 — Rayon « Premium » : 4 pièces, 17 à 20 (demande David, 23/12)
- Le tri D-98 excluait les prix au-dessus de 140 ¥. Nouvelle lecture : 16 recherches 1688, 187 horloges entre 110 et 650 ¥.
- 17 Le Grand Rouage 280 ¥ (1040127370396, min 1) ; 18 L'Explorateur 415 ¥ (1079571518378, min 1, engrenages métal selon le titre) ; 19 L'Olivier 220 ¥ (727232845223, min 2, 16 pouces ≈ 40 cm) ; 20 La Boussole 299 ¥ (881113005388, min 1). Tailles 17, 18, 20, poids et matières : inconnus.
- Coût livré max (CPC 0,22) : 199,90 → 90,9 € à 1 % / 72,6 € à 0,5 % ; 249,90 → 118,3 / 99,9 ; 299,90 → 145,7 / 127,3. Retenir 0,5 % : prix élevé, conversion supposée plus basse.
- Repères France (recherche web) : Fresco 60 cm engrenages mobiles 149 € (bol.com) ; engrenages verre noir 76 cm 119,99 € (ManoMano) ; La Redoute engrenages 493,90 €. Un modèle comparable à 120–150 € existe donc.
- Écartés : 80 cm à 598–635 ¥ (port), minimum 5 ou plus.
- Pub : vitrine d'abord, hors premier test sauf devis favorable. Tableau : `data/devis-agent-murales-premium.xlsx`.

## D-115 — Pièces spectaculaires proposées, choix David attendu (23/12)
- « 180 » compris comme la roue crantée noire à 180 ¥ (à confirmer).
- A La Grande Roue 180 ¥ (965343254765, min 1 ; petites roues mois et jour) ; B La Roue argentée 180 ¥ (535333311701, min 1) ; C Le Grand Rouage 280 ¥ (1040127370396) ; D Le Coffre-fort 595 ¥ (923172009047) ; E L'Explorateur 415 ¥ (1079571518378) ; F Le Hublot riveté 588 ¥ (904854163275). Tous minimum 1.
- Risque A et B : Invotis a vendu une horloge murale à engrenages dès 2010 ; ressemblance et droits sur le dessin à vérifier avant vente.

## D-116 — Style « sculpture murale » demandé par David (n°170 du tri, 23/12)
- D-115 reposait sur une mauvaise lecture (180 au lieu de 170). Style voulu : soleil, pétales, métal doré.
- Candidates, choix David attendu : 1 L'Étoile bleue 115 ¥ (694061083619, min 5) ; 2 Le Soleil royal 108 ¥ (1095991561462, min 1, 15 pouces au titre ≈ 38 cm, à clarifier) ; 3 La Fleur bleue 85 ¥ (897910151965, min 1) ; 4 La Lune dorée 80 ¥ (1067365463484, min 1) ; 5 Le Dahlia noir 126,7 ¥ (1107401806569, min 2) ; 6 Les Constellations 95 ¥ (809808938545, min 1) ; 7 Le Paon 72 ¥ (592125636362, min 1) ; 8 Le Feu d'artifice 61 ¥ (727839920953, min 1).
- Prix France (recherche web) : soleil doré 59 cm Table Passion 119 € (La Redoute) ; Solura 45 cm 58,16 € (Vente-unique).
- Volume « horloge soleil » et proches : inconnu, à lire dans Semrush. Risque : tiges fines, casse au transport.

## D-117 — Tri par balayage des 252 horloges (demande David, 23/12)
- Page privée « Tri des horloges » : https://claude.ai/artifact/CiZ4a3we51Rbq2XmBMELZm (slug 5ee1c749-4018-460c-aa49-41a601c9a9a0). Choix lisibles dans la collection `votes` (id = offre 1688, ok = validé, n = numéro du tri).
- 236 cartes : 252 moins 16 (3 non-horloges, 4 copies de marque, 3 horloges à photo d'artiste, 3 gabarits vides, 3 à poser). Mêmes numéros que le tri D-98.
- Le catalogue final sera refait à partir de ces choix. D-114 à D-116 en attente.
- 23/12, demande David : tri par rayon. 9 rayons : Sculptures et soleils 28, Engrenages 46, Bois et métal 32, Design moderne 29, Grandes en métal 27, Vintage et rétro 16, Monde et arbre de vie 10, Cadrans classiques 23, Fantaisie et cuisine 25. Choix déjà faits conservés.

## D-118 — Choix sur preuves de vente, 12 horloges, 3 rayons (demande David, 23/12)
- Tri par balayage arrêté : le goût de David ne prouve pas la vente. 5 horloges maximum par rayon.
- Preuves (recherche web ; prix et nombres d'avis variables selon la date, pages non lues en direct) :
  - Maisons du Monde, rouages : Roby 70 cm 79,99 €, 170 avis ; Plano 68-70 cm 69,99 €, 81 ; Josh 79 cm, 59 ; Wayne 119 €, 49 ; Yonkers 80 cm 109 €, 44. Total 403.
  - Leroy Merlin : Mécanisme doré 80 cm, rouages qui tournent, 179 €, 123 avis, note 3,5/5.
  - Maisons du Monde, autres : Mécano 60 cm 29,99 €, 250 à 294 avis ; Hamra cercles dorés 60 cm 29,99 €, 224 ; Texas 88 cm, 127 ; Dubai soleil doré 60 cm 36,99 €, 105 ; Durban carte du monde 69,99 €, 48 ; Edvin bois 100 cm, 33.
- Lecture : au-dessus de 60 €, les rouages sont le style le mieux prouvé. Cela corrige D-108 (« 0 engrenage »), limité à 3 petites boutiques. Métal noir simple et cercles dorés : très demandés mais à 29,99 €, coût livré max trop bas. Limite : avis = ventes de grandes enseignes, pas d'une boutique inconnue.
- Mécontentement récurrent : mécanisme qui grince ou s'arrête, aiguilles fragiles ou peu lisibles. À contrôler sur l'échantillon.
- Catalogue : À rouages 1 La Machine, 2 Le Grand Mécanisme (989123472392, 71 cm métal, 168 ¥, min 5), 3 L'Horloger (1043936541712), 4 Le Gousset (1056646125482, 199 ¥), 5 La Manufacture. Métal et bois 6 Le Globe (1016412140436), 7 La Parisienne (644871501549, 1 000+ vendues, min 2), 8 L'Orbite, 9 La Planche. Soleils et fleurs 10 L'Étoile bleue (min 5), 11 La Fleur bleue, 12 Le Soleil royal.
- « Rouages qui tournent » = titre usine, à confirmer par l'agent.
- Remplace D-110 à D-117. Tableau : `data/devis-agent-12-valeurs-sures.xlsx`. Pub en premier : 1, 2, 3, selon coût livré.

## D-119 — Catalogue final : 21 horloges, 5 rayons, 5 maximum par rayon (demande David, 23/12)
- Remplace la liste de D-118 (preuves toujours valables). Numéros 1 à 5 inchangés.
- À rouages 1 à 5. Design moderne : 6 L'Orbite, 7 Le Grand Douze, 8 La Palme, 9 Le Croissant, 10 Le Globe. Vintage et rétro : 11 La Parisienne, 12 L'Entrepôt, 13 La Vieille Ville, 14 Le Bronze. Bois et métal : 15 La Planche, 16 La Romaine claire, 17 Le Rondin, 18 Le Chevron. Soleils et fleurs : 19 L'Étoile bleue, 20 La Fleur bleue, 21 Le Soleil royal.
- 17 des 21 validées par David dans le tri ; 2, 4, 10 et 21 non soumises ou non triées.
- Demande par rayon (Semrush) : design 4 500, bois 3 430, vintage et rétro 2 090. Ventes prouvées seulement pour le style rouages ; moderne, vintage et bois reposent sur les recherches et parfois sur les ventes usine.
- Devis prioritaire : 1, 2, 3, 6, 11, 15. Pub : 5 modèles maximum, selon coût livré. Tableau : `data/devis-agent-21-horloges.xlsx`.

## D-120 — Catalogue à 22 horloges, noir et blanc cassé ajoutés (demande David, 23/12)
- Remplace la liste de D-119. Entrées : 4 Le Rouage blanc (1058783640184, 99 ¥, plastique, à la place du Gousset), 14 L'Ivoire (849973572336, 58 ¥), 22 La Marguerite (1082184330156, 65 ¥, 60 cm au titre, à la place du Soleil royal).
- Rayons : À rouages 1-5, Design moderne 6-10, Vintage et rétro 11-15, Bois et métal 16-19, Soleils et fleurs 20-22.
- « Horloge noire » 210 recherches/mois ; blanc cassé inconnu : filtre de couleur, pas de rayon. Finition mate à confirmer.
- Devis prioritaire : 1, 2, 3, 6, 11, 16. Tableau : `data/devis-agent-22-horloges.xlsx`.

## D-121 — Tailles au choix et grands formats (idée David, 23/12)
- Oui aux tailles au choix, prix par taille, sur 2 ou 3 tailles. Coût livré max (CPC 0,22, CR 1 %, marge comprise) : 59,90 → 14,3 € ; 89,90 → 30,7 ; 129,90 → 52,6. Prix de vente à fixer après devis.
- 80 cm à rouages mobiles sur Alibaba (extraits de recherche) : 40,80–51,44 $ (min 2), 43,60–46 $ ; colis 80 × 80 × 16 cm et 8 kg sur une annonce de grande horloge à rouages (minimum 100). Une annonce dit « patented » : droits à vérifier.
- Poids volumétrique ÷ 6 000 : 17 kg pour ce colis ; environ 5,6 kg pour une 80 cm plate (colis supposé 82 × 82 × 5). Les géantes épaisses ont donc peu de chances de passer. Vaut aussi pour Le Grand Mécanisme (71 cm).
- Prix affichés en France, rouages mobiles : Mon Horloge Murale 50 cm 219,90 € ; Deco-cadres 60 cm 145 € ; Maison d'un Rêve 88 cm 239 €. Sans preuve de volume. La Machine peut être testée à 99,90 € (coût livré max 36,2 €).
- 1688 a affiché un contrôle anti-robot le 23/12 : recherche arrêtée, non contourné.
- Tableau agent : feuille « Sizes » ajoutée (6 modèles × 3 tailles).

## D-122 — Boutique « Grande Aiguille » construite (23/12/2026)
- Nom validé par David. Logo dans `logo/` (`grande-aiguille-*`, `symbole-*`, `icone.*`). Disponibilité INPI : inconnue, à vérifier sur data.inpi.fr. Domaines grandeaiguille.fr et .com libres au 23/12 (RDAP).
- Thème « Grande Aiguille - horloges » (206361035135), copie non publiée. Le thème en ligne (fontaine) n'a pas été modifié.
- Créés dans Shopify : 22 produits, 6 collections, 2 menus (`horloges-principal`, `horloges-aide`), 4 pages (tailles, livraison, retours, la maison). Ils sont actifs sur le canal Boutique en ligne, donc accessibles par adresse ou recherche sur la boutique actuelle, qui n'a pas de mot de passe.
- **Provisoire, à confirmer par l'agent** : tous les prix ; les tailles 50/60/80 cm de L'Orbite, La Planche et La Romaine claire ; le délai « 7 à 10 jours ouvrés » (réglage du thème) ; les matières lues sur les annonces.
- **Diamètre inconnu, non affiché** : 3, 4, 7, 8, 9, 10, 11, 13, 14, 15, 18, 19, 20, 21.
- Images : mises en scène par IA (mention en pied de page). À remplacer par les photos réelles de l'agent ou de l'échantillon avant l'ouverture.
- Vidéos des rouages prêtes (`media/horloges/*-rouages.mp4`), non envoyées à Shopify : envoi refusé par une règle de permission.
- CGV : la version en ligne parle d'accessoires pour animaux. À réécrire pour les horloges avant l'ouverture (identité, SIRET, médiateur).
- Contrôlé par capture : accueil (ordinateur, mobile), rayon Vintage, toutes les horloges (mobile), fiches L'Orbite (50 et 80 cm), La Machine, La Planche (mobile), guide des tailles, recherche, contact, panier vide. Non contrôlé : panier rempli, paiement.
- La langue principale de la boutique est l'anglais alors que les textes sont en français : à passer en français dans Paramètres > Langues avant l'ouverture.

## D-123 — Site en marron (23/12/2026)
- Demande de David : le marron domine sur le site, les murs des photos gardent leurs couleurs.
- Fond #4B3225, surface #5C4030, bandes #6A4531, bandeau et pied de page #2E1D15, texte crème #F6EDE4, boutons crème.

## D-124 — Essai au mur « avec ou sans » (23/12/2026)
- Demande de David. Sur les 22 fiches : le visiteur ajoute une photo de son mur, glisse une ligne verticale, déplace l'horloge et règle la taille. La photo reste dans son navigateur.
- Diamètre provisoire renseigné (8 fiches) : horloge dessinée à l'échelle selon la largeur de mur indiquée par le visiteur. Diamètre inconnu (14 fiches) : curseur de taille libre, mention « sans échelle réelle ».
- 22 images détourées dans `media/pose/`, envoyées dans Shopify (Contenu > Fichiers, `pose-<fiche>.webp`). Coût : 22 crédits Kie (823,97 → 801,97). Elles viennent des visuels IA : à refaire avec les photos réelles.
- Contrôlé : ligne, déplacement, ajout de photo, fichier invalide, clavier, souris et tactile sur une maquette locale ; affichage dans la boutique par capture (L'Orbite, La Machine, La Parisienne). Non contrôlé : manipulation dans la boutique même, sur un vrai téléphone.
- Thème enregistré, non publié.

## D-125 — Vidéos d'engrenages dans Shopify (23/12/2026)
- Autorisation de David. Vidéos de La Machine et de L'Horloger ajoutées en 2e position sur leurs fiches (statut prêt). Elles ont été générées par IA : à remplacer par une vraie vidéo de l'agent avant l'ouverture, le mouvement réel des engrenages est inconnu.
- Lecture automatique sans son quand la vidéo est à l'écran, en boucle ; arrêt hors écran ; pas de lecture si le visiteur a réduit les animations ou l'a mise en pause (vérifié sur maquette locale). La colonne d'achat suit le défilement sur ces 2 fiches (non vérifié en défilement réel).
- Thème enregistré, non publié. Les médias sont liés aux produits, donc visibles aussi sur la boutique actuelle.

## D-126 — Mention sur les images retirée du pied de page (23/12/2026)
- Demande de David. La mention reste sur la page « La maison Grande Aiguille ». À supprimer là aussi une fois les visuels IA remplacés par des photos réelles.

## D-127 — Exemple de pub vidéo, La Machine (23/12/2026)
- Demande de David. 13,5 s, 1080 × 1920, `media/pub/la-machine-pub-verticale.mp4`. Montage maison à partir des visuels existants, son créé par programme (aucun droit musical), 0 crédit.
- Ne pas diffuser en l'état : horloge et mouvement issus d'IA ; prix, 45 cm et rotation des engrenages à confirmer par l'agent.

## D-128 — Film cinéma La Machine et preuve des engrenages mobiles (23/12/2026)
- Film 21,5 s, 1920 × 1080, `media/pub/la-machine-film-cinema.mp4` : 4 plans IA (Kie : images puis Kling 2.5 Turbo), son créé par programme. 282 crédits (801,97 → 519,97). Défauts retirés au montage : reflet rouge, couronne inventée. À ne pas diffuser avant contrôle du produit réel : matière, finition et mouvement viennent de l'IA.
- Engrenages mobiles : source = titres des annonces 1688 (pas Alibaba). La Machine « 动态转动 » (dynamique, tournant) ; L'Horloger « 可旋转动态齿轮 » (engrenages dynamiques rotatifs) ; Le Rouage blanc « 转动齿轮 » (engrenages tournants) ; Le Grand Mécanisme « 动态齿轮 » (engrenages dynamiques). La Manufacture : fixe. Aucune vidéo réelle vue ; nombre d'engrenages qui tournent et vitesse : inconnus.

## D-129 — Son du film La Machine refait (23/12/2026)
- Demande de David : entendre les clics, ambiance intrigante. Clics à 2 par seconde au premier plan, cliquetis d'engrenages sur les plans 1 et 3, grave et boîte à musique en fond, silence puis un dernier clic sur le nom. Son créé par programme (`media/pub/la-machine-film-son.py`), 0 crédit, aucun droit musical.
- Le bruit réel de l'horloge est inconnu. Ne pas écrire « silencieuse » à côté de ce film, et ne pas le diffuser si l'agent confirme un mécanisme silencieux sans le préciser au client.

## D-130 — Film La Machine : engrenages immobiles, aiguille par à-coups (23/12/2026)
- Demande de David : seules les aiguilles bougent, car le mouvement réel des engrenages n'est pas vérifié. Film refait à partir des 4 images fixes : caméra et lumière en mouvement, grande aiguille qui avance d'un cran à chaque clic. Cliquetis d'engrenages retiré du son. 12 crédits Kie (2 images sans aiguilles).
- Recherche : sur les horloges de ce type vendues ailleurs, les engrenages tournent mais sont décoratifs, avec leurs propres piles (souvent 2 AA pour eux, 1 AA pour l'heure), sans lien avec les aiguilles. Sources : résultats Amazon, Nerdtechy, Walmart. Castorama (46 cm) : un avis entend un peu le mécanisme engrenages activés.
- Modèle exact (1688 985786200462) : page bloquée par une vérification, non contournée. Mouvement non prouvé. Questions pour l'agent : quels engrenages tournent, piles séparées, bruit, arrêt possible.
- Les vidéos de la fiche La Machine, de L'Horloger et la pub verticale montrent encore des engrenages qui tournent : à ne pas diffuser avant la vraie vidéo.

## D-131 — Fiche produit revue pour la conversion (23/12/2026)
- Constat : trafic Google Shopping = arrivée directe sur la fiche, surtout sur téléphone. Corrigé dans le thème non publié : choix de quantité retiré, garanties placées sous le bouton, barre d'achat fixe sur téléphone, bloc « Avant de commander » (6 questions, faits déjà présents dans Livraison et Retours).
- Reste bloquant : 14 fiches sur 22 sans diamètre ; La Machine et L'Horloger sans matière ; mentions légales, CGV, confidentialité avec champs vides ; aucune photo réelle ; délai 7 à 10 jours non confirmé ; paiements à vérifier.
- Décidé : pas de faux avis, faux stock, compte à rebours ni prix barré.

## D-132 — Film La Machine : engrenages qui tournent, mouvement calculé (23/12/2026)
- Demande de David : rotation subtile et logique. Chaque engrenage tourne sur un axe fixe ; voisins en sens inverse ; vitesses selon le nombre de dents (central 7°/s, petits 13 à 17°/s, grands 2,3°/s). Dents vérifiées : recouvrement sous 1 % d'une dent. Aiguille toujours par à-coups, calée sur les clics.
- Matière prise sur 4 images IA (24 crédits). Moteur : `media/pub/moteur-film/`. Version engrenages fixes gardée : `media/pub/la-machine-film-engrenages-fixes.mp4`.
- Disposition et nombre de dents ajustés pour un engrènement juste : ils diffèrent un peu du produit. À ne pas diffuser avant la vraie vidéo de l'agent.

## D-133 — SEO refait et Merchant Center préparé (23/12/2026)
- 22 fiches : titre et description Google, catégorie « Horloges murales », paragraphe « Où l'accrocher ». Aucune taille ni matière inventée.
- 4 pages de vente sur des recherches mesurées : grandes (« horloge murale grande » 2 400/mois, D-86), noires (210), dorées (260), chiffres romains (170 + 30). Cinq modèles au plus. Un guide comparatif : `/pages/choisir-horloge-murale`.
- Choix : pas de série d'articles IA. Une vidéo SEO transmise par David va dans le même sens (pages qui vendent plutôt que blog) ; avis d'un créateur, sans chiffres.
- Technique, lu dans le code reçu par un navigateur : page déclarée en français (elle suivait la langue de la boutique, anglais), fil d'Ariane, politique de retour, prix par taille. Anciennes pages fontaine en « noindex » dans le nouveau thème. Robots des IA non bloqués.
- 66 images produit étiquetées « créées par IA » ; l'étiquette reste après passage chez Shopify (testé).
- Plan du site : ne contient pas encore les horloges, seulement les anciennes pages. À recontrôler.
- Attente réaliste : domaine neuf, aucun lien entrant. Pas de trafic gratuit notable avant plusieurs mois (confiance 80 %). Merchant Center et fiches gratuites peuvent agir plus tôt.
- Détail : `MERCHANT-CENTER.md`.

## D-134 — Fiches : origine et garantie retirées des questions (23/12/2026)
- Demande de David : phrase « entrepôt de notre partenaire en Chine » + suivi, et question « Est-elle garantie ? » supprimées des 22 fiches.
- Conservé : la garantie légale de deux ans dans les CGV et la page Retours (information due au client) ; l'origine sur les pages Livraison et La maison.

## D-135 — Diamètres (23/12/2026)
- 8 fiches affichent un diamètre : sous le titre s'il est unique, en choix avec prix pour L'Orbite, La Planche et La Romaine claire. Option renommée « Diamètre ».
- **À confirmer avant toute vente** : les 50/60/80 cm de ces trois modèles viennent de nous, aucune annonce fournisseur ne les prouve. Les autres tailles viennent du titre de l'annonce.
- 14 fiches sans diamètre : rien dans les titres 1688 ni sur les photos principales. Alibaba lu par recherche web seulement (site bloqué ici) : tailles de modèles ressemblants, chez d'autres vendeurs, donc non reportées sur le site. Repères : mappemonde 60 cm ; chiffres romains ajourés 40/47/60/80 cm ; double cercle doré 60 cm.
- Devis agent : tailles demandées aussi pour Le Grand Douze, Le Globe, Le Bronze et La Romaine claire.

## D-136 — Images de salon refaites, livraison au paiement corrigée (23/12/2026)
- Demande de David : image de L'Étoile bleue mal faite. Causes : mur en biais et horloge de face, horloge trop grande pour le canapé, ombre dure. Refaite, avec La Fleur bleue et L'Entrepôt qui avaient le même défaut d'échelle. L'Entrepôt reste montré en gros plan. 72 crédits Kie (483,97 → 411,97 ; 4 images, dont une non utilisée). La taille réelle de L'Étoile et de La Fleur est inconnue : image faite pour environ 70 et 60 cm, à revoir après la réponse de l'agent.
- Bouton « fermer » des photos agrandies : presque invisible, passé en crème.
- Paiement : il annonçait Standard en 3 à 5 jours et Express en 1 à 2 jours à 10,99 €, restes de l'ancienne boutique. Le site annonce 7 à 10 jours. Corrigé dans le marché France : Standard 7 à 10 jours, offerte dès 60 € ; Express désactivée. Le délai reste à confirmer par l'agent.
- SEO : 42 pages lues comme un robot (22 fiches, 10 collections, accueil, 9 pages). Titre, description, titre principal, textes d'images et données structurées présents partout ; aucun lien interne cassé. Seules les mentions légales, CGV et confidentialité ont des champs vides.
- Plan du site Shopify : ne contient toujours pas les horloges ce jour. À recontrôler avant Search Console.
- Champs « mm-google-shopping » non ajoutés : un éditeur tiers les dit abandonnés depuis 12/2024 et des marchands signalent des conflits. La catégorie standard de Shopify est déjà remplie.
- Sauvegarde des 22 fiches : `data/fiches-horloges-23-12.json`.
- David envoie le devis aux agents le 24/12.

## D-137 — Plaquette des 252 horloges 1688 (23/12/2026)
- Demande de David : aperçu de tout le relevé. 249 annonces sur 252 sont des horloges (2 plantes et 1 lit retirés) ; ajout de 3 modèles choisis trouvés dans d'autres recherches, soit 252. Fichier : `catalogue/plaquette-horloges-1688.pdf`, numéros dans `data/plaquette-horloges-numeros.json`.
- Classement fait à l'œil. Prix : relevé du 23/12, 8,1 CNY pour 1 €, sans livraison. Taille affichée seulement si elle est dans le titre de l'annonce. 7 modèles à éviter (marques, artistes, personnages).

## D-138 — Travail d'attente : campagne, comparateur, service client (25/12/2026)
- Devis envoyés aux agents par David, réponses attendues.
- `GOOGLE-ADS-HORLOGES.md` : réglages Shopping, mots à bloquer, règle d'arrêt à 150 €, annonces texte pour plus tard. Budget choisi avec David : 10 €/jour 3 jours, puis 15 €. Rien n'est lancé.
- `scripts/compare_agents.py` : compare les devis avec la règle D-34 (testé sur des lignes fictives).
- `REPONSES-CLIENTS.md` : 8 réponses types et deuxième message aux agents.
- Plan du site : contient désormais les 22 horloges.

## D-139 — Nom « Grande Aiguille » : vérifications (25/12/2026)
- Domaines grandeaiguille.fr, grande-aiguille.fr et grandeaiguille.com : libres (registres AFNIC et Verisign, code 404).
- Annuaire officiel des entreprises : 25 premiers résultats sur 166 lus. Seule société au même nom : LA GRANDE AIGUILLE, Thairé, code 01.11Z (culture de céréales). Aucune dans l'horlogerie parmi ces résultats.
- Recherche web : aucune boutique ni marque d'horloges à ce nom trouvée.
- **Marques déposées : inconnu.** INPI refuse les robots (403) et TMview s'affiche vide ici. David doit chercher sur data.inpi.fr, classes 14 et 35.
- Langue principale de la boutique : toujours anglais ; aucune commande Shopify disponible ici pour la changer.
- David a un SIRET, à transmettre. Vérifier que l'activité déclarée couvre la vente en ligne de marchandises.

## D-140 — Détails de conversion (25/12/2026)
- Constat : le thème « Grande Aiguille - horloges » est désormais le thème en ligne (rôle MAIN). Claude ne l'a pas publié. Les mentions légales, CGV et confidentialité ont encore des champs vides. 0 commande.
- Enregistré, en attente de publication : bandeau cookies aux couleurs du site et plus petit sur téléphone (413 px de haut mesurés avant, 327 avant un dernier resserrement) ; prix et bouton d'achat avant la description sur téléphone ; date d'arrivée estimée calculée en jours ouvrés depuis le réglage de délai ; panier : « Taxes et expédition calculées au paiement » remplacé par livraison offerte, date, retour, casse ; « Total estimé » devient « Total ».
- Sources Baymard : 40 % des acheteurs interrogés ont déjà abandonné à cause de frais ajoutés au paiement ; 42 % cherchent la taille sur les photos ; 43 % des sites n'affichent pas les frais de port sur la fiche.
- Espacements : 31 valeurs différentes ramenées à une échelle 8, 13, 21, 34, 55, 89 px (idée de David, suite de Fibonacci), plus quelques petits réglages sous 6 px. Aucun effet mesuré sur les ventes ; le gain visé est la régularité.
- Bandeau cookies encore en anglais, même sur /fr : texte à changer dans l'admin Shopify. Paiement réel non testé ici.
- Date estimée fondée sur 7 à 10 jours ouvrés, délai toujours non confirmé par un agent.

## D-141 — Changements de conversion publiés (25/12/2026)
- Accord explicite de David. Thème « Grande Aiguille - horloges » republié et contrôlé en ligne : 8 pages répondent, bandeau, date estimée et panier corrects sur téléphone et ordinateur.
- Bouton d'achat sur téléphone : de 1 033 à 873 px du haut de la page. Bandeau cookies : de 413 à 324 px de haut.
- Paiement réel non testé.

## D-142 — E-mail de panier abandonné et ponctuation (25/12/2026)
- E-mail de panier abandonné rédigé dans `REPONSES-CLIENTS.md`, non activé.
- Signes « : », « ; » et « ? » seuls en début de ligne corrigés dans le thème, enregistré, en attente de publication.
- Constat : fontaine-eau-chat-inox et filtres-fontaine-lot-6 toujours actifs ; la fontaine peut encore être commandée et sort dans la recherche du site. Archivage à valider par David.
- Adresse pro conseillée : contact@grandeaiguille.fr via OVH, après vérification INPI.

## D-143 — Fontaine et filtres archivés, ponctuation publiée (25/12/2026)
- Accord explicite de David. Les deux produits sont archivés (réversible) ; il reste 22 produits actifs, tous des horloges. Correction de ponctuation publiée sur « Grande Aiguille - horloges ».

## D-144 — Concurrents : sources de trafic et meilleures ventes (Brandsearch, 27/12/2026)
Estimations Brandsearch ; revenus sans doute surestimés (D-107). horlogemercier.com absente de la base.

| Boutique | Visites/mois | 90 j | Revenu estimé/mois | Google payant | Google naturel | Annonces Google |
|---|---|---|---|---|---|---|
| ma-petite-horlogerie.com | 9 063 | +309 % | 17,2–31,2 k€ | 14,7 % | 31,7 % | 3 |
| murs-du-temps.com | 8 915 | +93 % | 17,7–32,1 k€ | 15,2 % | 40,8 % | 77 |
| cotehorloge.com | 4 917 | +100 % | 4,6–8,4 k€ | 2,7 % | 27,8 % | 11 |
| horlogedesign.fr | 4 508 | −59 % | 10,9–19,8 k€ | 30,5 % | 16,5 % | 100 |
| votre-horloge-murale.com | 3 929 | −42 % | 6,1–11,1 k€ | 7,9 % | 45,9 % | 0 |
| horlogeavenue.com | 1 304 | −57 % | 3,8–6,9 k€ | 1,7 % | 25,0 % | 0 |

- 0 pub Meta active chez les six.
- Meilleures ventes horlogedesign.fr : engrenages métalliques 119,90 (4e) et engrenage vintage 74,90 (7e) ; chiffres romains 49,90 et 84,90 ; bois 64,90 et 69,90. Corrige le constat « 0 engrenage » de D-108.
- murs-du-temps.com : bois design 79,90 (4e), cercle prestige 139 (5e), anneaux luxe 159 (7e), grande chiffres romains 199 (8e), nordique bois massif 129 (9e). Deux réveils en tête.
- votre-horloge-murale.com : surtout réveils, numérique et petits prix ; presque rien de commun avec nous.
- Limites : ordre « meilleures ventes » lu sur la boutique, sans quantités ; ressemblance jugée sur les titres, photos non comparées.
- Conclusion : rouages, chiffres romains et bois ont chacun un appui concurrent. Pousser d'abord ces trois styles si les coûts livrés passent. La boutique la plus proche dépend le plus de Google payant et recule : garder l'arrêt à 150 €.

## D-145 — Veille concurrentielle quotidienne (27/12/2026)
- Demande de David : tous les jours vers 10 h. Six boutiques suivies, 40 crédits Brandsearch au plus par jour, 70 le lundi. Relevés dans `data/veille/`. Message d'une phrase s'il n'y a rien de nouveau.

## D-146 — Veille « ce qui scale », chaque jeudi (27/12/2026)
- Demande de David. Hebdomadaire : les données de trafic bougent peu d'un jour à l'autre. 70 crédits Brandsearch au plus. Relevés dans `data/veille-scale/`.
- The Gears Clock (thegearsclock.com, prix en dollars, trafic France parmi ses marchés ou portée estimée) : 30 495 visites/mois, +54 % sur 90 jours, 100 annonces Google. Ses 10 meilleures ventes sont toutes à engrenages, de 115,99 à 759,99 $ ; 24 pouces (61 cm) à 280,99 $. Meilleur appui à ce jour pour nos horloges à rouages. Limites : marché surtout hors France probable, qualité et mécanisme réels non comparés, ses titres annoncent des engrenages qui tournent vraiment.
- Déco française portée par Google : 19 boutiques trouvées, 15 lues, dont 7 de luminaires. Idée notée, pas ouverte.
- Aucune horloge murale ne remonte en phase « scaling » dans la recherche de produits ; ces données viennent des pubs Meta et TikTok, donc ne voient pas Google Shopping.
- Décision : garder les horloges. Faire confirmer en priorité par l'agent le mouvement réel des engrenages et la taille de La Machine et du Grand Mécanisme.

## D-147 — Vision d'ensemble toutes niches (Brandsearch, 27/12/2026)
- Précision de David : la veille du jeudi couvre toutes les niches. Tâche mise à jour, 90 crédits au plus.
- France, boutiques créées depuis juin 2025, en hausse. Google (30 lues sur 46) : mode 12, maison et jardin 4, électronique 4, jouets 2. Facebook (20 lues sur 60) : santé et compléments 7, beauté 7.
- Limite : trafic mesuré autour de Noël, donc gonflé pour cadeaux, jouets et déco de Noël. Marges et rentabilité inconnues.
- Décision : aucune nouvelle boutique avant le résultat du test horloges. Meilleure piste de secours : luminaires (panier élevé, Google, acheteur proche).

## D-148 — Une seule veille, tous les jours à 9 h 34 (27/12/2026)
- Demande de David : la veille « ce qui scale » passe de hebdomadaire à quotidienne, en même temps que les concurrents. Les deux sont fusionnées en un message ; la tâche du jeudi est supprimée. Remplace les rythmes de D-145, D-146 et D-147.
- Budget : 100 crédits Brandsearch par jour au plus, 130 le lundi, soit environ 3 100 par mois sur 5 000.

## D-149 — Boutiques lancées il y a un an (créées entre le 01/12/2025 et le 31/01/2026, Brandsearch, 27/12/2026)
- Filtre : premier pays de trafic France, site en français. Dates de création estimées à la semaine ; la liste contient aussi des sites de grandes entreprises et des tests jamais lancés.
- 24 597 boutiques trouvées ; 14 955 inactives aujourd'hui (61 %) ; 125 actives au-dessus de 5 000 visites/mois (environ 1 sur 200) ; 35 au-dessus de 20 000 (environ 1 sur 700).
- Portées surtout par Google : mode (armandetfils.fr 263 601 visites, norielle.fr 40 743, cleonoire.fr 40 500, faimanse.com 32 680), jouets (tiny-thinkers.fr 27 808), déco (rideauxparis.com 21 011, maison-stickers-muraux.com 9 486).
- Portées surtout par les réseaux : santé et beauté.
- Modèle le plus proche du nôtre : rideauxparis.com, dropshipping, une seule famille de produits, 634 produits, 74,27 € de prix moyen, 39 % de Google payant, 26 % de Google naturel.
- Trafic passé recalculé depuis les taux de croissance : la montée arrive surtout après 6 mois. Rentabilité inconnue.
- Conséquence : le test à 150 € dit si les horloges se vendent, il ne prédit pas une explosion. Ne pas juger le SEO avant 6 mois.

## D-150 — Plus de mode dans la veille (27/12/2026)
- Demande de David : la mode est exclue de toutes les recherches et réponses. Santé et beauté exclues aussi (promesses risquées).
- Boutiques créées il y a un an, hors mode, santé et beauté, au moins 12 % de Google payant, plus de 4 000 visites et en hausse : 17 trouvées. Relevé dans `data/veille-scale/2026-12-27.json`.
- Les plus petites et spécialisées : Rideaux Paris, Tiny Thinkers, Mon Petit Curieux, Maison Stickers Muraux, Dog Trotter. Point commun : une seule famille de produits.
- Ajout de David : nourriture, compléments et cosmétiques exclus aussi de la veille.

## D-151 — Veille limitée aux boutiques de 30 produits au plus (28/12/2026)
- Demande de David. Les concurrents horloges restent suivis quel que soit leur nombre de produits.
- Premier passage : 22 boutiques françaises portées par Google. Relevé dans `data/veille-scale/max30-2026-12-28.json`, à ne pas signaler de nouveau.
- Constat : un petit catalogue peut attirer 6 000 à 28 000 visites/mois. Grande Aiguille, avec 22 horloges, entre dans ce format. Rentabilité inconnue.

## D-152 — Étude de marché horloges murales France (28/12/2026)
- Document : `ETUDE-MARCHE-HORLOGES.pdf`. Relevé : `data/veille/meilleures-ventes-9-boutiques-2026-12-28.json`.
- 20 boutiques spécialisées, environ 69 000 visites/mois au total, 10 créées en 2026. La plus grosse uniquement horloges : 9 063 visites. Verdict : marché ouvert mais petit, complément de revenu plutôt qu'explosion.
- 74 horloges murales en meilleures ventes de 9 boutiques : médiane 60 €, 27 à 80 € ou plus. Métal design : 7 modèles, 5 boutiques, médiane 139 €. Rouages : 2 modèles, 1 boutique.
- Conséquence : priorité de lancement au grand métal design (L'Orbite, Le Grand Douze, La Palme, Le Croissant), puis bois grand format ; un seul modèle à rouages, si mouvement confirmé. Remplace la piste « rouages d'abord » de D-146.
- Correction de D-144 : les parts de trafic Brandsearch des petites boutiques suivent des profils types presque identiques ; ne plus conclure dessus.
- Alerte nom : maisonaiguille.fr, « Maison Aiguille », horloges murales, créée vers octobre 2026. À vérifier avec l'INPI.

## D-153 — Étude refaite sur les grandes horloges, 60 cm et plus (demande David, 28/12/2026)
- `ETUDE-MARCHE-HORLOGES.pdf` version 2. Remplace D-152 pour les prix et le choix de lancement ; le constat « marché petit » reste.
- Spécialistes, 9 modèles de 60 cm ou plus à taille confirmée : médiane 159,99 € (94,50 à 229,99) ; 6 sur 9 chez Atelier Cadence. Enseignes : 70-80 cm entre 69,99 et 109,99 €, Leroy Merlin rouages mobiles 80 cm 179 €.
- Correction de D-152 : les rouages sont bien prouvés en grand format (avis Maisons du Monde et Leroy Merlin, D-118).
- Lancement : 7 horloges de 58 cm ou plus = 3 métal design, 2 rouages si mouvement confirmé, 1 bois et métal, 1 chiffres romains.
- Prix visés : 60 cm 99,90-129,90 € ; 80 cm 129,90-169,90 €. Achat livré 36 €, clic 0,25 € : il faut 1,5 % de conversion à 79,90 €, 0,5 % à 129,90 €. La Marguerite et La Manufacture à revoir avec les devis. Aucun prix changé dans la boutique.
- Boutique : 3 horloges sur 22 ont 58 cm ou plus selon le fournisseur, 3 non confirmées, 2 en 45 cm, 14 inconnues.
- Requêtes « grande » : environ 3 000/mois, insuffisant seul pour 15 €/jour. Mots à exclure : petite, cuisine, enfant, réveil, digitale, coucou, pas cher.

## D-154 — Niches : demande Google, clic et marge (30/12/2026)
- Demande de David : seulement des produits vendables par Google, forte demande, bonne marge. La veille quotidienne est resserrée sur ces trois critères (recherche Facebook retirée).
- Sources : relevés Semrush de décembre (`data/semrush/`), Brandsearch du 30/12 (100 boutiques trouvées portées par Google, 50 lues, puis 25 boutiques de vente en ligne), prix d'enseignes par recherche web. Règle de marge D-34 à 1 % de conversion.
- 1. Luminaires design : lampe champignon 12 100 recherches, clic 0,35 ; lampe de lecture 8 100, 0,21 ; applique sans fil 2 900, 0,14. Maison Verrier vend 49 à 239 €. À 89 € : coût livré max 30 € (clic 0,22) ou 19 € (clic 0,35). Usine d'une applique en verre proche : 8,40 $ + 5,10 $ de port estimé, correspondance faible. Applique sans fil basique écartée (Action 5,95 €, D-85). Risques : normes électriques, casse.
- 2. Rideaux thermiques : 33 100 recherches, clic 0,23. Enseignes 34,90 à 52,40 € en 140 x 260 ; Kurtens affiche 114 € ; Rideaux Paris vend 26 à 65 €. À 114 € : coût livré max 43 €. Taille standard écartée ; seuls grand format ou sur mesure à étudier. Coût usine inconnu.
- 3. Book nook : volume et clic inconnus. Nookette 39,90 à 129,80 € ; enseignes environ 49 €. Usine 7,07 $ + 12 $ de port estimé, correspondance faible. À 79,90 € et clic 0,25 : coût livré max 23 €. Risque : licences (Harry Potter), saison cadeaux.
- Horloge murale : 14 800 recherches, clic 0,18, coût livré max 52,6 € à 129,90 €. Reste au niveau des trois pistes, boutique déjà faite. Décision inchangée : test horloges d'abord.
- Limite : trafic et sourcing sont des estimations ; aucune rentabilité observée.

## D-155 — Veille des niches le vendredi (30/12/2026)
- Demande de David : la veille des niches et produits, avec les critères de D-154, passe à une fois par semaine, le vendredi pour 8 h (départ à 7 h 51). Budget 200 crédits.
- La veille quotidienne de 9 h 34 ne garde que les concurrents horloges. Remplace D-148 et la partie « veille » de D-154.

## D-156 — Excel de veille et rythme lundi + vendredi (30/12/2026)
- Demande de David : la veille des niches et produits passe au lundi et au vendredi, prête pour 8 h. Remplace le rythme de D-155.
- `VEILLE-PRODUITS.xlsx`, reconstruit par `scripts/suivi_veille.py` depuis `data/suivi/`, `data/semrush/` et `data/veille/`. 20 grandes niches à garder ou à écarter : choix de David attendu, à noter dans `data/suivi/choix_niches.csv`.
- Précision de David : il raisonne en grandes niches. Feuille « Grandes niches » ajoutée ; choix à noter dans `data/suivi/grandes_niches.csv`. Avis : maison et déco en tête.

## D-157 — Classement des produits et des boutiques à chaque veille (30/12/2026)
- Demande de David. Notes sur 10, règles écrites dans les feuilles « Top produits » et « Top boutiques » de l'Excel. Historique dans `data/suivi/classements/`.
- Premier classement : grande horloge murale, puis rideau occultant thermique. Une donnée inconnue vaut 0 : lampadaires, plafonniers et book nook sont bas faute de volume de recherche.

## D-158 — Premiers devis d'agents (reçus les 24 et 25/12, lus le 31/12/2026)
- Livré en France, 1 pièce : La Machine 50,50 et 51,07 € ; L'Horloger 38,02 et 39,29 € (35 cm chez un agent) ; Le Rouage blanc 51,91 € ; La Manufacture 50,83 € ; L'Orbite 36,60 €, taille inconnue. Le Grand Mécanisme 31,62 € sans livraison : à ne pas utiliser. Source : captures de David, `data/devis-recus-2026-12-31.csv`.
- Aux prix actuels, aucune des 5 ne passe la règle D-34. La livraison pèse 25 à 40 € : le volume du colis coûte plus que l'horloge. L'estimation de 32 à 40 € pour 60 cm était trop optimiste pour les horloges à rouages.
- Conséquence : chercher en priorité des horloges plates et légères de 60 cm et plus. Prix de la boutique inchangés tant que les tailles ne sont pas confirmées.
- Délai : 6 à 10 ou 6 à 12 jours ouvrés, préparation non précisée. TVA d'import : à confirmer.

## D-159 — Animaux contre maison et déco (31/12/2026)
- David juge les animaux sous-estimés. Comptage Brandsearch, boutiques en français, France premier pays, 3 000 visites et plus. Montent avec Google (15 % du trafic payant et plus, +30 % sur 90 jours) : animaux 12 sur 292 (4,1 %), déco 93 sur 841 (11,1 %), maison et jardin 182 sur 2 043 (8,9 %), sport 57 sur 1 004 (5,7 %), auto 29 sur 609 (4,8 %), cuisine 4 sur 81.
- Sur les 12 animaux, environ la moitié vend soins, compléments ou nourriture. Avec 15 % de pub sociale et plus : animaux 23 sur 292 (7,9 %), déco 72 sur 841 (8,6 %).
- Demande animaux corrigée à la hausse dans l'avis (harnais chien 22 200, tapis rafraîchissant 14 800 en plus). Note « moyen » maintenue pour David. Limite : la hausse sur 90 jours inclut Noël, favorable à la déco.

## D-160 — Rien de trop réglementé (demande David, 31/12/2026)
- Déjà exclus et maintenus : nourriture, boissons, compléments, cosmétiques, santé, y compris pour animaux.
- Ajoutés par déduction de « trop de règlement, je ne veux pas de problème » : bébé, enfant et jouets ; insecticides, désherbants et produits chimiques ; dispositifs médicaux ; cannabis ; armes ; produits sous licence ou copies de marque.
- Luminaires gardés : produit électrique, donc marquage CE et documents du fournisseur obligatoires avant toute vente.

## D-161 — Marché des grandes horloges, revu avec les vrais devis (31/12/2026)
- Complète D-153 : les prix d'achat estimés sont remplacés par les devis D-158 (environ 51 € livré pour une 58 cm, 37 € pour L'Orbite, taille inconnue).
- Demande inchangée (Semrush 23/12) : environ 3 000 recherches « grande » par mois. Test possible, plafond bas.
- Boutiques (Brandsearch 31/12) : 8 des 10 plus visitées montent sur 90 jours, Noël compris. Atelier Cadence, créée en mars 2026, prix moyen 140 €, +332 %, 5 355 visites, 2 annonces Google. Horloge Design, 100 annonces, -59 %.
- Prix relevés par recherche web le 31/12 : 60 cm métal 62,99 € (Conforama, expédié d'Allemagne), 99,90 € (Histoires Singulières), dès 189,90 € (Maison du Cadran) ; 80 cm 34,90 à 93,95 € (Leroy Merlin et ses vendeurs), 129 € (1001 Pendules), 143,60 € (DecorationsEnMetal), 269 € (Murs du Temps).
- Équilibre à 0,25 € le clic avec 51 € livré : 1,7 % de ventes à 99,90 €, 0,7 % à 129,90 €, 0,5 % à 149,90 €. À 79,90 €, La Manufacture (50,83 €) ne peut pas payer de publicité.
- Conclusion : viser 129,90 € et plus en 60 cm, dessin introuvable en enseigne, colis plat. Aucun prix changé.

## D-162 — Un concurrent compte à partir de 10 000 visites par mois (demande David, 31/12/2026)
- Appliqué à la veille quotidienne. Suivis : horlogerie4you.fr, thegearsclock.com, nextime.eu. Juste sous le seuil : ma-petite-horlogerie.com (9 063), murs-du-temps.com (8 915).
- Brandsearch, France premier pays, boutique en français, 10 000 visites et plus : 67 résultats sur « horloge murale », 30 premiers lus ; un seul vend vraiment des horloges murales, horlogerie4you.fr (14 843 visites, aussi des montres).
- NeXtime (Pays-Bas, France premier pays) : 15 415 visites, 9 meilleures ventes sur 10 à moins de 50 cm, 70 cm à 36,50 €. The Gears Clock (Canada) : 30 495 visites, 61 cm à rouages 280,99 $, surtout hors France.
- Constat : aucun spécialiste français des grandes horloges n'atteint 10 000 visites. Le critère D-39 (10 concurrents qui marchent) n'est pas rempli à ce seuil. Les vrais gros concurrents sont les enseignes, absentes de ce comptage.

## D-163 — Horloges en pause, luminaires en tête sous conditions (31/12/2026)
- David : si les horloges ne respectent pas le critère (10 concurrents à 10 000 visites et plus), on change. Horloges en pause : aucune publicité. Boutique conservée, rien supprimé.
- Même recherche pour chaque niche (Brandsearch, boutique en français, France premier pays, 10 000 visites et plus, 10 annonces Google et plus) :
  - Luminaires : 43 résultats, 25 lus, 18 vrais spécialistes, 12 en hausse sur 90 jours. 6 créés depuis janvier 2025 : Suspensia, Lumixia, Maison Lumeya, Cielum, Maison Valois, Maison Verrier. Critère rempli.
  - Déco murale imprimée (papier peint, affiches, toiles) : 37 résultats, 20 lus, environ 14 spécialistes. Critère rempli, mais meilleures ventes à 12-20 € chez Artesta et Toute la Déco : pas de marge pour la publicité. Papier peint sur mesure : coût inconnu.
  - Rideaux : 2 dans la recherche, 4 avec Rideaux Paris et Kurtens. Miroirs : environ 5. Tapis : 0 vrai. Housse de canapé : 1. Jardin : surtout plantes, abris et motoculture. Critère non rempli.
- Prix observés des suspensions : 80 à 350 € (Suspensia, Maison Valois). Coût livré max D-34 : 149 € de vente = 52 € au clic à 0,35 €, 40 € au clic à 0,50 €. Clic et volume de « suspension » inconnus.
- Risque : 230 V, marquage CE, documentation technique, éco-organisme et identifiant unique si importateur. Page DGCCRF non lisible d'ici.
- Avant de valider : relevé Semrush, 5 devis avec documents CE, contrôle des prix d'enseignes. Un seul échec = pas de lancement.

## D-164 — Critère Shopping : 40 à 50 % du trafic en Google payant (31/12/2026)
- David : un concurrent doit tourner à 40-50 % au moins en Shopping. S'ajoute au seuil de 10 000 visites (D-162).
- Limite : Brandsearch donne le « search paid » (Shopping + annonces texte), sans isoler Shopping. Vérification : page Shopping de Google ou Semrush.
- Recherche sans produit imposé (boutique en français, France premier pays, 10 000 visites et plus, 40 % et plus, hors mode, santé, beauté, alimentation, bijoux, bébé, jouets) : 164 boutiques, toutes lues.
- Luminaires à 40 % et plus : 3 vrais spécialistes déco, Neutralighting (120 411 visites, 66 %), Cielum (12 375, 78 %), Maison Verrier (12 780, 53 %). Lasora Lumière (116 567, 53 %) vend surtout autre chose. Entre 30 et 40 % : Maison Lumeya 37 %, Inoleds 33 %, Éclairage Design 31 %.
- Plantes artificielles : 1 (Easyplants, 51 083, 42 %). Tapis lavables : 1 (Teppana, 59 552, 50 %). Miroirs : 1 (Beaumiroir, 13 475, 57 %). Horloges : 0.
- Meubles et jardin : plus nombreux, mais lourds, donc hors expédition directe depuis la Chine ; beaucoup de boutiques créées depuis juillet 2026 avec 1 à 5 annonces, fiabilité non vérifiée.
- « Déco maison » : trompeur. Lunellda, Uodteam, Maison Nuance, Moment Cocooning vendent surtout des vêtements ou de tout.
- Conclusion : aucune niche testée n'a 10 concurrents à 40 % et plus. Règle proposée à David, non validée : 10 concurrents à 10 000 visites, dont 3 à 40 % et plus. Les luminaires la passent, de justesse.
- Corrige D-163 : « critère rempli » y vaut pour le trafic seul.

## D-165 — Méthode de niche tirée des vidéos envoyées par David (31/12/2026)
- Détail : METHODE-NICHE.md. Remplace le comptage strict de D-164 : il faut au moins UN concurrent spécialisé à 10 000 visites et 40-50 % en Shopping, pas dix. La règle « 10 dont 3 » proposée à David est abandonnée.
- Avec cette règle : luminaires (4 concurrents), book nook, tapis lavables et plantes artificielles (1 chacun) passent le test concurrent. Horloges : non.
- Beaumiroir (13 475 visites, 57 %) vend surtout des lampes : à compter dans les luminaires, pas dans les miroirs (corrige D-164).
- Aucune niche n'a encore passé les six tests. Ordre d'étude : luminaires, book nook, tapis lavables, plantes artificielles.
- Le Keyword Planner de Google, gratuit, remplace Semrush pour les volumes et les clics.

## D-166 — La veille lundi/vendredi reste ouverte à toutes les niches (31/12/2026)
- Demande de David. Au moins 3 nouvelles niches testées à chaque fois, dans 2 grandes niches ou plus. Règles dans METHODE-NICHE.md, partie D, lue par la tâche.

## D-167 — Essai de la veille toutes niches (31/12/2026)
- 8 nouvelles niches testées. Trois ont un concurrent valable : ventilateurs de plafond, couteaux japonais, poufs géants. Aucune ne passe les six tests.
- Ventilateurs : meilleure piste, à préparer entre février et avril si les devis passent sous 122 € livré pour un prix de vente de 249,90 €.
- Lasora Lumière retirée des concurrents : 5 de ses 10 meilleures ventes sont des vêtements.
- Limite du classement Excel : il ne note pas encore le test concurrent. Les horloges y restent premières mais sont marquées en pause.

## D-168 — L'Excel ne garde que ce qui respecte les critères (31/12/2026)
- Demande de David. Boutiques : 467 lignes, 9 affichées. Niches : 24 lignes, 6 affichées. Produits repérés : 5. Classement produits : 4. Mots cherchés : 10. Feuilles horloges, grandes niches et sous-niches retirées.
- Ventilateurs de plafond sortis : très saisonniers, gros colis (échec du test 4). Remplace « meilleure piste » de D-167 ; à reprendre entre février et avril.
- 8 boutiques de plus lues (fafras, silexgallery, decortay, narsago, soncine, maia-casa, galatee, carpetavenue) : aucune retenue.
- 72 boutiques au-dessus des seuils n'ont pas eu leurs meilleures ventes lues : absentes de l'Excel, gardées dans les CSV.
- Coût de 12,50 € retiré de la ligne luminaires : il venait d'une applique, pas d'une lampe champignon.

## D-169 — Idée « maison fraîche » (Freshome) : non retenue comme première boutique (31/12/2026)
- Idée de David : tapis rafraîchissants pour animaux, ventilateurs de plafond, clim. Déjà proche de D-41.
- Saison : climatiseur mobile 550 000 en moyenne, 86 % des recherches de l'année en juillet-août (courbe Semrush). Rafraîchisseur d'air : même forme.
- Concurrents : 20 premières boutiques sur 86 (Brandsearch, France, 3 000 visites et plus). Aucune ne passe 10 000 visites et 40 % de Google payant.
- Tapis : Action 3,99 €. À 29,90 €, la pub seule coûte environ 25 € par vente (clic 0,27 $, 1 %).
- Nom Freshome : déjà utilisé par plusieurs boutiques (AU, NL, ES, AE). INPI non vérifié.
- À revoir en février comme boutique d'été, seulement avec un devis de ventilateur qui passe.

## D-170 — Produits d'été acceptés ; clim mobile refusée sur la marge (31/12/2026)
- David accepte une boutique qui ne tourne que pendant les périodes chaudes. Le critère « non saisonnier » n'est plus éliminatoire. Ventilateurs de plafond remis dans l'Excel.
- Clim mobile 9000 BTU : usine 139,50 à 168 $ dès 50 pièces, 177 à 228 $ à l'unité (Alibaba), sans port. Vente en enseigne : 199 à 299 € (Brico Dépôt). Coût livré maximum : 99 € à 199 €, 154 € à 299 € (clic 0,12 $).
- Coût livré estimé : 230 à 380 € depuis la Chine, confiance faible sur le port. Refusée, sauf devis d'un grossiste européen sous 154 € TTC livré.

## D-171 — Priorité à l'année entière, sans écarter les produits de saison (31/12/2026)
- Demande de David. Colonne « Quand ça se vend » ajoutée à la feuille Niches.
- Piste : boutique « air de la maison », ventilateurs de plafond l'été et déshumidificateurs l'hiver. De'lair le fait déjà : 15 747 visites, 45 % de Google payant, 5 déshumidificateurs et 4 ventilateurs dans ses 10 meilleures ventes.
- Déshumidificateur : 27 100 recherches, clic 0,21 $. Estimation par la courbe Semrush : environ 52 000 en décembre, 13 000 en mai. Coût livré maximum : 52 € à 124,90 €. Leroy Merlin 12 L à 116,10 € en promotion, Brico Dépôt 149 et 159 €. Coût usine inconnu.
- Creux : mars à mai, et octobre pour les ventilateurs.

## D-172 — Une seule trame par boutique (31/12/2026)
- Remarque de David : ventilateurs + déshumidificateurs + lampes ne forment pas une boutique cohérente. Exact.
- Trame proposée : luminaires toute l'année, plus ventilateurs de plafond AVEC lumière pour l'été. Déshumidificateurs retirés de cette boutique. À valider par David et par les devis.

## D-173 — 8 luminaires candidats au devis (31/12/2026)
- Bambou torsadé, rotin ovale, lin, corde, applique travertin double tube, applique corde, applique bois et travertin (par 2), tube en bois (par 2). Planches fabriquées par `scripts/planche_luminaires.py`, images de concurrents non versées dans le dépôt.
- Coût livré maximum calculé avec un clic de 0,35 € supposé : aucun clic mesuré pour ces mots. Un luminaire vendu seul à 59 € ne laisse que 3 €.
- Écartés pour ressemblance : lampe en papier à trois boules (Akari 25N, Noguchi/Vitra), applique en lattes de bois (Secto Design). La lampe en papier sort du message aux agents.

## D-174 — Planche refaite autour du travertin et du bois (31/12/2026)
- Recherche Brandsearch « scaling » : un seul luminaire naturel y est classé (disque travertin et bois, 2 boutiques néerlandaises, 4 pubs). Les autres modèles en scaling sont en métal ou en verre.
- Signal retenu : 3 suspensions travertin entrent (anneau bois ou bronze : ourslight.com 52 pubs actives et ateasehomelife.co.uk 8 ; manche bois : 20 ; disque). Pubs Facebook surtout hors France : aucune preuve de demande Google en France.
- Sortent : bambou torsadé, suspension corde, applique corde.
- Refusés : suspension Balinaise de luminairesignature.com (135 pubs) car proche de Secto Octo ; Rose et Aigle d'Atelier Loupiote, dessins propres à cette marque.

## D-175 — Premiers prix fournisseurs des luminaires (31/12/2026)
- 1 anneau bois : même modèle chez Zhiyi (made-in-china.com, ZY-HDS010), 34 $ dès 2 pièces, port non compris. 2 : très proche, HowBright, 11,62 $ dès 200. 3 : proche, yiwulighting, 29,99 à 59,99 $ dès 5. 4 : proche, AliExpress 1005013282247795, 129,99 €. 5 : même modèle, AliExpress 1005010728463713, 42,79 €, 850 vendues. 6 : proche, huikaihua, 7,28 $ dès 500, frange absente. 7 : proche, AliExpress 1005012594861169, 79,69 €. 8 : non trouvé.
- Port à l'unité, poids, CE et matière : inconnus. Aux prix AliExpress, les n° 4, 5 et 7 ne passent pas la marge.
- Accès : Alibaba (page retirée ou contrôle), 1688 et une partie d'AliExpress (contrôle anti-robot, non contourné), Taobao (page vide). Made-in-China lisible.
- Planche : `scripts/planche_fournisseurs.py`.

## D-176 — Deux familles, une seule trame, et prix 1688 par Brandsearch (31/12/2026)
- David valide la trame : travertin et bois + rotin. Sélection de 10 modèles A à J (`scripts/planche_selection.py`), choisie sur le style et les ventes AliExpress. Écartés : lustre à pales (ressemble à un modèle de Market Set, à confirmer), applique cône (matière douteuse).
- Prix 1688 lus dans Brandsearch (get_product_sourcing), hors transport, 1 € = 1,08 $ : applique travertin 8,12 $ (offer 966584687784) ; lampe de table en pierre 13,72 $ (1043095712193) ; suspension bois 22,12 $ (1032751003086) ; lampe de table bois 26,18 $ (1032512765272) ; suspensions rotin 5,88 à 16,66 $ (1083573789338, 745867289201). Correspondance faite par image, à vérifier. Port estimé par Brandsearch non retenu.
- Aucun fournisseur Brandsearch pour les 8 lampes de D-174.
- 1688 et Taobao en direct : il faut une session sur l'ordinateur de David, connecté avec son compte.

## D-177 — Prix 1688 par type pour les lampes A à J (31/12/2026)
Extraits de recherche web sur 1688.com et D-176, annonces du même type, modèle non vérifié, hors transport : A et C 150-170 ¥ ; B 58-138 ¥ ; D 80-145 ¥ (prix de petites suspensions) ; E et F 98-158 ¥ ; G 273-543 ¥ ; H et I 130-208 ¥ ; J 138-273 ¥.

## D-178 — David recentre sur les appliques murales en travertin (31/12/2026)
- Collection resserrée à 8 modèles (`scripts/planche_appliques.py`) : tube, tête orientable, tube orientable, liseuse suspendue, ronde à cœur bois, disque, demi-lune, barre. Rotin et suspensions mis en attente.
- Ventes AliExpress : tubes travertin et bois 832 + 635 + 247 + 171 sur 4 annonces ; tête orientable 850.
- Prix France vus : LumenXL 54,96 à 65,95 €, Le Lumineux 79 €, Westwing 99 €, Votre Lampe de Chevet 129,90 €, Neutralighting 165 et 236 €, Korven 89 à 290 €. Critère D-165 rempli par Neutralighting (120 411 visites, 66 % payant), qui vend toutefois tout type de luminaire.
- Volume Google de « applique travertin » et « applique murale » : inconnu, à lire dans Keyword Planner. Seul volume en stock : « applique murale sans fil » 2 900 (Semrush, 23/12/2026).
- Max livré (CPC 0,35 € supposé, CR 1 %) : 99 € → 24,8 ; 129 € → 41,3 ; 149 € → 52,2 ; 169 € → 63,2.

## D-179 — Modèles originaux, peu ou pas vus en France (31/12/2026)
- Demande de David : de beaux produits qu'aucune grande enseigne ne vend. Contrôle par recherche web sur 12 enseignes et sur le web français ; une recherche par mots ne prouve pas l'absence.
- Gardés : 1 parchemin, 2 bandeau bois, 3 réglette orientable, 4 suspension soucoupe (aucun modèle identique trouvé) ; 5 pierre brute et globe (proche : Nidus de Korven Studio) ; 6 éclipse (proche : Jay chez Drawer).
- Écartés : horloge lumineuse en travertin (LumenXL, 51,63 à 56,63 €), suspension anneau bois (Amaya, Korven ; proche possible Iris chez BUT à 89,90 €).
- Appliques travertin simples déjà en grande enseigne : Maisons du Monde Calix, Sklum Davise, Luminaire.fr Tavira 99,90 €.
- Origine des dessins à vérifier avant vente (parchemin et soucoupe surtout).

## D-180 — Prix 1688 des modèles originaux : non trouvés par mots (31/12/2026)
Six recherches web sur 1688.com : aucun modèle exact. Même type seulement : appliques travertin 59 à 243 ¥, applique travertin et bois orientable 150 ¥ (1 529 ventes), petite suspension travertin 64,60 ¥, suspension travertin « soucoupe » 343,90 ¥. Photos séparées données à David pour la recherche par image dans l'appli.

## D-181 — Appliques en travertin avec plus d'une vente (31/12/2026)
Sur 60 annonces AliExpress : 9 sans vente affichée, 14 avec une seule, 37 gardées (`scripts/planche_ventes.py`, nouveaux numéros 1 à 37). Le tube revient dans 9 annonces (n° 2, 3, 6, 10, 11, 13, 15, 26, 36) : 1 989 ventes au total. Disque rétroéclairé : 3 annonces (n° 8, 12, 25), 244 ventes.

## D-182 — Contrôle des 23 appliques retirées (31/12/2026, anciens numéros 0 à 59)
- Doublons de modèles qui se vendent : 22, 35, 52 (tube), 57 (tête orientable, 850 ventes ailleurs).
- Variantes d'un modèle gardé, peu vendu : 13, 23, 28, 30, 31, 33.
- Vues chez de vraies boutiques, ventes inconnues : 1 double tube (Lumeo, publicité vue le 30/12), 19 disque et spot (proche : Felix de Neutralighting), 45 horloge (LumenXL, 3 modèles proches).
- Aucune preuve de vente trouvée : 5, 6, 11, 21, 24, 34, 38, 47, 49, 54. Absence de preuve seulement.
- 20 des 23 annonces ont un identifiant en 1005013…, donc probablement récentes (déduction) : peu de ventes ne veut pas dire invendable. Remis en réserve : 1 et 19.

## D-183 — 11 appliques proposées au chiffrage (31/12/2026)
Base : tube, tête orientable, tube orientable, liseuse suspendue, disque lumineux, ronde à cœur bois, cône. Paris : réglette, bandeau bois. Réserve : double tube, disque avec spot. En attente du oui de David.

## D-184 — Prix usine et solidité des 11 appliques (31/12/2026)
Source : fiches Made-in-China, hors transport, 1 € = 1,08 $. Principal : Zhiyi Lighting (audité BV, membre depuis 2024, garantie 2 ans, dès 1 ou 2 pièces).
- 1 Tube : 15,60–18,50 € dès 2 (ZY-BD041, 1,19 kg) ; 9,70–14,50 € dès 200 (How Bright). 2 Tête orientable : 19–47 € dès 5 (Ocean Lighting, 1,84 kg). 3 Tube orientable : 18,50 € dès 2 (ZY-BD014, socle rond, 1,3 kg). 4 Liseuse : 18,50–21,30 € dès 2 (ZY-BD017, 1,1 kg). 5 Disque : 21–28 € dès 2 en 15 cm (ZY-BD001) ; 25–38 € dès 50 en 30 cm (Kava, 3,5 kg). 6 Ronde : 21,30 € dès 1 (ZY-BD002, 2 kg, carton 36×36×20). 7 Cône : 15–18,50 € dès 50 (Wellsun, dont le métier est le jeu d'échecs). 8 Réglette : 21,30 € dès 1 (ZY-BD009, 1,3 kg). 9 et 10 : introuvables. 11 : 17–24 € dès 2 (ZY-BD021, proche).
- Taxes par colis : 3 € de droit de douane + 2 € de frais depuis le 01/11/2026.
- Reste pour le transport (D-34, CPC 0,35 €, CR 1 %) : 15 à 18 € à 129 € de vente ; 10 à 16 € pour la paire de tubes à 149 €. Vente à 79 € impossible à ces prix.
- Transport réel vers la France : inconnu, à chiffrer par les agents. Certificats CE affichés, non vérifiés.

## D-185 — Marge des appliques : de « non » à « à confirmer » (31/12/2026)
La règle D-34 contient déjà 15 % de bénéfice et 20 % de sécurité. Sans ces coussins, il reste avant livraison (pub 35 €, TVA 20 %, douane et frais 5 €) : 5 € sur un tube à 79 €, 43 € sur une lampe à 129 €, 43 € sur deux tubes à 149 €. Avec une pub à 70 € par vente (CR 0,5 %), tout tombe à 8 € ou moins. Le ❌ donné avant était trop sévère à 129 et 149 €. Inconnues : livraison, CPC, taux de conversion, prix accepté par les clients.

## D-186 — Marge en micro-entreprise (31/12/2026)
- David : micro-entreprise en franchise de TVA, pub visée à 18 € maximum par vente (à confirmer : par vente ou par jour).
- Franchise : pas de TVA sur ses ventes, mais la TVA à l'importation reste due (extrait BOFiP BOI-TVA-DECLA-40-10-20 vu en recherche, page non lue) et n'est pas récupérable. Base retenue : achat + port + douane ; à confirmer avec l'agent ou un comptable. IOSS en franchise : non tranché.
- Oubli corrigé : cotisations de 12,3 % du chiffre d'affaires, absentes de D-34. Hors impôt sur le revenu.
- Nouvelle règle : coût livré max, toutes taxes d'importation comprises = (P × 0,7007 − 0,25 − pub par vente) / 1,2. Avec 18 € de pub : 79 € → 31 ; 129 € → 60 ; 149 € → 72. Avec 35 € : 129 € → 46 ; 149 € → 58.
- Le CPC manuel limite le prix du clic, pas la pub par vente : 18 € par vente = 100 clics à 0,18 €, ou 51 clics à 0,35 €.

## D-187 — Hypothèse de David : 30 € livré maximum par lampe (31/12/2026)
Si 30 € comprend douane, frais et TVA d'importation, avec 18 € de pub : il reste 19 € à 79 €, 61 € à 129 €, 48 € pour deux à 149 € (60 € livré). Les trois passent la règle D-186. Pas encore un devis : à 18,50 € l'usine, il ne resterait que 2 € de port ; il faut une lampe à 7–12 € (port possible 13 à 8 €).

## D-188 — Prix juste sous les concurrents (demande de David, 31/12/2026)
129 € n'était pas un prix de marché vérifié. Prix vus en recherche web (extraits, pages non ouvertes) : tube Korven Boki 135, Neutralighting Ornoria 125 ; orientable Maison Almea 117,99, Applique Design 129,90 ; ronde Lumeo Éclipse 99 (indisponible), Helidro 129 ; Le Lumineux 79, LumenXL 52 à 66.
Prix proposés : orientable 109 €, tube 89 € (149 € les deux), ronde et disque 89 €. Coût livré max avec 18 € de pub : 48, 37 (72 la paire), 37 €. À 35 € livré, tous passent ; 79 € ne passe pas (31 € max). Ne pas s'aligner sur LumenXL.

## D-189 — Demande de devis des appliques (31/12/2026)
Planche de 10 lampes (cône retiré), nouveaux numéros 1 à 10 : tube, tête orientable, tube orientable, liseuse, disque, ronde, réglette, bandeau, double tube, disque avec spot. Message : `MESSAGE-AGENTS-APPLIQUES.txt`. Objectif annoncé aux agents 30 € livré ; limite interne 35 € (70 € la paire). À envoyer par David.

## D-190 — Étude de marché des appliques en travertin (31/12/2026)
Verdict : marché ouvert mais étroit et déjà attaqué par le bas ; test limité justifié, 6/10. Trafic et parts : estimations Brandsearch ; prix : extraits de recherche web, pages non ouvertes.
- Demande Google : inconnue (« applique murale », « applique travertin »). Seul volume : « applique murale sans fil » 2 900, CPC 0,14 (Semrush, 23/12/2026).
- Concurrents : Neutralighting 120 411 visites, 66 % payant, +6 % sur 90 j. Korven Studio 41 728, 47 % payant, +214 % sur 90 j, créé 10/2025 (nouveau, remplit D-165, collection travertin). Lumeo 147 016, 19 % payant, 29 % réseaux sociaux payants. Luminaires Tendance 43 012, 23 %. Cielum 12 375, 78 %, -62 % sur 90 j. Trafic nul mesuré ou presque : Vaudrun, Ambiance Éclat, Helidro, Virelli, Le Lumineux (1 239, -85 %).
- Prix bas : Leroy Merlin (vendeurs tiers) 32 à 66 €, LumenXL 52 à 66, maisondorev 60 (tête orientable), Castorama Oré 78. Milieu : Neutralighting 100 à 130 (Jovan 99,99, Felix 128), Korven 99 à 155.
- Pub Meta : 4 produits seulement pour « applique travertin » dans Brandsearch (10, 2, 1 et 1 publicités au total) ; canal peu utilisé, ne prouve ni demande ni absence de demande. Applique bois à 119 € (Luminaire Signature) : 15 publicités actives.
- Seuil de rentabilité à 35 € livré, avant 15 % de bénéfice (clics possibles par vente à 0,18 / 0,25 / 0,35 €) : 89 € → 225 / 162 / 116 ; 109 € → 319 / 230 / 164 ; paire 149 € → 314 / 226 / 161.
- Risque normes : DGCCRF 2015, 38 appliques analysées, 9 dangereuses, 21 non conformes (échantillon ciblé, extrait). Le vendeur qui importe est probablement traité comme importateur (source : avocats, pas de texte officiel lu). Condition ajoutée : déclaration UE de conformité et rapports de test du modèle exact, sinon pas de vente.
- Saison : aucune donnée fiable ; hypothèse automne-hiver. Tendance 2026 confirmée surtout par des vendeurs, rien sur 2027.
- Portes : volume total ≥ 10 000 avec CPC ≤ 0,25 € ; ≤ 35 € livré ; documents CE.

## D-191 — Collection au style propre, hors Leroy Merlin (31/12/2026, demande de David)
- Relevé Leroy Merlin par extraits de recherche (14 appliques en travertin, 32 à 85,99 €, vendeurs tiers, liste non complète). Site bloqué par captcha, non contourné : pas de photos.
- Retirés : liseuse suspendue (travertin et noyer vers 38 €), disque (rond LED 25 cm 62,25 €), double tube (double cylindre vers 72 €), tube fixe (Davise de Sklum), disque avec spot (double emploi).
- Gardés, nouveaux numéros 1 à 8 : ronde à cœur bois (Gionne de Neutralighting 180 €), éclipse (Jay de Drawer), bandeau bois, réglette orientable, parchemin, pierre brute et globe (Nidus de Korven), tête orientable (Lio de Maison Almea 117,99 €), tube orientable. Non trouvés chez Leroy Merlin, ce qui ne prouve pas l'absence.
- Contrepartie : 1 à 6 ont peu de preuves de vente (209, inconnu, 2, 14, inconnu, inconnu). Modèles de catalogue, pas d'exclusivité.
- La planche agents passe à 8 lampes et le message aussi. L'offre paire de tubes à 149 € tombe.
- PDF : `scripts/etude_appliques_pdf.py`.

## D-192 — Prix usine des 8 lampes (fiches Made-in-China relues le 31/12/2026, hors transport et taxes, 1 € = 1,08 $)
1 ronde 21,30 € dès 1 (ZY-BD002, 25 cm, 2 kg, colis 36×36×20 ; échantillon 50 $) ; 2 éclipse 18,50 € dès 2 (ZY-BD015, 2,9 kg, 44×31×19) ; 3 bandeau introuvable (AliExpress 116,69 €) ; 4 réglette 21,30 € dès 1 (ZY-BD009, 20 cm, 1,3 kg ; échantillon 25 $) ; 5 parchemin et 6 pierre brute 19–47 € dès 5 (Ocean, 1,84 kg affiché partout, donc peu fiable) ; 7 tête orientable 19–47 € dès 5 (Ocean) ; 8 tube orientable 18,50 € dès 2 (ZY-BD014, socle rond, 1,3 kg) ou 26,50 € dès 1 avec interrupteur (Reacheight, proche).
Port maximal pour 35 € livré, (lampe + port + 3) × 1,2 + 2 : 3,20 € à 21,30 ; 6 € à 18,50. Donc 35 € peu probable à ces prix : il faut un prix 1688 plus bas ou une vente vers 129 € (60 € livré max avec 18 € de pub).

## D-193 — Prix 1688 des 8 lampes (listes publiques 1688 ouvertes le 31/12/2026, 1 € = 8,1 CNY, hors transport et taxes)
1 ronde : 84 CNY = 10,40 € (offre 833358166852). 2 éclipse, 4 réglette, 7 tête, 8 tube avec interrupteur : même offre 888294746937 (Zhongshan Shutu), à partir de 43 CNY = 5,30 €, prix de la variante la moins chère, prix par modèle inconnu. Autres repères : tube socle rond 60 CNY = 7,40 € ; tête réglable socle rond 68 CNY = 8,40 €. 3 bandeau, 5 parchemin, 6 pierre brute : non trouvés (forme proche du 3 sans pierre apparente 66,21 CNY ; proche du 6, barre + globe, 229,10 CNY = 28,30 €).
Fiches détaillées bloquées par vérification anti-robot, non contournée : taille, prix par variante, pierre réelle, CE inconnus.
Port maximal pour 35 € livré sur la ronde : (35 − 2) / 1,2 − 3 − 10,37 = 14,10 €. Rend D-192 (« 35 € peu probable ») caduc pour la ronde si le port tient.

## D-194 — Analyse des concurrents appliques (31/12/2026)
Trafic et classements : Brandsearch (estimations ; rang de meilleures ventes tel qu'affiché par la boutique, volumes de vente inconnus). Avis : extraits de recherche Trustpilot.
- Neutralighting 120 411 visites, 66 % recherche payante, -4 % sur 30 j ; Trustpilot 1,9/5 (47 avis) ; travertin : suspension Perra 99,99 € n° 3 des ventes ; Gionne 180 € (sphère en bois au centre, comme notre n° 1).
- Korven 41 728, 47 % payant, -17 % sur 30 j, +214 % sur 90 j ; 3,8/5 (81 avis) ; 10 des 24 produits classés sont des appliques, la n° 1 est en verre (Evoa 99 €) ; travertin : Gali 199 € n° 4, Taika 149 € n° 16, Nemi 99 € n° 19, Zelia 199 € n° 20.
- Lumeo 147 016, 19 % payant, +73 % sur 30 j ; ses 10 meilleures ventes sont en verre ou accessoires, aucune en travertin.
- Maison Almea 6 977, créé 07/2026, 3 % payant ; n° 1 applique travertin 130,90 €, n° 2 tube orientable travertin + noyer 116,90 € (même type que notre n° 8).
- maisondorev 0 visite mesurée : son prix de 59,99 € n'est pas une menace prouvée.
- Lecture : test justifié, 7/10 (6 avant). Demande Google et taux de conversion toujours inconnus. Prix de test : ronde 99 €, tube orientable 99 €.

## D-195 — Éviter les mauvais avis des concurrents (31/12/2026)
- Trustpilot non lisible d'ici (hôte bloqué). Lu par extraits de recherche : retards (Korven 15 jours au lieu de 4 à 8), pièces abîmées, produit différent des photos, remboursement remplacé par une réduction, retenue sur retour, silence du SAV. Une partie des avis Neutralighting vient de son site britannique.
- Règles : délai affiché = pire délai constaté sur les commandes test ; photo de l'agent avant chaque envoi ; mousse ; remplacement gratuit écrit ; adresse de retour en France ou UE ; remboursement sous 48 h après preuve de renvoi ; réponse sous 24 h ; pas plus de 5 commandes en cours tant que les 5 premières ne sont pas livrées.
- Coût d'une rétractation à 99 € (35 € livré, 18 € de pub) : environ 56 €, soit 2 ventes (bénéfice 31 €). Corrige le « 3 ou 4 ventes » dit avant. 10 commandes dont 1 rétractation : 9 × 31 − 56 = 223 €.
- Manque : fonction de rétractation en ligne « renoncer au contrat ici », obligatoire depuis le 19/06/2026 (economie.gouv.fr, extrait), absente du thème et des menus. À faire avant ouverture, avec accusé de réception envoyé au client. Page `retours` : adresse, e-mail et montant encore entre crochets.

## D-196 — Existe-t-il une niche notée 7 ou 8 pour l'argent ? (31/12/2026)
- Réponse : aucune, sur les données actuelles. 12 boutiques de plus ouvertes : 6 sans meilleures ventes dans Brandsearch, 6 refusées (raisons dans `boutiques.csv`).
- Notes argent (jugement) : ventilateurs de plafond en bois 6, appliques travertin 5, déshumidificateurs 4, couteaux 4. Tapis lavables, poufs, plantes, book nook : pas de note, volume ou coût inconnu.
- Ventilateurs : 201 000 recherches, clic 0,19 $ (Semrush) ; Beaumont 249,90 à 349,90 €, 60 % payant. Modèles proches à 124,99 € (Leroy Merlin, vendeur tiers) et 125,99 € (BUT). Usine 71,65 $ dès 50 pièces (1stshine). Max livré à 249,90 € avec 18 € de pub : 131 €. Coût livré avec 80 $ de port estimé : environ 122 € si usine à 25,20 $, environ 174 € si 71,65 $. Tout dépend du devis. Remplace les 97 € estimés sans taxe d'import.
- Ordre proposé : appliques maintenant, ventilateur bois avec lumière à chiffrer par les mêmes agents, lancement vers la mi-mai dans la même boutique (D-172).

## D-197 — Sklum vend déjà des lampes proches à moitié prix (31/12/2026, extraits de recherche, prix à revérifier sur les pages)
Ronde 25 cm travertin et boule en chêne Giuliano vers 50,95 € (proche du n° 1) ; orientable bois et travertin Davise vers 44,95 € (proche du n° 7) ; Davise 15 cm vers 40,95 €. S'aligner à 49 € demanderait 13,4 € livré : impossible. Les n° 1 et 7 restent en boutique mais sans pub. Aucun jumeau trouvé chez Sklum pour 2, 3, 4, 5, 6 et 8, ce qui ne prouve pas l'absence. Note argent : 4/10 (5 avant).

## D-198 — Prix, juste sous les boutiques qui grandissent (demande de David)
1 : 95 ; 2 : 95 ; 3 : 99 ; 4 : 85 ; 5 : 85 ; 6 : 95 ; 7 : 119 ; 8 : 109 €. Références et coûts livrés maximaux dans LANCEMENT-BRUNELUNE.md.

## D-199 — Nom de travail : Brunelune
Aucune marque ou boutique trouvée par recherche web ; brunelune.fr répondait « non enregistré » le 31/12/2026. INPI et EUIPO non vérifiés. Écartés : Pierreveil (proche de Pierrel, luminaires), Noctera (.fr pris), Lueur Brune (série existante).

## D-200 — Projet Shopify Brunelune, séparé de la boutique horloges
Copie de thème 206832402815, non publiée. Thème en ligne des horloges non modifié. Créés : 8 fiches en brouillon (stock suivi à 0), 3 rayons, 5 pages, 2 menus. Boutique protégée par mot de passe.
Images : vues 3D Blender (`scripts/lampes_3d.py`, `media/appliques/`), gratuites, la clé Kie a expiré le 28/12/2026. À remplacer par de vraies photos après l'échantillon.
Rétractation en ligne : page et lien créés dans le projet ; accusé de réception à envoyer à la main. Le thème horloges n'a pas ce lien.

## D-201 — Images Brunelune envoyées dans Shopify (31/12/2026)
20 images : 4 pour l'accueil, 2 par fiche. Les lampes restent en brouillon, donc le vrai thème affiche l'accueil avec des cases vides : Shopify n'affiche pas les brouillons. Les activer les rendrait visibles aussi dans la boutique horloges, derrière le mot de passe ; à décider par David.

## D-202 — Veille du 01/01/2027 : deux grandes niches rétrogradées, ventilateur à 5/10
- Comptage D-159 refait : Loisirs créatifs et musique 18 boutiques qui montent sur 568 (3,2 %) ; Jardin 3 sur 62 (4,8 %, mot « jardin » dans la catégorie maison et jardin, échantillon étroit donc confiance faible). Les deux passent de « Bon » à « Moyen ».
- Ventilateur de plafond : 9 → 5 au classement. La boutique n'a pas changé, c'est notre coût qui passe de 97 à 148 € (milieu de 122 à 174 €, D-196) pour un maximum de 122 €.
- Aucune des 9 niches testées n'est retenue (détail dans data/veille-scale/2027-01-01.json).
