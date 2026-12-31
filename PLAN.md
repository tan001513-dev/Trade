# PLAN – Boutique Google Shopping (dropshipping middle ticket, stock UE)

Dernière mise à jour : 2026-12-17 · Statut : **Étape 1 – Semrush fait (10 rapports, ~3 400 u). En attente : relevé Shopping + Trends (David)**

**Projet actuel (31/12/2026) : appliques travertin et bois, « Brunelune ». Suite des tâches dans `LANCEMENT-BRUNELUNE.md`. Les étapes ci-dessous datent des projets précédents.**

Légende : ☐ à faire · ◐ en cours · ☑ fait · 🔒 attend David · 💶 coûte des unités/argent

---

## 0. Prémisses à corriger avant de dépenser quoi que ce soit

Ces points changent la manière de décider. Détail et chiffres dans `DECISIONS.md` (D-02 à D-08).

1. **Les deux règles de marge se contredisent.** « Prix ≥ 3 × coût livré » implique une marge brute ≥ 67 %. « Marge ≥ 40 % » implique un prix ≥ 1,67 × coût. Il faut une seule règle. Je propose de raisonner en **contribution par vente comparée au CPA atteignable** (formule dans D-03), et de garder le 3× comme objectif.
2. **Google Shopping compare les prix.** Ton offre s'affiche à côté d'Amazon et des enseignes. Si le produit porte un GTIN fabricant, Google le regroupe avec les autres vendeurs du même article. Un coefficient de 3 sur un article vendu moins cher ailleurs ne convertira pas. Le coefficient réaliste dépend du relevé Shopping (tâche 1.B), aujourd'hui **inconnu**.
3. **Le CPC Semrush est celui des annonces texte (Search), en USD.** Le CPC Shopping est différent et **inconnu**. On l'estime avec le Planificateur de mots-clés Google Ads (gratuit, mais il faut un compte Google Ads : ton action) ou par le test réel.
4. **Le budget ne permet pas d'atteindre 30 conversions avant Performance Max.** Avec ~450 € de pub et un CPA de 30 à 60 €, on obtient au mieux 7 à 15 ventes (calcul : 450/60 et 450/30). Le test initial sert à trancher « vivant / mort », pas à optimiser. Le passage en PMax n'arrivera qu'en réinvestissant des ventes rentables.
5. **Prérequis légaux que le brief omet** (David, gratuit) : statut micro-entreprise pour avoir un SIRET (exigé par les mentions légales, Shopify Payments et Merchant Center) ; cotisations URSSAF ~12,3 % du CA en vente de marchandises (coût par vente non négligeable, intégré au modèle) ; régime TVA à vérifier ; responsabilité élargie du producteur (DEEE + piles) pour des produits électriques vendus en France ; règles propres au produit (voir 1.D).
6. **Une boutique à un seul produit est fragile** devant Merchant Center (« valeur insuffisante », « présentation trompeuse »). Il faut 5 à 15 références dans la niche (modèles + accessoires). La profondeur de catalogue devient un critère de score.
7. **Volume Semrush ≠ demande d'achat.** Une partie du volume « détecteur de métaux » ou « niveau laser » est informationnelle (règlementation, utilisation). Le tri par intention est fait en 1.A.

---

## Étape 1 – Valider LE produit

### 1.A Longue traîne et intention (Semrush) ☑ fait le 2026-12-17, élargi aux 3 réserves (voir D-09)

