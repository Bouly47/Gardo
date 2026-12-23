#!/usr/bin/env python3
"""Gardo pour ordinateur : ouvre Gardo dans sa propre fenêtre, sous Windows, Mac et Linux.

Créé par Nordily (Alain Boily). © 2026 Nordily.

Le programme sert les fichiers de l'application (dossier « app ») sur cet ordinateur,
à l'adresse http://localhost:47830, puis les ouvre dans une fenêtre d'application
de Chrome ou d'Edge (ou du navigateur par défaut). Il s'arrête tout seul quand
la fenêtre de Gardo est fermée. Aucun paquet à installer.
"""
import json
import mimetypes
import os
import shutil
import ssl
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSION = "1.0.0"
PORT = int(os.environ.get("GARDO_PORT", "47830"))  # l'adresse http://localhost:47830 est autorisée dans Google Cloud
AUTONOME = bool(getattr(sys, "frozen", False))     # application fabriquée avec PyInstaller
ICI = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
APP = (ICI / "app") if (ICI / "app").is_dir() else ICI.parent / "app"
LEMON = "https://api.lemonsqueezy.com/v1/licenses/"
ACTIONS = ("activate", "validate", "deactivate")
CHAMPS = ("license_key", "instance_name", "instance_id")

# Ce petit script est ajouté aux pages de Gardo : il dit au programme que la fenêtre est ouverte.
PRESENCE_JS = (
    "<script>window.GARDO_BUREAU={version:'%s'};(function(){"
    "if(window.top!==window)return;"
    "var p=function(){try{fetch('/_gardo/ping',{method:'POST',keepalive:true}).catch(function(){})}catch(e){}};"
    "p();setInterval(p,10000);"
    "addEventListener('pagehide',function(){try{navigator.sendBeacon('/_gardo/bye')}catch(e){}});"
    "})();</script>" % VERSION
)

MESSAGES = {
    "deja": {"fr": "Gardo ne peut pas démarrer : le port %d est utilisé par un autre programme.\n\n"
                   "Fermez l'autre programme ou redémarrez l'ordinateur, puis relancez Gardo.",
             "en": "Gardo can't start: port %d is used by another program.\n\n"
                   "Close the other program or restart the computer, then open Gardo again.",
             "es": "Gardo no puede iniciarse: el puerto %d lo usa otro programa.\n\n"
                   "Cierre el otro programa o reinicie la computadora, y vuelva a abrir Gardo."},
    "manque": {"fr": "Les fichiers de Gardo sont introuvables. Téléchargez Gardo de nouveau.",
               "en": "Gardo's files can't be found. Download Gardo again.",
               "es": "No se encuentran los archivos de Gardo. Descargue Gardo de nuevo."},
    "erreur": {"fr": "Gardo s'est arrêté à cause d'une erreur. Copiez ce message :\n\n",
               "en": "Gardo stopped because of an error. Copy this message:\n\n",
               "es": "Gardo se detuvo por un error. Copie este mensaje:\n\n"},
}


def langue():
    """Langue de l'ordinateur : français, anglais ou espagnol."""
    noms = [os.environ.get(v, "") for v in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE")]
    if os.name == "nt":
        try:
            import ctypes
            import locale
            noms.insert(0, locale.windows_locale.get(ctypes.windll.kernel32.GetUserDefaultUILanguage(), ""))
        except Exception:
            pass
    if sys.platform == "darwin":
        try:
            r = subprocess.run(["defaults", "read", "-g", "AppleLanguages"], capture_output=True, text=True, timeout=3)
            noms.insert(0, r.stdout.replace("(", "").replace('"', "").split(",")[0].strip())
        except Exception:
            pass
    for n in noms:
        code = n.strip().lower()[:2]
        if code in ("fr", "en", "es"):
            return code
    return "fr"


def message(cle, *args):
    texte = MESSAGES[cle][langue()]
    return texte % args if args else texte


def signaler(texte):
    """Montre un message devant les autres fenêtres (aucun terminal n'est ouvert)."""
    print(texte, file=sys.stderr)
    if os.name == "nt":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, texte, "Gardo", 0x10 | 0x10000)
        return
    if sys.platform == "darwin":
        cmd = ["osascript", "-e", 'on run a\ndisplay alert "Gardo" message (item 1 of a)\nend run', texte]
    else:
        cmd = ["zenity", "--error", "--no-markup", "--title=Gardo", "--text=" + texte]
    if AUTONOME and shutil.which(cmd[0]):
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def preparer():
    """Une application lancée par double-clic n'a pas le même environnement qu'un terminal."""
    if AUTONOME and sys.platform.startswith("linux"):
        # Le navigateur doit utiliser les bibliothèques du système, pas celles de l'application.
        origine = os.environ.pop("LD_LIBRARY_PATH_ORIG", None)
        os.environ.pop("LD_LIBRARY_PATH", None)
        if origine:
            os.environ["LD_LIBRARY_PATH"] = origine


