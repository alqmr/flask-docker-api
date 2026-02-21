# Flask Docker API

## Description

Une API Flask conteneurisée avec deux routes : `/` qui affiche un message de bienvenue et `/health` qui retourne un statut OK.

## Build

Pour build le conteneur il faut éxecuter la commande suivante :
```
docker build -t flask:v1.0 .
```

## Lancement

Pour lancer le conteneur :

```
docker run -d -p 5000:5000 flask:v1.0 
```

## Routes
| Route | Méthode | Réponse |
|-------|---------|---------|
| `/` | GET | Bienvenue sur mon API |
| `/health` | GET | OK |

## Optimisations
- Image `python:3.12-alpine` pour réduire la taille de l'image
- Copie du `requirements.txt` avant le code source pour préserver le cache des dépendances
- `--no-cache-dir` sur pip pour ne pas stocker le cache dans l'image
