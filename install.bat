@echo off
:: ============================================================
::  ShelLock OSINT Tool — Instalador CMD
:: ============================================================

cls
echo.
echo  [31m███████╗██╗  ██╗███████╗██╗     ██╗      ██████╗  ██████╗██╗  ██╗[0m
echo  [31m██╔════╝██║  ██║██╔════╝██║     ██║     ██╔═══██╗██╔════╝██║ ██╔╝[0m
echo  [31m███████╗███████║█████╗  ██║     ██║     ██║   ██║██║     █████╔╝ [0m
echo  [31m╚════██║██╔══██║██╔══╝  ██║     ██║     ██║   ██║██║     ██╔═██╗ [0m
echo  [31m███████║██║  ██║███████╗███████╗███████╗╚██████╔╝╚██████╗██║  ██╗[0m
echo  [31m╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝[0m
echo.
echo  [33mShelLock OSINT Tool — Installer v1.0[0m
echo  ─────────────────────────────────────────
echo.

echo [33m[*][0m Verificando Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [31m[!][0m Python nao encontrado. Instalando...
    winget install -e --id Python.Python.3.11 --accept-source-agreements --accept-package-agreements
) else (
    echo [32m[OK][0m Python encontrado.
)

echo [33m[*][0m Instalando dependencias...
pip install requests beautifulsoup4 rich colorama --quiet
echo [32m[OK][0m Dependencias instaladas.

echo [33m[*][0m Criando pasta ShelLock...
if not exist "%USERPROFILE%\ShelLock" mkdir "%USERPROFILE%\ShelLock"

echo [33m[*][0m Baixando shelllock.py...
powershell -Command "Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/SEU_USER/sherlockinx/main/shelllock.py' -OutFile '%USERPROFILE%\ShelLock\shelllock.py'"
echo [32m[OK][0m shelllock.py baixado.

echo [33m[*][0m Criando comando sherlock.cmd...
echo @echo off > "%USERPROFILE%\ShelLock\sherlock.cmd"
echo python "%%USERPROFILE%%\ShelLock\shelllock.py" %%* >> "%USERPROFILE%\ShelLock\sherlock.cmd"

echo [33m[*][0m Adicionando ao PATH...
setx PATH "%PATH%;%USERPROFILE%\ShelLock" >nul

echo.
echo [32m════════════════════════════════════════[0m
echo [32m  ShelLock instalado com sucesso![0m
echo [32m  Reinicie o terminal e use:[0m
echo.
echo [31m    sherlock youtube @username[0m
echo [31m    sherlock instagram username[0m
echo [32m════════════════════════════════════════[0m
echo.
pause
