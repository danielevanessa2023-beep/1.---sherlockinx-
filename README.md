```
 ███████╗██╗  ██╗███████╗██╗     ██╗      ██████╗  ██████╗██╗  ██╗
 ██╔════╝██║  ██║██╔════╝██║     ██║     ██╔═══██╗██╔════╝██║ ██╔╝
 ███████╗███████║█████╗  ██║     ██║     ██║   ██║██║     █████╔╝ 
 ╚════██║██╔══██║██╔══╝  ██║     ██║     ██║   ██║██║     ██╔═██╗ 
 ███████║██║  ██║███████╗███████╗███████╗╚██████╔╝╚██████╗██║  ██╗
 ╚══════╝╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝
  
```


**⚡ OSINT Intelligence Engine | Social Media Profiler | v1.0 ⚡**
*Investigate public social media profiles from your terminal*


![](https://img.shields.io/badge/Windows-CMD%20%2F%20PowerShell-blue?logo=windows)
![](https://img.shields.io/badge/Python-3.8+-yellow?logo=python)
![](https://img.shields.io/badge/License-MIT-green)
![](https://img.shields.io/badge/winget-Shellock.ShelLockINX-red)
---

## 🚀 Instalação Rápida

### Via winget (recomendado)

```powershell
winget install Shellock.ShelLockINX
```

### Via PowerShell (uma linha)

```powershell
iwr -useb https://raw.githubusercontent.com/SEU_USER/sherlockinx/main/install.ps1 | iex
```

### Via CMD

```batch
curl -o install.bat https://raw.githubusercontent.com/SEU_USER/sherlockinx/main/install.bat && install.bat
```

---

## 📖 Como Usar

```
sherlock <plataforma> <@username>
```

### Exemplos

```bash
sherlock youtube  @mkbhd
sherlock instagram cristiano
sherlock tiktok   @charlidamelio
sherlock kwai     @usuario
```

---

## 🔍 O que o ShelLock faz?

| Recurso | Detalhe |
| --- | --- |
| **Scraping de perfil** | Nome, bio, seguidores, posts, avatar, links |
| **Extração de entidades** | Email, telefone, nome real, @menções, #hashtags |
| **Username Hunt** | Verifica o username em 60+ plataformas simultaneamente |
| **Google Dork** | Busca avançada + dorks do perfil |
| **Bing Search** | Resultados adicionais do Bing |
| **Busca de imagem reversa** | Google Lens, TinEye, Yandex, Bing Visual |
| **Relatório .txt** | Salvo automaticamente em `~/ShelLock_Reports/` |
| **ASCII art vermelha** | Identidade visual ShelLock no terminal |

### Plataformas suportadas

Instagram · TikTok · YouTube · Kwai · Twitter/X · Facebook · Twitch · Reddit · GitHub · Pinterest · Snapchat · Telegram · LinkedIn · e mais 50+

---

## 📂 Estrutura do Projeto

```
sherlockinx/
├── shelllock.py              ← Core do ShelLock
├── requirements.txt          ← Dependências Python
├── setup.py                  ← Setup pip
├── shelllock.spec            ← Config PyInstaller
├── install.ps1               ← Instalador PowerShell
├── install.bat               ← Instalador CMD
└── winget-manifests/
    ├── Shellock.ShelLockINX.yaml
    ├── Shellock.ShelLockINX.installer.yaml
    └── Shellock.ShelLockINX.locale.en-US.yaml
```

---

## ⚙️ Build do .exe (para desenvolvedores)

```bash
pip install pyinstaller
pyinstaller shelllock.spec
# .exe gerado em dist/sherlock.exe
```

---

## ⚠️ Aviso Legal

ShelLock coleta **apenas dados públicos** de perfis. Use de forma ética e responsável. O autor não se responsabiliza pelo mau uso da ferramenta.

---

Made with ❤️ by **Shellock / obunny**