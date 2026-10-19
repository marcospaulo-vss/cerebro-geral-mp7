---
tipo: framework
curso: mastering-obsidian
tema: Dataview e consultas prontas
atualizado: 2026-10-19
---

# Dataview: consultas prontas

O Dataview lê os campos YAML e os metadados automáticos das notas e monta listas e tabelas que se atualizam sozinhas. Aqui ficam a gramática mínima e as consultas adaptadas a este cofre. As consultas do curso, como mostradas em cada vídeo (livros, filmes, autor, semanas em cores), estão em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater]] e [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia]]. Os campos que as consultas usam estão definidos em [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml]].

Todos os blocos estão marcados como `text` para não rodarem nesta nota. Para usar: copiar para uma nota de painel e trocar o rótulo do bloco de `text` para `dataview`.

## Princípio

- Duas peças: anotar (YAML) e consultar (vídeos 12 e 13).
- A consulta é dinâmica: nota nova com o campo certo aparece sozinha.
- O Dataview é intrusivo: fora do Obsidian (GitHub, Claude Code, editor de texto) aparece só o código (vídeo 18). Por isso o fato fica no texto da nota e a consulta só monta visão.

## Gramática mínima (vídeo 13)

| Parte | Para que serve | Exemplo |
|---|---|---|
| `LIST`, `TABLE`, `TASK` | forma da saída | `TABLE estado, atualizado` |
| `AS "Nome"` | renomear coluna | `atualizado AS "Atualizado"` |
| `FROM` | onde procurar: pasta entre aspas, tag com `#`, links | `FROM "pessoas"`, `FROM #processar`, `FROM [[]]` |
| `AND`, `OR`, `-` | combinar e excluir no `FROM` | `FROM "cursos" AND -"cursos/x"` |
| `WHERE` | filtrar por campo | `WHERE tipo = "curso"` |
| `contains()` | contém valor | `WHERE contains(tags, "holding")` |
| `SORT ... ASC/DESC` | ordenar | `SORT atualizado DESC` |
| `LIMIT n` | limitar | `LIMIT 10` |
| campos automáticos | `file.name`, `file.link`, `file.folder`, `file.size`, `file.mtime`, `file.ctime`, `file.tags`, `file.inlinks`, `file.outlinks` | `WHERE length(file.tags) = 0` |
| `this` | a própria nota da consulta | `WHERE contains(file.outlinks, this.file.link)` |

## Passo a passo

1. Plugins da comunidade > Dataview > ligar. JavaScript (DataviewJS) desligado, salvo necessidade real (vídeo 21 exige para o Dashboard++).
2. Conferir que as notas-alvo têm o campo (framework 02).
3. Criar uma nota de painel (ex.: um painel por área, ou a [[Home]]).
4. Colar a consulta, trocar o rótulo para `dataview`, abrir o modo de leitura.
5. Se vier vazia: conferir nome do campo, pasta entre aspas e se o valor é data ou texto.

## Consultas prontas para este cofre

### Fichas de pessoas

```text
TABLE atualizado AS "Atualizado"
FROM "pessoas"
WHERE tipo = "pessoa" AND file.name != "_modelo"
SORT atualizado DESC
```

Com os campos sugeridos no framework 02 (`papel`, `organizacao`, `ultimo_contato`):

```text
TABLE papel AS "Papel", organizacao AS "Organização", ultimo_contato AS "Último contato"
FROM "pessoas"
WHERE tipo = "pessoa" AND file.name != "_modelo"
SORT ultimo_contato ASC
```

Pessoas sem contato há mais de 90 dias (só funciona se `ultimo_contato` for data real):

```text
LIST ultimo_contato
FROM "pessoas"
WHERE tipo = "pessoa" AND ultimo_contato AND date(ultimo_contato) < date(today) - dur(90 days)
```

### Página de uma pessoa ou de um tema: tudo que a cita

Colar na própria ficha. `FROM [[]]` significa "notas que ligam para esta" (mesma ideia da página de autor dos vídeos 13 e 15):

```text
LIST
FROM [[]]
SORT file.mtime DESC
```

### Cursos (fichas `CURSO.md`)

```text
TABLE estado AS "Estado", recebido AS "Recebido", atualizado AS "Atualizado"
FROM "cursos"
WHERE tipo = "curso" AND file.name != "_modelo-curso"
SORT atualizado DESC
```

