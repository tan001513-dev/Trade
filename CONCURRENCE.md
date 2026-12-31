# Analyse de concurrence — 5 finalistes (17/12/2026)

Données : Semrush FR (`domain_rank`, `domain_shopping`, `phrase_adwords`, longues traînes déjà achetées) et recherche web pour les prix des marques et les avis.
Fichiers bruts : `data/concurrence/`. Brandsearch n'a pas servi : quota épuisé jusqu'au ~26/12.

## 0. Résultat en une phrase

**Le détecteur de métaux est le seul finaliste qui combine une concurrence faible et un grand écart de prix sous les marques.** L'extracteur de jus suit, avec une concurrence plus forte. **Intercom moto, dashcam et jumelles sont rétrogradés** : sur ces trois produits, une marque reconnue se vend déjà à un prix qui écrase la marge d'un produit générique.

## 1. Comment on juge la concurrence (3 questions)

1. **Qui occupe le terrain, et quelle est sa taille ?** Pour les boutiques spécialisées du top 10 Google : trafic organique et budget Google Ads (Semrush `domain_rank`).
2. **Y a-t-il un « parapluie de prix » ?** C'est l'écart entre le prix d'entrée des **marques** et le **coût livré d'un générique**. Un produit générique ne se vend que **sous** le prix de la marque d'entrée de gamme. Si cette marque est déjà proche du coût du générique, il ne reste pas de marge.
3. **Saturation :** les acheteurs cherchent-ils surtout des marques (part de la longue traîne qui contient un nom de marque ou d'enseigne) ? Les concurrents achètent-ils déjà de la pub ?

## 2. Taille des concurrents (top 10 organique, Semrush FR)

| Produit | Boutiques spécialisées | Plus gros concurrent (trafic organique/mois) | Médiane des concurrents | Concurrents qui paient Google Ads (coût/mois) | Lecture |
|---|---|---|---|---|---|
| **Détecteur de métaux** | 6 | maisondeladetection.com — 35 590 | ~6 000 | 1 seul, detecteurs.fr : 68 $/mois | 🟢 **Petits acteurs, quasiment aucune pub Search.** Le leader a 3,9/5 sur Trustpilot pour 22 avis, avec des plaintes sur le SAV ([Trustpilot](https://fr-be.trustpilot.com/review/www.maisondeladetection.com)). |
| **Extracteur de jus** | 3 | mathon.fr — 169 936 | ~45 000 | mathon.fr : **2 386 $/mois**, 97 mots-clés | 🟠 Un leader puissant qui paie de la pub, et 2 acteurs moyens. |
| **Intercom moto** | 6 | dafy-moto.com — **436 373** | ~42 000 | motoblouz.com : 227 $/mois, 205 mots-clés | 🔴 **Géants de l'équipement moto** (Dafy, Motoblouz) + Amazon générique en position 3. |
| **Dashcam** | 3 | lacameraembarquee.fr — 36 506 | ~5 300 | lacameraembarquee.fr : 55 $/mois | 🟠 Les spécialistes sont petits, mais les marques vendent en direct (70mai, Viofo) et Norauto/Amazon sont présents. |
| **Jumelles** | 6 | terreseteaux.fr — 140 447 | ~60 000 | knivesandtools.fr : **760 $/mois**, 159 mots-clés | 🔴 Enseignes solides, catalogues de marques. |

L'indice de concurrence payante Semrush vaut **1 (le maximum) pour les 5 mots-clés**. Il ne permet donc pas de les départager. Semrush n'a **aucun annonceur Search enregistré** sur ces 5 mots-clés (`no_data`). Je n'en tire pas de conclusion : cette absence peut aussi venir d'un manque de collecte.

## 3. Le parapluie de prix : le critère qui tranche

| Produit | Prix d'entrée de la marque la moins chère relevée | Prix réaliste d'un générique *(hypothèse)* | Coût livré générique estimé (TOP100 §3) | Coût livré max 15 % net à ce prix (CR 1 % / 0,5 %) | Verdict |
|---|---|---|---|---|---|
| **Détecteur de métaux** | Nokta Simplex Lite **≈ 248–253 €** en UE ([Balistas](https://www.balistas.com/nokta-simplex-lite-metal-detector), [Militaria](https://militaria.pl/en/p/nokta-simplex-lite-metal-detector-1079532)). Annonces Shopping des spécialistes : Minelab Vanquish **398–628 €**, XP, Garrett, Manticore jusqu'à 9 999 € (Semrush `domain_shopping`). | ~130 € | 23–48 € | 58 € / 31 € | ✅ **Gros parapluie.** Le générique passe même au scénario pessimiste, si le coût livré reste sous ~31 €. |
| **Extracteur de jus** | Hurom H310A **≈ 299 €**, Kuvings ≈ 500–549 € ([LeDénicheur](https://ledenicheur.fr/s/extracteur-de-jus-hurom/), [Nature & Découvertes](https://www.natureetdecouvertes.com/bien-etre/complements-alimentaires/extracteurs-jus/extracteur-de-jus-evo820s-anthracite-kuvings-92319200)) | ~180 € | 33–88 € | 95 € / 72 € | ✅ **Gros parapluie.** La concurrence de mathon.fr reste forte, et il y a un risque de SAV sur le moteur. |
| **Intercom moto (duo)** | Cardo Freecom Spirit Duo **172,16 €** chez Dafy ([Dafy](https://www.dafy-moto.com/intercom-freecom-spirit-duo-dafy-cardo.html)) ; une offre Cardo Spirit Duo à **95,65 €** sur Kaufland, à vérifier ([Kaufland](https://www.kaufland.fr/product/418625101/)) | ~90 € | 35–94 € | 39 € / 19 € | ❌ **Parapluie trop bas.** Un duo de marque à 96–172 € interdit un générique à 140 €. |
| **Dashcam avant + arrière** | 70mai A500s + RC06 **109,90 €**, A510 + RC06 119,95 € ; Viofo A129 Duo ≈ 159 € ([Powerplanet](https://www.powerplanetonline.com/fr/70mai-kit-dash-cam-a510-camera-arriere-70mai-rc06), [Kaufland](https://www.kaufland.fr/product/462962304/)) | ~90 € | 42–90 € | 39 € / 19 € | ❌ **Parapluie trop bas.** Des marques connues vendent le kit complet à ~110 €. |
| **Jumelles 10x42** | Marque d'entrée : **inconnu** (pas relevé). Générique au détail ≈ $105–120 (TOP100 §3) | ~110 € | 31–44 € | 41 € / 10 € | 🟠 Tendu, avec des enseignes fortes. **Rétrogradé.** |

Sur l'intercom, la dashcam et les jumelles, la cause est la même : le produit générique se heurte à une marque connue vendue à peine plus cher que lui.

## 4. Saturation et intention de recherche (longues traînes Semrush déjà achetées)

| Produit | Part des recherches avec une marque ou une enseigne | Recherches sans intention d'achat | Lecture |
|---|---|---|---|
| Détecteur de métaux | 15 % (Decathlon, Garrett, Amazon, Leroy Merlin) | **10 % de « location »** | Des acheteurs sensibles au prix (Decathlon, Leroy Merlin). Niches à cibler : « enfant » (590/mois), « or » (1 000/mois). Il faudra exclure « location » dans Google Ads. |
| Intercom moto | 15 % (Sena, Cardo, JBL) | 0 % | Les comparatifs (« meilleur », « comparatif ») mènent vers les marques. |
| Dashcam | **23 %** (Norauto, Garmin, 70mai, Viofo, Vantrue, Osmo…) | 9 % (installation) | Marché le plus orienté marques des trois mesurés. |
| Extracteur, jumelles | non mesuré (pas de longue traîne achetée) | — | — |

## 5. Classement après concurrence

> **Correction du 17/12 (D-15).** La colonne « parapluie de prix » ci-dessous compare la **marque** au coût livré du générique. Ce n'est pas le bon comparateur : un générique se vend au prix des autres génériques déjà en ligne. Relevé web :
> - détecteurs génériques vendus 55–65 € en France ;
> - extracteurs génériques vendus 60–110 € (Amzchef, Fretta, Kotezu, Kenwood).
>
> Le point 1 « ce qui peut renverser » est donc en partie réalisé. Les deux produits passent de GO à **CONDITIONNEL** (`PRODUITS_VERDICT.md` §0). L'ordre relatif (détecteur, extracteur) reste valable, pas le verdict.


| Rang | Produit | Concurrence | Parapluie de prix | Points à surveiller |
|---|---|---|---|---|
| **1** | **Détecteur de métaux** | 🟢 faible | ✅ large (~250 € de marque vs ~23–48 € livré) | Des acheteurs passionnés qui connaissent les marques. Usage encadré (Code du patrimoine L542-1). Il faut un générique **crédible** (avis, garantie, notice FR) et viser débutants, enfants et plage. |
| **2** | **Extracteur de jus** | 🟠 un leader fort (mathon.fr) | ✅ large (~299 € vs 33–88 €) | SAV moteur, colis de 5–7 kg, MOQ usine à contourner (stock UE). |
| 3 | Jumelles | 🔴 forte | 🟠 tendu | — |
| 4 | Dashcam | 🟠 | ❌ | Marques à ~110 €. |
| 5 | Intercom moto | 🔴 très forte | ❌ | Dafy et Motoblouz, Cardo duo à 96–172 €. |

Confiance : **moyenne**. Trois choses peuvent renverser ce classement :
1. **Ton relevé Shopping.** Si plus de la moitié des 20 premières offres « détecteur de métaux » sont des génériques à moins de 100 €, le marché est déjà saturé par des dropshippers et des vendeurs Amazon, et le rang 1 tombe.
2. **Le prix d'entrée des marques de jumelles,** que je n'ai pas relevé.
3. **Brandsearch après le 26/12,** pour voir le volume de pubs Meta/TikTok sur les détecteurs génériques. C'est un indicateur de saturation par les dropshippers.

## 6. Ce qui manque encore (et comment l'obtenir)

| Donnée | Statut | Comment l'obtenir |
|---|---|---|
| Nombre d'offres **génériques** dans le top 20 Shopping | inconnu | Relevé de David : écrire « générique » dans la colonne `marque` de `data/releve_shopping.csv` |
| Annonces Shopping de mathon.fr, Dafy, Motoblouz sur nos mots-clés | Semrush `no_data` | Relevé manuel |
| Pubs Meta/TikTok des concurrents (saturation par les dropshippers) | Brandsearch épuisé | Après le ~26/12 : `discover_meta_ads` sur « détecteur de métaux » et « extracteur de jus » |
| Avis clients des génériques concurrents | inconnu | Relevé Shopping : colonnes `note_avis` et `nb_avis` |

## Observation de David – Google Shopping mobile, requête « détecteur de métaux » (capture du 2026-12-20)
- Annonces Shopping visibles :
  - Nokta Legend Propack 699 € (La Boutique du Fouilleur, livraison gratuite, 162 avis, note boutique 4,7/5) ;
  - Minelab Equinox 700 + pinpointer 749 € (Detecteurs.fr, livraison gratuite, cadeau offert, 6 avis).
- Annonce texte : Maison de la Détection, « Haut de gamme : XP, Minelab, Nokta, Garrett, Quest ».
- Conclusion : en tête des résultats, les spécialistes vendent **des marques en packs à 600–750 €**, pas du générique chinois. Le générique chinois se trouve sur les marketplaces (Cdiscount, Amazon, Shein) à 55–65 € (D-15).
- Conséquence : le pack à 109 € sera affiché à côté de packs à 700 €, avec beaucoup d'avis. L'écart de prix attire le débutant ; l'absence d'avis le freine.

## Relevé Shopping complet (vidéo de David, 2026-12-20, requête « détecteur de métaux », mobile)
Environ 38 offres sponsorisées lues image par image. Le nom du vendeur est parfois tronqué ; les prix sont lus sur les captures.
- **Moins de 110 € (3)** : Gatphy 27,99 € (Amazon) · National Geographic 39,99 € (Amazon) · VEVOR 69,26 € (vevor.fr, 413 avis ; visuel avec pelle et casque).
- **110–200 € (5)** : Minelab X-Terra Voyager 149 € (Maison de la Détection) · Nokta FindX 169 € (Le Fouilleur) · VEVOR 182,31 € (vevor.fr, 302 avis) · Nokta FindX PRO PACK 198 € (Le Fouilleur, 258 avis).
- **200–450 €** : Vanquish 360 225 € et en pack 264–299 €, Nokta FindX PRO 299 €, Simplex LT + pinpointer 329 €, Simplex Ultra 356 € et 418 €, Nokta Score + pinpointer 418 €, X-Terra Elite 433 €.
- **450 € et plus** : Legend 599–979 €, Equinox 700 748–749 €, Impact PRO 799 €, Equinox 900 968 €, XP Deus 2 1 295 €, GoldMonster 1 299 €, Manticore 1 679 €, Magnetar 9000 5 200 €.
- **Vendeurs** : La Boutique du Fouilleur ≈ 2/3 des annonces ; Maison de la Détection, Detecteurs.fr, VEVOR, Amazon.

**Lecture :**
- À 109 €, le pack Signal Terre se trouve entre les génériques (VEVOR 69 € avec 413 avis) et les premières marques (X-Terra Voyager 149 €, FindX 169 €, FindX PRO PACK 198 € avec 258 avis).
- La place est étroite :
  - le générique VEVOR coûte 40 € de moins ;
  - pour 40 à 90 € de plus, l'acheteur a une marque avec des centaines d'avis.
- La correction de mon affirmation précédente (« personne n'occupe cette place ») est nécessaire : la place à 150–200 € est occupée par des marques.
- Différenciation restante : pinpointer inclus, guide, conseil.
- Option à étudier : Nokta FindX via le programme revendeur (la marque est déjà vendue 169–198 €).
