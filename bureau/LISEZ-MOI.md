# Gardo pour ordinateur

*Gardez tout. Retrouvez tout.*

Le programme Gardo pour Windows, Mac et Linux. Créé par **Nordily** (Alain Boily).

Un double-clic ouvre Gardo dans sa propre fenêtre, avec Chrome ou Edge (sinon, dans le
navigateur par défaut). Le programme se ferme tout seul quand la fenêtre est fermée.
Les téléphones et les tablettes gardent l'application web, installée depuis le navigateur.

## Télécharger

Dans la page **Releases** du dépôt, choisissez le fichier de votre ordinateur :

| Système | Fichier |
|---|---|
| Windows | `Gardo-Windows.exe` |
| Mac récent (puce Apple) | `Gardo-Mac-Apple-Silicon.zip` |
| Mac Intel | `Gardo-Mac-Intel.zip` |
| Linux | `Gardo-Linux.tar.gz` |

- **Windows :** mettez `Gardo-Windows.exe` sur le Bureau et double-cliquez dessus. Si Windows
  affiche un avertissement, cliquez sur « Informations complémentaires », puis « Exécuter quand même ».
  C'est normal, car le programme n'est pas signé.
- **Mac :** ouvrez le .zip et glissez Gardo dans Applications. La première fois, faites un clic
  droit sur Gardo, puis « Ouvrir ».
- **Linux :** décompressez, puis lancez `Gardo`. Il s'ajoute au menu des applications.

## Une chose à faire dans Google Cloud

Dans **Google Cloud → API et services → Identifiants**, ouvrez votre ID client OAuth et ajoutez
dans *Origines JavaScript autorisées* :

```
http://localhost:47830
```

Sans elle, « Continuer avec Google » ne marche pas dans le programme. Le mode
« seulement sur cet appareil » marche quand même.

## Comment il est fabriqué

- `gardo_bureau.py` : le programme (Python, aucun paquet à installer). Il sert les fichiers du
  dossier `app` à l'adresse `http://localhost:47830` et ouvre la fenêtre.
- `gardo.spec` : la recette PyInstaller. Les fichiers de `app` sont mis à l'intérieur du programme.
- `../.github/workflows/gardo-bureau.yml` : GitHub fabrique et essaie les quatre versions, puis les
  met dans Releases, chaque fois que `app` ou `bureau` change.
- Pour une nouvelle version du programme, changez `VERSION` en haut de `gardo_bureau.py`.

Essayer sans fabriquer : `python bureau/gardo_bureau.py`
Essais : `python -m unittest discover -s bureau/tests -v`