# ---------- Navigateur ----------

def navigateurs():
    """Chrome, Edge, Brave ou Chromium : ceux qui savent ouvrir une fenêtre d'application."""
    if os.name == "nt":
        bases = [os.environ.get(v) for v in ("LOCALAPPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)")]
        fins = [r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe",
                r"BraveSoftware\Brave-Browser\Application\brave.exe"]
        return [str(Path(b) / f) for f in fins for b in bases if b]
    if sys.platform == "darwin":
        apps = ["Google Chrome.app/Contents/MacOS/Google Chrome", "Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                "Brave Browser.app/Contents/MacOS/Brave Browser", "Chromium.app/Contents/MacOS/Chromium"]
        return [str(Path(d) / a) for a in apps for d in ("/Applications", str(Path.home() / "Applications"))]
    noms = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge",
            "microsoft-edge-stable", "brave-browser"]
    return [p for p in (shutil.which(n) for n in noms) if p]


def commande_fenetre(nav, url):
    cmd = [nav, "--app=" + url, "--window-size=1240,880"]
    if sys.platform.startswith("linux"):
        cmd.append("--class=Gardo")
    return cmd


def ouvrir_fenetre(url):
    """Ouvre Gardo dans sa propre fenêtre ; sinon, dans un onglet du navigateur par défaut."""
    for nav in navigateurs():
        if Path(nav).is_file():
            try:
                subprocess.Popen(commande_fenetre(nav, url), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                                 close_fds=True)
                return nav
            except OSError:
                continue
    webbrowser.open(url)
    return "défaut"


# ---------- Présence : le programme s'arrête quand la fenêtre est fermée ----------

class Presence:
    DEMARRAGE = 180      # secondes pour que la fenêtre s'ouvre la première fois
    SILENCE = 40         # sans nouvelles de la fenêtre (elle signale sa présence toutes les 10 secondes)
    APRES_FERMETURE = 8  # après la fermeture, au cas où la page se recharge

    def __init__(self):
        self.verrou = threading.Lock()
        self.debut = time.monotonic()
        self.dernier = None
        self.fin = None

    def ping(self):
        with self.verrou:
            self.dernier = time.monotonic()
            self.fin = None

    def bye(self):
        with self.verrou:
            self.fin = time.monotonic() + self.APRES_FERMETURE

    def echue(self, maintenant=None):
        t = time.monotonic() if maintenant is None else maintenant
        with self.verrou:
            if self.fin is not None and t >= self.fin:
                return True
            if self.dernier is None:
                return t - self.debut > self.DEMARRAGE
            return t - self.dernier > self.SILENCE

    def surveiller(self, srv):
        while not self.echue():
            time.sleep(0.5)
        srv.shutdown()


PRESENCE = Presence()


# ---------- Relais de licence (Lemon Squeezy) ----------

def corps_licence(brut):
    """Garde seulement les champs utiles, sans rien d'autre."""
    recu = urllib.parse.parse_qs(brut, keep_blank_values=False)
    garde = {k: recu[k][0][:200] for k in CHAMPS if k in recu}
    return urllib.parse.urlencode(garde)


