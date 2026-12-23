# Google Merchant Center : quoi faire, dans l'ordre

Ne pas envoyer la boutique à Google avant la fin de la partie 1. Une suspension pour « présentation trompeuse » tombe sans avertissement ([règle Google](https://support.google.com/merchants/answer/6150127?hl=en)).

## 1. Avant de créer le compte

| À faire | Qui | État au 23/12/2026 |
|---|---|---|
| SIRET | David | manque |
| Nom, adresse, e-mail, téléphone dans les pages légales et la page Contact | David donne, Claude remplit | manque |
| Domaine (grandeaiguille.fr) relié à Shopify | David | manque ; nom à vérifier à l'INPI avant |
| Paiements activés | David | à vérifier |
| Langue principale de la boutique en français | David | encore en anglais dans Shopify |
| Vraies photos des horloges envoyées à Google | agent | manque |
| Diamètre et matière de chaque horloge envoyée | agent | 4 fiches complètes sur 22 |
| Délai de livraison confirmé | agent | manque ; si ce n'est pas 7 à 10 jours, changer le site ET le réglage de livraison du marché France |
| Code-barres (GTIN) : l'usine en a-t-elle un ? | agent | inconnu |
| Produits et pages « fontaine » retirés, thème Grande Aiguille en ligne | Claude, après accord de David | en attente |

Fiches complètes (taille et matière lues dans l'annonce) : La Marguerite, Le Grand Mécanisme, La Manufacture, L'Entrepôt. Ce sont les premières à envoyer. L'Orbite, La Planche et La Romaine claire suivront si l'agent confirme 50, 60 et 80 cm.

Fait côté boutique : catégorie Google des 22 fiches (catégorie standard de Shopify), images IA étiquetées, pages Livraison, Retours et Contact, livraison au paiement alignée sur le site (Standard offerte dès 60 €, 7 à 10 jours ; Express désactivée).

## 2. Créer le compte (David, 15 minutes environ)

1. Shopify > Applications > installer « Google & YouTube » (gratuite).
2. Se connecter avec le compte Google de la boutique, puis créer le compte Merchant Center.
3. Pays : France. Langue : français. Devise : euro.
4. Livraison : gratuite, avec exactement le même délai que sur le site.
5. Retours : 14 jours, renvoi à la charge du client.
6. Rendre disponibles sur ce canal uniquement les fiches complètes avec vraie photo.
7. Activer les fiches gratuites. Ne lancer aucune campagne payante à cette étape.

## 3. Règles à respecter dans les fiches

- **Marque** : Google accepte le nom de la boutique pour un produit sans marque vendu en marque propre ; ses pages ne disent pas toutes la même chose ([marque](https://support.google.com/merchants/answer/6324351?hl=en)). Si l'usine a une marque, c'est la sienne qu'il faut mettre.
- **Code-barres** : ne déclarer « pas d'identifiant » qu'après la réponse de l'agent ([règle](https://support.google.com/merchants/answer/6324478?hl=en)).
- **Image principale** : elle doit montrer fidèlement le produit ([image](https://support.google.com/merchants/answer/6324350?hl=en)). Une vraie photo sur fond clair.
- **Images IA** : seulement en images secondaires, avec l'étiquette demandée par Google ([règle](https://support.google.com/merchants/answer/14572008)). Fait sur les 66 images produit ; pour toute nouvelle image : `python media/etiqueter-ia.py image.jpg`.
- **Prix et délai** identiques sur le site, dans Merchant Center et au paiement.

## 4. Vérifier que ça marche

- Merchant Center > Produits : statut « Approuvé ». Compter quelques jours d'examen.
- Une fiche refusée : lire le motif, corriger, puis demander un seul nouvel examen.
- Google Search Console : ajouter le domaine, envoyer `/sitemap.xml`, puis regarder chaque semaine les recherches qui affichent le site.

## Limite
Les pages d'aide de Google ont été lues par extraits de recherche, pas en entier. À relire au moment de créer le compte.
