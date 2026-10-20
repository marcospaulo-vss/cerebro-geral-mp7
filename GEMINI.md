# Diretrizes Operacionais do Cérebro Geral MP7 (Antigravity & Gemini)

Este arquivo define as regras de governança e execução para agentes no repositório `cerebro-geral-mp7`.

---

## 🎙️ Regra Obrigatória: Cursos, Transcrições e Dashboard em Tempo Real

Sempre que o usuário pedir para gerar, baixar, transcrever, organizar ou catalogar um curso, canal, playlist ou transição (seja do **Telegram**, **YouTube** ou **diretório local**):

1. **Pipeline Local a Custo Zero:**
   - Para mídias pesadas (Telegram/arquivos locais): usar `whisper-cli` com modelo `ggml-large-v3-turbo-q5_0.bin` acelerado via Metal Apple Silicon M1. Custo: R$ 0,00 e 0 tokens de IA.
   - Para YouTube: extração instantânea de legendas em 3 a 5 segundos via `yt-dlp` com fallback para Faster-Whisper.
   - Higienizar VTT/SRT gerando notas ricas em Markdown com timestamps e texto corrido.

2. **Dashboard Gráfico no Terminal Obrigatório:**
   - Todo processamento DEVE ativar imediatamente o painel interativo no terminal:
     `python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso <slug>`
   - O dashboard atualiza em tempo real a cada **2 segundos** na tela e emite checkpoints a cada **12 segundos** em logs.

3. **Métricas Obrigatórias no Painel:**
   - **Início da Coleta:** Data e hora de início (`DD/MM/AAAA às HH:MM:SS`).
   - **Tempo Decorrido:** Contagem contínua em horas, minutos e segundos.
   - **Progresso Global:** Percentual com barra gráfica e contagem de aulas (feitas, fila, total).
   - **Previsão de Término (ETA):** Data e hora estimada com tempo restante e ritmo médio por aula.
   - **Carga Horária:** Horas concluídas vs carga horária total do acervo.
   - **Volumetria de Dados:** GB processados vs tamanho total do curso.
   - **Atividade em Tempo Real:** Aula ativa, módulo/submódulo, tamanho em MB e etapa exata (`📥 Baixando`, `🎵 Áudio`, `✍️ Whisper Metal`, `🚀 Git Push`).
   - **Gráficos de Ritmo:** Barras horizontais com tempo de cada uma das últimas aulas e sparkline de velocidade.
   - **Progresso Gráfico por Módulo:** Barras visuais e percentuais individuais para cada módulo do curso.
   - **Cronograma Detalhado:** Histórico recente das últimas aulas concluídas com horário e hash do commit.

4. **Sincronização Contínua com GitHub:**
   - Commit atômico por aula: `feat(<curso>): transcreve #TAG - <Título> (<N>/<Total>)`.
   - Sempre executar `git pull --rebase --autostash && git push` para prevenir conflitos de concorrência.

5. **Skill e Documentação:**
   - Skill registrada em: `.claude/skills/transcritor-e-monitor-de-cursos/SKILL.md` (e `~/.claude/skills/transcritor-e-monitor-de-cursos`).
