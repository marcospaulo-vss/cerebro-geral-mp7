---
tipo: framework
curso: mastering-obsidian
tema: templates e Templater
atualizado: 2026-10-19
---

# Templates e Templater

Toda nota que se repete nasce de um modelo, e o modelo já traz o cabeçalho `tipo` e `atualizado`. O plugin núcleo Templates resolve o básico; o Templater automatiza (modelo por pasta, data calculada, atalho, pergunta de título). A sintaxe mostrada no curso, vídeo a vídeo, está em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater]]; as regras de YAML, em [[cerebros_referencias/Especialistas_Obsidian/frameworks/02-links-tags-e-yaml]].

## Princípio

- "Os modelos são a espinha dorsal do meu cofre" e "se é um tipo de nota que vou escrever mais de uma vez, faço um modelo" (vídeo 8).
- Modelo serve para não esquecer campo, não para enfeitar.
- Templater é não intrusivo: depois de aplicado, sobra só texto comum (vídeo 18).

## Templates (núcleo) ou Templater

| Precisa de | Use |
|---|---|
| Inserir esqueleto com data e hora do dia | Templates: `{{date}}`, `{{time}}`, `{{title}}` |
| Modelo aplicado sozinho conforme a pasta | Templater, "Folder templates" |
| Data relativa (ontem, ano passado, segunda da semana) | Templater, `tp.date` |
| Pedir o título e renomear | Templater, `tp.system.prompt` e `tp.file.rename` |
| Atalho de teclado por modelo | Templater, "Template hotkeys" |

## Passo a passo

### 1. Configurar (vídeos 8 e 17)

1. Escolher uma pasta única de modelos. Decisão do Marcos: hoje os modelos moram junto da pasta que servem (`pessoas/_modelo.md`, `cursos/_modelo-curso.md`). O Templater lê modelos de uma pasta configurada; as saídas são (a) apontar a pasta de modelos do Templater para uma pasta nova `modelos/` e mover os modelos para lá, deixando nas pastas de origem só um link, ou (b) manter como está e aplicar o modelo à mão. Pelo CLAUDE.md, mudança de lugar se pergunta antes.
2. Plugins da comunidade > Templater > ligar. Em "Template folder location", a pasta escolhida.
3. Ligar "Trigger Templater on new file creation" (acionar na criação de arquivo).
4. Atalho para "Replace templates in the active file": Option + R, como no vídeo.
5. "Folder templates": associar pasta e modelo (tabela abaixo).
6. Se usar diário: Calendar e Periodic Notes, apontando o arquivo exato do modelo diário, semanal e anual, e a pasta de destino de cada um (vídeos 2, 8, 16 e 26).

Associação sugerida de pasta e modelo neste cofre:

| Pasta | Modelo |
|---|---|
| `pessoas/` | modelo de pessoa |
| `cursos/` | modelo de curso (ficha) |
| `notas/` | modelo de nota |
| `conteudo/` | modelo de peça de conteúdo |
| `diario/` (se criada) | modelo de nota diária ou semanal |

### 2. Modelos prontos

Os blocos estão marcados como `text`; ao salvar como modelo, copiar o conteúdo sem as crases.

Nota genérica com título perguntado e cabeçalho do cérebro (adaptado do "modelo padrão" do vídeo 17):

```text
<%* let titulo = await tp.system.prompt("Título da nota (minúsculo, sem acento)"); await tp.file.rename(titulo); -%>
---
tipo: nota
atualizado: <% tp.date.now("YYYY-MM-DD") %>
tags: []
---
# <% titulo %>

Relacionado: 
```

Nota de estudo de curso (nota de literatura, vídeos 8 e 31):

```text
---
tipo: nota-estudo
curso: 
atualizado: <% tp.date.now("YYYY-MM-DD") %>
---
# <% tp.file.title %>

Fonte: [[ ]]

## Resumo
Em três frases, com as minhas palavras.

## Principais conclusões
- 

## Do que discordo, e por quê

## O que aplico (Participa, Comercial, pessoal)

## Cartões
O que faz;;como faz
```

