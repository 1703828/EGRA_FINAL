"""
Llançador de simulador_eclipsi.exe (es construeix amb empaquetar/construir_exe.bat).

L'executable porta Python i totes les biblioteques, pero no el programa: fa servir el codi (main.py, ui.py, dades/,
grafics/) i les dades (data/) de la carpeta on es troba, l'arrel del repositori. Per aixo:
  - el .exe ha d'estar a l'arrel del repositori, al costat de main.py;
  - el programa funciona igual que amb `python main.py`: les descarregues i la memoria cau es desen a data/ i es
    conserven d'un cop per l'altre.
"""
import multiprocessing
import os
import runpy
import sys
import traceback

if getattr(sys, 'frozen', False):                 # simulador_eclipsi.exe
    ARREL = os.path.dirname(os.path.abspath(sys.executable))
else:                                             # python empaquetar/simulador_eclipsi.py (proves)
    ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# abans de freeze_support: els processos en segon pla (dades/feines.py) importen dades.* des d'aquesta carpeta
sys.path.insert(0, ARREL)


def _esperar_i_sortir(missatge):
    """La finestra de la consola es tanca en acabar: es deixa llegir el missatge abans."""
    print(missatge)
    try:
        input('\nPremeu Retorn per tancar aquesta finestra...')
    except EOFError:
        pass
    sys.exit(1)


def main():
    programa = os.path.join(ARREL, 'main.py')
    if not os.path.isfile(programa):
        _esperar_i_sortir(f'No es troba main.py a {ARREL}.\nsimulador_eclipsi.exe ha d\'estar a l\'arrel del '
                          f'repositori, al costat de main.py i de les carpetes dades/, grafics/ i data/.')
    os.chdir(ARREL)                               # com `python main.py` des de l'arrel
    try:
        runpy.run_path(programa, run_name='__main__')
    except (SystemExit, KeyboardInterrupt):
        raise
    except BaseException:                         # noqa: BLE001 (main.py ja desa el detall a data/cache/)
        traceback.print_exc()
        _esperar_i_sortir('\nEl programa s\'ha tancat per un error (detall a data\\cache\\darrer_error.txt).')


if __name__ == '__main__':
    multiprocessing.freeze_support()              # els processos fills tornen a obrir el .exe: aqui fan la seva feina
    main()
