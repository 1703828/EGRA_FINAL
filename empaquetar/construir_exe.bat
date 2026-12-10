@echo off
rem Construeix simulador_eclipsi.exe a l'arrel del repositori (Windows 10/11 de 64 bits).
rem Cal Python 3.11 de python.org (ordre "py"). No es fa servir conda: PyInstaller no funciona be en entorns de conda.
rem Les biblioteques s'instal.len en un entorn propi, .venv-exe, que no toca cap altre entorn.
setlocal
cd /d "%~dp0.."

py -3.11 --version >nul 2>nul
if errorlevel 1 (
    echo No es troba Python 3.11. Instal.leu-lo de https://www.python.org/downloads/ amb el "py launcher".
    exit /b 1
)

if not exist .venv-exe (
    py -3.11 -m venv .venv-exe
    if errorlevel 1 exit /b 1
)
call .venv-exe\Scripts\activate.bat
if errorlevel 1 exit /b 1

python -m pip install --upgrade pip
if errorlevel 1 exit /b 1
python -m pip install -r requirements.txt pyinstaller
if errorlevel 1 exit /b 1

python -m PyInstaller --noconfirm --clean --distpath . --workpath build\pyinstaller empaquetar\simulador_eclipsi.spec
if errorlevel 1 exit /b 1

echo.
echo Fet: simulador_eclipsi.exe, a l'arrel del repositori.
endlocal
