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
