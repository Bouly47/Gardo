# Recette PyInstaller : un .exe sous Windows, un .app sous Mac, un fichier exécutable sous Linux.
# Les fichiers de l'application (dossier « app » du projet) sont mis à l'intérieur.
import os
import re
import sys

ici = SPECPATH
version = re.search(r'^VERSION = "(.+)"', open(os.path.join(ici, "gardo_bureau.py"), encoding="utf-8").read(), re.M)[1]
app = os.path.join(ici, "..", "app")
datas = []
for dossier, _, fichiers in os.walk(app):
    for f in fichiers:
        if f.startswith(".") or f.endswith(".md"):
            continue
        source = os.path.join(dossier, f)
        datas.append((source, os.path.join("app", os.path.relpath(dossier, app))))

infos = None
if sys.platform == "win32":  # créateur et version affichés dans les propriétés du fichier .exe
    from PyInstaller.utils.win32.versioninfo import (FixedFileInfo, StringFileInfo, StringStruct, StringTable,
                                                     VarFileInfo, VarStruct, VSVersionInfo)
    n = tuple(int(x) for x in version.split(".")) + (0,)
    textes = {"CompanyName": "Nordily", "FileDescription": "Gardo", "FileVersion": version, "ProductName": "Gardo",
              "ProductVersion": version, "LegalCopyright": "© 2026 Nordily", "OriginalFilename": "Gardo.exe"}
    infos = VSVersionInfo(ffi=FixedFileInfo(filevers=n, prodvers=n), kids=[
        StringFileInfo([StringTable("040904B0", [StringStruct(k, v) for k, v in textes.items()])]),
        VarFileInfo([VarStruct("Translation", [1033, 1200])])])

a = Analysis([os.path.join(ici, "gardo_bureau.py")], datas=datas,
             excludes=["tkinter", "unittest", "pydoc", "test"])
pyz = PYZ(a.pure)

if sys.platform == "darwin":
    exe = EXE(pyz, a.scripts, exclude_binaries=True, name="Gardo", console=False)
    coll = COLLECT(exe, a.binaries, a.datas, name="Gardo")
    app_mac = BUNDLE(coll, name="Gardo.app", icon=os.path.join(ici, "icones", "gardo.icns"),
                     bundle_identifier="com.nordily.gardo", version=version,
                     info_plist={"LSUIElement": True, "NSHighResolutionCapable": True,
                                 "CFBundleDisplayName": "Gardo", "NSHumanReadableCopyright": "© 2026 Nordily"})
else:
    exe = EXE(pyz, a.scripts, a.binaries, a.datas, name="Gardo", console=False, upx=False,
              icon=os.path.join(ici, "icones", "gardo.ico") if sys.platform == "win32" else None, version=infos)
