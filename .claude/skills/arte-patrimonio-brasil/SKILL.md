---
name: arte-patrimonio-brasil
description: Faz as artes de mensageria do Patrimônio Brasil (API, grupo) no padrão do Instagram oficial: fundo escuro, Archivo larga, thumb do tema, botão laranja. Use para qualquer imagem do PB (é hoje, faltam X dias, falta 1 hora, ao vivo, convite), inclusive quando pedirem "arte do Patrimônio", "arte da live", "arte da aula".
---

# Arte do Patrimônio Brasil

Padrão escolhido pelo Marcos Paulo em 04/11/2026, depois de recusar as versões com fundo branco e pessoas separadas. Identidade e exemplos: `marca/patrimonio-brasil/README.md`. Não use o padrão do Método Perfeito (`arte-mensageria`).

## Regras

1. **Uma dinâmica por horário, nunca a mesma arte repetida.** Mesma marca, muda a composição.
2. **Comece pela thumb oficial do tema**, no Drive (autor Guilherme). Salve em `marca/patrimonio-brasil/thumbs/`. Sem thumb, peça.
3. **Sem poluição:** logo, tema, horário, faixa e botão. Sem rodapé explicativo.
4. **Chamada forte no botão da arte** (ENTRE NO GRUPO AGORA, ASSISTA AO VIVO, ENTRE NA LIVE AGORA), adequada ao público. A urgência fica na arte, porque a copy precisa passar como Utilidade.
5. **Foto da Elaine ou do Marcio: banco oficial ou Artlist.** Banco de Fotos do Drive (`marca/banco-de-fotos.md`) ou foto nova gerada no Artlist com os personagens salvos "Dra. Elaine" e "Prof. Marcio" e o kit "Patrimônio Brasil - identidade (Proposta A)" (liberado pelo Marcos Paulo em 10/11). O Artlist também faz fundo, cenário e imagem do tema. Texto, data e botão continuam no HTML, nunca na imagem gerada. Antes de gerar, mostrar o custo (cerca de 260 créditos por 2 variações em 2K).
6. Pessoas só com foto de boa qualidade e do mesmo ensaio; recortes de ensaios diferentes ficaram ruins em 04/11.

## Gerar

```
node .claude/skills/arte-patrimonio-brasil/gera-arte-pb.js <saída> <id> <tema|contagem|aovivo> <thumb.png> '<json>'
```

| Tipo | Campos do JSON |
|---|---|
| `tema` (é hoje, convite) | `l1`, `big` (lista), `l3`, `l4`, `data`, `hora`, `pill`, `cta` |
| `contagem` (faltam X dias, falta 1 hora) | `sobre`, `cima`, `numero`, `baixo`, `frase`, `pill`, `cta` |
| `aovivo` | `cima`, `baixo`, `frase`, `cta` |

Destaques no texto: `<span class='o'>` laranja, `<span class='r'>` vermelho. Foto e logo saem da thumb: em `tema`, ajuste o recorte do fundo se aparecer texto da thumb atrás.

## Conferir antes de publicar

Ler a imagem final: texto, cortes, fantasma de texto da thumb no fundo, caixa em volta da logo. Publicar no gist `e09793edc0d59dcf45f504d949a8b8b7` (pasta `~/Downloads/gist-pb`) com nome novo, para não pegar cache, e guardar em `copy/api/imagens/` do projeto.
