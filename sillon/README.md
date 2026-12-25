# Sillon

Bingo musical multijoueur dans le navigateur : https://thibowl.github.io/tlancemot.github.io/sillon/

`index.html` est généré : modifier les fichiers de `src/`, jamais lui.

## Publier une version

1. Modifier `src/`, puis `VERSION` et `CHANGELOG.md` (une section `## X.Y.Z - date`).
2. `cd src && npm ci && npm run build`
3. Valider et pousser sur `main`.

GitHub Pages met alors le jeu en ligne, et `.github/workflows/sillon-release.yml` vérifie le build, puis crée le tag `sillon-vX.Y.Z` et la release avec le fichier jouable. Si la version a déjà sa release, il ne fait rien.

## Revenir en arrière

`git checkout sillon-vX.Y.Z -- sillon`, puis publier le résultat comme une nouvelle version corrective.
