# Sillon

Bingo musical multijoueur dans le navigateur : https://thibowl.github.io/tlancemot.github.io/sillon/

`index.html` est généré : modifier les fichiers de `src/`, jamais lui.

## Publier une version

1. Modifier `src/`, puis `VERSION` et `CHANGELOG.md` (une section `## X.Y.Z - date`).
2. `cd src && npm ci && npm run build`
3. Valider et pousser sur `main` : GitHub Pages met le jeu en ligne.
4. `git tag -a sillon-vX.Y.Z -m "Sillon X.Y.Z" && git push origin sillon-vX.Y.Z`

Le tag lance `.github/workflows/sillon-release.yml`, qui vérifie la version et le build, puis crée la release avec le fichier jouable.

## Revenir en arrière

`git checkout sillon-vX.Y.Z -- sillon`, puis publier le résultat comme une nouvelle version corrective.
