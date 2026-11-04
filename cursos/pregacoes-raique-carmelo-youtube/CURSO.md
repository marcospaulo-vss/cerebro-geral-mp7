---
tipo: curso
nome: Pregações do Pr. Raique Carmelo (Get Church TV)
origem: canal do YouTube @Getchurchtv, abas Vídeos e Ao vivo, em 2026-11-04
recebido: 2026-11-04
estado: lido por amostra
atualizado: 2026-11-04
---

# Pregações do Pr. Raique Carmelo

108 pregações (99,5 h, 683 mil palavras) do canal [Get Church TV](https://www.youtube.com/@Getchurchtv), de 2024 a novembro de 2026. Índice por ano e por série: [[cursos/pregacoes-raique-carmelo-youtube/transcricoes/INDICE]]. Dossiê: [[cerebros_referencias/Raique_Carmelo/PERFIL_E_FRAMEWORKS]].

## O que entra

- Todo vídeo com o nome dele no título.
- Todo vídeo de 10 minutos ou mais teve a descrição conferida (800), mas nenhuma pregação nova saiu dessa busca.
- Shorts e cortes não entram.

## O que fica de fora

- **"SEGUNDA/TERÇA ABUNDANTE | @GetWorship":** nos vídeos conferidos, é o louvor do culto. A descrição cita o nome dele e confunde.
- **PODGET:** podcast com outros convidados; a descrição só repete o culto da semana.
- **Pregação de outra pessoa** cuja descrição apenas cita o nome dele.
- A lista dos 58 vídeos descartados depois de transcritos ou conferidos, com o motivo, está no fim do índice. Outros 15 com título PODGET ou ABUNDANTE foram ignorados pela busca, sem transcrição.

## O que não deu para conferir

- 16 vídeos exclusivos para membros não abriram (lista em `varredura.json`, campo `nao_abriram`). Nenhum tem o nome dele no título, mas as aulas do "Módulo 5" não dizem quem ensina.
- Uma pregação com título genérico e descrição sem o nome dele não é detectável por este método.
- [RC-036] (2025-07-22) não tinha legenda em português e o Whisper gerou texto repetido; saiu da coleção.

## Como foi feito

- Texto: legenda do YouTube, com parágrafos a cada cerca de 75 segundos e o tempo que abre o vídeo naquele ponto. Sem legenda em português, Whisper local. Custo zero.
- A legenda automática vem sem pontuação e pode errar nomes e termos bíblicos; o texto não foi revisado.
- Cada pregação gera um commit.

## Comandos

- Catalogar: `python3 -I cursos/pregacoes-raique-carmelo-youtube/varrer.py --titulos`, depois `--descricoes`.
- Transcrever ou retomar: `python3 -I cursos/pregacoes-raique-carmelo-youtube/processar_raique.py`.
- Painel: `python3 -I cursos/pregacoes-raique-carmelo-youtube/painel.py` e abrir http://localhost:8787.
- Terminal: `python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso pregacoes-raique-carmelo-youtube`.
