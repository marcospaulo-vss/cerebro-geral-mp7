---
tipo: curso
nome: Bíblia em transcrição (YouTube)
origem: canais e playlists do YouTube, lista em varredura.json, em 2026-11-05
recebido: 2026-11-05
estado: transcrição em andamento
atualizado: 2026-11-05
---

# Bíblia em transcrição

Transcrição da fala de Bíblias narradas no YouTube, por idioma, versão e livro. Índice com a situação de cada versão: [[cursos/biblia-youtube/transcricoes/INDICE]].

## Como usar

- Serve para busca, estudo e consulta rápida. **Não é texto de referência:** vem de legenda automática ou Whisper, tem erro de reconhecimento e não numera versículos.
- Antes de citar um versículo, confira numa Bíblia publicada.
- Várias traduções têm direitos autorais (NVI, NAA, NVT, NTLH, A Mensagem, entre outras): o material fica neste repositório privado e não deve ser publicado nem redistribuído.

## Organização

`transcricoes/<idioma>/<versao>/<NN>-<livro>.md`, um arquivo por livro, com título de capítulo quando o vídeo permite achar. O campo `capitulos_marcados` diz quantos foram achados. Cada versão tem um `INDICE.md`.

## Como cada versão foi conferida

O catálogo não confia no título do canal. Na preparação, foi lido o começo de Gênesis 1 (ou de Mateus 1, no Novo Testamento da ACF), porque a redação muda entre traduções:

| Versão | Redação usada na conferência |
|---|---|
| NVI | "Era a terra sem forma e vazia, trevas cobriam a face do abismo" |
| ARA | "A terra, porém, estava sem forma e vazia" |
| ARC | "criou Deus os céus e a terra. E a terra era sem forma e vazia" |
| ACF | "criou Deus o céu e a terra" |
| NTLH | "No começo Deus criou [...] a terra era um vazio" |
| NVT | "a escuridão cobria as águas profundas" |
| A Mensagem | "em primeiro lugar Deus criou [...] tudo que se vê e tudo que não se vê" |
| Ave Maria | "faça-se a luz" |
| KJV, NKJV, WEB, NIV, RVR1960 | redação própria de cada uma |

Sem confirmação por redação: **NAA** (dois canais trazem o mesmo texto e dizem ser NAA, mas não há referência externa), **BKJ** (a amostra só pegou a introdução) e **Cid Moreira** (edição própria, sem versão declarada). Só o primeiro livro de cada fonte foi amostrado.

Fontes descartadas por não baterem com a versão anunciada: Som da Bíblia "NVI" (texto de ARA), The Audio Power Antigo Testamento "ACF" (outra redação), Viva Para Cristo "ARA" (lê "livro da geração", típico da ARC) e as playlists "Bíblia Sagrada" do canal Bíblia em Audio como NAA (os vídeos são ARC).

## Método

- Legenda original do YouTube, só no idioma falado; nunca tradução automática.
- Sem legenda: Whisper local (large-v3-turbo), depois de terminar tudo que tem legenda.
- Custo zero. Um commit por livro. Cache por vídeo em `~/.cache/biblia-youtube`, fora do git, para retomar sem refazer.
- Painel: `python3 painel.py` em http://localhost:8788.

## Limites

A cobertura real está no índice. A NAA tem só 6 livros incompletos nas fontes encontradas. Outras têm livros ou capítulos faltando no YouTube.
