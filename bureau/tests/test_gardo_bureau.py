"""Essais du programme Gardo pour ordinateur. Lancer : python -m unittest discover -s bureau/tests -v"""
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import gardo_bureau as g  # noqa: E402


class Serveur(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = g.ServeurLocal(("127.0.0.1", 0), g.Serveur)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.ouvreur = urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                                  urllib.request.HTTPRedirectHandler())

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def lire(self, chemin, data=None, entetes=None):
        req = urllib.request.Request("http://localhost:%d%s" % (self.port, chemin), data=data, headers=entetes or {})
        try:
            with self.ouvreur.open(req, timeout=10) as r:
                return r.status, r.headers, r.read()
        except urllib.error.HTTPError as e:
            return e.code, e.headers, b""

    def test_page_avec_presence(self):
        code, entetes, page = self.lire("/app/")
        self.assertEqual(code, 200)
        self.assertIn(b"<title>Gardo", page)
        self.assertIn(b"window.GARDO_BUREAU", page)
        self.assertEqual(entetes.get("X-Gardo"), "1")
        self.assertTrue(entetes.get("Content-Type").startswith("text/html"))

    def test_racine_mene_a_l_application(self):
        code, _, page = self.lire("/")
        self.assertEqual(code, 200)
        self.assertIn(b"window.GARDO_BUREAU", page)

    def test_types_de_fichiers(self):
        for chemin, genre in [("/app/config.js", "text/javascript"), ("/app/sw.js", "text/javascript"),
                              ("/app/manifest.webmanifest", "application/manifest+json"),
                              ("/app/icons/icon-192.png", "image/png"), ("/app/aide.html", "text/html")]:
            code, entetes, _ = self.lire(chemin)
            self.assertEqual(code, 200, chemin)
            self.assertTrue(entetes.get("Content-Type").startswith(genre), chemin)

    def test_autres_pages_sans_presence(self):
        _, _, page = self.lire("/app/aide.html")
        self.assertNotIn(b"GARDO_BUREAU", page)

    def test_rien_hors_du_dossier_app(self):
        for chemin in ["/app/../bureau/gardo_bureau.py", "/app/%2e%2e/bureau/gardo_bureau.py",
                       "/bureau/gardo_bureau.py", "/app/introuvable.html"]:
            self.assertEqual(self.lire(chemin)[0], 404, chemin)

    def test_autre_site_refuse(self):
        self.assertEqual(self.lire("/app/", entetes={"Host": "exemple.com"})[0], 403)
        self.assertEqual(self.lire("/_gardo/ping", data=b"", entetes={"Origin": "https://exemple.com"})[0], 403)

    def test_presence(self):
        self.assertEqual(self.lire("/_gardo/ping", data=b"")[0], 204)
        self.assertIsNotNone(g.PRESENCE.dernier)
        self.assertEqual(self.lire("/_gardo/bye", data=b"")[0], 204)
        self.assertIsNotNone(g.PRESENCE.fin)
        self.lire("/_gardo/ping", data=b"")    # la page s'est rechargée
        self.assertIsNone(g.PRESENCE.fin)

    def test_relais_licence(self):
        with mock.patch.object(g, "relayer_licence", return_value=(200, '{"activated":true}')) as r:
            code, _, corps = self.lire("/api/licence?action=activate", data=b"license_key=ABC&instance_name=Gardo")
        self.assertEqual(code, 200)
        self.assertEqual(corps, b'{"activated":true}')
        r.assert_called_once_with("activate", "license_key=ABC&instance_name=Gardo")

    def test_relais_refuse_autre_action(self):
        self.assertEqual(self.lire("/api/licence?action=supprimer", data=b"license_key=x")[0], 400)


class Fonctions(unittest.TestCase):
    def test_corps_licence_garde_seulement_les_champs_utiles(self):
        self.assertEqual(g.corps_licence("license_key=K1&instance_name=Gardo&mal=x"),
                         "license_key=K1&instance_name=Gardo")

    def test_presence_au_demarrage(self):
        p = g.Presence()
        self.assertFalse(p.echue(p.debut + 10))
        self.assertTrue(p.echue(p.debut + p.DEMARRAGE + 1))

    def test_presence_apres_fermeture(self):
        p = g.Presence()
        p.ping()
        self.assertFalse(p.echue(p.dernier + 5))
        self.assertTrue(p.echue(p.dernier + p.SILENCE + 1))
        p.bye()
        self.assertTrue(p.echue(p.fin + 0.1))

    def test_fenetre_d_application(self):
        cmd = g.commande_fenetre("/chemin/chrome", "http://localhost:47830/app/")
        self.assertEqual(cmd[:2], ["/chemin/chrome", "--app=http://localhost:47830/app/"])

    def test_navigateurs_par_systeme(self):
        self.assertIsInstance(g.navigateurs(), list)

    def test_navigateur_par_defaut_si_aucun(self):
        with mock.patch.object(g, "navigateurs", return_value=[]), mock.patch("webbrowser.open") as w:
            self.assertEqual(g.ouvrir_fenetre("http://localhost:1/app/"), "défaut")
            w.assert_called_once()

    def test_messages_dans_les_trois_langues(self):
        for cle, textes in g.MESSAGES.items():
            self.assertEqual(set(textes), {"fr", "en", "es"}, cle)

    def test_version(self):
        self.assertRegex(g.VERSION, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
