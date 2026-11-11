---
tipo: curso
nome: Comentários bíblicos em áudio (YouTube)
origem: playlists do YouTube achadas a partir da lista de obras de estudo bíblico, lista em varredura.json, em 2026-11-07
recebido: 2026-11-07
estado: "pausado: 1.548 de 1.776 vídeos transcritos; faltam 228 sem legenda (Whisper)"
atualizado: 2026-11-11
---

# Comentários bíblicos em áudio

Transcrição das leituras em áudio que existem no YouTube das obras da lista de estudo bíblico (Bíblias de estudo, comentários, séries, obras de consulta e de método). Índice com a situação de cada obra: [[cursos/comentarios-biblicos-audio/transcricoes/INDICE]].

## O que existe em áudio

Busca feita em 2026-11-07 no YouTube, em português e inglês, por cada obra da lista.

| Obra da lista | Em áudio? | Fonte usada |
|---|---|---|
| Matthew Henry | Gênesis, Mateus, Salmos e trechos (pt); Concise, Atos e Mateus (en) | Pr. Moisés Câmara, Estevão Daniel, God's Pillars, LibriVox |
| Wiersbe, Comentário Expositivo | Jó, Salmos, Provérbios, Eclesiastes, Lamentações | Estevão Daniel |
| O Tesouro de Davi (Spurgeon) | Salmos completo (pt) e versão resumida (en) | Estevão Daniel, Pr. Moisés Câmara, LibriVox |
| Lloyd-Jones, Romanos e Efésios | Romanos (pt, 165 sermões); Romanos e Efésios originais (en) | Pr. Moisés Câmara, MLJ Trust |
| Pregação e Pregadores (Lloyd-Jones) | Sim (pt e en) | Pr. Moisés Câmara, MLJ Trust |
| Hernandes Dias Lopes, Comentários Expositivos | Parte (28 vídeos) | Maria Alice Stoppa Audiobook |
| Calvino | Salmos, trechos (pt); Romanos, Gálatas, Efésios, Filipenses, Colossenses (en) | Claudio Lima, LibriVox |
| Lutero, Gálatas | Gálatas e Gênesis (en) | LibriVox |
| John Owen, Hebreus | Só Hebreus 8 (en); em pt, outra obra (A Glória de Cristo) | LibriVox, Pr. Moisés Câmara |
| Bíblia Thompson | Só Mateus, e parece a leitura do texto, não das notas | Fernanda Reis: Essência |

**Sem áudio encontrado:** Bíblias de estudo de Genebra, NVI, Shedd, MacArthur, Arqueológica, Pentecostal e de Jerusalém (só resenhas); Comentário Bíblico Vida Nova; Walton e Keener; F. F. Bruce; Champlin; Beacon; Comentário Pentecostal; Adam Clarke; Série Cultura Bíblica; A Bíblia Fala Hoje; Hendriksen; Comentário Esperança; MacArthur NT; John Murray; NICOT/NICNT, Pillar, BECNT, WBC, NIGTC, ICC, Hermeneia, Keil & Delitzsch; Gill, Poole, Jamieson-Fausset-Brown, Barnes; Carson e Moo; dicionários e concordância; Fee e Stuart; Osborne; Haddon Robinson; Chapell; São Jerônimo; Peregrino. Dessas, as de domínio público (Gill, Poole, JFB, Barnes, Clarke, Keil & Delitzsch) existem em texto grátis, o que é melhor do que transcrever áudio.

## Como usar

- Serve para busca, estudo e consulta. **Não é o livro:** vem de legenda do YouTube ou Whisper, tem erro de reconhecimento e o leitor pode ter resumido.
- Antes de citar, confira no livro publicado.
- As leituras em português de Wiersbe, Hernandes, Lloyd-Jones e das edições brasileiras de Henry e Spurgeon são de canais de terceiros e as obras têm direitos autorais: o material fica neste repositório privado e não deve ser publicado nem redistribuído.

## Organização

`transcricoes/<idioma>/<obra>/<NNN>-<titulo>.md`, um arquivo por vídeo, na ordem da playlist. Cada obra tem um `INDICE.md`.

## Método

- Legenda manual ou automática original do YouTube, só no idioma falado; nunca tradução automática.
- Sem legenda: Whisper local (large-v3-turbo), depois de terminar tudo que tem legenda. Português antes do inglês.
- Custo zero. Um commit por vídeo. Cache em `~/.cache/comentarios-biblicos-audio`, fora do git, para retomar sem refazer.
- Catálogo: `python3 varrer.py`. Worker: `python3 processar_comentarios.py`. Painel web: `python3 painel.py` em http://localhost:8879 (2 s). Painel no terminal: `python3 .claude/skills/transcritor-e-monitor-de-cursos/terminal_dashboard.py --curso comentarios-biblicos-audio`.