Revisão semanal (vídeos 8 e 16), casando com o esvaziamento da inbox:

```text
---
tipo: revisao-semanal
aliases: [aquela em que ...]
satisfacao: verde
motivo: 
atualizado: <% tp.date.now("YYYY-MM-DD") %>
---
# Semana <% tp.date.now("WW [de] YYYY") %>

Semana anterior: [[<% tp.date.now("GGGG-[W]WW", "P-1W") %>]] | Próxima: [[<% tp.date.now("GGGG-[W]WW", "P+1W") %>]]

## Inbox esvaziada?
- [ ] cada item foi para a frente certa, virou tarefa ou saiu
## O que realizei
## O que poderia ter feito melhor
## O que me propus e se alcancei
## O que quero alcançar na próxima semana
## Pelo que sou grato
```

O formato do nome da nota semanal (`GGGG-[W]WW`) precisa ser o mesmo configurado no Periodic Notes, senão os links de semana anterior e seguinte não abrem.

Nota diária com "neste dia" e migalhas (vídeo 17):

```text
---
tipo: diario
atualizado: <% tp.date.now("YYYY-MM-DD") %>
---
<< [[<% tp.date.now("YYYY-MM-DD", -1, tp.file.title, "YYYY-MM-DD") %>]] | [[<% tp.date.now("YYYY-MM-DD", 1, tp.file.title, "YYYY-MM-DD") %>]] >>
Neste dia, ano passado: [[<% tp.date.now("YYYY-MM-DD", "P-1Y") %>]]
Planejamento da semana: [[<% tp.date.weekday("YYYY-MM-DD", 0) %>]]

## O que está na minha mente
```

### 3. Atualizar o campo `atualizado` ao editar

O Templater preenche `atualizado` na criação. Ao editar uma nota depois, trocar a data à mão (ou pedir ao Claude Code que o faça ao salvar, como já é regra do cérebro). O vídeo 17 usa `tp.file.last_modified_date()`, mas ele também só calcula quando o modelo é aplicado; não se atualiza sozinho.

### 4. Atalhos por modelo (vídeos 13 e 17)

Para notas sem pasta fixa (reunião, ideia de conteúdo): Templater > Template hotkeys > adicionar o modelo; depois Configurações > Atalhos > procurar o nome do modelo e definir a tecla. O vídeo usa Option + P para pessoa e Option + M para reunião.

## Quando usar

- Antes de criar o terceiro arquivo do mesmo tipo.
- Ao abrir uma pasta nova com notas do mesmo formato.
- Para rotina com data (diário, semanal, anual).

## Erros comuns

- Achar que `<% %>` roda ao abrir a nota: só roda ao aplicar o modelo ou com "Replace templates in the active file" (vídeo 17).
- Esquecer de ligar "Trigger on new file creation": o modelo por pasta não dispara (vídeo 17).
- Em Periodic Notes, apontar a pasta em vez do arquivo do modelo (vídeo 8).
- Copiar modelo de terceiro com `<%* %>` sem ler: é JavaScript e roda com acesso aos arquivos do cofre (vídeos 17 e 18).
- Deixar o texto `AAAA-MM-DD` do modelo no campo `atualizado`: vira texto, não data.
- Modelo cheio de campos que nunca são preenchidos: ele vira ruído; manter o mínimo que alguma consulta usa.

## Origem

Vídeos 2, 8, 12, 13, 16, 17, 18 e 26. Detalhe por vídeo em [[cerebros_referencias/Especialistas_Obsidian/notas_curso/03-automacao-templates-dataview-templater]] e [[cerebros_referencias/Especialistas_Obsidian/notas_curso/04-fluxos-de-uso-conteudo-diario-ia]].