def relayer_licence(action, brut):
    if action not in ACTIONS:
        return 400, json.dumps({"error": "Bad request"})
    req = urllib.request.Request(LEMON + action, data=corps_licence(brut).encode(), method="POST",
                                 headers={"Accept": "application/json",
                                          "Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=20, context=ssl.create_default_context()) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except (OSError, ValueError):
        return 502, json.dumps({"error": "Lemon Squeezy unreachable"})


# ---------- Serveur local ----------

def avec_presence(html):
    i = html.find("<head>")
    if i < 0:
        return PRESENCE_JS + html
    return html[:i + 6] + "\n" + PRESENCE_JS + html[i + 6:]


def fichier(chemin_url):
    """Le fichier de l'application qui correspond à l'adresse, sans jamais sortir du dossier app."""
    rel = urllib.parse.unquote(chemin_url.split("?", 1)[0].split("#", 1)[0])
    if not rel.startswith("/app/"):
        return None
    rel = rel[len("/app/"):] or "index.html"
    if rel.endswith("/"):
        rel += "index.html"
    racine = APP.resolve()
    cible = (racine / rel).resolve()
    if cible != racine and racine not in cible.parents:
        return None
    return cible if cible.is_file() else None


# Windows lit parfois de mauvais types dans son registre : ceux-ci sont fixés.
GENRES = {".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json",
          ".webmanifest": "application/manifest+json", ".png": "image/png", ".webp": "image/webp",
          ".svg": "image/svg+xml", ".ico": "image/x-icon", ".mp4": "video/mp4", ".md": "text/markdown",
          ".cmd": "application/octet-stream", ".command": "application/octet-stream", ".txt": "text/plain"}


class Serveur(BaseHTTPRequestHandler):
    server_version = "Gardo/" + VERSION
    sys_version = ""

    def log_message(self, *a):
        pass

    def envoyer(self, code, corps, genre, extra=None):
        if isinstance(corps, str):
            corps = corps.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", genre)
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("X-Gardo", "1")
        self.send_header("Cache-Control", "no-cache")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(corps)

    def local(self):
        # Refuse les pages d'autres sites qui essaieraient de parler au programme.
        hote = (self.headers.get("Host") or "").split(":")[0]
        origine = self.headers.get("Origin")
        if hote not in ("localhost", "127.0.0.1"):
            return False
        return not origine or urllib.parse.urlsplit(origine).hostname in ("localhost", "127.0.0.1")

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        if not self.local():
            return self.envoyer(403, "Forbidden", "text/plain")
        if self.path in ("/", "/index.html"):
            return self.envoyer(302, "", "text/plain", {"Location": "/app/"})
        if self.path == "/_gardo/version":
            return self.envoyer(200, VERSION, "text/plain")
        f = fichier(self.path)
        if not f:
            return self.envoyer(404, "Not found", "text/plain")
        genre = GENRES.get(f.suffix.lower()) or mimetypes.guess_type(f.name)[0] or "application/octet-stream"
        if f.suffix in (".html", ".js", ".css", ".webmanifest", ".md", ".json", ".svg"):
            genre += "; charset=utf-8"
        donnees = f.read_bytes()
        if f.name == "index.html" and f.parent == APP.resolve():
            donnees = avec_presence(donnees.decode("utf-8")).encode("utf-8")
        self.envoyer(200, donnees, genre)

    def do_POST(self):
        if not self.local():
            return self.envoyer(403, "Forbidden", "text/plain")
        n = min(int(self.headers.get("Content-Length") or 0), 10000)
        brut = self.rfile.read(n).decode("utf-8", "replace") if n else ""
        chemin, _, requete = self.path.partition("?")
        if chemin == "/_gardo/ping":
            PRESENCE.ping()
            return self.envoyer(204, "", "text/plain")
        if chemin == "/_gardo/bye":
            PRESENCE.bye()
            return self.envoyer(204, "", "text/plain")
        if chemin == "/api/licence":
            action = urllib.parse.parse_qs(requete).get("action", [""])[0]
            code, corps = relayer_licence(action, brut)
            return self.envoyer(code, corps, "application/json")
        self.envoyer(404, "Not found", "text/plain")


class ServeurLocal(ThreadingHTTPServer):
    daemon_threads = True
    # Sous Linux et Mac, relancer Gardo tout de suite après l'avoir fermé doit marcher ;
    # sous Windows, cette option laisserait un autre programme prendre le même port.
    allow_reuse_address = os.name != "nt"


def deja_ouvert(port):
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open("http://127.0.0.1:%d/_gardo/version" % port, timeout=3) as r:
            return r.headers.get("X-Gardo") == "1"
    except (OSError, ValueError):
        return False


# ---------- Menu des applications (Linux) ----------

def raccourci_linux():
    """Ajoute Gardo au menu des applications, une fois (Windows et Mac n'en ont pas besoin)."""
    if not (AUTONOME and sys.platform.startswith("linux")):
        return
    try:
        dossier = Path.home() / ".local/share/applications"
        icones = Path.home() / ".local/share/icons"
        dossier.mkdir(parents=True, exist_ok=True)
        icones.mkdir(parents=True, exist_ok=True)
        source = APP / "icons" / "icon-512.png"
        if source.is_file():
            shutil.copyfile(source, icones / "gardo.png")
        exe = Path(sys.executable).resolve()
        (dossier / "gardo.desktop").write_text(
            "[Desktop Entry]\nType=Application\nName=Gardo\nComment=Inventaire de vos équipements\n"
            'Exec="%s"\nIcon=%s\nTerminal=false\nCategories=Office;Utility;\nStartupWMClass=Gardo\n'
            % (exe, icones / "gardo.png"), encoding="utf-8")
    except OSError:
        pass


# ---------- Essai automatique (utilisé par GitHub après la fabrication) ----------

def autotest():
    erreurs = []
    srv = ServeurLocal(("127.0.0.1", 0), Serveur)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    ouvreur = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def lire(chemin, data=None, entetes=None):
        req = urllib.request.Request("http://localhost:%d%s" % (port, chemin), data=data, headers=entetes or {})
        try:
            with ouvreur.open(req, timeout=10) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, ""

    try:
        code, page = lire("/app/")
        if code != 200 or "<title>Gardo" not in page or "GARDO_BUREAU" not in page:
            erreurs.append("page de l'application : %s" % code)
        for chemin in ("/app/config.js", "/app/aide.html", "/app/sw.js", "/app/manifest.webmanifest",
                       "/app/icons/icon-192.png"):
            if lire(chemin)[0] != 200:
                erreurs.append("fichier manquant : " + chemin)
        if lire("/app/../gardo_bureau.py")[0] != 404:
            erreurs.append("un fichier hors du dossier app est accessible")
        if lire("/api/licence?action=autre", data=b"license_key=x")[0] != 400:
            erreurs.append("relais de licence : action non refusée")
        if lire("/app/", entetes={"Host": "exemple.com"})[0] != 403:
            erreurs.append("adresse étrangère non refusée")
        if lire("/_gardo/ping", data=b"")[0] != 204 or PRESENCE.dernier is None:
            erreurs.append("présence")
    finally:
        srv.shutdown()
    for e in erreurs:
        print("ÉCHEC :", e, file=sys.stderr)
    print("Gardo %s : %s" % (VERSION, "tout va bien" if not erreurs else "%d erreur(s)" % len(erreurs)))
    return 1 if erreurs else 0


def main():
    if not (APP / "index.html").is_file():
        signaler(message("manque"))
        return 1
    url = "http://localhost:%d/app/" % PORT
    try:
        srv = ServeurLocal(("127.0.0.1", PORT), Serveur)
    except OSError:
        if deja_ouvert(PORT):          # Gardo est déjà ouvert : une autre fenêtre suffit
            ouvrir_fenetre(url)
            return 0
        signaler(message("deja", PORT))
        return 1
    raccourci_linux()
    threading.Thread(target=PRESENCE.surveiller, args=(srv,), daemon=True).start()
    if "--sans-navigateur" not in sys.argv:
        ouvrir_fenetre(url)
    print("Gardo est ouvert :", url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    if "--version" in sys.argv:
        print(VERSION)
        sys.exit(0)
    preparer()
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")
    if "--autotest" in sys.argv:
        sys.exit(autotest())
    try:
        sys.exit(main())
    except Exception:
        import traceback
        signaler(message("erreur") + traceback.format_exc()[-1500:])
        sys.exit(1)
