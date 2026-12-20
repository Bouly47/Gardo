# Gardo — version autonome

*Gardez tout. Retrouvez tout.*

Application web installable (Android, iPhone, iPad, tablettes, ordinateurs).
Elle vous permet de **savoir en tout temps où sont vos équipements et votre matériel** : chaque fiche indique son emplacement (maison, garage, pièce, étagère…), facile à mettre à jour quand vous déplacez quelque chose.
Elle garde aussi **la date de fin de garantie et le fournisseur de service** : vous voyez si l'appareil est encore couvert, avec l'entreprise, téléphone, adresse, personne-ressource et numéro de contrat. Quand un appareil brise, vous savez tout de suite qui appeler.
Et pour la sécurité, Gardo offre **le chiffrement avec votre propre mot de passe** : vos fiches et vos photos sont chiffrées sur l'appareil avant l'envoi, et deviennent illisibles dans Drive, même pour Google (voir *Chiffrement* plus bas).
Chaque personne se connecte avec **son compte Google** : ses fiches et ses photos sont enregistrées dans **son propre Google Drive**, dans un dossier « Gardo ». Aucun serveur à payer, aucune IA.

Contenu du dossier :

| Fichier | Rôle |
|---|---|
| `index.html` | L'application |
| `videos/` | Vidéos de présentation (français, anglais, espagnol), ouvertes par l'installateur après le choix de la langue |
| `config.js` | **Le seul fichier à modifier** : votre identifiant Google (étape 2) |
| `confidentialite.html` | Politique de confidentialité (à compléter : nom, courriel, date) |
| `simulation/` | Simulation pas à pas de l'installation (3 langues) |
| `guide.html` | Ce guide, en français, en anglais et en espagnol (s'ouvre depuis les réglages de l'application) |
| `manifest.webmanifest`, `sw.js`, `icons/` | Rendent l'application installable et utilisable sans réseau |

---

> **Voir avant d'installer** : ouvrez `simulation/index.html` (ou, dans l'application, engrenage → *Voir la simulation d'installation*). Elle montre toute l'installation pas à pas, en français, en anglais et en espagnol.


## Chiffrement (optionnel)

Dans l'engrenage ⚙ → **Chiffrement** → *Activer le chiffrement*, chaque personne peut protéger son inventaire avec **son propre mot de passe** (8 caractères ou plus).

- Les fiches et les photos sont chiffrées **sur l'appareil**, avant l'envoi (AES-256). Dans Google Drive, elles sont illisibles, même pour Google. Les anciennes versions non chiffrées sont effacées de Drive.
- Les autres appareils demandent le mot de passe une fois (case « Se souvenir du mot de passe sur cet appareil »).
- *Changer le mot de passe* et *Désactiver le chiffrement* demandent le mot de passe actuel.
- **Important : si le mot de passe est oublié, personne ne peut récupérer les données**, pas même le créateur de l'application. L'application le rappelle avant l'activation.
- Disponible avec Google Drive (pas en mode « seulement sur cet appareil »).

## Étape 1 — Mettre l'application en ligne (gratuit, 5 minutes)

L'application doit être sur une adresse **https**. Le plus simple : **Netlify**.

1. Sur un ordinateur, décompressez le fichier zip.
2. Créez un compte gratuit sur **netlify.com** (sans compte, un site déposé est effacé au bout d'une heure).
3. Allez sur **app.netlify.com/drop** et glissez-déposez le dossier `inventaire` dans la zone.
4. Netlify vous donne une adresse du genre `https://nom-au-hasard.netlify.app`.
   Dans *Project configuration → Change project name*, choisissez un nom, par exemple `https://mon-inventaire.netlify.app`.
5. **Notez cette adresse** : vous en avez besoin à l'étape 2.

> Pour mettre à jour l'application plus tard : dans Netlify, ouvrez le projet, onglet *Deploys*, et glissez-déposez le dossier modifié.

## Étape 2 — Créer l'identifiant Google (gratuit, 15 minutes)

Cet identifiant permet à l'application de demander l'accès au Google Drive de chaque utilisateur.

1. Allez sur **console.cloud.google.com** et connectez-vous avec votre compte Google.
2. En haut, **créez un projet** : nom « Gardo ».
3. Menu ☰ → **APIs et services → Bibliothèque** → cherchez **Google Drive API** → **Activer**.
4. Menu ☰ → **Google Auth Platform** (ou *APIs et services → Écran de consentement OAuth*) → **Commencer** :
   - **Nom de l'application** : « Gardo » (n'utilisez pas « Google » ni « Drive » dans le nom).
   - **Adresse e-mail d'assistance** : votre courriel.
   - **Audience** : **Externe**.
   - **Coordonnées** : votre courriel. Acceptez les conditions, puis **Créer**.
