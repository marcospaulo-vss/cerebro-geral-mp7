# 🎙️ Transcritor Universal do YouTube (Windows, Mac & Linux)

Este motor permite extrair **transcrições completas, limpas e formatadas em Markdown** de qualquer vídeo ou playlist do YouTube.

---

## ⚡ Como Funciona (A "Mágica" por Trás)

1. **Extração Instantânea (2 a 5 segundos por vídeo):**
   - O script acessa a API interna de legendas do YouTube (oficiais ou auto-geradas por IA do próprio YouTube em PT/PT-BR).
   - Baixa o fluxo em formato VTT em frações de segundo.
   - **Custo:** R$ 0,00 (Zero tokens de IA gastos, sem depender de OpenAI ou Whisper).
   - Não sobrecarrega seu computador nem sua GPU.

2. **Higienização e Formatação Automática:**
   - O script remove automaticamente marcadores de tempo duplicados (`00:00:01 --> 00:00:03`).
   - Remove tags HTML internas do YouTube como `<c>`, `</c>` e marcações de alinhamento.
   - Corrige quebras de linha e agrupa o texto em parágrafos legíveis prontos para serem lidos ou entregues para uma IA (Claude, GPT, Gemini).

3. **Fallback Automático via Faster-Whisper (Local):**
   - Se um vídeo for antigo ou não tiver nenhuma legenda automática do YouTube, o script automaticamente baixa o áudio compacto (`.m4a`) e roda o **Faster-Whisper** na sua própria máquina (CPU ou GPU), gerando a transcrição de qualquer jeito.

---

## 🍎 Como Rodar no Mac (Passo a Passo para o Trabalho)

Se você tem um Mac (Apple Silicon M1/M2/M3/M4 ou Intel), o processo é incrivelmente simples e rápido:

### 1. Instalar o Homebrew (se ainda não tiver)
Abra o **Terminal** do Mac e rode:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Instalar FFmpeg e Python
```bash
brew install ffmpeg python yt-dlp
```

### 3. Instalar as Dependências Python
```bash
pip3 install yt-dlp faster-whisper
```

### 4. Clonar o Repositório no Mac
```bash
git clone https://github.com/marcospaulo-vss/cerebro-geral-mp7.git
cd cerebro-geral-mp7/Maestro
```

### 5. Como lidar com Cookies no Mac
O YouTube às vezes exige verificação de bot se você baixar muitas playlists. No Mac, você tem duas opções super fáceis:

**Opção A (Mais fácil - usando o navegador aberto):**
Se você usa o Google Chrome, Brave ou Safari logado na sua conta:
```bash
python3 transcritor_youtube.py --url "URL_DO_VIDEO" --browser chrome
```
*(Ele lê a sessão direto do Chrome sem você precisar exportar nada).*

**Opção B (Arquivo cookies.txt):**
Instale a extensão **"Get cookies.txt LOCALLY"** no Chrome do Mac, exporte o arquivo `youtube_cookies.txt` e rode:
```bash
python3 transcritor_youtube.py --url "URL_DO_VIDEO" --cookies-file ~/Downloads/youtube_cookies.txt
```

---

## 🪟 Como Rodar no Windows

### Pré-requisitos:
- Python 3.10+
- Dependências:
  ```powershell
  pip install yt-dlp faster-whisper
  ```

### Exemplos de Comandos:

#### 1. Transcrever um único vídeo:
```powershell
python transcritor_youtube.py --url "https://www.youtube.com/watch?v=9VEJ_UqOH1Q" --cookies-file "C:/temp/youtube_cookies.txt"
```

#### 2. Transcrever uma Playlist Inteira (automático):
```powershell
python transcritor_youtube.py --url "https://www.youtube.com/playlist?list=PLB0upy7k-yTMb9zKTrBg0RKZIf9GHj2lF" --playlist --cookies-file "C:/temp/youtube_cookies.txt"
```

#### 3. Usar com o Navegador Aberto (sem arquivo de cookies):
```powershell
python transcritor_youtube.py --url "https://www.youtube.com/watch?v=9VEJ_UqOH1Q" --browser edge
```

---

## 📂 Onde os Arquivos São Salvos?

Todas as transcrições são salvas automaticamente na pasta:
`Maestro/transcricoes_youtube/`

Cada arquivo é salvo como Markdown (`.md`) com o título real do vídeo:
- `OS_103_LIVROS_QUE_EU_LI_EM_2024_9VEJ_UqOH1Q.md`
- `OS_5_MELHORES_LIVROS_QUE_EU_LI_EM_2024_r6X301OYHUo.md`

---

## 🚀 Como Compartilhar com Outras Pessoas

1. Passe o link do repositório no GitHub:
   `https://github.com/marcospaulo-vss/cerebro-geral-mp7`
2. A pessoa só precisa baixar o script `transcritor_youtube.py` e o arquivo `requirements.txt`.
3. Em 1 minuto qualquer pessoa consegue transcrever canais e playlists inteiras.
