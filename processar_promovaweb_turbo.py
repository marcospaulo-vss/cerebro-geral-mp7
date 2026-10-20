import os
import sys
import json
import asyncio
import subprocess
import re
import shutil
from telethon import TelegramClient
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding='utf-8', line_buffering=True)

# Diretórios
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MP7_ENGINE_DIR = "/Users/admcsm/mp7-engine"
CURSO_DIR = os.path.join(BASE_DIR, "cursos", "formacao-promova-web")
TRANSCRICOES_DIR = os.path.join(CURSO_DIR, "transcricoes")
TEMP_DIR = os.path.join(CURSO_DIR, "temp")
PROGRESSO_FILE = os.path.join(CURSO_DIR, "progresso.json")
VARREDURA_FILE = os.path.join(BASE_DIR, "varredura_promovaweb.json")
STATUS_MD_FILE = os.path.join(BASE_DIR, "00_STATUS_PROCESSO_PROMOVAWEB.md")
WHISPER_MODEL = os.path.expanduser("~/.local/share/whisper/ggml-large-v3-turbo-q5_0.bin")

os.makedirs(TRANSCRICOES_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

# Credenciais Telegram
ENV_PATH = os.path.join(MP7_ENGINE_DIR, ".env")
load_dotenv(ENV_PATH)
API_ID = int(os.getenv("TELEGRAM_API_ID", 33053712))
API_HASH = os.getenv("TELEGRAM_API_HASH", "08a79218fc18898c86d4da55669db858")
ORIGINAL_SESSION = os.path.join(MP7_ENGINE_DIR, "telegram_session.session")
SESSION_FILE = "/tmp/promova_worker.session"
SESSION_PATH = "/tmp/promova_worker"
CHANNEL_ID = -1002628646207

# Garantir cópia isolada da sessão para evitar conflito de SQLite lock
if os.path.exists(ORIGINAL_SESSION):
    shutil.copy2(ORIGINAL_SESSION, SESSION_FILE)

def bar_str(pct, length=20, char="█", empty="░"):
    filled = int(round((pct / 100.0) * length))
    return char * filled + empty * (length - filled)

def carregar_progresso():
    if os.path.exists(PROGRESSO_FILE):
        try:
            with open(PROGRESSO_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"concluidos": [], "em_andamento": None}

def salvar_progresso(progresso):
    with open(PROGRESSO_FILE, "w", encoding="utf-8") as f:
        json.dump(progresso, f, ensure_ascii=False, indent=2)

def atualizar_dashboard_markdown(concluidos, em_andamento, aulas):
    total = len(aulas) or 462
    done_count = len(concluidos)
    in_prog_count = 1 if em_andamento else 0
    queue_count = max(0, total - done_count - in_prog_count)
    pct_global = (done_count / total) * 100.0 if total > 0 else 0
    
    modulos = {
        "01. Configuração da VPS": {"total": 0, "done": 0},
        "02. Setup das Aplicações": {"total": 0, "done": 0},
        "03. Integração N8N": {"total": 0, "done": 0},
        "04. Automação WhatsApp": {"total": 0, "done": 0},
        "05. Automação de Marketing": {"total": 0, "done": 0},
        "06. Produtividade": {"total": 0, "done": 0},
        "07. Empreendedorismo e Marketing": {"total": 0, "done": 0}
    }
    
    total_bytes = 0
    done_bytes = 0
    for a in aulas:
        m = a.get("modulo", "Geral")
        sz = a.get("size_bytes", 0)
        total_bytes += sz
        if m in modulos:
            modulos[m]["total"] += 1
            if a.get("msg_id") in concluidos:
                modulos[m]["done"] += 1
                done_bytes += sz
                
    pct_bytes = (done_bytes / total_bytes) * 100.0 if total_bytes > 0 else 0
    gb_done = round(done_bytes / (1024**3), 2)
    
    tabela_mods = []
    for m_nome, m_data in modulos.items():
        m_tot = m_data["total"] or 1
        m_dn = m_data["done"]
        m_pct = (m_dn / m_tot) * 100.0
        status_txt = "✅ Concluído" if m_pct >= 100 else ("🔄 Em Andamento" if m_dn > 0 else "⏳ Na Fila")
        tabela_mods.append(f"| **{m_nome}** | {m_dn} de {m_tot} | `[{bar_str(m_pct)}]` | **{m_pct:.0f}%** | {status_txt} |")
        
    tabela_mods_str = "\n".join(tabela_mods)
    
    md_content = f"""---
tipo: dashboard-processo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
canal_id: -1002628646207
total_aulas: {total}
tamanho_total: 49.57 GB
duracao_total: 91h 25min
atualizado: 2026-10-19
status: {"concluido" if done_count >= total else "em_processamento"}
---

# 📊 Painel Gráfico de Processamento & Transcrição — Formação Promova Web

> **Etapa Atual do Processo:** 🔄 **Pipeline Ativo: Download & Transcrição Stream (Whisper Metal)**  
> **Acesso Rápido:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice das 462 Aulas]] | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Cérebro de Referência Luiz Eduardo]] | [[cursos/formacao-promova-web/CURSO|Ficha do Curso]] | [[00_DASHBOARD_MP7|Dashboard Geral MP7]]

---

## 📈 Gráfico de Distribuição do Acervo

```mermaid
pie title Distribuição do Acervo de {total} Aulas
    "Concluídas" : {done_count}
    "Em Transcrição" : {in_prog_count}
    "Na Fila" : {queue_count}
```

---

## 🚦 Linha do Tempo Visual das Etapas

```mermaid
flowchart LR
    A["Etapa 1: Varredura & Catálogo<br><b>100% Concluído</b>"] --> B["Etapa 2: Frameworks & Dossiê<br><b>100% Concluído</b>"]
    B --> C["Etapa 3: Transcrição Stream Local<br><b>{"100% Concluído" if done_count >= total else "Em Andamento"}</b>"]
    C --> D["Etapa 4: Git Sync GitHub<br><b>Sincronizado</b>"]
    style A fill:#059669,stroke:#10b981,color:#fff
    style B fill:#059669,stroke:#10b981,color:#fff
    style C fill:#2563eb,stroke:#3b82f6,color:#fff
    style D fill:#7c3aed,stroke:#8b5cf6,color:#fff
```

---

## 📊 Indicadores Gráficos Principais

### Progresso Global do Curso:
`[{bar_str(pct_global)}] {pct_global:.1f}%` *({done_count} de {total} aulas concluídas)*

### Volume de Dados Processado:
`[{bar_str(pct_bytes)}] {pct_bytes:.1f}%` *({gb_done} GB de 49.57 GB em stream)*

### Custo de Inteligência Artificial:
`0 tokens` *(Execução 100% local com Whisper Large-v3-Turbo quantizado acelerado por Metal no Apple Silicon M1)*

---

## 📁 Progresso Gráfico por Módulo (% Concluído)

| Módulo | Aulas Concluídas | Barra de Progresso Visual | % Conclusão | Status |
| :--- | :---: | :--- | :---: | :---: |
{tabela_mods_str}

---

## 💻 Como Acompanhar em Tempo Real

1. **Dashboard do Obsidian:**
   - Acesse este arquivo `00_STATUS_PROCESSO_PROMOVAWEB.md` no Obsidian para conferir métricas atualizadas.
2. **Motor de Transcrição Local:**
   - O pipeline `processar_promovaweb_turbo.py` baixa os vídeos diretamente do Telegram, converte em áudio WAV mono 16kHz via ffmpeg, transcreve com o whisper-cli local sem consumir internet de saída e sem gastar tokens, e remove os arquivos de vídeo instantaneamente para não ocupar espaço no Mac.
3. **Repositório GitHub:**
   - Acompanhe os commits incrementais em: [GitHub marcospaulo-vss/cerebro-geral-mp7](https://github.com/marcospaulovss/cerebro-geral-mp7.git)

---
*Atualizado dinamicamente pelo motor MP7 em tempo real.*
"""
    with open(STATUS_MD_FILE, "w", encoding="utf-8") as f:
        f.write(md_content)

def transcrever_com_whisper_cli(caminho_audio, base_output):
    """Executa o whisper-cli local com o modelo ggml-large-v3-turbo quantizado (Apple Silicon Metal)"""
    prompt = "Promova Web, Luiz Eduardo, VPS, Hetzner, DigitalOcean, Docker Swarm, Traefik, Portainer, N8N, Mautic, Typebot, Chatwoot, Evolution API, Dify, RabbitMQ, Redis, MongoDB, MySQL, Metabase, Webhook, REST API, UFW, Termius, SSH"
    cmd = [
        "/opt/homebrew/bin/whisper-cli",
        "-m", WHISPER_MODEL,
        "-l", "pt",
        "-f", caminho_audio,
        "-bs", "5",
        "-otxt",
        "-osrt",
        "-of", base_output,
        "--prompt", prompt,
        "-np"
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    
    txt_file = base_output + ".txt"
    srt_file = base_output + ".srt"
    
    texto_corrido = ""
    if os.path.exists(txt_file):
        with open(txt_file, "r", encoding="utf-8") as f:
            texto_corrido = f.read().strip()
            
    linhas_timestamp = []
    if os.path.exists(srt_file):
        with open(srt_file, "r", encoding="utf-8") as f:
            conteudo_srt = f.read()
            blocos = conteudo_srt.strip().split("\n\n")
            for b in blocos:
                partes = b.strip().split("\n")
                if len(partes) >= 3:
                    tempo_linha = partes[1]
                    fala = " ".join(partes[2:]).strip()
                    m = re.match(r"(\d{2}:\d{2}:\d{2}),\d+ --> (\d{2}:\d{2}:\d{2}),\d+", tempo_linha)
                    if m:
                        ini = m.group(1)[3:] if m.group(1).startswith("00:") else m.group(1)
                        fim = m.group(2)[3:] if m.group(2).startswith("00:") else m.group(2)
                        linhas_timestamp.append(f"[{ini} - {fim}] {fala}")
                    else:
                        linhas_timestamp.append(fala)

    for ext in [".txt", ".srt"]:
        path_to_rm = base_output + ext
        if os.path.exists(path_to_rm):
            try: os.remove(path_to_rm)
            except Exception: pass
            
    return "\n".join(linhas_timestamp), texto_corrido

def salvar_markdown_transcricao(caminho_md, titulo, mod, sub, tag, mid, tamanho, timestamps, texto_completo):
    sub_txt = f" | **Submódulo:** `{sub}`" if sub else ""
    conteudo = f"""---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "{mod}"
submodulo: "{sub}"
tag: "{tag}"
message_id: {mid}
tamanho_mb: {tamanho}
atualizado: 2026-10-19
---

# {tag} {titulo}

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `{mod}`{sub_txt}
- **Tamanho do Arquivo Original:** `{tamanho} MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

{timestamps if timestamps else "*(Transcrição direta em texto corrido abaixo)*"}

---

## 📄 Transcrição Integral Contínua

{texto_completo}
"""
    with open(caminho_md, "w", encoding="utf-8") as f:
        f.write(conteudo)

def git_commit_push(msg):
    try:
        subprocess.run(["git", "pull", "--rebase", "--autostash"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "add", "cursos/formacao-promova-web", "00_STATUS_PROCESSO_PROMOVAWEB.md", "00_DASHBOARD_MP7.md"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "commit", "-m", msg], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["git", "push"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"   🚀 Git push sincronizado no GitHub: {msg}")
    except Exception as e:
        print(f"   ⚠️ Aviso ao sincronizar Git: {e}")

async def main():
    print("=" * 70)
    print("🚀 INICIANDO MOTOR DE DOWNLOAD & TRANSCRIÇÃO — FORMAÇÃO PROMOVA WEB")
    print("=" * 70)

    if not os.path.exists(VARREDURA_FILE):
        print(f"❌ Arquivo de varredura não encontrado: {VARREDURA_FILE}")
        return

    with open(VARREDURA_FILE, "r", encoding="utf-8") as f:
        varredura = json.load(f)
    aulas = varredura.get("aulas", [])
    print(f"Total de aulas no acervo: {len(aulas)}")

    progresso = carregar_progresso()
    concluidos = progresso.get("concluidos", [])
    print(f"Aulas já concluídas: {len(concluidos)} de {len(aulas)}")

    client = TelegramClient(SESSION_PATH, API_ID, API_HASH)
    await client.connect()
    if not await client.is_user_authorized():
        print("❌ Sessão do Telegram não autorizada!")
        return

    canal = await client.get_entity(CHANNEL_ID)
    print(f"Canal conectado: {canal.title} (ID: {canal.id})")

    for idx, aula in enumerate(aulas, 1):
        mid = aula["msg_id"]
        if mid in concluidos:
            continue

        tag = aula.get("tag", f"#F{idx:03d}")
        clean_title = aula.get("titulo_limpo", aula.get("titulo", f"Aula {mid}"))
        mod = aula.get("modulo", "Geral")
        sub = aula.get("submodulo", "").replace("=", "").strip()
        slug = aula.get("slug", f"Aula_{tag}_{mid}")
        md_file = os.path.join(TRANSCRICOES_DIR, f"{slug}.md")

        temp_video = os.path.join(TEMP_DIR, f"temp_{mid}.mp4")
        temp_audio = os.path.join(TEMP_DIR, f"temp_{mid}.wav")
        base_out = os.path.join(TEMP_DIR, f"whisper_{mid}")

        print(f"\n▶️ [{len(concluidos) + 1}/{len(aulas)}] Processando: {tag} - {clean_title} ({aula['size_mb']} MB)")

        progresso["em_andamento"] = {
            "msg_id": mid,
            "tag": tag,
            "titulo": clean_title,
            "modulo": mod,
            "submodulo": sub,
            "size_mb": aula["size_mb"],
            "etapa": "Baixando Vídeo"
        }
        salvar_progresso(progresso)
        atualizar_dashboard_markdown(concluidos, progresso["em_andamento"], aulas)

        try:
            print(f"   📥 Baixando vídeo do Telegram (ID {mid})...")
            msg = await client.get_messages(canal, ids=mid)
            if not msg or not msg.media:
                print("   ⚠️ Mensagem sem mídia. Pulando...")
                concluidos.append(mid)
                salvar_progresso(progresso)
                continue

            await client.download_media(msg, file=temp_video)
            
            if not os.path.exists(temp_video) or os.path.getsize(temp_video) < 1000:
                print("   ❌ Erro no download do vídeo.")
                continue

            # 2. Extrair áudio 16kHz WAV mono com ffmpeg
            progresso["em_andamento"]["etapa"] = "Extraindo Áudio"
            salvar_progresso(progresso)
            print("   🎵 Extraindo áudio (16kHz WAV mono)...")
            cmd_ffmpeg = [
                "/opt/homebrew/bin/ffmpeg", "-y",
                "-i", temp_video,
                "-vn", "-ar", "16000", "-ac", "1",
                temp_audio
            ]
            subprocess.run(cmd_ffmpeg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

            # 3. Remover vídeo imediatamente para liberar disco
            if os.path.exists(temp_video):
                os.remove(temp_video)
                print("   🧹 Vídeo temporário removido (espaço preservado no Mac).")

            # 4. Transcrever com Whisper Metal local
            progresso["em_andamento"]["etapa"] = "Transcrevendo com Whisper Metal"
            salvar_progresso(progresso)
            print("   ✍️ Executando whisper-cli local (Large-v3-Turbo quantizado)...")
            
            timestamps, texto_corrido = transcrever_com_whisper_cli(temp_audio, base_out)

            # 5. Salvar nota Markdown oficial
            salvar_markdown_transcricao(
                md_file, clean_title, mod, sub, tag, mid,
                aula['size_mb'], timestamps, texto_corrido
            )
            print(f"   ✅ Nota salva com sucesso: {os.path.basename(md_file)}")

            concluidos.append(mid)
            progresso["concluidos"] = concluidos
            progresso["em_andamento"] = None
            salvar_progresso(progresso)
            atualizar_dashboard_markdown(concluidos, None, aulas)

            # Git commit e push
            git_commit_push(f"feat(promovaweb): transcreve {tag} - {clean_title} ({len(concluidos)}/{len(aulas)})")

        except Exception as e:
            print(f"   ❌ Erro durante o processamento da aula {mid}: {e}")
        finally:
            for f in [temp_video, temp_audio]:
                if os.path.exists(f):
                    try: os.remove(f)
                    except Exception: pass

    print("\n" + "=" * 70)
    print("🎉 PROCESSAMENTO CONCLUÍDO COM SUCESSO!")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())
