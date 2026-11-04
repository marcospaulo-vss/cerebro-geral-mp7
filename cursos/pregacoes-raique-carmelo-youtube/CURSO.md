---
tipo: curso
nome: Pregações do Pr. Raique Carmelo (Get Church TV)
origem: canal do YouTube @Getchurchtv, abas Vídeos e Ao vivo, em 2026-11-04
recebido: 2026-11-04
estado: coleta em andamento
atualizado: 2026-11-04
---

# Pregações do Pr. Raique Carmelo

Transcrições das pregações dele no canal [Get Church TV](https://www.youtube.com/@Getchurchtv). Índice por ano e por série: [[cursos/pregacoes-raique-carmelo-youtube/transcricoes/INDICE]].

## O que entra

- Todo vídeo com o nome dele no título.
- Vídeo de 10 minutos ou mais cuja descrição cita o nome dele, com título genérico e fala suficiente para ser pregação. Esses levam 🔎 no índice e foram conferidos.
- Shorts e cortes não entram.

## O que fica de fora

- **"SEGUNDA/TERÇA ABUNDANTE | @GetWorship":** é só o louvor do culto; a pregação do mesmo dia sai em vídeo próprio. A descrição cita o nome dele e confunde.
- **PODGET:** podcast com outros convidados; a descrição só repete o culto da semana.
- A lista dos vídeos descartados, com o motivo, está no fim do índice.

## Como foi feito

- Texto: legenda do YouTube, com parágrafos a cada cerca de 75 segundos e o tempo que abre o vídeo naquele ponto. Sem legenda em português, Whisper local. Custo zero.
- A legenda automática vem sem pontuação e pode errar nomes e termos bíblicos; o texto não foi revisado.
- Cada pregação gera um commit.

## Comandos

- Catalogar: `python3 -I cursos/pregacoes-raique-carmelo-youtube/varrer.py --titulos`, depois `--descricoes`.
- Transcrever ou retomar: `python3 -I cursos/pregacoes-raique-carmelo-youtube/processar_raique.py`.
- Painel: `python3 -I cursos/pregacoes-raique-carmelo-youtube/painel.py` e abrir http://localhost:8787.
- Terminal: `python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso pregacoes-raique-carmelo-youtube`.
