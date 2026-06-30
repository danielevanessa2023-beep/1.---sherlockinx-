# ============================================================
#  ShelLock OSINT Tool — Instalador PowerShell
#  Uso: iwr -useb https://raw.githubusercontent.com/SEU_USER/sherlockinx/main/install.ps1 | iex
# ============================================================

$ErrorActionPreference = "Stop"

$RED    = "`e[31m"
$YELLOW = "`e[33m"
$GREEN  = "`e[32m"
$RESET  = "`e[0m"
$BOLD   = "`e[1m"

function Write-Banner {
    Clear-Host
    Write-Host ""
    Write-Host "${RED}${BOLD} ███████╗██╗  ██╗███████╗██╗     ██╗      ██████╗  ██████╗██╗  ██╗${RESET}"
    Write-Host "${RED}${BOLD} ██╔════╝██║  ██║██╔════╝██║     ██║     ██╔═══██╗██╔════╝██║ ██╔╝${RESET}"
    Write-Host "${RED}${BOLD} ███████╗███████║█████╗  ██║     ██║     ██║   ██║██║     █████╔╝ ${RESET}"
    Write-Host "${RED}${BOLD} ╚════██║██╔══██║██╔══╝  ██║     ██║     ██║   ██║██║     ██╔═██╗ ${RESET}"
    Write-Host "${RED}${BOLD} ███████║██║  ██║███████╗███████╗███████╗╚██████╔╝╚██████╗██║  ██╗${RESET}"
    Write-Host "${RED}${BOLD} ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝${RESET}"
    Write-Host ""
    Write-Host "${RED}  ⚡  OSINT Intelligence Engine  |  Installer  |  v1.0  ⚡${RESET}"
    Write-Host "${RED}  ─────────────────────────────────────────────────────────${RESET}"
    Write-Host ""
}

Write-Banner

Write-Host "${YELLOW}[*]${RESET} Verificando Python 3..."
try {
    $pyver = python --version 2>&1
    Write-Host "${GREEN}[✓]${RESET} $pyver encontrado."
} catch {
    Write-Host "${RED}[✗]${RESET} Python 3 não encontrado. Instalando via winget..."
    winget install -e --id Python.Python.3.11 --accept-source-agreements --accept-package-agreements
    $env:PATH = [System.Environment]::GetEnvironmentVariable("PATH","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("PATH","User")
}

Write-Host "${YELLOW}[*]${RESET} Instalando dependências Python..."
pip install requests beautifulsoup4 rich colorama --quiet
Write-Host "${GREEN}[✓]${RESET} Dependências instaladas."

Write-Host "${YELLOW}[*]${RESET} Baixando ShelLock..."
$installDir = "$env:USERPROFILE\ShelLock"
if (-not (Test-Path $installDir)) { New-Item -ItemType Directory -Path $installDir | Out-Null }

$scriptUrl = "https://raw.githubusercontent.com/SEU_USER/sherlockinx/main/shelllock.py"
Invoke-WebRequest -Uri $scriptUrl -OutFile "$installDir\shelllock.py"
Write-Host "${GREEN}[✓]${RESET} shelllock.py baixado em $installDir"

Write-Host "${YELLOW}[*]${RESET} Criando comando global 'sherlock'..."
$wrapperPath = "$installDir\sherlock.cmd"
@"
@echo off
python "%USERPROFILE%\ShelLock\shelllock.py" %*
"@ | Out-File -FilePath $wrapperPath -Encoding ASCII

$userPath = [System.Environment]::GetEnvironmentVariable("PATH","User")
if ($userPath -notlike "*$installDir*") {
    [System.Environment]::SetEnvironmentVariable("PATH", "$userPath;$installDir", "User")
    Write-Host "${GREEN}[✓]${RESET} '$installDir' adicionado ao PATH do usuário."
}

Write-Host ""
Write-Host "${GREEN}${BOLD}════════════════════════════════════════════════${RESET}"
Write-Host "${GREEN}${BOLD}  ✓ ShelLock instalado com sucesso!${RESET}"
Write-Host "${GREEN}${BOLD}  Reinicie o terminal e use:${RESET}"
Write-Host ""
Write-Host "${RED}${BOLD}    sherlock youtube @username${RESET}"
Write-Host "${RED}${BOLD}    sherlock instagram username${RESET}"
Write-Host "${RED}${BOLD}    sherlock tiktok @username${RESET}"
Write-Host "${GREEN}${BOLD}════════════════════════════════════════════════${RESET}"
Write-Host ""
