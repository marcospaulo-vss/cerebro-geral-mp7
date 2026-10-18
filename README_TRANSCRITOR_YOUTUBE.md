# 🎙️ Transcritor Universal (YouTube, Telegram & Áreas de Membros Web)

> **Extraia transcrições completas e limpas em Markdown de qualquer vídeo ou playlist em 3 a 5 segundos — com R$ 0,00 de custo e zero tokens de IA gastos.**  
> Compatível com **Windows**, **macOS** (Intel e Apple Silicon M1/M2/M3/M4) e **Linux**.

---

## ⚡ Por que essa ferramenta é tão surreal?

A maioria dos serviços de transcrição gasta uma fortuna em APIs pagas (OpenAI Whisper API, AssemblyAI) ou leva 20 minutos por vídeo baixando gigabytes de mídia e esquentando a máquina.

Este motor opera com **engenharia reversa inteligente de duas etapas**:

1. **⚡ Extração Instantânea (3 a 5 segundos por vídeo):**
   - O motor busca diretamente o fluxo de legendas oficiais ou automáticas geradas pela própria IA do YouTube em português (`pt`, `pt-BR`, `pt-orig`).
   - Não baixa o vídeo nem o áudio pesado.
   - Faz a **higienização automática do texto**: remove marcações repetidas de tempo (`00:00:01 --> 00:00:03`), limpa tags HTML internas (`<c>`, `</c>`) e organiza o conteúdo em parágrafos coesos.
   - **Resultado:** Um vídeo de 1 hora vira um arquivo `.md` legível em menos de 5 segundos.

2. **🧠 Fallback Local via Faster-Whisper:**
   - Se o vídeo for antigo, privado ou não tiver nenhuma legenda no YouTube, o script não falha: ele baixa apenas o áudio compacto (`.m4a`) e roda o **Faster-Whisper** localmente no seu computador (sem enviar dados para ninguém e sem custo).

---

## 🍎 Guia de Instalação e Uso no Mac (macOS)

Se você tem um Mac (especialmente os com chip M1, M2, M3 ou M4), a velocidade é brutal.

### Passo 1: Abrir o Terminal
Pressione `Command + Espaço`, digite `Terminal` e aperte `Enter`.

### Passo 2: Instalar o Homebrew (Gerenciador de Pacotes do Mac)
Se você ainda não tem o Homebrew instalado, cole o comando abaixo e aperte `Enter`:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Passo 3: Instalar Python, FFmpeg e yt-dlp
```bash
brew install python ffmpeg yt-dlp git
```

### Passo 4: Clonar este repositório
```bash
git clone https://github.com/marcospaulo-vss/cerebro-geral-mp7.git
cd cerebro-geral-mp7/Maestro
```
*(ou se preferir apenas o repositório leve: `git clone https://github.com/marcospaulovss/transcritor-universal.git`)*

### Passo 5: Instalar as dependências do projeto
```bash
pip3 install -r requirements.txt
```

### Passo 6: Executar a Transcrição no Mac

- **Transcrever um vídeo avulso (usando os cookies do seu Chrome logado):**
  ```bash
  python3 transcritor_youtube.py --url "https://www.youtube.com/watch?v=SEU_VIDEO_ID" --browser chrome
  ```
  *(Se você usa Safari no Mac, basta trocar `--browser chrome` por `--browser safari`).*

- **Transcrever uma Playlist inteira:**
  ```bash
  python3 transcritor_youtube.py --url "https://www.youtube.com/playlist?list=ID_DA_PLAYLIST" --playlist --browser chrome
  ```

- **Usando arquivo de cookies exportado:**
  ```bash
  python3 transcritor_youtube.py --url "URL_DO_VIDEO" --cookies-file ~/Downloads/youtube_cookies.txt
  ```

---

## 🪟 Guia de Instalação e Uso no Windows

### Passo 1: Instalar o Python
1. Baixe e instale o [Python 3.11 ou 3.12](https://www.python.org/downloads/).
2. ⚠️ **MUITO IMPORTANTE:** Na primeira tela do instalador, marque a caixinha **"Add Python to PATH"** antes de clicar em Install.

### Passo 2: Instalar o Git (se não tiver)
Baixe e instale o [Git para Windows](https://git-scm.com/download/win).

### Passo 3: Clonar o repositório
Abra o **PowerShell** ou **Prompt de Comando** e digite:
```powershell
git clone https://github.com/marcospaulo-vss/cerebro-geral-mp7.git
cd cerebro-geral-mp7/Maestro
```

### Passo 4: Instalar as dependências
```powershell
pip install -r requirements.txt
```

### Passo 5: Executar a Transcrição no Windows

- **Transcrever um vídeo único:**
  ```powershell
  python transcritor_youtube.py --url "https://www.youtube.com/watch?v=SEU_VIDEO_ID" --browser edge
  ```
  *(ou `--browser chrome` se o seu YouTube estiver logado no Chrome).*

- **Transcrever uma Playlist Completa:**
  ```powershell
  python transcritor_youtube.py --url "https://www.youtube.com/playlist?list=ID_DA_PLAYLIST" --playlist --browser edge
  ```

- **Usando arquivo de cookies (recomendado para maior estabilidade contra bloqueios de bot):**
  ```powershell
  python transcritor_youtube.py --url "URL_DO_VIDEO" --cookies-file "C:/temp/youtube_cookies.txt"
  ```

---

## 🍪 Como Obter o Arquivo de Cookies (Se o YouTube pedir login)

O YouTube pode pedir login para vídeos com restrição de idade ou ao fazer downloads massivos de playlists.

### Método Mais Fácil (Extensão do Navegador):
1. Instale no Chrome ou Edge a extensão gratuita: **[Get cookies.txt LOCALLY](https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc)**.
2. Abra o [YouTube](https://www.youtube.com) e garanta que está logado na sua conta.
3. Clique no ícone da extensão e clique em **Export**.
4. Salve o arquivo como `youtube_cookies.txt`.
5. Passe o caminho desse arquivo no parâmetro `--cookies-file caminho/youtube_cookies.txt`.

---

## 📁 Onde ficam os arquivos salvos?

Todas as transcrições são salvas automaticamente na pasta:
```
transcricoes_youtube/
```
Cada arquivo é salvo como um `.md` limpo e formatado, com o título do vídeo, URL de referência e o texto dividido em parágrafos para leitura humana ou para alimentar IAs (Claude, ChatGPT, NotebookLM, etc.):
- `OS_103_LIVROS_QUE_EU_LI_EM_2024_9VEJ_UqOH1Q.md`
- `OS_5_MELHORES_LIVROS_QUE_EU_LI_EM_2024_r6X301OYHUo.md`
