# Campagne Google Shopping – Hydratation (préparée le 2026-12-21)

Statut : **préparée, non lancée.** Aucun compte créé, aucun euro engagé. Chaque clic qui engage de l'argent ou ton identité est pour toi.

## 1. Ce qu'on vend en hiver

| Produit | Prix | Demande / mois (Semrush FR) | CPC Search (proxy) | Dans la pub ? |
|---|---|---|---|---|
| Fontaine à eau chat et chien 2,5 L + 3 filtres | 54,00 € | ~13 100 (fontaine à eau chat 6 600, fontaine chat 3 600, fontaine a eau pour chat 2 900) | 0,21–0,24 € | **Oui, produit principal** |
| Fontaine à eau en céramique pour chat | 64,90 € | ~930 (720 + 210) | 0,33–0,37 € | Oui, groupe séparé |
| Kit chat fraîcheur (fontaine + tapis S) | 69,90 € | pas de données (kit) | — | Oui, enchère basse : meilleur panier |
| Gourde pour chien avec bol intégré | 24,90 € | 2 400 | 0,12 € | **Test seulement** (marge mince, voir §2) |
| Filtres x6 | 19,90 € | ~1 470 | 0,19–0,21 € | **Non** : non rentable en pub (voir §2). Vendus en rachat (e-mail, page fontaine) |
| Gamelle pliable | 14,90 € | ~660 | 0,13–0,21 € | **Non** (non rentable en pub) |
| Tapis, piscine, gilet, kits chien et balade, tapis de léchage | — | saison été | — | **Non avant mai** |
| Gamelle anti-éclaboussures | inconnu | ~1 140 | 0,10–0,18 € | Après prix CJ et calcul |

Les CPC sont ceux des annonces texte (Semrush). Le CPC Shopping réel est **inconnu** jusqu'au test.

## 2. Seuils de rentabilité (règle D-34)

Coût livré max = P × 0,657 − 0,25 − CPC / CR. Le coût livré réel (prix CJ + port) doit être **au moins 20 % en dessous**.

| Produit | Coût livré max à CR 1 % | à CR 2 % | **Coût livré réel à ne pas dépasser (CR 1 % / 2 %)** |
|---|---|---|---|
| Fontaine 2,5 L (54,00 €) | 13,23 € | 24,23 € | **11,02 € / 20,19 €** |
| Fontaine céramique (64,90 €) | 9,39 € | 25,89 € | **7,82 € / 21,57 €** |
| Kit chat fraîcheur (69,90 €) | 23,67 € | 34,67 € | **19,73 € / 28,90 €** |
| Gourde (24,90 €) | 4,11 € | 10,11 € | **3,42 € / 8,42 €** |
| Filtres x6 (19,90 €) | −8,18 € | 2,32 € | impossible / 1,94 € → pas de pub |
| Gamelle pliable (14,90 €) | −5,46 € | 2,04 € | impossible / 1,70 € → pas de pub |

Lecture : si CJ donne une fontaine livrée à 15 €, elle n'est rentable que si 2 % des visiteurs achètent. Ce taux est **inconnu** avant le test. CR = taux de conversion.

## 3. Prérequis (bloquants, dans l'ordre)

| # | Étape | Qui | Coût |
|---|---|---|---|
| 1 | Prix CJ (entrepôt UE) de la fontaine 2,5 L, de la céramique, de la gourde, du tapis S → je fais le tableau §2 avec les vrais chiffres | David | 0 € |
| 2 | Statut micro-entreprise → SIRET | David | 0 € |
| 3 | Sauvegarder la boutique sur ton compte Shopify, choisir l'abonnement | David | abonnement Shopify (montant à lire sur la page tarifs) |
| 4 | Remplir les [PLACEHOLDERS] des pages légales (nom, SIRET, adresse, e-mail, adresse de retour) | David + moi | 0 € |
| 5 | Photos fournisseur sur chaque fiche de la campagne (au moins 1 par produit, fond clair, sans logo ni texte ajouté) | David envoie, je les pose | 0 € |
| 6 | Livraison dans Shopify : zone France, tarif, délai réel du fournisseur, mesuré par commande test (D-56) | moi, après tes chiffres | 0 € |
| 7 | Domaine propre (.fr) relié à la boutique | David | ~10 €/an (ordre de grandeur) |
| 8 | Application « Google & YouTube » dans Shopify : crée/relie Merchant Center et Google Ads, envoie le flux, installe le suivi des conversions | David (connexion Google) | 0 € |
| 9 | Merchant Center : vérifier le site, renseigner livraison et retours, activer les **fiches gratuites** | David, je te guide | 0 € |
| 10 | Attendre l'approbation des produits (quelques jours en général) | — | — |

