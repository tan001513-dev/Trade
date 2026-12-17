# TOP 20 – produits à lancer (Google Shopping FR, 80–300 €, stock UE)

Date : 2026-12-17 · Sources : Semrush base FR (volume moyen sur 12 mois, CPC Search en USD, tendance sur 12 mois, top 10 organique). Données dans `data/top20_entrees.csv` et `data/top20_scores.csv`, calcul dans `scripts/score_top20.py`.

**Brandsearch n'a pas pu être utilisé :** il reste 2 requêtes sur 5 000 ce mois-ci, le dépassement est désactivé, renouvellement vers le 26/12. Ses données portent en plus surtout sur les pubs Meta/TikTok, qui ne mesurent pas la demande Google Shopping. Il servira après le renouvellement à vérifier les prix, la saturation et le coût fournisseur des 5 finalistes.

## Méthode (transparente)

106 produits passés au crible : 100 nouveaux mots-clés et 6 déjà mesurés. Exclus d'emblée, sans mesure du top 10 : panier typique < 80 € ou > 300 €, volumineux (> ~20 kg), réglementé, ou ultra-dominé par une marque. Exemples : trottinette, spa, coffre-fort, aspirateurs, friteuse sans huile, détecteur de fumée, gilet lesté, climatiseur. Les 29 restants ont été notés de 1 à 5 sur 6 critères :

| Critère | Poids | Source | Barème (note 5 → 1) |
|---|---|---|---|
| Demande (volume du mot-clé principal) | 20 % | Semrush | ≥ 30 k / 15 k / 7 k / 3,5 k / moins |
| CPC (bas = mieux) | 10 % | Semrush | ≤ 0,25 / 0,35 / 0,50 / 0,80 / plus |
| Stabilité (mois min ÷ mois max) | 15 % | Semrush (tendance 12 mois) | ≥ 50 % / 40 / 30 / 20 / moins |
| Accessibilité : boutiques spécialisées (ni géants ni marques) dans le top 10 | 20 % | Semrush (top 10 organique, classement des domaines par moi, liste dans le CSV) | ≥ 5 / 4 / 3 / 2 / ≤ 1 |
| Prix naturel dans 80–300 € | 20 % | **estimation** à confirmer par le relevé Shopping | 5 = cœur de fourchette … 1 = hors fourchette |
| Risque (volume, marque dominante, réglementation, SAV) | 15 % | **estimation** | 5 = faible … 1 = élevé |

Test de sensibilité : en ne gardant que les 4 critères mesurés, 6 produits restent dans le top 8 (détecteur de métaux, extracteur de jus, pressothérapie, intercom moto, babyphone, dashcam). Ce sont les résultats les plus solides.

## Classement

