# Pepito argent

Application de budget personnel en français, dans un seul fichier `index.html`, sans installation.

- Quatre questions : revenus, charges fixes, quotidien, objectif d'épargne.
- Le montant encore disponible ce mois-ci, par jour, avec un carnet de dépenses.
- Le solde du compte, saisi à la main, qui baisse avec les dépenses notées et l'épargne mise de côté.
- Un deuxième solde, une fois retirées les dépenses fixes du mois pas encore prélevées.
- Un curseur d'épargne, la date d'atteinte de l'objectif et des conseils chiffrés.

## Utilisation

Ouvre `index.html` dans un navigateur.

## Données

Aucune donnée personnelle n'est dans ce dépôt. Ouverte dans Claude, l'application enregistre les réponses dans l'espace privé de la personne. Ailleurs, elle les garde dans le navigateur (`localStorage`), sur cet appareil seulement.

## Appli Android

`android/` emballe `index.html` dans une appli (`info.pepito.argent`), distribuée par le [Pépito Store](https://0xilos.github.io/pepito-store/).

Pour sortir une nouvelle version : augmente `versionCode` et `versionName` dans `android/AndroidManifest.xml`, ajoute une ligne dans `CHANGELOG.md`, puis pousse sur `main`. GitHub compile, signe et publie la Release.

Il faut les secrets `KEYSTORE_B64` et `KEYPASS` (la même clé que Pépito Muscu) dans Settings → Secrets and variables → Actions.