Cursos por fase (exige o vocabulário fixo de `estado` do framework 02; padrão "concluído e a fazer" dos vídeos 14 e 15):

```text
LIST
FROM "cursos"
WHERE tipo = "curso" AND estado = "lido"
```

### Cérebros de referência

```text
TABLE atualizado AS "Atualizado"
FROM "cerebros_referencias"
WHERE tipo = "perfil"
SORT file.folder ASC
```

### Manutenção do cofre (vídeos 9, 13 e 25)

Notas próprias sem cabeçalho `tipo` ou `atualizado` (exclui transcrições e históricos):

```text
LIST
FROM -"transcricoes_youtube" AND -"transcricoes_web" AND -"historico_sessoes"
WHERE !tipo OR !atualizado
```

Notas sem nenhuma tag (vídeo 13, adaptado):

```text
LIST
FROM "notas" OR "conteudo"
WHERE length(file.tags) = 0
```

Órfãs, sem link de entrada nem de saída (equivale ao filtro de órfãs do grafo):

```text
LIST
FROM -"transcricoes_youtube" AND -"transcricoes_web"
WHERE length(file.inlinks) = 0 AND length(file.outlinks) = 0
```

Últimas 10 notas mexidas (painel do vídeo 21, sem JavaScript):

```text
TABLE file.mtime AS "Modificada"
FROM -"transcricoes_youtube" AND -"transcricoes_web"
SORT file.mtime DESC
LIMIT 10
```

Notas paradas há mais de seis meses, para descer de ativo para inativo na Home:

```text
TABLE atualizado
FROM "notas" OR "conteudo"
WHERE atualizado AND date(atualizado) < date(today) - dur(180 days)
SORT atualizado ASC
```

### Filas de trabalho

O que falta processar (padrão da caixa de entrada Readwise, vídeo 30):

```text
LIST
FROM #processar
SORT file.ctime ASC
```

Tarefas abertas da inbox:

```text
TASK
WHERE file.name = "inbox" AND !completed
```

Esteira de conteúdo (campos sugeridos `status`, `prioridade`, `prazo`; desenho do vídeo 24):

```text
TABLE status AS "Status", prioridade AS "Prioridade", prazo AS "Prazo"
FROM "conteudo"
WHERE tipo = "conteudo" AND status != "publicado"
SORT prioridade ASC, prazo ASC
```

### Revisão pessoal

Semanas em cores (vídeo 16; pasta conforme o Periodic Notes):

```text
TABLE aliases AS "Semana", satisfacao AS "Satisfação", motivo AS "Por quê"
FROM "diario/semanal"
WHERE tipo = "revisao-semanal"
SORT file.name ASC
```

Semanas mais escritas do ano (vídeo 13: nota grande costuma marcar semana importante):

```text
TABLE file.size AS "Tamanho"
FROM "diario/semanal"
WHERE file.size > 2000
SORT file.size DESC
```

## Além do Dataview

- Gráficos de hábito e de número ao longo do tempo: plugin Tracker, com blocos prontos no vídeo 22 (nota do módulo 3).
- Tabela editável estilo Notion: Database Folder (vídeo 19) e Projects (vídeo 24), como dito na gravação. O Obsidian atual tem Bases nativo (desde 2025), que lê o mesmo YAML e permite editar na tabela; preferir o nativo a plugin de terceiro, depois de conferir.

## Quando usar

- Quando uma lista precisa se manter atualizada sem trabalho (fichas, cursos, filas).
- Na manutenção mensal (cabeçalhos faltando, órfãs, notas paradas).
- Não usar para guardar fato: a consulta só mostra o que já está escrito nas notas.

## Erros comuns

- Campo com nome diferente do da consulta (`Atualizado` e `atualizado`); o Dataview diferencia (vídeo 13).
- Pasta sem aspas no `FROM` (`FROM pessoas` não funciona; é `FROM "pessoas"`) (vídeo 13).
- O próprio modelo aparecendo na lista: excluir com `file.name != "_modelo"`.
- Comparar data com texto: `AAAA-MM-DD` ou "concluído (100%...)" não são filtráveis.
- Consulta sem `FROM` em cofre grande: varre tudo, inclusive as transcrições; fica lenta e poluída.
- Pôr DataviewJS de terceiro sem ler: é código com acesso ao cofre (vídeos 17, 18 e 21).

## Origem

Vídeos 12, 13, 14, 15, 16, 18, 19, 21, 22, 24 e 30. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater]].