| # | Produit | Score /100 | Volume/mois | CPC $ | Stabilité | Spécialistes top 10 | Prix estimé € | Risque principal |
|---|---|---|---|---|---|---|---|---|
| 1 | Détecteur de métaux | 88 | 18 100 | 0.27 | 54% | 6 | 80-400 | spécialistes experts, usage encadré (L542-1) |
| 2 | Extracteur de jus | 86 | 49 500 | 0.23 | 54% | 3 | 100-400 | marques nombreuses, SAV moteur |
| 3 | Babyphone | 78 | 14 800 | 0.21 | 67% | 4 | 50-200 | puériculture : confiance et marques (Babymoov, Beaba) |
| 4 | Intercom moto | 78 | 14 800 | 0.14 | 44% | 5 | 40-200 | 80 € seulement en pack duo (prix de détail observé : 40,10 € chez OX.ee) |
| 5 | Pressothérapie | 77 | 22 200 | 0.77 | 54% | 5 | 150-500 | allégations santé encadrées, statut dispositif médical à vérifier |
| 6 | Déshydrateur alimentaire | 77 | 3 600 | 0.22 | 66% | 4 | 60-200 | léger, simple, peu de SAV |
| 7 | Dashcam | 77 | 27 100 | 0.15 | 54% | 3 | 40-200 | panier souvent < 80 € sauf 360°/avant-arrière |
| 8 | Niveau laser | 77 | 22 200 | 0.35 | 54% | 5 | 30-200 | 63 % des requêtes de longue traîne visent une marque ou une enseigne (D-09) |
| 9 | Purificateur d'air | 76 | 33 100 | 0.26 | 54% | 1 | 80-250 | marques présentes (Levoit, Dyson, Rowenta), filtres = ventes récurrentes |
| 10 | Échelle télescopique | 76 | 3 600 | 0.24 | 44% | 6 | 80-200 | colis long 10-15 kg, norme EN 131 obligatoire, responsabilité en cas de chute |
| 11 | Machine sous vide | 75 | 14 800 | 0.24 | 36% | 5 | 40-150 | léger, simple, sachets = ventes récurrentes – panier souvent < 80 € |
| 12 | Nettoyeur vapeur | 74 | 60 500 | 0.20 | 54% | 1 | 50-200 | Kärcher/Polti très présents |
| 13 | Robot lave-vitre | 73 | 18 100 | 0.32 | 44% | 2 | 100-300 | achat très comparé (UFC, 60 Millions), SAV chutes |
| 14 | Imprimante 3D | 69 | 74 000 | 0.18 | 45% | 3 | 200-500 | marques dominantes (Bambu, Creality), SAV technique lourd |
| 15 | Caméra de chasse | 68 | 4 400 | 0.27 | 43% | 4 | 50-150 | léger – panier souvent < 80 € sauf modèles 4G |
| 16 | Vidéoprojecteur | 68 | 12 100 | 0.22 | 35% | 3 | 100-500 | Boulanger/Darty/Fnac en tête, fiches techniques comparées |
| 17 | Tapis de marche | 66 | 60 500 | 0.29 | 55% | 1 | 200-400 | 20-30 kg, retours très coûteux |
| 18 | Mini frigo | 65 | 33 100 | 0.10 | 44% | 1 | 80-200 | volumineux et fragile, grandes enseignes en tête |
| 19 | Machine à glaçons | 64 | 9 900 | 0.27 | 10% | 3 | 100-200 | 10 kg, très saisonnier (été) |
| 20 | Serrure connectée | 63 | 9 900 | 1.29 | 66% | 2 | 100-300 | compatibilité de pose, sécurité, CPC élevé, marques (Yale, Eufy) |

Hors top 20 (score < 63) : déshumidificateur (stabilité 24 %), caméra thermique, booster batterie, télescope (pic de Noël, stabilité 19 %), robot cuiseur, litière automatique, four à pizza, station électrique (souvent > 300 €, lithium), graveur laser (CPC 1,26 $, stabilité 13 %).

## Ce que le classement ne dit pas

1. **Rien ici ne mesure la marge.** Le prix Shopping réel et le coût livré restent inconnus et ce sont eux qui décident. Le score sert à trier ; il ne tranche pas.
2. **Une boutique spécialisée en top 10 prouve qu'un non-géant peut vendre. C'est aussi un concurrent expert.** Le cas du détecteur de métaux le montre : 6 spécialistes qui vendent déjà les marques de référence.
3. **Le top 10 organique sert d'indicateur pour Google Shopping**, sans le mesurer. La composition réelle de l'onglet Shopping reste à relever.
4. **Correction de mon classement provisoire (D-09) :** le robot lave-vitre, que je plaçais n°1, tombe au rang 13 (16 sur les seuls critères mesurés). Seulement 2 spécialistes dans le top 10 et une stabilité de 44 %, contre mieux ailleurs.

## Les 5 à vérifier en priorité

| Produit | Pourquoi | Condition pour qu'il reste |
|---|---|---|
| Extracteur de jus | 49 500/mois, CPC 0,23 $, stabilité 54 %, prix naturel 100–400 € | un modèle générique à 120–200 € existe en stock UE avec un coût livré ≤ 60 € environ |
| Détecteur de métaux | n°1 du score, 6 spécialistes, prix naturel ≥ 80 € | ton prix tient face aux spécialistes sur Shopping ; un fournisseur de marque accepte une micro-entreprise |
| Pressothérapie | 22 200/mois, stabilité 54 %, 5 spécialistes | vendue comme « récupération / bien-être », sans allégation médicale ; statut de dispositif médical vérifié ; CPC 0,77 $ absorbé |
| Intercom moto (pack duo) | CPC le plus bas (0,14 $), 5 spécialistes | prix médian Shopping du pack duo ≥ 80 € |
| Babyphone | stabilité 67 % (la meilleure), 4 spécialistes | modèle vidéo à 80–150 € ; marques Babymoov/Beaba pas majoritaires sur Shopping |
