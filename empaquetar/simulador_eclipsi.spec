# -*- mode: python ; coding: utf-8 -*-
# Configuracio de PyInstaller per a simulador_eclipsi.exe. No s'executa directament: feu servir construir_exe.bat.
#
# S'analitza main.py per trobar totes les biblioteques que fa servir el programa (tambe les que s'importen dins de
# funcions), pero el codi propi (main, ui, dades, grafics) es treu de l'executable: el .exe el llegeix de l'arrel del
# repositori (veure simulador_eclipsi.py).
import glob
import os
import site

from PyInstaller.utils.hooks import collect_all

ARREL = os.path.abspath(os.path.join(SPECPATH, '..'))
PROPIS = {'main', 'ui', 'dades', 'grafics'}

# biblioteques amb DLL, dades (GDAL, PROJ) o moduls que es carreguen en temps d'execucio
datas, binaries, ocults = [], [], ['main']
for paquet in ('rasterio', 'pyogrio', 'pyproj', 'shapely', 'glfw', 'glcontext', 'moderngl', 'slimgui', 'pyglm'):
    d, b, h = collect_all(paquet)
    datas += d
    binaries += b
    ocults += h

# Windows: molts paquets (pyglm, numpy, scipy, rasterio...) porten les seves DLL a la carpeta <paquet>.libs, al costat
# del paquet, i en importar-se la busquen alla. Es copien amb el mateix nom de carpeta dins de l'executable.
for carpeta in sorted({os.path.join(sp, '*.libs') for sp in site.getsitepackages()}):
    for libs in glob.glob(carpeta):
        binaries += [(dll, os.path.basename(libs)) for dll in glob.glob(os.path.join(libs, '*.dll'))]

a = Analysis(
    [os.path.join(SPECPATH, 'simulador_eclipsi.py')],
    pathex=[ARREL],
    binaries=binaries,
    datas=datas,
    hiddenimports=ocults,
    excludes=['tkinter', 'matplotlib', 'IPython', 'pytest'],
    noarchive=False,
)
a.pure = [m for m in a.pure if m[0].split('.')[0] not in PROPIS]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='simulador_eclipsi',
    console=True,          # la consola mostra el que fa el programa (com el terminal amb python main.py)
    upx=False,
    runtime_tmpdir=None,
)