5. **Branding** (Image de marque) : ajoutez
   - Page d'accueil : `https://mon-inventaire.netlify.app`
   - Politique de confidentialité : `https://mon-inventaire.netlify.app/confidentialite.html`
6. **Accès aux données** → **Ajouter ou supprimer des champs d'application**, cochez :
   - `.../auth/drive.file` (Voir, modifier, créer et supprimer uniquement les fichiers Google Drive que vous utilisez avec cette application)
   - `openid` et `.../auth/userinfo.email`
   Enregistrez.
7. **Clients** → **Créer un client** :
   - Type d'application : **Application Web**
   - Nom : « Inventaire web »
   - **Origines JavaScript autorisées** → Ajouter : `https://mon-inventaire.netlify.app` (exactement votre adresse, sans `/` à la fin)
   - **Créer**. Copiez l'**ID client** (il se termine par `.apps.googleusercontent.com`).
8. Ouvrez `config.js` avec un éditeur de texte (Bloc-notes, TextEdit) et remplacez `VOTRE_ID_CLIENT.apps.googleusercontent.com` par votre ID client. Enregistrez.
9. Redéposez le dossier sur Netlify (voir la note de l'étape 1).

## Étape 3 — Qui peut se connecter ?

Au départ, l'application est en mode **Test** : seuls les comptes que vous ajoutez peuvent se connecter.

- **Pour vous et quelques proches** : Google Auth Platform → **Audience** → **Utilisateurs de test** → ajoutez les adresses Gmail (jusqu'à 100).
- **Pour tout le monde** : Audience → **Publier l'application**. Comme l'application n'utilise que des autorisations « non sensibles » (`drive.file`, courriel), Google ne demande qu'une vérification de base. Tant qu'elle n'est pas vérifiée, Google peut afficher un avertissement « application non validée » ; les utilisateurs peuvent continuer avec *Paramètres avancés → Accéder à…*. Pour retirer cet avertissement, demandez la vérification dans *Centre de validation*.

> Conseil : pour la vérification, Google préfère un nom de domaine à vous (par exemple `mon-inventaire.ca`, environ 15–25 $/an) plutôt qu'une adresse `netlify.app`. Netlify permet de brancher votre domaine.

## Étape 4 — Installer sur les appareils

Sur un **téléphone ou une tablette**, une bannière « Installer l'application » apparaît **automatiquement** à la première ouverture : sur Android, touchez **Installer** ; sur iPhone et iPad, elle montre les deux touchers à faire (Partager → *Sur l'écran d'accueil*). « Plus tard » la cache pendant 7 jours. Sinon :

Sur le téléphone, la tablette ou l'ordinateur ouvert sans installateur, la présentation de la première ouverture lance la **vidéo de présentation** juste après le choix de la langue (une seule fois ; à revoir dans l'engrenage → *Vidéo de présentation*). Si l'installateur l'a déjà montrée, elle n'est pas répétée.


- **Android (téléphone ou tablette)** : ouvrez l'adresse dans **Chrome** → menu ⋮ → **Installer l'application** (ou *Ajouter à l'écran d'accueil*). L'engrenage de l'application propose aussi « Installer l'application sur cet appareil ».
- **iPhone / iPad** : ouvrez l'adresse dans **Safari** → bouton Partager → **Sur l'écran d'accueil**.
- **Ordinateur** : Chrome ou Edge → icône d'installation dans la barre d'adresse.

À chaque ouverture, touchez **« Continuer avec … »** : Google confirme le compte en une seconde (la session Google dure environ une heure ; si elle expire, le bandeau en haut devient rouge, touchez-le pour vous reconnecter — rien n'est perdu).

## Raccourci sur le bureau (ordinateur)

Les fichiers d'installation demandent d'abord la **langue** (1 = Français, 2 = English, 3 = Español). Aussitôt, la **vidéo de présentation** de Gardo s'ouvre dans cette langue (dossier `videos`, ou depuis l'adresse de l'application si le fichier a été téléchargé seul). Le raccourci ouvre ensuite l'application dans cette langue. À la **première ouverture**, une présentation du produit s'affiche : choix de la langue et du pays, avantages de Google Drive (photo prise au téléphone, détails complétés sur l'ordinateur, sauvegarde), possibilité de rester en local, et tour des fonctions. Elle peut être revue à tout moment : engrenage → *Présentation de l'application*.

**Le plus simple pour vos utilisateurs** : dans l'application, ouvrez l'engrenage → **Créer un raccourci sur le bureau**.
- **Windows** : un fichier `Installer-Gardo.cmd` est téléchargé, avec l'adresse de l'application déjà dedans. Double-cliquez dessus : le raccourci « Gardo » (avec l'icône) apparaît sur le bureau et dans le menu Démarrer. Si Windows affiche « Windows a protégé votre ordinateur », cliquez sur *Informations complémentaires → Exécuter quand même*.
- **Mac** : l'application explique comment faire avec Safari (*Fichier → Ajouter au Dock*) ou Chrome.

**Fichiers d'installation fournis** (dossier `installation/`, à distribuer vous-même si vous préférez) :

| Fichier | Rôle |
|---|---|
| `adresse.txt` | Écrivez-y l'adresse de votre application (étape 1), par exemple `https://mon-inventaire.netlify.app` |
| `Installer-Windows.cmd` | Crée le raccourci sur le bureau et dans le menu Démarrer (Chrome ou Edge, dans sa propre fenêtre) |
| `Desinstaller-Windows.cmd` | Supprime les raccourcis (les données ne sont pas touchées) |
| `Installer-Mac.command` | Crée « Gardo.app » sur le bureau du Mac (la première fois : clic droit → *Ouvrir*) |

Les fichiers d'installation doivent rester dans le même dossier que `adresse.txt` et les icônes. S'ils ne trouvent pas l'adresse, ils la demandent.

## Comment les données sont rangées dans Google Drive

```
Mon Drive
└── Gardo
    ├── inventaire.json      ← toutes les fiches, catégories, emplacements, réglages
    └── Photos
        ├── photo-2026-….jpg  ← photos d'équipement, factures, étiquettes
        └── …
```

- L'application ne voit **que** ces fichiers (autorisation `drive.file`).
- Le même compte sur plusieurs appareils voit le même inventaire. Si deux appareils enregistrent en même temps, les changements sont fusionnés (la modification la plus récente de chaque fiche gagne).
- Une copie est gardée sur l'appareil : l'inventaire s'affiche même sans réseau, et les changements sont envoyés au retour de la connexion. Les **nouvelles photos** demandent une connexion.
- **Mode appareil** (« Utiliser seulement sur cet appareil ») : tout reste dans l'application, sur l'appareil, photos comprises, sans compte Google. Le choix est mémorisé. Pour sauvegarder plus tard, ouvrez l'engrenage → **Se connecter à Google Drive** : les fiches et les photos y sont transférées automatiquement.
  ⚠️ En mode appareil, si vous désinstallez l'application ou effacez les données du navigateur, l'inventaire est perdu. Faites régulièrement un export Excel, ou passez à Google Drive.

## Publier dans Google Play (facultatif)

1. Avec l'application en ligne, allez sur **pwabuilder.com**, entrez votre adresse, puis **Package for stores → Android**. Vous obtenez un paquet prêt pour Google Play.
2. Compte développeur Google Play : 25 $ US, une seule fois.
3. Dans Google Cloud, ajoutez l'adresse et les empreintes demandées par PWABuilder si nécessaire (le guide de PWABuilder les indique).

L'App Store d'Apple demande un abonnement de 99 $ US par an et un Mac ; sur iPhone, l'installation depuis Safari (étape 4) fonctionne sans cela.

## En cas de problème

| Message | Solution |
|---|---|
| « L'application n'est pas encore configurée » | L'ID client n'est pas dans `config.js`, ou le dossier n'a pas été redéposé sur Netlify. |
| Erreur Google `origin_mismatch` | L'adresse dans *Origines JavaScript autorisées* ne correspond pas exactement à l'adresse du site. |
| Erreur Google `access_denied` / « accès bloqué » | Le compte n'est pas dans les utilisateurs de test, ou l'application n'est pas publiée. |
| La fenêtre Google ne s'ouvre pas | Autorisez les fenêtres pop-up pour le site. |
| La caméra ouvre les fichiers | Voir « Aide : prendre des photos sur une tablette » dans l'application (autorisation Appareil photo de Chrome). |
