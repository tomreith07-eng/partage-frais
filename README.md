# Partage de frais

Après une sortie, une personne a payé les courses, une autre le trajet et une troisième les boissons. Comment rembourser les avances sans perdre un centime ? Ce projet calcule la part de chacun et indique les virements à effectuer.

## Exécuter le programme

Il faut Python 3.9 ou plus récent. La bibliothèque standard suffit. Extraire le ZIP le cas échéant, puis ouvrir un terminal dans le dossier contenant ce README.

```sh
python3 src/main.py
python3 src/main.py Alice=48,50 Bilal=19,90 Chloé=10
python3 src/main.py "Anne Marie=12.50" Jules=0
```

Sous Windows, remplacer `python3` par `py -3` ou `python`. Sans argument, le programme joue le premier exemple. Un nom composé doit être placé avec son montant entre guillemets.

| Personne | Avance | Part finale | Solde avant remboursement |
| --- | ---: | ---: | ---: |
| Alice | 48,50 € | 26,14 € | +22,36 € |
| Bilal | 19,90 € | 26,13 € | −6,23 € |
| Chloé | 10,00 € | 26,13 € | −16,13 € |

Bilal verse 6,23 € à Alice et Chloé lui verse 16,13 €. La somme des parts vaut exactement 78,40 €.

## Fonctionnement

1. Chaque personne donne le montant total qu'elle a déjà avancé, y compris 0. Le programme convertit les montants en centimes entiers.
2. La division entière fournit la part de base. Les premiers participants dans l'ordre de saisie paient chacun un centime supplémentaire jusqu'à épuisement du reste.
3. Le solde est l'avance moins la part. Une personne dont le solde est positif reçoit de l'argent. Un solde négatif indique un montant à rembourser.
4. Chaque virement règle au moins un solde. Le programme s'arrête lorsque tout le monde est à zéro.

Le partage est égal à un centime près, sans pondération ni conversion de devise. Les montants ne sont ni stockés ni envoyés. Le programme propose un règlement valide, sans garantie du nombre minimal de virements.

## Fichiers et technologies

- `src/partage.py` convertit les euros et répartit les centimes.
- `src/soldes.py` calcule le bilan et les virements.
- `src/main.py` contrôle la saisie et affiche les résultats.
- `src/parts.algo` et `src/bilan.algo` décrivent les calculs en langage AlgoBox.
- `tests/test_partage.py` contient les tests automatiques avec unittest.
- Git conserve les étapes de développement. La version de remise porte le tag `v1.0.0`.

### Utiliser les fichiers AlgoBox

Les fichiers `.algo` sont des sources texte UTF-8. Ouvrir le fichier voulu dans un éditeur de texte, copier son contenu entier dans le **mode éditeur texte** d'AlgoBox, puis lancer **Tester l'algorithme**. Les montants sont en **centimes** et les personnes sont repérées par leur numéro.

- Pour `parts.algo`, saisir le total `7840`, puis l'effectif `3`. On obtient 2614, 2613 et 2613.
- Pour `bilan.algo`, saisir successivement `3`, `4850`, `1990`, `1000`. La personne 2 verse 623 centimes à la personne 1, puis la personne 3 lui verse 1613 centimes.

## Contrôler le projet

```sh
python3 -m unittest discover -s tests -v
git log --oneline
```

La commande de test fonctionne aussi avec le ZIP. Pour consulter les commits, utiliser un clone Git. Les douze tests vérifient entre autres 9 324 répartitions de petits montants. Ils contrôlent la conservation du total, l'écart maximal d'un centime et l'annulation des soldes après les virements.

La version Python accepte 2 à 100 noms distincts. Chaque avance doit être comprise entre 0 et 9 999 999,99 € avec deux décimales au maximum. Regrouper les dépenses d'une même personne avant la saisie.
