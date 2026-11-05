---
name: transcritor-e-monitor-de-cursos
description: >-
  Gerador, transcritor e monitor universal em tempo real para cursos, playlists e acervos
  de vídeo do Telegram, YouTube e diretórios locais. Inicializa pipeline de transcrição
  a custo zero (Whisper Metal/Instant Subtitles) e mantém dashboard gráfico no terminal
  com atualização a cada 2 segundos, cronometria, previsões, gráficos e progresso por módulo.
---

# 🎙️ Transcritor e Monitor Universal de Cursos (Telegram, YouTube & Local)

Esta skill define o padrão obrigatório de ingestão, transcrição autônoma e monitoramento em tempo real de cursos e acervos audiovisuais no ecossistema MP7.

---

## ⚡ Regra Obrigatória de Execução

> [!IMPORTANT]
> **SEMPRE que o usuário solicitar gerar, transcrever, processar ou catalogar um curso, playlist, canal ou transição:**
> 1. **Escanear e Catalogar o Acervo:** Gerar o arquivo de varredura (`varredura_<curso>.json` ou `scan_youtube.json`) contendo todas as aulas, tamanhos, módulos e tags padronizadas.
> 2. **Criar Cérebro de Referência & Dossiê:** Criar a pasta em `cerebros_referencias/<Especialista>/` com frameworks, dossiê do especialista e notas por módulo. Registre em `cerebros_referencias/CONTEXT.md` (trabalho ou pessoal), `mapa-por-area.md`, `MAPA_MENTAL_GERAL.md` e `cursos/INDEX.md`, e rode `python3 automacao/checar_cerebros.py`.
> 3. **Lançar Worker em Segundo Plano:** Executar o motor autônomo local (Whisper Large-v3-Turbo quantizado Metal M1 para Telegram/arquivos ou extração instantânea para YouTube) com **custo zero de tokens**.
> 4. **Ativar Dashboard no Terminal Imediatamente:** Executar o painel interativo em tempo real via `terminal_dashboard.py` (ou `monitor_<curso>.py`), atualizando a cada **2 segundos** e gerando checkpoints a cada **12 segundos**.
> 5. **Sincronização Contínua com Git:** Commitar e pushar no GitHub a cada aula concluída (`git pull --rebase --autostash && git push`).

---

## 🖥️ Arquitetura do Dashboard no Terminal

O dashboard universal (`terminal_dashboard.py`) opera em duas taxas de atualização:
- **Tempo Real Interativo (2 em 2 segundos):** Atualiza a tela via escapes ANSI sem flickering, recalculando cronometria, ETA, etapa atual e volumetria.
- **Checkpoints Periódicos de Log (12 em 12 segundos):** Quando executado em background ou piped para arquivos de log, emite linhas de resumo consolidado.

### Componentes Obrigatórios do Painel:

1. **Cabeçalho & Identificação da Fonte:**
   - Título do curso, especialista, fonte (`Telegram Channel ID`, `YouTube Playlist`, `Diretório Local`) e motor de IA (`Whisper Metal M1`).
2. **Cronometria & Ritmo:**
   - Horário de início exato da coleta (`DD/MM/AAAA às HH:MM:SS`).
   - Tempo decorrido contínuo (`Xh Ym Zs`).
   - Ritmo de produção em tempo real (`minutos/aula` e `aulas/hora`).
   - Previsão de término (**ETA**) com data, hora e tempo restante estimado.
   - Status do worker em execução (`🟢 ATIVO com PID e % CPU` ou `⏸️ PAUSADO`).
3. **Progresso Global & Volumetria:**
   - Aulas transcritas (`%` e barra visual de precisão, aulas feitas vs fila vs total).
   - Volume de dados processados (`%`, barra visual, `GB processados / GB total`).
   - Carga horária concluída (`%`, barra visual, `hh:mm concluídas / hh:mm total`).
   - Custo de IA (`R$ 0,00` e `0 tokens` — execução 100% local acelerada).
4. **Atividade Atual em Tempo Real:**
   - Aula ativa com número, tag e título limpo.
   - Módulo e submódulo da aula em andamento.
   - Tamanho do vídeo em MB e tempo decorrido na aula atual.
   - Etapa exata em execução: `📥 Baixando Vídeo`, `🎵 Extraindo Áudio`, `✍️ Transcrevendo com Whisper Metal` ou `🚀 Sincronizando Git`.
5. **Gráfico de Ritmo das Últimas Aulas:**
   - Barras horizontais ANSI proporcionais com o tempo de transcrição das últimas 8 aulas.
   - Sparkline de tendência (` ▂▃▅▆▇█`) indicando estabilidade do motor.
6. **Progresso Gráfico por Módulo:**
   - Tabela detalhada de cada módulo com ícones de status (`✅` Concluído, `🔄` Em andamento, `⏳` Na fila).
   - Barra de progresso individual por módulo.
   - Contagem de aulas (`feitas / total`) e volume total do módulo em GB.
7. **Cronograma Detalhado das Últimas Aulas:**
   - Histórico das últimas 6 transcrições finalizadas com horário, tag, título, contagem e hash do commit Git remoto sincronizado.

---

## 🛠️ Comandos de Execução

### 1. Iniciar Monitor Interativo no Terminal (2s)
```bash
python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso <slug-do-curso>
```
*(ou através do atalho específico do curso, ex: `python3 monitor_promovaweb.py`)*

### 2. Iniciar Monitor em Modo Log com Checkpoints de 12s
```bash
python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso <slug> --no-clear --log-interval 12.0 >> monitor.log 2>&1 &
```

### 3. Snapshot Único (Para relatórios rápidos ou automações)
```bash
python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --once
```

---

## 📡 Suporte a Múltiplas Fontes

### A. Telegram (Canais e Grupos)
- Utiliza **Telethon** conectado à sessão do usuário (`/tmp/promova_worker.session` isolada para prevenir locks de SQLite).
- Extração de áudio 16kHz mono via `ffmpeg` e remoção imediata do MP4 temporário para proteger o disco.
- Transcrição local via `whisper-cli` com modelo `ggml-large-v3-turbo-q5_0.bin` acelerado por Apple Metal M1.

### B. YouTube (Playlists e Canais)
- Extração instantânea em 3 a 5 segundos via legendas oficiais/automáticas (`yt-dlp --sub-lang pt,pt-BR,pt-orig --skip-download`).
- Higienização automática de VTT para Markdown sem repetições de tempo e sem poluição de tags HTML.
- Fallback local automático com Faster-Whisper apenas para vídeos sem nenhuma legenda disponível.

### C. Diretórios Locais e Transições de Mídia
- Varredura de arquivos `.mp4`, `.mkv`, `.mov`, `.m4a` e conversão streaming com indexação e dashboard idêntico.

---

## 🔒 Segurança e Resiliência
- **Zero Token Cost:** Todo o processamento de áudio utiliza Metal Apple Silicon ou legendas instantâneas. Nenhuma chave de API paga é consumida.
- **Git Push Seguro:** Todas as operações usam `git pull --rebase --autostash` para evitar colisões entre workers simultâneos.
- **Tolerância a Pausas:** O arquivo `progresso.json` mantém a lista de mensagens/IDs já finalizados; em caso de interrupção ou pausa solicitada pelo usuário, a retomada recomeça instantaneamente da aula pendente sem reprocessar as anteriores.
