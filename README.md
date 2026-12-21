# Gardo — standalone version

*Keep it safe. Find it fast.*

An installable web app (Android, iPhone, iPad, tablets, computers).
It lets you **always know where your equipment and gear are**: each item shows its location (house, garage, room, shelf…), easy to update when you move something.
It also keeps **the warranty end date and the service provider**: you see whether it's still covered, with the company, phone, address, contact person and contract number. When something breaks, you know right away who to call.
And for security, Gardo offers **encryption with your own password**: your items and photos are encrypted on the device before upload and become unreadable in Drive, even for Google (see *Encryption* below).
Each person signs in with **their Google account**: their items and photos are saved in **their own Google Drive**, in a folder called “Gardo”. No server to pay for, no AI.

Folder contents:

| File | Purpose |
|---|---|
| `index.html` | The app |
| `videos/` | Intro videos (French, English, Spanish), opened by the installer after the language choice |
| `config.js` | **The only file to edit**: your Google ID (step 2) |
| `confidentialite.html` | Privacy policy (fill in: name, email, date) |
| `simulation/` | Step-by-step installation demo (3 languages) |
| `guide.html` | This guide, in French, English and Spanish (opened from the app's settings) |
| `manifest.webmanifest`, `sw.js`, `icons/` | Make the app installable and usable offline |

---

> **See it before installing**: open `simulation/index.html` (or, in the app, gear → *See the installation demo*). It shows the whole installation step by step, in French, English and Spanish.


## Encryption (optional)

In the gear ⚙ → **Encryption** → *Turn on encryption*, each person can protect their inventory with **their own password** (8 characters or more).

- Items and photos are encrypted **on the device** before upload (AES-256). In Google Drive they can't be read, not even by Google. Older unencrypted versions are deleted from Drive.
- Other devices ask for the password once (box “Remember the password on this device”).
- *Change password* and *Turn off encryption* ask for the current password.
- **Important: if the password is forgotten, no one can recover the data**, not even the app's maker. The app says so before turning it on.
- Available with Google Drive (not in “only on this device” mode).

## Step 1 — Put the app online (free, 5 minutes)

The app must be on an **https** address. The easiest option: **Netlify**.

1. On a computer, unzip the zip file.
2. Create a free account at **netlify.com** (without an account, a dropped site is deleted after one hour).
3. Go to **app.netlify.com/drop** and drag the `inventaire` folder into the drop zone.
4. Netlify gives you an address such as `https://random-name.netlify.app`.
   Under *Project configuration → Change project name*, pick a name, for example `https://my-inventory.netlify.app`.
5. **Write this address down**: you need it in step 2.

> To update the app later: in Netlify, open the project, *Deploys* tab, and drag in the updated folder.

## Step 2 — Create the Google ID (free, 15 minutes)

This ID lets the app ask each user for access to their Google Drive.

1. Go to **console.cloud.google.com** and sign in with your Google account.
2. At the top, **create a project** named “Inventory”.
3. Menu ☰ → **APIs & Services → Library** → search for **Google Drive API** → **Enable**.
4. Menu ☰ → **Google Auth Platform** (or *APIs & Services → OAuth consent screen*) → **Get started**:
   - **App name**: “Gardo” (don't use “Google” or “Drive” in the name).
   - **User support email**: your email.
   - **Audience**: **External**.
   - **Contact information**: your email. Accept the terms, then **Create**.
5. **Branding**: add
   - Home page: `https://my-inventory.netlify.app`
   - Privacy policy: `https://my-inventory.netlify.app/confidentialite.html`
6. **Data Access** → **Add or remove scopes**, check:
   - `.../auth/drive.file` (See, edit, create and delete only the specific Google Drive files you use with this app)
   - `openid` and `.../auth/userinfo.email`
   Save.
7. **Clients** → **Create client**:
   - Application type: **Web application**
   - Name: “Inventory web”
   - **Authorized JavaScript origins** → Add: `https://my-inventory.netlify.app` (exactly your address, no `/` at the end)
   - **Create**. Copy the **Client ID** (it ends with `.apps.googleusercontent.com`).
8. Open `config.js` in a text editor (Notepad, TextEdit) and replace `VOTRE_ID_CLIENT.apps.googleusercontent.com` with your Client ID. Save.
9. Drag the folder to Netlify again (see the note in step 1).

## Step 3 — Who can sign in?

At first the app is in **Testing** mode: only the accounts you add can sign in.

- **For you and a few people**: Google Auth Platform → **Audience** → **Test users** → add the Gmail addresses (up to 100).
- **For everyone**: Audience → **Publish app**. Since the app only uses “non-sensitive” permissions (`drive.file`, email), Google only asks for a basic verification. Until it is verified, Google may show an “unverified app” warning; users can continue through *Advanced → Go to…*. To remove the warning, request verification in the *Verification Center*.

> Tip: for verification, Google prefers a domain name you own (for example `my-inventory.com`, about $15–25/year) over a `netlify.app` address. Netlify lets you connect your own domain.

## Step 4 — Install on devices

On a **phone or tablet**, an “Install the app” banner appears **automatically** the first time it opens: on Android, tap **Install**; on iPhone and iPad, it shows the two taps to make (Share → *Add to Home Screen*). “Later” hides it for 7 days. Otherwise:

On a phone, a tablet or a computer opened without an installer, the first-opening tour plays the **intro video** right after the language choice (only once; watch it again from the gear → *Intro video*). If an installer already showed it, it isn't repeated.


- **Android (phone or tablet)**: open the address in **Chrome** → menu ⋮ → **Install app** (or *Add to Home screen*). The app's gear menu also offers “Install the app on this device”.
- **iPhone / iPad**: open the address in **Safari** → Share button → **Add to Home Screen**.
- **Computer**: Chrome or Edge → install icon in the address bar.

Each time you open it, tap **“Continue as …”**: Google confirms the account in a second (a Google session lasts about an hour; if it expires, the banner at the top turns red — tap it to sign in again, nothing is lost).

## Desktop shortcut (computer)

The installation files first ask for the **language** (1 = Français, 2 = English, 3 = Español). Right away, the Gardo **intro video** opens in that language (from the `videos` folder, or from the app's address if the file was downloaded on its own). The shortcut then opens the app in that language. The **first time** it opens, a product tour appears: language and country choice, Google Drive benefits (photo taken on the phone, details completed on the computer, backup), the option to stay local, and a tour of the features. It can be replayed anytime: gear → *App tour*.

**Easiest for your users**: in the app, open the gear → **Create a desktop shortcut**.
- **Windows**: an `Installer-Gardo.cmd` file is downloaded with the app's address already inside. Double-click it: the “Gardo” shortcut (with the icon) appears on the desktop and in the Start menu. If Windows shows “Windows protected your PC”, click *More info → Run anyway*.
- **Mac**: the app explains how to do it with Safari (*File → Add to Dock*) or Chrome.

**Installation files included** (`installation/` folder, to hand out yourself if you prefer):

| File | Purpose |
|---|---|
| `adresse.txt` | Write your app's address here (step 1), for example `https://my-inventory.netlify.app` |
| `Installer-Windows.cmd` | Creates the shortcut on the desktop and in the Start menu (Chrome or Edge, in its own window) |
| `Desinstaller-Windows.cmd` | Removes the shortcuts (data is not touched) |
| `Installer-Mac.command` | Creates “Gardo.app” on the Mac desktop (first time: right-click → *Open*) |

The installation files must stay in the same folder as `adresse.txt` and the icons. If they can't find the address, they ask for it.

## How data is stored in Google Drive

```
My Drive
└── Gardo
    ├── inventaire.json      ← all items, categories, locations, settings
    └── Photos
        ├── photo-2026-….jpg  ← item photos, receipts, labels
        └── …
```

- The app sees **only** these files (`drive.file` permission).
- The same account on several devices sees the same inventory. If two devices save at the same time, the changes are merged (the most recent change to each item wins).
- A copy is kept on the device: the inventory shows even without a network, and changes are sent when the connection comes back. **New photos** need a connection.
- **Device mode** (“Use on this device only”): everything stays in the app, on the device, photos included, with no Google account. The choice is remembered. To back up later, open the gear → **Sign in to Google Drive**: items and photos are moved there automatically.
  ⚠️ In device mode, uninstalling the app or clearing the browser's data deletes the inventory. Export to Excel regularly, or switch to Google Drive.

## Publishing on Google Play (optional)

1. With the app online, go to **pwabuilder.com**, enter your address, then **Package for stores → Android**. You get a package ready for Google Play.
2. Google Play developer account: US$25, one time.
3. In Google Cloud, add the address and fingerprints PWABuilder asks for if needed (PWABuilder's guide lists them).

Apple's App Store requires a US$99 yearly membership and a Mac; on iPhone, installing from Safari (step 4) works without it.

## Troubleshooting

| Message | Fix |
|---|---|
| “The app isn't set up yet” | The Client ID isn't in `config.js`, or the folder wasn't dropped on Netlify again. |
| Google error `origin_mismatch` | The address in *Authorized JavaScript origins* doesn't exactly match the site's address. |
| Google error `access_denied` / “access blocked” | The account isn't a test user, or the app isn't published. |
| The Google window doesn't open | Allow pop-ups for the site. |
| The camera opens files instead | See “Help: taking photos on a tablet” in the app (Chrome's Camera permission). |
