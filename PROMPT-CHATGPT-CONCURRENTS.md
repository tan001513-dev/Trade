# Prompt à coller dans ChatGPT (comptage des concurrents Google Shopping)

Tu es analyste e-commerce. Mission : compter, pour chaque mot-clé ci-dessous, les boutiques qui vendent ce produit en France à un prix donné et qui semblent bien vendre. Objectif : savoir si au moins 10 concurrents « qui marchent » existent.

RÈGLES STRICTES
1. N'invente aucun chiffre, aucune boutique, aucun prix, aucun avis. Si tu ne peux pas vérifier une donnée, écris « inconnu ».
2. Chaque boutique citée doit avoir son URL de produit réelle, que tu as ouverte.
3. Si tu ne peux pas accéder à Google Shopping, dis-le dès la première ligne, puis utilise la recherche Google classique avec « acheter » ou « prix » + le mot-clé, limitée aux sites .fr ou livrant en France.
4. Exclus : Amazon, Cdiscount, Fnac/Darty, Leclerc, Carrefour, Auchan, ManoMano, Kaufland, Action, AliExpress, Temu, Shein, eBay, Etsy.
   Garde : boutiques indépendantes (Shopify, WooCommerce…) et animaleries en ligne spécialisées. Indique séparément si ce sont des marques ou des revendeurs.
5. « Qui marche » = au moins un de ces signes, à noter :
   - nombre d'avis visible sur la fiche ou la boutique (Trustpilot, Avis Vérifiés, Judge.me…) ;
   - note moyenne ;
   - mention « X vendus » ;
   - boutique active depuis plus de 6 mois (date d'avis la plus ancienne, mentions légales, Wayback Machine).

MOTS-CLÉS (volume mensuel France entre parenthèses)
1. harnais chien (22 200)
2. panier chien (14 800)
3. tapis rafraichissant chien (14 800)
4. piscine pour chien (9 900)
5. laisse chien (5 400)
6. manteau chien (4 400)
7. gamelle chien (4 400)
8. jouet chien (3 600)
9. collier chien personnalisé (3 600)
10. collier dressage chien (2 400)
11. tapis de fouille chien (2 400)
12. parc chiot (2 400)

FORMAT DE SORTIE, POUR CHAQUE MOT-CLÉ
A) Tableau : Boutique | URL produit | Produit exact | Prix TTC | Frais de port | Nb d'avis | Note | Signe « qui marche » | Marque ou revendeur.
   Liste jusqu'à 15 boutiques.
B) Prix Amazon.fr le plus bas pour un produit équivalent, avec URL (référence uniquement).
C) Synthèse en 3 lignes :
   - nombre de boutiques hors marketplaces avec au moins un signe « qui marche » ;
   - prix médian de ces boutiques ;
   - nombre de boutiques à ce prix médian ou plus.
D) Verdict :
   - « ≥ 10 concurrents qui marchent à ≥ [prix] € » ;
   - ou « < 10 (X trouvés) ».

À LA FIN
Un tableau récapitulatif trié par nombre de concurrents qui marchent : Mot-clé | Nb concurrents | Prix médian | Verdict.
Puis la liste des données marquées « inconnu » et comment les obtenir.
