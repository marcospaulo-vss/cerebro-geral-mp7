---
tipo: metodo
atualizado: 2026-11-11
---

# Como estudar com o acervo

Este é o cérebro de estudo bíblico montado a partir das 1.548 transcrições de [[cursos/comentarios-biblicos-audio/CURSO|comentários em áudio]].

## As três camadas

1. **Transcrições** (`transcricoes/`). O texto falado de cada vídeo, com o minuto e o link.
2. **Índice bíblico** (`estudo/indice-biblico/`). Para cada livro e capítulo, lista os vídeos que comentam a passagem e os que só a citam. É gerado sozinho por `indexar.py`.
3. **Comentários de estudo** (`estudo/livros/`). Por livro e por trecho, traz o texto, o que cada comentarista destaca, a doutrina, a aplicação e um esboço para pregar, sempre com link à fonte. Os **temas** (`estudo/temas/`) ligam os livros entre si.

Comece por [[cursos/comentarios-biblicos-audio/estudo/INDICE]].

## Perguntar

Pergunte ao Claude direto, por exemplo:

- "O que Lloyd-Jones e Calvino dizem de Rm 8.28?"
- "Compare Spurgeon e Wiersbe no Salmo 23."
- "Monte um esboço de pregação de Ef 2.1-10 com aplicação."
- "Onde o acervo fala de seca espiritual?"

Ele lê o comentário do livro e, quando precisar, a transcrição no minuto certo, e responde com a fonte.

## Buscar no terminal

Rode dentro de `cursos/comentarios-biblicos-audio/estudo`:

```bash
python3 buscar.py "Rm 8.28"                # quem comenta e quem cita, com o minuto
python3 buscar.py "Salmo 23" --lingua pt
python3 buscar.py -t "união com Cristo"     # palavra ou frase no texto
python3 indexar.py                          # refaz o índice depois de transcrição nova
```

## Limites

- A transcrição vem de legenda automática ou do Whisper e tem erros. Os comentários são síntese, não o livro: confira no original antes de citar.
- O acervo cobre bem estes livros:
  - Gênesis
  - Jó
  - Salmos
  - Provérbios
  - Eclesiastes
  - Lamentações
  - Mateus
  - Atos
  - Romanos
  - Gálatas
  - Efésios
  - Filipenses
  - Colossenses
  - Hebreus 8
- Nos outros livros, o comentário se apoia nas citações espalhadas pelo acervo e numa visão geral marcada como _(nota geral)_.
