---
tipo: referencia
atualizado: 2026-10-26
status: modelo aprovado para usar nas próximas artes (ordem do Marcos Paulo em 26/10)
---

# Modelo de arte · story da live no perfil da Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Imagem: `modelo-story-live-aquecimento.png` (story de 26/10, Live 1, perfil @elainemontenegro___).

O Marcos Paulo mandou este story como modelo em 26/10. As artes da régua (API, grupo e e-mail) devem passar a seguir este padrão. **Ainda não foram refeitas**: ele dá a ordem depois.

## Elementos

| Elemento | Como é |
|---|---|
| Fundo | Grafite escuro, quase preto azulado, liso |
| Logo | Símbolo "P" laranja + **PATRIMÔNIO** em branco, sans pesada, e **B R A S I L** em laranja, espaçado, embaixo |
| Foto | Dra. Elaine no escritório (estante de livros, abajur), meio corpo, mão no queixo, em quadro de cantos arredondados com sombra laranja deslocada para a direita e para baixo |
| Selo sobre a foto | Pílula laranja na base da foto: "AO VIVO NO YOUTUBE · GRATUITO", caixa alta, espaçado |
| Sobretítulo | "LIVE DE AQUECIMENTO", laranja, caixa alta, bem espaçado |
| Título | Sans branca grande ("Segunda tem live") com a palavra de destaque em serifa itálica laranja ("*comigo*.") |
| Data | Data enorme em laranja ("26/10"), fio vertical, e ao lado dia e hora em branco, caixa alta, espaçados ("SEGUNDA / 19H30") |
| Chamada | Caixa tracejada com "TOQUE NO LINK" e botão branco "ATIVE O LEMBRETE 🔔" (no story; na API e no e-mail vira o botão da mensagem) |
| Assinatura | "ELAINE MONTENEGRO" em branco negrito e, embaixo, "ESTRUTURAÇÃO PATRIMONIAL DA FAMÍLIA" em cinza |

## Como aplicar quando vier a ordem

- Refazer `pecas/fonte/gera-arte-live-dia.js` e `gera-arte-agenda-escura.js` neste layout, mantendo os momentos (é hoje, tema, falta 1 hora, ao vivo, em andamento, amanhã, carrinho) e trocando sobretítulo, título e data por momento.
- Foto: falta no repositório a foto do escritório com estante e abajur usada no story. As fotos atuais estão em `../referencias/fotos/`, e `elaine_escritorio_escuro` é outro cenário. Pedir o arquivo original e o logo em vetor ou PNG.
- Depois de refazer as artes, regerar as prévias (`monta-previas.py`, `gera-previa.js`, `corta-previa.py`), subir no gist com os mesmos nomes e refazer os documentos de revisão do Drive (`gera-doc-html.py`). O Google Docs guarda uma cópia da imagem no momento da conversão. A miniatura da planilha (`=IMAGE`) se atualiza sozinha.