**Flux produit (à régler dans l'app Google) :**
- Marque : celle du fabricant si CJ en indique une. Sinon, laisser vide. Ne pas mettre « Clapotis », ni « générique », ni « sans marque » : Google n'accepte le nom de la boutique comme marque que si tu fabriques le produit ([règle Brand](https://support.google.com/merchants/answer/6324351?hl=en), [spécification produit](https://support.google.com/merchants/answer/7052112?hl=en)).
- GTIN : seulement si le fournisseur en donne un vrai. Sinon « le produit n'a pas d'identifiant » ([identifiants uniques](https://support.google.com/merchants/answer/160161)).
- État : neuf.
- Prix et disponibilité : synchronisés automatiquement par l'app.

## 4. Réglages de la campagne (Google Ads)

- **Type :** Shopping standard (pas Performance Max au départ : trop peu de conversions pour son apprentissage).
- **Nom :** `Hydratation – Shopping – FR`
- **Pays de vente :** France. **Zone :** France, option « Présence : personnes situées dans ».
- **Réseaux :** décocher « Partenaires du Réseau de Recherche » et « YouTube, Gmail, Discover ». On ne paie que Google Shopping.
- **Enchères :** CPC manuel. Le CPC optimisé (eCPC) n'existe plus en Shopping depuis 2023 ([Google Ads Developer Blog](https://ads-developers.googleblog.com/2023/09/google-ads-shopping-campaign-enhanced.html)).
- **Budget :** 10 €/jour. Test de 4 semaines ≈ 280 € maximum. Le reste du budget pub reste en réserve.
- **Priorité :** faible (une seule campagne).
- **Calendrier :** tous les jours, toute la journée (pas assez de données pour couper des heures).

**Groupes de produits** (subdivision par « ID d'article ») :

| Groupe | Enchère de départ | Logique |
|---|---|---|
| Fontaine 2,5 L | 0,25 € | proche du CPC Search ; à recalculer : enchère max = (P × 0,657 − 0,25 − coût livré) × 1 % |
| Fontaine céramique | 0,20 € | marge faible à CR 1 % |
| Kit chat fraîcheur | 0,20 € | panier le plus élevé |
| Gourde | 0,10 € | test seulement, marge mince |
| Tous les autres produits | **exclus** | |

Les enchères définitives sont fixées après les prix CJ, avec la formule ci-dessus.

## 5. Mots-clés négatifs (à coller dans la campagne)

« Fontaine à eau » attire aussi les fontaines de bureau et de jardin : ces négatifs évitent de payer ces clics.

```
bureau
entreprise
bonbonne
distributeur d'eau fraîche
jardin
exterieur
decorative
interieur
zen
bouddha
solaire
bassin
aquarium
poule
poules
oiseau
lapin
gratuit
occasion
leboncoin
vinted
diy
fabriquer
reparation
notice
mode d'emploi
piece detachee
pompe seule
lidl
action
gifi
```

À ajouter ensuite chaque semaine depuis le rapport « Termes de recherche ».

## 6. Règles de pilotage (≤ 1 h par semaine)

**Seuil d'arrêt par produit :** si un groupe dépense **2 × sa marge par vente** sans aucune vente, on le met en pause. Marge par vente M = P × 0,657 − 0,25 − coût livré.
Exemple : fontaine livrée à 12 € → M = 23,23 € → pause après ~46 € dépensés sans vente.

**Seuil d'arrêt global :** 150 € dépensés sans aucune vente → arrêt complet et diagnostic (fiche, prix face aux concurrents, photos, flux).

**Chaque semaine :**
1. Termes de recherche : ajouter les négatifs hors sujet.
2. Par produit : clics, coût, ventes. Calcul du CR réel (ventes / clics).
3. Recalculer l'enchère max = M × CR réel. Baisser si on la dépasse.
4. Vérifier Merchant Center : aucun produit refusé.

**Passage à Performance Max :** seulement avec au moins ~30 conversions sur 30 jours et un ROAS au-dessus du seuil P / M. Avec ce budget, pas avant plusieurs mois (déjà noté dans PLAN.md).

**Mai :** ajouter un groupe « Fraîcheur » (tapis, piscine, gilet) dans la même campagne ou une seconde campagne, avec ses propres seuils.

## 7. Ce qu'on ne fait pas

- Pas de prix barré, pas de faux avis, pas de « meilleure fontaine » ni d'allégation santé (« évite les calculs rénaux », etc.).
- Pas de second compte Google Ads pour un autre crédit d'essai.
- Pas de photo générée par IA dans le flux.