| # | Rapport Semrush | Paramètres | Calcul | Unités max |
|---|---|---|---|---|
| A1 | `phrase_fullsearch` (requêtes contenant le mot-clé) | base FR, 3 mots-clés têtes, 30 lignes chacun, tri volume ↓ | 3 × 30 × 20 | 1 800 |
| A2 | `phrase_organic` (qui se classe + fonctionnalités SERP, dont présence d'un bloc Shopping) | base FR, 3 mots-clés, 10 lignes | 3 × 10 × 10 | 300 |
| A3 | `phrase_adwords` (annonceurs Search) | base FR, 3 mots-clés, 10 lignes | 3 × 10 × 20 | 600 (0 si `no_data`, que tu as déjà constaté) |
| | **Total maximum** | | | **2 700 unités** |

Prix unitaires lus dans le catalogue Semrush le 2026-12-17 (outil `keyword_research`, gratuit).
Options non incluses : rapports Shopping (PLA) par domaine, prix **inconnu** (l'appel de catalogue a été bloqué par une demande de permission) ; `phrase_related` (40 u/ligne), utile seulement si A1 ne suffit pas.
Variante économique si tu veux réduire : A1 à 20 lignes et sans A3 → **1 500 unités**.

Livrable : par produit, les 10 requêtes transactionnelles principales (volume, CPC, intention), dans `data/longue_traine.csv`.

### 1.B Concurrence réelle sur Google Shopping 🔒 action David (15 min)

Google n'est pas accessible depuis mon environnement : `www.google.fr` est refusé par le réseau, test fait le 2026-12-17. Deux options :
- **Option 1 (recommandée, gratuite)** : tu fais le relevé dans ton navigateur, en navigation privée, localisation France. Tu remplis `data/releve_shopping.csv` (modèle fourni) pour 2 requêtes par produit : le mot-clé tête et la meilleure longue traîne de 1.A. Pour chacune, les 20 premières offres : vendeur, prix, port, marque, note/avis.
- Option 2 : tu autorises l'hôte `www.google.fr` dans les réglages réseau de l'environnement. C'est peu fiable : Google renvoie souvent un écran de consentement ou un captcha aux robots.

~~Mise à jour après le TOP 20~~ (remplacée). ~~relever les 10 premières offres pour ces 5 requêtes (environ 15 min) : `extracteur de jus`, `détecteur de métaux`, `pressothérapie bottes`, `intercom moto duo`, `babyphone vidéo`~~

**Mise à jour après le TOP 100 (D-12) :** relever les 20 premières offres et noter le **prix médian** pour ces 5 requêtes (environ 20 min) : `détecteur de métaux`, `extracteur de jus`, `intercom moto duo`, `dashcam avant arrière`, `jumelles 10x42`. Dans la colonne `marque`, écrire « générique » quand l'offre n'a pas de marque connue (cela mesure la saturation). **Priorité : détecteur de métaux et extracteur de jus** (voir D-13). Puis comparer au « prix minimal viable » de `TOP100.md` §3 et appliquer la règle GO / À creuser / NO GO de §6.

Ce que je calcule ensuite : nombre de vendeurs distincts, prix médian et 1er quartile, part des offres Amazon/enseignes/marques, prix accessible pour une offre sans marque.

### 1.C Tendance 5 ans (Google Trends) 🔒 action David (3 min)

Même blocage réseau. Ouvre ces 2 liens et fais une capture d'écran ou un export CSV (icône ↓) :
- Recherche Web : https://trends.google.com/trends/explore?date=today%205-y&geo=FR&q=d%C3%A9tecteur%20de%20m%C3%A9taux,niveau%20laser,robot%20lave%20vitre
- **Recherche Google Shopping** (plus pertinent) : la même URL suivie de `&gprop=froogle`

Je lis : la pente sur 5 ans, la saisonnalité (pics Noël/été) et le ratio entre les 3 produits.

### 1.D Contraintes propres à chaque produit ◐ (voir D-10)
- Détecteur de métaux : Code du patrimoine art. L542-1 et L542-2. L'usage pour la recherche archéologique est soumis à autorisation (L542-1, confirmé par le ministère de la Culture). Une obligation de mention dans la publicité (L542-2) n'a **pas** pu être confirmée par la recherche du 2026-12-17 : confiance abaissée à moyenne, à lire sur Légifrance.
- Niveau laser : vente au public limitée aux classes ≤ 2 en France (arrêté de 2012, confiance moyenne : à vérifier). Exclure les modèles de classe 3R.
- Robot lave-vitre : batterie de secours et câble de sécurité ; risque SAV (chutes, aspiration). Taux de retour **inconnu**.
- Les trois : marquage CE, DEEE, piles/accumulateurs (identifiant unique REP du fournisseur ou à obtenir).

### 1.E Fournisseurs / agents à stock UE ◐ pistes et messages prêts dans `fournisseurs.md` (2026-12-17) ; devis = envois à valider
- 2 à 3 pistes par produit : grossistes UE, marques avec entrepôt UE, agents ayant des entrepôts UE. Je note pour chacun : abonnement payant oui/non, MOQ, délai, retours, eco-participation.
- Avertissement : beaucoup de catalogues de dropshipping UE sont payants (abonnement). Chacun sera signalé ; aucun ne sera retenu sans ton accord.
- Option Brandsearch : `get_product_sourcing` donne un coût fournisseur estimé. Coût en crédits à annoncer avant l'appel.
- Livrable : `fournisseurs.md` avec un message de demande de devis par fournisseur (FR/EN) : prix unitaire à 1/10/50 pièces, port France, délai, retours/défauts, certificats CE/RoHS/DoC, IDU REP, photos libres de droits, GTIN. **Rien n'est envoyé.**

### 1.F Modèle économique ☐ (moi)
Pour chaque produit : prix cible (issu de 1.B), coût livré (devis, sinon fourchette marquée « estimation »), frais de paiement, cotisations URSSAF, provision retours. J'en déduis la contribution par vente, le CPA seuil, le ROAS seuil et le nombre de ventes possibles avec le budget. Formules dans D-03. Fichier : `data/modele_eco.csv`.

### 1.G Score et recommandation ☐ (moi)
Grille de score (poids proposés, modifiables avant de noter) :

| Critère | Poids | Source |
|---|---|---|
| Contribution par vente / CPA estimé | 30 % | 1.F |
| Écart entre prix cible et prix médian Shopping | 20 % | 1.B |
| Demande transactionnelle (volume longue traîne) | 15 % | 1.A |
| Tendance et saisonnalité 5 ans | 10 % | 1.C |
| Profondeur de catalogue (5–15 références) | 10 % | 1.E |
| Risque réglementaire / SAV / retours | 10 % | 1.D |
| Fiabilité fournisseur UE (délai ≤ 5 j, devis obtenu) | 5 % | 1.E |

Note de 1 à 5 par critère, chaque note sourcée. Une donnée inconnue vaut 2 et est signalée.

**[STOP – validation David]** : tableau comparatif + recommandation + messages fournisseurs.

---

## Étapes suivantes (détaillées après le STOP 1)
- Étape 2 – Boutique Shopify (nom, structure, pages légales, fiches, flux Merchant Center, checklist anti-suspension) → STOP 2
- Étape 3 – Google Ads Shopping standard, conversions, règles de pilotage → STOP 3
- Étape 4 – Routine hebdo ≤ 1 h, automatisations, bilan J+30

## Budget € prévisionnel (à confirmer, aucun montant engagé)
| Poste | Estimation | Source / statut |
|---|---|---|
| Micro-entreprise | 0 € | création gratuite sur le guichet unique INPI |
| Shopify | essai + offre de lancement, puis abonnement mensuel | montant **inconnu** à vérifier sur shopify.com/fr/tarifs le jour J |
| Domaine .fr | ~10 €/an | ordre de grandeur, à vérifier chez le registraire |
| Échantillon produit (qualité, photos) | 1 × coût unitaire | devis 1.E |
| Publicité Google Ads | le reste, ~400–550 € | |

## Journal
- 2026-12-20 : site « Le Kit » construit dans l'aperçu (D-22) : accueil, guide, FAQ légale, réassurance sur la fiche produit, textes et menus en français.
- 2026-12-20 : boutique d'aperçu « Signal Terre » montée (D-18) : 6 produits, charte appliquée au thème. Prix provisoires, sans photos ni specs. Sauvegarde de la boutique : clic de David.
- 2026-12-17 : recherche ciblée « prix ≥ 3 × usine » (D-17, 450 u). Seule piste plausible : urne funéraire (devis requis). Toujours 0 GO confirmé.
- 2026-12-17 : élargissement (D-16). 46 exclusions de mes propres filtres réévaluées + 100 nouveaux mots-clés (1 000 u). Tapis de marche, chaise gaming, banc, poulailler : NON. Toujours 0 GO. Solde Semrush 32 320 u.
- 2026-12-17 : correction d'objectivité (D-15). Biais d'ancrage trouvé : détecteur et extracteur évalués au prix de la marque, les autres au prix des génériques. Relevé web des génériques FR : détecteur 55–65 €, extracteur 60–110 €. Recalcul : **0 GO, 6 conditionnels**. Contrôle Semrush sans liste de départ (« meilleur », « comparatif », ≈ 4 000 u) : aucun nouveau candidat. Options a–d soumises à David. Solde Semrush 33 320 u.
- 2026-12-17 : recherche « 20 produits GO » (~25 produits chiffrés, ~60 mots-clés). 2 GO, 4 conditionnels. Voir PRODUITS_VERDICT.md et D-14.
- 2026-12-17 : analyse de concurrence des 5 finalistes (Semrush ≈ 4 600 u + web). Intercom, dashcam et jumelles rétrogradés : les marques sont vendues trop près du coût du générique. Ordre : détecteur de métaux, extracteur de jus. Voir CONCURRENCE.md et D-13.
- 2026-12-17 : TOP 100 sur 206 produits (Semrush ≈ 4 100 u : 2 lots `phrase_these` + 21 top 10 organiques). 96 éliminés sur critères durs, 110 classés. Contrôle des prix usine sur le top 10 : longue vue, mini PC, visiophone et babyphone cassent ; prix des optiques probablement surestimés. Pressothérapie rétrogradée (CPC 0,77 $). Relevé Shopping recentré sur 5 produits. Voir TOP100.md et D-12.
- 2026-12-17 : top 20 élargi sur 106 produits (Semrush, 3 500 u ; Brandsearch épuisé). Nouveaux finalistes : extracteur de jus, détecteur de métaux, pressothérapie, intercom moto duo, babyphone. Robot lave-vitre rétrogradé au rang 13. Voir TOP20.md.
- 2026-12-17 : recherche fournisseurs (web). Aucun fournisseur ne publie à la fois stock UE + prix + dropshipping. 9 pistes, 2 messages types (FR/EN). Option hybride « petit stock via Faire » ajoutée. Correction : la confiance sur L542-2 est abaissée.
- 2026-12-17 : 10 rapports Semrush (6 longues traînes, 4 top 10 organiques), ~3 400 u. Niveau laser et pistolet de massage éliminés provisoirement. Finalistes : robot lave-vitre, intercom moto, détecteur de métaux (+ dashcam haut de gamme en réserve).
- 2026-12-17 : dépôt initialisé, catalogue et prix Semrush lus (gratuit). Test d'accès à Google Shopping : bloqué (réseau). PLAN.md et DECISIONS.md créés. 0 unité dépensée.

## 2026-12-20 — Guide débutant
- [x] guide/index.html et 4 photos Commons (licences vérifiées, attributions sous chaque image), plus 2 schémas SVG.
- [ ] Charger le guide en page Shopify « Guide du débutant » (Shopify déconnecté : réautoriser le connecteur), puis relier trust_guide et l'accueil à /pages/guide.
- [ ] Ajouter le rappel L542-2 (obligatoire dans la publicité et la notice des détecteurs) sur les fiches détecteur et le pack, et dans les annonces si la place le permet.

## 2026-12-20 — Pivot : boutique « confort du chien selon la météo » (D-41, validé par David)
- [ ] Semrush : courbe de tendance (juin–juillet) de « tapis rafraichissant chien », « piscine pour chien », « gilet rafraichissant chien » ; plus « bandana rafraichissant chien », « tapis rafraichissant chien grande taille », « manteau chien imperméable / grande taille / hiver ». (David)
- [ ] CJ Dropshipping, entrepôt EU : « dog cooling mat », « dog cooling vest », « dog winter coat » ; noter prix et délai. (David)
- [ ] Envoyer M8 à 3–5 fournisseurs Alibaba. (David, après accord)
- [ ] Calcul GO/NON : kit tapis + gilet à 69 € → coût livré total ≤ 20 € (CR 1 %) ; manteau à 59 € → ≤ 20,5 €.
- [ ] Février–mars : échantillons (accord David), test fraîcheur et tailles.
- [ ] Avril : nom de marque + boutique (reconnexion Shopify nécessaire), fiches produits, guide des tailles, CGV adaptées.
- [ ] Mi-mai : Google Shopping (accord David avant tout lancement).
- [ ] Septembre : bascule sur les manteaux.

### Mise à jour D-47 (2026-12-20)
- [x] Mesurer les lots A à G (D-44 à D-46)
- [x] Gamme retenue (D-47) et M9 v2 rédigé
- [x] Comptage concurrents par recherche web (D-48) : fontaine ✅, tapis ✅, piscine ✅, sac chat ⚠️ ~7, sac chien ⛔ 4
- [ ] David : trouver 2–3 fournisseurs (CJ, entrepôt UE) et leur envoyer M9 v2
- [ ] Calcul GO avec les prix reçus (tableau D-47)
- [ ] Vérifier REP DEEE / CE pour la fontaine
- [ ] David : se connecter à CJ (captcha bloque Claude) et relever prix + entrepôt UE : fontaine 2,5 L, tapis M, sac chat filet, gilet, piscine 160 cm
- [ ] Devis piscine 160 cm (poids + livraison) : GO si coût livré ≤ 23 €

### Boutique Clapotis (D-49, 2026-12-20)
- [x] Thème épuré (couleurs, polices, accueil 6 blocs, barre d'annonce, textes FR), menus, collections
- [x] 13 fiches produits (descriptions + SEO)
- [ ] Pages légales + blog « Conseils » (agent en cours)
- [ ] Photos d'ambiance libres de droits (agent en cours), puis photos produits fournisseur
- [ ] David : choisir le nom (Clapotis / Sous le Saule / autre), vérifier sur data.inpi.fr
- [ ] David : sauvegarder la boutique dans un compte Shopify (sinon elle peut expirer), puis format de prix « 49,00 € » et langue FR dans l'admin
- [ ] David : remplir les [CROCHETS] des pages légales (identité, SIRET, médiateur, IDU DEEE…)
- [ ] Ouvrir chaque source citée dans le blog avant ouverture publique

## D-50 — Gamelle voiture et prix
- [x] Gamelle voiture : angle voiture abandonné (≤ 20/mois)
- [x] Recherche « anti-spill dog bowl » : abandonnée (D-59)
- [x] Gamelle anti-éclaboussures : refusée par David (D-59)
- [ ] Vérifier la marge D-34 des 13 produits avec les nouveaux prix (+5 €) dès que les prix CJ sont connus
- [ ] Décider du sac de transport chat (hors angle hydratation/fraîcheur)

## D-53 — Lancement Shopping hydratation (voir CAMPAGNE-SHOPPING.md §3)
- [ ] David : prix CJ UE fontaine 2,5 L, céramique, gourde, tapis S
- [ ] David : SIRET (micro-entreprise)
- [ ] David : sauvegarder la boutique + abonnement Shopify
- [ ] Pages légales complétées
- [ ] Photos fournisseur sur les 4 fiches de la campagne
- [ ] Livraison Shopify (France, délai réel mesuré, D-56)
- [ ] Domaine .fr
- [ ] App Google & YouTube + Merchant Center + fiches gratuites
- [ ] Recalcul des enchères avec les vrais coûts, puis lancement (clic David)

## À recevoir de David (22/12)
- [ ] Prix CJ (entrepôt UE, port France, délai, lien) : fontaine céramique, fontaine inox 2–3 L, fontaine plastique 2,5 L, gourde, tapis S, gamelle anti-éclaboussures
- [ ] Captures Brandsearch : Miaustore, Câlins et Ronrons, CatPur (+ autres de la liste D-54) : CA/trafic estimé, prix et matière, pub Google/Meta, ancienneté
- [ ] Ensuite : recalcul D-34, choix du produit principal (céramique ?), enchères, mise à jour CAMPAGNE-SHOPPING.md

## D-55 — Fontaine inox et gamme repas
- [ ] David : questions au fournisseur Juyang (stock UE, CE, contact alimentaire, port, filtres) puis échantillon
- [ ] David : volumes Semrush anti-glouton / distributeur
- [x] Dropshipping pur, ~8 jours acceptés (D-56)
- [ ] David : commande test à son adresse (délai, port, douane)

## D-60 — Boutique à 3 produits
- [x] Archivage, fiche fontaine inox, filtres, menu, accueil
- [ ] David : réponse fournisseur fontaine + filtres (coût, port, délai) et photos
- [ ] David : modèle de distributeur + coût livré
- [ ] Activer le distributeur (fiche, prix, menu, accueil)
- [ ] Corriger Livraison / CGV / Confidentialité (origine et délai)
- [ ] Articles chaleur : retirer les liens produits ou masquer
- [ ] Refaire CAMPAGNE-SHOPPING.md

## Boutique Grande Aiguille (D-122)
- [x] Nom, logo, 22 fiches, collections, pages, thème non publié
- [ ] David : envoyer le message aux 3 agents, puis confirmer prix, tailles, délai
- [ ] David : vérifier le nom sur data.inpi.fr, acheter le domaine .fr
- [ ] David : SIRET, adresse, e-mail, médiateur → CGV et mentions légales
- [ ] Remplacer les images par de vraies photos, ajouter les vidéos des rouages
- [ ] Archiver les produits de la fontaine avant de publier le thème
- [ ] Publier le thème (accord explicite de David)
