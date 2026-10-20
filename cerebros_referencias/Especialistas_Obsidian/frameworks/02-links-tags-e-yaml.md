---
tipo: framework
curso: mastering-obsidian
tema: links, tags e YAML
atualizado: 2026-10-19
---

# Links, tags e YAML

As três formas de ligar e descrever uma nota: link (conexão direta), tag (categoria, conexão indireta) e YAML (campos que a máquina lê). A sintaxe completa de Markdown mostrada no curso está na nota do vídeo 11, em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/02-organizacao-links-tags-mocs]]; aqui fica a regra de uso. Consultas sobre esses campos: [[cerebros_referencias/Especialistas_Obsidian/frameworks/04-dataview-consultas-prontas]].

## Princípio

- Link diz "estas duas notas estão diretamente relacionadas"; tag diz "esta nota pertence a uma categoria" (vídeo 7).
- Link é o motor do cofre: uma nota com dez links de entrada é um tema pronto para escrever (vídeos 1 e 31).
- YAML é o jeito de pôr metadado que o Dataview, o Tracker e as bases leem (vídeo 12).
- Cada fato mora num lugar só; nos outros, link (CLAUDE.md). O link a cabeçalho e o embed tornam isso prático (vídeo 11).

## Links

### Configuração

Configurações > Arquivos e links > "Atualizar links internos automaticamente": ligado (vídeo 1). Sem isso, renomear uma nota quebra os links.

### Formas de link (vídeo 11)

| Quero | Sintaxe |
|---|---|
| Ligar a uma nota | `[[arquivo/comercial/CONTEXT]]` |
| Mostrar outro texto | `[[arquivo/comercial/CONTEXT\|Comercial]]` (em tabela, a barra leva contrabarra antes) |
| Ir a uma seção | `[[arquivo#Cabeçalho]]` |
| Ir a um parágrafo | `[[arquivo#^id-do-bloco]]` (digitar `^` depois do `#` lista os blocos) |
| Mostrar o trecho sem copiar | `![[arquivo#Cabeçalho]]` |
| Site com nome | `[Obsidian](https://obsidian.md)` |
| Fonte sem descer a página | `texto^[fonte ou comentário]` |

Neste cofre os links usam o caminho a partir da raiz (`[[cerebros_referencias/...]]`), o que evita ambiguidade entre arquivos de mesmo nome (há vários `CONTEXT.md`).

### Passo a passo para um fato que aparece em dois lugares

1. Decidir a casa do fato (a nota mais específica).
2. Na outra nota, trocar o texto por `[[casa#Seção|nome curto]]`, ou por `![[casa#Seção]]` se precisar ver o trecho.
3. Conferir que o link abre (Command + clique).

### Link vazio de propósito (vídeos 9 e 31)

Criar `[[ideia ainda não escrita]]` durante a leitura é permitido. Desligar "apenas arquivos existentes" no grafo mostra essas notas pendentes; quando várias apontam para a mesma, é hora de escrevê-la. Neste cérebro, link vazio só em nota de estudo: em ficha e em framework, link tem de abrir (a conferência de links é feita por script).

## Tags

### Quando usar tag e quando usar campo

| Uso | Ferramenta |
|---|---|
| Estado de processamento (falta processar, em revisão) | tag: `#processar`, `#revisar` |
| Tema ainda sem MOC | tag aninhada: `#premoc/holding` |
| Tipo da nota (pessoa, curso, moc) | campo YAML `tipo` (já é regra do cérebro) |
| Data, estado do curso, prioridade | campo YAML |
| Relação entre duas notas | link |

### Regras (vídeos 1, 7 e 12)

- Sem espaço depois do `#` (com espaço vira cabeçalho) e sem espaço dentro da tag: `#nota-orfa`, não `#nota orfa`.
- Tag aninhada com barra: `#premoc/fotografia`. Ligar o painel de tags (Plugins núcleo).
- Busca por duas tags ao mesmo tempo: `tag:#fotografia tag:#perene`.
- Poucas tags e com significado fixo; com menos de cem notas, quase não ajudam.

## YAML

### Regras (vídeo 12)

1. O bloco abre e fecha com `---` e é a primeira coisa da nota; nada antes, nem linha em branco.
2. Espaço depois dos dois pontos: `tipo: pessoa`.
3. Vários valores: `tags: [processar, holding]` ou lista com hífen e recuo de dois espaços.
4. Data no formato `AAAA-MM-DD` real (`2026-10-19`); o texto `AAAA-MM-DD` de modelo não é data e quebra consultas por data.
5. Nomes de campo em minúsculo e sem acento, sempre os mesmos (`atualizado`, não `Atualizado` nem `atualização`).
6. Campos que o Obsidian entende sozinho: `tags`, `aliases`, `cssclasses`, `publish`. O resto é campo seu. Desde a versão 1.4 o Obsidian mostra o YAML como "Propriedades", com tipo por campo (texto, lista, data, número, caixa); as formas no singular `tag`, `alias`, `cssclass` ficaram obsoletas (a conferir na versão instalada).

### Campos do cérebro do Marcos

Obrigatórios em arquivo novo (CLAUDE.md): `tipo` e `atualizado`. Sugestão de campos extras por tipo, para o Dataview ter o que ler:

| tipo | campos extras sugeridos | observação |
|---|---|---|
| pessoa | `papel`, `organizacao`, `ultimo_contato` (data), `tags` | hoje [[pessoas/_modelo]] guarda tudo numa tabela, que o Dataview não lê; os campos teriam de ir para o YAML |
| curso | `nome`, `origem`, `recebido`, `estado` | [[cursos/_modelo-curso]] já tem; falta vocabulário fixo em `estado` |
| moc | `area` | |
| framework, nota | `curso`, `tema` | já usado nos cérebros de referência |

Modelo de cabeçalho de pessoa com campos legíveis (sugestão para o Marcos decidir; nada foi alterado no modelo existente):

```yaml
---
tipo: pessoa
papel: parceiro
organizacao: nome da organização
ultimo_contato: 2026-10-19
tags: []
atualizado: 2026-10-19
---
```

Vocabulário fixo para `estado` de curso (sugestão): `recebido`, `extraido`, `lido`, `aplicado`. Hoje as fichas têm valores livres como "concluído (100% - 69 aulas transcritas)" e "em processamento / aplicado", que nenhum filtro acerta.

## Quando usar

- Ao criar arquivo: cabeçalho primeiro (o modelo resolve, ver framework 03).
- Ao copiar um trecho de outra nota: parar e ligar.
- Ao marcar fila de trabalho: tag de estado, retirada quando o item é processado.

## Erros comuns

- YAML com algo antes do primeiro `---`, sem espaço depois dos dois pontos ou com tabulação: a nota inteira some das consultas (vídeo 12).
- Tag com espaço ou acento inconsistente (`#Holding` e `#holding` viram duas) (vídeo 7).
- Etiquetar tudo e transformar tag em pasta (vídeo 7).
- Fato duplicado em duas notas em vez de link (CLAUDE.md; vídeo 11 mostra a saída).
- Guardar dado que precisa de filtro numa tabela Markdown: o Dataview não lê.
- Escrever dado de lead em campo de pessoa: lead mora no CRM, nunca aqui (CLAUDE.md).

## Origem

Vídeos 1, 7, 9, 11, 12 e 31. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/02-organizacao-links-tags-mocs]] e [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater]].
